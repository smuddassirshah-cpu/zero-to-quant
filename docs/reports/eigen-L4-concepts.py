#!/usr/bin/env python3
"""Concept audit of eigen level 4 (l13 to l17, review-4, homework-4, problems-4), round 1.

Every check READS THE JSON: it loads the file, pulls the string or value at its path and tests it
against a recomputation, a simulation (fixed seeds) or a wrong program run through the widget's own
hidden tests. A check that fails because the content is wrong stays failing: it is a finding of
docs/reviews/audit-eigen-4.md. Prints one line per failure and one count line. Exit 0 only if all pass.

Run from the repo root:  <venv>/bin/python docs/reports/eigen-L4-concepts.py
The wrong programs were also run once through the page grader (tools/code-runner.mjs, Pyodide 0.27.7);
the first failing test recorded here in PAGE_KEY is what the page gave. The native harness below
repeats those runs with the same tests, compare modes and tolerances.
"""
import cmath, json, math, os, re, sys
import warnings
import numpy as np

warnings.filterwarnings('ignore')   # overflow in e^(300 A) for unstable random A is expected

HERE = os.path.dirname(os.path.abspath(__file__))
COURSES = os.path.join(HERE, '..', '..', 'app', 'content', 'courses')
EIG = os.path.join(COURSES, 'eigen')
FILES = {'l13': 'l13-same-map-new-basis', 'l14': 'l14-continuous-time', 'l15': 'l15-matrix-square-root',
         'l16': 'l16-correlated-normals', 'l17': 'l17-best-possible-inverse', 'rev': 'review-4',
         'hw': 'homework-4', 'ps': 'problems-4'}
_cache = {}


def J(f):
    if f not in _cache:
        with open(os.path.join(EIG, FILES[f] + '.json'), encoding='utf-8') as fh:
            _cache[f] = json.load(fh)
    return _cache[f]


def at(f, path):
    o = J(f)
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o


def by_id(f, path, ident):
    """Entry of a list (wrong[], options[], lines[]) with the given id."""
    for x in at(f, path):
        if x.get('id') == ident:
            return x
    raise KeyError(f'{f}#{path} has no id {ident}')


results = []


def ck(name, ok, detail=''):
    results.append((name, bool(ok), detail))


def has(f, path, sub, name=None):
    s = at(f, path)
    ck(name or f'{FILES[f]}#{path} prints {sub}', sub in s, f'not found in: {s[:140]}')


def val(f, path, expect, tol=None, name=None):
    v = at(f, path)
    t = tol if tol is not None else 0.5 * 10 ** -dp(v)
    ck(name or f'{FILES[f]}#{path} = {expect:.6g}', abs(v - expect) <= t + 1e-12, f'json {v}, recomputed {expect:.6g}')


def dp(v):
    s = repr(v)
    return len(s.split('.')[1]) if '.' in s and 'e' not in s else 0


def slip(f, path, ident, expect, name=None):
    """A wrong[] value must be the number its named mistake gives, inside its own band."""
    w = by_id(f, path + '.wrong', ident)
    t = (w.get('tol') or {}).get('abs', 0)
    ck(name or f'{FILES[f]}#{path}.wrong[{ident}] = {expect:.6g}', abs(w['value'] - expect) <= max(t, 0.5 * 10 ** -dp(w['value'])) + 1e-12,
       f'json {w["value"]}, mistake gives {expect:.6g}')


e = math.e
ln2 = math.log(2)

# ----------------------------------------------------------------------------------------------------
# l13 similar matrices
# ----------------------------------------------------------------------------------------------------
A = np.array([[4., 1], [2, 3]]); M = np.array([[1., 1], [0, 1]]); Mi = np.linalg.inv(M)
B = Mi @ A @ M
rows = at('l13', 'screens[0].widget.rows')
ck('l13 s0 key B = M^-1 A M', np.allclose([[rows[0][1]['answer'], rows[0][2]['answer']], [rows[1][1]['answer'], rows[1][2]['answer']]], B), str(B))
ck('l13 s0 canvas M^-1 is the inverse of M', np.allclose(at('l13', 'screens[0].canvas.params.matrices')[0]['rows'], Mi))
ck('l13 s1 (2,2) is an eigenvector of A for 5; new coords (0,2), B(0,2)=(0,10)', np.allclose(A @ [2, 2], [10, 10]) and np.allclose(Mi @ [2, 2], [0, 2]) and np.allclose(B @ [0, 2], [0, 10]))
has('l13', 'screens[1].question', '(0, 2)'); has('l13', 'screens[1].feedback.correct', '(0, 10)')
ck('l13 s2 eigenvalues of B are 5 and 2, trace 7, det 10', np.allclose(sorted(np.linalg.eigvals(B)), [2, 5]) and abs(np.trace(A) - 7) < 1e-12 and abs(np.linalg.det(A) - 10) < 1e-9
   and at('l13', 'screens[2].widget.rows')[0][1]['answer'] == 5 and at('l13', 'screens[2].widget.rows')[1][1]['answer'] == 2)
X = np.array([[1., 1], [1, -2]])
ck('l13 s3 X^-1 A X = diag(5,2) with eigenvectors (1,1),(1,-2)', np.allclose(np.linalg.inv(X) @ A @ X, np.diag([5, 2])))
ck('l13 s3 2A has eigenvalues 10 and 4', np.allclose(sorted(np.linalg.eigvals(2 * A)), [4, 10]))
has('l13', 'screens[3].widget.options[2].why', '10 and 4')
ck('l13 s4 B(1,1) = (2,7); M^-1(1,1) = (0,1) is an eigenvector of B for 5', np.allclose(B @ [1, 1], [2, 7]) and np.allclose(Mi @ [1, 1], [0, 1]) and np.allclose(B @ [0, 1], [0, 5]))
has('l13', 'screens[4].widget.options[4].why', '(2, 7)')
R = np.array([[0., -1], [1, 0]])
ev = np.linalg.eigvals(R)
ck('l13 s6 rotation eigenvalues +-i, sum 0 = trace, product 1 = det', np.allclose(sorted(ev.imag), [-1, 1]) and np.allclose(ev.real, 0) and abs(ev.prod() - 1) < 1e-12)
ck('l13 s6 R(2,1) = (-1,2) as the canvas draws', np.allclose(R @ [2, 1], [-1, 2]))
C = np.array([[2., 1], [0, 2]])
rng = np.random.default_rng(13)
ck('l13 s7 M^-1 (2I) M = 2I for 200 random M; C has one eigen-direction', all(np.allclose(np.linalg.inv(m) @ (2 * np.eye(2)) @ m, 2 * np.eye(2)) for m in rng.standard_normal((200, 2, 2)))
   and np.linalg.matrix_rank(C - 2 * np.eye(2)) == 1)
ok = True
for _ in range(200):
    Xr, Yr = rng.standard_normal((2, 2, 2)); Lm = np.diag(rng.standard_normal(2))
    Ar = Xr @ Lm @ np.linalg.inv(Xr); Cr = Yr @ Lm @ np.linalg.inv(Yr); Mr = Xr @ np.linalg.inv(Yr)
    ok &= np.allclose(np.linalg.inv(Mr) @ Ar @ Mr, Cr, atol=1e-6 * (1 + abs(Cr).max()))
ck('l13 s9 C = M^-1 A M with M = X Y^-1 (200 random pairs)', ok)
ck('l13 s9 key is the option M = X Y^-1', 'X}\\mathbf{Y}^{-1}' in by_id('l13', 'screens[9].widget.options', 'right')['text'])
S = np.array([[5., 2], [2, 2]]); Q = np.array([[2., 1], [1, -2]]) / math.sqrt(5)
ck('l13 s10 Q^T Sigma Q = diag(6,1); trace 7; asset 2 variance 2', np.allclose(Q.T @ S @ Q, np.diag([6, 1])) and at('l13', 'screens[10].widget.answer') == 7 - 5)
ck('l13 s10 M^T Sigma M has trace 16', abs(np.trace(M.T @ S @ M) - 16) < 1e-12); has('l13', 'screens[10].explain.text', 'trace is 16')
val('l13', 'quiz[0].widget.answer', 3 * 4); slip('l13', 'quiz[0].widget', 'sum', 3 + 4)
ck('l13 q1 trace 5, det 6 gives eigenvalues 2 and 3; 1 and 6 has trace 7', np.allclose(np.roots([1, -5, 6]), [3, 2]) and by_id('l13', 'quiz[1].widget.options', 'b').get('correct') is True)
val('l13', 'quiz[2].widget.answer', (1j * -1j).real); slip('l13', 'quiz[2].widget', 'minus', -1)

# ----------------------------------------------------------------------------------------------------
# l14 systems of differential equations
# ----------------------------------------------------------------------------------------------------
A2 = np.array([[-2., 1], [1, -2]])


def expm(Am, t=1.0):
    w, V = np.linalg.eig(np.asarray(Am, float))
    return np.real(V @ np.diag(np.exp(w * t)) @ np.linalg.inv(V))


def expm_series(Am, t=1.0, n=60):
    out = np.eye(len(Am)); term = np.eye(len(Am))
    for k in range(1, n):
        term = term @ (np.asarray(Am, float) * t) / k; out = out + term
    return out


ck('l14 X e^(Lt) X^-1 equals the series for e^(At) (two routes)', np.allclose(expm(A2), expm_series(A2)) and np.allclose(expm([[0, -1], [1, 0]], 1.3), expm_series([[0, -1], [1, 0]], 1.3)))
tpk = math.log(3) / 2; upk = 0.5 * (math.exp(-tpk) - math.exp(-3 * tpk))
has('l14', 'screens[0].feedback.correct', f'{upk:.2f}'); has('l14', 'screens[0].feedback.correct', f'{tpk:.2f}')
r1 = at('l14', 'screens[1].widget.rows')
ck('l14 s1 key AX', np.allclose([[r1[0][1]['answer'], r1[0][2]['answer']], [r1[1][1]['answer'], r1[1][2]['answer']]], A2 @ np.array([[1, 1], [1, -1]])))
c = np.linalg.solve(np.array([[1., 1], [1, -1]]), [1, 0])
ck('l14 s2 key c = X^-1 u0 = (1/2, 1/2)', np.allclose([at('l14', 'screens[2].widget.rows')[0][1]['answer'], at('l14', 'screens[2].widget.rows')[1][1]['answer']], c))
u1 = expm(A2) @ [1, 0]
val('l14', 'screens[3].widget.answer', u1[0]); has('l14', 'screens[3].feedback.correct', f'{u1[1]:.4f}'); has('l14', 'screens[3].explain.text', f'{u1[1]:.4f}')
slip('l14', 'screens[3].widget', 'diag', math.exp(-2)); slip('l14', 'screens[3].widget', 'nohalf', math.exp(-1) + math.exp(-3)); slip('l14', 'screens[3].widget', 'slow', math.exp(-1))
ts = np.linspace(0, 5, 51)
ck('l14 s4 u1 + u2 = e^-t for all t', all(abs((expm(A2, t) @ [1, 0]).sum() - math.exp(-t)) < 1e-10 for t in ts))
val('l14', 'screens[4].widget.answer', ln2); slip('l14', 'screens[4].widget', 'fast', ln2 / 3); slip('l14', 'screens[4].widget', 'diag', ln2 / 2)
ck('l14 s5 rotation solution is (cos t, sin t), radius 1', all(np.allclose(expm([[0, -1], [1, 0]], t) @ [1, 0], [math.cos(t), math.sin(t)]) for t in ts))
EA = expm(A2)
has('l14', 'screens[6].explain.text', f'{EA[0, 0]:.4f}'); has('l14', 'screens[6].explain.text', f'{EA[0, 1]:.4f}')
has('l14', 'screens[6].explain.text', f'{math.exp(-2):.4f}'); has('l14', 'screens[6].explain.text', f'{math.exp(1):.4f}')
ck('l14 s6 key option is half (e^-1 - e^-3)', f'{0.5 * (math.exp(-1) - math.exp(-3)):.4f}' in by_id('l14', 'screens[6].widget.options', 'right')['text'])
Qg = np.array([[-0.1, 0.3], [0.1, -0.3]])
P1 = expm(Qg)
val('l14', 'screens[10].widget.answer', P1[1, 0]); slip('l14', 'screens[10].widget', 'noreturn', 1 - math.exp(-0.1)); slip('l14', 'screens[10].widget', 'steady', 0.25)
has('l14', 'screens[10].feedback.correct', f'{P1[0, 0]:.4f}'); has('l14', 'screens[10].explain.text', f'{ln2 / 0.4:.2f}'); has('l14', 'screens[10].explain.text', f'{math.exp(-0.4):.3f}')
ck('l14 s10 Q eigenvalues 0 and -0.4, eigenvectors (3,1) and (1,-1)', np.allclose(sorted(np.linalg.eigvals(Qg)), [-0.4, 0]) and np.allclose(Qg @ [3, 1], 0) and np.allclose(Qg @ [1, -1], -0.4 * np.array([1, -1])))
ck('l14 s10 e^(Qt) is column-stochastic with entries in [0,1] for t in 0..50', all((expm(Qg, t) >= -1e-12).all() and np.allclose(expm(Qg, t).sum(axis=0), 1) for t in np.linspace(0, 50, 101)))
Pm = expm(Qg, -1.0)
ck('l14 s10 prose: "Markov matrix for every t" needs t >= 0 (e^(-Q) has a negative entry and one above 1)',
   not ((Pm < 0).any() and 'for every $t$' in at('l14', 'screens[10].prose') and 't \\ge 0' not in at('l14', 'screens[10].prose')),
   f'P(-1) = {np.round(Pm, 4).tolist()} is not a Markov matrix; the prose says "for every $t$"')
ck('l14 s10 pointer: lesson 3 has the 0.85 Markov eigenvalue', '0.85' in open(os.path.join(EIG, 'l3-eigenbasis.json'), encoding='utf-8').read())
val('l14', 'quiz[0].widget.answer', ln2 / 0.5); slip('l14', 'quiz[0].widget', 'fast', ln2 / 4)
ck('l14 q2 e^diag(-1,2) = diag(e^-1, e^2)', np.allclose(expm_series(np.diag([-1., 2])), np.diag([math.exp(-1), math.exp(2)])))
ck('l14 s4 stability: 2000 random 2x2, solutions decay iff every real part < 0 (and iff trace<0, det>0: homework-4 items[2])',
   all(((np.linalg.eigvals(m).real.max() < 0) == (np.trace(m) < 0 and np.linalg.det(m) > 0)) and
       (abs(np.linalg.eigvals(m).real.max()) < 0.1 or abs(np.linalg.eigvals(m)[0] - np.linalg.eigvals(m)[1]) < 0.1
        or (np.linalg.eigvals(m).real.max() < 0) == (np.abs(expm(m, 300.0)).max() < 1e-6))
       for m in rng.standard_normal((2000, 2, 2))))

# ----------------------------------------------------------------------------------------------------
# l15 Cholesky
# ----------------------------------------------------------------------------------------------------
S45 = np.array([[4., 2], [2, 5]]); L45 = np.linalg.cholesky(S45)
r = at('l15', 'screens[0].widget.rows')
ck('l15 s0 key a,b,c = Cholesky factor of [[4,2],[2,5]] (lower, positive diagonal)', np.allclose([r[0][1]['answer'], r[1][1]['answer'], r[2][1]['answer']], [L45[0, 0], L45[1, 0], L45[1, 1]]))
val('l15', 'screens[1].widget.answer', 2 / (2 * math.sqrt(5)))
w = at('l15', 'screens[1].widget.wrong')
ck('l15 s1 slip bands hold 2/5 and 2/4', w[0]['from'] <= 0.4 <= w[0]['to'] and w[1]['from'] <= 0.5 <= w[1]['to'])
S3 = np.array(at('l15', 'screens[2].canvas.params.matrices')[0]['rows'], float); L3 = np.linalg.cholesky(S3)
r = at('l15', 'screens[2].widget.rows')
ck('l15 s2 key L of the 3x3', np.allclose([r[0][1]['answer'], r[1][1]['answer'], r[1][2]['answer'], r[2][1]['answer'], r[2][2]['answer'], r[2][3]['answer']],
                                         [L3[0, 0], L3[1, 0], L3[1, 1], L3[2, 0], L3[2, 1], L3[2, 2]]), str(L3))
Sv = np.array([[0.04, 0.03], [0.03, 0.09]]); Lv = np.linalg.cholesky(Sv)
ck('l15 s3 Sigma from vols 20%, 30%, rho 0.5', np.allclose(Sv, [[0.2 ** 2, 0.5 * 0.2 * 0.3], [0.5 * 0.2 * 0.3, 0.3 ** 2]]))
val('l15', 'screens[3].widget.answer', Lv[1, 1]); slip('l15', 'screens[3].widget', 'nosqrt', Lv[1, 1] ** 2)
S93 = np.array([[9., 3], [3, 5]]); L93 = np.linalg.cholesky(S93)
val('l15', 'screens[4].widget.answer', L93[1, 1]); slip('l15', 'screens[4].widget', 'raw', math.sqrt(5)); slip('l15', 'screens[4].widget', 'pivot', L93[1, 1] ** 2)
ck('l15 s4 pivots 9 and 4 are the squared diagonal of L', np.allclose(np.diag(L93) ** 2, [9, 5 - 3 * 3 / 9]))
y = np.linalg.solve(L45, [6, 9]); wv = np.linalg.solve(L45.T, y)
r = at('l15', 'screens[5].widget.rows')
ck('l15 s5 key y then w (two triangular solves) and Sigma w = b', np.allclose([r[0][1]['answer'], r[1][1]['answer'], r[2][1]['answer'], r[3][1]['answer']], [y[0], y[1], wv[1], wv[0]]) and np.allclose(S45 @ wv, [6, 9]))
LtL = Lv.T @ Lv
t = by_id('l15', 'screens[6].widget.options', 'right')['text']
ck('l15 s6 key L^T L entries', all(f'{x:.4f}' in t for x in (LtL[0, 0], LtL[0, 1], LtL[1, 1])), str(LtL))
# Monte Carlo: Cov(Lz) = L L^T, Cov(L^T z) = L^T L (400,000 draws, se of a variance about 0.2%)
Z = np.random.default_rng(151).standard_normal((400000, 2))
c1 = np.cov((Z @ Lv.T).T); c2 = np.cov((Z @ Lv).T)
ck('l15 s6/s7 MC: rows L z have covariance Sigma; rows L^T z have covariance L^T L, not Sigma',
   np.allclose(c1, Sv, atol=6e-4) and np.allclose(c2, LtL, atol=6e-4) and not np.allclose(c2, Sv, atol=6e-3), f'{c1.round(4).tolist()} {c2.round(4).tolist()}')
wgt = np.array([0.6, 0.4]); pv = wgt @ Sv @ wgt
ck('l15 s10 w^T Sigma w = 0.0432', abs(pv - 0.0432) < 1e-12 and '0.0432' in at('l15', 'screens[10].prose'))
val('l15', 'screens[10].widget.answer', 2.33 * 1e6 * math.sqrt(pv / 252), tol=0.5)
slip('l15', 'screens[10].widget', 'sd', 1e6 * math.sqrt(pv / 252)); slip('l15', 'screens[10].widget', 'annual', 2.33 * 1e6 * math.sqrt(pv))
slip('l15', 'screens[10].widget', 'nocov', 2.33 * 1e6 * math.sqrt((0.36 * 0.04 + 0.16 * 0.09) / 252))
# Monte Carlo of the 1% quantile of 100,000 correlated days, 300 replications
Ld = np.linalg.cholesky(Sv / 252); qs = []
for seed in range(1000, 1300):
    Rr = np.random.default_rng(seed).standard_normal((100000, 2)) @ Ld.T
    qs.append(np.quantile(1e6 * (Rr @ wgt), 0.01))
qm, qsd = float(np.mean(qs)), float(np.std(qs, ddof=1))
printed = int(at('l15', 'screens[10].canvas.params.lines')[4])
ck('l15 s10 printed Monte Carlo quantile lies within 3 sd of the simulated distribution', abs(printed - qm) < 3 * qsd, f'printed {printed}, MC mean {qm:.0f}, sd {qsd:.0f}')
# added after the blind commit: the author report (docs/reports/eigen-4.md) names seed 2024 for the printed run
R24 = np.random.default_rng(2024).standard_normal((100000, 2)) @ Ld.T
ck('l15 s10 printed Monte Carlo quantile is the seed-2024 run', round(np.quantile(1_000_000 * (R24 @ wgt), 0.01)) == printed, f'seed 2024 gives {round(np.quantile(1_000_000 * (R24 @ wgt), 0.01))}, printed {printed}')
m = re.search(r'noisy by about £(\d+)', at('l15', 'screens[10].explain.text'))
ck('l15 s10 explain: "noisy by about £N" matches the sd of the 1% quantile over 300 runs (within 25%)', bool(m) and abs(int(m.group(1)) - qsd) / qsd < 0.25,
   f'printed £{m.group(1) if m else "?"}; simulated sd £{qsd:.0f}; asymptotic sqrt(p(1-p)/n)/f(q) = £{math.sqrt(0.0099 / 1e5) * 13093 / 0.026652:.0f}')
val('l15', 'quiz[0].widget.answer', math.sqrt(0.75)); slip('l15', 'quiz[0].widget', 'var', 0.75)
val('l15', 'quiz[1].widget.answer', 1 + 4); slip('l15', 'quiz[1].widget', 'l22', 4)
val('l15', 'quiz[3].widget.answer', 1 - 1.2 ** 2); slip('l15', 'quiz[3].widget', 'cov', -1.2 ** 2)
ck('l15 q3 portfolio (1,-1) on [[1,1.2],[1.2,1]] has variance -0.4', abs(np.array([1, -1]) @ np.array([[1, 1.2], [1.2, 1]]) @ np.array([1, -1]) + 0.4) < 1e-12)
# a positive semidefinite matrix that is not positive definite still has a factor L L^T
S11 = np.ones((2, 2)); Lz = np.array([[1., 0], [1, 0]])
has_factor = np.allclose(Lz @ Lz.T, S11)
for path in ('summary.ideas[2]', 'screens[8].explain.text'):
    s = at('l15', path)
    claims_none = ('has no factor' in s or 'exists only when both numbers under the roots are positive' in s) and 'positive diagonal' not in s and 'positive on the diagonal' not in s
    ck(f'l15 {path}: "not positive definite => no factor" (false for semidefinite: [[1,0],[1,0]] factors [[1,1],[1,1]])', not (has_factor and claims_none), s[:120])
ck('l15 q2 explain agrees that a zero-diagonal factor exists', 'factor with a zero on the diagonal exists' in at('l15', 'quiz[2].explain.text') and has_factor)
# same covariance, different cloud: z and (z1, s*z1-type mixture) share Sigma = I
Zc = np.random.default_rng(152).standard_normal((200000, 2)); sgn = np.random.default_rng(153).choice([-1, 1], 200000)
other = np.column_stack([Zc[:, 0], sgn * Zc[:, 0]])
same_cov = np.allclose(np.cov(other.T), np.cov(Zc.T), atol=0.02)
frac_on_lines = float(np.mean(np.abs(np.abs(other[:, 0]) - np.abs(other[:, 1])) < 1e-12))
s = at('l15', 'screens[1].explain.text')
ck('l15 s1 explain: "the covariance matrix fixes the cloud" holds only for normal draws (MC: same covariance, cloud on two lines)',
   not (same_cov and frac_on_lines == 1.0 and 'covariance matrix fixes the cloud' in s and 'normal' not in s), s[-150:])

# ----------------------------------------------------------------------------------------------------
# l16 multivariate normal
# ----------------------------------------------------------------------------------------------------
S6 = np.array([[1., 0.6], [0.6, 1]])
d2 = lambda x, Sg: float(np.array(x) @ np.linalg.solve(Sg, np.array(x, float)))
cur = at('l16', 'screens[0].explain.canvas.curves')
ck('l16 s0 contours: A (2,2) has d^2 = 5, B (1.2,-1.2) has d^2 = 7.2, so B is rarer', abs(d2([2, 2], S6) - 5) < 1e-9 and abs(d2([1.2, -1.2], S6) - 7.2) < 1e-9
   and cur[0]['implicit'].endswith('- 5') and cur[1]['implicit'].endswith('- 7.2') and at('l16', 'screens[0].widget.answer') == ['B'])
val('l16', 'screens[1].widget.answer', 0.6 * 2); slip('l16', 'screens[1].widget', 'inv', 2 / 0.6)
Sm = np.array([[1., 0.75], [0.75, 2.25]]); Lm_ = np.linalg.cholesky(Sm)
ck('l16 s2 Sigma from vols 1%, 1.5%, rho 0.5; L22 = 1.299', np.allclose(Sm, [[1, 0.5 * 1.5], [0.5 * 1.5, 1.5 ** 2]]) and f'{Lm_[1, 1]:.3f}' in at('l16', 'screens[2].prose'))
wv = np.linalg.solve(Lm_, [2, -1]); r = at('l16', 'screens[2].widget.rows')
ck('l16 s2 key w = L^-1 x', abs(r[0][1]['answer'] - wv[0]) < 1e-9 and abs(r[1][1]['answer'] - wv[1]) < 5e-5, str(wv))
has('l16', 'screens[2].explain.text', f'{-1 / 1.5:.2f}')
dm = math.sqrt(d2([2, -1], Sm))
val('l16', 'screens[3].widget.answer', dm); ck('l16 s3 |L^-1 x| equals sqrt(x^T Sigma^-1 x)', abs(np.linalg.norm(wv) - dm) < 1e-12)
slip('l16', 'screens[3].widget', 'z', math.sqrt(2 ** 2 + (1 / 1.5) ** 2)); slip('l16', 'screens[3].widget', 'raw', math.sqrt(5)); slip('l16', 'screens[3].widget', 'square', dm ** 2)
val('l16', 'screens[4].widget.answer', math.exp(-dm ** 2 / 2)); has('l16', 'screens[4].feedback.correct', f'one day in {1 / math.exp(-dm ** 2 / 2):.0f}')
from math import erf
Phi = lambda x: 0.5 * (1 + erf(x / math.sqrt(2)))
slip('l16', 'screens[4].widget', 'onedim', 2 * (1 - Phi(2))); slip('l16', 'screens[4].widget', 'tail', 2 * (1 - Phi(dm))); slip('l16', 'screens[4].widget', 'half', math.exp(-dm ** 2))
# Monte Carlo: P(d^2 >= 7.7037) for a bivariate normal with this Sigma, 2,000,000 draws (se about 0.0001)
Xs = np.random.default_rng(161).standard_normal((2000000, 2)) @ Lm_.T
dd = np.einsum('ij,ij->i', Xs, np.linalg.solve(Sm, Xs.T).T)
pmc = float(np.mean(dd >= dm ** 2))
ck('l16 s4 MC: chance of distance d or more is e^(-d^2/2) in two dimensions', abs(pmc - at('l16', 'screens[4].widget.answer')) < 0.0005 and abs(pmc - 2 * (1 - Phi(dm))) > 0.01, f'MC {pmc:.5f}')
ck('l16 s4 density constant 1/(2 pi sqrt(det Sigma)): density integrates to 1 on a grid',
   abs(sum(math.exp(-0.5 * d2([a, b], Sm)) for a in np.arange(-8, 8, 0.05) for b in np.arange(-12, 12, 0.05)) * 0.05 * 0.05 / (2 * math.pi * math.sqrt(np.linalg.det(Sm))) - 1) < 1e-3)
# conditional mean and sd, rho = -0.5, x near -3 (Monte Carlo, 4,000,000 draws)
rho = -0.5; Zz = np.random.default_rng(162).standard_normal((4000000, 2))
x1 = Zz[:, 0]; x2 = rho * Zz[:, 0] + math.sqrt(1 - rho ** 2) * Zz[:, 1]
sel = np.abs(x1 + 3) < 0.05
r = at('l16', 'screens[5].widget.rows')
ck('l16 s5 MC: given x = -3, mean rho x = 1.5 and sd sqrt(1 - rho^2) = 0.866', abs(x2[sel].mean() - r[0][1]['answer']) < 0.06 and abs(x2[sel].std() - r[1][1]['answer']) < 0.04 and sel.sum() > 1500,
   f'n {sel.sum()}, mean {x2[sel].mean():.3f}, sd {x2[sel].std():.3f}')
vert = float((x2 - rho * x1).std()); perp = float(((x2 - rho * x1) / math.sqrt(1 + rho ** 2)).std())
s = at('l16', 'screens[5].explain.text')
ck('l16 s5 explain: sqrt(1 - rho^2) is the VERTICAL spread about the line; the perpendicular spread is smaller (MC)',
   not ('perpendicular error around the line' in s and abs(vert - math.sqrt(1 - rho ** 2)) < 0.002 and abs(perp - math.sqrt(1 - rho ** 2)) > 0.05),
   f'vertical sd {vert:.4f} = sqrt(1-rho^2) = {math.sqrt(1 - rho ** 2):.4f}; perpendicular sd {perp:.4f}')
# Y = S X: uncorrelated, normal marginal, dependent
Xn = np.random.default_rng(163).standard_normal(1000000); Sg_ = np.random.default_rng(164).choice([-1, 1], 1000000); Yn = Sg_ * Xn
ck('l16 s6 MC: Y = SX is standard normal, uncorrelated with X, |Y| = |X|, and X + Y = 0 half the time',
   abs(np.corrcoef(Xn, Yn)[0, 1]) < 0.004 and abs(Yn.std() - 1) < 0.004 and abs(np.mean(Yn < 1) - Phi(1)) < 0.002 and np.all(np.abs(Yn) == np.abs(Xn)) and abs(np.mean(Xn + Yn == 0) - 0.5) < 0.002)
ck('l16 s6 pointer: Distributions and Limit Theorems states uncorrelated => independent for jointly normal',
   json.load(open(os.path.join(COURSES, 'limits-thm', 'course.json'), encoding='utf-8'))['name'] == 'Distributions and Limit Theorems'
   and 'uncorrelated means independent for jointly normal' in open(os.path.join(COURSES, 'limits-thm', 'l14-joint-densities.json'), encoding='utf-8').read())
# derivation s7: regression slope and residual sd by Monte Carlo
sx, sy, rh = 2.0, 5.0, 0.8; Lg = np.array([[sx, 0], [rh * sy, sy * math.sqrt(1 - rh ** 2)]])
G = np.random.default_rng(165).standard_normal((1000000, 2)) @ Lg.T
bhat = np.cov(G.T)[0, 1] / G[:, 0].var(); res = (G[:, 1] - bhat * G[:, 0]).std()
ck('l16 s7/q1 MC: slope rho sy/sx = 2 and residual sd sy sqrt(1 - rho^2) = 3 = L22', abs(bhat - 2) < 0.01 and abs(res - 3) < 0.01 and abs(Lg[1, 1] - 3) < 1e-12)
val('l16', 'quiz[1].widget.answer', rh * sy * 4 / sx); slip('l16', 'quiz[1].widget', 'rho', rh * 4); slip('l16', 'quiz[1].widget', 'ratio', sy * 4 / sx); slip('l16', 'quiz[1].widget', 'prod', rh * sy * 4)
has('l16', 'quiz[1].explain.text', '= 3')
val('l16', 'screens[10].widget.answer', 0.75 / 1 * -3 / 100, tol=1e-9)
slip('l16', 'screens[10].widget', 'norho', 1.5 * -3 / 100); slip('l16', 'screens[10].widget', 'rhoonly', 0.5 * -3 / 100)
csd = 1.5 * math.sqrt(1 - 0.25)
for sub in (f'{csd:.2f}', f'{-2.25 - 2 * csd:.2f}', f'+{-2.25 + 2 * csd:.2f}'):
    has('l16', 'screens[10].feedback.correct', sub)
has('l16', 'screens[10].explain.text', f'{2 * csd:.2f}')
s = at('l16', 'screens[8].hints[0].text')
mu_ = np.array([1, 0.5]); xx = np.array([3, 0.5]); dvec = xx - mu_
ck('l16 s8 hints[0]: x^T Sigma^-1 x = d^T w only when mu = 0; the squared distance is d^T Sigma^-1 d',
   not ('\\mathbf{x}^T\\boldsymbol{\\Sigma}^{-1}\\mathbf{x} = \\mathbf{d}^T\\mathbf{w}' in s and abs(d2(xx, Sm) - d2(dvec, Sm)) > 0.1), s)
val('l16', 'quiz[0].widget.answer', math.sqrt(1 + 1)); slip('l16', 'quiz[0].widget', 'raw', math.sqrt(4 + 9))
wq = np.array([0.5, 0.5]); pvq = float(wq @ Sm @ wq)
val('l16', 'quiz[3].widget.answer', pvq); slip('l16', 'quiz[3].widget', 'nocov', 0.25 * 1 + 0.25 * 2.25); slip('l16', 'quiz[3].widget', 'sum', 1 + 2.25); slip('l16', 'quiz[3].widget', 'decimal', pvq / 1e4)
has('l16', 'quiz[3].feedback.correct', f'{math.sqrt(pvq):.2f}%')
slip('l16', 'quiz[3].widget', 'mean', 0.5 * (1 + 2.25 + 2 * 0.75),
     name='l16 quiz[3] wrong[mean]: "You halved the total once" gives 0.5 x 4.75 = 2.375')

# ----------------------------------------------------------------------------------------------------
# l17 pseudoinverse
# ----------------------------------------------------------------------------------------------------
Xp = np.array([[1., 1], [2, 2], [3, 3]]); yv = np.array([1., 2, 2])
bp = np.linalg.pinv(Xp) @ yv
tg = at('l17', 'screens[0].widget.points')[0]['target']
ck('l17 s0 target is X^+ y = (11/28, 11/28); every best fit has b1 + b2 = 11/14', np.allclose(tg, bp, atol=5e-5) and abs(bp.sum() - 11 / 14) < 1e-12)
has('l17', 'screens[0].explain.text', f'{np.linalg.norm(bp):.3f}'); has('l17', 'screens[0].explain.text', f'{11 / 14:.3f}')
ck('l17 s1 X^T X = [[14,14],[14,14]] is singular and X^T y = (11,11)', np.allclose(Xp.T @ Xp, 14) and np.allclose(Xp.T @ yv, 11) and np.linalg.matrix_rank(Xp.T @ Xp) == 1)
try:
    np.linalg.inv(Xp.T @ Xp); raised = False
except np.linalg.LinAlgError:
    raised = True
s = at('l17', 'screens[1].explain.text')
ck('l17 s1 explain: np.linalg.inv on this X^T X raises LinAlgError; it does not return a matrix of nan', not (raised and 'matrix of `nan`' in s), s[100:230])
sv = np.linalg.svd(Xp, compute_uv=False)
val('l17', 'screens[2].widget.answer', sv[0]); slip('l17', 'screens[2].widget', 'half', math.sqrt(14)); has('l17', 'screens[2].explain.text', f'{1 / sv[0]:.3f}')
r = at('l17', 'screens[3].widget.rows')
ck('l17 s3 key diag(3,0,2)^+ = diag(1/3, 0, 1/2)', np.allclose([r[0][1]['answer'], r[1][1]['answer'], r[2][1]['answer']], np.diag(np.linalg.pinv(np.diag([3., 0, 2]))), atol=5e-5))
ck('l17 s4 X^+ = (1/28)[[1,2,3],[1,2,3]]', np.allclose(np.linalg.pinv(Xp), np.array([[1, 2, 3], [1, 2, 3]]) / 28))
val('l17', 'screens[4].widget.answer', bp[0]); slip('l17', 'screens[4].widget', 'sum', bp.sum()); slip('l17', 'screens[4].widget', 'first', 1 / 28)
Pc = Xp @ np.linalg.pinv(Xp); Pr = np.linalg.pinv(Xp) @ Xp
ck('l17 s5 X X^+ = (1/14)[[1,2,3],[2,4,6],[3,6,9]] and X^+ X = (1/2)[[1,1],[1,1]] are symmetric projections (Moore-Penrose)',
   np.allclose(Pc, np.outer([1, 2, 3], [1, 2, 3]) / 14) and np.allclose(Pr, 0.5) and np.allclose(Pc @ Pc, Pc) and np.allclose(Pr @ Pr, Pr) and np.allclose(Pc, Pc.T) and np.allclose(Pr, Pr.T))
val('l17', 'screens[5].widget.answer', (Pc @ yv)[2]); slip('l17', 'screens[5].widget', 'proj', 9 / 14)
ok = True
for _ in range(100):
    k = int(rng.integers(1, 4)); Am = rng.standard_normal((5, k)) @ rng.standard_normal((k, 4)); Ap = np.linalg.pinv(Am)
    ok &= np.allclose(Am @ Ap @ Am, Am) and np.allclose(Ap @ Am @ Ap, Ap) and np.allclose((Am @ Ap).T, Am @ Ap) and np.allclose((Ap @ Am).T, Ap @ Am)
    b = rng.standard_normal(5); x0 = Ap @ b; n = (np.eye(4) - Ap @ Am) @ rng.standard_normal(4)
    ok &= np.allclose(Am.T @ (Am @ x0 - b), 0, atol=1e-8) and np.linalg.norm(x0) <= np.linalg.norm(x0 + n) + 1e-12
ck('l17 summary: V S^+ U^T satisfies the four Moore-Penrose conditions and A^+ b is the shortest least-squares solution (100 random rank-deficient A)', ok)
Xd = np.array([[1., 1], [2, 2], [3, 3.000001]])
Ud, sd_, Vtd = np.linalg.svd(Xd, full_matrices=False)
ck('l17 s6 singular values 5.29 and 4.2258e-07; 1/s2 = 2,366,432', abs(sd_[0] - at('l17', 'screens[6].canvas.state.values.sv.s1')) < 5e-5 and abs(sd_[1] / at('l17', 'screens[6].canvas.state.values.sv.s2') - 1) < 1e-3
   and abs(1 / sd_[1] / at('l17', 'screens[6].canvas.state.values.inv.s2') - 1) < 1e-3, f'{sd_}')
bd = np.linalg.lstsq(Xd, yv, rcond=None)[0]
ck('l17 s6 key: coefficients about +1,000,001 and -1,000,000', abs(bd[0] - 1000001) < 1 and abs(bd[1] + 1000000) < 1, str(bd))
leftover = abs(float(Ud[:, 1] @ yv))
m = re.search(r'leftover is about \$([\d.]+)\$', at('l17', 'screens[6].hints[2].text'))
ck('l17 s6 hints[2]: the part of y along the tiny direction, |u2 . y|', bool(m) and abs(float(m.group(1)) - leftover) < 0.05,
   f'printed {m.group(1) if m else "?"}; |u2.y| = {leftover:.4f}, and {leftover:.3f} x {1 / sd_[1]:,.0f} = {leftover / sd_[1]:,.0f} = |beta| = {np.linalg.norm(bd):,.0f}')
has('l17', 'screens[6].explain.text', '8 \\times 10^{-8}'); ck('l17 s6 ratio s2/s1 = 8e-8 and the cut at 1e-5 restores (0.3929, 0.3929)', abs(sd_[1] / sd_[0] - 8e-8) < 1e-9 and np.allclose(np.linalg.pinv(Xd, rcond=1e-5) @ yv, bp, atol=5e-5))
ck('l17 s6 squaring squares the condition number: cond(X^T X) = cond(X)^2', abs(np.log10(np.linalg.cond(Xd.T @ Xd)) - 2 * np.log10(np.linalg.cond(Xd))) < 0.5)
s = by_id('l17', 'screens[6].widget.options', 'err')['why'] + ' ' + at('l17', 'screens[6].feedback.byKey.err')
ck('l17 s6 byKey.err: a 3 by 2 matrix is never "invertible" (it has independent columns)', not ('matrix is invertible' in s and Xd.shape[0] != Xd.shape[1]), at('l17', 'screens[6].feedback.byKey.err'))
ok = True
for _ in range(100):
    Am = rng.standard_normal((6, 3)); ok &= np.allclose(np.linalg.pinv(Am), np.linalg.inv(Am.T @ Am) @ Am.T)
    Sq = rng.standard_normal((3, 3)); ok &= np.allclose(np.linalg.pinv(Sq), np.linalg.inv(Sq))
    Wd = rng.standard_normal((3, 6)); ok &= np.allclose(np.linalg.pinv(Wd), Wd.T @ np.linalg.inv(Wd @ Wd.T))
ck('l17 s7/q2: A^+ = (A^T A)^-1 A^T (independent columns), A^-1 (square invertible), A^T (A A^T)^-1 (independent rows)', ok)
At_ = rng.standard_normal((5, 2))
shape_ok = (np.linalg.pinv(At_ @ At_.T) @ At_).shape == (5, 2)      # (5x5)(5x2) is a defined product
s = by_id('l17', 'quiz[2].widget.options', 'other')['why']
ck('l17 quiz[2] option (A A^T)^-1 A: the sizes DO multiply (m x m times m x n); the fault is that A A^T is singular',
   not (shape_ok and 'sizes do not even multiply' in s and np.linalg.matrix_rank(At_ @ At_.T) < 5), s)
names = json.load(open(os.path.join(EIG, 'course.json'), encoding='utf-8'))['lessonNames']
ls = json.load(open(os.path.join(COURSES, 'least-squares', 'course.json'), encoding='utf-8'))
for path, n, key in (('screens[1].prose', 10, 'l10-normal-equations'), ('screens[7].prose', 10, 'l10-normal-equations'), ('quiz[2].feedback.correct', 10, 'l10-normal-equations'), ('screens[5].prose', 6, 'l6-projection-matrix')):
    s = at('l17', path)
    own = [v for k, v in names.items() if k.startswith(f'l{n}-')][0]
    ck(f'l17 {path}: "lesson {n}" must name its course (eigen lesson {n} is "{own}"; the target is least-squares {key})',
       not (f'lesson {n}' in s and key in ls['lessonNames'] and ls['name'] not in s and 'Least Squares' not in s), s[:110])
Pb = np.array([[1., 0, 1], [0, 1, 1], [1, 1, 2], [2, 1, 3]]); yb = np.array([4., 5, 9, 13])
hed = {'min': [1, 2, 3], 'skip': [-1, 0, 5], 'gross': [0, 1, 4], 'mix': [2, 3, 2]}
tb = np.array([[rw[1], rw[2], rw[3]] for rw in at('l17', 'screens[10].canvas.params.rows')], float); ybk = np.array([rw[4] for rw in at('l17', 'screens[10].canvas.params.rows')], float)
ck('l17 s10 every listed hedge fits the book exactly; squares 14, 26, 17, 17; (1,2,3) is X^+ y',
   np.allclose(tb, Pb) and np.allclose(ybk, yb) and all(np.allclose(tb @ np.array(h, float), ybk) for h in hed.values())
   and [int(np.dot(h, h)) for h in hed.values()] == [14, 26, 17, 17] and np.allclose(np.linalg.pinv(tb) @ ybk, [1, 2, 3]))
big = np.linalg.pinv(Xd) @ yv
s = at('l17', 'screens[10].explain.text')
ck('l17 s10 explain: "stays stable when the data change a little" needs the cut-off (a 1e-6 change moves X^+ y from 0.39 to 1e6)',
   not ('stays stable when the data change a little' in s and 'cut-off' not in s and np.linalg.norm(big - bp) > 1e5), f'|X_delta^+ y - X^+ y| = {np.linalg.norm(big - bp):,.0f}')
val('l17', 'quiz[0].widget.answer', 1 / 0.5); val('l17', 'quiz[1].widget.answer', 1 / 4)
ck('l17 q3 cut-off 1e-4 x 12 = 0.0012 keeps 2 of (12, 3, 0.000002); reciprocal 500,000', sum(v > 1e-4 * 12 for v in (12, 3, 0.000002)) == at('l17', 'quiz[3].widget.answer') and '500{,}000' in at('l17', 'quiz[3].explain.text'))

# ----------------------------------------------------------------------------------------------------
# review-4
# ----------------------------------------------------------------------------------------------------
val('rev', 'items[0].widget.answer', max(np.roots([1, -9, 14])))
Ar = np.array([[-3., 1], [1, -3]])
val('rev', 'items[2].widget.answer', ln2 / abs(max(np.linalg.eigvals(Ar)))); slip('rev', 'items[2].widget', 'fast', ln2 / 4); slip('rev', 'items[2].widget', 'diag', ln2 / 3)
Qr = np.array([[-0.5, 0.1], [0.5, -0.1]]); pinf = expm(Qr, 200.0) @ [1, 0]
val('rev', 'items[3].widget.answer', pinf[0]); slip('rev', 'items[3].widget', 'ratio', 0.1 / 0.5); slip('rev', 'items[3].widget', 'bad', pinf[1])
ck('rev items[3] eigenvalues 0 and -0.6', np.allclose(sorted(np.linalg.eigvals(Qr)), [-0.6, 0]))
val('rev', 'items[4].widget.answer', np.linalg.cholesky(np.array([[9., 6], [6, 13]]))[1, 1]); slip('rev', 'items[4].widget', 'noL21', math.sqrt(13))
Lr = np.array([[3., 0], [1, 2]]); val('rev', 'items[5].widget.answer', (Lr @ Lr.T)[0, 1]); slip('rev', 'items[5].widget', 'six', 3 * 2)
val('rev', 'items[6].widget.answer', math.sqrt(d2([2, 2], np.diag([1., 4])))); slip('rev', 'items[6].widget', 'plain', math.sqrt(8)); slip('rev', 'items[6].widget', 'sum', 5)
val('rev', 'items[7].widget.answer', 0.5 * 3 * 4 / 2); slip('rev', 'items[7].widget', 'rho', 0.5 * 4); slip('rev', 'items[7].widget', 'noRho', 3 * 4 / 2); slip('rev', 'items[7].widget', 'big', 4 * 3)
has('rev', 'items[7].explain.text', f'{3 * math.sqrt(0.75):.2f}')
ck('rev items[8] cut-off 8e-6 keeps 2', sum(v > 1e-6 * 8 for v in (8, 0.5, 1e-9)) == at('rev', 'items[8].widget.answer'))
xr = np.linalg.pinv(np.diag([2., 0, 5])) @ [4, 3, 10]
val('rev', 'items[9].widget.answer', np.linalg.norm(xr)); slip('rev', 'items[9].widget', 'copy', math.sqrt(4 + 9 + 4)); slip('rev', 'items[9].widget', 'b', np.linalg.norm([4, 3, 10]))

# ----------------------------------------------------------------------------------------------------
# homework-4
# ----------------------------------------------------------------------------------------------------
val('hw', 'items[0].widget.answer', 1 + 4 + 16); slip('hw', 'items[0].widget', 'sq', 7 ** 2); slip('hw', 'items[0].widget', 'det', 8 ** 2)
s = at('hw', 'items[0].feedback.correct')
ck('hw items[0] feedback.correct: 21 is the trace of B^2 (the sum of its eigenvalues 1, 4, 16), not "its eigenvalues"', 'has eigenvalues $1^2 + 2^2 + 4^2 = 21$' not in s, s)
Ah = np.array([[-1., 2], [0, -3]]); uh = expm(Ah) @ [1, 1]
val('hw', 'items[1].widget.answer', uh[0]); slip('hw', 'items[1].widget', 'slow', 2 * math.exp(-1)); slip('hw', 'items[1].widget', 'fast', math.exp(-3))
ck('hw items[1] u2(1) = e^-3', abs(uh[1] - math.exp(-3)) < 1e-12)
mats = {'a': [[-1, 5], [0, -2]], 'b': [[-1, -3], [-3, -1]], 'c': [[-2, 1], [-1, -2]], 'd': [[-3, 2], [2, -1]], 'e': [[0, -2], [2, 0]]}
ck('hw items[2] key: decaying systems are exactly those with every real part negative', all((np.linalg.eigvals(np.array(mats[o['id']], float)).real.max() < -1e-12) == bool(o.get('correct')) for o in at('hw', 'items[2].widget.options')))
ck('hw items[2] dets and traces in the explain: -8, -1, trace 0; 2 and 5', [round(np.linalg.det(np.array(mats[k], float))) for k in 'abcd'] == [2, -8, 5, -1])
Sh = np.array([[9., 3, 6], [3, 5, 4], [6, 4, 6]]); Lh = np.linalg.cholesky(Sh); r = at('hw', 'items[3].widget.rows')
ck('hw items[3] key L32, L33 and the given L entries', np.allclose([r[0][1]['answer'], r[1][1]['answer']], [Lh[2, 1], Lh[2, 2]]) and np.allclose(Lh[:, 0], [3, 1, 2]) and abs(Lh[1, 1] - 2) < 1e-12)
A5 = np.array([[1., 2], [2, 4]]); x5 = np.linalg.pinv(A5) @ [5, 10]; r = at('hw', 'items[5].widget.rows')
ck('hw items[5] rank-one A^+ = A^T / sum a_ij^2 and key (1, 2)', np.allclose(np.linalg.pinv(A5), A5.T / 25) and np.allclose([r[0][1]['answer'], r[1][1]['answer']], x5))
r = at('hw', 'items[6].widget.rows')
ck('hw items[6] conditional mean -2.5 and sd sqrt(6.75)', abs(r[0][1]['answer'] - (0.5 + 0.75 * (-3 - 1))) < 1e-12 and abs(r[1][1]['answer'] - math.sqrt(9 - 9 / 4)) < 5e-4)
Cb = np.array([[1, .9, .9], [.9, 1, .2], [.9, .2, 1]]); model = at('hw', 'items[9].model')
l22 = math.sqrt(1 - 0.81); l32 = (0.2 - 0.81) / l22; l33sq = 1 - 0.81 - l32 ** 2
for sub in (f'{l22:.4f}', f'{l32:.4f}', f'{l33sq:.3f}'):
    has('hw', 'items[9].model', sub)
pv3 = np.array([1, -1, -1.])
wE, VE = np.linalg.eigh(Cb); w2 = wE.copy(); w2[w2 < 0] = 0.01; C2 = VE @ np.diag(w2) @ VE.T; dg = np.sqrt(np.diag(C2)); C3 = C2 / np.outer(dg, dg)
ck('hw items[9] (b) variance -0.2, bound 0.62, smallest eigenvalue -0.177', abs(pv3 @ Cb @ pv3 + 0.2) < 1e-12 and abs(0.81 - math.sqrt(0.19 * 0.19) - 0.62) < 1e-12 and f'{wE[0]:.3f}' in model)
ck('hw items[9] (c) repaired correlations 0.779, 0.779, 0.233; variance 0.352; sd about 5,930; VaR about 13,800',
   f'{C3[0, 1]:.3f}' == '0.779' and f'{C3[1, 2]:.3f}' == '0.233' and f'{pv3 @ C3 @ pv3:.3f}' == '0.352' and '0.352' in model
   and abs(1e4 * math.sqrt(0.352) - 5930) < 5 and abs(2.33 * 5930 - 13800) < 50)
ck('hw items[9] (d) all-long variance 7 before, 6.58 after, sd down about 3%', abs(np.ones(3) @ Cb @ np.ones(3) - 7) < 1e-12 and f'{np.ones(3) @ C3 @ np.ones(3):.2f}' == '6.58' and '6.58' in model
   and round(100 * (1 - math.sqrt(6.58 / 7))) == 3)
PAY = np.array([[1, 80, 0, 20], [1, 90, 0, 10], [1, 100, 0, 0], [1, 110, 10, 0], [1, 120, 20, 0]], float)
KEY = PAY.copy(); KEY[1, 3] = 10.01
par = np.array([100, -1, 1, -1.])
ck('hw items[10] parity direction (100,-1,1,-1) pays nothing; PAY has rank 3', np.allclose(PAY @ par, 0) and np.linalg.matrix_rank(PAY) == 3)
sk = np.linalg.svd(KEY, compute_uv=False)
ck('hw items[10] byKey.test-10: keyed table has a singular value about 0.00008, below 1e-5 times the largest but above 1e-5', f'{sk[3]:.5f}' == '0.00008' and 1e-5 < sk[3] < 1e-5 * sk[0] and '0.00008' in at('hw', 'items[10].feedback.byKey.test-10'))
ck('hw items[10] byKey.test-12: two calls, less the stock, plus 100 bonds fits the keyed table', np.allclose(KEY @ [100, -1, 2, 0], [20, 10, 0, 10, 20]))
ck('hw items[10] byKey.test-4: stock minus a call fits the covered call and is longer than X^+ y', np.allclose(PAY @ [0, 1, -1, 0], [80, 90, 100, 100, 100]) and np.linalg.norm(np.linalg.pinv(PAY, rcond=1e-10) @ [80, 90, 100, 100, 100]) < math.sqrt(2))

# ----------------------------------------------------------------------------------------------------
# problems-4
# ----------------------------------------------------------------------------------------------------
Ap_ = np.array([[-4., 2], [1, -3]]); Mp = np.array([[1., 0], [1, 1]]); Bp = np.linalg.inv(Mp) @ Ap_ @ Mp
val('ps', 'items[0].parts[0].widget.answer', Bp[1, 1]); slip('ps', 'items[0].parts[0].widget', 'reversed', (Mp @ Ap_ @ np.linalg.inv(Mp))[1, 1]); slip('ps', 'items[0].parts[0].widget', 'unchanged', Ap_[1, 1])
ck('ps items[0] B = [[-2,2],[0,-5]], eigenvalues -5, -2', np.allclose(Bp, [[-2, 2], [0, -5]]) and sorted(at('ps', 'items[0].parts[1].widget.answers')) == [-5, -2] and np.allclose(sorted(np.linalg.eigvals(Ap_)), [-5, -2]))
ck('ps items[0].parts[2] y = (2,-3) is an eigenvector of B for -5; M y = (2,-1) is one of A; M^-1 y = (2,-5)', np.allclose(Bp @ [2, -3], [-10, 15]) and np.allclose(Mp @ [2, -3], [2, -1]) and np.allclose(Ap_ @ [2, -1], [-10, 5])
   and np.allclose(np.linalg.inv(Mp) @ [2, -3], [2, -5]) and at('ps', 'items[0].parts[2].widget.answer') == '(2, -1)')
cc = np.linalg.solve(np.array([[1., 2], [1, -1]]), [5, 2])
ck('ps items[0].parts[3] (c1, c2) = (3, 1); M^-1 u0 = (5, -3)', np.allclose(cc, [3, 1]) and at('ps', 'items[0].parts[3].widget.answer') == '(3, 1)' and np.allclose(np.linalg.inv(Mp) @ [5, 2], [5, -3]))
tot = (expm(Ap_) @ [5, 2]).sum()
val('ps', 'items[0].parts[4].widget.answer', tot); slip('ps', 'items[0].parts[4].widget', 'coefficients-only', 3 * e ** -2 + e ** -5); slip('ps', 'items[0].parts[4].widget', 'u1-only', (expm(Ap_) @ [5, 2])[0])
slip('ps', 'items[0].parts[4].widget', 'rates-swapped', 6 * e ** -5 + e ** -2); slip('ps', 'items[0].parts[4].widget', 'carried', 2 * e ** -2 + 3 * e ** -5)
St = np.array([[16., 20], [20, 34]]); Lt = np.linalg.cholesky(St); wt = np.linalg.solve(Lt, [8, 4])
val('ps', 'items[1].parts[0].widget.answer', Lt[1, 1]); slip('ps', 'items[1].parts[0].widget', 'no-subtract', math.sqrt(34)); slip('ps', 'items[1].parts[0].widget', 'subtract-sigma', math.sqrt(34 - 20))
val('ps', 'items[1].parts[1].widget.answer', wt[1]); slip('ps', 'items[1].parts[1].widget', 'used-x1', (4 - 5 * 8) / 3); slip('ps', 'items[1].parts[1].widget', 'no-subtract', 4 / 3); slip('ps', 'items[1].parts[1].widget', 'carried', (4 - 10) / math.sqrt(34))
dt = math.sqrt(d2([8, 4], St))
val('ps', 'items[1].parts[2].widget.answer', dt); slip('ps', 'items[1].parts[2].widget', 'ignore-correlation', math.sqrt(4 + 16 / 34)); slip('ps', 'items[1].parts[2].widget', 'carried', math.sqrt(4 + 144))
val('ps', 'items[1].parts[3].widget.answer', math.exp(-4)); slip('ps', 'items[1].parts[3].widget', 'used-d', math.exp(-dt / 2)); slip('ps', 'items[1].parts[3].widget', 'no-half', math.exp(-8))
slip('ps', 'items[1].parts[3].widget', 'carried', math.exp(-(4 + 16 / 34) / 2)); has('ps', 'items[1].parts[3].feedback.correct', f'one hour in {1 / math.exp(-4):.0f}')
Xr_ = np.array([[2., 8], [1, 4], [2, 8]]); yr = np.array([35., 17, 33])
ck('ps items[2] X^T X = [[9,36],[36,144]], zero second pivot, eigenvalue 153', np.allclose(Xr_.T @ Xr_, [[9, 36], [36, 144]]) and at('ps', 'items[2].parts[0].widget.answer') == 0 and abs(max(np.linalg.eigvalsh(Xr_.T @ Xr_)) - at('ps', 'items[2].parts[1].widget.answer')) < 1e-9)
slip('ps', 'items[2].parts[0].widget', 'subtract-entry', math.sqrt(144 - 36))
ck('ps items[2].parts[2] X^+ y = (1, 4); (17,0) and (0,4.25) fit equally; prediction 51', np.allclose(np.linalg.pinv(Xr_) @ yr, [1, 4]) and np.allclose(Xr_ @ [17, 0], Xr_ @ [1, 4]) and np.allclose(Xr_ @ [0, 4.25], Xr_ @ [1, 4])
   and at('ps', 'items[2].parts[3].widget.answer') == 1 * 3 + 4 * 12)
Qp = np.array([[-0.1, 0.4], [0.1, -0.4]]); Mq = np.array([[0., 1], [1, 0]]); Qq = np.linalg.inv(Mq) @ Qp @ Mq
ck('ps items[3] eigenvalues 0, -0.5; steady (0.8, 0.2); relabelled generator and steady (0.2, 0.8)', np.allclose(sorted(np.linalg.eigvals(Qp)), [-0.5, 0]) and np.allclose(expm(Qp, 200.) @ [1, 0], [0.8, 0.2])
   and np.allclose(Qq, [[-0.4, 0.1], [0.4, -0.1]]) and np.allclose(expm(Qq, 200.) @ [1, 0], [0.2, 0.8]))
p5 = (expm(Qq, 5.0) @ [1, 0])[0]
val('ps', 'items[3].parts[3].widget.answer', p5); slip('ps', 'items[3].parts[3].widget', 'running-chance', 0.8 + 0.2 * e ** -2.5); slip('ps', 'items[3].parts[3].widget', 'no-steady', 0.8 * e ** -2.5)
slip('ps', 'items[3].parts[3].widget', 'restart-rate', 0.2 + 0.8 * e ** -2.0); slip('ps', 'items[3].parts[3].widget', 'one-hour', 0.2 + 0.8 * e ** -0.5)
val('ps', 'items[3].parts[4].widget.answer', math.log(80) / 0.5); slip('ps', 'items[3].parts[4].widget', 'running-start', math.log(20) / 0.5); slip('ps', 'items[3].parts[4].widget', 'no-coefficient', math.log(100) / 0.5)
slip('ps', 'items[3].parts[4].widget', 'restart-rate', math.log(80) / 0.4); slip('ps', 'items[3].parts[4].widget', 'multiplied', math.log(80) * 0.5)

# ----------------------------------------------------------------------------------------------------
# code widgets: the solution, the starter and wrong programs through the widget's own hidden tests
# ----------------------------------------------------------------------------------------------------
def close(a, b, rel, ab):
    if isinstance(b, bool) or isinstance(a, (bool, np.bool_)):
        return bool(a) == bool(b) and isinstance(a, (bool, np.bool_))
    if isinstance(b, (list, tuple)) or isinstance(a, (list, tuple, np.ndarray)):
        a = list(a); b = list(b) if isinstance(b, (list, tuple)) else [b]
        return len(a) == len(b) and all(close(x, y, rel, ab) for x, y in zip(a, b))
    try:
        return cmath.isclose(complex(a), complex(b), rel_tol=rel, abs_tol=ab)
    except Exception:
        return False


def page_key(spec, src):
    """Key the page gives: None (all pass), 'error' (the source does not load) or 'test-N' (first failing hidden test)."""
    env = {}
    try:
        exec((spec.get('prelude') or '') + '\n' + src, env)
    except Exception:
        return 'error'
    env['__learner_source__'] = src
    for i, t in enumerate(spec['tests']):
        tol = t.get('tol'); rel, ab = ((tol.get('rel', 0), tol.get('abs', 0)) if isinstance(tol, dict) else (1e-9, 1e-12))
        try:
            if t.get('setup'):
                exec(t['setup'], env)
            got = eval(t['call'], env)
            if t['compare'] == 'raises':
                ok = False
            else:
                exp = t['expect']
                if isinstance(exp, str):
                    exp = eval(exp, env)
                ok = (got == exp) if t['compare'] == 'equal' else close(got, exp, rel, ab)
        except Exception as ex:
            ok = t['compare'] == 'raises' and type(ex).__name__ == t['expect']
        if not ok:
            return f'test-{i + 1}'
    return None


CODE = [('l14', 'screens[8]'), ('l14', 'screens[9]'), ('l15', 'screens[8]'), ('l15', 'screens[9]'), ('l16', 'screens[8]'), ('l16', 'screens[9]'),
        ('l17', 'screens[8]'), ('l17', 'screens[9]'), ('hw', 'items[7]'), ('hw', 'items[8]'), ('hw', 'items[10]')]
with np.errstate(all='ignore'):
    for f, p in CODE:
        spec = at(f, p + '.widget')
        ck(f'{FILES[f]}#{p} solution passes its hidden tests', page_key(spec, spec['solution']) is None, str(page_key(spec, spec['solution'])))
        k = page_key(spec, spec['starter'])
        ck(f'{FILES[f]}#{p} starter fails', k is not None)
        line = at(f, p + '.feedback.byKey.error')
        # the page shows byKey.error only when the source does not load; a starter with `...` left in loads and fails test 1
        # fix pass (round 1): a line that names a run-time mistake must be reachable by it; a load-only line must be reached by a load failure
        names_runtime = any(w in line for w in ('`...`', 'Replace', 'full_matrices', 'column per', 'stopped with'))
        ck(f'{FILES[f]}#{p}.feedback.byKey.error is reached by the mistake it names (a run-time stop)', not names_runtime or k == 'error',
           f'unfilled or run-time-failing code grades {k}, so the page shows the generic line, never: "{line[:70]}"')
        kb = page_key(spec, spec['solution'] + '\ndef broken(:\n    pass\n')
        ck(f'{FILES[f]}#{p}.feedback.byKey.error is a load-failure line, and a syntax slip grades error', 'did not load' in line and kb == 'error', f'{kb}: "{line[:70]}"')

    # (file, path, name, [(old, new), ...], key the page grader gave)
    MUT = [
        ('l14', 'screens[8]', 'entrywise exp', [('return np.real(X @ E @ np.linalg.inv(X))', 'return np.exp(A * t)')], 'test-1'),
        ('l14', 'screens[8]', 'X.T in place of the inverse', [('np.linalg.inv(X)', 'X.T')], 'test-4'),
        ('l14', 'screens[9]', 'first column, ignoring u0', [('return expm_eig(A, t) @ np.asarray(u0, dtype=float)', 'return expm_eig(A, t)[:, 0]')], 'test-6'),
        ('l14', 'screens[9]', 'u0 on the left', [('return expm_eig(A, t) @ np.asarray(u0, dtype=float)', 'return np.asarray(u0, dtype=float) @ expm_eig(A, t)')], 'test-3'),
        ('l15', 'screens[8]', 'refuses only a negative root', [('if rest <= 0', 'if rest < 0')], 'test-6'),
        ('l15', 'screens[8]', 'covariance not divided by l11', [('l21 = b / l11', 'l21 = b')], 'test-1'),
        ('l15', 'screens[9]', 'Z @ L (the transposed factor)', [('return Z @ L.T', 'return Z @ L')], 'test-2'),
        ('l15', 'screens[9]', 'Sigma used as the factor', [('L = np.linalg.cholesky(np.asarray(Sigma, dtype=float))', 'L = np.asarray(Sigma, dtype=float)')], 'test-2'),
        ('l16', 'screens[8]', 'returns d^2', [('return float(np.sqrt(d @ w))', 'return float(d @ w)')], 'test-1'),
        ('l16', 'screens[8]', 'ignores mu', [('- np.asarray(mu, dtype=float)', '')], 'test-3'),
        ('l16', 'screens[8]', 'z-scores only', [('w = np.linalg.solve(np.asarray(Sigma, dtype=float), d)', 'w = d / np.diag(np.asarray(Sigma, dtype=float))')], 'test-1'),
        ('l16', 'screens[9]', 'rho as the slope', [('slope = S[1, 0] / S[0, 0]', 'slope = S[1, 0] / np.sqrt(S[0, 0] * S[1, 1])')], 'test-1'),
        ('l16', 'screens[9]', 'returns the variance', [('float(np.sqrt(var))', 'float(var)')], 'test-1'),
        ('l17', 'screens[8]', 'no cut-off', [('keep = s > tol * s.max()', 'keep = s > 0')], 'test-2'),
        ('l17', 'screens[8]', 'U and V swapped', [('return Vt.T @ np.diag(s_inv) @ U.T', 'return U @ np.diag(s_inv) @ Vt')], 'test-1'),
        ('l17', 'screens[8]', 'np.linalg.pinv', [('return Vt.T @ np.diag(s_inv) @ U.T', 'return np.linalg.pinv(A, rcond=tol)')], 'test-6'),
        ('l17', 'screens[9]', 'drops tol', [('return pinv_svd(X, tol) @ np.asarray(y, dtype=float)', 'return pinv_svd(X) @ np.asarray(y, dtype=float)')], 'test-5'),
        ('hw', 'items[7]', 'Z @ L', [('Z @ L.T', 'Z @ L')], 'test-1'),
        ('hw', 'items[7]', 'no mean', [('np.asarray(mu, dtype=float) + Z @ L.T', 'Z @ L.T')], 'test-1'),
        ('hw', 'items[8]', 'np.linalg.lstsq', [('return Vt[keep].T @ (c / s[keep])', 'return np.linalg.lstsq(X, y, rcond=tol)[0]')], 'test-6'),
        # homework items[10]: one wrong program per byKey.test-N line
        ('hw', 'items[10]', 'normal equations', [('w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])', 'w = np.linalg.solve(A.T @ A, A.T @ y)')], 'test-1'),
        ('hw', 'items[10]', 'counts every singular value', [('int(keep.sum())', 'len(s)')], 'test-2'),
        ('hw', 'items[10]', 'returns the fit, not the residual', [('return w, y - A @ w,', 'return w, A @ w,')], 'test-3'),
        ('hw', 'items[10]', 'drops the bond column (stock minus call)', [('w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])', 'w = np.concatenate([[0.0], np.linalg.solve(A[:, 1:].T @ A[:, 1:], A[:, 1:].T @ y)]) if A.shape[0] > 3 else Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])')], 'test-4'),
        ('hw', 'items[10]', 'parity part of 1e-9', [('w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])', 'w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep]) + 1e-9 * np.array([100.0, -1, 1, -1])')], 'test-5'),
        ('hw', 'items[10]', 'residual with the wrong sign', [('y - A @ w', 'A @ w - y')], 'test-7'),
        ('hw', 'items[10]', 'full_matrices=True', [('np.linalg.svd(A, full_matrices=False)', 'np.linalg.svd(A, full_matrices=True)'), ('U[:, keep].T', 'U[:, :len(s)][:, keep].T')], 'test-8'),
        ('hw', 'items[10]', 'rank counted from the columns', [('int(keep.sum())', 'int(A.shape[1] - 1)')], 'test-9'),
        ('hw', 'items[10]', 'tol alone, not tol times the largest', [('keep = s > tol * s.max()', 'keep = s > tol')], 'test-10'),
        ('hw', 'items[10]', 'counts the nonzero singular values', [('int(keep.sum())', 'int((s > 1e-12).sum())')], 'test-11'),
        ('hw', 'items[10]', 'cut-off fixed at 1e-5', [('keep = s > tol * s.max()', 'keep = s > 1e-5 * s.max()')], 'test-12'),
        ('hw', 'items[10]', 'np.linalg.pinv', [('w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])', 'w = np.linalg.pinv(A, rcond=tol) @ y')], 'test-13'),
    ]
    reached = set()
    for f, p, name, reps, page in MUT:
        spec = at(f, p + '.widget'); src = spec['solution']; found = True
        for a, b in reps:
            found &= a in src; src = src.replace(a, b)
        k = page_key(spec, src)
        ck(f'{FILES[f]}#{p} wrong program "{name}" first fails {page} (as on the page)', found and k == page, f'native harness gives {k}; mutant text found: {found}')
        if f == 'hw' and p == 'items[10]' and k:
            reached.add(k)
    bk = at('hw', 'items[10].feedback.byKey')
    for key in sorted((k for k in bk if k.startswith('test-')), key=lambda x: int(x[5:])):
        if key == 'test-6':
            continue   # informational line (the digital is outside the column space); no natural wrong program fails test 6 first
        ck(f'homework-4#items[10].feedback.byKey.{key} is reached by a wrong program that first fails that test', key in reached)
    ck('homework-4#items[10] test 6: the digital is outside the column space (residual nonzero)', np.linalg.norm(PAY @ (np.linalg.pinv(PAY, rcond=1e-10) @ [0, 0, 0, 1, 1.]) - [0, 0, 0, 1, 1]) > 0.1)

    # a program that breaks the stated rule ("below tol times the largest") must not pass
    for f, p in (('l17', 'screens[8]'), ('hw', 'items[8]')):
        spec = at(f, p + '.widget'); src = spec['solution'].replace('keep = s > tol * s.max()', 'keep = s > tol')
        k = page_key(spec, src)
        ck(f'{FILES[f]}#{p}: the absolute cut-off `s > tol` (not tol times the largest) fails a hidden test', k is not None,
           'it passes every hidden test here and on the page; e.g. 1e-12 * [[1, 2], [3, 4]] is then sent to the zero matrix')
        # fix pass (round 1): the added tiny-matrix test is the first to fail, and its byKey line names the absolute cut-off
        last = f"test-{len(spec['tests'])}"
        ck(f'{FILES[f]}#{p}: the absolute cut-off first fails the last (tiny-matrix) test, whose byKey line names it', k == last
           and '`tol` times the largest' in at(f, p + '.feedback.byKey').get(last, '') and 'tiny entries' in spec['how'], str(k))

# ----------------------------------------------------------------------------------------------------
fails = [x for x in results if not x[1]]
for name, _, detail in fails:
    print(f'FAIL {name} :: {detail}')
print(f'eigen L4 concepts: {len(results)} checks, {len(results) - len(fails)} pass, {len(fails)} fail')
sys.exit(1 if fails else 0)
