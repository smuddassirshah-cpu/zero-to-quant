#!/usr/bin/env python3
"""Concept audit, elimination levels 1 to 3 (audit session 14, round 1).

Recomputes every graded key, slip value and printed figure that the audit ledger cites, and runs the
empirical checks (operation counts, 3-significant-figure rounding, partial pivoting, determinant rules,
rank and nullity, condition numbers, same-expiry vega and gamma, code-widget mutants).

Exit 0 means every check passed. A check tagged FINDING fails because the content is imprecise or wrong;
it stays failing until the content is fixed (see docs/reviews/audit-elimination-1-3.md).
Run: <venv>/bin/python docs/reports/elimination-L1-3-concepts.py
"""
import json, math, os, random, re, sys
from fractions import Fraction as F
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'elimination')
_cache = {}
fails, finds, n = [], [], 0


def doc(name):
    if name not in _cache:
        _cache[name] = json.load(open(os.path.join(C, name + '.json')))
    return _cache[name]


def node(name, *path):
    d = doc(name)
    for p in path:
        d = d[p]
    return d


def ok(cond, label, finding=None):
    global n
    n += 1
    if not cond:
        (finds if finding else fails).append((finding or '') + ' ' + label)


def close(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


def W(name, *path):
    return node(name, *path)['widget']


def cells(w):
    return [c['answer'] for r in w['rows'] for c in r if isinstance(c, dict) and 'answer' in c]


def slips(w):
    return {x['id']: x.get('value', x.get('from', x.get('tex'))) for x in w.get('wrong', [])}


def key(label, w, want, tol=1e-9):
    ok(close(w['answer'], want, tol), f'{label}: key {w["answer"]} vs {want}')


def table(label, w, want, tol=1e-9):
    got = cells(w)
    ok(len(got) == len(want) and all(close(a, b, tol) for a, b in zip(got, want)), f'{label}: table {got} vs {want}')


def slip(label, w, sid, want, tol=1e-3):
    s = slips(w)
    ok(sid in s and close(s[sid], want, tol), f'{label}: slip {sid} {s.get(sid)} vs {want}')


def correct(w):
    return [o for o in w['options'] if o.get('correct')]


def choice(label, w, frag):
    c = correct(w)
    ok(len(c) == 1 and frag in c[0]['text'], f'{label}: correct option should contain {frag!r}')


def has(label, text, frag):
    ok(frag in text, f'{label}: text should contain {frag!r}')


def vec(s):
    """Parse '(1, -2, 3)' or '(\\frac{1}{3}, 1)' into Fractions; symbols give None."""
    s = s.replace('\\frac{', '(').replace('}{', ')/(').replace('}', ')')
    body = s.strip()[1:-1]
    out, depth, cur = [], 0, ''
    for ch in body:
        if ch == '(':
            depth += 1
        if ch == ')':
            depth -= 1
        if ch == ',' and depth == 0:
            out.append(cur); cur = ''
        else:
            cur += ch
    out.append(cur)
    res = []
    for t in out:
        t = t.strip().replace('(', '').replace(')', '')
        try:
            res.append(F(t) if '/' not in t else F(t.split('/')[0]) / F(t.split('/')[1]))
        except Exception:
            res.append(None)
    return res


def pm(s):
    """Parse a pmatrix tex answer into Fractions."""
    body = re.search(r'begin\{pmatrix\}(.*)\\end', s).group(1)
    return [[F(x) for x in row.split('&')] for row in body.split('\\\\')]


def vkey(label, w, want):
    ok(vec(w['answer']) == [F(str(x)) for x in want], f'{label}: key {w["answer"]} vs {want}')


def vslip(label, w, sid, want):
    s = slips(w)
    ok(sid in s and vec(s[sid]) == [F(str(x)) for x in want], f'{label}: slip {sid} {s.get(sid)} vs {want}')


# ---------- exact linear algebra ----------
def fm(A):
    return [[F(str(x)) for x in r] for r in A]


def elim(A, b=None):
    """Elimination with a swap only at a zero pivot. Returns U, multipliers L, swaps, pivot columns, transformed b."""
    A = fm(A); m, nc = len(A), len(A[0])
    b = None if b is None else [F(str(x)) for x in b]
    L = [[F(int(i == j)) for j in range(m)] for i in range(m)]
    swaps, r, piv = 0, 0, []
    for c in range(nc):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None:
            continue
        if p != r:
            A[r], A[p] = A[p], A[r]; swaps += 1
            for j in range(r):
                L[r][j], L[p][j] = L[p][j], L[r][j]
            if b:
                b[r], b[p] = b[p], b[r]
        for i in range(r + 1, m):
            l = A[i][c] / A[r][c]; L[i][r] = l
            A[i] = [x - l * y for x, y in zip(A[i], A[r])]
            if b:
                b[i] -= l * b[r]
        piv.append(c); r += 1
        if r == m:
            break
    return A, L, swaps, piv, b


def rank(A):
    return len(elim(A)[3])


def det(A):
    U, _, sw, piv, _ = elim(A)
    if len(piv) < len(A):
        return F(0)
    d = F(1)
    for i in range(len(A)):
        d *= U[i][i]
    return -d if sw % 2 else d


def solve(A, b):
    return [F(x).limit_denominator(10**9) for x in np.linalg.solve(np.array(A, float), np.array(b, float))]


def mul(A, x):
    return [sum(F(str(a)) * F(str(v)) for a, v in zip(r, x)) for r in A]


def back(U, c):
    nn = len(U); x = [F(0)] * nn
    for i in reversed(range(nn)):
        x[i] = (F(str(c[i])) - sum(F(str(U[i][j])) * x[j] for j in range(i + 1, nn))) / F(str(U[i][i]))
    return x


def fwd(L, b):
    nn = len(L); c = [F(0)] * nn
    for i in range(nn):
        c[i] = (F(str(b[i])) - sum(F(str(L[i][j])) * c[j] for j in range(i))) / F(str(L[i][i]))
    return c


# =====================================================================================
# LEVEL 1
# =====================================================================================
L1 = 'l1-one-pivot-at-a-time'
w = W(L1, 'screens', 1); key('l1 s1', w, F(4, 2)); slip('l1 s1', w, 'plain', 1); slip('l1 s1', w, 'half', F(2, 4))
ok((4 - 2 * 1, 1 + 1, 11 - 1) == (2, 2, 10) and 4 - 2 * 0.5 == 3 and (1 + 2, 11 - 2) == (3, 9), 'l1 s1 lines 2x+2y=10, 3x, 3y=9')
A1 = [[2, 1, 1], [4, 3, 1], [-2, 2, -1]]; b1 = [6, 16, 3]
U, L, sw, piv, c = elim(A1, b1)
ok(U == fm([[2, 1, 1], [0, 1, -1], [0, 0, 3]]) and c == [6, 4, -3] and sw == 0, 'l1 U and c')
ok([L[1][0], L[2][0], L[2][1]] == [2, -1, 3], 'l1 multipliers 2, -1, 3')
w = W(L1, 'screens', 3); key('l1 s3', w, 2); slip('l1 s3', w, 'four', 4); slip('l1 s3', w, 'half', 0.5); slip('l1 s3', w, 'one', 1)
ok(4 - 4 * 2 == -4 and 4 - 0.5 * 2 == 3 and 4 - 2 == 2, 'l1 s3 slip leftovers -4, 3, 2')
table('l1 s4', W(L1, 'screens', 4), [0, 3, 0, 9])
w = W(L1, 'screens', 5); key('l1 s5', w, 3); slip('l1 s5', w, 'old', F(3, 3)); slip('l1 s5', w, 'inv', F(1, 3), 2e-3)
st = W(L1, 'screens', 6)['states']
has('l1 s6 target', st['s1']['tex'], '0 & 0 & 3 & -3'); has('l1 s6 row1', st['m-row1']['tex'], '-6 & 0 & -3 & -9'); has('l1 s6 plain', st['m-plain']['tex'], '0 & 2 & 1 & 5')
ok(back(U, c) == [2, 3, -1], 'l1 solution (2, 3, -1)')
Ab = [[1, 80, 0], [1, 100, 0], [1, 120, 20]]; U9, L9, _, _, c9 = elim(Ab, [10, 20, 50])
table('l1 s9', W(L1, 'screens', 9), U9[2] + [c9[2]]); ok(back(U9, c9) == [-30, F(1, 2), 1], 'l1 s9 b=-30, s=0.5, c=1')
choice('l1 q0', W(L1, 'quiz', 0), '$-2$'); choice('l1 q2', W(L1, 'quiz', 2), 'R_3 - 3R_2')
ok(elim([[1, 2, 1], [0, 2, -1], [0, 6, 4]])[0][2] == [0, 0, 7], 'l1 q2 row (0,0,7)')

L2 = 'l2-back-substitution'
U2 = [[2, 1, 1], [0, 1, -1], [0, 0, 3]]
w = W(L2, 'screens', 1); key('l2 s1', w, 3); slip('l2 s1', w, 'sign', 4 - (-1)); slip('l2 s1', w, 'ignore', 4)
w = W(L2, 'screens', 2); key('l2 s2', w, 2); slip('l2 s2', w, 'nodiv', 4); slip('l2 s2', w, 'zsign', F(6 - 3 - 1, 2)); slip('l2 s2', w, 'ignore', 3)
ok(back([[1, 2, -1], [0, 2, 3], [0, 0, 4]], [-3, 4, 8]) == [1, -1, 2], 'l2 s3 (1,-1,2)')
x = fwd([[2, 0, 0], [1, 1, 0], [1, -1, 1]], [6, 5, 0]); w = W(L2, 'screens', 4); key('l2 s4', w, x[2]); ok(x == [3, 2, -1], 'l2 s4 x')
ok(back([[1, -1, 2], [0, 3, -1], [0, 0, 2]], [-2, 5, -4]) == [3, 1, -2], 'l2 s5 (3,1,-2)')


def backsub_ops(nn):
    ops = 0
    for i in reversed(range(nn)):
        ops += (nn - 1 - i) + 1
    return ops


def elim_ops(nn):
    """Multiplications and divisions to reduce A alone (no right side)."""
    ops = 0
    for k in range(nn - 1):
        rows = nn - 1 - k
        ops += rows * (1 + rows)
    return ops


w = W(L2, 'screens', 6); key('l2 s6', w, backsub_ops(3)); slip('l2 s6', w, 'perrow', 3); slip('l2 s6', w, 'full', 9)
ok(all(backsub_ops(k) == k * (k + 1) // 2 for k in range(1, 60)), 'l2 s8 back substitution n(n+1)/2')
ok(all(elim_ops(k) == (k**3 - k) // 3 for k in range(1, 60)), 'h1 elimination (n^3-n)/3')
ok(backsub_ops(1000) == 500500 and abs(elim_ops(1000) / 1e9 - 1 / 3) < 1e-3, 'l2 s8 half a million against a third of a billion')
ok(all(k * (k - 1) // 2 + k * (k + 1) // 2 == k * k for k in range(1, 60)), 'l3: forward (unit diagonal) plus back substitution cost n^2')
has('l2 s8 key', W(L2, 'screens', 8)['answer'], 'n(n+1)')
G = [[1, 50, 55], [0, 4, 2], [0, 20, 40]]; Ug, Lg, _, _, cg = elim(G, [1250, 700, 8000])
xg = back(Ug, cg); table('l2 s9', W(L2, 'screens', 9), [xg[2], xg[1], xg[0]]); ok(Lg[2][1] == 5 and Ug[2] == [0, 0, 30] and cg[2] == 4500, 'l2 s9 30nB = 4500')
w = W(L2, 'quiz', 0); x = back([[2, 1, -1], [0, 3, 1], [0, 0, 2]], [3, 5, 4]); key('l2 q0', w, x[0]); slip('l2 q0', w, 'nodiv', 4); slip('l2 q0', w, 'zsign', F(3 - 1 - 2, 2))
w = W(L2, 'quiz', 1); key('l2 q1', w, backsub_ops(5)); slip('l2 q1', w, 'sq', 25); slip('l2 q1', w, 'lin', 5)
w = W(L2, 'quiz', 2); x = fwd([[3, 0, 0], [2, 1, 0], [1, -1, 2]], [6, 7, 1]); key('l2 q2', w, x[2]); slip('l2 q2', w, 'alone', 0.5)

L3 = 'l3-factorisation'
Lm = [[1, 0, 0], [2, 1, 0], [-1, 3, 1]]
ok([mul([list(r) for r in zip(*U2)], row) for row in Lm] == fm(A1), 'l3 LU = A')
table('l3 s0', W(L3, 'screens', 0), A1[1]); table('l3 s1', W(L3, 'screens', 1), [-1, 3, 1]); table('l3 s2', W(L3, 'screens', 2), [2, -1, 3])
w = W(L3, 'screens', 3); key('l3 s3', w, -1); slip('l3 s3', w, 'neg', 1 * 1 + 3 * -1 + 1 * 3); slip('l3 s3', w, 'diag', 3)
table('l3 s5', W(L3, 'screens', 5), fwd(Lm, b1))
Lh = [[1, 0, 0], [0, 1, 0], [0, 5, 1]]; Uh = [[1, 50, 55], [0, 4, 2], [0, 0, 30]]
ch = fwd(Lh, [600, 600, 6600]); xh = back(Uh, ch); table('l3 s8', W(L3, 'screens', 8), [ch[2], xh[2], xh[1], xh[0]])
w = W(L3, 'quiz', 2); key('l3 q2', w, -1 + 3 + 0); slip('l3 q2', w, 'neg', 1 + 3); slip('l3 q2', w, 'diag', 3)
w = W(L3, 'quiz', 3); Lq = [[1, 0, 0], [4, 1, 0], [-2, 1, 1]]; cq = fwd(Lq, [1, 7, 0]); key('l3 q3', w, cq[2]); slip('l3 q3', w, 'usedb', 0 + 2 - 7); slip('l3 q3', w, 'back', 0)

L4 = 'l4-zero-pivot'
A4 = [[0, 2, 1], [1, 1, 1], [2, 6, 3]]; U4, Lx, sw, _, c4 = elim(A4, [3, 2, 11])
ok(sw == 1 and U4 == fm([[1, 1, 1], [0, 2, 1], [0, 0, -1]]) and c4 == [2, 3, 1] and back(U4, c4) == [1, 2, -1], 'l4 s1 swap, U, solution')
ok([Lx[1][0], Lx[2][0], Lx[2][1]] == [0, 2, 2], 'l4 s2 l31 = l32 = 2')
st = W(L4, 'screens', 1)['states']; has('l4 m-row2', st['m-row2']['tex'], '2 & 2 & 1 & 5'); has('l4 m-big', st['m-big']['tex'], '0 & -4 & -3 & -5'); has('l4 m-sub', st['m-sub']['tex'], '1 & -1 & 0 & -1')
ok(rank([[1, 2, 1], [2, 4, 3], [3, 6, 5]]) == 2 and rank([[1, 2, 1], [2, 4, 3], [1, 3, 2]]) == 3, 'l4 s3 singular, s5 not')
ok(mul([[1, 2, 1], [2, 4, 3], [3, 6, 5]], [-2, 1, 0]) == [0, 0, 0], 'l4 s7 A(-2,1,0) = 0')


def sig(x, s=3):
    return 0.0 if x == 0 else float(f'{x:.{s - 1}e}')


def solve2_rounded(a, b):
    """2 by 2 elimination with every result rounded to 3 significant figures, no swap."""
    l = sig(a[1][0] / a[0][0]); u22 = sig(a[1][1] - sig(l * a[0][1])); c2 = sig(b[1] - sig(l * b[0]))
    y = sig(c2 / u22); x = sig(sig(b[0] - sig(a[0][1] * y)) / a[0][0])
    return x, y


x, y = solve2_rounded([[0.0001, 1], [1, 1]], [1, 2]); table('l4 s4', W(L4, 'screens', 4), [y, x])
x2, y2 = solve2_rounded([[1, 1], [0.0001, 1]], [2, 1]); ok((x2, y2) == (1.0, 1.0), 'l4 s4 swap first gives x = 1, y = 1')
xt = np.linalg.solve([[0.0001, 1], [1, 1]], [1, 2]); ok(abs(xt[0] - 1.0001) < 1e-7 and abs(xt[1] - 0.9999) < 1e-7, 'l4 s4 true solution')
ok(-9999 == 1 - 10000 and sig(-9999) == -10000 and sig(-9998) == -10000, 'l4 s4 rounding of -9999 and -9998')
# Partial pivoting: LAPACK (NumPy, SciPy) takes the largest |entry| at or below the pivot place; multipliers at most 1.
import scipy.linalg as sla
rng = np.random.default_rng(14); worst = 0.0; agree = True
for _ in range(400):
    M = rng.normal(size=(6, 6)); P, Lp, Up = sla.lu(M); worst = max(worst, np.abs(Lp).max())
    agree &= int(np.argmax(np.abs(M[:, 0]))) == int(np.argmax(P[:, 0]))
ok(worst <= 1 + 1e-12 and agree, 'l4 partial pivoting: largest |entry| swapped up, every multiplier at most 1')
choice('l4 s6', W(L4, 'screens', 6), 'Row 2')
# Same-expiry Black-Scholes calls at one volatility: vega = S^2 sigma T gamma, the same multiple for every strike.
from scipy.stats import norm


def greeks(S, K, T, s, r=0.0):
    d1 = (math.log(S / K) + (r + s * s / 2) * T) / (s * math.sqrt(T))
    return norm.pdf(d1) / (S * s * math.sqrt(T)), S * norm.pdf(d1) * math.sqrt(T)


ratios = [greeks(100, K, 0.25, 0.2)[1] / greeks(100, K, 0.25, 0.2)[0] for K in (80, 95, 100, 110, 130)]
ok(max(ratios) - min(ratios) < 1e-8 and abs(ratios[0] - 100**2 * 0.2 * 0.25) < 1e-8, 'l4 s8 same-expiry vega is a fixed multiple of gamma')
g1, v1 = greeks(100, 100, 0.25, 0.2); g2, v2 = greeks(100, 100, 1.0, 0.2); ok(abs(v1 / g1 - v2 / g2) > 1, 'l4 s8 a second expiry breaks the lockstep')
ok((20 - 5 * 4, 15 - 5 * 3, 8000 - 5 * 700) == (0, 0, 4500), 'l4 s8 row 0 = 4500'); choice('l4 s8', W(L4, 'screens', 8), '0 = 4500')
choice('l4 q4', W(L4, 'quiz', 4), '\\mathbf{I}')
# FINDING: "the largest entry" where the lesson's own slip line says the largest value is the wrong pick; LAPACK compares sizes at or below the pivot place.
col = [0.001, -3, 2]; three = [node(L4, 'screens', 4, 'explain', 'text'), node(L4, 'quiz', 3, 'prose'), node('homework-1', 'items', 5, 'explain', 'text')]
ok(int(np.argmax(col)) == int(np.argmax(np.abs(col))) or all('in size' in t for t in three), 'l4 s4 explain, l4 q-why-pivot prose, homework-1 h-rounding explain: "largest entry" picks 2 from (0.001, -3, 2); partial pivoting picks -3, the largest in size', 'FINDING 9')

R1 = 'review-1'
w = W(R1, 'items', 0); key('r1 0', w, F(-2, 4)); slip('r1 0', w, 'inv', F(4, -2)); slip('r1 0', w, 'sign', 0.5); slip('r1 0', w, 'row3', F(8, 4))
table('r1 1', W(R1, 'items', 1), [8 - 8, 0 - 4, 1 + 2, 10 - 6]); table('r1 2', W(R1, 'items', 2), back([[3, -1, 2], [0, 2, -1], [0, 0, 4]], [2, 5, -4]))
w = W(R1, 'items', 3); key('r1 3', w, backsub_ops(4)); slip('r1 3', w, 'sq', 16); slip('r1 3', w, 'lin', 4); slip('r1 3', w, 'nodiv', 0 + 1 + 2 + 3)
w = W(R1, 'items', 5); cq = fwd(Lm, [4, 10, 7]); key('r1 5', w, cq[2]); slip('r1 5', w, 'usedb', 7 + 4 - 3 * 10); slip('r1 5', w, 'back', 7)
ok(rank([[1, 2, 3], [0, 0, 4], [0, 0, 5]]) == 2 and rank([[1, 2, 3], [0, 0, 4], [0, 6, 5]]) == 3 and rank([[1, 2, 3], [0, 1, 4], [0, 0, 0.001]]) == 3, 'r1 7 which is singular')
Ar = [[1, 2, -1], [3, 5, -1], [-2, -3, 2]]; Ur, Lr, _, _, cr = elim(Ar, [2, 10, -2]); table('r1 8', W(R1, 'items', 8), back(Ur, cr))
ok([Lr[1][0], Lr[2][0], Lr[2][1]] == [3, -2, -1] and Ur[2] == [0, 0, 2] and cr[2] == 6, 'r1 8 multipliers and last row')

H1 = 'homework-1'
Uh1 = elim([[1, 1, 2], [2, 3, 3], [-1, 1, 1]])[0]; table('h1 0', W(H1, 'items', 0), [Uh1[1][1], Uh1[1][2], Uh1[2][2]])
table('h1 1', W(H1, 'items', 1), back([[2, -1, 3], [0, 4, 1], [0, 0, -2]], [-1, 0.5, 3]), 1e-9)
Ah = [[2, 1, 0], [6, 4, 1], [-4, 1, 5]]; Uq, Lq2, _, _, _ = elim(Ah); table('h1 2', W(H1, 'items', 2), [Lq2[1][0], Lq2[2][0], Lq2[2][1], Uq[2][2]])
cc = fwd(Lq2, [4, 13, 3]); xx = back(Uq, cc); table('h1 3', W(H1, 'items', 3), xx); ok(cc == [4, 1, 8] and mul(Ah, xx) == [4, 13, 3], 'h1 3 c and check')
Up, Lp2, sw, _, _ = elim([[0, 1, 2], [1, 2, 1], [2, 7, 9]]); table('h1 4', W(H1, 'items', 4), [Lp2[1][0], Lp2[2][0], Lp2[2][1], Up[2][2]]); ok(sw == 1, 'h1 4 one swap')
xa, _ = solve2_rounded([[0.0001, 1], [1, 2]], [1, 4]); xb, _ = solve2_rounded([[1, 2], [0.0001, 1]], [4, 1]); table('h1 5', W(H1, 'items', 5), [xa, xb])
xt = np.linalg.solve([[0.0001, 1], [1, 2]], [1, 4]); ok(abs(xt[0] - 2.0004) < 1e-4 and abs(xt[1] - 0.9998) < 1e-4, 'h1 5 exact answer')
V = 5 * 700; nA = F(700 - 3 * 100, 4); table('h1 6', W(H1, 'items', 6), [V, nA, 1250 - 50 * nA - 30 * 100])
has('h1 8 key', W(H1, 'items', 8)['answer'], 'n(n-1)')
Al = [[2, 1, 1], [4, -6, 0], [-2, 7, 2]]; Ul, Ll, _, _, _ = elim(Al)
ok([Ll[1][0], Ll[2][0], Ll[2][1]] == [2, -1, -1] and Ul == fm([[2, 1, 1], [0, -8, -2], [0, 0, 1]]), 'h1 9 factors')
ok(back(Ul, fwd(Ll, [5, -2, 9])) == [1, 1, 2] and back(Ul, fwd(Ll, [1, 4, -4])) == [1, 0, -1], 'h1 9 both right sides')

P1 = 'problems-1'
p = lambda i, j: node(P1, 'items', i, 'parts', j)['widget']
Af = [[2, 2, 4], [6, 8, 13], [1, 5, 5]]; bf = [19, 64, 26.5]; Uf, Lf, _, _, cf = elim(Af, bf); xf = back(Uf, cf)
vkey('p1 0.0', p(0, 0), [0, 4, 3, 17]); vslip('p1 0.0', p(0, 0), 'upside-down', [1 - 4, 5 - 4, 5 - 8, 26.5 - 38]); vslip('p1 0.0', p(0, 0), 'added', [2, 6, 7, 36])
key('p1 0.1', p(0, 1), xf[2]); slip('p1 0.1', p(0, 1), 'cost-kept', 17); key('p1 0.2', p(0, 2), xf[1]); slip('p1 0.2', p(0, 2), 'no-subtract', 3.5); slip('p1 0.2', p(0, 2), 'added', 5)
key('p1 0.3', p(0, 3), xf[0]); slip('p1 0.3', p(0, 3), 'coefficients', F(19 - 2 - 3, 2)); slip('p1 0.3', p(0, 3), 'no-divide', 3)
key('p1 0.4', p(0, 4), 4 * xf[0] + 3 * xf[1] + 2 * xf[2]); slip('p1 0.4', p(0, 4), 'carried', 4 * 7 + 6 + 6); slip('p1 0.4', p(0, 4), 'counts-swapped', 2 * 1.5 + 6 + 12)
At = [[2, 2, 2], [6, 7, 9], [1, 3, 9]]; Ut, Lt, _, _, _ = elim(At)
ok(pm(p(1, 0)['answer']) == Lt, 'p1 1.0 L'); ct = fwd(Lt, [12, 41, 18]); vkey('p1 1.1', p(1, 1), ct)
vslip('p1 1.1', p(1, 1), 'signs', [12, 41 + 36, 18 + 6 + 2 * 77]); vslip('p1 1.1', p(1, 1), 'stale', [12, 5, 18 - 6 - 15])
vkey('p1 1.2', p(1, 2), back(Ut, ct)); vslip('p1 1.2', p(1, 2), 'b-not-c', back(Ut, [12, 41, 18])); vslip('p1 1.2', p(1, 2), 'no-divide', [12 - 2 * -1 - 2 * 2, 5 - 3 * 2, 2])
ex = back(Ut, fwd(Lt, [10, 38, 25])); vkey('p1 1.3', p(1, 3), [a + b for a, b in zip(back(Ut, ct), ex)]); vslip('p1 1.3', p(1, 3), 'extra-only', ex); vslip('p1 1.3', p(1, 3), 'added-c', [13, 10, 5])
Ac = [[0, 3, 2], [4, 1, 1], [0, 6, 7]]; Uc, Lc, sw, _, cc = elim(Ac, [18, 15, 45])
ok(sw == 1 and pm(p(2, 1)['answer']) == Lc and pm(p(2, 0)['answer']) == fm([[0, 1, 0], [1, 0, 0], [0, 0, 1]]), 'p1 2 P and L')
vkey('p1 2.2', p(2, 2), cc); vslip('p1 2.2', p(2, 2), 'unswapped', [18, 15, 45 - 30]); vslip('p1 2.2', p(2, 2), 'signs', [15, 18, 45 + 36])
xc = back(Uc, cc); vkey('p1 2.3', p(2, 3), xc); vslip('p1 2.3', p(2, 3), 'no-divide', [15 - 0 - 9, 18 - 2 * 9, 9]); key('p1 2.4', p(2, 4), 5 * xc[0] + 2 * xc[1] + 4 * xc[2]); slip('p1 2.4', p(2, 4), 'reversed', 15 + 8 + 8)
key('p1 3.1', p(3, 1), 2); slip('p1 3.1', p(3, 1), 'triple', 3)
ok(rank([[2, 1, 3], [6, 3, 10], [4, 2, 9]]) == 2 and (110 - 105, 85 - 70) == (5, 15), 'p1 3.2 k = 2 singular, costs 5 and 15')
xr = solve([[2, 1, 3], [6, 3, 10], [4, 4, 9]], [35, 110, 101]); key('p1 3.3', p(3, 3), xr[1]); slip('p1 3.3', p(3, 3), 'no-z', 15.5); slip('p1 3.3', p(3, 3), 'cost-kept', F(101 - 15, 2))
vkey('p1 3.4', p(3, 4), xr); vslip('p1 3.4', p(3, 4), 'carried', [F(35 - 15, 2) - F(31, 4), 15.5, 5]); vslip('p1 3.4', p(3, 4), 'no-divide', [12, 8, 5])

# Fluency families: redraw each template and recompute key and slips from the named mistake.
def draw(fam, rnd):
    while True:
        v = {}
        for k, spec in fam['vars'].items():
            if 'int' in spec:
                while True:
                    x = rnd.randint(*spec['int'])
                    if x not in spec.get('not', []):
                        break
                v[k] = x
            else:
                x = rnd.choice(spec['pick'])
                if 'as' in spec:
                    for nm, val in zip(spec['as'], x):
                        v[nm] = val
                else:
                    v[k] = x
        env = dict(v, abs=abs)
        for k, e in fam.get('let', {}).items():
            env[k] = eval(e.replace('^', '**').replace('/', '*F(1)/'), {'F': F}, env)
        if all(eval(c, {}, env) for c in fam.get('where', [])):
            return env


rnd = random.Random(1404)
fb = node('fluency-l2-back-substitution', 'families'); good = True
for _ in range(300):
    e = draw(fb[0], rnd); x = back([[e['a'], e['b'], e['c']], [0, e['e'], e['f']], [0, 0, e['g']]], [e['r1'], e['r2'], e['r3']])
    good &= x == [e['x0'], e['y0'], e['z0']]
    ys = F(e['r2'] + e['f'] * e['z0'], e['e']); good &= ys == e['ys'] and F(e['r1']) - e['b'] * ys - e['c'] * e['z0'] == e['a'] * e['xs'] and ys != e['y0']
    e = draw(fb[1], rnd); x = fwd([[e['a'], 0, 0], [e['b'], e['e'], 0], [e['c'], e['f'], e['g']]], [e['r1'], e['r2'], e['r3']])
    good &= x == [e['x0'], e['y0'], e['z0']]
    ys = F(e['r2'] + e['b'] * e['x0'], e['e']); good &= ys == e['ys'] and F(e['r3']) - e['c'] * e['x0'] - e['f'] * ys == e['g'] * e['zs']
ok(good, 'fluency l2: keys and sign slips over 300 draws')
fd = node('fluency-l10-computing-dets', 'families'); good = True
for _ in range(300):
    e = draw(fd[0], rnd); M = [[e['a'], e['b'], e['c']], [e['d'], e['e'], e['f']], [e['g'], e['h'], e['k']]]
    good &= det(M) == e['key'] == round(np.linalg.det(np.array(M, float))) and len({e['key'], e['plus'], e['minus']}) == 3
    e = draw(fd[1], rnd); good &= e['key'] == -e['k'] * e['dd'] and e['kd'] == e['k'] * e['dd'] and e['km'] == e['key'] * e['m'] and len({e['key'], e['kd'], e['nd'], e['km']}) >= 3
    e = draw(fd[2], rnd); good &= e['key'] == (-1) ** e['s'] * e['p1'] * e['p2'] * e['p3'] and e['sum'] not in (e['key'], e['prod'], e['neg'])
ok(good, 'fluency l10: keys and slips over 300 draws')

# =====================================================================================
# LEVEL 2
# =====================================================================================
L5 = 'l5-everything-reachable'
ok(mul([[2, 1], [1, 2]], [1, 2]) == [4, 5] and mul([[2, 1], [1, 2]], [2, 1]) == [5, 4] and mul([[2, 1], [1, 2]], [4, 5]) == [13, 14] and mul([[2, 1], [1, 2]], [1.5, 1]) == [4, 3.5], 'l5 s0 options')
choice('l5 s0', W(L5, 'screens', 0), 'x_1 = 1,\\ x_2 = 2'); ok(sorted(W(L5, 'screens', 2)['answer']) == ['O', 'P', 'Q'], 'l5 s2 points on y = 2x'); choice('l5 s3', W(L5, 'screens', 3), '(2, 3, 5)')
w = W(L5, 'screens', 4); key('l5 s4', w, 4 + -1); slip('l5 s4', w, 'sign', 4 - -1)
ok(rank([[1, 0, 1], [0, 1, 1], [1, 1, 2]]) == 2 and rank([[1, 0, 1, 1], [0, 1, 1, 1], [1, 1, 2, 1]]) == 3, 'l5 s5 b = (1,1,1) unreachable')
S5 = [[10, 0], [0, 5], [2, 1]]
reach = lambda S, e: rank([r + [x] for r, x in zip(S, e)]) == rank(S)
ok(reach(S5, [-30, 10, -4]) and not reach(S5, [-30, 10, -6]) and not reach(S5, [0, 0, 5]) and not reach(S5, [-30, 10, 0]), 'l5 s8 hedgeable books'); choice('l5 s8', W(L5, 'screens', 8), '(-30, 10, -4)')
ok(mul(S5, [3, -2]) == [30, -10, 4], 'l5 s8 3 futures and -2 swaps')
w = W(L5, 'quiz', 1); key('l5 q1', w, 3 * 1 + 4 * 2); slip('l5 q1', w, 'copied', 3 * 5 + 4 * 2); slip('l5 q1', w, 'sum', 7)
# FINDING: "always a line, a plane or more" leaves out the zero matrix, whose column space is the single point 0.
txt5 = node(L5, 'summary', 'ideas')[1] + node(L5, 'quiz', 3, 'explain', 'text')
ok(rank([[0, 0], [0, 0]]) != 0 or txt5.count('origin alone') == 2, 'l5 summary and q-sum-reachable: the column space of the zero matrix is {0}, not "a line, a plane or more"', 'FINDING 6')

L6 = 'l6-inputs-to-zero'
A6 = [[1, 2], [2, 4]]; ok(mul(A6, [2, -1]) == [0, 0] and mul(A6, [1, -1]) == [-1, -2] and mul(A6, [-1, 2]) == [3, 6] and mul(A6, [4, -2]) == [0, 0], 'l6 s0 and s1 options')
table('l6 s3', W(L6, 'screens', 3), [-2, -3]); P6 = [[1, 2, 3], [2, 4, 6]]
got = sorted(o['text'] for o in correct(W(L6, 'screens', 4))); ok(got == sorted(['$(1, 1, -1)$', '$(3, 0, -1)$', '$(0, 0, 0)$']) and all(mul(P6, v) == [0, 0] for v in ([1, 1, -1], [3, 0, -1])) and mul(P6, [1, 1, 1])[0] == 6 and mul(P6, [2, 1, 0])[0] == 4, 'l6 s4 nullspace members')
ok(mul([[1, -1], [-2, 2]], [1, 1]) == [0, 0] and mul([[1, -1], [-2, 2]], [1, -1]) == [2, -4], 'l6 s6 trap')
E = [[1.2, 0.8, 1.0], [0.5, -0.5, 0]]; w = W(L6, 'screens', 9); key('l6 s9', w, -(1.2 * 10000 + 0.8 * 10000)); slip('l6 s9', w, 'beta-only', -12000); slip('l6 s9', w, 'sign', 20000); slip('l6 s9', w, 'one-for-one', -10000)
ok(all(abs(float(v)) < 1e-9 for v in mul(E, [10000, 10000, -20000])), 'l6 s9 trade in N(E)')
w = W(L6, 'quiz', 1); key('l6 q1', w, -2); slip('l6 q1', w, 'row2', 1)
# Rank plus nullity, and the special solutions as a basis, on random integer matrices.
good = True
for _ in range(300):
    m_, n_ = rnd.randint(1, 5), rnd.randint(1, 6); M = [[rnd.randint(-2, 2) for _ in range(n_)] for _ in range(m_)]
    U_, _, _, piv, _ = elim(M); free = [c for c in range(n_) if c not in piv]; sols = []
    for fcol in free:
        x = [F(0)] * n_; x[fcol] = F(1)
        for i in reversed(range(len(piv))):
            x[piv[i]] = -sum(U_[i][j] * x[j] for j in range(piv[i] + 1, n_)) / U_[i][piv[i]]
        good &= all(v == 0 for v in mul(M, x)); sols.append(x)
    good &= len(piv) + len(free) == n_ and (not sols or rank(sols) == len(free)) and rank(M) == rank([list(r) for r in zip(*M)])
ok(good, 'l6 to l8: r + dim N = n, special solutions independent, row rank = column rank (300 random matrices)')

L7 = 'l7-bases'
ok(sorted(W(L7, 'screens', 0)['answer']) == ['u', 'v', 'w'] and (2 + 1, 1 + 3) == (3, 4), 'l7 s0 w = u + v')
key('l7 s3', W(L7, 'screens', 3), rank([[1, 0, 1], [1, 1, 0], [0, 1, 1]])); key('l7 s4', W(L7, 'screens', 4), 2)
ok(elim([[2, 1, 3], [1, 3, 4]])[0][1] == [0, F(5, 2), F(5, 2)], 'l7 s4 reduced row (0, 2.5, 2.5)')
R7 = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]; ok(rank(R7) == 2 and mul(R7, [1, -2, 1]) == [0, 0, 0] and mul(R7, [-1, 2, 0]) == [7, 8, 9], 'l7 s5 a1 - 2a2 + a3 = 0')
ok(mul([[1, 1], [1, -1]], [2, 1]) == [3, 1] and mul([[1, 1], [1, -1]], [3, 1]) == [4, 2] and mul([[1, 1], [1, -1]], [1, 2]) == [3, -1], 'l7 s6 basis weights')
w = W(L7, 'screens', 9); key('l7 s9', w, 0.8 - 0.6, 1e-9); slip('l7 s9', w, 'sign', -0.2); rows = node(L7, 'screens', 9, 'canvas', 'params', 'rows')
ok(all(abs(float(r[2]) - float(r[1]) - float(r[3])) < 1e-9 for r in rows), 'l7 s9 table SMB = S - L')
fit = lambda l: [l[0] * float(r[1]) + l[1] * float(r[2]) + l[2] * float(r[3]) for r in rows]
ok(np.allclose(fit((0.6, 0.4, 0)), fit((0.8, 0.2, 0.2))) and not np.allclose(fit((0.6, 0.4, 0)), fit((0.8, 0.2, -0.2))), 'l7 s9 identical fitted returns')
w = W(L7, 'quiz', 1); key('l7 q1', w, 6); slip('l7 q1', w, 'add', 5); slip('l7 q1', w, 'flip', 1.5)

L8 = 'l8-real-directions'
A8 = [[1, 2, 1], [2, 4, 3], [3, 6, 4]]; U8, _, _, piv8, c8 = elim(A8, [1, 2, 4])
ok(U8 == fm([[1, 2, 1], [0, 0, 1], [0, 0, 0]]) and piv8 == [0, 2] and c8 == [1, 0, 1] and sorted(W(L8, 'screens', 1)['answer']) == ['U-0-0', 'U-1-2'], 'l8 s1 pivots, s3 b -> (1,0,1)')
ok(elim(A8, [2, 5, 7])[4] == [2, 1, 0] and mul(A8, [1, 0, 1]) == [2, 5, 7] and mul(A8, [-2, 1, 0]) == [0, 0, 0], 'l8 s4 particular and special solution')
key('l8 s5', W(L8, 'screens', 5), rank([[1, -1, 2], [-2, 2, -4], [3, -3, 6]]))
t = W(L8, 'screens', 7)['rows']; nums = [[c['answer'] for c in r if isinstance(c, dict)] for r in t]
mats = ([[1, 2, 3], [2, 4, 6]], [[1, 1], [1, 2]], R7)
ok(all(row[0] == rank(M) and row[1] == len(M[0]) - rank(M) and row[2] == ('one' if rank(M) == len(M[0]) else 'many') for row, M in zip(nums, mats)), 'l8 s7 table')
w = W(L8, 'screens', 10)
ns = {}; exec(w['solution'], ns)
ok(all(str(eval(t_['call'], ns)) == t_['expect'] for t_ in w['tests']), 'l8 s10 solution passes its 9 tests')
# Starter: loads without error, then the first test raises inside the call (so the grader key is test-1, not error).
ns0 = {}; exec(w['starter'], ns0); raised = False
try:
    eval(w['tests'][0]['call'], ns0)
except TypeError:
    raised = True
ok(raised, 'l8 s10 starter loads and fails at call time')
ok('...' not in node(L8, 'screens', 10, 'feedback', 'byKey').get('error', ''), 'l8 s10 byKey.error blames an unreplaced "..." but that case grades as test-1 (error fires only on a load failure)', 'FINDING 4')
# A wrong program: "hedgeable when rank([S e]) is below the number of risk factors".
mut = dict(ns); exec("def can_hedge(S, e):\n    S = np.array(S, dtype=float)\n    return bool(np.linalg.matrix_rank(np.column_stack([S, e])) < S.shape[0])\n", mut)
passes = all(str(eval(t_['call'], mut)) == t_['expect'] for t_ in w['tests'])
wrong_elsewhere = mut['can_hedge']([[1, 0], [0, 1]], [3, 4]) is False and ns['can_hedge']([[1, 0], [0, 1]], [3, 4]) is True and mut['can_hedge']([[1], [0], [0]], [0, 1, 0]) is True
ok(wrong_elsewhere, 'l8 s10 mutant is wrong on a full-row-rank S and on a 3 by 1 S')
ok(not passes, 'l8 s10 a wrong can_hedge (rank([S e]) < rows) passes all 9 hidden tests', 'FINDING 1')
# matrix_rank is an SVD count with a tolerance, not a pivot count: a pivot of 4.4e-16 survives elimination but not the tolerance.
Mt = [[1.0, 1.0], [1.0, 1.0 + 4 * np.finfo(float).eps / 2 * 1]]
ok(Mt[1][1] - Mt[0][1] * (Mt[1][0] / Mt[0][0]) != 0 and np.linalg.matrix_rank(np.array(Mt)) == 1, 'l8 s10 matrix_rank uses singular values with a tolerance (informational)')
ok('counts pivots' not in node(L8, 'screens', 10, 'explain', 'text'), 'l8 s10 explain says matrix_rank "counts pivots"; NumPy counts singular values above a tolerance', 'FINDING 7')
key('l8 q0', W(L8, 'quiz', 0), rank([[2, 4], [1, 2], [3, 6]])); key('l8 q1', W(L8, 'quiz', 1), 4 - 2)

R2 = 'review-2'
table('r2 1', W(R2, 'items', 1), [-2, 1]); key('r2 3', W(R2, 'items', 3), rank([[1, 3], [2, 6], [-1, -3]])); key('r2 5', W(R2, 'items', 5), 5 - 2)
ok(rank([[1, 0, 1], [2, 1, 3], [3, 1, 4]]) == 2 and rank([[1, 0, 1], [2, 1, 3], [3, 1, 3]]) == 3, 'r2 6 k = 4'); key('r2 6', W(R2, 'items', 6), 4)
key('r2 7', W(R2, 'items', 7), rank([[1, 0, 2], [0, 1, -1], [1, 1, 1]]))
w = W(R2, 'items', 8); key('r2 8', w, -(2 * 2 + 1 * -3), 1e-9); slip('r2 8', w, 'future-only', -4); ok(reach(S5, [-20, 15, -1]), 'r2 8 reachable')
w = W(R2, 'items', 9); key('r2 9', w, -(12000 + 12000) / 1.5, 1e-6); slip('r2 9', w, 'pounds', -30000); slip('r2 9', w, 'no-divide', -24000)

H2 = 'homework-2'
w = W(H2, 'items', 0); key('h2 0', w, 2 * 3 - 1); slip('h2 0', w, 'sign', 7); slip('h2 0', w, 'sum', 4)
ok(mul([[1, 2, 0], [2, 4, 1], [3, 6, 1]], [-2, 1, 0]) == [0, 0, 0], 'h2 1 special solution'); table('h2 1', W(H2, 'items', 1), [-2, 0])
ok(rank([[1, 2, 3], [2, 5, 7], [1, 3, 4]]) == 2 and rank([[1, 2, 3], [2, 5, 7], [1, 3, 3]]) == 3 and rank([[1, 2, 3], [2, 5, 7], [1, 3, 10]]) == 3, 'h2 3 rank 2 only at k = 4'); key('h2 3', W(H2, 'items', 3), 4)
ok(elim([[1, 2, 3], [2, 5, 7], [1, 3, 4]], [1, 3, 2])[4] == [1, 1, 0], 'h2 4 t = 2'); key('h2 4', W(H2, 'items', 4), 2)
S6 = [[1, 2, 0], [2, 1, 3], [4, 5, 3]]; ok(reach(S6, [2, 1, 5]) and not reach(S6, [2, 1, 3]) and not reach(S6, [2, 1, 8]), 'h2 5 c = 5'); key('h2 5', W(H2, 'items', 5), 5)

P2 = 'problems-2'
p = lambda i, j: node(P2, 'items', i, 'parts', j)['widget']
Ae = [[2, 0, -1, 0], [6, 0, 0, -2], [1, 2, -2, -1]]; key('p2 0.0', p(0, 0), rank(Ae)); key('p2 0.1', p(0, 1), 4 - rank(Ae))
sp = vec(p(0, 2)['answer']); ok(mul(Ae, sp) == [0, 0, 0] and sp[3] == 1, 'p2 0.2 special solution'); vkey('p2 0.3', p(0, 3), [3 * v for v in sp])
Apos = [[2, 0, 1, 0], [6, 0, 0, 2], [1, 2, 2, 1]]; ok(mul(Apos, vec(slips(p(0, 2))['no-minus'])) == [0, 0, 0], 'p2 0.2 slip no-minus')
Mg = lambda k: [[1, 1, 0], [0, 1, 2], [2, 0, k]]; ok(rank(Mg(-4)) == 2 and rank(Mg(4)) == 3 and rank(Mg(0)) == 3, 'p2 1.0 k = -4'); key('p2 1.0', p(1, 0), -4)
vkey('p2 1.1', p(1, 1), [-2, 2]); ok(mul([[1, 1], [0, 1], [2, 0]], [-2, 2]) == [0, 2, -4], 'p2 1.1 check')
key('p2 1.2', p(1, 2), 2 * 4); slip('p2 1.2', p(1, 2), 'half-step', 12); vkey('p2 1.3', p(1, 3), [6, 0, 1]); ok(mul(Mg(-4), [6, 0, 1]) == [6, 2, 8] and mul(Mg(-4), [2, -2, 1]) == [0, 0, 0], 'p2 1.3 check')
vslip('p2 1.3', p(1, 3), 'sign', [4 - 2, 2 + 2, 1])
Sf = [[1, 0, 1], [-1, 1, -2], [0, -1, 1]]; key('p2 2.0', p(2, 0), rank(Sf)); vkey('p2 2.1', p(2, 1), [-1, 1, 1]); ok(mul(Sf, [-1, 1, 1]) == [0, 0, 0] and mul(Sf, [1, -1, 1]) == [2, -4, 2], 'p2 2.1 check')
key('p2 2.2', p(2, 2), -3); slip('p2 2.2', p(2, 2), 'stale-rhs', 2); ok(reach(Sf, [5, -2, -3]) and not reach(Sf, [5, -2, 3]), 'p2 2.2 reach')
vkey('p2 2.3', p(2, 3), [5, 3, 0]); vkey('p2 2.4', p(2, 4), [3, 5, 2]); ok(mul(Sf, [5, 3, 0]) == mul(Sf, [3, 5, 2]) == [5, -2, -3] and mul(Sf, [7, 1, 2]) == [9, -10, 1], 'p2 2.3, 2.4 check')
Ah2 = [[20, 50, 100], [1, 1, 1]]; key('p2 3.0', p(3, 0), rank(Ah2)); vkey('p2 3.1', p(3, 1), [5, -8, 3]); ok(mul(Ah2, [5, -8, 3]) == [0, 0] and mul(Ah2, [-5, 8, 3])[0] == 600, 'p2 3.1 swap')
vkey('p2 3.2', p(3, 2), [6, 3, 1]); ways = [(a, b, c_) for a in range(11) for b in range(11) for c_ in range(11) if a + b + c_ == 10 and 20 * a + 50 * b + 100 * c_ == 370]
ok(ways == [(6, 3, 1)] and mul(Ah2, [3, 6, 1])[0] == 460, 'p2 3.3 exactly one way to pay'); choice('p2 3.3', p(3, 3), 'One way')

# =====================================================================================
# LEVEL 3
# =====================================================================================
L9 = 'l9-area-scale'
d2 = lambda M: M[0][0] * M[1][1] - M[0][1] * M[1][0]
w = W(L9, 'screens', 0); key('l9 s0', w, F(3, 2)); ok(2 * 3 == 6, 'l9 s0 slip area 6')
w = W(L9, 'screens', 2); key('l9 s2', w, d2([[3, 1], [1, 2]])); slip('l9 s2', w, 'plus', 7); slip('l9 s2', w, 'diag', 6)


def shoelace(pts):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2


T9 = [[1, 1], [-1, 1]]; tri = [(0, 0), (2, 0), (0, 2)]; img = [tuple(mul(T9, q)) for q in tri]
w = W(L9, 'screens', 3); key('l9 s3', w, shoelace(img)); ok(img == [(0, 0), (2, -2), (2, 2)] and d2(T9) == 2, 'l9 s3 image triangle'); slip('l9 s3', w, 'same', 2); slip('l9 s3', w, 'squared', 8)
# Monte Carlo: |det| scales the area of an arbitrary region (a disc), 200,000 points.
rg = np.random.default_rng(9); good = True
for _ in range(5):
    M = rg.uniform(-2, 2, size=(2, 2)); pts = rg.uniform(-8, 8, size=(200000, 2)); pre = np.linalg.solve(M, pts.T).T
    est = (np.hypot(pre[:, 0], pre[:, 1]) < 1).mean() * 256; good &= abs(est - abs(np.linalg.det(M)) * math.pi) < 0.25
ok(good, 'l9 every area scales by |det| (Monte Carlo on a disc)')
ok([d2(M) for M in ([[1, 2], [3, 4]], [[2, 1], [1, 3]], [[-1, 0], [0, -1]], [[1, -2], [1, 1]])] == [-2, 5, 1, 3], 'l9 s4 determinants'); choice('l9 s4', W(L9, 'screens', 4), '1 & 2')
HS = [[1 * 3 + 2 * 0, 2], [0, 1]]; w = W(L9, 'screens', 5); key('l9 s5', w, d2(HS)); slip('l9 s5', w, 'added', 4); slip('l9 s5', w, 'entry', 6)
choice('l9 s6', W(L9, 'screens', 6), '$1$')
good = True
for _ in range(200):
    k_ = rnd.randint(2, 4); A_ = [[rnd.randint(-3, 3) for _ in range(k_)] for _ in range(k_)]; B_ = [[rnd.randint(-3, 3) for _ in range(k_)] for _ in range(k_)]
    AB = [[sum(A_[i][t] * B_[t][j] for t in range(k_)) for j in range(k_)] for i in range(k_)]; sc = rnd.choice([-3, -2, 2, 3])
    good &= det(AB) == det(A_) * det(B_) and det([[sc * x for x in r] for r in A_]) == sc**k_ * det(A_)
    sw_ = [r[:] for r in A_]; sw_[0], sw_[1] = sw_[1], sw_[0]; ad = [r[:] for r in A_]; ad[1] = [x + sc * y for x, y in zip(ad[1], ad[0])]; rs = [r[:] for r in A_]; rs[0] = [sc * x for x in rs[0]]
    good &= det(sw_) == -det(A_) and det(ad) == det(A_) and det(rs) == sc * det(A_) and det([list(r) for r in zip(*A_)]) == det(A_)
ok(good, 'l9, l10: product rule, det(kA) = k^n det A, swap, add and scale rules, det of transpose (200 random matrices)')
w = W(L9, 'screens', 9); key('l9 s9', w, d2([[2, 0], [1, 3]])); slip('l9 s9', w, 'trace', 5); slip('l9 s9', w, 'added', 7)
w = W(L9, 'quiz', 0); key('l9 q0', w, d2([[4, 2], [1, 3]]) * 1.5); slip('l9 q0', w, 'plus', 14 * 1.5); slip('l9 q0', w, 'det-only', 10)
w = W(L9, 'quiz', 2); key('l9 q2', w, 3**2 * 2); slip('l9 q2', w, 'times-k', 6); slip('l9 q2', w, 'cubed', 54); w = W(L9, 'quiz', 3); key('l9 q3', w, 2 * 3 * 0.5); slip('l9 q3', w, 'sum', 5.5)

L10 = 'l10-computing-dets'
w = W(L10, 'screens', 0); key('l10 s0', w, det([[2, 0, 0], [0, 3, 1], [0, 2, 2]])); slip('l10 s0', w, 'added', 6); slip('l10 s0', w, 'plus', 2 * (6 + 2)); slip('l10 s0', w, 'block', 4)
A10 = [[2, 1, 1], [4, 5, 3], [-2, 2, 4]]
minor = lambda M, i, j: d2([[M[r][c] for c in range(3) if c != j] for r in range(3) if r != i])
ok([minor(A10, 0, j) for j in range(3)] == [14, 22, 18], 'l10 minors 14, 22, 18'); table('l10 s4', W(L10, 'screens', 4), [22, -22, 18, 18, det(A10)])
ok(det(A10) == 24 and 28 + 22 + 18 == 68 and elim(A10)[0] == fm([[2, 1, 1], [0, 3, 1], [0, 0, 4]]), 'l10 det 24, U, the 68 remark')
w = W(L10, 'screens', 2); key('l10 s2', w, det([[0, 2, 0], [3, 0, 1], [2, 0, 2]])); key('l10 s5', W(L10, 'screens', 5), 24); table('l10 s6', W(L10, 'screens', 6), [-24, 72, 24])
B10 = [[0, 2, 1], [3, 1, 2], [0, 4, 5]]; ok(det(B10) == -18 and elim(B10)[0] == fm([[3, 1, 2], [0, 2, 1], [0, 0, 3]]) and 0 - 2 * minor(B10, 0, 1) + minor(B10, 0, 2) == -18, 'l10 s7 det B'); choice('l10 s7', W(L10, 'screens', 7), '$-18$')
choice('l10 s8', W(L10, 'screens', 8), '$-10$')
W10 = [[1, 1, 0], [2, 3, 1], [1, 2, 4]]; w = W(L10, 'screens', 10); key('l10 s10', w, det(W10)); slip('l10 s10', w, 'nosign', 1 * minor(W10, 0, 0) + 1 * minor(W10, 0, 1)); slip('l10 s10', w, 'negative', -3)
w = W(L10, 'quiz', 0); key('l10 q0', w, det([[3, 0, 0], [5, -2, 0], [1, 4, 6]])); slip('l10 q0', w, 'sum', 7)
M10 = [[1, 2, 0], [3, -1, 2], [0, 1, 4]]; w = W(L10, 'quiz', 3); key('l10 q3', w, det(M10)); slip('l10 q3', w, 'nosign', minor(M10, 0, 0) + 2 * minor(M10, 0, 1))
# FINDING: "det = +/- product of the pivots" has no stated condition. With the lesson 8 meaning of pivot it fails on a singular matrix.
U8p = [U8[0][0], U8[1][2]]; txt10 = node(L10, 'screens', 8, 'prose') + node(L10, 'summary', 'ideas')[1]
ok(det(A8) == U8p[0] * U8p[1] or txt10.count('no pivot') + txt10.count('missing pivot') >= 2, 'l10 s8 and summary: A (lesson 8) has pivots 1 and 1, product 1, but det A = 0; the rule needs "a pivot in every column"', 'FINDING 3')

L11 = 'l11-squashed'
w = W(L11, 'screens', 0); key('l11 s0', w, F(1, 2)); ok(abs(2 * 0 - 1) == 1, 'l11 s0 slip: area 1 at d = 0')
N11 = [[2, 1], [1, 0.5]]; ok(mul(N11, [1, -2]) == [0, 0] and mul(N11, [1, 1]) == [3, 1.5] and mul(N11, [1, -0.5])[0] == 1.5 and W(L11, 'screens', 2)['points'][0]['target'] == [1, -2], 'l11 s1, s2')
table('l11 s3', W(L11, 'screens', 3), [-1, 2]); ok(mul([[1, 2], [4, 5], [7, 8]], [-1, 2]) == [3, 6, 9] and det([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 0, 'l11 s3')
Ck = lambda k: [[1, 2, 0], [0, 1, 1], [2, 1, k]]; w = W(L11, 'screens', 4); key('l11 s4', w, -3); ok(det(Ck(-3)) == 0 and det(Ck(3)) == 6 and all(det(Ck(k)) == k + 3 for k in range(-5, 6)), 'l11 s4 det = k + 3')
slip('l11 s4', w, 'nosign', 5); slip('l11 s4', w, 'first', 1); ok([1 - 2 * 2 * 0, 1 - 0, 1 - 2 * 2] == [1, 1, -3], 'l11 s4 column 3 = column 2 - 2 column 1')
S11 = 0.001 * np.eye(2); N = np.array([[1, 1], [1, 1.0001]])
ok(abs(np.linalg.det(S11) - 1e-6) < 1e-15 and abs(np.linalg.det(N) - 1e-4) < 1e-9 and abs(np.linalg.cond(S11) - 1) < 1e-9 and abs(np.linalg.cond(N) - 40000) < 400, 'l11 s5 determinants and condition numbers 1 and about 40,000')
ok(abs(np.linalg.cond(0.01 * np.eye(3)) - 1) < 1e-9 and abs(np.linalg.det(0.01 * np.eye(3)) - 1e-6) < 1e-15, 'l11 q3')
got = sorted(o['id'] for o in correct(W(L11, 'screens', 6))); ok(got == ['dep', 'noinv', 'null'], 'l11 s6 multi')
good = True
for _ in range(300):
    k_ = rnd.randint(2, 4); M = [[rnd.randint(-2, 2) for _ in range(k_)] for _ in range(k_)]; good &= (det(M) == 0) == (rank(M) < k_)
ok(good, 'l11 det = 0 exactly when the columns are dependent (300 random matrices)')
Sg = np.array([[0.04, 0.06], [0.06, 0.09]]); wv = np.array([3000, -2000.0]); w = W(L11, 'screens', 8); key('l11 s8', w, 0.2 * 3000 / 0.3, 1e-6); slip('l11 s8', w, 'inverted', 4500)
ok(np.allclose(Sg @ wv, 0) and abs(wv @ Sg @ wv) < 1e-6 and abs(0.04 * 0.09 - 0.06**2) < 1e-15, 'l11 s8 zero variance')
# FINDING: "if returns differ, scales it without limit". Differing returns of 2% and 3% make the riskless trade earn exactly zero;
# equal returns of 5% make it earn 50 a year. The condition is the return of the riskless trade, not a difference in returns.
mu_diff = np.array([0.02, 0.03]); mu_same = np.array([0.05, 0.05])
ok((abs(wv @ mu_diff) > 1e-9 and abs(wv @ mu_same) < 1e-9) or 'if returns differ' not in node(L11, 'screens', 8, 'explain', 'text'), 'l11 s8 explain: "if returns differ" is not the condition (2% and 3% give zero; 5% and 5% give 50)', 'FINDING 2')
ok(sorted(np.roots([1, 0, -4]).round(9).tolist()) == [-2, 2], 'l11 q1 roots')

L12 = 'l12-redundant-assets'
P12 = [[100, 80, 90], [100, 100, 100], [100, 130, 115]]; ok(mul([r[:2] for r in P12], [0.5, 0.5]) == [90, 100, 115] and rank(P12) == 2 and det(P12) == 0, 'l12 fund copy, rank 2')
table('l12 s0', W(L12, 'screens', 0), [0.5, 0.5]); w = W(L12, 'screens', 1); key('l12 s1', w, 0.5 * 95 + 0.5 * 100); slip('l12 s1', w, 'whole', 195); slip('l12 s1', w, 'average', (90 + 100 + 115) / 3, 0.01)
base = [[100, 80], [100, 100], [100, 130]]; red = {'fund': [90, 100, 115], 'geared': [60, 100, 160], 'digital': [0, 0, 100], 'note': [100, 90, 120]}
ok(sorted(o['id'] for o in correct(W(L12, 'screens', 3))) == sorted(k_ for k_, v in red.items() if reach(base, v)), 'l12 s3 redundant given bond and stock')
ok(mul(base, [-1, 2]) == [60, 100, 160] and mul(base, [1.4, -0.5]) == [100, 90, 75], 'l12 s3 geared copy, note fails Up at 75')
w = W(L12, 'screens', 4); key('l12 s4', w, 2 * 99 - 95 - 100); slip('l12 s4', w, 'per-fund', 1.5); ok([-2 * f + b + s for b, s, f in P12] == [0, 0, 0], 'l12 s4 net payoff zero')
Q = [[100, 70, 0], [100, 140, 50]]; ok(rank(Q) == 2 and mul([[70, 100], [140, 100]], [F(5, 7), F(-1, 2)]) == [0, 50], 'l12 s6 Q')
w = W(L12, 'screens', 7); ns = {}; exec(w['solution'], ns); ok(all(str(eval(t_['call'], ns)) == t_['expect'] for t_ in w['tests']), 'l12 s7 solution passes its 8 tests')
ok(all(int(t_['expect']) == len(eval(t_['call'].split('(', 1)[1][:-1])[0]) - rank(eval(t_['call'].split('(', 1)[1][:-1])) for t_ in w['tests']), 'l12 s7 expected values recomputed exactly')
ns0 = {}; exec(w['starter'], ns0); raised = False
try:
    eval(w['tests'][0]['call'], ns0)
except TypeError:
    raised = True
ok(raised, 'l12 s7 starter loads and fails at call time')
ok('...' not in node(L12, 'screens', 7, 'feedback', 'byKey').get('error', ''), 'l12 s7 byKey.error blames an unreplaced "..." but that case grades as test-1', 'FINDING 4')
for nm, src, first in (('rows', 'P.shape[0]', 3), ('maxshape', 'max(P.shape)', 6)):
    m_ = {}; exec(w['solution'].replace('P.shape[1]', src), m_); res = [str(eval(t_['call'], m_)) == t_['expect'] for t_ in w['tests']]
    ok(res.index(False) + 1 == first, f'l12 s7 mutant {nm} first fails test {first}')
# FINDING: by the lesson's own definition (a column that is a combination of the others) bond, stock and fund are each redundant: 3,
# while "redundant assets = assets - rank" gives 1. The formula counts assets that can be dropped together, not assets that fit the definition.
by_def = sum(reach([[v for j, v in enumerate(r) if j != c_] for r in P12], [r[c_] for r in P12]) for c_ in range(3))
txt12 = node(L12, 'screens', 8, 'prose') + node(L12, 'summary', 'ideas')[1]
ok(by_def == 3 - rank(P12) or txt12.count('dropped') >= 2, f'l12 definition against formula: {by_def} columns are combinations of the others, formula gives {3 - rank(P12)}', 'FINDING 5')
put = [[0, 80, 100], [0, 100, 100], [20, 120, 100]]; ok(mul(put, [1, -1, 1]) == [20, 0, 0], 'l12 s10 put = call - stock + bond'); table('l12 s10', W(L12, 'screens', 10), [1, -1, 1, 8.5 - 100 + 99])
ok(all(max(100 - s, 0) == max(s - 100, 0) - s + 100 for s in range(0, 301)), 'l12 s10 put-call parity identity')
w = W(L12, 'quiz', 0); key('l12 q0', w, 96 + 98); slip('l12 q0', w, 'payoff-avg', 200); key('l12 q3', W(L12, 'quiz', 3), 5 - 3)

R3 = 'review-3'
w = W(R3, 'items', 0); key('r3 0', w, d2([[3, 1], [2, 4]]) * 2); slip('r3 0', w, 'plus', 28); choice('r3 1', W(R3, 'items', 1), '$4$')
Ar3 = [[1, 2, 1], [3, 8, 1], [0, 4, 1]]; w = W(R3, 'items', 3); key('r3 3', w, det(Ar3)); slip('r3 3', w, 'nosign', minor(Ar3, 0, 0) + 2 * minor(Ar3, 0, 1) + minor(Ar3, 0, 2)); slip('r3 3', w, 'sum', 1 + 2 + 5)
table('r3 4', W(R3, 'items', 4), [3, -3, 6]); w = W(R3, 'items', 5); key('r3 5', w, 4); slip('r3 5', w, 'added', -4)
ok(mul([[1, 2], [3, 6]], [2, -1]) == [0, 0] and rank([[1, 2], [3, 6]]) == 1, 'r3 6')
Xb = [[100, 70], [100, 100], [100, 140]]; w = W(R3, 'items', 7); ok(mul(Xb, [-1, 2]) == [40, 100, 180], 'r3 7 payoffs'); key('r3 7', w, 2 * 101 - 96); slip('r3 7', w, 'added', 298); key('r3 8', W(R3, 'items', 8), 106 - 104)

H3 = 'homework-3'
Ah3 = [[2, -1, 3], [1, 0, 2], [4, 1, -1]]; w = W(H3, 'items', 0); key('h3 0', w, det(Ah3)); slip('h3 0', w, 'nosign', 2 * minor(Ah3, 0, 0) + abs(-1 * minor(Ah3, 0, 1)) + 3 * minor(Ah3, 0, 2))
ok([minor(Ah3, 0, j) for j in range(3)] == [-2, -9, 1], 'h3 0 minors -2, -9, 1')
w = W(H3, 'items', 1); key('h3 1', w, det([[0, 1, 2], [1, 0, 3], [4, -3, 8]])); key('h3 2', W(H3, 'items', 2), 2**3 * 5)
import sympy as sp
xs = sp.symbols('x'); ok(sp.expand(sp.Matrix([[xs, 2], [3, xs - 1]]).det() - sp.sympify(W(H3, 'items', 3)['answer'].replace('^', '**'))) == 0, 'h3 3 polynomial')
Ch = lambda k: [[1, 1, 1], [1, 2, 3], [1, 3, k]]; ok(det(Ch(5)) == 0 and all(det(Ch(k)) == k - 5 for k in range(0, 9)) and mul(Ch(5), [1, -2, 1]) == [0, 0, 0], 'h3 5'); table('h3 5', W(H3, 'items', 5), [5, 1, -2])
w = W(H3, 'items', 6); key('h3 6', w, 2 * 101.20 - 97 - 102, 1e-9); slip('h3 6', w, 'per-fund', 1.7); slip('h3 6', w, 'whole-copy', 101.2 - 199, 1e-6)
Pb = [[100, 80, 0], [100, 100, 0], [100, 120, 20]]; xb = solve(Pb, [0, 100, 0]); table('h3 7', W(H3, 'items', 7), xb + [xb[0] * 99 + xb[1] * 100 + xb[2] * F('8.5')])
prices = [sum(a * q for a, q in zip(solve(Pb, e_), [99, 100, F('8.5')])) for e_ in ([100, 0, 0], [0, 100, 0], [0, 0, 100])]
ok(det(Pb) == 40000 and prices == [F('37.5'), 19, F('42.5')] and sum(prices) == 99, 'h3 7 determinant 40,000, state bets 37.50, 19, 42.50')
Sm = np.array([[0.04, -0.06], [-0.06, 0.09]]); ok(np.allclose(Sm @ [3000, 2000], 0) and abs(0.0036 * (1 - 0.99**2) - 0.0000716) < 1e-7, 'h3 8 long 2,000, det at rho = -0.99')
rho = -0.99; S99 = np.array([[0.04, rho * 0.06], [rho * 0.06, 0.09]]); ok(np.linalg.cond(S99) > 200 and np.abs(np.linalg.inv(S99)).max() > 1000, 'h3 8 nearly singular: condition number above 200, inverse entries above 1,000')

P3 = 'problems-3'
p = lambda i, j: node(P3, 'items', i, 'parts', j)['widget']
Tk = lambda k: [[3, k], [2, 4]]; key('p3 0.0', p(0, 0), 5 * d2(Tk(2))); slip('p3 0.0', p(0, 0), 'plus', 5 * 16); slip('p3 0.0', p(0, 0), 'diagonal', 60); key('p3 0.1', p(0, 1), 6); ok(d2(Tk(6)) == 0 and d2(Tk(-6)) == 24, 'p3 0.1')
key('p3 0.2', p(0, 2), 4); vkey('p3 0.3', p(0, 3), [2, -1]); ok(mul(Tk(6), [2, -1]) == [0, 0] and mul(Tk(6), [2, 1]) == [12, 8] and mul(Tk(6), [2, -3]) == [-12, -8], 'p3 0.3')
D = [[2, 1, 0], [0, 3, 1], [1, 0, 2]]; key('p3 1.0', p(1, 0), det(D)); slip('p3 1.0', p(1, 0), 'no-sign', 2 * minor(D, 0, 0) + minor(D, 0, 1)); slip('p3 1.0', p(1, 0), 'diagonal', 12)
ok([minor(D, 0, j) for j in range(3)] == [6, -1, -3], 'p3 1.0 minors 6, -1, -3'); key('p3 1.1', p(1, 1), elim(D)[0][2][2], 1e-3); slip('p3 1.1', p(1, 1), 'sign', F(11, 6), 1e-3)
key('p3 1.2', p(1, 2), 15 * 13); key('p3 1.3', p(1, 3), det([D[2], [2 * x for x in D[1]], D[0]])); key('p3 1.4', p(1, 4), 195 * 26)
Pd = [[10, 10, 0], [0, 0, 10], [0, 10, 10]]; key('p3 2.0', p(2, 0), det(Pd)); key('p3 2.1', p(2, 1), 4 - rank([r + [x] for r, x in zip(Pd, [0, 10, 0])]))
cp = solve(Pd, [0, 10, 0]); vkey('p3 2.2', p(2, 2), cp); pr = [F(x) for x in re.search(r'They cost £(\d+\.\d+), £(\d+\.\d+) and £(\d+\.\d+)', node(P3, 'items', 2, 'prose')).groups()]; key('p3 2.3', p(2, 3), sum(a * q for a, q in zip(cp, pr))); slip('p3 2.3', p(2, 3), 'all-plus', sum(pr)); key('p3 2.4', p(2, 4), 50 * 0.30, 1e-9)
# FINDING: the stated prices already hold an arbitrage. H + X pays 10 in every outcome and costs 10.30, and the item sells bets freely.
sure = mul(Pd, [1, 0, 1]); ok(not (sure == [10, 10, 10] and pr[0] + pr[2] != 10), f'p3 2 prices: H + X pays {sure} for {float(pr[0] + pr[2])}, a riskless 0.30 the item never mentions', 'FINDING 8')

print(f'{n} checks, {len(fails)} failed, {len(finds)} findings stand')
for f_ in fails:
    print('FAIL', f_)
for f_ in finds:
    print(f_)
sys.exit(1 if fails or finds else 0)
