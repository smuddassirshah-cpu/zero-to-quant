"""Recompute the Fluency set info/fluency-l6-the-extra-bits from the drawn variables alone.

Run from app/: node tools/run-number-scripts.mjs --python <venv> --only fluency-ai-info-l6
Every entropy and divergence comes from scipy.stats.entropy (base 2 for bits, base e for nats), never from the
template's term-by-term lets: H(p) is entropy(p), D(p||q) is entropy(p, q), and the cross-entropy is H(p) + D(p||q).
Each slip is the lesson's named mistake. The set offers a slip only where it lies more than 0.003 from the key and from
every slip listed before it; the script applies the same rule to its own values. Checks are in fluency_check.py beside
this script, over 60 seeds per family (--n to change).
"""
import math
import os
import sys
from decimal import ROUND_HALF_UP, Decimal

import numpy as np
from scipy.stats import entropy

if '--n' not in sys.argv:
    sys.argv += ['--n', '60']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluency_check import Checker  # noqa: E402

SET = 'fluency-l6-the-extra-bits'
GAP = 0.003


def r3(x):
    return float(Decimal(repr(float(x))).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))


def shown_route(label, key, terms, tol=0.0015):
    """The solution prints each term to 3 places; a learner who adds the printed terms must land inside the band."""
    if abs(sum(r3(t) for t in terms) - key) > tol:
        ck.fail('%s: printed terms add to %s, key %s' % (label, sum(r3(t) for t in terms), key))


def offered(key, named):
    """Keep each (id, value) clear of the key and of every earlier slip by GAP, as the set's `when` does."""
    out, prev = {}, []
    for sid, v in named:
        if abs(v - key) > GAP and all(abs(v - u) > GAP for u in prev):
            out[sid] = v
        prev.append(v)
    return out


def tenths(V, a, b):
    x1, x2 = int(V[a]), int(V[b])
    return np.array([x1, x2, 10 - x1 - x2]) / 10


def surprise(V):
    p = int(V['c']) / 100
    key = -math.log2(p)
    return key, offered(key, [('nats', -math.log(p)), ('wrote-p', p), ('sign', math.log2(p))])


def entropy_fam(V):
    x1, x2 = int(V['x1']), int(V['x2'])
    p = np.array([x1, x2, 100 - x1 - x2]) / 100
    key = entropy(p, base=2)
    s = -np.log2(p)
    shown_route('entropy %s' % p, key, p * s)
    return key, offered(key, [('nats', entropy(p)), ('unweighted', s.mean()), ('summed', s.sum())])


def cross(V):
    p, q = tenths(V, 'x1', 'x2'), tenths(V, 'y1', 'y2')
    key = entropy(p, base=2) + entropy(p, q, base=2)
    shown_route('cross %s %s' % (p, q), key, -p * np.log2(q))
    swapped = entropy(q, base=2) + entropy(q, p, base=2)
    return key, offered(key, [('entropy', entropy(p, base=2)), ('swapped', swapped), ('nats', key * math.log(2))])


def kl_three(V):
    p, q = tenths(V, 'x1', 'x2'), tenths(V, 'y1', 'y2')
    key = entropy(p, q, base=2)
    shown_route('kl-three %s %s' % (p, q), key, p * np.log2(p / q))
    absum = float(np.abs(p * np.log2(p / q)).sum())
    return key, offered(key, [('reversed', entropy(q, p, base=2)), ('nats', entropy(p, q)), ('abs-sum', absum)])


def kl_coins(V):
    a = np.array([int(V['a']), 100 - int(V['a'])]) / 100
    b = np.array([int(V['b']), 100 - int(V['b'])]) / 100
    key = entropy(a, b, base=2)
    shown_route('kl-coins %s %s' % (a, b), key, a * np.log2(a / b))
    return key, offered(key, [('reversed', entropy(b, a, base=2)), ('nats', entropy(a, b)), ('entropy', entropy(a, base=2))])


def to_nats(V):
    d = int(V['c']) / 100
    return d * math.log(2), {'divided': d / math.log(2), 'bits': d}


ck = Checker('info')
ck.add(SET, 'kl-coins', kl_coins)
ck.add(SET, 'kl-three', kl_three)
ck.add(SET, 'bits-to-nats', to_nats)
ck.add(SET, 'surprise', surprise)
ck.add(SET, 'entropy', entropy_fam)
ck.add(SET, 'cross-entropy', cross)
ck.run()
