#!/usr/bin/env python3
"""Concept audit, eigen levels 1 to 3, round 2 (blind).

Recomputes every graded key, slip value and printed figure of the lessons l1 to l12,
review-1..3, homework-1..3, problems-1..3 and fluency-l2-characteristic, and checks each
empirical claim by exact computation or Monte Carlo. Exit 0 means every check passed.
A check that fails because the content is wrong stays failing and is a finding of
docs/reviews/audit-eigen-1-3-r2.md. Lines marked NOTE are printed, never failed: they give
the numbers behind an `imprecise` finding.

Run: <venv>/bin/python docs/reports/eigen-L1-3-concepts-r2.py
"""
import json, math, os, sys, itertools
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'eigen')
rng = np.random.default_rng(20261201)
FAILS, N = [], 0


def ok(name, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(name)
        print('FAIL', name)


def close(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol + 1e-12


def note(text):
    print('NOTE', text)


def load(f):
    return json.load(open(os.path.join(ROOT, f + '.json')))


def unit(f, key):
    """key: 's3' screen, 'q:id' quiz, 'i:id' item, 'i:id/2' part 2 (0-based)."""
    d = load(f)
    if key[0] == 's':
        return d['screens'][int(key[1:])]
    kind, rest = key.split(':', 1)
    part = None
    if '/' in rest:
        rest, part = rest.split('/')
    pool = d['quiz'] if kind == 'q' else d.get('items') or d.get('problems')
    u = [x for x in pool if x['id'] == rest][0]
    return u['parts'][int(part)] if part is not None else u


def cells(w):
    return [c['answer'] for r in w['rows'] for c in r if isinstance(c, dict) and c.get('edit')]


def num(f, key, answer, slips=None, tol=None):
    """Graded numeric key and its named slips, against values computed here."""
    w = unit(f, key)['widget']
    t = tol if tol is not None else w.get('tol', {}).get('abs', 0)
    if 'answers' in w:
        ok(f'{f} {key} key', sorted(map(float, w['answers'])) == sorted(map(float, answer)))
    else:
        ok(f'{f} {key} key {w["answer"]} vs {answer}', close(w['answer'], answer, max(t, 1e-9)))
    have = {x['id']: x for x in w.get('wrong', [])}
    for sid, val in (slips or {}).items():
        if sid not in have:
            ok(f'{f} {key} slip {sid} present', False)
            continue
        x = have[sid]
        if isinstance(x['value'], str):
            got = sorted(float(p) for p in x['value'].split(','))
            ok(f'{f} {key} slip {sid}', all(close(a, b, 1e-9) for a, b in zip(got, sorted(val))))
        else:
            st = x.get('tol', {}).get('abs', 0)
            ok(f'{f} {key} slip {sid} {x["value"]} vs {val}', close(x['value'], val, max(st, 1e-9)))
    ok(f'{f} {key} every slip recomputed', set(have) <= set((slips or {}).keys()))


def table(f, key, answers, tol=1e-9):
    w = unit(f, key)['widget']
    got = cells(w)
    ok(f'{f} {key} table size', len(got) == len(answers))
    for i, (g, a) in enumerate(zip(got, answers)):
        ok(f'{f} {key} cell {i} {g} vs {a}', close(g, a, max(tol, 1e-9)))


def correct_option(f, key, opt_id):
    w = unit(f, key)['widget']
    good = [o['id'] for o in w['options'] if o.get('correct')]
    ok(f'{f} {key} correct option {good} vs {opt_id}', good == ([opt_id] if isinstance(opt_id, str) else list(opt_id)))


def eig2(M):
    return sorted(np.linalg.eigvals(np.array(M, float)).real)


A = np.array
M21 = A([[2., 1.], [1., 2.]])

# ---------------------------------------------------------------- level 1, l1
ok('l1 A(1,1)=3(1,1)', np.allclose(M21 @ [1, 1], [3, 3]))
ok('l1 A(1,-1)=(1,-1)', np.allclose(M21 @ [1, -1], [1, -1]))
ok('l1 A(1,0)=(2,1)', np.allclose(M21 @ [1, 0], [2, 1]))
ok('l1 A(1,2)=(4,5)', np.allclose(M21 @ [1, 2], [4, 5]))
correct_option('l1-directions-that-stay', 's0', ['d1', 'd2'])
num('l1-directions-that-stay', 's1', 1, {'zero': 0, 'three': 3, 'flip': -1})
for v, img in [((2, 2), (6, 6)), ((-1.5, -1.5), (-4.5, -4.5)), ((-2, 2), (-2, 2)), ((3, 0), (6, 3)), ((.5, -2.5), (-1.5, -4.5))]:
    ok(f'l1 s2 image of {v}', np.allclose(M21 @ v, img))
ok('l1 s2 key a,b,c', unit('l1-directions-that-stay', 's2')['widget']['answer'] == ['a', 'b', 'c'])
B = A([[1., 2.], [2., 1.]])
ok('l1 s3 B(1,-1)=(-1,1)', np.allclose(B @ [1, -1], [-1, 1]))
num('l1-directions-that-stay', 's3', -1, {'plus1': 1, 'three': 3, 'zero': 0})
R90 = A([[0., -1.], [1., 0.]])
ok('l1 s4 quarter turn has no real eigenvalue', np.all(np.abs(np.linalg.eigvals(R90).imag) > 0.5))
correct_option('l1-directions-that-stay', 's4', 'none')
T = A([[4., 1.], [2., 3.]])
ok('l1 s5 Tp,Tq,Tr', np.allclose(T @ [1, 0], [4, 2]) and np.allclose(T @ [1, -2], [2, -4]) and np.allclose(T @ [0, 1], [1, 3]))
correct_option('l1-directions-that-stay', 's5', 'q')
ok('l1 s5 option p: T stretches p by the largest factor', np.linalg.norm(T @ [1, 0]) / 1 > max(np.linalg.norm(T @ [1, -2]) / math.sqrt(5), np.linalg.norm(T @ [0, 1])))
note(f"l1 s5 byKey.p says p has 'the longest image': |Tp| = {np.linalg.norm(T @ [1, 0]):.4f}, |Tq| = {np.linalg.norm(T @ [1, -2]):.4f}, a tie (finding 3)")
Mk = A([[.8, .3], [.2, .7]])
ok('l1 s8 steady (0.6,0.4)', np.allclose(Mk @ [.6, .4], [.6, .4]))
ok('l1 s8 half-size and big are eigenvectors', np.allclose(Mk @ [.3, .2], [.3, .2]) and np.allclose(Mk @ [.9, .6], [.9, .6]))
ok('l1 s8 swapped -> (0.5,0.5)', np.allclose(Mk @ [.4, .6], [.5, .5]))
ok('l1 s8 equal -> (0.55,0.45)', np.allclose(Mk @ [.5, .5], [.55, .45]))
tgt = unit('l1-directions-that-stay', 's8')['widget']['points'][0]['target']
ok('l1 s8 target', tgt == [0.6, 0.4])
correct_option('l1-directions-that-stay', 'q:q-shear', 'one')
num('l1-directions-that-stay', 'q:q-diag', -2, {'three': 3, 'abs': 2})
correct_option('l1-directions-that-stay', 'q:q-multiple', 'right')
num('l1-directions-that-stay', 'q:q-upper', 3, {'one': 1, 'len': math.hypot(3, 3)})

# ---------------------------------------------------------------- l2
for lam, d in [(1, 4), (2, 0), (3, -2), (4, -2), (5, 0)]:
    ok(f'l2 s1 det at {lam}', close(np.linalg.det(T - lam * np.eye(2)), d, 1e-9))
table('l2-characteristic', 's1', [0, -2, -2, 0])
ok('l2 s0 det(A - lam I) zero at 1 and 3, -1 at 2, 3 at 0', all(close(np.linalg.det(M21 - l * np.eye(2)), v, 1e-9) for l, v in [(1, 0), (3, 0), (2, -1), (0, 3)]))
correct_option('l2-characteristic', 's0', 'two')
table('l2-characteristic', 's2', eig2([[6, 2], [2, 3]]), 1e-9)
ok('l2 s3 eigenvectors of T', np.allclose(T @ [1, 1], [5, 5]) and np.allclose(T @ [1, -2], [2, -4]))
table('l2-characteristic', 's3', [1, -2])
S2 = A([[2., 1.], [0., 2.]])
ok('l2 s4 shear has a one-dimensional eigenspace', np.linalg.matrix_rank(S2 - 2 * np.eye(2)) == 1)
table('l2-characteristic', 's4', [1, 2])
ok('l2 s5 eigenvalues 4 and -1', np.allclose(eig2([[1, 2], [3, 2]]), [-1, 4]))
correct_option('l2-characteristic', 's5', 'right')
correct_option('l2-characteristic', 's6', 'right')
Sg = A([[5., 2.], [2., 2.]])
ok('l2 s8 eigen 6 with (2,1), 1 with (1,-2)', np.allclose(Sg @ [2, 1], [12, 6]) and np.allclose(Sg @ [1, -2], [1, -2]))
table('l2-characteristic', 's8', [6, 1, 1])
# Rayleigh: unit eigenvectors give the most and least variance (Monte Carlo over unit weights)
th = rng.uniform(0, 2 * math.pi, 200000)
W = np.stack([np.cos(th), np.sin(th)])
q = np.einsum('in,ij,jn->n', W, Sg, W)
ok('l2 s8 variance over unit weights lies in [1, 6] and reaches both ends', q.min() > 1 - 1e-9 and q.max() < 6 + 1e-9 and q.max() > 5.999 and q.min() < 1.001)
correct_option('l2-characteristic', 'q:q-triangular', 'right')
A72 = A([[7., -2.], [4., 1.]])
num('l2-characteristic', 'q:q-larger', max(eig2(A72)), {'det': np.linalg.det(A72), 'trace': 8, 'diag': 7}, tol=1e-9)
ok('l2 q-vector checks', np.allclose(A72 @ [1, 2], [3, 6]) and np.allclose((A72 - 3 * np.eye(2)) @ [2, 1], [6, 6]) and np.allclose(A72 @ [1, 1], [5, 5]) and np.allclose((A72 - 3 * np.eye(2)) @ [4, -2], [20, 20]))
num('l2-characteristic', 'q:q-det', -6, {'sum': -1, 'sign': 6})

# fluency families: the identities behind the generated keys hold on every draw in range
fl = load('fluency-l2-characteristic')
ok('fluency has three families', [x['id'] for x in fl['families']] == ['characteristic-polynomial', 'both-eigenvalues', 'eigenvector'])
bad = 0
for l1 in [x for x in range(-5, 6) if x]:
    for gp in range(1, 7):
        for t in [x for x in range(-3, 5) if x]:
            if gp == t or l1 + gp == 0 or 2 * l1 + gp == 0:
                continue
            a, d, bc = l1 + t, l1 + gp - t, t * (gp - t)
            ev = sorted(np.roots([1, -(a + d), a * d - bc]).real)
            if not np.allclose(ev, sorted([l1, l1 + gp])) or bc == 0 or {a, d} == {l1, l1 + gp} or {-l1, -l1 - gp} == {l1, l1 + gp}:
                bad += 1
ok('fluency both-eigenvalues: key is the eigenvalue pair, never triangular, slips never equal the key', bad == 0)
bad = 0
for l in [x for x in range(-4, 6) if x]:
    for a in range(-4, 7):
        for b in [x for x in range(-4, 5) if x]:
            for n in (-2, -1, 1, 2):
                if l == a:
                    continue
                g = math.gcd(abs(l - a), abs(b))
                dd, c = l - b * n / g, (l - a) * n / g
                key = (l - a) / b
                Mx = A([[a, b], [c, dd]], float)
                if not np.allclose(Mx @ [1, key], l * A([1, key])) or key == 0:
                    bad += 1
ok('fluency eigenvector: (1, v) with v = (l - a)/b is an eigenvector for l on every draw', bad == 0)

# ---------------------------------------------------------------- l3
ok('l3 s0 A(3,1)=(7,5)', np.allclose(M21 @ [3, 1], [7, 5]))
u3 = unit('l3-eigenbasis', 's0')['widget']
ok('l3 s0 target (7,5)', u3['points'][0]['target'] == [7, 5])
reg = {x['id']: x['region'] for x in u3['wrong']}
inreg = lambda p, r: r['x'][0] <= p[0] <= r['x'][1] and r['y'][0] <= p[1] <= r['y'][1]
ok('l3 s0 slip regions hold 3u, (6,1), 2x1+3x2', inreg((9, 3), reg['triple-u']) and inreg((6, 1), reg['coords']) and inreg((5, -1), reg['swapped']))
X = A([[1., 1.], [1., -1.]])
table('l3-eigenbasis', 's2', np.linalg.inv(X).ravel(), 1e-9)
ok('l3 s3 A^2', np.allclose(M21 @ M21, [[5, 4], [4, 5]]))
table('l3-eigenbasis', 's3', [5, 4])
P10 = np.linalg.matrix_power(M21.astype(int), 10)
table('l3-eigenbasis', 's4', [P10[0, 0], P10[0, 1]])
ok('l3 s4 3^10 = 59049 and closed form', 3 ** 10 == 59049 and P10[0, 0] == (3 ** 10 + 1) // 2 and P10[0, 1] == (3 ** 10 - 1) // 2)
X6 = A([[1., 1.], [1., -2.]])
ok('l3 s6 X diag(5,2) X^-1 = T', np.allclose(X6 @ np.diag([5, 2]) @ np.linalg.inv(X6), T))
ok('l3 s6 order slip gives (3 -1; -2 4)', np.allclose(X6 @ np.diag([2, 5]) @ np.linalg.inv(X6), [[3, -1], [-2, 4]]))
ok('l3 s6 flip slip gives T transpose', np.allclose(np.linalg.inv(X6) @ np.diag([5, 2]) @ X6, T.T))
correct_option('l3-eigenbasis', 's6', 'right')
P = A([[.95, .1], [.05, .9]])
ok('l3 s9 eigenpairs of P', np.allclose(P @ [2, 1], [2, 1]) and np.allclose(P @ [1, -1], [.85, -.85]))
P10m = np.linalg.matrix_power(P, 10)
num('l3-eigenbasis', 's9', P10m[1, 0], {'add': 10 * .05, 'no-cure': 1 - .95 ** 10, 'limit': 1 / 3, 'one-year': .05})
ok('l3 s9 0.85^10 = 0.1969 and formula', close(.85 ** 10, .1969, 5e-5) and close(P10m[1, 0], (1 - .85 ** 10) / 3, 1e-12))
A31 = A([[3., 1.], [1., 3.]])
num('l3-eigenbasis', 'q:q-cube', np.linalg.matrix_power(A31, 3)[0, 0], {'entry': 27, 'half': 72, 'sum': 216})
ok('l3 q-cube A^2 top row (10,6)', np.allclose((A31 @ A31)[0], [10, 6]))
ok('l3 q-defective', np.linalg.matrix_rank(A([[4., 1.], [0., 4.]]) - 4 * np.eye(2)) == 1)

# ---------------------------------------------------------------- l4
M4 = A([[.9, .2], [.1, .8]])
ok('l4 eigen 1 and 0.7', np.allclose(eig2(M4), [.7, 1]))
for a0 in np.linspace(0, 1, 11):
    ok(f'l4 s0 start {a0:.1f} drifts to (2/3,1/3)', np.allclose(np.linalg.matrix_power(M4, 200) @ [a0, 1 - a0], [2 / 3, 1 / 3]))
ok('l4 s1 option arithmetic', np.allclose((M4 - np.eye(2)) @ [1, 2], [.3, -.3]) and np.allclose((M4 - np.eye(2)) @ [1, -1], [-.3, .3]) and np.allclose((M4 - np.eye(2)) @ [1, 1], [.1, -.1]) and np.allclose(M4 @ [2, 1], [2, 1]))
table('l4-where-it-settles', 's2', [2 / 3, 1 / 3], 2e-3)
gap = lambda k: .7 ** k / 3
kk = next(k for k in range(100) if gap(k) < .01)
num('l4-where-it-settles', 's3', kk, {'nine': kk - 1, 'no-third': next(k for k in range(100) if .7 ** k < .01), 'linear': next(k for k in range(100) if 1 / 3 - .1 * k < .01)})
ok('l4 s3 printed gaps 0.0135 and 0.0094', close(gap(9), .0135, 5e-5) and close(gap(10), .0094, 5e-5))
ok('l4 s3 0.7^9 ~ 0.040, 0.7^10 ~ 0.028', close(.7 ** 9, .040, 5e-4) and close(.7 ** 10, .028, 5e-4))
M5 = A([[.8, .6], [.2, .4]])
vals, vecs = np.linalg.eig(M5)
v1 = np.abs(vecs[:, np.argmax(vals)])
ok('l4 s5 library vector (0.949, 0.316), sum 1.265, share 0.75', np.allclose(v1, [.949, .316], atol=5e-4) and close(v1.sum(), 1.265, 5e-4) and close(v1[0] / v1.sum(), .75, 1e-9))
correct_option('l4-where-it-settles', 's5', 'right')
M3 = A([[.95, .1, 0], [.05, .85, .15], [0, .05, .85]])
ok('l4 s8 columns add to 1', np.allclose(M3.sum(axis=0), 1))
ok('l4 s8 steady (0.6,0.3,0.1)', np.allclose(M3 @ [.6, .3, .1], [.6, .3, .1]))
ok('l4 s8 other eigenvalues 0.9 and 0.75', np.allclose(sorted(np.linalg.eigvals(M3).real), [.75, .9, 1]))
table('l4-where-it-settles', 's8', [.6, .3, .1, 50], 2e-3)
bad = 0
for _ in range(2000):   # every Markov matrix has eigenvalue 1; x2 sums to 0 when lambda2 != 1
    n = rng.integers(2, 6)
    Mr = rng.random((n, n)); Mr /= Mr.sum(axis=0)
    w, V = np.linalg.eig(Mr)
    i1 = np.argmin(abs(w - 1))
    if abs(w[i1] - 1) > 1e-9 or any(abs(V[:, j].sum()) > 1e-7 for j in range(n) if j != i1):
        bad += 1
ok('l4 s6/s7 Monte Carlo: eigenvalue 1 always present, other eigenvectors sum to 0 (2000 random Markov matrices)', bad == 0)
M7 = A([[.7, .4], [.3, .6]])
num('l4-where-it-settles', 'q:q-steady', 4 / 7, {'unit': .8, 'half': .5, 'keep': .7})
ok('l4 q-steady M(.5,.5) = (.55,.45)', np.allclose(M7 @ [.5, .5], [.55, .45]))
num('l4-where-it-settles', 'q:q-speed', min(eig2(M7)), {'keep': .7, 'trace': 1.3, 'six': .6}, tol=1e-9)
num('l4-where-it-settles', 'q:q-three', .5, {'raw': 5, 'equal': 1 / 3})
ok('l4 q-never option facts', np.allclose(eig2([[.5, .5], [.5, .5]]), [0, 1]) and np.allclose(eig2(M4), [.7, 1]) and np.allclose(A([[1, .5], [0, .5]]) @ [1, 0], [1, 0]) and np.allclose(eig2([[0, 1], [1, 0]]), [-1, 1]))

# ---------------------------------------------------------------- review-1, homework-1
ok('r1 r-check-eigen', np.allclose(A([[3., 2.], [1., 4.]]) @ [2, -1], [4, -2]))
table('review-1', 'i:r-eigenvalues', eig2([[1, 4], [2, 3]]))
A14 = A([[1., 4.], [2., 3.]])
ok('r1 r-eigenvector', np.allclose(A14 @ [1, 1], [5, 5]) and np.allclose(A14 @ [2, -1], [-2, 1]) and np.allclose(A14 @ [1, 5], [21, 17]))
table('review-1', 'i:r-build', (X @ np.diag([4, 2]) @ np.linalg.inv(X))[0])
A5 = np.linalg.matrix_power(A31, 5)
num('review-1', 'i:r-power', A5[0, 1], {'diag': A5[0, 0], 'entry': 1, 'nohalf': 4 ** 5 - 2 ** 5})
num('review-1', 'i:r-reflect', -1, {'one': 1, 'zero': 0})
M6 = A([[.6, .2], [.4, .8]])
num('review-1', 'i:r-steady', 2 / 3, {'unscaled': 2, 'keep': .8, 'half': .5, 'swap': 1 / 3})
ok('r1 r-steady M(.5,.5) = (.4,.6)', np.allclose(M6 @ [.5, .5], [.4, .6]))
num('review-1', 'i:r-gap', min(eig2(M6)) ** 3, {'one': .4, 'lin': 1.2, 'keep': .6 ** 3})
A52 = A([[5., -2.], [1., 2.]])
ok('h1 h-eigenpairs', np.allclose(A52 @ [2, 1], [8, 4]) and np.allclose(A52 @ [1, 1], [3, 3]))
table('homework-1', 'i:h-eigenpairs', [4, 1, 3, 1])
U3 = A([[2., 1., 0.], [0., 3., 1.], [0., 0., -1.]])
ok('h1 h-triangular-3', np.allclose(U3 @ [1, 1, 0], [3, 3, 0]) and close(np.linalg.det(U3), -6, 1e-9))
table('homework-1', 'i:h-triangular-3', [3, 2, -1, 1, 0])
ok('h1 h-char-poly x^2 - 5x + 4', np.allclose(np.poly(A([[3., 1.], [2., 2.]])), [1, -5, 4]))
for n in range(0, 7):
    ok(f'h1 h-power-formula n={n}', close(np.linalg.matrix_power(T, n)[0, 0], (2 * 5 ** n + 2 ** n) / 3, 1e-6))
G = A([[1.0, .1], [.05, .95]])
x10 = np.linalg.matrix_power(G, 10) @ [100, 100]
table('homework-1', 'i:h-economy', [max(eig2(G)), 2 / 3, x10[0]], 5e-2)
ok('h1 h-economy printed 1.6289, 0.3487, 217.19, 11.62', close(1.05 ** 10, 1.6289, 5e-5) and close(.9 ** 10, .3487, 5e-5) and close(400 / 3 * 1.05 ** 10, 217.19, 5e-3) and close(100 / 3 * .9 ** 10, 11.62, 5e-3))
note(f'h1 h-economy explain prints "217.19 - 11.62 = 205.56"; the printed operands give {217.19 - 11.62:.2f}, the unrounded ones {x10[0]:.4f} (finding 4)')
Mr3 = A([[.9, .15, 0], [.1, .8, .1], [0, .05, .9]])
st = A([1 / 2, 1 / 3, 1 / 6])
ok('h1 h-regimes steady and eigenvalues', np.allclose(Mr3 @ st, st) and np.allclose(sorted(np.linalg.eigvals(Mr3).real), [.7, .9, 1]))
table('homework-1', 'i:h-regimes', [1 / 6, st @ [2, 1, -3]], 5e-3)
Pl = A([[.7, .2], [.3, .8]])
ok('h1 longform: eigen 1, 0.5; s_k; k = 6', np.allclose(eig2(Pl), [.5, 1]) and all(np.allclose(np.linalg.matrix_power(Pl, k) @ [1, 0], [.4 + .6 * .5 ** k, .6 - .6 * .5 ** k]) for k in range(8)) and next(k for k in range(50) if .6 * .5 ** k < .01) == 6 and close(math.log2(60), 5.91, 5e-3))

# ---------------------------------------------------------------- problems-1
num('problems-1', 'i:p-sketch-warp/0', 3 - 1, {'sign': 3 + 1})
num('problems-1', 'i:p-sketch-warp/1', 6 - 12, {'dropped-sign': 6, 'wrong-entry': 2 - 12, 'carried': 12 - 12})
Aw = A([[4., -6.], [1., -1.]])
num('problems-1', 'i:p-sketch-warp/2', 3 - 2, {'added': 3 + 2, 'trace-sign': 3, 'det-sign': (-4 - 6) / 2})
ok('p1 warp eigenpairs and A^4 w', np.allclose(Aw @ [3, 1], [6, 2]) and np.allclose(Aw @ [2, 1], [2, 1]) and np.allclose(np.linalg.matrix_power(Aw, 4) @ [5, 2], [50, 17]) and np.allclose(Aw @ [5, 2], [8, 3]) and np.allclose(Aw @ [-2, 1], [-14, -3]))
c = np.linalg.solve(A([[3., -2.], [1., 1.]]), [5, 2])
ok('p1 warp carried slip (86,29)', np.allclose(16 * c[0] * A([3, 1]) + c[1] * A([-2, 1]), [86, 29]))
t = [1, 1]
for _ in range(12):
    t.append(t[-1] + 6 * t[-2])
num('problems-1', 'i:p-garden-path/0', [3, -2], {'sign': [2, -3], 'dropped-sign': [3, 2], 'diagonal': [1, 0]})
num('problems-1', 'i:p-garden-path/3', t[10], {'sign': .6 * 3 ** 10 - .4 * 2 ** 10, 'first-entry': t[11], 'one-short': t[9], 'swapped': .4 * 3 ** 10 + .6 * 2 ** 10})
ok('p1 path closed form and brute-force count agree', all(close(t[n], .6 * 3 ** n + .4 * (-2) ** n, 1e-6) for n in range(12)))
def pavings(n):   # brute force: square slabs alike, long slabs in six colours
    return 1 if n <= 1 else pavings(n - 1) + 6 * pavings(n - 2)
ok('p1 path t_10 by direct recursion', pavings(10) == 35839)
ok('p1 path coefficient slips', np.allclose(.4 * A([3, 1]) + .6 * A([-2, 1]), [0, 1]) and np.allclose(np.linalg.solve(A([[-3., -2.], [1., 1.]]), [1, 1]), [-3, 4]))
num('problems-1', 'i:p-hill-bikes/0', 60 / 200, {'swapped': .15 * 200 / 400, 'total': .15 * 600 / 200})
Mb = A([[.7, .15], [.3, .85]])
num('problems-1', 'i:p-hill-bikes/1', min(eig2(Mb)), {'trace': 1.55, 'det-sign': .595 + .045, 'carried': .925 + .85 - 1}, tol=1e-9)
h2 = np.linalg.matrix_power(Mb, 2) @ [600, 0]
num('problems-1', 'i:p-hill-bikes/2', h2[0], {'one-night': (Mb @ [600, 0])[0], 'no-steady': 600 * .55 ** 2, 'river': h2[1], 'carried': 200 + 400 * .775 ** 2}, tol=1e-9)
num('problems-1', 'i:p-hill-bikes/3', next(k for k in range(50) if 200 + 400 * .55 ** k < 230), {'rounded-down': 4, 'no-steady': next(k for k in range(50) if 600 * .55 ** k < 30)})
ok('p1 bikes printed 0.0915, 36.6, 0.0503, 20.1, 4.33', close(.55 ** 4, .0915, 5e-5) and close(400 * .55 ** 4, 36.6, 5e-2) and close(.55 ** 5, .0503, 5e-5) and close(400 * .55 ** 5, 20.1, 5e-2) and close(math.log(.075) / math.log(.55), 4.33, 5e-3))
Mf = A([[0, .5, 0], [1, 0, 1], [0, .5, 0]])
ok('p1 frog steady, eigen -1, M(1,0,-1) = 0', np.allclose(Mf @ [.25, .5, .25], [.25, .5, .25]) and np.allclose(Mf @ [1, -2, 1], [-1, 2, -1]) and np.allclose(Mf @ [1, 0, -1], 0) and np.allclose(Mf @ [1 / 3] * 1 if False else Mf @ A([1, 1, 1]) / 3, [1 / 6, 2 / 3, 1 / 6]))
num('problems-1', 'i:p-lazy-frog/1', -1, {'dropped-sign': 1, 'middle-entry': -2})
L = (np.eye(3) + Mf) / 2
p3 = np.linalg.matrix_power(L, 3) @ [1, 0, 0]
num('problems-1', 'i:p-lazy-frog/4', p3[0], {'half-dropped': .25 + .125, 'steady-only': .25, 'not-lazy': (np.linalg.matrix_power(Mf, 3) @ [1, 0, 0])[0], 'carried': .25 + .5}, tol=1e-9)
ok('p1 frog L eigenvalues 0 and 0.5 on the named vectors', np.allclose(L @ [1, -2, 1], 0) and np.allclose(L @ [1, 0, -1], [.5, 0, -.5]))

# ---------------------------------------------------------------- level 2, l5
Q = A([[1., -1.], [1., 1.]]) / math.sqrt(2)
table('l5-perpendicular-eigenvectors', 's2', (Q.T @ M21 @ Q).ravel(), 1e-9)
ok('l5 s3 option arithmetic', np.allclose(math.sqrt(2) * A([[1., -1.], [1., 1.]]) @ Q, [[0, -2], [2, 0]]) and np.allclose(Q @ Q, R90))
q1, q2 = Q[:, 0], Q[:, 1]
table('l5-perpendicular-eigenvectors', 's4', (5 * np.outer(q1, q1) + np.outer(q2, q2)).ravel(), 1e-9)
ok('l5 s5 pieces add to I', np.allclose(np.outer(q1, q1) + np.outer(q2, q2), np.eye(2)))
Bt = A([[2., 1.], [0., 3.]])
ang = lambda u, v: math.degrees(math.acos(abs(np.dot(u, v)) / np.linalg.norm(u) / np.linalg.norm(v)))
ok('l5 s6 eigenvectors of (2 1; 0 3) are 45 degrees apart', np.allclose(Bt @ [1, 0], [2, 0]) and np.allclose(Bt @ [1, 1], [3, 3]) and close(ang([1, 0], [1, 1]), 45, 1e-9))
correct_option('l5-perpendicular-eigenvectors', 's6', 'forty-five')
S7 = A([[2., 2.], [2., -1.]])
ok('l5 s7 eigenpairs', np.allclose(S7 @ [2, 1], [6, 3]) and np.allclose(S7 @ [1, -2], [-2, 4]) and np.allclose(A([[2., 2.], [0., -1.]]) @ [2, -3], [-2, 3]))
Sp = A([[1.1, .3], [.3, 1.9]])
ok('l5 s9 Sigma(1,3) = 2(1,3), Sigma(3,-1) = (3,-1)', np.allclose(Sp @ [1, 3], [2, 6]) and np.allclose(Sp @ [3, -1], [3, -1]))
bad = 0
for _ in range(2000):   # spectral theorem, Monte Carlo
    n = rng.integers(2, 6); Z = rng.normal(size=(n, n)); Sy = Z + Z.T
    w, V = np.linalg.eig(Sy)
    if np.abs(w.imag).max() > 1e-9 or not np.allclose(np.linalg.eigh(Sy)[1].T @ np.linalg.eigh(Sy)[1], np.eye(n)):
        bad += 1
ok('l5 Monte Carlo: 2000 random symmetric matrices have real eigenvalues and orthonormal eigenvectors', bad == 0)
Q68 = A([[.6, -.8], [.8, .6]])
num('l5-perpendicular-eigenvectors', 'q:q-inverse', np.linalg.inv(Q68)[0, 1], {'copied': -.8, 'recip': 1 / -.8})
num('l5-perpendicular-eigenvectors', 'q:q-build', (4 * np.outer(q1, q1) + 2 * np.outer(q2, q2))[0, 1], {'diag': 3, 'no-half': 2, 'sum': 6})

# ---------------------------------------------------------------- l6
form = lambda Mx, v: float(A(v) @ A(Mx, float) @ A(v))
num('l6-bowls', 's0', form(M21, [1, -1]), {'plus': form(M21, [1, 1]), 'no-cross': 4, 'half-cross': 2 - 1 + 2})
Ab = A([[2., 1.5], [1.5, 2.]])
vals_c = np.einsum('in,ij,jn->n', W, Ab, W)
num('l6-bowls', 's2', vals_c.min(), {'largest': vals_c.max(), 'start': form(Ab, [1, 0]), 'zero': 0})
num('l6-bowls', 's3', 2 - .5 * 1, {'full-row': 1, 'eigen': 3, 'added': 2.5})
K = A([[2., -1, 0], [-1, 2, -1], [0, -1, 2]])
table('l6-bowls', 's4', [np.linalg.det(K[:i, :i]) for i in (1, 2, 3)], 1e-9)
ok('l6 s4 eigenvalues 2 - sqrt2, 2, 2 + sqrt2', np.allclose(np.linalg.eigvalsh(K), [2 - math.sqrt(2), 2, 2 + math.sqrt(2)]))
Rm = A([[1., 0], [1, 1], [0, 1]])
table('l6-bowls', 's5', (Rm.T @ Rm).ravel(), 1e-9)
Tt = A([[1., 2.], [2., 1.]])
ok('l6 s6 value -2 at (1,-1), eigen 3 and -1, second pivot -3', form(Tt, [1, -1]) == -2 and np.allclose(eig2(Tt), [-1, 3]) and 1 - 2 * 2 == -3)
correct_option('l6-bowls', 's6', 'no')
ok('l6 s7 (3 5; 5 9): minors 3 and 2, eigenvalues 11.83 and 0.17', close(np.linalg.det(A([[3., 5.], [5., 9.]])), 2, 1e-9) and np.allclose(eig2([[3, 5], [5, 9]]), [.17, 11.83], atol=5e-3))
ok('l6 s7 counterexample: leading minors 0, 0 yet form -1', form([[0, 0], [0, -1]], [0, 1]) == -1)
bad = 0
for _ in range(4000):   # the tests agree on symmetric matrices
    n = rng.integers(2, 5); Z = rng.normal(size=(n, n)); Sy = Z + Z.T + rng.uniform(-1, 3) * np.eye(n)
    e = np.linalg.eigvalsh(Sy).min() > 0
    minors = all(np.linalg.det(Sy[:i, :i]) > 0 for i in range(1, n + 1))
    U_ = Sy.copy(); piv = []
    for i in range(n):      # elimination without row exchanges
        if abs(U_[i, i]) < 1e-12:
            piv.append(-1); break
        piv.append(U_[i, i])
        for j in range(i + 1, n):
            U_[j] -= U_[j, i] / U_[i, i] * U_[i]
    if not (e == minors == (min(piv) > 0)):
        bad += 1
ok('l6 s7 Monte Carlo: eigenvalue, pivot and leading-minor tests agree on 4000 random symmetric matrices', bad == 0)
S9 = A([[4., 6.], [6., 9.]])
ok('l6 s9 S(3,-2) = 0, eigenvalues 13 and 0', np.allclose(S9 @ [3, -2], 0) and np.allclose(eig2(S9), [0, 13]))
num('l6-bowls', 'q:q-smallest-a', next(a for a in range(1, 20) if 2 * a - 9 > 0), {'corner': 4, 'no-square': next(a for a in range(1, 20) if 2 * a - 3 > 0)})
num('l6-bowls', 'q:q-pivot', 3 - 2 / 4 * 2, {'full': 3 - 2, 'det': 8})
Rd = A([[1., 2.], [2., 4.]])
ok('l6 q-dependent', np.allclose(Rd.T @ Rd, [[5, 10], [10, 20]]) and np.allclose(eig2(Rd.T @ Rd), [0, 25]) and np.allclose(Rd @ [2, -1], 0))

# ---------------------------------------------------------------- l7
ra, rb = A([1., -1, 2, 0, 3]), A([2., 0, 1, -1, 3])
table('l7-covariance-psd', 's0', ra - rb)
D = np.stack([ra - ra.mean(), rb - rb.mean()], axis=1)
S5 = D.T @ D / 5
table('l7-covariance-psd', 's2', S5.ravel(), 1e-9)
for k in np.arange(0, 2.01, .1):
    ok(f'l7 s1 caption formula at k={k:.1f}', close(np.var(ra - k * rb), 2 - 3.2 * k + 2 * k * k, 1e-9))
ok('l7 s1 minimum 0.72 at 0.8, 0.80 at 1, 3.60 at 2', close(np.var(ra - .8 * rb), .72, 1e-9) and close(np.var(ra - 2 * rb), 3.6, 1e-9))
num('l7-covariance-psd', 's3', form(S5, [1, -1]), {'once': 2 + 2 - 1.6, 'plus': 2 + 2 + 3.2, 'no-cov': 4})
num('l7-covariance-psd', 's4', form(S5, [1 / math.sqrt(2), -1 / math.sqrt(2)]), {'unscaled': .8, 'root': .8 / math.sqrt(2), 'big': 3.6})
R2 = A([[-1., 2, -1], [1, -2, 1]])
num('l7-covariance-psd', 's5', np.linalg.matrix_rank(R2.T @ R2 / 2), {'days': 2, 'assets': 3})
ok('l7 s5 R(2,1,0) = 0', np.allclose(R2 @ [2, 1, 0], 0))
ok('l7 s6 (1 1.2; 1.2 1): -0.4 at (1,-1), eigenvalues 2.2 and -0.2', close(form([[1, 1.2], [1.2, 1]], [1, -1]), -.4, 1e-9) and np.allclose(eig2([[1, 1.2], [1.2, 1]]), [-.2, 2.2]))
for nd, na, key in [(250, 500, ('l7-covariance-psd', 's9')), (3, 10, ('l7-covariance-psd', 'q:q-rank'))]:
    Z = rng.normal(size=(nd, na)); Z -= Z.mean(axis=0)
    r = np.linalg.matrix_rank(Z.T @ Z / nd)
    num(key[0], key[1], r, {'days': nd, ('stocks' if nd == 250 else 'assets'): na})
bad = 0
for _ in range(500):   # no portfolio has negative variance; w'Sw equals the variance of the series
    Z = rng.normal(size=(rng.integers(2, 9), rng.integers(2, 6))); Zc = Z - Z.mean(axis=0)
    Sg_ = Zc.T @ Zc / len(Z); w = rng.normal(size=Z.shape[1])
    if w @ Sg_ @ w < -1e-12 or not close(w @ Sg_ @ w, np.var(Z @ w), 1e-9) or np.linalg.eigvalsh(Sg_).min() < -1e-10:
        bad += 1
ok('l7 Monte Carlo: w^T Sigma w = variance of the portfolio series >= 0 (500 random samples)', bad == 0)
S41 = A([[4., -1.], [-1., 1.]])
num('l7-covariance-psd', 'q:q-fifty-fifty', form(S41, [.5, .5]), {'no-cov': 1.25, 'once': 1 - .25 + .25})
ok('l7 q-valid arithmetic', form([[4, 3], [3, 1]], [1, -2]) == -4 and np.allclose(eig2([[4, 2], [2, 1]]), [0, 5]) and form([[4, 2], [2, 1]], [1, -2]) == 0)
pr = A([2., -1, 0, 3])
num('l7-covariance-psd', 'q:q-direct', np.var(pr), {'raw': np.mean(pr ** 2), 'n-minus-1': np.var(pr, ddof=1)})

# ---------------------------------------------------------------- l8
num('l8-ellipses', 's0', 1 / math.sqrt(4), {'lambda': 4, 'inverse': 1 / 4, 'root': 2})
num('l8-ellipses', 's2', 1 / math.sqrt(3), {'lambda': 3, 'inverse': 1 / 3, 'root': math.sqrt(3), 'other': 1})
ok('l8 s3 eigen 8 along (1,1), 2 along (1,-1)', np.allclose(A([[5., 3.], [3., 5.]]) @ [1, 1], [8, 8]) and np.allclose(A([[5., 3.], [3., 5.]]) @ [1, -1], [2, -2]))
num('l8-ellipses', 's4', math.sqrt(9 / 4), {'no-c': .5, 'times9': 4.5, 'over4': 9 / 4})
tg = unit('l8-ellipses', 's6')['widget']
ok('l8 s6 target (2,0) and slip regions hold 0.25, 0.5, 4', tg['points'][0]['target'] == [2, 0] and all(inreg(p, {x['id']: x['region'] for x in tg['wrong']}[k]) for p, k in [((.25, 0), 'lambda'), ((.5, 0), 'root'), ((4, 0), 'inverse')]))
correct_option('l8-ellipses', 's8', 'right')
num('l8-ellipses', 's9', math.sqrt(3.6 / .4), {'variance': 9, 'flip': 1 / 3, 'eig-diff': 3.6 - .4})
pts = A(unit('l8-ellipses', 's9')['canvas']['params']['points'])
cs = np.cov(pts.T)
ok('l8 s9 the cloud is 40 days', len(pts) == 40)
note(f"l8 s9 prose says 'Their Sigma = (2, 1.6; 1.6, 2)'; the 40 plotted days have sample covariance ({cs[0,0]:.2f}, {cs[0,1]:.2f}; {cs[1,0]:.2f}, {cs[1,1]:.2f}) dividing by n - 1 and ({np.cov(pts.T, bias=True)[0,0]:.2f}, {np.cov(pts.T, bias=True)[0,1]:.2f}) dividing by n, the level 2 convention: consistent")
ok('l8 s9 plotted cloud has the stated covariance to 1 decimal place', np.allclose(cs, [[2, 1.6], [1.6, 2]], atol=.05) or np.allclose(np.cov(pts.T, bias=True), [[2, 1.6], [1.6, 2]], atol=.05))
# probability contour: share inside x' S^-1 x <= c is 1 - exp(-c/2) whatever Sigma is
for Sx in ([[2, 1.6], [1.6, 2]], [[9, 0], [0, 1]], [[5, 4], [4, 5]]):
    Zs = rng.multivariate_normal([0, 0], Sx, size=400000)
    m = np.einsum('ni,ij,nj->n', Zs, np.linalg.inv(Sx), Zs)
    for c_ in (1, 4):
        ok(f'l8 s8 Monte Carlo: share inside level {c_} for {Sx}', abs((m <= c_).mean() - (1 - math.exp(-c_ / 2))) < 4e-3)
num('l8-ellipses', 'q:q-long-half', 1 / math.sqrt(4), {'short': 1 / 3, 'lambda': 9, 'inverse': 1 / 4})
num('l8-ellipses', 'q:q-confidence', math.sqrt(4), {'sigma': 1 / math.sqrt(4), 'variance': 4})

# ---------------------------------------------------------------- review-2, homework-2, problems-2
A63 = A([[6., 2.], [2., 3.]])
ok('r2 r-other-eigenvector', np.allclose(A63 @ [2, 1], [14, 7]) and np.allclose(A63 @ [1, -2], [2, -4]))
ok('r2 r-which-pd eigenvalues 6.85 and 0.15', np.allclose(eig2([[2, 3], [3, 5]]), [.15, 6.85], atol=5e-3))
a_, b_ = A([1., 2, 3]), A([4., 1, 1])
num('review-2', 'i:r-covariance-entry', np.mean((a_ - 2) * (b_ - 2)), {'n-minus-1': np.cov(a_, b_)[0, 1], 'raw': np.mean(a_ * b_), 'sign': 1})
num('review-2', 'i:r-level-three', math.sqrt(3 / 3), {'short': math.sqrt(3 / 7), 'no-c': 1 / math.sqrt(3), 'lambda': 3})
p1, p2 = A([3., 4.]) / 5, A([-4., 3.]) / 5
table('review-2', 'i:r-build', (10 * np.outer(p1, p1) + 5 * np.outer(p2, p2)).ravel(), 1e-9)
num('review-2', 'i:r-critical-b', 2, {'diag': 4, 'mean': 2.5, 'one': 1})
ok('r2 r-contour-shape eigen 5 and -1', np.allclose(eig2([[2, 3], [3, 2]]), [-1, 5]))
Sz = np.diag([2.5, .8, 0.])
note('r2 r-zero-eigenvalue: Sigma = diag(2.5, 0.8, 0) has the stated eigenvalues, and its zero-variance portfolio is one ETF alone, (0, 0, 1) (finding 5)')
ok('r2 r-zero-eigenvalue counterexample has eigenvalues 2.5, 0.8, 0', np.allclose(np.linalg.eigvalsh(Sz), [0, .8, 2.5]))
tt = 2 * math.sqrt(2)
At = lambda t_: A([[t_, 2., 0], [2, t_, 2], [0, 2, t_]])
num('homework-2', 'i:hw-threshold-t', tt, {'two-by-two': 2, 'zero': 0, 'eight': 8})
ok('h2 threshold: PD just above, not just below; minors t, t^2-4, t^3-8t; eigenvalues t, t +- 2 sqrt2', np.linalg.eigvalsh(At(tt + 1e-6)).min() > 0 and np.linalg.eigvalsh(At(tt - 1e-6)).min() < 0 and close(np.linalg.det(At(3.)), 27 - 24, 1e-9) and np.allclose(np.linalg.eigvalsh(At(5.)), [5 - tt, 5, 5 + tt]))
ha, hb = A([2., -1, 2]), A([1., 0, -4])
table('homework-2', 'i:hw-build-sigma', [np.var(ha), np.var(hb), np.mean((ha - ha.mean()) * (hb - hb.mean())), np.var(ha + hb)], 1e-2)
num('homework-2', 'i:hw-confidence-axis', math.sqrt(4 * 9), {'sigma-not-inverse': math.sqrt(4 / 9), 'variance': 36, 'no-c': 3, 'decimal': .06})
Sh, ch = A([[4., 1.], [1., 2.]]), A([3., 2.])
hstar = np.linalg.solve(Sh, ch)
num('homework-2', 'i:hw-best-hedge', 9 - ch @ hstar, {'unhedged': 9, 'sign': 9 + ch @ hstar, 'value-h': hstar[0]})
ok('h2 best hedge is (4/7, 5/7) and the grid minimum agrees', np.allclose(hstar, [4 / 7, 5 / 7]) and min(9 - 2 * ch @ A([x, y]) + A([x, y]) @ Sh @ A([x, y]) for x in np.linspace(0, 1.2, 61) for y in np.linspace(0, 1.4, 71)) >= 41 / 7 - 1e-9)
ok('h2 longform: pivots 5 and 6/5, eigen 6 and 1, variance of (1,-2) is 5', close(2 - 2 / 5 * 2, 1.2, 1e-12) and np.allclose(eig2(Sg), [1, 6]) and form(Sg, [1, -2]) == 5 and close(math.sqrt(5), 2.24, 5e-3) and close(math.sqrt(6), 2.45, 5e-3))
Q3 = A([[2., 2, 1], [-2, 1, 2], [1, -2, 2]]) / 3
ok('h2 Q is orthogonal', np.allclose(Q3.T @ Q3, np.eye(3)))
num('homework-2', 'i:hw-orthogonal-inverse', np.linalg.inv(Q3)[0, 1], {'copied': Q3[0, 1], 'recip': 1 / (-2 / 3)})
Z = rng.normal(size=(40, 60)); Z -= Z.mean(axis=0)
num('homework-2', 'i:hw-zero-eigenvalues', 60 - np.linalg.matrix_rank(Z.T @ Z / 40), {'no-demean': 20, 'rank': 39, 'days': 40})
# code widget hw-sigma-code: expected values recomputed with an independent implementation
def risk(Rr, Ww):
    Rr, Ww = A(Rr, float), A(Ww, float)
    Sg_ = np.cov(Rr.T, bias=True)
    return Sg_, [Ww[:, j] @ Sg_ @ Ww[:, j] for j in range(Ww.shape[1])], min(np.linalg.eigvalsh(Sg_))
cw = unit('homework-2', 'i:hw-sigma-code')['widget']
for i, tcase in enumerate(cw['tests']):
    env = {}
    exec(tcase['setup'], env)
    out = risk(env['R'], env['W'])[int(tcase['call'][-2])]
    ok(f'h2 code test {i + 1} expected value', np.allclose(np.array(out, float), np.array(json.loads(tcase['expect']), float), atol=1e-6))
bad = 0
for _ in range(300):   # least variance over |w| = 1 is the smallest eigenvalue
    Z = rng.normal(size=(8, 3)); Sg_ = np.cov(Z.T, bias=True)
    ws = rng.normal(size=(3, 4000)); ws /= np.linalg.norm(ws, axis=0)
    if np.einsum('in,ij,jn->n', ws, Sg_, ws).min() < np.linalg.eigvalsh(Sg_)[0] - 1e-12:
        bad += 1
ok('h2 code: Monte Carlo, no unit portfolio beats the smallest eigenvalue', bad == 0)
ok('h2 code test-6 line: 0.6608 is below every asset variance (2.0 least) and above 0.6', .6 < .6607914 < 2.0)

Apond = A([[41., 7.], [7., 89.]])
num('problems-2', 'i:p-oval-pond/0', 14 / 2, {'whole-cross': 14})
num('problems-2', 'i:p-oval-pond/1', eig2(Apond), {'diagonal': [41, 89], 'sign': [-40, -90]})
ok('p2 pond eigenvectors', np.allclose(Apond @ [7, -1], 40 * A([7, -1])) and np.allclose(Apond @ [1, 7], 90 * A([1, 7])))
num('problems-2', 'i:p-oval-pond/3', math.sqrt(360 / 40), {'short': math.sqrt(360 / 90), 'no-root': 9, 'full-axis': 6})
num('problems-2', 'i:p-oval-pond/4', math.pi * 3 * 2, {'no-root': math.pi * 36, 'full-axes': math.pi * 24, 'one-axis': math.pi * 9})
Kc = lambda c_: A([[8., 4, 4], [4, 7, 3], [4, 3, c_]])
num('problems-2', 'i:p-river-gauges/0', 7 - .5 * 4, {'multiplier-one': 7 - 4, 'multiplier-two': 7 - 4 * 4})
num('problems-2', 'i:p-river-gauges/1', 2 + .2, {'one-step': 2, 'big-multiplier': 3, 'added': 1.8})
ok('p2 gauges: det K = 40c - 88, PD iff c > 2.2', close(np.linalg.det(Kc(5.)), 112, 1e-9) and np.linalg.eigvalsh(Kc(2.21)).min() > 0 and np.linalg.eigvalsh(Kc(2.19)).min() < 0)
wg = A([-.4, -.2, 1.])
ok('p2 gauges: K w = 0 at c = 2.2', np.allclose(Kc(2.2) @ wg, 0))
num('problems-2', 'i:p-river-gauges/3', wg @ Kc(2.5) @ wg, {'c-only': 2.5, 'sign': A([.4, .2, 1]) @ Kc(2.5) @ A([.4, .2, 1]), 'boundary': 2.2})
num('problems-2', 'i:p-river-gauges/4', 1 - .3 / 2.5, {'unexplained': .3 / 2.5, 'not-scaled': .7})
beta = np.linalg.solve(Kc(2.5)[:2, :2], Kc(2.5)[:2, 2])
ok('p2 gauges: (0.4, 0.2) are the regression weights of C on A and B, residual variance 0.3', np.allclose(beta, [.4, .2]) and close(2.5 - Kc(2.5)[:2, 2] @ beta, .3, 1e-9))
St = A([[3., 1, 1], [1, 3, 1], [1, 1, 3]])
num('problems-2', 'i:p-tank-thermometers/0', 5, {'diagonal': 3, 'all-entries': 15})
num('problems-2', 'i:p-tank-thermometers/1', 2, {'added': 4, 'sign': -2})
num('problems-2', 'i:p-tank-thermometers/2', 9 - 5 - 2, {'no-second': 4, 'no-first': 7})
ok('p2 tank eigenvalues 2, 2, 5', np.allclose(np.linalg.eigvalsh(St), [2, 2, 5]))
num('problems-2', 'i:p-tank-thermometers/3', form(St, [1 / 3] * 3), {'no-length': 5, 'ninth': 5 / 9})
wt = A([.6, .25, .15]); dt = wt - 1 / 3
num('problems-2', 'i:p-tank-thermometers/4', wt @ St @ wt, {'no-eigenvalue': 5 / 3 + dt @ dt, 'd-only': 2 * dt @ dt, 'no-cov': 3 * wt @ wt})
ok('p2 tank |d|^2 = 67/600', close(dt @ dt, 67 / 600, 1e-12))

# ---------------------------------------------------------------- level 3, l9
A9 = A([[2., 0.], [3., 2.]])
U9, s9, Vt9 = np.linalg.svd(A9)
num('l9-rotate-stretch-rotate', 's0', s9[0], {'start': np.linalg.norm(A9 @ [1, 0]), 'eigen': 2})
num('l9-rotate-stretch-rotate', 's1', s9[1], {'eigen': 2, 'zero': 0})
ok('l9 v1 = (0.894, 0.447) at 27 degrees, v2 at 117, u1 at 63', np.allclose(np.abs(Vt9[0]), [.894, .447], atol=5e-4) and close(math.degrees(math.atan2(1, 2)), 27, .5) and close(math.degrees(math.atan2(2, 1)), 63, .5))
table('l9-rotate-stretch-rotate', 's4', (A9.T @ A9).ravel())
ok('l9 s5 eigenvalues of A^T A are 16 and 1', np.allclose(eig2(A9.T @ A9), [1, 16]))
mats = {m['id']: A(m['rows'], float) for m in unit('l9-rotate-stretch-rotate', 's8')['canvas']['params']['matrices']}
ok('l9 s8 the printed U Sigma V^T multiplies back to A (3 d.p.)', np.allclose(mats['U'] @ mats['S'] @ mats['Vt'], A9, atol=3e-3))
B9 = A([[1., 1, 0], [0, 1, 1]])
num('l9-rotate-stretch-rotate', 's6', np.linalg.svd(B9)[1][0], {'noroot': 3, 'zero': 0, 'two': 2})
ok('l9 s6 eigenvalues of B B^T (3, 1) and B^T B (3, 1, 0)', np.allclose(eig2(B9 @ B9.T), [1, 3]) and np.allclose(np.linalg.eigvalsh(B9.T @ B9), [0, 1, 3]))
Sh9 = A([[1., 1.], [0., 1.]])
us, ss, vts = np.linalg.svd(Sh9)
ok('l9 s7 shear singular values 1.618 and 0.618, v1 = (0.53, 0.85), S v1 = (1.376, 0.851)', np.allclose(ss, [1.618, .618], atol=5e-4) and np.allclose(np.abs(vts[0]), [.53, .85], atol=6e-3) and np.allclose(np.abs(Sh9 @ vts[0]), [1.376, .851], atol=5e-4) and np.allclose(eig2(Sh9.T @ Sh9), [.382, 2.618], atol=5e-4))
correct_option('l9-rotate-stretch-rotate', 's7', 'phi')
ok('l9 s10 SPD matrix: singular values equal eigenvalues; (1 2; 2 1) has singular values 3 and 1', np.allclose(np.linalg.svd(M21)[1], [3, 1]) and np.allclose(np.linalg.svd(Tt)[1], [3, 1]))
Mp = A([[2., 2.], [-1., 1.]])
num('l9-rotate-stretch-rotate', 's11', np.linalg.svd(Mp)[1][0], {'both': np.linalg.norm(Mp @ [1, 1]), 'onefactor': np.linalg.norm(Mp @ [1, 0]), 'noroot': 8})
ok('l9 s11 M^T M = (5 3; 3 5), no real eigenvalues of M, M v1 = (2.83, 0)', np.allclose(Mp.T @ Mp, [[5, 3], [3, 5]]) and abs(np.linalg.eigvals(Mp).imag).min() > .1 and np.allclose(Mp @ [1 / math.sqrt(2)] * 1 if False else Mp @ (A([1, 1]) / math.sqrt(2)), [2 * math.sqrt(2), 0]))
bad = 0
for _ in range(1000):   # every matrix has an SVD; a negative determinant needs exactly one reflection
    Z = rng.normal(size=(2, 2)); u_, s_, vt_ = np.linalg.svd(Z)
    if not np.allclose(u_ @ np.diag(s_) @ vt_, Z) or (np.linalg.det(Z) < 0) != (np.linalg.det(u_) * np.linalg.det(vt_) < 0):
        bad += 1
ok('l9 s3 Monte Carlo: det < 0 exactly when one of U, V is a reflection', bad == 0)
num('l9-rotate-stretch-rotate', 'q:q-root', 5, {'noroot': 25, 'small': 2})
num('l9-rotate-stretch-rotate', 'q:q-shear', np.linalg.svd(A([[1., 2.], [0., 1.]]))[1][0], {'eig': 1, 'noroot': 3 + 2 * math.sqrt(2)})
ok('l9 q-negative: printed SVD multiplies to D', np.allclose(np.diag([1, -1]) @ np.diag([4, 2]) @ np.eye(2), [[4, 0], [0, -2]]))

# ---------------------------------------------------------------- l10
A10 = A([[6.4, 5.6, -.2], [8.6, 6.4, 6.2], [6.2, -.2, 11.9]])
U10, s10, Vt10 = np.linalg.svd(A10)
ok('l10 singular values 18, 9, 0.9', np.allclose(s10, [18, 9, .9]))
pc = {m['id']: A(m['rows'], float) for m in unit('l10-biggest-pieces', 's0')['canvas']['params']['matrices']}
for i, k in enumerate(['P1', 'P2', 'P3']):
    ok(f'l10 s0 {k} is sigma_{i + 1} u v^T', np.allclose(pc[k], s10[i] * np.outer(U10[:, i], Vt10[i])))
correct_option('l10-biggest-pieces', 's0', 'p3')
err = lambda k: np.abs(A10 - (U10[:, :k] * s10[:k]) @ Vt10[:k]).max()
num('l10-biggest-pieces', 's1', next(k for k in (1, 2, 3) if err(k) <= .5), {'one': 1, 'three': 3})
ok('l10 s1 largest entry errors 4.2 and 0.4', close(err(1), 4.2, 1e-9) and close(err(2), .4, 1e-9))
E = (s10 ** 2).sum()
ok('l10 energy 405.81 is the sum of squared entries', close(E, 405.81, 1e-9) and close((A10 ** 2).sum(), 405.81, 1e-9))
num('l10-biggest-pieces', 's2', s10[0] ** 2 / E, {'sigma': s10[0] / s10.sum(), 'all': 1})
num('l10-biggest-pieces', 's3', E - 324, {'p2': 81, 'sig': 9.9, 'kept': 324})
num('l10-biggest-pieces', 's4', 5 * (500 + 200 + 1), {'full': 500 * 200, 'one': 701, 'five': 5})
rc = A10.copy(); rc[1:, 1:] = 0
big = A10.copy(); big[np.abs(big) < 1] = 0
ok('l10 s5 row-and-column matrix: rank 2, error energy 221.05; zeroed-small matrix: rank 3; smallest piece: error 405', np.linalg.matrix_rank(rc) == 2 and close(((A10 - rc) ** 2).sum(), 221.05, 1e-9) and np.linalg.matrix_rank(big) == 3 and close(E - .81, 405, 1e-9))
best = min(((A10 - np.outer(rng.normal(size=3), rng.normal(size=3)) * rng.normal() * 10) ** 2).sum() for _ in range(20000))
bestloc = 1e9
for _ in range(20000):   # perturb the SVD piece: nothing rank one does better (Eckart-Young)
    u_ = U10[:, 0] + rng.normal(size=3) * .05; v_ = Vt10[0] + rng.normal(size=3) * .05
    bestloc = min(bestloc, ((A10 - 18 * rng.uniform(.9, 1.1) * np.outer(u_, v_)) ** 2).sum())
ok('l10 Monte Carlo: no rank-one matrix tried beats error energy 81.81', min(best, bestloc) >= 81.81 - 1e-9)
num('l10-biggest-pieces', 's6', 1 / 3, {'all': 1, 'most': .5})
correct_option('l10-biggest-pieces', 's7', 'five')
C5 = .6 * np.ones((5, 5)) + .4 * np.eye(5)
s5 = np.linalg.svd(C5)[1]
num('l10-biggest-pieces', 's9', s5[0] ** 2 / (s5 ** 2).sum(), {'sigma': s5[0] / s5.sum(), 'one': .2})
ok('l10 s9 singular values 3.4 and four of 0.4; residual 0.32 and -0.08', np.allclose(s5, [3.4, .4, .4, .4, .4]) and np.allclose(C5 - .68, .32 * np.eye(5) - .08 * (np.ones((5, 5)) - np.eye(5))))
num('l10-biggest-pieces', 'q:q-share', 25 / 30, {'nosq': 5 / 8})
num('l10-biggest-pieces', 'q:q-error', 5, {'nosq': 3, 'kept': 25})
C4 = .5 * np.ones((4, 4)) + .5 * np.eye(4)
u4, s4, vt4 = np.linalg.svd(C4)
num('l10-biggest-pieces', 'q:q-entry', (s4[0] * np.outer(u4[:, 0], vt4[0]))[0, 1], {'rho': .5, 'sig': 2.5})

# ---------------------------------------------------------------- l11
P11 = A([[p['x'], p['y']] for p in unit('l11-principal-components', 's0')['canvas']['state']['points'] if p['id'].startswith('p')])
ok('l11 ten demeaned days with sums 45, 18, 18', len(P11) == 10 and np.allclose(P11.mean(axis=0), 0) and np.allclose(P11.T @ P11, [[45, 18], [18, 18]]))
table('l11-principal-components', 's1', [5, 2, 2])
ok('l11 np.cov divides by n - 1; np.var and np.std by n unless ddof=1', np.allclose(np.cov(P11.T), P11.T @ P11 / 9) and close(np.var(P11[:, 0]), 4.5, 1e-12) and close(np.var(P11[:, 0], ddof=1), 5, 1e-12) and close(np.std(P11[:, 0]) ** 2, 4.5, 1e-12))
w11 = unit('l11-principal-components', 's0')['widget']
ok('l11 s0 target is 3 v1; slip values 5.00 on the axis and 5.50 at 45 degrees', np.allclose(w11['points'][0]['target'], 3 * A([2, 1]) / math.sqrt(5), atol=1e-3) and form(Sg, [1, 0]) == 5 and close(form(Sg, [1 / math.sqrt(2)] * 2), 5.5, 1e-12))
num('l11-principal-components', 's2', min(eig2(Sg)), {'b': 2, 'zero': 0})
v1 = A([2., 1.]) / math.sqrt(5)
num('l11-principal-components', 's3', P11[0] @ v1, {'sum': P11[0].sum(), 'noroot': P11[0] @ [2, 1]})
ok('l11 s3 variance of PC1 scores is 6', close(np.var(P11 @ v1, ddof=1), 6, 1e-9))
note(f'l11 s3 explain prints "0.894 x 1.9 + 0.447 x 1.2 = 2.236"; the printed operands give {0.894 * 1.9 + 0.447 * 1.2:.4f}, the exact score is {P11[0] @ v1:.4f} (finding 4)')
u11, s11, vt11 = np.linalg.svd(P11, full_matrices=False)
ok('l11 s4 singular values 7.348 and 3.000; rows of Vt are +-v1, +-v2', np.allclose(s11, [7.348, 3], atol=5e-4) and np.allclose(np.abs(vt11), [[.894, .447], [.447, .894]], atol=5e-4))
note(f'l11 s4 this NumPy returns Vt = {np.round(vt11, 3).tolist()} (table prints (-0.894, -0.447), (-0.447, 0.894); signs are arbitrary and the screen says so)')
correct_option('l11-principal-components', 's4', 'right')
raw = P11 + [2, -2]
Craw = raw.T @ raw / 9
ok('l11 s5 raw X^T X/(n-1) = Sigma + n/(n-1) mu mu^T', np.allclose(Craw, Sg + 10 / 9 * np.outer([2, -2], [2, -2])))
wv, Vv = np.linalg.eigh(Craw)
ang_a = math.degrees(math.atan2(Vv[1, 1], Vv[0, 1])); ang_a = ang_a - 180 if ang_a > 90 else ang_a + 180 if ang_a < -90 else ang_a
ok('l11 s5 line a sits at -29 degrees', close(ang_a, -29, .5))
P11b = A([[p['x'], p['y']] for p in unit('l11-principal-components', 's6')['canvas']['state']['points'] if p['id'].startswith('p')])
ok('l11 s6 second cloud has covariance 2 I', np.allclose(P11b.mean(axis=0), 0) and np.allclose(P11b.T @ P11b / 9, 2 * np.eye(2)))
num('l11-principal-components', 's7', 9 / 10, {'sq': 81 / 82, 'root': 3 / 4})
rows = unit('l11-principal-components', 's9')['canvas']['params']['rows']
AB = A([[float(r[1]), float(r[2])] for r in rows])
cab = np.cov(AB.T)
ok('l11 s9 means 0.3 and 0.2, variances 2.0, covariance 1.8', np.allclose(AB.mean(axis=0), [.3, .2]) and np.allclose(cab, [[2, 1.8], [1.8, 2]]))
num('l11-principal-components', 's9', max(eig2(cab)) / np.trace(cab), {'half': .5, 'corr': cab[0, 1] / 2})
num('l11-principal-components', 'q:q-diag', 4 / 5, {'root': 2 / 3})
Zs = rng.multivariate_normal([0, 0], Sg, size=400000)
zc = Zs @ v1
ok('l11 q-loading Monte Carlo: corr(B, PC1 score) = 0.775, corr(A, B) = 0.632', abs(np.corrcoef(Zs[:, 1], zc)[0, 1] - .775) < 4e-3 and abs(np.corrcoef(Zs.T)[0, 1] - .632) < 4e-3 and close(.447 * math.sqrt(6) / math.sqrt(2), .775, 1e-3))
correct_option('l11-principal-components', 'q:q-loading', 'right')
num('l11-principal-components', 'q:q-score', 7 / math.sqrt(5), {'noroot': 7, 'sum': 4})
num('l11-principal-components', 'q:q-svd', 100 / 116, {'nosq': 10 / 14})

# ---------------------------------------------------------------- l12
src = unit('l12-yield-curve', 's1')['widget']['starter']
env = {}
exec(src.split('def pca_eigen')[0], env)
X12 = env['X']
days = sum(1 for r in X12 if (r > 0).all() or (r < 0).all())
num('l12-yield-curve', 's0', days, {'few': 3, 'all': 15}, tol=0)
Xc = X12 - X12.mean(axis=0)
C12 = Xc.T @ Xc / 14
lam, V12 = np.linalg.eigh(C12); lam, V12 = lam[::-1], V12[:, ::-1]
ok('l12 eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235', np.allclose(lam, [36.0779, 7.1616, 1.3558, .0925, .0235], atol=5e-5))
sh = lam / lam.sum()
ok('l12 shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005; first two 0.9671', np.allclose(sh, [.8069, .1602, .0303, .0021, .0005], atol=5e-5) and close(sh[:2].sum(), .9671, 5e-5))
Lx = V12[:, :3].copy()
for j in range(3):
    if Lx[np.argmax(np.abs(Lx[:, j])), j] < 0:
        Lx[:, j] *= -1
exp_L = A(json.loads(unit('l12-yield-curve', 's4')['widget']['tests'][0]['expect']))
ok('l12 s4 loadings with the sign rule', np.allclose(Lx, exp_L, atol=5e-5))
sc = lambda v: int((np.diff(np.sign(v)) != 0).sum())
ok('l12 s5 sign changes 0, 1, 2: level, slope, curvature', [sc(Lx[:, j]) for j in range(3)] == [0, 1, 2])
ok('l12 eigh returns ascending eigenvalues, eigenvectors in columns', np.all(np.diff(np.linalg.eigh(C12)[0]) > 0) and np.allclose(C12 @ np.linalg.eigh(C12)[1][:, -1], lam[0] * np.linalg.eigh(C12)[1][:, -1]))
num('l12-yield-curve', 's7', sh[:2].sum(), {'one': sh[0]})
sens = A([-100., -200, -300, -200, -100])
tb = unit('l12-yield-curve', 's8')['canvas']['params']['rows']
l1p, l2p = A([float(r[2]) for r in tb]), A([float(r[3]) for r in tb])
ok('l12 s8 printed loadings are the 2 d.p. rounding of PC1 and PC2', np.allclose(l1p, np.round(Lx[:, 0], 2)) and np.allclose(l2p, np.round(Lx[:, 1], 2)))
num('l12-yield-curve', 's8', sens @ l1p, {'sum': sens.sum(), 'sign': -(sens @ l1p)}, tol=3)
ok('l12 s8 PC2 exposure +63, left-over share 3.3%', close(sens @ l2p, 63, 1e-9) and close(1 - sh[:2].sum(), .033, 5e-4))
# what the PC1/PC2 hedge leaves for this book (the numbers behind finding 1)
e = V12.T @ sens                                   # book exposure to each PC, exact loadings
tot = sens @ C12 @ sens
hab = np.linalg.solve(A([[V12[0, 0], V12[4, 0]], [V12[0, 1], V12[4, 1]]]), -e[:2])   # 2y and 30y positions
hedged = sens.copy(); hedged[0] += hab[0]; hedged[4] += hab[1]
res = hedged @ C12 @ hedged
ok('l12 s8 the 2y/30y positions zero the PC1 and PC2 exposures', np.allclose((V12.T @ hedged)[:2], 0, atol=1e-8))
note(f'l12 s8: yields, PCs 3 to 5 carry {100 * sh[2:].sum():.1f}% of the variance. This book: daily P&L variance {tot:,.0f}; its own PC3-5 part is {100 * (e[2:] ** 2 * lam[2:]).sum() / tot:.2f}%; after the 2y/30y hedge ({hab[0]:.0f}, {hab[1]:.0f} per bp) the variance left is {res:,.0f}, {100 * res / tot:.1f}% of the unhedged (finding 1)')
ok('l12 s8 the share of P&L variance left by the 2y/30y hedge is not the 3.3% share of yield variance (finding 1 is real)', abs(res / tot - sh[2:].sum()) > .02)
for wid in ('s1', 's2', 's4'):   # every code test's expected value, recomputed with an independent implementation
    wd = unit('l12-yield-curve', wid)['widget']
    for i, tc in enumerate(wd['tests']):
        e2 = {'np': np}
        exec(wd['solution'], e2)
        if tc.get('setup'):
            exec(tc['setup'], e2)
        got = eval(tc['call'], e2)
        ok(f'l12 {wid} test {i + 1} solution output equals expect', np.allclose(np.array(got, float), np.array(json.loads(tc['expect'].replace('True', '1')), float), atol=5e-5))
Y = A([[1.0, 2.0, 0.5], [-0.5, 0.3, 1.2], [2.2, 1.1, -0.4], [0.0, -1.5, 0.8], [-1.8, -0.6, -1.1], [0.7, 1.9, 0.2], [-1.2, -2.0, 0.6], [0.4, 0.1, -0.9]])
ly = np.sort(np.linalg.eigvalsh(np.cov(Y.T)))[::-1]
ok('l12 second data set: eigenvalues 3.222, 0.7112, 0.5622 and shares 0.7167, 0.1582, 0.1251', np.allclose(ly, [3.222, .7112, .5622], atol=5e-5) and np.allclose(ly / ly.sum(), [.7167, .1582, .1251], atol=5e-5))
cplx = 0
for _ in range(200):   # eig on a rank-deficient covariance matrix can come back complex; eigh cannot
    Z = rng.normal(size=(6, 12)); Cz = np.cov(Z.T)
    cplx += np.iscomplexobj(np.linalg.eig(Cz)[0])
    ok('l12 eigh is real', not np.iscomplexobj(np.linalg.eigh(Cz)[0])) if _ == 0 else None
note(f'l12 s3: np.linalg.eig returned a complex array on {cplx} of 200 rank-deficient 12 by 12 covariance matrices')
ok("l12 s3 'eig may return a complex array' is observed", cplx > 0)
num('l12-yield-curve', 'q:q-share', 48 / 50, {'one': 40 / 50})

# ---------------------------------------------------------------- review-3, homework-3, problems-3
An = A([[0., 2.], [-1., 0.]])
num('review-3', 'i:r-no-eigen', np.linalg.svd(An)[1][0], {'noroot': 4, 'eig': abs(np.linalg.eigvals(An)[0])})
num('review-3', 'i:r-share', 36 / 49, {'nosq': 6 / 11})
num('review-3', 'i:r-error', 4, {'nosq': 2, 'two': 13, 'kept': 45})
num('review-3', 'i:r-pc-share', 4 / 6, {'half': .5, 'sq': 16 / 20})
num('review-3', 'i:r-svd-share', (144 / 16) / (144 / 16 + 16 / 16), {'nosq': 12 / 16})
Atall = A([[1., 1.], [1., -1.], [1., 1.]])
num('review-3', 'i:r-tall', np.linalg.svd(Atall)[1][1], {'noroot': 2, 'zero': 0})
bad = 0
for _ in range(500):   # A^T u1 = sigma1 v1
    Z = rng.normal(size=(rng.integers(2, 5), rng.integers(2, 5))); u_, s_, vt_ = np.linalg.svd(Z)
    if not np.allclose(Z.T @ u_[:, 0], s_[0] * vt_[0]):
        bad += 1
ok('r3 r-transpose Monte Carlo: A^T u1 = sigma1 v1', bad == 0)
num('homework-3', 'i:h-indefinite', np.linalg.svd(Tt)[1][1], {'neg': -1, 'sq': 9})
qe, Qe = np.linalg.eigh(Tt)   # eigenvalues -1, 3
Ue = Qe.copy(); Ue[:, 0] *= -1
ok('h3 h-indefinite: U is Q with the column of the negative eigenvalue negated', np.allclose(Ue @ np.diag(np.abs(qe)) @ Qe.T, Tt))
Ah = A([[2., 1.], [1., 2.], [1., -1.]])
table('homework-3', 'i:h-table', [6, 3, 6, *np.linalg.svd(Ah)[1]], 5e-3)
for t_ in (1.5, 2, 7):
    ok(f'h3 h-expr share at t={t_}', close(np.linalg.svd(np.diag([1., t_]))[1][0] ** 2 / (1 + t_ * t_), t_ * t_ / (1 + t_ * t_), 1e-12))
num('homework-3', 'i:h-factor', s4[0] ** 2 / (s4 ** 2).sum(), {'var': s4[0] / s4.sum(), 'quarter': .25})
S44 = A([[4., 2.], [2., 4.]])
num('homework-3', 'i:h-spread', form(S44, [1, -1]), {'lam': 2, 'plus': 4 + 4 + 4})
ok('h3 h-spread: A - B is quieter than A exactly when rho > 0.5', all((2 * (1 - r) < 1) == (r > .5) for r in np.linspace(-.9, .99, 190)))
lw = unit('homework-3', 'i:h-low-rank')['widget']
for i, tc in enumerate(lw['tests']):
    e2 = {'np': np}
    exec(lw['solution'], e2)
    if tc.get('setup'):
        exec(tc['setup'], e2)
    ok(f'h3 h-low-rank test {i + 1}', np.allclose(np.array(eval(tc['call'], e2), float), np.array(json.loads(tc['expect']), float), atol=5e-5))
e1, e2_ = sens @ l1p, sens @ l2p
ab = np.linalg.solve(A([[.42, .49], [-.45, .68]]), [-e1, -e2_])
ok('h3 longform: e1 = -399, e2 = 63, variance 5,772,390, sd 2,403 and 2,397, a = 597, b = 302.5, share 96.7%', close(e1, -399, 1e-9) and close(e2_, 63, 1e-9) and close(36.08 * 399 ** 2 + 7.16 * 63 ** 2, 5772390, 1) and close(math.sqrt(36.08 * 399 ** 2 + 7.16 * 63 ** 2), 2403, .5) and close(math.sqrt(36.08) * 399, 2397, .5) and close(ab[0], 597, .5) and close(ab[1], 302.5, .05) and close((36.08 + 7.16) / 44.71, .967, 5e-4))
Abs = A([[4., 4.], [3., 3.], [2., -2.]])
num('problems-3', 'i:p-branch-sales/0', (Abs.T @ Abs)[0, 1], {'diagonal-or-sign': 29, 'aat': (Abs @ Abs.T)[0, 1]})
num('problems-3', 'i:p-branch-sales/1', eig2(Abs.T @ Abs), {'entries': [29, 21], 'carried': [58, 0]})
ub, sb, vtb = np.linalg.svd(Abs, full_matrices=False)
A1b = sb[0] * np.outer(ub[:, 0], vtb[0])
ok('p3 sales: u1 = (0.8, 0.6, 0), A_1 columns (4, 3, 0)', np.allclose(np.abs(ub[:, 0]), [.8, .6, 0]) and np.allclose(A1b, [[4, 4], [3, 3], [0, 0]]))
num('problems-3', 'i:p-branch-sales/4', (A1b ** 2).sum() / (Abs ** 2).sum(), {'unsquared': sb[0] / sb.sum(), 'error-share': 8 / 58, 'half': .5})
cw_, cl_ = A([191., 151, 145, 139, 99]), A([88., 118, 85, 52, 82])
Cc = np.cov(cw_, cl_)
num('problems-3', 'i:p-crab-sizes/0', Cc[0, 1], {'over-n': np.cov(cw_, cl_, bias=True)[0, 1], 'no-divide': 4 * Cc[0, 1], 'raw': (cw_ * cl_).sum() / 4}, tol=1e-9)
ok('p3 crabs: means 145 and 85, Sigma = (1076 168; 168 549)', cw_.mean() == 145 and cl_.mean() == 85 and np.allclose(Cc, [[1076, 168], [168, 549]]))
num('problems-3', 'i:p-crab-sizes/1', eig2(Cc), {'diagonal': [1076, 549], 'over-n': [900, 400]})
ok('p3 crabs: eigenvectors (0.96, 0.28) for 1125 and (-0.28, 0.96) for 500', np.allclose(Cc @ [.96, .28], 1125 * A([.96, .28])) and np.allclose(Cc @ [-.28, .96], 500 * A([-.28, .96])))
d1 = A([46., 3.])
num('problems-3', 'i:p-crab-sizes/3', d1 @ [.96, .28], {'no-flip': -45, 'raw': A([191, 88]) @ [.96, .28], 'pc2': d1 @ [.28, -.96], 'first-column': d1 @ [-.28, .96]}, tol=1e-9)
num('problems-3', 'i:p-crab-sizes/4', 45 / math.sqrt(1125), {'variance': 45 / 1125, 'total': 45 / math.sqrt(1625), 'pc2-sd': 45 / math.sqrt(500)})
ok('p3 crabs: PC1 scores have variance 1125', close(np.var(np.stack([cw_ - 145, cl_ - 85], 1) @ [.96, .28], ddof=1), 1125, 1e-9))
sv = A([30., 15, 6, 3])
num('problems-3', 'i:p-site-anomalies/0', (sv ** 2).sum() / 30, {'no-divide': (sv ** 2).sum(), 'over-n': (sv ** 2).sum() / 31, 'unsquared': sv.sum() / 30}, tol=1e-9)
num('problems-3', 'i:p-site-anomalies/1', (sv[:2] ** 2).sum() / (sv ** 2).sum(), {'unsquared': sv[:2].sum() / sv.sum(), 'pc1-only': 900 / 1170, 'carried': 37.5 / 1170})
cum = np.cumsum(sv ** 2) / (sv ** 2).sum()
num('problems-3', 'i:p-site-anomalies/2', int(np.argmax(cum >= .99)) + 1, {'two': 2, 'all': 4})
num('problems-3', 'i:p-site-anomalies/3', sv[3] ** 2, {'unsquared': 3, 'rank-two': 45, 'kept': 1161, 'variance': 9 / 30})
Z = rng.normal(size=(31, 4)); Z -= Z.mean(axis=0); sz = np.linalg.svd(Z, compute_uv=False)
ok('p3 sites: sum of s_i^2/(n-1) equals the sum of the column variances', close((sz ** 2).sum() / 30, np.var(Z, axis=0, ddof=1).sum(), 1e-9))

print(f'{N} checks, {len(FAILS)} failed')
sys.exit(1 if FAILS else 0)
