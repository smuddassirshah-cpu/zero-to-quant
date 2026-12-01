"""Recompute every number stated in ml-int level 3 (A deep learning case at a fund) and check each at its JSON path.

Run through the CI runner (from app/): node tools/run-number-scripts.mjs --python <venv>/bin/python --only ml-int-L3
Direct: ZQ_NUMBERS_STRICT=1 OPENBLAS_NUM_THREADS=1 <venv>/bin/python docs/reports/ml-int-L3-numbers.py
--write refits every model and rewrites app/content/data/ai/ml-int-case-daily-mse.csv (about 25 s), then checks.

scikit-learn 1.6.1 (the venv and Pyodide pin) recomputes every figure; the brief's figures came from 1.9.1, and the third
decimal of R^2 and the second of t moved (the orderings and signs the lessons rely on all hold, checked below).
Routes: R^2 by hand (1 - SSE/SST) against sklearn's r2_score on the refitted predictions; the file's day sums against both;
every claim about a world checked on two seeds; t by hand against scipy.stats.ttest_rel. Boosting and ridge are refitted and
compared with the file to 1e-9; the network's training is iterative, so its file figures are compared to 1e-4 relative and
every statement about it is a rounded figure or an ordering with a margin many times that.
"""
import csv
import io
import math
import os
import shutil
import sys
import tempfile

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai', 'ml-int-case-daily-mse.csv')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402
from sklearn.ensemble import HistGradientBoostingRegressor  # noqa: E402
from sklearn.linear_model import Ridge  # noqa: E402
from sklearn.metrics import r2_score  # noqa: E402
from sklearn.neural_network import MLPRegressor  # noqa: E402


def panel(world, seed, assets=100, days=500, p=8):
    rng = np.random.default_rng(seed)
    X = rng.standard_normal((days, assets, p))
    if world == 'A':
        sig = 0.6 * ((X[..., 0] > 0.8).astype(float) - (X[..., 1] < -0.8).astype(float)) * ((X[..., 0] > 0.8) | (X[..., 1] < -0.8))
        sig = sig + 0.4 * (X[..., 0] > 0.8) * (X[..., 1] > 0.5)
        noise = rng.standard_t(3, (days, assets)) / np.sqrt(3)
    else:
        w = rng.standard_normal(p)
        w /= np.linalg.norm(w)
        u = X @ w
        v = X @ np.roll(w, 3)
        sig = 0.5 * np.tanh(1.5 * u) + 0.15 * u * v
        noise = rng.standard_normal((days, assets))
    y = sig + 5.0 * noise * np.std(sig)
    return X, y, sig


def fit(world, seed, assets=100, days=500, ntest=150):
    X, y, sig = panel(world, seed, assets, days)
    ntr = days - ntest
    Xtr, ytr, Xte, yte = X[:ntr].reshape(-1, X.shape[2]), y[:ntr].ravel(), X[ntr:].reshape(-1, X.shape[2]), y[ntr:].ravel()
    pred = {'boost': HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, random_state=0).fit(Xtr, ytr).predict(Xte),
            'mlp': MLPRegressor(hidden_layer_sizes=(32, 32), alpha=1e-3, learning_rate_init=1e-3, max_iter=300, early_stopping=True, random_state=0).fit(Xtr, ytr).predict(Xte),
            'ridge': Ridge(alpha=1.0).fit(Xtr, ytr).predict(Xte)}
    return yte, pred, sig[ntr:].ravel(), ntest


RUNS = [(w, s) for w in 'AB' for s in (0, 1)]
FITS = {k: fit(*k) for k in RUNS}
if '--write' in sys.argv:
    out = io.StringIO()
    wr = csv.writer(out, lineterminator='\n')
    wr.writerow(['world', 'seed', 'day', 'mse_boost', 'mse_mlp', 'mse_ridge', 'var_y'])
    for (w, s), (yte, pred, _, nt) in FITS.items():
        mse = {k: ((yte - v) ** 2).reshape(nt, -1).mean(1) for k, v in pred.items()}
        vy = ((yte - yte.mean()) ** 2).reshape(nt, -1).mean(1)
        for d in range(nt):
            wr.writerow([w, s, d + 1] + [f'{x:.10f}' for x in (mse['boost'][d], mse['mlp'][d], mse['ridge'][d], vy[d])])
    open(DATA, 'w').write(out.getvalue())
    print('wrote', DATA, len(out.getvalue()), 'bytes')

ROWS = list(csv.DictReader(open(DATA)))
COL = lambda w, s, c: np.array([float(r[c]) for r in ROWS if r['world'] == w and int(r['seed']) == s])
lv = Level('ml-int', 3, coverage='strict')
E = lv.expect
L9, L10, L11, L12 = 'l9-net', 'l10-a-fair', 'l11-when', 'l12-the-case'


def agree(label, a, b, rel=1e-9, covers=()):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = a.shape == b.shape and bool(np.all(np.abs(a - b) <= rel * np.maximum(1e-12, np.maximum(np.abs(a), np.abs(b))) + 1e-12))
    lv.claim(ok, f'{label}: routes agree', covers=[float(x) for x in np.ravel(a)] + list(covers))
    return a


lv.claim(len(ROWS) == 600 and os.path.getsize(DATA) < 256 * 1024, f'the data file holds 600 rows and is under 256 KB ({os.path.getsize(DATA)} bytes)', covers=[600])
R2, ORC, T, D = {}, {}, {}, {}
for (w, s), (yte, pred, sig, nt) in FITS.items():
    for k, v in pred.items():
        hand = 1 - np.sum((yte - v) ** 2) / np.sum((yte - yte.mean()) ** 2)
        lib = r2_score(yte, v)
        filed = 1 - COL(w, s, 'mse_' + k).sum() / COL(w, s, 'var_y').sum()
        agree(f'{w}{s} {k}: R2 by hand against r2_score', hand, lib, 1e-9)
        agree(f'{w}{s} {k}: R2 from the file\'s day sums against the refit', filed, lib, 1e-9 if k != 'mlp' else 1e-4)
        R2[w, s, k] = filed
    ORC[w, s] = 1 - np.mean((yte - sig) ** 2) / np.var(yte)
    dd = COL(w, s, 'mse_mlp') - COL(w, s, 'mse_boost')
    T[w, s] = dd.mean() / (dd.std(ddof=1) / math.sqrt(len(dd)))
    D[w, s] = dd
    agree(f'{w}{s} paired t by hand against scipy ttest_rel', T[w, s], stats.ttest_rel(COL(w, s, 'mse_mlp'), COL(w, s, 'mse_boost')).statistic, 1e-9)
    print(w, s, {k: round(R2[w, s, k], 4) for k in ('boost', 'mlp', 'ridge')}, 'oracle', round(ORC[w, s], 4), 't', round(T[w, s], 2))

# orderings and signs the lessons rely on, on both seeds
lv.claim(all(R2['A', s, 'boost'] > R2['A', s, 'mlp'] > R2['A', s, 'ridge'] for s in (0, 1)), 'world A: boosting > network > ridge on both seeds')
lv.claim(all(R2['B', s, 'mlp'] > R2['B', s, 'boost'] for s in (0, 1)), 'world B: network > boosting on both seeds')
lv.claim(all(ORC[k] > max(R2[k + (m,)] for m in ('boost', 'mlp', 'ridge')) for k in RUNS), 'the oracle is above every model in every run')
lv.claim(T['A', 0] > 2 and T['A', 1] > 2 and T['B', 0] < -2 and -2 < T['B', 1] < 0, 'paired t: world A significant for boosting on both seeds; world B significant for the network on seed 0 only')
lv.claim(R2['B', 1, 'ridge'] > R2['B', 1, 'boost'], 'world B seed 1: ridge beats boosting')

# ------------------------------------------------------------------ the stated figures, from the file (route A) and the refit (route B)
f4 = lambda v: round(v, 4)
for k in RUNS:
    yte, pred, sig, nt = FITS[k]
    for m in ('boost', 'mlp', 'ridge'):
        lv.claim(abs(round(R2[k + (m,)], 4) - round(r2_score(yte, pred[m]), 4)) < 1e-12, f'{k} {m}: the stated R2 {round(R2[k + (m,)], 4)} is the refit\'s to 4 places', covers=[f4(R2[k + (m,)])])
    orc_sums = 1 - np.sum((yte - sig) ** 2) / np.sum((yte - yte.mean()) ** 2)
    lv.claim(abs(ORC[k] - orc_sums) < 1e-12, f'{k} oracle by means and by sums agree', covers=[f4(ORC[k])])
    lv.claim(abs(T[k] - stats.ttest_rel(COL(*k, 'mse_mlp'), COL(*k, 'mse_boost')).statistic) < 1e-9, f'{k} t {T[k]:.2f}', covers=[round(T[k], 2)])
for k in RUNS:
    md, se = D[k].mean(), D[k].std(ddof=1) / math.sqrt(150)
    lv.claim(abs(md / se - T[k]) < 1e-9, f'{k}: mean {md:.4f}, se {se:.4f}', covers=[round(md, 4), round(se, 4), round(D[k].std(ddof=1), 4)])
TQ = stats.t.ppf(0.975, 149)
from scipy.optimize import brentq  # noqa: E402
agree('t quantile 0.975 with 149 degrees of freedom: scipy against a root search on the cdf', TQ, brentq(lambda q: stats.t.cdf(q, 149) - 0.975, 1, 3), 1e-9, covers=[round(TQ, 3), 149])
for k in (('A', 0), ('B', 0)):
    md, se = D[k].mean(), D[k].std(ddof=1) / math.sqrt(150)
    lv.claim((md - TQ * se) * (md + TQ * se) > 0, f'{k} interval clear of 0', covers=[round(md - TQ * se, 4), round(md + TQ * se, 4), round(-(md + TQ * se), 4), round(md + 1.96 * se, 4), 1.96])
gapA = R2['A', 0, 'boost'] - R2['A', 0, 'mlp']
share = float((D['A', 0] > 0).mean())
lv.claim(abs(gapA / ORC['A', 0] - 0.25) < 0.01, 'the world A seed 0 gap is a quarter of the oracle', covers=[f4(gapA), round(gapA / ORC['A', 0], 2), round(ORC['A', 0] / gapA, 2), 0.25])
lv.claim(0 < share < 1, f'boosting has the lower error on {round(share * 150)} of 150 days', covers=[round(share, 2), round(1 - share, 2), round(share * 150), round(share * 100)])
derived = {
    'boost/oracle A0': R2['A', 0, 'boost'] / ORC['A', 0], 'oracle/boost A0': ORC['A', 0] / R2['A', 0, 'boost'], 'mlp/oracle A0': R2['A', 0, 'mlp'] / ORC['A', 0],
    'boost-ridge A0': R2['A', 0, 'boost'] - R2['A', 0, 'ridge'], 'mlp-ridge A0': R2['A', 0, 'mlp'] - R2['A', 0, 'ridge'], 'oracle-boost A1': ORC['A', 1] - R2['A', 1, 'boost'],
    'boost/oracle A1': R2['A', 1, 'boost'] / ORC['A', 1], 'mlp-boost B0': R2['B', 0, 'mlp'] - R2['B', 0, 'boost'], 'mlp-ridge B0': R2['B', 0, 'mlp'] - R2['B', 0, 'ridge'],
    'mlp-boost B1': R2['B', 1, 'mlp'] - R2['B', 1, 'boost'], 'ridge-boost B1': R2['B', 1, 'ridge'] - R2['B', 1, 'boost'], 'mlp/oracle B1': R2['B', 1, 'mlp'] / ORC['B', 1],
    'oracle/mlp B1': ORC['B', 1] / R2['B', 1, 'mlp']}
for lab, v in derived.items():
    lv.claim(bool(np.isfinite(v)), f'derived from the file\'s figures: {lab} = {v:.4f}', covers=[f4(v), round(v, 2), f4(-v)])
lv.claim(abs(T['B', 1]) < 2, 'world B seed 1 |t| below 2', covers=[round(abs(T['B', 1]), 2)])
lv.claim(sum(bool(abs(T[k]) > 2) for k in RUNS) == 3, 'three of four runs clear |t| > 2', covers=[3])
# small panel: refit world B seed 0 at 20 stocks by 200 days, the last 60 days for testing
ys, ps, ss, _ = fit('B', 0, 20, 200, 60)
r2s = {m: r2_score(ys, v) for m, v in ps.items()}
orc_s = r2_score(ys, ss)
lv.claim(r2s['mlp'] > r2s['boost'] and orc_s > max(r2s.values()), f'small panel: network {r2s["mlp"]:.4f} > boosting {r2s["boost"]:.4f}; oracle {orc_s:.4f} above all',
         covers=[round(r2s['boost'], 3), round(r2s['mlp'], 4), round(r2s['ridge'], 4), round(orc_s, 4), 2800, 20, 200, 60, 0.3])
lv.claim(r2s['mlp'] - r2s['boost'] > 0.02 and orc_s - r2s['mlp'] > 0.005, 'small-panel margins are many times any platform difference')
g = 2 * 0.004 / 0.003
lv.claim(math.ceil(g ** 2) == 8 and abs(g ** 2 - 7.11) < 0.005 and abs(g - 2.667) < 0.0005, 'seeds: k >= (2 x 0.004/0.003)^2 = 7.11, so 8', covers=[8, 7.11, 2.667, 0.004, 0.003, 7])
lv.claim(math.ceil((2 * 0.003 / 0.002) ** 2) == 9 and abs(2 * 0.003 / 0.002 - 3) < 1e-12, 'quiz: (2 x 0.003/0.002)^2 = 9', covers=[9, 0.002, 3])
lv.claim(abs(1 - 1050 / 1000 + 0.05) < 1e-12 and abs(1 - 2060 / 2000 + 0.03) < 1e-12, 'negative R2 items: -0.05 and -0.03', covers=[-0.05, 0.05, 1.05, -0.03, 0.03, 1.03, 1050, 1000, 2060, 2000])
lv.claim(abs(0.02 / (0.1 / 10) - 2) < 1e-12 and abs(0.015 / (0.08 / 8) - 1.5) < 1e-12 and abs(0.006 / 0.03 - 0.2) < 1e-12, 'paired t items: 2 and 1.5; gap share 0.2',
         covers=[2, 0.2, 1.5, 0.02, 0.1, 0.015, 0.08, 0.01, 0.006, 0.03, 5, round(0.015 / 0.08, 4)])
lv.claim(500 - 150 - 5 == 345 and 400 - 100 - 10 == 290 and 150 * 100 == 15000, 'purged split counts 345 and 290; 15,000 test rows', covers=[345, 350, 340, 290, 300, 280, 150, 15000, 3000, 400, 500])
lv.claim(abs(2 / (1 / math.sqrt(3)) - 3.4641) < 1e-4, 'hand case: differences (1, 2, 3), t = 3.46', covers=[3.46])
lv.claim(abs(1 - 0.75 / 5 - 0.85) < 1e-12, 'hand case: 1 - 0.75/5 = 0.85', covers=[0.85, 0.75])
lv.claim(abs(104 / 150 - share) < 1e-12, 'boosting wins 104 of 150 days', covers=['104/150'])
lv.claim(500 - 150 - 5 - 1 == 344 and 349 == 350 - 1 and 499 == 500 - 1 and 289 == 290 - 1 and 299 == 300 - 1 and 399 == 400 - 1, 'last day indices of each block, counting from 0', covers=[344, 349, 499, 289, 299, 399, 10])
# keys recomputed from the inputs as the screen shows them (the first error class of the review: a key from unrounded inputs)
def from_shown(ref, scr, mean, se, se_short, label):
    w = lv.files[ref]['screens'][scr]['widget']
    key, tol = w['answer'], w['tol']['abs']
    shown = lv.text(ref, f'screens[{scr}]')
    for s in (mean, se):
        lv.claim(str(s).replace('-', '') in shown.replace('−', '-').replace('-', ''), f'{label}: the screen shows {s}')
    for s, how in ((se, 'as shown'), (se_short, 'rounded to 4 places')):
        lv.claim(abs(mean / s - key) <= tol, f'{label}: {mean}/{s} = {mean / s:.4f} ({how}) lies within {key} +- {tol}')
    lv.claim(abs(round(mean / se, 2) - key) < 1e-9, f'{label}: the displayed route rounds to the key {key}')


from_shown('l10-a-fair-comparison', 3, 0.0414, 0.00787, 0.0079, 'l10 screens[3]')
from_shown('l10-a-fair-comparison', 4, 0.0436, 0.00789, 0.0079, 'l10 screens[4]')
from_shown('l11-when-the-net-wins', 2, -0.0233, 0.00676, 0.0068, 'l11 screens[2]')
for k, ref, scr in ((('A', 0), 'l10', 3), (('A', 1), 'l10', 4), (('B', 0), 'l11', 2)):
    lv.claim(abs(D[k].mean() / (D[k].std(ddof=1) / math.sqrt(150)) - lv.files[{'l10': 'l10-a-fair-comparison', 'l11': 'l11-when-the-net-wins'}[ref]]['screens'][scr]['widget']['answer']) <= 0.005,
             f'{ref} screens[{scr}]: the key is also the unrounded t', covers=[round(D[k].std(ddof=1) / math.sqrt(150), 5)])
md0 = D['A', 0].mean()
lv.claim(abs(round(md0, 5) - 0.04139) < 1e-12 and abs(md0 - TQ * 0.00787 - 0.0258) < 5e-5 and abs(md0 + TQ * 0.00787 - 0.0569) < 5e-5,
         'the interval from the displayed 0.04139 and 0.00787 is (0.0258, 0.0569) to 4 places', covers=[0.04139])
# homework h4 from the displayed inputs: upper end, and the 1.96 slip, with disjoint bands
hw = lv.files['homework-3']['items'][3]['widget']
up_t, up_z = -0.0233 + 1.976 * 0.0068, -0.0233 + 1.96 * 0.0068
wz = [x for x in hw['wrong'] if x['id'] == 'z'][0]
lv.claim(abs(up_t - hw['answer']) <= hw['tol']['abs'] and abs(up_z - wz['value']) <= wz['tol']['abs'] and abs(hw['answer'] - wz['value']) > hw['tol']['abs'] + wz['tol']['abs'],
         f'homework h4 from the displayed inputs: key {up_t:.5f}, the 1.96 slip {up_z:.5f}, the two bands disjoint')

# Newey-West: world B seed 1 under a Bartlett kernel with 5 lags, by hand and by statsmodels
import statsmodels.api as sm  # noqa: E402


def nw_t(x, lags):
    x = np.asarray(x, float)
    n, m = len(x), x.mean()
    e = x - m
    s = e @ e / n
    for lag in range(1, lags + 1):
        s += 2 * (1 - lag / (lags + 1)) * (e[lag:] @ e[:-lag]) / n
    return m / math.sqrt(s / n)


hac5 = nw_t(D['B', 1], 5)
sm5 = float(sm.OLS(D['B', 1], np.ones(150)).fit(cov_type='HAC', cov_kwds={'maxlags': 5, 'use_correction': False}).tvalues[0])
agree('Newey-West t, world B seed 1, 5 lags: by hand against statsmodels', hac5, sm5, 1e-9, covers=[round(hac5, 2)])
lv.claim(round(hac5, 2) == -2.43 and abs(T['B', 1] + 1.91) < 0.005 and abs(hac5) > 2 > abs(T['B', 1]),
         'world B seed 1: plain t -1.91, Newey-West (5 lags) t -2.43, past the bar of 2', covers=[-1.91, 5, 4])
lv.claim(round(stats.t.ppf(0.975, 7), 2) == 2.36, 'the two-sided 5% point with 7 degrees of freedom (8 seeds) is 2.36', covers=[2.36, 7])
lv.claim(500 - 150 - 4 == 346 and 345 + 1 == 346 and 500 - 150 - 8 == 342 and 400 - 100 - (11 - 1) == 290, 'validation l7 purge h - 1 for a 5-day label: 346 training days (and 342 for a double purge); 11-day label: 290',
         covers=[346, 345, 342, 4, 11, 10, 5])
l11_prelude = lv.files['l11-when-the-net-wins']['screens'][8]['widget']['prelude']
lv.claim('0.5 * np.tanh(1.5 * u) + 0.15 * u * v' in l11_prelude, 'world B signal coefficients 0.5, 1.5 and 0.15 are the l11 widget prelude\'s generator', covers=[0.5, 0.15, 1.5])
lv.literal('0.975', why='the quantile level of a 95% interval, a setting')
lv.literal('10^-6', why='a comparison tolerance, a setting')
lv.literal('ten times', why='an invented model size in a distractor')
lv.literal('50', why='invented tuning budgets in the trap (50 settings against 5)')
lv.literal('250', why='days of P&L in an invented transfer')
lv.literal('40', why='feature counts in invented scenarios')
lv.literal('15', why='a model setting: 15 leaves')
lv.literal('32', why='a model setting: two layers of 32')
lv.literal('0.0001', why='an invented tie in an edge case')
lv.literal('0.4', why='an invented t in an edge case')
lv.literal('-0.7', why='an invented t in a quiz item')

# ------------------------------------------------------------------ code widgets, through ZQ_LIB
def judge(a, e, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def close(x, y):
        x, y = flat(x), flat(y)
        if isinstance(x, dict) or isinstance(y, dict):
            return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(close(x[k], y[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(close(p, q) for p, q in zip(x, y))
        if isinstance(x, (bool, str)) or isinstance(y, (bool, str)) or x is None or y is None:
            return x == y
        try:
            rt, at = tol if tol else (1e-9, 1e-12)
            return math.isclose(float(x), float(y), rel_tol=rt, abs_tol=at)
        except Exception:
            return x == y

    def same(x, y):
        x, y = flat(x), flat(y)
        if isinstance(x, dict) or isinstance(y, dict):
            return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(same(x[k], y[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(same(p, q) for p, q in zip(x, y))
        return bool(x == y)
    return close(a, e) if cmp == 'isclose' else same(a, e)


def first_fail(w, src):
    cwd, dd = os.getcwd(), tempfile.mkdtemp()
    os.chdir(dd)
    for k, v in (w.get('data') or {}).items():
        shutil.copy(os.path.join(APP, v), os.path.join(dd, k))
    ns = {'__learner_source__': src}
    exec(ZQ_LIB, ns)
    try:
        try:
            with np.errstate(all='ignore'):
                exec((w.get('prelude') or '') + '\n', ns)
                exec(src, ns)
        except Exception:
            return -1
        for i, c in enumerate(w['tests']):
            try:
                with np.errstate(all='ignore'):
                    if c.get('setup'):
                        exec(c['setup'], ns)
                    got = eval(c['call'], ns)
                tl = c.get('tol')
                ok = judge(got, eval(c['expect'], ns), c.get('compare', 'isclose'), (tl.get('rel') or 0, tl.get('abs') or 0) if tl else None)
            except Exception:
                ok = False
            if not ok:
                return i + 1
        return 0
    finally:
        os.chdir(cwd)
        shutil.rmtree(dd, ignore_errors=True)


import warnings  # noqa: E402
warnings.filterwarnings('ignore')
nw = nm = 0
for fid, doc in lv.files.items():
    units = []
    for u in doc.get('screens', []) + doc.get('items', []):
        units.append((u, f'{fid} {u.get("title") or u.get("id")}'))
        units.extend((pt, f'{fid} {u.get("id")}-p{j + 1}') for j, pt in enumerate(u.get('parts', [])))     # code widgets inside follow-up parts (homework-3 h2)
    for u, lab_ in units:
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab_}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab_}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab_}: at least two mutants')
        lv.claim(f'Submit runs {len(w["tests"])} hidden tests' in w.get('how', ''), f'{lab_}: the how line counts {len(w["tests"])} tests')
        for mu_ in w.get('mutants', []):
            nm += 1
            gg = first_fail(w, mu_['source'])
            lv.claim(gg == mu_['test'], f'{lab_}: mutant "{mu_["symptom"][:48]}" first fails test {mu_["test"]} (got {gg})')
        if 'small_panel_compare' in w['starter']:
            lv.claim(abs(eval(w['tests'][0]['expect']) - r2s['ridge']) < 1e-9 * abs(r2s['ridge']) and abs(eval(w['tests'][1]['expect']) - orc_s) < 1e-12, 'small_panel_compare expects = the script\'s refit (ridge, oracle)')
        if 'case_report' in w['starter']:
            v = eval(w['tests'][0]['expect'])
            lv.claim(v == {('A', 0): 'boosting', ('A', 1): 'boosting', ('B', 0): 'network', ('B', 1): 'no change'}, 'case_report verdicts: boosting, boosting, network, no change')
            agree('case_report t values against the paired t of the file', eval(w['tests'][2]['expect']), [T[k] for k in sorted(RUNS)], 1e-9)
# ------------------------------------------------------------------ problems-3 (problem set): each key by two routes, slips from the printed figures
import statistics as _st
from fractions import Fraction as _Fr

PR = 'problems'


def pp(i, j):
    return f'items[{i}].parts[{j}]'


# problem 1: overlapping 10-day labels. Route A closed forms; route B statsmodels HAC on a simulated overlapping series, and scipy.
ntr = list(range(1000))[:1000 - 250 - (10 - 1)]
lv.claim(len(ntr) == 741 and 1000 - 250 - 9 == 741, 'p1 training days 1000 - 250 - (10 - 1) = 741', covers=[741, 1000, 250, 9, 10])
E(PR, pp(0, 0) + '.widget.answer', 741)
se_p = 0.08 / math.sqrt(250)
t_p = -0.013 / se_p
t_pB = float(stats.ttest_1samp(np.array([-0.013 + 0.08 * z for z in (np.r_[np.ones(125), -np.ones(125)] * math.sqrt(249 / 250))]), 0).statistic)
agree('p1 plain t: mean over sd/sqrt(n) against scipy on a series with that mean and sd', t_p, t_pB, 1e-9, covers=[round(se_p, 5), -0.013, 0.08])
E(PR, pp(0, 1) + '.widget.answer', round(t_p, 2))
lv.shown_route(PR, pp(0, 1), lambda m, se: m / se, (-0.013, 0.00506), exact_inputs=(-0.013, se_p))
rho = [1 - k / 10 for k in range(1, 10)]
fac_A = math.sqrt(1 + 2 * float(sum(_Fr(j * j, 100) for j in range(1, 10))))
fac_loop = math.sqrt(1 + 2 * sum((1 - k / 10) * r for k, r in zip(range(1, 10), rho)))
agree('p1 Newey-West factor: sum of j^2/100 against the Bartlett loop', fac_A, fac_loop, covers=[2.85, 6.7, 81, 64, 100])
rs = np.random.default_rng(3)
daily = rs.standard_normal(400009)
ov = np.convolve(daily, np.ones(10), 'valid')            # overlapping 10-day sums of independent days
ac = [float(np.corrcoef(ov[k:], ov[:-k])[0, 1]) for k in range(1, 10)]
hac = sm.OLS(ov, np.ones(len(ov))).fit(cov_type='HAC', cov_kwds={'maxlags': 9, 'use_correction': False})
plain = sm.OLS(ov, np.ones(len(ov))).fit()
fac_B = float(hac.bse[0] / plain.bse[0])
lv.claim(max(abs(a - r) for a, r in zip(ac, rho)) < 0.01 and abs(fac_B - fac_A) < 0.02,
         f'p1 overlapping 10-day sums have rho_k = 1 - k/10 (max gap {max(abs(a - r) for a, r in zip(ac, rho)):.4f}) and statsmodels HAC(9) / plain = {fac_B:.4f} against {fac_A:.4f}')
E(PR, pp(0, 2) + '.widget.answer', round(fac_A, 2))
t_nw = t_p / fac_A
E(PR, pp(0, 3) + '.widget.answer', round(t_nw, 2))
lv.shown_route(PR, pp(0, 3), lambda t, f: t / f, (-2.57, 2.59), exact_inputs=(t_p, fac_A))
lv.claim(round(-0.013 / 0.00506, 2) == -2.57 and round(math.sqrt(6.7), 2) == 2.59 and round(-2.57 / 2.59, 2) == -0.99 and round(t_nw) == -1 and math.sqrt(10) > fac_A,
         'p1 printed working: 0.00506, -2.57, 2.59, -0.99 (about -1); the plain t overstates by about sqrt(h)', covers=[0.00506, -2.57, 2.59, -0.99, -1])
lv.claim(abs(1 + 2 * sum(rho) - 10) < 1e-12 and round(math.sqrt(10), 1) == 3.2 and round(fac_A, 1) == 2.6 and fac_A < math.sqrt(10),
         'p1 for rho_k = 1 - k/10 the full variance factor 1 + 2 sum(rho_k) is 10 (sqrt = 3.2, the no-weights slip) and the 9-lag Bartlett factor is 2.6, below it', covers=[2.6, 3.2])
lv.slip(PR, pp(0, 0), 'purge-h', ('printed', 1000 - 250 - 10), ('unrounded', 740))
lv.slip(PR, pp(0, 0), 'no-purge', ('printed', 1000 - 250), ('unrounded', 750))
lv.slip(PR, pp(0, 1), 'by-n', ('printed', -0.013 / (0.08 / 250)), ('unrounded', -0.013 / (0.08 / 250)))
lv.slip(PR, pp(0, 1), 'sd-not-se', ('printed', -0.013 / 0.08), ('unrounded', -0.013 / 0.08))
lv.slip(PR, pp(0, 1), 'sign', ('printed', 0.013 / 0.00506), ('unrounded', -t_p))
lv.slip(PR, pp(0, 2), 'variance', ('printed', 1 + 2 * 2.85), ('unrounded', fac_A ** 2))
lv.slip(PR, pp(0, 2), 'no-weights', ('printed', math.sqrt(1 + 2 * 4.5)), ('unrounded', math.sqrt(1 + 2 * sum(rho))))
lv.slip(PR, pp(0, 2), 'no-factor-2', ('printed', math.sqrt(1 + 2.85)), ('unrounded', math.sqrt(1 + sum((1 - k / 10) * r for k, r in zip(range(1, 10), rho)))))
lv.slip(PR, pp(0, 3), 'times', ('printed', -2.57 * 2.59), ('unrounded', t_p * fac_A))
lv.slip(PR, pp(0, 3), 'by-variance', ('printed', -2.57 / 6.7), ('unrounded', t_p / fac_A ** 2))
lv.slip(PR, pp(0, 3), 'sign', ('printed', 2.57 / 2.59), ('unrounded', -t_nw))

# problem 2: a stump on a straight signal. Route A exact fractions; route B a seeded Monte Carlo of a million draws.
sv = _Fr(4, 100) * _Fr(1, 3)
tot = sv + _Fr(1, 4)
r2_or, r2_st = sv / tot, _Fr(1, 100) / tot
ru = np.random.default_rng(11)
u_ = ru.uniform(-1, 1, 1_000_000)
y_ = 0.2 * u_ + 0.5 * ru.standard_normal(1_000_000)
mc_or = 1 - np.mean((y_ - 0.2 * u_) ** 2) / np.var(y_)
mc_st = 1 - np.mean((y_ - np.where(u_ < 0, -0.1, 0.1)) ** 2) / np.var(y_)
lv.claim(abs(mc_or - float(r2_or)) < 0.003 and abs(mc_st - float(r2_st)) < 0.003,
         f'p2 oracle {float(r2_or):.6f} and stump {float(r2_st):.6f} R^2 exactly; Monte Carlo {mc_or:.4f} and {mc_st:.4f}', covers=[float(sv), float(tot), 0.04, 0.25, 0.01, 0.1])
lv.claim(abs(np.mean(u_[u_ >= 0]) * 0.2 - 0.1) < 0.001, 'p2 the leaf means of 0.2u are +-0.1 (simulated)', covers=[0.1])
E(PR, pp(1, 0) + '.widget.answer', round(float(r2_or), 4))
E(PR, pp(1, 1) + '.widget.answer', round(float(r2_st), 4))
share = r2_st / r2_or
lv.claim(share == _Fr(3, 4) and 1 - _Fr(1, 4) == share, 'p2 share of the oracle 3/4 = 1 - 1/m^2 at m = 2', covers=[0.75])
E(PR, pp(1, 2) + '.widget.answer', float(share))
lv.shown_route(PR, pp(1, 2), lambda a, b: b / a, (0.0506, 0.0380), exact_inputs=(float(r2_or), float(r2_st)))


def steps_share(m, n=200000):
    """Route B for 1 - 1/m^2: the variance a staircase of m equal leaves keeps, on an even grid of u."""
    uu = (np.arange(n) + 0.5) / n * 2 - 1
    leaf = np.minimum((uu + 1) / 2 * m, m - 1).astype(int)
    means = np.array([uu[leaf == j].mean() for j in range(m)])
    return float(np.var(means[leaf]) / np.var(uu))


mm = next(m for m in range(1, 200) if 1 - _Fr(1, m * m) >= _Fr(99, 100))
lv.claim(mm == 10 and abs(steps_share(2) - 0.75) < 1e-4 and abs(steps_share(10) - 0.99) < 1e-4 and steps_share(9) < 0.99,
         'p2 1 - 1/m^2 reaches 0.99 (99 per cent) first at m = 10 (staircase on a grid agrees at m = 2, 9, 10)', covers=[0.99, 99, 100, 2])
lv.claim(abs(np.var(u_) - 1 / 3) < 0.002 and sv == _Fr(4, 100) * _Fr(1, 3), 'p2 a uniform on [-1, 1] has variance 1/3 (simulated within 0.002)', covers=[1 / 3])
E(PR, pp(1, 3) + '.widget.answer', mm)
lv.claim(round(float(sv), 5) == 0.01333 and round(float(tot), 5) == 0.26333 and round(0.01 / 0.26333, 4) == 0.038 and round(0.01333 / 0.26333, 4) == 0.0506,
         'p2 printed working 0.01333 and 0.26333', covers=[0.01333, 0.26333, 0.2])
lv.slip(PR, pp(1, 0), 'var-u-one', ('printed', 0.04 / (0.04 + 0.25)), ('unrounded', 0.04 / 0.29))
lv.slip(PR, pp(1, 0), 'ratio', ('printed', 0.01333 / 0.25), ('unrounded', float(sv / _Fr(1, 4))))
lv.slip(PR, pp(1, 1), 'noise-only', ('printed', 0.01 / 0.25), ('unrounded', 0.04))
lv.slip(PR, pp(1, 2), 'inverse', ('printed', 0.0506 / 0.0380), ('unrounded', float(1 / share)))
lv.slip(PR, pp(1, 3), 'no-square', ('printed', 100), ('unrounded', next(m for m in range(1, 1000) if 1 - _Fr(1, m) >= _Fr(99, 100))))

# problem 3: five training seeds. Route A by hand (Fractions); route B statistics / scipy.
gaps = [0.0021, 0.0004, 0.0035, -0.0008, 0.0018]
gF = [_Fr(str(g)) for g in gaps]
gm = sum(gF) / 5
ssd = sum((g - gm) ** 2 for g in gF)
s_A = math.sqrt(float(ssd / 4))
agree('p3 sd of the gaps: Fractions against statistics.stdev', s_A, _st.stdev(gaps), covers=[float(gm), float(ssd), 1.09e-5, 0.0007, -0.001, 0.0021, -0.0022, 0.0004, 4])
E(PR, pp(2, 0) + '.widget.answer', round(s_A, 5))
lv.claim(gm == _Fr(14, 10000), 'p3 the mean gap is 0.0014', covers=[0.0014])
tA = float(gm) / (s_A / math.sqrt(5))
agree('p3 t: by hand against scipy ttest_1samp', tA, float(stats.ttest_1samp(gaps, 0).statistic), covers=[round(s_A / math.sqrt(5), 6)])
E(PR, pp(2, 1) + '.widget.answer', round(tA, 2))
lv.shown_route(PR, pp(2, 1), lambda m, s: m / (s / math.sqrt(5)), (0.0014, 0.00165), exact_inputs=(float(gm), s_A))
lv.claim(round(0.00165 / math.sqrt(5), 6) == 0.000738 and round(0.0014 / 0.000738, 2) == 1.9, 'p3 printed working: 0.000738 and 1.90', covers=[0.000738, 1.9])
need2 = (2 * s_A / float(gm)) ** 2
k2 = math.ceil(need2)
lv.claim(k2 == 6 == math.ceil((2 * 0.00165 / 0.0014) ** 2) and round((2 * 0.00165 / 0.0014) ** 2, 2) == 5.56 and round(2 * 0.00165 / 0.0014, 3) == 2.357,
         'p3 rule of 2: (2 x 0.00165/0.0014)^2 = 5.56, so 6 (same from the unrounded figures)', covers=[5.56, 2.357, 2.36])
E(PR, pp(2, 2) + '.widget.answer', k2)
qs = {k: round(float(stats.t.ppf(0.975, k - 1)), 3) for k in range(6, 11)}
lv.claim([qs[k] for k in range(6, 11)] == [2.571, 2.447, 2.365, 2.306, 2.262], 'p3 t quantiles for 5 to 9 degrees of freedom', covers=[2.571, 2.447, 2.365, 2.306, 2.262, 0.975])
kt_shown = next(k for k in range(6, 11) if k >= (qs[k] * 0.00165 / 0.0014) ** 2)
kt_exact = next(k for k in range(2, 100) if k >= (float(stats.t.ppf(0.975, k - 1)) * s_A / float(gm)) ** 2)
lv.claim(kt_shown == kt_exact == 8, f'p3 smallest k with its own bar: {kt_shown} from the printed figures, {kt_exact} from scipy and the unrounded sd')
E(PR, pp(2, 3) + '.widget.answer', kt_exact)
lv.claim(round(0.00165 / 0.0014, 4) == 1.1786 and round((2.447 * 1.1786) ** 2, 2) == 8.32 and round((2.365 * 1.1786) ** 2, 2) == 7.77 and math.ceil((2.571 * 1.1786) ** 2) == 10,
         'p3 printed working: s/g = 1.1786, needs 8.32 at k = 7 and 7.77 at k = 8; the k = 6 bar alone asks for 10', covers=[1.1786, 8.32, 7.77])
lv.slip(PR, pp(2, 0), 'by-n', ('printed', math.sqrt(1.09e-5 / 5)), ('unrounded', _st.pstdev(gaps)))
lv.slip(PR, pp(2, 1), 'no-sqrt', ('printed', 0.0014 / 0.00165), ('unrounded', float(gm) / s_A))
lv.slip(PR, pp(2, 1), 'by-n', ('printed', 0.0014 / (0.00165 / 5)), ('unrounded', float(gm) / (s_A / 5)))
lv.slip(PR, pp(2, 2), 'no-square', ('printed', math.ceil(2 * 0.00165 / 0.0014)), ('unrounded', math.ceil(2 * s_A / float(gm))))
lv.slip(PR, pp(2, 2), 'round-down', ('printed', math.floor((2 * 0.00165 / 0.0014) ** 2)), ('unrounded', math.floor(need2)))
lv.slip(PR, pp(2, 3), 'two', ('printed', 6), ('unrounded', k2))
lv.slip(PR, pp(2, 3), 'first-bar', ('printed', math.ceil((2.571 * 0.00165 / 0.0014) ** 2)), ('unrounded', math.ceil((float(stats.t.ppf(0.975, 5)) * s_A / float(gm)) ** 2)))

# homework-3 h2 (concept audit fix pass, finding 14): the naive rule "add seeds until |t| >= 2" against one test at a fixed k
hw2 = lv.files['homework-3']['items'][1]
w2 = hw2['parts'][0]['widget']
t_test1 = (0.01 + 0.012) / 2 / (_st.stdev([0.01, 0.012]) / math.sqrt(2))
lv.claim(eval(w2['tests'][0]['expect']) == 2 and round(t_test1, 6) == 11.0, f'h2 test 1 stops at 2 seeds with t = {t_test1:.4f}', covers=[11, 2])
q1, q7 = float(stats.t.ppf(0.975, 1)), float(stats.t.ppf(0.975, 7))
lv.claim(round(q1, 1) == 12.7 and round(q7, 2) == 2.36 and t_test1 < q1, f'h2: two-sided 5% bars {q1:.3f} for 2 seeds and {q7:.4f} for 8; test 1 does not clear its own bar', covers=[12.7, 2.36, 8])
_r = np.random.default_rng(20261201)
_D = _r.standard_normal((200_000, 8))
_tk = {k: np.abs(_D[:, :k].mean(1)) / (_D[:, :k].std(1, ddof=1) / math.sqrt(k)) for k in range(2, 9)}
naive = np.any([_tk[k] >= 2 for k in range(2, 9)], axis=0).mean()
perk = np.any([_tk[k] >= stats.t.ppf(0.975, k - 1) for k in range(2, 9)], axis=0).mean()
fixed = (_tk[8] >= q7).mean()
lv.claim(round(naive, 2) == 0.44 and round(perk, 2) == 0.18 and round(fixed, 2) == 0.05,
         f'h2 with no true gap, 200,000 runs of up to 8 seeds: the naive rule stops in {naive:.4f}, a per-k t quantile in {perk:.4f}, one test at k = 8 in {fixed:.4f}', covers=[0.44, 0.18, 0.05])

# l9 s6 and l11 s8 (finding 10): scikit-learn's boosting turns early stopping on above 10,000 rows, so the main panel stops early and the small one runs 200 rounds
_es = {n_: HistGradientBoostingRegressor(max_iter=3, random_state=0).fit(_r.standard_normal((n_, 2)), _r.standard_normal(n_)).do_early_stopping_ for n_ in (10_000, 10_001)}
_Xm, _ym, _ = panel('A', 0)
_hm = HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, random_state=0).fit(_Xm[:350].reshape(-1, 8), _ym[:350].ravel())
_Xs, _ys, _ = panel('B', 0, 20, 200)
_hs = HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, random_state=0).fit(_Xs[:140].reshape(-1, 8), _ys[:140].ravel())
lv.claim(_es == {10_000: False, 10_001: True} and _hm.do_early_stopping_ and _hm.n_iter_ < 200 and not _hs.do_early_stopping_ and _hs.n_iter_ == 200,
         f'boosting early stopping: off at 10,000 rows, on at 10,001; main panel (35,000 rows) stops at {_hm.n_iter_} rounds, small panel (2,800 rows) runs {_hs.n_iter_}', covers=[10000, 200])

# l12 s3 and summary note (round 2 audit, finding 10): k = 8 reaches the bar only about half the time if the true gap is 0.003 (sd 0.004);
# about twice as many, 16, give four runs in five. Route A: noncentral t. Route B: 200,000 simulated runs of normal per-seed gaps.
def _power(k_, sim=True):
    c_ = float(stats.t.ppf(0.975, k_ - 1))
    ncp_ = 0.003 / 0.004 * math.sqrt(k_)
    exact = float(1 - stats.nct.cdf(c_, k_ - 1, ncp_) + stats.nct.cdf(-c_, k_ - 1, ncp_))
    if not sim:
        return exact, None
    G = np.random.default_rng(20261203 + k_).normal(0.003, 0.004, (200_000, k_))
    tt_ = G.mean(1) / (G.std(1, ddof=1) / math.sqrt(k_))
    return exact, float((np.abs(tt_) >= c_).mean())


(p8a, p8b), (p16a, p16b) = _power(8), _power(16)
k80 = next(k_ for k_ in range(2, 60) if _power(k_, sim=False)[0] >= 0.8)
lv.claim(abs(p8a - p8b) < 0.005 and abs(p16a - p16b) < 0.005 and 0.4 < p8a < 0.55 and 0.78 < p16a < 0.83 and k80 == 16,
         f'l12 s3: with true gap 0.003 and sd 0.004, 8 seeds clear the t bar in {p8a:.3f} (sim {p8b:.3f}) of runs; the fewest seeds for 0.8 is {k80} ({p16a:.3f}, sim {p16b:.3f})', covers=[k80])
lv.claim_text('l12-the-case-aloud', 'screens[3].explain.text', 'about half the time', 0.4 < p8a < 0.55)
# l12 summary note (round 2 fix-pass read, finding 4): at k = (2s/g)^2 exactly the noncentral t has ncp 2, so if the true gap is g the t bar
# (above 2 for few seeds) is reached at most about half the time. Route A: noncentral t for k = 3 to 200. Route B: 200,000 simulated runs at k = 8.
_pw2 = {k_: float(1 - stats.nct.cdf(stats.t.ppf(0.975, k_ - 1), k_ - 1, 2.0) + stats.nct.cdf(-stats.t.ppf(0.975, k_ - 1), k_ - 1, 2.0)) for k_ in range(3, 201)}
_G2 = np.random.default_rng(20261205).normal(2 / math.sqrt(8), 1.0, (200_000, 8))
_p8sim = float((np.abs(_G2.mean(1) / (_G2.std(1, ddof=1) / math.sqrt(8))) >= stats.t.ppf(0.975, 7)).mean())
lv.claim_text('l12-the-case-aloud', 'summary.formula.note', 'at most about half the time', max(_pw2.values()) < 0.53 and 0.35 < _pw2[8] < 0.5 and abs(_p8sim - _pw2[8]) < 0.005 and p8a < 0.5,
              label=f'l12 summary note: at ncp 2 the t bar is reached in {min(_pw2.values()):.3f} to {max(_pw2.values()):.3f} of runs over k = 3 to 200; k = 8 {_pw2[8]:.3f} (sim {_p8sim:.3f}); the case (k = 8, gap 0.003) {p8a:.3f}')

# l11 s9 (round 2 audit findings 1 and 11; fix-pass read findings 1 to 3): the follow-up, simulated on world B with the lesson's settings.
# Single key 'lin' (the ridge prediction as a feature), checked on 40 fresh seeds 100 to 139, the network's lead on fresh seeds 100 to 115.
# Distractor 'rot' (three random projections): positive on 25 of 40 fresh seeds in the fix pass, under the 35 of 40 a key needs.
# Distractors 'depth' and 'fewer' and the residual form on the case's seeds 0 to 7.
_BASE = dict(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, random_state=0)
_MLP = dict(hidden_layer_sizes=(32, 32), alpha=1e-3, learning_rate_init=1e-3, max_iter=300, early_stopping=True, random_state=0)
_fu = {k: [] for k in ('base', 'deeper', 'rounds', 'fewer', 'linfeat', 'cubed', 'resid')}
_iters = []
for _s in range(8):
    _X, _y, _ = panel('B', _s)
    _Xtr, _ytr, _Xte, _yte = _X[:350].reshape(-1, 8), _y[:350].ravel(), _X[350:].reshape(-1, 8), _y[350:].ravel()
    _m0 = HistGradientBoostingRegressor(**_BASE).fit(_Xtr, _ytr)
    _iters.append(_m0.n_iter_)
    _fu['base'].append(r2_score(_yte, _m0.predict(_Xte)))
    _fu['deeper'].append(r2_score(_yte, HistGradientBoostingRegressor(max_iter=1000, learning_rate=0.05, max_leaf_nodes=63, early_stopping=True, random_state=0).fit(_Xtr, _ytr).predict(_Xte)))
    _fu['rounds'].append(r2_score(_yte, HistGradientBoostingRegressor(max_iter=1000, learning_rate=0.05, max_leaf_nodes=15, early_stopping=True, random_state=0).fit(_Xtr, _ytr).predict(_Xte)))
    _fu['fewer'].append(r2_score(_yte, HistGradientBoostingRegressor(max_iter=50, learning_rate=0.05, max_leaf_nodes=7, random_state=0).fit(_Xtr, _ytr).predict(_Xte)))
    _rg = Ridge(alpha=1.0).fit(_Xtr, _ytr)
    _ptr, _pte = _rg.predict(_Xtr), _rg.predict(_Xte)
    _fu['linfeat'].append(r2_score(_yte, HistGradientBoostingRegressor(**_BASE).fit(np.c_[_Xtr, _ptr], _ytr).predict(np.c_[_Xte, _pte])))
    if _s < 4:
        _fu['cubed'].append(r2_score(_yte, HistGradientBoostingRegressor(**_BASE).fit(np.c_[_Xtr, _ptr ** 3], _ytr).predict(np.c_[_Xte, _pte ** 3])))
    _fu['resid'].append(r2_score(_yte, _pte + HistGradientBoostingRegressor(**_BASE).fit(_Xtr, _ytr - _ptr).predict(_Xte)))
_dd = {k: np.array(v) - np.array(_fu['base'][:len(v)]) for k, v in _fu.items()}
_ah = {k: int((d_ > 0).sum()) for k, d_ in _dd.items()}
print('l11 s9 world B, seeds 0-7, R2 minus boosting:', {k: (round(float(_dd[k].mean()), 4), _ah[k]) for k in _dd if k != 'base'}, 'rounds used', _iters)
lv.claim(abs(_fu['base'][0] - R2['B', 0, 'boost']) < 1e-9 and abs(_fu['base'][1] - R2['B', 1, 'boost']) < 1e-9, 'l11 s9 sim: the baseline is the case\'s own world B boosting fit on seeds 0 and 1')
lv.claim(_dd['deeper'].mean() < 0 and _ah['deeper'] <= 2, f'l11 s9 distractor depth: 63 leaves with early stopping change R2 by {_dd["deeper"].mean():+.4f} and lower it on {8 - _ah["deeper"]} of 8 seeds')
lv.claim(np.abs(_dd['rounds']).max() < 1e-12 and max(_iters) < 200, f'l11 s9 distractor depth: 1,000 rounds with early stopping equal the baseline; early stopping halts at {min(_iters)} to {max(_iters)} of 200 rounds')
lv.claim(_dd['fewer'].mean() < 0 and _ah['fewer'] <= 1, f'l11 s9 distractor fewer: 7 leaves and 50 rounds change R2 by {_dd["fewer"].mean():+.4f} and lower it on {8 - _ah["fewer"]} of 8 seeds')
lv.claim(np.abs(np.array(_fu['cubed']) - np.array(_fu['linfeat'][:4])).max() == 0, 'l11 s9 explain: the cubed ridge feature gives the identical R2 on seeds 0 to 3, so a tree reads the column\'s order (a direction), not a slope')
lv.claim(abs(_dd['resid'].mean()) < 0.002 and _ah['resid'] <= 6, f'l11 s9: boosting a ridge fit\'s residuals is no reliable gain ({_dd["resid"].mean():+.4f}, ahead on {_ah["resid"]} of 8), so the key names the feature form')

_fr = {k: [] for k in ('base', 'lin', 'rot', 'cos', 'rotcos', 'ridge')}
_net = []
for _s in range(100, 140):
    _X, _y, _ = panel('B', _s)
    _rw = np.random.default_rng(_s)
    _rw.standard_normal((500, 100, 8))
    _w = _rw.standard_normal(8)
    _w /= np.linalg.norm(_w)
    _Xtr, _ytr, _Xte, _yte = _X[:350].reshape(-1, 8), _y[:350].ravel(), _X[350:].reshape(-1, 8), _y[350:].ravel()
    _fr['base'].append(r2_score(_yte, HistGradientBoostingRegressor(**_BASE).fit(_Xtr, _ytr).predict(_Xte)))
    _rg = Ridge(alpha=1.0).fit(_Xtr, _ytr)
    _fr['cos'].append(float(_rg.coef_ @ _w / np.linalg.norm(_rg.coef_)))
    _fr['ridge'].append(r2_score(_yte, _rg.predict(_Xte)))
    _fr['lin'].append(r2_score(_yte, HistGradientBoostingRegressor(**_BASE).fit(np.c_[_Xtr, _rg.predict(_Xtr)], _ytr).predict(np.c_[_Xte, _rg.predict(_Xte)])))
    _R = np.random.default_rng(1000 + _s).standard_normal((8, 3))
    _fr['rotcos'].append(float(np.abs(_w @ (_R / np.linalg.norm(_R, axis=0))).max()))
    _fr['rot'].append(r2_score(_yte, HistGradientBoostingRegressor(**_BASE).fit(np.c_[_Xtr, _Xtr @ _R], _ytr).predict(np.c_[_Xte, _Xte @ _R])))
    if _s < 116:
        _net.append(r2_score(_yte, MLPRegressor(**_MLP).fit(_Xtr, _ytr).predict(_Xte)))
_fr = {k: np.array(v) for k, v in _fr.items()}
_net = np.array(_net)
_dl, _dr, _gap20 = _fr['lin'] - _fr['base'], _fr['rot'] - _fr['base'], float((_net - _fr['base'][:16]).mean())
_ratio = float(_dl[:16].mean()) / _gap20
_lin_net = int((_fr['lin'][:16] > _net).sum())
print(f'l11 s9 fresh seeds: lin {_dl.mean():+.4f} ({int((_dl > 0).sum())} of 40), rot (3 projections) {_dr.mean():+.4f} ({int((_dr > 0).sum())} of 40), '
      f'network lead {_gap20:+.4f} on 16, lin / lead {_ratio:.2f}, lin above the network on {_lin_net} of 16; ridge cosine with w >= {_fr["cos"].min():.4f}; '
      f'largest |cos| of a projection with w: median {np.median(_fr["rotcos"]):.2f}, max {_fr["rotcos"].max():.2f}')
lv.claim(int((_dl > 0).sum()) >= 35 and round(float(_dl.mean()), 3) == 0.004, f'l11 s9 key lin on fresh seeds 100-139: +{_dl.mean():.4f}, positive on {int((_dl > 0).sum())} of 40', covers=[round(float(_dl.mean()), 3)])
lv.claim(round(_gap20, 3) == 0.002 and _ratio > 1.4 and _lin_net >= 9, f'l11 s9 explain: the network leads boosting by {_gap20:.4f} on fresh seeds 100-115; the ridge feature gains {_ratio:.2f} times that (well past it) and passes the network on {_lin_net} of 16', covers=[round(_gap20, 3)])
lv.claim(_fr['cos'].min() > 0.99, f'l11 s9 explain: the ridge coefficients point along world B\'s direction w (cosine at least {_fr["cos"].min():.4f} on 40 fresh seeds), so the feature hands the trees that direction')
lv.claim(int((_dr > 0).sum()) < 35 and float(_dr.mean()) < 0.25 * _gap20 and int((_dr <= 0).sum()) >= 10 and int((_fr['rotcos'] >= 0.9).sum()) <= 2,
         f'l11 s9 distractor rot: three random projections change R2 by {_dr.mean():+.4f} (a {_dr.mean() / _gap20:.2f} share of the network\'s lead), positive on {int((_dr > 0).sum())} of 40 fresh seeds, '
         f'lower on {int((_dr <= 0).sum())}; a projection lies within cosine 0.9 of w on {int((_fr["rotcos"] >= 0.9).sum())} of 40')
_opts = {o['id']: o for o in lv.files['l11-when-the-net-wins']['screens'][9]['widget']['options']}
lv.claim({k for k, o in _opts.items() if o.get('correct')} == {'lin'} and 'feature' in _opts['lin']['text'] and 'three random projections' in _opts['rot']['text'] and _opts['rot'].get('why'),
         'l11 s9 single key lin (the feature form); rot (three random projections, as simulated) and depth are distractors')
# l11 s5 and quiz q3 (round 3 audit, finding 2): ridge beats boosting on the lesson's seeds 0 and 1, but those are rare draws.
# Fresh-seed frequency over the 40 world B panels above (seeds 100 to 139): the trees edge ridge on more than nine in ten.
_rb = _fr['ridge'] - _fr['base']
print(f'l11 s5 ridge minus boosting on fresh world B seeds 100-139: mean {_rb.mean():+.4f}, ridge ahead on {int((_rb > 0).sum())} of 40')
lv.claim(all(R2['B', s_, 'ridge'] > R2['B', s_, 'boost'] for s_ in (0, 1)) and float((_rb < 0).mean()) > 0.9,
         f'l11 s5 explain and q3: ridge is ahead of boosting on seeds 0 and 1; on fresh seeds the trees edge ridge on {int((_rb < 0).sum())} of 40 (more than nine in ten)', covers=[0, 1])
lv.claim_text('l11-when-the-net-wins', 'screens[5].explain.text', 'more than nine redraws', float((_rb < 0).mean()) > 0.9)
lv.claim_text('l11-when-the-net-wins', 'quiz[2].widget.options[2].why', 'On most redraws of world B the trees edge it', float((_rb < 0).mean()) > 0.5)

# l9 s5 option agree, its why and feedback (round 3 audit, finding 1): a small search over weight decay, chosen on the last 70 training days
# and refitted on all 350, lifts the network on world A, recovers only part of the gap, and the trees stay ahead. The lesson's seeds 0 and 1.
_TG = [{}, dict(alpha=0.3), dict(alpha=3.0)]
_tune = []
for _s in (0, 1):
    _X, _y, _ = panel('A', _s)
    _va = [r2_score(_y[280:350].ravel(), MLPRegressor(**{**_MLP, **c_}).fit(_X[:280].reshape(-1, 8), _y[:280].ravel()).predict(_X[280:350].reshape(-1, 8))) for c_ in _TG]
    _k = int(np.argmax(_va))
    _yte, _pred = FITS['A', _s][0], FITS['A', _s][1]
    _tp = _pred['mlp'] if _k == 0 else MLPRegressor(**{**_MLP, **_TG[_k]}).fit(_X[:350].reshape(-1, 8), _y[:350].ravel()).predict(_X[350:].reshape(-1, 8))
    _tune.append((_k, r2_score(_yte, _tp) - r2_score(_yte, _pred['mlp']), r2_score(_yte, _pred['boost']) - r2_score(_yte, _pred['mlp'])))
print('l9 s5 tuned network, world A seeds 0 and 1 (setting picked, gain, gap):', [(k_, round(g_, 4), round(d_, 4)) for k_, g_, d_ in _tune])
_tok = all(0 < g_ < d_ for _, g_, d_ in _tune)
lv.claim(_tok and abs(_tune[0][2] - 0.0104) < 5e-5,
         f'l9 s5 why: weight decay picked on held-out training days lifts the network by {", ".join(f"{g_:+.4f}" for _, g_, _ in _tune)} against gaps {", ".join(f"{d_:.4f}" for _, _, d_ in _tune)}; only part of the gap, the trees stay ahead', covers=[0.0104])
lv.claim_text('l9-net-or-boosting', 'screens[5].widget.options[1].why', 'lifts the network here', _tok)
lv.claim_text('l9-net-or-boosting', 'screens[5].feedback.byKey.agree', 'does not close this gap', _tok)
lv.claim_text('l9-net-or-boosting', 'screens[5].widget.options[1].why', 'chases noise', not _tok)
print(f'code widgets {nw}, mutants {nm}')
lv.check_wrongs()
lv.report()
