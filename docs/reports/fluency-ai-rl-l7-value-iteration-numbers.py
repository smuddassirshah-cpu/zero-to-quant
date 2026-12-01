"""Recompute the Fluency set rl/fluency-l7-value-iteration from the drawn variables alone (AI wave AO).

Run from anywhere: <venv>/bin/python docs/reports/fluency-ai-rl-l7-value-iteration-numbers.py [--n 200]
Each backup is rebuilt the way l5 to l7 teach it: every outcome pays its reward now (the grid's step cost of -0.04 on
every move, a bump included) plus gamma times the value it lands on, weighted by its chance, and the best action is the
largest of the scored moves. The dice sweep enumerates the six rolls; the American put compares exercise with the
discounted average; the sweep count steps k up until c * gamma^k drops below the tolerance, in exact fractions.
Exact sympy Rationals throughout; the shared checker (fluency_check.py) compares keys, slips, tolerances, offered slip
ids and the drawn text, and an exhaustive pass checks slip bands over every finite or reducible var space.
"""
import os
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fluency_check import Checker  # noqa: E402

R = sp.Rational
STEP = R(-4, 100)


def score(outcomes, g, step=STEP):
    """sum over outcomes of p * (reward now + gamma * landing value)."""
    return sum(p * (step + g * v) for p, v in outcomes)


def det_parts(M, g):
    key = STEP + g * M
    wr = {'no-step': g * M}
    if abs((1 - g) * M - R(4, 100)) > R(5, 10000):
        wr['no-disc'] = STEP + M
    if abs(M - R(4, 100)) > R(5, 1000):
        wr['disc-step'] = g * (M + STEP)
    return key, wr


def deterministic(V):
    g = V['g']
    lands = [V[k] / 100 for k in ('ai', 'bi', 'ci', 'si')]
    key = max(score([(1, v)], g) for v in lands)
    M = max(lands)
    k2, wr = det_parts(M, g)
    assert k2 == key
    return key, wr


def slip_parts(a, s, g):
    """a: the cell ahead; s: the sum of the two side cells."""
    E = R(8, 10) * a + R(1, 10) * s
    key = STEP + g * E
    noslip = score([(1, a)], g)
    slipfree = R(8, 10) * (STEP + g * a) + R(1, 10) * g * s
    nodisc = STEP + E
    return key, {'no-slip': noslip, 'no-slip-cost': slipfree, 'no-disc': nodisc}


def slippery(V):
    g = V['g']
    a, b, c = (V[k] / 100 for k in ('ai', 'bi', 'ci'))
    key = score([(R(8, 10), a), (R(1, 10), b), (R(1, 10), c)], g)
    k2, wr = slip_parts(a, b + c, g)
    assert k2 == key
    assert V['sd'] == {'R': 'up and down', 'L': 'up and down', 'U': 'left and right', 'D': 'left and right'}[V['m']]
    return key, wr


def end_parts(a_end, b, c, g):
    """Moving into an end cell worth a_end (+1 or -1 reward): it pays a_end - 0.04 at once, undiscounted, and the cell is
    worth 0 afterwards; the two slips land in ordinary cells b and c."""
    ahead = R(8, 10) * (a_end + STEP)                         # reward now, nothing after: the episode ends
    slips = score([(R(1, 10), b), (R(1, 10), c)], g)
    key = ahead + slips
    disc_end = R(8, 10) * (STEP + g * a_end) + slips         # the end cell's reward wrongly discounted
    return key, {'disc-end': disc_end, 'no-slip': a_end + STEP}


def end_cell(V):
    g = V['g']
    b, c = V['bi'] / 100, V['ci'] / 100
    assert V['et'] == ('the +1 end cell' if V['ev'] == 1 else 'the \u22121 pit')
    assert V['sd'] == {'R': 'up and down', 'L': 'up and down', 'U': 'left and right', 'D': 'left and right'}[V['m']]
    return end_parts(V['ev'], b, c, g)


def policy(V):
    r, vb, vc, p, g = V['r'], V['vb'], V['vc'], V['p'], V['g']
    key = score([(p, vb), (1 - p, vc)], g, step=r)
    E = p * vb + (1 - p) * vc
    return key, {'no-disc': r + E, 'no-reward': g * E, 'gamma-reward': g * (r + E)}


def dice_parts(g, v):
    rolls = range(1, 7)
    key = R(sum(max(x, g * v) for x in rolls), 6)
    undisc = R(sum(max(x, v) for x in rolls), 6)
    wr = {'seven-numbers': (sum(rolls) + g * v) / 7}
    if abs(undisc - key) > R(15, 10000):
        wr['undiscounted'] = undisc
    return key, wr


def dice(V):
    g, v = V['g'], V['v']
    assert g * v != int(g * v)
    key, wr = dice_parts(g, v)
    assert abs(round(float(key), 3) - float(key)) < 0.00049
    return key, wr


def put_parts(ex, vu, vd, df):
    hold = df * (R(1, 2) * vu + R(1, 2) * vd)
    mean = R(1, 2) * (vu + vd)
    key = max(ex, hold)
    wr = {'down': vd}
    if ex > hold:
        wr['hold'] = hold
    if hold > ex:
        wr['exercise'] = ex
    if mean > ex:
        wr['undiscounted'] = mean
    return key, wr


def put(V):
    K, ex, df = V['k'], V['ex'], V['df']
    S = K - ex                                   # the stock price the prompt shows
    vd = (100 * ex + V['dvc']) / 100
    vu = vd - V['up'] / 100
    assert vu >= 0 and vd > K - S                # a put after a fall is worth more than exercising here
    key, wr = put_parts(K - S, vu, vd, df)
    assert abs(round(float(key), 2) - float(key)) < 0.0049
    return key, wr


def sweeps(V):
    g, c, eps = V['g'], V['c'], V['eps']
    k = 0
    while c * g ** k >= eps:
        k += 1
    wr = {'rounded-down': k - 1}
    m = int(V['m'])
    assert sp.Integer(10) ** -m == eps
    if m not in (k, k - 1):
        wr['decimal-places'] = m
    return k, wr


def separated(key, wr, band):
    vals = sorted([key] + list(wr.values()))
    return all(b - a > band for a, b in zip(vals, vals[1:]))


def exhaustive():
    G3 = (R(8, 10), R(9, 10), R(95, 100))
    for g in G3:
        for M in range(-40, 96):
            if M == 0:
                continue
            key, wr = det_parts(R(M, 100), g)
            assert separated(key, wr, R(2, 10000)), (g, M)
        for a in range(-40, 96):
            if a == 0:
                continue
            for s in range(-80, 191):
                key, wr = slip_parts(R(a, 100), R(s, 100), g)
                if 2 * a == s or any(abs(x - y) <= R(5, 10000) for x, y in
                                     [(wr['no-disc'], key), (wr['no-slip'], wr['no-slip-cost']),
                                      (wr['no-disc'], wr['no-slip-cost']), (wr['no-disc'], wr['no-slip'])]):
                    continue                     # rejected by the family's where
                assert separated(key, wr, R(2, 10000)), (g, a, s)
    vs = [R(x) for x in ('3.5', '3.6', '3.8', '3.9', '4', '4.075', '4.1', '4.2', '4.25', '4.3', '4.334', '4.4', '4.45', '4.5',
                         '4.6', '4.75', '4.8', '5', '5.1', '5.2', '5.4', '5.5')]
    kept = 0
    for g in (R(8, 10), R(85, 100), R(9, 10), R(95, 100)):
        for v in vs:
            if g * v == int(g * v):
                continue
            key, wr = dice_parts(g, v)
            if abs(round(float(key), 3) - float(key)) >= 0.00049:
                continue
            kept += 1
            assert separated(key, wr, R(1, 1000))
    assert kept >= 60, kept
    for ex in range(2, 16):
        for dvc in range(50, 801, 10):
            for up in range(100, 1201, 10):
                vd = R(100 * ex + dvc, 100)
                vu = vd - R(up, 100)
                if vu < 0:
                    continue
                if not up <= 2 * dvc:
                    continue                     # the family's where: a fall no deeper than twice the gap to exercise
                for df in (R(98, 100), R(99, 100), R(995, 1000)):
                    hold, mean = df * (vu + vd) / 2, (vu + vd) / 2
                    if not (abs(ex - hold) > R(3, 100) and abs(mean - ex) > R(3, 100) and mean - hold > R(15, 1000)
                            and abs(vd - ex) > R(3, 100)):
                        continue
                    key, wr = put_parts(ex, vu, vd, df)
                    assert separated(key, wr, R(1, 100)), (ex, dvc, up, df)
    for g in G3:
        for ev in (1, -1):
            for bi in range(-40, 96):
                for ci in range(-40, 96):
                    if 0 in (bi, ci):
                        continue
                    key, wr = end_parts(R(ev), R(bi, 100), R(ci, 100), g)
                    if any(abs(x - key) <= R(5, 10000) for x in wr.values()) or abs(wr['disc-end'] - wr['no-slip']) <= R(5, 10000):
                        continue                 # rejected by the family's where
                    assert separated(key, wr, R(2, 10000)), (g, ev, bi, ci)
                    assert abs(wr['disc-end'] - key) == R(8, 10) * (1 - g)       # the discount on a +-1 end reward
    for g in (R(5, 10), R(6, 10), R(8, 10), R(9, 10), R(95, 100)):
        for c in (1, 2, 4, 5, 10):
            for m in (2, 3, 4, 6):
                key, wr = sweeps({'g': g, 'c': c, 'eps': sp.Integer(10) ** -m, 'm': m})
                assert c * g ** (key - 1) > sp.Integer(10) ** -m      # never an exact hit, so the float floor is safe
                assert key not in wr.values() and len(set(wr.values())) == len(wr)


# The lesson's own anchors, recomputed.
assert score([(1, R(5914, 10000))], R(9, 10)) == R(49226, 100000)                  # quiz 0: 0.4923
assert R(8, 10) * (1 + STEP) + score([(R(2, 10), 0)], R(9, 10)) == R(76, 100)              # screen 2: 0.76
assert end_parts(R(1), R(0), R(0), R(9, 10))[0] == R(76, 100)                    # the +1 entry undiscounted, two zero slips
assert dice_parts(R(9, 10), R(7, 2))[0] == R(4075, 1000)                         # screen 5: 4.075
assert put_parts(8, R(41, 10), R(118, 10), R(99, 100))[0] == 8                     # screen 10: £8
assert sweeps({'g': R(1, 2), 'c': 2, 'eps': R(1, 1000), 'm': 3})[0] == 11          # quiz 1: 11 sweeps
exhaustive()

S = 'fluency-l7-value-iteration'
ck = Checker('rl')
ck.add(S, 'deterministic-backup', deterministic)
ck.add(S, 'slippery-backup', slippery)
ck.add(S, 'end-cell-move', end_cell)
ck.add(S, 'policy-backup', policy)
ck.add(S, 'dice-sweep', dice)
ck.add(S, 'american-put', put)
ck.add(S, 'sweeps-bound', sweeps)
ck.run()
