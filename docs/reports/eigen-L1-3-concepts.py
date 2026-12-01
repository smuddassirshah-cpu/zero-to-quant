#!/usr/bin/env python3
"""Concept audit, eigen levels 1 to 3 (audit session 14, round 1): every empirical claim and every recomputed key, slip and figure.

Run from anywhere with the venv Python (NumPy). Each check recomputes a value from the mistake or method the content names and
compares it with the value stored in the content file. The script exits 0 only if every check passes. A check that fails because
the content is wrong stays failing: each is a finding in docs/reviews/audit-eigen-1-3.md (the finding number is in its label).
"""
import ast, json, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'eigen')
_cache = {}
def doc(f):
    if f not in _cache:
        _cache[f] = json.load(open(os.path.join(DIR, f + '.json')))
    return _cache[f]
def ex(v):
    """an `expect` field is stored as Python source text"""
    return ast.literal_eval(v) if isinstance(v, str) else v
def g(f, path):
    o = doc(f)
    for part in re.findall(r'[^.\[\]]+', path):
        o = o[int(part)] if isinstance(o, list) else o[part]
    return ex(o) if path.endswith('expect') else o
FAILS, N = [], [0]
def ok(label, cond):
    N[0] += 1
    if not cond:
        FAILS.append(label); print('FAIL', label)
def K(f, path, value, tol=1e-9):
    """content value at path equals the recomputed value"""
    got = g(f, path)
    try: good = abs(float(got) - float(value)) <= tol
    except Exception: good = False
    N[0] += 1
    if not good:
        FAILS.append(f'{f}#{path}: content {got}, recomputed {value}'); print('FAIL', FAILS[-1])
def has(f, path, *subs):
    s = g(f, path); s = s if isinstance(s, str) else json.dumps(s)
    for sub in subs:
        ok(f'{f}#{path} contains "{sub}"', sub in s)
A = np.array
ev = lambda M: np.sort(np.linalg.eigvals(A(M, float)).real)
evh = lambda M: np.linalg.eigvalsh(A(M, float))
sv = lambda M: np.linalg.svd(A(M, float), compute_uv=False)
par = lambda u, v: abs(u[0] * v[1] - u[1] * v[0]) < 1e-9
rng = np.random.default_rng(14)

# ============================== LEVEL 1 ==============================
L = 'l1-directions-that-stay'
A1 = A([[2, 1], [1, 2]])
ok('l1 s0 (1,1),(1,-1) eigen-directions, (1,0),(1,2) not', par(A1 @ [1, 1], [1, 1]) and par(A1 @ [1, -1], [1, -1]) and not par(A1 @ [1, 0], [1, 0]) and not par(A1 @ [1, 2], [1, 2]))
ok('l1 s0 images (2,1) and (4,5)', list(A1 @ [1, 0]) == [2, 1] and list(A1 @ [1, 2]) == [4, 5])
K(L, 'screens[1].widget.answer', (A1 @ [1, -1])[0] / 1)
ok('l1 s2 a,b,c on eigen-lines; d,e not', all(par(A1 @ v, v) for v in ([2, 2], [-1.5, -1.5], [-2, 2])) and not par(A1 @ [3, 0], [3, 0]) and not par(A1 @ A([.5, -2.5]), [.5, -2.5]))
ok('l1 s2 Ab=(-4.5,-4.5), Ad=(6,3), Ae=(-1.5,-4.5)', np.allclose(A1 @ [-1.5, -1.5], [-4.5, -4.5]) and np.allclose(A1 @ [3, 0], [6, 3]) and np.allclose(A1 @ A([.5, -2.5]), [-1.5, -4.5]))
B1 = A([[1, 2], [2, 1]])
K(L, 'screens[3].widget.answer', (B1 @ [1, -1])[0])
ok('l1 s4 quarter turn has no real eigenvalue', np.all(np.abs(np.linalg.eigvals(A([[0, -1], [1, 0]])).imag) > 0.5))
T1 = A([[4, 1], [2, 3]])
ok('l1 s5 Tq=2q; Tp, Tr turn; |Tp|/|p| largest', np.allclose(T1 @ [1, -2], [2, -4]) and not par(T1 @ [1, 0], [1, 0]) and not par(T1 @ [0, 1], [0, 1]) and np.linalg.norm(T1 @ [1, 0]) > max(np.linalg.norm(T1 @ [1, -2]) / math.sqrt(5), np.linalg.norm(T1 @ [0, 1])))
M1 = A([[.8, .3], [.2, .7]])
ok('l1 s8 target (0.6,0.4) fixed', np.allclose(M1 @ g(L, 'screens[8].widget.points[0].target'), [.6, .4]))
ok('l1 s8 slips: (0.3,0.2),(0.9,0.6) fixed; (0.4,0.6)->(0.5,0.5); (0.5,0.5)->(0.55,0.45)', np.allclose(M1 @ [.3, .2], [.3, .2]) and np.allclose(M1 @ [.9, .6], [.9, .6]) and np.allclose(M1 @ [.4, .6], [.5, .5]) and np.allclose(M1 @ [.5, .5], [.55, .45]))
ok('l1 quiz shear one direction', np.linalg.matrix_rank(A([[1, 1], [0, 1]]) - np.eye(2)) == 1)
K(L, 'quiz[1].widget.answer', -2); K(L, 'quiz[3].widget.answer', (A([[1, 2], [0, 3]]) @ [1, 1])[0])
K(L, 'quiz[3].widget.wrong[1].value', np.linalg.norm([3, 3]), 0.01)
# finding 9: the summary says a rotation by 90 degrees has no eigen-direction, without "real"
ok('F9 l1 summary.ideas[2]: "A rotation by 90° has none" keeps the word real', 'no real' in g(L, 'summary.ideas[2]'))

L = 'l2-characteristic'
ok('l2 s0 det(A-lam I)=0 at 1 and 3; -1 at 2; 3 at 0', all(abs(np.linalg.det(A1 - l * np.eye(2)) - d) < 1e-9 for l, d in ((1, 0), (3, 0), (2, -1), (0, 3))))
for r, lam in enumerate((2, 3, 4, 5)):
    K(L, f'screens[1].widget.rows[{r + 1}][1].answer', np.linalg.det(T1 - lam * np.eye(2)), 1e-9)
ok('l2 s1 row lam=1 is 4', abs(np.linalg.det(T1 - np.eye(2)) - 4) < 1e-9)
e = ev([[6, 2], [2, 3]]); K(L, 'screens[2].widget.rows[0][1].answer', e[0], 1e-9); K(L, 'screens[2].widget.rows[1][1].answer', e[1], 1e-9)
ok('l2 s3 eigenvectors (1,1) for 5 and (1,-2) for 2', np.allclose(T1 @ [1, 1], [5, 5]) and np.allclose(T1 @ [1, -2], [2, -4]))
K(L, 'screens[3].widget.rows[0][2].answer', 1); K(L, 'screens[3].widget.rows[1][2].answer', -2)
K(L, 'screens[4].widget.rows[0][1].answer', 2 - np.linalg.matrix_rank(A([[2, 1], [0, 2]]) - 2 * np.eye(2)))
K(L, 'screens[4].widget.rows[1][1].answer', 2 - np.linalg.matrix_rank(np.zeros((2, 2))))
ok('l2 s5 eigenvalues 4 and -1; det -4', np.allclose(ev([[1, 2], [3, 2]]), [-1, 4]))
# finding 6: "Only a triangular matrix shows its eigenvalues there" and "That shortcut needs zeros below the diagonal"
C3 = A([[1, 0, 1], [1, 2, 0], [0, 0, 3]])
# fix pass: the original F6 checks asserted the false claims themselves, so no content could make them pass; they now check
# that the content no longer makes the claim, and keep the counterexamples as true identities
ok('F6 l2 s5 options[2].why / fluency families[1].wrong[0].line: no "Only a triangular matrix" (3 by 3 counterexample [[1,0,1],[1,2,0],[0,0,3]] has eigenvalues 1, 2, 3)',
   np.allclose(ev(C3), [1, 2, 3]) and np.any(np.triu(C3, 1)) and np.any(np.tril(C3, -1))
   and 'Only' not in g(L, 'screens[5].widget.options[2].why') and 'Only' not in g('fluency-l2-characteristic', 'families[1].wrong[0].line'))
ok('F6 l2 s5 feedback.byKey.diag: no "needs zeros below the diagonal" ([[1,0],[3,2]] has a 3 below and eigenvalues 1, 2)', np.allclose(ev([[1, 0], [3, 2]]), [1, 2]) and 'below' not in g(L, 'screens[5].feedback.byKey.diag'))
ok('l2 s6 trace 6 det 8 -> 2,4', np.allclose(np.roots([1, -6, 8]), [4, 2]))
S2 = A([[5, 2], [2, 2]]); e = evh(S2)
K(L, 'screens[8].widget.rows[0][1].answer', e[1], 1e-9); K(L, 'screens[8].widget.rows[1][1].answer', e[0], 1e-9); K(L, 'screens[8].widget.rows[2][1].answer', 1)
ok('l2 s8 Sigma(2,1)=(12,6), Sigma(1,-2)=(1,-2)', np.allclose(S2 @ [2, 1], [12, 6]) and np.allclose(S2 @ [1, -2], [1, -2]))
# finding 7: "the mixes with the most and the least variance" needs unit length (the variance of 2w is four times that of w)
w = A([2, 1]) / math.sqrt(5)
ok('F7 l2 s8 prose: eigenvectors are the mixes with the most and least variance, stated with the unit-length condition', 'length 1' in g(L, 'screens[8].prose') or 'unit' in g(L, 'screens[8].prose'))
ok('l2 s8 (support) among unit mixes the top eigenvector has variance 6, the largest', abs(w @ S2 @ w - 6) < 1e-9 and all((lambda d: d @ S2 @ d <= 6 + 1e-9)(A([math.cos(t), math.sin(t)])) for t in np.linspace(0, math.pi, 721)))
ok('l2 quiz', np.allclose(ev([[3, 5], [0, -1]]), [-1, 3]) and np.allclose(ev([[7, -2], [4, 1]]), [3, 5]) and np.allclose(A([[7, -2], [4, 1]]) @ [1, 2], [3, 6]))
K(L, 'quiz[1].widget.answer', 5); K(L, 'quiz[1].widget.wrong[0].value', 15); K(L, 'quiz[1].widget.wrong[1].value', 8); K(L, 'quiz[3].widget.answer', 2 * -3); K(L, 'quiz[3].widget.wrong[0].value', 2 - 3)
ok('l2 quiz[2] option whys: (A-3I)(2,1)=(6,6), A(1,1)=(5,5), (A-3I)(4,-2)=(20,20)', np.allclose((A([[7, -2], [4, 1]]) - 3 * np.eye(2)) @ [2, 1], [6, 6]) and np.allclose(A([[7, -2], [4, 1]]) @ [1, 1], [5, 5]) and np.allclose((A([[7, -2], [4, 1]]) - 3 * np.eye(2)) @ [4, -2], [20, 20]))

L = 'l3-eigenbasis'
ok('l3 s0 Au=(7,5); slips (9,3)=3u, (6,1) grid steps, (5,-1)=2x1+3x2', np.allclose(A1 @ [3, 1], g(L, 'screens[0].widget.points[0].target')) and np.allclose(2 * A([1, 1]) + 3 * A([1, -1]), [5, -1]))
X = A([[1, 1], [1, -1]]); Xi = np.linalg.inv(X)
for (r, c) in ((0, 1), (0, 2), (1, 1), (1, 2)):
    K(L, f'screens[2].widget.rows[{r}][{c}].answer', Xi[r, c - 1], 1e-9)
A2 = A1 @ A1; K(L, 'screens[3].widget.rows[0][1].answer', A2[0, 0]); K(L, 'screens[3].widget.rows[1][1].answer', A2[0, 1])
A10 = np.linalg.matrix_power(A1, 10); K(L, 'screens[4].widget.rows[0][1].answer', A10[0, 0]); K(L, 'screens[4].widget.rows[1][1].answer', A10[0, 1])
ok('l3 s4 3^10=59049 and nine products', 3 ** 10 == 59049)
X6 = A([[1, 1], [1, -2]])
ok('l3 s6 X diag(5,2) X^-1 = A; swapped -> [[3,-1],[-2,4]]; X^-1 L X = A^T', np.allclose(X6 @ np.diag([5, 2]) @ np.linalg.inv(X6), T1) and np.allclose(X6 @ np.diag([2, 5]) @ np.linalg.inv(X6), [[3, -1], [-2, 4]]) and np.allclose(np.linalg.inv(X6) @ np.diag([5, 2]) @ X6, T1.T))
P = A([[.95, .1], [.05, .9]]); P10 = np.linalg.matrix_power(P, 10)
K(L, 'screens[9].widget.answer', P10[1, 0], 1e-4)
ok('l3 s9 eigenpairs and 0.85^10', np.allclose(P @ [2, 1], [2, 1]) and np.allclose(P @ [1, -1], [.85, -.85]) and abs(.85 ** 10 - .1969) < 5e-5 and abs((1 - .85 ** 10) / 3 - P10[1, 0]) < 1e-12)
for i, v in enumerate((10 * .05, 1 - .95 ** 10, 1 / 3, .05)):
    K(L, f'screens[9].widget.wrong[{i}].value', v, 1e-4)
A3 = np.linalg.matrix_power(A([[3, 1], [1, 3]]), 3)
K(L, 'quiz[2].widget.answer', A3[0, 0]); K(L, 'quiz[2].widget.wrong[0].value', 27); K(L, 'quiz[2].widget.wrong[1].value', 64 + 8); K(L, 'quiz[2].widget.wrong[2].value', 6 ** 3)
# empirical: distinct eigenvalues give independent eigenvectors (homework-1 items[3]); 2000 random matrices
bad = 0
for _ in range(2000):
    Mr = rng.integers(-5, 6, (2, 2)).astype(float); w_, V_ = np.linalg.eig(Mr)
    if abs(w_[0] - w_[1]) > 1e-6 and abs(np.linalg.det(V_)) < 1e-9: bad += 1
ok('homework-1 items[3] (simulation): distinct eigenvalues always give an invertible X', bad == 0)

L = 'l4-where-it-settles'
M4 = A([[.9, .2], [.1, .8]])
ok('l4 s0 every start settles at (2/3,1/3)', all(np.allclose(np.linalg.matrix_power(M4, 200) @ [a, 1 - a], [2 / 3, 1 / 3]) for a in np.linspace(0, 1, 11)))
ok('l4 s1 option whys', np.allclose((M4 - np.eye(2)) @ [1, 2], [.3, -.3]) and np.allclose((M4 - np.eye(2)) @ [1, -1], [-.3, .3]) and np.allclose((M4 - np.eye(2)) @ [1, 1], [.1, -.1]) and np.allclose(M4 @ [1, -1], [.7, -.7]))
K(L, 'screens[2].widget.rows[0][1].answer', 2 / 3, 1e-4); K(L, 'screens[2].widget.rows[1][1].answer', 1 / 3, 1e-4)
gap = lambda k: (np.linalg.matrix_power(M4, k) @ [1, 0])[0] - 2 / 3
K(L, 'screens[3].widget.answer', next(k for k in range(100) if gap(k) < .01))
ok('l4 s3 gaps 0.0135 at 9 and 0.0094 at 10', abs(gap(9) - .0135) < 5e-5 and abs(gap(10) - .0094) < 5e-5)
K(L, 'screens[3].widget.wrong[1].value', next(k for k in range(100) if .7 ** k < .01)); K(L, 'screens[3].widget.wrong[2].value', next(k for k in range(100) if 1 / 3 - .1 * k < .01))
ok('l4 s4 swap matrix eigenvalues 1,-1', np.allclose(ev([[0, 1], [1, 0]]), [-1, 1]))
M5 = A([[.8, .6], [.2, .4]]); w_, V_ = np.linalg.eig(M5); v = np.abs(V_[:, np.argmax(w_)])
ok('l4 s5 library vector (0.949,0.316), sum 1.265, share 0.75, other eigenvalue 0.2', np.allclose(v, [.949, .316], atol=6e-4) and abs(v.sum() - 1.265) < 6e-4 and abs(v[0] / v.sum() - .75) < 1e-9 and abs(min(w_) - .2) < 1e-9)
M8 = A([[.95, .1, 0], [.05, .85, .15], [0, .05, .85]]); w_, V_ = np.linalg.eig(M8); s = V_[:, np.argmax(w_.real)].real; s = s / s.sum()
for r in range(3): K(L, f'screens[8].widget.rows[{r}][1].answer', s[r], 1e-9)
K(L, 'screens[8].widget.rows[3][1].answer', 500 * s[2], 1e-6)
ok('l4 s8 other eigenvalues 0.9 and 0.75', np.allclose(np.sort(w_.real), [.75, .9, 1]))
Mq = A([[.7, .4], [.3, .6]])
K(L, 'quiz[0].widget.answer', 4 / 7, 1e-4); K(L, 'quiz[0].widget.wrong[0].value', 4 / 5); K(L, 'quiz[1].widget.answer', ev(Mq)[0], 1e-9); K(L, 'quiz[2].widget.answer', 5 / 10); K(L, 'quiz[2].widget.wrong[1].value', 1 / 3, 1e-4)
ok('l4 quiz[0] half slip M(0.5,0.5)=(0.55,0.45)', np.allclose(Mq @ [.5, .5], [.55, .45]))
# empirical: every column-stochastic matrix has eigenvalue 1 (s7), and x2 sums to 0 (s6); 2000 random Markov matrices
bad = 0
for _ in range(2000):
    Mr = rng.random((3, 3)); Mr /= Mr.sum(axis=0); w_, V_ = np.linalg.eig(Mr)
    if abs(max(w_.real) - 1) > 1e-9: bad += 1
    for i in range(3):
        if abs(w_[i] - 1) > 1e-6 and abs(V_[:, i].sum()) > 1e-8: bad += 1
ok('l4 s6, s7 (simulation): Markov matrices have eigenvalue 1 and the other eigenvectors sum to 0', bad == 0)
# finding 8: summary lines stated without their condition
G = A([[1.0, .1], [.05, .95]])
# fix pass: the original F8 checks asserted the false claims themselves; they now check the condition is in the content
ok('F8 l4 summary.ideas[0]: no unconditioned "keeps" (G of homework-1 grows its top part by 1.05 a step)', abs(np.linalg.norm(np.linalg.matrix_power(G, 10) @ [2, 1]) / np.linalg.norm([2, 1]) - 1.05 ** 10) < 1e-9
   and 'keeps' not in g(L, 'summary.ideas[0]') and 'Markov' in g(L, 'summary.ideas[0]'))
ok('F8 l4 summary.trap / ideas[1]: "the start does not change the limit" carries |lambda| < 1 (the identity is Markov and every start is its own limit)', not np.allclose(np.eye(2) @ [1, 0], np.eye(2) @ [0, 1])
   and '|\\lambda| < 1' in g(L, 'summary.trap') and 'whatever the start' not in g(L, 'summary.ideas[1]'))

L = 'review-1'
Ar = A([[3, 2], [1, 4]]); ok('review-1 i0', np.allclose(Ar @ [2, -1], [4, -2]) and np.allclose(ev(Ar), [2, 5]))
e = ev([[1, 4], [2, 3]]); K(L, 'items[1].widget.rows[0][1].answer', e[0], 1e-9); K(L, 'items[1].widget.rows[1][1].answer', e[1], 1e-9)
ok('review-1 i2 whys', np.allclose(A([[1, 4], [2, 3]]) @ [2, -1], [-2, 1]) and (-4) * (-4) + 4 * 4 == 32 and np.allclose(A([[1, 4], [2, 3]]) @ [1, 5], [21, 17]))
Ad = X @ np.diag([4, 2]) @ Xi; K(L, 'items[3].widget.rows[0][1].answer', Ad[0, 0], 1e-9); K(L, 'items[3].widget.rows[1][1].answer', Ad[0, 1], 1e-9)
A5 = np.linalg.matrix_power(A([[3, 1], [1, 3]]), 5); K(L, 'items[4].widget.answer', A5[0, 1]); K(L, 'items[4].widget.wrong[0].value', A5[0, 0]); K(L, 'items[4].widget.wrong[1].value', 1 ** 5); K(L, 'items[4].widget.wrong[2].value', 1024 - 32)
# finding 4: A^5 by direct multiplication takes four matrix products, not five (lesson 3 counts nine for A^10)
ok('F4 review-1 items[4].explain: "Five direct multiplications" (A^5 = A.A.A.A.A is four products)', 'Four direct' in g(L, 'items[4].explain.text'))
K(L, 'items[6].widget.answer', -1)
Mr = A([[.6, .2], [.4, .8]]); K(L, 'items[7].widget.answer', 2 / 3, 1e-4); ok('review-1 i7 half slip', np.allclose(Mr @ [.5, .5], [.4, .6]))
K(L, 'items[8].widget.answer', ev(Mr)[0] ** 3, 1e-9); K(L, 'items[8].widget.wrong[1].value', 3 * .4, 1e-9); K(L, 'items[8].widget.wrong[2].value', .6 ** 3, 1e-9)

L = 'homework-1'
Ah = A([[5, -2], [1, 2]]); e = ev(Ah)
K(L, 'items[0].widget.rows[0][1].answer', e[1], 1e-9); K(L, 'items[0].widget.rows[2][1].answer', e[0], 1e-9)
ok('homework-1 i0 eigenvectors (2,1) and (1,1)', np.allclose(Ah @ [2, 1], [8, 4]) and np.allclose(Ah @ [1, 1], [3, 3]))
At = A([[2, 1, 0], [0, 3, 1], [0, 0, -1]]); ok('homework-1 i1', np.allclose(ev(At), [-1, 2, 3]) and np.allclose(At @ [1, 1, 0], [3, 3, 0]) and abs(np.linalg.det(At) + 6) < 1e-9)
ok('homework-1 i2 x^2-5x+4', np.allclose(np.poly(A([[3, 1], [2, 2]])), [1, -5, 4]))
ok('homework-1 i4 formula at n=1,2,3 and A^2 top row (18,7)', all(abs((2 * 5 ** n + 2 ** n) / 3 - np.linalg.matrix_power(T1, n)[0, 0]) < 1e-9 for n in (1, 2, 3, 6)) and list(T1 @ T1)[0].tolist() == [18, 7])
x10 = np.linalg.matrix_power(G, 10) @ [100, 100]
K(L, 'items[5].widget.rows[0][1].answer', max(ev(G)), 1e-9); K(L, 'items[5].widget.rows[1][1].answer', 2 / 3, 1e-4); K(L, 'items[5].widget.rows[2][1].answer', x10[0], 0.006)
M6 = A([[.9, .15, 0], [.1, .8, .1], [0, .05, .9]]); w_, V_ = np.linalg.eig(M6); s = V_[:, np.argmax(w_.real)].real; s /= s.sum()
K(L, 'items[6].widget.rows[0][1].answer', s[2], 1e-4); K(L, 'items[6].widget.rows[1][1].answer', s @ [2, 1, -3], 1e-4)
ok('homework-1 i6 other eigenvalues 0.9 and 0.7', np.allclose(np.sort(w_.real), [.7, .9, 1]))
Pl = A([[.7, .2], [.3, .8]])
ok('homework-1 i8 model: eigenvalues 1, 0.5; s_k; 6 months', np.allclose(ev(Pl), [.5, 1]) and all(np.allclose(np.linalg.matrix_power(Pl, k) @ [1, 0], [.4 + .6 * .5 ** k, .6 - .6 * .5 ** k]) for k in range(8)) and next(k for k in range(50) if .6 * .5 ** k < .01) == 6 and abs(.6 * .5 ** 5 - .01875) < 1e-12)

L = 'problems-1'
Ap = A([[4, -6], [1, -1]])
K(L, 'items[0].parts[0].widget.answer', 1 * 3 - 1); K(L, 'items[0].parts[1].widget.answer', 6 - 12); K(L, 'items[0].parts[1].widget.wrong[1].value', 2 - 12); K(L, 'items[0].parts[1].widget.wrong[2].value', 4 * 3 - 12)
K(L, 'items[0].parts[2].widget.answer', ev(Ap)[0], 1e-9); K(L, 'items[0].parts[2].widget.wrong[2].value', (4 * -1 - 6) / 2)
ok('problems-1 i0 (2,1) fixed, A^4 w = (50,17), slips (8,3),(32,12),(86,29)', np.allclose(Ap @ [2, 1], [2, 1]) and np.allclose(np.linalg.matrix_power(Ap, 4) @ [5, 2], [50, 17]) and np.allclose(Ap @ [5, 2], [8, 3]) and np.allclose(8 * A([3, 1]) + 4 * A([2, 1]), [32, 12]) and np.allclose(16 * 1.8 * A([3, 1]) + .2 * A([-2, 1]), [86, 29]) and np.allclose(Ap @ [-2, 1], [-14, -3]))
t = [1, 1]
for n in range(2, 12): t.append(t[-1] + 6 * t[-2])
K(L, 'items[1].parts[3].widget.answer', t[10]); K(L, 'items[1].parts[3].widget.wrong[0].value', .6 * 3 ** 10 - .4 * 2 ** 10, 1e-6); K(L, 'items[1].parts[3].widget.wrong[1].value', t[11]); K(L, 'items[1].parts[3].widget.wrong[2].value', t[9]); K(L, 'items[1].parts[3].widget.wrong[3].value', .4 * 3 ** 10 + .6 * 2 ** 10, 1e-6)
ok('problems-1 i1 eigenvalues 3,-2; closed form t_n', np.allclose(ev([[1, 6], [1, 0]]), [-2, 3]) and all(abs(.6 * 3 ** n + .4 * (-2) ** n - t[n]) < 1e-6 for n in range(12)))
ok('problems-1 i1 carried slip (-3,4)', np.allclose(np.linalg.solve(A([[-3, -2], [1, 1]]), [1, 1]), [-3, 4]))
Mb = A([[.7, .15], [.3, .85]]); h = lambda k: (np.linalg.matrix_power(Mb, k) @ [600, 0])[0]
K(L, 'items[2].parts[0].widget.answer', .15 * 400 / 200); K(L, 'items[2].parts[0].widget.wrong[0].value', .15 * 200 / 400); K(L, 'items[2].parts[0].widget.wrong[1].value', .15 * 600 / 200)
K(L, 'items[2].parts[1].widget.answer', ev(Mb)[0], 1e-9); K(L, 'items[2].parts[1].widget.wrong[1].value', .7 * .85 + .15 * .3, 1e-9); K(L, 'items[2].parts[1].widget.wrong[2].value', .925 + .85 - 1, 1e-9)
K(L, 'items[2].parts[2].widget.answer', h(2), 1e-9); K(L, 'items[2].parts[2].widget.wrong[0].value', h(1), 1e-9); K(L, 'items[2].parts[2].widget.wrong[1].value', 600 * .55 ** 2, 1e-9); K(L, 'items[2].parts[2].widget.wrong[2].value', 600 - h(2), 1e-9); K(L, 'items[2].parts[2].widget.wrong[3].value', 200 + 400 * .775 ** 2, 1e-9)
K(L, 'items[2].parts[3].widget.answer', next(k for k in range(50) if h(k) < 230)); K(L, 'items[2].parts[3].widget.wrong[1].value', next(k for k in range(50) if 600 * .55 ** k < 30))
Mf = A([[0, .5, 0], [1, 0, 1], [0, .5, 0]]); Lz = (np.eye(3) + Mf) / 2
ok('problems-1 i3', np.allclose(Mf @ [.25, .5, .25], [.25, .5, .25]) and np.allclose(Mf @ [1, -2, 1], [-1, 2, -1]) and np.allclose(Lz @ [1, -2, 1], 0) and np.allclose(Lz @ [1, 0, -1], [.5, 0, -.5]) and np.allclose(Mf @ A([1, 1, 1]) / 3, [1 / 6, 2 / 3, 1 / 6]))
K(L, 'items[3].parts[4].widget.answer', (np.linalg.matrix_power(Lz, 3) @ [1, 0, 0])[0], 1e-9); K(L, 'items[3].parts[4].widget.wrong[3].value', .25 + .5, 1e-9); K(L, 'items[3].parts[4].widget.wrong[2].value', (np.linalg.matrix_power(Mf, 3) @ [1, 0, 0])[0], 1e-9)

# fluency-l2-characteristic: the three families, every draw in range
bad = 0
for l1 in range(-5, 6):
    for gp in range(1, 7):
        for t_ in range(-3, 5):
            if 0 in (l1, t_) or gp == t_: continue
            for (b, c) in ((t_, gp - t_), (gp - t_, t_)):
                Mx = A([[l1 + t_, b], [c, l1 + gp - t_]])
                if not np.allclose(ev(Mx), sorted([l1, l1 + gp])): bad += 1
for l in range(-4, 6):
    for a in range(-4, 7):
        for b in range(-4, 5):
            for n in (-2, -1, 1, 2):
                if 0 in (l, b) or l == a: continue
                gg = math.gcd(abs(l - a), abs(b)); Mx = A([[a, b], [(l - a) * n / gg, l - b * n / gg]], float)
                if not np.allclose(Mx @ [1, (l - a) / b], l * A([1, (l - a) / b])): bad += 1
ok('fluency-l2 families 1 and 2: every draw has the stated eigenvalues and eigenvector', bad == 0)

# ============================== LEVEL 2 ==============================
L = 'l5-perpendicular-eigenvectors'
Q = A([[1, -1], [1, 1]]) / math.sqrt(2); QAQ = Q.T @ A1 @ Q
for (r, c) in ((0, 1), (0, 2), (1, 1), (1, 2)): K(L, f'screens[2].widget.rows[{r}][{c}].answer', QAQ[r, c - 1], 1e-9)
# finding 3: the entrywise reciprocal W of Q; "this times Q has a 4 in the corner"
W = A([[math.sqrt(2), -math.sqrt(2)], [math.sqrt(2), math.sqrt(2)]])
# fix pass: the original asserted the false claim (a 4 in W Q); it now checks the content quotes the true product
ok('F3 l5 s3 options[1].why: W Q = Q W = [[0,-2],[2,0]], as the option reason now says', np.allclose(W @ Q, [[0, -2], [2, 0]]) and np.allclose(Q @ W, [[0, -2], [2, 0]])
   and '4 in the corner' not in g(L, 'screens[3].widget.options[1].why') and '0&-2\\\\2&0' in g(L, 'screens[3].widget.options[1].why'))
ok('l5 s3 other whys: Q^2 is a quarter turn, -Q turns by 225 degrees', np.allclose(Q @ Q, [[0, -1], [1, 0]]) and np.allclose(-Q, [[math.cos(math.radians(225)), -math.sin(math.radians(225))], [math.sin(math.radians(225)), math.cos(math.radians(225))]]))
q1, q2 = Q[:, 0], Q[:, 1]; C = 5 * np.outer(q1, q1) + np.outer(q2, q2)
for (r, c) in ((0, 1), (0, 2), (1, 1), (1, 2)): K(L, f'screens[4].widget.rows[{r}][{c}].answer', C[r, c - 1], 1e-9)
ok('l5 s5 pieces add to I', np.allclose(np.outer(q1, q1) + np.outer(q2, q2), np.eye(2)))
ok('l5 s6 B eigenvectors (1,0),(1,1) 45 degrees apart', np.allclose(A([[2, 1], [0, 3]]) @ [1, 1], [3, 3]) and abs(math.degrees(math.acos(1 / math.sqrt(2))) - 45) < 1e-9)
ok('l5 s7 [[2,2],[2,-1]]: 3 with (2,1), -2 with (1,-2); [[2,2],[0,-1]]: (1,0),(2,-3)', np.allclose(A([[2, 2], [2, -1]]) @ [2, 1], [6, 3]) and np.allclose(A([[2, 2], [2, -1]]) @ [1, -2], [-2, 4]) and np.allclose(A([[2, 2], [0, -1]]) @ [2, -3], [-2, 3]))
S9 = A([[1.1, .3], [.3, 1.9]]); ok('l5 s9', np.allclose(S9 @ [1, 3], [2, 6]) and np.allclose(S9 @ [3, -1], [3, -1]))
K(L, 'quiz[0].widget.answer', np.linalg.inv(A([[.6, -.8], [.8, .6]]))[0, 1], 1e-9); K(L, 'quiz[0].widget.wrong[1].value', 1 / -.8, 1e-9)
qa, qb = A([1, 1]) / math.sqrt(2), A([1, -1]) / math.sqrt(2); Aq = 4 * np.outer(qa, qa) + 2 * np.outer(qb, qb)
K(L, 'quiz[1].widget.answer', Aq[0, 1], 1e-9); K(L, 'quiz[1].widget.wrong[0].value', Aq[0, 0], 1e-9)
# empirical: the spectral theorem on 2000 random symmetric matrices (real eigenvalues, orthonormal eigenvectors, A = Q L Q^T)
bad = 0
for _ in range(2000):
    Mr = rng.integers(-6, 7, (3, 3)).astype(float); Mr = Mr + Mr.T; w_, V_ = np.linalg.eig(Mr)
    if np.abs(w_.imag).max() > 1e-9: bad += 1
    w2, V2 = np.linalg.eigh(Mr)
    if not np.allclose(V2.T @ V2, np.eye(3)) or not np.allclose(V2 @ np.diag(w2) @ V2.T, Mr): bad += 1
ok('l5 s7 (simulation): symmetric matrices have real eigenvalues and an orthonormal eigenbasis', bad == 0)

L = 'l6-bowls'
f6 = lambda x, y, b=1: 2 * x * x + 2 * b * x * y + 2 * y * y
K(L, 'screens[0].widget.answer', f6(1, -1)); K(L, 'screens[0].widget.wrong[0].value', f6(1, 1)); K(L, 'screens[0].widget.wrong[1].value', 2 + 2); K(L, 'screens[0].widget.wrong[2].value', 2 - 1 + 2)
ts = np.linspace(0, 2 * math.pi, 100001); vals = 2 * np.cos(ts) ** 2 + 3 * np.cos(ts) * np.sin(ts) + 2 * np.sin(ts) ** 2
K(L, 'screens[2].widget.answer', vals.min(), 1e-6); K(L, 'screens[2].widget.wrong[0].value', vals.max(), 1e-6); K(L, 'screens[2].widget.wrong[1].value', 2)
K(L, 'screens[3].widget.answer', 2 - .5 * 1); K(L, 'screens[3].widget.wrong[0].value', 2 - 1); K(L, 'screens[3].widget.wrong[1].value', evh(A1)[1], 1e-9); K(L, 'screens[3].widget.wrong[2].value', 2 + .5)
Kk = A([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
for r in range(3): K(L, f'screens[4].widget.rows[{r}][1].answer', np.linalg.det(Kk[:r + 1, :r + 1]), 1e-9)
ok('l6 s4 eigenvalues 2-sqrt2, 2, 2+sqrt2', np.allclose(evh(Kk), [2 - math.sqrt(2), 2, 2 + math.sqrt(2)]))
R = A([[1, 0], [1, 1], [0, 1]]); RtR = R.T @ R
for (r, c) in ((0, 1), (0, 2), (1, 1), (1, 2)): K(L, f'screens[5].widget.rows[{r}][{c}].answer', RtR[r, c - 1])
T6 = A([[1, 2], [2, 1]]); ok('l6 s6 value -2 at (1,-1); eigenvalues 3,-1; second pivot -3', A([1, -1]) @ T6 @ [1, -1] == -2 and np.allclose(evh(T6), [-1, 3]) and 1 - 2 * 2 == -3)
ok('l6 s7 [[3,5],[5,9]] det 2, eigenvalues 11.83 and 0.17', abs(np.linalg.det(A([[3, 5], [5, 9]])) - 2) < 1e-9 and np.allclose(evh([[3, 5], [5, 9]]), [.17, 11.83], atol=5e-3))
# empirical: for symmetric A the tests agree (pivots, leading determinants, eigenvalues); 5000 random symmetric 3 by 3
def pivots(M):
    M = M.astype(float).copy(); p = []
    for i in range(len(M)):
        if abs(M[i, i]) < 1e-12: return None
        p.append(M[i, i])
        for j in range(i + 1, len(M)): M[j] -= M[j, i] / M[i, i] * M[i]
    return p
bad = cnt = 0
for _ in range(5000):
    Mr = rng.integers(-3, 4, (3, 3)).astype(float); Mr = Mr + Mr.T + np.diag(rng.integers(0, 8, 3))
    pd = evh(Mr).min() > 1e-9; ld = all(np.linalg.det(Mr[:k, :k]) > 1e-9 for k in (1, 2, 3)); pv = pivots(Mr)
    cnt += pd
    if pd != ld or pd != (pv is not None and min(pv) > 1e-9): bad += 1
ok('l6 s7 (simulation): positive eigenvalues, pivots and leading determinants agree on symmetric matrices', bad == 0 and 200 < cnt < 4800)
# finding 2: "With >= 0 for > 0, A is positive semidefinite" fails for the determinant and pivot tests
Z = A([[0, 0], [0, -1]])
# fix pass: the original asserted the false claim; it now checks the prose limits ">= 0" to the first two tests and gives the counterexample
ok('F2 l6 s7 prose: ">= 0 for > 0" limited to the first two tests ([[0,0],[0,-1]] has leading determinants 0, 0 and is not semidefinite)',
   all(np.linalg.det(Z[:k, :k]) >= 0 for k in (1, 2)) and evh(Z).min() < 0 and 'first two tests' in g(L, 'screens[7].prose') and 'does not carry over' in g(L, 'screens[7].prose'))
ok('F2 l6 s9 and l7 quiz[1]: 2 by 2 with top-left > 0 and det 0 is semidefinite; the content now states top-left > 0',
   evh(A([[4, 6], [6, 9]])).min() > -1e-9 and evh(A([[4, 2], [2, 1]])).min() > -1e-9 and evh(A([[-4, 2], [2, -1]])).max() < 1e-9
   and g(L, 'screens[9].hints[2].text').startswith('$4 > 0$') and g(L, 'screens[9].feedback.correct').startswith('$4 > 0$')
   and '$4 > 0$' in g('l7-covariance-psd', 'quiz[1].feedback.correct'))
S6 = A([[4, 6], [6, 9]]); ok('l6 s9 S(3,-2)=0, eigenvalues 13, 0', np.allclose(S6 @ [3, -2], 0) and np.allclose(evh(S6), [0, 13]))
K(L, 'quiz[1].widget.answer', next(a for a in range(1, 20) if 2 * a - 9 > 0)); K(L, 'quiz[1].widget.wrong[1].value', next(a for a in range(1, 20) if 2 * a - 3 > 0))
K(L, 'quiz[2].widget.answer', 3 - 2 / 4 * 2); K(L, 'quiz[2].widget.wrong[1].value', np.linalg.det(A([[4, 2], [2, 3]])), 1e-9)
Rq = A([[1, 2], [2, 4]]); ok('l6 quiz[3] M=[[5,10],[10,20]], eigenvalues 25, 0', np.allclose(Rq.T @ Rq, [[5, 10], [10, 20]]) and np.allclose(evh(Rq.T @ Rq), [0, 25]))

L = 'l7-covariance-psd'
ra, rb = A([1, -1, 2, 0, 3.]), A([2, 0, 1, -1, 3.])
for r, v in enumerate(ra - rb): K(L, f'screens[0].widget.rows[{r}][3].answer', v)
var = lambda x: ((x - x.mean()) ** 2).mean()
ok('l7 s1 variance 2-3.2k+2k^2, least 0.72 at 0.8, 0.80 at 1, 3.60 at 2', all(abs(var(ra - k * rb) - (2 - 3.2 * k + 2 * k * k)) < 1e-12 for k in np.arange(0, 2.01, .1)) and abs(var(ra - .8 * rb) - .72) < 1e-12 and abs(var(ra - 2 * rb) - 3.6) < 1e-12)
D = np.c_[ra - 1, rb - 1]; Sg = D.T @ D / 5
for (r, c) in ((0, 1), (0, 2), (1, 1), (1, 2)): K(L, f'screens[2].widget.rows[{r}][{c}].answer', Sg[r, c - 1], 1e-9)
w = A([1, -1]); K(L, 'screens[3].widget.answer', w @ Sg @ w, 1e-9); K(L, 'screens[3].widget.wrong[0].value', 4 - 1.6, 1e-9); K(L, 'screens[3].widget.wrong[1].value', 4 + 3.2, 1e-9)
K(L, 'screens[4].widget.answer', evh(Sg)[0], 1e-9); K(L, 'screens[4].widget.wrong[1].value', .8 / math.sqrt(2), 1e-3); K(L, 'screens[4].widget.wrong[2].value', evh(Sg)[1], 1e-9)
R5 = A([[-1, 2, -1], [1, -2, 1.]]); K(L, 'screens[5].widget.answer', np.linalg.matrix_rank(R5.T @ R5 / 2)); ok('l7 s5 R(2,1,0)=0', np.allclose(R5 @ [2, 1, 0], 0))
ok('l7 s6 (1,-1) gets -0.4; eigenvalues 2.2, -0.2', abs(A([1, -1]) @ A([[1, 1.2], [1.2, 1]]) @ [1, -1] + .4) < 1e-12 and np.allclose(evh([[1, 1.2], [1.2, 1]]), [-.2, 2.2]))
# empirical: every sample covariance matrix is positive semidefinite and has rank at most n - 1 (s8, s9); 2000 random data sets
bad = 0
for _ in range(2000):
    n, m = rng.integers(2, 8), rng.integers(2, 8); Rr = rng.normal(size=(n, m)); Rr -= Rr.mean(axis=0); Sr = Rr.T @ Rr / n
    if evh(Sr).min() < -1e-10 or np.linalg.matrix_rank(Sr, tol=1e-9) > min(n - 1, m): bad += 1
    wr = rng.normal(size=m)
    if abs(wr @ Sr @ wr - var(Rr @ wr)) > 1e-9: bad += 1
ok('l7 s7-s9 (simulation): sample covariance is PSD, rank <= n-1, and w^T Sigma w is the variance of the portfolio series', bad == 0)
K(L, 'screens[9].widget.answer', 250 - 1); K(L, 'quiz[2].widget.answer', 3 - 1)
Sq = A([[4, -1], [-1, 1]]); w = A([.5, .5]); K(L, 'quiz[0].widget.answer', w @ Sq @ w, 1e-9); K(L, 'quiz[0].widget.wrong[0].value', .25 * 4 + .25, 1e-9); K(L, 'quiz[0].widget.wrong[1].value', .25 * 4 - .25 + .25, 1e-9)
ok('l7 quiz[1] (1,-2) on [[4,3],[3,1]] gives -4; [[4,2],[2,1]] eigenvalues 5, 0', A([1, -2]) @ A([[4, 3], [3, 1]]) @ [1, -2] == -4 and np.allclose(evh([[4, 2], [2, 1]]), [0, 5]))
p = A([2, -1, 0, 3.]); K(L, 'quiz[3].widget.answer', var(p), 1e-9); K(L, 'quiz[3].widget.wrong[0].value', (p ** 2).mean(), 1e-9); K(L, 'quiz[3].widget.wrong[1].value', ((p - 1) ** 2).sum() / 3, 1e-3)

L = 'l8-ellipses'
K(L, 'screens[0].widget.answer', 1 / math.sqrt(4)); K(L, 'screens[2].widget.answer', 1 / math.sqrt(3), 1e-3); K(L, 'screens[2].widget.wrong[1].value', 1 / 3, 1e-3); K(L, 'screens[2].widget.wrong[2].value', math.sqrt(3), 1e-3)
ok('l8 s3 eigenvalues 8 along (1,1), 2 along (1,-1)', np.allclose(A([[5, 3], [3, 5]]) @ [1, 1], [8, 8]) and np.allclose(A([[5, 3], [3, 5]]) @ [1, -1], [2, -2]))
K(L, 'screens[4].widget.answer', math.sqrt(9 / 4)); K(L, 'screens[4].widget.wrong[1].value', .5 * 9); K(L, 'screens[4].widget.wrong[2].value', 9 / 4)
ok('l8 s6 target (2,0)', g(L, 'screens[6].widget.points[0].target') == [2, 0] and abs(1 / math.sqrt(.25) - 2) < 1e-12)
K(L, 'screens[9].widget.answer', math.sqrt(3.6 / .4), 1e-9); K(L, 'screens[9].widget.wrong[0].value', 3.6 / .4, 1e-9); K(L, 'screens[9].widget.wrong[2].value', 3.6 - .4, 1e-9)
pts = A(g(L, 'screens[9].canvas.params.points')); Sc = np.cov(pts.T, bias=True)
ok('l8 s9 the 40 plotted days: sample covariance near [[2,1.6],[1.6,2]] (each entry within 0.35) and long axis within 5 degrees of (1,1)', np.abs(Sc - A([[2, 1.6], [1.6, 2]])).max() < .35 and abs(math.degrees(math.atan2(*np.linalg.eigh(Sc)[1][::-1, 1])) % 180 - 45) < 5)
# empirical: x^T Sigma^-1 x <= c holds a fixed share 1 - exp(-c/2) of a mean-zero bivariate normal, whatever Sigma (s8); 400,000 draws each
okc = True
for Sm in (A([[2, 1.6], [1.6, 2]]), A([[9, 0], [0, 1.]]), A([[5, 2], [2, 2.]])):
    xs = rng.multivariate_normal([0, 0], Sm, 400000); q = np.einsum('ij,jk,ik->i', xs, np.linalg.inv(Sm), xs)
    for c in (1, 4):
        if abs((q <= c).mean() - (1 - math.exp(-c / 2))) > .004: okc = False
ok('l8 s8 (simulation): the ellipse x^T Sigma^-1 x = c holds the share 1 - exp(-c/2) for three different Sigma', okc)
K(L, 'quiz[0].widget.answer', 1 / math.sqrt(4)); K(L, 'quiz[3].widget.answer', math.sqrt(4))

L = 'review-2'
ok('review-2 i0,i1', np.allclose(A([[6, 2], [2, 3]]) @ [1, -2], [2, -4]) and np.allclose(evh([[2, 3], [3, 5]]), [.15, 6.85], atol=5e-3))
a_, b_ = A([1, 2, 3.]), A([4, 1, 1.]); cov = lambda x, y, d=0: ((x - x.mean()) * (y - y.mean())).sum() / (len(x) - d)
K(L, 'items[2].widget.answer', cov(a_, b_), 1e-9); K(L, 'items[2].widget.wrong[0].value', cov(a_, b_, 1), 1e-9); K(L, 'items[2].widget.wrong[1].value', (a_ * b_).mean(), 1e-9)
K(L, 'items[3].widget.answer', math.sqrt(3 / evh([[5, -2], [-2, 5]])[0]), 1e-9); K(L, 'items[3].widget.wrong[0].value', math.sqrt(3 / 7), 1e-3); K(L, 'items[3].widget.wrong[1].value', 1 / math.sqrt(3), 1e-3)
qa, qb = A([3, 4]) / 5, A([-4, 3]) / 5; Cr = 10 * np.outer(qa, qa) + 5 * np.outer(qb, qb)
for (r, c) in ((0, 1), (0, 2), (1, 1), (1, 2)): K(L, f'items[4].widget.rows[{r}][{c}].answer', Cr[r, c - 1], 1e-9)
K(L, 'items[5].widget.answer', math.sqrt(1 * 4)); ok('review-2 i7 eigenvalues 5,-1', np.allclose(evh([[2, 3], [3, 2]]), [-1, 5]))

L = 'homework-2'
ok('homework-2 i0 off-diagonal 3 - t/2', all(abs((6 * np.outer(qc, qc) + t_ * np.outer(qd, qd))[0, 1] - (3 - t_ / 2)) < 1e-12 for t_ in (0, 1, 6, -4) for qc, qd in [(A([1, 1]) / math.sqrt(2), A([1, -1]) / math.sqrt(2))]))
thr = 2 * math.sqrt(2); K(L, 'items[2].widget.answer', thr, 1e-3)
Tt = lambda t_: A([[t_, 2, 0], [2, t_, 2], [0, 2, t_]])
ok('homework-2 i2 leading determinants t, t^2-4, t^3-8t; eigenvalues t, t +- 2 sqrt2; PD just above 2.828 only', all(abs(np.linalg.det(Tt(t_)) - (t_ ** 3 - 8 * t_)) < 1e-9 for t_ in (1., 2.5, 3., 4.)) and np.allclose(evh(Tt(5.)), [5 - thr, 5, 5 + thr]) and evh(Tt(thr + .01)).min() > 0 > evh(Tt(thr - .01)).min())
a_, b_ = A([2, -1, 2.]), A([1, 0, -4.])
K(L, 'items[3].widget.rows[0][1].answer', var(a_), 1e-3); K(L, 'items[3].widget.rows[1][1].answer', var(b_), 1e-3); K(L, 'items[3].widget.rows[2][1].answer', cov(a_, b_), 1e-9); K(L, 'items[3].widget.rows[3][1].answer', var(a_ + b_), 1e-3)
K(L, 'items[4].widget.answer', math.sqrt(4 * evh([[5, 4], [4, 5]])[1]), 1e-9); K(L, 'items[4].widget.wrong[0].value', math.sqrt(4 / 9), 1e-3)
Sh = A([[4, 1], [1, 2.]]); c_ = A([3, 2.]); hh = np.linalg.solve(Sh, c_); V = lambda h_: 9 - 2 * c_ @ h_ + h_ @ Sh @ h_
K(L, 'items[5].widget.answer', V(hh), 1e-3); K(L, 'items[5].widget.wrong[1].value', 9 + c_ @ hh, 1e-3); K(L, 'items[5].widget.wrong[2].value', hh[0], 1e-3)
ok('homework-2 i5 (simulation): no hedge among 20,000 random ones beats h = S^-1 c', all(V(hh + d_) >= V(hh) - 1e-12 for d_ in rng.normal(size=(20000, 2))))
ok('homework-2 i6 model: pivots 5, 6/5; eigenvalues 6, 1; variance of (1,-2) is 5; half-axis sqrt6', abs(2 - 2 / 5 * 2 - 1.2) < 1e-12 and np.allclose(evh(S2), [1, 6]) and A([1, -2]) @ S2 @ [1, -2] == 5 and abs(math.sqrt(6) - 2.45) < 5e-3)
Q3 = A([[2, 2, 1], [-2, 1, 2], [1, -2, 2]]) / 3; ok('homework-2 i7 Q orthogonal', np.allclose(Q3.T @ Q3, np.eye(3))); K(L, 'items[7].widget.answer', np.linalg.inv(Q3)[0, 1], 1e-3)
K(L, 'items[8].widget.answer', 60 - (40 - 1))
def risk(Rr, Wr):
    Rr, Wr = A(Rr, float), A(Wr, float); Dr = Rr - Rr.mean(axis=0); Sr = Dr.T @ Dr / len(Rr)
    return Sr, np.sum(Wr * (Sr @ Wr), axis=0), float(evh(Sr)[0])
tests = g(L, 'items[9].widget.tests'); env = {}
for i, t_ in enumerate(tests):
    exec(t_['setup'], {}, env); out = risk(env['R'], env['W'])[int(t_['call'][-2])]
    ok(f'homework-2 i9 hidden test {i + 1} expected value recomputed', np.allclose(out, ex(t_['expect']), atol=1e-6))
ok('homework-2 i9 feedback: (0.5,0.5,0) has variance 0.6; asset variances 5.2, 2, 2; third asset is half A plus half B', abs(A([.5, .5, 0]) @ risk([[1, 2, -1], [3, 0, 2], [-2, 1, 0], [4, -1, 1], [-1, 3, 3]], np.eye(3))[0] @ [.5, .5, 0] - .6) < 1e-12 and np.allclose(A([[3, 1, 2], [-1, 3, 1], [2, 0, 1], [0, 4, 2]]) @ [1, 1, -2], 0))

L = 'problems-2'
Ap = A([[41, 7], [7, 89]]); K(L, 'items[0].parts[0].widget.answer', 14 / 2); ok('problems-2 i0 eigenvalues 40, 90; (7,-1) for 40', np.allclose(evh(Ap), [40, 90]) and np.allclose(Ap @ [7, -1], 40 * A([7, -1])))
K(L, 'items[0].parts[3].widget.answer', math.sqrt(360 / 40)); K(L, 'items[0].parts[4].widget.answer', math.pi * 3 * 2, 5e-3)
for i, v in enumerate((math.pi * 9 * 4, math.pi * 6 * 4, math.pi * 9)): K(L, f'items[0].parts[4].widget.wrong[{i}].value', v, 5e-3)
ok('problems-2 i0 area check 360 pi / sqrt(det)', abs(360 * math.pi / math.sqrt(np.linalg.det(Ap)) - 6 * math.pi) < 1e-9)
Kc = lambda c: A([[8, 4, 4], [4, 7, 3], [4, 3, c]]); pv = pivots(Kc(10.))
K(L, 'items[1].parts[0].widget.answer', pv[1], 1e-9); K(L, 'items[1].parts[1].widget.answer', 10 - pv[2], 1e-9)
w = A([-.4, -.2, 1]); ok('problems-2 i1 K w = 0 at c = 2.2', np.allclose(Kc(2.2) @ w, 0))
K(L, 'items[1].parts[3].widget.answer', w @ Kc(2.5) @ w, 1e-9); K(L, 'items[1].parts[3].widget.wrong[1].value', A([.4, .2, 1]) @ Kc(2.5) @ [.4, .2, 1], 1e-9); K(L, 'items[1].parts[4].widget.answer', 1 - .3 / 2.5, 1e-9)
ok('problems-2 i1 explained variance 2.2 by regression of C on A and B', abs(A([4, 3]) @ np.linalg.solve(A([[8, 4], [4, 7.]]), [4, 3]) - 2.2) < 1e-12)
Sp = A([[3, 1, 1], [1, 3, 1], [1, 1, 3]]); ok('problems-2 i2 eigenvalues 2, 2, 5', np.allclose(evh(Sp), [2, 2, 5]))
w = A([1, 1, 1]) / 3; K(L, 'items[2].parts[3].widget.answer', w @ Sp @ w, 1e-3); w = A([.6, .25, .15]); K(L, 'items[2].parts[4].widget.answer', w @ Sp @ w, 5e-3)
d_ = w - 1 / 3; K(L, 'items[2].parts[4].widget.wrong[0].value', 5 / 3 + d_ @ d_, 5e-3); K(L, 'items[2].parts[4].widget.wrong[1].value', 2 * d_ @ d_, 5e-3); K(L, 'items[2].parts[4].widget.wrong[2].value', 3 * w @ w, 1e-9)

# ============================== LEVEL 3 ==============================
L = 'l9-rotate-stretch-rotate'
A9 = A([[2, 0], [3, 2.]]); U9, s9, Vt9 = np.linalg.svd(A9)
K(L, 'screens[0].widget.answer', s9[0], 1e-9); K(L, 'screens[1].widget.answer', s9[1], 1e-9); K(L, 'screens[0].widget.wrong[0].value', np.linalg.norm(A9 @ [1, 0]), 6e-3)
ok('l9 v1=(0.894,0.447) at 27 degrees, v2 at 117; u1 at 63', np.allclose(np.abs(Vt9[0]), [.894, .447], atol=6e-4) and abs(math.degrees(math.atan2(1, 2)) - 26.57) < .01 and abs(math.degrees(math.atan2(2, 1)) - 63.43) < .01)
AtA = A9.T @ A9
for (r, c) in ((0, 1), (0, 2), (1, 1), (1, 2)): K(L, f'screens[4].widget.rows[{r}][{c}].answer', AtA[r, c - 1])
ok('l9 s5 eigenvalues of A^T A are 16 and 1', np.allclose(evh(AtA), [1, 16]))
B9 = A([[1, 1, 0], [0, 1, 1.]]); K(L, 'screens[6].widget.answer', sv(B9)[0], 1e-3); ok('l9 s6 eigenvalues 3,1 and 3,1,0', np.allclose(evh(B9 @ B9.T), [1, 3]) and np.allclose(evh(B9.T @ B9), [0, 1, 3]))
Sh9 = A([[1, 1], [0, 1.]]); ok('l9 s7 shear: singular values 1.618, 0.618; S^T S eigenvalues 2.618, 0.382; S v1 = (1.376,0.851)', np.allclose(sv(Sh9), [1.618, .618], atol=5e-4) and np.allclose(evh(Sh9.T @ Sh9), [.382, 2.618], atol=5e-4) and np.allclose(np.abs(Sh9 @ np.linalg.svd(Sh9)[2][0]), [1.376, .851], atol=6e-4))
mats = g(L, 'screens[8].canvas.params.matrices'); ok('l9 s8 the three matrices on the canvas multiply back to A (to the 3 decimals shown: within 0.005)', np.allclose(A(mats[1]['rows']) @ A(mats[2]['rows']) @ A(mats[3]['rows']), A(mats[0]['rows']), atol=5e-3))
ok('l9 s10 [[1,2],[2,1]] eigenvalues 3,-1 and singular values 3,1', np.allclose(evh(T6), [-1, 3]) and np.allclose(sv(T6), [3, 1]))
M11 = A([[2, 2], [-1, 1.]]); K(L, 'screens[11].widget.answer', sv(M11)[0], 2e-3); K(L, 'screens[11].widget.wrong[0].value', np.linalg.norm(M11 @ [1, 1])); K(L, 'screens[11].widget.wrong[1].value', np.linalg.norm(M11 @ [1, 0]), 5e-3); K(L, 'screens[11].widget.wrong[2].value', evh(M11.T @ M11)[1], 1e-9)
ok('l9 s11 no real eigenvalues', np.abs(np.linalg.eigvals(M11).imag).min() > .1)
K(L, 'quiz[0].widget.answer', math.sqrt(25)); K(L, 'quiz[2].widget.answer', sv([[1, 2], [0, 1]])[0], 5e-3)
# empirical: sigma_1 is the largest stretch |Ax| over unit x for 500 random matrices (s0, s1), and A v_i = sigma_i u_i
bad = 0
for _ in range(500):
    Mr = rng.normal(size=(2, 2)); xs = np.c_[np.cos(ts[::50]), np.sin(ts[::50])]; ln = np.linalg.norm(xs @ Mr.T, axis=1); sr = sv(Mr)
    if abs(ln.max() ** 2 - sr[0] ** 2) > 1e-4 * sr[0] ** 2 or abs(ln.min() ** 2 - sr[1] ** 2) > 1e-4 * sr[0] ** 2: bad += 1
ok('l9 (simulation): the longest and shortest images of the unit circle have lengths sigma_1 and sigma_2', bad == 0)
# finding 10: stage 1 and stage 3 are called rotations for every matrix; with det A < 0 one of U, V must be a reflection
Ur, sr, Vtr = np.linalg.svd(T6)
# fix pass: the original asserted the false claim; it now checks the prose says U and V can include a flip
ok('F10 l9 s3 prose: U and V are orthogonal and may flip ([[1,2],[2,1]] has det -3, so det U det V = -1)', np.linalg.det(Ur) * np.linalg.det(Vtr) < 0 and 'flip' in g('l9-rotate-stretch-rotate', 'screens[3].prose'))

L = 'l10-biggest-pieces'
mats = g(L, 'screens[0].canvas.params.matrices'); A10m, P1, P2, P3 = (A(m['rows'], float) for m in mats)
U_, s_, Vt_ = np.linalg.svd(A10m)
ok('l10 s0 A = P1+P2+P3, and the pieces are the SVD pieces with sigma 18, 9, 0.9', np.allclose(P1 + P2 + P3, A10m) and np.allclose(s_, [18, 9, .9]) and all(np.allclose(s_[i] * np.outer(U_[:, i], Vt_[i]), Pm) for i, Pm in enumerate((P1, P2, P3))))
ok('l10 s1 largest entry errors 4.2 and 0.4; A_2 whole numbers', abs(np.abs(A10m - P1).max() - 4.2) < 1e-9 and abs(np.abs(P3).max() - .4) < 1e-9 and np.allclose(P1 + P2, [[6, 6, 0], [9, 6, 6], [6, 0, 12]]))
K(L, 'screens[1].widget.answer', 2); K(L, 'screens[2].widget.answer', 324 / (A10m ** 2).sum(), 5e-4); K(L, 'screens[2].widget.wrong[0].value', 18 / 27.9, 1e-4); K(L, 'screens[3].widget.answer', ((A10m - P1) ** 2).sum(), 1e-9)
K(L, 'screens[4].widget.answer', 5 * (500 + 200 + 1))
Bad = A10m.copy(); Bad[1:, 1:] = 0
ok('l10 s5 first row and column: rank 2, error energy 221.05; piece 3 alone: error 405; zeroed small entries: rank 3', np.linalg.matrix_rank(Bad) == 2 and abs(((A10m - Bad) ** 2).sum() - 221.05) < 1e-9 and abs(((A10m - P3) ** 2).sum() - 405) < 1e-9 and np.linalg.matrix_rank(A([[6.4, 5.6, 0], [8.6, 6.4, 6.2], [6.2, 0, 11.9]])) == 3)
# empirical (Eckart-Young, s5 and s7): 200,000 random rank-1 matrices, none closer to A than piece 1; and a local search from piece 1
best = 1e9
for _ in range(200):
    uu = rng.normal(size=(1000, 3)); vv = rng.normal(size=(1000, 3))
    # the best scale for a given direction pair is u^T A v / (|u|^2 |v|^2)
    num = np.einsum('ij,jk,ik->i', uu, A10m, vv); den = (uu ** 2).sum(1) * (vv ** 2).sum(1)
    best = min(best, ((A10m ** 2).sum() - num ** 2 / den).min())
ok('l10 s5, s7 (simulation): no rank-1 matrix among 200,000 beats the error energy 81.81', best >= 81.81 - 1e-9)
K(L, 'screens[6].widget.answer', 1 / 3, 1e-4)
C5 = .4 * np.eye(5) + .6 * np.ones((5, 5)); K(L, 'screens[9].widget.answer', sv(C5)[0] ** 2 / (C5 ** 2).sum(), 1e-4); K(L, 'screens[9].widget.wrong[0].value', sv(C5)[0] / np.trace(C5), 1e-9)
ok('l10 s9 singular values 3.4 and four 0.4; C_1 entries 0.68; residual 0.32 and -0.08', np.allclose(sv(C5), [3.4, .4, .4, .4, .4]) and abs(3.4 / 5 - .68) < 1e-12 and abs(1 - .68 - .32) < 1e-12 and abs(.6 - .68 + .08) < 1e-12)
K(L, 'quiz[0].widget.answer', 25 / 30, 1e-4); K(L, 'quiz[1].widget.answer', 4 + 1); C4 = .5 * np.eye(4) + .5 * np.ones((4, 4)); K(L, 'quiz[3].widget.answer', sv(C4)[0] / 4, 1e-9)

L = 'l11-principal-components'
pts = A([[p['x'], p['y']] for p in g(L, 'screens[0].canvas.state.points')[:10]])
ok('l11 data: means 0, sums 45, 18, 18', np.allclose(pts.mean(0), 0) and np.allclose(pts.T @ pts, [[45, 18], [18, 18]]))
S11 = pts.T @ pts / 9
for r, v in enumerate((S11[0, 0], S11[0, 1], S11[1, 1])): K(L, f'screens[1].widget.rows[{r}][1].answer', v, 1e-9)
w11, V11 = np.linalg.eigh(S11)
# finding 11: "We divide by n - 1, as NumPy does": true of np.cov only; np.var and np.std divide by n by default
# fix pass: the original asserted the false claim (np.var divides by n - 1); it now checks the content names np.cov only
ok('F11 l11 s1 prose / problems-3 items[1].parts[0].explain: "as np.cov does" (np.cov divides by n - 1, np.var([1,2,3]) is 2/3)', abs(np.cov([1, 2, 3]) - 1) < 1e-12 and abs(np.var([1, 2, 3]) - 2 / 3) < 1e-12
   and abs(np.var([1, 2, 3], ddof=1) - 1) < 1e-12 and 'NumPy does' not in g(L, 'screens[1].prose') and 'ddof=1' in g(L, 'screens[1].prose') and 'NumPy does' not in g('problems-3', 'items[1].parts[0].explain.text'))
ok('l11 s0 target is 3 v1, variance 6; 5.00 on A axis; 5.50 at 45 degrees', np.allclose(np.abs(3 * V11[:, 1]), g(L, 'screens[0].widget.points[0].target'), atol=1e-3) and abs(w11[1] - 6) < 1e-9 and abs(S11[0, 0] - 5) < 1e-9 and abs(A([1, 1]) @ S11 @ [1, 1] / 2 - 5.5) < 1e-9)
K(L, 'screens[2].widget.answer', w11[0], 1e-9); K(L, 'screens[3].widget.answer', pts[0] @ A([2, 1]) / math.sqrt(5), 1e-3); K(L, 'screens[3].widget.wrong[0].value', pts[0].sum(), 1e-9); K(L, 'screens[3].widget.wrong[1].value', pts[0] @ [2, 1], 1e-9)
z = pts @ V11[:, ::-1]
ok('l11 s3 the PC1 scores have variance 6, the PC2 scores 1, and the two are uncorrelated', np.allclose(np.cov(z.T), np.diag([6, 1])))
ok('l11 s4 singular values 7.348 and 3; 0.816 and 0.333 slips', np.allclose(sv(pts), [7.348, 3], atol=5e-4) and abs(7.348 / 9 - .816) < 5e-4)
raw = pts + [2, -2]; Mraw = raw.T @ raw / 9; wr_, Vr_ = np.linalg.eigh(Mraw); ang = math.degrees(math.atan(Vr_[1, 1] / Vr_[0, 1]))
ok('l11 s5 raw X^T X/(n-1) = Sigma + n/(n-1) mu mu^T; line a at -29 degrees; line b at +27', np.allclose(Mraw, S11 + 10 / 9 * np.outer([2, -2], [2, -2])) and abs(ang + 29.2) < .1 and abs(math.degrees(math.atan(.5)) - 26.6) < .1)
seg = g(L, 'screens[5].canvas.state.segments')[0]; ok('l11 s5 drawn line a has the slope of the raw first component', abs(math.degrees(math.atan2(seg['to'][1] - seg['from'][1], seg['to'][0] - seg['from'][0])) - ang) < .2)
# finding 5: "Line a runs from the origin towards the average day, at -29 degrees": the average day (2,-2) is at -45 degrees
# fix pass: the original asserted the false claim (within 5 degrees of the mean); it now checks the content says "pulled towards"
ok('F5 l11 s5 explain / summary.trap: the raw first component is pulled towards the mean (-29 degrees, between +27 and -45)', -45 < ang < 26.6 and abs(ang + 29) < .5
   and 'pulled towards' in g(L, 'screens[5].explain.text') and '-45' in g(L, 'screens[5].explain.text') and 'point at the mean' not in g(L, 'summary.trap'))
ok('l11 s5 (support) the raw first component mostly captures the mean: 76% of its variance', abs(10 / 9 * (Vr_[:, 1] @ [2, -2]) ** 2 / wr_[1] - .76) < .01)
K(L, 'screens[7].widget.answer', 9 / 10); K(L, 'screens[7].widget.wrong[0].value', 81 / 82, 1e-4); K(L, 'screens[7].widget.wrong[1].value', 3 / 4)
tb = A([[float(r[1]), float(r[2])] for r in g(L, 'screens[9].canvas.params.rows')]); Sb = np.cov(tb.T)
ok('l11 s9 means 0.3, 0.2; variances 2.0; covariance 1.8', np.allclose(tb.mean(0), [.3, .2]) and np.allclose(Sb, [[2, 1.8], [1.8, 2]]))
K(L, 'screens[9].widget.answer', evh(Sb)[1] / np.trace(Sb), 1e-9); K(L, 'screens[9].widget.wrong[1].value', Sb[0, 1] / 2, 1e-9)
v1 = A([2, 1]) / math.sqrt(5); ok('l11 quiz[1] correlation of B with the PC1 score 0.775; A with B 0.632', abs(6 * v1[1] / math.sqrt(2 * 6) - .775) < 5e-4 and abs(2 / math.sqrt(10) - .632) < 5e-4)
# empirical check of quiz[1] by simulation: 400,000 normal draws with Sigma = [[5,2],[2,2]]
xs = rng.multivariate_normal([0, 0], S2, 400000); ok('l11 quiz[1] (simulation): corr(B, PC1 score) = 0.775', abs(np.corrcoef(xs[:, 1], xs @ v1)[0, 1] - .775) < .004)
K(L, 'quiz[2].widget.answer', 7 / math.sqrt(5), 1e-3); K(L, 'quiz[3].widget.answer', 100 / 116, 1e-4); K(L, 'quiz[3].widget.wrong[0].value', 10 / 14, 1e-4)

L = 'l12-yield-curve'
ns = {}; exec(g(L, 'screens[1].widget.solution'), ns); X12 = ns['X']; vals, vecs = ns['pca_eigen'](X12)
series = [g(L, 'screens[0].canvas.derive')['values.' + m] for m in ('2y', '5y', '10y', '20y', '30y')]
tab = A([json.loads(s_[:s_.index(']') + 1]) for s_ in series]).T
ok('l12 s0 the slider data equal the code matrix X', np.allclose(tab, X12))
same = [i + 1 for i, r in enumerate(X12) if (r > 0).all() or (r < 0).all()]
K(L, 'screens[0].widget.answer', len(same)); ok('l12 s0 mixed days are 4, 8, 14, 15', sorted(set(range(1, 16)) - set(same)) == [4, 8, 14, 15])
# finding 1: day 15 has the short end up and the long end down: the 2y-30y spread FALLS, a flattening
# fix pass: the original asserted the false claim (the spread rises); it now checks the content says flattens
ok('F1 l12 s0 feedback.byKey.all: day 15 flattens (30y minus 2y change is -7.8 bp)', abs((X12[14, 4] - X12[14, 0]) + 7.8) < 1e-9 and 'Day 15 flattens' in g(L, 'screens[0].feedback.byKey.all'))
for path in ('screens[1].widget.tests[0].expect', 'screens[1].widget.examples[0].expect'): ok(f'l12 {path}', np.allclose(np.round(vals, 4), g(L, path)))
ok('l12 s1 tests 2, 5, 6', np.allclose(np.round(np.abs(vecs[:, 0]), 4), g(L, 'screens[1].widget.tests[1].expect')))
Y = A([[1.0, 2.0, 0.5], [-0.5, 0.3, 1.2], [2.2, 1.1, -0.4], [0.0, -1.5, 0.8], [-1.8, -0.6, -1.1], [0.7, 1.9, 0.2], [-1.2, -2.0, 0.6], [0.4, 0.1, -0.9]]); vy, wy = ns['pca_eigen'](Y)
ok('l12 s1 second data set', np.allclose(np.round(vy, 4), g(L, 'screens[1].widget.tests[4].expect')) and np.allclose(np.round(np.abs(wy[:, 0]), 4), g(L, 'screens[1].widget.tests[5].expect')))
sh = vals / vals.sum(); ok('l12 s2 shares', np.allclose(np.round(sh, 4), g(L, 'screens[2].widget.tests[0].expect')) and np.allclose(np.round(vy / vy.sum(), 4), g(L, 'screens[2].widget.tests[3].expect')))
K(L, 'screens[2].widget.tests[2].expect', sh[0] + sh[1], 5e-5); K(L, 'screens[7].widget.answer', sh[0] + sh[1], 1e-4)
ok('l12 s3 table lists eigh output ascending', np.allclose([float(r[1]) for r in g(L, 'screens[3].canvas.params.rows')], np.round(vals[::-1], 4)))
ns4 = {}; exec(g(L, 'screens[4].widget.solution'), ns4); Lo = ns4['loadings'](X12)
ok('l12 s4 loadings tests', np.allclose(np.round(Lo, 4), g(L, 'screens[4].widget.tests[0].expect')) and np.allclose(np.round(ns4['loadings'](Y, 2), 4), g(L, 'screens[4].widget.tests[1].expect')))
sc = lambda v: int((np.diff(np.sign(v)) != 0).sum()); ok('l12 s5 sign changes 0, 1, 2', [sc(Lo[:, j]) for j in range(3)] == [0, 1, 2])
ok('l12 s5 (support) a positive PC2 score lifts the long end against the short end: steepening', Lo[4, 1] - Lo[0, 1] > 0)
# does np.linalg.eig keep an order or stay real on a rank-deficient covariance matrix? (s3 explain: "promises no order and may return a complex array")
cplx = unsorted = 0
for _ in range(300):
    Rr = rng.normal(size=(6, 40)); Rr -= Rr.mean(0); wr = np.linalg.eig(Rr.T @ Rr / 5)[0]
    cplx += np.iscomplexobj(wr); unsorted += not np.all(np.diff(wr.real) >= 0)
ok('l12 s3 (simulation): np.linalg.eig on rank-deficient covariance matrices returns no fixed order (and sometimes a complex array: %d of 300)' % cplx, unsorted > 0)
sens = A([-100, -200, -300, -200, -100.]); p1 = A([.42, .43, .44, .45, .49]); p2 = A([-.45, -.49, -.14, .27, .68])
K(L, 'screens[8].widget.answer', sens @ p1, 1e-9); K(L, 'screens[8].widget.wrong[0].value', sens.sum()); ok('l12 s8 PC2 exposure +63; residual share 3.3%', abs(sens @ p2 - 63) < 1e-9 and abs(1 - sh[0] - sh[1] - .033) < 5e-4)
K(L, 'quiz[2].widget.answer', 48 / 50)

L = 'review-3'
Ar3 = A([[0, 2], [-1, 0.]]); K(L, 'items[0].widget.answer', sv(Ar3)[0], 1e-9); K(L, 'items[0].widget.wrong[1].value', abs(np.linalg.eigvals(Ar3)[0]), 1e-3)
K(L, 'items[2].widget.answer', 36 / 49, 1e-4); K(L, 'items[2].widget.wrong[0].value', 6 / 11, 1e-4); K(L, 'items[3].widget.answer', 2 ** 2); K(L, 'items[3].widget.wrong[1].value', 9 + 4); K(L, 'items[3].widget.wrong[2].value', 36 + 9)
K(L, 'items[4].widget.answer', 4 / 6, 1e-4); K(L, 'items[4].widget.wrong[1].value', 16 / 20); K(L, 'items[8].widget.answer', 144 / 160); K(L, 'items[8].widget.wrong[0].value', 12 / 16)
K(L, 'items[9].widget.answer', sv([[1, 1], [1, -1], [1, 1]])[1], 1e-3)
bad = 0
for _ in range(500):
    Mr = rng.normal(size=(3, 2)); Ur, sr, Vtr = np.linalg.svd(Mr, full_matrices=False)
    if not np.allclose(Mr.T @ Ur[:, 0], sr[0] * Vtr[0]): bad += 1
ok('review-3 i1 (simulation): A^T u1 = sigma1 v1', bad == 0)

L = 'homework-3'
K(L, 'items[0].widget.answer', sv(T6)[1], 1e-9)
Ah3 = A([[2, 1], [1, 2], [1, -1.]]); G3 = Ah3.T @ Ah3
for r, v in enumerate((G3[0, 0], G3[0, 1], G3[1, 1], sv(Ah3)[0], sv(Ah3)[1])): K(L, f'items[1].widget.rows[{r}][1].answer', v, 1e-3)
K(L, 'items[4].widget.answer', sv(C4)[0] ** 2 / (C4 ** 2).sum(), 1e-4); K(L, 'items[4].widget.wrong[0].value', sv(C4)[0] / 4, 1e-9)
S5 = A([[4, 2], [2, 4.]]); w = A([1, -1]); K(L, 'items[5].widget.answer', w @ S5 @ w); K(L, 'items[5].widget.wrong[1].value', 4 + 4 + 2 * 2)
ok('homework-3 i5 claim: the spread of two equal-variance stocks is quieter than each exactly when the correlation is above 0.5', all(((2 - 2 * r_) < 1) == (r_ > .5) for r_ in np.linspace(-.99, .99, 199) if abs(r_ - .5) > 1e-9))
def low_rank(M, k):
    U_, s_, Vt_ = np.linalg.svd(A(M, float), full_matrices=False); return U_[:, :k] @ np.diag(s_[:k]) @ Vt_[:k]
tt = g(L, 'items[7].widget.tests')
ok('homework-3 i7 hidden tests recomputed', all(np.allclose(np.round(low_rank(A10m, k), 4), ex(tt[k - 1]['expect'])) for k in (1, 2, 3)) and abs(((A10m - low_rank(A10m, 1)) ** 2).sum() - ex(tt[3]['expect'])) < 1e-4 and np.allclose(np.round(low_rank(Ah3, 1), 4), ex(tt[4]['expect'])))
e1, e2 = sens @ p1, sens @ p2; varb = 36.08 * e1 ** 2 + 7.16 * e2 ** 2; ab = np.linalg.solve(A([[.42, .49], [-.45, .68]]), [399, -63])
ok('homework-3 i8 model: e1 -399, e2 63, variance 5,772,390, sd 2,403, PC1 alone 2,397, a 597, b 302.5, share 96.7%', abs(e1 + 399) < 1e-9 and abs(e2 - 63) < 1e-9 and abs(varb - 5772390) < 1 and abs(math.sqrt(varb) - 2403) < 1 and abs(math.sqrt(36.08) * 399 - 2397) < 1 and abs(ab[0] - 597) < .5 and abs(ab[1] - 302.5) < .1 and abs((36.08 + 7.16) / 44.71 - .967) < 5e-4)
# empirical: PC scores are uncorrelated with variances lambda_i (homework-3 i8 b) on the lesson's yield data
Zs = (X12 - X12.mean(0)) @ vecs; ok('homework-3 i8 (b): the scores of the yield data are uncorrelated with variances lambda_i', np.allclose(np.cov(Zs.T), np.diag(vals), atol=1e-9))

L = 'problems-3'
Ap3 = A([[4, 4], [3, 3], [2, -2.]]); G3 = Ap3.T @ Ap3; U_, s_, Vt_ = np.linalg.svd(Ap3, full_matrices=False)
K(L, 'items[0].parts[0].widget.answer', G3[0, 1]); K(L, 'items[0].parts[0].widget.wrong[1].value', (Ap3 @ Ap3.T)[0, 1])
ok('problems-3 i0 eigenvalues 50, 8; u1 = (0.8,0.6,0); A_1 columns (4,3,0)', np.allclose(evh(G3), [8, 50]) and np.allclose(np.abs(U_[:, 0]), [.8, .6, 0]) and np.allclose(low_rank(Ap3, 1), [[4, 4], [3, 3], [0, 0]]))
K(L, 'items[0].parts[4].widget.answer', 50 / (Ap3 ** 2).sum(), 5e-4); K(L, 'items[0].parts[4].widget.wrong[0].value', s_[0] / s_.sum(), 5e-4); K(L, 'items[0].parts[4].widget.wrong[1].value', 8 / 58, 5e-4)
cr = A([[191, 88], [151, 118], [145, 85], [139, 52], [99, 82.]]); Sc = np.cov(cr.T); wc, Vc = np.linalg.eigh(Sc)
K(L, 'items[1].parts[0].widget.answer', Sc[0, 1], 1e-9); K(L, 'items[1].parts[0].widget.wrong[0].value', np.cov(cr.T, bias=True)[0, 1], 1e-9); K(L, 'items[1].parts[0].widget.wrong[1].value', 4 * Sc[0, 1], 1e-9); K(L, 'items[1].parts[0].widget.wrong[2].value', (cr[:, 0] * cr[:, 1]).sum() / 4, 1e-9)
ok('problems-3 i1 Sigma = [[1076,168],[168,549]], eigenvalues 500, 1125, PC1 (0.96,0.28), eigh columns as printed up to sign', np.allclose(Sc, [[1076, 168], [168, 549]]) and np.allclose(wc, [500, 1125]) and np.allclose(np.abs(Vc), [[.28, .96], [.96, .28]]))
zc = (cr[0] - cr.mean(0)) @ [.96, .28]; K(L, 'items[1].parts[3].widget.answer', zc, 1e-9); K(L, 'items[1].parts[3].widget.wrong[1].value', cr[0] @ [.96, .28], 1e-9); K(L, 'items[1].parts[3].widget.wrong[2].value', (cr[0] - cr.mean(0)) @ [.28, -.96], 1e-9)
K(L, 'items[1].parts[4].widget.answer', zc / math.sqrt(1125), 5e-4); K(L, 'items[1].parts[4].widget.wrong[1].value', zc / math.sqrt(1625), 5e-4); K(L, 'items[1].parts[4].widget.wrong[2].value', zc / math.sqrt(500), 6e-4)
ok('problems-3 i1 p5: the PC1 scores of the five crabs have variance 1125', abs(np.var((cr - cr.mean(0)) @ [.96, .28], ddof=1) - 1125) < 1e-9)
s3 = A([30, 15, 6, 3.]); lam = s3 ** 2 / 30
K(L, 'items[2].parts[0].widget.answer', lam.sum()); K(L, 'items[2].parts[0].widget.wrong[1].value', (s3 ** 2).sum() / 31, 5e-3); K(L, 'items[2].parts[1].widget.answer', lam[:2].sum() / lam.sum(), 5e-4); K(L, 'items[2].parts[1].widget.wrong[0].value', 45 / 54, 5e-4)
K(L, 'items[2].parts[2].widget.answer', next(k for k in range(1, 5) if lam[:k].sum() / lam.sum() >= .99)); K(L, 'items[2].parts[3].widget.answer', s3[3] ** 2); K(L, 'items[2].parts[3].widget.wrong[1].value', 36 + 9); K(L, 'items[2].parts[3].widget.wrong[2].value', 900 + 225 + 36)

print(f'{N[0]} checks, {len(FAILS)} failing')
sys.exit(1 if FAILS else 0)
