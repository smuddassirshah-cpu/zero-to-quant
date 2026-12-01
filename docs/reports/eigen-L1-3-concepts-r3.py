#!/usr/bin/env python3
"""Concept audit, eigen levels 1 to 3, round 3 (blind). Recomputes every key, slip and printed figure
that the ledger cites, and tests the empirical claims by simulation. Every check reads the key, slip
or sentence from the JSON at run time. Exit 0 on correct content; a failing check is a finding.

Run from the repo root with the venv Python:
    python docs/reports/eigen-L1-3-concepts-r3.py
"""
import json, math, os, re, sys
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'eigen')
_cache = {}
def J(name):
    if name not in _cache:
        _cache[name] = json.load(open(os.path.join(ROOT, name + '.json')))
    return _cache[name]

FAILS, N = [], [0]
def chk(name, cond, detail=''):
    N[0] += 1
    if not cond:
        FAILS.append(f'{name}: {detail}')
        print('FAIL', name, detail)

def close(a, b, tol=1e-9):
    return abs(a - b) <= tol + 1e-9 * max(1.0, abs(b))

def wid(obj):
    return obj['widget']
def tol_of(w):
    t = w.get('tol', {'abs': 0})
    return t.get('abs', 0)
def key(name, obj, value):
    """The numeric key equals an independent recomputation, inside the widget's own band."""
    w = wid(obj)
    chk(name + ' key', close(w['answer'], value, tol_of(w)), f"key {w['answer']} recomputed {value}")
def slip(name, obj, sid, value):
    w = wid(obj)
    e = [x for x in w.get('wrong', []) if x['id'] == sid]
    if not e:
        chk(name + ' slip ' + sid, True)   # slip removed by a fix: nothing to test
        return
    e = e[0]
    v = e['value']
    if isinstance(v, str):
        v = [float(t) for t in v.split(',')]
        chk(name + ' slip ' + sid, sorted(v) == sorted(value), f'slip {v} recomputed {value}')
    else:
        chk(name + ' slip ' + sid, close(v, value, e.get('tol', {}).get('abs', 0)), f'slip {v} recomputed {value}')
def cells(name, obj, values):
    got = [(c['answer'], c.get('tol', {}).get('abs', 0)) for r in wid(obj)['rows'] for c in r if isinstance(c, dict) and c.get('edit')]
    chk(name + ' cells', len(got) == len(values) and all(close(g, v, t) for (g, t), v in zip(got, values)), f'{[g for g, _ in got]} vs {values}')
def correct_opt(name, obj, oid):
    c = [o['id'] for o in wid(obj)['options'] if o.get('correct')]
    chk(name + ' correct option', c == ([oid] if isinstance(oid, str) else oid), f'{c} vs {oid}')
def says(name, text, *nums, places=None):
    """Each number is printed in the text (as written)."""
    for n in nums:
        chk(f'{name} prints {n}', str(n) in text, 'figure missing or changed: check it by hand')
def cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]
def M(*rows):
    return np.array(rows, dtype=float)
def eig_sorted(A):
    return sorted(np.linalg.eigvals(A).real)

# ---------------------------------------------------------------- level 1
l1 = J('l1-directions-that-stay'); S = l1['screens']; Q = l1['quiz']
A = M([2, 1], [1, 2]); B = M([1, 2], [2, 1]); T = M([4, 1], [2, 3])
key('l1 s1', S[1], (A @ [1, -1])[0] / 1)
slip('l1 s1', S[1], 'three', (A @ [1, 1])[0])
chk('l1 s2 tap set', sorted(wid(S[2])['answer']) == sorted(k for k, v in {'a': (2, 2), 'b': (-1.5, -1.5), 'c': (-2, 2), 'd': (3, 0), 'e': (.5, -2.5)}.items() if abs(cross2(v, A @ v)) < 1e-9))
key('l1 s3', S[3], (B @ [1, -1])[0])
chk('l1 s4 rotation has no real eigenvalue', all(abs(z.imag) > 0 for z in np.linalg.eigvals(M([0, -1], [1, 0]))))
correct_opt('l1 s4', S[4], 'none')
chk('l1 s5 q is the eigenvector', np.allclose(T @ [1, -2], 2 * np.array([1, -2])) and abs(cross2([1, 0], T @ [1, 0])) > 0 and abs(cross2([0, 1], T @ [0, 1])) > 0)
says('l1 s5 byKey.p', S[5]['feedback']['byKey']['p'], '4.47'); chk('l1 s5 sqrt20', round(math.sqrt(20), 2) == 4.47)
Mk = M([.8, .3], [.2, .7]); t8 = wid(S[8])['points'][0]['target']
chk('l1 s8 steady target', np.allclose(Mk @ t8, t8) and close(sum(t8), 1))
for w in wid(S[8])['wrong']:
    c = np.array([np.mean(w['region']['x']), np.mean(w['region']['y'])])
    if w['id'] in ('half-size', 'big'):
        chk('l1 s8 region ' + w['id'] + ' is an eigenvector off the budget', np.allclose(Mk @ c, c) and not close(c.sum(), 1))
    if w['id'] == 'swapped':
        chk('l1 s8 swapped next year', np.allclose(Mk @ c, [.5, .5]))
    if w['id'] == 'equal':
        chk('l1 s8 equal next year', np.allclose(Mk @ c, [.55, .45]))
correct_opt('l1 q-shear', Q[0], 'one'); chk('l1 shear one direction', np.linalg.matrix_rank(M([1, 1], [0, 1]) - np.eye(2)) == 1)
key('l1 q-diag', Q[1], -2); key('l1 q-upper', Q[3], (M([1, 2], [0, 3]) @ [1, 1])[0]); slip('l1 q-upper', Q[3], 'len', math.sqrt(18))

l2 = J('l2-characteristic'); S = l2['screens']; Q = l2['quiz']
correct_opt('l2 s0', S[0], 'two'); chk('l2 s0 eigen 1,3', np.allclose(eig_sorted(A), [1, 3]))
cells('l2 s1', S[1], [np.linalg.det(T - l * np.eye(2)) for l in (2, 3, 4, 5)])
cells('l2 s2', S[2], eig_sorted(M([6, 2], [2, 3])))
cells('l2 s3', S[3], [1, -2]); chk('l2 s3 vectors', np.allclose(T @ [1, 1], [5, 5]) and np.allclose(T @ [1, -2], [2, -4]))
cells('l2 s4', S[4], [2 - np.linalg.matrix_rank(M([2, 1], [0, 2]) - 2 * np.eye(2)), 2])
chk('l2 s5 eigen', np.allclose(eig_sorted(M([1, 2], [3, 2])), [-1, 4])); correct_opt('l2 s5', S[5], 'right')
Sg = M([5, 2], [2, 2]); cells('l2 s8', S[8], [6, 1, 1]); chk('l2 s8 eigen', np.allclose(eig_sorted(Sg), [1, 6]) and np.allclose(Sg @ [2, 1], [12, 6]) and np.allclose(Sg @ [1, -2], [1, -2]))
# Rayleigh claim by simulation: over unit weights the variance stays inside [1, 6]
rng = np.random.default_rng(14); w = rng.normal(size=(20000, 2)); w /= np.linalg.norm(w, axis=1)[:, None]
q = np.einsum('ij,jk,ik->i', w, Sg, w); chk('l2 s8 unit eigenvectors give most and least variance', q.min() >= 1 - 1e-9 and q.max() <= 6 + 1e-9 and q.max() > 5.99 and q.min() < 1.01)
A7 = M([7, -2], [4, 1]); key('l2 q-larger', Q[1], max(eig_sorted(A7))); slip('l2 q-larger', Q[1], 'det', round(np.linalg.det(A7))); slip('l2 q-larger', Q[1], 'trace', np.trace(A7))
chk('l2 q-vector', np.allclose(A7 @ [1, 2], [3, 6]) and np.allclose((A7 - 3 * np.eye(2)) @ [2, 1], [6, 6]) and np.allclose((A7 - 3 * np.eye(2)) @ [4, -2], [20, 20]) and np.allclose(A7 @ [1, 1], [5, 5]))
key('l2 q-det', Q[3], 2 * -3)
# l2 s4: the matrix called "the shear" must be a shear (determinant 1, fixing its line pointwise)
txt = S[4]['explain']['text'] + ' ' + S[4]['prose']
m4 = re.search(r'\\begin\{pmatrix\} *(-?\d+) *& *(-?\d+) *\\\\ *(-?\d+) *& *(-?\d+)', S[4]['prose'])
S4 = M([int(m4.group(1)), int(m4.group(2))], [int(m4.group(3)), int(m4.group(4))])
is_shear = close(np.linalg.det(S4), 1) and np.allclose(S4 @ [1, 0], [1, 0])
chk('l2 s4 matrix named a shear is a shear', is_shear or 'The shear $\\mathbf{S}$' not in S[4]['explain']['text'], f'S = {S4.tolist()} doubles (1, 0); a shear fixes its line and has determinant 1')

l3 = J('l3-eigenbasis'); S = l3['screens']; Q = l3['quiz']
chk('l3 s0 target', np.allclose(wid(S[0])['points'][0]['target'], A @ [3, 1]))
X = M([1, 1], [1, -1]); cells('l3 s2', S[2], list(np.linalg.inv(X).ravel()))
cells('l3 s3', S[3], list(np.linalg.matrix_power(A, 2)[0])); cells('l3 s4', S[4], list(np.linalg.matrix_power(A, 10)[0]))
X2 = M([1, 1], [1, -2]); X2i = np.linalg.inv(X2)
chk('l3 s6 right', np.allclose(X2 @ np.diag([5, 2]) @ X2i, T)); chk('l3 s6 order product', np.allclose(X2 @ np.diag([2, 5]) @ X2i, [[3, -1], [-2, 4]])); chk('l3 s6 flip product', np.allclose(X2i @ np.diag([5, 2]) @ X2, T.T))
P = M([.95, .1], [.05, .9]); P10 = np.linalg.matrix_power(P, 10)
key('l3 s9', S[9], P10[1, 0]); slip('l3 s9', S[9], 'no-cure', 1 - .95 ** 10); slip('l3 s9', S[9], 'add', 10 * .05); slip('l3 s9', S[9], 'limit', 1 / 3)
chk('l3 s9 eigenpairs', np.allclose(P @ [2, 1], [2, 1]) and np.allclose(P @ [1, -1], [.85, -.85]) and round(.85 ** 10, 4) == 0.1969)
A3 = M([3, 1], [1, 3]); key('l3 q-cube', Q[2], np.linalg.matrix_power(A3, 3)[0, 0]); slip('l3 q-cube', Q[2], 'half', 64 + 8); slip('l3 q-cube', Q[2], 'sum', 6 ** 3)
chk('l3 q-defective', np.linalg.matrix_rank(M([4, 1], [0, 4]) - 4 * np.eye(2)) == 1)

l4 = J('l4-where-it-settles'); S = l4['screens']; Q = l4['quiz']
Mb = M([.9, .2], [.1, .8]); chk('l4 s0/s1 steady', np.allclose(Mb @ [2, 1], [2, 1]) and np.allclose(eig_sorted(Mb), [.7, 1]))
cells('l4 s2', S[2], [2 / 3, 1 / 3])
gap = lambda k: .7 ** k / 3
key('l4 s3', S[3], next(k for k in range(1, 50) if gap(k) < .01)); slip('l4 s3', S[3], 'no-third', next(k for k in range(1, 50) if .7 ** k < .01))
slip('l4 s3', S[3], 'linear', math.ceil((1 / 3 - .01) / (1 / 3 * .3)))
says('l4 s3 accept', wid(S[3])['accept'], '0.0094', '0.0135'); chk('l4 s3 figures', round(gap(10), 4) == .0094 and round(gap(9), 4) == .0135)
Mt = M([.8, .6], [.2, .4]); v = np.array([3, 1]) / math.sqrt(10)
chk('l4 s5 unit vector and share', round(v[0], 3) == .949 and round(v[1], 3) == .316 and close(3 / 4, .75) and np.allclose(Mt @ [3, 1], [3, 1]) and close(min(eig_sorted(Mt)), .2))
correct_opt('l4 s5', S[5], 'right')
M3 = M([.95, .1, 0], [.05, .85, .15], [0, .05, .85]); st = np.array([6, 3, 1]) / 10
cells('l4 s8', S[8], list(st) + [50]); chk('l4 s8 steady and eigenvalues', np.allclose(M3 @ st, st) and np.allclose(eig_sorted(M3), [.75, .9, 1]))
Mq = M([.7, .4], [.3, .6]); key('l4 q-steady', Q[0], 4 / 7); slip('l4 q-steady', Q[0], 'unit', 4 / 5); key('l4 q-speed', Q[1], min(eig_sorted(Mq))); key('l4 q-three', Q[2], 5 / 10)
# simulation: a Markov chain with a second eigenvalue EQUAL TO +1 still settles (two absorbing states); only -1 (or complex of size 1) oscillates
Pab = M([1, .5, 0], [0, 0, 0], [0, .5, 1]); s = np.array([.2, .5, .3]); lim = np.linalg.matrix_power(Pab, 60) @ s
settles_with_lambda2_plus_1 = np.allclose(Pab @ lim, lim) and sorted(abs(np.linalg.eigvals(Pab)))[-2] > 1 - 1e-12
idea = l4['summary']['ideas'][2]
chk('l4 summary: |lambda_2| = 1 "never settles"', not (settles_with_lambda2_plus_1 and re.search(r'\|\\lambda_2\| = 1', idea) and 'never settles' in idea),
    'a chain with lambda_2 = +1 (two absorbing states, or I) does settle; only lambda_2 = -1 keeps swinging')

r1 = J('review-1')['items']
chk('r1 eigen checks', np.allclose(M([3, 2], [1, 4]) @ [2, -1], [4, -2])); cells('r1 eigenvalues', r1[1], eig_sorted(M([1, 4], [2, 3])))
cells('r1 build', r1[3], list((X @ np.diag([4, 2]) @ np.linalg.inv(X))[0])); key('r1 power', r1[4], np.linalg.matrix_power(A3, 5)[0, 1]); slip('r1 power', r1[4], 'diag', np.linalg.matrix_power(A3, 5)[0, 0]); slip('r1 power', r1[4], 'nohalf', 4 ** 5 - 2 ** 5)
key('r1 reflect', r1[6], -1); Mr = M([.6, .2], [.4, .8]); key('r1 steady', r1[7], 2 / 3); chk('r1 steady vec', np.allclose(Mr @ [1, 2], [1, 2]) and np.allclose(Mr @ [.5, .5], [.4, .6]))
key('r1 gap', r1[8], min(eig_sorted(Mr)) ** 3); slip('r1 gap', r1[8], 'lin', 3 * .4); slip('r1 gap', r1[8], 'keep', .6 ** 3)

h1 = J('homework-1')['items']
Ah = M([5, -2], [1, 2]); cells('h1 eigenpairs', h1[0], [4, 1, 3, 1]); chk('h1 eigenpairs check', np.allclose(Ah @ [2, 1], [8, 4]) and np.allclose(Ah @ [1, 1], [3, 3]))
A33 = M([2, 1, 0], [0, 3, 1], [0, 0, -1]); cells('h1 triangular', h1[1], [3, 2, -1, 1, 0]); chk('h1 triangular vec', np.allclose(A33 @ [1, 1, 0], [3, 3, 0]) and close(np.linalg.det(A33), -6))
chk('h1 char poly', np.allclose(np.poly(M([3, 1], [2, 2])), [1, -5, 4]) and 'x^2-5x+4' in wid(h1[2])['answer'])
for n in (1, 2, 3, 6): chk(f'h1 power formula n={n}', close((2 * 5 ** n + 2 ** n) / 3, np.linalg.matrix_power(T, n)[0, 0]))
chk('h1 power formula key text', wid(h1[4])['answer'].replace(' ', '') == '\\frac{2\\cdot5^n+2^n}{3}')
G = M([1, .1], [.05, .95]); x10 = np.linalg.matrix_power(G, 10) @ [100, 100]
cells('h1 economy', h1[5], [max(eig_sorted(G)), 2 / 3, x10[0]]); says('h1 economy explain', h1[5]['explain']['text'], '205.563', '217.186', '11.623'); chk('h1 economy printed figures', round(400 / 3 * 1.05 ** 10, 3) == 217.186 and round(100 / 3 * .9 ** 10, 3) == 11.623 and round(x10[0], 3) == 205.563)
Mh = M([.9, .15, 0], [.1, .8, .1], [0, .05, .9]); sh = np.array([3, 2, 1]) / 6
cells('h1 regimes', h1[6], [sh[2], sh @ [2, 1, -3]]); chk('h1 regimes steady, eigenvalues', np.allclose(Mh @ sh, sh) and np.allclose(eig_sorted(Mh), [.7, .9, 1]))
Ph = M([.7, .2], [.3, .8]); model = h1[8]['model']
chk('h1 longform', np.allclose(eig_sorted(Ph), [.5, 1]) and np.allclose(Ph @ [2, 3], [2, 3]) and np.allclose(np.linalg.inv(M([2, 1], [3, -1])), [[.2, .2], [.6, -.4]]) and next(k for k in range(50) if .6 * .5 ** k < .01) == 6 and round(math.log2(60), 2) == 5.91)
says('h1 longform model', model, '5.91', '0.01875', '0.009375', '6 months')

p1 = J('problems-1')['items']
def part(item, i): return item['parts'][i]
key('p1 warp lam', part(p1[0], 0), 2); key('p1 warp b', part(p1[0], 1), -6); slip('p1 warp b', part(p1[0], 1), 'wrong-entry', 2 - 12); slip('p1 warp b', part(p1[0], 1), 'carried', 4 * 3 - 12)
Aw = M([4, -6], [1, -1]); key('p1 warp mu', part(p1[0], 2), min(eig_sorted(Aw))); slip('p1 warp mu', part(p1[0], 2), 'det-sign', (4 * -1 - 6) / 2)
chk('p1 warp A^4 w', np.allclose(np.linalg.matrix_power(Aw, 4) @ [5, 2], [50, 17]) and '(50, 17)' == wid(part(p1[0], 4))['answer'])
c = np.linalg.solve(M([3, -2], [1, 1]), [5, 2]); chk('p1 warp carried slip', np.allclose(16 * c[0] * np.array([3, 1]) + c[1] * np.array([-2, 1]), [86, 29]) and np.allclose(Aw @ [-2, 1], [-14, -3]))
t = [1, 1]
for n in range(2, 12): t.append(t[-1] + 6 * t[-2])
key('p1 path t10', part(p1[1], 3), t[10]); slip('p1 path', part(p1[1], 3), 'first-entry', t[11]); slip('p1 path', part(p1[1], 3), 'one-short', t[9]); slip('p1 path', part(p1[1], 3), 'sign', .6 * 3 ** 10 - .4 * 2 ** 10); slip('p1 path', part(p1[1], 3), 'swapped', .4 * 3 ** 10 + .6 * 2 ** 10)
chk('p1 path closed form', all(close(.6 * 3 ** n + .4 * (-2) ** n, t[n]) for n in range(11)))
key('p1 bikes p', part(p1[2], 0), .15 * 400 / 200); Mbk = M([.7, .15], [.3, .85]); key('p1 bikes lam2', part(p1[2], 1), min(eig_sorted(Mbk))); slip('p1 bikes', part(p1[2], 1), 'det-sign', .7 * .85 + .15 * .3); slip('p1 bikes', part(p1[2], 1), 'carried', .925 + .85 - 1)
key('p1 bikes two nights', part(p1[2], 2), (np.linalg.matrix_power(Mbk, 2) @ [600, 0])[0]); slip('p1 bikes', part(p1[2], 2), 'one-night', (Mbk @ [600, 0])[0]); slip('p1 bikes', part(p1[2], 2), 'no-steady', 600 * .55 ** 2); slip('p1 bikes', part(p1[2], 2), 'carried', 200 + 400 * .775 ** 2)
key('p1 bikes first night', part(p1[2], 3), next(k for k in range(1, 50) if 200 + 400 * .55 ** k < 230)); slip('p1 bikes', part(p1[2], 3), 'no-steady', next(k for k in range(1, 50) if 600 * .55 ** k < 30))
Mf = M([0, .5, 0], [1, 0, 1], [0, .5, 0]); Lz = (np.eye(3) + Mf) / 2
chk('p1 frog steady and eigen', np.allclose(Mf @ [.25, .5, .25], [.25, .5, .25]) and np.allclose(Mf @ [1, -2, 1], [-1, 2, -1]) and np.allclose(Mf @ [1, 0, -1], 0))
key('p1 frog lam', part(p1[3], 1), -1); key('p1 frog lazy', part(p1[3], 4), (np.linalg.matrix_power(Lz, 3) @ [1, 0, 0])[0]); slip('p1 frog', part(p1[3], 4), 'half-dropped', .25 + .125); slip('p1 frog', part(p1[3], 4), 'not-lazy', (np.linalg.matrix_power(Mf, 3) @ [1, 0, 0])[0]); slip('p1 frog', part(p1[3], 4), 'carried', .25 + .5)
chk('p1 frog L eigenvalues', np.allclose(Lz @ [1, -2, 1], 0) and np.allclose(Lz @ [1, 0, -1], [.5, 0, -.5]) and wid(part(p1[3], 3))['answer'] == '(0, 0.5)')

# fluency: the three families, sampled
rng = np.random.default_rng(3)
for _ in range(300):
    l1_, gp, tt, sg, sw = rng.integers(-5, 6), rng.integers(1, 7), rng.integers(-3, 5), rng.choice([1, -1]), rng.integers(0, 2)
    if l1_ == 0 or tt == 0 or gp == tt: continue
    a, d = l1_ + tt, l1_ + gp - tt
    b, c = (sg * tt, sg * (gp - tt)) if sw == 0 else (sg * (gp - tt), sg * tt)
    chk('fluency both-eigenvalues family', np.allclose(eig_sorted(M([a, b], [c, d])), sorted([l1_, l1_ + gp])), f'{a, b, c, d}')
    if FAILS: break
for _ in range(300):
    l, a, b, n = rng.integers(-4, 6), rng.integers(-4, 7), rng.integers(-4, 5), rng.integers(-2, 3)
    if l == 0 or b == 0 or n == 0 or l == a: continue
    g = math.gcd(abs(l - a), abs(b)); d = l - b * n / g; c = (l - a) * n / g; v = (l - a) / b
    chk('fluency eigenvector family', np.allclose(M([a, b], [c, d]) @ [1, v], l * np.array([1, v])), f'{a, b, c, d, l}')
    if FAILS: break

# ---------------------------------------------------------------- level 2
l5 = J('l5-perpendicular-eigenvectors'); S = l5['screens']; Q = l5['quiz']
r = 1 / math.sqrt(2); Qm = M([r, -r], [r, r])
cells('l5 s2', S[2], list((Qm.T @ A @ Qm).ravel())); correct_opt('l5 s3', S[3], 'transpose')
chk('l5 s3 recip product', np.allclose(M([math.sqrt(2), -math.sqrt(2)], [math.sqrt(2), math.sqrt(2)]) @ Qm, [[0, -2], [2, 0]]))
q1, q2 = Qm[:, 0], Qm[:, 1]; cells('l5 s4', S[4], list((5 * np.outer(q1, q1) + np.outer(q2, q2)).ravel())); chk('l5 s5 pieces add to I', np.allclose(np.outer(q1, q1) + np.outer(q2, q2), np.eye(2)))
Bn = M([2, 1], [0, 3]); ang = math.degrees(math.acos(np.dot([1, 0], [1, 1]) / math.sqrt(2)))
chk('l5 s6 45 degrees', np.allclose(Bn @ [1, 1], [3, 3]) and close(ang, 45, 1e-9)); correct_opt('l5 s6', S[6], 'forty-five')
As = M([2, 2], [2, -1]); chk('l5 s7 eigenpairs', np.allclose(As @ [2, 1], [6, 3]) and np.allclose(As @ [1, -2], [-2, 4]) and np.allclose(M([2, 2], [0, -1]) @ [2, -3], [-2, 3]))
Sp = M([1.1, .3], [.3, 1.9]); chk('l5 s9', np.allclose(Sp @ [1, 3], [2, 6]) and np.allclose(Sp @ [3, -1], [3, -1])); correct_opt('l5 s9', S[9], 'perp')
# simulation: random symmetric matrices have orthogonal eigenvectors and real eigenvalues; random non-symmetric ones with real distinct eigenvalues do not
rng = np.random.default_rng(5); sym_ok = True; non_perp = 0
for _ in range(500):
    R = rng.normal(size=(3, 3)); Sy = R + R.T; w_, V = np.linalg.eig(Sy)
    sym_ok &= np.allclose(V.T @ V, np.eye(3), atol=1e-8) and np.isrealobj(w_)
    Tm = np.triu(rng.normal(size=(2, 2))); V2 = np.linalg.eig(Tm)[1]; non_perp += abs(V2[:, 0] @ V2[:, 1]) > 1e-6
chk('l5 spectral theorem (500 random symmetric), triangular not perpendicular', sym_ok and non_perp > 450)
key('l5 q-inverse', Q[0], np.linalg.inv(M([.6, -.8], [.8, .6]))[0, 1]); key('l5 q-build', Q[1], (4 * np.outer(q1, q1) + 2 * np.outer([r, -r], [r, -r]))[0, 1])

l6 = J('l6-bowls'); S = l6['screens']; Q = l6['quiz']
f = lambda A_, x: np.array(x) @ A_ @ np.array(x)
key('l6 s0', S[0], f(A, [1, -1])); slip('l6 s0', S[0], 'plus', f(A, [1, 1])); slip('l6 s0', S[0], 'half-cross', 2 - 1 + 2)
Ab = M([2, 1.5], [1.5, 2]); th = np.linspace(0, 2 * math.pi, 20001); vals = 2 * np.cos(th) ** 2 + 3 * np.cos(th) * np.sin(th) + 2 * np.sin(th) ** 2
key('l6 s2 min on circle', S[2], vals.min()); slip('l6 s2', S[2], 'largest', vals.max())
key('l6 s3 pivot', S[3], 2 - .5 * 1)
K = M([2, -1, 0], [-1, 2, -1], [0, -1, 2]); cells('l6 s4', S[4], [np.linalg.det(K[:k, :k]) for k in (1, 2, 3)]); chk('l6 s4 eigenvalues', np.allclose(eig_sorted(K), [2 - math.sqrt(2), 2, 2 + math.sqrt(2)]))
R_ = M([1, 0], [1, 1], [0, 1]); cells('l6 s5', S[5], list((R_.T @ R_).ravel()))
Tt = M([1, 2], [2, 1]); chk('l6 s6', close(f(Tt, [1, -1]), -2) and np.allclose(eig_sorted(Tt), [-1, 3])); correct_opt('l6 s6', S[6], 'no')
A39 = M([3, 5], [5, 9]); e = eig_sorted(A39); chk('l6 s7', close(np.linalg.det(A39), 2, 1e-9) and round(e[1], 2) == 11.83 and round(e[0], 2) == .17); says('l6 s7 explain', S[7]['explain']['text'], '11.83', '0.17')
Z = M([0, 0], [0, -1]); chk('l6 s7 semidefinite counterexample', close(np.linalg.det(Z[:1, :1]), 0) and close(np.linalg.det(Z), 0) and f(Z, [0, 1]) == -1)
# simulation: the five tests agree on random symmetric matrices
rng = np.random.default_rng(6); agree = True
for _ in range(2000):
    R = rng.normal(size=(3, 3)); Sy = (R + R.T) / 2 + rng.uniform(-1, 2) * np.eye(3)
    ev = np.linalg.eigvalsh(Sy).min() > 0; mins = all(np.linalg.det(Sy[:k, :k]) > 0 for k in (1, 2, 3))
    U = Sy.copy(); piv = []
    for i in range(3):
        piv.append(U[i, i])
        if abs(U[i, i]) < 1e-12: break
        for j in range(i + 1, 3): U[j] -= U[j, i] / U[i, i] * U[i]
    agree &= (ev == mins == (len(piv) == 3 and min(piv) > 0))
chk('l6 tests agree (2000 random symmetric)', agree)
Sh = M([4, 6], [6, 9]); chk('l6 s9', np.allclose(Sh @ [3, -2], 0) and np.allclose(eig_sorted(Sh), [0, 13])); correct_opt('l6 s9', S[9], 'trough')
key('l6 q-smallest-a', Q[1], next(a for a in range(1, 20) if 2 * a - 9 > 0)); key('l6 q-pivot', Q[2], 3 - 2 / 4 * 2)
Rd = M([1, 2], [2, 4]); chk('l6 q-dependent', np.allclose(Rd.T @ Rd, [[5, 10], [10, 20]]) and np.allclose(eig_sorted(Rd.T @ Rd), [0, 25]))

l7 = J('l7-covariance-psd'); S = l7['screens']; Q = l7['quiz']
ra = np.array(S[0]['canvas']['params']['series'][0]['values']); rb = np.array(S[0]['canvas']['params']['series'][1]['values'])
cells('l7 s0', S[0], list(ra - rb))
vk = lambda k: np.var(ra - k * rb); ks = np.round(np.arange(0, 2.01, .1), 1); best = ks[np.argmin([vk(k) for k in ks])]
chk('l7 s1 min variance 0.72 at 0.8', close(best, .8) and round(vk(.8), 2) == .72 and round(vk(1), 2) == .8 and round(vk(2), 2) == 3.6); correct_opt('l7 s1', S[1], 'min')
Sg7 = np.cov(np.vstack([ra, rb]), bias=True); cells('l7 s2', S[2], list(Sg7.ravel()))
key('l7 s3', S[3], f(Sg7, [1, -1])); slip('l7 s3', S[3], 'once', 2 + 2 - 1.6); slip('l7 s3', S[3], 'plus', f(Sg7, [1, 1]))
key('l7 s4', S[4], f(Sg7, [r, -r])); slip('l7 s4', S[4], 'root', .8 / math.sqrt(2)); chk('l7 s4 eigen', np.allclose(eig_sorted(Sg7), [.4, 3.6]))
R3 = M([-1, 2, -1], [1, -2, 1]); key('l7 s5 rank', S[5], np.linalg.matrix_rank(R3.T @ R3 / 2)); chk('l7 s5 zero-variance portfolio', np.allclose(R3 @ [2, 1, 0], 0))
Bad = M([1, 1.2], [1.2, 1]); chk('l7 s6', close(f(Bad, [1, -1]), -.4) and np.allclose(eig_sorted(Bad), [-.2, 2.2])); correct_opt('l7 s6', S[6], 'no')
# simulation: rank of a demeaned-sample covariance is at most n - 1, and it is PSD
rng = np.random.default_rng(7); ok = True
for _ in range(200):
    n, m = rng.integers(2, 9), rng.integers(2, 12); R = rng.normal(size=(n, m)); D = R - R.mean(0); C_ = D.T @ D / n
    ok &= np.linalg.matrix_rank(C_) <= min(n - 1, m) and np.linalg.eigvalsh(C_).min() > -1e-10
chk('l7 rank <= n-1 and PSD (200 random samples)', ok)
key('l7 s9', S[9], 250 - 1); key('l7 q-fifty', Q[0], f(M([4, -1], [-1, 1]), [.5, .5])); slip('l7 q-fifty', Q[0], 'once', 1 - .25 + .25); key('l7 q-rank', Q[2], 3 - 1)
chk('l7 q-valid', close(f(M([4, 3], [3, 1]), [1, -2]), -4) and np.allclose(eig_sorted(M([4, 2], [2, 1])), [0, 5]))
key('l7 q-direct', Q[3], np.var([2, -1, 0, 3])); slip('l7 q-direct', Q[3], 'raw', np.mean(np.array([2, -1, 0, 3]) ** 2)); slip('l7 q-direct', Q[3], 'n-minus-1', np.var([2, -1, 0, 3], ddof=1))

l8 = J('l8-ellipses'); S = l8['screens']; Q = l8['quiz']
key('l8 s0', S[0], 1 / math.sqrt(4)); key('l8 s2', S[2], 1 / math.sqrt(3)); key('l8 s4', S[4], math.sqrt(9 / 4)); slip('l8 s4', S[4], 'over4', 9 / 4)
chk('l8 s3', np.allclose(eig_sorted(M([5, 3], [3, 5])), [2, 8])); correct_opt('l8 s3', S[3], 'right'); correct_opt('l8 s5', S[5], 'hyper')
chk('l8 s6 target', np.allclose(wid(S[6])['points'][0]['target'], [1 / math.sqrt(.25), 0])); correct_opt('l8 s8', S[8], 'right')
pts = np.array(S[9]['canvas']['params']['points']); Cs = np.cov(pts.T, bias=True)
chk('l8 s9 the printed Sigma is the cloud\'s (n divisor)', np.allclose(Cs, [[2, 1.6], [1.6, 2]], atol=5e-3) and len(pts) == 40, f'{Cs.round(3).tolist()}')
key('l8 s9', S[9], math.sqrt(3.6 / .4)); key('l8 q-long-half', Q[0], 1 / math.sqrt(4)); key('l8 q-confidence', Q[3], math.sqrt(4))
# simulation: x^T Sigma^-1 x <= c holds a fixed share of bivariate normal outcomes, whatever Sigma (chi-square with 2 df: 1 - exp(-c/2))
rng = np.random.default_rng(8); shares = []
for Sg_ in (M([9, 0], [0, 1]), M([2, 1.6], [1.6, 2]), M([5, 4], [4, 5])):
    x = rng.multivariate_normal([0, 0], Sg_, size=200000); m_ = np.einsum('ij,jk,ik->i', x, np.linalg.inv(Sg_), x); shares.append((m_ <= 1).mean())
chk('l8 s8 probability contour holds a fixed share', all(abs(s_ - (1 - math.exp(-.5))) < .005 for s_ in shares), f'{shares}')

r2 = J('review-2')['items']
chk('r2 other eigenvector', np.allclose(M([6, 2], [2, 3]) @ [1, -2], [2, -4])); e = eig_sorted(M([2, 3], [3, 5])); says('r2 which-pd', r2[1]['explain']['text'], '6.85', '0.15'); chk('r2 which-pd figures', round(e[1], 2) == 6.85 and round(e[0], 2) == .15)
key('r2 covariance', r2[2], np.cov([1, 2, 3], [4, 1, 1], bias=True)[0, 1]); slip('r2 cov', r2[2], 'n-minus-1', np.cov([1, 2, 3], [4, 1, 1])[0, 1]); slip('r2 cov', r2[2], 'raw', np.mean(np.array([1, 2, 3]) * np.array([4, 1, 1])))
key('r2 level three', r2[3], math.sqrt(3 / 3)); slip('r2 level', r2[3], 'short', math.sqrt(3 / 7))
c1, c2 = np.array([3, 4]) / 5, np.array([-4, 3]) / 5; cells('r2 build', r2[4], list((10 * np.outer(c1, c1) + 5 * np.outer(c2, c2)).ravel())); key('r2 critical b', r2[5], math.sqrt(1 * 4))
chk('r2 contour', np.allclose(eig_sorted(M([2, 3], [3, 2])), [-1, 5])); correct_opt('r2 contour', r2[7], 'hyperbola'); correct_opt('r2 zero eigenvalue', r2[6], 'redundant')

h2 = J('homework-2')['items']
tm = lambda t_: M([t_, 2, 0], [2, t_, 2], [0, 2, t_]); key('h2 threshold', h2[2], 2 * math.sqrt(2)); chk('h2 threshold eigen and dets', np.allclose(eig_sorted(tm(5)), [5 - 2 * math.sqrt(2), 5, 5 + 2 * math.sqrt(2)]) and close(np.linalg.det(tm(5)), 125 - 40, 1e-9))
a_, b_ = np.array([2, -1, 2]), np.array([1, 0, -4]); cells('h2 build sigma', h2[3], [np.var(a_), np.var(b_), np.cov(a_, b_, bias=True)[0, 1], np.var(a_ + b_)])
key('h2 confidence axis', h2[4], math.sqrt(4 * 9)); slip('h2 axis', h2[4], 'sigma-not-inverse', math.sqrt(4 / 9))
Sx = M([4, 1], [1, 2]); cv = np.array([3, 2]); hh = np.linalg.solve(Sx, cv); key('h2 best hedge', h2[5], 9 - cv @ hh); slip('h2 hedge', h2[5], 'sign', 9 + cv @ hh); slip('h2 hedge', h2[5], 'value-h', hh[0])
chk('h2 hedge joint covariance is PSD', np.linalg.eigvalsh(np.block([[np.array([[9.]]), cv[None, :]], [cv[:, None], Sx]])).min() > 0)
Sl = M([5, 2], [2, 2]); chk('h2 longform', np.allclose(eig_sorted(Sl), [1, 6]) and close(f(Sl, [1, -2]), 5) and round(math.sqrt(6), 2) == 2.45 and round(math.sqrt(5), 2) == 2.24); says('h2 longform model', h2[6]['model'], '2.45', '2.24')
Q3 = M([2, 2, 1], [-2, 1, 2], [1, -2, 2]) / 3; chk('h2 orthogonal', np.allclose(Q3.T @ Q3, np.eye(3))); key('h2 orthogonal inverse', h2[7], np.linalg.inv(Q3)[0, 1]); key('h2 zero eigenvalues', h2[8], 60 - 39)
cw = wid(h2[9]); ns = {}; exec(cw['solution'], ns); fn = ns['risk_from_returns']
for i, t_ in enumerate(cw['tests']):
    env = dict(ns); exec(t_.get('setup', ''), env); got = eval(t_['call'], env); exp = eval(t_['expect']) if isinstance(t_['expect'], str) else t_['expect']
    chk(f'h2 code test {i + 1} expectation (numpy, divide by n)', np.allclose(np.asarray(got, float), np.asarray(exp, float), atol=1e-6))
# own reference, independent of the solution text
def ref(R, W):
    R = np.array(R, float); W = np.array(W, float); Sg_ = np.cov(R, rowvar=False, bias=True); return Sg_, [w_ @ Sg_ @ w_ for w_ in W.T], np.linalg.eigvalsh(Sg_).min()
env = {}; exec(cw['tests'][4]['setup'], env); Sg5, v5, l5_ = ref(env['R'], env['W'])
chk('h2 code: 0.6608 is below every asset variance', l5_ < np.diag(Sg5).min() and round(l5_, 4) == .6608 and close(v5[1], .6, 1e-9))
env7 = {}; exec(cw['tests'][6]['setup'], env7); R7 = np.array(env7['R'], float); chk('h2 code: third asset is half A plus half B', np.allclose(R7[:, 2], (R7[:, 0] + R7[:, 1]) / 2))
# test 5 against the mistake its feedback line names: do the cross terms with the third asset change any expected variance?
W5 = np.array(env['W'], float); full = np.array(v5); no3 = np.array([(w_ ** 2) @ np.diag(Sg5) + 2 * w_[0] * w_[1] * Sg5[0, 1] for w_ in W5.T])
line5 = h2[9]['feedback']['byKey'].get('test-5', '')
chk('h2 code test-5 line: "cross terms" are visible to test 5', not (np.allclose(full, no3, atol=1e-6) and 'cross terms' in line5),
    'dropping the cross terms with the third asset leaves [5.2, 0.6, 14] unchanged (0.2 - 0.2 cancels), so that mistake first fails test 7; with every cross term dropped it first fails test 2')

p2 = J('problems-2')['items']
Ap = M([41, 7], [7, 89]); key('p2 pond b', part(p2[0], 0), 14 / 2); chk('p2 pond eigen', np.allclose(eig_sorted(Ap), [40, 90]) and np.allclose(Ap @ [7, -1], 40 * np.array([7, -1])))
key('p2 pond half-axis', part(p2[0], 3), math.sqrt(360 / 40)); key('p2 pond area', part(p2[0], 4), math.pi * 3 * 2); slip('p2 pond', part(p2[0], 4), 'no-root', math.pi * 9 * 4); slip('p2 pond', part(p2[0], 4), 'full-axes', math.pi * 6 * 4); slip('p2 pond', part(p2[0], 4), 'one-axis', math.pi * 9)
chk('p2 pond area check', close(360 * math.pi / math.sqrt(np.linalg.det(Ap)), 6 * math.pi, 1e-9))
Kc = lambda c_: M([8, 4, 4], [4, 7, 3], [4, 3, c_])
def pivots(A_):
    U = A_.copy(); n = len(U)
    for i in range(n):
        for j in range(i + 1, n): U[j] -= U[j, i] / U[i, i] * U[i]
    return np.diag(U)
key('p2 gauges pivot 2', part(p2[1], 0), pivots(Kc(5))[1]); key('p2 gauges d', part(p2[1], 1), 5 - pivots(Kc(5))[2]); slip('p2 gauges', part(p2[1], 0), 'multiplier-two', 7 - 4 * 4); slip('p2 gauges', part(p2[1], 1), 'added', 2 - .2)
wv = np.array([-.4, -.2, 1]); chk('p2 gauges null vector', np.allclose(Kc(2.2) @ wv, 0) and wid(part(p2[1], 2))['answer'] == '(-0.4, -0.2, 1)')
key('p2 gauges variance', part(p2[1], 3), wv @ Kc(2.5) @ wv); slip('p2 gauges', part(p2[1], 3), 'sign', np.array([.4, .2, 1]) @ Kc(2.5) @ np.array([.4, .2, 1]))
beta = np.linalg.solve(Kc(2.5)[:2, :2], Kc(2.5)[:2, 2]); key('p2 gauges explained share', part(p2[1], 4), beta @ Kc(2.5)[:2, 2] / 2.5); chk('p2 gauges regression weights', np.allclose(beta, [.4, .2]))
St = M([3, 1, 1], [1, 3, 1], [1, 1, 3]); chk('p2 tank eigen', np.allclose(eig_sorted(St), [2, 2, 5])); wt = np.array([.6, .25, .15])
key('p2 tank average', part(p2[2], 3), f(St, [1 / 3] * 3)); key('p2 tank weights', part(p2[2], 4), f(St, wt)); slip('p2 tank', part(p2[2], 4), 'no-eigenvalue', 5 / 3 + ((wt - 1 / 3) ** 2).sum()); slip('p2 tank', part(p2[2], 4), 'no-cov', 3 * (wt ** 2).sum())
chk('p2 tank |d|^2 = 67/600', close(((wt - 1 / 3) ** 2).sum(), 67 / 600, 1e-12))

# ---------------------------------------------------------------- level 3
l9 = J('l9-rotate-stretch-rotate'); S = l9['screens']; Q = l9['quiz']
A9 = M([2, 0], [3, 2]); U9, s9, Vt9 = np.linalg.svd(A9)
key('l9 s0', S[0], s9[0]); key('l9 s1', S[1], s9[1]); slip('l9 s0', S[0], 'start', np.linalg.norm(A9 @ [1, 0]))
chk('l9 v1, angles', np.allclose(abs(Vt9[0]), [2 / math.sqrt(5), 1 / math.sqrt(5)]) and round(math.degrees(math.atan2(1, 2))) == 27 and round(math.degrees(math.atan2(2, 1))) == 63 and round(math.degrees(math.atan2(2, -1))) == 117)
cells('l9 s4', S[4], list((A9.T @ A9).ravel())); correct_opt('l9 s5', S[5], 'roots')
mats = {m_['id']: np.array(m_['rows'], float) for m_ in S[8]['canvas']['params']['matrices']}
chk('l9 s8 canvas factors multiply back to A', np.allclose(mats["U"] @ mats["S"] @ mats["Vt"], A9, atol=6e-3) and np.allclose(mats['U'].T @ mats['U'], np.eye(2), atol=2e-3))
Bm = M([1, 1, 0], [0, 1, 1]); key('l9 s6', S[6], np.linalg.svd(Bm, compute_uv=False)[0]); chk('l9 s6 eigenvalues', np.allclose(eig_sorted(Bm @ Bm.T), [1, 3]) and np.allclose(eig_sorted(Bm.T @ Bm), [0, 1, 3], atol=1e-9))
ssh = np.linalg.svd(M([1, 1], [0, 1]), compute_uv=False); chk('l9 s7 shear', round(ssh[0], 3) == 1.618 and round(ssh[1], 3) == .618 and round(ssh[0] ** 2, 3) == 2.618); correct_opt('l9 s7', S[7], 'phi')
chk('l9 s10', np.allclose(np.linalg.svd(A, compute_uv=False), [3, 1]) and np.allclose(np.linalg.svd(Tt, compute_uv=False), [3, 1])); correct_opt('l9 s10', S[10], 'same')
Md = M([2, 2], [-1, 1]); key('l9 s11', S[11], np.linalg.svd(Md, compute_uv=False)[0]); slip('l9 s11', S[11], 'both', np.linalg.norm(Md @ [1, 1])); slip('l9 s11', S[11], 'onefactor', math.sqrt(5)); chk('l9 s11 no real eigenvalues', all(abs(z.imag) > 0 for z in np.linalg.eigvals(Md)))
key('l9 q-root', Q[0], math.sqrt(25)); key('l9 q-shear', Q[2], np.linalg.svd(M([1, 2], [0, 1]), compute_uv=False)[0])
# simulation: singular values are the square roots of eig(A^T A), for random rectangular matrices; the image of the unit circle has semi-axes sigma
rng = np.random.default_rng(9); ok = True
for _ in range(300):
    m_, n_ = rng.integers(1, 6), rng.integers(1, 6); R = rng.normal(size=(m_, n_)); sv = np.linalg.svd(R, compute_uv=False); ev = np.sort(np.linalg.eigvalsh(R.T @ R))[::-1][:len(sv)]
    ok &= np.allclose(sv, np.sqrt(np.clip(ev, 0, None)), atol=1e-8)
chk('l9 sigma = sqrt(eig(A^T A)) (300 random)', ok)

l10 = J('l10-biggest-pieces'); S = l10['screens']; Q = l10['quiz']
mm = {m_['id']: np.array(m_['rows'], float) for m_ in S[0]['canvas']['params']['matrices']}; A10 = mm['A']; U, sv, Vt = np.linalg.svd(A10)
chk('l10 pieces are the SVD pieces', np.allclose(sv, [18, 9, .9]) and np.allclose(mm['P1'] + mm['P2'] + mm['P3'], A10) and all(np.allclose(sv[i] * np.outer(U[:, i], Vt[i]), mm[f'P{i + 1}']) for i in range(3)))
key('l10 s1', S[1], next(k for k in (1, 2, 3) if abs(A10 - sum(sv[i] * np.outer(U[:, i], Vt[i]) for i in range(k))).max() <= .5)); chk('l10 s1 largest entry errors', close(abs(mm['P2'] + mm['P3']).max(), 4.2) and close(abs(mm['P3']).max(), .4))
key('l10 s2', S[2], sv[0] ** 2 / (A10 ** 2).sum()); slip('l10 s2', S[2], 'sigma', sv[0] / sv.sum()); key('l10 s3', S[3], ((A10 - mm['P1']) ** 2).sum())
key('l10 s4', S[4], 5 * (500 + 200 + 1)); rc = A10.copy(); rc[1:, 1:] = 0
chk('l10 s5 row-and-column matrix', np.linalg.matrix_rank(rc) == 2 and close(((A10 - rc) ** 2).sum(), 221.05, 1e-9)); says('l10 s5', wid(S[5])['options'][1]['why'], '221.05')
# Eckart-Young by simulation: no random rank-1 matrix beats piece 1; and a local search from piece 1 does not improve
rng = np.random.default_rng(10); best = min((((A10 - np.outer(u_, v_) * (u_ @ A10 @ v_) / ((u_ @ u_) * (v_ @ v_))) ** 2).sum()) for u_, v_ in zip(rng.normal(size=(20000, 3)), rng.normal(size=(20000, 3))))
chk('l10 Eckart-Young: 81.81 is the least rank-1 error', best >= 81.81 - 1e-9, f'{best}')
key('l10 s6', S[6], 1 / 3); correct_opt('l10 s7', S[7], 'five'); C5 = .6 * np.ones((5, 5)) + .4 * np.eye(5); e5 = np.sort(np.linalg.eigvalsh(C5))[::-1]
key('l10 s9', S[9], e5[0] ** 2 / (C5 ** 2).sum()); slip('l10 s9', S[9], 'sigma', e5[0] / e5.sum()); chk('l10 s9 eigen', np.allclose(e5, [3.4, .4, .4, .4, .4]))
key('l10 q-share', Q[0], 25 / 30); key('l10 q-error', Q[1], 4 + 1); C4 = .5 * np.ones((4, 4)) + .5 * np.eye(4); key('l10 q-entry', Q[3], np.linalg.eigvalsh(C4).max() / 4)

l11 = J('l11-principal-components'); S = l11['screens']; Q = l11['quiz']
pts = np.array([(p['x'], p['y']) for p in S[0]['canvas']['state']['points'] if re.fullmatch(r'p\d', p['id'])]); C11 = np.cov(pts.T)
chk('l11 data: mean 0, Sigma = [[5,2],[2,2]] with n - 1', np.allclose(pts.mean(0), 0) and np.allclose(C11, [[5, 2], [2, 2]]))
tg = np.array(wid(S[0])['points'][0]['target']); chk('l11 s0 target is PC1 on the radius-3 handle', np.allclose(tg, 3 * np.array([2, 1]) / math.sqrt(5), atol=2e-3))
cells('l11 s1', S[1], [C11[0, 0], C11[0, 1], C11[1, 1]]); key('l11 s2', S[2], np.linalg.eigvalsh(C11).min()); key('l11 s3', S[3], pts[0] @ [2, 1] / math.sqrt(5)); slip('l11 s3', S[3], 'noroot', pts[0] @ [2, 1])
sx = np.linalg.svd(pts, compute_uv=False); rows = dict(tuple(r_) for r_ in S[4]['canvas']['params']['rows'])
chk('l11 s4 printed singular values', close(float(rows['singular value 1']), sx[0], 5e-4) and close(float(rows['singular value 2']), sx[1], 5e-4) and np.allclose(sx ** 2 / 9, [6, 1])); correct_opt('l11 s4', S[4], 'right')
raw = np.array([(p['x'], p['y']) for p in S[5]['canvas']['state']['points'] if re.fullmatch(r'p\d', p['id'])]); Craw = raw.T @ raw / 9; mu = raw.mean(0)
w_, V = np.linalg.eigh(Craw); pc = V[:, -1]; angle = math.degrees(math.atan(pc[1] / pc[0]))
chk('l11 s5 raw PCA: mean (2,-2), identity, -29 degrees', np.allclose(mu, [2, -2]) and np.allclose(Craw, np.cov(raw.T) + 10 / 9 * np.outer(mu, mu)) and round(angle) == -29 and np.allclose(raw - mu, pts)); says('l11 s5 explain', S[5]['explain']['text'], '-29°', '+27°', '-45°')
p6 = np.array([(p['x'], p['y']) for p in S[6]['canvas']['state']['points'] if re.fullmatch(r'p\d', p['id'])]); chk('l11 s6 dots have Sigma = 2I', np.allclose(np.cov(p6.T), 2 * np.eye(2)) and np.allclose(p6.mean(0), 0))
key('l11 s7', S[7], 9 / 10); slip('l11 s7', S[7], 'sq', 81 / 82)
tb = np.array([[float(x) for x in r_[1:]] for r_ in S[9]['canvas']['params']['rows']]); Cb = np.cov(tb.T)
chk('l11 s9 table gives means 0.3, 0.2 and Sigma 2, 1.8, 2', np.allclose(tb.mean(0), [.3, .2]) and np.allclose(Cb, [[2, 1.8], [1.8, 2]]))
key('l11 s9', S[9], np.linalg.eigvalsh(Cb).max() / np.trace(Cb)); chk('l11 s9 spread variance a fifth of Var(A)', close(np.var(tb[:, 0] - tb[:, 1], ddof=1), .4, 1e-9) and close(.4 / 2, 1 / 5))
key('l11 q-score', Q[2], 7 / math.sqrt(5)); key('l11 q-svd', Q[3], 100 / 116); slip('l11 q-svd', Q[3], 'nosq', 10 / 14)
z1 = pts @ np.array([2, 1]) / math.sqrt(5); chk('l11 q-loading 0.775', round(np.corrcoef(pts[:, 1], z1)[0, 1], 3) == .775 and round(2 / math.sqrt(10), 3) == .632); correct_opt('l11 q-loading', Q[1], 'right')

l12 = J('l12-yield-curve'); S = l12['screens']; Q = l12['quiz']
ns = {}; exec(wid(S[1])['solution'], ns); X12 = ns['X']
days = sum(1 for row in X12 if (row > 0).all() or (row < 0).all()); key('l12 s0 same-direction days', S[0], days)
vals12 = np.sort(np.linalg.eigvalsh(np.cov(X12, rowvar=False)))[::-1]; chk('l12 eigenvalues', np.allclose(np.round(vals12, 4), eval(wid(S[1])['tests'][0]['expect'])))
for si in (1, 2, 4):
    cw = wid(S[si]); env0 = {}; exec(cw['solution'], env0)
    for i, t_ in enumerate(cw['tests']):
        env = dict(env0); exec(t_.get('setup', ''), env); got = eval(t_['call'], env); exp = eval(t_['expect']) if isinstance(t_['expect'], str) else t_['expect']
        chk(f'l12 s{si} code test {i + 1}', np.allclose(np.asarray(got, float), np.asarray(exp, float), atol=5e-5))
chk('l12 shares', np.allclose(np.round(vals12 / vals12.sum(), 4), [.8069, .1602, .0303, .0021, .0005])); key('l12 s7', S[7], vals12[:2].sum() / vals12.sum())
tab = S[8]['canvas']['params']['rows']; sens = np.array([float(r_[1]) for r_ in tab]); ld1 = np.array([float(r_[2]) for r_ in tab]); ld2 = np.array([float(r_[3]) for r_ in tab])
key('l12 s8', S[8], sens @ ld1); chk('l12 s8 PC2 exposure +63', close(sens @ ld2, 63, 1e-9))
env0 = {}; exec(wid(S[4])['solution'], env0); L = env0['loadings'](X12, 5); chk('l12 s8 table loadings are the computed ones at 2 dp', np.allclose(np.round(L[:, 0], 2), ld1) and np.allclose(np.round(L[:, 1], 2), ld2) and round(L[0, 2], 2) == .73)
C12 = np.cov(X12, rowvar=False); ab = np.linalg.solve(np.array([[L[0, 0], L[4, 0]], [L[0, 1], L[4, 1]]]), -np.array([sens @ L[:, 0], sens @ L[:, 1]])); hs = sens.copy(); hs[0] += ab[0]; hs[4] += ab[1]
share = hs @ C12 @ hs / (sens @ C12 @ sens)
chk('l12 s8 hedged book keeps about 11% of P&L variance; PCs 3 to 5 hold 3.3%', round(share * 100) == 11 and round(vals12[2:].sum() / vals12.sum() * 100, 1) == 3.3, f'{share}')
# empirical code-behaviour claims
chk('l12 eigh ascending', np.all(np.diff(np.linalg.eigh(C12)[0]) >= 0))
rng = np.random.default_rng(12); cplx = 0
for _ in range(400):
    n, m = rng.integers(3, 8), rng.integers(8, 40); R = rng.normal(size=(n, m)); D = R - R.mean(0); cplx += np.iscomplexobj(np.linalg.eig(D.T @ D / n)[0])
chk('l12 np.linalg.eig may return a complex array on a covariance matrix (400 rank-deficient samples)', cplx > 0, f'{cplx}')
key('l12 q-share', Q[2], 48 / 50)

r3 = J('review-3')['items']
key('r3 no-eigen', r3[0], np.linalg.svd(M([0, 2], [-1, 0]), compute_uv=False)[0]); key('r3 share', r3[2], 36 / 49); key('r3 error', r3[3], 4); key('r3 pc share', r3[4], 4 / 6); key('r3 svd share', r3[8], 144 / 160)
key('r3 tall', r3[9], np.linalg.svd(M([1, 1], [1, -1], [1, 1]), compute_uv=False)[1])

h3 = J('homework-3')['items']
key('h3 indefinite', h3[0], np.linalg.svd(Tt, compute_uv=False)[1]); At = M([2, 1], [1, 2], [1, -1]); G_ = At.T @ At; cells('h3 table', h3[1], [G_[0, 0], G_[0, 1], G_[1, 1]] + list(np.linalg.svd(At, compute_uv=False)))
key('h3 factor', h3[4], np.linalg.eigvalsh(C4).max() ** 2 / (C4 ** 2).sum()); key('h3 spread', h3[5], f(M([4, 2], [2, 4]), [1, -1]))
for rho in (.3, .5, .7): chk(f'h3 spread quieter iff rho > 0.5 (rho={rho})', (2 * (1 - rho) < 1) == (rho > .5))
cw = wid(h3[7]); env0 = {}; exec(cw['solution'], env0)
for i, t_ in enumerate(cw['tests']):
    env = dict(env0); exec(t_.get('setup', ''), env); got = eval(t_['call'], env); exp = eval(t_['expect']) if isinstance(t_['expect'], str) else t_['expect']
    chk(f'h3 code test {i + 1}', np.allclose(np.asarray(got, float), np.asarray(exp, float), atol=5e-5))
model = h3[8]['model']; e1, e2 = sens @ ld1, sens @ ld2; var2 = 36.08 * e1 ** 2 + 7.16 * e2 ** 2; a2, b2 = np.linalg.solve(M([.42, .49], [-.45, .68]), [-e1, -e2])
chk('h3 longform figures', close(e1, -399, 1e-9) and close(e2, 63, 1e-9) and round(var2) == 5772390 and round(math.sqrt(var2)) == 2403 and round(math.sqrt(36.08) * 399) == 2397 and round(a2) == 597 and round(b2, 1) == 302.5 and round((36.08 + 7.16) / 44.71 * 100, 1) == 96.7)
says('h3 longform model', model, '5{,}772{,}390', '2,403', '2,397', '597', '302.5', '96.7')
hs2 = sens.copy(); hs2[0] += 597; hs2[4] += 302.5; sd = math.sqrt(hs2 @ C12 @ hs2); chk('h3 longform: hedged sd near 790, about 11%', abs(sd - 790) < 10 and round(hs2 @ C12 @ hs2 / (sens @ C12 @ sens) * 100) == 11, f'{sd}')
# five separate hedges leave no residual: hedging each maturity sets every exposure to zero, so nothing is hedged "five times"
five = sens - sens
chk('h3 longform (d): five single-yield hedges do not over-hedge', not (close(five @ C12 @ five, 0) and 'hedge the same level move five times' in model),
    'hedging each of the five sensitivities leaves variance 0, with no move hedged twice; the gain from two components is fewer instruments, not accuracy')

p3 = J('problems-3')['items']
Ab_ = M([4, 4], [3, 3], [2, -2]); U, s_, Vt = np.linalg.svd(Ab_, full_matrices=False); A1 = s_[0] * np.outer(U[:, 0], Vt[0])
key('p3 branch offdiag', part(p3[0], 0), (Ab_.T @ Ab_)[0, 1]); slip('p3 branch', part(p3[0], 0), 'aat', (Ab_ @ Ab_.T)[0, 1]); chk('p3 branch eigen', np.allclose(s_ ** 2, [50, 8]) and np.allclose(abs(U[:, 0]), [.8, .6, 0]) and np.allclose(A1[:, 0], [4, 3, 0]))
key('p3 branch share', part(p3[0], 4), (A1 ** 2).sum() / (Ab_ ** 2).sum()); slip('p3 branch', part(p3[0], 4), 'unsquared', s_[0] / s_.sum())
cr = np.array([[191, 88], [151, 118], [145, 85], [139, 52], [99, 82]], float); Cc = np.cov(cr.T)
key('p3 crab cov', part(p3[1], 0), Cc[0, 1]); slip('p3 crab', part(p3[1], 0), 'raw', (cr[:, 0] * cr[:, 1]).sum() / 4); chk('p3 crab Sigma, eigen', np.allclose(Cc, [[1076, 168], [168, 549]]) and np.allclose(eig_sorted(Cc), [500, 1125]) and np.allclose(Cc @ [.96, .28], 1125 * np.array([.96, .28])))
z = (cr - cr.mean(0)) @ [.96, .28]; key('p3 crab score', part(p3[1], 3), z[0]); key('p3 crab sds', part(p3[1], 4), z[0] / np.std(z, ddof=1)); slip('p3 crab', part(p3[1], 3), 'raw', cr[0] @ [.96, .28]); slip('p3 crab', part(p3[1], 4), 'total', 45 / math.sqrt(1625))
ss = np.array([30, 15, 6, 3.]); lam = ss ** 2 / 30
key('p3 sites total', part(p3[2], 0), lam.sum()); key('p3 sites share', part(p3[2], 1), lam[:2].sum() / lam.sum()); key('p3 sites keep', part(p3[2], 2), next(k for k in range(1, 5) if lam[:k].sum() / lam.sum() >= .99)); key('p3 sites error', part(p3[2], 3), ss[3] ** 2)
slip('p3 sites', part(p3[2], 1), 'unsquared', 45 / 54); slip('p3 sites', part(p3[2], 1), 'carried', 37.5 / 1170)

print(f'{N[0]} checks, {len(FAILS)} failing')
sys.exit(1 if FAILS else 0)
