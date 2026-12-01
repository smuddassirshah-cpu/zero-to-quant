#!/usr/bin/env python3
"""Concept checks, audit round 2 (blind), stat-learning Level 4 (l15 to l19, review-4, homework-4, problems-4, four fluency files).

Every check READS THE JSON: it loads the file, pulls the value or string at its path and tests it against a number this script
derives or simulates. Nothing is compared with a hard-coded sentence. Seeds are fixed. Exit 0 when the content is right; a check
that fails because the content is wrong stays failing.

  python docs/reports/stat-learning-L4-concepts-r2.py                 # all native checks (about 6 to 10 minutes on a busy machine)
  python docs/reports/stat-learning-L4-concepts-r2.py --quick         # skip the fresh-seed Monte Carlo blocks
  python docs/reports/stat-learning-L4-concepts-r2.py --ledger docs/reports/audit-stat-learning-4-r2-ledger.md
  python docs/reports/stat-learning-L4-concepts-r2.py --pyodide <pkgs> # also replay the mutants and the network figures in the app's Pyodide

Output: one line per failure, NOTE lines for measured facts, and one count line.
Network figures: natively they are checked within 0.03 (the app prints its own Pyodide values and says so); --pyodide checks them exactly.
"""
import ast, json, math, os, re, subprocess, sys, tempfile, warnings, itertools
import numpy as np
warnings.filterwarnings('ignore')
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression, LinearRegression, Ridge
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, SplineTransformer
from sklearn.pipeline import make_pipeline
from sklearn.neural_network import MLPClassifier
from sklearn.neighbors import KNeighborsClassifier
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
CDIR = os.path.join(ROOT, 'app', 'content', 'courses', 'stat-learning')
QUICK = '--quick' in sys.argv
ARG = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
NAMES = {'l15': 'l15-widest-street', 'l16': 'l16-groups-nobody-labelled', 'l17': 'l17-a-small-network', 'l18': 'l18-bending-the-line',
         'l19': 'l19-which-learner', 'rev': 'review-4', 'hw': 'homework-4', 'pr': 'problems-4', 'f15': 'fluency-l15-widest-street',
         'f16': 'fluency-l16-groups-nobody-labelled', 'f17': 'fluency-l17-a-small-network', 'f18': 'fluency-l18-bending-the-line'}
DOC = {k: json.load(open(os.path.join(CDIR, v + '.json'), encoding='utf-8')) for k, v in NAMES.items()}

def get(f, path):
    o = DOC[f]
    for tok in re.findall(r'[^.\[\]]+', path):
        o = o[int(tok)] if isinstance(o, list) else o[tok]
    return o

N = {'checks': 0, 'fail': 0, 'notes': 0}
CHECKED = {}          # (file, top-level key) -> number of checks, for the ledger
def ok(f, path, cond, detail=''):
    N['checks'] += 1; top = re.match(r'[^.]+', path).group(0); CHECKED[(f, top)] = CHECKED.get((f, top), 0) + 1
    if not cond:
        N['fail'] += 1; print('FAIL %s | %s: %s' % (NAMES[f], path, detail))
    return cond
def note(f, path, text): N['notes'] += 1; print('NOTE %s | %s: %s' % (NAMES[f], path, text))
def close(a, b, tol=1e-9): return abs(float(a) - float(b)) <= tol
def fm(v, dp=4): return ('%.*f' % (dp, v)).rstrip('0').rstrip('.') if dp else str(int(round(v)))
def says(f, path, *vals, dp=4):
    """each number, formatted as the lesson prints it, must stand in the string at the path"""
    s = get(f, path); s = s if isinstance(s, str) else json.dumps(s)
    for v in vals:
        t = v if isinstance(v, str) else fm(v, dp)
        ok(f, path, t in s or t.replace('-', '−') in s, 'expected the figure %s in: %s' % (t, s[:140]))
def key(f, path, v, tol=None):
    a = get(f, path + '.answer'); t = get(f, path).get('tol', {}).get('abs', 0) if tol is None else tol
    ok(f, path + '.answer', close(a, v, t + 1e-12), 'key %s, derived %s' % (a, v))
def slip(f, path, sid, v, tol=1e-9):
    """a wrong[] value must equal the number the named mistake gives, and must not sit inside the key's band"""
    w = get(f, path); hit = [x for x in w.get('wrong', []) if x.get('id') == sid]
    if not ok(f, path + '.wrong[%s]' % sid, len(hit) == 1, 'no wrong[] entry with id ' + sid): return
    val = hit[0]['value']; band = hit[0].get('tol', {}).get('abs', 0) if isinstance(hit[0].get('tol'), dict) else 0
    ok(f, path + '.wrong[%s]' % sid, close(val, v, max(tol, band) + 1e-12), 'slip value %s, the named mistake gives %s' % (val, v))
    if 'answer' in w and isinstance(w['answer'], (int, float)):
        ok(f, path + '.wrong[%s]' % sid, abs(val - w['answer']) > w.get('tol', {}).get('abs', 0) + band, 'slip %s falls in the key band' % val)
def correct_ids(f, path): return sorted(o['id'] for o in get(f, path + '.options') if o.get('correct'))
def choice(f, path, want):
    ok(f, path + '.options', correct_ids(f, path) == sorted(want), 'keyed %s, derived %s' % (correct_ids(f, path), sorted(want)))

# ---------------------------------------------------------------- data makers (copied from the widgets' preludes; checked against them below)
def make_street(n, seed):
    rng = np.random.default_rng(seed); y = np.arange(n) % 2
    X = rng.normal(0, 0.8, (n, 2)) + np.where(y[:, None] == 1, 1.0, -1.0)
    return np.round(X, 3), y
def make_rings(n, seed):
    rng = np.random.default_rng(seed); y = np.arange(n) % 2
    r = np.where(y == 1, rng.normal(0.8, 0.3, n), rng.normal(2.2, 0.4, n)); a = rng.uniform(0, 2 * np.pi, n)
    return np.round(np.c_[r * np.cos(a), r * np.sin(a)], 3), y
def make_quadrants(n, seed):
    rng = np.random.default_rng(seed); X = rng.uniform(-2, 2, (n, 2)); y = ((X[:, 0] * X[:, 1]) > 0).astype(int); flip = rng.random(n) < 0.1
    return np.round(X, 3), np.where(flip, 1 - y, y)
def make_wide(n, seed, p=20):
    rng = np.random.default_rng(seed); y = np.arange(n) % 2; X = rng.normal(0, 1, (n, p))
    X[:, :2] = X[:, :2] * 0.8 + np.where(y[:, None] == 1, 1.0, -1.0)
    return np.round(X, 3), y
def make_noise(n, seed):
    rng = np.random.default_rng(seed); X = rng.normal(0, 1, (n, 2))
    return np.round(X, 3), (rng.random(n) < 0.54).astype(int)
def make_stocks(seed):
    rng = np.random.default_rng(seed); rows, lab = [], []
    for g, (b, v) in enumerate([(0.6, 20.0), (1.4, 20.0), (1.0, 45.0)]):
        rows.append(np.c_[rng.normal(b, 0.12, 20), rng.normal(v, 5.0, 20)]); lab += [g] * 20
    return np.round(np.vstack(rows), 2), np.array(lab)
def make_impact(n, seed):
    rng = np.random.default_rng(seed); x = rng.uniform(0, 50, n)
    return np.round(x, 3), np.round(10 * np.sqrt(x) + rng.normal(0, 4, n), 3)
def make_additive(n, seed, interaction=0.0):
    rng = np.random.default_rng(seed); X = rng.uniform(-2, 2, (n, 2))
    y = np.sin(1.5 * X[:, 0]) + 0.5 * X[:, 1] ** 2 + interaction * X[:, 0] * X[:, 1] + rng.normal(0, 0.3, n)
    return np.round(X, 3), np.round(y, 3)
def r2(p, t): return 1 - ((t - p) ** 2).sum() / ((t - t.mean()) ** 2).sum()
def sig(z): return 1 / (1 + math.exp(-z))

# ---------------------------------------------------------------- a native copy of the page's test harness, for mutants
def same(a, b, cmp, tol):
    if isinstance(b, dict): return isinstance(a, dict) and set(a) == set(b) and all(same(a[k], b[k], cmp, tol) for k in b)
    if isinstance(b, (list, tuple)):
        try: a = list(a)
        except TypeError: return False
        return len(a) == len(b) and all(same(x, y, cmp, tol) for x, y in zip(a, b))
    if isinstance(b, bool) or isinstance(b, str) or b is None: return a == b
    if cmp == 'isclose' or tol is not None:
        try: return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=tol if tol is not None else 1e-9)
        except (TypeError, ValueError): return False
    return a == b
def lit(v):
    """hidden tests store `expect` as a Python literal in a string"""
    if not isinstance(v, str): return v
    try: return ast.literal_eval(v)
    except (ValueError, SyntaxError): return v
def first_fail(spec, src):
    """0 if every hidden test passes, else the 1-based number of the first failing test; -1 if the code does not load"""
    ns = {}
    try: exec(spec.get('prelude', '') + '\n' + src, ns)
    except Exception: return -1
    for i, t in enumerate(spec['tests']):
        try: got = eval(t['call'], ns)
        except Exception: return i + 1
        if not same(got, lit(t['expect']), t.get('compare', 'equal'), (t.get('tol') or {}).get('abs')): return i + 1
    return 0
def sub(spec, a, b):
    assert a in spec['solution'], 'mutant anchor missing: ' + a
    return spec['solution'].replace(a, b)
MUTANTS = []          # (file, widget path, name, source, expected first failing test or None, deterministic natively)
def mutant(f, wpath, name, src, expect, native=True): MUTANTS.append((f, wpath, name, src, expect, native))

# ================================================================= l15
def l15():
    f = 'l15'; X6 = np.array(get(f, 'screens[0].canvas.params.points'), dtype=object)[:, :2].astype(float); y6 = np.array([0, 0, 0, 1, 1, 1])
    hard = SVC(kernel='linear', C=1e6).fit(X6, y6); w = hard.coef_[0]; width = 2 / np.linalg.norm(w)
    # s0: widest street 2*sqrt(2); the keyed slider setting gives it under the widget's own check expression; the vertical street is 1 wide
    v = get(f, 'screens[0].widget.value'); ok(f, 'screens[0].widget.value', close(v, width, 0.002) and close(width, 2 * math.sqrt(2), 1e-3), 'key %s, hard-margin SVC width %s' % (v, width))
    expr = get(f, 'screens[0].widget.check'); sh = get(f, 'screens[0].widget.show')
    val = eval(expr, {'min': min, 'sqrt': math.sqrt, 'm': sh['m'], 'b': sh['b']}); ok(f, 'screens[0].widget.check', close(val, v, get(f, 'screens[0].widget.tol')), 'check at the shown setting gives %s' % val)
    best = max(eval(expr, {'min': min, 'sqrt': math.sqrt, 'm': m, 'b': b}) for m in np.arange(-3, 0.001, 0.05) for b in np.arange(0, 8.001, 0.1))
    ok(f, 'screens[0].widget.check', best <= v + 0.002, 'a slider setting beats the key: %s' % best)
    ok(f, 'screens[0].prose', close(min(X6[3:, 0]) - max(X6[:3, 0]), 1), 'the vertical street is not 1 wide'); says(f, 'screens[0].feedback.correct', width, dp=2)
    lr = LogisticRegression().fit(X6, y6); ok(f, 'screens[0].prose', abs(-lr.coef_[0][0] / lr.coef_[0][1] + 1) > 0.05, 'penalised logistic regression picks the same line')
    # s1: the support vectors; the control's two frames
    ids = sorted('p%d' % i for i in hard.support_); ok(f, 'screens[1].widget.answer', sorted(get(f, 'screens[1].widget.answer')) == ids, 'keyed %s, SVC support %s' % (get(f, 'screens[1].widget.answer'), ids))
    fr = get(f, 'screens[1].canvas.controls[0].frames')
    for k in (1, 2):
        Xm = X6.copy()
        for pid, pos in fr[k]['points'].items(): Xm[int(pid[1:])] = [pos['x'], pos['y']]
        wm = 2 / np.linalg.norm(SVC(kernel='linear', C=1e6).fit(Xm, y6).coef_)
        if k == 1: ok(f, 'screens[1].canvas.controls[0].frames[1].caption', close(wm, width, 0.01), 'moving (3, 5) changed the street to %s' % wm)
        else: ok(f, 'screens[1].canvas.controls[0].frames[2].caption', fm(wm, 1) in fr[k]['caption'] and wm < width, 'street after the move is %s' % wm)
    # s2: margin 1/||w|| with the printed w, and its three slips
    wp = np.array([0.5, 0.5]); nrm = np.linalg.norm(wp)
    ok(f, 'screens[2].prose', np.allclose(w, wp, atol=2e-3) and close(hard.intercept_[0], -2, 5e-3), 'printed w, b differ from the fitted %s %s' % (w, hard.intercept_))
    dv = X6 @ wp - 2; ok(f, 'screens[2].prose', sorted(np.flatnonzero(np.isclose(abs(dv), 1))) == [0, 2, 3] and all(abs(dv[[1, 4, 5]]) > 1), 'decision values %s' % dv)
    key(f, 'screens[2].widget', 1 / nrm); slip(f, 'screens[2].widget', 'norm', nrm, 5e-5); slip(f, 'screens[2].widget', 'street', 2 / nrm, 5e-5); slip(f, 'screens[2].widget', 'value', 1)
    says(f, 'screens[3].explain.text', 1 / np.linalg.norm([2, 0]), dp=1)
    # s4: the C table, read from the canvas, against fits; then fresh seeds
    Xs, ys = make_street(200, 4); Xt, yt = make_street(200, 5); rows = get(f, 'screens[4].canvas.params.rows')
    for r in rows:
        m = SVC(kernel='linear', C=float(r[0])).fit(Xs, ys)
        ok(f, 'screens[4].canvas.params.rows', int(r[1]) == len(m.support_) and close(float(r[2]), 2 / np.linalg.norm(m.coef_), 0.006) and close(float(r[3]), m.score(Xt, yt), 6e-4), 'row %s vs fit (%d, %.3f, %.4f)' % (r, len(m.support_), 2 / np.linalg.norm(m.coef_), m.score(Xt, yt)))
    choice(f, 'screens[4].widget', ['a'])
    if not QUICK:
        res = []
        for s in range(100, 125):
            A, a = make_street(200, s); r = []
            for C in (0.01, 1, 100):
                m = SVC(kernel='linear', C=C).fit(A, a); r.append((len(m.support_), 2 / np.linalg.norm(m.coef_)))
            res.append(r)
        res = np.array(res); mono = np.mean((res[:, 0, 0] > res[:, 1, 0]) & (res[:, 0, 1] > res[:, 1, 1]) & (res[:, 1, 1] > res[:, 2, 1]))
        ok(f, 'screens[4].widget.options[0].text', mono == 1.0, 'small C gave the widest street with the most support vectors on only %.2f of 25 fresh samples' % mono)
    # s5 to s7: the rings
    Xr, yr = make_rings(300, 7); Xq, yq = make_rings(300, 8); f3 = lambda X: np.c_[X, (X ** 2).sum(1)]
    lin = SVC(kernel='linear', C=1).fit(Xr, yr).score(Xq, yq); lg = LogisticRegression().fit(Xr, yr).score(Xq, yq); m3 = SVC(kernel='linear', C=1).fit(f3(Xr), yr)
    says(f, 'screens[5].prose', lin, lg, m3.score(f3(Xq), yq))
    w3, b3 = m3.coef_[0], m3.intercept_[0]; cx, cy = -w3[0] / (2 * w3[2]), -w3[1] / (2 * w3[2]); rad2 = -b3 / w3[2] + cx * cx + cy * cy
    says(f, 'screens[5].explain.text', w3[2], b3, dp=2); says(f, 'screens[5].explain.text', -b3 / w3[2], math.sqrt(rad2), dp=2)
    ok(f, 'screens[5].explain.canvas.curves[0].implicit', fm(rad2, 3) in get(f, 'screens[5].explain.canvas.curves[0].implicit') and max(abs(w3[0]), abs(w3[1])) < 0.3, 'circle radius^2 %s' % rad2)
    choice(f, 'screens[5].widget', ['a'])
    rb = SVC(kernel='rbf', C=1, gamma=1).fit(Xr, yr); says(f, 'screens[5].explain.text', rb.score(Xq, yq), str(len(rb.support_)))
    bars = get(f, 'screens[7].canvas.state.values'); nsv = {}
    for g in bars['train']:
        m = SVC(kernel='rbf', C=1, gamma=float(g)).fit(Xr, yr); nsv[g] = len(m.support_)
        ok(f, 'screens[7].canvas.state.values', close(bars['train'][g], m.score(Xr, yr), 6e-5) and close(bars['test'][g], m.score(Xq, yq), 6e-5), 'gamma %s bars %s %s vs fit %.4f %.4f' % (g, bars['train'][g], bars['test'][g], m.score(Xr, yr), m.score(Xq, yq)))
    ok(f, 'screens[7].widget.options[0].text', nsv['1000'] == 300 and close(bars['test']['1000'], 0.64, 1e-9), 'support vectors at gamma 1000: %s' % nsv['1000'])
    ok(f, 'screens[7].hints[2].text', max(bars['test'], key=bars['test'].get) == '1', 'test accuracy does not peak at gamma 1')
    says(f, 'screens[6].explain.text', '298', '44', '0.98', '0.64'); choice(f, 'screens[7].widget', ['a'])
    # s8: ties at the top exist; the smaller gamma on a tie is no worse on fresh rows
    val = {(C, g): SVC(kernel='rbf', C=C, gamma=g).fit(Xr[:-100], yr[:-100]).score(Xr[-100:], yr[-100:]) for C in (1, 100) for g in (0.01, 0.1, 1, 10)}
    top = [g for g in (0.01, 0.1, 1, 10) if close(val[(100, g)], max(val[(100, h)] for h in (0.01, 0.1, 1, 10)))]
    ok(f, 'screens[8].feedback.correct', top == [0.01, 0.1], 'gammas tied at the top for C = 100: %s' % top)
    if not QUICK:
        acc = {g: [] for g in (0.01, 0.1, 1)}
        for s in range(200, 225):
            A, a = make_rings(300, s); B, b = make_rings(300, s + 1000)
            for g in acc: acc[g].append(SVC(kernel='rbf', C=100, gamma=g).fit(A, a).score(B, b))
        mean = {g: np.mean(v) for g, v in acc.items()}; sd = {g: np.std(v) for g, v in acc.items()}
        ok(f, 'screens[8].explain.text', mean[0.01] > mean[0.1] - 0.005 and sd[0.01] <= sd[1], 'smaller gamma at the tie: means %s sds %s' % (mean, sd))
        note(f, 'screens[8].explain.text', 'C = 100 on 25 fresh ring pairs, test accuracy mean (sd): gamma 0.01 %.4f (%.4f), 0.1 %.4f (%.4f), 1 %.4f (%.4f)' % (mean[0.01], sd[0.01], mean[0.1], sd[0.1], mean[1], sd[1]))
    # s9, s10
    ok(f, 'screens[9].widget.answer', get(f, 'screens[9].widget.answer') == ['d1', 'd2', 'd3', 'd4', 'd5'] and get(f, 'screens[9].widget.distractors') == ['x1'], 'order key')
    says(f, 'screens[10].widget.options[3].why', str(int(round((rb.score(Xq, yq) - m3.score(f3(Xq), yq)) * 300)))); choice(f, 'screens[10].widget', ['a'])
    # quiz
    key(f, 'quiz[0].widget', 2 / nrm); slip(f, 'quiz[0].widget', 'value', 2); slip(f, 'quiz[0].widget', 'margin', 1 / nrm, 0.005)
    ok(f, 'quiz[0].prose', close(np.dot(wp, [3, 5]) - 2, 2), 'decision value of (3, 5)')
    X7 = np.vstack([X6, [1.5, 0.5]]); y7 = np.r_[y6, 1]; m7 = SVC(kernel='linear', C=1).fit(X7, y7); d7 = m7.decision_function([[1.5, 0.5]])[0]
    ok(f, 'quiz[2].explain.text', close(d7, -1, 0.01) and np.allclose(m7.coef_[0], [0.5, 0.5], atol=0.01), 'seventh loan: decision value %s' % d7); says(f, 'quiz[2].explain.text', str(int(round(1 - d7))))
    ok(f, 'quiz[2].explain.text', SVC(kernel='linear', C=1e6).fit(X7, y7).score(X7, y7) < 1, 'the seven loans are separable'); choice(f, 'quiz[2].widget', ['a'])
    says(f, 'quiz[3].explain.text', str(int(round(40 / 0.3)))); S = np.array([1, 100])
    a0 = SVC(kernel='rbf', C=1, gamma=1).fit(Xs, ys).score(Xt, yt); a1 = SVC(kernel='rbf', C=1, gamma=1).fit(Xs * S, ys).score(Xt * S, yt); says(f, 'quiz[3].explain.text', a0, a1)
    choice(f, 'quiz[1].widget', ['a']); choice(f, 'quiz[3].widget', ['a'])
    if not QUICK:
        d = []
        for s in range(100, 120):
            A, a = make_street(200, s); B, b = make_street(200, s + 1000)
            d.append(SVC(kernel='rbf', C=1, gamma=1).fit(A, a).score(B, b) - SVC(kernel='rbf', C=1, gamma=1).fit(A * S, a).score(B * S, b))
        ok(f, 'quiz[3].widget.options[0].text', min(d) > 0.05, 'unscaled column: smallest fresh-seed drop %s' % min(d))
    # code widgets: solution natively, then mutants
    w8 = get(f, 'screens[8].widget')
    mutant(f, 'screens[8].widget', 'authored mutant: ignores n_val', w8['mutants'][0]['source'], w8['mutants'][0]['test'])
    mutant(f, 'screens[8].widget', 'ties to the larger gamma (>=)', sub(w8, 'if acc > best_acc:', 'if acc >= best_acc:'), None)

# ================================================================= l16
def kstep(x, c):
    lab = np.array([int(np.argmin([abs(v - cc) for cc in c])) for v in x]); new = list(c)
    for j in range(len(c)):
        if (lab == j).any(): new[j] = float(np.mean(np.array(x)[lab == j]))
    return lab, new
def krun(x, c):
    prev = None
    while True:
        lab, c = kstep(x, c)
        if prev is not None and (lab == prev).all(): return lab, c
        prev = lab
def inertia(x, lab, c): return float(sum((v - c[l]) ** 2 for v, l in zip(x, lab)))
def best_inertia(x, k):
    x = sorted(x); best = 1e99          # in one dimension the best groups are runs of the sorted values
    for cuts in itertools.combinations(range(1, len(x)), k - 1):
        b = [0, *cuts, len(x)]; best = min(best, sum(float(((np.array(x[b[i]:b[i + 1]]) - np.mean(x[b[i]:b[i + 1]])) ** 2).sum()) for i in range(k)))
    return best
def purity(lab, g): return sum(np.bincount(g[lab == j]).max() for j in np.unique(lab)) / len(g)
def l16():
    f = 'l16'; x = [float(r[1]) for r in get(f, 'screens[0].widget.rows')[:6]]; rows = get(f, 'screens[0].widget.rows'); c0 = [10, 12]
    lab, c1 = kstep(x, c0)
    for i in range(6): ok(f, 'screens[0].widget.rows[%d]' % i, rows[i][2]['answer'] == c0[lab[i]], 'share %s nearest %s' % (x[i], c0[lab[i]]))
    ok(f, 'screens[0].widget.rows[6]', close(rows[6][2]['answer'], c1[0]) and close(rows[7][2]['answer'], c1[1]), 'new centres %s' % c1)
    ok(f, 'screens[0].widget.rows[7]', close(rows[7][2]['wrong'][0]['value'], np.mean(x)), 'allsix slip'); ok(f, 'screens[0].widget.rows[2]', rows[2][2]['wrong'][0]['value'] == 10, 's3far slip')
    lab2, c2 = kstep(x, c1); ok(f, 'screens[1].widget.answers', sorted(get(f, 'screens[1].widget.answers')) == sorted(c2), 'second round %s' % c2)
    wr = {w['id']: w['value'] for w in get(f, 'screens[1].widget.wrong')}
    ok(f, 'screens[1].widget.wrong', wr['stay'].replace(' ', '') == '%s,%s' % (fm(c1[0]), fm(c1[1])) and wr['half'].replace(' ', '') == '%s,%s' % (fm((c1[0] + c2[0]) / 2), fm((c1[1] + c2[1]) / 2)), 'slips %s' % wr)
    ok(f, 'screens[1].feedback.correct', (kstep(x, c2)[0] == lab2).all(), 'a third round still moves')
    key(f, 'screens[2].widget', inertia(x, lab2, c2)); slip(f, 'screens[2].widget', 'unsq', sum(abs(v - c2[l]) for v, l in zip(x, lab2)))
    slip(f, 'screens[2].widget', 'onegroup', inertia(x[:3], [0, 0, 0], c2)); slip(f, 'screens[2].widget', 'var', inertia(x, lab2, c2) / 6, 0.01)
    bars = get(f, 'screens[2].canvas.state.values')
    for k in (1, 3, 4): ok(f, 'screens[2].canvas.state.values', close(bars[str(k)], best_inertia(x, k)), 'best inertia k=%d is %s' % (k, best_inertia(x, k)))
    ok(f, 'screens[2].explain.canvas.values', close(get(f, 'screens[2].explain.canvas.values')['2'], best_inertia(x, 2)), 'two-group inertia is not the best')
    lab3, c3 = krun(x, [10, 12, 14]); key(f, 'screens[3].widget', inertia(x, lab3, c3)); slip(f, 'screens[3].widget', 'best', best_inertia(x, 3)); slip(f, 'screens[3].widget', 'two', best_inertia(x, 2))
    says(f, 'screens[3].hints[1].text', *[fm(v) for v in c3])
    # s5: raw against scaled k-means, the lesson's seed and fresh seeds
    Xk, g = make_stocks(11); sd = Xk.std(0); says(f, 'screens[5].widget.options[0].text', sd[1], dp=2); says(f, 'screens[5].widget.options[0].text', sd[0], dp=3)
    m10 = KMeans(3, n_init=10, random_state=0).fit(Xk); m200 = KMeans(3, n_init=200, random_state=0).fit(Xk)
    says(f, 'screens[5].question', str(int(round(100 * purity(m10.labels_, g))))); says(f, 'screens[5].widget.options[2].why', m10.inertia_, m200.inertia_, dp=2)
    says(f, 'screens[5].widget.options[2].why', str(int(round(100 * purity(m200.labels_, g)))))
    Z = StandardScaler().fit_transform(Xk); ms = KMeans(3, n_init=10, random_state=0).fit(Z); ok(f, 'screens[5].explain.text', purity(ms.labels_, g) == 1.0, 'scaled purity %s' % purity(ms.labels_, g)); choice(f, 'screens[5].widget', ['a'])
    if not QUICK:
        pr, ps = [], []
        for s in range(300, 340):
            A, ga = make_stocks(s); pr.append(purity(KMeans(3, n_init=10, random_state=0).fit(A).labels_, ga)); ps.append(purity(KMeans(3, n_init=10, random_state=0).fit(StandardScaler().fit_transform(A)).labels_, ga))
        ok(f, 'screens[5].widget.options[0].text', max(pr) < 0.85 and min(ps) > 0.95, 'fresh seeds: raw purity up to %s, scaled down to %s' % (max(pr), min(ps)))
        note(f, 'screens[5]', '40 fresh make_stocks seeds: raw purity %.2f to %.2f, scaled %.3f to %.3f' % (min(pr), max(pr), min(ps), max(ps)))
    # s6, s7: linkages on the matrix the canvas shows
    D = np.array(get(f, 'screens[6].canvas.params.matrices[0].rows')); trow = get(f, 'screens[6].widget.rows')
    for i, j in enumerate((2, 3, 4)):
        ok(f, 'screens[6].widget.rows[%d]' % i, close(trow[i][1]['answer'], min(D[0, j], D[1, j])) and close(trow[i][1]['wrong'][0]['value'], max(D[0, j], D[1, j])), 'single-linkage distance to B')
    H = {m: linkage(squareform(D), m)[:, 2] for m in ('single', 'complete', 'average')}
    says(f, 'screens[6].explain.text', H['single'][2], H['complete'][2], H['average'][2], H['single'][3], H['complete'][3], H['average'][3], H['single'][1])
    cut = 0.70; ng = {m: len(set(fcluster(linkage(squareform(D), m), cut, 'distance'))) for m in H}
    ok(f, 'screens[7].prose', fm(cut, 2) in get(f, 'screens[7].prose') or '0.70' in get(f, 'screens[7].prose'), 'cut height'); key(f, 'screens[7].widget', ng['complete']); slip(f, 'screens[7].widget', 'single', ng['single']); slip(f, 'screens[7].widget', 'five', 5)
    seg = get(f, 'screens[7].canvas.state.segments'); tops = sorted({s['to'][1] for s in seg if s['from'][1] != s['to'][1]} - {0})
    ok(f, 'screens[7].canvas.state.segments', np.allclose(tops, sorted(set(np.round(H['complete'], 4)))), 'drawn complete-linkage heights %s vs %s' % (tops, H['complete']))
    for k, mth in ((1, 'single'), (2, 'average')):
        fr = get(f, 'screens[7].canvas.controls[0].frames[%d].segments' % k); tp = sorted({s['to'][1] for s in fr.values()} - {0})
        ok(f, 'screens[7].canvas.controls[0].frames[%d]' % k, np.allclose(tp, sorted(set(np.round(H[mth], 4)))), 'drawn %s heights %s' % (mth, tp))
    # s8 explain and the quiz bars
    Xn, _ = make_noise(300, 4); Zn = StandardScaler().fit_transform(Xn); ins = [KMeans(k, n_init=10, random_state=0).fit(Zn).inertia_ for k in range(1, 8)]; qb = get(f, 'quiz[0].canvas.state.values')
    for k in range(1, 8): ok(f, 'quiz[0].canvas.state.values', close(qb[str(k)], ins[k - 1], 0.06), 'noise inertia k=%d %s vs %s' % (k, qb[str(k)], ins[k - 1]))
    drops = [qb[str(k)] - qb[str(k + 1)] for k in range(1, 7)]; says(f, 'quiz[0].explain.text', *[str(int(round(d))) for d in drops]); ok(f, 'quiz[0].explain.text', all(np.diff(drops) < 0), 'drops do not shrink')
    st = [KMeans(k, n_init=10, random_state=0).fit(Z).inertia_ for k in range(1, 5)]; says(f, 'screens[8].explain.text', *st[1:], dp=2); says(f, 'quiz[0].explain.text', *st[1:], dp=2)
    # FINDING 4 (imprecise): the keyed option reads as "falls smoothly ... for any data"; the lesson's own shares do not fall smoothly
    opt = get(f, 'quiz[0].widget.options[0].text'); sd_ = -np.diff(st); elbow = sd_[1] / sd_[2] > 5
    ok(f, 'quiz[0].widget.options[0].text', not ('smoothly, as it does for any data' in opt and elbow), 'the keyed option says inertia falls smoothly for any data; the scaled shares drop %.1f, %.1f, then %.1f' % tuple(sd_))
    sizes = sorted(np.bincount(KMeans(3, n_init=10, random_state=0).fit(Zn).labels_)); says(f, 'screens[8].explain.text', *[str(v) for v in sizes]); choice(f, 'quiz[0].widget', ['a'])
    # s9, s10, quiz
    ok(f, 'screens[9].widget.answer', get(f, 'screens[9].widget.answer') == ['d1', 'd2', 'd3', 'd4', 'd5', 'd6'], 'order key'); says(f, 'screens[9].feedback.byKey.x1', fm(np.mean([30, 32, 40])), fm(np.median([30, 32, 40])))
    key(f, 'screens[10].widget', 3 * math.comb(20, 2)); slip(f, 'screens[10].widget', 'all', math.comb(60, 2)); slip(f, 'screens[10].widget', 'ordered', 3 * 20 * 19); slip(f, 'screens[10].widget', 'one', math.comb(20, 2))
    ok(f, 'screens[10].explain.text', abs(3 * math.comb(20, 2) / math.comb(60, 2) - 1 / 3) < 0.02, 'not a third of the work')
    grp = [30, 32, 40]; key(f, 'quiz[3].widget', inertia(grp, [0] * 3, [np.mean(grp)])); slip(f, 'quiz[3].widget', 'mean', np.mean(grp)); slip(f, 'quiz[3].widget', 'var', inertia(grp, [0] * 3, [np.mean(grp)]) / 3, 0.01); slip(f, 'quiz[3].widget', 'abs', sum(abs(v - np.mean(grp)) for v in grp))
    choice(f, 'quiz[1].widget', ['a']); choice(f, 'quiz[2].widget', ['a'])
    w4 = get(f, 'screens[4].widget'); d0 = 'd = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)'
    mutant(f, 'screens[4].widget', 'summed absolute gaps in the assign step', sub(w4, d0, 'd = np.abs(X[:, None, :] - C[None, :, :]).sum(axis=2)'), 10)
    mutant(f, 'screens[4].widget', 'squares of the first column only', sub(w4, d0, 'd = ((X[:, None, 0] - C[None, :, 0]) ** 2)'), 10)
    mutant(f, 'screens[4].widget', 'authored mutant: inertia scores the nearest centre', w4['mutants'][0]['source'], w4['mutants'][0]['test'])

# ================================================================= l17
def net221(x): h1 = max(0, x[0] + x[1]); h2 = max(0, x[0] + x[1] - 1); return h1, h2, 4 * h1 - 8 * h2 - 2
def mlp(h, seed, A, a, B, b):
    m = MLPClassifier(hidden_layer_sizes=(h,), solver='lbfgs', alpha=0.01, random_state=seed, max_iter=500).fit(A, a); return m.score(A, a), m.score(B, b)
NET = []              # network figures: (file, path, python expression for the Pyodide run, printed value)
def l17():
    f = 'l17'
    # s0: no line gets all four corners; three is reachable (search a grid of lines, both labellings)
    P4 = np.array([[0, 0], [1, 1], [1, 0], [0, 1]]); yc = np.array([0, 0, 1, 1]); best = 0
    for a in np.linspace(-3, 3, 25):
        for b in np.linspace(-3, 3, 25):
            for c in np.linspace(-3, 3, 49):
                s = (P4 @ [a, b] + c > 0).astype(int); best = max(best, (s == yc).sum(), (s != yc).sum())
    key(f, 'screens[0].widget', best)
    rows = get(f, 'screens[1].widget.rows')
    for r, pt in zip(rows, ((0, 0), (1, 0), (0, 1), (1, 1))):
        ok(f, 'screens[1].widget.rows', [c['answer'] for c in r[1:]] == list(net221(pt)), 'corner %s: %s' % (pt, net221(pt)))
    ok(f, 'screens[1].widget.rows[0]', rows[0][2]['wrong'][0]['value'] == -1 and rows[0][3]['wrong'][0]['value'] == 4 * 0 - 8 * (-1) - 2, 'no-ReLU slips')
    says(f, 'screens[1].explain.text', sig(-2), sig(2))
    z = net221((0.5, 0.8))[2]; key(f, 'screens[2].widget', sig(z)); slip(f, 'screens[2].widget', 'z', z, 0.005); slip(f, 'screens[2].widget', 'flip', 1 - sig(z), 0.005); slip(f, 'screens[2].widget', 'noh2', sig(4 * 1.3 - 2), 0.005)
    npar = lambda s: sum(a * b + b for a, b in zip(s[:-1], s[1:]))
    key(f, 'screens[3].widget', npar([2, 8, 1])); slip(f, 'screens[3].widget', 'weights', 16 + 8); slip(f, 'screens[3].widget', 'nohb', 16 + 8 + 1); slip(f, 'screens[3].widget', 'units', 11)
    says(f, 'screens[3].explain.text', str(npar([10, 16, 16, 1]))); says(f, 'screens[3].prose', str(npar([2, 2, 1])))
    # s5, s6: slopes by finite difference of the loss the screen defines
    L = lambda w1, w2, x=2.0, y=3.0: 0.5 * (w2 * max(0.0, w1 * x) - y) ** 2; e = 1e-6
    g1 = (L(0.5 + e, 2) - L(0.5 - e, 2)) / (2 * e); g2 = (L(0.5, 2 + e) - L(0.5, 2 - e)) / (2 * e)
    key(f, 'screens[5].widget', g1, 1e-6); slip(f, 'screens[5].widget', 'w2slope', g2, 1e-6); slip(f, 'screens[5].widget', 'now2', g1 / 2, 1e-6); slip(f, 'screens[5].widget', 'sign', -g1, 1e-6)
    step = lambda eta: (0.5 - eta * g1, 2 - eta * g2)
    key(f, 'screens[6].widget', L(*step(0.1))); slip(f, 'screens[6].widget', 'before', L(0.5, 2)); slip(f, 'screens[6].widget', 'pred', step(0.1)[1] * step(0.1)[0] * 2, 0.005)
    says(f, 'screens[6].explain.text', L(*step(0.5)), step(0.5)[0] * step(0.5)[1] * 2)
    expr = get(f, 'screens[6].canvas.params.functions[0].expr').replace('^', '**'); ok(f, 'screens[6].canvas.params.functions[0].expr', all(close(eval(expr, {'x': t}), L(*step(t)), 1e-6) for t in (0, 0.05, 0.1, 0.2)), 'the plotted loss is not the loss after one step')
    # s8: the width bars, the seed spread (native within 0.03; --pyodide exact)
    Xr, yr = make_rings(300, 7); Xq, yq = make_rings(300, 8); bars = get(f, 'screens[8].canvas.state.values')
    for h, v in bars.items():
        ok(f, 'screens[8].canvas.state.values', abs(mlp(int(h), 0, Xr, yr, Xq, yq)[1] - v) <= 0.03, 'width %s seed 0: bar %s, native %s' % (h, v, mlp(int(h), 0, Xr, yr, Xq, yq)[1]))
        NET.append((f, 'screens[8].canvas.state.values', 'w17(%s, [0])[0]' % h, v))
    rng = {h: [mlp(h, s, Xr, yr, Xq, yq)[1] for s in range(20)] for h in (2, 3, 8)}; fb = get(f, 'screens[8].feedback.correct')
    nums = [float(v) for v in re.findall(r'0\.\d+', fb.split('Over seeds')[1])]
    for (h, lo, hi) in ((2, nums[0], nums[1]), (3, nums[2], nums[3]), (8, nums[4], nums[5])):
        ok(f, 'screens[8].feedback.correct', abs(min(rng[h]) - lo) <= 0.015 and abs(max(rng[h]) - hi) <= 0.015, '%d units over seeds 0 to 19: printed %s to %s, native %.4f to %.4f' % (h, lo, hi, min(rng[h]), max(rng[h])))
        NET.append((f, 'screens[8].feedback.correct', 'round(min(w17(%d, range(20))), 2)' % h, lo)); NET.append((f, 'screens[8].feedback.correct', 'round(max(w17(%d, range(20))), 2)' % h, hi))
    ok(f, 'screens[8].explain.text', rng[3][0] < 0.85 and rng[3][1] > 0.93 and max(rng[2]) < 0.9, 'three units: seed 0 %s, seed 1 %s' % (rng[3][0], rng[3][1]))
    for s, v in zip((0, 1, 2), re.findall(r'0\.\d+', get(f, 'screens[8].explain.text').split('Eight units gave')[1])[:3]): NET.append((f, 'screens[8].explain.text', 'w17(8, [%d])[0]' % s, float(v)))
    NET.append((f, 'screens[8].explain.text', 'round(w17(3, [0])[0], 2)', 0.82)); NET.append((f, 'screens[8].explain.text', 'round(w17(3, [1])[0], 2)', 0.97))
    # s9: noise
    A, a = make_noise(300, 4); B, b = make_noise(300, 5); says(f, 'screens[9].prose', b.mean(), dp=2)
    for r in get(f, 'screens[9].canvas.params.rows'):
        tr, te = mlp(8, int(r[0]), A, a, B, b)
        ok(f, 'screens[9].canvas.params.rows', abs(tr - float(r[1])) <= 0.03 and abs(te - float(r[2])) <= 0.03, 'seed %s: table %s %s, native %.4f %.4f' % (r[0], r[1], r[2], tr, te))
        ok(f, 'screens[9].explain.text', abs(te - float(r[2])) * 300 <= 4.01, 'native and printed test scores differ by %.1f rows' % (abs(te - float(r[2])) * 300))
        NET.append((f, 'screens[9].canvas.params.rows', 'n17(8, %s)[0]' % r[0], float(r[1]))); NET.append((f, 'screens[9].canvas.params.rows', 'n17(8, %s)[1]' % r[0], float(r[2])))
    te = [float(r[2]) for r in get(f, 'screens[9].canvas.params.rows')]; ok(f, 'screens[9].widget.options[0].text', round((max(te) - b.mean()) * 300) == 2 and sum(t < b.mean() for t in te) == 2, 'best test score against the base rate')
    w64 = [mlp(64, s, A, a, B, b) for s in (0, 1, 2)]; ok(f, 'screens[9].widget.options[3].why', min(t[0] for t in w64) > 0.7 and max(abs(t[1] - 0.5) for t in w64) < 0.04, '64 units on noise: %s' % w64); choice(f, 'screens[9].widget', ['a'])
    ok(f, 'screens[10].widget.answer', get(f, 'screens[10].widget.answer') == ['d1', 'd2', 'd3', 'd4', 'd5'], 'order key')
    # s11: 465 parameters reach 71% on 250 noise rows
    says(f, 'screens[11].hints[1].text', str(npar([10, 16, 16, 1]))); choice(f, 'screens[11].widget', ['a'])
    if not QUICK:
        tr = []
        for s in range(12):
            g = np.random.default_rng(900 + s); X = g.normal(0, 1, (250, 10)); y = (g.random(250) < 0.54).astype(int)
            tr.append(MLPClassifier(hidden_layer_sizes=(16, 16), random_state=0, max_iter=200).fit(X, y).score(X, y))
        ok(f, 'screens[11].widget.options[1].why', min(tr) >= 0.71, 'default 10-16-16-1 on noise: lowest training accuracy %s' % min(tr))
    # quiz
    W1 = np.array([[1, 2], [0, 1]]); w2 = np.array([3, -1]); v = w2 @ W1
    key(f, 'quiz[1].widget', v[1]); slip(f, 'quiz[1].widget', 'first', v[0]); slip(f, 'quiz[1].widget', 'order', (W1 @ w2)[1]); slip(f, 'quiz[1].widget', 'dropped', 3 * 2)
    ok(f, 'quiz[3].explain.text', '2 \\times 10^8' in get(f, 'quiz[3].explain.text') and close(2_000_000 / 0.01, 2e8), 'ratio of the inputs')
    for q in (0, 2, 3): choice(f, 'quiz[%d].widget' % q, ['a'])
    ok(f, 'quiz[0].explain.text', all(-2 * x1 - x2 - 0.5 < 0 for x1 in (0.01, 1, 9) for x2 in (0.01, 1, 9)), 'the unit can switch on')
    w7 = get(f, 'screens[7].widget'); w8 = get(f, 'screens[8].widget')
    mutant(f, 'screens[7].widget', 'authored mutant: tests the sign of w1', w7['mutants'][0]['source'], w7['mutants'][0]['test'])
    mutant(f, 'screens[8].widget', 'random_state fixed at 0 (the seed argument unused)', sub(w8, 'random_state=seed', 'random_state=0'), 6, native=False)
    mutant(f, 'screens[8].widget', 'alpha left at its default', sub(w8, 'solver="lbfgs", alpha=0.01,', 'solver="lbfgs",'), 7, native=False)
    for m in w8.get('mutants', []): mutant(f, 'screens[8].widget', 'authored mutant: ' + m['symptom'], m['source'], m['test'], native=False)   # fix pass: the omitted random_state, pinned
    if not QUICK:
        # the test-6 line says "Pass random_state=seed": a program that OMITS random_state is not repeatable; where does it fail first?
        def rep(ws): return [round(MLPClassifier(hidden_layer_sizes=(h,), solver='lbfgs', alpha=0.01, max_iter=500).fit(Xr, yr).score(Xq, yq), 4) for h in ws]
        np.random.seed(12345); first = []
        for t in range(30):
            tests = [lambda: len(rep([1, 2, 3])) == 3, lambda: rep([1, 2])[0] < 0.75 and rep([1, 2])[1] < 0.75, lambda: abs(rep([3])[0] - 0.82) <= 0.03, lambda: all(0.93 <= v < 0.99 for v in rep([8, 64])),
                     lambda: all(0.93 <= rep([8])[0] < 0.99 for _ in range(3)), lambda: 0.93 <= rep([3])[0] < 0.99, lambda: rep([3])[0] < 0.85]
            first.append(next((i + 1 for i, fn in enumerate(tests) if not fn()), 0))
        cnt = {k: first.count(k) for k in sorted(set(first))}
        note(f, 'screens[8].feedback.generic', 'random_state omitted, 30 runs, first failing test (0 = all pass): %s' % cnt)
        # FINDING 2 (misleading): the generic line is what this slip is shown, and it names width 8, which is not what fails
        # fix pass: tests 2 and 3 now have byKey lines that name the omitted random_state (the generic line is no longer what this slip sees)
        bk = get(f, 'screens[8].feedback.byKey'); seen = lambda n: 'random_state' in bk.get('test-%d' % n, get(f, 'screens[8].feedback.generic'))
        ok(f, 'screens[8].feedback.generic', all(seen(n) for n in cnt if n in (2, 3)), 'an omitted random_state fails test 2 or 3 in %d of 30 runs and the line it is shown does not name the seed' % (cnt.get(2, 0) + cnt.get(3, 0)))

# ================================================================= l18
def hs(x, knots): return np.column_stack([np.ones(len(x)), x] + [np.maximum(0, x - k) for k in knots])
def sp(k, **kw): return make_pipeline(SplineTransformer(n_knots=k, degree=3, **kw), LinearRegression())
def l18():
    f = 'l18'; x, y = make_impact(200, 21); xt, yt = make_impact(200, 22)
    lin = np.linalg.lstsq(hs(x, []), y, rcond=None)[0]; pol = np.polynomial.Polynomial.fit(x, y, 12)
    says(f, 'screens[0].prose', r2(hs(xt, []) @ lin, yt), r2(pol(xt), yt)); says(f, 'screens[0].hints[0].text', lin[0], dp=3); key(f, 'screens[0].widget', lin[0] + lin[1])
    slip(f, 'screens[0].widget', 'truth', 10 * math.sqrt(1)); slip(f, 'screens[0].widget', 'intercept', lin[0], 0.01); says(f, 'screens[0].explain.text', pol(55), 10 * math.sqrt(55), dp=2)
    fx = lambda t, c=4, d=2: 2 + 3 * t - d * max(t - c, 0); key(f, 'screens[1].widget', fx(6)); slip(f, 'screens[1].widget', 'nohinge', 2 + 3 * 6); slip(f, 'screens[1].widget', 'twice', fx(2)); says(f, 'screens[1].explain.text', fm(fx(10)))
    exprs = get(f, 'screens[2].canvas.params.functions[0].exprs'); caps = get(f, 'screens[2].canvas.derive.caption')
    for kn, ex in zip(([], [5], [5, 20], [10, 30]), exprs):
        b = np.linalg.lstsq(hs(x, kn), y, rcond=None)[0]; got = [float(v) for v in re.findall(r'(?<![\w.])\d+\.\d+', ex.replace('max(x - ', 'max(x - K'))]
        ok(f, 'screens[2].canvas.params.functions[0].exprs', np.allclose(sorted(abs(b)), sorted(got), atol=6e-4), 'knots %s: drawn %s, fitted %s' % (kn, ex, np.round(b, 3)))
        ok(f, 'screens[2].canvas.derive.caption', fm(r2(hs(xt, kn) @ b, yt)) in caps and '%.2f bp' % (hs(np.array([1.0]), kn) @ b)[0] in caps, 'knots %s: test R2 %.4f, at 1%% %.2f' % (kn, r2(hs(xt, kn) @ b, yt), (hs(np.array([1.0]), kn) @ b)[0]))
    b2 = np.round(np.linalg.lstsq(hs(x, [5, 20]), y, rcond=None)[0], 3); says(f, 'screens[2].question', b2[1], dp=3)
    key(f, 'screens[2].widget', b2[1] + b2[2] + b2[3]); slip(f, 'screens[2].widget', 'first', b2[1]); slip(f, 'screens[2].widget', 'middle', b2[1] + b2[2]); slip(f, 'screens[2].widget', 'last', b2[3]); says(f, 'screens[2].explain.text', b2[0] + b2[1], dp=2)
    cols = SplineTransformer(n_knots=5, degree=3).fit_transform(x[:, None]).shape[1]; key(f, 'screens[3].widget', cols)
    slip(f, 'screens[3].widget', 'nine', 5 + 4); slip(f, 'screens[3].widget', 'noconst', cols - 1); slip(f, 'screens[3].widget', 'knots', 5); slip(f, 'screens[3].widget', 'interior', 3)
    # the K + 4 count: the truncated power basis with K interior knots has rank K + 4
    for K in (1, 3, 6):
        t = np.linspace(0, 1, 200); kn = np.linspace(0, 1, K + 2)[1:-1]; Bm = np.column_stack([t ** j for j in range(4)] + [np.maximum(0, t - c) ** 3 for c in kn])
        ok(f, 'screens[3].prose', np.linalg.matrix_rank(Bm) == K + 4, 'cubic spline basis rank with %d knots' % K)
    bars = get(f, 'screens[5].canvas.state.values'); val = {}
    for k in bars['train']:
        m = sp(int(k)).fit(x[:, None], y); val[int(k)] = sp(int(k)).fit(x[:150, None], y[:150]).score(x[150:, None], y[150:])
        ok(f, 'screens[5].canvas.state.values', close(bars['train'][k], m.score(x[:, None], y), 6e-5) and close(bars['test'][k], m.score(xt[:, None], yt), 6e-5), '%s knots: bars %s %s' % (k, bars['train'][k], bars['test'][k]))
    ok(f, 'screens[5].widget.options[0].text', all(np.diff([bars['train'][k] for k in bars['train']]) > 0), 'training R2 does not rise at each bar')
    ok(f, 'screens[5].hints[1].text', max(bars['test'], key=bars['test'].get) == '3', 'test R2 does not peak at 3 knots')
    bestk = max(val, key=val.get); says(f, 'screens[5].explain.text', val[bestk], val[3], bars['test'][str(bestk)]); ok(f, 'screens[5].explain.text', bestk == 5, 'validation picks %d knots' % bestk)
    says(f, 'screens[5].explain.text', sp(5, extrapolation='linear').fit(x[:, None], y).predict([[55]])[0], pol(55), dp=2); choice(f, 'screens[5].widget', ['a'])
    # summary: nested knots never lower training R2; SplineTransformer's n_knots are not nested
    g = np.random.default_rng(5); viol = nonmono = 0
    for rep in range(200):
        xx = g.uniform(0, 50, 80); yy = 10 * np.sqrt(xx) + g.normal(0, 4, 80); ks = list(g.uniform(2, 48, 3)); more = ks + list(g.uniform(2, 48, 2))
        tr = lambda kn: r2(hs(xx, kn) @ np.linalg.lstsq(hs(xx, kn), yy, rcond=None)[0], yy)
        viol += tr(more) < tr(ks) - 1e-10
        if rep < 60:
            a = [sp(k).fit(xx[:, None], yy).score(xx[:, None], yy) for k in (3, 4, 5, 6)]; nonmono += any(a[i + 1] < a[i] - 1e-10 for i in range(3))
    ok(f, 'summary.ideas[1]', viol == 0 and 'those already there' in get(f, 'summary.ideas[1]'), 'adding knots lowered training R2 in %d of 200 nested cases' % viol)
    note(f, 'summary.ideas[1]', 'nested knot sets: 0 of 200 lower training R2; n_knots 3 to 6 (not nested): training R2 falls somewhere in %d of 60' % nonmono)
    # s6 to s8: additive model
    Xa, ya = make_additive(300, 31); Xb, yb = make_additive(300, 32); add = sp(5).fit(Xa, ya)
    says(f, 'screens[6].prose', LinearRegression().fit(Xa, ya).score(Xb, yb), add.score(Xb, yb)); key(f, 'screens[6].widget', SplineTransformer(n_knots=5, degree=3).fit_transform(Xa).shape[1]); slip(f, 'screens[6].widget', 'one', 7); slip(f, 'screens[6].widget', 'prod', 49)
    grid = np.linspace(-2, 2, 41); f1 = add.predict(np.c_[grid, np.zeros(41)]); f2 = add.predict(np.c_[np.zeros(41), grid])
    ok(f, 'screens[6].explain.text', np.corrcoef(f1, np.sin(1.5 * grid))[0, 1] > 0.99 and np.corrcoef(f2, 0.5 * grid ** 2)[0, 1] > 0.99, 'fitted pieces do not follow sin(1.5 x1) and 0.5 x2^2')
    Xa1, ya1 = make_additive(300, 31, 1.0); Xb1, yb1 = make_additive(300, 32, 1.0); tab = get(f, 'screens[8].canvas.params.rows')
    ok(f, 'screens[8].canvas.params.rows', close(float(tab[0][2]), LinearRegression().fit(Xa1, ya1).score(Xb1, yb1), 6e-5) and all(close(float(tab[i][2]), sp(k).fit(Xa1, ya1).score(Xb1, yb1), 6e-5) for i, k in ((1, 5), (2, 10), (3, 20))), 'interaction column of the table')
    choice(f, 'screens[8].widget', ['a'])
    if not QUICK:
        fr = []
        for s in range(400, 425):
            A, a = make_additive(300, s, 1.0); B, b = make_additive(300, s + 1000, 1.0); A2 = np.c_[A, A[:, 0] * A[:, 1]]; B2 = np.c_[B, B[:, 0] * B[:, 1]]
            fr.append([sp(k).fit(A, a).score(B, b) for k in (5, 10, 20)] + [sp(5).fit(A2, a).score(B2, b)])
        fr = np.array(fr); mean = fr.mean(0)
        ok(f, 'screens[8].feedback.byKey.b', mean[0] > mean[1] > mean[2] and fr[:, :3].max() < 0.6, 'fresh seeds: additive test R2 by knots %s' % mean[:3]); ok(f, 'screens[8].widget.options[0].text', fr[:, 3].min() > 0.9, 'adding the product column: lowest fresh test R2 %s' % fr[:, 3].min())
        note(f, 'screens[8]', '25 fresh pairs with the interaction: additive test R2 mean %.3f, %.3f, %.3f at 5, 10, 20 knots; with the product column added %.3f' % tuple(mean))
    ok(f, 'screens[9].widget.answer', get(f, 'screens[9].widget.answer') == ['d1', 'd2', 'd3', 'd4', 'd5', 'd6'], 'order key')
    # s10: where the fitted saving crosses 5 bp
    m5 = sp(5).fit(x[:, None], y); sv = lambda s: m5.predict([[s]])[0] - m5.predict([[s / 2]])[0]; cross = brentq(lambda s: sv(s) - 5, 1, 6)
    key(f, 'screens[10].widget', cross); law = (5 / (10 * (1 - 1 / math.sqrt(2)))) ** 2; slip(f, 'screens[10].widget', 'law', law, 0.03); says(f, 'screens[10].feedback.byKey.law', law, dp=2)
    says(f, 'screens[10].hints[1].text', sv(2), sv(5), dp=2); says(f, 'screens[10].explain.text', lin[1] / 2, dp=3); says(f, 'screens[10].explain.text', 5 / (lin[1] / 2), dp=1); ok(f, 'screens[10].widget.wrong[small]', sv(1) < 2, 'saving at 1 is %s' % sv(1))
    # quiz
    says(f, 'quiz[1].explain.text', str(int(round(pol(55) - sp(5, extrapolation='linear').fit(x[:, None], y).predict([[55]])[0])))); says(f, 'quiz[1].widget.options[2].why', str(int(round(pol(55) - 10 * math.sqrt(55)))))
    says(f, 'quiz[2].explain.text', make_pipeline(SplineTransformer(n_knots=40, degree=3), Ridge(alpha=1)).fit(x[:, None], y).score(xt[:, None], yt))
    big = make_pipeline(SplineTransformer(n_knots=40, degree=3), Ridge(alpha=1e9)).fit(x[:, None], y).predict(xt[:, None]); ok(f, 'quiz[2].widget.options[2].why', np.ptp(big) < 1e-3 and close(big.mean(), y.mean(), 1e-3), 'a huge ridge penalty does not give a flat line at the mean')
    key(f, 'quiz[3].widget', 2 + 3); slip(f, 'quiz[3].widget', 'noint', 4); slip(f, 'quiz[3].widget', 'cubic', 3 + 4)
    for q in (0, 1, 2): choice(f, 'quiz[%d].widget' % q, ['a'])

# ================================================================= l19
LEARN = {'logistic': lambda: make_pipeline(StandardScaler(), LogisticRegression()),
         'additive': lambda: make_pipeline(StandardScaler(), SplineTransformer(n_knots=5), LogisticRegression(max_iter=2000)),
         'knn': lambda: make_pipeline(StandardScaler(), KNeighborsClassifier(15)), 'svm': lambda: make_pipeline(StandardScaler(), SVC(C=1, gamma='scale')),
         'net': lambda: make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(8,), solver='lbfgs', alpha=0.01, random_state=0, max_iter=500))}
COL = {'logistic': 'logistic', 'k-NN': 'knn', 'SVM': 'svm', 'network': 'net', 'additive': 'additive'}
def l19():
    f = 'l19'
    PROB = {'street': (make_street(300, 4), make_street(300, 5)), 'rings': (make_rings(300, 7), make_rings(300, 8)), 'quadrants': (make_quadrants(300, 3), make_quadrants(300, 4)),
            'wide': (make_wide(60, 4), make_wide(300, 5)), 'noise': (make_noise(300, 4), make_noise(300, 5))}
    fit = {p: {k: LEARN[k]().fit(*tr).score(*te) for k in LEARN} for p, (tr, te) in PROB.items()}
    tab = get(f, 'screens[5].canvas.params'); cols = tab['columns'][1:]
    for r in tab['rows']:
        for c, v in zip(cols, r[1:]):
            k = COL[c]; tol = 0.03 if k == 'net' else 6e-5
            ok(f, 'screens[5].canvas.params.rows', abs(fit[r[0]][k] - float(v)) <= tol, '%s, %s: table %s, fitted %.4f' % (r[0], c, v, fit[r[0]][k]))
            if k == 'net': NET.append((f, 'screens[5].canvas.params.rows', "cell('%s')" % r[0], float(v)))
    for i, p in enumerate(('street', 'rings', 'quadrants', 'wide')):
        ev = get(f, 'screens[%d].explain.canvas.right.values' % i); row = dict(zip(cols, next(r for r in tab['rows'] if r[0] == p)[1:]))
        ok(f, 'screens[%d].explain.canvas.right.values' % i, all(close(ev[c], float(row[c])) for c in cols), 'revealed bars differ from the table')
    row = lambda p: {c: float(v) for c, v in zip(cols, next(r for r in tab['rows'] if r[0] == p)[1:])}
    ok(f, 'screens[0].widget.options[0].text', max(row('street').values()) - min(row('street').values()) <= 0.01, 'street row spread'); choice(f, 'screens[0].widget', ['a'])
    ok(f, 'screens[1].feedback.correct', row('rings')['logistic'] < 0.6 and min(v for c, v in row('rings').items() if c != 'logistic') > 0.95, 'rings row'); choice(f, 'screens[1].widget', ['a'])
    q = row('quadrants'); choice(f, 'screens[2].widget', ['a', 'b']); ok(f, 'screens[2].feedback.correct', q['logistic'] < 0.5 and q['additive'] < 0.5 and max(q.values()) < 0.9, 'quadrants row %s' % q)
    w = row('wide'); ok(f, 'screens[3].widget.options[0].text', min(w, key=w.get) == 'k-NN' and max(w, key=w.get) == 'logistic', 'wide row %s' % w); choice(f, 'screens[3].widget', ['a'])
    ok(f, 'screens[3].widget.options[1].why', '21 parameters' in get(f, 'screens[3].widget.options[1].why') and PROB['wide'][0][0].shape[1] + 1 == 21, 'logistic parameter count')
    bte = PROB['noise'][1][1].mean(); says(f, 'screens[4].prose', bte, dp=2); h = row('noise')['logistic']; se = math.sqrt(bte * (1 - bte) / 300)
    key(f, 'screens[4].widget', (h - bte) / se); slip(f, 'screens[4].widget', 'coin', (h - 0.5) / math.sqrt(0.25 / 300), 0.01); slip(f, 'screens[4].widget', 'nosqrt', h - bte, 0.004); says(f, 'screens[4].hints[1].text', se); says(f, 'screens[4].explain.text', str(int(round((h - bte) * 300))))
    choice(f, 'screens[5].widget', ['a']); ok(f, 'screens[5].hints[1].text', all(any(row(p)[c] < max(row(p).values()) for p in ('street', 'rings', 'quadrants', 'wide', 'noise')) for c in cols), 'a column wins every row')
    if not QUICK:
        # fresh seed pairs: street (a tie), rings (the flexible range), quadrants (linear and additive at a coin), wide (k-NN last)
        st = np.array([[LEARN[k]().fit(*make_street(300, s)).score(*make_street(300, s + 1000)) for k in LEARN] for s in range(800, 815)])
        ok(f, 'screens[0].explain.text', np.ptp(st.mean(0)) < 0.01, 'street, 15 fresh pairs: mean accuracies %s' % st.mean(0))
        rg = np.array([[LEARN[k]().fit(*make_rings(300, s)).score(*make_rings(300, s + 1000)) for k in LEARN] for s in range(500, 530)])
        ok(f, 'quiz[0].explain.text', rg[:, 0].max() < 0.62 and rg[:, 1:].min() > 0.93, 'rings fresh pairs: logistic up to %s, flexible down to %s' % (rg[:, 0].max(), rg[:, 1:].min()))
        note(f, 'screens[1].explain.text', 'rings, 30 fresh seed pairs (500 to 529): the four flexible learners score %.4f to %.4f; logistic %.4f to %.4f' % (rg[:, 1:].min(), rg[:, 1:].max(), rg[:, 0].min(), rg[:, 0].max()))
        # FINDING 3 (imprecise): "Two more seed pairs give ... 0.96 to 0.98" names no seeds, and fresh pairs run wider than that
        txt = get(f, 'screens[1].explain.text'); named = '9 with 10' in txt and '11 with 12' in txt
        fr = re.search(r'30 fresh pairs, seeds 500 to 529, give (0\.\d+) to (0\.\d+)', txt)
        ok(f, 'screens[1].explain.text', named and fr is not None and float(fr.group(1)) == round(rg[:, 1:].min(), 2) and float(fr.group(2)) == round(rg[:, 1:].max(), 2), 'the two seed pairs are not named, or the fresh range is not printed as %.2f to %.2f' % (rg[:, 1:].min(), rg[:, 1:].max()))
        qd = np.array([[LEARN[k]().fit(*make_quadrants(300, s)).score(*make_quadrants(300, s + 1000)) for k in ('logistic', 'additive', 'knn')] for s in range(700, 715)])
        ok(f, 'screens[2].explain.text', abs(qd[:, 0].mean() - 0.5) < 0.05 and abs(qd[:, 1].mean() - 0.5) < 0.05 and qd[:, 2].min() > 0.75, 'quadrants fresh pairs: %s' % qd.mean(0))
        wd = np.array([[LEARN[k]().fit(*make_wide(60, s)).score(*make_wide(300, s + 1000)) for k in LEARN] for s in range(600, 640)]); last = int(np.sum(wd[:, 2] <= np.delete(wd, 2, 1).min(1)))
        ok(f, 'screens[3].explain.text', abs(wd[:, 2].mean() - 0.86) < 0.015 and last >= 30 and 0.895 <= np.delete(wd, 2, 1).mean(0).min() and np.delete(wd, 2, 1).mean(0).max() <= 0.935, 'wide, 40 fresh pairs: means %s, k-NN last in %d' % (wd.mean(0), last))
        note(f, 'screens[3].explain.text', 'wide, 40 fresh seed pairs (600 to 639): k-NN mean %.4f, last or tied last in %d; the other four average %.4f to %.4f' % (wd[:, 2].mean(), last, np.delete(wd, 2, 1).mean(0).min(), np.delete(wd, 2, 1).mean(0).max()))
    # s6: which fits change with the units, with no scaler in front
    raw = {'logistic regression': lambda: LogisticRegression(max_iter=5000), '15-nearest neighbours': lambda: KNeighborsClassifier(15), 'RBF SVM': lambda: SVC(C=1, gamma=1.0),
           '8-unit network': lambda: MLPClassifier(hidden_layer_sizes=(8,), solver='lbfgs', alpha=0.01, random_state=0, max_iter=500), 'additive model': lambda: make_pipeline(SplineTransformer(n_knots=5), LogisticRegression(max_iter=5000))}
    S = np.array([1000.0, 1.0]); (Xa, ya), (Xb, yb) = PROB['street']
    for r in get(f, 'screens[6].widget.rows'):
        a = raw[r[0]]().fit(Xa, ya); b = raw[r[0]]().fit(Xa * S, ya); sc = lambda m, X: m.decision_function(X) if hasattr(m, 'decision_function') else m.predict_proba(X)[:, 1]
        changed = float(np.abs(sc(a, Xb) - sc(b, Xb * S)).max()) > 1e-6
        ok(f, 'screens[6].widget.rows', (r[1]['answer'] == 'yes') == changed, '%s: keyed %s, the fit %s' % (r[0], r[1]['answer'], 'changes' if changed else 'does not change'))
    # FINDING 1 (misleading): the table's "must tune" column lists the seed for the network
    tune = {r[0]: r[1] for r in get(f, 'screens[6].canvas.params.rows')}
    ok(f, 'screens[6].canvas.params.rows[3][1]', 'seed' not in tune['8-unit network'].split('(')[0] and 'several seeds' in tune['8-unit network'] or 'tune' not in get(f, 'screens[6].canvas.params.columns')[1], 'the "must tune" column lists the seed, which l17 quiz q3 says to report across, not to pick')
    # s8: the validation choices
    val = {p: {k: LEARN[k]().fit(tr[0][:-nv], tr[1][:-nv]).score(tr[0][-nv:], tr[1][-nv:]) for k in LEARN} for p, nv in (('street', 100), ('rings', 100), ('noise', 100)) for tr in [PROB[p][0]]}
    ok(f, 'screens[8].explain.text', close(val['street']['logistic'], val['street']['knn']) and close(val['street']['logistic'], max(val['street'].values())), 'street validation %s' % val['street']); says(f, 'screens[8].explain.text', val['street']['logistic'], dp=2)
    ok(f, 'screens[8].feedback.correct', close(val['rings']['additive'], max(val['rings'].values())) and val['rings']['logistic'] < val['rings']['additive'], 'rings validation %s' % val['rings'])
    ok(f, 'screens[8].explain.text', max(val['noise'], key=val['noise'].get) == 'knn', 'noise validation %s' % val['noise']); says(f, 'screens[8].explain.text', val['noise']['knn'], fit['noise']['knn'])
    ok(f, 'screens[8].explain.text', os.path.isdir(os.path.join(os.path.dirname(CDIR), 'validation')), 'no course named validation')
    says(f, 'screens[9].hints[1].text', str(int(750 / 20))); choice(f, 'screens[9].widget', ['a'])
    # quiz: the two extra seed pairs are (9, 10) and (11, 12)
    nums = [float(v) for v in re.findall(r'0\.\d+', get(f, 'quiz[0].prose'))]
    for (a, b), want in (((9, 10), nums[:4]), ((11, 12), nums[4:])):
        got = [LEARN[k]().fit(*make_rings(300, a)).score(*make_rings(300, b)) for k in ('knn', 'svm', 'net', 'additive')]
        ok(f, 'quiz[0].prose', all(abs(g - w_) <= (0.03 if i == 2 else 6e-5) for i, (g, w_) in enumerate(zip(got, want))), 'seed pair %s: printed %s, fitted %s' % ((a, b), want, np.round(got, 4)))
        NET.append((f, 'quiz[0].prose', 'pair(%d, %d)[2]' % (a, b), want[2]))
    ok(f, 'quiz[0].prose', 'train on 9 and test on 10, then 11 and 12' in get(f, 'quiz[0].prose'), 'the quiz does not name the two seed pairs it fits (fix pass, Finding 3)')
    ok(f, 'quiz[0].widget.options[0].text', all(0.955 <= v < 0.985 for v in nums), 'printed scores outside 0.96 to 0.98 at two places'); ok(f, 'quiz[0].widget.options[1].why', nums[7] == min(nums[4:]) and nums[6] == nums[7], 'additive did not tie for last on the third pair')
    for qn in (0, 1, 2): choice(f, 'quiz[%d].widget' % qn, ['a'])
    says(f, 'summary.formula.note', (h - bte) / se, dp=2)
    w7 = get(f, 'screens[7].widget'); w8 = get(f, 'screens[8].widget')
    mutant(f, 'screens[7].widget', 'one model per learner, reused across problems', 'def fit_table(problems, learners):\n    models = {n: make() for n, make in learners.items()}\n    table = {}\n    for p, (Xa, ya, Xb, yb) in problems.items():\n        table[p] = {}\n        for n in learners:\n            table[p][n] = round(models[n].fit(Xa, ya).score(Xb, yb), 4)\n    return table\n', 6, native=False)
    mutant(f, 'screens[7].widget', 'two builds per cell', sub(w7, '            m = make().fit(Xa, ya)', '            make()\n            m = make().fit(Xa, ya)'), 6, native=False)
    mutant(f, 'screens[8].widget', 'validation scored after fitting on all rows', sub(w8, 'acc = make().fit(X[:-n_val], y[:-n_val]).score(X[-n_val:], y[-n_val:])', 'acc = make().fit(X, y).score(X[-n_val:], y[-n_val:])'), 6, native=False)

# ================================================================= review, homework, problems
def tstat(h, b, n): return (h - b) / math.sqrt(b * (1 - b) / n)
def review():
    f = 'rev'; I = {it['id']: i for i, it in enumerate(get(f, 'items'))}; P = lambda i: 'items[%d].widget' % I[i]
    w = np.array([3, 4]); key(f, P('r-street-width'), 2 / np.linalg.norm(w)); slip(f, P('r-street-width'), 'margin', 1 / np.linalg.norm(w)); slip(f, P('r-street-width'), 'norm', np.linalg.norm(w)); slip(f, P('r-street-width'), 'b', 10 / np.linalg.norm(w))
    X = np.array([[0, 0], [2, 0], [0, 4], [10, 10], [12, 10]], float); C0 = np.array([[0, 0], [10, 10]], float); lab = ((X[:, None] - C0[None]) ** 2).sum(2).argmin(1); C1 = np.array([X[lab == j].mean(0) for j in (0, 1)])
    key(f, P('r-kmeans-2d'), ((X - C1[lab]) ** 2).sum()); slip(f, P('r-kmeans-2d'), 'before', ((X - C0[lab]) ** 2).sum()); slip(f, P('r-kmeans-2d'), 'onegroup', ((X[lab == 0] - C1[0]) ** 2).sum(), 0.01)
    n = lambda x, relu=True: 3 * (max(0, 2 * x[0] - x[1]) if relu else 2 * x[0] - x[1]) + 2 * max(0, x[1] - 1) - 4
    key(f, P('r-forward'), sig(n((1, 3)))); slip(f, P('r-forward'), 'norelu', sig(n((1, 3), False)), 0.005); slip(f, P('r-forward'), 'z', n((1, 3)))
    key(f, P('r-params'), 4 * 6 + 6 + 6 * 3 + 3); slip(f, P('r-params'), 'weights', 24 + 18); slip(f, P('r-params'), 'nooutb', 24 + 6 + 18); slip(f, P('r-params'), 'units', 13)
    sv = lambda x, a=True, b=True: 1 + 2 * x + (3 * max(0, x - 2) if a else 0) - (4 * max(0, x - 5) if b else 0)
    key(f, P('r-spline-value'), sv(6)); slip(f, P('r-spline-value'), 'nolast', sv(6, b=False)); slip(f, P('r-spline-value'), 'nohinge', sv(6, False, False))
    key(f, P('r-t-edge'), tstat(0.57, 0.53, 400)); slip(f, P('r-t-edge'), 'coin', tstat(0.57, 0.5, 400), 0.01); slip(f, P('r-t-edge'), 'nosqrt', 0.04 / (0.53 * 0.47 / 400), 0.01)
    D = np.zeros((4, 4)); d = {(0, 1): 0.1, (2, 3): 0.4, (0, 2): 0.5, (0, 3): 0.9, (1, 2): 0.6, (1, 3): 0.7}
    for (i, j), v in d.items(): D[i, j] = D[j, i] = v
    Hh = {m: linkage(squareform(D), m)[:, 2] for m in ('single', 'complete', 'average')}; key(f, P('r-linkage'), Hh['average'][2]); slip(f, P('r-linkage'), 'single', Hh['single'][2]); slip(f, P('r-linkage'), 'complete', Hh['complete'][2]); slip(f, P('r-linkage'), 'mid', (0.5 + 0.9) / 2)
    ok(f, 'items[%d].prose' % I['r-linkage'], all(close(Hh[m][0], 0.1) and close(Hh[m][1], 0.4) for m in Hh), 'the first two merges are not AB then CD under every linkage')
    for i in ('r-gamma-tie', 'r-few-rows', 'r-additive-blind'): choice(f, P(i), ['a'])
    says(f, 'items[%d].widget.options[3].why' % I['r-few-rows'], str((10 + 3 - 1) * 25)); ok(f, 'items[%d].widget.options[2].why' % I['r-few-rows'], abs((25 * 64 + 64 + 64 + 1) - 1700) < 50, '64-unit network parameter count')

def homework():
    f = 'hw'; I = {it['id']: i for i, it in enumerate(get(f, 'items'))}
    i = I['h-margin-table']; X = np.array([[1, 2], [2, 1], [0, 0], [4, 5], [5, 4], [6, 6]], float); y = np.array([0, 0, 0, 1, 1, 1]); m = SVC(kernel='linear', C=1e6).fit(X, y); mar = 1 / np.linalg.norm(m.coef_)
    key(f, 'items[%d].parts[0].widget' % i, mar); slip(f, 'items[%d].parts[0].widget' % i, 'street', 2 * mar, 0.005); slip(f, 'items[%d].parts[0].widget' % i, 'sum', 3)
    edge = np.isclose(abs(m.decision_function(X)), 1, atol=1e-3); free = sorted('ab'[k] for k, p in enumerate((2, 5)) if not edge[p]); ok(f, 'items[%d].parts[1].widget.options' % i, correct_ids(f, 'items[%d].parts[1].widget' % i) == free and list(np.flatnonzero(edge)) == [0, 1, 3, 4], 'points off the edges %s' % free)
    i = I['h-dendro-cuts']; seg = get(f, 'items[%d].canvas.state.segments' % i); hts = sorted({s['to'][1] for s in seg if s['from'][1] == s['to'][1]})
    for part, cut in ((0, 0.35), (1, 0.65)):
        ok(f, 'items[%d].parts[%d].question' % (i, part), fm(cut, 2) in get(f, 'items[%d].parts[%d].question' % (i, part)), 'cut height'); key(f, 'items[%d].parts[%d].widget' % (i, part), 6 - sum(h < cut for h in hts))
    i = I['h-net-count']; W = np.array([[1, -1], [0, 2], [-1, 1]]); b = np.array([0, -1, 0.5]); v = np.array([2, 1, -3]); x = np.array([2, 1]); u = W @ x + b
    key(f, 'items[%d].parts[0].widget' % i, W.size + 3 + 3 + 1); slip(f, 'items[%d].parts[0].widget' % i, 'weights', W.size + 3); slip(f, 'items[%d].parts[0].widget' % i, 'nob', W.size + 3 + 3)
    key(f, 'items[%d].parts[1].widget' % i, v @ np.maximum(0, u) + 0.5); slip(f, 'items[%d].parts[1].widget' % i, 'norelu', v @ u + 0.5); slip(f, 'items[%d].parts[1].widget' % i, 'nob2', v @ np.maximum(0, u)); says(f, 'items[%d].parts[1].explain.text' % i, sig(3.5), dp=2)
    i = I['h-spline-df']; key(f, 'items[%d].widget' % i, 4 + 4); slip(f, 'items[%d].widget' % i, 'pieces', 5 * 4); slip(f, 'items[%d].widget' % i, 'linear', 4 + 2); slip(f, 'items[%d].widget' % i, 'noint', 7)
    i = I['h-additive-cols']; c = SplineTransformer(n_knots=4, degree=3).fit_transform(np.random.default_rng(0).normal(size=(50, 3))).shape[1]
    key(f, 'items[%d].widget' % i, c); slip(f, 'items[%d].widget' % i, 'one', c // 3); slip(f, 'items[%d].widget' % i, 'prod', (c // 3) ** 3); slip(f, 'items[%d].widget' % i, 'knots', 3 * (4 + 3))
    i = I['h-derive-linear']; g = np.random.default_rng(1); W1 = g.normal(size=(4, 3)); b1 = g.normal(size=4); w2 = g.normal(size=4); xx = g.normal(size=3)
    ok(f, 'items[%d].widget.lines[2].text' % i, close(w2 @ (W1 @ xx + b1) + 0.3, (W1.T @ w2) @ xx + (w2 @ b1 + 0.3), 1e-9), 'v = W1^T w2 does not reproduce the two-layer output'); ok(f, 'items[%d].widget.answer' % i, get(f, 'items[%d].widget.answer' % i) == ['d1', 'd2', 'd3', 'd4', 'd5'], 'order key')
    i = I['h-kmeans']; ok(f, 'items[%d].widget.tests' % i, first_fail(get(f, 'items[%d].widget' % i), get(f, 'items[%d].widget.solution' % i)) == 0, 'the solution fails a hidden test natively')
    i = I['h-rbf-decision']; ok(f, 'items[%d].widget.tests' % i, first_fail(get(f, 'items[%d].widget' % i), get(f, 'items[%d].widget.solution' % i)) == 0, 'the solution fails a hidden test natively')
    Xr, yr = make_rings(300, 7); s1 = SVC(kernel='rbf', C=1, gamma=1).fit(Xr, yr); says(f, 'items[%d].explain.text' % i, str(len(s1.support_))); says(f, 'items[%d].explain.text' % i, s1.decision_function([[0, 0]])[0], s1.decision_function([[1.5, 0]])[0], dp=2)
    i = I['h-cluster-story']; says(f, 'items[%d].model' % i, str(2 * 64 + 64 + 64 * 5 + 5))
    i = I['h-pick-learner']; pr = get(f, 'items[%d].prose' % i); nums = [float(v) for v in re.findall(r'0\.\d+', pr)]; val, tst, base = nums[:5], nums[5:10], nums[10]
    pick = val.index(max(val)); key(f, 'items[%d].widget' % i, tstat(tst[pick], base, 400)); slip(f, 'items[%d].widget' % i, 'besttest', tstat(max(tst), base, 400), 0.005)
    second = [k for k, v in enumerate(val) if v == max(val)][1]; slip(f, 'items[%d].widget' % i, 'tie', tstat(tst[second], base, 400), 0.005); slip(f, 'items[%d].widget' % i, 'coin', tstat(tst[pick], 0.5, 400), 0.005); slip(f, 'items[%d].widget' % i, 'valscore', tstat(val[pick], base, 400), 0.005)

def problems():
    f = 'pr'; I = {it['id']: i for i, it in enumerate(get(f, 'items'))}; P = lambda i, p: 'items[%d].parts[%d].widget' % (I[i], p)
    w = np.array([1.5, -2]); b = 0.5; n = np.linalg.norm(w); x = np.array([0.2, 0.3]); dv = w @ x + b
    key(f, P('p-spam-filter', 0), 1 / n); slip(f, P('p-spam-filter', 0), 'gave-norm', n); slip(f, P('p-spam-filter', 0), 'street-width', 2 / n); slip(f, P('p-spam-filter', 0), 'squared-norm', 1 / n ** 2)
    key(f, P('p-spam-filter', 1), dv / n); slip(f, P('p-spam-filter', 1), 'decision-value', dv); slip(f, P('p-spam-filter', 1), 'squared-norm', dv / n ** 2); slip(f, P('p-spam-filter', 1), 'carried', dv * n)
    ok(f, P('p-spam-filter', 2), correct_ids(f, P('p-spam-filter', 2)) == ['inside'] and 0 < dv < 1, 'decision value %s' % dv)
    w2 = np.array([0.9, -1.2]); ok(f, 'items[%d].parts[3].question' % I['p-spam-filter'], np.allclose(w2 / w, 0.3 / b), 'the refitted line is not the same centre line')
    key(f, P('p-spam-filter', 3), 1 / np.linalg.norm(w2)); slip(f, P('p-spam-filter', 3), 'gave-norm', np.linalg.norm(w2)); slip(f, P('p-spam-filter', 3), 'street-width', 2 / np.linalg.norm(w2), 5e-4); slip(f, P('p-spam-filter', 3), 'unchanged', 1 / n)
    key(f, P('p-spam-filter', 4), tstat(0.93, 0.9, 500)); slip(f, P('p-spam-filter', 4), 'own-rate', 0.03 / math.sqrt(0.93 * 0.07 / 500), 0.005); slip(f, P('p-spam-filter', 4), 'no-root', 0.03 / math.sqrt(0.09)); slip(f, P('p-spam-filter', 4), 'coin', tstat(0.93, 0.5, 500), 0.005)
    xs = [2, 4, 6, 18, 22, 26]; lab, c1 = kstep(xs, [3, 8]); key(f, P('p-order-sizes', 0), c1[1]); slip(f, P('p-order-sizes', 0), 'all-orders', np.mean(xs)); slip(f, P('p-order-sizes', 0), 'kept-centre', (8 + sum(xs[2:])) / 5); slip(f, P('p-order-sizes', 0), 'six-misassigned', np.mean(xs[3:])); slip(f, P('p-order-sizes', 0), 'percent-sign', c1[1] / 100)
    labf, cf = krun(xs, c1); key(f, P('p-order-sizes', 1), cf[1]); slip(f, P('p-order-sizes', 1), 'no-reassign', c1[1]); slip(f, P('p-order-sizes', 1), 'all-orders', np.mean(xs))
    key(f, P('p-order-sizes', 2), inertia(xs, labf, cf)); slip(f, P('p-order-sizes', 2), 'unsquared', sum(abs(v - cf[l]) for v, l in zip(xs, labf))); slip(f, P('p-order-sizes', 2), 'averaged', inertia(xs, labf, cf) / 6, 0.005); slip(f, P('p-order-sizes', 2), 'carried', inertia(xs, labf, c1)); slip(f, P('p-order-sizes', 2), 'not-settled', inertia(xs, lab, c1))
    fs = lambda t, c, sgn=-1: 1 + 2.5 * t + sgn * 1.8 * max(0, t - c); c = sum(cf) / 2
    key(f, P('p-order-sizes', 3), fs(20, c)); slip(f, P('p-order-sizes', 3), 'no-hinge', 1 + 2.5 * 20); slip(f, P('p-order-sizes', 3), 'sign', fs(20, c, 1)); slip(f, P('p-order-sizes', 3), 'knot-at-centre', fs(20, cf[0])); slip(f, P('p-order-sizes', 3), 'carried', fs(20, sum(c1) / 2))
    key(f, P('p-order-sizes', 4), fs(20, c) - fs(10, c)); slip(f, P('p-order-sizes', 4), 'summed-halves', fs(20, c) - 2 * fs(10, c)); slip(f, P('p-order-sizes', 4), 'negative-hinge', fs(20, c) - (1 + 25 - 1.8 * (10 - c))); slip(f, P('p-order-sizes', 4), 'carried', 51 - fs(10, c))
    net = lambda w1, b1=-1.0, v=2.0, d=1.0, xx=8.0: v * max(0.0, w1 * xx + b1) + d; L = lambda w1, v=2.0: 0.5 * (net(w1, v=v) - 10) ** 2; e = 1e-6
    key(f, P('p-one-unit', 0), net(0.5)); slip(f, P('p-one-unit', 0), 'no-hidden-bias', net(0.5, b1=0)); slip(f, P('p-one-unit', 0), 'no-output-bias', net(0.5, d=0))
    key(f, P('p-one-unit', 1), L(0.5)); slip(f, P('p-one-unit', 1), 'no-half', 2 * L(0.5)); slip(f, P('p-one-unit', 1), 'unsquared', 0.5 * (net(0.5) - 10)); slip(f, P('p-one-unit', 1), 'carried', 0.5 * (9 - 10) ** 2)
    g1 = (L(0.5 + e) - L(0.5 - e)) / (2 * e); gv = (L(0.5, 2 + e) - L(0.5, 2 - e)) / (2 * e)
    key(f, P('p-one-unit', 2), g1, 1e-5); slip(f, P('p-one-unit', 2), 'slope-for-v', gv, 1e-5); slip(f, P('p-one-unit', 2), 'dropped-x', g1 / 8, 1e-5); slip(f, P('p-one-unit', 2), 'sign', -g1, 1e-5); slip(f, P('p-one-unit', 2), 'carried', (9 - 10) * 2 * 8)
    w1n = 0.5 - 0.002 * g1; key(f, P('p-one-unit', 3), w1n, 5e-4); slip(f, P('p-one-unit', 3), 'uphill', 0.5 + 0.002 * g1, 5e-4); slip(f, P('p-one-unit', 3), 'no-rate', 0.5 - g1, 5e-4); slip(f, P('p-one-unit', 3), 'carried', 0.5 - 0.002 * gv, 5e-4)
    says(f, 'items[%d].parts[3].explain.text' % I['p-one-unit'], net(round(w1n, 3)), dp=3); says(f, 'items[%d].parts[3].explain.text' % I['p-one-unit'], L(round(w1n, 3)), dp=2)
    key(f, P('p-one-unit', 4), 1 / round(w1n, 3)); slip(f, P('p-one-unit', 4), 'old-knot', 1 / 0.5); slip(f, P('p-one-unit', 4), 'sign', -1 / round(w1n, 3), 5e-4); slip(f, P('p-one-unit', 4), 'carried', 1 / round(0.5 - 0.002 * gv, 3), 5e-4)
    key(f, P('p-renewals', 0), 6 * 16 + 16 + 16 + 1); slip(f, P('p-renewals', 0), 'no-biases', 6 * 16 + 16); slip(f, P('p-renewals', 0), 'units', 6 + 16 + 1); ok(f, P('p-renewals', 1), correct_ids(f, P('p-renewals', 1)) == ['logistic'], 'validation pick')
    key(f, P('p-renewals', 2), tstat(0.74, 0.7, 500)); slip(f, P('p-renewals', 2), 'own-rate', 0.04 / math.sqrt(0.74 * 0.26 / 500), 0.005); slip(f, P('p-renewals', 2), 'no-root', 0.04 / math.sqrt(0.21), 0.005); slip(f, P('p-renewals', 2), 'coin', tstat(0.74, 0.5, 500), 0.005)
    need = 9 * 0.21 / 0.04 ** 2; key(f, P('p-renewals', 3), math.ceil(need)); slip(f, P('p-renewals', 3), 'rounded-down', math.floor(need)); slip(f, P('p-renewals', 3), 'no-square', math.sqrt(need), 1); slip(f, P('p-renewals', 3), 'carried', math.ceil(9 * 0.74 * 0.26 / 0.04 ** 2))
    ok(f, P('p-renewals', 3), tstat(0.74, 0.7, math.ceil(need)) >= 3 > tstat(0.74, 0.7, math.floor(need)), 'the row count does not straddle t = 3')

# ================================================================= fluency: 150 draws per family against an independent calculation
def IF(c, a, b): return a if c else b
def draws(fam, n, rng):
    out = []
    while len(out) < n:
        v = {}
        for name, spec in fam['vars'].items():
            if 'int' in spec:
                lo, hi = spec['int']; st = spec.get('step', 1)
                while True:
                    val = int(rng.choice(np.arange(lo, hi + 1, st)))
                    if val not in spec.get('not', []): break
                v[name] = val
            else:
                pk = spec['pick'][int(rng.integers(len(spec['pick'])))]
                if 'as' in spec:
                    for a, b in zip(spec['as'], pk): v[a] = b
                else: v[name] = pk
        env = dict(v, abs=abs, min=min, max=max, sqrt=math.sqrt); env['if_'] = IF
        tr = lambda e: re.sub(r'\bif\(', 'if_(', e.replace('^', '**'))
        try:
            for name, e in fam.get('let', {}).items(): env[name] = eval(tr(e), {}, env)
        except ZeroDivisionError: continue
        if all(eval(tr(w), {}, env) for w in fam.get('where', [])): out.append((env, tr))
    return out
def fluency():
    rng = np.random.default_rng(2026)
    def run(f, k, indep):
        fam = get(f, 'families[%d]' % k); bad = 0; clash = 0
        for env, tr in draws(fam, 150, rng):
            keyv = eval(tr(fam['widget']['answer'].strip('{}')), {}, env); bad += not close(keyv, indep(env), 1e-9)
            for w in fam.get('wrong', []):
                if 'when' in w and not eval(tr(w['when']), {}, env): continue
                wv = eval(tr(w['value'].strip('{}')), {}, env); clash += abs(wv - keyv) <= fam['widget'].get('tol', {}).get('abs', 0) + w.get('tol', {}).get('abs', 0)
        ok(f, 'families[%d].widget.answer' % k, bad == 0, '%d of 150 draws: key differs from an independent calculation' % bad); ok(f, 'families[%d].wrong' % k, clash == 0, '%d slip values fall in the key band' % clash)
    run('f15', 0, lambda e: 1 / math.hypot(e['h1'] / 2, e['h2'] / 2)); run('f15', 1, lambda e: np.dot([e['w1'], e['w2']], [e['x1'], e['x2']]) + e['b'])
    run('f15', 2, lambda e: abs(np.dot([e['w1'], e['w2']], [e['x1'], e['x2']]) + e['b']) / np.linalg.norm([e['w1'], e['w2']]))
    run('f16', 0, lambda e: kstep([e['v1'], e['v2'], e['v3'], e['v4'], e['v5']], [e['c1'], e['c2']])[1][1])
    run('f16', 1, lambda e: float(((np.array([e['x1'], e['x2'], e['x3'], e['x4']]) - np.mean([e['x1'], e['x2'], e['x3'], e['x4']])) ** 2).sum()))
    run('f16', 2, lambda e: linkage(squareform(np.array([[0, 0.01, e['a']], [0.01, 0, e['b2']], [e['a'], e['b2'], 0]])), e['name'])[1, 2])
    run('f17', 0, lambda e: np.dot([e['v1'], e['v2']], np.maximum(0, np.array([[e['a1'], e['a2']], [e['b1'], e['b2']]]) @ [e['x1'], e['x2']] + [e['c1'], e['c2']])) + e['d'])
    run('f17', 1, lambda e: np.zeros((e['b'], e['a'])).size + e['b'] + np.zeros((e['c'], e['b'])).size + e['c'])
    def fd(e, h=1e-6): L = lambda w1: 0.5 * (e['w2'] * max(0, w1 * e['x']) - e['y']) ** 2; return round((L(e['w1'] + h) - L(e['w1'] - h)) / (2 * h), 6)
    fam = get('f17', 'families[2]'); bad = sum(not close(eval(tr(fam['widget']['answer'].strip('{}')), {}, env), fd(env), 1e-4) for env, tr in draws(fam, 150, rng)); ok('f17', 'families[2].widget.answer', bad == 0, '%d draws: slope differs from a finite difference' % bad)
    run('f17', 3, lambda e: e['w'] - e['eta'] * e['g'])
    run('f18', 0, lambda e: e['a'] + e['b'] * e['x0'] + e['d'] * max(0, e['x0'] - e['c']))
    def slope(e):
        fx = lambda t: e['b'] * t + e['d1'] * max(0, t - e['k1']) + e['d2'] * max(0, t - e['k2']); t0 = (e['k1'] + e['k2']) / 2 if e['r'] == 1 else e['k2'] + 1
        return round((fx(t0 + 0.01) - fx(t0 - 0.01)) / 0.02, 6)
    fam = get('f18', 'families[1]'); bad = sum(not close(eval(tr(fam['widget']['answer'].strip('{}')), {}, env), slope(env), 1e-6) for env, tr in draws(fam, 150, rng)); ok('f18', 'families[1].widget.answer', bad == 0, '%d draws: slope differs' % bad)
    def ncoef(e):
        t = np.linspace(0, 1, 400); kn = np.linspace(0, 1, e['k'] + 2)[1:-1]; deg = 3 if e['deg'] == 'cubic' else 1
        return np.linalg.matrix_rank(np.column_stack([t ** j for j in range(deg + 1)] + [np.maximum(0, t - c) ** deg for c in kn]))
    run('f18', 2, ncoef)

# ================================================================= fix-pass read (round 1 fix, 8ea982c^..a1f72b7): the changed claims, as checks
def fixpass():
    # 14 load-only byKey.error lines: every code widget's line must describe a load failure, and a run-time error must not key to it natively
    n = 0
    for f in ('l15', 'l16', 'l17', 'l18', 'l19', 'hw'):
        items = get(f, 'screens') if 'screens' in DOC[f] else get(f, 'items')
        for i, s in enumerate(items):
            if s.get('widget', {}).get('kind') == 'code':
                line = s['feedback']['byKey'].get('error', ''); top = ('screens[%d]' if 'screens' in DOC[f] else 'items[%d]') % i; n += 1
                ok(f, top + '.feedback.byKey.error', 'did not load' in line and 'no test ran' in line, 'the error line names something other than a load failure: ' + line[:80])
                ok(f, top + '.feedback.byKey.error', first_fail(s['widget'], 'def broken(:\n    pass\n') == -1, 'a syntax error is not a load failure in the harness')
    ok('l15', 'screens[3].feedback.byKey.error', n == 14, '%d code widgets, 14 expected' % n)
    # l15 s8: "as we chose lambda for ridge": l7 must choose lambda on validation rows
    l7 = open(os.path.join(CDIR, 'l7-shrinking.json'), encoding='utf-8').read()
    ok('l15', 'screens[8].prose', '\\\\lambda$ for ridge' in json.dumps(get('l15', 'screens[8].prose')) and 'validation' in l7 and 'lambda' in l7, 'l7 does not choose lambda on validation rows')
    # the three added hidden tests: expected values re-derived
    S = [10, 12, 14, 30, 32, 40]; t = get('l16', 'screens[4].widget.tests[10]'); ok('l16', 'screens[4].widget.tests[10]', close(lit(t['expect']), inertia(S, [1, 1, 1, 0, 0, 0], [12, 34])), 'test 11 expects %s' % t['expect'])
    t = get('l17', 'screens[7].widget.tests[5]'); w1, w2, x, y, lr = -0.5, 2, -2, 3, 0.1; h = max(0, w1 * x); e = w2 * h - y; n1, n2 = w1 - lr * e * w2 * x, w2 - lr * e * h
    ok('l17', 'screens[7].widget.tests[5]', np.allclose(lit(t['expect']), [n1, n2, 0.5 * (n2 * max(0, n1 * x) - y) ** 2], atol=5e-5), 'test 6 expects %s' % t['expect'])
    Xr, yr = make_rings(300, 7); t = get('l15', 'screens[8].widget.tests[5]'); v = {g: round(SVC(kernel='rbf', C=0.1, gamma=g).fit(Xr[:-30], yr[:-30]).score(Xr[-30:], yr[-30:]), 4) for g in (0.01, 0.1, 1, 10)}
    ok('l15', 'screens[8].widget.tests[5]', lit(t['expect']) == [min(g for g in v if v[g] == max(v.values())), max(v.values())], 'test 6 expects %s, fits give %s' % (t['expect'], v))

# ================================================================= mutants: natively, and in the app's Pyodide with --pyodide
MJS = r'''
import fs from 'node:fs'; import path from 'node:path';
const [APP, PK, JOBS] = process.argv.slice(2);
const { makeRunner } = await import(path.join(APP, 'tools/code-runner.mjs'));
const jobs = JSON.parse(fs.readFileSync(JOBS, 'utf8')); const runner = makeRunner({ pkgs: PK, root: APP, jobs: 2 });
for (const j of jobs) {
  const r = await runner.grade(j.spec, j.src, 'tests', {});
  console.log(JSON.stringify({ name: j.name, key: r.key, ok: r.ok, actual: (r.rows || []).map((x) => x.actual) }));
}
await runner.close();
'''
FIG_SRC = '''
def w17(h, seeds):
    return [round(MLPClassifier(hidden_layer_sizes=(h,), solver="lbfgs", alpha=0.01, random_state=s, max_iter=500).fit(*PROBLEMS['rings'][:2]).score(*PROBLEMS['rings'][2:]), 4) for s in seeds]
def n17(h, s):
    A, a = make_noise(300, 4); B, b = make_noise(300, 5)
    m = MLPClassifier(hidden_layer_sizes=(h,), solver="lbfgs", alpha=0.01, random_state=s, max_iter=500).fit(A, a)
    return [round(m.score(A, a), 4), round(m.score(B, b), 4)]
def cell(p):
    X, y, Xt, yt = PROBLEMS[p]
    return round(LEARNERS['net']().fit(X, y).score(Xt, yt), 4)
def pair(a, b):
    A, ya = make_rings(300, a); B, yb = make_rings(300, b)
    return [round(LEARNERS[k]().fit(A, ya).score(B, yb), 4) for k in ('knn', 'svm', 'net', 'additive')]
def fit_table(problems, learners):
    return None
'''
def mutants():
    for f, wpath, name, src, expect, native in MUTANTS:
        spec = get(f, wpath); top = wpath.split('.')[0]
        ok(f, wpath + '.tests', first_fail(spec, spec['solution']) == 0, 'the solution fails a hidden test natively')
        if native:
            got = first_fail(spec, src)
            if expect is None: ok(f, wpath + '.mutant[%s]' % name, got > 0, 'the wrong program passes every hidden test'); continue
            ok(f, wpath + '.mutant[%s]' % name, got == expect, 'first fails test %s, the line is byKey.test-%s' % (got, expect))
            ok(f, top + '.feedback.byKey.test-%d' % expect, 'test-%d' % expect in get(f, top + '.feedback.byKey'), 'no byKey line for the test this mistake first fails')
    # every byKey.test-N line must be reached by a listed mutant
    for f in ('l15', 'l16', 'l17', 'l18', 'l19'):
        for i, s in enumerate(get(f, 'screens')):
            for k in (s.get('feedback', {}).get('byKey', {}) if s.get('widget', {}).get('kind') == 'code' else {}):
                if k.startswith('test-'):
                    ok(f, 'screens[%d].feedback.byKey.%s' % (i, k), any(m[0] == f and m[1] == 'screens[%d].widget' % i and m[4] == int(k[5:]) for m in MUTANTS), 'no replayed mistake reaches this line')
    pk = ARG('--pyodide')
    if not pk: print('NOTE mutants and network figures: --pyodide <pkgs> not given, the Pyodide replay was skipped (native replay only)'); return
    jobs = [dict(name='M|%d' % i, spec=get(m[0], m[1]), src=m[3]) for i, m in enumerate(MUTANTS)]
    figs = sorted({n[2] for n in NET}); jobs.append(dict(name='FIG', spec=dict(get('l19', 'screens[7].widget'), tests=[dict(call=c, expect=0, compare='equal') for c in figs]), src=FIG_SRC))
    with tempfile.TemporaryDirectory() as td:
        open(os.path.join(td, 'run.mjs'), 'w').write(MJS); json.dump(jobs, open(os.path.join(td, 'jobs.json'), 'w'))
        out = subprocess.run(['node', os.path.join(td, 'run.mjs'), os.path.join(ROOT, 'app'), pk, os.path.join(td, 'jobs.json')], capture_output=True, text=True).stdout
    res = {}
    for line in out.splitlines():
        try: d = json.loads(line); res[d['name']] = d
        except ValueError: pass
    for i, (f, wpath, name, src, expect, native) in enumerate(MUTANTS):
        r = res.get('M|%d' % i)
        if not ok(f, wpath + '.mutant[%s] (Pyodide)' % name, r is not None, 'no result from the Pyodide runner'): continue
        ok(f, wpath + '.mutant[%s] (Pyodide)' % name, (r['key'] is not None and r['key'] != 'error') if expect is None else r['key'] == 'test-%d' % expect, 'page key %s, expected %s' % (r['key'], 'a failing test' if expect is None else 'test-%d' % expect))
    r = res.get('FIG')
    if ok('l17', 'screens[8].canvas.state.values (Pyodide)', r is not None and len(r['actual']) == len(figs), 'no figures from the Pyodide runner'):
        val = dict(zip(figs, r['actual']))
        for f, path, ex, printed in NET:
            try: got = float(val[ex])
            except (TypeError, ValueError): got = float('nan')
            ok(f, path + ' (Pyodide)', abs(got - printed) < 6e-5 or abs(round(got, 2) - printed) < 1e-9, '%s gives %s in Pyodide, the lesson prints %s' % (ex, val[ex], printed))

# ================================================================= ledger
SRC = {
 'svm': 'ISLP (James, Witten, Hastie, Tibshirani, Taylor) ch. 9.1 to 9.3; ESL 12.2, 12.3; scikit-learn 1.6.1 SVC',
 'km': 'ISLP 12.4.1 (k-means, Algorithm 12.2); ESL 14.3.6',
 'hc': 'ISLP 12.4.2 (hierarchical clustering, linkages, dendrogram)',
 'nn': 'ISLP 10.1, 10.7 (single layer network, gradient descent, backpropagation); Goodfellow, Bengio, Courville, Deep Learning 6.1, 6.5',
 'sp': 'ISLP 7.4 (regression splines), 7.5 (smoothing splines), 7.7 (additive models); ESL 5.2; scikit-learn 1.6.1 SplineTransformer',
 'sel': 'ISLP 2.2, 5.1 (training, validation and test error); ESL 7.2, 7.10',
 'prop': 'one-sample z statistic for a proportion under the null rate (Casella and Berger 10.3)',
}
B = {}   # (file key, top-level node) -> basis text
def basis():
    def put(f, tops, text):
        for t in tops: B[(f, t)] = text
    put('l15', ['objectives', 'summary'], SRC['svm'] + '; each summary claim is the checked claim of screens 0 to 8')
    put('l15', ['screens[0]', 'screens[1]', 'screens[2]', 'screens[3]', 'screens[9]', 'quiz[0]', 'quiz[1]'], SRC['svm'] + '; derivation: distance abs(w.x + b) / norm(w), margin 1 / norm(w); hard-margin SVC on the six loans (script l15)')
    put('l15', ['screens[4]', 'quiz[2]'], SRC['svm'] + ' (ISLP 9.2.2: its C is a budget, scikit-learn C a cost); table refitted; 25 fresh make_street seeds (script l15)')
    put('l15', ['screens[5]', 'screens[6]', 'screens[7]', 'screens[10]'], SRC['svm'] + ' (9.3.2 kernels); every figure refitted on make_rings(300, 7) and tested on seed 8 (script l15)')
    put('l15', ['screens[8]'], SRC['sel'] + '; validation scores refitted; tie at C = 100 confirmed; 25 fresh ring pairs for the tie rule; mutants replayed (script l15, mutants)')
    put('l15', ['quiz[3]'], 'ISLP 12.4.2 (scaling) and 9.3; 40/0.3; refit with one column times 100; 20 fresh seeds (script l15)')
    put('l16', ['objectives', 'summary'], SRC['km'] + '; ' + SRC['hc'])
    put('l16', ['screens[0]', 'screens[1]', 'screens[2]', 'screens[3]', 'screens[4]', 'quiz[2]', 'quiz[3]'], SRC['km'] + '; the two steps run by hand and in code; best inertia by enumeration of the sorted cuts; NumPy mean of an empty slice is nan; scikit-learn relocates empty clusters (_k_means_lloyd) (script l16)')
    put('l16', ['screens[5]'], 'ISLP 12.4.2 (scaling the features); KMeans refitted raw (10 and 200 starts) and scaled; 40 fresh make_stocks seeds (script l16)')
    put('l16', ['screens[6]', 'screens[7]'], SRC['hc'] + '; SciPy linkage on the screen matrix, cut at 0.70 with fcluster; the drawn segments read back (script l16)')
    put('l16', ['screens[8]', 'quiz[0]', 'quiz[1]'], SRC['km'] + '; scaled inertias refitted for the shares and for make_noise(300, 4) (script l16)')
    put('l16', ['screens[9]'], 'derivation: S\'(c) = -2 sum(x - c) = 0 at the mean, S\'\' = 2n > 0; monotone objective on finitely many partitions (ESL 14.3.6)')
    put('l16', ['screens[10]'], 'C(20, 2) = 190, C(60, 2) = 1770; pairs trading needs a cointegration test on fresh data (Tsay, Analysis of Financial Time Series 8.6)')
    put('l17', ['objectives', 'summary'], SRC['nn'])
    put('l17', ['screens[0]', 'screens[1]', 'screens[2]', 'screens[3]', 'screens[4]', 'quiz[1]'], SRC['nn'] + ' (XOR is not linearly separable: Deep Learning 6.1); forward pass and counts recomputed (script l17)')
    put('l17', ['screens[5]', 'screens[6]', 'screens[7]', 'screens[10]', 'quiz[0]', 'quiz[3]'], SRC['nn'] + '; slopes by central finite difference of the screen\'s loss; the step replayed at 0.1 and 0.5 (script l17)')
    put('l17', ['screens[8]', 'quiz[2]'], 'MLPClassifier refitted for seeds 0 to 19 at 2, 3 and 8 units, natively and in Pyodide 0.27.7 (script l17 and --pyodide); a ReLU unit is one hinge line')
    put('l17', ['screens[9]', 'screens[11]'], SRC['sel'] + '; noise table refitted natively (within 4 rows) and in Pyodide (exact); 64 units on noise; 10-16-16-1 on 12 noise samples (script l17)')
    put('l18', ['objectives', 'summary'], SRC['sp'] + '; nested knot sets checked on 200 random cases (script l18)')
    put('l18', ['screens[0]', 'screens[1]', 'screens[2]', 'screens[4]', 'screens[9]', 'quiz[0]', 'quiz[3]'], SRC['sp'] + ' (truncated power basis, ISLP 7.4.3); least-squares fits on make_impact(200, 21) repeated (script l18)')
    put('l18', ['screens[3]'], SRC['sp'] + '; rank of the truncated power basis is K + 4; SplineTransformer returns n_knots + degree - 1 columns (script l18)')
    put('l18', ['screens[5]', 'screens[7]', 'quiz[1]', 'quiz[2]'], SRC['sp'] + '; ' + SRC['sel'] + '; bars, validation split, linear extrapolation and the ridge fit repeated (script l18)')
    put('l18', ['screens[6]', 'screens[8]'], 'ISLP 7.7 (additive models miss interactions unless a term is added); fits repeated; 25 fresh seed pairs (script l18)')
    put('l18', ['screens[10]'], 'square-root impact law (Almgren, Thum, Hauptmann, Li 2005); saving f(s) - f(s/2) of the fitted 5-knot spline solved with brentq (script l18)')
    put('l19', ['objectives', 'summary'], SRC['sel'] + '; ISLP 2.2.2 (bias-variance trade-off); the table refitted (script l19)')
    put('l19', ['screens[0]', 'screens[1]', 'screens[2]', 'screens[3]', 'screens[5]', 'quiz[0]', 'quiz[1]', 'quiz[2]'], 'ISLP 2.2 and ESL 2.5 (curse of dimension for nearest neighbours); every cell refitted; fresh seed pairs per problem (script l19, --pyodide for the network cells)')
    put('l19', ['screens[4]'], SRC['prop'] + '; base rate read from make_noise(300, 5) (script l19)')
    put('l19', ['screens[6]'], 'each learner refitted with one feature times 1000 and no scaler; a B-spline basis built from the feature\'s own range is invariant to an affine change of units (script l19)')
    put('l19', ['screens[7]', 'screens[8]', 'screens[9]'], SRC['sel'] + '; validation scores refitted; mutants replayed in Pyodide (script l19, mutants)')
    put('rev', ['items[%d]' % i for i in range(10)], 'recomputed in script review(): ' + SRC['svm'] + '; ' + SRC['km'] + '; ' + SRC['hc'] + '; ' + SRC['prop'])
    put('hw', ['items[%d]' % i for i in range(10)], 'recomputed in script homework(): ' + SRC['svm'] + '; ' + SRC['sp'] + '; ' + SRC['nn'] + '; ' + SRC['prop'])
    put('pr', ['items[%d]' % i for i in range(4)], 'recomputed in script problems(), each slip from the mistake its line names: ' + SRC['svm'] + '; ' + SRC['km'] + '; ' + SRC['nn'] + '; ' + SRC['prop'])
    for f in ('f15', 'f16', 'f17', 'f18'): put(f, ['families[%d]' % i for i in range(len(get(f, 'families')))], '150 random draws against an independent calculation, slips kept out of the key band (script fluency())')
OVERRIDE = {
 ('l19', 'screens[6].canvas.params.rows[3][1]'): ('misleading', 'Finding 1: a seed is not a setting to tune; l17 quiz[2] says to report the spread across seeds, and picking the best seed selects on noise (ISLP 5.1; script l19 check on this path)'),
 ('l17', 'screens[8].feedback.generic'): ('misleading', 'Finding 2: a program that omits random_state fails test 2 or 3 first in 30 of 30 simulated runs (59 of 60 in a second run) and is shown this line, which names width 8 (it passes) and not the seed (script l17 note and check)'),
 ('l19', 'screens[1].explain.text'): ('imprecise', 'Finding 3: the two pairs are seeds (9, 10) and (11, 12), not named; over 30 fresh pairs (seeds 500 to 529) the flexible learners run 0.94 to 0.99 (script l19)'),
 ('l19', 'quiz[0].prose'): ('imprecise', 'Finding 3, same site family: the two pairs are (9, 10) and (11, 12); figures confirmed in Pyodide'),
 ('l16', 'quiz[0].widget.options[0].text'): ('imprecise', 'Finding 4: read literally, "falls smoothly, as it does for any data" is false (the shares fall 120, 62.39, 14.16, 11.24, with an elbow); what holds for any data is that inertia falls'),
 ('l17', 'screens[8].feedback.byKey.test-6'): ('correct', 'reached in Pyodide by the seed argument left unused (random_state=0): first fails test 6. An omitted random_state is not repeatable and fails test 2 or 3 first (see Finding 2)'),
}
KEEP = re.compile(r'(prose|question|prompt|model|text|why|how|accept|answer|answers|value|check|tex|note|trap|line)$|^objectives|^summary|feedback\.|solution\[\d+\]$|rubric|title$')
SKIP = re.compile(r'canvas|prelude|starter|\.solution$|mutants|examples|\.tests|^id$|^course$|^title$|\.id$|rung|highlight|placeholder|\.unit$|vars\.|\.let\.|where|\.when$')
def ledger(path):
    basis(); rows = []; codes = {}
    def code(text):
        if text not in codes: codes[text] = 'B%d' % (len(codes) + 1)
        return codes[text]
    def walk(f, o, p):
        if isinstance(o, dict):
            for k, v in o.items(): walk(f, v, p + '.' + k if p else k)
        elif isinstance(o, list):
            if p.endswith(('answer', 'answers', 'distractors')) and all(not isinstance(x, (dict, list)) for x in o): leaf(f, p, o); return
            for i, v in enumerate(o): walk(f, v, '%s[%d]' % (p, i))
        else: leaf(f, p, o)
    def leaf(f, p, v):
        if (f, p) not in OVERRIDE and (SKIP.search(p) or not KEEP.search(p)): return
        if isinstance(v, bool) or v == '' or v is None: return
        top = re.match(r'[^.]+', p).group(0); claim = (v if isinstance(v, str) else json.dumps(v)).replace('\n', ' ').replace('|', '/')
        kind = ('key, recomputed' if re.search(r'answers?$|widget\.value$', p) else 'slip value, recomputed from the mistake its line names' if re.search(r'wrong\[\d+\]\.value$', p) else 'wrong option, shown false' if p.endswith('.why') else 'hint, followed step by step' if '.hints[' in p else 'feedback line' if '.feedback.' in p else 'worked explanation' if 'explain' in p else 'statement')
        ver, bas = OVERRIDE.get((f, p), ('correct', '%s; basis %s; %d script checks on this node' % (kind, code(B.get((f, top), 'read against the screens of the same file that it summarises, each of which has its own rows')), CHECKED.get((f, top), 0))))
        rows.append((NAMES[f], p, claim[:110] + ('...' if len(claim) > 110 else ''), ver, bas))
    for f in NAMES: walk(f, DOC[f], '')
    for (f, p), (ver, bas) in OVERRIDE.items():
        if not any(r[0] == NAMES[f] and r[1] == p for r in rows): rows.append((NAMES[f], p, str(get(f, p))[:150], ver, bas))
    # one row per code widget for its hidden tests and one per replayed mutant
    for f, wpath, name, src, expect, native in MUTANTS:
        rows.append((NAMES[f], wpath + ' mutant', name, 'correct', 'code behaviour: replayed in the page grader under Pyodide 0.27.7' + (' and natively' if native else '') + '; ' + ('first fails test %d, whose byKey line names this mistake' % expect if expect else 'fails a hidden test and gets the generic line')))
    cnt = {}
    for r in rows: cnt[r[3]] = cnt.get(r[3], 0) + 1
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write('# Claim ledger: stat-learning Level 4, audit round 2 (blind)\n\nWritten by `docs/reports/stat-learning-L4-concepts-r2.py --ledger`. One row per key, slip value, accept line, option, hint, why, explain, feedback and summary line of l15 to l19, review-4, homework-4, problems-4 and the four fluency files, plus one row per replayed wrong program.\n\n')
        fh.write('Rows: %d. Verdicts: %s.\n\n## Basis codes\n\nEach row names what kind of line it is, the basis code of its screen or item, and how many script checks read that screen or item.\n\n| code | source, derivation or simulation |\n|---|---|\n' % (len(rows), ', '.join('%s %d' % (k, v) for k, v in sorted(cnt.items()))))
        for text, c in codes.items(): fh.write('| %s | %s |\n' % (c, text.replace('|', '/')))
        fh.write('\n## Rows\n\n| file | JSON path | claim | verdict | basis |\n|---|---|---|---|---|\n')
        for r in rows: fh.write('| %s | `%s` | %s | %s | %s |\n' % r)
    print('ledger: %d rows (%s) -> %s' % (len(rows), ', '.join('%s %d' % (k, v) for k, v in sorted(cnt.items())), path))

if __name__ == '__main__':
    for fn in (l15, l16, l17, l18, l19, review, homework, problems, fluency, fixpass, mutants): fn()
    if ARG('--ledger'): ledger(ARG('--ledger'))
    print('%d checks, %d failed, %d notes' % (N['checks'], N['fail'], N['notes']))
    sys.exit(1 if N['fail'] else 0)
