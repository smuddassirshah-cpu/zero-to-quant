"""Recompute the Fluency set backprop/fluency-l14-broadcasting-backwards from the drawn variables alone.

Run from app/: node tools/run-number-scripts.mjs --python <venv> --only fluency-ai-backprop-l14
Each family rebuilds its arrays with NumPy (object arrays of exact fractions) and lets NumPy do the summing over the
broadcast axes, so the template's own lets are never read. The fee family nudges f by one basis point and takes the
difference of the two totals; the shape family asks NumPy for the broadcast shape. Checks are in fluency_check.py
beside this script, over 60 seeds per family (--n to change).
"""
import os
import re
import sys
from fractions import Fraction as F

import numpy as np

if '--n' not in sys.argv:
    sys.argv += ['--n', '60']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluency_addup import check_addup  # noqa: E402
from fluency_check import Checker  # noqa: E402

SET = 'fluency-l14-broadcasting-backwards'


def fr(v):
    return F(int(v.p), int(v.q)) if hasattr(v, 'p') else F(v)


def grid(V, rows, cols):
    return np.array([[fr(V['g%d%d' % (i, j)]) / 10 for j in range(1, cols + 1)] for i in range(1, rows + 1)], dtype=object)


def row_bias(V):
    G = grid(V, 3, 3)
    j = int(V['j']) - 1
    grad_b = G.sum(axis=0)           # b was copied down axis 0
    return grad_b[j], {'one-row': G[0, j], 'mean': G.mean(axis=0)[j], 'wrong-axis': G.sum(axis=1)[j]}


def column_bias(V):
    G = grid(V, 2, 3)
    i = int(V['i']) - 1
    grad_c = G.sum(axis=1, keepdims=True)   # c of shape (2, 1) was copied along axis 1
    assert grad_c.shape == (2, 1)
    return grad_c[i, 0], {'first': G[i, 0], 'mean': G.mean(axis=1)[i], 'wrong-axis': G.sum(axis=0)[i]}


def scalar(V):
    G = grid(V, 2, 3)
    return G.sum(), {'one-col': G[:, 0].sum(), 'one-row': G[0].sum(), 'mean': G.sum() / G.size}


def mean_gradient(V):
    r, c = int(V['r']), int(V['c'])
    Y = np.zeros((r, c))
    return F(1, Y.size), {'sum': F(1), 'rows': F(1, Y.shape[0]), 'cols': F(1, Y.shape[1])}


def fee_rate(V):
    notionals = [1000 * fr(V['n%d' % k]) for k in (1, 2, 3, 4)]
    f0 = F(3, 1000)

    def cost(f, book):
        return sum(f * x for x in book)
    key = cost(f0 + F(1, 10000), notionals) - cost(f0, notionals)
    avg = sum(notionals) / len(notionals)
    return key, {'average': F(1, 10000) * avg, 'largest': F(1, 10000) * max(notionals)}


def shape_of(V):
    a, b = int(V['a']), int(V['b'])
    return np.broadcast_shapes((a, 1), (b,)), {'kept-column': (a, 1)}


def tup(text):
    nums = re.findall(r'-?\d+', text)
    return tuple(int(n) for n in nums)


class Check(Checker):
    def check_item(self, set_id, fam, it, derive):
        check_addup(self, '%s/%s seed %s' % (set_id, fam, it['seed']), it['solution'])
        if fam != 'broadcast-shape':
            return Checker.check_item(self, set_id, fam, it, derive)
        label = '%s/%s seed %s' % (set_id, fam, it['seed'])
        key, wrongs = derive(it['vars'])
        self.scan(label, [it['prompt']] + it['solution'] + [w['line'] for w in it['wrong']])
        self.checked += 1
        if tup(it['answer']) != tuple(key):
            self.fail('%s: key %s, engine %s' % (label, key, it['answer']))
        if sorted(w['id'] for w in it['wrong']) != sorted(wrongs):
            self.fail('%s: wrong ids differ' % label)
        for w in it['wrong']:
            self.checked += 1
            if tup(w['tex']) != tuple(wrongs[w['id']]) or tup(w['tex']) == tuple(key):
                self.fail('%s: wrong %s is %s' % (label, w['id'], w['tex']))
        if '({a}, {b})'.format(**it['vars']) not in it['solution'][-1]:
            self.fail('%s: solution does not end on the shape' % label)


ck = Check('backprop')
ck.add(SET, 'row-bias', row_bias)
ck.add(SET, 'column-bias', column_bias)
ck.add(SET, 'scalar', scalar)
ck.add(SET, 'mean-gradient', mean_gradient)
ck.add(SET, 'fee-rate', fee_rate)
ck.add(SET, 'broadcast-shape', shape_of)
ck.run()
