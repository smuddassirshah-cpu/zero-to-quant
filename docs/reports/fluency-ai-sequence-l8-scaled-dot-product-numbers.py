"""Recompute the Fluency set sequence/fluency-l8-scaled-dot-product from the drawn variables alone.

Run from app/: node tools/run-number-scripts.mjs --python <venv> --only fluency-ai-sequence-l8
The spread family asks sympy.stats for the variance of one product of two independent normal entries and adds d of
them, so the rule Var = d sigma^4 is never assumed. Weights come from scipy.special.softmax on the scores as printed,
divided by sqrt(d); the output is those weights times the values; the score count is the size of Q K^T built with NumPy.
Slips are the lesson's named mistakes; where the set offers a slip only when it is clear of the key and of every slip
listed before it, the script applies the same rule to its own values. Checks are in fluency_check.py beside this script,
over 60 seeds per family (--n to change).
"""
import math
import os
import sys
from decimal import ROUND_HALF_UP, Decimal
from functools import lru_cache

import numpy as np
import sympy as sp
from scipy.special import softmax
from sympy.stats import Normal, variance

if '--n' not in sys.argv:
    sys.argv += ['--n', '60']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluency_addup import check_addup  # noqa: E402
from fluency_check import Checker  # noqa: E402

SET = 'fluency-l8-scaled-dot-product'


def round4(x):
    return float(Decimal(repr(float(x))).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP))


def offered(key, named, gap):
    out, prev = {}, []
    for sid, v, ok in named:
        if ok and abs(v - key) > gap and all(abs(v - u) > gap for u in prev):
            out[sid] = v
        prev.append(v)
    return out


@lru_cache(maxsize=None)
def product_variance(sig):
    q, k = Normal('q', 0, sig), Normal('k', 0, sig)
    return int(sp.simplify(variance(q * k)))


def spread(V):
    m, sig = int(V['m']), int(V['sig'])
    d = m * m
    var = d * product_variance(sig)          # d independent products add their variances
    key = math.isqrt(var)
    assert key * key == var
    w = {'var': var}
    if sig == 1:
        w['one'] = 1
    else:
        w['one-entry'] = sig * m
    return key, w


def scale(V):
    m, k = int(V['m']), int(V['k'])
    d, s = m * m, m * k
    return s / math.sqrt(d), {'byd': s / d, 'raw': s}


def divide_by_d(V):
    m, sig = int(V['m']), int(V['sig'])
    d, sd = m * m, sig * sig * m
    key = sd / d
    return key, offered(key, [('sqrt', sd / math.sqrt(d), True), ('var', key ** 2, True), ('raw', sd, True)], 0.0003)


def scaled_weight(V):
    m = int(V['m'])
    u = [int(V['u1']), int(V['u2']), int(V['u3'])]
    s = np.array([m * x for x in u], dtype=float)
    j = int(V['j']) - 1
    key = softmax(s / math.sqrt(m * m))[j]
    tot = sum(u)
    ok = tot != 0 and 0 < u[j] / tot < 1   # the slip is offered only where it can be a weight
    named = [('unscaled', softmax(s)[j], True), ('noexp', u[j] / tot if tot else 0.0, ok), ('equal', 1 / 3, True)]
    return key, offered(key, named, 0.0015)


def output_row(V):
    a, b, v1, v2 = (int(V[x]) for x in ('a', 'b', 'v1', 'v2'))
    w = softmax(np.array([a, b], dtype=float))
    key = float(w @ np.array([v1, v2], dtype=float))
    printed = round4(w[0]) * v1 + round4(w[1]) * v2      # the solution prints each weight to 4 places
    if abs(printed - key) > 0.0015:
        ck.fail('output-row %s: printed weights give %s, key %s' % ((a, b, v1, v2), printed, key))
    noexp = (a * v1 + b * v2) / (a + b) if a + b else 0.0
    named = [('mean', (v1 + v2) / 2, True), ('top', v1 if a > b else v2, True), ('noexp', noexp, a + b != 0)]
    return key, offered(key, named, 0.003)


def count(V):
    nq, nk, d, dv = (int(V[x]) for x in ('nq', 'nk', 'd', 'dv'))
    Q, K, Vv = np.zeros((nq, d)), np.zeros((nk, d)), np.zeros((nk, dv))
    S = Q @ K.T
    out = softmax(S, axis=1) @ Vv
    return S.size, {'qd': Q.size, 'kd': K.size, 'out': out.size}


class Check(Checker):
    def check_item(self, set_id, fam, it, derive):
        check_addup(self, '%s/%s seed %s' % (set_id, fam, it['seed']), it['solution'])
        return Checker.check_item(self, set_id, fam, it, derive)


ck = Check('sequence')
ck.add(SET, 'score-spread', spread)
ck.add(SET, 'scale-a-score', scale)
ck.add(SET, 'divide-by-d', divide_by_d)
ck.add(SET, 'scaled-weight', scaled_weight)
ck.add(SET, 'output-row', output_row)
ck.add(SET, 'count-scores', count)
ck.run()
