#!/usr/bin/env python3
"""Concept checks for eigen L4 (l13 to l17, review-4, homework-4, problems-4), audit round 3.

Every check loads the content JSON, pulls the value or string at its path and tests it against a figure
recomputed here (exact inputs, or the rounded inputs the screen prints where it says it uses them).
Empirical claims get a Monte Carlo run with fixed seeds. Code widgets: the solution, the starter, each
authored mutant and one or more wrong programs written here for the mistake each `byKey.test-N` line names
are run against the hidden tests; the first failing test must be the one the line belongs to.

Run from the repo root:
  python docs/reports/eigen-L4-concepts-r3.py                    native harness (NumPy of the venv)
  python docs/reports/eigen-L4-concepts-r3.py --local-cdn <pkgs> also replays every program under Pyodide,
                                                                  through app/tools/code-runner.mjs (the page grader)
Prints one line per failure and one count line. Exit 0 when the content is correct.
"""
import json, math, os, re, subprocess, sys, tempfile, warnings
import numpy as np
from scipy.linalg import expm
from scipy import stats

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
APP = os.path.join(ROOT, 'app')
CDIR = os.path.join(APP, 'content', 'courses', 'eigen')
STEMS = {'l13': 'l13-same-map-new-basis', 'l14': 'l14-continuous-time', 'l15': 'l15-matrix-square-root',
         'l16': 'l16-correlated-normals', 'l17': 'l17-best-possible-inverse', 'rev': 'review-4',
         'hw': 'homework-4', 'ps': 'problems-4'}
DOC = {k: json.load(open(os.path.join(CDIR, v + '.json'), encoding='utf-8')) for k, v in STEMS.items()}
N = [0]; FAILS = []; NOTES = []


def get(f, path):
    o = DOC[f]
    for m in re.finditer(r'\[(\d+)\]|([^.\[\]]+)', path):
        o = o[int(m.group(1))] if m.group(1) is not None else o[m.group(2)]
    return o


def check(name, cond, detail=''):
    N[0] += 1
    if not cond:
        FAILS.append(name); print(f'FAIL {name} {detail}'.rstrip())


def near(f, path, value, tol=1e-9, name=None):
    got = get(f, path)
    check(name or f'{f}:{path}', isinstance(got, (int, float)) and abs(got - value) <= tol, f'json {got} recomputed {value:.6g}')


def has(f, path, *subs):
    s = get(f, path)
    for sub in subs:
        check(f'{f}:{path} prints {sub}', isinstance(s, str) and sub in s, f'| {str(s)[:90]}')


def lacks(f, path, sub):
    s = get(f, path); check(f'{f}:{path} lacks {sub}', sub not in s)


def mat(f, path, mid):
    for m in get(f, path):
        if m['id'] == mid: return np.array(m['rows'], dtype=float)
    raise KeyError(mid)


def table(f, path):
    return [[c['answer'] for c in r if isinstance(c, dict) and 'answer' in c] for r in get(f, path)]


def wrongs(f, path):
    return {w['id']: w.get('value', w.get('tex')) for w in get(f, path)}


def correct_ids(f, path):
    return [o['id'] for o in get(f, path) if o.get('correct')]


def fx(expr, **kw):
    return eval(expr.replace('^', '**'), {'exp': math.exp, 'cos': math.cos, 'sin': math.sin, **kw})


rng0 = np.random.default_rng(20261201)

# ============================================================ l13 similar matrices
A = mat('l13', 'screens[0].canvas.params.matrices', 'A'); M = mat('l13', 'screens[0].canvas.params.matrices', 'M')
Mi = mat('l13', 'screens[0].canvas.params.matrices', 'Mi'); Bc = mat('l13', 'screens[0].canvas.params.matrices', 'B')
B = np.linalg.inv(M) @ A @ M
check('l13 s0 Mi is the inverse of M', np.allclose(Mi, np.linalg.inv(M)))
check('l13 s0 key B', np.allclose(table('l13', 'screens[0].widget.rows'), B) and np.allclose(Bc, B))
has('l13', 'screens[0].hints[1].text', '(4, 5)', '(2, 5)'); check('l13 s0 AM', np.allclose(A @ M, [[4, 5], [2, 5]]))
basis = np.array(get('l13', 'screens[1].canvas.state.basis')).T
check('l13 s1 grid is the columns of M', np.allclose(basis, M))
u = np.array([2., 2.]); check('l13 s1 u is an eigenvector for 5', np.allclose(A @ u, 5 * u))
check('l13 s1 new coordinates', np.allclose(Mi @ u, [0, 2]) and np.allclose(B @ [0, 2], [0, 10]) and np.allclose(Mi @ A @ u, [0, 10]))
has('l13', 'screens[1].question', '(0, 2)'); has('l13', 'screens[1].widget.options[0].text', '(0, 10)')
for t in range(5):  # caption formulas against M^-1 u and M^-1 A u
    uu = rng0.integers(-4, 9, 2).astype(float)
    cap = [uu[0] - uu[1], uu[1], 2 * uu[0] - 2 * uu[1], 2 * uu[0] + 3 * uu[1]]
    check('l13 s1 caption formulas', np.allclose(cap[:2], Mi @ uu) and np.allclose(cap[2:], Mi @ A @ uu))
has('l13', 'screens[1].canvas.derive.caption', 'u.v[0] - u.v[1]', '2 * u.v[0] - 2 * u.v[1]', '2 * u.v[0] + 3 * u.v[1]')
ev = sorted(np.linalg.eigvals(B).real, reverse=True)
check('l13 s2 key eigenvalues of B', np.allclose(table('l13', 'screens[2].widget.rows'), [[ev[0]], [ev[1]]]))
check('l13 s2 trace 7 det 10', abs(np.trace(A) - 7) < 1e-9 and abs(np.linalg.det(A) - 10) < 1e-9 and abs(np.trace(B) - 7) < 1e-9 and abs(np.linalg.det(B) - 10) < 1e-9)
has('l13', 'screens[2].prose', 'trace 7', 'determinant 10')
X = np.array([[1, 1], [1, -2.]])
check('l13 s3 eigenvectors of the caption', np.allclose(np.linalg.inv(X) @ A @ X, np.diag([5, 2])))
has('l13', 'screens[3].canvas.state.caption', '(1, 1)', '(1, -2)')
check('l13 s3 one correct option', correct_ids('l13', 'screens[3].widget.options') == ['right'])
check('l13 s3 wrong options not similar', all(abs(tr - 7) > 1e-9 for tr in (17, np.trace(2 * A), 10)))
check('l13 s3 2A has eigenvalues 10 and 4', np.allclose(sorted(np.linalg.eigvals(2 * A).real), [4, 10]))
check('l13 s4 key set', sorted(correct_ids('l13', 'screens[4].widget.options')) == ['det', 'eig', 'rank', 'tr'])
check('l13 s4 B(1,1) = (2,7)', np.allclose(B @ [1, 1], [2, 7])); has('l13', 'screens[4].widget.options[4].why', '(2, 7)')
ok = True
for t in range(300):  # similar matrices share eigenvalues, trace, determinant, rank; eigenvectors move to M^-1 x
    n = int(rng0.integers(2, 5)); r = int(rng0.integers(1, n + 1))
    A0 = rng0.standard_normal((n, r)) @ rng0.standard_normal((r, n)); M0 = rng0.standard_normal((n, n)); B0 = np.linalg.inv(M0) @ A0 @ M0
    e1 = np.sort_complex(np.linalg.eigvals(A0)); e2 = np.sort_complex(np.linalg.eigvals(B0))
    ok &= np.allclose(e1, e2, atol=1e-6) and abs(np.trace(A0) - np.trace(B0)) < 1e-7 and abs(np.linalg.det(A0) - np.linalg.det(B0)) < 1e-7
    ok &= np.linalg.matrix_rank(A0, tol=1e-8) == np.linalg.matrix_rank(B0, tol=1e-8) == r
    lam, V = np.linalg.eig(A0); y = np.linalg.inv(M0) @ V[:, 0]; ok &= np.allclose(B0 @ y, lam[0] * y, atol=1e-7)
check('l13 s4/s5 invariants of similarity on 300 random pairs', ok)
check('l13 s5 key', np.allclose(table('l13', 'screens[5].widget.rows'), [[0], [1]]) and np.allclose(Mi @ [1, 1], [0, 1]) and np.allclose(B @ [0, 1], [0, 5]))
R = np.array([[0, -1], [1, 0.]])
check('l13 s6 eigenvalues of R', np.allclose(sorted(np.linalg.eigvals(R).imag), [-1, 1]) and np.allclose(np.linalg.eigvals(R).real, 0))
check('l13 s6 canvas Ru', np.allclose(R @ get('l13', 'screens[6].canvas.params.vectors[0].v'), get('l13', 'screens[6].canvas.params.vectors[1].v')))
Cc = mat('l13', 'screens[7].canvas.params.matrices', 'C')
check('l13 s7 C is defective', np.linalg.matrix_rank(Cc - 2 * np.eye(2)) == 1 and np.allclose(np.linalg.eigvals(Cc), 2))
check('l13 s7 2I is similar only to itself', all(np.allclose(np.linalg.inv(m) @ (2 * np.eye(2)) @ m, 2 * np.eye(2)) for m in rng0.standard_normal((50, 2, 2))))
check('l13 s7 key', correct_ids('l13', 'screens[7].widget.options') == ['no'])
check('l13 s8 order', get('l13', 'screens[8].widget.answer') == ['sub', 'ins', 'fac', 'prod', 'one'])
ok = True; bad = 0
for t in range(100):
    Xr, Yr = rng0.standard_normal((2, 3, 3)); Lam = np.diag(rng0.standard_normal(3))
    A0 = Xr @ Lam @ np.linalg.inv(Xr); C0 = Yr @ Lam @ np.linalg.inv(Yr)
    cand = {'right': Xr @ np.linalg.inv(Yr), 'inv': Yr @ np.linalg.inv(Xr), 'plain': Xr @ Yr, 'flip': np.linalg.inv(Xr) @ Yr}
    res = {k: np.allclose(np.linalg.inv(m) @ A0 @ m, C0, atol=1e-6) for k, m in cand.items()}
    ok &= res['right']; bad += res['inv'] + res['plain'] + res['flip']
check('l13 s9 M = X Y^-1 and no other option', ok and bad == 0 and correct_ids('l13', 'screens[9].widget.options') == ['right'])
has('l13', 'screens[9].widget.options[0].text', r'\mathbf{X}\mathbf{Y}^{-1}')
S = mat('l13', 'screens[10].canvas.params.matrices', 'S'); Q = np.array([[2, 1], [1, -2.]]) / math.sqrt(5)
check('l13 s10 factor covariance', np.allclose(Q.T @ S @ Q, np.diag([6, 1])) and np.allclose(Q.T @ Q, np.eye(2)))
near('l13', 'screens[10].widget.answer', 6 + 1 - S[0, 0]); check('l13 s10 key is Sigma22', get('l13', 'screens[10].widget.answer') == S[1, 1])
check('l13 s10 slips', wrongs('l13', 'screens[10].widget.wrong') == {'factor': 1, 'first': 5, 'six': 6})
check('l13 s10 congruence trace 16', abs(np.trace(M.T @ S @ M) - 16) < 1e-9); has('l13', 'screens[10].explain.text', 'trace is 16')
near('l13', 'quiz[0].widget.answer', 12); check('l13 q-det slip', wrongs('l13', 'quiz[0].widget.wrong') == {'sum': 7})
check('l13 q-notsim key', correct_ids('l13', 'quiz[1].widget.options') == ['b'] and np.allclose(sorted(np.roots([1, -5, 6])), [2, 3]))
# Fix pass (round 3 findings 1 and 2)
_d = get('l13', 'quiz[1].widget.options[3]')
check('l13 q-notsim d is diag(2, 3) and P (trace 5, det 6) has distinct eigenvalues 2 and 3, so P diagonalises to it', r'\begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}' in _d['text'] and np.allclose(sorted(np.roots([1, -5, 6]).real), [2, 3]))
has('l13', 'quiz[1].widget.options[3].why', 'eigenvalues are 2 and 3, distinct', 'diagonalises to exactly this matrix'); lacks('l13', 'quiz[1].widget.options[3].why', 'Trace 5 and determinant 6 again, so')
_ok = True; _rf = np.random.default_rng(15)
for t in range(100):
    Xr, Yr = _rf.standard_normal((2, 3, 3)); A0 = _rf.standard_normal((3, 3)); Mf = np.linalg.inv(Xr) @ Yr
    _ok &= np.allclose(np.linalg.inv(Mf) @ A0 @ Mf, np.linalg.inv(Yr) @ Xr @ A0 @ np.linalg.inv(Xr) @ Yr, atol=1e-6)
check('l13 s9 flip: M = X^-1 Y gives M^-1 A M = Y^-1 X A X^-1 Y (100 random triples)', _ok)
has('l13', 'screens[9].widget.options[3].why', r'\mathbf{Y}^{-1}\mathbf{X}\,\mathbf{A}\,\mathbf{X}^{-1}\mathbf{Y}', r'$\mathbf{X}^{-1}$ on the left of $\mathbf{A}$ and $\mathbf{X}$ on the right')
check('l13 s9 displayed line has X^-1 left of A and X right of it', r'\mathbf{X}^{-1}\,\mathbf{A}\,\mathbf{X}' in get('l13', 'screens[9].prose'))
near('l13', 'quiz[2].widget.answer', (1j * -1j).real); check('l13 q-edge key', correct_ids('l13', 'quiz[3].widget.options') == ['a'])

# ============================================================ l14 systems of differential equations
A = mat('l14', 'screens[1].canvas.params.matrices', 'A'); X = mat('l14', 'screens[1].canvas.params.matrices', 'X')
u0 = np.array([1., 0.])
for i, fn in enumerate(get('l14', 'screens[0].canvas.params.functions')):
    check(f'l14 s0 curve {fn["id"]} solves the system', all(abs(fx(fn['expr'], x=t) - (expm(A * t) @ u0)[i]) < 1e-12 for t in np.linspace(0, 5, 26)))
tp = math.log(3) / 2; check('l14 s0 peak of u2', abs(tp - 0.55) < 0.005 and abs(0.5 * (math.exp(-tp) - math.exp(-3 * tp)) - 0.19) < 0.005)
has('l14', 'screens[0].feedback.correct', '0.19', '0.55'); check('l14 s0 key', correct_ids('l14', 'screens[0].widget.options') == ['zero'])
check('l14 s1 key AX', np.allclose(table('l14', 'screens[1].widget.rows'), A @ X) and np.allclose(mat('l14', 'screens[1].canvas.params.matrices', 'AX'), A @ X))
check('l14 s1 eigenvalues -1 and -3', np.allclose(A @ X, X @ np.diag([-1, -3])))
c = np.linalg.solve(X, u0); check('l14 s2 key c', np.allclose(table('l14', 'screens[2].widget.rows'), c.reshape(2, 1)))
e1, e3 = math.exp(-1), math.exp(-3)
has('l14', 'screens[3].prose', f'{e1:.5f}', f'{e3:.5f}')
near('l14', 'screens[3].widget.answer', 0.5 * (e1 + e3), 5e-5); has('l14', 'screens[3].feedback.correct', f'{0.5 * (e1 + e3):.4f}', f'{0.5 * (e1 - e3):.4f}')
w = wrongs('l14', 'screens[3].widget.wrong'); check('l14 s3 slips', abs(w['diag'] - math.exp(-2)) < 5e-5 and abs(w['nohalf'] - (e1 + e3)) < 5e-5 and abs(w['slow'] - e1) < 5e-5)
# Fix pass (round 3 finding 3): the printed inputs are read from the prose; every printed half-sum must equal
# round(arithmetic on those inputs, 4) with no half-unit tie, and must also round the exact value.
_pin = [float(v) for v in re.findall(r'\\approx (\d\.\d+)', get('l14', 'screens[3].prose'))]
check('l14 s3 prose prints e^-1 and e^-3', len(_pin) == 2 and abs(_pin[0] - e1) <= 5e-6 and abs(_pin[1] - e3) <= 5e-6, str(_pin))
_hp, _hm = (_pin[0] + _pin[1]) / 2, (_pin[0] - _pin[1]) / 2
NOTES.append(f'l14 s3/s6 printed inputs {_pin}: half-sum {_hp:.6f}, half-difference {_hm:.6f}; exact {0.5 * (e1 + e3):.6f} and {0.5 * (e1 - e3):.6f}')
check('l14 s3/s6 half-sum and half-difference of the printed inputs are not half-unit ties', abs(abs(_hp * 1e4 % 1) - 0.5) > 0.01 and abs(abs(_hm * 1e4 % 1) - 0.5) > 0.01)
_ins = f'{_pin[0]:.5f} + {_pin[1]:.5f}', f'{_pin[0]:.5f} - {_pin[1]:.5f}'
for _p in ('screens[3].widget.accept', 'screens[3].hints[2].text', 'screens[3].explain.text'): has('l14', _p, _ins[0], f'{round(_hp, 4):.4f}')
has('l14', 'screens[3].explain.text', _ins[1], f'{round(_hm, 4):.4f}'); has('l14', 'screens[6].hints[2].text', _ins[1], f'{round(_hm, 4):.4f}')
check('l14 s3/s6 printed 0.2088 and 0.1590 round both the printed-input arithmetic and the exact values', f'{_hp:.4f}' == f'{0.5 * (e1 + e3):.4f}' == '0.2088' and f'{_hm:.4f}' == f'{0.5 * (e1 - e3):.4f}' == '0.1590')
lacks('l14', 'screens[3].hints[2].text', '0.3679 + 0.0498'); lacks('l14', 'screens[6].hints[2].text', '0.3679 - 0.0498')
check('l14 s3 is the first column of e^A', np.allclose(expm(A)[:, 0], [0.5 * (e1 + e3), 0.5 * (e1 - e3)]))
check('l14 s4 sum is e^-t', all(abs((expm(A * t) @ u0).sum() - math.exp(-t)) < 1e-12 for t in np.linspace(0, 3, 13)))
near('l14', 'screens[4].widget.answer', math.log(2), 5e-5)
w = wrongs('l14', 'screens[4].widget.wrong'); check('l14 s4 slips', abs(w['fast'] - math.log(2) / 3) < 5e-4 and abs(w['diag'] - math.log(2) / 2) < 5e-5 and w['one'] == 1)
ok = True; slow_ok = True
for t in range(400):  # every solution decays exactly when every real part is negative; the slowest mode sets the long-run rate
    n = int(rng0.integers(2, 5)); A0 = rng0.standard_normal((n, n)) - rng0.uniform(0, 2.5) * np.eye(n)
    lam = np.linalg.eigvals(A0); a = lam.real.max()
    if abs(a) < 0.05: continue
    Tbig = 60 / abs(a); nrm = np.linalg.norm(expm(A0 * Tbig), 2)
    ok &= (nrm < 1e-6) == (a < 0)
    if a < 0:
        v0 = rng0.standard_normal(n); t1 = 25 / abs(a); r = np.linalg.norm(expm(A0 * (t1 + 1)) @ v0) / np.linalg.norm(expm(A0 * t1) @ v0)
        if np.isreal(lam[np.argmax(lam.real)]) and (np.sort(lam.real)[-1] - np.sort(lam.real)[-2]) > 0.3: slow_ok &= abs(math.log(r) - a) < 0.02
check('l14 s4 stability reads off the real parts (400 random systems)', ok)
check('l14 s4 the eigenvalue nearest 0 sets the long-run decay rate', slow_ok)
Rm = np.array([[0, -1], [1, 0.]])
check('l14 s5 rotation generator gives a circle', all(np.allclose(expm(Rm * t) @ u0, [math.cos(t), math.sin(t)]) for t in np.linspace(0, 7, 15)))
check('l14 s5 key', correct_ids('l14', 'screens[5].widget.options') == ['circle'])
EA = expm(A); has('l14', 'screens[6].widget.options[0].text', f'{EA[0, 1]:.4f}'); has('l14', 'screens[6].explain.text', f'{math.exp(-2):.4f}', f'{math.e:.4f}', f'{EA[0, 0]:.4f}', f'{EA[0, 1]:.4f}')
check('l14 s6 entrywise exp is not e^A', not np.allclose(np.exp(A), EA) and correct_ids('l14', 'screens[6].widget.options') == ['right'])
check('l14 s7 order', get('l14', 'screens[7].widget.answer') == ['series', 'powers', 'pull', 'diag', 'done'])
ok = True
for t in range(100):
    A0 = rng0.standard_normal((3, 3)); lam, V = np.linalg.eig(A0); tt = rng0.uniform(0, 2)
    ok &= np.allclose((V @ np.diag(np.exp(lam * tt)) @ np.linalg.inv(V)).real, expm(A0 * tt), atol=1e-8)
    h = 1e-6; ok &= np.allclose((expm(A0 * (tt + h)) - expm(A0 * (tt - h))) / (2 * h), A0 @ expm(A0 * tt), atol=1e-4)
check('l14 s7 X e^(Lambda t) X^-1 equals the series, and d/dt e^(At) = A e^(At)', ok)
vals, Xn = np.linalg.eig(A)
lines = get('l14', 'screens[8].canvas.params.lines')
check('l14 s8 console matches NumPy', lines[2] == repr(vals) and lines[4] + '\n' + lines[5] == repr(np.diag(np.exp(vals * 1.0)).round(4)), repr(vals))
Qg = np.array([[-0.1, 0.3], [0.1, -0.3]])
has('l14', 'screens[10].prose', r'-0.1 & 0.3 \\ 0.1 & -0.3')
check('l14 s10 generator eigenvalues 0 and -0.4', np.allclose(sorted(np.linalg.eigvals(Qg).real), [-0.4, 0]) and np.allclose(Qg.sum(axis=0), 0))
ok = True
for t in np.linspace(0, 40, 81):
    P = expm(Qg * t); ok &= P.min() >= -1e-12 and np.allclose(P.sum(axis=0), 1)
    fns = {f['id']: f['expr'] for f in get('l14', 'screens[10].canvas.params.functions')}
    if t <= 10: ok &= abs(fx(fns['fromGood'], x=t) - P[0, 0]) < 1e-12 and abs(fx(fns['fromBad'], x=t) - P[0, 1]) < 1e-12
check('l14 s10 P(t) is a Markov matrix and the curves are its entries', ok)
P1 = expm(Qg); near('l14', 'screens[10].widget.answer', P1[1, 0], 5e-5)
w = wrongs('l14', 'screens[10].widget.wrong'); check('l14 s10 slips', w['rate'] == 0.1 and abs(w['noreturn'] - (1 - math.exp(-0.1))) < 5e-5 and w['steady'] == 0.25)
has('l14', 'screens[10].hints[2].text', f'{math.exp(-0.4):.4f}', f'{1 - math.exp(-0.4):.4f}', f'{P1[1, 0]:.4f}'); has('l14', 'screens[10].feedback.correct', f'{P1[0, 0]:.4f}')
has('l14', 'screens[10].explain.text', f'{math.log(2) / 0.4:.2f}', f'{math.exp(-0.4):.3f}', '0.85')
check('l14 s10 steady state', np.allclose(expm(Qg * 200)[:, 0], [0.75, 0.25]) and np.allclose(Qg @ [3, 1], 0) and np.allclose(Qg @ [1, -1], [-0.4, 0.4]))
near('l14', 'quiz[0].widget.answer', math.log(2) / 0.5, 5e-5); check('l14 q-half slip', abs(wrongs('l14', 'quiz[0].widget.wrong')['fast'] - math.log(2) / 4) < 5e-5)
check('l14 quiz keys', correct_ids('l14', 'quiz[1].widget.options') == ['grow'] and correct_ids('l14', 'quiz[2].widget.options') == ['right'] and correct_ids('l14', 'quiz[3].widget.options') == ['const'])
check('l14 q-diag e^A of a diagonal matrix', np.allclose(expm(np.diag([-1., 2.])), np.diag([math.exp(-1), math.exp(2)])))

# ============================================================ l15 Cholesky
S = mat('l15', 'screens[0].canvas.params.matrices', 'S'); L = np.linalg.cholesky(S)
check('l15 s0 key a b c', np.allclose([r[0] for r in table('l15', 'screens[0].widget.rows')], [L[0, 0], L[1, 0], L[1, 1]]))
rho = S[0, 1] / math.sqrt(S[0, 0] * S[1, 1]); sl = get('l15', 'screens[1].widget')
check('l15 s1 slider key', abs(sl['answer'] - rho) < 5e-5 and abs(get('l15', 'screens[1].canvas.params.sim.sy') - math.sqrt(5)) < 1e-6)
check('l15 s1 slips sit in their bands and outside the key band', all(wr['from'] <= v <= wr['to'] for wr, v in zip(sl['wrong'], (2 / 5, 0.5))) and all(abs(v - rho) > sl['tol'] for v in (0.4, 0.5)))
S3 = mat('l15', 'screens[2].canvas.params.matrices', 'S'); L3 = np.linalg.cholesky(S3)
check('l15 s2 key L 3x3', np.allclose(mat('l15', 'screens[2].canvas.params.matrices', 'L'), L3) and np.allclose([x for r in table('l15', 'screens[2].widget.rows') for x in r], [2, 1, 2, 1, 1, 2]))
Sv = mat('l15', 'screens[3].canvas.params.matrices', 'S'); Lv = np.linalg.cholesky(Sv)
check('l15 s3 Sigma from vols', np.allclose(Sv, [[0.2 ** 2, 0.5 * 0.2 * 0.3], [0.5 * 0.2 * 0.3, 0.3 ** 2]]))
near('l15', 'screens[3].widget.answer', Lv[1, 1], 5e-5); has('l15', 'screens[3].hints[2].text', f'{Lv[1, 1]:.4f}', '0.0675')
check('l15 s3 slips', wrongs('l15', 'screens[3].widget.wrong') == {'vol': 0.3, 'nosqrt': 0.0675, 'var': 0.09})
S4 = mat('l15', 'screens[4].canvas.params.matrices', 'S'); L4 = np.linalg.cholesky(S4)
check('l15 s4 pivots and key', np.allclose(mat('l15', 'screens[4].canvas.params.matrices', 'U'), [[9, 3], [0, 5 - 3 * 3 / 9]]) and get('l15', 'screens[4].widget.answer') == L4[1, 1] and np.allclose(L4, [[3, 0], [1, 2]]))
has('l15', 'screens[4].hints[1].text', r'5 - \tfrac13 \times 3'); check('l15 s4 fixed hint arithmetic', abs(5 - (1 / 3) * 3 - 4) < 1e-12)
w = wrongs('l15', 'screens[4].widget.wrong'); check('l15 s4 slips', abs(w['raw'] - math.sqrt(5)) < 5e-5 and w['pivot'] == 4 and w['l21'] == 1)
ok = True
for t in range(200):  # Cholesky diagonal squared equals the elimination pivots; fails exactly off positive definite
    n = int(rng0.integers(2, 5)); G = rng0.standard_normal((n, n)); P0 = G @ G.T + 0.1 * np.eye(n)
    U0 = P0.copy()
    for i in range(n):
        for j in range(i + 1, n): U0[j] -= U0[j, i] / U0[i, i] * U0[i]
    ok &= np.allclose(np.diag(U0), np.diag(np.linalg.cholesky(P0)) ** 2)
    Ind = P0 - (np.linalg.eigvalsh(P0)[0] + 0.5) * np.eye(n)
    try: np.linalg.cholesky(Ind); ok = False
    except np.linalg.LinAlgError: pass
check('l15 s4 pivots are the squared diagonal of L; an indefinite matrix has no factor', ok)
Lt = mat('l15', 'screens[5].canvas.params.matrices', 'L'); b = np.array([6., 9.]); y = np.linalg.solve(Lt, b); wv = np.linalg.solve(Lt.T, y)
check('l15 s5 key', np.allclose([r[0] for r in table('l15', 'screens[5].widget.rows')], [y[0], y[1], wv[1], wv[0]]) and np.allclose(Lt @ Lt.T @ wv, b))
L6 = mat('l15', 'screens[6].canvas.params.matrices', 'L'); LtL = L6.T @ L6
has('l15', 'screens[6].widget.options[0].text', f'{LtL[0, 0]:.4f}', f'{LtL[0, 1]:.4f}', f'{LtL[1, 1]:.4f}')
check('l15 s6 key', correct_ids('l15', 'screens[6].widget.options') == ['right'])
Z = np.random.default_rng(15).standard_normal((400000, 2))
c1 = np.cov((Z @ L6.T).T); c2 = np.cov((Z @ L6).T)  # rows L z and rows L^T z
check('l15 s6/s7 Monte Carlo: Cov(Lz) = L L^T and Cov(L^T z) = L^T L (400,000 draws)', np.abs(c1 - L6 @ L6.T).max() < 6e-4 and np.abs(c2 - LtL).max() < 6e-4 and np.abs(c2 - L6 @ L6.T).max() > 0.005)
check('l15 s7 order', get('l15', 'screens[7].widget.answer') == ['def', 'sub', 'tr', 'lin', 'id'])
wv = np.array([0.6, 0.4]); pv = wv @ Sv @ wv; sd = 1e6 * math.sqrt(pv / 252)
has('l15', 'screens[10].prose', f'{pv:.4f}'); near('l15', 'screens[10].widget.answer', 2.33 * sd, 0.5)
has('l15', 'screens[10].hints[1].text', f'{pv / 252:.8f}', f'{math.sqrt(pv / 252):.6f}'); has('l15', 'screens[10].hints[2].text', f'{sd:,.0f}'.replace(',', '{,}'), f'{2.33 * sd:,.0f}'.replace(',', '{,}'))
w = wrongs('l15', 'screens[10].widget.wrong')
check('l15 s10 slips', abs(w['sd'] - sd) < 0.5 and abs(w['annual'] - 2.33e6 * math.sqrt(pv)) < 0.5 and abs(w['nocov'] - 2.33e6 * math.sqrt((0.36 * 0.04 + 0.16 * 0.09) / 252)) < 0.5)
Ld = np.linalg.cholesky(Sv / 252); qs = []
for seed in [2024] + list(range(1, 41)):
    Rr = np.random.default_rng(seed).standard_normal((100000, 2)) @ Ld.T; qs.append(float(np.quantile(1_000_000 * (Rr @ [0.6, 0.4]), 0.01)))
con = get('l15', 'screens[10].canvas.params.lines')
check('l15 s10 console figure reproduces (default_rng(2024), found by search)', round(qs[0]) == int(con[-1]), f'{round(qs[0])} vs {con[-1]}')
sdq = float(np.std(qs[1:])); true_q = -stats.norm.ppf(0.99) * sd
check('l15 s10 Monte Carlo: the 1% quantile of 100,000 days is noisy by about 150 pounds (40 fresh seeds)', 100 < sdq < 220 and abs(np.mean(qs[1:]) - true_q) < 100, f'sd {sdq:.0f}')
check('l15 s10 formula and simulation agree within sampling error', abs(-int(con[-1]) - get('l15', 'screens[10].widget.answer')) < 2 * sdq)
near('l15', 'quiz[0].widget.answer', math.sqrt(0.75), 5e-4); near('l15', 'quiz[1].widget.answer', 5); near('l15', 'quiz[3].widget.answer', 1 - 1.2 ** 2)
check('l15 quiz keys', correct_ids('l15', 'quiz[2].widget.options') == ['zero'])
try: np.linalg.cholesky(np.ones((2, 2))); check('l15 q-psd standard routine stops on the singular matrix', False)
except np.linalg.LinAlgError: check('l15 q-psd standard routine stops on the singular matrix', True)
check('l15 q-psd a zero-diagonal factor exists', np.allclose(np.array([[1, 0], [1, 0.]]) @ np.array([[1, 0], [1, 0.]]).T, np.ones((2, 2))))
check('l15 q-suspect portfolio variance', abs(np.array([1, -1]) @ np.array([[1, 1.2], [1.2, 1]]) @ np.array([1, -1]) + 0.4) < 1e-12)

# ============================================================ l16 multivariate normal
pts = get('l16', 'screens[0].canvas.params.points'); pa = next(p for p in pts if p['id'] == 'A'); pb = next(p for p in pts if p['id'] == 'B')
S6 = np.array([[1, 0.6], [0.6, 1]]); d2 = lambda p, S_: float(np.array([p['x'], p['y']]) @ np.linalg.solve(S_, [p['x'], p['y']]))
cv = get('l16', 'screens[0].explain.canvas.curves')
check('l16 s0 contours pass through A and B', abs(fx(cv[0]['implicit'], x=pa['x'], y=pa['y'])) < 1e-9 and abs(fx(cv[1]['implicit'], x=pb['x'], y=pb['y'])) < 1e-9)
check('l16 s0 implicit form is x^T Sigma^-1 x', abs(fx(cv[0]['implicit'], x=0.7, y=-0.3) + 5 - d2({'x': 0.7, 'y': -0.3}, S6)) < 1e-9)
check('l16 s0 B is the rarer day though A is farther', d2(pb, S6) > d2(pa, S6) and math.hypot(pa['x'], pa['y']) > math.hypot(pb['x'], pb['y']) and get('l16', 'screens[0].widget.answer') == ['B'])
dots = np.array([[p['x'], p['y']] for p in pts if p['id'] not in ('A', 'B')])
check('l16 s0 plotted cloud has correlation near 0.6', abs(np.corrcoef(dots.T)[0, 1] - 0.6) < 0.1)
NOTES.append(f'l16 s0 hint: a day at or beyond B has chance exp(-3.6) = {math.exp(-d2(pb, S6) / 2):.4f}, one day in {1 / math.exp(-d2(pb, S6) / 2):.0f} (the contour measure; the hint now speaks of moves that large in opposite directions)')
_q = stats.multivariate_normal([0, 0], [[1, -0.6], [-0.6, 1]]).cdf([-1.2, -1.2])
NOTES.append(f'l16 s0 hint: opposite-sign days at correlation 0.6 have chance arccos(0.6)/pi = {math.acos(0.6) / math.pi:.3f}; a day at least 1.2 sd each way in opposite directions has chance {2 * _q:.5f}')
check('l16 s0 hint: a day like B, 1.2 sd or more each in opposite directions, is rare (under 1 in 500)', 2 * _q < 0.002)
# Fix pass (round 3 finding 4): the hint claims rarity for moves of B's size in opposite directions, not for opposite signs
has('l16', 'screens[0].hints[2].text', '(1.2, -1.2)', 'each stock moved 1.2 sd, in opposite directions', 'correlation of 0.6', 'moves that large in opposite directions')
lacks('l16', 'screens[0].hints[2].text', 'almost never')
check('l16 s0 B is at (1.2, -1.2)', abs(pb['x'] - 1.2) < 1e-9 and abs(pb['y'] + 1.2) < 1e-9)
check('l16 s0 opposite signs alone are common (about 0.30), so the hint must not claim that', abs(math.acos(0.6) / math.pi - 0.2952) < 1e-3)
near('l16', 'screens[1].widget.answer', 0.6 * 2); check('l16 s1 slips', wrongs('l16', 'screens[1].widget.wrong') == {'same': 2, 'rho': 0.6, 'inv': round(2 / 0.6, 4)})
Sg = np.array([[1, 0.75], [0.75, 2.25]]); Lg = np.linalg.cholesky(Sg); xd = np.array([2., -1.]); wsol = np.linalg.solve(Lg, xd)
check('l16 s2 Sigma from vols', np.allclose(Sg, [[1, 0.5 * 1.5], [0.5 * 1.5, 1.5 ** 2]]) and abs(Lg[1, 1] ** 2 - 1.6875) < 1e-12)
has('l16', 'screens[2].prose', f'{Lg[1, 1]:.3f}', r'\sqrt{1.6875}')
check('l16 s2 key w', np.allclose([r[0] for r in table('l16', 'screens[2].widget.rows')], wsol, atol=5e-5))
has('l16', 'screens[2].feedback.byKey.r1c1', f'{wsol[1]:.4f}', f'{-2.5 / 1.299:.4f}')
check('l16 s2 rounded-root value is inside the tolerance', abs(-2.5 / 1.299 - get('l16', 'screens[2].widget.rows[1][1].answer')) <= get('l16', 'screens[2].widget.rows[1][1].tol.abs'))
dd = float(xd @ np.linalg.solve(Sg, xd)); near('l16', 'screens[3].widget.answer', math.sqrt(dd), 5e-5)
has('l16', 'screens[3].hints[1].text', f'{wsol[1] ** 2:.4f}'); has('l16', 'screens[3].hints[2].text', f'{dd:.4f}', f'{math.sqrt(dd):.4f}')
w = wrongs('l16', 'screens[3].widget.wrong'); check('l16 s3 slips', abs(w['z'] - math.hypot(2, 1 / 1.5)) < 5e-5 and abs(w['raw'] - math.sqrt(5)) < 5e-5 and abs(w['square'] - dd) < 5e-5)
near('l16', 'screens[4].widget.answer', math.exp(-dd / 2), 5e-5)
w = wrongs('l16', 'screens[4].widget.wrong')
check('l16 s4 slips', abs(w['onedim'] - 2 * stats.norm.sf(2)) < 5e-5 and abs(w['tail'] - 2 * stats.norm.sf(math.sqrt(dd))) < 5e-5 and abs(w['half'] - math.exp(-dd)) <= get('l16', 'screens[4].widget.wrong[2].tol.abs'))
has('l16', 'screens[4].feedback.correct', f'{1 / math.exp(-dd / 2):.0f}'); has('l16', 'screens[4].explain.text', f'{1 / (2 * stats.norm.sf(2)):.0f}')
Zb = np.random.default_rng(16).standard_normal((4_000_000, 2)); Xb = Zb @ Lg.T
dq = np.einsum('ij,ij->i', Xb, np.linalg.solve(Sg, Xb.T).T); frac = float((dq >= dd).mean())
check('l16 s4 Monte Carlo: P(d^2 >= 7.70) = exp(-d^2/2) for a bivariate normal (4,000,000 draws)', abs(frac - math.exp(-dd / 2)) < 4 * math.sqrt(0.0212 * 0.98 / 4e6) and abs(frac - 0.0455) > 0.02 and abs(frac - 0.0055) > 0.01, f'{frac:.5f}')
check('l16 s4 density constant', abs(stats.multivariate_normal([0, 0], Sg).pdf([0, 0]) - 1 / (2 * math.pi * math.sqrt(np.linalg.det(Sg)))) < 1e-12)
r_ = -0.5; Yc = r_ * Zb[:, 0] + math.sqrt(1 - r_ ** 2) * Zb[:, 1]; sel = np.abs(Zb[:, 0] + 3) < 0.05
check('l16 s5 key', np.allclose([r[0] for r in table('l16', 'screens[5].widget.rows')], [r_ * -3, math.sqrt(1 - r_ ** 2)], atol=5e-4))
check('l16 s5 Monte Carlo: given x near -3 the mean is 1.5 and the sd 0.866', sel.sum() > 1000 and abs(Yc[sel].mean() - 1.5) < 0.08 and abs(Yc[sel].std() - 0.866) < 0.06, f'{sel.sum()} {Yc[sel].mean():.3f} {Yc[sel].std():.3f}')
sel2 = np.abs(Zb[:, 0] - 0.5) < 0.05; check('l16 s5 Monte Carlo: the conditional sd is the same at another x', abs(Yc[sel2].std() - 0.866) < 0.01)
Xs = Zb[:, 0]; Sg_ = np.where(Zb[:, 1] > 0, 1.0, -1.0); Ys = Sg_ * Xs  # an independent fair sign
check('l16 s6 Monte Carlo: Y = SX is standard normal and uncorrelated with X', abs(np.corrcoef(Xs, Ys)[0, 1]) < 0.003 and stats.kstest(Ys[:200000], 'norm').pvalue > 0.001)
check('l16 s6 Monte Carlo: X + Y is 0 half the time, and |Y| = |X|', abs(float((Xs + Ys == 0).mean()) - 0.5) < 0.002 and np.array_equal(np.abs(Xs), np.abs(Ys)) and abs(np.corrcoef(np.abs(Xs), np.abs(Ys))[0, 1] - 1) < 1e-12)
p6 = np.array([[p['x'], p['y']] for p in get('l16', 'screens[6].canvas.params.points')]); check('l16 s6 dots lie on the two lines', np.allclose(np.abs(p6[:, 0]), np.abs(p6[:, 1])))
check('l16 s6 key', correct_ids('l16', 'screens[6].widget.options') == ['no'])
check('l16 s7 order', get('l16', 'screens[7].widget.answer') == ['rec', 'fix', 'ind', 'mean', 'var'])
ok = True
for t in range(100):  # Cholesky entries of a 2x2 covariance, and slope = Sigma12 / Sigma11
    sx, sy = rng0.uniform(0.5, 3, 2); r = rng0.uniform(-0.95, 0.95); S0 = np.array([[sx * sx, r * sx * sy], [r * sx * sy, sy * sy]])
    ok &= np.allclose(np.linalg.cholesky(S0), [[sx, 0], [r * sy, sy * math.sqrt(1 - r * r)]]) and abs(S0[1, 0] / S0[0, 0] - r * sy / sx) < 1e-12 and abs(S0[1, 1] - S0[1, 0] ** 2 / S0[0, 0] - sy * sy * (1 - r * r)) < 1e-12
check('l16 s7 L entries and conditional formulas', ok)
near('l16', 'screens[10].widget.answer', Sg[1, 0] / Sg[0, 0] * -3 / 100)
check('l16 s10 slips', wrongs('l16', 'screens[10].widget.wrong') == {'norho': -0.045, 'same': -0.03, 'rhoonly': -0.015, 'sign': 0.0225})
csd = math.sqrt(Sg[1, 1] - Sg[1, 0] ** 2 / Sg[0, 0])
has('l16', 'screens[10].feedback.correct', f'{csd:.2f}', f'{-2.25 - round(2 * csd, 2):.2f}', f'{-2.25 + round(2 * csd, 2):.2f}'); has('l16', 'screens[10].explain.text', f'{2 * csd:.2f}')
near('l16', 'quiz[0].widget.answer', math.sqrt(2), 5e-5); near('l16', 'quiz[1].widget.answer', 0.8 * 5 / 2 * 4); has('l16', 'quiz[1].explain.text', '= 3')
check('l16 q-cond slips', wrongs('l16', 'quiz[1].widget.wrong') == {'rho': 3.2, 'ratio': 10, 'prod': 16})
hv = np.array([0.5, 0.5]); near('l16', 'quiz[3].widget.answer', hv @ Sg @ hv); has('l16', 'quiz[3].feedback.correct', f'{math.sqrt(hv @ Sg @ hv):.2f}')
check('l16 q-port slips', wrongs('l16', 'quiz[3].widget.wrong') == {'nocov': 0.8125, 'sum': 3.25, 'mean': 2.375, 'decimal': 0.00011875})
check('l16 q-rho1 key', correct_ids('l16', 'quiz[2].widget.options') == ['sing'])

# ============================================================ l17 pseudoinverse
Xd = mat('l17', 'screens[1].canvas.params.matrices', 'X'); yd = np.array([1., 2., 2.]); Xp = np.linalg.pinv(Xd); bmin = Xp @ yd
check('l17 s0 target is X+ y', np.allclose(get('l17', 'screens[0].widget.points[0].target'), bmin, atol=5e-5))
has('l17', 'screens[0].explain.text', f'{11 / 14:.3f}', f'{np.linalg.norm(bmin):.3f}')
check('l17 s0 every best fit has b1 + b2 = 11/14', np.allclose(Xd.T @ Xd @ [0.3, 11 / 14 - 0.3], Xd.T @ yd))
check('l17 s1 normal equations', np.allclose(mat('l17', 'screens[1].canvas.params.matrices', 'G'), Xd.T @ Xd) and np.allclose(Xd.T @ yd, [11, 11]) and correct_ids('l17', 'screens[1].widget.options') == ['sing'])
try: np.linalg.inv(Xd.T @ Xd); check('l17 s1 NumPy inv raises Singular matrix', False)
except np.linalg.LinAlgError as e: check('l17 s1 NumPy inv raises Singular matrix', 'Singular matrix' in str(e))
sv = np.linalg.svd(Xd, compute_uv=False); near('l17', 'screens[2].widget.answer', sv[0], 5e-5); has('l17', 'screens[2].explain.text', f'{1 / sv[0]:.3f}')
w = wrongs('l17', 'screens[2].widget.wrong'); check('l17 s2 slips', w['sq'] == 28 and abs(w['half'] - math.sqrt(14)) < 5e-5 and w['trace'] == 14)
check('l17 s3 key', np.allclose([r[0] for r in table('l17', 'screens[3].widget.rows')], np.diag(np.linalg.pinv(np.diag([3., 0, 2]))), atol=5e-5))
check('l17 s4 X+ and key', np.allclose(mat('l17', 'screens[4].canvas.params.matrices', 'Xp') / 28, Xp) and abs(get('l17', 'screens[4].widget.answer') - bmin[0]) < 5e-5)
w = wrongs('l17', 'screens[4].widget.wrong'); check('l17 s4 slips', abs(w['sum'] - 11 / 14) < 5e-5 and abs(w['first'] - 1 / 28) < 5e-5)
Pj = Xd @ Xp; check('l17 s5 X X+ and X+ X are the projections', np.allclose(mat('l17', 'screens[5].canvas.params.matrices', 'P') / 14, Pj) and np.allclose(Pj @ Pj, Pj) and np.allclose(Xp @ Xd, 0.5 * np.ones((2, 2))))
near('l17', 'screens[5].widget.answer', (Pj @ yd)[2], 5e-5)
# Fix pass (round 3 finding 5): every least-squares solution gives the same fitted vector
_ns = np.array([1., -1.]); _fits = [Xd @ (bmin + s * _ns) for s in np.linspace(-5, 5, 21)]
check('l17 s5 every least-squares beta gives the fitted vector 11/14 (1, 2, 3)', all(np.allclose(Xd.T @ Xd @ (bmin + s * _ns), Xd.T @ yd) for s in np.linspace(-5, 5, 21)) and all(np.allclose(f_, 11 / 14 * np.array([1, 2, 3])) for f_ in _fits))
has('l17', 'screens[5].explain.text', r'\tfrac{11}{14}(1, 2, 3)', 'Every least-squares solution', 'same fitted vector, not only the shortest'); lacks('l17', 'screens[5].explain.text', 'leaves the projection unchanged')
check('l17 s5 slip', abs(wrongs('l17', 'screens[5].widget.wrong')['proj'] - 9 / 14) < 5e-5)
Xn = np.array([[1, 1], [2, 2], [3, 3.000001]]); sn = np.linalg.svd(Xn, compute_uv=False); bn = np.linalg.pinv(Xn) @ yd
cs = get('l17', 'screens[6].canvas.state')
check('l17 s6 singular values and reciprocal', abs(cs['values']['sv']['s1'] - sn[0]) < 5e-5 and abs(cs['values']['sv']['s2'] / sn[1] - 1) < 1e-3 and abs(cs['values']['inv']['s2'] / (1 / sn[1]) - 1) < 1e-3)
has('l17', 'screens[6].prose', '5.29', '0.00000042'); has('l17', 'screens[6].canvas.state.caption', '2{,}366{,}432')
check('l17 s6 coefficients about +1,000,001 and -1,000,000', abs(bn[0] - 1000001) < 5 and abs(bn[1] + 1000000) < 5 and correct_ids('l17', 'screens[6].widget.options') == ['huge'])
check('l17 s6 cut-off restores 0.3929', np.allclose(np.linalg.pinv(Xn, rcond=1e-5) @ yd, bmin, atol=5e-5) and abs(sn[1] / sn[0] - 8e-8) < 5e-9)
U_, s_, Vt_ = np.linalg.svd(Xn, full_matrices=False); check('l17 s6 leftover along the tiny direction is about 0.6', abs(abs(U_[:, 1] @ yd) - 0.6) < 0.05)
big = 0; stable = 0
for t in range(300):  # stability under small changes of the data, with and without a cut-off
    Xr = Xd + 1e-7 * np.random.default_rng(1700 + t).standard_normal(Xd.shape)
    big += np.abs(np.linalg.pinv(Xr, rcond=1e-15) @ yd).max() > 100; stable += np.abs(np.linalg.pinv(Xr, rcond=1e-5) @ yd - bmin).max() < 1e-3
check('l17 s6/s10 Monte Carlo: uncut coefficients blow up, cut ones stay at 0.3929 (300 perturbed copies)', big > 285 and stable == 300, f'{big} {stable}')
check('l17 s7 order', get('l17', 'screens[7].widget.answer') == ['ata', 'inv', 'mul', 'sim', 'name'])
ok = True
for t in range(100):
    A0 = rng0.standard_normal((5, 3)); ok &= np.allclose(np.linalg.pinv(A0), np.linalg.inv(A0.T @ A0) @ A0.T)
    Sq = rng0.standard_normal((3, 3)); ok &= np.allclose(np.linalg.pinv(Sq), np.linalg.inv(Sq), atol=1e-6)
    Wd = rng0.standard_normal((2, 4)); ok &= np.allclose(np.linalg.pinv(Wd), Wd.T @ np.linalg.inv(Wd @ Wd.T))
    Rk = rng0.standard_normal((5, 2)) @ rng0.standard_normal((2, 4)); bb = rng0.standard_normal(5); x0 = np.linalg.pinv(Rk) @ bb
    nul = np.linalg.svd(Rk)[2][2:].T @ rng0.standard_normal(2)
    ok &= np.allclose(Rk.T @ (Rk @ x0 - bb), 0, atol=1e-8) and np.linalg.norm(x0 + nul) > np.linalg.norm(x0) and np.allclose(Rk @ (x0 + nul), Rk @ x0)
check('l17 s4/s7 pinv is the shortest least-squares solution; equals (A^T A)^-1 A^T, A^-1, A^T (A A^T)^-1 in their cases', ok)
Xh = np.array([[float(v) for v in r[1:4]] for r in get('l17', 'screens[10].canvas.params.rows')]); yh = np.array([float(r[4]) for r in get('l17', 'screens[10].canvas.params.rows')])
hed = {'min': (1, 2, 3), 'skip': (-1, 0, 5), 'gross': (0, 1, 4), 'mix': (2, 3, 2)}
check('l17 s10 every hedge fits exactly', all(np.allclose(Xh @ h, yh) for h in hed.values()) and np.allclose(Xh[:, 2], Xh[:, 0] + Xh[:, 1]))
check('l17 s10 X+ y is (1, 2, 3) with the smallest squares', np.allclose(np.linalg.pinv(Xh) @ yh, [1, 2, 3]) and {k: sum(v * v for v in h) for k, h in hed.items()} == {'min': 14, 'skip': 26, 'gross': 17, 'mix': 17} and correct_ids('l17', 'screens[10].widget.options') == ['min'])
tt = np.linspace(-6, 6, 12001); gross = np.abs(1 + tt) + np.abs(2 + tt) + np.abs(3 - tt); check('l17 s10 smallest gross size on the whole line is 5', abs(gross.min() - 5) < 1e-9)
has('l17', 'screens[10].widget.options[2].text', 'smallest gross size, 5')
near('l17', 'quiz[0].widget.answer', 1 / 0.5); near('l17', 'quiz[1].widget.answer', 0.25); near('l17', 'quiz[3].widget.answer', sum(v >= 1e-4 * 12 for v in (12, 3, 0.000002)))
has('l17', 'quiz[3].explain.text', '500{,}000'); check('l17 q-full key', correct_ids('l17', 'quiz[2].widget.options') == ['right'])
has('l17', 'screens[1].prose', 'lesson 10 (The normal equations)'); has('l17', 'screens[5].prose', 'lesson 6 (The projection matrix)')
ls = json.load(open(os.path.join(APP, 'content', 'courses', 'least-squares', 'course.json'), encoding='utf-8')); order = [l for lv in ls['levels'] for l in lv['lessons']]
check('l17 pointers into Orthogonality and Least Squares', ls['name'] == 'Orthogonality and Least Squares' and ls['lessonNames'][order[9]] == 'The normal equations' and ls['lessonNames'][order[5]] == 'The projection matrix', ls['name'])

# ============================================================ review-4
near('rev', 'items[0].widget.answer', max(np.roots([1, -9, 14]))); check('rev r-notsim key', correct_ids('rev', 'items[1].widget.options') == ['shear'])
Ar = np.array([[-3, 1], [1, -3.]]); lam = np.sort(np.linalg.eigvals(Ar).real); near('rev', 'items[2].widget.answer', math.log(2) / -lam[1], 5e-5)
w = wrongs('rev', 'items[2].widget.wrong'); check('rev r-halflife slips', abs(w['fast'] - math.log(2) / 4) < 5e-5 and abs(w['diag'] - math.log(2) / 3) < 5e-4)
Qr = np.array([[-0.5, 0.1], [0.5, -0.1]]); near('rev', 'items[3].widget.answer', expm(Qr * 500)[0, 0], 5e-5)
check('rev r-steady eigenvalues', np.allclose(sorted(np.linalg.eigvals(Qr).real), [-0.6, 0]) and np.allclose(Qr @ [1, 5], 0))
near('rev', 'items[4].widget.answer', np.linalg.cholesky(np.array([[9, 6], [6, 13.]]))[1, 1]); check('rev r-chol slip', abs(wrongs('rev', 'items[4].widget.wrong')['noL21'] - math.sqrt(13)) < 5e-5)
Lr = np.array([[3, 0], [1, 2.]]); near('rev', 'items[5].widget.answer', (Lr @ Lr.T)[0, 1])
near('rev', 'items[6].widget.answer', math.sqrt(np.array([2, 2]) @ np.linalg.solve(np.diag([1., 4]), [2, 2])), 5e-5)
near('rev', 'items[7].widget.answer', 0.5 * 3 / 2 * 4); has('rev', 'items[7].explain.text', f'{3 * math.sqrt(0.75):.2f}')
near('rev', 'items[8].widget.answer', sum(v >= 1e-6 * 8 for v in (8, 0.5, 1e-9)))
xr = np.linalg.pinv(np.diag([2., 0, 5])) @ [4, 3, 10]; near('rev', 'items[9].widget.answer', np.linalg.norm(xr), 5e-5)
w = wrongs('rev', 'items[9].widget.wrong'); check('rev r-pinv slips', abs(w['copy'] - np.linalg.norm([2, 3, 2])) < 5e-5 and abs(w['b'] - np.linalg.norm([4, 3, 10])) < 5e-5)

# ============================================================ homework-4
near('hw', 'items[0].widget.answer', 1 + 4 + 16); check('hw h-trace slips', wrongs('hw', 'items[0].widget.wrong') == {'sq': 49, 'tr': 7, 'det': 64})
Ah = np.array([[-1, 2], [0, -3.]]); uh = expm(Ah) @ [1, 1]; near('hw', 'items[1].widget.answer', uh[0], 5e-4)
has('hw', 'items[1].explain.text', f'{uh[1]:.4f}'); w = wrongs('hw', 'items[1].widget.wrong'); check('hw h-expat slips', abs(w['slow'] - 2 / math.e) < 5e-5 and abs(w['e1'] - 1 / math.e) < 5e-5 and abs(w['fast'] - uh[1]) < 5e-5)
mats = {'a': [[-1, 5], [0, -2]], 'b': [[-1, -3], [-3, -1]], 'c': [[-2, 1], [-1, -2]], 'd': [[-3, 2], [2, -1]], 'e': [[0, -2], [2, 0]]}
check('hw h-stable key', sorted(correct_ids('hw', 'items[2].widget.options')) == sorted(k for k, m in mats.items() if np.linalg.eigvals(np.array(m, float)).real.max() < -1e-12))
ok = True
for t in range(2000):
    A0 = rng0.standard_normal((2, 2)) * 2; ok &= (np.linalg.eigvals(A0).real.max() < 0) == (np.trace(A0) < 0 and np.linalg.det(A0) > 0)
check('hw h-stable trace and determinant test on 2,000 random 2x2 matrices', ok)
Sh = np.array([[9, 3, 6], [3, 5, 4], [6, 4, 6.]]); Lh = np.linalg.cholesky(Sh); check('hw h-chol3 key', np.allclose([r[0] for r in table('hw', 'items[3].widget.rows')], [Lh[2, 1], Lh[2, 2]]) and np.allclose(Lh[:2, :2], [[3, 0], [1, 2]]))
check('hw h-order', get('hw', 'items[4].widget.answer') == ['coord', 'sub', 'inv', 'scalar', 'init', 'final'])
Ap = np.array([[1, 2], [2, 4.]]); check('hw h-pinv1 key and rank-one formula', np.allclose([r[0] for r in table('hw', 'items[5].widget.rows')], np.linalg.pinv(Ap) @ [5, 10]) and np.allclose(np.linalg.pinv(Ap), Ap.T / 25))
Sc = np.array([[4, 3], [3, 9.]]); check('hw h-cond key', np.allclose([r[0] for r in table('hw', 'items[6].widget.rows')], [0.5 + 0.75 * (-3 - 1), math.sqrt(9 - 9 / 4)], atol=5e-4))
Cm = np.array([[1, .9, .9], [.9, 1, .2], [.9, .2, 1]]); model = get('hw', 'items[9].model'); prompt = get('hw', 'items[9].prompt')
l22 = math.sqrt(0.19); l32 = (0.2 - 0.81) / l22; l33sq = 1 - 0.81 - l32 ** 2
check('hw h-long (a) Cholesky steps', all(s in model for s in (f'{l22:.4f}', f'{l32:.4f}', f'{l32 ** 2:.4f}', f'{l33sq:.3f}', '0.3721/0.19')) and abs(0.61 ** 2 - 0.3721) < 1e-12)
pw = np.array([1, -1, -1.]); ew, eV = np.linalg.eigh(Cm)
check('hw h-long (b) variance, range and eigenvalue', abs(pw @ Cm @ pw + 0.2) < 1e-12 and abs(0.81 - 0.19 - 0.62) < 1e-12 and f'{ew[0]:.3f}' in model and f'{ew[0]:.3f}' in prompt and (ew > 0).sum() == 2)
Rp = eV @ np.diag(np.where(ew < 0, 0.01, ew)) @ eV.T; dg = np.sqrt(np.diag(Rp)); Rp = Rp / np.outer(dg, dg)
check('hw h-long (c) repaired correlations', all(f'{v:.3f}' in prompt for v in (Rp[0, 1], Rp[0, 2], Rp[1, 2])) and abs(Rp[0, 1] - 0.779) < 5e-4 and abs(Rp[1, 2] - 0.233) < 5e-4)
va = pw @ Rp @ pw; check('hw h-long (c) variance, sd and VaR after the repair', f'{va:.3f}' in model and abs(1e4 * math.sqrt(0.352) - 5930) < 5 and abs(2.33 * 5930 - 13800) < 50 and '£5,930' in model and '£13,800' in model and abs(3 + 2 * (-0.779 - 0.779 + 0.233) - 0.35) < 1e-9)
on = np.ones(3); check('hw h-long (d) all-long variances', abs(on @ Cm @ on - 7) < 1e-12 and abs(3 + 2 * (0.779 + 0.779 + 0.233) - 6.58) < 5e-3 and '6.58' in model and abs(1 - math.sqrt(6.582 / 7) - 0.03) < 0.005)

# ============================================================ problems-4
Al = np.array([[-4, 2], [1, -3.]]); Ml = np.array([[1, 0], [1, 1.]]); Bl = np.linalg.inv(Ml) @ Al @ Ml
near('ps', 'items[0].parts[0].widget.answer', Bl[1, 1]); w = wrongs('ps', 'items[0].parts[0].widget.wrong'); check('ps lagoons part 1 slips', w['unchanged'] == Al[1, 1] and w['reversed'] == (Ml @ Al @ np.linalg.inv(Ml))[1, 1] and np.allclose(Bl, [[-2, 2], [0, -5]]))
check('ps lagoons part 2 key', sorted(get('ps', 'items[0].parts[1].widget.answers')) == sorted(np.round(np.linalg.eigvals(Al).real, 9)))
check('ps lagoons part 3', np.allclose(Bl @ [2, -3], [-10, 15]) and get('ps', 'items[0].parts[2].widget.answer') == '(2, -1)' and np.allclose(Ml @ [2, -3], [2, -1]) and np.allclose(np.linalg.inv(Ml) @ [2, -3], [2, -5]) and np.allclose(Al @ [2, -1], [-10, 5]))
cc = np.linalg.solve(np.array([[1, 2], [1, -1.]]), [5, 2]); check('ps lagoons part 4', np.allclose(cc, [3, 1]) and get('ps', 'items[0].parts[3].widget.answer') == '(3, 1)' and np.allclose(np.linalg.inv(Ml) @ [5, 2], [5, -3]))
u1 = expm(Al) @ [5, 2]; near('ps', 'items[0].parts[4].widget.answer', u1.sum(), 5e-4)
w = wrongs('ps', 'items[0].parts[4].widget.wrong'); e2, e5 = math.exp(-2), math.exp(-5)
check('ps lagoons part 5 slips', abs(w['coefficients-only'] - (3 * e2 + e5)) < 5e-4 and abs(w['u1-only'] - u1[0]) < 5e-4 and abs(w['rates-swapped'] - (6 * e5 + e2)) < 5e-4 and abs(w['carried'] - (2 * e2 + 3 * e5)) < 5e-4)
has('ps', 'items[0].parts[4].feedback.correct', f'{e2:.4f}', f'{e5:.4f}')
Sw = np.array([[16, 20], [20, 34.]]); Lw = np.linalg.cholesky(Sw); xw = np.array([8., 4.]); ww = np.linalg.solve(Lw, xw)
near('ps', 'items[1].parts[0].widget.answer', Lw[1, 1]); near('ps', 'items[1].parts[1].widget.answer', ww[1]); near('ps', 'items[1].parts[2].widget.answer', math.sqrt(xw @ np.linalg.solve(Sw, xw)), 5e-4)
near('ps', 'items[1].parts[3].widget.answer', math.exp(-4), 5e-5); has('ps', 'items[1].parts[3].feedback.correct', f'{1 / math.exp(-4):.0f}')
w = wrongs('ps', 'items[1].parts[0].widget.wrong'); check('ps wind part 1 slips', abs(w['no-subtract'] - math.sqrt(34)) < 5e-4 and abs(w['subtract-sigma'] - math.sqrt(14)) < 5e-4 and w['no-root'] == 9)
w = wrongs('ps', 'items[1].parts[1].widget.wrong'); check('ps wind part 2 slips', w['used-x1'] == (4 - 40) / 3 and abs(w['no-subtract'] - 4 / 3) < 5e-4 and abs(w['carried'] - -6 / math.sqrt(34)) < 5e-4)
w = wrongs('ps', 'items[1].parts[2].widget.wrong'); dz = math.hypot(8 / 4, 4 / math.sqrt(34)); check('ps wind part 3 slips', abs(w['ignore-correlation'] - dz) < 5e-4 and abs(w['carried'] - math.hypot(2, 12)) < 5e-4)
w = wrongs('ps', 'items[1].parts[3].widget.wrong'); check('ps wind part 4 slips', abs(w['used-d'] - math.exp(-math.sqrt(8) / 2)) < 5e-5 and abs(w['no-half'] - math.exp(-8)) < 5e-5 and abs(w['carried'] - math.exp(-2.114 ** 2 / 2)) < 5e-5)
Zw = np.random.default_rng(44).standard_normal((2_000_000, 2)); fw = float(((Zw ** 2).sum(axis=1) >= 8).mean())
check('ps wind Monte Carlo: P(d^2 >= 8) = exp(-4) (2,000,000 draws)', abs(fw - math.exp(-4)) < 4 * math.sqrt(0.0183 * 0.98 / 2e6), f'{fw:.5f}')
Xt = np.array([[2, 8], [1, 4], [2, 8.]]); yt = np.array([35., 17, 33]); G = Xt.T @ Xt
check('ps track parts 1 and 2', np.allclose(G, [[9, 36], [36, 144]]) and get('ps', 'items[2].parts[0].widget.answer') == 0 and abs(144 - (36 / 3) ** 2) < 1e-12 and abs(get('ps', 'items[2].parts[1].widget.answer') - np.linalg.eigvalsh(G)[1]) < 1e-9)
check('ps track parts 3 and 4', np.allclose(np.linalg.pinv(Xt) @ yt, [1, 4]) and get('ps', 'items[2].parts[2].widget.answer') == '(1, 4)' and all(np.allclose(G @ b_, Xt.T @ yt) for b_ in ([17, 0], [0, 4.25])) and get('ps', 'items[2].parts[3].widget.answer') == np.array([3, 12]) @ [1, 4])
Qm = np.array([[-0.1, 0.4], [0.1, -0.4]]); Mp = np.array([[0, 1], [1, 0.]]); Qp = np.linalg.inv(Mp) @ Qm @ Mp
check('ps machine parts 1 to 3', sorted(get('ps', 'items[3].parts[0].widget.answers')) == sorted(np.round(np.linalg.eigvals(Qm).real, 9)) and np.allclose(expm(Qm * 400)[:, 0], [0.8, 0.2]) and np.allclose(Qp, [[-0.4, 0.1], [0.4, -0.1]]) and correct_ids('ps', 'items[3].parts[2].widget.options') == ['moved'])
near('ps', 'items[3].parts[3].widget.answer', expm(Qp * 5)[0, 0], 5e-4)
w = wrongs('ps', 'items[3].parts[3].widget.wrong'); e25 = math.exp(-2.5)
check('ps machine part 4 slips', abs(w['running-chance'] - expm(Qp * 5)[1, 1]) < 5e-4 and abs(w['no-steady'] - 0.8 * e25) < 5e-4 and abs(w['restart-rate'] - (0.2 + 0.8 * math.exp(-2))) < 5e-4 and abs(w['one-hour'] - expm(Qp)[0, 0]) < 5e-4)
near('ps', 'items[3].parts[4].widget.answer', math.log(80) / 0.5, 5e-3)
w = wrongs('ps', 'items[3].parts[4].widget.wrong'); check('ps machine part 5 slips', abs(w['running-start'] - math.log(20) / 0.5) < 5e-3 and abs(w['no-coefficient'] - math.log(100) / 0.5) < 5e-3 and abs(w['restart-rate'] - math.log(80) / 0.4) < 5.1e-3 and abs(w['multiplied'] - math.log(80) * 0.5) < 5e-3)
has('ps', 'items[3].parts[3].feedback.correct', f'{e25:.4f}'); has('ps', 'items[3].parts[4].feedback.correct', f'{math.log(80):.3f}')

# ============================================================ code widgets
CODE = {'l14.s8': ('l14', 'screens[8]'), 'l14.s9': ('l14', 'screens[9]'), 'l15.s8': ('l15', 'screens[8]'), 'l15.s9': ('l15', 'screens[9]'),
        'l16.s8': ('l16', 'screens[8]'), 'l16.s9': ('l16', 'screens[9]'), 'l17.s8': ('l17', 'screens[8]'), 'l17.s9': ('l17', 'screens[9]'),
        'hw.7': ('hw', 'items[7]'), 'hw.8': ('hw', 'items[8]'), 'hw.10': ('hw', 'items[10]')}


def judge(a, e, cmp_, tol):
    if isinstance(a, np.ndarray): a = a.tolist()
    if isinstance(e, np.ndarray): e = e.tolist()
    if isinstance(a, (list, tuple)) or isinstance(e, (list, tuple)):
        return isinstance(a, (list, tuple)) and isinstance(e, (list, tuple)) and len(a) == len(e) and all(judge(x, y, cmp_, tol) for x, y in zip(a, e))
    if cmp_ == 'equal': return a == e
    rt, at = (float(tol.get('rel', 0) or 0), float(tol.get('abs', 0) or 0)) if tol else (1e-9, 1e-12)
    try:
        if isinstance(a, complex) or isinstance(e, complex):
            import cmath; return cmath.isclose(complex(a), complex(e), rel_tol=rt, abs_tol=at)
        return math.isclose(float(a), float(e), rel_tol=rt, abs_tol=at)
    except Exception: return False


def run_native(wd, src):
    """first failing key, as the page reports it: None, 'error' or 'test-N'"""
    ns = {}
    try:
        exec(wd.get('prelude', '') or '', ns); exec(src, ns)
    except Exception: return 'error'
    ns['__learner_source__'] = src
    for i, t in enumerate(wd['tests'], 1):
        try:
            if t.get('setup'): exec(t['setup'], ns)
            if t['compare'] == 'raises':
                try: eval(t['call'], ns); okk = False
                except Exception as ex: okk = isinstance(ex, eval(t['expect']))
            else:
                val = eval(t['call'], ns); exp_ = eval(t['expect'], dict(ns)) if isinstance(t['expect'], str) else t['expect']
                okk = judge(val, exp_, t['compare'], t.get('tol'))
        except Exception: okk = False
        if not okk: return f'test-{i}'
    return None


def sub(src, *pairs):
    for old, new in pairs:
        assert old in src, f'mutant anchor missing: {old}'
        src = src.replace(old, new)
    return src


JOBS = []  # (label, widget key, source, expected first failing key)
for key, (f, p) in CODE.items():
    wd = get(f, p + '.widget'); nt = len(wd['tests'])
    m = re.search(r'Check runs (\d+) hidden tests', wd.get('how', '')); check(f'{key} how line counts the hidden tests', bool(m) and int(m.group(1)) == nt, f'{nt}')
    JOBS.append((f'{key} solution', key, wd['solution'], None)); JOBS.append((f'{key} starter', key, wd['starter'], 'FAIL'))
    for i, mu in enumerate(wd.get('mutants', [])): JOBS.append((f'{key} authored mutant {i} ({mu.get("symptom", "")})', key, mu['source'], f'test-{mu["test"]}'))
    bk = get(f, p + '.feedback.byKey'); check(f'{key} byKey test lines are in range', all(1 <= int(k[5:]) <= nt for k in bk if k.startswith('test-')))

sol = lambda k: get(*CODE[k][:1], CODE[k][1] + '.widget.solution')
K17 = 'keep = s > tol * s.max()'
JOBS += [('l17.s8 test-8 absolute cut-off', 'l17.s8', sub(sol('l17.s8'), (K17, 'keep = s > tol')), 'test-8'),
         ('l17.s8 test-8 absolute cut-off, >=', 'l17.s8', sub(sol('l17.s8'), (K17, 'keep = s >= tol')), 'test-8'),
         ('hw.8 test-7 absolute cut-off', 'hw.8', sub(sol('hw.8'), (K17, 'keep = s > tol')), 'test-7'),
         ('hw.8 test-7 absolute cut-off, >=', 'hw.8', sub(sol('hw.8'), (K17, 'keep = s >= tol')), 'test-7')]
S10 = sol('hw.10'); WL = 'w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])'; RET = 'return w, y - A @ w, int(keep.sum())'
H10 = [('test-1', 'normal equations with solve', sub(S10, (WL, 'w = np.linalg.solve(A.T @ A, A.T @ y)'))),
       ('test-1', 'normal equations with inv', sub(S10, (WL, 'w = np.linalg.inv(A.T @ A) @ A.T @ y'))),
       ('test-1', 'full_matrices=True (IndexError)', sub(S10, ('full_matrices=False', 'full_matrices=True'))),
       ('test-2', 'every singular value counted', sub(S10, (RET, 'return w, y - A @ w, len(s)'))),
       ('test-2', 'instruments counted', sub(S10, (RET, 'return w, y - A @ w, A.shape[1]'))),
       ('test-3', 'fit in place of the residual', sub(S10, (RET, 'return w, A @ w, int(keep.sum())'))),
       ('test-3', 'target in place of the residual', sub(S10, (RET, 'return w, y, int(keep.sum())'))),
       ('test-4', 'bond column dropped: stock minus a call', sub(S10, (WL, 'B = A[:, 1:]\n    w = np.concatenate([[0.0], np.linalg.solve(B.T @ B, B.T @ y)])'))),
       ('test-6', 'dropped value guarded with 1', sub(S10, (WL, 'w = Vt.T @ ((U.T @ y) / np.where(keep, s, 1.0))'))),
       ('test-6', 'dropped value guarded with the largest', sub(S10, (WL, 'w = Vt.T @ ((U.T @ y) / np.where(keep, s, s.max()))'))),
       ('test-7', 'fit minus target', sub(S10, (RET, 'return w, A @ w - y, int(keep.sum())'))),
       ('test-8', 'reciprocals sized by the instruments', sub(S10, (WL, 's_inv = np.zeros(A.shape[1])\n    s_inv[keep] = 1.0 / s[keep]\n    w = Vt.T @ (s_inv * (U.T @ y))'))),
       ('test-8', 'loop over the instruments', sub(S10, (WL, 'w = np.zeros(A.shape[1])\n    for i in range(A.shape[1]):\n        if keep[i]:\n            w = w + Vt[i] * (U[:, i] @ y) / s[i]'))),
       ('test-9', 'instruments minus dropped values', sub(S10, (RET, 'return w, y - A @ w, A.shape[1] - int((~keep).sum())'))),
       ('test-9', 'instruments minus one for parity', sub(S10, (RET, 'return w, y - A @ w, A.shape[1] - 1'))),
       ('test-10', 'tol alone', sub(S10, (K17, 'keep = s > tol'))),
       ('test-10', 'tol alone, >=', sub(S10, (K17, 'keep = s >= tol'))),
       ('test-11', 'count above tol alone', sub(S10, (RET, 'return w, y - A @ w, int((s > tol).sum())'))),
       ('test-11', 'count from matrix_rank', sub(S10, (RET, 'return w, y - A @ w, int(np.linalg.matrix_rank(A))'))),
       ('test-12', 'cut-off fixed at 1e-5', sub(S10, (K17, 'keep = s > 1e-5 * s.max()'))),
       ('test-12', 'cut-off fixed at 1e-6', sub(S10, (K17, 'keep = s > 1e-6 * s.max()'))),
       ('test-13', 'np.linalg.pinv', sub(S10, (WL, 'w = np.linalg.pinv(A, rcond=tol) @ y'))),
       ('test-13', 'np.linalg.lstsq', sub(S10, (WL, 'w = np.linalg.lstsq(A, y, rcond=tol)[0]')))]
JOBS += [(f'hw.10 {k} {nm}', 'hw.10', src, k) for k, nm, src in H10]
# wrong methods the lessons warn against must not pass
JOBS += [('l14.s8 entrywise exp', 'l14.s8', sub(sol('l14.s8'), ('np.real(X @ E @ np.linalg.inv(X))', 'np.exp(A * t)')), 'FAIL'),
         ('l15.s8 no positive-definite check', 'l15.s8', sub(sol('l15.s8'), ('    if a <= 0:\n        raise ValueError("S is not positive definite")\n', ''), ('    if rest <= 0:\n        raise ValueError("S is not positive definite")\n', '')), 'FAIL'),
         ('l15.s9 transposed factor', 'l15.s9', sub(sol('l15.s9'), ('Z @ L.T', 'Z @ L  ')), 'FAIL'),
         ('l16.s8 z-scores only', 'l16.s8', sub(sol('l16.s8'), ('np.linalg.solve(np.asarray(Sigma, dtype=float), d)', 'd / np.diag(np.asarray(Sigma, dtype=float))')), 'FAIL'),
         ('l16.s9 unconditional variance', 'l16.s9', sub(sol('l16.s9'), ('var = S[1, 1] - slope * S[1, 0]', 'var = S[1, 1]')), 'FAIL'),
         ('l17.s8 no cut-off', 'l17.s8', sub(sol('l17.s8'), (K17, 'keep = s > 0')), 'FAIL'),
         ('l17.s9 normal equations', 'l17.s9', sub(sol('l17.s9'), ('pinv_svd(X, tol) @ np.asarray(y, dtype=float)', 'np.linalg.inv(np.asarray(X, float).T @ np.asarray(X, float)) @ np.asarray(X, float).T @ np.asarray(y, dtype=float)')), 'FAIL'),
         ('hw.7 transposed factor', 'hw.7', sub(sol('hw.7'), ('Z @ L.T', 'Z @ L')), 'FAIL'),
         ('hw.8 no cut-off', 'hw.8', sub(sol('hw.8'), (K17, 'keep = s > 0')), 'FAIL')]


def judge_job(got, want):
    return got is None if want is None else (got is not None if want == 'FAIL' else got == want)


native = [run_native(get(CODE[k][0], CODE[k][1] + '.widget'), src) for _, k, src, _ in JOBS]
for (label, k, src, want), got in zip(JOBS, native): check(f'code native: {label}', judge_job(got, want), f'first fails {got}, expected {want}')
for key, (f, p) in CODE.items():  # every byKey test-N line is reached by a wrong program that first fails test N
    for bkey in get(f, p + '.feedback.byKey'):
        if bkey.startswith('test-'): check(f'{key} byKey.{bkey} is reached', any(k == key and got == bkey and want == bkey for (_, k, _, want), got in zip(JOBS, native)))

if '--local-cdn' in sys.argv:
    pk = os.path.abspath(sys.argv[sys.argv.index('--local-cdn') + 1])
    helper = """import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const [, , app, pkgs, jobsFile] = process.argv;
const { makeRunner } = await import(pathToFileURL(path.join(app, 'tools', 'code-runner.mjs')).href);
const jobs = JSON.parse(fs.readFileSync(jobsFile, 'utf8'));
const runner = makeRunner({ pkgs, root: app, jobs: 3 });
const out = await Promise.all(jobs.map(async (j) => { const r = await runner.grade(j.spec, j.src, 'tests'); return { key: r.key, ok: r.ok }; }));
await runner.close(); console.log('ZQJSON' + JSON.stringify(out)); process.exit(0);
"""
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, 'run.mjs'); jp = os.path.join(td, 'jobs.json')
        open(hp, 'w').write(helper)
        json.dump([{'spec': get(CODE[k][0], CODE[k][1] + '.widget'), 'src': src} for _, k, src, _ in JOBS], open(jp, 'w'))
        r = subprocess.run(['node', hp, APP, pk, jp], capture_output=True, text=True, timeout=1500)
    line = next((l for l in r.stdout.splitlines() if l.startswith('ZQJSON')), None)
    check('pyodide run completed', line is not None, (r.stderr or r.stdout)[-300:])
    if line:
        py = [o['key'] for o in json.loads(line[6:])]
        for (label, k, src, want), got, nat in zip(JOBS, py, native):
            check(f'code pyodide: {label}', judge_job(got, want), f'first fails {got}, expected {want}')
            if got != nat: NOTES.append(f'pyodide and native differ on {label}: {got} against {nat}')
        print(f'pyodide: {len(py)} programs replayed through the page grader')

for n_ in NOTES: print('NOTE', n_)
print(f'{N[0]} checks, {len(FAILS)} failed')
sys.exit(1 if FAILS else 0)
