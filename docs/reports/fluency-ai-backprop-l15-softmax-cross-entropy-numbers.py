"""Recompute the Fluency set backprop/fluency-l15-softmax-cross-entropy from the drawn variables alone.

Run from app/: node tools/run-number-scripts.mjs --python <venv> --only fluency-ai-backprop-l15
The softmax chance is worked at 40 digits on the logits exactly as printed (shift included), never shifted down as the
template is. Every gradient is a central difference of the loss itself at 40 digits, taken at logits ln p, so the rule
p - y is never assumed; the batch family builds a whole batch of n rows (the other rows seeded) and differentiates its
mean loss. Slips are the lesson's named mistakes, offered on the same draws as the set. Checks are in fluency_check.py
beside this script, over 60 seeds per family (--n to change).
"""
import os
import random
import sys
from decimal import ROUND_HALF_UP, Decimal

import mpmath as mp

if '--n' not in sys.argv:
    sys.argv += ['--n', '60']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluency_addup import check_addup  # noqa: E402
from fluency_check import Checker  # noqa: E402

mp.mp.dps = 40
SET = 'fluency-l15-softmax-cross-entropy'
H = mp.mpf('1e-15')


def round4(x):
    return float(Decimal(mp.nstr(x, 30)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP))


def softmax(z):
    e = [mp.e ** x for x in z]
    t = sum(e)
    return [x / t for x in e]


def ce(z, y):
    return -mp.log(softmax(z)[y])


def chances(V):
    q0, q1 = int(V['q0']), int(V['q1'])
    return [mp.mpf(q0) / 100, mp.mpf(q1) / 100, mp.mpf(100 - q0 - q1) / 100]


def dz(loss, z, k):
    up, dn = list(z), list(z)
    up[k] += H
    dn[k] -= H
    return (loss(up) - loss(dn)) / (2 * H)


def softmax_entry(V):
    s = mp.mpf(str(float(V['s'])))
    z = [mp.mpf(int(V['a%d' % i])) / 2 + s for i in range(3)]
    k = int(V['k'])
    key = softmax(z)[k]
    e = [mp.e ** (x - max(z)) for x in z]       # the solution prints e^(z - max) and its total to 4 places
    printed = round4(e[k]) / round4(sum(e))
    if abs(printed - key) > 0.001:
        ck.fail('softmax-entry %s k=%d: printed route %s, key %s' % (z, k, printed, key))
    w = {}
    scores = z[k] / sum(z)
    if abs(scores - key) > 0.003 and abs(scores - mp.mpf(1) / 3) > 0.003:
        w['scores'] = scores
    if abs(key - mp.mpf(1) / 3) > 0.003:
        w['equal'] = mp.mpf(1) / 3
    return key, w


def loss(V):
    p = chances(V)
    y = int(V['y'])
    z = [mp.log(x) for x in p]
    key = ce(z, y)
    w = {'bits': -mp.log(p[y], 2), 'log10': -mp.log10(p[y])}
    if abs(p[y] - key) > 0.003:
        w['prob'] = p[y]
    return key, w


def gradient(V):
    p = chances(V)
    y, k = int(V['y']), int(V['k'])
    z = [mp.log(x) for x in p]
    key = dz(lambda zz: ce(zz, y), z, k)
    if k == y:
        w = {'no-minus-one': p[k]}
        if p[k] != mp.mpf(1) / 2:
            w['sign'] = 1 - p[k]
    else:
        w = {'minus-one-everywhere': p[k] - 1}
    return key, w


def batch(V):
    p = chances(V)
    y, k, n = int(V['y']), int(V['k']), int(V['n'])
    rng = random.Random(int(V['q0']) * 1000 + int(V['q1']) * 10 + n)
    rows = [[mp.log(x) for x in p]] + [[mp.mpf(rng.uniform(-2, 2)) for _ in range(3)] for _ in range(n - 1)]
    targets = [y] + [rng.randrange(3) for _ in range(n - 1)]

    def mean_loss(first):
        allrows = [first] + rows[1:]
        return sum(ce(r, t) for r, t in zip(allrows, targets)) / n
    key = dz(mean_loss, rows[0], k)
    row = p[k] - (1 if k == y else 0)
    w = {'no-n': row}
    if k == y:
        w['sign'] = -key
    if n != 3:
        w['classes'] = row / 3
    return key, w


def equal_logits(V):
    K, c = int(V['nk']), mp.mpf(str(float(V['c'])))
    z = [c] * K
    key = ce(z, 0)
    return key, {'bits': -mp.log(softmax(z)[0], 2), 'prob': softmax(z)[0]}


def wrap(f):
    def g(V):
        key, w = f(V)
        return float(key), {a: float(b) for a, b in w.items()}
    return g


class Check(Checker):
    def check_item(self, set_id, fam, it, derive):
        check_addup(self, '%s/%s seed %s' % (set_id, fam, it['seed']), it['solution'])
        return Checker.check_item(self, set_id, fam, it, derive)


ck = Check('backprop')
ck.add(SET, 'softmax-entry', wrap(softmax_entry))
ck.add(SET, 'cross-entropy-loss', wrap(loss))
ck.add(SET, 'gradient-entry', wrap(gradient))
ck.add(SET, 'batch-gradient', wrap(batch))
ck.add(SET, 'equal-logits', wrap(equal_logits))
ck.run()
