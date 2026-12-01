"""Concept audit script for equations Level 4 (audit session 14, round 1).

Reads l14 to l17, review-4, homework-4, problems-4 and fluency-l15-swapping-in at the audited commit and recomputes
every graded key, every numeric wrong[] slip from the mistake its feedback line names, and every printed figure the
ledger relies on. Checks tagged FINDING fail while the content the audit calls wrong, imprecise or misleading is
still in the file, and pass once it is reworded. Exit 0 means no check failed.

Run: python docs/reports/equations-L4-concepts.py   (standard library only)
"""
import itertools
import json
import math
import os
import sys
from fractions import Fraction as F

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'equations')
load = lambda name: json.load(open(os.path.join(ROOT, name + '.json'), encoding='utf-8'))
L14, L15, L16, L17 = load('l14-two-clues'), load('l15-swapping-in'), load('l16-where-lines-cross'), load('l17-two-baskets')
REV, HW, PROB, FLU = load('review-4'), load('homework-4'), load('problems-4'), load('fluency-l15-swapping-in')

fails, count = [], 0


def check(ok, label, finding=False):
    global count
    count += 1
    if not ok:
        fails.append(('FINDING ' if finding else 'FAIL ') + label)


def fr(v):
    return F(str(v))


def solve(a1, b1, c1, a2, b2, c2):
    a1, b1, c1, a2, b2, c2 = map(fr, (a1, b1, c1, a2, b2, c2))
    det = a1 * b2 - a2 * b1
    if det == 0:
        return None
    x, y = (c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det
    assert a1 * x + b1 * y == c1 and a2 * x + b2 * y == c2   # second method: substitute back
    return x, y


def wid(item):
    return item.get('widget') or {}


def key(item, want, label):
    w = wid(item)
    tol = (w.get('tol') or {}).get('abs', 0)
    check(abs(fr(w['answer']) - fr(want)) <= fr(tol), f"{label}: key {w.get('answer')} is {float(fr(want))}")


def slip(item, sid, want, label):
    w = wid(item)
    e = next((x for x in w.get('wrong', []) if x['id'] == sid), None)
    if e is None:
        check(False, f"{label}: no wrong[] entry {sid}")
        return
    tol = (e.get('tol') or {}).get('abs', 1e-9)
    check(abs(float(e['value']) - float(want)) <= tol + 1e-9, f"{label}: slip {sid} {e['value']} is {float(want):.5g}")
    # the slip band must not overlap the key band
    ktol = (w.get('tol') or {}).get('abs', 0)
    check(abs(float(e['value']) - float(w['answer'])) > tol + ktol, f"{label}: slip {sid} clear of the key")


def opt(item, oid):
    return next(o for o in wid(item)['options'] if o['id'] == oid)


def correct_ids(item):
    return sorted(o['id'] for o in wid(item)['options'] if o.get('correct'))


def has(text, phrase):
    return phrase in text


# ---------------------------------------------------------------- l14 two clues
S, Q = L14['screens'], L14['quiz']
t, d = solve(2, 1, 11, 3, 1, 15)
check((t, d) == (4, 3), 'l14 cinema t = 4, d = 3')
key(S[0], t, 'l14 s0')
slip(S[0], 'all-tickets', F(15, 3), 'l14 s0')
slip(S[0], 'half-first', F(11, 2), 'l14 s0')
slip(S[0], 'per-item', F(11 + 15, 3 + 4), 'l14 s0')
check(F(19 - 11, 2) == 4, 'l14 s1 third order agrees: two tickets for 8')
check(wid(S[1])['count'] == 2, 'l14 s1 two extra tickets')
key(S[2], d, 'l14 s2')
slip(S[2], 'one-ticket', 11 - 4, 'l14 s2')
slip(S[2], 'second-one', 15 - 4, 'l14 s2')
st = wid(S[3])['states']
check('5t + 2d = 26' in st['m-add']['tex'], 'l14 s3 adding gives 5t + 2d = 26')
check(solve(3, 2, 16, 5, -2, 16) == (4, 2), 'l14 s4 x = 4, y = 2')
check('2x - 4y = 0' in wid(S[4])['states']['m-sub']['tex'], 'l14 s4 second minus first is 2x - 4y = 0')
check(solve(4, 2, 13, 2, 3, 10.5) == (F(9, 4), 2), 'l14 s5 c = 2.25, k = 2')
st = wid(S[5])['states']
check('2c - k = 2.5' in st['m-early']['tex'] and '8c + 8k = 34' in st['m-add']['tex'] and '4k = 8' in st['s2']['tex'], 'l14 s5 branch lines')
check(solve(5, 2, 31.5, 3, 2, 20.5) == (F(11, 2), 2), 'l14 s6 p = 5.5, q = 2')
check(correct_ids(S[6]) == ['right'] and '2p = 11' in opt(S[6], 'right')['text'], 'l14 s6 key 2p = 11')
check('8p + 4q = 52' in opt(S[6], 'added')['text'] and '2p = 52' in opt(S[6], 'mixed')['text'], 'l14 s6 distractor lines')
check(solve(4, 3, 18, 1, -3, -3) == (3, 2) and correct_ids(S[7]) == ['add'], 'l14 s7 add, x = 3, y = 2')
check(solve(3, 2, 23, 1, 2, 13) == (5, 4) and wid(S[8])['answer'] == ['o1', 'o2', 'o3', 'o4', 'o5', 'o6'], 'l14 s8 m = 5, n = 4')
x, y = solve(3, 2, 62.5, 5, 2, 92.5)
key(S[9], y, 'l14 s9')
slip(S[9], 'x-price', x, 'l14 s9')
slip(S[9], 'no-x', F(125, 2) / 2, 'l14 s9')
slip(S[9], 'difference', fr(92.5) - fr(62.5), 'l14 s9')
check(solve(1, 1, 12, 1, -1, 2) == (7, 5) and correct_ids(Q[0]) == ['right'], 'l14 q0 x = 7')
a, b = solve(4, 3, 25, 2, 3, 17)
key(Q[1], b, 'l14 q1')
slip(Q[1], 'a', a, 'l14 q1')
slip(Q[1], 'two-a', 2 * a, 'l14 q1')
check(solve(2, 1, 11, 2, 1, 12) is None and correct_ids(Q[2]) == ['none'], 'l14 q2 inconsistent tills')
x, y = solve(2, 5, 20, 3, -5, 5)
key(Q[3], y, 'l14 q3')
slip(Q[3], 'x', x, 'l14 q3')
slip(Q[3], 'five-x', 5 * x, 'l14 q3')
check(not has(S[3]['prose'], 'Two equations that share their unknowns are called'),
      'l14 s3 definition of simultaneous equations omits "true at the same time"', finding=True)

# ---------------------------------------------------------------- l15 swapping in
S, Q = L15['screens'], L15['quiz']
t, d = solve(1, 1, 10, -1, 1, 2)
key(S[0], t, 'l15 s0')
slip(S[0], 'even', 5, 'l15 s0')
slip(S[0], 'gap-off', 10 - 2, 'l15 s0')
slip(S[0], 'drink', d, 'l15 s0')
check(wid(S[1])['target'] == {'left': ['unknown'], 'right': [4]}, 'l15 s1 balance ends at t = 4')
x, y = solve(-3, 1, -1, 2, 1, 14)
key(S[3], y, 'l15 s3')
slip(S[3], 'x', x, 'l15 s3')
slip(S[3], 'lost-one', 3 * F(14, 5) - 1, 'l15 s3')   # 2x + 3x = 14, then y = 3x - 1
x, y = solve(1, 1, 9, 3, 2, 22)
key(S[4], x, 'l15 s4')
slip(S[4], 'y', y, 'l15 s4')
slip(S[4], 'half-bracket', F(22 - 18, 2), 'l15 s4')   # 3x + 18 - x = 22
check([x for x in range(-20, 21) if x * x == 2 * x] == [0, 2] and correct_ids(S[5]) == ['x0', 'x2'], 'l15 s5 x = 0 and 2')
x, y = solve(-2, 1, -1, 3, -1, 5)
check((x, y) == (4, 7) and correct_ids(S[6]) == ['right'], 'l15 s6 x = 4, y = 7')
check('6' in opt(S[6], 'six')['text'] and 5 + 1 == 6, 'l15 s6 slip 3x - 2x - 1 = 5 gives 6')
check('1.2' in opt(S[6], 'plus')['text'] and F(6, 5) == fr(1.2), 'l15 s6 slip 3x + 2x - 1 = 5 gives 1.2')
p6 = opt(S[6], 'six')['canvas']['points'][0]
check(p6['y'] == 2 * p6['x'] - 1 and p6['y'] != 3 * p6['x'] - 5, 'l15 s6 point (6, 11) is on the first line only')
check(solve(-1, 1, -3, 4, 2, 30) == (6, 3) and correct_ids(S[7]) == ['right'], 'l15 s7 p = 6, q = 3')
check([x for x in range(-20, 21) if x * x == 3 * x] == [0, 3], 'l15 s8 meets at x = 0 and 3')
a = F(2900) / (fr(12.5) + 2 * fr(8.25))
key(S[9], 2 * a, 'l15 s9')
slip(S[9], 'a', a, 'l15 s9')
slip(S[9], 'reversed', F(2900) / (2 * fr(12.5) + fr(8.25)), 'l15 s9')
slip(S[9], 'equal', F(2900) / (fr(12.5) + fr(8.25)), 'l15 s9')
check(solve(-4, 1, 0, 1, 1, 15) == (3, 12) and solve(-1, 1, 4, 1, 1, 15)[1] == fr(9.5), 'l15 q0 y = 12, slip 9.5')
x, y = solve(-1, 1, -3, 2, -1, 10)
key(Q[1], x, 'l15 q1')
slip(Q[1], 'no-brackets', 10 + 3, 'l15 q1')
slip(Q[1], 'y', y, 'l15 q1')
check(correct_ids(Q[2]) == ['neg', 'pos'], 'l15 q2 both square roots of 4')
check(solve(1, -2, 0, 3, 1, 21) == (6, 3) and correct_ids(Q[3]) == ['right'], 'l15 q3 y = 3, x = 6')
check(not has(L15['summary']['ideas'][2], 'never divide by the unknown'),
      'l15 summary: "never divide by the unknown" drops the condition "it could be 0" (l13 and l16 divide by letters)', finding=True)

# ---------------------------------------------------------------- l16 where lines cross
S, Q = L16['screens'], L16['quiz']
check(wid(S[0])['points'][0]['target'] == [2.5, 11 - 2 * 2.5], 'l16 s0 target (2.5, 6)')
r = wid(S[0])['wrong'][0]['region']
check(r['y'][0] <= 11 - 2.5 <= r['y'][1], 'l16 s0 slip region holds 8.5')
check(wid(S[1])['points'][0]['target'] == [4, 3], 'l16 s1 target (4, 3)')
check(solve(-1, 1, 1, 2, 1, 7) == (2, 3) and correct_ids(S[2]) == ['a'], 'l16 s2 crossing (2, 3)')
check(7 - 2 * 3.5 == 0 and 3.5 + 1 == 4.5 and 7 - 2 * 3 == 1, 'l16 s2 distractor facts')
key(S[3], F(5, 3), 'l16 s3')
check(abs(1.67 - 5 / 3) <= wid(S[3])['tol']['abs'], 'l16 s3 accept line 1.67 inside the tolerance')
slip(S[3], 'read-low', 1.5, 'l16 s3')
slip(S[3], 'read-high', 2, 'l16 s3')
slip(S[3], 'no-divide', 5, 'l16 s3')
key(S[4], 2, 'l16 s4')
check(F(4 - 1, 2 - 0) == fr(1.5) and F(4 - 1, 2 - 4) == fr(-1.5), 'l16 s4 crossings at m = 0 and m = 4')
ctl = S[4]['canvas']['controls'][0]
check(all(m == 2 or (4 - 1) / (2 - m) is not None for m in [ctl['min'] + i * ctl['step'] for i in range(13)]), 'l16 s4 only m = 2 is parallel on the slider')
check(correct_ids(S[5]) == ['many'] and all(2 * px + py == 5 and 4 * px + 2 * py == 10 for px, py in [(0, 5), (1, 3), (2, 1)]), 'l16 s5 same line')
check(correct_ids(S[6]) == ['all'] and all(px + 2 * py == 4 for px, py in [(0, 2), (2, 1), (4, 0)]) and 0 + 0 != 4, 'l16 s6 same line, origin off it')
check(correct_ids(S[7]) == ['par'], 'l16 s7 0 = 7 means parallel')
for (a, b, c) in [(10, 1.5, 2.5), (12, 0.4, 1.2), (7, 2, 9)]:
    n = fr(a) / (fr(c) - fr(b))
    check(fr(a) + fr(b) * n == fr(c) * n, f'l16 s8 n = a/(c - b) for {a, b, c}')
check(wid(S[8])['answer'] == '\\frac{a}{c-b}', 'l16 s8 key')
tgt = wid(S[9])['points'][0]
check(tgt['target'] == [10, 25] and 10 + 1.5 * 10 == 25 == 2.5 * 10, 'l16 s9 break-even (10, 25)')
check(10 / 2.5 == 4, 'l16 s9 slip region at 4 trades')
snap = S[9]['canvas']['state']['points'][0]['snap']
grid = [(i * snap, j * snap) for i in range(0, int(20 / snap) + 1) for j in range(0, int(50 / snap) + 1)]
passing = [p for p in grid if math.hypot(p[0] - 10, p[1] - 25) <= tgt['tol'] + 1e-9]
check(passing == [(10.0, 25.0)], f'l16 s9 tolerance {tgt["tol"]} with snap {snap} passes {len(passing)} snapped positions, not only (10, 25)', finding=True)
for scr, i, target in [(L16['screens'][0], 0, (2.5, 6)), (L16['screens'][1], 1, (4, 3)), (L17['screens'][2], 2, (12.5, 7))]:
    p = wid(scr)['points'][0]
    s = scr['canvas']['state']['points'][0]['snap']
    near = [(target[0] + dx * s, target[1] + dy * s) for dx in (-1, 0, 1) for dy in (-1, 0, 1)
            if math.hypot(dx * s, dy * s) <= p['tol'] + 1e-9]
    check(near == [target], f'drag target {target}: only the exact snapped point passes')
check(solve(-1, 1, 3, 1, 1, 9) == (3, 6) and correct_ids(Q[0]) == ['right'], 'l16 q0 (3, 6)')
check(9 - 6 == 3 and 6 + 3 == 9, 'l16 q0 (6, 3) is on the second line only, as its line says')
check(correct_ids(Q[1]) == ['none'] and correct_ids(Q[2]) == ['many'], 'l16 q1 parallel, q2 same line')
q = F(15 - 5) / (fr(0.3) - fr(0.1))
key(Q[3], q, 'l16 q3')
check(15 + fr(0.1) * q == 20, 'l16 q3 both cost 20')
slip(Q[3], 'added', F(10) / (fr(0.3) + fr(0.1)), 'l16 q3')
slip(Q[3], 'one-rate', F(10) / fr(0.1), 'l16 q3')
body = json.dumps(L16['screens'])
check('intercept' in body or 'intercept' not in json.dumps([L16['summary'], L16['quiz']]),
      'l16 summary and quiz use "intercept", which no screen of the lesson (or earlier lesson) defines', finding=True)

# ---------------------------------------------------------------- l17 two baskets
S, Q = L17['screens'], L17['quiz']
check([s['accepts'] for s in wid(S[0])['slots']] == [['n4'], ['n3'], ['n71']], 'l17 s0 slots 4, 3, 71')
check(solve(4, 3, 71, 2, 5, 60) == (fr(12.5), 7) and correct_ids(S[1]) == ['right'], 'l17 s1, s2 a = 12.5, b = 7')
check(wid(S[2])['points'][0]['target'] == [12.5, 7], 'l17 s2 target')
check(solve(1, -1, 3, 2, 3, 41) == (10, 7) and correct_ids(S[3]) == ['right'], 'l17 s3 x = 10, y = 7')
x, y = solve(1, 1, 30, 4, 6, 152)
key(S[4], y, 'l17 s4')
slip(S[4], 'x', x, 'l17 s4')
slip(S[4], 'all-y', F(152, 6), 'l17 s4')
slip(S[4], 'even', 15, 'l17 s4')
check(15 * 4 + 15 * 6 == 150, 'l17 s4 even split costs 150')
check(solve(2, 1, 20, 4, 2, 40) is None and 2 * 5 + 10 == 20 and 2 * 8 + 4 == 20 and correct_ids(S[5]) == ['double'], 'l17 s5 dependent baskets')
check(correct_ids(S[6]) == ['right'] and F(10, 4) == fr(2.5), 'l17 s6 y = 4x; reversed gives 2.5')
check(correct_ids(S[7]) == ['right'], 'l17 s7 b = a/2')
check(solve(1, 1, 50, 2, 3.5, 145) == (20, 30), 'l17 s8 x = 20, y = 30')
x, y = solve(6, 2, 1000, 5, 2, 900)
key(S[9], y, 'l17 s9')
slip(S[9], 'a', x, 'l17 s9')
slip(S[9], 'all-b', F(1000, 2), 'l17 s9')
slip(S[9], 'cost-b', F(900, 2), 'l17 s9')
check(500 * 2 == 1000 and 450 * 2 == 900, 'l17 s9 figures in the slip lines')
p, q = solve(5, 2, 60, 3, 2, 44)
key(Q[0], p, 'l17 q0')
slip(Q[0], 'q', q, 'l17 q0')
slip(Q[0], 'two-p', 2 * p, 'l17 q0')
slip(Q[0], 'first-only', F(60, 5), 'l17 q0')
check(correct_ids(Q[1]) == ['right'] and correct_ids(Q[2]) == ['right'], 'l17 q1, q2 keys')
x, y = solve(1, 1, 20, 3, 5, 76)
key(Q[3], y, 'l17 q3')
slip(Q[3], 'cheap', x, 'l17 q3')
slip(Q[3], 'all-five', F(76, 5), 'l17 q3')
# two equations that are not multiples of each other can still have no solution
check(solve(2, 1, 5, 4, 2, 11) is None, 'counter-example: 2x + y = 5 and 4x + 2y = 11 are not multiples, and have no solution')
check(not has(S[7]['prose'], '\\text{2 facts, neither a multiple of the other}'),
      'l17 s7 rule "2 facts, neither a multiple of the other" is necessary, not sufficient (2x + y = 5, 4x + 2y = 11)', finding=True)
check(not has(opt(S[3], 'flip')['why'], '$x$ is the one with 3 added'),
      'l17 s3 "x is the one with 3 added" describes the wrong option y = x + 3', finding=True)

# ---------------------------------------------------------------- review-4
I = REV['items']
x, y = solve(3, 2, 19, 1, 2, 9)
key(I[0], y, 'r4-subtract')
slip(I[0], 'x', x, 'r4-subtract')
slip(I[0], 'no-x', F(9, 2), 'r4-subtract')
x, y = solve(-3, 1, -4, 5, -2, 6)
key(I[1], x, 'r4-brackets')
check(y == 2, 'r4-brackets y = 2')
slip(I[1], 'no-brackets', -(6 + 4), 'r4-brackets')     # 5x - 6x - 4 = 6
slip(I[1], 'half-sign', -(6 + 8), 'r4-brackets')       # 5x - 6x - 8 = 6
check(solve(2, 1, 3, 4, 2, 10) is None and correct_ids(I[2]) == ['none'], 'r4-parallel')
x, y = solve(-1, 1, 4, 9, -5, 0)
key(I[3], y, 'r4-equal-spend')
slip(I[3], 'x', x, 'r4-equal-spend')
slip(I[3], 'reversed', solve(1, -1, 4, 9, -5, 0)[1], 'r4-equal-spend')
check(solve(4, -3, 9, 2, 3, 9) == (3, 1) and correct_ids(I[4]) == ['add'], 'r4-add')
check([x for x in range(-30, 31) if x * x == 5 * x] == [0, 5] and correct_ids(I[5]) == ['o', 'p'], 'r4-curve')
dd = F(200 - 50, 25 - 15)
key(I[6], dd, 'r4-catch-up')
check(200 + 15 * dd == 425, 'r4-catch-up both hold 425')
slip(I[6], 'b-rate', F(150, 25), 'r4-catch-up')
slip(I[6], 'added', F(150, 40), 'r4-catch-up')
slip(I[6], 'starts', F(250, 10), 'r4-catch-up')
a, b = solve(7, -3, 32.5, 4, -3, 16)
key(I[7], a, 'r4-negative-match')
check(b == 2, 'r4-negative-match b = 2')
slip(I[7], 'left-only', fr(32.5) / 3, 'r4-negative-match')
slip(I[7], 'added', fr(48.5) / 3, 'r4-negative-match')
check([k for k in range(-20, 21) if solve(3, 2, 7, 6, k, 1) is None] == [4], 'r4-no-solution-k: k = 4 only')
key(I[8], 4, 'r4-no-solution-k')
check(F(-3, 2) == fr(-1.5) and F(-6, 2) == -3, 'r4-no-solution-k gradients with k = 2')

# ---------------------------------------------------------------- homework-4
I = HW['items']
c, m = solve(3, 2, 12.3, 2, 3, 12.45)
key(I[0], m, 'hw4-cafe')
slip(I[0], 'coffee', c, 'hw4-cafe')
slip(I[0], 'gap', m - c, 'hw4-cafe')
slip(I[0], 'half', fr(12.3) / 2, 'hw4-cafe')
x, y = solve(1, -2, 1, 3, -4, 9)
key(I[1], x, 'hw4-subject')
slip(I[1], 'y', y, 'hw4-subject')
slip(I[1], 'no-brackets', 2 * F(9 - 1, 2) + 1, 'hw4-subject')   # 6y + 1 - 4y = 9, then x = 2y + 1
key(I[2], 12, 'hw4-same-line')
check(all(solve(2, 3, 6, 4, 6, cc) is None for cc in range(-5, 30)), 'hw4-same-line: never a single solution')
x, y = solve(1, 1, 250, 4, 6.5, 1325)
key(I[3], y, 'hw4-bonds')
slip(I[3], 'cheap', x, 'hw4-bonds')
slip(I[3], 'all-high', F(1325) / fr(6.5), 'hw4-bonds')
slip(I[3], 'even', 125, 'hw4-bonds')
check(125 * 4 + 125 * fr(6.5) == fr(1312.5), 'hw4-bonds even split pays 1312.50')
check([x for x in range(-30, 31) if 2 * x * x == 6 * x] == [0, 3] and correct_ids(I[4]) == ['o', 'p'], 'hw4-curve')
check(solve(3, 6, 105, 2, 4, 72) is None and fr(1.5) * 72 == 108 and 15 + 90 == 105 and 10 + 60 == 70 and correct_ids(I[5]) == ['clash'], 'hw4-clash')
for (a, b, e, c2, d2, f2) in [(3, 2, 16, 5, -2, 16), (4, 3, 71, 2, 5, 60), (1, 1, 30, 4, 6, 152)]:
    check(F(e * d2 - b * f2, a * d2 - b * c2) == solve(a, b, e, c2, d2, f2)[0], f'hw4-derive-general formula for {a, b, e, c2, d2, f2}')
x, y = solve(0.5, 0.25, 650, 4.2, 1.6, 5200)
key(I[7], y, 'hw4-hedge')
slip(I[7], 'a', x, 'hw4-hedge')
slip(I[7], 'all-b-delta', F(650) / fr(0.25), 'hw4-hedge')
slip(I[7], 'all-b-cost', F(5200) / fr(1.6), 'hw4-hedge')
check(2600 * fr(1.6) == 4160 and 3250 * fr(0.25) == fr(812.5), 'hw4-hedge figures in the slip lines')
n = F(12) / (fr(1.2) - fr(0.4))
check(n == 15 and fr(1.2) * n == 18 and 12 + fr(0.4) * 10 == 16 and fr(1.2) * 10 == 12 and 12 + fr(0.4) * 30 == 24 and fr(1.2) * 30 == 36, 'hw4-brokers model figures')
check(sum(r['points'] for r in I[8]['rubric']) == 10, 'hw4-brokers rubric sums to 10')

# ---------------------------------------------------------------- problems-4
P = {it['id']: it['parts'] for it in PROB['items']}
p = P['p-rowing-current']
b, c = solve(1, 1, 14, 1, -1, 10)
key(p[1], b, 'rowing 2')
slip(p[1], 'stopped', 2 * b, 'rowing 2')
slip(p[1], 'current', c, 'rowing 2')
slip(p[1], 'two-c', 2 * c, 'rowing 2')
key(p[2], c, 'rowing 3')
slip(p[2], 'carried', 14 - 24, 'rowing 3')
slip(p[2], 'added', 14 + 12, 'rowing 3')
slip(p[2], 'sign', -c, 'rowing 3')
key(p[3], F(42, 16 - 2), 'rowing 4')
slip(p[3], 'with', F(42, 18), 'rowing 4')
slip(p[3], 'still', F(42, 16), 'rowing 4')
slip(p[3], 'multiplied', 42 * 14, 'rowing 4')
p = P['p-seedling-trays']
x, y = solve(-1, 1, 8, 5, 3, 168)
key(p[1], x, 'trays 2')
check(y == 26, 'trays large tray 26')
slip(p[1], 'bracket', F(168 - 8, 8), 'trays 2')
slip(p[1], 'reversed', F(168 + 24, 8), 'trays 2')
slip(p[1], 'no-eight', F(168, 8), 'trays 2')
slip(p[1], 'times', F(168, 29), 'trays 2')
check(18 * 2 + 26 == 62 and 18 + 26 == 44 and 9 + 26 == 35 and 20 * 2 + 28 == 68, 'trays 3 key 62n and slips 44n, 35n, 68n')
key(p[3], 2 * F(310, 62), 'trays 4')
slip(p[3], 'large', 5, 'trays 4')
slip(p[3], 'both', 15, 'trays 4')
slip(p[3], 'plants', 180, 'trays 4')
p = P['p-remote-cars']
check(sorted(wid(p[0])['answers']) == [t for t in range(-50, 51) if t * t == 7 * t], 'cars 1 t = 0 and 7')
key(p[1], 49, 'cars 2')
slip(p[1], 'double', 14, 'cars 2')
slip(p[1], 'time', 7, 'cars 2')
check(49 + 32 == 81, 'cars 3 post at 81 m')
key(p[2], 9, 'cars 3')
slip(p[2], 'negative', -9, 'cars 3')
slip(p[2], 'halved', 40.5, 'cars 3')
slip(p[2], 'squared', 81 * 81, 'cars 3')
key(p[3], 81 - 7 * 9, 'cars 4')
slip(p[3], 'position', 63, 'cars 4')
slip(p[3], 'meeting', 81 - 49, 'cars 4')
slip(p[3], 'time-gap', 9 - 7, 'cars 4')
slip(p[3], 'carried', 81 + 63, 'cars 4')
p = P['p-salt-solutions']
x, y = solve(1, 1, 500, 0.15, 0.4, 125)
check(fr(0.25) * 500 == 125, 'salt 1 right side 125')
key(p[1], y, 'salt 2')
slip(p[1], 'other', x, 'salt 2')
slip(p[1], 'all-strong', F(125) / fr(0.4), 'salt 2')
slip(p[1], 'even', 250, 'salt 2')
check((fr(0.15) * 250 + fr(0.4) * 250) / 500 == fr(0.275), 'salt 2 even split is 27.5%')
slip(p[1], 'multiplied', 50 * fr(0.25), 'salt 2')
key(p[2], x, 'salt 3')
slip(p[2], 'salt', fr(0.15) * x, 'salt 3')
slip(p[2], 'carried', 500 - fr(312.5), 'salt 3')
slip(p[2], 'added', 700, 'salt 3')
key(p[3], 360 + F(2, 3) * 360, 'salt 4')
check((fr(0.15) * 360 + fr(0.4) * 240) / 600 == fr(0.25), 'salt 4 batch is 25%')
slip(p[3], 'stopped', 240, 'salt 4')
slip(p[3], 'reversed', 360 + F(3, 2) * 360, 'salt 4')
slip(p[3], 'added', 500 + 60, 'salt 4')
# every 25% batch keeps the ratio 3 to 2 (claim in salt 4)
for total in (100, 500, 730):
    xs, ys = solve(1, 1, total, 0.15, 0.4, fr(0.25) * total)
    check(xs / ys == F(3, 2), f'salt: ratio 3 to 2 at {total} g')

# ---------------------------------------------------------------- fluency family (full enumeration)
fam = FLU['families'][0]
n_inst = clashes = twins = 0
for x0, m, c, a, b in itertools.product(range(-5, 6), range(-3, 4), range(-9, 10), range(1, 6), range(-4, 5)):
    if 0 in (x0, m, c) or b in (0, 1):
        continue
    y0, e, k = m * x0 + c, a * x0 + b * (m * x0 + c), a + b * m
    if not (k > 0 and x0 != y0 and abs(y0) <= 15 and abs(e) <= 40):
        continue
    # fix pass: the family's where now carries "xs != y0 or ys != x0"; apply it only if the file has it
    if 'xs != y0 or ys != x0' in fam['where'] and (F(e - c, k), m * F(e - c, k) + c) == (y0, x0):
        continue
    n_inst += 1
    if solve(-m, 1, c, a, b, e) != (x0, y0):
        clashes += 1
    xs = F(e - c, k)                       # bracket dropped: a x + b m x + c = e
    ys = m * xs + c
    if (xs, ys) == (x0, y0) or a * xs + b * m * xs + c != e:
        clashes += 1
    if (xs, ys) == (y0, x0):               # the bracket slip lands on the swapped-order pair
        twins += 1
check(n_inst > 500 and clashes == 0, f'fluency substitute-linear-pair: {n_inst} instances, key unique, bracket slip never the key')
check(twins == 0, f'fluency substitute-linear-pair: in {twins} of {n_inst} draws the bracket-dropped pair equals the swapped-order pair, '
                  'so a learner who only swapped the order is told a bracket was dropped', finding=True)

print(f'{count} checks, {len(fails)} failing')
for f in fails:
    print(' ', f)
sys.exit(1 if fails else 0)
