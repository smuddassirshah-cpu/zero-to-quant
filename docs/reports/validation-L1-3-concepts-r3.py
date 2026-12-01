#!/usr/bin/env python3
"""Concept checks for the blind audit of validation L1 to L3, round 3 (audit session 15).

Every check loads the content JSON, pulls the string or value at its path and tests it against a
recomputation, a derivation or a seeded simulation. One line is printed per failure, then a count line.
Exit 0 only when every check passes. A check that fails because the content is wrong stays failing:
the failures at the base commit 8741223 are findings 1 to 9 of docs/reviews/audit-validation-1-3-r3.md
(finding 9, the unverified target-encoding bar, was added after the overlap read).

Run from the repo root with the venv Python of the brief (scikit-learn 1.6.1):
    python docs/reports/validation-L1-3-concepts-r3.py [--no-code] [--quick]
--no-code skips the replay of code widgets and their mutants; --quick cuts the Monte Carlo replications by 4.
The code replay runs each widget's solution, starter and mutants (those in the JSON and the auditor's own,
listed in MUTANTS below) through the same test harness as the page: prelude, source, then each hidden
test's setup and call in order, compared with `equal` or math.isclose (rel 1e-9, abs 1e-12, or the case's tol).
"""
import itertools, json, math, os, re, sys, warnings
import numpy as np
warnings.filterwarnings('ignore')
import pandas as pd
from scipy import stats, integrate
from sklearn.linear_model import LinearRegression, Ridge, LogisticRegression
from sklearn.model_selection import KFold, TimeSeriesSplit, GridSearchCV, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsRegressor, KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.pipeline import Pipeline

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'validation')
QUICK = '--quick' in sys.argv
NO_CODE = '--no-code' in sys.argv
REP = (lambda n: max(40, n // 4)) if QUICK else (lambda n: n)
_cache, FAILS, N = {}, [], [0]

def J(f):
    if f not in _cache: _cache[f] = json.load(open(os.path.join(ROOT, f + '.json'), encoding='utf-8'))
    return _cache[f]
def get(f, path):
    o = J(f)
    for part in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(part[1:-1])] if part.startswith('[') else o[part]
    return o
def nums(s):
    return [float(x.replace(',', '').replace('−', '-')) for x in re.findall(r'[-−]?\d[\d,]*\.?\d*', s.replace('$', ' ')) if re.search(r'\d', x)]
def C(name, ok, detail=''):
    N[0] += 1
    if not ok:
        FAILS.append(name); print('FAIL %s | %s' % (name, detail))
def close(a, b, tol): return abs(a - b) <= tol
def has(f, path, *needles):
    s = get(f, path); return all(n in s for n in needles)
def opt(f, path, oid):
    return next(o for o in get(f, path) if o['id'] == oid)
def wrongv(f, path, wid):
    return next(w for w in get(f, path) if w['id'] == wid)['value']

# ------------------------------------------------------------------ generators (copied from the preludes; compared with the JSON below)
def make_loans(n, p, seed):
    rng = np.random.default_rng(seed); X = rng.normal(0, 1, (n, p)).round(3)
    beta = np.zeros(p); beta[:3] = [0.6, -0.4, 0.3][:p]
    y = (2.5 + X @ beta + rng.normal(0, 0.45, n)).round(3); return X, y
def make_noise15(n, p, seed):
    rng = np.random.default_rng(seed); X = rng.normal(0, 1, (n, p)).round(3)
    y = (2.5 + rng.normal(0, 0.45, n)).round(3); return X, y
def _ma(v, w):
    c = np.cumsum(np.insert(v, 0, 0.0)); out = np.full(len(v), np.nan); out[w - 1:] = (c[w:] - c[:-w]) / w; return out
def make_vol(seed=7, n=1000, h=1, phi=0.98):
    rng = np.random.default_rng(seed); NN = n + 100; e = rng.normal(0, 1, NN); m = np.empty(NN); m[0] = e[0]
    for t in range(1, NN): m[t] = phi * m[t - 1] + 0.2 * e[t]
    v = 20 + 5 * m + rng.normal(0, 1, NN)
    X = np.column_stack([_ma(v, w)[59:59 + n] for w in (5, 20, 60)])
    y = np.array([v[t + 1:t + 1 + h].mean() for t in range(59, 59 + n)]); return X, y
def make_signals(seed=0, n=1500, p=20, brk=1000):
    rng = np.random.default_rng(seed); X = rng.normal(0, 1, (n, p)); bA = rng.normal(0, 1, p); bA /= np.linalg.norm(bA)
    bB = bA.copy(); bB[: p // 2] *= -1; y = np.empty(n); y[:brk] = X[:brk] @ bA; y[brk:] = X[brk:] @ bB
    y += rng.normal(0, 1, n); return X, y
def make_flip(seed=6, n=1500, brk=1000, b=0.25, drift=0.03):
    rng = np.random.default_rng(seed); x = rng.normal(0, 1, n); beta = np.where(np.arange(n) < brk, b, -b)
    r = drift + beta * x + rng.normal(0, 1, n); return x.reshape(-1, 1), r
def make_shift(seed, n=200, p=6):
    rng = np.random.default_rng(seed); X = rng.standard_normal((n, p)); X[n // 2:] = X[n // 2:] * 2.0 + 1.5
    beta = np.array([0.5, -0.4, 0.3] + [0.0] * (p - 3)); y = X @ beta + 2.0 * rng.standard_normal(n); return X, y
def make_noise500(seed, n=100, p=500):
    rng = np.random.default_rng(seed); return rng.standard_normal((n, p)), rng.standard_normal(n)
def make_panel(seed=5, n_firms=60, n_months=120, delist=-0.5, late=0):
    rng = np.random.default_rng(seed); mu = rng.normal(0.007, 0.006, n_firms)
    R = mu + 0.09 * rng.standard_normal((n_months, n_firms)); R[:24, n_firms - late:] = np.nan
    for j in range(n_firms):
        p = 1.0
        for t in range(n_months):
            if np.isnan(R[t, j]): continue
            p *= 1 + R[t, j]
            if p < 0.4 and t + 1 < n_months:
                R[t + 1, j] = delist; R[t + 2:, j] = np.nan; break
    return pd.DataFrame(R, columns=[f"F{j + 1:02d}" for j in range(n_firms)])
def emax(n):
    return integrate.quad(lambda x: x * n * stats.norm.pdf(x) * stats.norm.cdf(x) ** (n - 1), -12, 12)[0]
def mse_cv(model, X, y, cv): return -cross_val_score(model, X, y, cv=cv, scoring='neg_mean_squared_error')

# the copied generators must be the ones the lessons ship
for f, path, key in (('l1-holding-back', 'screens[5].widget.prelude', 'rng.normal(0, 0.45, n)'), ('l5-shuffling-lies', 'screens[6].widget.prelude', 'm[t] = phi * m[t - 1] + 0.2 * e[t]'),
                     ('l6-walking-forward', 'screens[7].widget.prelude', 'bB[: p // 2] *= -1'), ('l8-regime-shift', 'screens[3].widget.prelude', 'np.where(np.arange(n) < brk, b, -b)'),
                     ('l10-scaling-with-future', 'screens[2].widget.prelude', 'X[n // 2:] * 2.0 + 1.5'), ('l11-dead-companies', 'screens[2].widget.prelude', 'if p < 0.4 and t + 1 < n_months')):
    C('prelude %s' % f, key in get(f, path), 'generator in the JSON differs from the copy in this script')

# ================================================================== L1
f = 'l1-holding-back'
X, y = make_loans(200, 8, 11)
def tm(seed, ts):
    a, b, c, d = train_test_split(X, y, test_size=ts, random_state=seed)
    return float(np.mean((LinearRegression().fit(a, c).predict(b) - d) ** 2))
v20 = [tm(s, 0.25) for s in range(20)]
bars = [c['value'] for c in get(f, 'screens[6].canvas.params.categories')]
C('l1 S6 bars = 20 resplits', np.allclose(bars, np.round(v20, 3), atol=6e-4), str(np.round(v20, 3)))
C('l1 S0 bars = first ten', [c['value'] for c in get(f, 'screens[0].canvas.params.categories')] == bars[:10])
q = get(f, 'screens[0].question'); C('l1 S0 Ana and Ben', close(nums(q)[1], bars[3], 1e-9) and close(nums(q)[3], bars[4], 1e-9), q)
t = opt(f, 'screens[6].widget.options', 'mean')['text']; C('l1 S6 mean 0.210, spread about 0.05', close(nums(t)[1], np.mean(v20), 6e-4) and close(nums(t)[2], np.std(v20), 6e-3), t)
C('l1 S6 lowest is seed 15', int(np.argmin(v20)) == 15 and close(nums(get(f, 'screens[6].prose'))[2], min(v20), 6e-4))
t = get(f, 'screens[5].canvas.state.caption'); C('l1 S5 caption mean, sd', close(nums(t)[2], np.mean(v20[:10]), 6e-4) and close(nums(t)[3], np.std(v20[:10]), 6e-4), t)
v5 = [tm(s, 5) for s in range(10)]; p = get(f, 'screens[7].prose')
C('l1 S7 five-loan range and sd', close(nums(p)[1], min(v5), 6e-4) and close(nums(p)[2], max(v5), 6e-4) and close(nums(p)[3], np.std(v5), 6e-3) and 0.4 < np.std(v5) / np.mean(v5) < 0.6, p)
sd = get(f, 'screens[1].canvas.params.series')[0]['values']; av = get(f, 'screens[1].canvas.params.series')[1]['values']
for share, i in ((10, 0), (25, 15), (50, 40)):
    w = [tm(s, share / 100) for s in range(200)]
    C('l1 S1 series at %d%%' % share, close(sd[i], np.std(w), 6e-4) and close(av[i], np.mean(w), 6e-4), '%s %s' % (np.std(w), np.mean(w)))
h = get(f, 'screens[1].hints[2].text'); C('l1 S1 hint numbers', np.allclose(nums(h)[1::3][:2], [round(sd[0], 3), round(sd[40], 3)], atol=6e-4), h)
C('l1 S1 spread falls by more than half, average creeps up', sd[40] < sd[0] / 2 and av[40] > av[0])
s2 = nums(get(f, 'screens[8].prose'))[-3]  # sigma^2 = 0.2025
C('l1 S8 key and slips', close(get(f, 'screens[8].widget.answer'), s2 * math.sqrt(2 / 200), 5e-4) and close(wrongv(f, 'screens[8].widget.wrong', 'same'), s2 * math.sqrt(2 / 50), 5e-4)
  and close(wrongv(f, 'screens[8].widget.wrong', 'linear'), s2 * math.sqrt(2 / 50) / 4, 5e-4) and close(s2, 0.45 ** 2, 1e-12))
e = get(f, 'screens[8].explain.text'); C('l1 S8 resplit spread 0.035 is the finite-population value', close(nums(e)[6], sd[15], 6e-4) and close(sd[15], s2 * math.sqrt(2 / 50) * math.sqrt(1 - 50 / 200), 2e-3), e)
rng = np.random.default_rng(1); z = rng.normal(0, 0.45, (REP(40000), 50)); C('l1 S8 sd of a test MSE (MC)', close(np.std((z ** 2).mean(1)), s2 * math.sqrt(2 / 50), 1.5e-3))
C('l1 quiz4 key and slip', close(get(f, 'quiz[3].widget.answer'), 2 * s2 ** 2 / 0.01 ** 2, 5) and close(get(f, 'quiz[3].widget.wrong')[0]['value'], math.sqrt(2 * s2 ** 2 / 0.01 ** 2), 1))
p = get(f, 'screens[11].prose'); C('l1 S11 best of 20 sits 1.87 sds up', close(nums(p)[-1], emax(20), 6e-3) and close(get(f, 'screens[11].widget.answer'), 0.6 + emax(20) * 0.4, 0.01)
  and close(wrongv(f, 'screens[11].widget.wrong', 'nosd'), 0.6 + 1.87, 0.011), p)
order = np.random.default_rng(0).permutation(10).tolist(); C('l1 S4 canvas is the seed-0 permutation', get(f, 'screens[4].canvas.params.cells') == order, str(order))
C('l1 S3 table 60/20/20 of 400', [r[2]['answer'] for r in get(f, 'screens[3].widget.rows')] == [240, 80, 80, 1])
C('l1 quiz2 70/15/15 of 500', get(f, 'quiz[1].widget.answer') == 75 and wrongv(f, 'quiz[1].widget.wrong', 'both') == 150)

# ================================================================== L2
f = 'l2-rotating-folds'
idx = np.arange(20); np.random.RandomState(0).shuffle(idx)
C('l2 S2 shuffled order', [int(x) for x in nums(get(f, 'screens[2].prose').split('order is')[1])] == (idx + 1).tolist(), str((idx + 1).tolist()))
cell = lambda k: 'r%dc%d' % (k // 5 + 1, k % 5 + 1)
folds = [sorted(cell(k) for k in te) for _, te in KFold(5, shuffle=True, random_state=0).split(np.zeros(20))]
C('l2 S1/S2 fold cells', [sorted(x) for x in get(f, 'screens[1].canvas.state.params.ids')] == folds and sorted(get(f, 'screens[2].widget.answer')) == folds[2]
  and sorted(get(f, 'screens[2].widget.wrong')[0]['set']) == [cell(k) for k in range(8, 12)] and cell(6) in folds[1])
X, y = make_loans(200, 3, 7); rows = get(f, 'screens[5].canvas.params.rows')
for r, k in zip(rows, (2, 5, 10, 200)):
    C('l2 S5 table k=%d' % k, close(float(r[2]), mse_cv(LinearRegression(), X, y, KFold(k, shuffle=True, random_state=0)).mean(), 6e-5))
q2 = get(f, 'quiz[2].prose'); r2 = [mse_cv(LinearRegression(), X, y, KFold(2, shuffle=True, random_state=s)).mean() for s in range(5)]
r10 = [mse_cv(LinearRegression(), X, y, KFold(10, shuffle=True, random_state=s)).mean() for s in range(5)]
C('l2 quiz3 seed ranges', np.allclose([nums(q2)[i] for i in (3, 4, 6, 7)], [min(r2), max(r2), min(r10), max(r10)], atol=6e-5) and close(160 / 180, nums(get(f, 'quiz[2].explain.text'))[-1] / 100, 6e-3), q2)
def loo(X, y):
    A = np.column_stack([np.ones(len(y)), X]); H = A @ np.linalg.pinv(A); return np.mean(((y - H @ y) / (1 - np.diag(H))) ** 2)
def kf(X, y, k, seed):
    A = np.column_stack([np.ones(len(y)), X])
    return np.mean([np.mean((A[te] @ np.linalg.lstsq(A[tr], y[tr], rcond=None)[0] - y[te]) ** 2) for tr, te in KFold(k, shuffle=True, random_state=seed).split(A)])
C('l2 S9 closed-form LOO = the lesson value', close(loo(X, y), float(rows[3][2]), 6e-5))
L, F5 = [], []
for s in range(REP(3000)):
    Xs, ys = make_loans(200, 3, 10_000 + s); L.append(loo(Xs, ys)); F5.append(kf(Xs, ys, 5, s))
ratio = np.std(L) / np.std(F5)
C('l2 S5 LOO spreads a percent or two less than 5-fold (MC over datasets)', 0.955 < ratio < 0.995 and 'a percent or two less' in get(f, 'screens[5].explain.text'), 'ratio %.4f' % ratio)
p1 = math.comb(240, 15) / math.comb(300, 15); pu = sum((-1) ** (j + 1) * math.comb(5, j) * math.comb(300 - 60 * j, 15) / math.comb(300, 15) for j in range(1, 5))
e = get(f, 'screens[7].explain.text'); C('l2 S7 empty-fold chances 3%% and 16%%', close(nums(e)[0], 100 * p1, 0.5) and close(nums(e)[1], 100 * pu, 0.5), '%.4f %.4f' % (p1, pu))
Xb, yb = make_loans(400, 8, 21); sc = mse_cv(Ridge(alpha=1.0), Xb, yb, KFold(5, shuffle=True, random_state=0))
C('l2 S4 bars, mean, range, sd', np.allclose([c['value'] for c in get(f, 'screens[4].canvas.params.categories')], sc, atol=6e-4) and close(get(f, 'screens[4].widget.rows')[0][1]['answer'], sc.mean(), 1e-3)
  and close(get(f, 'screens[4].widget.rows')[1][1]['answer'], sc.max() - sc.min(), 1e-3) and close(nums(get(f, 'screens[4].explain.text'))[1], sc.std(), 6e-4))
C('l2 quiz1 seed 1 score', close(nums(get(f, 'quiz[0].prose'))[-1], mse_cv(Ridge(alpha=1.0), Xb, yb, KFold(5, shuffle=True, random_state=1)).mean(), 6e-5))
C('l2 S11 root of 0.21', close(math.sqrt(0.21), nums(get(f, 'screens[11].explain.text'))[1], 6e-4))
C('l2 S6 CV means 0.25 and 0.33', np.allclose(np.mean([c['value'] for c in get(f, 'screens[6].canvas.params.categories')], axis=0), nums(get(f, 'screens[6].explain.text'))[1::-1], atol=6e-3))
C('l2 quiz2 fold sizes of 403', [len(te) for _, te in KFold(5, shuffle=True, random_state=2).split(np.zeros(403))] == [81, 81, 81, 80, 80] and get(f, 'quiz[1].widget.answer') == 81)

# ================================================================== L3
f = 'l3-tuning'
pts = {p['id']: p for p in get(f, 'screens[1].canvas.state.points')}; segs = {s['id']: s for s in get(f, 'screens[1].canvas.state.segments')}
Xc, yc = make_loans(200, 15, 52); alphas = [0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100]; cvf = KFold(5, shuffle=True, random_state=0)
curve = [mse_cv(Ridge(alpha=a), Xc, yc, cvf) for a in alphas]
C('l3 S1 dots and bars are the ridge curve', all(close(pts['a%d' % i]['y'], c.mean(), 6e-5) and close(segs['e%d' % i]['to'][1] - pts['a%d' % i]['y'], c.std(), 1.1e-4) for i, c in enumerate(curve)))
best = int(np.argmin([c.mean() for c in curve])); lim = curve[best].mean() + curve[best].std()
C('l3 S1/S3 best alpha 10, limit 0.2224, rule picks 30', get(f, 'screens[1].widget.answer') == ['a%d' % best] and close(get(f, 'screens[3].canvas.state.hlines')[0]['y'], lim, 1.1e-4)
  and get(f, 'screens[3].widget.answer') == ['a%d' % max(i for i, c in enumerate(curve) if c.mean() <= lim)] and alphas[best] == 10)
fs, cm = [], []
for s in range(REP(2000)):
    Xs, ys = make_loans(200, 15, 20_000 + s); c = mse_cv(Ridge(alpha=10), Xs, ys, cvf); fs.append(c.std()); cm.append(c.mean())
ratio = np.mean(fs) / np.std(cm); e = get(f, 'screens[3].explain.text'); lo, hi = nums(e)[-2:]
C('l3 S3 fold sd is 1.7 to 1.9 times the true noise of the mean (MC)', lo - 0.07 <= ratio <= hi + 0.07, 'ratio %.3f against %s to %s' % (ratio, lo, hi))
C('l3 S3 sd/sqrt(k) runs too small', ratio / math.sqrt(5) < 0.95, 'sd/sqrt(5) is %.2f of the true sd' % (ratio / math.sqrt(5)))
cv0 = get(f, 'screens[0].canvas.params.series')[0]['values']; C('l3 S0 CV curve bottoms at k=10', int(np.argmin(cv0)) + 1 == 10 and close(cv0[9], 0.296, 6e-4) and close(cv0[0], 0.461, 6e-4) and close(cv0[59], 0.376, 6e-4))
cells = np.array(get(f, 'screens[4].canvas.params.cells'), float); C('l3 S4 best cell', get(f, 'screens[4].widget.answer') == ['r%dc%d' % tuple(np.array(np.unravel_index(cells.argmin(), cells.shape)) + 1)] and cells[2].min() == 0.356)
C('l3 S4 degree 3 of 7 features has 119 terms; 75 fits', math.comb(10, 3) - 1 == int(nums(get(f, 'screens[4].explain.text'))[2]) and 15 * 5 == 75)
g = GridSearchCV(Ridge(), {'alpha': [0.01, 0.03]}, cv=KFold(3)).fit(np.eye(6), np.zeros(6)); C('l3 quiz2 a tie goes to the first in the list', g.best_params_['alpha'] == 0.01)
from sklearn.model_selection import check_cv, StratifiedKFold
_cv = check_cv(5, np.zeros(10), classifier=False)
C('l3 quiz4 cv=5 is unshuffled KFold for a regressor, stratified for a classifier', type(_cv) is KFold and _cv.shuffle is False and isinstance(check_cv(5, np.array([0, 1] * 5), classifier=True), StratifiedKFold))

# ================================================================== L4
f = 'l4-nested'
Xn, yn = make_noise15(200, 15, 71)
one = [mse_cv(LinearRegression(), Xn[:, [j]], yn, cvf).mean() for j in range(15)]
C('l4 S0 fifteen bars', np.allclose([c['value'] for c in get(f, 'screens[0].canvas.params.categories')], one, atol=6e-5) and int(np.argmin(one)) == 14)
mo = np.mean([np.mean((yn[te] - yn[tr].mean()) ** 2) for tr, te in cvf.split(Xn)]); C('l4 S0 mean-only line', close(get(f, 'screens[0].canvas.params.hlines')[0]['y'], mo, 6e-5))
worse = 0
for s in range(20):
    rng = np.random.default_rng(5000 + s); xf = rng.normal(0, 1, 5000); yf = 2.5 + rng.normal(0, 0.45, 5000)
    worse += np.mean((LinearRegression().fit(Xn[:, [14]], yn).predict(xf.reshape(-1, 1)) - yf) ** 2) > np.mean((yn.mean() - yf) ** 2)
C('l4 S0 signal 15 is no better than the average on fresh loans (20 fresh draws)', worse >= 18, 'worse on %d of 20' % worse)
def gaps(seed):
    X, y = make_noise15(200, 15, seed); A = np.column_stack([np.ones(200), X])
    def fm(cols, tr, te):
        c = [0] + [j + 1 for j in cols]; b = np.linalg.lstsq(A[np.ix_(tr, c)], y[tr], rcond=None)[0]; return np.mean((A[np.ix_(te, c)] @ b - y[te]) ** 2)
    def search(cands, rws):
        sc = [np.mean([fm(c, rws[tr], rws[te]) for tr, te in KFold(5, shuffle=True, random_state=0).split(rws)]) for c in cands]; return int(np.argmin(sc)), min(sc)
    out = []
    gs = GridSearchCV(Ridge(), {'alpha': [0.1, 1, 10, 100, 1000, 10000]}, cv=cvf, scoring='neg_mean_squared_error').fit(X, y)
    out += [-gs.best_score_, mse_cv(gs, X, y, cvf).mean()]
    for cands in ([[j] for j in range(15)], [list(c) for c in itertools.combinations(range(15), 2)]):
        out += [search(cands, np.arange(200))[1], np.mean([fm(cands[search(cands, tr)[0]], tr, te) for tr, te in cvf.split(X)])]
    return out
g71 = gaps(71); vals = get(f, 'screens[4].canvas.state.values')
C('l4 S4 six bars', np.allclose([vals['inner']['ridge'], vals['nested']['ridge'], vals['inner']['single'], vals['nested']['single'], vals['inner']['pair'], vals['nested']['pair']], g71, atol=6e-5), str(np.round(g71, 4)))
C('l4 S4 key', close(get(f, 'screens[4].widget.answer'), g71[5] - g71[4], 5e-4) and close((g71[5] - g71[4]) / g71[5], 0.10, 0.006))
e = get(f, 'screens[4].explain.text'); stated = nums(e.split('average')[1])[:3]
for name, seeds in (('seeds 0 to 19', range(20)), ('fresh seeds 300 to 319', range(300, 320))):
    G = np.array([gaps(s) for s in seeds]); rel = [100 * ((G[:, 2 * i + 1] - G[:, 2 * i]) / G[:, 2 * i + 1]).mean() for i in range(3)]
    C('l4 S4 gaps average 1%%, 4%% and 6%% over 20 datasets (%s)' % name, all(abs(a - b) <= (0.6 if 'fresh' not in name else 1.6) for a, b in zip(rel, stated)) and rel[0] < rel[1] < rel[2], str(np.round(rel, 2)))
Xc, yc = make_loans(200, 15, 52); tab = get(f, 'screens[8].canvas.params.rows'); okk = True
for r, (tr, te) in zip(tab, cvf.split(Xc)):
    gs = GridSearchCV(Ridge(), {'alpha': [1, 3, 10, 30, 100]}, cv=cvf, scoring='neg_mean_squared_error').fit(Xc[tr], yc[tr])
    okk &= float(r[1]) == gs.best_params_['alpha'] and close(float(r[2]), np.mean((gs.predict(Xc[te]) - yc[te]) ** 2), 6e-5)
C('l4 S8 table of inner picks and outer MSEs', okk and GridSearchCV(Ridge(), {'alpha': [1, 3, 10, 30, 100]}, cv=cvf, scoring='neg_mean_squared_error').fit(Xc, yc).best_params_['alpha'] == 10
  and close(float(tab[5][2]), np.mean([float(r[2]) for r in tab[:5]]), 6e-5))
C('l4 fit counts', [r[1]['answer'] for r in get(f, 'screens[3].widget.rows')] == [250, 5, 255] and get(f, 'quiz[3].widget.answer') == 10 * (10 * 20 + 1) and get(f, 'screens[1].widget.answer') == 12
  and '51' in get(f, 'screens[3].explain.text') and '510' in opt(f, 'quiz[2].widget.options', 'nested')['why'] and close(2010 / 255, 7.9, 0.06))
C('l4 S11 key and slip', close(get(f, 'screens[11].widget.answer'), (0.200 - 0.170) / 0.200, 1e-9) and close(wrongv(f, 'screens[11].widget.wrong', 'other'), 0.03 / 0.17, 5e-4))
C('l4 S7 gap on the real loans is -0.0008', '−0.0008' in get(f, 'screens[7].explain.text') and close(0.2002 - 0.2010, -0.0008, 1e-9))

# ================================================================== L5
f = 'l5-shuffling-lies'
def sh_ord(seed, shuf=0, phi=0.98, model=lambda: KNeighborsRegressor(n_neighbors=5)):
    X, y = make_vol(seed, phi=phi); m = model(); s = mse_cv(m, X, y, KFold(5, shuffle=True, random_state=shuf)).mean()
    m.fit(X[:800], y[:800]); return s, float(np.mean((m.predict(X[800:]) - y[800:]) ** 2))
s7 = sh_ord(7); vals = get(f, 'screens[2].canvas.state.values')
C('l5 S2 bars and key', close(vals['shuf'], s7[0], 6e-5) and close(vals['ord'], s7[1], 6e-5) and close(get(f, 'screens[2].widget.answer'), s7[1] / s7[0], 0.006))
cells = get(f, 'screens[0].canvas.params.cells')[0]; sand = sum(1 for i in range(15) if 0 < i < 14 and cells[i - 1] != cells[i] != cells[i + 1])
C('l5 S1 sandwiched days', get(f, 'screens[1].widget.answer') == sand and sorted(get(f, 'screens[0].widget.answer')) == sorted('r1c%d' % (i + 1) for i in range(15) if cells[i] != '3' and ('3' in cells[max(0, i - 1):i] or '3' in cells[i + 1:i + 2])))
C('l5 S1 64%% and 96%%', close(0.8 ** 2, nums(get(f, 'screens[1].explain.text'))[3] / 100, 6e-3) and close(1 - 0.2 ** 2, nums(get(f, 'screens[1].explain.text'))[4] / 100, 6e-3))
Xv, yv = make_vol(7); hits = []
for tr, te in KFold(5, shuffle=True, random_state=0).split(Xv):
    nn = KNeighborsRegressor(n_neighbors=1).fit(Xv[tr], yv[tr]).kneighbors(Xv[te], 1, return_distance=False)[:, 0]; hits += list(np.abs(tr[nn] - te) == 1)
nn = KNeighborsRegressor(n_neighbors=1).fit(Xv[:800], yv[:800]).kneighbors(Xv[800:], 1, return_distance=False)[:, 0]
p = nums(get(f, 'screens[3].prose')); C('l5 S3 69%%, 272 days, 22.4%% against 15.2%%', close(p[0], 100 * np.mean(hits), 0.5) and p[1] == np.median(np.arange(800, 1000) - nn) and close(p[-2], yv[800:].mean(), 0.05) and close(p[-1], yv[:800].mean(), 0.05), str(p))
why = opt(f, 'screens[3].widget.options', 'luck')['why']; lo, hi = nums(why.split('ranges from')[1])[:2]
r16 = np.array([sh_ord(s) for s in range(16)]); q16 = r16[:, 1] / r16[:, 0]
fresh = np.array([sh_ord(s) for s in range(100, 100 + REP(60))]); qf = fresh[:, 1] / fresh[:, 0]
C('l5 S3 the gap is always the same way (seeds 0 to 15 and fresh seeds)', (q16 > 1).all() and (qf > 1).all())
C('l5 S3 reliability claim names its seeds or gives the fresh-seed range', (close(q16.min(), lo, 0.05) and close(q16.max(), hi, 0.05)) and (bool(re.search(r'seeds? \d+ to \d+', why)) or (qf.min() >= lo - 0.05 and qf.max() <= hi + 0.05)),
  'the 16 seeds are not named ("%s"); seeds 0 to 15 give %.2f to %.2f, fresh seeds %.2f to %.2f' % (why[-60:], q16.min(), q16.max(), qf.min(), qf.max()))
ac = lambda x, k: float(((x - x.mean())[:-k] * (x - x.mean())[k:]).sum() / ((x - x.mean()) ** 2).sum())
e = nums(get(f, 'screens[4].explain.text')); C('l5 S4 autocorrelations', close(e[0], ac(yv, 1), 6e-3) and close(e[2], ac(yv, 20), 6e-3))
z = sh_ord(7, phi=0.0); vals = get(f, 'screens[5].canvas.state.values'); C('l5 S5 no-memory bars; gap about 2%%', close(vals['shuf'], z[0], 6e-5) and close(vals['ord'], z[1], 6e-5) and close(z[1] / z[0] - 1, 0.02, 0.006)
  and close(nums(get(f, 'screens[5].prose'))[2], ac(make_vol(7, phi=0.0)[1], 1), 6e-4))
qz = [np.divide(*sh_ord(s, phi=0.0)[::-1]) for s in range(100, 100 + REP(40))]
C('l5 S5 with no memory the gap almost vanishes on fresh seeds', 0.9 < np.median(qz) < 1.1 and np.median(qz) < np.median(qf) - 0.3, 'median ratio %.3f' % np.median(qz))
e = nums(get(f, 'screens[7].explain.text')); C('l5 S7 unshuffled KFold scores 7.10', close(e[1], mse_cv(KNeighborsRegressor(n_neighbors=5), Xv, yv, KFold(5)).mean(), 6e-3) and close(e[2], s7[1], 6e-3))
C('l5 S7 key and slips; explain shading', get(f, 'screens[7].widget.answer') == 9 and get(f, 'screens[7].explain.canvas.shade.test.ids') == ['r1c4', 'r1c5', 'r1c6'] and get(f, 'screens[7].explain.canvas.shade.future.ids') == ['r1c%d' % i for i in range(7, 16)]
  and get(f, 'screens[7].canvas.state.shade.test.ids') == ['r1c4', 'r1c5', 'r1c6'])
yc5 = (yv > Xv[:, 0]).astype(int); a = cross_val_score(KNeighborsClassifier(n_neighbors=5), Xv, yc5, cv=KFold(5, shuffle=True, random_state=0)).mean()
b = (KNeighborsClassifier(n_neighbors=5).fit(Xv[:800], yc5[:800]).predict(Xv[800:]) == yc5[800:]).mean(); p = nums(get(f, 'quiz[1].prose'))
C('l5 quiz2 classifier numbers', np.allclose([p[i] for i in (4, 6, 8)], [100 * a, 100 * b, 100 * yc5[800:].mean()], atol=0.06), '%s %s %s' % (a, b, yc5[800:].mean()))
rr = sh_ord(7, model=lambda: Ridge(alpha=1.0)); p = nums(get(f, 'quiz[2].prose')); C('l5 quiz3 ridge 3.21 and 3.50', close(p[0], rr[0], 6e-3) and close(p[1], rr[1], 6e-3))
qr = [np.divide(*sh_ord(s, model=lambda: Ridge(alpha=1.0))[::-1]) for s in range(100, 100 + REP(40))]
C('l5 quiz3 ridge is flattered less than kNN on every fresh seed', all(a < b for a, b in zip(qr, qf)))
C('l5 quiz1 train_test_split shuffles by default', sorted(train_test_split(np.arange(1000), test_size=0.2, random_state=0)[1])[:3] != [800, 801, 802] and train_test_split(np.arange(1000), test_size=0.2, shuffle=False)[1][0] == 800)

# ================================================================== L6
f = 'l6-walking-forward'
tss = lambda n, k, **kw: [(int(tr[0]), int(tr[-1]), len(tr), int(te[0]), int(te[-1]), len(te)) for tr, te in TimeSeriesSplit(n_splits=k, **kw).split(np.zeros(n))]
t5 = tss(1000, 5); rws = get(f, 'screens[1].widget.rows'); cellv = lambda c: c['answer'] if isinstance(c, dict) else int(c)
C('l6 S1 table = TimeSeriesSplit(5)', all([cellv(r[1]), cellv(r[2]), cellv(r[3])] == [t[1], t[3], t[4]] for r, t in zip(rws, t5)) and [int(h) for h in get(f, 'screens[0].canvas.params.colHeads')] == [0] + [t[3] for t in t5])
C('l6 S0 key and slips', get(f, 'screens[0].widget.answer') == t5[4][2] and wrongv(f, 'screens[0].widget.wrong', 'test') == t5[0][5] and wrongv(f, 'screens[0].widget.wrong', 'rolling') == 2 * t5[0][5])
C('l6 S2 key and slips', get(f, 'screens[2].widget.answer') == tss(1000, 5, test_size=100, gap=5)[0][1] and wrongv(f, 'screens[2].widget.wrong', 'nogap') == tss(1000, 5, test_size=100)[0][1]
  and wrongv(f, 'screens[2].widget.wrong', 'default') == tss(1000, 5, gap=5)[0][1])
Xs, ys = make_signals(0)
def wf(X, y, k, roll=None, model=lambda: Ridge(alpha=1.0)):
    p, a = [], []
    for tr, te in TimeSeriesSplit(n_splits=k, max_train_size=roll).split(X):
        p.append(model().fit(X[tr], y[tr]).predict(X[te])); a.append(y[te])
    return float(np.mean((np.concatenate(p) - np.concatenate(a)) ** 2)), [float(np.mean((q - b) ** 2)) for q, b in zip(p, a)]
vals = get(f, 'screens[4].canvas.state.values'); C('l6 S4 bars', np.allclose([vals['f%d' % i] for i in range(1, 6)], wf(Xs[:1000], ys[:1000], 5)[1], atol=6e-5))
ser = {s['id']: s['values'] for s in get(f, 'screens[6].canvas.params.series')}; ro, ex = wf(Xs, ys, 10, 250), wf(Xs, ys, 10)
C('l6 S6 two lines', np.allclose(ser['roll'], ro[1], atol=6e-5) and np.allclose(ser['exp'], ex[1], atol=6e-5))
why = opt(f, 'screens[6].widget.options', 'always')['why']; t10 = tss(1500, 10)
C('l6 S6 always.why (fix pass): expanding wins folds 2 to 7, all six train before the change, fold 7 holds it', all(ex[1][i] < ro[1][i] for i in range(1, 7)) and all(t10[i][1] < 1000 for i in range(1, 7)) and t10[6][3] <= 1000 <= t10[6][4]
  and not any(ex[1][i] < ro[1][i] for i in range(7, 10)) and 'folds 2 to 7' in why and 'All six train only on days before the change' in why)
C('l6 S6 gap after the change 1 to 1.4; rolling recovers within two folds', all(1.0 <= ex[1][i] - ro[1][i] <= 1.4 for i in (7, 8, 9)) and ro[1][8] < 1.2 and get(f, 'screens[6].canvas.state.markers')[0]['i'] == 6)
e = nums(get(f, 'screens[6].explain.text')); C('l6 S6 joined scores', close(e[0], ro[0], 6e-5) and close(e[1], ex[0], 6e-5))
e = nums(get(f, 'screens[7].explain.text')); C('l6 S7 window lengths', close(e[3], wf(Xs, ys, 10, 100)[0], 6e-5) and close(e[5], wf(Xs, ys, 10, 500)[0], 6e-5) and t10[0][3] == 140)
C('l6 S5 key and slips', close(get(f, 'screens[5].widget.answer'), (250 * 1.0 + 250 * 1.1 + 250 * 0.9 + 50 * 3.0) / 800, 1e-9) and close(wrongv(f, 'screens[5].widget.wrong', 'mean'), 6 / 4, 1e-9))
one = float(np.mean((Ridge(alpha=1.0).fit(Xs[:140], ys[:140]).predict(Xs[140:]) - ys[140:]) ** 2)); p = nums(get(f, 'quiz[0].prose'))
C('l6 quiz1 one-fit MSE', close(p[2], one, 6e-5) and p[1] == 1360)
txt = opt(f, 'quiz[0].widget.options', 'fine')['why'] + ' ' + get(f, 'quiz[0].explain.text')
words = {'five': 5, 'six': 6, 'seven': 7}; yrs = [words[w] for w in re.findall(r'(five|six|seven) years', txt)]
C('l6 quiz1 "six years" for the 1,360 predicted days', all(y_ == round(1360 / 252) for y_ in yrs), '1,360 days are %.1f years at 252 (or %.1f at 250) trading days, not %s' % (1360 / 252, 1360 / 250, yrs))
C('l6 quiz3 rolling 15', close(nums(get(f, 'quiz[2].prose'))[2], wf(Xs, ys, 10, 15)[0], 6e-5))
try:
    TimeSeriesSplit(n_splits=1); okv = False
except ValueError: okv = True
C('l6 quiz2 n_splits=1 raises ValueError', okv)
fr = [(wf(*make_signals(s), 10, 250)[0] < wf(*make_signals(s), 10)[0], wf(*make_signals(s, brk=1500), 10, 250)[0] > wf(*make_signals(s, brk=1500), 10)[0],
       float(np.mean((Ridge(alpha=1.0).fit(make_signals(s)[0][:140], make_signals(s)[1][:140]).predict(make_signals(s)[0][140:]) - make_signals(s)[1][140:]) ** 2)) > wf(*make_signals(s), 10)[0]) for s in range(100, 100 + REP(40))]
C('l6 fresh seeds: rolling wins after a change, expanding without one, one fit is worse than walk-forward', all(all(x) for x in fr))

# ================================================================== L7
f = 'l7-purging'
def pti(n, s, e, h, emb):
    lo = max(0, s - (h - 1)); hi = min(n, e + (h - 1) + emb); return list(range(0, lo)) + list(range(hi, n))
def pc(X, y, k, h, emb, model=lambda: KNeighborsRegressor(n_neighbors=5)):
    n = len(y); na, pu = np.empty(n), np.empty(n)
    for tr, te in KFold(n_splits=k).split(X):
        s, e = te[0], te[-1] + 1; na[s:e] = model().fit(X[tr], y[tr]).predict(X[s:e]); kp = pti(n, s, e, h, emb); pu[s:e] = model().fit(X[kp], y[kp]).predict(X[s:e])
    return float(np.mean((na - y) ** 2)), float(np.mean((pu - y) ** 2))
X5, y5 = make_vol(7, h=5); a = pc(X5, y5, 50, 5, 5); vals = get(f, 'screens[5].canvas.state.values')
C('l7 S5 bars, key, slip', close(vals['naive'], a[0], 6e-5) and close(vals['purged'], a[1], 6e-5) and close(get(f, 'screens[5].widget.answer'), a[1] / a[0] - 1, 3e-3) and close(get(f, 'screens[5].widget.wrong')[0]['value'], 1 - a[0] / a[1], 3e-3))
e = nums(get(f, 'screens[5].explain.text')); b = pc(X5, y5, 50, 5, 0); C('l7 S5 purge alone 7.0581, embargo moves it under 1%%', close(e[0], b[1], 6e-5) and abs(a[1] / b[1] - 1) < 0.01)
X1, y1 = make_vol(7, h=1); c1 = pc(X1, y1, 50, 1, 0); C('l7 S7 h=1 scores identical', c1[0] == c1[1] and close(get(f, 'screens[7].canvas.state.values.naive'), c1[0], 6e-5))
X20, y20 = make_vol(7, h=20); c20 = pc(X20, y20, 50, 20, 5); e = nums(get(f, 'screens[8].explain.text'))
C('l7 S8 h=20: 10.31, 14.47, about 40%% higher', close(e[1], c20[0], 6e-3) and close(e[2], c20[1], 6e-3) and close(c20[1] / c20[0] - 1, 0.40, 0.01))
rise5 = [np.divide(*pc(*make_vol(s, h=5), 50, 5, 5)[::-1]) - 1 for s in range(100, 100 + REP(40))]; rise20 = [np.divide(*pc(*make_vol(s, h=20), 50, 20, 5)[::-1]) - 1 for s in range(100, 100 + REP(24))]
C('l7 purging raises the kNN error on every fresh seed, more for h = 20', min(rise5) > 0 and min(rise20) > 0 and np.median(rise20) > np.median(rise5), '%.3f %.3f' % (np.median(rise5), np.median(rise20)))
r = pc(X5, y5, 50, 5, 5, lambda: Ridge(alpha=1.0)); p = nums(get(f, 'quiz[0].prose')); C('l7 quiz1 ridge 3.3600 and 3.3755', close(p[1], r[0], 6e-5) and close(p[2], r[1], 6e-5))
C('l7 keys h-1', get(f, 'screens[1].widget.answer') == 19 and get(f, 'quiz[1].widget.answer') == 59 and sorted(get(f, 'screens[0].widget.answer')) == ['t3', 't4', 't5', 't6'] and sorted(get(f, 'screens[2].widget.answer')) == ['t10', 't11', 't8', 't9'])
# overlap rule by brute force: label of row t uses days t+1..t+h
def overlapping(n, s, e, h):
    test_days = set(d for t in range(s, e) for d in range(t + 1, t + h + 1)); return [t for t in range(n) if not s <= t < e and test_days & set(range(t + 1, t + h + 1))]
C('l7 purge formula = brute-force label overlap', all(sorted(set(range(n)) - set(range(s, e)) - set(overlapping(n, s, e, h))) == pti(n, s, e, h, 0) for n, s, e, h in ((20, 8, 12, 5), (30, 10, 13, 3), (40, 0, 7, 6), (40, 30, 40, 4), (25, 9, 12, 1))))
C('l7 gap=h-1 is the walk-forward purge', all(not overlapping(1000, te[0], te[-1] + 1, 10) or max(tr) < min(overlapping(1000, te[0], te[-1] + 1, 10)) for tr, te in TimeSeriesSplit(5, gap=9).split(np.zeros(1000)))
  and any(max(tr) >= min(overlapping(1000, te[0], te[-1] + 1, 10)) for tr, te in TimeSeriesSplit(5, gap=8).split(np.zeros(1000))))
def wfk(X, y, gap):
    p, a = [], []
    for tr, te in TimeSeriesSplit(n_splits=40, test_size=20, gap=gap).split(X):
        p.append(KNeighborsRegressor(n_neighbors=5).fit(X[tr], y[tr]).predict(X[te])); a.append(y[te])
    return float(np.mean((np.concatenate(p) - np.concatenate(a)) ** 2))
e = get(f, 'screens[10].explain.text'); g0, g19 = wfk(X20, y20, 0), wfk(X20, y20, 19)
C('l7 S10 "the same change" figures', not ('the same change' in e) or (close(nums(e)[1], g0, 0.06) and close(nums(e)[2], g19, 0.06)),
  'gap=19 in a monthly walk-forward on the volatility data moves kNN from %.2f to %.2f; 10.31 to 14.47 is the blocked 50-fold purge with embargo 5' % (g0, g19))

# ================================================================== L8
f = 'l8-regime-shift'
Xf, rf = make_flip(6); yf = (rf > 0).astype(int)
def fsc(X, y, k): return [float((LogisticRegression().fit(X[tr], y[tr]).predict(X[te]) == y[te]).mean()) for tr, te in TimeSeriesSplit(n_splits=k).split(X)]
s5 = fsc(Xf, yf, 5); vals = get(f, 'screens[0].canvas.state.values')
C('l8 S0 bars and base rate', np.allclose([vals['f%d' % i] for i in range(1, 6)], s5, atol=6e-4) and close(get(f, 'screens[0].canvas.params.hlines')[0]['y'], yf.mean(), 6e-4) and get(f, 'screens[0].widget.answer') == ['f4'])
rws = get(f, 'screens[1].widget.rows'); C('l8 S1 means', close(rws[0][1]['answer'], np.mean(s5), 6e-4) and close(rws[1][1]['answer'], np.mean(s5[:3]), 6e-4) and close(rws[2][1]['answer'], np.mean(s5[3:]), 6e-4))
se = math.sqrt(0.25 / 250); e = nums(get(f, 'screens[2].explain.text'))
C('l8 S2 SE, 1.7 and 2.6', close(get(f, 'screens[2].widget.answer'), se, 5e-5) and close(e[1], (yf.mean().round(3) - s5[3]) / se, 0.06) and close(e[3], (yf.mean().round(3) - s5[4]) / se, 0.06) and close(wrongv(f, 'screens[2].widget.wrong', 'n1500'), math.sqrt(0.25 / 1500), 6e-5))
e = nums(get(f, 'screens[10].explain.text')); C('l8 S10 folds 1 to 3 sit 1.8 to 3.5 SEs up', close(e[2], (min(s5[:3]) - 0.506) / se, 0.06) and close(e[3], (max(s5[:3]) - 0.506) / se, 0.06))
s10 = fsc(Xf, yf, 10); vals = get(f, 'screens[8].canvas.state.values'); C('l8 S8 ten bars; fold 7 holds day 1,000', np.allclose([vals['g%d' % i] for i in range(1, 11)], s10, atol=6e-5) and tss(1500, 10)[6][3] <= 1000 <= tss(1500, 10)[6][4])
x = Xf[:, 0]; sl = [float(np.polyfit(a, b, 1)[0]) for a, b in zip(np.array_split(x, 10), np.array_split(rf, 10))]
C('l8 S4 slopes; block 8 first below 0', np.allclose(get(f, 'screens[4].canvas.params.series')[0]['values'], sl, atol=6e-5) and get(f, 'screens[4].widget.answer') == ['m%d' % (next(i for i, s in enumerate(sl) if s < 0) + 1)])
e = get(f, 'screens[6].explain.text'); co = [float(LogisticRegression().fit(Xf[tr], yf[tr]).coef_[0, 0]) for tr, te in TimeSeriesSplit(5).split(Xf)]
C('l8 S6 coefficients', close(nums(e)[0], LogisticRegression().fit(Xf, yf).coef_[0, 0], 6e-3) and np.allclose(nums(e.split('[')[1].split(']')[0]), co, atol=6e-5))
e = nums(get(f, 'screens[7].explain.text')); C('l8 S7 slopes +0.09, +0.25, -0.21', np.allclose(e[:3], [np.polyfit(x, rf, 1)[0], np.polyfit(x[:1000], rf[:1000], 1)[0], np.polyfit(x[1000:], rf[1000:], 1)[0]], atol=6e-3))
bad = pos = 0; M8 = REP(60)
for s in range(100, 100 + M8):
    Xq, rq = make_flip(s); yq = (rq > 0).astype(int); sc = fsc(Xq, yq, 5); base = max(yq.mean(), 1 - yq.mean())
    bad += sc[3] < base and sc[4] < base; pos += LogisticRegression().fit(Xq, yq).coef_[0, 0] > 0
C('l8 fresh seeds: folds 4 and 5 fall below the base rate; the full-history coefficient stays positive', bad >= 0.9 * M8 and pos == M8, '%d %d of %d' % (bad, pos, M8))
C('l8 S11 key, slips, 2.2 points', close(get(f, 'screens[11].widget.answer'), math.sqrt(0.25 / 60), 5e-5) and close(wrongv(f, 'screens[11].widget.wrong', 'var'), 0.25 / 60, 3e-4) and close(nums(get(f, 'screens[11].explain.text'))[3], 100 * math.sqrt(0.25 / 500), 0.06))
e = nums(get(f, 'quiz[2].explain.text')); C('l8 quiz3 best of 50: 2.25 and 6.5%%', close(e[1], emax(50), 6e-3) and close(e[3], 100 * (1 - stats.norm.cdf(3) ** 50), 0.06) and 14 < 1 / (1 - stats.norm.cdf(3) ** 50) < 16)
C('l8 quiz1/2 arithmetic', close(np.mean([0.60, 0.59, 0.61, 0.46, 0.45]), 0.542, 1e-9) and close((0.57 - 0.53) / 0.032, 1.25, 1e-9))

# ================================================================== L9
f = 'l9-knows-the-answer'
hr = get(f, 'screens[1].canvas.params.params.hr'); th = [0.5 + math.asin(k / math.sqrt(20 * 21)) / math.pi for k in range(21)]
C('l9 S1 hit rates follow 1/2 + arcsin(rho)/pi', np.allclose(hr, th, atol=0.012), str(np.round(np.array(hr) - th, 3)))
C('l9 S1 key 7 days', get(f, 'screens[1].widget.answer') == next(k for k in range(21) if th[k] > 0.6) == next(k for k in range(21) if hr[k] > 0.6))
rng = np.random.default_rng(1); D = rng.standard_normal((REP(200_000), 41)); lab = D[:, 20:41].sum(1)
C('l9 S1 simulation at 0, 1, 7 and 20 days of overlap', all(close(np.mean(np.sign(D[:, k:k + 20].sum(1)) == np.sign(lab)), th[k], 0.006) for k in (0, 1, 7, 20)))
s = pd.Series(np.arange(60.0)); shift = lambda w: next(k for k in range(0, 30) if np.allclose(s.rolling(w, center=True).mean().shift(k), s.rolling(w).mean(), equal_nan=True))
C('l9 S4 centred 21-day window is days -10 to 10', shift(21) == 10 and get(f, 'quiz[2].widget.answer') == 10 and get(f, 'screens[4].canvas.state.intervals')[1]['from'] == -10)
fb = get(f, 'screens[4].feedback.correct')
C('l9 S4 fb.correct "moved w // 2 days earlier" for every w', not ('w // 2' in fb) or all(shift(w) == w // 2 for w in (3, 4, 5, 20, 21)), 'pandas centres with (w - 1) // 2: w = 20 moves 9 days, w = 4 moves 1')
e = get(f, 'screens[4].explain.text'); m = re.search(r'centred `vol_20d` leaks (\d+) days', e)
C('l9 S4 explain: a centred vol_20d leaks 10 days', m is None or int(m.group(1)) == shift(20), 'vol_20d is 20 returns (S[2]: days -19 to 0); rolling(20, center=True) covers days -10 to 9, so %d label days, not %s' % (shift(20), m and m.group(1)))
def te_hit(seed, train_only):
    rng = np.random.default_rng(seed); y = rng.standard_normal((1000, 36)); ft = (y[:, :24].mean(1, keepdims=True) if train_only else y.mean(1, keepdims=True)) * np.ones((1, 36))
    m = LinearRegression().fit(ft[:, :24].reshape(-1, 1), y[:, :24].ravel()); return np.mean(np.sign(m.predict(ft[:, 24:].reshape(-1, 1))) == np.sign(y[:, 24:].ravel()))
e = nums(get(f, 'screens[7].explain.text')); lk = np.mean([te_hit(s, False) for s in range(REP(20))]); cl = np.mean([te_hit(s, True) for s in range(REP(20))])
C('l9 S7 target encoding: 55.3%% predicted, 55.0%% shown, 49.9%% clean', close(e[4], 100 * (0.5 + math.asin(1 / 6) / math.pi), 0.06) and close(lk, 0.553, 0.006) and close(cl, 0.5, 0.006) and close(1 / 6, e[3], 6e-3), '%.4f %.4f' % (lk, cl))
C('l9 S6 nearly ten times', close(0.221 / 0.023, 10, 0.5))

# ================================================================== L10
f = 'l10-scaling-with-future'
cells = get(f, 'screens[0].canvas.params.cells'); cap = nums(get(f, 'screens[0].canvas.state.caption')); e = nums(get(f, 'screens[0].explain.text'))
C('l10 S0 means 28.5 and 23.0', sum(cells) == cap[0] and close(np.mean(cells), cap[2], 1e-9) and sum(cells[:7]) == e[0] and close(np.mean(cells[:7]), e[2], 1e-9))
C('l10 S1 key and slips', close(get(f, 'screens[1].widget.answer'), (60 - 41) / 10, 1e-9) and close(wrongv(f, 'screens[1].widget.wrong', 'level'), 28.5 + 1.9, 1e-9))
def gap10(seed):
    X, y = make_shift(seed)
    def t(sc):
        Z = sc.transform(X); return float(np.mean((Ridge(alpha=10.0).fit(Z[:140], y[:140]).predict(Z[140:]) - y[140:]) ** 2))
    return t(StandardScaler().fit(X)), t(StandardScaler().fit(X[:140]))
g = {s: gap10(s) for s in range(1, 6)}; e = get(f, 'screens[2].explain.text')
C('l10 S2 seed 2 gains under 1%%; seeds 1, 4 and 5 get slightly worse', g[2][0] < g[2][1] and g[2][1] / g[2][0] - 1 < 0.01 and all(g[s][0] > g[s][1] for s in (1, 4, 5)) and g[3][0] < g[3][1] and 'seeds 1, 4 and 5' in e)
G = np.array([gap10(s) for s in range(100, 100 + REP(400))]); rel = G[:, 0] / G[:, 1] - 1
C('l10 S2 on fresh seeds the scaling leak is small and its sign is luck', 0.35 < (rel < 0).mean() < 0.65 and np.median(abs(rel)) < 0.01, 'leaky lower on %.2f; median |gap| %.4f' % ((rel < 0).mean(), np.median(abs(rel))))
def sel(seed):
    X, y = make_noise500(seed); cv = KFold(n_splits=5); a = cross_val_score(LinearRegression(), SelectKBest(f_regression, k=10).fit_transform(X, y), y, cv=cv).mean()
    return a, cross_val_score(Pipeline([('s', SelectKBest(f_regression, k=10)), ('m', LinearRegression())]), X, y, cv=cv).mean()
S = np.array([sel(s) for s in range(1, 21)]); vals = get(f, 'screens[5].canvas.state.values')
C('l10 S5 selection bar 0.74 = mean inflation over seeds 1 to 20', close(vals['sel'], (S[:, 0] - S[:, 1]).mean(), 6e-3), '%.3f' % (S[:, 0] - S[:, 1]).mean())
e = get(f, 'screens[5].explain.text')
C('l10 S5 explain "0.45 and 0.74 of R2 from nothing"', not ('of $R^2$ from nothing' in e) or close(S[:, 0].mean(), vals['sel'], 0.05),
  'the leaky selection score itself averages %.2f; the 0.74 is the gap to an honest score of %.2f, which the sentence does not say' % (S[:, 0].mean(), S[:, 1].mean()))
C('l10 S6/S7 seed 1: 0.403 and -0.005; five datasets', close(S[0, 0], 0.403, 6e-4) and close(S[0, 1], -0.005, 6e-4) and close(S[:5, 0].min(), 0.14, 6e-3) and close(S[:5, 0].max(), 0.40, 6e-3) and close(S[:5, 1].min(), -0.948, 6e-4))
# target-encoding, scale and PCA bars: the page holds no generator for them. Own design, added after the overlap read (finding 9):
# n rows of pure noise, 50 columns, a category with `groups` levels; the encoder is the group mean of y.
from sklearn.decomposition import PCA
def te_design(seed, groups, n=200):
    rng = np.random.default_rng(seed); Xt = rng.standard_normal((n, 50)); g = rng.permutation(np.arange(n) % groups); yt = rng.standard_normal(n); cv = KFold(5, shuffle=True, random_state=0)
    def te(leaky):
        out = []; enc = np.array([yt[g == k].mean() for k in g])
        for tr, te_ in cv.split(yt):
            if leaky: ztr, zte = enc[tr], enc[te_]
            else:
                m = {k: yt[tr][g[tr] == k].mean() for k in np.unique(g[tr])}; ztr = np.array([m[k] for k in g[tr]]); zte = np.array([m.get(k, yt[tr].mean()) for k in g[te_]])
            out.append(LinearRegression().fit(ztr.reshape(-1, 1), yt[tr]).score(zte.reshape(-1, 1), yt[te_]))
        return np.mean(out)
    sc = cross_val_score(Ridge(), StandardScaler().fit_transform(Xt), yt, cv=cv).mean() - cross_val_score(Pipeline([('s', StandardScaler()), ('m', Ridge())]), Xt, yt, cv=cv).mean()
    pc = cross_val_score(LinearRegression(), PCA(3).fit_transform(Xt), yt, cv=cv).mean() - cross_val_score(Pipeline([('p', PCA(3)), ('m', LinearRegression())]), Xt, yt, cv=cv).mean()
    return sc, pc, te(True) - te(False)
T = {gr: np.array([te_design(s, gr) for s in range(1, 21)]).mean(0) for gr in (20, 40, 100)}
C('l10 S5 own design: scale and PCA leaks near 0, target encoding large (direction and ranking of the bars)', all(abs(t[0]) < 0.01 and abs(t[1]) < 0.02 and t[2] > 0.2 for t in T.values()), str({k: np.round(v, 3).tolist() for k, v in T.items()}))
_scripts = [os.path.join(dp, fn) for base in ('reports', 'reviews') for dp, _, fns in os.walk(os.path.join(ROOT, '..', '..', '..', '..', 'docs', base)) for fn in fns if fn.endswith('.py') and 'concepts' not in fn]
_gen = [p_ for p_ in _scripts if 'l10-scaling-with-future' in open(p_, encoding='utf-8', errors='ignore').read() and re.search(r'target.{0,12}encod', open(p_, encoding='utf-8', errors='ignore').read(), re.I)]
C('l10 S5 target-encoding bar %.2f has a generator on the page or in a committed number script' % vals['te'], 'make_' in json.dumps(get(f, 'screens[5]')) or bool(_gen),
  'unverified: no widget or number script builds the 20 datasets; own designs give %.2f (20 groups), %.2f (40) and %.2f (100)' % (T[20][2], T[40][2], T[100][2]))
Sf = np.array([sel(s) for s in range(100, 100 + REP(40))]); C('l10 selection on fresh seeds: leaky above 0, honest below', (Sf[:, 0] > 0).all() and (Sf[:, 1] < 0).mean() > 0.9)
Xq, yq = make_shift(3); a = LinearRegression().fit(StandardScaler().fit(Xq).transform(Xq)[:140], yq[:140]).predict(StandardScaler().fit(Xq).transform(Xq)[140:])
b = LinearRegression().fit(StandardScaler().fit(Xq[:140]).transform(Xq)[:140], yq[:140]).predict(StandardScaler().fit(Xq[:140]).transform(Xq)[140:])
C('l10 quiz2 least squares is unmoved by the scaler', np.allclose(a, b))
m, sdv = yq.mean(), yq.std(); a = Ridge(alpha=5).fit(Xq[:140], (yq[:140] - m) / sdv).predict(Xq[140:]) * sdv + m; b = Ridge(alpha=5).fit(Xq[:140], yq[:140]).predict(Xq[140:])
C('l10 quiz3 ridge forecasts are the same once a z-scored label is scaled back', np.allclose(a, b))

# ================================================================== L11
f = 'l11-dead-companies'
P = make_panel(); alive = [c for c in P.columns if P[c].notna().iloc[-1]]; dead = [c for c in P.columns if c not in alive]
ia = np.r_[100, 100 * np.cumprod(1 + P.mean(axis=1).to_numpy())]; isv = np.r_[100, 100 * np.cumprod(1 + P[alive].mean(axis=1).to_numpy())]
par = get(f, 'screens[1].canvas.params.params'); C('l11 S1 two lines and the count', np.allclose(par['ia'], ia, atol=6e-3) and np.allclose(par['isv'], isv, atol=6e-3) and par['cnt'] == [60] + P.notna().sum(axis=1).tolist())
C('l11 S1 key', close(get(f, 'screens[1].widget.answer'), isv[-1] - ia[-1], 6e-3) and close(nums(get(f, 'screens[0].prose'))[4], isv[-1], 6e-3) and len(dead) == 15)
e = get(f, 'screens[1].explain.text'); last = sorted(int(P[c].last_valid_index()) for c in dead); n_ = nums(e)
C('l11 S1 lead of 13%% by month 29', n_[0] == 29 and close(n_[2], 100 * (isv[29] / ia[29] - 1), 0.5))
drop = next(m for m in range(121) if par['cnt'][m] < 60); _m = re.search(r'delisted in month (\d+)', e)
_lands = re.search(r'first delisting loss lands at month (\d+) and the last at month (\d+), leaving (\d+)', e)   # fix pass r3 wording
stated = int(_m.group(1)) if _m else int(_lands.group(1))
C('l11 S1 explain: month of the first delisting against the slider', stated in (drop - 1, drop) and (_lands is None or (int(_lands.group(1)), int(_lands.group(2))) == (last[0] + 1, last[-1] + 1)
  and par['cnt'][last[-1] + 1] == 46 and par['cnt'][last[-1] + 2] == int(_lands.group(3)) == 45),
  'panel row %d holds the loss, which lands at slider month %d; the caption count stays 60 until month %d; the same explain counts "month 29" on the slider' % (last[0], last[0] + 1, drop))
sb = (12 * P[alive].mean(axis=1).mean(), 12 * P.mean(axis=1).mean()); e = nums(get(f, 'screens[2].explain.text'))
C('l11 S2 13.17%%, 7.40%%, 5.77 points, dead firms -17.7%%', close(e[1], 100 * sb[0], 6e-3) and close(e[3], 100 * sb[1], 6e-3) and close(e[4], 100 * (sb[0] - sb[1]), 6e-3) and close(e[-1], 100 * 12 * np.nanmean(P[dead].to_numpy()), 0.06))
P0 = make_panel(delist=0.0); rws = get(f, 'screens[6].canvas.params.rows'); C('l11 S6 zero delisting return: 8.82%%, 1.42 left', close(float(rws[1][2][:-1]), 100 * 12 * P0.mean(axis=1).mean(), 6e-3) and close(get(f, 'screens[6].widget.answer'), 12 * (P0.mean(axis=1).mean() - P.mean(axis=1).mean()), 5e-4))
P5 = make_panel(late=5); C('l11 S3 dropna removes 15, and 19 with late listers (one of them died)', P.shape[1] - P.dropna(axis=1).shape[1] == 15 and P5.shape[1] - P5.dropna(axis=1).shape[1] == 19 and int(P5.iloc[-1].isna().sum()) == 15 and int(P5.iloc[-1, -5:].isna().sum()) == 1)
C('l11 quiz1 dropna() keeps months 0 to 30', len(P.dropna()) == 31 and min(dead, key=lambda c: int(P[c].last_valid_index())) == 'F48' and last[0] == 30)
lf = max(dead, key=lambda c: int(P[c].last_valid_index())); e = nums(get(f, 'quiz[1].explain.text'))
C('l11 quiz2 0.1 point; the month-114 firm costs about 0.5 point', close(12 * 0.5 / 46 / 120 * 100, 0.1, 0.02) and e[6] == last[-1] == 114 and close(100 * 12 * (P[alive].mean(axis=1).mean() - P[alive + [lf]].mean(axis=1).mean()), e[-1], 0.06))
d = [(lambda Q: 12 * (Q[[c for c in Q.columns if Q[c].notna().iloc[-1]]].mean(axis=1).mean() - Q.mean(axis=1).mean()))(make_panel(seed=s)) for s in range(100, 100 + REP(60))]
C('l11 fresh seeds: the survivors always beat the whole market', min(d) > 0, 'bias %.2f to %.2f points' % (100 * min(d), 100 * max(d)))
C('l11 S8 gap identity and key', close(get(f, 'screens[8].widget.answer'), 0.30 * 0.04, 1e-9) and close(0.7 * 0.10 + 0.3 * 0.06 + 0.3 * 0.04, 0.10, 1e-12))

# ================================================================== L12
f = 'l12-too-many-models'
em = get(f, 'screens[1].canvas.params.params.em'); rt = get(f, 'screens[1].canvas.params.params.rt')
C('l12 S1 exact line and rule of thumb', all(close(em[n - 1], emax(n) / math.sqrt(3), 6e-5) for n in (1, 2, 3, 14, 15, 30, 40, 100)) and all(close(rt[n - 1], math.sqrt(2 * math.log(n) / 3), 6e-5) for n in range(1, 101)))
C('l12 S1 key and slips', get(f, 'screens[1].widget.answer') == next(n for n in range(1, 101) if em[n - 1] >= 1.0) and wrongv(f, 'screens[1].widget.wrong', 'thumb') == next(n for n in range(1, 101) if rt[n - 1] >= 1.0) and all(a <= b for a, b in zip(em, rt)))
bars = get(f, 'screens[0].canvas.state.values'); C('l12 S0 tallest bar is 200 days at 1.05', max(bars, key=bars.get) == 'k200' and bars['k200'] == 1.05)
C('l12 S2 best of 100 over 5 years', close(emax(100), nums(get(f, 'screens[2].explain.text'))[3], 6e-5) and close(emax(100) / math.sqrt(5), 1.121, 6e-4))
p = get(f, 'screens[7].prose'); C('l12 S7 prose (fix pass): over two fifths below for 3 tries, about a fifth below for 40', 1 - emax(3) / math.sqrt(2 * math.log(3)) > 0.4 and close(1 - emax(40) / math.sqrt(2 * math.log(40)), 0.2, 0.02)
  and 'the true average is over two fifths below it for 3 tries, and about a fifth below it for 40' in p)
C('l12 S7 key and slips', close(get(f, 'screens[7].widget.answer'), math.sqrt(2 * math.log(40) / 3), 6e-3) and close(wrongv(f, 'screens[7].widget.wrong', 'exact'), emax(40) / math.sqrt(3), 6e-3) and close(wrongv(f, 'screens[7].widget.wrong', 'nosqrtT'), math.sqrt(2 * math.log(40)), 6e-3))
p = get(f, 'screens[8].prose'); pex = {n: 1 - stats.norm.cdf(math.sqrt(2 * math.log(n))) ** n for n in (3, 40, 100)}
C('l12 S8 "seldom passes sqrt(2 ln N)"', not ('seldom passes' in p) or max(pex.values()) < 0.10, 'the largest of N standard normals passes sqrt(2 ln N) with chance %.2f at N = 3, %.2f at 40 and %.2f at 100: about one search in eight' % (pex[3], pex[40], pex[100]))
rng = np.random.default_rng(3); c = rng.standard_normal((REP(200_000), 1)); ee = rng.standard_normal((REP(200_000), 40))
C('l12 S4 correlated tries: mean best 0.39', close(((math.sqrt(0.9) * c + math.sqrt(0.1) * ee).max(1) / math.sqrt(3)).mean(), 0.39, 0.012) and close(math.sqrt(0.1) * emax(40) / math.sqrt(3), 0.39, 6e-3) and '0.9487' in get(f, 'screens[4].canvas.params.sim.outcome'))
e = nums(get(f, 'screens[5].explain.text')); C('l12 S5 noise best 0.49 and 1.18', close(e[1], emax(3) / math.sqrt(3), 6e-3) and close(e[4], emax(30) / math.sqrt(3), 6e-3))
C('l12 S9 key and slip; quiz', close(get(f, 'screens[9].widget.answer'), 1.30 - 1.25, 1e-9) and close(wrongv(f, 'screens[9].widget.wrong', 'thumb'), 1.30 - 1.57, 1e-9) and close(get(f, 'quiz[1].widget.answer'), np.mean([0.2, -0.4, 1.6, 0.1, -0.3]), 1e-9) and close(1 / math.sqrt(5), 0.45, 6e-3))

# ================================================================== reviews, homework, problems: keys and slips
f = 'review-1'
C('review-1 keys', get(f, 'items[0].widget.answer') == 0.2 * 600 and get(f, 'items[3].widget.answer') == 9 and get(f, 'items[6].widget.answer') == 3 * (4 * 6 + 1) and close((0.170 - 0.150) / 0.170, 0.12, 6e-3) and close(0.03 / math.sqrt(5), 0.013, 6e-4))
tab = get(f, 'items[4].canvas.params.rows'); bst = min(tab, key=lambda r: float(r[1])); lim = float(bst[1]) + float(bst[2])
C('review-1 one-standard-error pick', max(float(r[0]) for r in tab if float(r[1]) <= lim + 1e-12) == 10 and opt(f, 'items[4].widget.options', 'a10').get('correct'))
f = 'review-2'
C('review-2 keys', get(f, 'items[1].widget.answer') == tss(500, 4)[3][3] and get(f, 'items[2].widget.answer') == 9 + 9 + 3 and close(get(f, 'items[3].widget.answer'), (200 + 200 + 200) / 240, 1e-9)
  and close(get(f, 'items[6].widget.answer'), math.sqrt(0.55 * 0.45 / 100), 6e-5) and close(s7[1] / s7[0], 2.2, 0.05) and close(rr[1] / rr[0], 1.09, 0.006) and wrongv(f, 'items[1].widget.wrong', 'q') == 500 - 125)
f = 'review-3'
C('review-3 keys', close(get(f, 'items[2].widget.answer'), 0.20 * 0.15, 1e-9) and close(get(f, 'items[3].widget.answer'), math.sqrt(2 * math.log(20)) / 2, 6e-3) and close(emax(20), 1.8675, 6e-5) and get(f, 'items[4].widget.answer') == 2
  and close(hr[2], 0.53, 6e-3) and close((S[:, 0] - S[:, 1]).mean(), nums(get(f, 'items[1].explain.text'))[-1], 6e-3) and close(wrongv(f, 'items[3].widget.wrong', 'overT'), math.sqrt(2 * math.log(20)) / 4, 6e-3))
f = 'homework-1'
C('homework-1 keys', close(get(f, 'items[4].widget.answer'), 0.25 * math.sqrt(2 / 200), 1e-9) and close(get(f, 'items[5].widget.answer'), math.comb(400, 25) / math.comb(500, 25), 2e-4) and close(get(f, 'items[5].widget.wrong')[0]['value'], 0.8 ** 25, 1e-4)
  and get(f, 'items[8].widget.answer') == 5 * (3 * 8 + 1) and close(p1, 0.03, 6e-3) and '1005' in get(f, 'items[3].model') and close(np.mean([3, 3, 10, 10, 1]), 5.4, 1e-9))
d, raw = [], []
for tr, te in cvf.split(Xc):
    ms = [np.mean((Ridge(alpha=a).fit(Xc[tr], yc[tr]).predict(Xc[te]) - yc[te]) ** 2) for a in (1, 3)]; d.append(ms[0] - ms[1]); raw.append(ms[0])
e = nums(get(f, 'items[1].explain.text')); C('homework-1 paired differences: sd 0.002 against raw 0.03', close(e[2], np.std(d), 6e-4) and close(e[3], np.std(raw), 6e-3))
f = 'homework-2'
t4 = tss(400, 4, test_size=50, gap=4); C('homework-2 table = TimeSeriesSplit(4, test_size=50, gap=4)', [[r[1]['answer'], r[2]['answer']] for r in get(f, 'items[1].widget.rows')] == [[t[1], t[3]] for t in t4])
C('homework-2 keys', get(f, 'items[2].widget.answer') == len(pti(1000, 400, 500, 20, 10)) and close(get(f, 'items[3].widget.answer'), (0.47 - 0.51) / math.sqrt(0.25 / 250), 0.1)
  and close(wrongv(f, 'items[3].widget.wrong', 'from58'), (0.47 - 0.58) / math.sqrt(0.25 / 250), 0.1) and close(0.11 / math.sqrt(0.25 / 250 + 0.25 / 1000), 3, 0.2) and close(148 / 1000, 0.15, 6e-3))
f = 'homework-3'
C('homework-3 keys', get(f, 'items[0].widget.answer') == 5 and close(get(f, 'items[2].widget.answer'), 0.5 + math.asin(0.2) / math.pi, 2e-4) and close(get(f, 'items[3].widget.answer'), 0.078 - 0.065, 1e-9)
  and close(get(f, 'items[4].widget.answer'), stats.norm.ppf(1 - 0.05 / 30) / math.sqrt(3), 6e-3) and close(get(f, 'items[5].widget.answer'), 2 * math.log(40) / 0.25, 0.3) and close(stats.norm.ppf(1 - 0.05 / 30), 2.94, 6e-3))
mdl = get(f, 'items[8].widget.model'); C('homework-3 review model numbers', close(emax(30) / math.sqrt(8), 0.72, 6e-3) and close(math.sqrt(2 * math.log(30) / 8), 0.92, 6e-3) and '2.04/\\sqrt 8 = 0.72' in mdl and close(hr[10], 0.67, 6e-3) and close(vals['te'], 0.45, 1e-9))
f = 'problems-1'
ans = lambda i, j: get(f, 'items[%d].parts[%d].widget.answer' % (i, j))
C('problems-1 flood claims', ans(0, 0) == round(2 * 0.36 ** 2 / 0.03 ** 2) and ans(0, 1) == 0.75 * (1152 - 288) and ans(0, 2) == 864 and close(ans(0, 3), math.comb(864, 12) / math.comb(1152, 12), 6e-5)
  and close(ans(0, 4), 4 * math.comb(864, 12) / math.comb(1152, 12) - 6 * math.comb(576, 12) / math.comb(1152, 12), 5e-4) and close(math.comb(576, 12) / math.comb(1152, 12), 0.00023, 6e-6))
fm = [1.84, 2.11, 1.97, 2.26, 1.92]; C('problems-1 van prices', close(ans(1, 0), np.mean(fm), 1e-9) and close(ans(1, 1), np.std(fm), 5e-4) and close(ans(1, 2), 2.02 + 0.149, 1e-9) and ans(1, 3) == 10 and ans(1, 4) == 1000 * math.sqrt(2.25)
  and close(wrongv(f, 'items[1].parts[1].widget.wrong', 'ddof-one'), np.std(fm, ddof=1), 5e-4))
C('problems-1 arrears grid', ans(2, 0) == 6 * 18 + 1 and ans(2, 1) == 4 * 109 and ans(2, 2) == 640 * 3 / 4 * 5 / 6 and close(ans(2, 3), 40 / 480 - 40 / 640, 1e-4) and ans(2, 4) == 109 * next(k for k in range(2, 50) if 0.0625 / (k - 1) <= 0.007))
C('problems-1 rent seeds', close(ans(3, 0), 0.81 * math.sqrt(2 / 600), 7e-5) and close(emax(16), 1.766, 6e-4) and close(ans(3, 1), 0.81 - 1.766 * 0.0468, 5e-4) and close(ans(3, 2), (0.81 - 0.727) / 0.81, 5e-4) and ans(3, 3) == math.ceil(2 * (1.766 / 0.04) ** 2))
def rent(seed):
    rng = np.random.default_rng(seed); X = rng.standard_normal((3000, 5)); y = X @ np.array([1, .5, -.5, .2, 0]) + 0.9 * rng.standard_normal(3000); out = []
    for s in range(16):
        a, b, c2, d2 = train_test_split(X, y, test_size=0.2, random_state=s); out.append(np.mean((LinearRegression().fit(a, c2).predict(b) - d2) ** 2))
    return np.std(out, ddof=1), min(out)
R = np.array([rent(s) for s in range(REP(200))]); e = nums(get(f, 'items[3].parts[1].explain.text'))
C('problems-1 rent: resplits of the same flats spread nearer 0.042, best nearer 0.74 (MC)', close(R[:, 0].mean(), e[4], 0.003) and close(R[:, 1].mean(), e[5], 0.008) and close(0.81 * math.sqrt(2 / 600) * math.sqrt(1 - 600 / 3000), e[4], 6e-4), '%.4f %.4f' % (R[:, 0].mean(), R[:, 1].mean()))
f = 'problems-2'
g6 = [2, 4, 8, 9, 10, 9]; C('problems-2 gas demand', close(ans(0, 0), ac(np.array(g6, float), 1), 1e-12) and close(wrongv(f, 'items[0].parts[0].widget.wrong', 'pearson'), np.corrcoef(g6[:-1], g6[1:])[0, 1], 5e-4) and ans(0, 1) == tss(1400, 6)[5][2]
  and close(ans(0, 2), (200 * sum([5.2, 4.6, 4.4, 4.9, 6.1, 5.6]) + 75 * 8.0) / 1275, 5e-5) and close(ans(0, 3), 5.30 / 2.12, 1e-9))
t8 = tss(1260, 8, test_size=140, gap=14); C('problems-2 forward label', ans(1, 0) == 14 and ans(1, 1) == 29 and ans(1, 2) == 1260 - 140 - 14 - 14 - 29 and ans(1, 3) == t8[0][1] and ans(1, 4) == t8[7][2] and len(pti(1260, 560, 700, 15, 29)) == ans(1, 2))
C('problems-2 signal break', close(ans(2, 0), math.sqrt(2 / 140), 5e-5) and close(ans(2, 1), 0.31 / 0.1195, 0.05) and ans(2, 2) == tss(1120, 7)[4][2] and close(ans(2, 3), (np.mean([1.31, 1.38, 1.44]).round(3) - 1) / 0.0690, 0.05) and close(ans(2, 4), 1 + 2 * 0.0690, 1e-9)
  and 1 - stats.chi2.cdf(1.31 * 140, 140) < 0.01)
C('problems-2 spread blocks', ans(3, 0) == 5 / 8 and close(ans(3, 1), 14 * 0.8, 1e-9) and ans(3, 2) == next(g for g in range(9) if (7 - g) / 8 < 0.4) and ans(3, 3) == 200 // 8)
rng = np.random.default_rng(4); dd = rng.standard_normal((REP(40000), 11)); C('problems-2 overlap share is the correlation (MC)', close(np.corrcoef(dd[:, 0:8].sum(1), dd[:, 3:11].sum(1))[0, 1], 0.625, 0.02))
f = 'problems-3'
wk = nums(get(f, 'items[0].prose'))[1:17]; C('problems-3 scaler', len(wk) == 16 and close(ans(0, 0), np.std(wk), 6e-4) and close(ans(0, 1), np.std(wk[:12]), 6e-4) and close(ans(0, 2), (20 - 14) / 1.780, 5e-3)
  and ans(0, 3) == sum(1 for w in wk[12:] if (w - 14) / np.std(wk[:12]) > 3) and max(abs(w - np.mean(wk[12:])) / np.std(wk[12:]) for w in wk[12:]) < 1.35)
rho = 2 / math.sqrt(15); C('problems-3 target encoding', close(ans(1, 0), rho, 5e-5) and close(ans(1, 1), rho ** 2, 5e-5) and close(ans(1, 2), 0.5164 * math.sqrt(98) / math.sqrt(1 - 0.5164 ** 2), 5e-3) and close(stats.norm.ppf(1 - 0.05 / 40), 3.02, 6e-3))
rng = np.random.default_rng(5); yy = rng.standard_normal((REP(200_000), 12)); C('problems-3 target encoding correlation (MC)', close(np.corrcoef((2 * yy[:, 0] + yy[:, 1:].sum(1)) / 13, yy[:, 0])[0, 1], rho, 0.01))
C('problems-3 closed funds', close(ans(2, 0), (9.2 - 6.68) / (36 / 200), 1e-9) and close(ans(2, 1), (8.4 - 2.52) / 9, 5e-4) and close(ans(2, 2), 1.63 / math.sqrt(7), 5e-4) and close(emax(12), 1.63, 6e-3) and close(emax(5), 1.16, 6e-3) and close(ans(2, 3), 0.653 - 0.616, 6e-3))
C('problems-3 carry lookbacks', close(ans(3, 0), 1 / math.sqrt(6), 5e-5) and close(ans(3, 1), 1.03 * 0.4082, 6e-4) and close(emax(4), 1.03, 6e-3) and close(emax(24), 1.95, 6e-3) and close(ans(3, 2), 0.95 - 0.420, 5e-3) and close(ans(3, 3), 0.95 / 0.4082, 5e-3)
  and close(stats.norm.ppf(1 - 0.05 / 4), 2.24, 6e-3) and close(stats.norm.ppf(1 - 0.05 / 24), 2.87, 6e-3))

# ================================================================== code widgets: solution, starter and mutants through the page's test harness
MUTANTS = []   # the auditor's own mutants for byKey.test-N lines that have no mutant in the JSON: (file, path, N, source)
def add(f, p, t, src): MUTANTS.append((f, p, t, src.strip('\n') + '\n'))
add('l3-tuning', 'screens[6]', 7, '''
def pick_one_se(means, sds, alphas):
    best = min(range(len(means)), key=lambda i: means[i])
    limit = means[best] + sds[best]
    return [a for a, m in zip(alphas, means) if m <= limit][-1]
''')
add('l4-nested', 'screens[10]', 1, '''
def count_fits(k_outer, k_inner, grid_size):
    return k_outer * k_inner * grid_size
''')
add('l9-knows-the-answer', 'screens[6]', 1, '''
from sklearn.linear_model import LinearRegression
def leak_score_gap(X_clean, X_leaky, y, n_train):
    scores = []
    for X in (X_clean, X_leaky):
        model = LinearRegression()
        model.fit(X[:n_train], y[:n_train])
        r2 = model.score(X[:n_train], y[:n_train])
        scores.append(round(float(r2), 3))
    return tuple(scores)
''')
add('l10-scaling-with-future', 'screens[2]', 1, '''
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error
def scale_leak_gap(X, y, n_train):
    def test_mse(scaler):
        Z = scaler.transform(X)
        model = Ridge(alpha=10.0).fit(Z[:n_train], y[:n_train])
        pred = model.predict(Z[n_train:])
        return round(float(mean_squared_error(y[n_train:], pred)), 4)
    leaky = test_mse(StandardScaler().fit(X))
    clean = test_mse(StandardScaler().fit(X))
    return leaky, clean
''')
add('l10-scaling-with-future', 'screens[4]', 1, '''
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
def pipeline_cv(X, y, folds):
    Xs = StandardScaler().fit_transform(X)
    scores = cross_val_score(Ridge(), Xs, y, cv=TimeSeriesSplit(n_splits=folds), scoring="neg_mean_squared_error")
    return round(float(-scores.mean()), 4)
''')
add('l10-scaling-with-future', 'screens[7]', 1, '''
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import Pipeline
def select_then_cv_vs_cv_then_select(X, y, k_features, folds):
    cv = KFold(n_splits=folds)
    X_k = SelectKBest(f_regression, k=k_features).fit_transform(X, y)
    leaky = cross_val_score(LinearRegression(), X_k, y, cv=cv).mean()
    pipe = Pipeline([("select", SelectKBest(f_regression, k=k_features)), ("model", LinearRegression())])
    honest = cross_val_score(pipe, X_k, y, cv=cv).mean()
    return round(float(leaky), 3), round(float(honest), 3)
''')
add('l11-dead-companies', 'screens[2]', 7, '''
def survivor_bias(panel, alive_at_end):
    surv = panel[alive_at_end].mean(axis=1)
    everyone = panel.mean(axis=1)
    return (round(float(12 * surv.sum() / 120), 4), round(float(12 * everyone.sum() / 120), 4))
''')
add('l11-dead-companies', 'screens[3]', 2, '''
def dropna_kills(panel):
    return int(panel.iloc[-1].isna().sum())
''')
add('l11-dead-companies', 'screens[4]', 2, '''
def universe_as_of(members, date):
    return sorted(f for f, start, end in members if start <= date and (end is None or date <= end))
''')
add('l11-dead-companies', 'screens[4]', 4, '''
def universe_as_of(members, date):
    return sorted(f for f, start, end in members if start < date and (end is None or date < end))
''')
add('l12-too-many-models', 'screens[2]', 1, '''
import numpy as np
def expected_max_sharpe(n_trials, n_obs, seed, sims):
    rng = np.random.default_rng(seed)
    se = 1 / np.sqrt(n_obs)
    sharpes = rng.standard_normal((sims, n_trials)) * se
    return round(float(sharpes.max(axis=1).mean()), 2)
''')
add('l12-too-many-models', 'screens[2]', 9, '''
import numpy as np
def expected_max_sharpe(n_trials, n_obs, seed, sims):
    rng = np.random.default_rng(seed)
    se = np.sqrt(252 / n_obs)
    sharpes = rng.standard_normal((sims, n_trials)) * se
    best = sharpes.max(axis=1) if n_trials > 1 else np.abs(sharpes[:, 0])
    return round(float(best.mean()), 2)
''')
add('l12-too-many-models', 'screens[3]', 4, '''
def haircut(best_sharpe, n_trials, n_obs):
    noise_best = expected_max_sharpe(n_trials, n_obs, 1, 20000)
    return max(0.0, round(best_sharpe - noise_best, 2))
''')
add('l12-too-many-models', 'screens[6]', 1, '''
def trials_log_count(log):
    return len([config for action, config in log if action in ("fit", "look")])
''')
add('l12-too-many-models', 'screens[6]', 1, '''
def trials_log_count(log):
    return len({config for action, config in log if action == "fit"})
''')
add('l12-too-many-models', 'screens[6]', 5, '''
def trials_log_count(log):
    seen = set()
    for action, config in log:
        if action in ("fit", "look"): seen.add(config)
        elif action == "drop": seen.discard(config)
    return len(seen)
''')
HW2 = '''
import numpy as np
import pandas as pd
def label_table(px, h):
    %s
def train_dates(px, h, test_start, test_end):
    s = px.index.get_loc(pd.Timestamp(test_start))
    e = px.index.get_loc(pd.Timestamp(test_end))
    pos = np.arange(len(px))
    clear = (pos <= s - h) | (pos >= e + h)
    labelled = %s
    return list(px.index[clear & labelled])
'''
OKL, OKT = 'return px.shift(-h) / px - 1', 'label_table(px, h).notna().any(axis=1).to_numpy()'
add('homework-2', 'items[8]', 1, HW2 % ('return px / px.shift(h) - 1', OKT))
add('homework-2', 'items[8]', 3, HW2 % ('p = px.ffill(); return p.shift(-h) / p - 1', OKT))
add('homework-2', 'items[8]', 7, HW2 % (OKL, 'np.ones(len(px), bool)'))
add('homework-2', 'items[8]', 10, HW2 % (OKL, '(pos < len(px) - h)'))
add('homework-3', 'items[1]', 3, '''
def pit_value(versions, as_of):
    best = {}
    for period, value, published in versions:
        if published < as_of:
            if period not in best or published >= best[period][1]: best[period] = (value, published)
    return {p: v for p, (v, _) in best.items()}
''')
add('homework-3', 'items[1]', 6, '''
def pit_value(versions, as_of):
    best = {}
    for period, value, published in versions:
        if published <= as_of: best[period] = value
    return best
''')
HW3 = '''
import numpy as np
import pandas as pd
def survivor_free_returns(rets, listings, delist):
    months = rets.index
    held = pd.DataFrame(False, index=months, columns=rets.columns)
    r = rets.copy()
    for firm, first, last in listings:
        alive = %s
        held[firm] = alive
        if %s:
            base = r.loc[last, firm]
            base = 0.0 if np.isnan(base) else base
            r.loc[last, firm] = (1 + base) * (1 + delist[firm]) - 1
    %s
    return pd.DataFrame({"held": held.sum(axis=1), "ret": r.where(held).mean(axis=1)})
'''
ALIVE = '(months >= first) & ((months <= last) if last else True)'
add('homework-3', 'items[9]', 1, HW3 % (ALIVE, 'last in months', 'held = rets.notna() | held'))
add('homework-3', 'items[9]', 2, HW3 % ('(months >= first) & ((months < last) if last else True)', 'last in months', ''))
add('homework-3', 'items[9]', 3, HW3 % (ALIVE, 'False', ''))
add('homework-3', 'items[9]', 5, HW3 % (ALIVE, 'last', ''))
add('homework-3', 'items[9]', 9, HW3 % (ALIVE, 'last and last >= months[0]', ''))

def same(a, b, mode, tol):
    if isinstance(a, pd.DataFrame): a = a.to_numpy().tolist()
    if isinstance(a, np.ndarray): a = a.tolist()
    if isinstance(a, dict) or isinstance(b, dict): return a == b
    if isinstance(a, (list, tuple)) or isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and len(a) == len(b) and all(same(x, y, mode, tol) for x, y in zip(a, b))
    if a is None or b is None or isinstance(a, (str, bool)) or isinstance(b, (str, bool)): return a == b and type(a) == type(b) or (a == b and isinstance(a, (bool, np.bool_)))
    if mode == 'isclose':
        try: return math.isclose(float(a), float(b), rel_tol=tol.get('rel', 0) if tol else 1e-9, abs_tol=tol.get('abs', 0) if tol else 1e-12)
        except Exception: return False
    return a == b
def first_fail(spec, source):
    ns = {'__name__': 'zq'}
    try:
        exec(spec.get('prelude', ''), ns); exec(source, ns)
    except Exception: return 'error'
    for i, t in enumerate(spec['tests'], 1):
        try:
            if t.get('setup'): exec(t['setup'], ns)
            got = eval(t['call'], ns); want = eval(t['expect'], {'nan': float('nan'), 'None': None, 'True': True, 'False': False})
            if not same(got, want, t.get('compare', 'equal'), t.get('tol')): return i
        except Exception: return i
    return None
def code_widgets():
    for fn in sorted(os.listdir(ROOT)):
        if not re.match(r'(l\d+|homework|review|problems)', fn): continue
        j = J(fn[:-5])
        for key in ('screens', 'items', 'quiz'):
            for i, it in enumerate(j.get(key, [])):
                w = it.get('widget') or {}
                if w.get('kind') == 'code': yield fn[:-5], '%s[%d]' % (key, i), it, w
if not NO_CODE:
    for fn, path, it, w in code_widgets():
        bk = (it.get('feedback') or {}).get('byKey') or {}
        C('code %s %s solution passes' % (fn, path), first_fail(w, w['solution']) is None, str(first_fail(w, w['solution'])))
        C('code %s %s starter fails' % (fn, path), first_fail(w, w['starter']) is not None)
        hw = re.search(r'Check runs (\d+) hidden tests', w.get('how', ''))
        C('code %s %s "how" counts its hidden tests' % (fn, path), hw is not None and int(hw.group(1)) == len(w['tests']), w.get('how', '')[:60])
        reached = set()
        for src, t, who in [(m['source'], m['test'], 'json') for m in w.get('mutants', [])] + [(s, t, 'auditor') for f2, p2, t, s in MUTANTS if (f2, p2) == (fn, path)]:
            ff = first_fail(w, src); reached.add(ff)
            C('code %s %s %s mutant first fails test %d' % (fn, path, who, t), ff == t, 'first fails %s' % ff)
        for k in bk:
            if k.startswith('test-'):
                C('code %s %s byKey.%s is reached by a mutant' % (fn, path, k), int(k[5:]) in reached, 'no wrong program in the JSON or in this script first fails that test')
    # l6 screens[7] known limit: the lines still say what happens
    w = J('l6-walking-forward')['screens'][7]['widget']
    inner = w['solution'].replace('from sklearn.model_selection import TimeSeriesSplit\n', '').replace('    cv = TimeSeriesSplit(', '    from sklearn.model_selection import TimeSeriesSplit\n    cv = TimeSeriesSplit(')
    C('l6 S7 known limit: correct code importing inside the function fails only test 6, and how and byKey.test-6 say so', first_fail(w, inner) == 6 and 'keep its import at the top' in w['how']
      and 'the test swaps that name' in J('l6-walking-forward')['screens'][7]['feedback']['byKey']['test-6'])

# ================================================================== fix pass (round 3): the new sentences, read from the JSON
f = 'l5-shuffling-lies'; why = opt(f, 'screens[3].widget.options', 'luck')['why']
C('fix l5 S3 names data seeds 0 to 15 and the range 1.2 to 3.4', 'Across data seeds 0 to 15 the gap ranges from 1.2 to 3.4 times' in why and close(q16.min(), 1.2, 0.05) and close(q16.max(), 3.4, 0.05) and (q16 > 1).all())
f = 'l6-walking-forward'; txt = opt(f, 'quiz[0].widget.options', 'fine')['why'] + ' ' + get(f, 'quiz[0].explain.text')
C('fix l6 quiz1 "over five years" and "the next 1,360"', 'never refitted in over five years' in txt and 5 < 1360 / 252 < 6 and 'predicting the next 1,360' in txt and nums(get(f, 'quiz[0].prose'))[1] == 1360)
f = 'l7-purging'; e = get(f, 'screens[10].explain.text'); t8 = [t for t in get(f, 'screens[8].widget.tests') if 'h=20' in t['setup']][0]
C('fix l7 S10 quotes the blocked-fold purge of screen 8 (50 blocks, h = 20, embargo 5)', 'purging a 20-day label in blocked folds, with an embargo of 5, raised the error from 10.31 to 14.47' in e
  and t8['call'] == 'list(purged_cv_mse(X, y, 50, 20, 5))' and np.allclose(json.loads(t8['expect']), [10.31, 14.47], atol=0.005))
f = 'l9-knows-the-answer'
C('fix l9 S4 explain: this centred 21-day window leaks 10 label days (label days 1 to 21)', 'this centred 21-day window leaks 10 days of the label' in get(f, 'screens[4].explain.text') and shift(21) == 10
  and len([d for d in range(-shift(21), 21 - shift(21)) if 1 <= d <= 21]) == 10)
C('fix l9 S4 fb.correct: moved (w - 1) // 2 days earlier, 10 for w = 21', '$(w - 1) // 2$ days earlier: 10 days for $w = 21$' in get(f, 'screens[4].feedback.correct') and all(shift(w) == (w - 1) // 2 for w in (3, 4, 5, 20, 21)))
f = 'l12-too-many-models'; p = get(f, 'screens[8].prose'); pN = 1 - stats.norm.cdf(math.sqrt(2 * math.log(40))) ** 40
C('fix l12 S8: the largest averages less than the bound and passes it about one time in eight for N = 40', 'averages less than $\\sqrt{2 \\ln N}$, and for $N = 40$ passes it about one time in eight' in p
  and all(emax(n) < math.sqrt(2 * math.log(n)) for n in (3, 40, 100)) and round(1 / pN) == 8, 'P = %.4f, one in %.2f' % (pN, 1 / pN))

print('%d checks, %d failed' % (N[0], len(FAILS)))
sys.exit(1 if FAILS else 0)
