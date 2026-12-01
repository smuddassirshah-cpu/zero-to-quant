#!/usr/bin/env python3
"""Concept checks for eigen L1 to L3, audit round 4 (blind).

Every check loads the content JSON, pulls the value or string at its path and tests it
against an independent computation or a Monte Carlo run with a fixed seed. Nothing here
copies a sentence: printed figures are parsed out of the strings they sit in.
Code widgets: wrong programs (mutants) are run through the widget's own hidden tests
(setup, call, expect, isclose rel 1e-9 abs 1e-12, as js/engine/widgets/code.js) to find
the first failing test, and every `byKey.test-N` line must be reached by one of them.
Run from the repo root or anywhere:  python docs/reports/eigen-L1-3-concepts-r4.py
Prints one line per failure and one count line. Exit 0 when every check passes.
Files read: app/content/courses/eigen/l1..l12, review-1..3, homework-1..3, problems-1..3,
fluency-l2-characteristic.
"""
import json, math, os, re, sys, itertools
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'eigen')
_cache = {}
FAILS, N = [], [0]


def J(f):
    if f not in _cache:
        _cache[f] = json.load(open(os.path.join(C, f + '.json'), encoding='utf-8'))
    return _cache[f]


def at(f, path):
    o = J(f)
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o


def chk(name, cond, detail=''):
    N[0] += 1
    if not cond:
        FAILS.append(name)
        print('FAIL %s %s' % (name, detail))


def close(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


def num(s):
    s = s.strip().strip('$').replace('\u2212', '-').replace(' ', '')
    for _ in range(4):
        s = re.sub(r'\\sqrt\{([^{}]+)\}', r'math.sqrt(\1)', s)
        s = re.sub(r'\\[td]?frac\{([^{}]+)\}\{([^{}]+)\}', r'((\1)/(\2))', s)
    if not re.fullmatch(r'[-+*/().\d]*(?:math\.sqrt[-+*/().\d]*)*', s) or not s:
        raise ValueError(s)
    try:
        return float(eval(s, {'math': math}))
    except SyntaxError:
        raise ValueError(s)


def pms(text):
    """every numeric pmatrix in a LaTeX string, as arrays"""
    out = []
    for body in re.findall(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}', text, re.S):
        try:
            out.append(np.array([[num(c) for c in row.split('&')] for row in body.split('\\\\')], dtype=float))
        except ValueError:
            pass
    return out


def vecs(text):
    """every numeric tuple (a, b[, c]) in a string"""
    out = []
    for body in re.findall(r'\(([^()]*?,[^()]*?)\)', text):
        try:
            out.append(np.array([num(c) for c in body.split(',')]))
        except ValueError:
            pass
    return out


def floats(text):
    return [float(x.replace('\u2212', '-')) for x in re.findall(r'(?<![\w.])[-\u2212]?\d+(?:\.\d+)?', text.replace(',', ''))]


def lit(v):
    return eval(v, {}) if isinstance(v, str) else v


def rows(f, path):
    return np.array(at(f, path), dtype=float)


def opts(f, path):
    return {o['id']: o for o in at(f, path + '.widget.options')}


def correct_id(f, path):
    c = [o['id'] for o in at(f, path + '.widget.options') if o.get('correct')]
    return c[0] if len(c) == 1 else c


def wrongs(f, path):
    return {w['id']: w.get('value', w.get('tex')) for w in at(f, path + '.widget.wrong')}


def is_eigvec(A, v, lam=None):
    Av = A @ v
    if lam is None:
        i = int(np.argmax(np.abs(v)))
        lam = Av[i] / v[i]
    return np.allclose(Av, lam * v, atol=1e-9), lam


def eigs(A):
    return np.sort(np.linalg.eigvals(A).real)


rng = np.random.default_rng(20261201)

# ------------------------------------------------------------------ L1: l1
f = 'l1-directions-that-stay'
A = pms(at(f, 'screens[0].prose'))[0]
for o in at(f, 'screens[0].widget.options'):
    v = vecs(o['text'])[0]
    chk('l1.s0.option.' + o['id'], is_eigvec(A, v)[0] == bool(o.get('correct')))
chk('l1.s1.key', close(is_eigvec(A, np.array([1., -1.]))[1], at(f, 'screens[1].widget.answer')))
chk('l1.s2.key', sorted(at(f, 'screens[2].widget.answer')) == sorted(
    v['id'] for v in at(f, 'screens[2].canvas.params.vectors') if is_eigvec(A, np.array(v['v'], float))[0]))
B = pms(at(f, 'screens[3].prose'))[0]
chk('l1.s3.key', close(is_eigvec(B, np.array([1., -1.]))[1], at(f, 'screens[3].widget.answer')))
R = pms(at(f, 'screens[4].prose'))[0]
chk('l1.s4.no-real-eig', np.all(np.abs(np.linalg.eigvals(R).imag) > 0.5) and correct_id(f, 'screens[4]') == 'none')
T = pms(at(f, 'screens[5].prose'))[0]
pv = {v['id']: np.array(v['v'], float) for v in at(f, 'screens[5].canvas.params.vectors')}
chk('l1.s5.key', [k for k in 'pqr' if is_eigvec(T, pv[k])[0]] == [correct_id(f, 'screens[5]')])
gro = {k: np.linalg.norm(T @ pv[k]) / np.linalg.norm(pv[k]) for k in 'pqr'}
printed = floats(at(f, 'screens[5].feedback.byKey.p'))
chk('l1.s5.growth-figure', max(gro, key=gro.get) == 'p' and any(close(round(gro['p'], 2), x) for x in printed), str(gro))
M = pms(at(f, 'screens[8].prose'))[0]
tg = np.array(at(f, 'screens[8].widget.points[0].target'))
chk('l1.s8.steady', np.allclose(M @ tg, tg) and close(tg.sum(), 1))
for w in at(f, 'screens[8].widget.wrong'):
    c = np.array([np.mean(w['region']['x']), np.mean(w['region']['y'])])
    line = at(f, 'screens[8].feedback.byKey.' + w['id'])
    if w['id'] in ('half-size', 'big'):
        chk('l1.s8.slip.' + w['id'], np.allclose(M @ c, c) and any(close(c.sum(), x) for x in floats(line)))
    else:
        chk('l1.s8.slip.' + w['id'], any(np.allclose(M @ c, v) for v in vecs(line)), str(M @ c))
S = pms(at(f, 'quiz[0].prose'))[0]
w_, v_ = np.linalg.eig(S)
chk('l1.q.shear-one-line', np.linalg.matrix_rank(S - np.eye(2)) == 1 and correct_id(f, 'quiz[0]') == 'one')
Aq = pms(at(f, 'quiz[1].prose'))[0]
chk('l1.q.diag', close(is_eigvec(Aq, np.array([0., 1.]))[1], at(f, 'quiz[1].widget.answer')))
Au = pms(at(f, 'quiz[3].prose'))[0]
chk('l1.q.upper', close(is_eigvec(Au, np.array([1., 1.]))[1], at(f, 'quiz[3].widget.answer'))
    and close(wrongs(f, 'quiz[3]')['len'], round(np.linalg.norm(Au @ np.ones(2)), 2)))

# ------------------------------------------------------------------ L1: l2
f = 'l2-characteristic'
A = pms(at(f, 'screens[1].prose'))[0]
tab = at(f, 'screens[1].widget.rows')
chk('l2.s1.table', all(close(np.linalg.det(A - float(r[0]) * np.eye(2)), float(r[1]) if not isinstance(r[1], dict) else r[1]['answer'], 1e-9) for r in tab))
A2 = rows(f, 'screens[2].canvas.params.matrices[0].rows')
chk('l2.s2.key', np.allclose(eigs(A2), [at(f, 'screens[2].widget.rows[0][1].answer'), at(f, 'screens[2].widget.rows[1][1].answer')]))
for r in at(f, 'screens[3].widget.rows'):
    chk('l2.s3.vec.%s' % r[0], is_eigvec(A, np.array([float(r[1]), r[2]['answer']]), float(r[0]))[0])
S2 = pms(at(f, 'screens[4].prose'))[0]
chk('l2.s4.geom-mult', 2 - np.linalg.matrix_rank(S2 - 2 * np.eye(2)) == at(f, 'screens[4].widget.rows[0][1].answer')
    and at(f, 'screens[4].widget.rows[1][1].answer') == 2)
A5 = pms(at(f, 'screens[5].prose'))[0]
chk('l2.s5.key', np.allclose(eigs(A5), sorted(floats(opts(f, 'screens[5]')[correct_id(f, 'screens[5]')]['text']))))
chk('l2.s6.key', np.allclose(sorted(floats(opts(f, 'screens[6]')['right']['text'])), np.roots([1, -6, 8])[::-1]))
Sg = pms(at(f, 'screens[8].prose'))[0]
e = eigs(Sg)
chk('l2.s8.keys', close(e[1], at(f, 'screens[8].widget.rows[0][1].answer')) and close(e[0], at(f, 'screens[8].widget.rows[1][1].answer'))
    and is_eigvec(Sg, np.array([2., at(f, 'screens[8].widget.rows[2][1].answer')]), e[1])[0])
# Rayleigh claim (prose): over unit weights the variance lies between the eigenvalues, extremes at eigenvectors
d = rng.standard_normal((20000, 2)); d /= np.linalg.norm(d, axis=1)[:, None]
q = np.einsum('ij,jk,ik->i', d, Sg, d)
chk('l2.s8.rayleigh-mc', q.min() >= e[0] - 1e-9 and q.max() <= e[1] + 1e-9 and q.max() > e[1] - 1e-3 and q.min() < e[0] + 1e-3)
Aq = pms(at(f, 'quiz[1].prose'))[0]
chk('l2.q.larger', close(eigs(Aq)[1], at(f, 'quiz[1].widget.answer')))
for o in at(f, 'quiz[2].widget.options'):
    chk('l2.q.vector.' + o['id'], is_eigvec(Aq, vecs(o['text'])[0], 3.0)[0] == bool(o.get('correct')))
chk('l2.q.det', close(at(f, 'quiz[3].widget.answer'), np.prod(floats(at(f, 'quiz[3].prose'))[2:])))

# fluency families: draw every combination on a coarse grid and test key and slips
fl = J('fluency-l2-characteristic')['families']
ok = True
for a, b, c, d_ in itertools.product(range(-5, 7), [-5, -2, 1, 4], [-4, -1, 2, 5], range(-5, 7)):
    s_, p_ = a + d_, a * d_ - b * c
    co = np.poly(np.array([[a, b], [c, d_]], float))
    ok &= np.allclose(co, [1, -s_, p_])
chk('fluency.char-poly.key', ok and at('fluency-l2-characteristic', 'families[0].widget.answer') == '{poly(lam; 1, -s, p)}')
ok = True
for l1, gp, t, sg, sw in itertools.product([-5, -2, 1, 5], range(1, 7), [-3, -1, 2, 4], [1, -1], [0, 1]):
    if gp == t:
        continue
    a, d_ = l1 + t, l1 + gp - t
    b, c = (sg * t, sg * (gp - t)) if sw == 0 else (sg * (gp - t), sg * t)
    ok &= np.allclose(eigs(np.array([[a, b], [c, d_]], float)), [l1, l1 + gp]) and b != 0 and c != 0
chk('fluency.both-eigenvalues.key', ok)
ok = True
for l, a, b, n in itertools.product([-4, -1, 2, 5], range(-4, 7), [-4, -1, 3], [-2, 1, 2]):
    if l == a:
        continue
    g = math.gcd(abs(l - a), abs(b)); d_ = l - b * n // g; c = (l - a) * n // g
    ok &= is_eigvec(np.array([[a, b], [c, d_]], float), np.array([1, (l - a) / b]), l)[0]
chk('fluency.eigenvector.key', ok)

# ------------------------------------------------------------------ L1: l3
f = 'l3-eigenbasis'
A = pms(at(f, 'screens[0].prose'))[0]
chk('l3.s0.target', np.allclose(A @ np.array([3., 1.]), at(f, 'screens[0].widget.points[0].target')))
X = rows(f, 'screens[2].canvas.params.matrices[0].rows')
Xi = np.array([[c['answer'] for c in r[1:]] for r in at(f, 'screens[2].widget.rows')])
chk('l3.s2.inverse', np.allclose(X @ Xi, np.eye(2)))
A2 = np.linalg.matrix_power(A, 2); A10 = np.linalg.matrix_power(A, 10)
chk('l3.s3.keys', [at(f, 'screens[3].widget.rows[%d][1].answer' % i) for i in (0, 1)] == list(A2[0]))
chk('l3.s4.keys', [at(f, 'screens[4].widget.rows[%d][1].answer' % i) for i in (0, 1)] == list(A10[0]))
A6 = pms(at(f, 'screens[6].prose'))[0]; X6 = pms(at(f, 'screens[6].prose'))[1]
chk('l3.s6.right', np.allclose(X6 @ np.diag([5, 2]) @ np.linalg.inv(X6), A6))
chk('l3.s6.order-figure', np.allclose(X6 @ np.diag([2, 5]) @ np.linalg.inv(X6), pms(opts(f, 'screens[6]')['order']['why'])[0]))
chk('l3.s6.flip-figure', np.allclose(np.linalg.inv(X6) @ np.diag([5, 2]) @ X6, pms(opts(f, 'screens[6]')['flip']['why'])[0]))
P = pms(at(f, 'screens[9].prose'))[0]
P10 = np.linalg.matrix_power(P, 10)
chk('l3.s9.key', close(P10[1, 0], at(f, 'screens[9].widget.answer'), 5e-5), str(P10[1, 0]))
w = wrongs(f, 'screens[9]')
chk('l3.s9.slips', close(w['add'], 10 * P[1, 0]) and close(w['no-cure'], 1 - P[0, 0] ** 10, 5e-5) and close(w['one-year'], P[1, 0])
    and close(w['limit'], np.linalg.matrix_power(P, 2000)[1, 0], 5e-5))
# Monte Carlo of the chain itself: share of Good loans that are Bad after 10 years
st = np.zeros(400000, dtype=int)
for _ in range(10):
    u = rng.random(st.size)
    st = np.where(st == 0, (u < P[1, 0]).astype(int), (u >= P[0, 1]).astype(int))
chk('l3.s9.chain-mc', abs(st.mean() - at(f, 'screens[9].widget.answer')) < 4 * math.sqrt(0.27 * 0.73 / st.size), str(st.mean()))
Aq = pms(at(f, 'quiz[2].prose'))[0]
chk('l3.q.cube', close(np.linalg.matrix_power(Aq, 3)[0, 0], at(f, 'quiz[2].widget.answer')))
for o in at(f, 'quiz[3].widget.options'):
    Mq = pms(o['text'])[0]
    lam, V = np.linalg.eig(Mq)
    chk('l3.q.defective.' + o['id'], (abs(np.linalg.det(V)) < 1e-6) == bool(o.get('correct')))

# ------------------------------------------------------------------ L1: l4
f = 'l4-where-it-settles'
M = pms(at(f, 'screens[0].prose'))[0]
lim = np.linalg.matrix_power(M, 500) @ np.array([0.2, 0.8])
chk('l4.s2.keys', close(lim[0], at(f, 'screens[2].widget.rows[0][1].answer'), 1e-4) and close(lim[1], at(f, 'screens[2].widget.rows[1][1].answer'), 1e-4))
gap = lambda k: abs((np.linalg.matrix_power(M, k) @ np.array([1., 0.]))[0] - lim[0])
k = next(k for k in range(100) if gap(k) < 0.01)
chk('l4.s3.key', k == at(f, 'screens[3].widget.answer'))
acc = floats(at(f, 'screens[3].widget.accept'))
chk('l4.s3.printed-gaps', any(close(round(gap(10), 4), x) for x in acc) and any(close(round(gap(9), 4), x) for x in acc), '%r %r' % (gap(9), gap(10)))
w = wrongs(f, 'screens[3]')
chk('l4.s3.slip.no-third', w['no-third'] == next(k for k in range(100) if 0.7 ** k < 0.01))
chk('l4.s3.slip.linear', w['linear'] == next(k for k in range(100) if gap(0) - k * (gap(0) - gap(1)) < 0.01))
M5 = pms(at(f, 'screens[5].prose'))[0]
lam, V = np.linalg.eig(M5); v1 = np.abs(V[:, np.argmax(lam.real)].real)
pr = floats(at(f, 'screens[5].prose'))
chk('l4.s5.unit-vector-figures', any(close(round(v1[0], 3), x) for x in pr) and any(close(round(v1[1], 3), x) for x in pr))
chk('l4.s5.key', close((v1 / v1.sum())[0], floats(opts(f, 'screens[5]')[correct_id(f, 'screens[5]')]['text'])[0]))
M8 = rows(f, 'screens[8].canvas.params.matrices[0].rows')
lim8 = np.linalg.matrix_power(M8, 3000) @ np.array([1., 0, 0])
ans = [at(f, 'screens[8].widget.rows[%d][1].answer' % i) for i in range(4)]
chk('l4.s8.keys', np.allclose(lim8, ans[:3], atol=1e-9) and close(ans[3], 500 * lim8[2]))
ex = floats(at(f, 'screens[8].explain.text'))
e8 = eigs(M8)
chk('l4.s8.other-eigenvalues', all(any(close(x, y, 1e-9) for y in ex) for x in e8[:2]), str(e8))
for i, q_ in enumerate(at(f, 'quiz')[:2]):
    Mq = pms(q_['prose'])[0]
    want = (np.linalg.matrix_power(Mq, 500) @ np.array([1., 0]))[0] if i == 0 else eigs(Mq)[0]
    chk('l4.q%d.key' % i, close(want, q_['widget']['answer'], 1e-4))
for o in at(f, 'quiz[3].widget.options'):
    Mq = pms(o['text'])[0]
    a_, b_ = np.linalg.matrix_power(Mq, 400) @ np.array([1., 0]), np.linalg.matrix_power(Mq, 401) @ np.array([1., 0])
    chk('l4.q.never.' + o['id'], (not np.allclose(a_, b_)) == bool(o.get('correct')))
# MC: every positive column-stochastic matrix has eigenvalue 1, settles from any start, and the 2x2 gap shrinks by |lambda_2|
ok1 = ok2 = ok3 = True
for _ in range(400):
    n = int(rng.integers(2, 5)); Mr = rng.random((n, n)) + 0.02; Mr /= Mr.sum(0)
    ev = np.linalg.eigvals(Mr)
    ok1 &= np.min(np.abs(ev - 1)) < 1e-9
    s1, s2 = rng.random(n), rng.random(n); s1 /= s1.sum(); s2 /= s2.sum()
    Pw = np.linalg.matrix_power(Mr, 400)
    ok2 &= np.allclose(Pw @ s1, Pw @ s2, atol=1e-9)
    if n == 2:
        l2 = Mr.trace() - 1; g = Mr @ s1 - Pw @ s1; g0 = s1 - Pw @ s1
        ok3 &= np.allclose(g, l2 * g0, atol=1e-9)
chk('l4.mc.markov-eigenvalue-1', ok1); chk('l4.mc.start-does-not-matter', ok2); chk('l4.mc.gap-ratio-lambda2', ok3)

# review-1, homework-1
f = 'review-1'
A = pms(at(f, 'items[0].prose'))[0]
chk('r1.check-eigen', is_eigvec(A, np.array([2., -1.]), 2.0)[0] and correct_id(f, 'items[0]') == 'right')
A = pms(at(f, 'items[1].prose'))[0]
chk('r1.eigenvalues', np.allclose(eigs(A), [at(f, 'items[1].widget.rows[0][1].answer'), at(f, 'items[1].widget.rows[1][1].answer')]))
for o in at(f, 'items[2].widget.options'):
    chk('r1.eigenvector.' + o['id'], is_eigvec(A, vecs(o['text'])[0], 5.0)[0] == bool(o.get('correct')))
X = pms(at(f, 'items[3].prose'))[0]; Ar = X @ np.diag([4, 2]) @ np.linalg.inv(X)
chk('r1.build', np.allclose(Ar[0], [at(f, 'items[3].widget.rows[0][1].answer'), at(f, 'items[3].widget.rows[1][1].answer')]))
A5 = np.linalg.matrix_power(Ar, 5)
w = wrongs(f, 'items[4]')
chk('r1.power', close(A5[0, 1], at(f, 'items[4].widget.answer')) and close(w['diag'], A5[0, 0]) and close(w['nohalf'], 2 * A5[0, 1]))
M = pms(at(f, 'items[7].prose'))[0]
lim = np.linalg.matrix_power(M, 500) @ np.array([1., 0])
chk('r1.steady', close(lim[1], at(f, 'items[7].widget.answer'), 1e-4))
chk('r1.gap', close(eigs(M)[0] ** 3, at(f, 'items[8].widget.answer')))
f = 'homework-1'
A = pms(at(f, 'items[0].prose'))[0]; r = [x[1]['answer'] for x in at(f, 'items[0].widget.rows')]
chk('h1.eigenpairs', is_eigvec(A, np.array([2., r[1]]), r[0])[0] and is_eigvec(A, np.array([1., r[3]]), r[2])[0] and r[0] > r[2])
A = pms(at(f, 'items[1].prose'))[0]; r = [x[1]['answer'] for x in at(f, 'items[1].widget.rows')]
chk('h1.triangular', np.allclose(eigs(A)[::-1], r[:3]) and is_eigvec(A, np.array([1., r[3], r[4]]), r[0])[0])
A = pms(at(f, 'items[2].prose'))[0]
chk('h1.char-poly', np.allclose(np.poly(A), [1, -5, 4]) and at(f, 'items[2].widget.answer') == 'x^2-5x+4')
A = pms(at(f, 'items[4].prose'))[0]
chk('h1.power-formula', all(close(np.linalg.matrix_power(A, n)[0, 0], (2 * 5 ** n + 2 ** n) / 3) for n in range(1, 9))
    and at(f, 'items[4].widget.answer') == '\\frac{2\\cdot5^n+2^n}{3}')
G = pms(at(f, 'items[5].prose'))[0]
x10 = np.linalg.matrix_power(G, 10) @ np.array([100., 100.]); xl = np.linalg.matrix_power(G, 400) @ np.array([100., 100.])
r = [x[1]['answer'] for x in at(f, 'items[5].widget.rows')]
chk('h1.economy', close(r[0], eigs(G)[1]) and close(r[1], xl[0] / xl.sum(), 1e-4) and close(r[2], x10[0], 5e-3), str(x10))
ex = floats(at(f, 'items[5].explain.text'))
chk('h1.economy.printed-sum', any(close(round(400 / 3 * 1.05 ** 10, 3), x) for x in ex) and any(close(round(100 / 3 * 0.9 ** 10, 3), x) for x in ex)
    and any(close(round(x10[0], 3), x) for x in ex))
M = pms(at(f, 'items[6].prose'))[0]
lim = np.linalg.matrix_power(M, 3000) @ np.array([1., 0, 0])
r = [x[1]['answer'] for x in at(f, 'items[6].widget.rows')]
chk('h1.regimes', close(r[0], lim[2], 1e-4) and close(r[1], lim @ np.array([2, 1, -3.]), 1e-4))
chk('h1.regimes.other-eigenvalues', all(any(close(x, y) for y in floats(at(f, 'items[6].explain.text'))) for x in eigs(M)[:2]))
Pm = pms(at(f, 'items[8].prompt'))[0]
model = at(f, 'items[8].model')
s5 = (np.linalg.matrix_power(Pm, 5) @ np.array([1., 0]))[0] - 0.4; s6 = (np.linalg.matrix_power(Pm, 6) @ np.array([1., 0]))[0] - 0.4
chk('h1.long.model-figures', '0.01875' in model and '0.009375' in model and close(s5, 0.01875) and close(s6, 0.009375)
    and close(round(math.log2(60), 2), 5.91) and '5.91' in model)

# problems-1
f = 'problems-1'
p = lambda i, j: 'items[%d].parts[%d]' % (i, j)
b = at(f, p(0, 1) + '.widget.answer'); lam = at(f, p(0, 0) + '.widget.answer')
A = np.array([[4, b], [1, -1.]])
chk('p1.warp.b', is_eigvec(A, np.array([3., 1.]), lam)[0])
chk('p1.warp.mu', close(A.trace() - lam, at(f, p(0, 2) + '.widget.answer')))
chk('p1.warp.vec', is_eigvec(A, vecs(at(f, p(0, 3) + '.widget.answer'))[0], 1.0)[0])
chk('p1.warp.A4w', np.allclose(np.linalg.matrix_power(A, 4) @ np.array([5., 2.]), vecs(at(f, p(0, 4) + '.widget.answer'))[0]))
w = wrongs(f, p(0, 4))
c1, c2 = np.linalg.solve(np.array([[3, -2], [1, 1.]]), [5, 2])
chk('p1.warp.slips', np.allclose(vecs(w['one-warp'])[0], A @ [5, 2]) and np.allclose(vecs(w['times-four'])[0], 8 * np.array([3, 1]) + 4 * np.array([2, 1]))
    and np.allclose(vecs(w['carried'])[0], 16 * c1 * np.array([3, 1]) + c2 * np.array([-2, 1])))
t = [1, 1]
for _ in range(10):
    t.append(t[-1] + 6 * t[-2])
# brute-force count of pavings confirms the recurrence the item states
def pave(n):
    return 1 if n == 0 else (pave(n - 1) + (6 * pave(n - 2) if n >= 2 else 0))
chk('p1.path.t10', at(f, p(1, 3) + '.widget.answer') == t[10] == pave(10))
w = wrongs(f, p(1, 3))
chk('p1.path.slips', w['first-entry'] == t[11] and w['one-short'] == t[9] and close(w['sign'], 0.6 * 3 ** 10 - 0.4 * 2 ** 10) and close(w['swapped'], 0.4 * 3 ** 10 + 0.6 * 2 ** 10))
pb = at(f, p(2, 0) + '.widget.answer'); M = np.array([[1 - pb, 0.15], [pb, 0.85]])
chk('p1.bikes.p', np.allclose(M @ [200, 400], [200, 400]))
chk('p1.bikes.lambda2', close(eigs(M)[0], at(f, p(2, 1) + '.widget.answer')))
h = lambda k: (np.linalg.matrix_power(M, k) @ np.array([600., 0]))[0]
chk('p1.bikes.two-nights', close(h(2), at(f, p(2, 2) + '.widget.answer')))
chk('p1.bikes.first-below', next(k for k in range(50) if h(k) < 230) == at(f, p(2, 3) + '.widget.answer'))
w = wrongs(f, p(2, 3))
chk('p1.bikes.slip.no-steady', w['no-steady'] == next(k for k in range(50) if 600 * 0.55 ** k < 30))
fbx = floats(at(f, p(2, 3) + '.feedback.correct'))
chk('p1.bikes.printed', all(any(close(v, x) for x in fbx) for v in (round(0.55 ** 4, 4), round(0.55 ** 5, 4), round(400 * round(0.55 ** 4, 4), 1), round(400 * round(0.55 ** 5, 4), 1))))
Mf = pms(at(f, 'items[3].prose'))[0]
s = vecs(at(f, p(3, 0) + '.widget.answer'))[0]
chk('p1.frog.steady', np.allclose(Mf @ s, s) and close(s.sum(), 1))
chk('p1.frog.minus-one', is_eigvec(Mf, np.array([1., -2, 1]), at(f, p(3, 1) + '.widget.answer'))[0])
Lz = 0.5 * (np.eye(3) + Mf)
a_ = vecs(at(f, p(3, 3) + '.widget.answer'))[0]
chk('p1.frog.lazy-eigs', is_eigvec(Lz, np.array([1., -2, 1]), a_[0])[0] and is_eigvec(Lz, np.array([1., 0, -1]), a_[1])[0])
chk('p1.frog.three-minutes', close((np.linalg.matrix_power(Lz, 3) @ [1, 0, 0])[0], at(f, p(3, 4) + '.widget.answer')))
# MC of the lazy frog itself
pos = np.zeros(300000, dtype=int)
for _ in range(3):
    stay = rng.random(pos.size) < 0.5; u = rng.random(pos.size) < 0.5
    hop = np.where(pos == 1, np.where(u, 0, 2), 1)
    pos = np.where(stay, pos, hop)
chk('p1.frog.mc', abs((pos == 0).mean() - at(f, p(3, 4) + '.widget.answer')) < 4 * math.sqrt(0.3125 * 0.6875 / pos.size))
chk('p1.frog.not-lazy-slip', close((np.linalg.matrix_power(Mf, 3) @ [1, 0, 0])[0], wrongs(f, p(3, 4))['not-lazy']))

# ------------------------------------------------------------------ L2: l5
f = 'l5-perpendicular-eigenvectors'
A = pms(at(f, 'screens[0].prose'))[0]
Q = np.array([[1, -1], [1, 1.]]) / math.sqrt(2)
QAQ = Q.T @ A @ Q
chk('l5.s2.keys', np.allclose(QAQ, [[c['answer'] for c in r[1:]] for r in at(f, 'screens[2].widget.rows')]))
rec = pms(opts(f, 'screens[3]')['recip']['text'])[0]
chk('l5.s3.recip-figure', np.allclose(rec @ Q, pms(opts(f, 'screens[3]')['recip']['why'])[0]))
chk('l5.s3.Q-is-45-degree-turn', np.allclose(Q, [[math.cos(math.pi / 4), -math.sin(math.pi / 4)], [math.sin(math.pi / 4), math.cos(math.pi / 4)]]))
q1, q2 = Q[:, 0], Q[:, 1]
chk('l5.s4.keys', np.allclose(5 * np.outer(q1, q1) + np.outer(q2, q2), [[c['answer'] for c in r[1:]] for r in at(f, 'screens[4].widget.rows')]))
B = pms(at(f, 'screens[6].prose'))[0]
lam, V = np.linalg.eig(B); ang = math.degrees(math.acos(abs(V[:, 0] @ V[:, 1])))
chk('l5.s6.angle', close(ang, floats(opts(f, 'screens[6]')[correct_id(f, 'screens[6]')]['text'])[0], 1e-6))
for o in at(f, 'screens[7].widget.options'):
    Mo = pms(o['text'])[0]; lam, V = np.linalg.eig(Mo)
    orth = np.allclose(lam.imag, 0) and abs(V[:, 0].real @ V[:, 1].real) < 1e-9
    chk('l5.s7.option.' + o['id'], orth == bool(o.get('correct')))
Sg = pms(at(f, 'screens[9].prose'))[0]
ck = vecs(opts(f, 'screens[9]')[correct_id(f, 'screens[9]')]['text'])[0]
chk('l5.s9.key', is_eigvec(Sg, ck)[0] and is_eigvec(Sg, np.array([1., 3.]))[0] and close(is_eigvec(Sg, ck)[1], 1.0) and close(is_eigvec(Sg, np.array([1., 3.]))[1], 2.0))
Qq = pms(at(f, 'quiz[0].prose'))[0]
chk('l5.q.inverse', close(np.linalg.inv(Qq)[0, 1], at(f, 'quiz[0].widget.answer')))
chk('l5.q.build', close((4 * np.outer(q1, q1) + 2 * np.outer(q2, q2))[0, 1], at(f, 'quiz[1].widget.answer')))
# MC: symmetric => real eigenvalues, orthogonal eigenvectors; triangular with distinct eigenvalues => generally not orthogonal
okS, nonorth = True, 0
for _ in range(500):
    G = rng.standard_normal((3, 3)); Sm = G + G.T
    lam, V = np.linalg.eig(Sm)
    okS &= np.allclose(lam.imag, 0) and np.allclose(V.T @ V, np.eye(3), atol=1e-8)
    Tm = np.triu(rng.standard_normal((2, 2))); lam, V = np.linalg.eig(Tm)
    nonorth += abs(V[:, 0] @ V[:, 1]) > 1e-6
chk('l5.mc.spectral', okS); chk('l5.mc.non-symmetric-slant', nonorth > 490, str(nonorth))

# ------------------------------------------------------------------ L2: l6
f = 'l6-bowls'
A = pms(at(f, 'screens[0].prose'))[0]
qf = lambda Mx, v: float(np.array(v) @ Mx @ np.array(v))
chk('l6.s0.key', close(qf(A, [1, -1]), at(f, 'screens[0].widget.answer')))
Ab = np.array([[2, 1.5], [1.5, 2]])
th = np.linspace(0, 2 * math.pi, 200001); vals_ = 2 * np.cos(th) ** 2 + 3 * np.cos(th) * np.sin(th) + 2 * np.sin(th) ** 2
w = wrongs(f, 'screens[2]')
chk('l6.s2.key', close(vals_.min(), at(f, 'screens[2].widget.answer'), 1e-6) and close(vals_.max(), w['largest'], 1e-6) and close(eigs(Ab)[0], vals_.min(), 1e-6))
piv = lambda Mx: [np.linalg.det(Mx[:k + 1, :k + 1]) / (np.linalg.det(Mx[:k, :k]) if k else 1) for k in range(len(Mx))]
chk('l6.s3.key', close(piv(A)[1], at(f, 'screens[3].widget.answer')))
K = rows(f, 'screens[4].canvas.params.matrices[0].rows')
chk('l6.s4.keys', np.allclose([np.linalg.det(K[:k, :k]) for k in (1, 2, 3)], [r[1]['answer'] for r in at(f, 'screens[4].widget.rows')]))
exK = at(f, 'screens[4].explain.text')
chk('l6.s4.eigs-printed', np.allclose(eigs(K), [2 - math.sqrt(2), 2, 2 + math.sqrt(2)]) and '2 - \\sqrt{2}' in exK and '2 + \\sqrt{2}' in exK)
Rm = rows(f, 'screens[5].canvas.params.matrices[1].rows')
chk('l6.s5.keys', np.allclose(Rm.T @ Rm, [[c['answer'] for c in r[1:]] for r in at(f, 'screens[5].widget.rows')]))
T = pms(at(f, 'screens[6].prose'))[0]
chk('l6.s6.key', close(qf(T, [1, -1]), floats(opts(f, 'screens[6]')['no']['text'])[-1]) and correct_id(f, 'screens[6]') == 'no')
cx = pms(at(f, 'screens[7].prose'))[0]
chk('l6.s7.semidefinite-counterexample', np.linalg.det(cx[:1, :1]) == 0 and abs(np.linalg.det(cx)) == 0 and qf(cx, [0, 1]) == -1)
Q7 = pms(at(f, 'screens[7].question'))[0]
ex7 = floats(at(f, 'screens[7].explain.text'))
chk('l6.s7.key', np.all(eigs(Q7) > 0) and correct_id(f, 'screens[7]') == 'yes' and all(any(close(round(x, 2), y) for y in ex7) for x in eigs(Q7)))
S9 = rows(f, 'screens[9].canvas.params.matrices[0].rows')
chk('l6.s9.trough', np.allclose(S9 @ [3, -2], 0) and np.allclose(eigs(S9), [0, 13]) and correct_id(f, 'screens[9]') == 'trough')
chk('l6.q.smallest-a', at(f, 'quiz[1].widget.answer') == next(a for a in range(1, 50) if np.all(eigs(np.array([[a, 3], [3, 2.]])) > 1e-12)))
chk('l6.q.pivot', close(piv(pms(at(f, 'quiz[2].prose'))[0])[1], at(f, 'quiz[2].widget.answer')))
Rq = pms(at(f, 'quiz[3].prose'))[0]
chk('l6.q.dependent', np.allclose(eigs(Rq.T @ Rq), [0, 25]) and np.allclose(Rq @ [2, -1], 0) and np.allclose(Rq.T @ Rq, pms(opts(f, 'quiz[3]')['zero']['why'])[0]))
# MC: for symmetric matrices the five tests agree (eigenvalues, pivots, leading determinants, x^T A x on many x, Cholesky R^T R)
agree = True; npd = 0
for _ in range(1500):
    n = int(rng.integers(2, 5)); G = rng.standard_normal((n, n)); Sm = G @ G.T / n + rng.normal(0, 0.6) * np.eye(n)
    Sm = (Sm + Sm.T) / 2
    e_ = np.linalg.eigvalsh(Sm).min() > 0
    mins = [np.linalg.det(Sm[:k, :k]) for k in range(1, n + 1)]
    d_ = all(m > 0 for m in mins); pv_ = all(x > 0 for x in piv(Sm)) if all(abs(m) > 1e-12 for m in mins) else False
    xs = rng.standard_normal((4000, n)); form = bool(np.all(np.einsum('ij,jk,ik->i', xs, Sm, xs) > 0))
    try:
        np.linalg.cholesky(Sm); ch = True
    except np.linalg.LinAlgError:
        ch = False
    agree &= (e_ == d_ == pv_ == ch) and (form or not e_)
    npd += e_
chk('l6.mc.tests-agree', agree and 300 < npd < 1300, str(npd))

# ------------------------------------------------------------------ L2: l7
f = 'l7-covariance-psd'
ser = at(f, 'screens[0].canvas.params.series'); rA, rB = np.array(ser[0]['values']), np.array(ser[1]['values'])
chk('l7.s0.keys', np.allclose(rA - rB, [r[3]['answer'] for r in at(f, 'screens[0].widget.rows')]))
kk = np.round(np.arange(0, 2.01, 0.1), 1); vk = np.array([np.var(rA - k * rB) for k in kk])
tx = floats(opts(f, 'screens[1]')[correct_id(f, 'screens[1]')]['text'])
chk('l7.s1.key', close(vk.min(), tx[0], 1e-9) and close(kk[vk.argmin()], tx[1]))
chk('l7.s1.caption-formula', np.allclose(vk, 2 - 3.2 * kk + 2 * kk * kk) and '2 - 3.2*k + 2*k*k' in at(f, 'screens[1].canvas.derive.caption'))
Sg = np.cov(np.vstack([rA, rB]), ddof=0)
chk('l7.s2.keys', np.allclose(Sg, [[c['answer'] for c in r[1:]] for r in at(f, 'screens[2].widget.rows')]))
chk('l7.s3.key', close(qf(Sg, [1, -1]), at(f, 'screens[3].widget.answer')) and close(np.var(rA - rB), at(f, 'screens[3].widget.answer')))
w = wrongs(f, 'screens[3]')
chk('l7.s3.slips', close(w['once'], Sg[0, 0] + Sg[1, 1] - Sg[0, 1]) and close(w['plus'], Sg[0, 0] + Sg[1, 1] + 2 * Sg[0, 1]) and close(w['no-cov'], Sg[0, 0] + Sg[1, 1]))
chk('l7.s4.key', close(eigs(Sg)[0], at(f, 'screens[4].widget.answer')) and close(wrongs(f, 'screens[4]')['root'], round(0.8 / math.sqrt(2), 3)))
T6 = rows(f, 'screens[6].canvas.params.matrices[0].rows')
chk('l7.s6.key', close(qf(T6, [1, -1]), -0.4) and correct_id(f, 'screens[6]') == 'no'
    and all(any(close(round(x, 1), y) for y in floats(at(f, 'screens[6].explain.text'))) for x in eigs(T6)))
chk('l7.s9.key', at(f, 'screens[9].widget.answer') == 250 - 1)
okp = okr = okv = True
for _ in range(300):
    n, m = int(rng.integers(2, 12)), int(rng.integers(2, 12))
    Rr = rng.standard_normal((n, m)) @ rng.standard_normal((m, m)); D = Rr - Rr.mean(0); Sg_ = D.T @ D / n
    okp &= np.linalg.eigvalsh(Sg_).min() > -1e-9
    okr &= np.linalg.matrix_rank(Sg_, tol=1e-8) <= min(n - 1, m)
    wv = rng.standard_normal(m); okv &= close(wv @ Sg_ @ wv, np.var(Rr @ wv), 1e-8)
chk('l7.mc.psd', okp); chk('l7.mc.rank-at-most-n-1', okr); chk('l7.mc.wSw-is-variance', okv)
# s9 explain: a zero-sample-variance portfolio still has real risk (500 stocks, 250 days, true Sigma = I)
Rr = rng.standard_normal((250, 500)); D = Rr - Rr.mean(0)
wz = np.linalg.svd(D)[2][-1]
out = rng.standard_normal((4000, 500)) @ wz
chk('l7.mc.zero-sample-variance-is-not-riskless', np.var(D @ wz) < 1e-20 and 0.9 < np.var(out) < 1.1, str(np.var(out)))
chk('l7.q.fifty-fifty', close(qf(pms(at(f, 'quiz[0].prose'))[0], [0.5, 0.5]), at(f, 'quiz[0].widget.answer')))
for o in at(f, 'quiz[1].widget.options'):
    Mo = pms(o['text'])[0]
    chk('l7.q.valid.' + o['id'], (np.allclose(Mo, Mo.T) and eigs((Mo + Mo.T) / 2)[0] > -1e-12) == bool(o.get('correct')))
rq = np.array([2, -1, 0, 3.])
chk('l7.q.direct', close(np.var(rq), at(f, 'quiz[3].widget.answer')) and close(wrongs(f, 'quiz[3]')['n-minus-1'], round(np.var(rq, ddof=1), 3)) and close(wrongs(f, 'quiz[3]')['raw'], np.mean(rq ** 2)))

# ------------------------------------------------------------------ L2: l8
f = 'l8-ellipses'
half = lambda Mx, c=1.0: np.sort(np.sqrt(c / eigs(Mx)))  # [short, long]
chk('l8.s0.key', close(half(pms(at(f, 'screens[0].prose'))[0])[0], at(f, 'screens[0].widget.answer')))
chk('l8.s2.key', close(half(pms(at(f, 'screens[2].prose'))[0])[0], at(f, 'screens[2].widget.answer'), 5e-4))
A3 = pms(at(f, 'screens[3].prose'))[0]
t3 = opts(f, 'screens[3]')[correct_id(f, 'screens[3]')]['text']
chk('l8.s3.key', is_eigvec(A3, vecs(t3)[0], eigs(A3)[0])[0] and close(round(half(A3)[1], 2), floats(t3)[-1]))
chk('l8.s4.key', close(half(pms(at(f, 'screens[4].prose'))[0], 9)[0], at(f, 'screens[4].widget.answer')))
T5 = pms(at(f, 'screens[5].prose'))[0]
chk('l8.s5.hyperbola', eigs(T5)[0] < 0 < eigs(T5)[1] and correct_id(f, 'screens[5]') == 'hyper')
chk('l8.s6.target', close(half(pms(at(f, 'screens[6].prose'))[0])[1], at(f, 'screens[6].widget.points[0].target')[0]))
chk('l8.s8.key', sorted(floats(opts(f, 'screens[8]')[correct_id(f, 'screens[8]')]['text'])) == [1.0, 3.0])
pts = np.array(at(f, 'screens[9].canvas.params.points')); Sp = pms(at(f, 'screens[9].prose'))[0]
chk('l8.s9.cloud-matches-sigma', np.allclose(np.cov(pts.T, ddof=0), Sp, atol=0.05), str(np.cov(pts.T, ddof=0).round(3).tolist()))
chk('l8.s9.key', close(math.sqrt(eigs(Sp)[1] / eigs(Sp)[0]), at(f, 'screens[9].widget.answer')))
# MC: x^T Sigma^{-1} x <= c holds a fixed share 1 - exp(-c/2) of a mean-zero bivariate normal, whatever Sigma is
shares = []
for Sx in (Sp, np.array([[9, 0], [0, 1.]]), np.array([[5, 4], [4, 5.]])):
    z = rng.standard_normal((400000, 2)) @ np.linalg.cholesky(Sx).T
    shares.append(np.mean(np.einsum('ij,jk,ik->i', z, np.linalg.inv(Sx), z) <= 4))
chk('l8.mc.probability-contour', all(abs(s_ - (1 - math.exp(-2))) < 0.003 for s_ in shares), str(shares))
chk('l8.q.long-half', close(half(pms(at(f, 'quiz[0].prose'))[0])[1], at(f, 'quiz[0].widget.answer')))
chk('l8.q.confidence', close(half(np.linalg.inv(pms(at(f, 'quiz[3].prose'))[0]))[1], at(f, 'quiz[3].widget.answer')))

# review-2, homework-2, problems-2
f = 'review-2'
A = pms(at(f, 'items[0].prose'))[0]
for o in at(f, 'items[0].widget.options'):
    v = vecs(o['text'])[0]
    chk('r2.other.' + o['id'], (is_eigvec(A, v)[0] and abs(v @ [2, 1]) < 1e-9) == bool(o.get('correct')))
for o in at(f, 'items[1].widget.options'):
    chk('r2.which-pd.' + o['id'], (eigs(pms(o['text'])[0])[0] > 1e-12) == bool(o.get('correct')))
fl_ = floats(at(f, 'items[2].prose')); a_, b_ = np.array(fl_[:3]), np.array(fl_[3:6])
w = wrongs(f, 'items[2]')
chk('r2.cov', close(np.cov(a_, b_, ddof=0)[0, 1], at(f, 'items[2].widget.answer')) and close(w['n-minus-1'], np.cov(a_, b_)[0, 1]) and close(w['raw'], np.mean(a_ * b_)))
A3 = pms(at(f, 'items[3].prose'))[0]
chk('r2.level-three', close(half(A3, 3)[1], at(f, 'items[3].widget.answer')) and close(wrongs(f, 'items[3]')['short'], round(half(A3, 3)[0], 3)))
qa, qb = np.array([3, 4.]) / 5, np.array([-4, 3.]) / 5
chk('r2.build', np.allclose(10 * np.outer(qa, qa) + 5 * np.outer(qb, qb), [[c['answer'] for c in r[1:]] for r in at(f, 'items[4].widget.rows')]))
chk('r2.critical-b', close(at(f, 'items[5].widget.answer'), 2) and close(eigs(np.array([[1, 2], [2, 4.]]))[0], 0))
A7 = pms(at(f, 'items[7].prose'))[0]
chk('r2.contour', eigs(A7)[0] < 0 < eigs(A7)[1] and correct_id(f, 'items[7]') == 'hyperbola')
f = 'homework-2'
chk('h2.threshold', all((eigs(np.array([[t, 2, 0], [2, t, 2], [0, 2, t.real]], float))[0] > 0) == (t > 2 * math.sqrt(2)) for t in np.linspace(0.1, 6, 600))
    and close(at(f, 'items[2].widget.answer'), round(2 * math.sqrt(2), 3)))
fl_ = floats(at(f, 'items[3].prose')); a_, b_ = np.array(fl_[:3]), np.array(fl_[3:6])
r = [x[1]['answer'] for x in at(f, 'items[3].widget.rows')]
chk('h2.build-sigma', close(r[0], np.var(a_)) and close(r[1], np.var(b_), 5e-4) and close(r[2], np.cov(a_, b_, ddof=0)[0, 1]) and close(r[3], np.var(a_ + b_), 5e-4))
S4 = pms(at(f, 'items[4].prose'))[0]
chk('h2.confidence-axis', close(half(np.linalg.inv(S4), 4)[1], at(f, 'items[4].widget.answer')))
S5 = pms(at(f, 'items[5].prose'))[0]; cv = np.array([3., 2.]); hb = np.linalg.solve(S5, cv)
gridv = min(9 - 2 * cv @ np.array([x, y]) + np.array([x, y]) @ S5 @ np.array([x, y]) for x in np.linspace(0, 1.2, 241) for y in np.linspace(0, 1.4, 281))
chk('h2.best-hedge', close(9 - cv @ hb, at(f, 'items[5].widget.answer'), 5e-4) and abs(gridv - (9 - cv @ hb)) < 1e-4 and close(wrongs(f, 'items[5]')['sign'], round(9 + cv @ hb, 3)))
S6 = pms(at(f, 'items[6].prompt'))[0]
mdl = at(f, 'items[6].model')
chk('h2.long.model', np.allclose(eigs(S6), [1, 6]) and close(qf(S6, [1, -2]), 5) and '5 - 8 + 8 = 5' in mdl and '2.24' in mdl and close(round(math.sqrt(5), 2), 2.24) and '2.45' in mdl and close(round(math.sqrt(6), 2), 2.45))
Q7 = pms(at(f, 'items[7].prose'))[0] / 3
chk('h2.orthogonal-inverse', np.allclose(Q7.T @ Q7, np.eye(3)) and close(np.linalg.inv(Q7)[0, 1], at(f, 'items[7].widget.answer'), 5e-4))
chk('h2.zero-eigenvalues', at(f, 'items[8].widget.answer') == 60 - (40 - 1))
f = 'problems-2'
Ap = np.array([[41, at(f, p(0, 0) + '.widget.answer')], [at(f, p(0, 0) + '.widget.answer'), 89.]])
th = np.linspace(0, 2 * math.pi, 400001); rr = np.sqrt(360 / (41 * np.cos(th) ** 2 + 14 * np.cos(th) * np.sin(th) + 89 * np.sin(th) ** 2))
chk('p2.pond.eigs', np.allclose(eigs(Ap), sorted(at(f, p(0, 1) + '.widget.answers'))))
vv = vecs(at(f, p(0, 2) + '.widget.answer'))[0]
chk('p2.pond.axis', is_eigvec(Ap, vv, 40.0)[0] and close(rr.max(), at(f, p(0, 3) + '.widget.answer'), 1e-6))
area = 0.5 * np.trapezoid(rr ** 2, th) if hasattr(np, 'trapezoid') else 0.5 * np.trapz(rr ** 2, th)
chk('p2.pond.area', close(round(area, 2), at(f, p(0, 4) + '.widget.answer')), str(area))
w = wrongs(f, p(0, 4))
chk('p2.pond.area-slips', close(w['no-root'], round(math.pi * 36, 1)) and close(w['full-axes'], round(math.pi * 24, 1)) and close(w['one-axis'], round(math.pi * 9, 2)))
Kc = lambda c: np.array([[8, 4, 4], [4, 7, 3], [4, 3, c]], float)
chk('p2.gauges.pivots', close(piv(Kc(5))[1], at(f, p(1, 0) + '.widget.answer')) and close(5 - piv(Kc(5))[2], at(f, p(1, 1) + '.widget.answer')))
wv = vecs(at(f, p(1, 2) + '.widget.answer'))[0]
chk('p2.gauges.null', np.allclose(Kc(2.2) @ wv, 0))
chk('p2.gauges.residual', close(qf(Kc(2.5), wv), at(f, p(1, 3) + '.widget.answer')) and close(qf(Kc(2.5), [0.4, 0.2, 1]), wrongs(f, p(1, 3))['sign']))
# MC: the mix is the regression residual of C on A and B, and A, B explain the keyed share of C's variance
z = rng.standard_normal((400000, 3)) @ np.linalg.cholesky(Kc(2.5)).T
beta = np.linalg.lstsq(z[:, :2], z[:, 2], rcond=None)[0]; res = z[:, 2] - z[:, :2] @ beta
chk('p2.gauges.mc', np.allclose(beta, -wv[:2], atol=0.01) and abs(1 - res.var() / z[:, 2].var() - at(f, p(1, 4) + '.widget.answer')) < 0.004)
S = pms(at(f, 'items[2].prose'))[0]
chk('p2.thermo.eigs', np.allclose(eigs(S), [2, 2, 5]) and at(f, p(2, 0) + '.widget.answer') == 5 and at(f, p(2, 1) + '.widget.answer') == 2 and at(f, p(2, 2) + '.widget.answer') == 2)
chk('p2.thermo.average', close(round(qf(S, [1 / 3] * 3), 3), at(f, p(2, 3) + '.widget.answer')))
wt = np.array(floats(at(f, p(2, 4) + '.question'))[:3]); dv = wt - 1 / 3
w = wrongs(f, p(2, 4))
chk('p2.thermo.weights', close(round(qf(S, wt), 2), at(f, p(2, 4) + '.widget.answer')) and close(w['no-eigenvalue'], round(5 / 3 + dv @ dv, 2)) and close(w['d-only'], round(2 * dv @ dv, 2)) and close(w['no-cov'], 3 * wt @ wt))
chk('p2.thermo.printed-d2', close(round(dv @ dv, 4), 0.1117) and '0.1117' in at(f, p(2, 4) + '.feedback.correct') and Fraction(67, 600) == Fraction(16, 225) + Fraction(1, 144) + Fraction(121, 3600))
ws = rng.dirichlet(np.ones(3), 20000)
chk('p2.thermo.average-is-best-mc', np.einsum('ij,jk,ik->i', ws, S, ws).min() >= 5 / 3 - 1e-12)

# ------------------------------------------------------------------ code widgets: the tests themselves, and mutants
def _cmp(a, b, tol=None):
    if isinstance(b, bool) or isinstance(a, (bool, np.bool_)):
        return bool(a) == bool(b)
    if isinstance(a, np.ndarray):
        a = a.tolist()
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(_cmp(x, y, tol) for x, y in zip(a, b))
    if tol:  # a case's own tol: { rel, abs }, a missing one is 0 (code.js)
        return math.isclose(float(a), float(b), rel_tol=float(tol.get('rel', 0)), abs_tol=float(tol.get('abs', 0)))
    return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-12)


def first_fail(spec, src):
    """'error' if the program does not load, None if every hidden test passes, else 'test-N' of the first failure"""
    g = {}
    try:
        exec(src, g)
    except Exception:
        return 'error'
    for i, t in enumerate(spec['tests']):
        env = dict(g)
        try:
            if t.get('setup'):
                exec(t['setup'], env)
            got = eval(t['call'], env)
            exp = t['expect']
            exp = eval(exp, {}) if isinstance(exp, str) else exp
            okc = (got == exp) if t.get('compare') == 'equal' else _cmp(got, exp, t.get('tol'))
        except Exception:
            okc = False
        if not okc:
            return 'test-%d' % (i + 1)
    return None


def rep(s, a, b):
    assert a in s, a
    return s.replace(a, b)


def code_checks(tag, item, mutants):
    sp = item['widget']
    chk(tag + '.solution-passes', first_fail(sp, sp['solution']) is None)
    chk(tag + '.starter-fails', first_fail(sp, sp['starter']) is not None)
    reached = set()
    mutants = dict(mutants, **{'does-not-load': (sp['solution'] + '\n(\n', 'error'), 'raises-when-called': (sp['solution'].replace('):\n', '):\n    raise ValueError("x")\n', 1), 'test-1')})
    for name, (src, want) in mutants.items():
        got = first_fail(sp, src); reached.add(got)
        chk('%s.mutant.%s' % (tag, name), got == want, 'first fails %s, the named line is %s' % (got, want))
    for m in sp.get('mutants', []):
        got = first_fail(sp, m['source']); reached.add(got)
        chk('%s.authored-mutant.%s' % (tag, m.get('symptom', '?')[:30]), got == 'test-%d' % m['test'], str(got))
    for key in item['feedback']['byKey']:
        chk('%s.line-reached.%s' % (tag, key), key in reached, 'no mutant first fails here')


with np.errstate(all='ignore'):
    it = [x for x in J('homework-2')['items'] if x['id'] == 'hw-sigma-code'][0]; sol = it['widget']['solution']
    V_ = 'variances = np.sum(W * (Sigma @ W), axis=0)  # w^T Sigma w'; L_ = 'least = float(np.linalg.eigvalsh(Sigma)[0])  # smallest'
    S_ = 'Sigma = D.T @ D / len(R)                     # divide by n days'; D_ = 'D = R - R.mean(axis=0)                       # demean each asset'
    code_checks('h2.code', it, {
        # test-1 line: not demeaned, divided by n - 1, not one row and column per asset
        'no-demean': (rep(sol, D_, 'D = R'), 'test-1'),
        'n-minus-1': (rep(sol, S_, 'Sigma = D.T @ D / (len(R) - 1)'), 'test-1'),
        'day-by-day': (rep(sol, S_, 'Sigma = D @ D.T / len(R)'), 'test-1'),
        # test-2 line: portfolios read along rows of W; cross terms left out
        'rows-of-W': (rep(sol, V_, 'variances = np.sum(W.T * (Sigma @ W.T), axis=0)'), 'test-2'),
        'diagonal-only': (rep(sol, V_, 'variances = np.sum(W**2 * np.diag(Sigma)[:, None], axis=0)'), 'test-2'),
        # test-3 line: the least variance is not the smallest eigenvalue
        'least-is-min-of-variances': (rep(sol, L_, 'least = float(np.min(variances))'), 'test-3'),
        'least-is-largest-eigenvalue': (rep(sol, L_, 'least = float(np.linalg.eigvalsh(Sigma)[-1])'), 'test-3'),
        'least-by-budget-rule': (rep(sol, L_, 'least = float(1.0 / np.sum(np.linalg.pinv(Sigma)))'), 'test-3'),
        # test-6 line: right for two assets only
        'least-by-2x2-formula': (rep(sol, L_, 'least = float((Sigma[0,0]+Sigma[1,1])/2 - np.sqrt(((Sigma[0,0]-Sigma[1,1])/2)**2 + Sigma[0,1]**2))'), 'test-6'),
        # test-8 line: breaks on a singular Sigma
        'least-through-the-pseudo-inverse': (rep(sol, L_, 'least = float(1.0 / np.linalg.eigvalsh(np.linalg.pinv(Sigma))[-1])'), 'test-8'),
    })
    # the figures the test-5 and test-7 lines print
    g = {}; exec(sol, g); exec(it['widget']['mutants'][3]['source'].replace('risk_from_returns', 'two_asset'), g); exec(it['widget']['mutants'][4]['source'].replace('risk_from_returns', 'first_pair'), g)
    e5 = {}; exec(it['widget']['tests'][4]['setup'], e5); e7 = {}; exec(it['widget']['tests'][6]['setup'], e7)
    l5, l7 = floats(at('homework-2', 'items[9].feedback.byKey.test-5')), floats(at('homework-2', 'items[9].feedback.byKey.test-7'))
    chk('h2.code.test-5-figure', close(g['two_asset'](e5['R'], e5['W'])[1][2], 12) and 12.0 in l5)
    Sg7 = g['risk_from_returns'](e7['R'], e7['W'])[0]
    chk('h2.code.test-7-figures', close(g['first_pair'](e7['R'], e7['W'])[1][0], 2) and close(Sg7[0, 2], 0.25) and close(Sg7[1, 2], 0.25) and 0.25 in l7 and np.allclose(np.array(e7['R'])[:, 2], np.array(e7['R'])[:, :2].mean(1)))
    l6 = floats(at('homework-2', 'items[9].feedback.byKey.test-6'))
    Sg5, v5, least5 = g['risk_from_returns'](e5['R'], e5['W'])
    chk('h2.code.test-6-figures', close(round(least5, 4), 0.6608) and 0.6608 in l6 and least5 < np.diag(Sg5).min() and least5 > v5[1] and close(v5[1], 0.6))
    # the program that reaches the test-6 line (a 2 by 2 closed form): does the line tell its value from the right one?
    two = (Sg5[0, 0] + Sg5[1, 1]) / 2 - math.sqrt(((Sg5[0, 0] - Sg5[1, 1]) / 2) ** 2 + Sg5[0, 1] ** 2)
    line6 = at('homework-2', 'items[9].feedback.byKey.test-6')
    chk('h2.code.test-6-reaching-value', close(round(two, 4), 0.7156), str(two))
    TEST6_NOTE = None
    if v5[1] < two < np.diag(Sg5).min() and not re.search(r'two assets|two-asset', line6):
        TEST6_NOTE = ('NOTE homework-2 items[9].feedback.byKey.test-6: the two-asset program that first fails test 6 returns %.4f, which also lies '
                      'below every asset variance (%.1f) and above 0.6; the line names no two-asset method (finding 3)' % (two, np.diag(Sg5).min()))
    wr = rng.standard_normal((200000, 3)); wr /= np.linalg.norm(wr, axis=1)[:, None]
    qv = np.einsum('ij,jk,ik->i', wr, Sg5, wr)
    chk('h2.code.least-is-lambda-min-mc', qv.min() >= least5 - 1e-12 and qv.min() < least5 + 2e-3)

    l12 = J('l12-yield-curve')
    s1, s2, s4 = l12['screens'][1], l12['screens'][2], l12['screens'][4]
    code_checks('l12.s1', s1, {
        'no-demean': (rep(s1['widget']['solution'], 'Xc = X - X.mean(axis=0)', 'Xc = X'), 'test-1'),
        'divide-by-n': (rep(s1['widget']['solution'], '/ (len(X) - 1)', '/ len(X)'), 'test-1'),
        'rising-order': (rep(s1['widget']['solution'], 'np.argsort(vals)[::-1]', 'np.argsort(vals)'), 'test-1'),
    })
    code_checks('l12.s2', s2, {
        'no-divide': (rep(s2['widget']['solution'], 'return vals / vals.sum()', 'return vals'), 'test-1'),
        'squared': (rep(s2['widget']['solution'], 'return vals / vals.sum()', 'return vals**2 / (vals**2).sum()'), 'test-1'),
    })
    code_checks('l12.s4', s4, {
        'always-flips': (rep(s4['widget']['solution'], 'if L[i, j] < 0:', 'if True:'), 'test-1'),
        'first-entry-rule': (rep(s4['widget']['solution'], 'i = np.argmax(np.abs(L[:, j]))', 'i = 0'), 'test-1'),
        'flips-one-entry': (rep(s4['widget']['solution'], 'L[:, j] = -L[:, j]', 'L[i, j] = -L[i, j]'), 'test-1'),
    })
    it3 = [x for x in J('homework-3')['items'] if x['id'] == 'h-low-rank'][0]; sol3 = it3['widget']['solution']
    R_ = 'return U[:, :k] @ np.diag(s[:k]) @ Vt[:k, :]'
    code_checks('h3.code', it3, {
        'last-k': (rep(sol3, R_, 'return U[:, -k:] @ np.diag(s[-k:]) @ Vt[-k:, :]'), 'test-1'),
        'no-sigma': (rep(sol3, R_, 'return U[:, :k] @ Vt[:k, :]'), 'test-1'),
        'zero-small-entries': (rep(sol3, R_, 'return np.where(np.abs(A) >= np.sort(np.abs(A).ravel())[-k], A, 0.0)'), 'test-1'),
    })

# ------------------------------------------------------------------ L3: l9
f = 'l9-rotate-stretch-rotate'
A = pms(at(f, 'screens[0].prose'))[0]
th = np.linspace(0, 2 * math.pi, 400001); ln = np.linalg.norm(A @ np.vstack([np.cos(th), np.sin(th)]), axis=0)
sv = np.linalg.svd(A, compute_uv=False)
chk('l9.s0.key', close(ln.max(), at(f, 'screens[0].widget.answer'), 1e-6) and close(sv[0], ln.max(), 1e-6))
chk('l9.s1.key', close(ln.min(), at(f, 'screens[1].widget.answer'), 1e-6))
v1 = np.array([math.cos(th[ln.argmax()]), math.sin(th[ln.argmax()])])
chk('l9.s0.direction-printed', any(np.allclose(np.round(np.abs(v1), 2), np.abs(v)) for v in vecs(at(f, 'screens[0].widget.accept'))))
chk('l9.s0.slip.start', close(round(np.linalg.norm(A @ [1, 0]), 2), wrongs(f, 'screens[0]')['start']) and close(eigs(A)[0], wrongs(f, 'screens[0]')['eigen']))
chk('l9.s4.keys', np.allclose(A.T @ A, [[c['answer'] for c in r[1:]] for r in at(f, 'screens[4].widget.rows')]))
U8, S8, Vt8 = (rows(f, 'screens[8].canvas.params.matrices[%d].rows' % i) for i in (1, 2, 3))
chk('l9.s8.canvas-product', np.allclose(U8 @ S8 @ Vt8, A, atol=3e-3) and np.allclose(U8.T @ U8, np.eye(2), atol=2e-3) and np.allclose(Vt8 @ Vt8.T, np.eye(2), atol=2e-3))
chk('l9.s2.stage-angles', close(round(math.degrees(math.atan2(Vt8[1, 0], Vt8[0, 0]))), -27) and close(round(math.degrees(math.atan2(U8[1, 0], U8[0, 0]))), 63)
    and '\u221227' in at(f, 'screens[2].canvas.derive.caption') and '+63' in at(f, 'screens[2].canvas.derive.caption'))
B = rows(f, 'screens[6].canvas.params.matrices[0].rows')
chk('l9.s6.key', close(np.linalg.svd(B, compute_uv=False)[0], at(f, 'screens[6].widget.answer'), 5e-4) and np.allclose(eigs(B.T @ B), [0, 1, 3]) and np.allclose(eigs(B @ B.T), [1, 3]))
Sh = pms(at(f, 'screens[7].prose'))[0]
chk('l9.s7.key', close(round(np.linalg.svd(Sh, compute_uv=False)[0], 3), floats(opts(f, 'screens[7]')[correct_id(f, 'screens[7]')]['text'])[0]))
S10 = pms(at(f, 'screens[10].prose'))[0]
chk('l9.s10.svd-is-eig', np.allclose(np.linalg.svd(S10, compute_uv=False)[::-1], eigs(S10)) and correct_id(f, 'screens[10]') == 'same')
Mx = np.array([[2, 2], [-1, 1.]])
chk('l9.s11.key', close(round(np.linalg.svd(Mx, compute_uv=False)[0], 2), at(f, 'screens[11].widget.answer')) and np.all(np.abs(np.linalg.eigvals(Mx).imag) > 0)
    and close(wrongs(f, 'screens[11]')['onefactor'], round(np.linalg.norm(Mx[:, 0]), 2)))
chk('l9.q.shear', close(round(np.linalg.svd(pms(at(f, 'quiz[2].prose'))[0], compute_uv=False)[0], 2), at(f, 'quiz[2].widget.answer')))
okm = oks = True
for _ in range(300):
    m_, n_ = int(rng.integers(1, 5)), int(rng.integers(1, 5)); G = rng.standard_normal((m_, n_))
    xs = rng.standard_normal((20000, n_)); xs /= np.linalg.norm(xs, axis=1)[:, None]
    okm &= np.linalg.norm(xs @ G.T, axis=1).max() <= np.linalg.svd(G, compute_uv=False)[0] + 1e-9
    Sy = rng.standard_normal((3, 3)); Sy = Sy + Sy.T
    oks &= np.allclose(np.sort(np.linalg.svd(Sy, compute_uv=False)), np.sort(np.abs(np.linalg.eigvalsh(Sy))))
chk('l9.mc.sigma1-is-largest-stretch', okm); chk('l9.mc.symmetric-singular-values-are-abs-eigs', oks)

# ------------------------------------------------------------------ L3: l10
f = 'l10-biggest-pieces'
mats = [rows(f, 'screens[0].canvas.params.matrices[%d].rows' % i) for i in range(4)]
A, P1, P2, P3 = mats
U, s, Vt = np.linalg.svd(A)
chk('l10.s0.pieces', np.allclose(P1 + P2 + P3, A) and np.allclose(s, [18, 9, 0.9]) and np.allclose(s[0] * np.outer(U[:, 0], Vt[0]), P1) and np.allclose(s[1] * np.outer(U[:, 1], Vt[1]), P2)
    and np.allclose(s[2] * np.outer(U[:, 2], Vt[2]), P3))
cap = at(f, 'screens[1].canvas.derive.caption')
chk('l10.s1.caption-errors', "'0.4'" in cap and "'4.2'" in cap and close(np.abs(A - P1).max(), 4.2) and close(np.abs(P3).max(), 0.4) and at(f, 'screens[1].widget.answer') == 2)
en = (A ** 2).sum()
chk('l10.s2.key', close(round(s[0] ** 2 / en, 3), at(f, 'screens[2].widget.answer')) and any(close(en, x, 1e-9) for x in floats(at(f, 'screens[2].prose'))))
chk('l10.s3.key', close(((A - P1) ** 2).sum(), at(f, 'screens[3].widget.answer')))
chk('l10.s4.key', at(f, 'screens[4].widget.answer') == 5 * (500 + 200 + 1))
rc = pms(opts(f, 'screens[5]')['rowcol']['text'])[0]
chk('l10.s5.rowcol', np.linalg.matrix_rank(rc) == 2 and any(close(((A - rc) ** 2).sum(), x, 1e-9) for x in floats(opts(f, 'screens[5]')['rowcol']['why'])))
chk('l10.s5.big-rank', np.linalg.matrix_rank(pms(opts(f, 'screens[5]')['big']['text'])[0]) == 3 and np.allclose(pms(opts(f, 'screens[5]')['svd']['text'])[0], P1))
chk('l10.s9.key', close(round(3.4 ** 2 / (3.4 ** 2 + 4 * 0.4 ** 2), 4), at(f, 'screens[9].widget.answer')))
Cm = 0.4 * np.eye(5) + 0.6 * np.ones((5, 5))
chk('l10.s9.spectrum', np.allclose(np.linalg.svd(Cm, compute_uv=False), [3.4, 0.4, 0.4, 0.4, 0.4]))
Cq = 0.5 * np.eye(4) + 0.5 * np.ones((4, 4)); Uq, sq, Vq = np.linalg.svd(Cq)
chk('l10.q.entry', np.allclose(sq[0] * np.outer(Uq[:, 0], Vq[0]), at(f, 'quiz[3].widget.answer')))
# MC Eckart-Young: no rank-k matrix beats A_k in squared entries (random rank-k tries and local perturbations of A_k)
okE = True
for _ in range(300):
    m_, n_ = int(rng.integers(3, 7)), int(rng.integers(3, 7)); G = rng.standard_normal((m_, n_)); k_ = int(rng.integers(1, min(m_, n_)))
    Ug, sg, Vg = np.linalg.svd(G, full_matrices=False); Gk = (Ug[:, :k_] * sg[:k_]) @ Vg[:k_]
    best = ((G - Gk) ** 2).sum(); okE &= close(best, (sg[k_:] ** 2).sum(), 1e-9)
    for _ in range(20):
        L_ = Ug[:, :k_] * sg[:k_] + 0.3 * rng.standard_normal((m_, k_)); R__ = Vg[:k_] + 0.3 * rng.standard_normal((k_, n_))
        okE &= ((G - L_ @ R__) ** 2).sum() >= best - 1e-9
        # the best rank-k fit for a random column space, by least squares
        Bc = rng.standard_normal((m_, k_)); fit = Bc @ np.linalg.lstsq(Bc, G, rcond=None)[0]
        okE &= ((G - fit) ** 2).sum() >= best - 1e-9
chk('l10.mc.eckart-young', okE)

# ------------------------------------------------------------------ L3: l11
f = 'l11-principal-components'
pts = np.array([[q_['x'], q_['y']] for q_ in at(f, 'screens[0].canvas.state.points') if re.fullmatch(r'p\d+', q_.get('id', ''))])
sums = floats(at(f, 'screens[1].prose'))
chk('l11.s1.sums', np.allclose(pts.sum(0), 0, atol=1e-9) and all(any(close(x, y, 1e-9) for y in sums) for x in (pts[:, 0] @ pts[:, 0], pts[:, 0] @ pts[:, 1], pts[:, 1] @ pts[:, 1])))
Sg = np.cov(pts.T)
chk('l11.s1.keys', np.allclose([Sg[0, 0], Sg[0, 1], Sg[1, 1]], [r[1]['answer'] for r in at(f, 'screens[1].widget.rows')]))
lam, V = np.linalg.eigh(Sg)
chk('l11.s0.target', np.allclose(np.abs(3 * V[:, 1]), np.abs(at(f, 'screens[0].widget.points[0].target')), atol=1e-3))
chk('l11.s0.slip-figures', any(close(Sg[0, 0], x) for x in floats(at(f, 'screens[0].feedback.byKey.axis'))) and any(close(qf(Sg, [1, 1]) / 2, x) for x in floats(at(f, 'screens[0].feedback.byKey.diag'))))
chk('l11.s2.key', close(lam[0], at(f, 'screens[2].widget.answer')))
chk('l11.s3.key', close(round(abs(pts[0] @ V[:, 1]), 3), at(f, 'screens[3].widget.answer')) and close(np.var(pts @ V[:, 1], ddof=1), lam[1]))
tb = at(f, 'screens[4].canvas.params.rows'); ssv = np.linalg.svd(pts, compute_uv=False)
chk('l11.s4.table', close(round(ssv[0], 3), float(tb[0][1])) and close(round(ssv[1], 3), float(tb[1][1])) and np.allclose(ssv ** 2 / 9, lam[::-1])
    and np.allclose(np.abs(vecs(tb[2][1])[0]), np.round(np.abs(V[:, 1]), 3)) and np.allclose(np.abs(vecs(tb[3][1])[0]), np.round(np.abs(V[:, 0]), 3)))
raw = np.array([[q_['x'], q_['y']] for q_ in at(f, 'screens[5].canvas.state.points') if re.fullmatch(r'p\d+', q_.get('id', ''))])
Rw = raw.T @ raw / 9; mu = raw.mean(0)
chk('l11.s5.identity', np.allclose(Rw, np.cov(raw.T) + 10 / 9 * np.outer(mu, mu)) and np.allclose(np.cov(raw.T), Sg) and np.allclose(mu, [2, -2]))
va = np.linalg.eigh(Rw)[1][:, 1]; anga = math.degrees(math.atan(va[1] / va[0]))
chk('l11.s5.angles', close(round(anga), -29) and '-29' in at(f, 'screens[5].explain.text') and close(round(math.degrees(math.atan(V[1, 1] / V[0, 1]))), 27))
p6 = np.array([[q_['x'], q_['y']] for q_ in at(f, 'screens[6].canvas.state.points') if re.fullmatch(r'p\d+', q_.get('id', ''))])
chk('l11.s6.isotropic', np.allclose(np.cov(p6.T), 2 * np.eye(2)))
tbl = np.array([[float(x) for x in r[1:]] for r in at(f, 'screens[9].canvas.params.rows')])
C9 = np.cov(tbl.T); e9 = eigs(C9)
chk('l11.s9.key', np.allclose(C9, [[2.0, 1.8], [1.8, 2.0]]) and close(e9[1] / e9.sum(), at(f, 'screens[9].widget.answer')) and np.allclose(tbl.mean(0), [0.3, 0.2]))
qo = opts(f, 'quiz[1]'); Sq = pms(at(f, 'quiz[1].prose'))[0]
z = rng.standard_normal((400000, 2)) @ np.linalg.cholesky(Sq).T; vq = np.linalg.eigh(Sq)[1][:, 1]
chk('l11.q.loading-mc', abs(abs(np.corrcoef(z[:, 1], z @ vq)[0, 1]) - floats(qo[correct_id(f, 'quiz[1]')]['text'])[0]) < 0.004
    and close(round(Sq[0, 1] / math.sqrt(Sq[0, 0] * Sq[1, 1]), 3), floats(qo['ab']['text'])[0]))
chk('l11.q.score', close(round(np.array([3, 1]) @ np.array([2, 1]) / math.sqrt(5), 2), at(f, 'quiz[2].widget.answer')))
chk('l11.q.svd-share', close(round(100 / 116, 4), at(f, 'quiz[3].widget.answer')))
# MC: PC1 maximises the variance along a unit direction; raw (undemeaned) PCA chases a large mean on fresh data
okP = True; chase = 0
for _ in range(200):
    G = rng.standard_normal((30, 3)) @ rng.standard_normal((3, 3)); Gc = G - G.mean(0); Sx = Gc.T @ Gc / 29
    l_, V_x = np.linalg.eigh(Sx); dd = rng.standard_normal((3000, 3)); dd /= np.linalg.norm(dd, axis=1)[:, None]
    okP &= np.einsum('ij,jk,ik->i', dd, Sx, dd).max() <= l_[-1] + 1e-9 and close(np.var(Gc @ V_x[:, -1], ddof=1), l_[-1], 1e-9)
    mu_ = 10 * rng.standard_normal(3); Graw = Gc / np.sqrt(l_[-1]) + mu_
    vr = np.linalg.eigh(Graw.T @ Graw / 29)[1][:, -1]
    chase += abs(vr @ mu_) / np.linalg.norm(mu_) > 0.99
chk('l11.mc.pc1-maximises-variance', okP); chk('l11.mc.raw-pca-chases-mean', chase >= 195, str(chase))

# ------------------------------------------------------------------ L3: l12
f = 'l12-yield-curve'
g = {}; exec(at(f, 'screens[4].widget.solution'), g); Xy = g['X']
bars = np.array([[float(x) for x in re.search(r'\[(.*?)\]', at(f, 'screens[0].canvas.derive')['values.' + k]).group(1).split(',')] for k in ('2y', '5y', '10y', '20y', '30y')]).T
chk('l12.s0.same-data', np.allclose(bars, Xy))
same = [i + 1 for i, r_ in enumerate(Xy) if np.all(r_ > 0) or np.all(r_ < 0)]
chk('l12.s0.key', len(same) == at(f, 'screens[0].widget.answer') and [int(x) for x in floats(at(f, 'screens[0].widget.accept').split(';')[0])[1:]] == same, str(same))
vals, vcs = g['pca_eigen'](Xy); Ld = g['loadings'](Xy, 5); sh = vals / vals.sum()
chk('l12.s1.test-values', np.allclose(np.round(vals, 4), lit(at(f, 'screens[1].widget.tests[0].expect'))) and np.allclose(np.round(sh, 4), lit(at(f, 'screens[2].widget.tests[0].expect'))))
chk('l12.s3.table', np.allclose([float(r_[1]) for r_ in at(f, 'screens[3].canvas.params.rows')], np.round(vals[::-1], 4)))
chk('l12.s5.bars', np.allclose(np.array([[float(x) for x in re.search(r'\[(.*?)\]', at(f, 'screens[5].canvas.derive')['values.' + k]).group(1).split(',')] for k in ('2y', '5y', '10y', '20y', '30y')]), np.round(Ld[:, :3], 4)))
changes = [int((np.diff(np.sign(Ld[:, j])) != 0).sum()) for j in range(3)]
chk('l12.s5.sign-changes', changes == [0, 1, 2])
chk('l12.s7.key', close(round(sh[:2].sum(), 4), at(f, 'screens[7].widget.answer')))
tb = np.array([[float(x) for x in r_[1:]] for r_ in at(f, 'screens[8].canvas.params.rows')])
chk('l12.s8.table-loadings', np.allclose(tb[:, 1:], np.round(Ld[:, :2], 2)))
chk('l12.s8.key', close(round(tb[:, 0] @ tb[:, 1]), at(f, 'screens[8].widget.answer')))
ex = at(f, 'screens[8].explain.text'); Cy = np.cov(Xy.T)
hd = tb[:, 0].copy(); ab = np.linalg.solve(np.array([[tb[0, 1], tb[4, 1]], [tb[0, 2], tb[4, 2]]]), -np.array([tb[:, 0] @ tb[:, 1], tb[:, 0] @ tb[:, 2]])); hd[0] += ab[0]; hd[4] += ab[1]
kept = (hd @ Cy @ hd) / (tb[:, 0] @ Cy @ tb[:, 0])
chk('l12.s8.explain-figures', close(round(tb[:, 0] @ tb[:, 2]), 63) and '63' in ex and close(round(100 * sh[2:].sum(), 1), 3.3) and '3.3%' in ex and close(round(100 * kept), 11) and '11%' in ex
    and close(round(abs(Ld[0, 2]), 2), 0.73) and '0.73' in ex, 'kept %.4f' % kept)
# eigh ascending always; eig promises no order and returns a complex array on rank-deficient covariance matrices
asc = True; unordered = cplx = 0
for _ in range(200):
    n_, m_ = (8, 20) if _ % 2 else (15, 5)
    G = rng.standard_normal((n_, m_)); G -= G.mean(0); Cx = G.T @ G / (n_ - 1)
    asc &= bool(np.all(np.diff(np.linalg.eigh(Cx)[0]) >= -1e-12))
    we = np.linalg.eig(Cx)[0]; unordered += not np.all(np.diff(we.real) <= 1e-12); cplx += np.iscomplexobj(we)
chk('l12.mc.eigh-ascending', asc); chk('l12.mc.eig-no-order', unordered > 100, str(unordered)); chk('l12.mc.eig-may-be-complex', cplx > 0, str(cplx))
chk('l12.q.share', close(48 / 50, at(f, 'quiz[2].widget.answer')))

# review-3, homework-3, problems-3
f = 'review-3'
A = pms(at(f, 'items[0].prose'))[0]
chk('r3.no-eigen', close(np.linalg.svd(A, compute_uv=False)[0], at(f, 'items[0].widget.answer')) and close(round(abs(np.linalg.eigvals(A)[0].imag), 3), wrongs(f, 'items[0]')['eig']))
chk('r3.share', close(round(36 / 49, 4), at(f, 'items[2].widget.answer')) and at(f, 'items[3].widget.answer') == 4)
S4 = pms(at(f, 'items[4].prose'))[0]
chk('r3.pc-share', close(round(eigs(S4)[1] / S4.trace(), 4), at(f, 'items[4].widget.answer')))
chk('r3.svd-share', close(144 / 160, at(f, 'items[8].widget.answer')))
chk('r3.tall', close(round(np.linalg.svd(pms(at(f, 'items[9].prose'))[0], compute_uv=False)[1], 3), at(f, 'items[9].widget.answer')))
f = 'homework-3'
chk('h3.indefinite', close(np.linalg.svd(pms(at(f, 'items[0].prose'))[0], compute_uv=False)[1], at(f, 'items[0].widget.answer')))
A1 = pms(at(f, 'items[1].prose'))[0]; r = [x[1]['answer'] for x in at(f, 'items[1].widget.rows')]; G1 = A1.T @ A1; s1_ = np.linalg.svd(A1, compute_uv=False)
chk('h3.table', np.allclose([G1[0, 0], G1[0, 1], G1[1, 1], s1_[0], round(s1_[1], 3)], r))
chk('h3.expr', all(close(max(1, t) ** 2 / (1 + t * t), t * t / (1 + t * t)) for t in (1.5, 2, 7)) and at(f, 'items[3].widget.answer') == '\\frac{t^2}{1+t^2}')
chk('h3.factor', close(round(sq[0] ** 2 / (sq ** 2).sum(), 4), at(f, 'items[4].widget.answer')))
S5 = pms(at(f, 'items[5].prose'))[0]
chk('h3.spread', close(qf(S5, [1, -1]), at(f, 'items[5].widget.answer')))
chk('h3.spread.half-rule', all((2 * (1 - rho) < 1) == (rho > 0.5) for rho in np.linspace(-0.99, 0.99, 199)) and '0.5' in at(f, 'items[5].explain.text'))
prm = at(f, 'items[8].prompt'); mdl = at(f, 'items[8].model')
chk('h3.long.prompt-figures', all(('%.2f' % v) in prm for v in vals[:5]) and all(('%.2f' % abs(x)) in prm for x in Ld[:, 0]) and all(('%.2f' % abs(x)) in prm for x in Ld[:, 1]))
l1r, l2r = np.round(Ld[:, 0], 2), np.round(Ld[:, 1], 2); sb = np.array([-100, -200, -300, -200, -100.])
e1, e2 = sb @ l1r, sb @ l2r; var12 = 36.08 * e1 ** 2 + 7.16 * e2 ** 2
a_, b_ = np.linalg.solve(np.array([[0.42, 0.49], [-0.45, 0.68]]), [-e1, -e2])
hd = sb.copy(); hd[0] += 597; hd[4] += 302.5; kept = (hd @ Cy @ hd) / (sb @ Cy @ sb)
chk('h3.long.model-figures', close(e1, -399) and close(e2, 63) and '5{,}772{,}390' in mdl and close(round(var12), 5772390) and '2,403' in mdl and close(round(math.sqrt(var12)), 2403)
    and '2,397' in mdl and close(round(math.sqrt(36.08) * 399), 2397) and close(round(a_), 597) and close(round(b_, 1), 302.5) and '0.5061' in mdl
    and close(round(100 * kept), 11) and abs(math.sqrt(hd @ Cy @ hd) - 790) < 5 and '790' in mdl and close(round(100 * (36.08 + 7.16) / 44.71, 1), 96.7), 'kept %.4f sd %.1f' % (kept, math.sqrt(hd @ Cy @ hd)))
f = 'problems-3'
A = pms(at(f, 'items[0].prose'))[0]; G = A.T @ A; U, s, Vt = np.linalg.svd(A, full_matrices=False); A1 = s[0] * np.outer(U[:, 0], Vt[0])
chk('p3.sales', close(G[0, 1], at(f, p(0, 0) + '.widget.answer')) and np.allclose(eigs(G), sorted(at(f, p(0, 1) + '.widget.answers')))
    and np.allclose(np.abs(U[:, 0]), vecs(at(f, p(0, 2) + '.widget.answer'))[0]) and np.allclose(A1[:, 0], vecs(at(f, p(0, 3) + '.widget.answer'))[0])
    and close(round((A1 ** 2).sum() / (A ** 2).sum(), 3), at(f, p(0, 4) + '.widget.answer')))
fl_ = floats(at(f, 'items[1].prose')); wd, cl = np.array(fl_[:5]), np.array(fl_[5:10]); Sc = np.cov(wd, cl)
lam, V = np.linalg.eigh(Sc); v1 = V[:, 1] * np.sign(V[np.argmax(np.abs(V[:, 1])), 1]); sc = (np.array([wd[0], cl[0]]) - [wd.mean(), cl.mean()]) @ v1
chk('p3.crabs', close(Sc[0, 1], at(f, p(1, 0) + '.widget.answer')) and np.allclose(pms(at(f, p(1, 1) + '.question'))[0], Sc) and np.allclose(lam, sorted(at(f, p(1, 1) + '.widget.answers')))
    and np.allclose(v1, vecs(at(f, p(1, 2) + '.widget.answer'))[0]) and close(sc, at(f, p(1, 3) + '.widget.answer')) and close(round(sc / math.sqrt(lam[1]), 3), at(f, p(1, 4) + '.widget.answer'))
    and close(np.var((np.vstack([wd, cl]).T - [wd.mean(), cl.mean()]) @ v1, ddof=1), lam[1]))
sv_ = np.array([30, 15, 6, 3.]); lam_ = sv_ ** 2 / 30; cum = np.cumsum(lam_) / lam_.sum()
chk('p3.sites', close(lam_.sum(), at(f, p(2, 0) + '.widget.answer')) and close(round(cum[1], 3), at(f, p(2, 1) + '.widget.answer')) and int(np.argmax(cum >= 0.99)) + 1 == at(f, p(2, 2) + '.widget.answer')
    and close(sv_[3] ** 2, at(f, p(2, 3) + '.widget.answer')))


# ------------------------------------------------------------------ every printed sum and product, in every string of the 22 files
# "a + b - c = d" and "a x b = d" written with plain decimals: FAIL when d is false at its own printed precision (judged on the
# printed inputs); NOTE (not a failure) when "=" joins a sum whose printed addends reach d only after rounding.
NUM = r'\d+(?:\.\d+)?'
SUM = re.compile(r'(?<![\w.^/({}\\])(-?%s(?:\s*[-+]\s*%s)+)\s*(=|\\approx)\s*(-?%s)(?!\s*(?:\\times|\\cdot|\\%%|/|\^|\(|\{|[\d.]|[-+]\s*\d))' % (NUM, NUM, NUM))
PRD = re.compile(r'(?<![\w.^/({}\\+-])(?<![-+] )(%s)\s*(?:\\times|\\cdot)\s*(%s)\s*(=|\\approx)\s*(-?%s)(?!\s*(?:\\times|\\cdot|/|\^|\(|\{|[\d.]|[-+]\s*\d))' % (NUM, NUM, NUM))
dp = lambda t: len(t.split('.')[1]) if '.' in t else 0
NOTES = []


def strings(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if k not in ('starter', 'solution', 'source', 'setup', 'call', 'expect', 'derive', 'params'):
                yield from strings(v, path + '.' + k if path else k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from strings(v, '%s[%d]' % (path, i))
    elif isinstance(o, str):
        yield path, o


nsum = nprd = 0
for fn in sorted(x[:-5] for x in os.listdir(C) if x.endswith('.json')):
    m = re.match(r'l(\d+)-', fn)
    if fn == 'course' or fn.endswith('-4') or (m and int(m.group(1)) > 12):
        continue
    for path, text in strings(J(fn)):
        t = text.replace('{,}', '').replace('−', '-').replace('\\,', '').replace('\\text{£}', '').replace('£', '')
        for mm in SUM.finditer(t):
            before = t[:mm.start()].rstrip()
            if before.endswith(('\\times', '\\cdot')):
                continue
            total = sum(float(x.replace(' ', '')) for x in re.findall(r'[-+]?\s*' + NUM, mm.group(1)))
            c = mm.group(3); nsum += 1
            okp = abs(round(total, dp(c)) - float(c)) < 1e-9 or abs(total - float(c)) <= 0.5 * 10 ** -dp(c) + 1e-9
            chk('printed-sum %s %s: %s' % (fn, path, mm.group(0)), okp, 'the printed terms add to %.6g' % total)
            if okp and mm.group(2) == '=' and abs(total - float(c)) > 1e-9:
                NOTES.append('NOTE rounded sum under "=": %s %s: %s (the printed terms add to %.6g)' % (fn, path, mm.group(0), total))
        for mm in PRD.finditer(t):
            prod = float(mm.group(1)) * float(mm.group(2)); c = mm.group(4); nprd += 1
            chk('printed-product %s %s: %s' % (fn, path, mm.group(0)), abs(prod - float(c)) <= 0.5 * 10 ** -dp(c) + 1e-9, 'the product is %.6g' % prod)
chk('printed-sum.scan-ran', nsum > 100 and nprd > 10, '%d sums, %d products' % (nsum, nprd))
if TEST6_NOTE:
    NOTES.append(TEST6_NOTE)
for n_ in NOTES:
    print(n_)
print('%d printed sums and %d printed products scanned; %d NOTE lines (findings that are not false as stated)' % (nsum, nprd, len(NOTES)))

print('%d checks, %d failed' % (N[0], len(FAILS)))
sys.exit(1 if FAILS else 0)
