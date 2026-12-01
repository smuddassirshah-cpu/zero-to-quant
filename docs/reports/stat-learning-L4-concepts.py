#!/usr/bin/env python3
"""Concept checks for stat-learning L4 (l15 to l19, review-4, homework-4, problems-4), audit round 1 (blind).

Every check loads the content file, pulls the string or value at its JSON path and tests it against a
recomputation, a derivation, a scikit-learn 1.6.1 run or a seeded Monte Carlo run on fresh seeds. One line per
failure, one count line at the end. Exit 0 only when every check passes. A check that fails because the content
is wrong stays failing (it is a finding in docs/reviews/audit-stat-learning-4.md). NOTE lines are measurements
behind `imprecise` and `misleading` findings and test gaps; they do not fail the run.

Code widgets: the module below holds a native copy of the page harness (prelude, learner code, then each hidden
test; an exception inside test N is `test-N`; `error` only when the code does not load) and one list of wrong
programs (mutants) per widget. All of them (95 mutants, 14 solutions) were also run through the page grader itself (Pyodide 0.27.7,
tools/code-runner.mjs): the keys agree with this harness for every one.

Fix pass (round 1): the checks that failed on findings 1, 3, 4 and 5 now also read the corrected text and test it (seeded
network spreads over seeds 0 to 19, nested knot sets, the l7 pointer, load-only `byKey.error` lines reached by a syntax slip),
and the three hidden tests and `mutants` added for finding 10 are checked in the widgets themselves.

Run from the repo root:  python docs/reports/stat-learning-L4-concepts.py [--fast]
Needs NumPy, SciPy and scikit-learn 1.6 (the session venv). About ten minutes (the network mutants dominate); --fast uses fewer fresh seeds.
"""

import json, math, os, re, sys, warnings
warnings.simplefilter('ignore')

def _close(x, y, tol):
    if isinstance(y, bool) or isinstance(x, bool) or isinstance(y, str) or y is None:
        return type(x) == type(y) and x == y if not hasattr(x, 'item') else x.item() == y
    if isinstance(y, dict):
        return isinstance(x, dict) and set(x) == set(y) and all(_close(x[k], y[k], tol) for k in y)
    if isinstance(y, (list, tuple)):
        try: xs = list(x)
        except TypeError: return False
        return len(xs) == len(y) and all(_close(a, b, tol) for a, b in zip(xs, y))
    try:
        if tol: return math.isclose(float(x), float(y), rel_tol=tol.get('rel', 0), abs_tol=tol.get('abs', 0))
        return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-12)
    except (TypeError, ValueError):
        return False

def _equal(x, y):
    if hasattr(x, 'tolist'): x = x.tolist()
    if isinstance(y, list) and isinstance(x, tuple): x = list(x)
    return x == y and (not isinstance(y, bool) or isinstance(x, bool))

def grade(spec, src):
    g = {'__name__': '__zq__'}
    try:
        exec(spec.get('prelude', ''), g)
        exec(src, g)
    except BaseException:
        return 'error'
    for i, t in enumerate(spec['tests']):
        try:
            val = eval(t['call'], g)
            exp = eval(t['expect'], g) if isinstance(t['expect'], str) else t['expect']
            ok = _close(val, exp, t.get('tol')) if t.get('compare', 'isclose') == 'isclose' else _equal(val, exp)
        except BaseException:
            ok = False
        if not ok:
            return 'test-%d' % (i + 1)
    return None

# (file, path to widget) -> list of (mutant name, the mistake, source, expected key or '?' )
M = {}
A = ('l15-widest-street', 'screens[3].widget')
_sp = '''
def support_points(X, y, w, b, tol=1e-6):
    s = np.where(np.asarray(y) == 1, 1, -1)
    v = s * (np.asarray(X, float) @ np.asarray(w, float) + b)
    return [int(i) for i in np.flatnonzero(np.abs(v - 1) <= tol)]
'''
_mw = '''
def margin_width(w, b):
    return 1 / np.linalg.norm(w)
'''
M[A] = [
 ('street', 'returns the whole street 2/||w||', 'import numpy as np\ndef margin_width(w, b):\n    return 2 / np.linalg.norm(w)\n' + _sp),
 ('norm', 'returns ||w||', 'import numpy as np\ndef margin_width(w, b):\n    return np.linalg.norm(w)\n' + _sp),
 ('no-return', 'a function without a return', 'import numpy as np\ndef margin_width(w, b):\n    1 / np.linalg.norm(w)\n' + _sp),
 ('no-sign', 'ignores the class sign (|w.x+b| = 1)', 'import numpy as np' + _mw + '''
def support_points(X, y, w, b, tol=1e-6):
    v = np.abs(np.asarray(X, float) @ np.asarray(w, float) + b)
    return [int(i) for i in np.flatnonzero(np.abs(v - 1) <= tol)]
'''),
 ('no-tol', 'exact equality, ignores tol', 'import numpy as np' + _mw + '''
def support_points(X, y, w, b, tol=1e-6):
    s = np.where(np.asarray(y) == 1, 1, -1)
    v = s * (np.asarray(X, float) @ np.asarray(w, float) + b)
    return [int(i) for i in np.flatnonzero(v == 1)]
'''),
 ('labels-01', 'uses y as 0/1 instead of signs', 'import numpy as np' + _mw + '''
def support_points(X, y, w, b, tol=1e-6):
    v = np.asarray(y) * (np.asarray(X, float) @ np.asarray(w, float) + b)
    return [int(i) for i in np.flatnonzero(np.abs(v - 1) <= tol)]
'''),
 ('inside-too', 'counts every point with s(w.x+b) <= 1 + tol (soft-margin rule)', 'import numpy as np' + _mw + '''
def support_points(X, y, w, b, tol=1e-6):
    s = np.where(np.asarray(y) == 1, 1, -1)
    v = s * (np.asarray(X, float) @ np.asarray(w, float) + b)
    return [int(i) for i in np.flatnonzero(v <= 1 + tol)]
'''),
]
B = ('l15-widest-street', 'screens[6].widget')
_svm = '''from sklearn.svm import SVC
def svm_report(X_train, y_train, X_test, y_test, C, gamma=None):
    if gamma is None:
        m = SVC(kernel="linear", C=C)
    else:
        m = SVC(kernel="rbf", C=C, gamma=gamma)
    m.fit(X_train, y_train)
    return (len(m.support_), round(m.score(X_train, y_train), 4), round(m.score(X_test, y_test), 4))
'''
M[B] = [
 ('always-linear', 'ignores gamma', _svm.replace('SVC(kernel="rbf", C=C, gamma=gamma)', 'SVC(kernel="linear", C=C)')),
 ('no-C', 'does not pass C', _svm.replace(', C=C', '')),
 ('swap', 'returns test then training accuracy', _svm.replace('round(m.score(X_train, y_train), 4), round(m.score(X_test, y_test), 4)', 'round(m.score(X_test, y_test), 4), round(m.score(X_train, y_train), 4)')),
 ('default-rbf', 'default kernel (rbf, gamma scale) when gamma is None', _svm.replace('SVC(kernel="linear", C=C)', 'SVC(C=C)')),
 ('inv-C', 'passes 1/C (ISLR budget reading)', _svm.replace('C=C', 'C=1/C')),
 ('bad-kernel', 'kernel name misspelt: fit raises', _svm.replace('"linear"', '"line"')),
 ('n-per-class', 'returns m.n_support_ (per class array)', _svm.replace('len(m.support_)', 'm.n_support_')),
]
Cc = ('l15-widest-street', 'screens[8].widget')
_pg = '''from sklearn.svm import SVC
def pick_gamma(X, y, C, gammas=(0.01, 0.1, 1, 10), n_val=100):
    Xf, yf, Xv, yv = X[:-n_val], y[:-n_val], X[-n_val:], y[-n_val:]
    best, best_acc = None, -1.0
    for g in sorted(gammas):
        m = SVC(kernel="rbf", C=C, gamma=g).fit(Xf, yf)
        acc = round(m.score(Xv, yv), 4)
        if acc > best_acc:
            best, best_acc = g, acc
    return (best, best_acc)
'''
M[Cc] = [
 ('tie-larger', '>= sends a tie to the larger gamma', _pg.replace('acc > best_acc', 'acc >= best_acc')),
 ('no-sort', 'does not sort the gammas', _pg.replace('sorted(gammas)', 'gammas')),
 ('leak-fit-all', 'fits on all rows, then scores the last n_val (validation rows seen in training)', _pg.replace('.fit(Xf, yf)', '.fit(X, y)')),
 ('train-score', 'scores on the fitting rows', _pg.replace('m.score(Xv, yv)', 'm.score(Xf, yf)')),
 ('first-rows', 'validates on the first n_val rows', _pg.replace('X[:-n_val], y[:-n_val], X[-n_val:], y[-n_val:]', 'X[n_val:], y[n_val:], X[:n_val], y[:n_val]')),
 ('no-C', 'does not pass C', _pg.replace(', C=C', '')),
 ('fixed-100', 'ignores n_val (always 100)', _pg.replace('def pick_gamma(X, y, C, gammas=(0.01, 0.1, 1, 10), n_val=100):', 'def pick_gamma(X, y, C, gammas=(0.01, 0.1, 1, 10), n_val=100):\n    n_val = 100')),
]
D = ('l16-groups-nobody-labelled', 'screens[4].widget')
_km = '''import numpy as np
def kmeans_step(X, centres):
    X = np.asarray(X, float)
    C = np.asarray(centres, float)
    d = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
    labels = d.argmin(axis=1)
    new = C.copy()
    for j in range(len(C)):
        if (labels == j).any():
            new[j] = X[labels == j].mean(axis=0)
    return labels, new
def inertia(X, labels, centres):
    X = np.asarray(X, float)
    C = np.asarray(centres, float)
    return float(((X - C[np.asarray(labels)]) ** 2).sum())
'''
M[D] = [
 ('l1', 'summed absolute gaps instead of squared distance', _km.replace('((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)', 'np.abs(X[:, None, :] - C[None, :, :]).sum(axis=2)')),
 ('first-col', 'distance on the first column only', _km.replace('((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)', '((X[:, None, :] - C[None, :, :]) ** 2)[:, :, 0]')),
 ('no-guard', 'no guard for an empty centre (nan)', _km.replace('        if (labels == j).any():\n            new[j]', '        new[j]')),
 ('tie-high', 'a tie goes to the higher index', _km.replace('labels = d.argmin(axis=1)', 'labels = d.shape[1] - 1 - d[:, ::-1].argmin(axis=1)')),
 ('with-centre', 'averages the old centre in with its rows', _km.replace('X[labels == j].mean(axis=0)', '(X[labels == j].sum(axis=0) + C[j]) / ((labels == j).sum() + 1)')),
 ('inertia-abs', 'inertia adds plain distances', _km.replace('float(((X - C[np.asarray(labels)]) ** 2).sum())', 'float(np.abs(X - C[np.asarray(labels)]).sum())')),
 ('inertia-nearest', 'inertia ignores the labels and uses the nearest centre', _km.replace('float(((X - C[np.asarray(labels)]) ** 2).sum())', 'float(((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2).min(axis=1).sum())')),
 ('inertia-mean', 'inertia is averaged', _km.replace('** 2).sum())', '** 2).sum() / len(X))')),
]
E = ('l16-groups-nobody-labelled', 'screens[8].widget')
_cr = '''import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import linkage
from scipy.spatial.distance import squareform
def cluster_report(X, k):
    Z = StandardScaler().fit_transform(X)
    m = KMeans(k, n_init=10, random_state=0).fit(Z)
    return (round(float(m.inertia_), 2), sorted(np.bincount(m.labels_).tolist()))
def merge_heights(D, method):
    L = linkage(squareform(np.asarray(D, float)), method)
    return [round(float(h), 4) for h in L[:, 2]]
'''
M[E] = [
 ('no-scale', 'clusters the raw columns', _cr.replace('StandardScaler().fit_transform(X)', 'np.asarray(X, float)')),
 ('one-start', 'drops n_init=10 (scikit-learn 1.6 then runs one start)', _cr.replace('n_init=10, ', '')),
 ('unsorted', 'group sizes not sorted', _cr.replace('sorted(np.bincount(m.labels_).tolist())', 'np.bincount(m.labels_).tolist()')),
 ('no-squareform', 'passes the square matrix to linkage', _cr.replace('squareform(np.asarray(D, float))', 'np.asarray(D, float)')),
 ('always-single', 'ignores method', _cr.replace('), method)', "), 'single')")),
]
F = ('l17-a-small-network', 'screens[4].widget')
_fw = '''import numpy as np
def forward(X, W1, b1, W2, b2):
    X = np.asarray(X, float)
    H = np.maximum(0, X @ np.asarray(W1, float).T + np.asarray(b1, float))
    z = H @ np.asarray(W2, float) + b2
    return 1 / (1 + np.exp(-z))
def n_params(sizes):
    return sum(a * b + b for a, b in zip(sizes[:-1], sizes[1:]))
'''
M[F] = [
 ('no-relu', 'no ReLU', _fw.replace('np.maximum(0, X @ np.asarray(W1, float).T + np.asarray(b1, float))', 'X @ np.asarray(W1, float).T + np.asarray(b1, float)')),
 ('no-T', 'W1 not transposed (one column per hidden unit)', _fw.replace('.T + np', ' + np')),
 ('no-b1', 'hidden biases left out', _fw.replace(' + np.asarray(b1, float))', ')')),
 ('z-out', 'returns z', _fw.replace('return 1 / (1 + np.exp(-z))', 'return z')),
 ('weights-only', 'counts weights only', _fw.replace('a * b + b', 'a * b')),
 ('units', 'counts units', _fw.replace('sum(a * b + b for a, b in zip(sizes[:-1], sizes[1:]))', 'sum(sizes)')),
 ('one-hidden', 'count assumes exactly one hidden layer', _fw.replace('sum(a * b + b for a, b in zip(sizes[:-1], sizes[1:]))', 'sizes[0] * sizes[1] + sizes[1] + sizes[1] * sizes[-1] + sizes[-1]')),
]
G = ('l17-a-small-network', 'screens[7].widget')
_gd = '''def gd_step(w1, w2, x, y, lr):
    h = max(0.0, w1 * x)
    err = w2 * h - y
    g2 = err * h
    g1 = err * w2 * (x if w1 * x > 0 else 0.0)
    w1, w2 = w1 - lr * g1, w2 - lr * g2
    loss = 0.5 * (w2 * max(0.0, w1 * x) - y) ** 2
    return (round(w1, 4), round(w2, 4), round(loss, 4))
'''
M[G] = [
 ('sequential', 'moves w2 first, then uses the new w2 in the slope for w1', _gd.replace('    g1 = err * w2 * (x if w1 * x > 0 else 0.0)\n    w1, w2 = w1 - lr * g1, w2 - lr * g2', '    w2 = w2 - lr * g2\n    g1 = err * w2 * (x if w1 * x > 0 else 0.0)\n    w1 = w1 - lr * g1')),
 ('relu-slope-1', 'ReLU slope taken as 1 everywhere', _gd.replace('(x if w1 * x > 0 else 0.0)', 'x')),
 ('loss-before', 'returns the loss before the step', _gd.replace('    loss = 0.5 * (w2 * max(0.0, w1 * x) - y) ** 2', '    loss = 0.5 * err ** 2')),
 ('uphill', 'steps with the slope', _gd.replace('w1 - lr * g1, w2 - lr * g2', 'w1 + lr * g1, w2 + lr * g2')),
 ('no-w2', 'drops w2 from the slope for w1', _gd.replace('err * w2 * (x', 'err * (x')),
 ('guard-on-w1', 'tests w1 > 0 instead of w1 * x > 0 (wrong for negative x)', _gd.replace('x if w1 * x > 0 else 0.0', 'x if w1 > 0 else 0.0').replace('max(0.0, w1 * x)', '(w1 * x if w1 > 0 else 0.0)')),
 ('no-max', 'no ReLU in the forward pass', _gd.replace('max(0.0, w1 * x)', '(w1 * x)')),
]
H = ('l17-a-small-network', 'screens[8].widget')
_ml = '''from sklearn.neural_network import MLPClassifier
def mlp_width_report(widths, seed):
    out = []
    for h in widths:
        m = MLPClassifier(hidden_layer_sizes=(h,), solver="lbfgs", alpha=0.01, random_state=seed, max_iter=500)
        m.fit(Xr_tr, yr_tr)
        out.append(round(m.score(Xr_te, yr_te), 4))
    return out
'''
M[H] = [
 ('seed-0', 'random_state fixed at 0', _ml.replace('random_state=seed', 'random_state=0')),
 ('no-alpha', 'alpha left at its default', _ml.replace(' alpha=0.01,', '')),
 ('adam', 'solver left at its default', _ml.replace(' solver="lbfgs",', '')),
 ('iter-200', 'max_iter left at its default', _ml.replace(', max_iter=500', '')),
 ('train', 'scores the training rows', _ml.replace('m.score(Xr_te, yr_te)', 'm.score(Xr_tr, yr_tr)')),
 ('int-width', 'hidden_layer_sizes=h, not a tuple', _ml.replace('(h,)', 'h')),
]
I = ('l18-bending-the-line', 'screens[4].widget')
_hf = '''import numpy as np
def hinge_features(x, knots):
    x = np.asarray(x, float)
    return np.column_stack([x] + [np.maximum(0, x - c) for c in knots])
def fit_linear_spline(x, y, knots):
    H = hinge_features(x, knots)
    A = np.column_stack([np.ones(len(H)), H])
    coef, *_ = np.linalg.lstsq(A, np.asarray(y, float), rcond=None)
    return coef
'''
M[I] = [
 ('put-hinge', 'max(0, c - x): the hinge on the wrong side', _hf.replace('np.maximum(0, x - c)', 'np.maximum(0, c - x)')),
 ('no-x', 'leaves out the x column', _hf.replace('[x] + [', '[') ),
 ('no-intercept', 'fits without the column of ones', _hf.replace('A = np.column_stack([np.ones(len(H)), H])', 'A = H')),
 ('whole-tuple', 'returns everything lstsq gives', _hf.replace('coef, *_ = np.linalg', 'coef = np.linalg')),
 ('no-floor', 'x - c without the floor', _hf.replace('np.maximum(0, x - c)', '(x - c)')),
]
Jj = ('l18-bending-the-line', 'screens[7].widget')
_sr = '''from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import SplineTransformer
from sklearn.pipeline import make_pipeline
def spline_r2(n_knots):
    m = make_pipeline(SplineTransformer(n_knots=n_knots, degree=3), LinearRegression())
    m.fit(x_tr[:, None], y_tr)
    return (round(m.score(x_tr[:, None], y_tr), 4), round(m.score(x_te[:, None], y_te), 4))
def additive_r2(interaction):
    Xa, ya = make_additive(300, 31, interaction)
    Xb, yb = make_additive(300, 32, interaction)
    lin = LinearRegression().fit(Xa, ya)
    add = make_pipeline(SplineTransformer(n_knots=5, degree=3), LinearRegression()).fit(Xa, ya)
    return (round(lin.score(Xb, yb), 4), round(add.score(Xb, yb), 4))
'''
M[Jj] = [
 ('default-knots', 'ignores n_knots', _sr.replace('SplineTransformer(n_knots=n_knots, degree=3)', 'SplineTransformer(degree=3)')),
 ('test-fit', 'fits the spline on the test rows too (refit on x_te before scoring it)', _sr.replace("    return (round(m.score(x_tr[:, None], y_tr), 4), round(m.score(x_te[:, None], y_te), 4))", "    a = round(m.score(x_tr[:, None], y_tr), 4)\n    m.fit(x_te[:, None], y_te)\n    return (a, round(m.score(x_te[:, None], y_te), 4))")),
 ('no-interaction-test', 'interaction not passed to the test set', _sr.replace('make_additive(300, 32, interaction)', 'make_additive(300, 32)')),
 ('train-score', 'additive scores the training rows', _sr.replace('round(lin.score(Xb, yb), 4), round(add.score(Xb, yb), 4)', 'round(lin.score(Xa, ya), 4), round(add.score(Xa, ya), 4)')),
 ('swapped', 'returns additive then linear', _sr.replace('round(lin.score(Xb, yb), 4), round(add.score(Xb, yb), 4)', 'round(add.score(Xb, yb), 4), round(lin.score(Xb, yb), 4)')),
 ('flat-x', 'passes x_tr as a flat array', _sr.replace('x_tr[:, None]', 'x_tr')),
 ('linear-spline', 'degree=1', _sr.replace('n_knots=n_knots, degree=3', 'n_knots=n_knots, degree=1')),
]
K = ('l19-which-learner', 'screens[7].widget')
_ft = '''def fit_table(problems, learners):
    table = {}
    for p, (Xa, ya, Xb, yb) in problems.items():
        table[p] = {}
        for name, make in learners.items():
            m = make().fit(Xa, ya)
            table[p][name] = round(m.score(Xb, yb), 4)
    return table
'''
M[K] = [
 ('reuse', 'builds each learner once and refits it for every problem', '''def fit_table(problems, learners):
    models = {name: make() for name, make in learners.items()}
    table = {}
    for p, (Xa, ya, Xb, yb) in problems.items():
        table[p] = {}
        for name in learners:
            table[p][name] = round(models[name].fit(Xa, ya).score(Xb, yb), 4)
    return table
'''),
 ('twice', 'calls the factory twice per cell (never reuses a model)', _ft.replace('m = make().fit(Xa, ya)', 'make()\n            m = make().fit(Xa, ya)')),
 ('train', 'scores the training rows', _ft.replace('m.score(Xb, yb)', 'm.score(Xa, ya)')),
 ('no-round', 'no rounding', _ft.replace('round(m.score(Xb, yb), 4)', 'm.score(Xb, yb)')),
 ('three', 'unpacks three arrays', _ft.replace('(Xa, ya, Xb, yb)', '(Xa, ya, Xb)')),
]
L = ('l19-which-learner', 'screens[8].widget')
_cv = '''def choose_on_validation(X, y, X_test, y_test, learners, n_val):
    best, best_acc = None, -1.0
    for name, make in learners.items():
        acc = make().fit(X[:-n_val], y[:-n_val]).score(X[-n_val:], y[-n_val:])
        if acc > best_acc:
            best, best_acc = name, acc
    m = learners[best]().fit(X, y)
    return (best, round(m.score(X_test, y_test), 4))
'''
M[L] = [
 ('leak-fit-all', 'fits on all rows before scoring the last n_val', _cv.replace('make().fit(X[:-n_val], y[:-n_val])', 'make().fit(X, y)')),
 ('train-score', 'scores each learner on its own fitting rows', _cv.replace('.score(X[-n_val:], y[-n_val:])', '.score(X[:-n_val], y[:-n_val])')),
 ('tie-last', '>= sends a tie to the later learner', _cv.replace('acc > best_acc', 'acc >= best_acc')),
 ('no-refit', 'reports the test score of the model fitted without the validation rows', _cv.replace('    m = learners[best]().fit(X, y)', '    m = learners[best]().fit(X[:-n_val], y[:-n_val])')),
 ('on-test', 'chooses on the test rows', _cv.replace('.score(X[-n_val:], y[-n_val:])', '.score(X_test, y_test)')),
 ('first-rows', 'validates on the first n_val rows', _cv.replace('make().fit(X[:-n_val], y[:-n_val]).score(X[-n_val:], y[-n_val:])', 'make().fit(X[n_val:], y[n_val:]).score(X[:n_val], y[:n_val])')),
]
N = ('homework-4', 'items[6].widget')
_hk = '''import numpy as np
def kmeans(X, k, init, max_iter):
    X = np.asarray(X, float)
    C = np.asarray(init, float).copy()
    prev = None
    for _ in range(max_iter):
        d = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
        labels = d.argmin(axis=1)
        if prev is not None and (labels == prev).all():
            break
        for j in range(k):
            if (labels == j).any():
                C[j] = X[labels == j].mean(axis=0)
        prev = labels
    inertia = float(((X - C[labels]) ** 2).sum())
    return labels, np.round(C, 4), round(inertia, 4)
'''
M[N] = [
 ('l1', 'summed absolute gaps', _hk.replace('((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)', 'np.abs(X[:, None, :] - C[None, :, :]).sum(axis=2)')),
 ('no-guard', 'no guard for an empty centre', _hk.replace('            if (labels == j).any():\n                C[j]', '            C[j]')),
 ('extra-round', 'runs max_iter + 1 rounds', _hk.replace('range(max_iter)', 'range(max_iter + 1)')),
 ('old-centres', 'inertia about the centres before the last update', _hk.replace('        for j in range(k):', '        C0 = C.copy()\n        for j in range(k):').replace('((X - C[labels]) ** 2)', '((X - C0[labels]) ** 2)')),
 ('tie-high', 'a tie goes to the higher index', _hk.replace('labels = d.argmin(axis=1)', 'labels = d.shape[1] - 1 - d[:, ::-1].argmin(axis=1)')),
 ('no-stop', 'never stops early (always max_iter rounds)', _hk.replace('        if prev is not None and (labels == prev).all():\n            break\n', '')),
 ('reassign-last', 'returns labels re-assigned after the last update', _hk.replace("    inertia = float(", "    labels = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2).argmin(axis=1)\n    inertia = float(")),
 ('centre-shift-stop', 'stops when the centres stop moving, not when the assignment repeats', '''import numpy as np
def kmeans(X, k, init, max_iter):
    X = np.asarray(X, float)
    C = np.asarray(init, float).copy()
    for _ in range(max_iter):
        d = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
        labels = d.argmin(axis=1)
        old = C.copy()
        for j in range(k):
            if (labels == j).any():
                C[j] = X[labels == j].mean(axis=0)
        if np.allclose(old, C):
            break
    inertia = float(((X - C[labels]) ** 2).sum())
    return labels, np.round(C, 4), round(inertia, 4)
'''),
]
O = ('homework-4', 'items[7].widget')
_rb = '''import numpy as np
def rbf_kernel_predict(X_sv, coef, b, gamma, x):
    X_sv = np.asarray(X_sv, float)
    x = np.asarray(x, float)
    k = np.exp(-gamma * ((X_sv - x) ** 2).sum(axis=1))
    return float(np.dot(coef, k) + b)
'''
M[O] = [
 ('unsquared', 'distance not squared', _rb.replace('((X_sv - x) ** 2).sum(axis=1)', 'np.sqrt(((X_sv - x) ** 2).sum(axis=1))')),
 ('no-b', 'leaves out the intercept', _rb.replace(' + b)', ')')),
 ('no-gamma', 'ignores gamma', _rb.replace('-gamma * ', '-')),
 ('plus', 'exp(+gamma d^2)', _rb.replace('np.exp(-gamma', 'np.exp(gamma')),
 ('gamma-sq', 'divides by 2 gamma^2 (the sigma form)', _rb.replace('-gamma * ((X_sv - x) ** 2).sum(axis=1)', '-((X_sv - x) ** 2).sum(axis=1) / (2 * gamma ** 2)')),
 ('no-asarray', 'lists left as lists', 'import numpy as np\ndef rbf_kernel_predict(X_sv, coef, b, gamma, x):\n    k = np.exp(-gamma * ((X_sv - x) ** 2).sum(axis=1))\n    return float(np.dot(coef, k) + b)\n'),
]


# ---------------------------------------------------------------------------------------------------------
# extra mutants: the run-time mistake each `byKey.error` line names
M[Cc].append(('bad-slice', 'a slice that leaves one row: the score raises', _pg.replace('X[-n_val:], y[-n_val:]', 'X[-n_val], y[-n_val]')))
M[G].append(('bad-relu', 'max(w1 * x): a TypeError', _gd.replace('h = max(0.0, w1 * x)', 'h = max(w1 * x)')))
M[L].append(('bad-slice', 'slices of unequal length: fit raises', _cv.replace('make().fit(X[:-n_val], y[:-n_val])', 'make().fit(X[:-n_val], y[-n_val:])')))
M[N].append(('two-things', 'returns two things, not three', _hk.replace('return labels, np.round(C, 4), round(inertia, 4)', 'return labels, np.round(C, 4)')))
ERR_MUTANT = {A: 'no-return', B: 'bad-kernel', Cc: 'bad-slice', D: 'no-guard', E: 'no-squareform', F: 'no-T', G: 'bad-relu', H: 'int-width',
              I: 'whole-tuple', Jj: 'flat-x', K: 'three', L: 'bad-slice', N: 'two-things', O: 'no-asarray'}
# the mistake each `byKey.test-N` line names -> the mutant that makes it
TESTN_MUTANT = {(D, 'test-10'): 'l1', (H, 'test-6'): 'seed-0', (H, 'test-7'): 'no-alpha', (K, 'test-6'): 'reuse', (L, 'test-6'): 'leak-fit-all',
                (Cc, 'test-6'): 'fixed-100', (D, 'test-11'): 'inertia-nearest', (G, 'test-6'): 'guard-on-w1'}  # last three: tests added by the fix pass
# wrong programs that must fail some hidden test (a pass is a test gap, reported as a NOTE and a finding)
MUST_FAIL = {(H, 'iter-200')}  # the fix pass closed the gaps of fixed-100, inertia-nearest and guard-on-w1 with a hidden test each
# programs that are right although they differ from the model solution (must pass)
EQUIVALENT = {(H, 'int-width'), (N, 'no-stop'), (N, 'centre-shift-stop')}

import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'stat-learning'))
if not os.path.isdir(ROOT) and len(sys.argv) > 1:
    ROOT = sys.argv[1]
_docs = {}
FAILS, NOTES, COUNT = [], [], [0]

def doc(name):
    if name not in _docs:
        with open(os.path.join(ROOT, name + '.json'), encoding='utf-8') as fh:
            _docs[name] = json.load(fh)
    return _docs[name]

def at(name, path):
    o = doc(name)
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o

def check(site, ok, msg):
    COUNT[0] += 1
    if not ok:
        FAILS.append('FAIL %s: %s' % (site, msg))
        print(FAILS[-1], flush=True)

def note(site, msg):
    NOTES.append('NOTE %s: %s' % (site, msg))
    print(NOTES[-1], flush=True)

def nums(s):
    """Numbers printed in a content string, in order (handles $-1$, 1,770 and the minus sign)."""
    s = s.replace('−', '-').replace('{,}', '')
    s = re.sub(r'(?<=\d),(?=\d{3}\b)', '', s)
    return [float(x) for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?', s)]

def has(site_file, path, value, tol=None, what=''):
    """The string at path prints `value` (to the precision printed: a number within tol, default half a unit of 4 dp)."""
    s = at(site_file, path)
    s = json.dumps(s) if not isinstance(s, str) else s
    t = 0.00006 if tol is None else tol
    check('%s | %s' % (site_file, path), any(abs(v - value) <= t for v in nums(s)), 'expected %s %s in "%s"' % (value, what, s[:90]))

# make_* generators: executed from a prelude in the content, never retyped
G_ = {}
exec(at('l19-which-learner', 'screens[7].widget.prelude'), G_)
make_street, make_rings, make_quadrants, make_wide = G_['make_street'], G_['make_rings'], G_['make_quadrants'], G_['make_wide']
make_noise, make_stocks, make_impact, make_additive = G_['make_noise'], G_['make_stocks'], G_['make_impact'], G_['make_additive']
PROBLEMS, LEARNERS = G_['PROBLEMS'], G_['LEARNERS']
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression, LinearRegression, Ridge
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, SplineTransformer
from sklearn.pipeline import make_pipeline
from sklearn.neural_network import MLPClassifier
from sklearn.neighbors import KNeighborsClassifier
from scipy.cluster.hierarchy import linkage
from scipy.spatial.distance import squareform
sig = lambda z: 1 / (1 + math.exp(-z))
FAST = '--fast' in sys.argv

# ---------------------------------------------------------------------------------------------------------
# 1. every graded number and slip, recomputed from the mistake its line names
def tstat(h, b, n): return (h - b) / math.sqrt(b * (1 - b) / n)
S6 = [10, 12, 14, 30, 32, 40]
ss = lambda xs: sum((x - sum(xs) / len(xs)) ** 2 for x in xs)
D5 = np.array(at('l16-groups-nobody-labelled', 'screens[6].canvas.params.matrices[0].rows'), float)
O6 = [2, 4, 6, 18, 22, 26]
f13 = lambda x, c=13: 1 + 2.5 * x - 1.8 * max(0, x - c)
NUM = {
 ('l15-widest-street', 'screens[2].widget'): (1 / math.hypot(.5, .5), {'norm': math.hypot(.5, .5), 'street': 2 / math.hypot(.5, .5), 'value': 1}),
 ('l15-widest-street', 'quiz[0].widget'): ((.5 * 3 + .5 * 5 - 2) / math.hypot(.5, .5), {'value': 2, 'margin': 1 / math.hypot(.5, .5)}),
 ('l16-groups-nobody-labelled', 'screens[0].widget.rows[2][2]'): (12, {'s3far': 10}),
 ('l16-groups-nobody-labelled', 'screens[0].widget.rows[7][2]'): (sum(S6[1:]) / 5, {'allsix': sum(S6) / 6}),
 ('l16-groups-nobody-labelled', 'screens[2].widget'): (ss(S6[:3]) + ss(S6[3:]), {'unsq': 2 + 0 + 2 + 4 + 2 + 6, 'onegroup': ss(S6[:3]), 'var': (ss(S6[:3]) + ss(S6[3:])) / 6}),
 ('l16-groups-nobody-labelled', 'screens[3].widget'): (ss([10]) + ss([12, 14]) + ss(S6[3:]), {'best': ss(S6[:3]) + ss([30, 32]), 'two': ss(S6[:3]) + ss(S6[3:])}),
 ('l16-groups-nobody-labelled', 'screens[6].widget.rows[0][1]'): (min(D5[0, 2], D5[1, 2]), {'far1': max(D5[0, 2], D5[1, 2])}),
 ('l16-groups-nobody-labelled', 'screens[6].widget.rows[1][1]'): (min(D5[0, 3], D5[1, 3]), {'far2': max(D5[0, 3], D5[1, 3])}),
 ('l16-groups-nobody-labelled', 'screens[6].widget.rows[2][1]'): (min(D5[0, 4], D5[1, 4]), {'far3': max(D5[0, 4], D5[1, 4])}),
 ('l16-groups-nobody-labelled', 'screens[7].widget'): (3, {'single': 2, 'five': 5}),
 ('l16-groups-nobody-labelled', 'screens[10].widget'): (3 * 190, {'all': 60 * 59 // 2, 'ordered': 3 * 20 * 19, 'one': 190}),
 ('l16-groups-nobody-labelled', 'quiz[3].widget'): (ss(S6[3:]), {'mean': 34, 'var': ss(S6[3:]) / 3, 'abs': 4 + 2 + 6}),
 ('l17-a-small-network', 'screens[0].widget'): (3, {'four': 4, 'two': 2}),
 ('l17-a-small-network', 'screens[1].widget.rows[0][2]'): (0, {'norelu': -1}),
 ('l17-a-small-network', 'screens[1].widget.rows[0][3]'): (-2, {'norelu6': 4 * 0 - 8 * (-1) - 2}),
 ('l17-a-small-network', 'screens[2].widget'): (sig(4 * 1.3 - 8 * .3 - 2), {'z': .8, 'flip': 1 - sig(.8), 'noh2': sig(4 * 1.3 - 2)}),
 ('l17-a-small-network', 'screens[3].widget'): (2 * 8 + 8 + 8 + 1, {'weights': 24, 'nohb': 25, 'units': 11}),
 ('l17-a-small-network', 'screens[5].widget'): ((2 - 3) * 2 * 2, {'w2slope': (2 - 3) * 1, 'now2': (2 - 3) * 2, 'sign': 4}),
 ('l17-a-small-network', 'screens[6].widget'): (.5 * (2.1 * .9 * 2 - 3) ** 2, {'before': .5, 'pred': 2.1 * .9 * 2}),
 ('l17-a-small-network', 'quiz[1].widget'): (3 * 2 - 1 * 1, {'first': 3, 'order': 0 * 3 + 1 * -1, 'dropped': 6}),
 ('l18-bending-the-line', 'screens[1].widget'): (2 + 18 - 2 * 2, {'nohinge': 20, 'twice': 2 + 3 * 2}),
 ('l18-bending-the-line', 'screens[3].widget'): (3 + 4, {'nine': 9, 'noconst': 6, 'knots': 5, 'interior': 3}),
 ('l18-bending-the-line', 'screens[6].widget'): (14, {'one': 7, 'prod': 49}),
 ('l18-bending-the-line', 'quiz[3].widget'): (5, {'noint': 4, 'cubic': 7}),
 ('l19-which-learner', 'screens[4].widget'): (tstat(.5567, .55, 300), {'coin': tstat(.5567, .5, 300), 'nosqrt': .0067}),
 ('review-4', 'items[0].widget'): (2 / 5, {'margin': 1 / 5, 'norm': 5, 'b': 10 / 5}),
 ('review-4', 'items[1].widget'): (120 / 9 + 2, {'before': 0 + 4 + 16 + 0 + 4, 'onegroup': 120 / 9}),
 ('review-4', 'items[2].widget'): (sig(0), {'norelu': sig(-3 + 4 - 4), 'z': 0}),
 ('review-4', 'items[3].widget'): (4 * 6 + 6 + 6 * 3 + 3, {'weights': 42, 'nooutb': 48, 'units': 13}),
 ('review-4', 'items[4].widget'): (1 + 12 + 12 - 4, {'nolast': 25, 'nohinge': 13}),
 ('review-4', 'items[6].widget'): (tstat(.57, .53, 400), {'coin': tstat(.57, .5, 400), 'nosqrt': .04 / (.53 * .47 / 400)}),
 ('review-4', 'items[7].widget'): ((.5 + .9 + .6 + .7) / 4, {'single': .5, 'complete': .9, 'mid': .7}),
 ('homework-4', 'items[0].parts[0].widget'): (3 / math.sqrt(2), {'street': 6 / math.sqrt(2), 'sum': 3}),
 ('homework-4', 'items[1].parts[0].widget'): (3, {'two': 2, 'six': 6}),
 ('homework-4', 'items[1].parts[1].widget'): (2, {'three': 3, 'one': 1}),
 ('homework-4', 'items[2].parts[0].widget'): (13, {'weights': 9, 'nob': 12}),
 ('homework-4', 'items[2].parts[1].widget'): (2 * 1 + 1 * 1 - 3 * 0 + .5, {'norelu': 2 + 1 - 3 * (-.5) + .5, 'nob2': 3}),
 ('homework-4', 'items[3].widget'): (8, {'pieces': 20, 'linear': 6, 'noint': 7}),
 ('homework-4', 'items[4].widget'): (18, {'one': 6, 'prod': 216, 'knots': 21}),
 ('homework-4', 'items[9].widget'): (tstat(.59, .56, 400), {'besttest': tstat(.62, .56, 400), 'tie': tstat(.60, .56, 400), 'coin': tstat(.59, .5, 400), 'valscore': tstat(.61, .56, 400)}),
 ('problems-4', 'items[0].parts[0].widget'): (1 / 2.5, {'gave-norm': 2.5, 'street-width': .8, 'squared-norm': 1 / 6.25}),
 ('problems-4', 'items[0].parts[1].widget'): (.2 / 2.5, {'decision-value': .2, 'squared-norm': .2 / 6.25, 'carried': .2 * 2.5}),
 ('problems-4', 'items[0].parts[3].widget'): (1 / 1.5, {'gave-norm': 1.5, 'street-width': 2 / 1.5, 'unchanged': .4}),
 ('problems-4', 'items[0].parts[4].widget'): (tstat(.93, .9, 500), {'own-rate': .03 / math.sqrt(.93 * .07 / 500), 'no-root': .03 / .3, 'coin': tstat(.93, .5, 500)}),
 ('problems-4', 'items[1].parts[0].widget'): (sum(O6[2:]) / 4, {'all-orders': sum(O6) / 6, 'kept-centre': (sum(O6[2:]) + 8) / 5, 'six-misassigned': 66 / 3, 'percent-sign': .18}),
 ('problems-4', 'items[1].parts[1].widget'): (22, {'no-reassign': 18, 'all-orders': 13, 'percent-sign': .22}),
 ('problems-4', 'items[1].parts[2].widget'): (ss(O6[:3]) + ss(O6[3:]), {'unsquared': 12, 'averaged': 40 / 6, 'carried': sum((x - 3) ** 2 for x in O6[:3]) + sum((x - 18) ** 2 for x in O6[3:]), 'not-settled': sum((x - 3) ** 2 for x in O6[:2]) + sum((x - 18) ** 2 for x in O6[2:])}),
 ('problems-4', 'items[1].parts[3].widget'): (f13(20), {'no-hinge': 51, 'sign': 51 + 12.6, 'knot-at-centre': f13(20, 4), 'carried': f13(20, 10.5)}),
 ('problems-4', 'items[1].parts[4].widget'): (f13(20) - f13(10), {'summed-halves': f13(20) - 2 * f13(10), 'negative-hinge': f13(20) - (26 - 1.8 * -3), 'carried': 51 - 26}),
 ('problems-4', 'items[2].parts[0].widget'): (2 * 3 + 1, {'no-hidden-bias': 9, 'no-output-bias': 6}),
 ('problems-4', 'items[2].parts[1].widget'): (4.5, {'no-half': 9, 'unsquared': -1.5, 'carried': .5}),
 ('problems-4', 'items[2].parts[2].widget'): (-3 * 2 * 8, {'slope-for-v': -9, 'dropped-x': -6, 'sign': 48, 'carried': -16}),
 ('problems-4', 'items[2].parts[3].widget'): (.5 + .002 * 48, {'uphill': .404, 'no-rate': 48.5, 'carried': .5 + .002 * 9}),
 ('problems-4', 'items[2].parts[4].widget'): (1 / .596, {'old-knot': 2, 'sign': -1 / .596, 'carried': 1 / .518}),
 ('problems-4', 'items[3].parts[0].widget'): (6 * 16 + 16 + 16 + 1, {'no-biases': 112, 'units': 23}),
 ('problems-4', 'items[3].parts[2].widget'): (tstat(.74, .7, 500), {'own-rate': .04 / math.sqrt(.74 * .26 / 500), 'no-root': .04 / math.sqrt(.21), 'coin': tstat(.74, .5, 500)}),
 ('problems-4', 'items[3].parts[3].widget'): (math.ceil(9 * .21 / .04 ** 2), {'rounded-down': 1181, 'no-square': math.sqrt(1181.25), 'carried': math.ceil(9 * .74 * .26 / .04 ** 2)}),
}
for (f, p), (ans, slips) in NUM.items():
    w = at(f, p)
    tol = (w.get('tol') or {}).get('abs', 0) or 0
    check('%s | %s.answer' % (f, p), abs(float(w['answer']) - ans) <= max(tol, 1e-9), 'key %s, recomputed %.5f' % (w['answer'], ans))
    got = {x['id']: x['value'] for x in w.get('wrong', [])}
    check('%s | %s.wrong ids' % (f, p), set(got) == set(slips), 'slips in content %s, recomputed %s' % (sorted(got), sorted(slips)))
    for k, v in slips.items():
        if k in got:
            dp = len(str(got[k]).split('.')[1]) if '.' in str(got[k]) else 0
            check('%s | %s.wrong.%s' % (f, p, k), abs(float(got[k]) - v) <= 0.5 * 10 ** -dp + 1e-9, 'slip %s, recomputed %.5f' % (got[k], v))
# the remaining keys: tables and pairs
check('l16 | screens[0] nearest centres', [at('l16-groups-nobody-labelled', 'screens[0].widget.rows[%d][2].answer' % i) for i in range(7)] == [10, 12, 12, 12, 12, 12, 10], 'assign step from centres 10 and 12')
check('l16 | screens[1].widget.answers', sorted(at('l16-groups-nobody-labelled', 'screens[1].widget.answers')) == [12, 34], 'second round')
check('l16 | screens[1].widget.wrong', [x['value'] for x in at('l16-groups-nobody-labelled', 'screens[1].widget.wrong')] == ['10, 25.6', '11, 29.8'], 'stay and halfway slips')
rows = at('l17-a-small-network', 'screens[1].widget.rows')
for r, (x1, x2) in zip(rows, [(0, 0), (1, 0), (0, 1), (1, 1)]):
    h1, h2 = max(0, x1 + x2), max(0, x1 + x2 - 1)
    check('l17 | screens[1] row %s' % r[0], [c['answer'] for c in r[1:]] == [h1, h2, 4 * h1 - 8 * h2 - 2], 'forward pass by hand')
check('l19 | screens[6] scale keys', [r[1]['answer'] for r in at('l19-which-learner', 'screens[6].widget.rows')] == ['yes', 'yes', 'yes', 'yes', 'no'], 'keys')
check('l18 | screens[2].widget', abs(at('l18-bending-the-line', 'screens[2].widget.answer') - (3.822 - 2.459 - 0.488)) < 1e-9, 'running sum of slopes')

# ---------------------------------------------------------------------------------------------------------
# 2. l15: margins, C, kernels (scikit-learn 1.6.1 run)
F15 = 'l15-widest-street'
pts = at(F15, 'screens[0].canvas.params.points')
X6 = np.array([[p[0], p[1]] for p in pts], float); y6 = np.array([0 if p[2] == 'defaulted' else 1 for p in pts])
hard = SVC(kernel='linear', C=1e6).fit(X6, y6)
check(F15 + ' | screens[0].widget.value', abs(2 / np.linalg.norm(hard.coef_) - at(F15, 'screens[0].widget.value')) < 0.01, 'widest street by SVC with C=1e6: %.4f' % (2 / np.linalg.norm(hard.coef_)))
check(F15 + ' | screens[2].prose w, b', np.allclose(hard.coef_, [[.5, .5]], atol=2e-3) and abs(hard.intercept_[0] + 2) < 2e-3, 'w=(0.5,0.5), b=-2')
check(F15 + ' | screens[1] support vectors', sorted(at(F15, 'screens[1].widget.answer')) == ['p%d' % i for i in sorted(hard.support_)], 'support vectors of the hard margin fit')
Xm = X6.copy(); Xm[3] = [2.5, 3]
has(F15, 'screens[1].canvas.controls[0].frames[2].caption', 2 / np.linalg.norm(SVC(kernel='linear', C=1e6).fit(Xm, y6).coef_), 0.006, 'street after the move')
lr6 = LogisticRegression().fit(X6, y6)
check(F15 + ' | screens[0].prose logistic picks another line', 'yet another line' in at(F15, 'screens[0].prose') and abs(-lr6.coef_[0, 0] / lr6.coef_[0, 1] + 1) > 0.05, 'penalised logistic slope %.3f' % (-lr6.coef_[0, 0] / lr6.coef_[0, 1]))
X7 = np.vstack([X6, [1.5, .5]]); y7 = np.r_[y6, 1]
m7 = SVC(kernel='linear', C=1).fit(X7, y7)
check(F15 + ' | quiz[2].explain decision value -1, slack 2', abs(m7.decision_function([[1.5, .5]])[0] + 1) < 0.01 and '$-1$' in at(F15, 'quiz[2].explain.text') and 'slack of 2' in at(F15, 'quiz[2].explain.text'), 'C=1 fit on seven loans')
Xs, ys = make_street(200, 4); Xt, yt = make_street(200, 5)
for row in at(F15, 'screens[4].canvas.params.rows'):
    m = SVC(kernel='linear', C=float(row[0])).fit(Xs, ys)
    check(F15 + ' | screens[4] table C=' + row[0], [int(row[1]), float(row[2]), float(row[3])] == [len(m.support_), round(2 / np.linalg.norm(m.coef_), 2), round(m.score(Xt, yt), 3)], 'support vectors, width, test accuracy')
# fresh seeds: a small C gives a wider street resting on more points (the keyed claim of screens[4])
ok = 0; best = 0; N = 12 if FAST else 40
for s in range(100, 100 + N):
    Xa, ya = make_street(200, s); Xb, yb = make_street(200, s + 1000)
    r = [(len(m.support_), 2 / np.linalg.norm(m.coef_), m.score(Xb, yb)) for m in (SVC(kernel='linear', C=C).fit(Xa, ya) for C in (0.01, 1, 100))]
    ok += r[0][0] > r[1][0] >= r[2][0] and r[0][1] > r[1][1] >= r[2][1]; best += r[0][2] > max(r[1][2], r[2][2])
check(F15 + ' | screens[4] small C: wide street, many support vectors (fresh seeds)', ok == N, '%d of %d fresh street samples' % (ok, N))
check(F15 + ' | screens[4].options[3].why (small C is not best on every split)', 'one split' in at(F15, 'screens[4].widget.options[3].why') and best < N, 'small C strictly best on %d of %d fresh samples' % (best, N))
Xr, yr = make_rings(300, 7); Xq, yq = make_rings(300, 8)
p5 = at(F15, 'screens[5].prose'); e5 = at(F15, 'screens[5].explain.text')
aug = lambda X: np.c_[X, (X ** 2).sum(1)]
ma = SVC(kernel='linear', C=1).fit(aug(Xr), yr)
for v, w in ((SVC(kernel='linear', C=1).fit(Xr, yr).score(Xq, yq), 'linear SVM'), (LogisticRegression().fit(Xr, yr).score(Xq, yq), 'logistic'), (ma.score(aug(Xq), yq), 'with the squared column')):
    has(F15, 'screens[5].prose', round(v, 4), None, w)
has(F15, 'screens[5].explain.text', round(ma.coef_[0, 2], 2), 0.006, 'w3'); has(F15, 'screens[5].explain.text', round(ma.intercept_[0], 2), 0.006, 'b')
has(F15, 'screens[5].explain.text', round(-ma.intercept_[0] / ma.coef_[0, 2], 2), 0.006, 'r squared'); has(F15, 'screens[5].feedback.correct', round(math.sqrt(-ma.intercept_[0] / ma.coef_[0, 2]), 2), 0.006, 'radius')
bars = at(F15, 'screens[7].canvas.state.values')
for g in ('0.01', '0.1', '1', '10', '100', '1000'):
    m = SVC(kernel='rbf', C=1, gamma=float(g)).fit(Xr, yr)
    check(F15 + ' | screens[7] bars gamma=' + g, [bars['train'][g], bars['test'][g]] == [round(m.score(Xr, yr), 4), round(m.score(Xq, yq), 4)], 'training and test accuracy')
    if g == '1': has(F15, 'screens[5].explain.text', len(m.support_), 0.5, 'support vectors at gamma 1')
    if g == '1000': check(F15 + ' | screens[7].options[0] 300 support vectors', len(m.support_) == 300 and '300 points' in at(F15, 'screens[7].widget.options[0].text'), 'support vectors %d' % len(m.support_))
N = 8 if FAST else 30; mem = 0
for s in range(200, 200 + N):
    Xa, ya = make_rings(300, s); Xb, yb = make_rings(300, s + 500)
    a = SVC(kernel='rbf', C=1, gamma=1000).fit(Xa, ya); b = SVC(kernel='rbf', C=1, gamma=1).fit(Xa, ya)
    mem += a.score(Xa, ya) == 1.0 and a.score(Xb, yb) < b.score(Xb, yb) - 0.2
check(F15 + ' | summary.trap large gamma memorises (fresh seeds)', mem == N, '%d of %d fresh ring samples: training 1.0 and test 0.2 below gamma = 1' % (mem, N))
val = lambda C, g: round(SVC(kernel='rbf', C=C, gamma=g).fit(Xr[:-100], yr[:-100]).score(Xr[-100:], yr[-100:]), 4)
check(F15 + ' | screens[8].feedback.correct tie at C=100', val(100, .01) == val(100, .1) == 1.0 and '0.01 and 0.1 both validate at 1.0' in at(F15, 'screens[8].feedback.correct'), 'validation at C=100')
q4 = at(F15, 'quiz[3].explain.text')
a_ = SVC(kernel='rbf', C=1, gamma=1).fit(Xs, ys).score(Xt, yt); S_ = np.array([1, 100.]); b_ = SVC(kernel='rbf', C=1, gamma=1).fit(Xs * S_, ys).score(Xt * S_, yt)
check(F15 + ' | quiz[3].explain 0.965 to 0.795', {round(a_, 3), round(b_, 3)} <= set(nums(q4)), 'RBF at gamma 1: %.3f, one column times 100: %.3f' % (a_, b_))
has(F15, 'quiz[3].explain.text', round(40 / 0.3), 0.5, 'ratio of the spreads')
# course pointer in screens[8].prose: where was k chosen for nearest neighbours, and where did the validation split come in?
p8 = at(F15, 'screens[8].prose'); l4 = json.dumps(doc('l4-nearest-neighbours')); l7 = json.dumps(doc('l7-shrinking'))
if 'as we chose $k$ for nearest neighbours' in p8:
    check(F15 + ' | screens[8].prose course pointer', 'validation' in l4, 'l4 chooses k by test error ("%s") and never uses a validation split; the validation block first chooses lambda in l7 (%d uses)' % (at('course', 'lessonObjectives.l4-nearest-neighbours'), l7.count('validation')))
else:  # fix pass: the pointer names l7, where Ridge's lambda is picked on a validation block
    check(F15 + ' | screens[8].prose course pointer (fix pass)', 'as we chose $\\lambda$ for ridge' in p8 and 'Picking $\\\\lambda$ on a validation block' in l7 and 'Ridge(alpha=a)' in l7,
          'pointer "%s" must name a lesson that chose its setting on validation rows' % p8[:90])

# ---------------------------------------------------------------------------------------------------------
# 3. l16: k-means, inertia, linkage
F16 = 'l16-groups-nobody-labelled'
def lloyd(x, c):
    x = np.array(x, float)[:, None]; c = np.array(c, float)[:, None]
    while True:
        lab = ((x[:, None, :] - c[None]) ** 2).sum(2).argmin(1)
        new = np.array([x[lab == j].mean(0) if (lab == j).any() else c[j] for j in range(len(c))])
        if np.allclose(new, c): return lab, c.ravel(), float(((x - c[lab]) ** 2).sum())
        c = new
check(F16 + ' | screens[1] settles at 12 and 34', list(lloyd(S6, [10, 12])[1]) == [12, 34], 'Lloyd from 10, 12')
check(F16 + ' | screens[3] stuck at 58', lloyd(S6, [10, 12, 14])[2] == at(F16, 'screens[3].widget.answer'), 'Lloyd from 10, 12, 14')
import itertools
def best_inertia(k):
    b = 1e9
    for lab in itertools.product(range(k), repeat=6):
        if len(set(lab)) == k:
            b = min(b, sum(ss([S6[i] for i in range(6) if lab[i] == j]) for j in range(k)))
    return b
bv = at(F16, 'screens[2].canvas.state.values')
check(F16 + ' | screens[2] best inertias', [bv['1'], at(F16, 'screens[2].explain.canvas.values.2'), bv['3'], bv['4']] == [best_inertia(k) for k in (1, 2, 3, 4)], 'exhaustive search over groupings')
Xst, tg = make_stocks(11)
purity = lambda lab, true: sum(np.bincount(true[lab == j]).max() for j in np.unique(lab)) / len(true)
raw = KMeans(3, n_init=10, random_state=0).fit(Xst)
check(F16 + ' | screens[5].question 75%', round(100 * purity(raw.labels_, tg)) == nums(at(F16, 'screens[5].question'))[0], 'raw purity %.4f' % purity(raw.labels_, tg))
has(F16, 'screens[5].widget.options[0].text', round(Xst[:, 1].std(), 2), 0.006, 'sd of volatility'); has(F16, 'screens[5].widget.options[0].text', round(Xst[:, 0].std(), 3), 0.0006, 'sd of beta')
many = KMeans(3, n_init=200, random_state=0).fit(Xst)
for v, w in ((round(raw.inertia_, 2), 'inertia at 10 starts'), (round(many.inertia_, 2), 'inertia at 200 starts'), (round(100 * purity(many.labels_, tg)), 'purity at 200 starts')):
    has(F16, 'screens[5].widget.options[2].why', v, 0.006, w)
Z = StandardScaler().fit_transform(Xst)
check(F16 + ' | screens[5].explain purity 1.0 after scaling', purity(KMeans(3, n_init=10, random_state=0).fit(Z).labels_, tg) == 1.0, 'scaled purity')
N = 15 if FAST else 60; up = 0; lo = []
for s in range(100, 100 + N):
    Xf, tf = make_stocks(s)
    a = purity(KMeans(3, n_init=10, random_state=0).fit(Xf).labels_, tf); b = purity(KMeans(3, n_init=10, random_state=0).fit(StandardScaler().fit_transform(Xf)).labels_, tf)
    up += b > a and b >= 0.95; lo.append(a)
check(F16 + ' | screens[5] raw units spoil the groups, scaling restores them (fresh seeds)', up == N and max(lo) < 0.9, '%d of %d fresh samples; raw purity at most %.2f' % (up, N, max(lo)))
e8 = at(F16, 'screens[8].explain.text')
for k, v in ((1, 120.0), (2, None), (3, None), (4, None)):
    has(F16, 'screens[8].explain.text', round(KMeans(k, n_init=10, random_state=0).fit(Z).inertia_, 2), 0.006, 'scaled inertia k=%d' % k)
Xn, _ = make_noise(300, 4); Zn = StandardScaler().fit_transform(Xn)
qb = at(F16, 'quiz[0].canvas.state.values')
check(F16 + ' | quiz[0] noise inertias', [qb[str(k)] for k in range(1, 8)] == [round(KMeans(k, n_init=10, random_state=0).fit(Zn).inertia_, 1) for k in range(1, 8)], 'scaled k-means on noise')
check(F16 + ' | screens[8].explain noise groups', sorted(np.bincount(KMeans(3, n_init=10, random_state=0).fit(Zn).labels_).tolist()) == [int(v) for v in nums(e8)[-3:]], 'sizes at k=3')
ex6 = nums(at(F16, 'screens[6].explain.text'))
for meth in ('single', 'complete', 'average'):
    h = linkage(squareform(D5), meth)[:, 2]
    check(F16 + ' | screens[6].explain heights, ' + meth, all(any(abs(v - x) < 1e-9 for x in ex6) for v in h[1:]), 'merge heights %s' % h)
check(F16 + ' | screens[7].widget cut at 0.70', (int((linkage(squareform(D5), 'complete')[:, 2] > 0.70).sum()) + 1, int((linkage(squareform(D5), 'single')[:, 2] > 0.70).sum()) + 1) == (at(F16, 'screens[7].widget.answer'), at(F16, 'screens[7].widget.wrong[0].value')), 'groups under complete and single linkage')

x1 = at(F16, 'screens[9].feedback.byKey.x1'); m9 = re.search(r'the mean, (\d+) for (\d+), (\d+), (\d+), whose median is (\d+)', x1)
check(F16 + ' | screens[9].feedback.byKey.x1 example separates the mean from the median (fix pass)', bool(m9) and float(m9.group(1)) == np.mean([float(v) for v in m9.group(2, 3, 4)]) and float(m9.group(5)) == np.median([float(v) for v in m9.group(2, 3, 4)]) and m9.group(1) != m9.group(5), x1[-70:])

# ---------------------------------------------------------------------------------------------------------
# 4. l17: a small network. Network scores differ a little between runtimes (the lesson says so); the page-runtime values of
#    the lesson were checked in Pyodide through tools/code-runner.mjs (see the audit file). Here: seed and width behaviour.
F17 = 'l17-a-small-network'
def mlp(h, seed, tr, te, alpha=0.01):
    m = MLPClassifier(hidden_layer_sizes=(h,), solver='lbfgs', alpha=alpha, random_state=seed, max_iter=500).fit(*tr)
    return m.score(*tr), m.score(*te)
RT, RE = (Xr, yr), (Xq, yq)
bars17 = at(F17, 'screens[8].canvas.state.values')
for h in ('1', '2', '3', '8', '64'):
    check(F17 + ' | screens[8] bar, %s units (seed 0, within 4 rows of this runtime)' % h, abs(bars17[h] - mlp(int(h), 0, RT, RE)[1]) <= 4 / 300 + 1e-9, 'bar %s, native %.4f' % (bars17[h], mlp(int(h), 0, RT, RE)[1]))
fc = at(F17, 'screens[8].feedback.correct')
m_ = re.search(r'One or two units stay near (\d\.\d+); three jump to (\d\.\d+)', fc)
NS = 8 if FAST else 20
two = [mlp(2, s, RT, RE)[1] for s in range(1, NS + 1)]; three = [mlp(3, s, RT, RE)[1] for s in range(1, NS + 1)]
if m_:
    near = sum(abs(v - float(m_.group(1))) <= 0.05 for v in two)
    check(F17 + ' | screens[8].feedback.correct "two units stay near %s" (fresh model seeds)' % m_.group(1), near > NS / 2, 'two units on seeds 1 to %d: %d near %s; median %.3f, range %.3f to %.3f' % (NS, near, m_.group(1), np.median(two), min(two), max(two)))
    near3 = sum(abs(v - float(m_.group(2))) <= 0.05 for v in three)
    check(F17 + ' | screens[8].feedback.correct "three jump to %s" (fresh model seeds)' % m_.group(2), near3 >= 0.9 * NS, 'three units on seeds 1 to %d: %d near %s, %d at 0.93 or more' % (NS, near3, m_.group(2), sum(v >= 0.93 for v in three)))
# fix pass: the line now names seed 0 and gives the spread over seeds 0 to 19 (page runtime, tools/code-runner.mjs: two units
# 0.5067 to 0.8367, three 0.7667 to 0.9733 with 9 of 20 at 0.93 or more, eight 0.9533 to 0.9733; natively the same ranges)
m2 = re.search(r'With seed 0, one or two units score near (\d\.\d+), three (\d\.\d+) and eight (\d\.\d+)\. Over seeds 0 to (\d+), two units score (\d\.\d+) to (\d\.\d+) and three (\d\.\d+) to (\d\.\d+)\. Eight score (\d\.\d+) to (\d\.\d+)', fc)
check(F17 + ' | screens[8].feedback.correct names its seed (fix pass)', bool(m_) or bool(m2), 'line "%s"' % fc[:90])
check(F17 + ' | screens[8].prose names seed 0 (fix pass)', 'test accuracy at seed 0' in at(F17, 'screens[8].prose'), 'prose')
if m2:
    g2 = [float(v) for v in m2.groups()]; S2 = range(0, int(g2[3]) + 1) if not FAST else range(0, 6)
    sp2 = {h: [mlp(h, s, RT, RE)[1] for s in S2] for h in (2, 3, 8)}
    for i, h in ((0, 2), (1, 3), (2, 8)):
        check(F17 + ' | screens[8].feedback.correct seed 0, %d units' % h, abs(sp2[h][0] - g2[i]) <= 0.02 if h < 3 else abs(sp2[h][0] - g2[i]) <= 4 / 300 + 0.005, 'native %.4f, stated %s' % (sp2[h][0], g2[i]))
    if not FAST:
        for (lo_, hi_), h in (((g2[4], g2[5]), 2), ((g2[6], g2[7]), 3), ((g2[8], g2[9]), 8)):
            check(F17 + ' | screens[8].feedback.correct %d units over seeds 0 to %d span %s to %s' % (h, g2[3], lo_, hi_), abs(min(sp2[h]) - lo_) <= 4 / 300 + 0.005 and abs(max(sp2[h]) - hi_) <= 4 / 300 + 0.005,
                  'native %.4f to %.4f' % (min(sp2[h]), max(sp2[h])))
        k3 = sum(v >= 0.93 for v in sp2[3])
        check(F17 + ' | screens[8].explain "three units find that triangle on only some seeds"', 0.2 * len(S2) <= k3 <= 0.8 * len(S2), 'three units at 0.93 or more on %d of %d seeds' % (k3, len(S2)))
ex8 = at(F17, 'screens[8].explain.text')
m3 = re.search(r'seed 0 stops at (\d\.\d+) and seed 1 reaches (\d\.\d+)', ex8)
if m3:
    check(F17 + ' | screens[8].explain seed 0 and seed 1 with three units', abs(mlp(3, 0, RT, RE)[1] - float(m3.group(1))) <= 0.006 and abs(mlp(3, 1, RT, RE)[1] - float(m3.group(2))) <= 0.006, 'native %.4f, %.4f' % (mlp(3, 0, RT, RE)[1], mlp(3, 1, RT, RE)[1]))
one = [mlp(1, s, RT, RE)[1] for s in range(1, NS + 1)]; eight = [mlp(8, s, RT, RE)[1] for s in range(0, 6)]
check(F17 + ' | screens[8].explain one unit cannot close a region', max(one) < 0.75, 'one unit, best of %d seeds %.3f' % (NS, max(one)))
check(F17 + ' | screens[8] eight units 0.96 to 0.97', min(eight) >= 0.95, 'eight units over six seeds %.3f to %.3f' % (min(eight), max(eight)))
NT, NE = make_noise(300, 4), make_noise(300, 5)
has(F17, 'screens[9].prose', round(float(NE[1].mean()), 2), 0.001, 'test base rate')
for r in at(F17, 'screens[9].canvas.params.rows'):
    tr_, te_ = mlp(8, int(r[0]), NT, NE)
    check(F17 + ' | screens[9] table seed %s (within 4 rows of this runtime, as the screen says)' % r[0], abs(float(r[1]) - tr_) <= 4 / 300 + 1e-9 and abs(float(r[2]) - te_) <= 4 / 300 + 1e-9, 'table %s, %s; native %.4f, %.4f' % (r[1], r[2], tr_, te_))
w64 = [mlp(64, s, NT, NE) for s in range(3)]; w8 = [mlp(8, s, NT, NE) for s in range(3)]
check(F17 + ' | screens[9].options[3].why 64 units: training up, test near 0.5', all(a[0] > b[0] for a, b in zip(w64, w8)) and all(abs(a[1] - 0.5) < 0.06 for a in w64), '64 units %s' % [(round(a, 3), round(b, 3)) for a, b in w64])
N = 5 if FAST else 15; gap = []
for s in range(400, 400 + N):
    tr, te = make_noise(300, s), make_noise(300, s + 500)
    gap.append(mlp(8, 0, tr, te)[1] - max(te[1].mean(), 1 - te[1].mean()))
check(F17 + ' | screens[9] no edge over the base rate on noise (fresh seeds)', np.mean(gap) < 0.01, 'mean test accuracy minus base rate %.3f over %d fresh samples' % (np.mean(gap), N))
has(F17, 'screens[1].explain.text', round(sig(-2), 4)); has(F17, 'screens[1].explain.text', round(sig(2), 4))
has(F17, 'screens[3].explain.text', 10 * 16 + 16 + 16 * 16 + 16 + 16 + 1, 0.5, '10-16-16-1 parameters')
has(F17, 'screens[6].explain.text', .5 * (2.5 * 2.5 * 2 - 3) ** 2, 0.0006, 'loss at step 0.5')
has(F17, 'quiz[3].explain.text', 2, 0.01, '2e8 ratio'); check(F17 + ' | quiz[3].explain ratio', abs(2_000_000 / 0.01 - 2e8) < 1, 'volume over return')

# ---------------------------------------------------------------------------------------------------------
# 5. l18: splines
F18 = 'l18-bending-the-line'
x, y = make_impact(200, 21); xt, yt = make_impact(200, 22)
lin = LinearRegression().fit(x[:, None], y)
has(F18, 'screens[0].prose', round(lin.score(xt[:, None], yt), 4), None, 'line test R2')
cpoly = np.polyfit(x, y, 12); r2 = lambda p, t: 1 - ((t - p) ** 2).sum() / ((t - t.mean()) ** 2).sum()
has(F18, 'screens[0].prose', round(r2(np.polyval(cpoly, xt), yt), 4), None, 'degree 12 test R2')
has(F18, 'screens[0].explain.text', round(float(np.polyval(cpoly, 55)), 2), 0.02, 'polynomial at 55'); has(F18, 'screens[0].explain.text', round(10 * math.sqrt(55), 2), 0.006, 'truth at 55')
check(F18 + ' | screens[0].widget.answer', abs(at(F18, 'screens[0].widget.answer') - (lin.intercept_ + lin.coef_[0])) < 0.006, 'line at 1: %.3f' % (lin.intercept_ + lin.coef_[0]))
def ls(kn):
    A = np.column_stack([np.ones(len(x)), x] + [np.maximum(0, x - c) for c in kn]); return np.linalg.lstsq(A, y, rcond=None)[0]
c2 = ls([5, 20])
check(F18 + ' | screens[2].question coefficients', all(any(abs(v - c) < 0.0006 for v in nums(at(F18, 'screens[2].question'))) for c in c2[1:]), 'least squares with knots 5, 20: %s' % c2.round(3))
has(F18, 'screens[2].explain.text', round(c2[0] + c2[1], 2), 0.006, 'two-knot prediction at 1')
sp = lambda k, X=x, Y=y, **kw: make_pipeline(SplineTransformer(n_knots=k, degree=3, **kw), LinearRegression()).fit(X[:, None], Y)
b18 = at(F18, 'screens[5].canvas.state.values')
for k in ('2', '3', '5', '10', '40'):
    m = sp(int(k)); check(F18 + ' | screens[5] bars n_knots=' + k, [b18['train'][k], b18['test'][k]] == [round(m.score(x[:, None], y), 4), round(m.score(xt[:, None], yt), 4)], 'training and test R2')
trn = [sp(k).score(x[:, None], y) for k in range(2, 41)]
drops = [(k + 3, trn[k] - trn[k + 1]) for k in range(len(trn) - 1) if trn[k + 1] < trn[k] - 1e-9]
for path in ('screens[5].widget.options[1].why', 'summary.ideas[1]'):
    if re.search(r'[Mm]ore knots always fit the training rows better', at(F18, path)):
        check(F18 + ' | ' + path + ' "always"', not drops, 'on the lesson\'s own rows training R2 falls when n_knots goes to %s (largest fall %.5f at %d): evenly spaced knot sets are not nested' % ([k for k, _ in drops][:8], max(d for _, d in drops), max(drops, key=lambda t: t[1])[0]))
if 'only rises' in at(F18, 'screens[5].widget.options[0].text'):
    check(F18 + ' | screens[5].widget.options[0].text "training R2 only rises"', not drops, 'training R2: n_knots 6 gives %.5f, 7 gives %.5f' % (trn[4], trn[5]))
N = 10 if FAST else 30; nonmono = 0
for s in range(600, 600 + N):
    xa, ya = make_impact(200, s); t_ = [sp(k, xa, ya).score(xa[:, None], ya) for k in range(2, 41)]
    nonmono += (np.diff(t_) < -1e-9).any()
note(F18 + ' | screens[5]', 'fresh impact samples whose training R2 falls somewhere between 2 and 40 knots: %d of %d' % (nonmono, N))
# fix pass: the claims now are "rises at each bar", "test fit falls after 3 knots" and "adding knots to those already
# there never lowers training R2". SplineTransformer's uniform knots for k are a subset of those for 2k - 1 (nested spaces).
if 'rises at each bar' in at(F18, 'screens[5].widget.options[0].text'):
    tb = [b18['train'][k] for k in ('2', '3', '5', '10', '40')]
    check(F18 + ' | screens[5].widget.options[0].text training R2 rises across the five bars', all(a < b for a, b in zip(tb, tb[1:])), 'bars %s' % tb)
if 'test fit falls after 3 knots' in at(F18, 'screens[5].widget.options[1].why'):
    te_ = [b18['test'][k] for k in ('3', '5', '10', '40')]
    check(F18 + ' | screens[5].widget.options[1].why test fit falls after 3 knots', all(a > b for a, b in zip(te_, te_[1:])) and te_[0] == max(b18['test'].values()), 'test bars %s' % te_)
if 'Adding knots to those already there never lowers training $R^2$' in at(F18, 'summary.ideas[1]'):
    kn_ok = all(np.allclose(SplineTransformer(n_knots=k).fit(x[:, None]).bsplines_[0].t[3:-3][::1], SplineTransformer(n_knots=2 * k - 1).fit(x[:, None]).bsplines_[0].t[3:-3][::2]) for k in range(2, 21))
    nest = all(trn[2 * k - 1 - 2] >= trn[k - 2] - 1e-12 for k in range(2, 21))
    bad_ = 0
    for s in range(600, 600 + (5 if FAST else 30)):
        xa, ya = make_impact(200, s)
        bad_ += any(sp(2 * k - 1, xa, ya).score(xa[:, None], ya) < sp(k, xa, ya).score(xa[:, None], ya) - 1e-9 for k in (2, 3, 5, 10))
    check(F18 + ' | summary.ideas[1] nested knots never lower training R2 (lesson rows and fresh samples)', kn_ok and nest and bad_ == 0, 'knot sets nested %s; lesson rows %s; fresh samples with a fall %d' % (kn_ok, nest, bad_))
vals = {k: sp(k, x[:150], y[:150]).score(x[150:, None], y[150:]) for k in (2, 3, 5, 10, 40)}
e5 = at(F18, 'screens[5].explain.text')
check(F18 + ' | screens[5].explain validation picks 5', max(vals, key=vals.get) == 5 and round(vals[5], 4) in nums(e5) and round(vals[3], 4) in nums(e5), 'validation R2 %s' % {k: round(v, 4) for k, v in vals.items()})
has(F18, 'screens[5].explain.text', round(float(sp(5, extrapolation='linear').predict([[55]])[0]), 2), 0.006, 'linear tail at 55')
has(F18, 'quiz[2].explain.text', round(make_pipeline(SplineTransformer(n_knots=40, degree=3), Ridge(alpha=1)).fit(x[:, None], y).score(xt[:, None], yt), 4), None, 'ridge on 40 knots')
check(F18 + ' | screens[3] 7 columns', SplineTransformer(n_knots=5, degree=3).fit_transform(x[:, None]).shape[1] == at(F18, 'screens[3].widget.answer'), 'SplineTransformer columns')
tab = at(F18, 'screens[8].canvas.params.rows')
for inter, col in ((0.0, 1), (1.0, 2)):
    Xa, ya = make_additive(300, 31, inter); Xb, yb = make_additive(300, 32, inter)
    check(F18 + ' | screens[8] linear, interaction %s' % inter, float(tab[0][col]) == round(LinearRegression().fit(Xa, ya).score(Xb, yb), 4), 'linear test R2')
    for row, k in ((1, 5), (2, 10), (3, 20)):
        if tab[row][col]:
            check(F18 + ' | screens[8] additive %d knots, interaction %s' % (k, inter), float(tab[row][col]) == round(make_pipeline(SplineTransformer(n_knots=k, degree=3), LinearRegression()).fit(Xa, ya).score(Xb, yb), 4), 'additive test R2')
N = 10 if FAST else 30; r_ = []
for s in range(500, 500 + N):
    Xa, ya = make_additive(300, s, 1.0); Xb, yb = make_additive(300, s + 500, 1.0)
    r_.append([make_pipeline(SplineTransformer(n_knots=k, degree=3), LinearRegression()).fit(Xa, ya).score(Xb, yb) for k in (5, 10, 20)])
r_ = np.array(r_)
check(F18 + ' | screens[8] knots do not repair an interaction (fresh seeds)', r_.max() < 0.5 and r_[:, 0].mean() > r_[:, 1].mean() > r_[:, 2].mean(), 'mean test R2 at 5, 10, 20 knots %s, best %.3f' % (r_.mean(0).round(3), r_.max()))
m5 = sp(5); sgrid = np.arange(2.5, 3.5, 0.001); sav = m5.predict(sgrid[:, None]) - m5.predict(sgrid[:, None] / 2)
check(F18 + ' | screens[10].widget.answer', abs(sgrid[np.argmax(sav > 5)] - at(F18, 'screens[10].widget.answer')) <= at(F18, 'screens[10].widget.tol.abs'), 'fitted saving crosses 5 bp at %.3f' % sgrid[np.argmax(sav > 5)])
check(F18 + ' | screens[10].widget.wrong law', abs((5 / (10 * (1 - 1 / math.sqrt(2)))) ** 2 - at(F18, 'screens[10].widget.wrong[0].value')) <= 0.03, 'law crossing %.3f' % (5 / (10 * (1 - 1 / math.sqrt(2)))) ** 2)
has(F18, 'screens[10].explain.text', 5 / (lin.coef_[0] / 2), 0.06, 'line saving reaches 5')
q2 = at(F18, 'quiz[1].explain.text'); has(F18, 'quiz[1].explain.text', 216.23 - 85.13, 0.6, 'disagreement'); has(F18, 'quiz[1].widget.options[2].why', 216.23 - 74.16, 0.6, 'polynomial error')

# ---------------------------------------------------------------------------------------------------------
# 6. l19: which learner
F19 = 'l19-which-learner'
NAMES = {'logistic': 'logistic', 'k-NN': 'knn', 'SVM': 'svm', 'network': 'net', 'additive': 'additive'}
tab = {r[0]: dict(zip(['logistic', 'k-NN', 'SVM', 'network', 'additive'], map(float, r[1:]))) for r in at(F19, 'screens[5].canvas.params.rows')}
cell = lambda p, n, P=PROBLEMS: round(LEARNERS[n]().fit(P[p][0], P[p][1]).score(P[p][2], P[p][3]), 4)
for p in tab:
    for col, n in NAMES.items():
        v = cell(p, n)
        if n == 'net': check(F19 + ' | screens[5] table %s, network (band: runtimes differ; page value checked in Pyodide)' % p, abs(tab[p][col] - v) <= 0.03, 'table %s, native %s' % (tab[p][col], v))
        else: check(F19 + ' | screens[5] table %s, %s' % (p, col), tab[p][col] == v, 'table %s, recomputed %s' % (tab[p][col], v))
e3 = at(F19, 'screens[3].explain.text'); N = 12 if FAST else 40; res = []
for i in range(N):
    tr, te = make_wide(60, 100 + 2 * i), make_wide(300, 101 + 2 * i)
    res.append([round(LEARNERS[n]().fit(*tr).score(*te), 4) for n in ('logistic', 'knn', 'svm', 'net', 'additive')])
res = np.array(res); last = int((res[:, 1][:, None] < np.delete(res, 1, 1)).all(1).sum())
if not FAST:
    check(F19 + ' | screens[3].explain "averages 0.86 and comes last in 35" of 40 other seed pairs', abs(res[:, 1].mean() - 0.86) < 0.01 and abs(last - 35) <= 4, 'k-NN mean %.3f, strictly last in %d of %d' % (res[:, 1].mean(), last, N))
check(F19 + ' | screens[3].explain "the other four average between 0.90 and 0.93"', all(0.895 <= v <= 0.935 for v in np.delete(res, 1, 1).mean(0)), 'means [logistic, svm, net, additive] %s' % np.delete(res, 1, 1).mean(0).round(3))
if 'distance-based learners most' in at(F19, 'summary.ideas[1]'):
    note(F19 + ' | summary.ideas[1]', '"distance-based learners" (plural): over %d fresh wide samples k-NN averages %.3f but the RBF SVM %.3f, level with logistic %.3f and the network %.3f' % (N, res[:, 1].mean(), res[:, 2].mean(), res[:, 0].mean(), res[:, 3].mean()))
if 'hurt nearest neighbours most, on average over samples' in at(F19, 'summary.ideas[1]'):  # fix pass
    check(F19 + ' | summary.ideas[1] nearest neighbours hurt most on wide data (fresh seeds)', res.mean(0).argmin() == 1 and np.delete(res, 1, 1).mean(0).min() - res[:, 1].mean() > 0.02,
          'means [logistic, k-NN, svm, net, additive] %s' % res.mean(0).round(3))
N = 8 if FAST else 30; d_ = []
for i in range(N):
    tr, te = make_noise(300, 200 + 2 * i), make_noise(300, 201 + 2 * i); base = max(te[1].mean(), 1 - te[1].mean())
    d_.append([LEARNERS[n]().fit(*tr).score(*te) - base for n in LEARNERS])
check(F19 + ' | screens[4].explain on noise no learner beats the base rate (fresh seeds)', np.array(d_).mean(0).max() < 0.005, 'mean accuracy minus base rate %s' % np.array(d_).mean(0).round(3))
N = 6 if FAST else 20; q_ = []
for i in range(N):
    tr, te = make_quadrants(300, 300 + 2 * i), make_quadrants(300, 301 + 2 * i)
    q_.append([LEARNERS[n]().fit(*tr).score(*te) for n in ('logistic', 'additive', 'knn', 'svm')])
q_ = np.array(q_)
check(F19 + ' | screens[2] an interaction breaks the linear and additive models (fresh seeds)', q_[:, :2].max() < 0.7 and q_[:, 2:].min() > 0.78, 'logistic, additive at most %.3f; k-NN, SVM at least %.3f' % (q_[:, :2].max(), q_[:, 2:].min()))
# rings on the two further seed pairs of quiz[0]
qz = [v for v in nums(at(F19, 'quiz[0].prose')) if v < 1]  # round 2 fix pass: the prose now names the seeds 9 to 12
for (a, b), vals_ in (((9, 10), qz[:4]), ((11, 12), qz[4:8])):
    tr, te = make_rings(300, a), make_rings(300, b); got = [round(LEARNERS[n]().fit(*tr).score(*te), 4) for n in ('knn', 'svm', 'net', 'additive')]
    check(F19 + ' | quiz[0].prose rings on seeds %d, %d' % (a, b), all(abs(g - v) <= (0.03 if i == 2 else 1e-9) for i, (g, v) in enumerate(zip(got, vals_))), 'prose %s, recomputed %s (network within a band)' % (vals_, got))
# validation picks of screens[8]
def pick(p, nv):
    X, yv = PROBLEMS[p][0], PROBLEMS[p][1]
    return {n: round(LEARNERS[n]().fit(X[:-nv], yv[:-nv]).score(X[-nv:], yv[-nv:]), 4) for n in ('logistic', 'additive', 'knn', 'svm')}
vs = pick('street', 100); vn = pick('noise', 100)
check(F19 + ' | screens[8].explain street tie at 0.97', vs['logistic'] == vs['knn'] == 0.97 and '0.97' in at(F19, 'screens[8].explain.text'), 'validation %s' % vs)
check(F19 + ' | screens[8].explain noise picks k-NN at 0.51', max(vn, key=vn.get) == 'knn' and vn['knn'] == 0.51, 'validation %s' % vn)
# screens[6]: which fits read the units (bare learners, one feature times 1000)
BARE = {'logistic regression': lambda: LogisticRegression(), '15-nearest neighbours': lambda: KNeighborsClassifier(15), 'RBF SVM': lambda: SVC(C=1, gamma='scale', probability=False),
        '8-unit network': lambda: MLPClassifier(hidden_layer_sizes=(8,), solver='lbfgs', alpha=0.01, random_state=0, max_iter=500),
        'additive model': lambda: make_pipeline(SplineTransformer(n_knots=5), LogisticRegression(max_iter=2000))}
SC = np.array([1000., 1.]); fitc = {}; scorec = {}
for name, mk in BARE.items():
    dmax = 0; sc = 0
    for p in ('street', 'rings', 'quadrants'):
        Xa, ya, Xb, yb = PROBLEMS[p]; a, b = mk().fit(Xa, ya), mk().fit(Xa * SC, ya)
        fa = a.decision_function(Xb) if hasattr(a, 'decision_function') else a.predict_proba(Xb)[:, 1]; fb = b.decision_function(Xb * SC) if hasattr(b, 'decision_function') else b.predict_proba(Xb * SC)[:, 1]
        dmax = max(dmax, float(np.abs(fa - fb).max())); sc += a.score(Xb, yb) != b.score(Xb * SC, yb)
    fitc[name] = dmax > 1e-6; scorec[name] = sc
for r in at(F19, 'screens[6].widget.rows'):
    check(F19 + ' | screens[6] "%s": fit depends on units = %s' % (r[0], r[1]['answer']), fitc[r[0]] == (r[1]['answer'] == 'yes'), 'bare fit changes with the units: %s' % fitc[r[0]])
check(F19 + ' | screens[6].question asks about the bare fit (fix pass)', 'Without a scaler in front' in at(F19, 'screens[6].question') and "learner's fit change" in at(F19, 'screens[6].question'), at(F19, 'screens[6].question')[:90])
if 'score change' in at(F19, 'screens[6].question'):
    note(F19 + ' | screens[6].question', 'asks whether the SCORE changes: bare logistic regression changes its fit but its test accuracy on %d of 3 panels (street, rings, quadrants; one feature times 1000); and every learner of this lesson sits after StandardScaler (screens[0].prose), where no score changes' % scorec['logistic regression'])
has(F19, 'screens[4].hints[1].text', math.sqrt(.55 * .45 / 300), 0.00006, 'standard error'); has(F19, 'summary.formula.note', round(tstat(.5567, .55, 300), 2), 0.006, 't')
check(F19 + ' | screens[9] rows per feature', abs(750 / 20 - nums(at(F19, 'screens[9].hints[1].text'))[0]) <= 0.5, '750 / 20 = 37.5')

# ---------------------------------------------------------------------------------------------------------
# 7. review, homework, problems: stated numbers beyond the keys
has('review-4', 'items[8].widget.options[2].why', 25 * 64 + 64 + 64 + 1, 30, 'about 1,700 parameters'); has('review-4', 'items[8].widget.options[3].why', 25 * (10 + 3 - 1), 0.5, 'spline columns')
has('homework-4', 'items[8].model', 2 * 64 + 64 + 64 * 5 + 5, 0.5, 'parameters'); has('homework-4', 'items[2].parts[1].explain.text', round(sig(3.5), 2), 0.006, 'sigma(3.5)')
Xr7, yr7 = make_rings(300, 7); s1 = SVC(kernel='rbf', C=1, gamma=1).fit(Xr7, yr7)
has('homework-4', 'items[7].explain.text', len(s1.support_), 0.5, 'support vectors'); has('homework-4', 'items[7].explain.text', round(float(s1.decision_function([[0, 0]])[0]), 2), 0.006, 'f at the centre')
m_h = re.search(r'\$\\gamma = 1\$ and \$\\gamma = 0\.5\$', at('homework-4', 'items[7].prose'))
check('homework-4 | items[7].prose gammas match the prelude', bool(m_h) and 'gamma=1)' in at('homework-4', 'items[7].widget.prelude') and 'gamma=0.5)' in at('homework-4', 'items[7].widget.prelude'), 'prelude fits')
has('problems-4', 'items[2].parts[3].explain.text', 2 * (0.596 * 8 - 1) + 1, 0.0006, 'new prediction'); has('problems-4', 'items[2].parts[3].explain.text', 0.5 * (2 * (0.596 * 8 - 1) + 1 - 10) ** 2, 0.006, 'new loss')
has('problems-4', 'items[3].parts[1].explain.text', 300 / 129, 0.05, 'rows per parameter'); has('problems-4', 'items[3].parts[3].explain.text', (3 / 1.95) ** 2, 0.05, 'ratio of rows')

# ---------------------------------------------------------------------------------------------------------
# 8. code widgets: solution, starter, mutants, routing of byKey lines, test counts in `how`
# round 2 fix pass: l17 s8 tests 2 and 3 have byKey lines for an omitted random_state; the widget's mutants pin that program with np.random.seed
for _m in at(*H).get('mutants', []):
    M[H].append(('omit-seed-%d' % _m['test'], _m['symptom'], _m['source'])); TESTN_MUTANT[(H, 'test-%d' % _m['test'])] = 'omit-seed-%d' % _m['test']
for (f, p), muts in M.items():
    spec = at(f, p); par = at(f, p.rsplit('.', 1)[0]); bk = par.get('feedback', {}).get('byKey', {})
    site = '%s | %s' % (f, p)
    check(site + ' solution passes', grade(spec, spec['solution']) is None, 'model solution fails %s' % grade(spec, spec['solution']))
    check(site + ' starter fails', grade(spec, spec['starter']) is not None, 'starter passes')
    mh = re.search(r'Check runs (\d+) hidden tests', spec.get('how', ''))
    check(site + '.how test count', bool(mh) and int(mh.group(1)) == len(spec['tests']), 'how says %s, tests %d' % (mh and mh.group(1), len(spec['tests'])))
    keys = {name: grade(spec, src) for name, what, src in muts}
    what_ = {name: what for name, what, src in muts}
    for name, k in keys.items():
        if ((f, p), name) in EQUIVALENT:
            check(site + ' equivalent program "%s" passes' % name, k is None, 'a correct variant (%s) fails %s' % (what_[name], k))
        elif ((f, p), name) in MUST_FAIL:
            if k is None: note(site, 'TEST GAP: wrong program "%s" (%s) passes every hidden test' % (name, what_[name]))
        else:
            check(site + ' mutant "%s" fails' % name, k is not None, 'wrong program (%s) passes every hidden test' % what_[name])
    if 'error' in bk and bk['error'].startswith('Your code did not load'):  # fix pass: load-only line; a syntax slip must reach it
        sol = spec['solution']; mdef = re.search(r'^def [^\n]*\):\n', sol, re.M)
        slip = sol[:mdef.end() - 2] + '\n' + sol[mdef.end():]
        check(site.replace('.widget', '.feedback.byKey.error') + ' load-only line reached by a syntax slip', grade(spec, slip) == 'error', 'the def line without its colon gives %s' % grade(spec, slip))
    elif 'error' in bk:
        k = keys[ERR_MUTANT[(f, p)]]
        check(site.replace('.widget', '.feedback.byKey.error'), k == 'error','the line "%s" names a run-time mistake (%s); the page gives key %s for it, never "error" (which fires only when the code does not load)' % (bk['error'][:70], what_[ERR_MUTANT[(f, p)]], k))
    for tk in [k for k in bk if k.startswith('test-')]:
        mname = TESTN_MUTANT.get(((f, p), tk))
        check(site.replace('.widget', '.feedback.byKey.' + tk), mname is not None and keys[mname] == tk, 'named mistake first fails %s' % (mname and keys[mname]))
        others = [n for n, k in keys.items() if k == tk and n != mname]
        if others: note(site.replace('.widget', '.feedback.byKey.' + tk), 'also reached by %s' % ', '.join('"%s" (%s)' % (n, what_[n]) for n in others))
# proposed extra tests close the gaps: the solution passes and the named wrong program fails
EXTRA = {(Cc, 'fixed-100'): {'call': 'list(pick_gamma(Xr_tr, yr_tr, 0.1, n_val=30))', 'compare': 'isclose'},
         (D, 'inertia-nearest'): {'call': 'inertia(S, [1, 1, 1, 0, 0, 0], [[12], [34]])', 'compare': 'isclose'},
         (G, 'guard-on-w1'): {'call': 'list(gd_step(-0.5, 2, -2, 3, 0.1))', 'compare': 'isclose'}}
for ((f, p), name), t in EXTRA.items():
    spec = dict(at(f, p)); g = {}
    exec(spec.get('prelude', ''), g); exec(spec['solution'], g); val = eval(t['call'], g)
    t = dict(t, expect=repr(val)); src = [s for n, w, s in M[(f, p)] if n == name][0]
    spec2 = dict(spec, tests=[t])
    check('%s | %s proposed test %s' % (f, p, t['call']), grade(spec2, spec['solution']) is None and grade(spec2, src) == 'test-1' and grade(spec2, spec['starter']) is not None, 'expect %s' % t['expect'])
    # fix pass: the test is in the widget, last, with the solution's value as its expect
    last = spec['tests'][-1]
    check('%s | %s hidden test added (fix pass)' % (f, p), last['call'] == t['call'] and _close(eval(last['expect'], g), val, None), 'last test %s' % last)
# fix pass: every JSON `mutants` entry first fails its named test in this harness, and its test has a byKey line
for (f, p) in M:
    spec = at(f, p); bk = at(f, p.rsplit('.', 1)[0]).get('feedback', {}).get('byKey', {})
    for mu in spec.get('mutants', []):
        k = grade(spec, mu['source'])
        check('%s | %s.mutants test %d' % (f, p, mu['test']), k == 'test-%d' % mu['test'] and 'test-%d' % mu['test'] in bk, 'mutant (%s) gives %s' % (mu.get('symptom'), k))

print('%d checks, %d failed, %d notes' % (COUNT[0], len(FAILS), len(NOTES)))
sys.exit(1 if FAILS else 0)
