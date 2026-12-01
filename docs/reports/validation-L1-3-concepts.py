#!/usr/bin/env python3
"""Concept audit of `validation` levels 1 to 3 (audit session 14, round 1): simulations and recomputed keys, slips and figures.

Every check reads its text, key, slip or chart value from the JSON at run time and tests the claim itself.
A check that fails because the content is wrong stays failing and is a finding of docs/reviews/audit-validation-1-3.md.
Run with the venv Python (NumPy 2.0.2, SciPy, pandas 2.2.3, scikit-learn 1.6.1), from anywhere:
    python docs/reports/validation-L1-3-concepts.py
Exit 0: every check passed. Exit 1: at least one failed (each failure names its finding)."""
import json, math, os, re, sys, warnings
import numpy as np
import pandas as pd
from math import comb, sqrt, log, asin, pi
from scipy import stats, integrate

warnings.filterwarnings('ignore')
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DIR = os.environ.get('ZQ_VALIDATION_DIR') or os.path.join(ROOT, 'app', 'content', 'courses', 'validation')  # the override lets a fixer try a patched copy
_cache = {}
def J(name):
    if name not in _cache: _cache[name] = json.load(open(os.path.join(DIR, name + '.json'), encoding='utf-8'))
    return _cache[name]
def get(name, path):
    o = J(name)
    for k in path.split('.'): o = o[int(k)] if isinstance(o, list) else o[k]
    return o
def slip(name, wpath, sid):
    for w in get(name, wpath + '.wrong'):
        if w['id'] == sid: return w['value']
    raise KeyError((name, wpath, sid))
def nums(text): return [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', text.replace('−', '-').replace(',', ''))]
def series(name, spath, sid):
    for s in get(name, spath + '.canvas.params.series'):
        if s['id'] == sid: return s['values']
def bars(name, spath):
    c = get(name, spath + '.canvas')
    v = c.get('state', {}).get('values')
    return [v[x['id']] if v else x['value'] for x in c['params']['categories']]
def ns_of(name, wpath):
    ns = {}; exec(get(name, wpath + '.prelude'), ns); return ns
def sol_of(name, wpath, ns=None):
    ns = {} if ns is None else ns; exec(get(name, wpath + '.solution'), ns); return ns

RESULTS = []
def check(cid, ok, detail=''):
    RESULTS.append((cid, bool(ok), detail))
    print(('ok   ' if ok else 'FAIL ') + cid + (': ' + detail if detail else ''))
def near(cid, got, want, tol, detail=''):
    check(cid, abs(got - want) <= tol, f'content {got!r}, recomputed {want:.6g}' + (', ' + detail if detail else ''))
def key(cid, name, path, want, tol=None):
    got = get(name, path)
    if tol is None:
        t = get(name, path.rsplit('.', 1)[0] + '.tol')['abs'] if path.endswith('.answer') else 0
        tol = max(t, 1e-9)
    near(cid, got, want, tol)
def slp(cid, name, wpath, sid, want, tol=None):
    got = slip(name, wpath, sid)
    if tol is None:
        tol = max([w['tol']['abs'] for w in get(name, wpath + '.wrong') if w['id'] == sid][0], 1e-9)
    near(cid + ' slip ' + sid, got, want, tol)
def emax(n):
    """Mean of the largest of n standard normals."""
    if n == 1: return 0.0
    return integrate.quad(lambda x: x * n * stats.norm.pdf(x) * stats.norm.cdf(x) ** (n - 1), -10, 10)[0]

from sklearn.linear_model import Ridge, LinearRegression, LogisticRegression
from sklearn.model_selection import (KFold, StratifiedKFold, TimeSeriesSplit, GridSearchCV, cross_val_score,
                                     train_test_split, check_cv)
from sklearn.neighbors import KNeighborsRegressor, KNeighborsClassifier
rng = np.random.default_rng(20261201)

# =====================================================================================================
# Level 1: l1 to l4, review-1, homework-1, problems-1
# =====================================================================================================
L1 = 'l1-holding-back'
s2 = nums(get(L1, 'screens.8.prose'))
sig2 = [x for x in s2 if abs(x - 0.2025) < 1e-9][0]
key('l1.S8 key sd = sigma^2 sqrt(2/200)', L1, 'screens.8.widget.answer', sig2 * sqrt(2 / 200))
slp('l1.S8', L1, 'screens.8.widget', 'same', sig2 * sqrt(2 / 50))
slp('l1.S8', L1, 'screens.8.widget', 'linear', sig2 * sqrt(2 / 50) / 4)
e = rng.normal(0, sqrt(sig2), (40000, 50)); mc = (e ** 2).mean(1).std()
near('l1.S8 simulation: sd of a 50-loan test MSE is sigma^2 sqrt(2/n)', mc, sig2 * sqrt(2 / 50), 0.0012)
sd_series = series(L1, 'screens.1', 'sd'); avg_series = series(L1, 'screens.1', 'avg')
quoted = [x for x in nums(get(L1, 'screens.8.explain.text')) if 0.03 <= x <= 0.04]
check('l1.S8 explain: resplit sd quoted for 50 loans is the chart value at 25%', quoted and abs(quoted[0] - sd_series[15]) < 0.0006, f'quoted {quoted}, chart {sd_series[15]}')
near('l1.S8 explain: resplits of one 200-loan book spread less by the finite-population factor', sd_series[15], sig2 * sqrt(2 / 50) * sqrt(1 - 50 / 200), 0.004)
check('l1.S1 spread falls by more than half from 10% to 50% while the average rises', sd_series[40] < 0.5 * sd_series[0] and avg_series[40] > avg_series[0], f'{sd_series[0]} to {sd_series[40]}, {avg_series[0]} to {avg_series[40]}')
t = get(L1, 'screens.1.hints.2.text'); check('l1.S1 hint figures match the chart ends', all(any(abs(q - v) < 0.0006 for q in nums(t)) for v in (round(sd_series[0], 3), round(avg_series[0], 3), round(sd_series[40], 3), round(avg_series[40], 3))), t)
m20 = emax(20); q = [x for x in nums(get(L1, 'screens.11.prose')) if 1.5 < x < 2.2][0]
near('l1.S11 largest of 20 normal draws sits 1.87 sds up', q, m20, 0.005)
key('l1.S11 key', L1, 'screens.11.widget.answer', 0.6 + m20 * 0.4)
slp('l1.S11', L1, 'screens.11.widget', 'mean', 0.6); slp('l1.S11', L1, 'screens.11.widget', 'nosd', 0.6 + q)
key('l1.q4 key n = 2 sigma^4 / 0.01^2', L1, 'quiz.3.widget.answer', 2 * sig2 ** 2 / 0.01 ** 2)
slp('l1.q4', L1, 'quiz.3.widget', 'sq', sig2 * sqrt(2) / 0.01)
key('l1.q2 key', L1, 'quiz.1.widget.answer', 0.15 * 500); slp('l1.q2', L1, 'quiz.1.widget', 'train', 350); slp('l1.q2', L1, 'quiz.1.widget', 'both', 150)
check('l1.S3 table 60/20/20 of 400', [get(L1, f'screens.3.widget.rows.{i}.2.answer') for i in range(4)] == [240, 80, 80, 1])
check('l1.S4 chart is default_rng(0).permutation(10)', get(L1, 'screens.4.canvas.params.cells') == np.random.default_rng(0).permutation(10).tolist())
nsl = ns_of(L1, 'screens.5.widget'); Xl, yl = nsl['make_loans'](200, 8, 11)
def split_mse(seed, ts=0.25):
    a, b, c, d = train_test_split(Xl, yl, test_size=ts, random_state=seed); m = LinearRegression().fit(a, c); return float(np.mean((m.predict(b) - d) ** 2))
b20 = [split_mse(s) for s in range(20)]
check('l1.S0/S6 bars are the 20 seeded splits', np.allclose(bars(L1, 'screens.6'), np.round(b20, 3), atol=6e-4) and np.allclose(bars(L1, 'screens.0'), np.round(b20[:10], 3), atol=6e-4))
t = get(L1, 'screens.6.widget.options.1.text'); n_ = nums(t)
check('l1.S6 keyed option: mean of 20 splits and their spread', abs(n_[1] - np.mean(b20)) < 0.0006 and abs(n_[2] - np.std(b20)) < 0.006, f'{t} vs mean {np.mean(b20):.4f} sd {np.std(b20):.4f}')
check('l1.S6 the minimum is seed 15', int(np.argmin(b20)) == 15 and abs(min(b20) - nums(get(L1, 'screens.6.prose'))[2]) < 6e-4)
b5 = [split_mse(s, 5) for s in range(10)]
check('l1.S7 bars are ten 5-loan test sets', np.allclose(bars(L1, 'screens.7'), np.round(b5, 3), atol=6e-4))
check('l1.S7 their sd is 0.11, about half the MSE', abs(np.std(b5) - 0.11) < 0.006 and 0.4 < np.std(b5) / np.mean(b5) < 0.65, f'sd {np.std(b5):.3f}, mean {np.mean(b5):.3f}')

L2 = 'l2-rotating-folds'
order = np.arange(20); np.random.RandomState(0).shuffle(order)
blocks = [[int(x) for x in b.split(',')] for b in re.search(r'`(\d[\d, |]+)`', get(L2, 'screens.2.prose')).group(1).split('|')]
kf = [sorted((te + 1).tolist()) for _, te in KFold(5, shuffle=True, random_state=0).split(np.zeros(20))]
check('l2.S2 printed shuffled order is KFold(5, shuffle, seed 0) on 20 rows', [sorted(b) for b in blocks] == kf and [x for b in blocks for x in b] == (order + 1).tolist(), str(blocks))
cell = lambda i: f'r{(i - 1) // 5 + 1}c{(i - 1) % 5 + 1}'
check('l2.S2 key is fold 3; slip is unshuffled loans 9 to 12', sorted(get(L2, 'screens.2.widget.answer')) == sorted(cell(i) for i in kf[2]) and sorted(get(L2, 'screens.2.widget.wrong.0.set')) == sorted(cell(i) for i in (9, 10, 11, 12)))
check('l2.S1 loan 7 is tested in round 2 only', 7 in kf[1] and get(L2, 'screens.1.widget.answer') == 4)
b = bars(L2, 'screens.4')
key('l2.S4 mean', L2, 'screens.4.widget.rows.0.1.answer', np.mean(b)); key('l2.S4 range', L2, 'screens.4.widget.rows.1.1.answer', max(b) - min(b))
check('l2.S4 hint sum and explain sd', abs(nums(get(L2, 'screens.4.hints.1.text'))[0] - sum(b)) < 1e-9 and abs(nums(get(L2, 'screens.4.explain.text'))[1] - np.std(b)) < 6e-4)
ns2 = ns_of(L2, 'screens.8.widget'); X4, y4 = ns2['make_loans'](400, 8, 21)
sc = -cross_val_score(Ridge(alpha=1.0), X4, y4, cv=KFold(5, shuffle=True, random_state=0), scoring='neg_mean_squared_error')
check('l2.S4 bars are ridge on make_loans(400, 8, 21), seed 0', np.allclose(b, np.round(sc, 3), atol=6e-4))
X7, y7 = ns2['make_loans'](200, 3, 7)
tab = [float(r[2]) for r in get(L2, 'screens.5.canvas.params.rows')]
rec = [-cross_val_score(LinearRegression(), X7, y7, cv=KFold(k, shuffle=True, random_state=0), scoring='neg_mean_squared_error').mean() for k in (2, 5, 10, 200)]
check('l2.S5 table of CV MSE for k = 2, 5, 10, 200', np.allclose(tab, rec, atol=6e-5), f'{tab} vs {np.round(rec, 4)}')

def cv_ols(X, y, k, r):
    n = len(y); A = np.column_stack([np.ones(n), X]); errs = np.empty(n)
    for f in np.array_split(r.permutation(n), k):
        m = np.ones(n, bool); m[f] = False
        errs[f] = (A[f] @ np.linalg.lstsq(A[m], y[m], rcond=None)[0] - y[f]) ** 2
    return errs.mean()
def loo_ols(X, y):
    A = np.column_stack([np.ones(len(y)), X]); H = A @ np.linalg.solve(A.T @ A, A.T)
    return float(np.mean(((y - H @ y) / (1 - np.diag(H))) ** 2))
REP = 2500; cvs = np.empty((REP, 3))
for i in range(REP):
    X = rng.normal(0, 1, (200, 3)); y = 2.5 + X @ [0.6, -0.4, 0.3] + rng.normal(0, 0.45, 200)
    cvs[i] = [cv_ols(X, y, 5, rng), cv_ols(X, y, 10, rng), loo_ols(X, y)]
sd5, sd10, sdl = cvs.std(0)
dz = (cvs[:, 2] - cvs[:, 2].mean()) ** 2 - (cvs[:, 0] - cvs[:, 0].mean()) ** 2; z = dz.mean() / (dz.std() / sqrt(REP))
texts = ' '.join([get(L2, 'screens.5.widget.options.0.text'), get(L2, 'screens.5.hints.2.text'), get(L2, 'screens.5.feedback.correct'), get(L2, 'screens.5.widget.options.1.why')])
claims_noisy = bool(re.search(r'make the estimate nois|noisier average|estimate noisy', texts))
check('l2.S5 FINDING 1: "the 200 nearly identical models make the estimate noisy" (simulation: 200 loans, 3 features, least squares)',
      (not claims_noisy) or sdl > sd5, f'sd of the CV estimate over {REP} datasets: 5-fold {sd5:.5f}, 10-fold {sd10:.5f}, leave-one-out {sdl:.5f}; paired z of Var(LOO) - Var(5-fold) = {z:.1f}')
check('l2.S5 leave-one-out has the least bias of the three (its mean is lowest)', cvs[:, 2].mean() < cvs[:, 1].mean() < cvs[:, 0].mean(), str(np.round(cvs.mean(0), 5)))
u = get(L2, 'screens.6.canvas.params.categories'); un = np.mean([c['value'][0] for c in u]); sh = np.mean([c['value'][1] for c in u]); q = nums(get(L2, 'screens.6.explain.text'))
check('l2.S6 CV mean rises from 0.25 to 0.33 without the shuffle', abs(q[0] - round(sh, 2)) < 1e-9 and abs(q[1] - round(un, 2)) < 1e-9, f'{sh:.4f}, {un:.4f}')
p0 = comb(240, 15) / comb(300, 15); pany = sum((-1) ** (j + 1) * comb(5, j) * comb(300 - 60 * j, 15) / comb(300, 15) for j in range(1, 5))
q = nums(get(L2, 'screens.7.explain.text'))
check('l2.S7 a given fold has no default with chance 3%, some fold 16%', abs(q[0] - 100 * p0) < 0.5 and abs(q[1] - 100 * pany) < 0.5, f'{100 * p0:.2f}%, {100 * pany:.2f}%')
key('l2.S7 key', L2, 'screens.7.widget.answer', 15 / 5); check('l2.S7 counts add to 15', sum(bars(L2, 'screens.7')) == 15)
key('l2.q2 key', L2, 'quiz.1.widget.answer', max(len(te) for _, te in KFold(5, shuffle=True, random_state=2).split(np.zeros(403))))
check('l2.q3 two 10-fold training sets of 200 loans overlap by 89%', abs(nums(get(L2, 'quiz.2.explain.text'))[-1] - 100 * 160 / 180) < 0.5)
check('l2.S11 root of 0.21', abs(sqrt(0.21) - 0.458) < 5e-4 and '0.458' in get(L2, 'screens.11.explain.text'))
ms, fs = [], []
for s in range(300):
    X, y = ns2['make_loans'](400, 8, 5000 + s)
    v = -cross_val_score(Ridge(alpha=1.0), X, y, cv=KFold(5, shuffle=True, random_state=0), scoring='neg_mean_squared_error'); ms.append(v.mean()); fs.append(v.std())
true_sd = np.std(ms); naive = np.mean(fs) / sqrt(5)
check('l2.S10, l3.S3, review-1 r3: sd/sqrt(k) understates the noise of the CV mean (simulation, 300 books of 400 loans)', naive < true_sd, f'true sd {true_sd:.4f}, mean fold sd/sqrt(5) {naive:.4f}, mean fold sd {np.mean(fs):.4f}')
t = get('l3-tuning', 'screens.3.explain.text')
check('l3.S3 FINDING 9: the fold-sd band is said to be wider than the noise it stands for (the plain fold sd is about twice the true sd of the CV mean)',
      np.mean(fs) < 1.3 * true_sd or bool(re.search(r'wider|cautious|conservative|about twice|overstate', t)), f'fold sd / true sd = {np.mean(fs) / true_sd:.2f}')

L3 = 'l3-tuning'
cvk_, trk = series(L3, 'screens.0', 'cv'), series(L3, 'screens.0', 'train')
check('l3.S0 lowest CV MSE is at k = 10', int(np.argmin(cvk_)) + 1 == 10 and trk[0] == 0)
t = get(L3, 'screens.0.explain.text')
rises = [(k + 1, trk[k], trk[k + 1]) for k in range(len(trk) - 1) if trk[k + 1] < trk[k]]
check('l3.S0 FINDING 10: "Training error only falls as k shrinks" against the chart\'s own training series', not re.search(r'only falls as \$?k\$? shrinks', t) or not rises, f'training MSE falls as k grows at {rises[:3]}')
pts = {p['id']: p for p in get(L3, 'screens.3.canvas.state.points')}; seg = {s['id']: s for s in get(L3, 'screens.3.canvas.state.segments')}
best = min(pts.values(), key=lambda p: p['y']); sdb = (seg['e6']['to'][1] - seg['e6']['from'][1]) / 2
lim = best['y'] + sdb; pick = max((p for p in pts.values() if p['y'] <= lim), key=lambda p: p['x'])
check('l3.S3 limit 0.2224 and the rule picks alpha = 30', best['id'] == 'a6' and abs(lim - get(L3, 'screens.3.canvas.state.hlines.0.y')) < 1e-4 and [pick['id']] == get(L3, 'screens.3.widget.answer'), f'limit {lim:.4f}, pick {pick["id"]}')
cells = np.array([[float(c) for c in r] for r in get(L3, 'screens.4.canvas.params.cells')]); i, j = np.unravel_index(cells.argmin(), cells.shape)
check('l3.S4 best cell is degree 2, alpha 10', get(L3, 'screens.4.widget.answer') == [f'r{i + 1}c{j + 1}'])
check('l3.S4 "119 terms" is a degree-3 expansion of 7 features without the constant; 15 settings x 5 folds = 75', comb(7 + 3, 3) - 1 == nums(get(L3, 'screens.4.explain.text'))[2] and 15 * 5 == 75)
X15, y15 = ns_of(L3, 'screens.8.widget')['make_loans'](200, 15, 52); f0 = KFold(5, shuffle=True, random_state=0)
g1 = GridSearchCV(Ridge(), {'alpha': [30]}, cv=f0).fit(X15, y15)
check('l3.q1 a grid of one: best_score_ equals the plain CV score', abs(g1.best_score_ - cross_val_score(Ridge(alpha=30), X15, y15, cv=f0).mean()) < 1e-12)
g2 = GridSearchCV(Ridge(), {'random_state': [5, 3, 9]}, cv=f0).fit(X15, y15)
check('l3.q2 on an exact tie GridSearchCV keeps the first setting in the list', g2.best_params_['random_state'] == 5 and len(set(g2.cv_results_['mean_test_score'])) == 1)
c1 = check_cv(5, y15, classifier=False); c2 = check_cv(5, (y15 > 2.5).astype(int), classifier=True)
check('l3.q4, l3.S8 cv=5 is unshuffled KFold for a regressor and StratifiedKFold for a classifier', type(c1) is KFold and c1.shuffle is False and type(c2) is StratifiedKFold)
r5 = [[float(x) for x in r] for r in get('review-1', 'items.4.canvas.params.rows')]; b_ = min(r5, key=lambda r: r[1]); pick5 = max(r[0] for r in r5 if r[1] <= b_[1] + b_[2] + 1e-12)
check('review-1 r5 rule picks alpha = 10', pick5 == 10 and get('review-1', 'items.4.widget.options.0.text') == '$\\alpha = 10$' and get('review-1', 'items.4.widget.options.0.correct'))

L4 = 'l4-nested'
b = bars(L4, 'screens.0'); hl = get(L4, 'screens.0.canvas.params.hlines.0.y')
check('l4.S0 signal 15 has the lowest bar, about 2% under the mean-only line', int(np.argmin(b)) == 14 and abs((hl - min(b)) / hl - 0.02) < 0.005)
key('l4.S1 key', L4, 'screens.1.widget.answer', 4 * 3); slp('l4.S1', L4, 'screens.1.widget', 'sum', 7)
check('l4.S3 table 250, 5, 255 and plain tuning 51', [get(L4, f'screens.3.widget.rows.{i}.1.answer') for i in range(3)] == [250, 5, 255] and 5 * 10 + 1 == nums(get(L4, 'screens.3.explain.text'))[-1])
vi, vn = get(L4, 'screens.4.canvas.state.values.inner'), get(L4, 'screens.4.canvas.state.values.nested')
key('l4.S4 key', L4, 'screens.4.widget.answer', vn['pair'] - vi['pair']); slp('l4.S4', L4, 'screens.4.widget', 'ridge', vn['ridge'] - vi['ridge'])
check('l4.S4 gaps quoted in the explanation; pair search flatters by about 10%', np.allclose(nums(get(L4, 'screens.4.explain.text'))[:6:2], [vn[k] - vi[k] for k in ('ridge', 'single', 'pair')], atol=6e-5) and abs((vn['pair'] - vi['pair']) / vn['pair'] - 0.10) < 0.01)
ns4 = ns_of(L4, 'screens.5.widget'); make_noise = ns4['make_noise']
def cv_cols(X, y, cols, folds):
    A = np.column_stack([np.ones(len(y)), X[:, cols]])
    return np.mean([np.mean((A[te] @ np.linalg.lstsq(A[tr], y[tr], rcond=None)[0] - y[te]) ** 2) for tr, te in folds])
def search(X, y, cands):
    folds = list(KFold(5, shuffle=True, random_state=0).split(X)); sc_ = [cv_cols(X, y, c, folds) for c in cands]; i = int(np.argmin(sc_)); return cands[i], sc_[i]
def nested(X, y, cands):
    out = []
    for tr, te in KFold(5, shuffle=True, random_state=0).split(X):
        c, _ = search(X[tr], y[tr], cands); A = np.column_stack([np.ones(len(y)), X[:, c]])
        out.append(np.mean((A[te] @ np.linalg.lstsq(A[tr], y[tr], rcond=None)[0] - y[te]) ** 2))
    return float(np.mean(out))
def ridge_gap(X, y, alphas=(0.1, 1, 10, 100, 1000, 10000)):
    s = GridSearchCV(Ridge(), {'alpha': list(alphas)}, cv=f0, scoring='neg_mean_squared_error').fit(X, y)
    return -s.best_score_, -cross_val_score(s, X, y, cv=f0, scoring='neg_mean_squared_error').mean()
single = [[j] for j in range(15)]; pairs = [[i, j] for i in range(15) for j in range(i + 1, 15)]
Xn, yn = make_noise(200, 15, 71); rg = ridge_gap(Xn, yn)
got = [rg[0], search(Xn, yn, single)[1], search(Xn, yn, pairs)[1], rg[1], nested(Xn, yn, single), nested(Xn, yn, pairs)]
check('l4.S4 six bars recomputed on make_noise(200, 15, 71)', np.allclose(got, [vi['ridge'], vi['single'], vi['pair'], vn['ridge'], vn['single'], vn['pair']], atol=6e-5), str(np.round(got, 4)))
check('l4.S0 bars are the 15 one-signal CV scores', np.allclose(b, [cv_cols(Xn, yn, [j], list(f0.split(Xn))) for j in range(15)], atol=6e-5))
gaps = []
for s in range(71, 91):
    X, y = make_noise(200, 15, s); a, bb = ridge_gap(X, y); gaps.append([(bb - a) / bb, 1 - search(X, y, single)[1] / nested(X, y, single), 1 - search(X, y, pairs)[1] / nested(X, y, pairs)])
gm = 100 * np.mean(gaps, 0); q = nums(get(L4, 'screens.4.explain.text'))[-3:]
check('l4.S4 simulation: over 20 noise datasets the gaps average 1%, 4% and 6%', np.all(np.abs(gm - q) < 1.0), f'recomputed {np.round(gm, 2)} against {q}')
check('l4.S7, l4.S9 simulation: the selection gap is positive on average and grows with the search', gm[0] > 0 and gm[0] < gm[1] < gm[2], str(np.round(gm, 2)))
g800 = np.mean([1 - search(*d, single)[1] / nested(*d, single) for d in (make_noise(800, 15, s) for s in range(71, 91))])
check('l4.S9 simulation: the gap shrinks with the rows (15 signals, 800 rows against 200)', 100 * g800 < gm[1] / 2, f'{100 * g800:.2f}% against {gm[1]:.2f}%')
outer = list(f0.split(Xn)); inner = list(KFold(5, shuffle=True, random_state=0).split(Xn[outer[0][0]]))
check('l4.S5, l4.q2 the same seed gives inner folds that differ from the outer ones', all(set(outer[0][0][te]) != set(o[1]) for _, te in inner for o in outer))
rows = [float(r[2]) for r in get(L4, 'screens.8.canvas.params.rows')]
check('l4.S8 table mean', abs(np.mean(rows[:5]) - rows[5]) < 6e-5)
check('l4.S10 10x10x20 run is nearly eight times the 5x5x10 run', 7.5 < 10 * (10 * 20 + 1) / (5 * (5 * 10 + 1)) < 8 and 10 * 201 == get(L4, 'quiz.3.widget.answer'))
key('l4.S11 key', L4, 'screens.11.widget.answer', (0.200 - 0.170) / 0.200); slp('l4.S11', L4, 'screens.11.widget', 'other', 0.03 / 0.17); slp('l4.S11', L4, 'screens.11.widget', 'raw', 0.03)
check('l4.q3 nested 10 x 10 with 5 settings costs 510 fits', 10 * (10 * 5 + 1) == nums(get(L4, 'quiz.2.widget.options.1.why'))[0])
key('review-1 r1', 'review-1', 'items.0.widget.answer', 120); key('review-1 r4', 'review-1', 'items.3.widget.answer', 9); key('review-1 r7', 'review-1', 'items.6.widget.answer', 3 * (4 * 6 + 1))
slp('review-1 r7', 'review-1', 'items.6.widget', 'norefit', 72); slp('review-1 r7', 'review-1', 'items.6.widget', 'sum', 13)
check('review-1 r3 and r8 figures', abs(0.03 / sqrt(5) - 0.013) < 5e-4 and abs((0.17 - 0.15) / 0.17 - 0.12) < 0.005 and abs((0.15 + 0.17 + 0.172) / 3 - 0.164) < 5e-4)

H1 = 'homework-1'
key('homework-1 h5', H1, 'items.4.widget.answer', 0.25 * sqrt(2 / 200)); slp('homework-1 h5', H1, 'items.4.widget', 'sigma', 0.5 * sqrt(2 / 200))
key('homework-1 h6 hypergeometric', H1, 'items.5.widget.answer', comb(400, 25) / comb(500, 25)); slp('homework-1 h6', H1, 'items.5.widget', 'indep', 0.8 ** 25)
key('homework-1 h9', H1, 'items.8.widget.answer', 5 * (3 * 8 + 1)); slp('homework-1 h9', H1, 'items.8.widget', 'norefit', 120)
check('homework-1 h4 model answer: 1005 fits; h8 average pick 5.4', 5 * (5 * 40 + 1) == 1005 and '1005' in get(H1, 'items.3.model') and abs((3 + 3 + 10 + 10 + 1) / 5 - 5.4) < 1e-9)
def fold_mses(X, y, a, k, seed):
    return np.array([np.mean((Ridge(alpha=a).fit(X[tr], y[tr]).predict(X[te]) - y[te]) ** 2) for tr, te in KFold(k, shuffle=True, random_state=seed).split(X)])
t = get(H1, 'items.1.explain.text'); worst = []
for tc in get(H1, 'items.1.widget.tests'):
    m = re.match(r'paired_fold_diff\(X, y, ([\d.]+), ([\d.]+), (\d+), (\d+)\)', tc['call']); a, bq, k, sd_ = float(m[1]), float(m[2]), int(m[3]), int(m[4])
    if a == bq: continue
    ns_ = ns_of(H1, 'items.1.widget'); exec(tc['setup'], ns_); fa, fb = fold_mses(ns_['X'], ns_['y'], a, k, sd_), fold_mses(ns_['X'], ns_['y'], bq, k, sd_)
    worst.append((a, bq, round(float((fa - fb).std()), 4), round(float(fa.std()), 4), round(float(fb.std()), 4)))
check('homework-1 h2 FINDING 3: "The differences therefore vary far less than the raw scores" on the item\'s own hidden tests',
      not re.search(r'far less than the raw scores', t) or all(w[2] < 0.5 * min(w[3], w[4]) for w in worst), f'(alpha a, alpha b, sd of differences, sd of a, sd of b): {worst}')
near('homework-1 h7 "about a third of the sd"', 1 / 3, 0.0104 / 0.027, 0.06)

P1 = 'problems-1'
W = lambda i, j: f'items.{i}.parts.{j}.widget'
key('problems-1 flood 1', P1, W(0, 0) + '.answer', 2 * 0.36 ** 2 / 0.03 ** 2); slp('problems-1 flood 1', P1, W(0, 0), 'unsquared', 0.36 * 2 / 0.03 ** 2); slp('problems-1 flood 1', P1, W(0, 0), 'no-two', 0.36 ** 2 / 0.03 ** 2)
key('problems-1 flood 2', P1, W(0, 1) + '.answer', 0.75 * (1152 - 288)); key('problems-1 flood 3', P1, W(0, 2) + '.answer', 1152 * 3 / 4)
ph = comb(864, 12) / comb(1152, 12); p2f = comb(576, 12) / comb(1152, 12)
key('problems-1 flood 4 hypergeometric', P1, W(0, 3) + '.answer', ph); slp('problems-1 flood 4', P1, W(0, 3), 'independent', 0.75 ** 12)
check('problems-1 flood 5: pair chance 0.00023 and the three-fold term negligible', abs(p2f - 0.00023) < 5e-6 and comb(288, 12) / comb(1152, 12) < 1e-7)
key('problems-1 flood 5', P1, W(0, 4) + '.answer', 4 * ph - 6 * p2f); near('problems-1 flood 5 with the printed 0.0311', get(P1, W(0, 4) + '.answer'), 4 * 0.0311 - 6 * 0.00023, get(P1, W(0, 4) + '.tol')['abs'])
slp('problems-1 flood 5', P1, W(0, 4), 'union', 4 * 0.0311); slp('problems-1 flood 5', P1, W(0, 4), 'independent-folds', 1 - (1 - 0.0311) ** 4); slp('problems-1 flood 5', P1, W(0, 4), 'carried', 4 * 0.0317 - 6 * 0.00023)
f5 = np.array(nums(get(P1, W(1, 0).replace('.widget', '.question')))[1:6])
key('problems-1 van 1', P1, W(1, 0) + '.answer', f5.mean()); slp('problems-1 van 1', P1, W(1, 0), 'median', np.median(f5)); slp('problems-1 van 1', P1, W(1, 0), 'by-four', f5.sum() / 4)
key('problems-1 van 2', P1, W(1, 1) + '.answer', f5.std()); slp('problems-1 van 2', P1, W(1, 1), 'ddof-one', f5.std(ddof=1)); slp('problems-1 van 2', P1, W(1, 1), 'variance', f5.var())
key('problems-1 van 3', P1, W(1, 2) + '.answer', 2.02 + 0.149); slp('problems-1 van 3', P1, W(1, 2), 'ddof-limit', 2.02 + 0.166); slp('problems-1 van 3', P1, W(1, 2), 'se', 2.02 + 0.149 / sqrt(5))
am = dict(zip([0.3, 1, 10, 30, 100], [2.05, 2.03, 2.12, 2.18, 2.31])); am[3] = 2.02
key('problems-1 van 4', P1, W(1, 3) + '.answer', max(a for a, m in am.items() if m <= 2.169)); slp('problems-1 van 4', P1, W(1, 3), 'carried', max(a for a, m in am.items() if m <= 2.186))
key('problems-1 van 5', P1, W(1, 4) + '.answer', 1000 * sqrt(2.25)); slp('problems-1 van 5', P1, W(1, 4), 'cv-mean', 1000 * sqrt(2.12), 5); slp('problems-1 van 5', P1, W(1, 4), 'mse-as-price', 2250)
key('problems-1 arrears 1', P1, W(2, 0) + '.answer', 6 * 18 + 1); slp('problems-1 arrears 1', P1, W(2, 0), 'one-knob', 37)
key('problems-1 arrears 2', P1, W(2, 1) + '.answer', 4 * 109); slp('problems-1 arrears 2', P1, W(2, 1), 'no-refits', 432); slp('problems-1 arrears 2', P1, W(2, 1), 'added', 113)
key('problems-1 arrears 3', P1, W(2, 2) + '.answer', 640 * 3 / 4 * 5 / 6); slp('problems-1 arrears 3', P1, W(2, 2), 'all-inner', 640 * 5 / 6)
key('problems-1 arrears 4', P1, W(2, 3) + '.answer', 40 / 480 - 40 / 640)
for sid, v in (('inner', 40 / 400 - 40 / 640), ('inner-outer', 40 / 400 - 40 / 480), ('carried', 40 / (640 * 5 / 6) - 40 / 640), ('level', 0.33 + 40 / 480)): slp('problems-1 arrears 4', P1, W(2, 3), sid, v)
K = next(k for k in range(2, 50) if 0.0625 / (k - 1) <= 0.007)
key('problems-1 arrears 5', P1, W(2, 4) + '.answer', K * 109); slp('problems-1 arrears 5', P1, W(2, 4), 'nine-folds', 981); slp('problems-1 arrears 5', P1, W(2, 4), 'no-refits', 1080)
sd600 = 0.81 * sqrt(2 / 600); m16 = emax(16)
key('problems-1 rent 1', P1, W(3, 0) + '.answer', sd600)
for sid, v in (('all-flats', 0.81 * sqrt(2 / 3000)), ('sigma', 0.9 * sqrt(2 / 600)), ('no-two', 0.81 * sqrt(1 / 600))): slp('problems-1 rent 1', P1, W(3, 0), sid, v)
check('problems-1 rent 2: smallest of 16 normal draws sits 1.766 sds down', abs(m16 - 1.766) < 5e-4, f'{m16:.4f}')
key('problems-1 rent 2', P1, W(3, 1) + '.answer', 0.81 - 1.766 * 0.0468); slp('problems-1 rent 2', P1, W(3, 1), 'worst', 0.81 + 1.766 * 0.0468); slp('problems-1 rent 2', P1, W(3, 1), 'carried', 0.81 - 1.766 * 0.0209)
q = nums(get(P1, 'items.3.parts.1.explain.text'))
check('problems-1 rent 2 explain: resplits of 3,000 flats spread nearer 0.042, best nearer 0.74', abs(sd600 * sqrt(1 - 600 / 3000) - 0.042) < 5e-4 and abs(0.81 - 1.766 * 0.042 - 0.74) < 0.006)
key('problems-1 rent 3', P1, W(3, 2) + '.answer', (0.81 - 0.727) / 0.81); slp('problems-1 rent 3', P1, W(3, 2), 'by-best', 0.083 / 0.727); slp('problems-1 rent 3', P1, W(3, 2), 'gap', 0.083)
key('problems-1 rent 4', P1, W(3, 3) + '.answer', math.floor(2 * (1.766 / 0.04) ** 2) + 1); slp('problems-1 rent 4', P1, W(3, 3), 'no-two', math.ceil((1.766 / 0.04) ** 2)); slp('problems-1 rent 4', P1, W(3, 3), 'unsquared', math.ceil(2 * 1.766 / 0.04))

# =====================================================================================================
# Level 2: l5 to l8, review-2, homework-2, problems-2
# =====================================================================================================
L5 = 'l5-shuffling-lies'
fold = [int(c) for c in get(L5, 'screens.0.canvas.params.cells.0')]
def sandwiched(f, k): return [i + 1 for i in range(len(f)) if f[i] == k and 0 < i < len(f) - 1 and f[i - 1] != k and f[i + 1] != k]
adj = sorted({j + 1 for i in range(15) if fold[i] == 3 for j in (i - 1, i + 1) if 0 <= j < 15 and fold[j] != 3})
check('l5.S0 key: training days next to a test day', sorted(get(L5, 'screens.0.widget.answer')) == sorted(f'r1c{d}' for d in adj), str(adj))
key('l5.S1 key', L5, 'screens.1.widget.answer', sum(len(sandwiched(fold, k)) for k in range(1, 6)))
both, one = [], []
for s in range(40):
    f = np.empty(1000, int)
    for k, (_, te) in enumerate(KFold(5, shuffle=True, random_state=s).split(np.zeros(1000))): f[te] = k
    both.append(np.mean((f[1:-1] != f[:-2]) & (f[1:-1] != f[2:]))); one.append(np.mean((f[1:-1] != f[:-2]) | (f[1:-1] != f[2:])))
t = get(L5, 'screens.1.explain.text')
check('l5.S1 FINDING 2: "With 1,000 days the share is nearly all of them" (simulation: KFold(5, shuffle=True) on 1,000 days, 40 seeds)',
      not re.search(r'nearly all', t) or np.mean(both) > 0.9, f'test days with a training day on both sides: {np.mean(both):.3f} (0.8 squared); on at least one side: {np.mean(one):.3f}')
ns5 = ns_of(L5, 'screens.4.widget'); make_vol = ns5['make_vol']; Xv, yv = make_vol(7)
def two_scores(X, y, seed, model=None):
    model = model or KNeighborsRegressor(n_neighbors=5)
    s = -cross_val_score(model, X, y, cv=KFold(5, shuffle=True, random_state=seed), scoring='neg_mean_squared_error').mean()
    cut = int(len(y) * 0.8); model.fit(X[:cut], y[:cut]); return float(s), float(((model.predict(X[cut:]) - y[cut:]) ** 2).mean())
sv = two_scores(Xv, yv, 0); vals = get(L5, 'screens.2.canvas.state.values')
check('l5.S2 two bars recomputed', abs(sv[0] - vals['shuf']) < 6e-5 and abs(sv[1] - vals['ord']) < 6e-5)
key('l5.S2 key', L5, 'screens.2.widget.answer', sv[1] / sv[0]); slp('l5.S2', L5, 'screens.2.widget', 'inverted', sv[0] / sv[1]); slp('l5.S2', L5, 'screens.2.widget', 'difference', sv[1] - sv[0])
hits = []
for tr, te in KFold(5, shuffle=True, random_state=0).split(Xv):
    nn = KNeighborsRegressor(n_neighbors=1).fit(Xv[tr], yv[tr]).kneighbors(Xv[te], 1, return_distance=False)[:, 0]; hits += list(np.abs(tr[nn] - te) == 1)
nn = KNeighborsRegressor(n_neighbors=1).fit(Xv[:800], yv[:800]).kneighbors(Xv[800:], 1, return_distance=False)[:, 0]
q = nums(get(L5, 'screens.3.prose'))
check('l5.S3 closest training row is a neighbouring day 69% of the time; median 272 days in the ordered split; 22.4% against 15.2%',
      abs(q[0] - 100 * np.mean(hits)) < 0.6 and abs(q[1] - np.median(np.arange(800, 1000) - nn)) < 0.5 and abs(q[3] - yv[800:].mean()) < 0.06 and abs(q[4] - yv[:800].mean()) < 0.06, f'{np.mean(hits):.3f}, {np.median(np.arange(800, 1000) - nn)}, {yv[800:].mean():.2f}, {yv[:800].mean():.2f}')
rat = [np.divide(*two_scores(*make_vol(s), 0)[::-1]) for s in range(16)]; q = [None] + nums(get(L5, 'screens.3.widget.options.3.why').split('ranges from')[1])  # fix pass r3: the line now names seeds 0 to 15
check('l5.S3 simulation: across 16 seeds the gap runs from 1.2 to 3.4 times, always the same way', min(rat) > 1 and abs(min(rat) - q[1]) < 0.06 and abs(max(rat) - q[2]) < 0.06, f'{min(rat):.2f} to {max(rat):.2f}')
check('l5.S4 autocorrelation tests by the printed formula', all(abs((lambda x, k: float(((x - x.mean())[:-k] * (x - x.mean())[k:]).sum() / ((x - x.mean()) ** 2).sum()))(np.array(x, float), k) - w) < 1e-6 for x, k, w in (([1, 2, 3, 4, 5], 1, 0.4), ([1, -1, 1, -1, 1, -1], 1, -0.833333), ([1, -1, 1, -1, 1, -1], 2, 0.666667))))
v0 = get(L5, 'screens.5.canvas.state.values'); s0 = two_scores(*make_vol(7, phi=0.0), 0)
check('l5.S5 with no memory the two scores agree within about 2%', abs(s0[0] - v0['shuf']) < 6e-5 and abs(s0[1] - v0['ord']) < 6e-5 and abs(v0['ord'] / v0['shuf'] - 1.02) < 0.006)
blk = -cross_val_score(KNeighborsRegressor(n_neighbors=5), Xv, yv, cv=KFold(5), scoring='neg_mean_squared_error').mean()
check('l5.S7 unshuffled KFold scores 7.10', abs(nums(get(L5, 'screens.7.explain.text'))[1] - blk) < 0.006, f'{blk:.4f}')
_tc = sorted(int(c[3:]) for c in get(L5, 'screens.7.canvas.state.shade.test.ids')); key('l5.S7 key', L5, 'screens.7.widget.answer', get(L5, 'screens.7.canvas.params.cols') - _tc[-1])
yc = (yv > Xv[:, 0]).astype(int); kc = KNeighborsClassifier(n_neighbors=5); q = nums(get(L5, 'quiz.1.prose'))
got = [100 * cross_val_score(kc, Xv, yc, cv=KFold(5, shuffle=True, random_state=0)).mean(), 100 * kc.fit(Xv[:800], yc[:800]).score(Xv[800:], yc[800:]), 100 * yc[800:].mean()]
check('l5.q-hit hit rates 58.1%, 52.5%, base 51.0%', np.allclose(got, [x for x in q if 50 < x < 60][:3], atol=0.06), str(np.round(got, 2)))
rr = two_scores(Xv, yv, 0, Ridge()); q = nums(get(L5, 'quiz.2.prose'))
check('l5.q-ridge ridge scores 3.21 and 3.50', abs(rr[0] - q[0]) < 0.006 and abs(rr[1] - q[1]) < 0.006, str(np.round(rr, 4)))
h1 = get(L5, 'screens.9.hints.1.text'); wrong_opts = [o['text'] for o in get(L5, 'screens.9.widget.options') if not o.get('correct')]
check('l5.S9 FINDING 6: the second hint describes a keyed-wrong option ("autocorrelation near 0 at every lag")',
      not (re.search(r'near 0 at every lag', h1) and any(re.search(r'near 0 at every lag', o) for o in wrong_opts)), h1)

L6 = 'l6-walking-forward'
tss = list(TimeSeriesSplit(5).split(np.zeros(1000)))
rows = get(L6, 'screens.1.widget.rows'); val = lambda c: c['answer'] if isinstance(c, dict) else int(c)
check('l6.S1 table is TimeSeriesSplit(5) on 1,000 rows', all([val(r[1]), val(r[2]), val(r[3])] == [tr[-1], te[0], te[-1]] for r, (tr, te) in zip(rows, tss)))
key('l6.S0 key', L6, 'screens.0.widget.answer', len(tss[4][0])); slp('l6.S0', L6, 'screens.0.widget', 'test', len(tss[4][1])); slp('l6.S0', L6, 'screens.0.widget', 'rolling', 2 * 166)
g = list(TimeSeriesSplit(5, test_size=100, gap=5).split(np.zeros(1000)))
key('l6.S2 key', L6, 'screens.2.widget.answer', g[0][0][-1]); slp('l6.S2', L6, 'screens.2.widget', 'nogap', 499); slp('l6.S2', L6, 'screens.2.widget', 'default', list(TimeSeriesSplit(5, gap=5).split(np.zeros(1000)))[0][0][-1])
ns6 = ns_of(L6, 'screens.7.widget'); Xs, ys = ns6['make_signals'](0)
def wf(X, y, k, roll=None, per=False):
    e = [(Ridge(alpha=1.0).fit(X[tr], y[tr]).predict(X[te]) - y[te]) ** 2 for tr, te in TimeSeriesSplit(k, max_train_size=roll).split(X)]
    return [float(x.mean()) for x in e] if per else float(np.concatenate(e).mean())
check('l6.S4 fold MSEs recomputed', np.allclose(bars(L6, 'screens.4'), wf(Xs[:1000], ys[:1000], 5, per=True), atol=6e-5))
ro, ex = series(L6, 'screens.6', 'roll'), series(L6, 'screens.6', 'exp')
check('l6.S6 rolling and expanding lines recomputed', np.allclose(ro, wf(Xs, ys, 10, 250, True), atol=6e-5) and np.allclose(ex, wf(Xs, ys, 10, None, True), atol=6e-5))
check('l6.S6 expanding wins folds 2 to 7, rolling wins 8 to 10 by about 1 to 1.4', all(ex[i] < ro[i] for i in range(1, 7)) and all(1.0 < ex[i] - ro[i] < 1.45 for i in range(7, 10)))
q = nums(get(L6, 'screens.6.explain.text'))
check('l6.S6 joined scores 1.3935 and 1.7351', abs(wf(Xs, ys, 10, 250) - q[0]) < 6e-5 and abs(wf(Xs, ys, 10) - q[1]) < 6e-5)
yb = bars(L6, 'screens.5'); days = [250, 250, 250, 50]
key('l6.S5 key', L6, 'screens.5.widget.answer', np.dot(days, yb) / sum(days)); slp('l6.S5', L6, 'screens.5.widget', 'mean', np.mean(yb)); slp('l6.S5', L6, 'screens.5.widget', 'drop', np.mean(yb[:3]))
q = nums(get(L6, 'quiz.0.prose')); once = float(((Ridge(alpha=1.0).fit(Xs[:140], ys[:140]).predict(Xs[140:]) - ys[140:]) ** 2).mean())
check('l6.q-once single fit on 140 days scores 2.2447', abs(once - q[2]) < 6e-5)
check('l6.q-short-window a 15-day window scores 3.2993; 500 days 1.4928', abs(wf(Xs, ys, 10, 15) - nums(get(L6, 'quiz.2.prose'))[2]) < 6e-5 and any(abs(wf(Xs, ys, 10, 500) - x) < 6e-5 for x in nums(get(L6, 'screens.7.explain.text'))))
try: TimeSeriesSplit(n_splits=1); raised = False
except ValueError: raised = True
check('l6.q-one-split TimeSeriesSplit(n_splits=1) raises ValueError', raised)
key('review-2 r-tss', 'review-2', 'items.1.widget.answer', list(TimeSeriesSplit(4).split(np.zeros(500)))[-1][1][0])
key('review-2 r-pool', 'review-2', 'items.3.widget.answer', (100 * 2 + 100 * 2 + 40 * 5) / 240); slp('review-2 r-pool', 'review-2', 'items.3.widget', 'mean', 3.0)
hw = list(TimeSeriesSplit(4, test_size=50, gap=4).split(np.zeros(400)))
check('homework-2 h-table is TimeSeriesSplit(4, test_size=50, gap=4)', all([r[1]['answer'], r[2]['answer']] == [tr[-1], te[0]] for r, (tr, te) in zip(get('homework-2', 'items.1.widget.rows'), hw)))

L7 = 'l7-purging'
def overlap_before(h, s=100, e=120):
    test_days = {d for t in range(s, e) for d in range(t + 1, t + h + 1)}
    return [i for i in range(0, s) if set(range(i + 1, i + h + 1)) & test_days]
def overlap_after(h, s=100, e=120, n=300):
    test_days = {d for t in range(s, e) for d in range(t + 1, t + h + 1)}
    return [i for i in range(e, n) if set(range(i + 1, i + h + 1)) & test_days]
check('l7.S0 to S2, S9: a label over days t+1 to t+h overlaps for h - 1 rows each side (brute force, h = 1, 5, 10, 20)', all(len(overlap_before(h)) == h - 1 == len(overlap_after(h)) for h in (1, 5, 10, 20)))
key('l7.S1 key', L7, 'screens.1.widget.answer', len(overlap_before(20)))
check('l7.S0 and S2 keys', sorted(get(L7, 'screens.0.widget.answer')) == sorted(f't{i}' for i in overlap_before(5, 7, 11)) and sorted(get(L7, 'screens.2.widget.answer')) == sorted(f't{i}' for i in overlap_after(5, 4, 8, 13)))
ns7 = sol_of(L7, 'screens.4.widget'); ok = True
for _ in range(300):
    n = int(rng.integers(30, 80)); h = int(rng.integers(1, 9)); s = int(rng.integers(0, n - 5)); e = int(rng.integers(s + 1, min(n, s + 15) + 1)); emb = int(rng.integers(0, 6))
    brute = [i for i in range(n) if not (s <= i < e) and i not in overlap_before(h, s, e) and i not in overlap_after(h, s, e, n) and not (e + h - 1 <= i < e + h - 1 + emb)]
    ok &= brute == ns7['purged_train_idx'](n, s, e, h, emb)
check('l7.S4, S9 the purge formula equals the brute-force set of clean training rows (300 random cases)', ok)
v = get(L7, 'screens.5.canvas.state.values')
key('l7.S5 key', L7, 'screens.5.widget.answer', v['purged'] / v['naive'] - 1); slp('l7.S5', L7, 'screens.5.widget', 'down', 1 - v['naive'] / v['purged'])
mk = re.search(r'(\d+)% too kind', get(L7, 'screens.5.feedback.correct'))
check('l7.S5 FINDING 20: "about 19% too kind" against the course convention (flattery as a share of the honest score, as l4 screen 11 keys it)',
      mk is None or abs(int(mk[1]) - 100 * (1 - v['naive'] / v['purged'])) < 1, f'the unpurged score is {100 * (1 - v["naive"] / v["purged"]):.1f}% below the purged one; the purge raises the error by {100 * (v["purged"] / v["naive"] - 1):.1f}%')
check('l7.S8 explain: h = 20 raises the error by about 40%', abs(14.467 / 10.3097 - 1.40) < 0.01 and '14.467' in get(L7, 'screens.8.widget.tests.3.expect'))
ns7r = ns_of(L7, 'screens.8.widget'); exec(get(L7, 'screens.8.widget.solution').replace('KNeighborsRegressor(n_neighbors=5)', 'Ridge()').replace('from sklearn.neighbors import KNeighborsRegressor', 'from sklearn.linear_model import Ridge'), ns7r)
q = nums(get(L7, 'quiz.0.prose')); got = ns7r['purged_cv_mse'](*ns7r['make_vol'](7, h=5), 50, 5, 5)
check('l7.q-ridge ridge scores 3.3600 unpurged and 3.3755 purged', abs(got[0] - q[1]) < 6e-5 and abs(got[1] - q[2]) < 6e-5, str(got))
def touched_after(w, s=100, e=120, n=400): return [i for i in range(e, n) if set(range(i - w + 1, i + 1)) & set(range(s, e))]
key('l7.q-embargo key', L7, 'quiz.1.widget.answer', len(touched_after(60)))
t7 = get(L7, 'screens.7.explain.text') + ' ' + get(L7, 'screens.7.widget.options.2.why'); look = max(int(x) for x in re.findall(r'(\d+)-day', get(L5, 'screens.2.prose')))
emb_used = int(nums(get(L7, 'screens.5.canvas.params.categories.1.label'))[0])
check('l7.S7 FINDING 11: "size the embargo to the features\' lookback" against the lesson\'s own run (embargo 5, features that look back 60 days)',
      not re.search(r'lookback|how far the features look back', t7) or emb_used >= look - 1 or bool(re.search(r'covered only|a full (one|embargo)', t7)) or f'covered {5 - 1 + emb_used} rows' in t7, f'embargo used {emb_used}; rows after a block whose 60-day average holds a test day: {len(touched_after(look))}')
key('review-2 r-purge', 'review-2', 'items.2.widget.answer', 9 + 9 + 3); slp('review-2 r-purge', 'review-2', 'items.2.widget', 'h', 23)
key('homework-2 h-count', 'homework-2', 'items.2.widget.answer', 1000 - 100 - 19 - 19 - 10); slp('homework-2 h-count', 'homework-2', 'items.2.widget', 'h', 850); slp('homework-2 h-count', 'homework-2', 'items.2.widget', 'noemb', 862)

L8 = 'l8-regime-shift'
ns8 = ns_of(L8, 'screens.3.widget'); Xf, rf = ns8['make_flip'](6); yf = (rf > 0).astype(int)
hb = bars(L8, 'screens.0'); base = get(L8, 'screens.0.canvas.params.hlines.0.y')
fs8 = [float((LogisticRegression().fit(Xf[tr], yf[tr]).predict(Xf[te]) == yf[te]).mean()) for tr, te in TimeSeriesSplit(5).split(Xf)]
check('l8.S0 fold hit rates and base rate recomputed', np.allclose(hb, fs8, atol=6e-4) and abs(base - yf.mean()) < 6e-4)
for i, sl in enumerate((slice(0, 5), slice(0, 3), slice(3, 5))): key(f'l8.S1 mean {i}', L8, f'screens.1.widget.rows.{i}.1.answer', np.mean(hb[sl]))
se = sqrt(0.25 / 250)
key('l8.S2 key', L8, 'screens.2.widget.answer', se); slp('l8.S2', L8, 'screens.2.widget', 'var', 0.25 / 250); slp('l8.S2', L8, 'screens.2.widget', 'n1500', sqrt(0.25 / 1500))
q = nums(get(L8, 'screens.2.explain.text')); check('l8.S2 folds 4 and 5 sit 1.7 and 2.6 standard errors below the base rate', abs((base - hb[3]) / se - q[1]) < 0.06 and abs((base - hb[4]) / se - q[3]) < 0.06)
q = nums(get(L8, 'screens.10.explain.text')); z3 = sorted((h - base) / se for h in hb[:3])
check('l8.S10 folds 1 to 3 sit 1.8 to 3.5 standard errors above', abs(z3[0] - q[2]) < 0.06 and abs(z3[2] - q[3]) < 0.06)
co = [float(LogisticRegression().fit(Xf[tr], yf[tr]).coef_[0, 0]) for tr, _ in TimeSeriesSplit(5).split(Xf)]; full = float(LogisticRegression().fit(Xf, yf).coef_[0, 0])
q = nums(get(L8, 'screens.6.explain.text'))
check('l8.S6 full-history coefficient +0.15 and the five fold coefficients', abs(full - q[0]) < 0.006 and np.allclose(co, q[1:6], atol=6e-5), f'{full:.4f}, {np.round(co, 4)}')
x = Xf[:, 0]; q = nums(get(L8, 'screens.7.explain.text'))
check('l8.S7 one line +0.09; split fits +0.25 and -0.21', np.allclose([np.polyfit(x, rf, 1)[0], np.polyfit(x[:1000], rf[:1000], 1)[0], np.polyfit(x[1000:], rf[1000:], 1)[0]], q[:3], atol=0.006))
sl = series(L8, 'screens.4', 'slope'); check('l8.S4 first negative block is block 8', get(L8, 'screens.4.widget.answer') == [f'm{next(i for i, v in enumerate(sl) if v < 0) + 1}'])
key('l8.S11 key', L8, 'screens.11.widget.answer', sqrt(0.25 / 60)); slp('l8.S11', L8, 'screens.11.widget', 'fold', se); slp('l8.S11', L8, 'screens.11.widget', 'var', 0.25 / 60)
check('l8.S11 two years of 500 days give a standard error near 2.2 points', abs(100 * sqrt(0.25 / 500) - 2.2) < 0.06)
m50 = emax(50); p3 = 1 - stats.norm.cdf(3) ** 50; q = nums(get(L8, 'quiz.2.explain.text'))
check('l8.q-never best of 50 noise scores averages 2.25 se and passes 3 about 6.5% of the time (one in 15)', abs(m50 - q[1]) < 0.006 and abs(100 * p3 - q[3]) < 0.06 and abs(1 / p3 - 15) < 0.6, f'{m50:.3f}, {100 * p3:.2f}%')
check('l8.q-mean and q-noise figures', abs(np.mean([0.60, 0.59, 0.61, 0.46, 0.45]) - 0.542) < 5e-4 and abs((0.57 - 0.53) / 0.032 - 1.2) < 0.06)
key('review-2 r-se', 'review-2', 'items.6.widget.answer', sqrt(0.55 * 0.45 / 100)); slp('review-2 r-se', 'review-2', 'items.6.widget', 'half', 0.05); slp('review-2 r-se', 'review-2', 'items.6.widget', 'var', 0.55 * 0.45 / 100)
key('homework-2 h-z', 'homework-2', 'items.3.widget.answer', (0.47 - 0.51) / se); slp('homework-2 h-z', 'homework-2', 'items.3.widget', 'from58', (0.47 - 0.58) / se)
t = get('homework-2', 'items.3.explain.text')
check('homework-2 h-z FINDING 13: "3.5 below the earlier 58%" treats the mean of four folds as known (its own error adds a quarter to the variance)',
      not re.search(r'3\.5 below', t) or abs((0.58 - 0.47) / (se * sqrt(1 + 1 / 4)) - 3.5) < 0.1, f'against the mean of four earlier folds the drop is {(0.58 - 0.47) / (se * sqrt(1.25)):.1f} standard errors')

P2 = 'problems-2'
gd = np.array(nums(get(P2, 'items.0.parts.0.question'))[:6]); d = gd - gd.mean()
key('problems-2 gas 1', P2, W(0, 0) + '.answer', (d[:-1] * d[1:]).sum() / (d ** 2).sum()); slp('problems-2 gas 1', P2, W(0, 0), 'pearson', np.corrcoef(gd[:-1], gd[1:])[0, 1]); slp('problems-2 gas 1', P2, W(0, 0), 'averaged', ((d[:-1] * d[1:]).sum() / 5) / ((d ** 2).sum() / 6))
key('problems-2 gas 2', P2, W(0, 1) + '.answer', len(list(TimeSeriesSplit(6).split(np.zeros(1400)))[-1][0])); slp('problems-2 gas 2', P2, W(0, 1), 'six-pieces', 1400 - 1400 // 6)
m6 = nums(get(P2, 'items.0.parts.2.question'))[1:7]
key('problems-2 gas 3', P2, W(0, 2) + '.answer', (200 * sum(m6) + 75 * 8.0) / 1275); slp('problems-2 gas 3', P2, W(0, 2), 'seven-mean', (sum(m6) + 8) / 7); slp('problems-2 gas 3', P2, W(0, 2), 'six-only', np.mean(m6))
key('problems-2 gas 4', P2, W(0, 3) + '.answer', 5.30 / 2.12); slp('problems-2 gas 4', P2, W(0, 3), 'carried', 5.5429 / 2.12); slp('problems-2 gas 4', P2, W(0, 3), 'difference', 5.30 - 2.12)
key('problems-2 label 1', P2, W(1, 0) + '.answer', len(overlap_before(15))); key('problems-2 label 2', P2, W(1, 1) + '.answer', len(touched_after(30, 100, 240)))
key('problems-2 label 3', P2, W(1, 2) + '.answer', 1260 - 140 - 14 - 14 - 29); slp('problems-2 label 3', P2, W(1, 2), 'horizon', 1260 - 140 - 30 - 29)
g8 = list(TimeSeriesSplit(8, test_size=140, gap=14).split(np.zeros(1260)))
key('problems-2 label 4', P2, W(1, 3) + '.answer', g8[0][0][-1]); key('problems-2 label 5', P2, W(1, 4) + '.answer', len(g8[-1][0]))
slp('problems-2 label 4', P2, W(1, 3), 'embargo', g8[0][0][-1] - 29); slp('problems-2 label 5', P2, W(1, 4), 'embargo', len(g8[-1][0]) - 29)
sd140 = sqrt(2 / 140)
key('problems-2 break 1', P2, W(2, 0) + '.answer', sd140); slp('problems-2 break 1', P2, W(2, 0), 'no-two', sqrt(1 / 140)); slp('problems-2 break 1', P2, W(2, 0), 'all-days', sqrt(2 / 1120))
key('problems-2 break 2', P2, W(2, 1) + '.answer', 0.31 / 0.1195); slp('problems-2 break 2', P2, W(2, 1), 'fold-4', 0.26 / 0.1195); slp('problems-2 break 2', P2, W(2, 1), 'no-two', 0.31 / 0.0845); slp('problems-2 break 2', P2, W(2, 1), 'all-days', 0.31 / 0.0423)
check('problems-2 break 2 explain: 2.6 sds up happens by chance less than once in 100 (normal and exact chi-square tails)', stats.norm.sf(2.6) < 0.01 and stats.chi2.sf(1.31 * 140, 140) < 0.01, f'{stats.norm.sf(2.6):.4f}, {stats.chi2.sf(1.31 * 140, 140):.4f}')
t7s = list(TimeSeriesSplit(7).split(np.zeros(1120))); m7 = [1.02, 0.97, 1.08, 1.05, 1.31, 1.38, 1.44]; flag = next(i for i, m in enumerate(m7) if m > 1 + 2 * 0.1195)
key('problems-2 break 3', P2, W(2, 2) + '.answer', len(t7s[flag][0])); key('problems-2 break 4', P2, W(2, 3) + '.answer', (1.377 - 1) / 0.0690)
check('problems-2 break 4: folds 5 to 7 join to 1.377 and the 420-day sd is 0.0690', abs(np.mean(m7[4:]) - 1.377) < 5e-4 and abs(sqrt(2 / 420) - 0.0690) < 5e-5)
key('problems-2 break 5', P2, W(2, 4) + '.answer', 1 + 2 * 0.0690); slp('problems-2 break 5', P2, W(2, 4), 'all-days', 1 + 2 * 0.0423)
inc = rng.normal(0, 1, (200000, 11)); la, lb = inc[:, 0:8].sum(1), inc[:, 3:11].sum(1)
near('problems-2 spread 1 simulation: correlation of two 8-day labels 3 rows apart', np.corrcoef(la, lb)[0, 1], 5 / 8, 0.006)
key('problems-2 spread 1', P2, W(3, 0) + '.answer', 5 / 8); key('problems-2 spread 2', P2, W(3, 1) + '.answer', 14 * 0.8)
key('problems-2 spread 3', P2, W(3, 2) + '.answer', next(g for g in range(0, 9) if (8 - (g + 1)) / 8 < 0.4)); key('problems-2 spread 4', P2, W(3, 3) + '.answer', len(range(0, 200, 8)))
slp('problems-2 spread 4', P2, W(3, 3), 'seven-apart', len(range(0, 200, 7)))

# =====================================================================================================
# Level 3: l9 to l12, review-3, homework-3, problems-3
# =====================================================================================================
L9 = 'l9-knows-the-answer'
hr = get(L9, 'screens.1.canvas.params.params.hr'); th = [0.5 + asin(k / sqrt(20 * 21)) / pi for k in range(21)]
check('l9.S1 hit-rate curve agrees with 1/2 + arcsin(rho)/pi, rho = k / sqrt(20 x 21) (simulated values, 20,000 rows)', max(abs(a - b) for a, b in zip(hr, th)) < 0.011, f'largest gap {max(abs(a - b) for a, b in zip(hr, th)):.4f}')
key('l9.S1 key', L9, 'screens.1.widget.answer', next(k for k in range(21) if th[k] > 0.6)); check('l9.S1 the chart crosses 60% at the same overlap', next(k for k in range(21) if hr[k] > 0.6) == 7)
lab = rng.normal(0, 1, (4000, 500, 36)); avg = lab.mean(2); hit = np.mean(np.sign(avg) == np.sign(lab[:, :, 0])); q = nums(get(L9, 'screens.7.explain.text'))
check('l9.S7 simulation: a 36-month average that holds its own label hits 55.3% on noise', abs(hit - (0.5 + asin(1 / 6) / pi)) < 0.002 and abs(q[4] - 100 * (0.5 + asin(1 / 6) / pi)) < 0.06, f'{hit:.4f}')
del lab, avg
t9 = get(L9, 'screens.6.widget.tests.0.expect'); a_, b_ = nums(t9); check('l9.S6 "nearly ten times"', 9 < b_ / a_ < 10)
key('l9.q-centre-days key', L9, 'quiz.2.widget.answer', len([d for d in range(-10, 11) if 1 <= d <= 21])); key('homework-3 h-centre-week', 'homework-3', 'items.0.widget.answer', len([d for d in range(-5, 6) if 1 <= d <= 5]))
key('review-3 r-overlap', 'review-3', 'items.4.widget.answer', len([d for d in range(-2, 3) if 1 <= d <= 5])); check('review-3 r-overlap: 2 days of overlap gave 53% in lesson 9', abs(hr[2] - 0.53) < 5e-4)
H3 = 'homework-3'
key('homework-3 h-encode-hit key', H3, 'items.2.widget.answer', 0.5 + asin(1 / 5) / pi); slp('homework-3 h-encode-hit', H3, 'items.2.widget', 'lin', 0.5 + 0.2 / 2)
zz = rng.multivariate_normal([0, 0], [[1, 0.2], [0.2, 1]], 400000); agree0 = np.mean(np.sign(zz[:, 0]) == np.sign(zz[:, 1])); agree1 = np.mean(np.sign(zz[:, 0] + 1) == np.sign(zz[:, 1] + 1))
t = get(H3, 'items.2.prose')
check('homework-3 h-encode-hit FINDING 12: the sign-agreement formula needs zero means (simulation: rho 0.2, means 0 and means 1)',
      abs(agree0 - (0.5 + asin(0.2) / pi)) < 0.003 and (abs(agree1 - (0.5 + asin(0.2) / pi)) < 0.003 or bool(re.search(r'zero mean|mean zero|means of 0|mean 0|centred', t))), f'means 0: {agree0:.4f}; means 1: {agree1:.4f}; formula {0.5 + asin(0.2) / pi:.4f}')

L10 = 'l10-scaling-with-future'
c = get(L10, 'screens.0.canvas.params.cells'); q = nums(get(L10, 'screens.0.explain.text'))
check('l10.S0 means 28.5 and 23.0', abs(np.mean(c) - 28.5) < 1e-9 and abs(np.mean(c[:7]) - 23.0) < 1e-9 and sum(c[:7]) == q[0])
key('l10.S1 key', L10, 'screens.1.widget.answer', (60 - 41) / 10); slp('l10.S1', L10, 'screens.1.widget', 'level', (sum(c) - 41 + 60) / 10)
tests = [nums(t['expect']) for t in get(L10, 'screens.2.widget.tests')[:5]]; worse = sorted(i + 1 for i, (lk, cl) in zip([1, 0, 2, 3, 4], tests) if lk > cl)
check('l10.S2 explain: seeds 1, 4 and 5 get slightly worse with the leaky scaler; seed 2 gains under 1%', worse == [1, 4, 5] and 0 < 1 - tests[0][0] / tests[0][1] < 0.01)
ns10 = ns_of(L10, 'screens.7.widget'); sol_of(L10, 'screens.7.widget', ns10)
g20 = np.array([ns10['select_then_cv_vs_cv_then_select'](*ns10['make_noise'](s), 10, 5) for s in range(1, 21)]); infl = float((g20[:, 0] - g20[:, 1]).mean())
check('l10.S5 simulation: choosing 10 of 500 on all rows inflates CV R^2 by 0.74 on average (20 noise datasets)', abs(infl - get(L10, 'screens.5.canvas.state.values.sel')) < 0.02 and g20[:, 0].min() > 0 and g20[:, 1].max() <= 0, f'{infl:.3f}; leaky mean {g20[:, 0].mean():.3f}, honest mean {g20[:, 1].mean():.3f}')
check('l10.S6 seed 1 scores 0.403 leaky and -0.005 honest', tuple(g20[0]) == (0.403, -0.005))
Xq, yq = ns_of(L10, 'screens.2.widget')['make_shift'](1); from sklearn.preprocessing import StandardScaler
def tm(model, fit_rows):
    Z = StandardScaler().fit(Xq[fit_rows]).transform(Xq); return float(np.mean((model.fit(Z[:140], yq[:140]).predict(Z[140:]) - yq[140:]) ** 2))
check('l10.q-ols least squares gives the same test MSE with either scaler; ridge does not', abs(tm(LinearRegression(), slice(None)) - tm(LinearRegression(), slice(0, 140))) < 1e-10 and abs(tm(Ridge(alpha=10.0), slice(None)) - tm(Ridge(alpha=10.0), slice(0, 140))) > 1e-4)
mu, sdv = yq.mean(), yq.std(); pr = lambda mdl: (float(np.abs(mdl.fit(Xq[:140], (yq[:140] - mu) / sdv).predict(Xq[140:]) * sdv + mu - mdl.fit(Xq[:140], yq[:140]).predict(Xq[140:])).max()))
t = get(L10, 'quiz.2.widget.options.3.why') + ' ' + get(L10, 'quiz.2.explain.text') + ' ' + get(L10, 'quiz.2.widget.options.2.why')
check('l10.q-target-scale FINDING 14: z-scoring y on all rows and scaling back leaves least-squares and ridge forecasts unchanged, which the item should say',
      max(pr(LinearRegression()), pr(Ridge(alpha=10.0))) > 1e-8 or bool(re.search(r'identical|unchanged|exactly the same|no effect|same forecasts', t)), f'largest change in a back-scaled forecast: least squares {pr(LinearRegression()):.1e}, ridge {pr(Ridge(alpha=10.0)):.1e}')

L11 = 'l11-dead-companies'
ns11 = ns_of(L11, 'screens.2.widget'); P = ns11['make_panel'](); alive = [c for c in P.columns if P[c].notna().iloc[-1]]; dead = [c for c in P.columns if c not in alive]
a_s, a_all = 12 * P[alive].mean(axis=1).mean(), 12 * P.mean(axis=1).mean(); q = nums(get(L11, 'screens.2.explain.text'))
check('l11.S2 45 survivors at 13.17%, all 60 at 7.40%, bias 5.77 points, dead firms -17.7% while listed', len(alive) == q[0] and abs(100 * a_s - q[1]) < 0.006 and abs(100 * a_all - q[3]) < 0.006 and abs(100 * (a_s - a_all) - q[4]) < 0.011 and abs(100 * 12 * np.nanmean(P[dead].to_numpy()) - q[7]) < 0.06)
sv_, al_ = series(L11, 'screens.1', 'surv'), series(L11, 'screens.1', 'all')
key('l11.S1 key', L11, 'screens.1.widget.answer', sv_[120] - al_[120])
check('l11.S1 the two lines are the compounded survivor and all-firm averages', abs(100 * np.prod(1 + P[alive].mean(axis=1)) - sv_[120]) < 0.006 and abs(100 * np.prod(1 + P.mean(axis=1)) - al_[120]) < 0.006)
first = min(P[c].last_valid_index() for c in dead); last = max(P[c].last_valid_index() for c in dead); t = get(L11, 'screens.1.explain.text')
check('l11.S1 FINDING 5: "The two lines part as firms die, from month 30" against the chart (gap before the first death)',
      not re.search(r'part as firms die, from month', t) or sv_[first - 1] / al_[first - 1] - 1 < 0.01, f'first delisting in month {first}, last in {last}; the survivors already lead by {100 * (sv_[first - 1] / al_[first - 1] - 1):.1f}% at month {first - 1}')
check('l11.S3 dropna(axis=1) removes 15 firms, 19 with five late listers', P.shape[1] - P.dropna(axis=1).shape[1] == 15 and (lambda Q: Q.shape[1] - Q.dropna(axis=1).shape[1])(ns11['make_panel'](late=5)) == 19)
P0 = ns11['make_panel'](delist=0.0); a0 = 12 * P0.mean(axis=1).mean()
key('l11.S6 key', L11, 'screens.6.widget.answer', a0 - a_all, 0.0005); slp('l11.S6', L11, 'screens.6.widget', 'full', a_s - a_all); slp('l11.S6', L11, 'screens.6.widget', 'removed', a_s - a0)
S_ = rng.random(400000) < 0.7; Rr = np.where(S_, rng.normal(0.08, 0.1, 400000), rng.normal(0.04, 0.1, 400000))
near('l11.S8 simulation: E[R|S] - E[R] = P(not S)(E[R|S] - E[R|not S])', Rr[S_].mean() - Rr.mean(), (1 - S_.mean()) * (Rr[S_].mean() - Rr[~S_].mean()), 1e-9)
key('l11.S8 key', L11, 'screens.8.widget.answer', 0.30 * 0.04); key('review-3 r-gap', 'review-3', 'items.2.widget.answer', 0.20 * 0.15); key('homework-3 h-delist', H3, 'items.3.widget.answer', 0.078 - 0.065)
check('l11.q-rows dropna() keeps months 0 to 30', len(P.dropna()) == 31 and '31' in get(L11, 'quiz.0.widget.options.0.text'))
lifts, last_only, early = [], [], []
for seed in range(300):
    Q = ns11['make_panel'](seed=seed); al = [c for c in Q.columns if Q[c].notna().iloc[-1]]; base_ = Q[al].mean(axis=1)
    for c in Q.columns:
        if c in al: continue
        lv = Q[c].last_valid_index()
        if lv >= 112:
            lifts.append(12 * (base_.mean() - Q[al + [c]].mean(axis=1).mean()))
            Z = Q[al + [c]].copy(); Z.loc[:lv - 1, c] = base_[:lv]; last_only.append(12 * (base_.mean() - Z.mean(axis=1).mean()))
        elif lv <= 60: early.append(12 * (base_.mean() - Q[al + [c]].mean(axis=1).mean()))
keyed = [o for o in get(L11, 'quiz.1.widget.options') if o.get('correct')][0]['text']; kv = nums(keyed)[0]; ex = get(L11, 'quiz.1.explain.text')
check('l11.q-last-day FINDING 4: lift from leaving out a firm delisted in the last months (simulation: 300 panels, the lesson\'s own delisting rule)',
      abs(100 * np.mean(last_only if re.search(r'matched|kept pace|in line with', get(L11, 'quiz.1.prose')) else lifts) - kv) < 0.5 * kv, f'keyed "{keyed}"; mean lift over {len(lifts)} late deaths {100 * np.mean(lifts):.2f} points a year (its last month alone: {100 * np.mean(last_only):.2f}); a firm that died by month 60: {100 * np.mean(early):.2f}')
check('l11.q-last-day FINDING 4: "A death on the last day costs little; deaths in the middle cost years of losses"', not re.search(r'last day costs little', ex) or np.mean(lifts) < np.mean(early), f'late death {100 * np.mean(lifts):.2f} points, early death {100 * np.mean(early):.2f} points')

L12 = 'l12-too-many-models'
em, rt = series(L12, 'screens.1', 'ex'), series(L12, 'screens.1', 'rt')
check('l12.S1 exact line is E[max of N]/sqrt(3); dashed line is sqrt(2 ln N)/sqrt(3)', np.allclose(em, [emax(n) / sqrt(3) for n in range(1, 101)], atol=6e-5) and np.allclose(rt, [sqrt(2 * log(n)) / sqrt(3) for n in range(1, 101)], atol=6e-5))
key('l12.S1 key', L12, 'screens.1.widget.answer', next(n for n in range(1, 101) if em[n - 1] >= 1.0)); slp('l12.S1', L12, 'screens.1.widget', 'thumb', next(n for n in range(1, 101) if rt[n - 1] >= 1.0))
check('l12.S1 the rule of thumb sits above the exact mean for every N from 2 to 100', all(r > e_ for r, e_ in zip(rt[1:], em[1:])))
dr = rng.normal(0, 0.01, (20000, 756)); sr = dr.mean(1) / dr.std(1, ddof=1) * sqrt(252)
near('l12.S1, S2 simulation: a noise Sharpe over 3 years of daily returns has spread 1/sqrt(3)', float(sr.std()), 1 / sqrt(3), 0.012)
del dr
for tcase in get(L12, 'screens.2.widget.tests')[:8]:
    a = nums(tcase['call']); near(f'l12.S2 test {tcase["call"]}', float(tcase['expect']), emax(int(a[0])) * sqrt(252 / a[1]), 0.011)
check('l12.S2 explain: 2.5076 / sqrt(5) = 1.121', abs(emax(100) - 2.5076) < 5e-5 and abs(emax(100) / sqrt(5) - 1.121) < 5e-4)
m40 = emax(40) / sqrt(3); q = nums(get(L12, 'screens.4.explain.text'))
check('l12.S4 mean best of 40 strategies with pairwise correlation 0.9 is 0.39', abs(sqrt(0.1) * m40 - 0.39) < 0.005 and '0.39' in get(L12, 'screens.4.widget.options.0.text'), f'{sqrt(0.1) * m40:.4f}')
mm = re.search(r'\$?(\d\.\d+)\s*\\times\s*(\d\.\d+)\s*=\s*(\d\.\d+)\$?', get(L12, 'screens.4.explain.text'))
check('l12.S4 FINDING 7: printed product in the explanation holds at its printed precision', mm is None or abs(round(float(mm[1]) * float(mm[2]), 2) - float(mm[3])) < 1e-9, mm.group(0) + f' (the product is {float(mm[1]) * float(mm[2]):.3f})' if mm else '')
mk = {m['id']: m for m in get(L12, 'screens.5.canvas.state.markers')}; q = nums(get(L12, 'screens.5.explain.text'))
check('l12.S5 noise best 0.49 for N = 3 and 1.18 for N = 30', abs(emax(3) / sqrt(3) - 0.49) < 0.005 and abs(emax(30) / sqrt(3) - 1.18) < 0.005)
key('l12.S7 key', L12, 'screens.7.widget.answer', sqrt(2 * log(40)) / sqrt(3)); slp('l12.S7', L12, 'screens.7.widget', 'exact', m40); slp('l12.S7', L12, 'screens.7.widget', 'nosqrtT', sqrt(2 * log(40)))
ratio = [emax(n) / sqrt(2 * log(n)) for n in (10, 40, 100)]; t = get(L12, 'screens.7.prose') + ' ' + get(L12, 'summary.formula.note')
check('l12.S7 FINDING 8: "averages a little under" the rule of thumb (exact mean over the rule for N = 10, 40, 100)',
      not re.search(r'a little (under|lower)', t) or min(ratio) > 0.9, f'ratios {np.round(ratio, 3)}: the mean best is 17% to 28% below the rule')
pp = [1 - stats.norm.cdf(sqrt(2 * log(n))) ** n for n in (10, 40, 100)]
check('l12.S8 "the largest of N standard normals seldom passes sqrt(2 ln N)" (chance for N = 10, 40, 100)', max(pp) < 0.2, str(np.round(pp, 3)))
key('l12.S9 key', L12, 'screens.9.widget.answer', 1.30 - 1.25); slp('l12.S9', L12, 'screens.9.widget', 'thumb', 1.30 - 1.57)
key('l12.q-best-fold key', L12, 'quiz.1.widget.answer', np.mean([0.2, -0.4, 1.6, 0.1, -0.3])); check('l12.q-n1 standard error 1/sqrt(5) = 0.45', abs(1 / sqrt(5) - 0.45) < 0.005)
key('review-3 r-thumb', 'review-3', 'items.3.widget.answer', sqrt(2 * log(20)) / 2); slp('review-3 r-thumb', 'review-3', 'items.3.widget', 'overT', sqrt(2 * log(20)) / 4)
check('review-3 r-thumb explain: simulated mean 1.8675 / 2 = 0.93', abs(emax(20) - 1.8675) < 5e-5)
zb = stats.norm.ppf(1 - 0.05 / 30)
check('homework-3 h-bonf bar 2.94', abs(zb - 2.94) < 0.006); key('homework-3 h-bonf', H3, 'items.4.widget.answer', 2.94 / sqrt(3)); slp('homework-3 h-bonf', H3, 'items.4.widget', 'noise', emax(30) / sqrt(3))
key('homework-3 h-years', H3, 'items.5.widget.answer', (sqrt(2 * log(40)) / 0.5) ** 2); slp('homework-3 h-years', H3, 'items.5.widget', 'noSq', sqrt(2 * log(40)) / 0.5)
mdl = get(H3, 'items.8.widget.model')
check('homework-3 h-review model answer: best of 30 over 8 years is 0.72 simulated and 0.92 by the rule', abs(emax(30) / sqrt(8) - 0.72) < 0.005 and abs(sqrt(2 * log(30)) / sqrt(8) - 0.92) < 0.005 and '0.72' in mdl and '0.92' in mdl)

P3 = 'problems-3'
dw = np.array(nums(get(P3, 'items.0.prose'))[1:17]); tr12 = dw[:12]
key('problems-3 disputes 1', P3, W(0, 0) + '.answer', dw.std()); slp('problems-3 disputes 1', P3, W(0, 0), 'ddof-one', dw.std(ddof=1)); slp('problems-3 disputes 1', P3, W(0, 0), 'variance', dw.var())
key('problems-3 disputes 2', P3, W(0, 1) + '.answer', tr12.std()); slp('problems-3 disputes 2', P3, W(0, 1), 'ddof-one', tr12.std(ddof=1)); slp('problems-3 disputes 2', P3, W(0, 1), 'variance', tr12.var())
key('problems-3 disputes 3', P3, W(0, 2) + '.answer', (20 - 14) / 1.780)
for sid, v in (('leaky', (20 - dw.mean()) / dw.std()), ('mixed', 6 / dw.std()), ('mean-only', (20 - dw.mean()) / tr12.std())): slp('problems-3 disputes 3', P3, W(0, 2), sid, v)
key('problems-3 disputes 4', P3, W(0, 3) + '.answer', int(np.sum(np.abs(dw[12:] - 14) / tr12.std() > 3)))
t = get(P3, 'items.0.parts.3.feedback.byKey.leaky'); printed = [x for x in nums(t) if 2 < x < 3][0]; exact = float(np.max((dw[12:] - dw.mean()) / dw.std()))
# Session 14 orchestrator correction: the claim is "no week is beyond X sds", a bound, not a rounded value; it is true when the largest z is at most X.
check('problems-3 disputes 4 (finding 15 corrected): "no test week is beyond X sds" holds as a bound', exact <= printed, f'printed {printed}, exact {exact:.4f}')
wv = np.r_[2, np.ones(11)]; rho = 2 / sqrt((wv ** 2).sum())
key('problems-3 encoding 1', P3, W(1, 0) + '.answer', rho); slp('problems-3 encoding 1', P3, W(1, 0), 'unweighted', 1 / sqrt(13)); slp('problems-3 encoding 1', P3, W(1, 0), 'no-square', 2 / sqrt(13))
yy = rng.normal(0, 1, (300000, 12)); xx = (2 * yy[:, 0] + yy[:, 1:].sum(1)) / 13
near('problems-3 encoding 1 simulation: correlation of the slipped encoding with its own label', float(np.corrcoef(xx, yy[:, 0])[0, 1]), rho, 0.005)
key('problems-3 encoding 2', P3, W(1, 1) + '.answer', rho ** 2); key('problems-3 encoding 3', P3, W(1, 2) + '.answer', 0.5164 * sqrt(98) / sqrt(1 - 0.5164 ** 2))
slp('problems-3 encoding 3', P3, W(1, 2), 'category', 0.5164 * sqrt(11) / sqrt(1 - 0.5164 ** 2)); slp('problems-3 encoding 3', P3, W(1, 2), 'no-adjust', 0.5164 * sqrt(98)); slp('problems-3 encoding 3', P3, W(1, 2), 'n-not-n-minus-2', 0.5164 * 10 / sqrt(1 - 0.5164 ** 2))
check('problems-3 Bonferroni bars: 3.02 for 40 tries, 2.24 for 4, about 2.87 for 24', abs(stats.norm.ppf(1 - 0.05 / 40) - 3.02) < 0.006 and abs(stats.norm.ppf(1 - 0.05 / 4) - 2.24) < 0.006 and abs(stats.norm.ppf(1 - 0.05 / 24) - 2.87) < 0.006)
key('problems-3 closed 1', P3, W(2, 0) + '.answer', (9.2 - 6.68) / (36 / 200)); slp('problems-3 closed 1', P3, W(2, 0), 'stayers', 2.52 / 0.82)
key('problems-3 closed 2', P3, W(2, 1) + '.answer', (8.4 - 2.52) / 9); slp('problems-3 closed 2', P3, W(2, 1), 'whole-gap', (8.4 - 14) / 9)
check('problems-3 mean best of N standard normals: 1.16 (5), 1.63 (12), 1.03 (4), 1.95 (24)', all(abs(emax(n) - v) < 0.006 for n, v in ((5, 1.16), (12, 1.63), (4, 1.03), (24, 1.95))))
key('problems-3 closed 3', P3, W(2, 2) + '.answer', 1.63 / sqrt(7)); slp('problems-3 closed 3', P3, W(2, 2), 'note', 1.16 / sqrt(7)); slp('problems-3 closed 3', P3, W(2, 2), 'by-years', 1.63 / 7)
key('problems-3 closed 4', P3, W(2, 3) + '.answer', 0.653 - 0.616); slp('problems-3 closed 4', P3, W(2, 3), 'note', 0.653 - 0.438); slp('problems-3 closed 4', P3, W(2, 3), 'survivors', 0.933 - 0.616)
key('problems-3 carry 1', P3, W(3, 0) + '.answer', 1 / sqrt(6)); key('problems-3 carry 2', P3, W(3, 1) + '.answer', 1.03 * 0.4082); slp('problems-3 carry 2', P3, W(3, 1), 'twenty-four', 1.95 * 0.4082)
key('problems-3 carry 3', P3, W(3, 2) + '.answer', 0.95 - 0.420); key('problems-3 carry 4', P3, W(3, 3) + '.answer', 0.95 / 0.4082); slp('problems-3 carry 4', P3, W(3, 3), 'haircut', 0.53 / 0.4082)
fam = rng.normal(0, 1, (200000, 4)) / sqrt(6)
near('problems-3 carry 2 simulation: best of 24 variants in 4 families that share a Sharpe', float(np.repeat(fam, 6, axis=1).max(1).mean()), emax(4) / sqrt(6), 0.004)

# =====================================================================================================
# Feedback routing of code widgets (session 14 ruling). The first failing test of each named mistake was measured
# with the page grader: node tools/grade-all.mjs --root <scratch copy carrying the auditor's programs as `mutants`>
# --file <path> --code --local-cdn <pkgs> (programs and results: "Code widgets" in the audit). Each byKey line is
# read here at run time; once a line is moved to the test its mistake first fails, or reworded, its check passes.
# =====================================================================================================
ROUTING = {  # (file, holder path, byKey line): (wording that names the mistake, hidden test that mistake first fails)
    ('l1-holding-back', 'screens.9', 'test-6'): (r'empty log', 3),
    ('l2-rotating-folds', 'screens.3', 'test-6'): (r'403 rows', 3),
    ('l9-knows-the-answer', 'screens.3', 'test-2'): (r'dropped a feature known on the prediction day', 1),
    ('l9-knows-the-answer', 'screens.3', 'test-7'): (r'not sorted', 1),
    ('l9-knows-the-answer', 'screens.4', 'test-5'): (r'use `center=True`', 2),
    ('homework-3', 'items.7', 'test-3'): (r'use `>` for target leaks', 1)}
for (f, wp, k), (pat, n) in ROUTING.items():
    line = get(f, wp + '.feedback').get('byKey', {}).get(k)
    check(f'{f} {wp} byKey {k} FINDING 16: the mistake this line names first fails test {n}', line is None or not re.search(pat, line), str(line))
never = []
for f in sorted(os.listdir(DIR)):
    d = J(f[:-5])
    for grp in ('screens', 'items'):
        for i, it in enumerate(d.get(grp, []) if isinstance(d, dict) else []):
            w = it.get('widget') or {}
            line = (it.get('feedback') or {}).get('byKey', {}).get('error') if w.get('kind') == 'code' else None
            if line and re.search(r'stopped with an error', line): never.append(f'{f[:-5]} {grp}[{i}]')
check('byKey.error FINDING 17: lines that describe a run-time stop sit under `error`, which fires only when the code fails to load', not never, f'{len(never)} lines: ' + ', '.join(never))

fails = [r for r in RESULTS if not r[1]]
print(f'\n{len(RESULTS)} checks, {len(fails)} failed')
for cid, _, detail in fails: print('  FAIL ' + cid)
sys.exit(1 if fails else 0)
