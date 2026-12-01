#!/usr/bin/env python3
"""Concept audit, least-squares (topic 1.4), levels 1 to 3. Blind read on commit 71081a6.

Own helper code throughout. Every graded key, accept figure, slip value and printed figure is recomputed from the
item's own data, each code widget is run under CPython NumPy with a small copy of the page's test loop, and the one
empirical claim (R squared of a trend fitted to prices) gets a seeded Monte Carlo.

Exit 0 on correct content. A check that fails because the content is wrong stays failing: it is a finding, and its
label starts with the finding number of docs/reviews/audit-least-squares-1-3.md.
Run: <venv>/bin/python docs/reports/least-squares-L1-3-concepts.py
"""
import json, math, re, sys
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / 'app' / 'content' / 'courses' / 'least-squares'
load = lambda f: json.loads((C / (f + '.json')).read_text(encoding='utf8'))
L = {n: load(n) for n in ['l1-perpendicular', 'l2-four-subspaces', 'l3-orthonormal', 'l4-straightening',
     'l5-dropping-a-perpendicular', 'l6-projection-matrix', 'l7-error-perpendicular', 'l8-qr', 'l9-line-misses',
     'l10-normal-equations', 'l11-fitting-a-line', 'l12-beta-by-hand', 'review-1', 'review-2', 'review-3',
     'homework-1', 'homework-2', 'homework-3', 'problems-1', 'problems-2', 'problems-3', 'fluency-l11-fitting-a-line']}
SHORT = {k.split('-')[0] if k[0] == 'l' else k: k for k in L}
SHORT.update({'r1': 'review-1', 'r2': 'review-2', 'r3': 'review-3', 'h1': 'homework-1', 'h2': 'homework-2',
              'h3': 'homework-3', 'p1': 'problems-1', 'p2': 'problems-2', 'p3': 'problems-3'})

PASS, FAIL = [], []
def check(label, cond):
    (PASS if cond else FAIL).append(label)
    if not cond: print('FAIL', label)
close = lambda a, b, t=1e-9: abs(float(a) - float(b)) <= t

def node(ref):
    """'l3 s5' screen, 'l3 q2' quiz item, 'r1 i4' item, 'p2 i1p3' part."""
    f, loc = ref.split()
    d = L[SHORT[f]]
    m = re.fullmatch(r'([sqi])(\d+)(?:p(\d+))?', loc)
    o = {'s': d.get('screens'), 'q': d.get('quiz'), 'i': d.get('items')}[m.group(1)][int(m.group(2))]
    return o['parts'][int(m.group(3))] if m.group(3) else o
W = lambda ref: node(ref)['widget']

def num(ref, answer, wrong=None, tol=1e-9):
    """numeric widget: key and each slip value against my own figures (slips within the item's own printed rounding)."""
    w = W(ref)
    check(f'{ref} key {answer}', close(w['answer'], answer, max(tol, 5e-5)))
    got = {x['id']: x['value'] for x in w.get('wrong', [])}
    stol = {x['id']: x.get('tol', {}).get('abs', 0) + abs(x['value']) * x.get('tol', {}).get('rel', 0) for x in w.get('wrong', [])}
    for k, v in (wrong or {}).items():   # a slip printed to the item's rounding must still sit inside its own tolerance band
        check(f'{ref} slip {k} = {v}', k in got and close(got[k], v, max(6e-5, min(stol[k], 0.02 * abs(v) + 6e-5))))
    check(f'{ref} every slip recomputed', set(got) <= set(wrong or {}))
    # accept line against the item's own tolerance: the key itself must be accepted and no slip may be
    t = w.get('tol', {}); band = t.get('abs', 0) + abs(w['answer']) * t.get('rel', 0)
    for k, v in got.items():
        check(f'{ref} slip {k} lies outside the accept band', abs(v - w['answer']) > band)

def cells(ref):
    return [c['answer'] for r in W(ref)['rows'] for c in r if isinstance(c, dict) and c.get('edit')]
def tab(ref, answers, tol=5e-4):
    got = cells(ref)
    check(f'{ref} table {answers}', len(got) == len(answers) and all(close(a, b, tol) for a, b in zip(got, answers)))
def choice(ref, ids):
    got = sorted(o['id'] for o in W(ref)['options'] if o.get('correct'))
    check(f'{ref} keyed {ids}', got == sorted(ids if isinstance(ids, list) else [ids]))
def vec(s):
    s = s.replace('\\frac{', '(').replace('}{', ')/(').replace('}', ')')
    m = re.fullmatch(r'\s*[\(\[](.*)[\)\]]\s*', s)
    return [Fr(x.strip().replace('(', '').replace(')', '')) for x in m.group(1).split(',')]
def expr(ref, answer, wrong=None):
    w = W(ref)
    check(f'{ref} key {answer}', vec(w['answer']) == [Fr(str(a)) for a in answer])
    got = {x['id']: x['tex'] for x in w.get('wrong', [])}
    for k, v in (wrong or {}).items():
        check(f'{ref} slip {k} = {v}', k in got and vec(got[k]) == [Fr(str(a)) for a in v])
    check(f'{ref} every slip recomputed', set(got) <= set(wrong or {}))
order = lambda ref: check(f'{ref} order is the listed order', W(ref)['answer'] == [l['id'] for l in W(ref)['lines']])
A_ = lambda *rows: np.array(rows, dtype=float)
v_ = lambda *x: np.array(x, dtype=float)
proj = lambda a, b: (a @ b) / (a @ a) * a
def lsq(A, b): return np.linalg.solve(A.T @ A, A.T @ b)
def line(x, y):
    x, y = v_(*x), v_(*y); dx, dy = x - x.mean(), y - y.mean()
    b = (dx @ dy) / (dx @ dx); a = y.mean() - b * x.mean(); e = y - a - b * x
    return a, b, e, 1 - (e @ e) / (dy @ dy)
F = lambda x: Fr(str(x))

# ===================================================================== level 1
# l1
u, v, w = v_(2, 1), v_(-2, 4), v_(1, 3)
check('l1 s1 (-1,2) and (1,-2) orthogonal to u', u @ v_(-1, 2) == 0 and u @ v_(1, -2) == 0 and u @ v_(-2, -1) == -5 and u @ u == 5)
t = W('l1 s2'); check('l1 s2 target (-2,4) orthogonal', t['points'][0]['target'] == [-2, 4] and u @ v == 0)
check('l1 s2 slip regions: opposite gives -5, flip-one gives -3', u @ v_(-2, -1) == -5 and u @ v_(-2, 1) == -3)
num('l1 s3', (u + v) @ (u + v), {'length': 5, 'add-lengths': (math.sqrt(5) + math.sqrt(20)) ** 2})
num('l1 s4', (u + w) @ (u + w) - u @ u - w @ w, {'pythag': 0, 'once': u @ w})
a, b1, b2 = v_(1, 2, -1), v_(2, -1, 0), v_(1, 0, 1)
tab('l1 s5', [a @ b1, a @ b2, a @ (3 * b1 - 2 * b2)]); check('l1 s5 3b1-2b2', list(3 * b1 - 2 * b2) == [4, -3, -2])
choice('l1 s6', 'no'); choice('l1 s7', 'line'); order('l1 s8')
num('l1 s9', -(100000 * 1.2 - 60000 * 0.5) / 1.5, {'sign': 60000, 'no-beta': -90000, 'ignored-b': -120000 / 1.5})
choice('l1 q0', 'a'); check('l1 q0 dots', [v_(1, 2, 2) @ x for x in (v_(2, -1, 0), v_(-1, -2, -2), v_(2, 2, -1), v_(2, 0, 1))] == [0, -9, 4, 4])
choice('l1 q1', 'yes'); num('l1 q2', 13, {'subtract': 7, 'add': 17, 'square': 169})
m_, g_ = v_(1.2, 0.8, 1.0), v_(1, -1, 0)
choice('l1 q3', 'both')
check('l1 q3 exposures', close(m_ @ v_(1, 1, -2), 0) and g_ @ v_(1, 1, -2) == 0 and close(m_ @ v_(2, -3, 0), 0) and g_ @ v_(2, -3, 0) == 5
      and close(m_ @ v_(1, -1, 0), 0.4) and g_ @ v_(1, -1, 0) == 2 and close(m_ @ v_(1, 1, 2), 4) and g_ @ v_(1, 1, 2) == 0)
# finding 8: the explore lets v sit on the origin, where the dot product is 0 and the caption angle is "undefined"
cv = L['l1-perpendicular']['screens'][1]
p = cv['canvas']['params']; origin_ok = p['x'][0] <= 0 <= p['x'][1] and p['y'][0] <= 0 <= p['y'][1] and (0 / p['snap']) % 1 == 0
check('F8 l1 s1 feedback.correct "every place" holds at the origin too, or excludes it',
      not origin_ok or re.search(r'non-zero|except|other than', cv['feedback']['correct'] + cv['explain']['text']) is not None)

# l2
r = v_(1, 2)
choice('l2 s0', 'perp')
pts = {q['id']: v_(q['x'], q['y']) for q in L['l2-four-subspaces']['screens'][1]['canvas']['params']['points']}
check('l2 s1 nullspace points', sorted(k for k, q in pts.items() if r @ q == 0) == sorted(W('l2 s1')['answer']) and r @ pts['R'] == 10 and r @ pts['T'] == -3)
# finding 1: the vectors the T line says "would work" must solve x1 + 2 x2 = 0
tline = L['l2-four-subspaces']['screens'][1]['feedback']['byKey']['T']
cands = [v_(int(x), int(y)) for sent in tline.replace('−', '-').split('. ') if 'would work' in sent for x, y in re.findall(r'\((-?\d+), (-?\d+)\)', sent)]
check('F1 l2 s1 byKey.T: every vector it says "would work" is in N(A)', len(cands) > 0 and all(r @ q == 0 for q in cands))
A = A_([1, 1, 2], [0, 1, 3]); x = v_(1, -3, 1)
tab('l2 s2', [1, -3]); check('l2 s2 Ax = 0', not (A @ x).any())
choice('l2 s3', 'zero'); check('l2 s3 y = (3,8,21)', list(3 * A[0] + 5 * A[1]) == [3, 8, 21] and (3 * A[0] + 5 * A[1]) @ x == 0)
num('l2 s4', 5 - 2, {'used-m': 3 - 2, 'rank': 2, 'n': 5})
s5 = L['l2-four-subspaces']['screens'][5]; A2 = A_([1, 3], [2, 6])
check('l2 s5 target in N(A^T)', not (A2.T @ v_(*W('l2 s5')['points'][0]['target'])).any())
# finding 7: a wrong region the dragged head cannot reach (the vectors canvas clamps the head to params.x, params.y)
dom = s5['canvas']['params']
for wr in W('l2 s5')['wrong']:
    R = wr['region']
    check(f"F7 l2 s5 wrong region {wr['id']} lies inside the canvas domain" if wr['id'] == 'on-columns' else f"l2 s5 wrong region {wr['id']} reachable",
          R['x'][0] >= dom['x'][0] and R['x'][1] <= dom['x'][1] and R['y'][0] >= dom['y'][0] and R['y'][1] <= dom['y'][1])
check('l2 s5 row-null region holds a snapped point near x1 + 3 x2 = 0', abs(-2 + 3 * 0.5) <= 0.5)
choice('l2 s6', 'cant'); choice('l2 s7', 'cat'); order('l2 s8')
num('l2 s9', -(1.2 * 2 + 0.8 * 2) / 1.0, {'sign': 4, 'one-stock': -2.4})
choice('l2 q0', 'right'); choice('l2 q1', 'a'); num('l2 q2', 5, {'add': 7, 'square': 25}); choice('l2 q3', 'zero')
check('l2 q1 dots', [v_(1, 2, 3) @ q for q in (v_(3, 0, -1), v_(1, 2, 3), v_(2, -1, 1), v_(-1, -2, -3))] == [0, 14, 3, -14])
check('l2 rank facts', np.linalg.matrix_rank(A) == 2 and np.linalg.matrix_rank(A2) == 1)

# l3
q1, q2 = v_(0.6, 0.8), v_(-0.8, 0.6); Q = np.column_stack([q1, q2])
tab('l3 s1', [q1 @ q1, q1 @ q2, q2 @ q2]); tab('l3 s2', list(Q.T @ v_(5, 5)))
num('l3 s3', np.linalg.norm(Q @ v_(3, 4)), {'add': 7, 'no-root': 25}); check('l3 s3 Qx', np.allclose(Q @ v_(3, 4), [-1.4, 4.8]) and close(np.linalg.det(Q), 1))
mats = {'R': A_([0, -1], [1, 0]), 'P': A_([0, 0, 1], [1, 0, 0], [0, 1, 0]), 'S': A_([1, 1], [0, 1]), 'T': A_([2, 0], [0, .5])}
choice('l3 s4', sorted(k for k, M in mats.items() if np.allclose(M.T @ M, np.eye(len(M)))))
check('l3 s4 S and T have determinant 1', close(np.linalg.det(mats['S']), 1) and close(np.linalg.det(mats['T']), 1))
# finding 4: a reflection is orthogonal and is neither a rotation nor a permutation
Hh = np.eye(2) - 2 * np.outer(q1, q1)
check('reflection is orthogonal with det -1', np.allclose(Hh.T @ Hh, np.eye(2)) and close(np.linalg.det(Hh), -1))
check('F4 l3 s4 explain names reflections beside rotations and permutations', 'eflection' in L['l3-orthonormal']['screens'][4]['explain']['text'])
# finding 13: a dot product with a unit vector is at most |v|, so "do not shrink anything" is false as a reason
check('|q.v| <= |v| with strict inequality off the axis', abs(q1 @ v_(2, 1)) < np.linalg.norm(v_(2, 1)))
check('F13 l3 s0 option short: the reason does not say dot products with unit vectors never shrink',
      'do not shrink' not in [o for o in W('l3 s0')['options'] if o['id'] == 'short'][0]['why'])
Qt = np.column_stack([v_(1, 2, 2) / 3, v_(2, 1, -2) / 3])
num('l3 s5', (Qt @ Qt.T)[0, 0], {'identity': 1, 'one-column': 1 / 9}, tol=1e-3)
check('l3 s5 QQ^T printed', np.allclose(Qt @ Qt.T * 9, [[5, 4, -2], [4, 5, 2], [-2, 2, 8]]) and np.allclose(Qt.T @ Qt, np.eye(2)))
choice('l3 s6', 'two'); choice('l3 s7', 'qt'); order('l3 s8')
days = A_([2.2, 4.6], [-3.8, -3.4], [3.8, 3.4], [-2.2, -4.6]); f = days @ Q
tab('l3 s9', list(f[0])); check('l3 s9 f table and sums', np.allclose(f, [[5, 1], [-5, 1], [5, -1], [-5, -1]]) and close(f[:, 0] @ f[:, 1], 0)
      and close((days[:, 0] ** 2).sum(), 38.56) and close((days[:, 1] ** 2).sum(), 65.44))
ev = np.linalg.eigh(days.T @ days); check('l3 s9 q1 is the first principal direction', np.allclose(abs(ev[1][:, 1]), q1) and np.allclose(ev[0], [4, 100]))
num('l3 q0', q2 @ v_(2, -1), {'read-entry': -1, 'sign': 2.2, 'c1': q1 @ v_(2, -1)}); choice('l3 q1', 't'); choice('l3 q2', 'right'); choice('l3 q3', 'five')

# l4
a1, a2 = v_(3, 4), v_(2, 6)
check('l4 s0 slider 1.2 and tip slip', close(W('l4 s0')['answer'], (a2 @ a1) / (a1 @ a1)) and (a2 - a1) @ a1 == 5)
num('l4 s1', 1.2, {'one-length': 30 / 5, 'no-divide': 30, 'reversed': 30 / 40})
e2 = a2 - proj(a1, a2); check('l4 s2 target and regions', np.allclose(W('l4 s2')['points'][0]['target'], e2) and np.allclose(a2 - a1, [-1, 2]))
tab('l4 s3', [np.linalg.norm(e2), *(e2 / np.linalg.norm(e2))])
c1, c2, c3 = v_(1, 2, 2), v_(3, 3, 0), v_(5, 1, 1); g1 = c1 / 3; g2 = (c2 - (c2 @ g1) * g1); g2 /= np.linalg.norm(g2)
check('l4 s4 q2 printed', np.allclose(g2 * 3, [2, 1, -2]))
tab('l4 s4', [c3 @ g1, c3 @ g2, *(c3 - (c3 @ g1) * g1 - (c3 @ g2) * g2)])
choice('l4 s5', 'gs'); check('l4 s5 option vectors', np.allclose(c3 - proj(c1, c3) - proj(c2, c3), [1, -4, -1]) and v_(1, -4, -1) @ c1 == -9
      and np.allclose(c3 - proj(c1, c3), [4, -1, -1]) and v_(4, -1, -1) @ c2 == 9 and c3 @ c1 == 9)
d3 = v_(4, 5, 2); choice('l4 s6', 'zero'); check('l4 s6 figures', close(d3 @ g1, 6) and close(d3 @ g2, 3) and np.allclose(d3 - 6 * g1 - 3 * g2, 0) and close((d3 / np.linalg.norm(d3)) @ g1, 6 / math.sqrt(45)))
choice('l4 s7', 'len'); un = a2 / np.linalg.norm(a2); check('l4 s7 0.32', close(np.linalg.norm(un - (un @ (a1 / 5)) * a1 / 5), 2 / math.sqrt(40)))
order('l4 s8'); mm, vv = v_(2, -2, 1, -1), v_(2, 0, 1, -3)
num('l4 s9', (vv @ mm) / (mm @ mm), {'reversed': (vv @ mm) / (vv @ vv), 'no-divide': vv @ mm}); check('l4 s9 pure value', np.allclose(vv - 0.8 * mm, [0.4, 1.6, 0.2, -2.2]) and mm.sum() == 0 and vv.sum() == 0)
choice('l4 q0', 'right'); num('l4 q1', np.linalg.norm(v_(1, 7) - (v_(1, 7) @ q1) * q1), {'no-subtract': math.sqrt(50), 'dot': 6.2}); choice('l4 q2', 'zero'); choice('l4 q3', 'right')

# review-1, homework-1, problems-1
num('r1 i0', 10, {'sign': -10, 'drop': 6}); num('r1 i1', 3 - 2, {'used-n': 4 - 2, 'used-m': 3})
tab('r1 i2', list(A_([0.6, 0.8], [0.8, -0.6]).T @ v_(5, 0)))
b_ = v_(1, 2) - proj(v_(4, 3), v_(1, 2)); tab('r1 i3', list(b_ / np.linalg.norm(b_)))
choice('r1 i4', 'yes'); choice('r1 i5', 'right'); choice('r1 i6', ['qtq', 'len'])
check('r1 i5 dots', not (A_([1, 2, 1], [2, 4, 3]) @ v_(-2, 1, 0)).any() and list(A_([1, 2, 1], [2, 4, 3]) @ v_(-1, 0, 1)) == [0, 1])
m7, v7 = v_(1, -1, 2, -2), v_(3, 1, 0, -4); tab('r1 i7', [(v7 @ m7) / (m7 @ m7), *(v7 - m7)])
check('h1 i0 expression', W('h1 i0')['answer'] == 't^2+2t-3' and all((t_ * t_ - 3 + 2 * t_ == 0) == (t_ in (1, -3)) for t_ in range(-6, 7)))
choice('h1 i1', 'right'); tab('h1 i2', [-2, 1]); check('h1 i2 complement', v_(1, -2, 1) @ v_(1, 0, -1) == 0 and v_(1, -2, 1) @ v_(0, 1, 2) == 0)
order('h1 i3'); E = A_([1.0, 1.5, 0.5, 1.0], [0.5, -0.5, 1.0, 0]); tab('h1 i4', [-2, 2]); check('h1 i4 Et = 0', np.allclose(E @ v_(2, -2, -2, 2), 0))
Q3 = A_([1, 2, 2], [2, 1, -2], [2, -2, 1]) / 3; tab('h1 i5', list(Q3.T @ v_(0, 3, 3))); check('h1 i5 Q orthogonal', np.allclose(Q3.T @ Q3, np.eye(3)))
tab('h1 i6', list(np.linalg.solve(A_([1, -2], [2, 1]), v_(4, 3))))
Qh, Rh = np.linalg.qr(A_([2, 4, 5], [2, -2, -1], [1, 5, 1])); Qh = Qh * np.sign(np.diag(Rh))
tab('h1 i7', [Qh[0, 1], Qh[0, 2], Qh[1, 1], Qh[1, 2], Qh[2, 1], Qh[2, 2]], tol=2e-3)
mh, vh = v_(2, -2, 1, -1), v_(1, 1, 1, -3); md = L['homework-1']['items'][8]['model']; rr = vh - 0.4 * mh
check('h1 i8 model figures', close(vh @ mh, 4) and np.allclose(rr, [0.2, 1.8, 0.6, -2.6]) and close(rr @ rr, 10.4) and close(0.16 * 10 + rr @ rr, vh @ vh)
      and np.allclose(mh - vh / 3, [5 / 3, -7 / 3, 2 / 3, 0]) and '13\\%' in md and close((mh - vh / 3) @ vh, 0))
D = np.column_stack([v_(1, 2, 1), v_(1, 0, -1)])
expr('p1 i0p0', [1, -1, 1], {'sign': [1, 0, -1], 'b-sign': [1, 1, 1]}); check('p1 i0p0 y in N(A^T)', not (D.T @ v_(1, -1, 1)).any())
num('p1 i0p1', 2, {'sign': -2, 'added': 10, 'added-solved': -10})
expr('p1 i0p2', [3, 1], {'no-divide': [18, 2], 'sign-x2': [3, 3]}); check('p1 i0p2 plan', np.allclose(D @ v_(3, 1), [4, 6, 2]))
D3 = np.column_stack([D, v_(1, -1, 1)]); sol = np.linalg.solve(D3, v_(4, 6, 5))
expr('p1 i0p3', [F(x) for x in sol], {'kept-plan': [3, 1, 1], 'no-divide-y': [3.5, -0.5, 3], 'no-divide': [21, -1, 3], 'sign': [3.5, 0.5, 1]})
check('p1 i0p3 extra (0,0,3)', np.allclose(np.linalg.solve(D3, v_(0, 0, 3)), [0.5, -1.5, 1]))
Cc = A_([1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]); rcv = v_(5, -1, 3, 5)
expr('p1 i1p0', [1, -1, -1, 1], {'c2-itself': [1, -1, 1, -1], 'flipped': [-1, 1, 1, -1]}); check('p1 codes orthogonal', np.allclose(Cc @ Cc.T, 4 * np.eye(4)))
num('p1 i1p1', (rcv @ Cc[3]) / 4, {'no-divide': 8, 'by-length': 4})
expr('p1 i1p2', list(Cc @ rcv / 4), {'no-divide': list(Cc @ rcv), 'by-length': list(Cc @ rcv / 2), 'sign': [3, 1, 1, 2]})
new = Cc.T @ v_(3, 4, -1, 2); num('p1 i1p3', new @ new - rcv @ rcv, {'cross-term': 36, 'no-four': 15}); check('p1 i1p3 new r', list(new) == [8, -4, 6, 2])
k1, k2, k3 = v_(2, 1, 2), v_(6, 0, 3), v_(5, 1, -1); ke2 = k2 - proj(k1, k2); ke3 = k3 - proj(k1, k3) - proj(ke2, k3)
expr('p1 i2p0', list(ke2), {'length-not-squared': list(k2 - 6 * k1), 'added': list(k2 + 2 * k1), 'normalised': [Fr(2, 3), Fr(-2, 3), Fr(-1, 3)]})
num('p1 i2p1', 9, {'slanted': 3 * math.sqrt(45), 'triangle': 4.5})
expr('p1 i2p2', list(ke3), {'originals': [F(x) for x in np.round(k3 - proj(k1, k3) - proj(k2, k3), 9)], 'unit-skipped': list(k3 - k1 - 9 * ke2), 'normalised': [Fr(1, 3), Fr(2, 3), Fr(-2, 3)]})
num('p1 i2p3', abs(np.linalg.det(np.array([k1, k2, k3]))), {'no-straightening': 3 * math.sqrt(45) * math.sqrt(27), 'squared': 81, 'carried': 9 * np.linalg.norm(v_(-0.6, 0, -4.8))}, tol=1e-6)
Rw = A_([1, 1, 1, 1], [0, 1, 0, -1]); s1, s2 = v_(-1, 0, 1, 0), v_(-2, 1, 0, 1); re2 = s2 - proj(s1, s2); dd = v_(4, 0, 2, -2)
expr('p1 i3p0', list(s2), {'roll-sign': [0, -1, 0, 1], 'lift-short': [-1, 1, 0, 1], 'no-minus': [2, 1, 0, 1]}); check('p1 i3 safe changes', not (Rw @ s1).any() and not (Rw @ s2).any())
expr('p1 i3p1', list(re2), {'no-divide': list(s2 - 2 * s1), 'added': list(s2 + s1), 'carried': [0, -1, 0, 1], 'normalised': [Fr(-1, 2), Fr(1, 2), Fr(-1, 2), Fr(1, 2)]})
num('p1 i3p2', (dd @ re2) / (re2 @ re2), {'no-divide': -8, 'by-length': -4, 'no-sign': 2})
safe = proj(s1, dd) + proj(re2, dd)
expr('p1 i3p3', list(safe), {'row-part': list(dd - safe), 'e2-only': list(proj(re2, dd)), 'used-s2': [Fr(13, 3), Fr(-5, 3), -1, Fr(-5, 3)]})
check('p1 i3p3 used-s2 recomputed', np.allclose(proj(s1, dd) + proj(s2, dd), [13 / 3, -5 / 3, -1, -5 / 3]))

# ===================================================================== level 2
a, b = v_(3, 4), v_(5, 10); p_ = proj(a, b)
t0 = W('l5 s0'); check('l5 s0 target x = 6.6 and printed distances', close(t0['points'][0]['target']['x'], p_[0]) and close(np.linalg.norm(b - p_), 2)
      and close(np.linalg.norm(b - a), 6.32, 5e-3) and close(10 - 20 / 3, 3.33, 5e-3) and close(7.5 - 5, 2.5))
choice('l5 s1', 'zero'); num('l5 s2', 2.2, {'nodiv': 55, 'len': 11, 'flip': 25 / 55, 'onto-b': 55 / 125}); tab('l5 s3', [*p_, *(b - p_)])
a4, b4 = v_(1, 2), v_(3, -4); num('l5 s4', (a4 @ b4) / (a4 @ a4), {'sign': 1, 'nodiv': -5, 'len': -5 / math.sqrt(5), 'onto-b': -5 / 25}); check('l5 s4 error', list(b4 - proj(a4, b4)) == [4, -2])
choice('l5 s5', 'zero'); choice('l5 s6', 'right'); order('l5 s7')
check('l5 s6 option vectors', np.allclose(11 * a, [33, 44]) and np.allclose(0.44 * b, [2.2, 4.4]) and np.allclose(proj(2 * a, b), p_) and close(np.linalg.norm(p_), 11))
m5, s5_ = v_(1, -2, 2, 0, -1), v_(1.4, -2.1, 2.5, -0.4, -1.4)
num('l5 s8', (m5 @ s5_) / (m5 @ m5), {'nodiv': 12, 'len': 12 / math.sqrt(10), 'swap': 12 / (s5_ @ s5_)}); check('l5 s8 s.s = 14.74 and both series sum to 0', close(s5_ @ s5_, 14.74) and close(m5.sum(), 0) and close(s5_.sum(), 0))
idio = s5_ - 1.2 * m5; tab('l5 s9', [*idio, idio @ m5])
choice('l5 q0', 'right'); choice('l5 q1', 'b'); e_ = v_(4, 7) - proj(v_(2, 1), v_(4, 7)); num('l5 q2', np.linalg.norm(e_), {'sq': 20, 'plen': math.sqrt(45)})
num('l5 q3', 9 / 6, {'nodiv': 9, 'swap': 9 / 14, 'len': 9 / math.sqrt(6)}); choice('l5 q4', 'same')
P = np.outer(a, a) / (a @ a)
choice('l6 s0', 'double'); tab('l6 s1', [*P[:, 0], *P[:, 1]]); tab('l6 s2', list(P @ b)); tab('l6 s3', list(np.outer(a, a).ravel())); choice('l6 s4', 'same')
check('l6 s4 option vectors', np.allclose(2.2 * p_, [14.52, 19.36]) and close(0.36 * 6.6, 2.38, 5e-3) and close(0.64 * 8.8, 5.63, 5e-3))
tab('l6 s5', list((np.eye(2) - P).ravel())); check('l6 s5 I-P projects onto the line through (-4,3)', np.allclose(np.eye(2) - P, np.outer(v_(-4, 3), v_(-4, 3)) / 25))
A = A_([1, 0], [1, 1], [1, 2]); tab('l6 s6', list((A.T @ A).ravel())); PA = A @ np.linalg.inv(A.T @ A) @ A.T
check('l6 s7 inverse and P printed', np.allclose(np.linalg.inv(A.T @ A) * 6, [[5, -3], [-3, 3]]) and np.allclose(PA * 6, [[5, 2, -1], [2, 2, 2], [-1, 2, 5]]))
tab('l6 s7', list(PA @ v_(6, 0, 0))); choice('l6 s8', 'right'); order('l6 s9')
H2 = A_([1, -1], [1, 0], [1, 1]); check('l6 s10 H equals P', np.allclose(H2 @ np.linalg.inv(H2.T @ H2) @ H2.T, PA)); tab('l6 s10', list(PA @ v_(-1, 1.5, 2.5)))
check('l6 s10 line 1 + 1.75 m', np.allclose(lsq(H2, v_(-1, 1.5, 2.5)), [1, 1.75]))
choice('l6 q0', 'right'); choice('l6 q1', 'right'); choice('l6 q2', 'right'); choice('l6 q3', 'right')
a7, b7 = v_(2, 1), v_(1, 3); choice('l7 s0', 'five'); check('l7 s0 gap always 5', all(close((b7 - x_ * a7) @ (b7 - x_ * a7) - (x_ * a7 - a7) @ (x_ * a7 - a7), 5) for x_ in np.arange(-1, 3.6, 0.25)))
choice('l7 s1', 'right'); tab('l7 s2', [1, -2, 1, 0, 0]); num('l7 s3', 38, {'e': 6, 'pq': 32, 'root': math.sqrt(38)}); choice('l7 s4', 'zero'); choice('l7 s5', 'ea'); order('l7 s6')
mk, yk = v_(1.0, -0.5, 0.0, 1.5), v_(1.5, -0.4, -0.1, 1.8); ak, bk, ek, _ = line(mk, yk)
check('l7 s7 the printed fit 0.1 + 1.2 m is the least squares fit', close(ak, 0.1) and close(bk, 1.2)); tab('l7 s7', [*ek, ek.sum(), mk @ ek])
choice('l7 s8', 'right'); choice('l7 q0', 'right'); num('l7 q1', 6, {'sub': 2, 'sq': 36}); choice('l7 q2', 'right'); num('l7 q3', -0.4, {'sign': 0.4, 'zero': 0})
A8 = A_([1, 3], [2, 3], [2, 0]); Q8, R8 = np.linalg.qr(A8); sg = np.sign(np.diag(R8)); Q8, R8 = Q8 * sg, (R8.T * sg).T
tab('l8 s0', list(Q8[:, 0]), tol=5e-3); tab('l8 s1', [2, Q8[0, 1], 1, Q8[1, 1], -2, Q8[2, 1]], tol=5e-3); tab('l8 s2', list(R8.ravel()))
check('l8 s3 taps are the entries below the diagonal', sorted(W('l8 s3')['answer']) == ['R-1-0', 'R-2-0', 'R-2-1'])
b8 = v_(2, 1, 7); tab('l8 s4', list(Q8.T @ b8)); tab('l8 s5', list(lsq(A8, b8))); choice('l8 s6', 'right'); order('l8 s7')
check('l8 s5/s6 printed figures', np.allclose(A8 @ lsq(A8, b8), [0, 3, 6]) and np.allclose(A8.T @ b8, [18, 9]) and np.allclose(3 * A8 @ Q8.T, [[7, 5, -4], [8, 7, -2], [2, 4, 4]]))
An = A_([1, 1], [1, 1.01], [1, 0.99]); G = An.T @ An
num('l8 s8', 3 * 3 - 3 * 3, {'exact': np.linalg.det(G), 'nine': 9}, tol=1e-9)
check('l8 s8 condition numbers 245 and 60,000, R entries', close(np.linalg.cond(An), 245, 0.5) and close(np.linalg.cond(G), 60000, 5) and close(G[1, 1], 3.0002)
      and close(np.linalg.cond(G), np.linalg.cond(An) ** 2, 1e-3) and np.allclose(abs(np.linalg.qr(An)[1]), [[1.732, 1.732], [0, 0.0141]], atol=5e-4))
# finding 5: "squares the small difference 0.01 into 0.0002"
check('F5 l8 s8 explain: 0.01 squared is 0.0001, and 0.0002 is two such squares; the sentence says so',
      not re.search(r'squares the small difference \$0\.01\$ into \$0\.0002\$', L['l8-qr']['screens'][8]['explain']['text']))
choice('l8 q0', 'right'); num('l8 q1', 2.2, {'dot': 11, 'zero': 0}); num('l8 q2', 1.5, {'ignore': 2.5, 'x2': 2}); choice('l8 q3', 'right')
tab('r2 i0', [1, 2, 2, 2, 1, -2]); mr, sr = v_(2, -1, 1, 0), v_(1.5, -0.5, 1, 0.5)
num('r2 i1', (mr @ sr) / (mr @ mr), {'nodiv': 4.5, 'swap': 4.5 / (sr @ sr), 'len': 4.5 / math.sqrt(6)}); tab('r2 i2', [0.2, 0.4, 0.4, 0.8])
choice('r2 i3', ['sq', 'sym', 'imp']); choice('r2 i4', 'right'); Ar = A_([1, 0], [0, 1], [1, 1])
check('r2 i4 claimed projection is the projection', np.allclose(Ar @ lsq(Ar, v_(3, 0, 0)), [2, -1, 1]))
num('r2 i5', 3, {'zero': 0, 'neg': -3}); Qr, Rr = np.linalg.qr(A_([3, 1], [4, 7])); tab('r2 i6', list(abs(Rr).ravel())); tab('r2 i7', list(np.linalg.solve(A_([2, 4], [0, 5]), v_(10, -5)))); choice('r2 i8', 'right')
tab('h2 i0', [4, -2, 4, -1, 2, 2, 3]); check('h2 i1 key k/(1+k^2)', W('h2 i1')['answer'].replace(' ', '') == '\\frac{k}{1+k^2}')
tab('h2 i2', [1, 1, 1, 1, 2]); check('h2 i2', np.allclose(lsq(Ar, v_(0, 0, 3)), [1, 1])); order('h2 i3')
mh2, sh2 = v_(2, -1, 0, 1), v_(2.5, -1.5, 0.5, 1); bh = (mh2 @ sh2) / (mh2 @ mh2); tab('h2 i4', [bh, (sh2 - bh * mh2)[1], (sh2 - bh * mh2)[2]])
Ah = A_([2, 3], [2, 6], [1, 0]); Qq, Rq = np.linalg.qr(Ah); sg = np.sign(np.diag(Rq)); Qq, Rq = Qq * sg, (Rq.T * sg).T
tab('h2 i5', [*Rq.ravel(), *(Qq.T @ v_(0, 9, 0)), *lsq(Ah, v_(0, 9, 0))]); check('h2 i5 p and e', np.allclose(Ah @ lsq(Ah, v_(0, 9, 0)), [2, 8, -2]))
kap = np.linalg.cond(A_([1, 1], [1, 1.001], [1, 0.999])); check('h2 i6 kappa 2,449 and digits', close(kap, 2449, 1) and close(math.log10(kap), 3.4, 0.05) and close(math.log10(kap ** 2), 6.78, 0.05))
num('h2 i6', kap ** 2, {'same': 2449, 'double': 4898, 'root': math.sqrt(2449)}, tol=6e6 * 0.05); choice('h2 i7', 'right')
Al = A_([1, -1], [1, 0], [1, 1], [1, 2]); yl = v_(-1, 1, 1, 3); xl = lsq(Al, yl); el = yl - Al @ xl; ql = Al @ v_(0, 1.5)
check('h2 i8 model figures', np.allclose(xl, [0.4, 1.2]) and np.allclose(el, [-0.2, 0.6, -0.6, 0.2]) and close(el @ el, 0.8) and close((yl - ql) @ (yl - ql), 1.5) and close((Al @ xl - ql) @ (Al @ xl - ql), 0.7))
g = v_(1, 1, 1); px = v_(200, 140, 80); gp = proj(g, px); cp = px - gp
expr('p2 i0p0', list(gp), {'no-divide': [420] * 3}); expr('p2 i0p1', list(cp), {'reversed': list(-cp), 'carried': list(px - 420)})
expr('p2 i0p2', list(gp + cp / 2), {'halved-all': list(px / 2), 'grey-halved': list(gp / 2 + cp)}); expr('p2 i0p3', list(gp + cp / 4), {'projection': list(gp + cp / 2), 'halved-twice-all': list((gp + cp / 2) / 2)})
ap, bp = v_(4, 3), v_(2, 9); pp = proj(ap, bp); ep = bp - pp
num('p2 i1p0', 1.4, {'no-divide': 35, 'by-length': 7}); expr('p2 i1p1', [F(x) for x in np.round(ep, 9)], {'p-not-e': [5.6, 4.2], 'added': [7.6, 13.2], 'carried': list(bp - 7 * ap), 'sign': [3.6, 4.8]})
num('p2 i1p2', np.linalg.norm(ep), {'along': np.linalg.norm(pp), 'to-origin': math.sqrt(85), 'squared': 36})
num('p2 i1p3', np.linalg.norm(bp - v_(8, 6)) - 6, {'added': 3, 'total': math.sqrt(45), 'squares': 9}, tol=1e-4)
n1, n2, bs = v_(1, 0, 2), v_(0, 1, 1), v_(-2, 1, 9); nn = np.cross(n1, n2); nn = nn / nn[2]; es = proj(nn, bs)
expr('p2 i2p0', list(nn), {'sign': [-2, 1, 1], 'one-edge': [-2, 0, 1]}); expr('p2 i2p1', list(es), {'no-divide': list(12 * nn), 'carried': [Fr(-14, 3), Fr(7, 3), Fr(7, 3)]})
expr('p2 i2p2', list(bs - es), {'added': list(bs + es), 'carried': list(bs - 12 * nn)}); As = np.column_stack([n1, n2])
expr('p2 i2p3', [F(x) for x in np.round(lsq(As, bs), 9)], {'straight-down': [-2, 1], 'carried': [-6, -1]}); check('p2 i2p3 normal equations figures', np.allclose(As.T @ bs, [16, 10]))
# finding 6: a plumb line is vertical; the keyed point is the foot of the normal, which is a different point
vertical_foot = v_(bs[0], bs[1]); check('vertical foot (-2,1) differs from the keyed nearest point (2,3)', not np.allclose(vertical_foot, lsq(As, bs)))
check('F6 p2 i2p3 question does not call the perpendicular a plumb line', 'plumb' not in node('p2 i2p3')['question'])
d1, d2, bd = v_(2, 3, 6), v_(8, 5, 3), v_(9, 17, 13); Ad = np.column_stack([d1, d2]); Qd, Rd = np.linalg.qr(Ad); sg = np.sign(np.diag(Rd)); Qd, Rd = Qd * sg, (Rd.T * sg).T
num('p2 i3p0', Rd[0, 1], {'no-unit': d1 @ d2, 'coefficient': (d1 @ d2) / (d1 @ d1)}, tol=1e-9)
expr('p2 i3p1', [Fr(6, 7), Fr(2, 7), Fr(-3, 7)], {'not-normalised': [6, 2, -3], 'used-a1': list(d2 - 7 * d1)}); check('p2 i3p1 q2', np.allclose(Qd[:, 1] * 7, [6, 2, -3]) and np.allclose(Rd, [[7, 7], [0, 7]]))
expr('p2 i3p2', [round(x) for x in Qd.T @ bd], {'a-not-q': list(Ad.T @ bd), 'used-a2': [21, (d2 @ bd) / 7]})
xd = lsq(Ad, bd); expr('p2 i3p3', [round(x) for x in xd], {'top-down': [3, 1], 'transposed': [round(x) for x in np.linalg.solve(Rd.T, Qd.T @ bd)]})
num('p2 i3p4', np.linalg.norm(bd - Ad @ xd), {'squared': 49, 'carried': np.linalg.norm(bd - Ad @ v_(3, 1)), 'lengths': np.linalg.norm(bd) - np.linalg.norm(Ad @ xd)}, tol=1e-9)
check('p2 i3p4 Pythagoras 539 = 490 + 49', close(bd @ bd, 539) and close((Qd.T @ bd) @ (Qd.T @ bd), 490))

# ===================================================================== level 3
X3, Y3 = [0, 1, 2], [1, 3, 2]; a3, b3, e3, r23 = line(X3, Y3); A3 = A_([1, 0], [1, 1], [1, 2])
choice('l9 s0', 'no'); check('l9 s1 slider key and slips', close(W('l9 s1')['answer'], (1 + 2.5 + 1) / 3) and close(2 * (1 - 1.5) ** 2 + 1, 1.5) and close(3 - 0.5 - 1, 1.5) and close(1 - 2.5, -1.5))
tab('l9 s2', [0, 1, 1, 3, 2, 2]); choice('l9 s3', 'right'); tab('l9 s4', [a3, b3]); check('l9 projection (1.5, 2, 2.5), SSE 1.5', np.allclose(A3 @ v_(a3, b3), [1.5, 2, 2.5]) and close(e3 @ e3, 1.5))
num('l9 s5', 0, {'old': 1.5}); num('l9 s6', 9, {'two-only': 0, 'unsquared': 3, 'signed': -3}); choice('l9 s7', 'closest'); order('l9 s8')
num('l9 s9', line(X3, [100, 102, 101])[0] + 2 * line(X3, [100, 102, 101])[1], {'two': 104, 'close': 101})
choice('l9 q0', 'right'); choice('l9 q1', 'right'); num('l9 q2', 1.5, {'sum': 0, 'length': math.sqrt(1.5)}); choice('l9 q3', 'right')
tab('l10 s0', list(A3.T @ (v_(*Y3) - A3 @ v_(1, 1)))); choice('l10 s1', 'right'); order('l10 s2')
check('l10 s1 caption formula and option figures', all(np.allclose(A3.T @ (v_(*Y3) - A3 @ v_(c_, d_)), [6 - 3 * c_ - 3 * d_, 7 - 3 * c_ - 5 * d_]) for c_, d_ in [(2, 0), (1, 1), (1, 2), (1.5, .5)])
      and list(A3.T @ (v_(*Y3) - A3 @ v_(2, 0))) == [0, 1] and list(A3.T @ (v_(*Y3) - A3 @ v_(1, 2))) == [-3, -6])
tab('l10 s3', [3, 3, 6, 3, 5, 7]); tab('l10 s4', [a3, b3]); choice('l10 s5', 'right'); check('l10 s5 AA^T printed and singular', np.allclose(A3 @ A3.T, [[1, 1, 1], [1, 2, 3], [1, 3, 5]]) and close(np.linalg.det(A3 @ A3.T), 0))
num('l10 s6', 3 * 12 - 6 * 6, {'diag': 36, 'added': 72}); choice('l10 s7', 'right'); choice('l10 s8', 'right')
a9, b9, e9, _ = line([0, 1, 2, 3], [50, 52, 51, 55]); num('l10 s9', b9, {'ends': 5 / 3, 'intercept': a9}); check('l10 s9 residuals', np.allclose(e9, [0.1, 0.7, -1.7, 0.9]))
num('l10 q0', 14, {'square-sum': 36, 'sum': 6}); choice('l10 q1', 'right'); num('l10 q2', 0.5, {'c': 2, 'whole': 5}); choice('l10 q3', 'right')
XS, YS = [1, 2, 3, 4, 5, 6, 7], [3.5, 3.0, 4.5, 6.5, 8.0, 8.5, 8.0]; aS, bS, eS, r2S = line(XS, YS); dxS, dyS = v_(*XS) - 4, v_(*YS) - 6
choice('l11 s0', 'right'); tab('l11 s1', [7, 28, 28, 140]); tab('l11 s2', [42, 196]); tab('l11 s3', [aS, bS]); order('l11 s4')
w5 = W('l11 s5'); check('l11 s5 key 28', close(w5['answer'], dxS @ dyS) and close(dxS @ dxS, 28))
slips5 = {x['id']: x['value'] for x in w5['wrong']}
check('l11 s5 slip zero: each column of deviations sums to 0', slips5.get('zero') == 0 and close(dxS.sum(), 0) and close(dyS.sum(), 0))
# finding 2: the line says "You added the y deviations and stopped", and that sum is 0, not the 0.5 the slip is keyed on
if 'no-multiply' in slips5:
    check('F2 l11 s5 slip no-multiply: its value is what its feedback line names (sum of the y deviations)', close(slips5['no-multiply'], dyS.sum()))
num('l11 s6', eS.sum(), {'sse': eS @ eS, 'abs': abs(eS).sum()}); num('l11 s7', r2S, {'unexplained': 1 - r2S, 'sse': eS @ eS}); choice('l11 s8', 'right')
check('l11 s8 reverse regression slope 32/28 and intercept', close((dyS @ dyS) / (dxS @ dyS), 1.142857, 1e-6) and close(6 - 4 * 32 / 28, 1.428571, 1e-6))
XV, YV = [2, 4, 6, 8, 10, 12], [7.0, 7.5, 7.0, 5.5, 3.0, 3.0]; aV, bV, eV, _ = line(XV, YV); dyV = v_(*YV) - 5.5
num('l11 s9', bV, {'sign': 0.5, 'swap': -35 / (dyV @ dyV), 'ends': (3 - 7) / 10}); check('l11 s9 intercept 9', close(aV, 9))
num('l11 q0', 12 - 1.6 * 5, {'added': 20, 'no-slope': 7}); choice('l11 q1', 'right'); num('l11 q2', 0.75, {'unexplained': 0.25, 'ratio': 4}); choice('l11 q3', 'right'); choice('l11 q4', 'right')
# finding 3, Monte Carlo: "The R squared of a trend fitted to prices is high almost by default"
rng = np.random.default_rng(14); n, reps = 252, 20000; tc = np.arange(n) - (n - 1) / 2
for lab, mu in [('driftless', 0.0), ('8% drift', 0.08 / 252)]:
    pr = 100 * np.exp(np.cumsum(rng.normal(mu, 0.25 / math.sqrt(252), (reps, n)), axis=1)); pc = pr - pr.mean(axis=1, keepdims=True)
    bb = (pc @ tc) / (tc @ tc); R2 = 1 - ((pc - np.outer(bb, tc)) ** 2).sum(axis=1) / (pc ** 2).sum(axis=1)
    print(f'MC trend R^2 on a year of random-walk closes ({lab}, 25% vol, {reps} paths): mean {R2.mean():.3f}, median {np.median(R2):.3f}, share above 0.8 {np.mean(R2 > 0.8):.3f}, above 0.9 {np.mean(R2 > 0.9):.3f}')
    check(f'MC ({lab}): a trendless walk still shows a sizeable R^2 (mean between 0.35 and 0.55)', 0.35 < R2.mean() < 0.55)
    if mu == 0: mc_high = np.mean(R2 > 0.8)
check('F3 l11 q3 explain: R^2 is "high almost by default" (needs most random-walk paths above 0.8; the share is about one in seven)',
      mc_high > 0.5 or 'almost by default' not in L['l11-fitting-a-line']['quiz'][3]['explain']['text'])
# fluency families
fl = L['fluency-l11-fitting-a-line']['families']
for n_, sx, sxx in fl[1]['vars']['nt']['pick']:
    ok = any(len(xs) == n_ and sum(xs) == sx and sum(q * q for q in xs) == sxx for xs in ([1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5], [0, 1, 2, 3], [0, 1, 2], [0, 1, 2, 3, 4], [2, 3, 4, 5], [1, 3, 5, 7], [0, 2, 4, 6]))
    check(f'fluency normal-equation triple ({n_},{sx},{sxx}) comes from real x values', ok)
for xs in fl[0]['vars']['xs']['pick']:
    ys = rng.integers(0, 10, 4); xb = np.mean(xs); sxy = sum((q - xb) * y_ for q, y_ in zip(xs, ys)); sxx_ = sum((q - xb) ** 2 for q in xs)
    check(f'fluency slope family: sxy/sxx is the least squares slope for xs {xs}', close(sxy / sxx_, line(xs, list(ys))[1]))
check('fluency intercept family key and slips', fl[2]['let']['key'] == 'yb - b*xb' and fl[2]['let']['plus'] == 'yb + b*xb' and fl[2]['let']['nox'] == 'yb - b')

# l12 data
rm = [1.2, -0.8, 0.9, 0.6, -0.3, 1.5, 0.4, -0.5, 0.8, -0.2]; rs1 = [2.11, -1.49, 1.02, 1.43, -0.04, 1.4, 1.27, -0.7, 0.69, 0.19]
rs2 = [0.57, -0.13, 0.69, 0.11, 0.07, 1.15, 0.19, 0.05, 0.13, 0.03]; smb = [0.3, -0.2, 0.1, 0.4, -0.1, 0.2, -0.3, 0.0, 0.5, -0.4]
aB, bB, eB, r2B = line(rm, rs1); x0 = v_(*rm)
check('l12 printed figures: fit, means, no-intercept slope, R^2, stock 2', close(aB, 0.128826, 1e-6) and close(bB, 1.275483, 1e-6) and close(np.mean(rm), 0.36) and close(np.mean(rs1), 0.588)
      and close((x0 @ v_(*rs1)) / (x0 @ x0), 1.34491018, 1e-8) and close(r2B, 0.805295, 1e-6) and close(line(rm, rs2)[1], 0.426895, 1e-6))
choice('l12 s0', 'right'); choice('l12 s4', 'right'); order('l12 s6'); choice('l12 s7', 'right')
num('l12 s8', 0.13 + 1.28 * -2, {'no-alpha': -2.56, 'sign': 0.13 + 2.56, 'add-beta': 1.28 - 2, 'decimal': -0.0243, 'sign2': 2.43})
check('l12 s3 explain: np.cov over np.var inflates beta by n/(n-1)', close(np.cov(rs1, rm)[0, 1] / np.var(rm), bB * 10 / 9))
check('l12 s4 A0.T * A0 is 10 by 10', (x0.reshape(1, -1) * x0.reshape(-1, 1)).shape == (10, 10))
choice('l12 q0', 'right'); choice('l12 q1', 'right'); num('l12 q2', 0.6 / 0.5, {'flip': 0.5 / 0.6, 'cov': 0.6}); choice('l12 q3', 'right')
try: np.ones((2, 250)) * np.ones((250, 2)); raised = False
except ValueError: raised = True
check('l12 q1 (2,250) * (250,2) raises ValueError', raised)
# finding 12: the intercept is called alpha with no word on raw or excess returns
txt12 = json.dumps([L[k] for k in ('l5-dropping-a-perpendicular', 'l6-projection-matrix', 'l7-error-perpendicular', 'l8-qr', 'l12-beta-by-hand')])
check('F12 the lessons that call the intercept alpha say once whether returns are raw or in excess of the risk-free rate', re.search(r'excess|risk-free', txt12) is not None)

# review-3, homework-3, problems-3
choice('r3 i0', 'right'); num('r3 i1', 16, {'unsquared': 4, 'two': 0}); ar, br, er, _ = line([0, 1, 2], [2, 1, 4]); check('r3 i1 explain fit 4/3 + x, 8/3', close(ar, 4 / 3) and close(br, 1) and close(er @ er, 8 / 3))
tab('r3 i2', [3, 7, 12, 7, 21, 36]); num('r3 i3', np.linalg.solve(A_([4, 8], [8, 20]), v_(10, 24))[0], {'d': 1, 'row-one': 2.5}); choice('r3 i4', 'right')
a5, b5, e5, r25 = line([1, 2, 3, 4, 5], [2, 4, 5, 4, 5]); num('r3 i5', b5, {'swap': 1, 'ends': 0.75}); num('r3 i6', r25, {'unexplained': 0.4, 'sse': 2.4})
num('r3 i7', 0.54 / (0.45 * 10 / 9), {'mixed': 1.2, 'both-n': (0.54 * 9 / 10) / 0.5})
XH, YH = [-1, 0, 1, 2], [1, 2, 2, 5]; aH, bH, eH, r2H = line(XH, YH); tab('h3 i0', [4, 2, 10, 2, 6, 11]); num('h3 i1', aH + 3 * bH, {'slope': bH, 'two-points': 5 + 3})
order('h3 i2'); choice('h3 i4', 'right'); num('h3 i5', r2H, {'unexplained': 0.2, 'sse': 1.8}); choice('h3 i6', 'right')
ax, bx, ex, r2x = line([-1, 0, 1, 2, 3], [-0.8, -0.5, 1.3, 3.1, 3.4]); xm = v_(-1, 0, 1, 2, 3); ym = v_(-0.8, -0.5, 1.3, 3.1, 3.4)
check('h3 i7 model figures', close(ax, 0.1) and close(bx, 1.2) and np.allclose(ex, [0.3, -0.6, 0, 0.6, -0.3]) and close(r2x, 1 - 0.9 / 15.3) and close((xm @ ym) / (xm @ xm), 18.5 / 15) and close(xm @ ym, 18.5))
Ad_ = np.column_stack([v_(-1, 1, 1, -1), v_(-4, 4, -3, 3)]); bk_ = v_(-13, 15, -7, 7); xk = lsq(Ad_, bk_)
check('h3 i8 model figures', np.allclose(Ad_.T @ Ad_, [[4, 2], [2, 50]]) and np.allclose(Ad_.T @ bk_, [14, 154]) and np.allclose(xk, [2, 3]) and np.allclose(bk_ - Ad_ @ xk, [1, 1, 0, 0]) and close(bk_ @ bk_, 492))
A3c = np.column_stack([Ad_, Ad_.sum(axis=1)]); check('h3 i8 bundle: z = (1,1,-1) in N(A), hedges (2-t, 3-t, t) all tie', np.allclose(A3c @ v_(1, 1, -1), 0) and all(np.allclose(A3c @ v_(2 - t_, 3 - t_, t_), Ad_ @ xk) for t_ in (0, 1, -2.5)))
xr_, yr_ = [8, 9, 10, 11, 12], [128, 135, 139, 146, 152]; ar_, br_, _, _ = line(xr_, yr_)
num('p3 i0p0', 59, {'uncentred': sum(p * q for p, q in zip(xr_, yr_)), 'sxx': 10}); num('p3 i0p1', br_, {'over-n': 59 / 5, 'upside-down': 10 / 59}); num('p3 i0p2', ar_, {'sign': 199, 'no-xbar': 140 - 5.9})
a6, b6, _, _ = line(xr_ + [10], yr_ + [146]); choice('p3 i0p3', 'same'); check('p3 i0p3 slope unchanged', close(b6, 5.9)); num('p3 i0p4', a6, {'old': 81, 'full-shift': 87, 'mean-only': 141})
At = A_([1, 1], [1, 4], [1, 9]); bt = v_(6.5, 20.2, 46.3); yt = v_(5, -8, 3); et = proj(yt, bt)
num('p3 i1p0', -8, {'sign': 8}); check('p3 i1p0 y in N(A^T)', not (At.T @ yt).any())
expr('p3 i1p1', [F(x) for x in np.round(et, 9)], {'no-divide': [49, -78.4, 29.4], 'gave-p': [6, 21, 46]}); expr('p3 i1p2', [round(x) for x in lsq(At, bt)], {'swapped': [5, 1]})
check('p3 i1p2 normal equations figures', np.allclose(At.T @ At, [[3, 14], [14, 98]]) and np.allclose(At.T @ bt, [73, 504]))
num('p3 i1p3', 1 + 5 * 25, {'t-not-squared': 26, 'no-intercept': 125, 'swapped': 30})
tt = [0, 1, 2, 3, 4]; yN, yS = [3.5, 0, -0.5, -3, -5], [2, 1, -2, -2, -4]; Ag = np.column_stack([np.ones(5), tt]); G2 = Ag.T @ Ag
num('p3 i2p0', G2[1, 1], {'count': 5, 'sum': 10, 'sum-squared': 100}); check('p3 i2 right-hand sides', np.allclose(Ag.T @ v_(*yN), [-5, -30]) and np.allclose(Ag.T @ v_(*yS), [-5, -25]))
expr('p3 i2p1', [round(x) for x in lsq(Ag, v_(*yN))], {'diagonal': [-1, -1], 'swapped': [-2, 3], 'no-sign': [3, 2]})
expr('p3 i2p2', [F(x) for x in np.round(lsq(Ag, v_(*yS)), 9)], {'diagonal': [-1, Fr(-5, 6)], 'no-sign': [2, 1.5]})
sp = v_(*yN) - v_(*yS); asp, bsp, esp, r2sp = line(tt, list(sp)); expr('p3 i2p3', [F(x) for x in np.round([asp, bsp], 9)], {'added': [5, -3.5], 'reversed': [-1, 0.5]})
num('p3 i2p4', r2sp, {'ratio': 1 - r2sp, 'added-sse': 1 - 3 / 7.5, 'hub-n': line(tt, yN)[3]}, tol=1e-4)

# ===================================================================== code widgets under CPython NumPy
def grade(spec, src):
    """First failing test (1-based), 0 for all passed, 'error' when the source does not load."""
    ns = {}
    try: exec(src, ns)
    except Exception: return 'error'
    def same(a_, b_):
        if isinstance(a_, np.ndarray): a_ = a_.tolist()
        if isinstance(a_, (list, tuple)) and isinstance(b_, (list, tuple)):
            return len(a_) == len(b_) and all(same(p_, q_) for p_, q_ in zip(a_, b_))
        if isinstance(a_, (bool, np.bool_)) or isinstance(b_, bool): return bool(a_) == bool(b_)
        try: return math.isclose(float(a_), float(b_), rel_tol=1e-9, abs_tol=1e-9)
        except Exception: return False
    for i, t in enumerate(spec['tests'], 1):
        try:
            if t.get('setup'): exec(t['setup'], ns)
            if t['compare'] == 'raises':
                try: eval(t['call'], ns); ok = False
                except Exception as ex: ok = type(ex).__name__ == t['expect']
            else:
                got = eval(t['call'], ns); want = eval(t['expect'], {'True': True, 'False': False})
                ok = (list(got) == list(want) if isinstance(want, tuple) else got == want) if t['compare'] == 'equal' and not isinstance(want, list) else same(got, want)
        except Exception: ok = False
        if not ok: return i
    return 0
H = 'import numpy as np\n\n'
w8 = W('l8 s9'); ws = {k: W(f'l12 s{k}') for k in (1, 2, 3, 5, 9)}; wh3 = W('h3 i3'); wh2 = [x for x in L['homework-2']['items'] if x['id'] == 'h-factor-neutral'][0]
for name, w_ in [('l8 s9', w8), ('h3 i3', wh3), ('h2 h-factor-neutral', wh2['widget'])] + [(f'l12 s{k}', v) for k, v in ws.items()]:
    check(f'{name} solution passes every hidden test (CPython)', grade(w_, w_['solution']) == 0)
    check(f'{name} starter fails', grade(w_, w_['starter']) != 0)
    m = re.search(r'runs (\d+) hidden', w_.get('how', '')); check(f'{name} "how" counts its tests', m is None or int(m.group(1)) == len(w_['tests']))
qr = lambda body: H + 'def ls_qr(A, b):\n    A = np.array(A, dtype=float); b = np.array(b, dtype=float)\n    Q, R = np.linalg.qr(A)\n' + body
check('l8 s9 byKey test-1 mistake (Q @ b) first fails test 1', grade(w8, qr('    return np.linalg.solve(R, Q @ b)\n')) == 1)
check('l8 s9 diagonal-only solve passes test 1 (orthogonal columns) and fails test 2', grade(w8, qr('    return (Q.T @ b) / np.diag(R)\n')) == 2)
check('l8 s9 lstsq and the normal equations are accepted (the tests cannot tell the route)', grade(w8, H + 'def ls_qr(A, b):\n    A = np.array(A, float); b = np.array(b, float)\n    return np.linalg.solve(A.T @ A, A.T @ b)\n') == 0)
fit = lambda expr_: H + 'def fit(rm, rs):\n    rm = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n    A = np.column_stack([np.ones(len(rm)), rm])\n    return ' + expr_ + '\n'
k_star, k_aat = grade(ws[2], fit('np.linalg.solve(A.T * A, A.T * y)')), grade(ws[2], fit('np.linalg.solve(A @ A.T, A.T @ y)'))
check('l12 s2 byKey test-1 mistakes (* for @, A @ A.T) first fail test 1', k_star == 1 and k_aat == 1)
# finding 9: the error line describes a shape error, but a shape error is raised inside test 1, so the key is test-1, never error
check('F9 l12 s2 byKey.error does not describe a run-time shape error (those arrive as test-1)',
      not (k_star == 1 and 'shape error' in node('l12 s2')['feedback']['byKey']['error']))
bc = lambda body: H + 'def beta_cov(rm, rs):\n    x = np.array(rm, dtype=float); y = np.array(rs, dtype=float)\n' + body
check('l12 s3 test-1 mistakes first fail test 1', grade(ws[3], bc('    return (x @ y) / (x @ x)\n')) == 1 and grade(ws[3], bc('    return np.cov(y, x)[0, 1] / np.var(x)\n')) == 1)
check('l12 s3 correct alternatives pass', grade(ws[3], bc('    dx = x - x.mean()\n    return (dx @ y) / (dx @ dx)\n')) == 0 and grade(ws[3], bc('    return np.cov(y, x)[0, 1] / np.var(x, ddof=1)\n')) == 0)
check('l12 s5 test-1 mistake (ratio not subtracted) first fails test 1; r squared as corr^2 passes',
      grade(ws[5], ws[5]['solution'].replace('return 1 - (resid', 'return (resid')) == 1 and grade(ws[5], H + 'def r_squared(rm, rs):\n    return np.corrcoef(rm, rs)[0, 1] ** 2\n') == 0)
check('l12 s9 test-1 mistake (alphas returned) first fails test 1', grade(ws[9], ws[9]['solution'].replace('return X[1]', 'return X[0]')) == 1)
check('l12 s1 ones in the second column first fails test 1', grade(ws[1], H + 'def design(rm):\n    rm = np.array(rm, dtype=float)\n    return np.column_stack([rm, np.ones(len(rm))])\n') == 1)
ols = lambda cols: H + 'def ols(factors, y):\n    y = np.array(y, dtype=float)\n    A = np.column_stack(' + cols + ')\n    return np.linalg.solve(A.T @ A, A.T @ y)\n'
check('h3 i3 byKey test-1 (no ones column) and test-3 (one factor only) mistakes first fail tests 1 and 3',
      grade(wh3, ols('[np.array(f, dtype=float) for f in factors]')) == 1 and grade(wh3, ols('[np.ones(len(y)), np.array(factors[0], dtype=float)]')) == 3)
A2f = np.column_stack([np.ones(10), rm, smb]); check('h3 i3 explain: market beta moves from 1.275 to 1.408 with the size factor', close(lsq(A2f, v_(*rs1))[1], 1.407515, 1e-6))
po = lambda body, chk=True: H + 'def project_out(F, s):\n    F = np.array(F, dtype=float); s = np.array(s, dtype=float)\n' + ('    if np.linalg.matrix_rank(F) < F.shape[1]:\n        raise ValueError("dependent")\n' if chk else '') + body
w2 = wh2['widget']; fb2 = wh2['feedback']['byKey']
k1 = grade(w2, po('    Q, R = np.linalg.qr(F)\n    P = Q @ Q.T\n    fitted = P @ s\n    return P, fitted, fitted - s\n'))
k2 = grade(w2, po('    Q, R = np.linalg.qr(F)\n    P = Q @ Q.T\n    fitted = sum(((c @ s) / (c @ c)) * c for c in F.T)\n    return P, fitted, s - fitted\n'))
k3 = grade(w2, po('    P = F @ F.T\n    fitted = P @ s\n    return P, fitted, s - fitted\n'))
k7 = grade(w2, po('    Q, R = np.linalg.qr(F)\n    P = Q.T @ Q\n    x = np.linalg.lstsq(F, s, rcond=None)[0]\n    return P, F @ x, s - F @ x\n'))
k9 = grade(w2, po('    P = F @ np.linalg.inv(F.T @ F) @ F.T\n    return P, P @ s, s - P @ s\n', chk=False))
k10 = grade(w2, po('    G = F.T @ F\n    if np.linalg.det(G) == 0:\n        raise ValueError("dependent")\n    P = F @ np.linalg.inv(G) @ F.T\n    return P, P @ s, s - P @ s\n', chk=False))
k11 = grade(w2, po('    if np.linalg.cond(F) > 1e12:\n        raise ValueError("dependent")\n    Q, R = np.linalg.qr(F)\n    P = Q @ Q.T\n    return P, P @ s, s - P @ s\n', chk=False))
print('h2 performance task, first failing test of each named mistake: test-1 line', k1, '| test-2 line', k2, '| test-3 line', k3, '| test-7 line', k7, '| test-9 line', k9, '| test-10 line', k10, '| test-11 line', k11)
check('h2 task: test-1, test-9, test-10, test-11 mistakes first fail the test whose line names them', (k1, k9, k10, k11) == (1, 9, 10, 11))
# finding 10: the mistakes the test-2, test-3 and test-7 lines name fail an earlier test first
check('F10a h2 task byKey test-2 mistake (adding separate column projections) first fails test 2', k2 == 2 or 'separately' not in fb2['test-2'])
check('F10b h2 task byKey test-3 mistake (no inverse in the middle) first fails test 3', k3 == 3 or 'inverse' not in fb2['test-3'])
check('F10c h2 task byKey test-7 mistake (Q.T @ Q for Q @ Q.T) first fails test 7', k7 == 7 or 'Q.T @ Q' not in fb2['test-7'])
# finding 11: test 13 pairs a ones column with a near-ones column; their correlation is undefined, and a program that
# refuses two highly correlated factors (which the prose forbids) passes every hidden test
F13 = np.array(eval(re.search(r'F = (\[\[.*?\]\]);', w2['tests'][12]['setup']).group(1)), dtype=float)
with np.errstate(all='ignore'): c13 = np.corrcoef(F13[:, 0], F13[:, 1])[0, 1]
cos13 = (F13[:, 0] @ F13[:, 1]) / np.linalg.norm(F13[:, 0]) / np.linalg.norm(F13[:, 1])
check('h2 test 13: columns nearly parallel (cosine above 0.9999) and independent', cos13 > 0.9999 and np.linalg.matrix_rank(F13) == 2)
check('F11a h2 task byKey test-13 does not call a constant column "correlated" with another (the correlation is undefined)', not (np.isnan(c13) and 'correlated' in fb2['test-13']))
refuser = po('    k = F.shape[1]\n    for i in range(k):\n        for j in range(i + 1, k):\n            if F[:, i].std() > 0 and F[:, j].std() > 0 and abs(np.corrcoef(F[:, i], F[:, j])[0, 1]) > 0.99:\n                raise ValueError("too correlated")\n    Q, R = np.linalg.qr(F)\n    P = Q @ Q.T\n    return P, P @ s, s - P @ s\n')
check('F11b h2 task: a program that refuses two highly correlated (non-constant) factors fails some hidden test', grade(w2, refuser) != 0)
Fn = A_([1, 1, 1.00], [1, 2, 2.01], [1, 3, 2.99], [1, 4, 4.00]); sn = v_(3, 3, 5, 9); Qn, _ = np.linalg.qr(Fn)
ns_ = {}; exec(w2['solution'], ns_)
check('proposed extra test for F11b: correlation 0.9999, neutral (1,-1,-1,1), and the model solution does not refuse it',
      np.corrcoef(Fn[:, 1], Fn[:, 2])[0, 1] > 0.9999 and np.allclose(sn - Qn @ Qn.T @ sn, [1, -1, -1, 1], atol=1e-9) and np.allclose(ns_['project_out'](Fn.tolist(), sn.tolist())[2], [1, -1, -1, 1], atol=1e-9))
P4, fit4, neu4 = ns_['project_out']([[1, 1, 2], [1, 1, 0], [1, 1, 1], [1, 0, 1], [1, 0, -1], [1, 0, 3]], [4, 1, 5.5, 0.5, 1.5, 2.5])
check('h2 task printed figures in feedback', np.allclose(fit4, [4, 3, 3.5, 1.5, 0.5, 2.5]) and np.allclose(neu4, [0, -2, 2, -1, 1, 0]))

print(f'\n{len(PASS)} checks pass, {len(FAIL)} fail')
sys.exit(1 if FAIL else 0)
