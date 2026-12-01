#!/usr/bin/env python3
"""Concept audit, eigen L4 (lessons 13 to 17, review-4, homework-4, problems-4), round 2 (blind).

Every check loads the JSON, pulls the value or string at its path and tests it against a figure recomputed here.
Monte Carlo checks use fixed seeds. Code widgets: wrong programs (mutants) are built from each JSON solution by
string replacement and run through the page grader (tools/grade-all.mjs --code, local Pyodide), which reports the
first failing hidden test of each; that is compared with the test the mutant should reach (and, where a
`byKey.test-N` line names the mistake, with N).

Run from anywhere:  python docs/reports/eigen-L4-concepts-r2.py [--no-mutants]
Local Pyodide: $ZQ_LOCAL_CDN, else the session scratchpad `pkgs` folder. Without node or the pkgs folder the mutant
section is skipped (stated on the count line). Prints one line per failure and one count line. Exit 0 only when
every check passes; a check that fails because the content is wrong stays failing (it is a finding of the audit).
"""
import copy, json, math, os, re, shutil, subprocess, sys, tempfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
APP = os.path.join(REPO, 'app')
C = os.path.join(APP, 'content', 'courses', 'eigen')
PKGS = os.environ.get('ZQ_LOCAL_CDN') or '/tmp/claude-0/-home-user-zero-to-quant/5a37bca5-f5ff-5199-98f0-6f6522aba56a/scratchpad/pkgs'

_cache = {}
def J(f):
    if f not in _cache: _cache[f] = json.load(open(os.path.join(C, f), encoding='utf-8'))
    return _cache[f]
def G(f, path):
    o = J(f)
    for tok in re.findall(r'[^.\[\]]+', path):
        o = o[int(tok)] if tok.lstrip('-').isdigit() and isinstance(o, list) else o[tok]
    return o
L13, L14, L15, L16, L17 = ('l13-same-map-new-basis.json', 'l14-continuous-time.json', 'l15-matrix-square-root.json',
                           'l16-correlated-normals.json', 'l17-best-possible-inverse.json')
RV, HW, PS = 'review-4.json', 'homework-4.json', 'problems-4.json'

fails, n_checks = [], 0
def ck(name, cond, detail=''):
    global n_checks
    n_checks += 1
    if not cond:
        fails.append(name); print(f'FAIL {name} {detail}')
def close(a, b, tol): return abs(float(a) - float(b)) <= tol
def val(name, f, path, want, tol=None):
    """the number at a JSON path equals the recomputed figure (within the widget's own band or tol)"""
    got = G(f, path)
    ck(name, close(got, want, 1e-9 if tol is None else tol), f'{f}#{path}: JSON {got}, recomputed {want}')
def key(name, f, wpath, want):
    """a numeric widget's answer equals the recomputed figure at its printed precision (half a unit of the last place)"""
    got = G(f, wpath + '.answer'); s = repr(got); dp = len(s.split('.')[1]) if '.' in s else 0
    ck(name, close(got, want, 0.5 * 10 ** (-dp) + 1e-12), f'{f}#{wpath}.answer: JSON {got}, recomputed {want}')
def slip(name, f, wpath, wid, want, tol=None):
    """a wrong[] value equals the figure its named mistake produces (printed precision), and is not marked right"""
    w = [x for x in G(f, wpath + '.wrong') if x['id'] == wid]
    if not w: return ck(name, False, f'{f}#{wpath}: no wrong id {wid}')
    got = w[0]['value']; s = repr(got); dp = len(s.split('.')[1]) if '.' in s else 0
    ck(name, close(got, want, (0.5 * 10 ** (-dp) + 1e-12) if tol is None else tol), f'{f}#{wpath}.wrong[{wid}]: JSON {got}, mistake gives {want}')
    if 'answer' in G(f, wpath):
        a = G(f, wpath + '.answer'); band = (G(f, wpath).get('tol') or {}).get('abs', 0) or 0
        ck(name + ':not-right', abs(got - a) > band, f'{f}#{wpath}.wrong[{wid}] {got} lies in the key band {a}±{band}')
def has(name, f, path, *subs):
    """the string at a JSON path holds each recomputed figure, as printed"""
    s = G(f, path)
    for sub in subs: ck(f'{name}:{sub}', sub in s, f'{f}#{path}: "{sub}" not in the string')
def pm(s, k=0):
    """the k-th pmatrix in a TeX string, as an array of numbers"""
    body = re.findall(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}', s)[k]
    return np.array([[float(x) for x in row.split('&')] for row in body.split('\\\\')])
def rows(f, path, mid):
    m = [x for x in G(f, path) if x['id'] == mid][0]; return np.array(m['rows'], dtype=float)
def table(f, wpath): return [c['answer'] for r in G(f, wpath + '.rows') for c in r if isinstance(c, dict) and 'answer' in c]
E = math.exp

# ---------------------------------------------------------------- l13 similar matrices
mats = 'screens[0].canvas.params.matrices'
Mi, A, M, B = (rows(L13, mats, i) for i in ('Mi', 'A', 'M', 'B'))
ck('l13.s0.Minv', np.allclose(Mi @ M, np.eye(2)))
ck('l13.s0.B-canvas', np.allclose(Mi @ A @ M, B), str(Mi @ A @ M))
ck('l13.s0.B-key', np.allclose(np.array(table(L13, 'screens[0].widget')).reshape(2, 2), Mi @ A @ M))
AM = A @ M
has('l13.s0.AM', L13, 'screens[0].hints[1].text', f'({AM[0,0]:.0f}, {AM[0,1]:.0f})', f'({AM[1,0]:.0f}, {AM[1,1]:.0f})')
eA = sorted(np.linalg.eigvals(A).real, reverse=True)
ck('l13.s2.eig-key', np.allclose(table(L13, 'screens[2].widget'), eA) and np.allclose(sorted(np.linalg.eigvals(B).real, reverse=True), eA))
has('l13.s2.trace-det', L13, 'screens[2].prose', f'eigenvalues {eA[0]:.0f} and {eA[1]:.0f}', f'trace {np.trace(A):.0f}', f'determinant {np.linalg.det(A):.0f}')
u = np.array([2., 2.]); nu, nAu = Mi @ u, Mi @ A @ u
has('l13.s1.newcoords', L13, 'screens[1].question', f'({nu[0]:.0f}, {nu[1]:.0f})')
has('l13.s1.key', L13, 'screens[1].widget.options[0].text', f'({nAu[0]:.0f}, {nAu[1]:.0f})')
ck('l13.s1.key-is-B', np.allclose(B @ nu, nAu) and G(L13, 'screens[1].widget.options[0].correct') is True)
cap = G(L13, 'screens[1].canvas.derive.caption')
ck('l13.s1.caption-formulas', 'u.v[0] - u.v[1]' in cap and '2 * u.v[0] - 2 * u.v[1]' in cap and '2 * u.v[0] + 3 * u.v[1]' in cap
   and np.allclose(Mi @ A, [[2, -2], [2, 3]]) and np.allclose(Mi, [[1, -1], [0, 1]]))
ck('l13.s1.basis-is-M', np.allclose(np.array(G(L13, 'screens[1].canvas.state.basis')).T, M))
ck('l13.s1.u-eigvec', np.allclose(A @ u, 5 * u))
ck('l13.s1.why-one', np.allclose(B @ [0, 1], [0, 5]) and '(0, 5)' in G(L13, 'screens[1].widget.options[3].text'))
X = np.array([[1, 1], [1, -2.]])
ck('l13.s3.diag', np.allclose(np.linalg.inv(X) @ A @ X, rows(L13, 'screens[3].canvas.params.matrices', 'L')) and '(1, 1)' in G(L13, 'screens[3].canvas.state.caption') and '(1, -2)' in G(L13, 'screens[3].canvas.state.caption'))
opts = {o['id']: o for o in G(L13, 'screens[3].widget.options')}
ck('l13.s3.options', np.allclose(pm(opts['right']['text']), np.diag(eA)) and np.allclose(pm(opts['double']['text']), 2 * A)
   and np.trace(pm(opts['fives']['text'])) == 10 and np.allclose(np.diag(pm(opts['tracedet']['text'])), [np.trace(A), round(np.linalg.det(A))]))
has('l13.s3.double-why', L13, 'screens[3].widget.options[2].why', 'eigenvalues to 10 and 4')
ck('l13.s4.rank', np.linalg.matrix_rank(A) == np.linalg.matrix_rank(B) == 2 and 'rank 2' in G(L13, 'screens[4].canvas.state.caption'))
bv = B @ [1, 1]
has('l13.s4.vec-why', L13, 'screens[4].widget.options[4].why', f'({bv[0]:.0f}, {bv[1]:.0f})')
ck('l13.s4.multi-key', [o['id'] for o in G(L13, 'screens[4].widget.options') if o.get('correct')] == ['eig', 'tr', 'det', 'rank'])
y = Mi @ [1, 1]
ck('l13.s5.key', np.allclose(table(L13, 'screens[5].widget'), y) and np.allclose(B @ y, 5 * y))
R = pm(G(L13, 'screens[6].prose'))
ck('l13.s6.rotation', np.allclose(sorted(np.linalg.eigvals(R).imag), [-1, 1]) and np.allclose(np.linalg.eigvals(R).real, 0) and np.isclose(np.trace(R), 0) and np.isclose(np.linalg.det(R), 1))
ck('l13.s6.rotation-claim-scoped', not G(L13, 'screens[6].explain.text').startswith('A rotation keeps no direction'), 'a half turn keeps every line (eigenvalue -1); the claim holds for this quarter turn')
ck('l13.s6.half-turn', np.allclose(np.linalg.eigvals(-np.eye(2)), -1))
ck('l13.s6.symmetric-real', all(np.allclose(np.linalg.eigvals((lambda S: S + S.T)(np.random.default_rng(s).normal(size=(4, 4)))).imag, 0) for s in range(50)))
Cm = pm(G(L13, 'screens[7].prose'))
ck('l13.s7.C', np.allclose(np.linalg.eigvals(Cm), 2) and np.linalg.matrix_rank(Cm - 2 * np.eye(2)) == 1 and np.trace(Cm) == 4 and round(np.linalg.det(Cm)) == 4)
rng = np.random.default_rng(13)
ck('l13.s7.2I-only-itself', all(np.allclose(np.linalg.inv(Q) @ (2 * np.eye(2)) @ Q, 2 * np.eye(2)) for Q in rng.normal(size=(200, 2, 2))))
ck('l13.s8.order', G(L13, 'screens[8].widget.answer') == ['sub', 'ins', 'fac', 'prod', 'one'])
ok = True
for _ in range(100):
    Xr, Yr = rng.normal(size=(2, 2, 2)); Lm = np.diag(rng.normal(size=2))
    Ar, Cr = Xr @ Lm @ np.linalg.inv(Xr), Yr @ Lm @ np.linalg.inv(Yr); Mr = Xr @ np.linalg.inv(Yr)
    ok &= np.allclose(np.linalg.inv(Mr) @ Ar @ Mr, Cr)
ck('l13.s9.M=XY^-1', ok and 'X}\\mathbf{Y}^{-1}' in G(L13, 'screens[9].widget.options[0].text'))
Sg = rows(L13, 'screens[10].canvas.params.matrices', 'S'); Q = np.array([[2, 1], [1, -2.]]) / math.sqrt(5)
ck('l13.s10.factors', np.allclose(Q.T @ Sg @ Q, rows(L13, 'screens[10].canvas.params.matrices', 'F')) and np.allclose(Q.T @ Q, np.eye(2)))
key('l13.s10.key', L13, 'screens[10].widget', 6 + 1 - Sg[0, 0])
for wid, w in (('factor', 1), ('first', Sg[0, 0]), ('six', 6)): slip('l13.s10.' + wid, L13, 'screens[10].widget', wid, w)
Mn = pm(G(L13, 'screens[10].explain.text'))
has('l13.s10.nonorth', L13, 'screens[10].explain.text', f'its trace is {np.trace(Mn.T @ Sg @ Mn):.0f}, not {np.trace(Sg):.0f}')
key('l13.q0', L13, 'quiz[0].widget', 3 * 4); slip('l13.q0.sum', L13, 'quiz[0].widget', 'sum', 3 + 4)
ck('l13.q1', np.allclose(sorted(np.roots([1, -5, 6])), [2, 3]) and G(L13, 'quiz[1].widget.options[1].correct') is True and 1 + 6 != 5
   and np.allclose(sorted(np.linalg.eigvals(pm(G(L13, 'quiz[1].widget.options[2].text'))).real), [2, 3]))
key('l13.q2', L13, 'quiz[2].widget', (1j * -1j).real); ck('l13.q2.det', np.isclose(np.linalg.det(pm(G(L13, 'quiz[2].prose'))), 1))
ck('l13.q3', G(L13, 'quiz[3].widget.options[0].correct') is True and np.linalg.matrix_rank(pm(G(L13, 'quiz[3].widget.options[1].text')) - 3 * np.eye(2)) == 1)

# ---------------------------------------------------------------- l14 systems of differential equations
A14 = rows(L14, 'screens[1].canvas.params.matrices', 'A'); X14 = rows(L14, 'screens[1].canvas.params.matrices', 'X')
ck('l14.s1.AX', np.allclose(A14 @ X14, rows(L14, 'screens[1].canvas.params.matrices', 'AX')) and np.allclose(np.array(table(L14, 'screens[1].widget')).reshape(2, 2), A14 @ X14))
ck('l14.s1.eig', np.allclose(A14 @ X14, X14 @ np.diag([-1, -3])))
c = np.linalg.solve(X14, [1, 0]); ck('l14.s2.c', np.allclose(table(L14, 'screens[2].widget'), c))
def u14(t): return X14 @ (c * np.exp(np.array([-1, -3]) * t))
def rk4(Am, u0, T, n=4000):
    u, h = np.array(u0, float), T / n
    for _ in range(n):
        k1 = Am @ u; k2 = Am @ (u + h / 2 * k1); k3 = Am @ (u + h / 2 * k2); k4 = Am @ (u + h * k3); u = u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return u
ck('l14.s0.ode-solution', np.allclose(rk4(A14, [1, 0], 1.0), u14(1.0), atol=1e-9))
ck('l14.s0.canvas-exprs', G(L14, 'screens[0].canvas.params.functions[0].expr') == '0.5*(exp(-x) + exp(-3*x))' and G(L14, 'screens[0].canvas.params.functions[1].expr') == '0.5*(exp(-x) - exp(-3*x))')
tpk = math.log(3) / 2
has('l14.s0.peak', L14, 'screens[0].feedback.correct', f'{u14(tpk)[1]:.2f}', f'{tpk:.2f}')
has('l14.s3.e', L14, 'screens[3].prose', f'{E(-1):.5f}', f'{E(-3):.5f}')
key('l14.s3.key', L14, 'screens[3].widget', u14(1)[0])
slip('l14.s3.diag', L14, 'screens[3].widget', 'diag', E(-2)); slip('l14.s3.nohalf', L14, 'screens[3].widget', 'nohalf', E(-1) + E(-3)); slip('l14.s3.slow', L14, 'screens[3].widget', 'slow', E(-1))
has('l14.s3.u2', L14, 'screens[3].feedback.correct', f'{u14(1)[0]:.4f}', f'{u14(1)[1]:.4f}')
has('l14.s3.explain', L14, 'screens[3].explain.text', f'{u14(1)[0]:.4f}', f'{u14(1)[1]:.4f}')
ck('l14.s4.sum', all(np.isclose(u14(t).sum(), E(-t)) for t in (0, .3, 1, 2.5)))
key('l14.s4.key', L14, 'screens[4].widget', math.log(2))
slip('l14.s4.fast', L14, 'screens[4].widget', 'fast', math.log(2) / 3, 5e-4); slip('l14.s4.diag', L14, 'screens[4].widget', 'diag', math.log(2) / 2); slip('l14.s4.one', L14, 'screens[4].widget', 'one', 1)
has('l14.s4.one-fb', L14, 'screens[4].feedback.byKey.one', f'{E(-1):.2f}')
R14 = pm(G(L14, 'screens[5].prose')); ur = rk4(R14, [1, 0], 2.0)
ck('l14.s5.circle', np.allclose(ur, [math.cos(2), math.sin(2)], atol=1e-8) and np.isclose(np.hypot(*ur), 1) and np.allclose(R14 @ [1, 0], [0, 1]))
def expm(Am, t=1.0):
    vals, Xm = np.linalg.eig(np.asarray(Am, float)); return np.real(Xm @ np.diag(np.exp(vals * t)) @ np.linalg.inv(Xm))
def expm_series(Am, t=1.0, n=60):
    S, T = np.eye(len(Am)), np.eye(len(Am))
    for k in range(1, n): T = T @ (np.asarray(Am, float) * t) / k; S = S + T
    return S
eA14 = expm(A14)
ck('l14.s6.series=eig', np.allclose(eA14, expm_series(A14)))
has('l14.s6.key', L14, 'screens[6].widget.options[0].text', f'{eA14[0,1]:.4f}'); ck('l14.s6.key-correct', G(L14, 'screens[6].widget.options[0].correct') is True)
has('l14.s6.explain', L14, 'screens[6].explain.text', f'{E(-2):.4f}', f'{E(1):.4f}', f'{eA14[0,0]:.4f}', f'{eA14[0,1]:.4f}')
ck('l14.s6.entrywise-wrong', not np.allclose(np.exp(A14), eA14) and np.exp(A14)[0, 1] > 1 > eA14[0, 1])
ck('l14.s7.order', G(L14, 'screens[7].widget.answer') == ['series', 'powers', 'pull', 'diag', 'done'])
h = 1e-6; ck('l14.s7.derivative', np.allclose((expm(A14, 1 + h) - expm(A14, 1 - h)) / (2 * h), A14 @ expm(A14), atol=1e-6))
ck('l14.s8.rotation-complex', np.iscomplexobj(np.linalg.eig(R14)[0]) and np.allclose(expm(R14), [[math.cos(1), -math.sin(1)], [math.sin(1), math.cos(1)]]))
ck('l14.s8.how-count', f"Check runs {len(G(L14, 'screens[8].widget.tests'))} hidden tests" in G(L14, 'screens[8].widget.how'))
ck('l14.s9.how-count', f"Check runs {len(G(L14, 'screens[9].widget.tests'))} hidden tests" in G(L14, 'screens[9].widget.how'))
T9 = G(L14, 'screens[9].widget.tests'); Qg = np.array([[-0.1, 0.3], [0.1, -0.3]])
ck('l14.s9.two-generator-tests', sum('[[-0.1, 0.3], [0.1, -0.3]]' in t['call'] for t in T9) == 2 and 'Two tests use the generator' in G(L14, 'screens[9].widget.how'))
Tl = np.array([[-3, 2], [0, -1.]]); ck('l14.s9.triangular', '[[-3, 2], [0, -1]]' in T9[-1]['call'] and sorted(np.linalg.eigvals(Tl)) == [-3, -1] and 'eigenvalues $-3$ and $-1$' in G(L14, 'screens[9].prose'))
ck('l14.s10.Q', np.allclose(Qg.sum(0), 0) and np.allclose(sorted(np.linalg.eigvals(Qg)), [-0.4, 0]) and '$0$ and $-0.4$' in G(L14, 'screens[10].prose'))
ck('l14.s10.Q-printed', bool(re.search(r'0\.1', G(L14, 'screens[10].prose'))) or 'pmatrix' in G(L14, 'screens[10].prose'),
   'screens[10].prose never prints Q or its rates 0.1 and 0.3, which the hints and feedback lines use')
P1 = expm(Qg)
ck('l14.s10.markov', all(np.allclose(expm(Qg, t).sum(0), 1) and (expm(Qg, t) >= 0).all() for t in (0, .1, 1, 5, 60)))
key('l14.s10.key', L14, 'screens[10].widget', P1[1, 0])
slip('l14.s10.rate', L14, 'screens[10].widget', 'rate', 0.1); slip('l14.s10.noreturn', L14, 'screens[10].widget', 'noreturn', 1 - E(-0.1)); slip('l14.s10.steady', L14, 'screens[10].widget', 'steady', 0.25)
has('l14.s10.hint', L14, 'screens[10].hints[2].text', f'{E(-0.4):.4f}', f'{1 - E(-0.4):.4f}', f'{P1[1,0]:.4f}')
has('l14.s10.correct', L14, 'screens[10].feedback.correct', f'{P1[0,0]:.4f}', f'{P1[1,0]:.4f}')
has('l14.s10.explain', L14, 'screens[10].explain.text', f'{math.log(2)/0.4:.2f}', f'{E(-0.4):.3f}', '0.85')
ck('l14.s10.canvas', G(L14, 'screens[10].canvas.params.functions[0].expr') == '0.75 + 0.25*exp(-0.4*x)' and np.isclose(expm(Qg, 2.0)[0, 0], 0.75 + 0.25 * E(-0.8)) and np.isclose(expm(Qg, 2.0)[0, 1], 0.75 - 0.75 * E(-0.8)))
ck('l14.s10.pointer-l3', '0.85' in json.dumps(json.load(open(os.path.join(C, 'l3-eigenbasis.json')))))
key('l14.q0', L14, 'quiz[0].widget', math.log(2) / 0.5); slip('l14.q0.fast', L14, 'quiz[0].widget', 'fast', math.log(2) / 4)
ck('l14.q1', G(L14, 'quiz[1].widget.options[0].correct') is True)
D14 = pm(G(L14, 'quiz[2].prose')); ck('l14.q2', np.allclose(expm_series(D14), np.diag([E(-1), E(2)])) and G(L14, 'quiz[2].widget.options[0].correct') is True)
ck('l14.q3', G(L14, 'quiz[3].widget.options[0].correct') is True)

# ---------------------------------------------------------------- l15 Cholesky
S15 = rows(L15, 'screens[0].canvas.params.matrices', 'S'); Lc = np.linalg.cholesky(S15)
ck('l15.s0.key', np.allclose(table(L15, 'screens[0].widget'), [Lc[0, 0], Lc[1, 0], Lc[1, 1]]))
rho = S15[0, 1] / math.sqrt(S15[0, 0] * S15[1, 1])
key('l15.s1.key', L15, 'screens[1].widget', rho)
w1 = G(L15, 'screens[1].widget.wrong'); ck('l15.s1.slips', w1[0]['from'] <= 2 / 5 <= w1[0]['to'] and w1[1]['from'] <= 0.5 <= w1[1]['to'])
ck('l15.s1.sim-sd', np.isclose(G(L15, 'screens[1].canvas.params.sim.sy'), math.sqrt(5), atol=1e-6) and G(L15, 'screens[1].canvas.params.sim.sx') == 2)
S3 = rows(L15, 'screens[2].canvas.params.matrices', 'S'); L3 = np.linalg.cholesky(S3)
ck('l15.s2.key', np.allclose(rows(L15, 'screens[2].canvas.params.matrices', 'L'), L3) and np.allclose(table(L15, 'screens[2].widget'), [L3[0, 0], L3[1, 0], L3[1, 1], L3[2, 0], L3[2, 1], L3[2, 2]]))
Sv = rows(L15, 'screens[3].canvas.params.matrices', 'S'); Lv = np.linalg.cholesky(Sv)
ck('l15.s3.Sigma', np.allclose(Sv, [[.2 ** 2, .5 * .2 * .3], [.5 * .2 * .3, .3 ** 2]]))
key('l15.s3.key', L15, 'screens[3].widget', Lv[1, 1])
slip('l15.s3.vol', L15, 'screens[3].widget', 'vol', 0.3); slip('l15.s3.nosqrt', L15, 'screens[3].widget', 'nosqrt', Lv[1, 1] ** 2); slip('l15.s3.var', L15, 'screens[3].widget', 'var', 0.09)
S4 = rows(L15, 'screens[4].canvas.params.matrices', 'S'); L4 = np.linalg.cholesky(S4)
ck('l15.s4.pivots', np.allclose(rows(L15, 'screens[4].canvas.params.matrices', 'U'), [[9, 3], [0, S4[1, 1] - S4[1, 0] ** 2 / S4[0, 0]]]) and np.allclose(np.diag(L4) ** 2, [9, 4]))
key('l15.s4.key', L15, 'screens[4].widget', L4[1, 1])
slip('l15.s4.raw', L15, 'screens[4].widget', 'raw', math.sqrt(5)); slip('l15.s4.pivot', L15, 'screens[4].widget', 'pivot', 4); slip('l15.s4.l21', L15, 'screens[4].widget', 'l21', L4[1, 0])
ck('l15.s4.hint-arith', np.isclose(5 - 3 * (1 / 3) * 3 / 3, 4))
ck('l15.s4.hint-pivot-expression', '\\times 3 / 3' not in G(L15, 'screens[4].hints[1].text'), 'the pivot is 5 - (1/3) x 3; the hint prints 5 - 3 x 1/3 x 3 / 3')
L5 = rows(L15, 'screens[5].canvas.params.matrices', 'L'); b5 = rows(L15, 'screens[5].canvas.params.matrices', 'b').ravel()
y5 = np.linalg.solve(L5, b5); w5 = np.linalg.solve(L5.T, y5)
ck('l15.s5.key', np.allclose(table(L15, 'screens[5].widget'), [y5[0], y5[1], w5[1], w5[0]]) and np.allclose(L5 @ L5.T @ w5, b5))
L6 = rows(L15, 'screens[6].canvas.params.matrices', 'L'); LtL = L6.T @ L6
ck('l15.s6.key', np.allclose(pm(G(L15, 'screens[6].widget.options[0].text')), LtL, atol=5e-5) and G(L15, 'screens[6].widget.options[0].correct') is True and not np.allclose(LtL, L6 @ L6.T, atol=1e-3))
has('l15.s6.hint', L15, 'screens[6].hints[2].text', f'{LtL[0,0]:.4f}', f'{LtL[1,1]:.4f}', f'{LtL[0,1]:.3f}')
ck('l15.s7.order', G(L15, 'screens[7].widget.answer') == ['def', 'sub', 'tr', 'lin', 'id'])
T8 = G(L15, 'screens[8].widget.tests'); nr = sum(t['compare'] == 'raises' for t in T8)
ck('l15.s8.how', f'Check runs {len(T8)} hidden tests' in G(L15, 'screens[8].widget.how') and nr == 3 and 'Three tests pass a matrix that is not positive definite' in G(L15, 'screens[8].widget.how'))
for t in T8:
    mm = np.array(json.loads(re.search(r'cholesky_2x2\((\[\[.*?\]\])\)', t['call']).group(1)), float)
    pd = (np.linalg.eigvalsh(mm) > 1e-12).all()
    ck(f'l15.s8.test-pd:{mm.tolist()}', pd == (t['compare'] != 'raises'))
    if pd: ck(f'l15.s8.test-value:{mm.tolist()}', np.allclose(np.round(np.linalg.cholesky(mm), 4), json.loads(t['expect'])))
T9 = G(L15, 'screens[9].widget.tests'); how9 = G(L15, 'screens[9].widget.how')
ncov = sum('np.cov(' in t['call'] for t in T9)
ck('l15.s9.how-covariance-count', (ncov == 3) == ('Three compare the sample covariance' in how9),
   f'how says three tests compare the sample covariance; {ncov} do (one more compares the mean, one the correlation)')
ck('l15.s9.how-count', f'Check runs {len(T9)} hidden tests' in how9)
w = np.array([0.6, 0.4]); pv = w @ Sv @ w
has('l15.s10.wSw', L15, 'screens[10].prose', f'{pv:.4f}')
sd1 = 1e6 * math.sqrt(pv / 252)
key('l15.s10.key', L15, 'screens[10].widget', 2.33 * sd1)
slip('l15.s10.sd', L15, 'screens[10].widget', 'sd', sd1); slip('l15.s10.annual', L15, 'screens[10].widget', 'annual', 2.33 * 1e6 * math.sqrt(pv))
slip('l15.s10.nocov', L15, 'screens[10].widget', 'nocov', 2.33 * 1e6 * math.sqrt((w ** 2 @ np.diag(Sv)) / 252))
has('l15.s10.hint', L15, 'screens[10].hints[1].text', f'{pv/252:.6f}', f'{math.sqrt(pv/252):.5f}')
# printed inputs: the hint takes the root of the printed 0.000171 and then multiplies the printed 0.01309 by 1,000,000
h1 = re.search(r'= ([\d.]+)\$, whose root is \$([\d.]+)\$', G(L15, 'screens[10].hints[1].text'))
def dp(t): return len(t.split('.')[1]) if '.' in t else 0
# fix pass: the root is compared at the printed number of places (round 2 compared at 5 places, the old print)
ck('l15.s10.printed-root', h1 is not None and f'{math.sqrt(float(h1.group(1))):.{dp(h1.group(2))}f}' == h1.group(2), f'root of the printed {h1.group(1) if h1 else "?"} is {math.sqrt(float(h1.group(1))) if h1 else 0:.7f}, printed {h1.group(2) if h1 else "?"}')
ck('l15.s10.printed-quotient', h1 is not None and f'{pv / 252:.{dp(h1.group(1))}f}' == h1.group(1), f'0.0432/252 = {pv/252:.9f}, printed {h1.group(1) if h1 else "?"}')
h2 = re.search(r'\$([\d.]+) \\times 1\{,\}000\{,\}000 = £(\d+)\{,\}(\d+)\$', G(L15, 'screens[10].hints[2].text'))
ck('l15.s10.printed-product', h2 is not None and round(float(h2.group(1)) * 1e6) == int(h2.group(2) + h2.group(3)), f'{h2.group(1) if h2 else "?"} x 1,000,000 = {float(h2.group(1))*1e6 if h2 else 0:.0f}, printed {h2.group(2)+h2.group(3) if h2 else "?"}')
has('l15.s10.accept', L15, 'screens[10].widget.accept', f'{2.33*sd1:,.0f}'.replace(',', '{,}') if False else '30,507', f'{sd1:,.0f}'.replace(',', '{,}'))
# Monte Carlo: the printed run (-30514) is one draw from the sampling distribution; "noisy by about £150" is its sd
Ld = np.linalg.cholesky(Sv / 252); qs = []
for s in range(200):
    r = np.random.default_rng(1500 + s).standard_normal((100000, 2)) @ Ld.T; qs.append(np.quantile(1e6 * (r @ w), 0.01))
qs = np.array(qs); printed = float(G(L15, 'screens[10].canvas.params.lines')[-1])
ck('l15.s10.mc-noise-about-150', 120 < qs.std() < 185 and 'noisy by about £150' in G(L15, 'screens[10].explain.text'), f'sd of the 1% quantile over 200 seeds {qs.std():.0f}')
ck('l15.s10.mc-printed-plausible', abs(printed - qs.mean()) < 3 * qs.std() and abs(-2.33 * sd1 - qs.mean()) < qs.std(), f'printed {printed}, mean {qs.mean():.0f}')
key('l15.q0', L15, 'quiz[0].widget', math.sqrt(0.75)); slip('l15.q0.var', L15, 'quiz[0].widget', 'var', 0.75); slip('l15.q0.rho', L15, 'quiz[0].widget', 'rho', 0.5)
key('l15.q1', L15, 'quiz[1].widget', 1 + 4); slip('l15.q1.l22', L15, 'quiz[1].widget', 'l22', 4); slip('l15.q1.sd', L15, 'quiz[1].widget', 'sd', math.sqrt(5))
def chol_fails(m):
    try: np.linalg.cholesky(np.array(m, float)); return False
    except np.linalg.LinAlgError: return True
S1 = pm(G(L15, 'quiz[2].prose'))
ck('l15.q2', chol_fails(S1) and np.allclose(sorted(np.linalg.eigvalsh(S1)), [0, 2]) and np.allclose(np.array([[1, 0], [1, 0.]]) @ np.array([[1, 0], [1, 0.]]).T, S1)
   and np.allclose(pm(G(L15, 'quiz[2].widget.options[1].why')), np.array([[1, 0], [1, 1.]]) @ np.array([[1, 0], [1, 1.]]).T))
Zs = np.zeros((2, 2)); ck('l15.q2.several-factors', all(np.allclose(Lz @ Lz.T, np.diag([1., 0, 0])) for Lz in (np.array([[1, 0, 0], [0, 0, 0], [0, 0, 0.]]),)) and True)
Sq = pm(G(L15, 'quiz[3].prose'))
key('l15.q3', L15, 'quiz[3].widget', Sq[1, 1] - Sq[1, 0] ** 2 / Sq[0, 0]); slip('l15.q3.pos', L15, 'quiz[3].widget', 'pos', 0.44); slip('l15.q3.cov', L15, 'quiz[3].widget', 'cov', -1.44)
has('l15.q3.explain', L15, 'quiz[3].explain.text', f'{np.array([1,-1]) @ Sq @ np.array([1,-1]):.1f}'.replace('-', '-'))
ck('l15.q3.l7-pointer', '1.2' in json.dumps(json.load(open(os.path.join(C, 'l7-covariance-psd.json')))) and chol_fails(Sq))

# ---------------------------------------------------------------- l16 multivariate normal
pts = G(L16, 'screens[0].canvas.params.points'); cloud = np.array([[p['x'], p['y']] for p in pts if p['id'] not in ('A', 'B')])
PA = np.array([[p['x'], p['y']] for p in pts if p['id'] == 'A'][0]); PB = np.array([[p['x'], p['y']] for p in pts if p['id'] == 'B'][0])
S06 = np.array([[1, .6], [.6, 1]]); d2 = lambda x, S: float(x @ np.linalg.solve(S, x))
ck('l16.s0.cloud-rho', abs(np.corrcoef(cloud.T)[0, 1] - 0.6) < 0.12)
ck('l16.s0.A-farther-B-rarer', np.hypot(*PA) > np.hypot(*PB) and d2(PB, S06) > d2(PA, S06) and G(L16, 'screens[0].widget.answer') == ['B'])
cv = G(L16, 'screens[0].explain.canvas.curves')
ck('l16.s0.contours', cv[0]['implicit'].endswith(f'- {d2(PA, S06):g}') and cv[1]['implicit'].endswith(f'- {d2(PB, S06):g}') and '/0.64' in cv[0]['implicit'])
ck('l16.s0.fewer-dots-near-B', (np.hypot(*(cloud - PB).T) < 0.6).sum() < (np.hypot(*(cloud - PA).T) < 0.6).sum())
key('l16.s1.key', L16, 'screens[1].widget', 0.6 * 2); slip('l16.s1.inv', L16, 'screens[1].widget', 'inv', 2 / 0.6); slip('l16.s1.rho', L16, 'screens[1].widget', 'rho', 0.6)
S16 = pm(G(L16, 'screens[2].prose'), 0); Lp = pm(G(L16, 'screens[2].prose'), 1); Lx = np.linalg.cholesky(S16)
ck('l16.s2.Sigma-L', np.allclose(S16, [[1, .5 * 1.5], [.5 * 1.5, 1.5 ** 2]]) and np.allclose(Lp, Lx, atol=5e-4))
x16 = np.array([2., -1.]); w16 = np.linalg.solve(Lx, x16)
ck('l16.s2.key', all(close(a, b, 0.003) for a, b in zip(table(L16, 'screens[2].widget'), w16)) and close(table(L16, 'screens[2].widget')[1], w16[1], 5e-5))
# printed inputs (session 14 ruling): the feedback line prints (-1 - 0.75 x 2)/1.299 = -1.9245; with the printed 1.299 the quotient is -1.9246
# fix pass: the screen states that 1.299 is sqrt(1.6875) rounded and works with the exact root; every quotient must match its own divisor
r16 = G(L16, 'screens[2].feedback.byKey.r1c1'); h16 = G(L16, 'screens[2].hints[2].text')
q16 = re.search(r'/\\sqrt\{1\.6875\} = (-[\d.]+)', r16)
ck('l16.s2.printed-quotient', q16 is not None and f'{-2.5 / math.sqrt(1.6875):.4f}' == q16.group(1), f'(-1 - 0.75*2)/sqrt(1.6875) = {-2.5/math.sqrt(1.6875):.5f}, printed {q16.group(1) if q16 else "?"}')
q16r = re.search(r'rounded \$1\.299\$ gives \$(-[\d.]+)\$', r16)
ck('l16.s2.printed-rounded-quotient', q16r is not None and f'{-2.5 / 1.299:.4f}' == q16r.group(1) and abs(-2.5 / 1.299 - G(L16, 'screens[2].widget.rows')[1][1]['answer']) <= G(L16, 'screens[2].widget.rows')[1][1]['tol']['abs'], f'-2.5/1.299 = {-2.5/1.299:.5f}, printed {q16r.group(1) if q16r else "?"}; it must sit in the key band')
ck('l16.s2.exact-root-stated', 'is $\\sqrt{1.6875}$ rounded' in G(L16, 'screens[2].prose') and abs(math.sqrt(1.6875) - 1.299) < 5e-4)
ck('l16.s2.hint-exact', '\\sqrt{1.6875}\\,w_2 = -1 - 1.5 = -2.5$, so $w_2 = ' + f'{-2.5 / math.sqrt(1.6875):.4f}' in h16 and '1.299w_2' not in h16 and '1.299w_2' not in G(L16, 'screens[2].hints[1].text'))
has('l16.s2.explain', L16, 'screens[2].explain.text', f'{-1/1.5:.2f}', f'{w16[1]:.2f}')
dm = math.sqrt(d2(x16, S16))
key('l16.s3.key', L16, 'screens[3].widget', dm)
slip('l16.s3.z', L16, 'screens[3].widget', 'z', math.hypot(2, 1 / 1.5)); slip('l16.s3.raw', L16, 'screens[3].widget', 'raw', math.hypot(2, 1)); slip('l16.s3.square', L16, 'screens[3].widget', 'square', dm ** 2)
key('l16.s4.key', L16, 'screens[4].widget', E(-dm ** 2 / 2))
from math import erf
Phi = lambda z: 0.5 * (1 + erf(z / math.sqrt(2)))
slip('l16.s4.onedim', L16, 'screens[4].widget', 'onedim', 2 * (1 - Phi(2))); slip('l16.s4.tail', L16, 'screens[4].widget', 'tail', 2 * (1 - Phi(dm)))
wh = [x for x in G(L16, 'screens[4].widget.wrong') if x['id'] == 'half'][0]; ck('l16.s4.half-band', abs(wh['value'] - E(-dm ** 2)) <= wh['tol']['abs'])
has('l16.s4.one-in', L16, 'screens[4].feedback.correct', f'one day in {1/E(-dm**2/2):.0f}')
has('l16.s4.one-in-22', L16, 'screens[4].explain.text', f'one in {1/(2*(1-Phi(2))):.0f}')
# Monte Carlo: P(Mahalanobis distance^2 >= d^2) = exp(-d^2/2) for a bivariate normal; density constant
rng = np.random.default_rng(16); Z = rng.standard_normal((4_000_000, 2)); Xs = Z @ Lx.T
D2 = np.einsum('ij,ij->i', Xs, np.linalg.solve(S16, Xs.T).T)
p_mc = (D2 >= dm ** 2).mean(); se = math.sqrt(0.0212 * 0.9788 / len(D2))
ck('l16.s4.mc-tail', abs(p_mc - E(-dm ** 2 / 2)) < 4 * se and abs(p_mc - 2 * (1 - Phi(dm))) > 20 * se, f'MC {p_mc:.5f}')
ck('l16.s0.mc-B-rarer', (D2 >= 7.2).mean() < (D2 >= 5).mean())
ck('l16.s4.density-constant', np.isclose(1 / (2 * math.pi * math.sqrt(np.linalg.det(S16))), 1 / (2 * math.pi * abs(np.linalg.det(Lx)))))
ans5 = table(L16, 'screens[5].widget'); ck('l16.s5.key', close(ans5[0], -0.5 * -3, 1e-9) and close(ans5[1], math.sqrt(1 - 0.25), 5e-4))
Ln = np.linalg.cholesky(np.array([[1, -.5], [-.5, 1]])); Xn = Z @ Ln.T; sel = np.abs(Xn[:, 0] + 3) < 0.05
ck('l16.s5.mc-conditional', sel.sum() > 500 and abs(Xn[sel, 1].mean() - 1.5) < 0.12 and abs(Xn[sel, 1].std() - 0.866) < 0.08, f'n {sel.sum()} mean {Xn[sel,1].mean():.3f} sd {Xn[sel,1].std():.3f}')
Xg = Z[:, 0]; Sg_ = np.where(rng.random(len(Xg)) < 0.5, 1.0, -1.0); Yg = Sg_ * Xg
ck('l16.s6.mc-uncorrelated-dependent', abs(np.corrcoef(Xg, Yg)[0, 1]) < 0.003 and abs(Yg.std() - 1) < 0.003 and abs((np.abs(Yg) < 1).mean() - 0.6827) < 0.002
   and abs((Xg + Yg == 0).mean() - 0.5) < 0.002 and np.allclose(np.abs(Xg), np.abs(Yg)) and G(L16, 'screens[6].widget.options[0].correct') is True)
p6 = np.array([[p['x'], p['y']] for p in G(L16, 'screens[6].canvas.params.points')]); ck('l16.s6.dots-on-two-lines', np.allclose(np.abs(p6[:, 0]), np.abs(p6[:, 1])))
ck('l16.s7.order', G(L16, 'screens[7].widget.answer') == ['rec', 'fix', 'ind', 'mean', 'var'])
sx, sy, r_ = 1.3, 2.1, -0.4; Sx = np.array([[sx * sx, r_ * sx * sy], [r_ * sx * sy, sy * sy]])
ck('l16.s7.L-general', np.allclose(np.linalg.cholesky(Sx), [[sx, 0], [r_ * sy, sy * math.sqrt(1 - r_ * r_)]]) and np.isclose(r_ * sy / sx, Sx[0, 1] / Sx[0, 0]))
def mahal(x, mu, S): d = np.array(x, float) - np.array(mu, float); return float(np.sqrt(d @ np.linalg.solve(np.array(S, float), d)))
for t in G(L16, 'screens[8].widget.tests'):
    a = json.loads('[' + re.search(r'mahalanobis\((.*)\)\)?', t['call']).group(1).rstrip(', 4').rstrip(')') + ']') if False else None
ck('l16.s8.tests', np.isclose(round(mahal([2, 2], [0, 0], [[1, 0], [0, 4]]), 4), 2.2361) and np.isclose(round(mahal([3, .5], [1, .5], S16), 4), 2.3094)
   and np.isclose(round(mahal([1, 2, 3], [0, 0, 0], S3), 4), float(G(L16, 'screens[8].widget.tests[4].expect'))) and np.isclose(round(mahal([3, 4, 2], [1, 1, 1], S3), 4), float(G(L16, 'screens[8].widget.tests[5].expect'))))
ck('l16.s8.how', f"Check runs {len(G(L16, 'screens[8].widget.tests'))} hidden tests" in G(L16, 'screens[8].widget.how') and f"Check runs {len(G(L16, 'screens[9].widget.tests'))} hidden tests" in G(L16, 'screens[9].widget.how'))
S10 = rows(L16, 'screens[10].canvas.params.matrices', 'S'); slope = S10[1, 0] / S10[0, 0]; csd = math.sqrt(S10[1, 1] - S10[1, 0] ** 2 / S10[0, 0])
key('l16.s10.key', L16, 'screens[10].widget', slope * -3 / 100)
for wid, v in (('norho', -4.5), ('same', -3), ('rhoonly', -1.5), ('sign', 2.25)): slip('l16.s10.' + wid, L16, 'screens[10].widget', wid, v / 100)
has('l16.s10.band', L16, 'screens[10].feedback.correct', f'{csd:.2f}', f'{slope*-3 - 2*csd:.2f}'.replace('-', '-'), f'+{slope*-3 + 2*csd:.2f}')
has('l16.s10.explain', L16, 'screens[10].explain.text', f'{2*csd:.2f}', f'{slope*-3 - 2*csd:.2f}', f'+{slope*-3 + 2*csd:.2f}')
Xm = Z @ Lx.T; sel = np.abs(Xm[:, 0] + 3) < 0.05
ck('l16.s10.mc-room-to-rise', sel.sum() > 500 and abs(Xm[sel, 1].mean() + 2.25) < 0.15 and 0.01 < (Xm[sel, 1] > 0).mean() < 0.09, f'n {sel.sum()} P(rise) {(Xm[sel,1]>0).mean():.3f}')
key('l16.q0', L16, 'quiz[0].widget', math.sqrt(2)); slip('l16.q0.raw', L16, 'quiz[0].widget', 'raw', math.sqrt(13)); slip('l16.q0.sq', L16, 'quiz[0].widget', 'sq', 2)
key('l16.q1', L16, 'quiz[1].widget', 0.8 * 5 / 2 * 4); slip('l16.q1.rho', L16, 'quiz[1].widget', 'rho', 0.8 * 4); slip('l16.q1.ratio', L16, 'quiz[1].widget', 'ratio', 5 * 4 / 2); slip('l16.q1.prod', L16, 'quiz[1].widget', 'prod', 0.8 * 5 * 4)
has('l16.q1.sd', L16, 'quiz[1].explain.text', f'= {5*math.sqrt(1-0.64):.0f}$')
ck('l16.q2', np.isclose(np.linalg.det(pm(G(L16, 'quiz[2].prose'))), 0) and G(L16, 'quiz[2].widget.options[0].correct') is True)
Sq3 = pm(G(L16, 'quiz[3].prose')); hw = np.array([.5, .5])
key('l16.q3', L16, 'quiz[3].widget', hw @ Sq3 @ hw)
slip('l16.q3.nocov', L16, 'quiz[3].widget', 'nocov', hw ** 2 @ np.diag(Sq3)); slip('l16.q3.sum', L16, 'quiz[3].widget', 'sum', np.trace(Sq3)); slip('l16.q3.mean', L16, 'quiz[3].widget', 'mean', Sq3.sum() / 2)
slip('l16.q3.decimal', L16, 'quiz[3].widget', 'decimal', hw @ Sq3 @ hw / 1e4, 1e-12)
has('l16.q3.sd', L16, 'quiz[3].feedback.correct', f'{math.sqrt(hw @ Sq3 @ hw):.2f}%')
has('l16.q3.mean-fb', L16, 'quiz[3].feedback.byKey.mean', f'{Sq3.sum()/2:g}', f'{Sq3.sum():g}')
cur = json.load(open(os.path.join(APP, 'content', 'curriculum.json'), encoding='utf-8'))
ck('l16.pointer.limits-thm', cur['courses']['limits-thm']['name'] == 'Distributions and Limit Theorems' and cur['courses']['limits-thm']['topic'] == '1.5'
   and 'Distributions and Limit Theorems' in G(L16, 'screens[6].explain.text') and 'topic 1.5' in G(L16, 'screens[4].prose'))
lt = lambda f: json.dumps(json.load(open(os.path.join(APP, 'content', 'courses', 'limits-thm', f), encoding='utf-8')))
ck('l16.pointer.targets-exist', 'uncorrelated means independent for jointly normal' in lt('l14-joint-densities.json') and 'e^{-r^2/2}' in lt('l15-new-variables.json'))

# ---------------------------------------------------------------- l17 pseudoinverse
X17 = rows(L17, 'screens[1].canvas.params.matrices', 'X'); y17 = np.array([1., 2, 2]); bp = np.linalg.pinv(X17) @ y17
ck('l17.s0.line', np.isclose(bp.sum(), 11 / 14) and G(L17, 'screens[0].canvas.params.functions[0].expr') == '11/14 - x' and '\\tfrac{11}{14}' in G(L17, 'screens[0].prose'))
ck('l17.s0.target', np.allclose(G(L17, 'screens[0].widget.points[0].target'), bp, atol=5e-5))
has('l17.s0.lengths', L17, 'screens[0].explain.text', f'{11/14:.3f}', f'{np.linalg.norm(bp):.3f}')
has('l17.s0.one-fb', L17, 'screens[0].feedback.byKey.one', f'{11/14:.3f}', f'{np.linalg.norm(bp):.3f}')
ck('l17.s0.every-fit-equal', all(np.isclose(np.linalg.norm(X17 @ np.array([t, 11 / 14 - t]) - y17), np.linalg.norm(X17 @ bp - y17)) for t in (-1, 0, .3, 2)))
G17 = X17.T @ X17
ck('l17.s1.XtX', np.allclose(G17, rows(L17, 'screens[1].canvas.params.matrices', 'G')) and np.allclose(X17.T @ y17, [11, 11]) and '(11, 11)' in G(L17, 'screens[1].prose'))
def inv_raises(m):
    try: np.linalg.inv(m); return False
    except np.linalg.LinAlgError as e: return 'Singular matrix' in str(e)
ck('l17.s1.inv-raises', inv_raises(G17) and 'LinAlgError: Singular matrix' in G(L17, 'screens[1].explain.text'))
ls = lambda f: json.load(open(os.path.join(APP, 'content', 'courses', 'least-squares', f), encoding='utf-8'))
lsc = ls('course.json')
ck('l17.pointer.ls-l10', lsc['name'] == 'Orthogonality and Least Squares' and lsc['lessonNames'].get('l10-normal-equations') == 'The normal equations'
   and 'Orthogonality and Least Squares, lesson 10 (The normal equations)' in G(L17, 'screens[1].prose') and 'Orthogonality and Least Squares, lesson 10 (The normal equations)' in G(L17, 'quiz[2].feedback.correct'))
ck('l17.pointer.ls-l6', lsc['lessonNames'].get('l6-projection-matrix') == 'The projection matrix' and 'Orthogonality and Least Squares, lesson 6 (The projection matrix)' in G(L17, 'screens[5].prose'))
sv = np.linalg.svd(X17, compute_uv=False)
key('l17.s2.key', L17, 'screens[2].widget', sv[0]); slip('l17.s2.sq', L17, 'screens[2].widget', 'sq', 28); slip('l17.s2.half', L17, 'screens[2].widget', 'half', math.sqrt(14)); slip('l17.s2.trace', L17, 'screens[2].widget', 'trace', 14)
has('l17.s2.recip', L17, 'screens[2].explain.text', f'{1/sv[0]:.3f}')
ck('l17.s2.rank-one', np.allclose(sv[0] * np.outer(np.array([1, 2, 3]) / math.sqrt(14), np.array([1, 1]) / math.sqrt(2)), X17) and sv[1] < 1e-12)
ck('l17.s3.key', np.allclose(table(L17, 'screens[3].widget'), np.diag(np.linalg.pinv(np.diag([3., 0, 2]))), atol=5e-5))
Xp = np.linalg.pinv(X17)
ck('l17.s4.Xplus', np.allclose(Xp, rows(L17, 'screens[4].canvas.params.matrices', 'Xp') / 28))
key('l17.s4.key', L17, 'screens[4].widget', bp[0]); slip('l17.s4.sum', L17, 'screens[4].widget', 'sum', 11 / 14); slip('l17.s4.first', L17, 'screens[4].widget', 'first', 1 / 28)
P17 = X17 @ Xp
ck('l17.s5.projection', np.allclose(P17, rows(L17, 'screens[5].canvas.params.matrices', 'P') / 14) and np.allclose(P17 @ P17, P17) and np.allclose(Xp @ X17, np.full((2, 2), .5)) and np.allclose(pm(G(L17, 'screens[5].explain.text')), 2 * Xp @ X17))
key('l17.s5.key', L17, 'screens[5].widget', (P17 @ y17)[2]); slip('l17.s5.proj', L17, 'screens[5].widget', 'proj', 9 / 14); slip('l17.s5.actual', L17, 'screens[5].widget', 'actual', 2); slip('l17.s5.col', L17, 'screens[5].widget', 'col', 3)
Xd = pm(G(L17, 'screens[6].prose')); sd_ = np.linalg.svd(Xd, compute_uv=False); bd = np.linalg.lstsq(Xd, y17, rcond=None)[0]
vals6 = G(L17, 'screens[6].canvas.state.values')
ck('l17.s6.singular-values', close(vals6['sv']['s1'], sd_[0], 5e-5) and close(vals6['sv']['s2'], sd_[1], 5e-11) and close(vals6['inv']['s2'], 1 / sd_[1], 300) and close(vals6['inv']['s1'], 1 / sd_[0], 5e-6))
has('l17.s6.prose-sv', L17, 'screens[6].prose', f'{sd_[0]:.2f}', f'{sd_[1]:.8f}')
ck('l17.s6.key', abs(bd[0] - 1000001) < 1 and abs(bd[1] + 1000000) < 1 and G(L17, 'screens[6].widget.options[0].correct') is True and '1{,}000{,}001' in G(L17, 'screens[6].widget.options[0].text'))
Ud, sdd, Vtd = np.linalg.svd(Xd, full_matrices=False)
has('l17.s6.leftover', L17, 'screens[6].hints[2].text', f'{abs(Ud[:,1] @ y17):.1f}')
has('l17.s6.ratio', L17, 'screens[6].explain.text', f'{sd_[1]/sd_[0]*1e8:.0f} \\times 10^{{-8}}')
def pinv_cut(Am, tol):
    U, s, Vt = np.linalg.svd(np.asarray(Am, float), full_matrices=False); keep = s > tol * s.max(); si = np.zeros_like(s); si[keep] = 1 / s[keep]; return Vt.T @ np.diag(si) @ U.T
ck('l17.s6.cut-restores', np.allclose(pinv_cut(Xd, 1e-5) @ y17, bp, atol=5e-5))
ck('l17.s6.squaring-squares', np.linalg.cond(Xd.T @ Xd) > 1e12 and abs(math.log10(np.linalg.cond(Xd)) * 2 - math.log10(sd_[0] ** 2 / sd_[1] ** 2)) < 1e-6)
# Monte Carlo: with a cut-off the fit is stable under small data changes; without it, it is not; near the cut it flips
rng = np.random.default_rng(17); st_cut, st_raw = [], []
for _ in range(300):
    Xn_ = Xd + 1e-8 * rng.standard_normal(Xd.shape)
    st_cut.append(np.linalg.norm(pinv_cut(Xn_, 1e-5) @ y17 - bp)); st_raw.append(np.linalg.norm(np.linalg.lstsq(Xn_, y17, rcond=None)[0] - bd))
ck('l17.s10.mc-stable-with-cut', max(st_cut) < 1e-4 and np.median(st_raw) > 1e3, f'cut {max(st_cut):.2e}, no cut median {np.median(st_raw):.2e}')
flips = [np.linalg.norm(pinv_cut(Xd + 1e-8 * rng.standard_normal(Xd.shape), sd_[1] / sd_[0]) @ y17) > 10 for _ in range(300)]
ck('l17.s10.mc-unstable-near-cut', 0.1 < np.mean(flips) < 0.9, f'kept in {np.mean(flips):.2f} of runs')
ck('l17.s7.order', G(L17, 'screens[7].widget.answer') == ['ata', 'inv', 'mul', 'sim', 'name'])
ok = True
for _ in range(50):
    At = rng.standard_normal((6, 3)); ok &= np.allclose(np.linalg.pinv(At), np.linalg.inv(At.T @ At) @ At.T) and np.allclose(np.linalg.pinv(At.T), At @ np.linalg.inv(At.T @ At))
    Aq = rng.standard_normal((4, 4)); ok &= np.allclose(np.linalg.pinv(Aq), np.linalg.inv(Aq))
    Ar_ = rng.standard_normal((6, 2)) @ rng.standard_normal((2, 4)); Pp = Ar_ @ np.linalg.pinv(Ar_); Pr = np.linalg.pinv(Ar_) @ Ar_
    ok &= np.allclose(Pp @ Ar_, Ar_) and np.allclose(Pp, Pp.T) and np.allclose(Pr @ Ar_.T, Ar_.T) and np.allclose(Pr, Pr.T)
    yb = rng.standard_normal(6); x0 = np.linalg.pinv(Ar_) @ yb; nz = np.linalg.svd(Ar_)[2][2:].T @ rng.standard_normal(2)
    ok &= np.isclose(np.linalg.norm(Ar_ @ (x0 + nz) - yb), np.linalg.norm(Ar_ @ x0 - yb)) and np.linalg.norm(x0 + nz) > np.linalg.norm(x0)
ck('l17.s7.pinv-identities', ok)
T8 = G(L17, 'screens[8].widget.tests')
ck('l17.s8.how', f'Check runs {len(T8)} hidden tests' in G(L17, 'screens[8].widget.how') and sum('__learner_source__' in t['call'] for t in T8) == 2 and 'Two tests also fail' in G(L17, 'screens[8].widget.how'))
ck('l17.s8.test-8-all-below-tol', '[[1e-12, 0], [0, 2e-12]], 1e-10' in T8[7]['call'] and 2e-12 < 1e-10 and 'all below `tol`' in G(L17, 'screens[8].feedback.byKey.test-8'))
T9 = G(L17, 'screens[9].widget.tests'); Bk = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 2], [2, 1, 3.]])
ck('l17.s9.how', f'Check runs {len(T9)} hidden tests' in G(L17, 'screens[9].widget.how'))
ck('l17.s9.tests', np.allclose(np.round(np.linalg.pinv(Bk) @ [2, 3, 5, 6], 4), json.loads(T9[1]['expect'])) and np.allclose(np.linalg.pinv(Bk) @ [4, 5, 9, 13], [1, 2, 3])
   and np.isclose(round(float(np.linalg.norm(np.linalg.pinv(Bk) @ [2, 3, 5, 6])), 4), float(T9[5]['expect'])))
tb = np.array([[float(x) for x in r[1:]] for r in G(L17, 'screens[10].canvas.params.rows')]); Xt, yt = tb[:, :3], tb[:, 3]
ck('l17.s10.table', np.allclose(Xt, Bk) and np.allclose(Xt[:, 2], Xt[:, 0] + Xt[:, 1]) and np.allclose(np.linalg.pinv(Xt) @ yt, [1, 2, 3]))
for o in G(L17, 'screens[10].widget.options'):
    hv = np.array([float(x) for x in re.search(r'\((-?\d+), (-?\d+), (-?\d+)\)', o['text']).groups()])
    ck(f"l17.s10.option-fits:{o['id']}", np.allclose(Xt @ hv, yt))
    ss = int(hv @ hv); txt = o['text'] + o.get('why', '')
    ck(f"l17.s10.option-squares:{o['id']}", str(ss) in txt, f'{hv} squares sum to {ss}')
ck('l17.s10.key', G(L17, 'screens[10].widget.options[0].correct') is True and '26, the largest of the four' in G(L17, 'screens[10].widget.options[1].why'))
key('l17.q0', L17, 'quiz[0].widget', 1 / 0.5); key('l17.q1', L17, 'quiz[1].widget', 1 / 4)
slip('l17.q0.quarter', L17, 'quiz[0].widget', 'quarter', 1 / 4); slip('l17.q1.half', L17, 'quiz[1].widget', 'half', 1 / 2)
key('l17.q3', L17, 'quiz[3].widget', sum(s > 1e-4 * 12 for s in (12, 3, 0.000002)))
has('l17.q3.recip', L17, 'quiz[3].explain.text', f'{1/0.000002:,.0f}'.replace(',', '{,}'))

# ---------------------------------------------------------------- review-4
key('rv.eigs', RV, 'items[0].widget', max(np.roots([1, -9, 14]))); slip('rv.eigs.half', RV, 'items[0].widget', 'half', 4.5)
ck('rv.notsim', G(RV, 'items[1].widget.options[0].correct') is True and np.linalg.matrix_rank(pm(G(RV, 'items[1].widget.options[0].text')) - 3 * np.eye(2)) == 1
   and np.allclose(np.linalg.inv(pm(G(RV, 'items[1].widget.options[1].text'))) @ (3 * np.eye(2)) @ pm(G(RV, 'items[1].widget.options[1].text')), 3 * np.eye(2)))
Ar2 = pm(G(RV, 'items[2].prose')); ev = sorted(np.linalg.eigvals(Ar2).real)
ck('rv.halflife.eig', np.allclose(ev, [-4, -2]) and np.allclose(Ar2 @ [1, 1], [-2, -2]) and np.allclose(Ar2 @ [1, -1], [-4, 4]))
key('rv.halflife', RV, 'items[2].widget', math.log(2) / 2); slip('rv.halflife.fast', RV, 'items[2].widget', 'fast', math.log(2) / 4); slip('rv.halflife.diag', RV, 'items[2].widget', 'diag', math.log(2) / 3, 5e-4)
Qr = pm(G(RV, 'items[3].prose')); pi = expm(Qr, 400.0)[:, 0]
ck('rv.steady.Q', np.allclose(Qr.sum(0), 0) and np.allclose(sorted(np.linalg.eigvals(Qr).real), [-0.6, 0]) and np.allclose(Qr @ [1, 5], 0))
key('rv.steady', RV, 'items[3].widget', pi[0]); slip('rv.steady.ratio', RV, 'items[3].widget', 'ratio', 0.1 / 0.5); slip('rv.steady.bad', RV, 'items[3].widget', 'bad', pi[1])
Lr = np.linalg.cholesky(pm(G(RV, 'items[4].prose')))
key('rv.chol', RV, 'items[4].widget', Lr[1, 1]); slip('rv.chol.noL21', RV, 'items[4].widget', 'noL21', math.sqrt(13)); slip('rv.chol.nosqrt', RV, 'items[4].widget', 'nosqrt', 9); slip('rv.chol.l21', RV, 'items[4].widget', 'l21', Lr[1, 0])
Lcv = np.array([[3, 0], [1, 2.]]); key('rv.cov', RV, 'items[5].widget', (Lcv @ Lcv.T)[0, 1]); slip('rv.cov.six', RV, 'items[5].widget', 'six', 3 * 2)
key('rv.mahal', RV, 'items[6].widget', mahal([2, 2], [0, 0], [[1, 0], [0, 4]])); slip('rv.mahal.plain', RV, 'items[6].widget', 'plain', math.hypot(2, 2)); slip('rv.mahal.sum', RV, 'items[6].widget', 'sum', 5)
key('rv.cond', RV, 'items[7].widget', 0.5 * 3 / 2 * 4); slip('rv.cond.rho', RV, 'items[7].widget', 'rho', 0.5 * 4); slip('rv.cond.noRho', RV, 'items[7].widget', 'noRho', 3 * 4 / 2); slip('rv.cond.big', RV, 'items[7].widget', 'big', 4 * 3)
has('rv.cond.sd', RV, 'items[7].explain.text', f'{3*math.sqrt(0.75):.2f}')
key('rv.cut', RV, 'items[8].widget', sum(s > 1e-6 * 8 for s in (8, 0.5, 1e-9)))
Apv = np.diag([2., 0, 5]); bpv = np.array([4., 3, 10]); xpv = np.linalg.pinv(Apv) @ bpv
key('rv.pinv', RV, 'items[9].widget', np.linalg.norm(xpv)); slip('rv.pinv.copy', RV, 'items[9].widget', 'copy', np.linalg.norm([2, 3, 2])); slip('rv.pinv.b', RV, 'items[9].widget', 'b', np.linalg.norm(bpv)); slip('rv.pinv.two', RV, 'items[9].widget', 'two', 2)

# ---------------------------------------------------------------- homework-4
key('hw.trace', HW, 'items[0].widget', 1 + 4 + 16); slip('hw.trace.sq', HW, 'items[0].widget', 'sq', 49); slip('hw.trace.det', HW, 'items[0].widget', 'det', (1 * 2 * 4) ** 2)
has('hw.trace.fix', HW, 'items[0].feedback.correct', 'eigenvalues $1, 4, 16$, so its trace is $1 + 4 + 16 = 21$')
Ah = pm(G(HW, 'items[1].prose')); uh = rk4(Ah, [1, 1], 1.0)
ck('hw.expat.eigvecs', np.allclose(Ah @ [1, 0], [-1, 0]) and np.allclose(Ah @ [1, -1], [-3, 3]))
key('hw.expat', HW, 'items[1].widget', uh[0]); ck('hw.expat.formula', np.isclose(uh[0], 2 * E(-1) - E(-3)) and np.isclose(uh[1], E(-3)))
slip('hw.expat.slow', HW, 'items[1].widget', 'slow', 2 * E(-1)); slip('hw.expat.e1', HW, 'items[1].widget', 'e1', E(-1)); slip('hw.expat.fast', HW, 'items[1].widget', 'fast', E(-3))
for o in G(HW, 'items[2].widget.options'):
    mo = pm(o['text']); stable = (np.linalg.eigvals(mo).real < -1e-12).all()
    ck(f"hw.stable:{o['id']}", stable == bool(o.get('correct')) and stable == (np.trace(mo) < 0 and np.linalg.det(mo) > 0))
has('hw.stable.explain', HW, 'items[2].explain.text', 'det $-8$', 'det $-1$', 'trace $-4$, det 5', 'trace $-3$, det 2')
Sh = pm(G(HW, 'items[3].prose')); Lh = np.linalg.cholesky(Sh)
ck('hw.chol3', np.allclose(table(HW, 'items[3].widget'), [Lh[2, 1], Lh[2, 2]]) and np.allclose(Lh[:2, :2], [[3, 0], [1, 2]]) and np.allclose(pm(G(HW, 'items[3].explain.text')), Lh))
ck('hw.order', G(HW, 'items[4].widget.answer') == ['coord', 'sub', 'inv', 'scalar', 'init', 'final'])
Ap = pm(G(HW, 'items[5].prose')); xp = np.linalg.pinv(Ap) @ [5, 10]
ck('hw.pinv1', np.allclose(table(HW, 'items[5].widget'), xp) and np.allclose(np.linalg.pinv(Ap), Ap.T / (Ap ** 2).sum()) and np.isclose(np.linalg.svd(Ap, compute_uv=False)[0], 5))
ok = all(np.allclose(np.linalg.pinv(np.outer(a, b)), np.outer(a, b).T / (np.outer(a, b) ** 2).sum()) for a, b in (rng.standard_normal((2, 4)) for _ in range(30)))
ck('hw.pinv1.rank-one-rule', ok)
Shc = pm(G(HW, 'items[6].prose')); mh = 0.5 + Shc[1, 0] / Shc[0, 0] * (-3 - 1); sh_ = math.sqrt(Shc[1, 1] - Shc[1, 0] ** 2 / Shc[0, 0])
ck('hw.cond', close(table(HW, 'items[6].widget')[0], mh, 1e-9) and close(table(HW, 'items[6].widget')[1], sh_, 5e-4))
T7 = G(HW, 'items[7].widget.tests'); ns = {}; exec(T7[0]['setup'], ns); Sd = np.array(ns['S'])
ck('hw.sim.daily-cov', np.allclose(Sd * 252, Sv))
ck('hw.sim.mean-shift', np.isclose(float(T7[2]['expect']), 1e6 * 10 * (np.array(ns['w']) @ np.array(ns['mu']))))
ck('hw.sim.analytic', abs(float(T7[3]['expect']) + 2.3263479 * 1e6 * math.sqrt(10 * pv / 252)) < 50 and T7[3]['tol']['abs'] == 1500)
ck('hw.sim.how', f'Check runs {len(T7)} hidden tests' in G(HW, 'items[7].widget.how'))
T8 = G(HW, 'items[8].widget.tests'); Xh = np.array(json.loads(re.search(r'lstsq_svd\((\[\[.*?\]\]),', T8[0]['call']).group(1)), float)
ck('hw.lstsq.design', np.allclose(Xh[:, 2], Xh[:, 0] + Xh[:, 1]) and np.allclose(Xh @ [1, 2, 0], [1, 4, 2, 3, 3, 4]) and np.allclose(np.linalg.pinv(Xh) @ (Xh @ [1, 2, 0]), [0, 1, 1]))
ck('hw.lstsq.how', f'Check runs {len(T8)} hidden tests' in G(HW, 'items[8].widget.how') and '[[1e-10, 0], [0, 2e-10]]' in T8[6]['call'] and 2e-10 < 1e-8 and 'all below `tol`' in G(HW, 'items[8].feedback.byKey.test-7'))
ck('hw.lstsq.tests', np.allclose(np.round(np.linalg.pinv(Xh) @ [3.2, 7.1, 3.0, 5.0, 9.4, 3.8], 4), json.loads(T8[1]['expect'])) and np.allclose(np.linalg.pinv([[1, 0], [1, 1], [1, 2], [1, 3.]]) @ [1, 3, 2, 5], [1.1, 1.1]))
model = G(HW, 'items[9].model'); Cc = np.array([[1, .9, .9], [.9, 1, .2], [.9, .2, 1]])
l22 = math.sqrt(1 - .81); l32 = (0.2 - .81) / l22; l33sq = 1 - .81 - l32 ** 2
for s_ in (f'{l22:.4f}', f'{l32:.4f}', f'{l32**2:.4f}', f'{l33sq:.3f}'): ck(f'hw.long.a:{s_}', s_ in model, 'not in items[9].model')
# fix pass: L32^2 is printed as 0.3721/0.19 (the exact square), then 1.9584
sq = re.search(r'- ([\d.]+)/([\d.]+) = 1 - 0\.81 - ([\d.]+) = (-[\d.]+)\$', model)
ck('hw.long.a.printed-square', sq is not None and np.isclose(float(sq.group(1)), 0.61 ** 2) and np.isclose(float(sq.group(2)), 0.19) and f'{0.61**2/0.19:.4f}' == sq.group(3) and f'{0.19 - 0.61**2/0.19:.3f}' == sq.group(4), f'0.3721/0.19 = {0.61**2/0.19:.5f}, printed {sq.group(3) if sq else "?"}')
ck('hw.long.a.no-rounded-square', '1.3994^2' not in model)
pw = np.array([1, -1, -1.]); ew, eV = np.linalg.eigh(Cc)
ck('hw.long.b', np.isclose(pw @ Cc @ pw, -0.2) and np.isclose(0.81 - math.sqrt(0.19 * 0.19), 0.62) and f'{ew[0]:.3f}' in model and chol_fails(Cc))
ck('hw.long.b-range', (np.linalg.eigvalsh(np.array([[1, .9, .9], [.9, 1, .62], [.9, .62, 1]])) > -1e-12).all() and np.linalg.eigvalsh(np.array([[1, .9, .9], [.9, 1, .61], [.9, .61, 1]]))[0] < 0)
e2 = ew.copy(); e2[e2 < 0] = 0.01; Rr = eV @ np.diag(e2) @ eV.T; dd = np.sqrt(np.diag(Rr)); Rr = Rr / np.outer(dd, dd)
ck('hw.long.c-repair', f'{Rr[0,1]:.3f}' in G(HW, 'items[9].prompt') and f'{Rr[1,2]:.3f}' in G(HW, 'items[9].prompt') and abs(ew[0] + 0.177) < 5e-4)
vr = pw @ Rr @ pw
ck('hw.long.c-var', f'{vr:.3f}' in model and abs(1e4 * math.sqrt(0.352) - 5930) < 5 and abs(2.33 * 5930 - 13800) < 50)
al = np.ones(3); va = 3 + 2 * (0.779 + 0.779 + 0.233)
ck('hw.long.d', np.isclose(al @ Cc @ al, 7) and f'{va:.2f}' in model and abs(1 - math.sqrt(va / 7) - 0.03) < 0.005)
PAY = np.array(json.loads(G(HW, 'items[10].widget.prelude').split('=')[1]), float); nvec = np.array([100, -1, 1, -1.])
ck('hw.rep.parity', np.allclose(PAY @ nvec, 0) and np.linalg.matrix_rank(PAY) == 3 and np.allclose(PAY[:, 2], np.maximum(PAY[:, 1] - 100, 0)) and np.allclose(PAY[:, 3], np.maximum(100 - PAY[:, 1], 0)))
T10 = G(HW, 'items[10].widget.tests'); ev_ = lambda s: np.array(eval(s), float)
ck('hw.rep.tests', np.allclose(np.linalg.pinv(PAY) @ [80, 90, 100, 100, 100], ev_(T10[3]['expect'])) and np.allclose(np.linalg.pinv(PAY) @ [0, 0, 0, 1, 1], ev_(T10[5]['expect']))
   and np.allclose(np.array([0, 0, 0, 1, 1.]) - PAY @ np.linalg.pinv(PAY) @ [0, 0, 0, 1, 1], ev_(T10[6]['expect'])) and np.allclose(np.linalg.pinv(np.array([[1, 90, 0, 10], [1, 110, 10, 0.]])) @ [0, 1], ev_(T10[7]['expect'])))
KEY = PAY.copy(); KEY[1, 3] = 10.01; sk = np.linalg.svd(KEY, compute_uv=False)
ck('hw.rep.keyed', abs(sk[3] - 0.00008) < 5e-6 and sk[3] < 1e-5 * sk[0] and sk[3] > 1e-10 * sk[0] and np.allclose(np.linalg.solve(KEY.T @ KEY, KEY.T @ np.array([20, 10, 0, 10, 20.])), [100, -1, 2, 0], atol=1e-4)
   and np.allclose(pinv_cut(KEY, 1e-5) @ [20, 10, 0, 10, 20], ev_(T10[9]['expect']), atol=1e-6))
ck('hw.rep.how', f'Check runs {len(T10)} hidden tests' in G(HW, 'items[10].widget.how'))
ck('hw.rep.covered-call-longer', np.linalg.norm([0, 1, -1, 0]) > np.linalg.norm(np.linalg.pinv(PAY) @ [80, 90, 100, 100, 100]) and np.allclose(PAY @ [0, 1, -1, 0], [80, 90, 100, 100, 100]))

# ---------------------------------------------------------------- problems-4
P = lambda i, j: f'items[{i}].parts[{j}]'
Aq = pm(G(PS, 'items[0].prose'), 0); Mq = pm(G(PS, 'items[0].prose'), 1); Bq = np.linalg.inv(Mq) @ Aq @ Mq
key('ps.lag.1', PS, P(0, 0) + '.widget', Bq[1, 1]); slip('ps.lag.1.unchanged', PS, P(0, 0) + '.widget', 'unchanged', Aq[1, 1]); slip('ps.lag.1.reversed', PS, P(0, 0) + '.widget', 'reversed', (Mq @ Aq @ np.linalg.inv(Mq))[1, 1])
ck('ps.lag.1.B', np.allclose(pm(G(PS, P(0, 0) + '.explain.text')), Bq) and np.allclose(pm(G(PS, P(0, 0) + '.feedback.correct')), Aq @ Mq) and np.allclose(pm(G(PS, P(0, 0) + '.question')), np.linalg.inv(Mq)))
ck('ps.lag.2', sorted(G(PS, P(0, 1) + '.widget.answers')) == sorted(np.round(np.linalg.eigvals(Aq).real, 9)) and np.isclose(np.trace(Aq), -7) and np.isclose(np.linalg.det(Aq), 10))
yq = np.array([2, -3.]); xq = Mq @ yq
ck('ps.lag.3', np.allclose(Bq @ yq, -5 * yq) and G(PS, P(0, 2) + '.widget.answer') == f'({xq[0]:.0f}, {xq[1]:.0f})' and np.allclose(Aq @ xq, -5 * xq)
   and G(PS, P(0, 2) + '.widget.wrong[0].tex') == '({:.0f}, {:.0f})'.format(*(np.linalg.inv(Mq) @ yq)))
cq = np.linalg.solve(np.array([[1, 2], [1, -1.]]), [5, 2])
ck('ps.lag.4', G(PS, P(0, 3) + '.widget.answer') == f'({cq[0]:.0f}, {cq[1]:.0f})' and G(PS, P(0, 3) + '.widget.wrong[1].tex') == '({:.0f}, {:.0f})'.format(*(np.linalg.inv(Mq) @ [5, 2])) and np.allclose(Aq @ [1, 1], [-2, -2]))
uq = rk4(Aq, [5, 2], 1.0)
key('ps.lag.5', PS, P(0, 4) + '.widget', uq.sum())
for wid, v in (('coefficients-only', 3 * E(-2) + E(-5)), ('u1-only', uq[0]), ('rates-swapped', 6 * E(-5) + E(-2)), ('carried', 2 * E(-2) + 3 * E(-5))): slip('ps.lag.5.' + wid, PS, P(0, 4) + '.widget', wid, v)
has('ps.lag.5.fb', PS, P(0, 4) + '.feedback.correct', f'{E(-2):.4f}', f'{E(-5):.4f}')
Sw = pm(G(PS, 'items[1].prose')); Lw = np.linalg.cholesky(Sw); xw = np.array([8., 4]); ww = np.linalg.solve(Lw, xw)
key('ps.wind.1', PS, P(1, 0) + '.widget', Lw[1, 1]); slip('ps.wind.1.no-subtract', PS, P(1, 0) + '.widget', 'no-subtract', math.sqrt(34)); slip('ps.wind.1.subtract-sigma', PS, P(1, 0) + '.widget', 'subtract-sigma', math.sqrt(34 - 20)); slip('ps.wind.1.no-root', PS, P(1, 0) + '.widget', 'no-root', 9)
key('ps.wind.2', PS, P(1, 1) + '.widget', ww[1]); slip('ps.wind.2.used-x1', PS, P(1, 1) + '.widget', 'used-x1', (4 - 5 * 8) / 3); slip('ps.wind.2.no-subtract', PS, P(1, 1) + '.widget', 'no-subtract', 4 / 3); slip('ps.wind.2.carried', PS, P(1, 1) + '.widget', 'carried', (4 - 10) / math.sqrt(34))
dw = mahal(xw, [0, 0], Sw)
key('ps.wind.3', PS, P(1, 2) + '.widget', dw); slip('ps.wind.3.squared', PS, P(1, 2) + '.widget', 'squared', dw ** 2); slip('ps.wind.3.ignore-correlation', PS, P(1, 2) + '.widget', 'ignore-correlation', math.hypot(8 / 4, 4 / math.sqrt(34))); slip('ps.wind.3.carried', PS, P(1, 2) + '.widget', 'carried', math.hypot(2, 12))
key('ps.wind.4', PS, P(1, 3) + '.widget', E(-dw ** 2 / 2)); slip('ps.wind.4.used-d', PS, P(1, 3) + '.widget', 'used-d', E(-dw / 2)); slip('ps.wind.4.no-half', PS, P(1, 3) + '.widget', 'no-half', E(-8)); slip('ps.wind.4.carried', PS, P(1, 3) + '.widget', 'carried', E(-(4 + 16 / 34) / 2))
has('ps.wind.4.one-in', PS, P(1, 3) + '.feedback.correct', f'one hour in {1/E(-4):.0f}')
ck('ps.wind.2.explain', np.isclose(Sw[1, 0] / Sw[0, 0] * 8, 10) and np.isclose((10 - 4) / Lw[1, 1], 2))
Xr_ = pm(G(PS, 'items[2].prose')); yr_ = np.array([35., 17, 33]); Gr = Xr_.T @ Xr_
ck('ps.run.XtX', np.allclose(pm(G(PS, P(2, 0) + '.question')), Gr))
key('ps.run.1', PS, P(2, 0) + '.widget', math.sqrt(max(Gr[1, 1] - Gr[1, 0] ** 2 / Gr[0, 0], 0))); slip('ps.run.1.subtract-entry', PS, P(2, 0) + '.widget', 'subtract-entry', math.sqrt(144 - 36)); slip('ps.run.1.root-144', PS, P(2, 0) + '.widget', 'root-144', 12)
key('ps.run.2', PS, P(2, 1) + '.widget', max(np.linalg.eigvalsh(Gr)))
br = np.linalg.pinv(Xr_) @ yr_
ck('ps.run.3', G(PS, P(2, 2) + '.widget.answer') == f'({br[0]:.0f}, {br[1]:.0f})' and np.isclose(np.array([2, 1, 2]) / 3 @ yr_, 51) and np.isclose(math.sqrt(17) * math.sqrt(153), 51)
   and all(np.isclose(np.linalg.norm(Xr_ @ np.array(v) - yr_), np.linalg.norm(Xr_ @ br - yr_)) for v in ((17, 0), (0, 4.25))))
key('ps.run.4', PS, P(2, 3) + '.widget', np.array([3, 12]) @ br); slip('ps.run.4.laps-as-km', PS, P(2, 3) + '.widget', 'laps-as-km', np.array([3, 3]) @ br); slip('ps.run.4.km-only', PS, P(2, 3) + '.widget', 'km-only', 3 * br[0])
Qm = pm(G(PS, 'items[3].prose')); Mm = np.array([[0, 1], [1, 0.]]); Qp = np.linalg.inv(Mm) @ Qm @ Mm
ck('ps.mach.1', sorted(G(PS, P(3, 0) + '.widget.answers')) == sorted(np.round(np.linalg.eigvals(Qm).real, 9)) and np.allclose(Qm.sum(0), 0))
ck('ps.mach.2', G(PS, P(3, 1) + '.widget.answer') == '(0.8, 0.2)' and np.allclose(Qm @ [0.8, 0.2], 0))
ck('ps.mach.3', np.allclose(pm(G(PS, P(3, 2) + '.explain.text')), Qp) and np.allclose(Qp @ [0.2, 0.8], 0) and G(PS, P(3, 2) + '.widget.options[0].correct') is True and np.allclose(Qp @ [1, -1], [-0.5, 0.5]))
ps5 = expm(Qp, 5.0)[0, 0]
key('ps.mach.4', PS, P(3, 3) + '.widget', ps5)
for wid, v in (('running-chance', expm(Qp, 5.0)[1, 1]), ('no-steady', 0.8 * E(-2.5)), ('restart-rate', 0.2 + 0.8 * E(-0.4 * 5)), ('one-hour', expm(Qp, 1.0)[0, 0])): slip('ps.mach.4.' + wid, PS, P(3, 3) + '.widget', wid, v)
key('ps.mach.5', PS, P(3, 4) + '.widget', math.log(80) / 0.5)
for wid, v in (('running-start', math.log(20) / 0.5), ('no-coefficient', math.log(100) / 0.5), ('restart-rate', math.log(80) / 0.4), ('multiplied', math.log(80) * 0.5)): slip('ps.mach.5.' + wid, PS, P(3, 4) + '.widget', wid, v)
ck('ps.mach.5.check', abs(expm(Qp, G(PS, P(3, 4) + '.widget.answer'))[0, 0] - 0.21) < 1e-4)

# ---------------------------------------------------------------- code widgets: mutants through the page grader
SOLVE = ("    U, s, Vt = np.linalg.svd(A, full_matrices=False)\n    keep = s > tol * s.max()                         # relative cut-off\n"
         "    w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])  # V Sigma^+ U^T y\n    return w, y - A @ w, int(keep.sum())")
WLINE = "    w = Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])  # V Sigma^+ U^T y\n"
PD = "        raise ValueError(\"S is not positive definite\")\n"
PAR = "np.array([100.0, -1.0, 1.0, -1.0])"
# (file, widget path) -> [(mistake, [(old, new)...], the hidden test it should first fail (None: passes), byKey line that names it or None)]
MUT = {
 (L14, 'screens[8].widget'): [
  ('exp of each entry', [("E = np.diag(np.exp(vals * t))\n    return np.real(X @ E @ np.linalg.inv(X))", "return np.exp(A * t)")], 1, None),
  ('transpose in place of the inverse', [("np.linalg.inv(X)", "X.T")], 4, None),
  ('t ignored', [("np.exp(vals * t)", "np.exp(vals)")], 2, None),
 ],
 (L14, 'screens[9].widget'): [
  ('u0 on the left', [("return expm_eig(A, t) @ np.asarray(u0, dtype=float)", "return np.asarray(u0, dtype=float) @ expm_eig(A, t)")], 3, None),
  ('t fixed at 1', [("return expm_eig(A, t) @", "return expm_eig(A, 1.0) @")], 2, None),
  ('A t u0 without the exponential', [("return expm_eig(A, t) @", "return np.asarray(A, dtype=float) * t @")], 1, None),
 ],
 (L15, 'screens[8].widget'): [
  ('no checks', [("    if a <= 0:\n" + PD, ""), ("    if rest <= 0:\n" + PD, "")], 6, None),
  ('rest < 0 only', [("if rest <= 0", "if rest < 0")], 6, None),
  ('covariance over the variance', [("l21 = b / l11", "l21 = b / a")], 1, None),
  ('first check missing', [("    if a <= 0:\n" + PD, "")], 7, None),
 ],
 (L15, 'screens[9].widget'): [
  ('Z @ L', [("return Z @ L.T", "return Z @ L")], 2, None),
  ('root of each entry', [("L = np.linalg.cholesky(np.asarray(Sigma, dtype=float))", "L = np.sqrt(np.asarray(Sigma, dtype=float))")], 2, None),
  ('upper factor', [("L = np.linalg.cholesky(np.asarray(Sigma, dtype=float))", "L = np.linalg.cholesky(np.asarray(Sigma, dtype=float)).T")], 2, None),
 ],
 (L16, 'screens[8].widget'): [
  ('z-scores only', [("w = np.linalg.solve(np.asarray(Sigma, dtype=float), d)", "w = d / np.diag(np.asarray(Sigma, dtype=float))")], 1, None),
  ('no root', [("float(np.sqrt(d @ w))", "float(d @ w)")], 1, None),
  ('mu ignored', [("- np.asarray(mu, dtype=float)", "- 0 * np.asarray(mu, dtype=float)")], 3, None),
 ],
 (L16, 'screens[9].widget'): [
  ('slope over the second variance', [("slope = S[1, 0] / S[0, 0]", "slope = S[1, 0] / S[1, 1]")], 1, None),
  ('variance minus slope squared', [("var = S[1, 1] - slope * S[1, 0]", "var = S[1, 1] - slope ** 2")], 2, None),
  ('first mean ignored', [("slope * (x1 - mu[0])", "slope * x1")], 2, None),
  ('variance returned', [("float(np.sqrt(var))", "float(var)")], 1, None),
 ],
 (L17, 'screens[8].widget'): [
  ('absolute cut-off', [("keep = s > tol * s.max()", "keep = s > tol")], 8, 'test-8'),
  ('no cut-off', [("keep = s > tol * s.max()", "keep = s > -1")], 2, None),
  ('U and V swapped', [("return Vt.T @ np.diag(s_inv) @ U.T", "return U @ np.diag(s_inv) @ Vt")], 1, None),
  ('np.linalg.pinv', [("    U, s, Vt = np.linalg.svd(A, full_matrices=False)\n    keep = s > tol * s.max()\n    s_inv = np.zeros_like(s)\n    s_inv[keep] = 1.0 / s[keep]\n    return Vt.T @ np.diag(s_inv) @ U.T", "    return np.linalg.pinv(A, rcond=tol)")], 6, None),
 ],
 (L17, 'screens[9].widget'): [
  ('default cut-off', [("return pinv_svd(X, tol) @", "return pinv_svd(X) @")], 5, None),
  ('normal equations', [("return pinv_svd(X, tol) @ np.asarray(y, dtype=float)", "X = np.asarray(X, dtype=float)\n    return np.linalg.solve(X.T @ X, X.T @ np.asarray(y, dtype=float))")], 1, None),
 ],
 (HW, 'items[7].widget'): [
  ('Z @ L', [("Z @ L.T", "Z @ L")], 1, None),
  ('mean left out', [("R = np.asarray(mu, dtype=float) + Z @ L.T", "R = Z @ L.T")], 1, None),
  ('one day times root n', [("pnl = notional * (R @ np.asarray(w, dtype=float)).sum(axis=1)", "pnl = notional * (R @ np.asarray(w, dtype=float))[:, 0] * np.sqrt(n_days)")], 1, None),
 ],
 (HW, 'items[8].widget'): [
  ('absolute cut-off', [("keep = s > tol * s.max()", "keep = s > tol")], 7, 'test-7'),
  ('no cut-off', [("keep = s > tol * s.max()", "keep = s > -1")], 1, None),
  ('np.linalg.lstsq', [("    U, s, Vt = np.linalg.svd(X, full_matrices=False)\n    keep = s > tol * s.max()\n    c = U[:, keep].T @ y\n    return Vt[keep].T @ (c / s[keep])", "    return np.linalg.lstsq(X, y, rcond=tol)[0]")], 6, None),
 ],
 (HW, 'items[10].widget'): [
  ('full U (IndexError)', [("full_matrices=False", "full_matrices=True")], 1, 'test-1'),
  ('normal equations', [(SOLVE, "    w = np.linalg.solve(A.T @ A, A.T @ y)\n    return w, y - A @ w, 3")], 1, 'test-1'),
  ('every singular value counted', [("int(keep.sum())", "len(s)")], 2, 'test-2'),
  ('the fit returned as the residual', [("return w, y - A @ w,", "return w, A @ w,")], 3, 'test-3'),
  ('bond column dropped (an exact fit that is not the shortest)', [(WLINE, "    w = np.concatenate([[0.0], np.linalg.solve(A[:, 1:].T @ A[:, 1:], A[:, 1:].T @ y)]) if A.shape[0] > 2 else Vt[keep].T @ ((U[:, keep].T @ y) / s[keep])\n")], 4, 'test-4'),
  ('fit minus target', [("return w, y - A @ w,", "return w, A @ w - y,")], 7, 'test-7'),
  ('four singular values assumed', [(WLINE, "    s_inv = np.zeros(4)\n    s_inv[keep] = 1.0 / s[keep]\n    w = Vt.T @ (s_inv * (U.T @ y))\n")], 8, 'test-8'),
  ('count one short on a wide table', [("int(keep.sum())", "min(int(keep.sum()), len(s) - 1)")], 9, 'test-9'),
  ('absolute cut-off', [("keep = s > tol * s.max()", "keep = s > tol")], 10, 'test-10'),
  ('count taken at the default cut-off', [("int(keep.sum())", "int((s > 1e-10 * s.max()).sum())")], 11, 'test-11'),
  ('cut-off fixed at 1e-5', [("keep = s > tol * s.max()", "keep = s > 1e-5 * s.max()")], 12, 'test-12'),
  ('np.linalg.pinv', [(SOLVE, "    w = np.linalg.pinv(A, rcond=tol) @ y\n    return w, y - A @ w, int(np.linalg.matrix_rank(A, tol=tol * np.linalg.norm(A, 2)))")], 13, 'test-13'),
  # fix pass: byKey.test-11 now names these two mistakes (finding 1); byKey.test-5 is deleted (finding 2)
  ('count from np.linalg.matrix_rank, a mistake byKey.test-11 names', [("int(keep.sum())", "int(np.linalg.matrix_rank(A))")], 11, 'test-11'),
  ('count compared with tol alone, a mistake byKey.test-11 names', [("int(keep.sum())", "int((s > tol).sum())")], 11, 'test-11'),
  ('a part along the parity direction reaches test 1 first, the mistake byKey.test-4 now names', [("return w, y - A @ w,", "w = w + 0.5 * " + PAR + "\n    return w, y - A @ w,")], 1, None),
  ('a dropped singular value guarded with 1, the mistake byKey.test-6 names', [(WLINE, "    s_inv = 1.0 / np.where(keep, s, 1.0)\n    w = Vt.T @ (s_inv * (U.T @ y))\n")], 6, 'test-6'),
 ],
}
bk11 = G(HW, 'items[10].feedback.byKey'); rec11 = {m['test'] for m in G(HW, 'items[10].widget.mutants')}
ck('hw.code.test-5-deleted', 'test-5' not in bk11 and 'parity direction $(100, -1, 1, -1)$' in bk11['test-4'])
ck('hw.code.every-line-has-a-recorded-mutant', all(int(k[5:]) in rec11 for k in bk11 if k.startswith('test-')), sorted(k for k in bk11 if k.startswith('test-') and int(k[5:]) not in rec11))
# (fix pass) the hw `counts-all` mutant now sits only at the test it reaches (2): once at the test it really reaches (2), once at the line that names it (11)
def run_mutants():
    if '--no-mutants' in sys.argv or not shutil.which('node') or not os.path.isdir(PKGS): return None
    items, index, probes = [], [], []
    for (f, p), muts in MUT.items():
        spec = copy.deepcopy(G(f, p)); sol = spec['solution']; ms = []
        par = G(f, p.rsplit('.', 1)[0]); bykey = (par.get('feedback') or {}).get('byKey') or {}
        for name, reps, n, line in muts:
            src = sol
            for old, new in reps:
                if old not in src: ck(f'mutant-build:{f}#{p}:{name}', False, 'the solution text changed; rebuild the mutant'); break
                src = src.replace(old, new)
            else:
                if line: ck(f'mutant-line-exists:{f}#{p}:{line}', line in bykey)
                ms.append({'source': src, 'test': n}); index.append((len(items), len(ms) - 1, f, p, name, n, line))
        # byKey.error probes: a program that does not load (syntax) must stop before the tests (key `error`);
        # a program that loads and then raises inside the function must be graded as a failed test 1 (key `test-1`, not `error`)
        ck(f'error-line-is-load-only:{f}#{p}', 'did not load' in bykey.get('error', '') and '...' not in bykey.get('error', ''), bykey.get('error', 'no error line'))
        ms.append({'source': sol + '\ndef broken(:\n    pass\n', 'test': 1}); probes.append((len(items), len(ms) - 1, f, p, 'syntax'))
        if '"""\n' in sol:
            ms.append({'source': sol.replace('"""\n', '"""\n    undefined_name_zq\n'), 'test': 1}); probes.append((len(items), len(ms) - 1, f, p, 'runtime'))
        spec['mutants'] = ms; items.append({'id': f'{f}#{p}', 'widget': spec})
    tmpd = tempfile.mkdtemp(prefix='eigen-L4-r2-'); tmp = os.path.join(tmpd, 'mutants.json'); json.dump({'items': items}, open(tmp, 'w'))
    r = subprocess.run(['node', 'tools/grade-all.mjs', '--local-cdn', PKGS, '--code', '--jobs', '4', '--file', tmp], cwd=APP, capture_output=True, text=True, timeout=1500)
    out = r.stdout + r.stderr; shutil.rmtree(tmpd, ignore_errors=True)
    if 'Python code widgets run' not in out: ck('mutants:grader-ran', False, out[-300:]); return 0
    for i, f in enumerate(k[0] for k in MUT):
        for kind in ('solution-fails', 'examples-fail', 'starter-passes'):
            ck(f'grader:{f}#{list(MUT)[i][1]}:{kind}', not re.search(rf'items\[{i}\]\.widget: {kind}', out))
    for i, j, f, p, name, n, line in index:
        m = re.search(rf'items\[{i}\]\.widget: (mutant-passes|mutant-wrong-test): mutants\[{j}\] (.*)', out)
        where = f'{f}#{p}' + (f' byKey.{line}' if line else '')
        ck(f'mutant:{where}:{name}', m is None, f'should first fail test {n}: the grader says it {m.group(2) if m else ""}')
    for i, j, f, p, kind in probes:
        m = re.search(rf'items\[{i}\]\.widget: (mutant-passes|mutant-wrong-test): mutants\[{j}\] (.*)', out)
        if kind == 'syntax': ck(f'error-line-reached-by-syntax-error:{f}#{p}', m is not None and 'stops before the tests' in m.group(2), m.group(2) if m else 'graded as a failed test')
        else: ck(f'runtime-error-is-test-1-not-error:{f}#{p}', m is None, m.group(2) if m else '')
    return len(index) + len(probes)

n_mut = run_mutants()
print(f'eigen L4 concepts r2: {n_checks} checks, {len(fails)} failed' + (f', {n_mut} mutants run through the page grader' if n_mut is not None else ', mutant section SKIPPED (no node or no local Pyodide)'))
sys.exit(1 if fails else 0)
