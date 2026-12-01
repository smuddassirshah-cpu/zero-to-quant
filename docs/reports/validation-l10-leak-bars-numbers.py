"""Recompute the four leak bars of validation l10-scaling-with-future screens[5] and every sentence that quotes them.

Run from the repo root with the scratchpad venv (scikit-learn 1.6.1):
    <venv>/bin/python docs/reports/validation-l10-leak-bars-numbers.py      exits 0 when every check passes.

The generator is the lesson's own `make_noise` (the prelude of screens[7]), seeds 1 to 20. Each bar is the mean over the
20 seeds of (5-fold CV R^2 with the step fitted once on all rows) minus (5-fold CV R^2 with the step refitted inside each
training fold). CV is `KFold(n_splits=5)`, unshuffled, as on screens[6] and [7].
  - Selection: make_noise(seed) (100 rows, 500 columns); SelectKBest(f_regression, k=10), then LinearRegression.
  - Scale, PCA, target encoding: make_noise(seed, n=200, p=50). Scale: StandardScaler, then Ridge(). PCA: PCA(n_components=3),
    then LinearRegression. Target encoding: a category with 40 groups of 5 rows (row i is in group i % 40); the encoder maps
    each row to its group's mean label, then LinearRegression on that one feature. Fitted on all rows, a row's encoding
    holds its own label; fitted inside the fold, the group means come from the training rows only.
Target encoding is computed by two routes: a dict of group means, and np.bincount.
Sites checked: l10 screens[5] (bars, caption, prose, explain, option and byKey lines on PCA), review-3 r-noise-select
(PCA line, the 0.74), homework-3 items[8] model answer ("added 0.45").
"""
import json, os, re, sys, warnings
warnings.simplefilter('ignore')
import numpy as np
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, 'app/content/courses/validation')
J = lambda f: json.load(open(os.path.join(C, f + '.json'), encoding='utf-8'))
L10, R3, H3 = J('l10-scaling-with-future'), J('review-3'), J('homework-3')
S5 = L10['screens'][5]
fails = []

def check(name, ok, detail=''):
    print('ok  ' if ok else 'FAIL', name, detail)
    if not ok:
        fails.append(name)

ns = {}
exec(L10['screens'][7]['widget']['prelude'], ns)
make_noise = ns['make_noise']
cv = KFold(n_splits=5)
G = 40

def te_dict(y, g, src):
    m = {k: y[src][g[src] == k].mean() for k in np.unique(g[src])}
    return np.array([m[k] for k in g])

def te_bincount(y, g, src):
    s = np.bincount(g[src], weights=y[src], minlength=G); n = np.bincount(g[src], minlength=G)
    return (s / n)[g]

def te_cv(y, g, leaky, enc):
    out = []
    for tr, ts in cv.split(y):
        z = enc(y, g, np.arange(len(y)) if leaky else tr)[:, None]
        out.append(LinearRegression().fit(z[tr], y[tr]).score(z[ts], y[ts]))
    return float(np.mean(out))

def bars(seed):
    X, y = make_noise(seed, n=200, p=50); g = np.arange(200) % G
    sc = cross_val_score(Ridge(), StandardScaler().fit_transform(X), y, cv=cv).mean() \
        - cross_val_score(Pipeline([('scale', StandardScaler()), ('model', Ridge())]), X, y, cv=cv).mean()
    pc = cross_val_score(LinearRegression(), PCA(n_components=3).fit_transform(X), y, cv=cv).mean() \
        - cross_val_score(Pipeline([('pca', PCA(n_components=3)), ('model', LinearRegression())]), X, y, cv=cv).mean()
    te_a = te_cv(y, g, True, te_dict) - te_cv(y, g, False, te_dict)
    te_b = te_cv(y, g, True, te_bincount) - te_cv(y, g, False, te_bincount)
    Xs, ys = make_noise(seed)
    lk = cross_val_score(LinearRegression(), SelectKBest(f_regression, k=10).fit_transform(Xs, ys), ys, cv=cv).mean()
    hn = cross_val_score(Pipeline([('select', SelectKBest(f_regression, k=10)), ('model', LinearRegression())]), Xs, ys, cv=cv).mean()
    return sc, pc, te_a, te_b, lk - hn

def r2(pred, y):
    return 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()

def ols_score(Ztr, ytr, Zte, yte, alpha=0.0):
    """Route B: least squares (ridge when alpha > 0) with an unpenalised intercept, in plain NumPy."""
    mz, my = Ztr.mean(axis=0), ytr.mean(); A = Ztr - mz
    b = np.linalg.solve(A.T @ A + alpha * np.eye(A.shape[1]), A.T @ (ytr - my))
    return r2(my + (Zte - mz) @ b, yte)

def route_b(seed):
    X, y = make_noise(seed, n=200, p=50); every = np.arange(200)
    def std(src): return lambda M_: (M_ - X[src].mean(axis=0)) / X[src].std(axis=0)
    def pcs(src):
        mu = X[src].mean(axis=0); V = np.linalg.svd(X[src] - mu, full_matrices=False)[2][:3]
        return lambda M_: (M_ - mu) @ V.T
    out = []
    for make, alpha in ((std, 1.0), (pcs, 0.0)):
        leak = np.mean([ols_score(make(every)(X[tr]), y[tr], make(every)(X[ts]), y[ts], alpha) for tr, ts in cv.split(X)])
        hon = np.mean([ols_score(make(tr)(X[tr]), y[tr], make(tr)(X[ts]), y[ts], alpha) for tr, ts in cv.split(X)])
        out.append(leak - hon)
    return out

B = np.array([bars(s) for s in range(1, 21)]); M = B.mean(axis=0)
print('means over seeds 1 to 20: scale %.4f, PCA %.4f, target encoding %.4f (bincount %.4f), selection %.4f' % tuple(M))
RB = np.array([route_b(s) for s in range(1, 21)])
check('scale and PCA: the NumPy route agrees with scikit-learn on every seed', np.allclose(RB, B[:, :2], atol=1e-9), 'NumPy means %.4f and %.4f' % tuple(RB.mean(axis=0)))
check('every row of 200 is in a group of 5 and each test fold holds one row of every group', all(np.bincount(np.arange(200)[ts] % G).tolist() == [1] * G for _, ts in cv.split(np.zeros(200))))
check('target encoding: both routes agree on every seed', np.allclose(B[:, 2], B[:, 3], atol=1e-12))
check('the target-encoding leak is positive on every seed, %.2f to %.2f' % (B[:, 2].min(), B[:, 2].max()), (B[:, 2] > 0).all())
vals = S5['canvas']['state']['values']
want = {'scale': round(M[0], 2) + 0.0, 'pca': round(M[1], 2), 'te': round(M[2], 2), 'sel': round(M[4], 2)}
check('bar values are the means rounded to 2 places', all(abs(vals[k] - want[k]) < 1e-9 for k in want), '%s against %s' % (vals, want))
fmt = lambda v: ('%.2f' % v).replace('-', '−')
cap = 'Scale: %s. PCA: %s. Target encoding: %s. Selection: %s.' % tuple(fmt(want[k]) for k in ('scale', 'pca', 'te', 'sel'))
check('caption states the four bars', S5['canvas']['state']['caption'] == cap, cap)
check('prose names the seeds and the encoder groups', 'seeds 1 to 20 of pure noise' in S5['prose'] and 'target encoding uses 40 groups of 5 rows' in S5['prose'])
ex = S5['explain']['text']
check('explain: scale and PCA bars, then the two large leaks', ('their bars are %s and %s' % (fmt(want['scale']), fmt(want['pca']))) in ex and ('%s and %s above the honest ones' % (fmt(want['te']), fmt(want['sel']))) in ex)
check('PCA does not inflate the score (option and byKey lines)', want['pca'] <= 0 and 'does not inflate the score here' in [o for o in S5['widget']['options'] if o['id'] == 'many'][0]['why']
      and 'does not inflate the score here' in S5['feedback']['byKey']['many'])
it = next(i for i in R3['items'] if i['id'] == 'r-noise-select')
pca_why = [o for o in it['widget']['options'] if o['id'] == 'pca'][0]['why']
check('review-3: Lesson 10 PCA bar and the 0.74', ('its bar was %s' % fmt(want['pca'])) in pca_why and ('by %s on average' % fmt(want['sel'])) in it['explain']['text'], pca_why)
hw = json.dumps(H3['items'][8], ensure_ascii=False)
check('homework-3 items[8]: "target-encoding leak added 0.45"', ("target-encoding leak added %s to CV" % fmt(want['te'])) in hw)
print('%d checks failed' % len(fails) if fails else 'all checks passed')
sys.exit(1 if fails else 0)
