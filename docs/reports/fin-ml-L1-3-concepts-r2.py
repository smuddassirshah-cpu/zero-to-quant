#!/usr/bin/env python3
"""Concept audit, fin-ml levels 1 to 3, round 2 (blind). Every check reads the content JSON (the string, value or code at its path) and tests it.
Monte Carlo checks use fixed seeds. Wrong programs (mutants) run through the hidden tests of each code widget with the page's own judge
(js/engine/widgets/code.js, ported: equal and isclose, rel 1e-9, abs 1e-12, per-case tol). Exit 0 only if no check fails; a check that fails
because the content is wrong stays failing and is a finding of docs/reviews/audit-fin-ml-1-3-r2.md.
Run from the repo root: <venv>/python docs/reports/fin-ml-L1-3-concepts-r2.py   (about one minute)"""
import warnings; warnings.filterwarnings('ignore')
import json, math, os, re, sys
import numpy as np
import pandas as pd
ROOT = os.environ.get('ZQ_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
C = ROOT + '/app/content/courses/fin-ml/'
_cache = {}
def J(f):
    if f not in _cache:
        _cache[f] = json.load(open(C + f + '.json', encoding='utf8'))
    return _cache[f]
def at(f, path):
    o = J(f)
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o
def ns_of(f, path, extra=''):
    """Namespace with the widget's prelude and solution executed (the JSON's own code)."""
    w = at(f, path)
    ns = {'np': np, 'pd': pd, 'math': math}
    exec(w.get('prelude', ''), ns)
    exec(w['solution'], ns)
    if w.get('postlude'): exec(w['postlude'], ns)
    if extra: exec(extra, ns)
    return ns
def _flat(v):
    if hasattr(v, 'to_numpy') and getattr(v, 'ndim', 0) == 2: return v.to_numpy().tolist()
    return v.tolist() if hasattr(v, 'tolist') and not isinstance(v, (int, float, complex, str)) else v
def _nan(v):
    try: return bool(v != v)
    except Exception: return False
def _same(x, y):
    x, y = _flat(x), _flat(y)
    if isinstance(x, dict) or isinstance(y, dict):
        return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(_same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(_same(p, q) for p, q in zip(x, y))
    if _nan(x) and _nan(y): return True
    return bool(x == y)
def _close(x, y, tol=None):
    x, y = _flat(x), _flat(y)
    if isinstance(x, dict) or isinstance(y, dict):
        return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(_close(x[k], y[k], tol) for k in x)
    if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(_close(p, q, tol) for p, q in zip(x, y))
    if isinstance(x, (str, bytes)) and not isinstance(y, (str, bytes)): return False
    if _nan(x) and _nan(y): return True
    try:
        if tol: return math.isclose(float(x), float(y), rel_tol=tol[0], abs_tol=tol[1])
        return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-12)
    except Exception:
        return x == y
def first_fail(widget, source):
    """1-based index of the first hidden test the program fails (0: passes all). Same cases and judge as js/engine/widgets/code.js."""
    ns = {'np': np, 'pd': pd, 'math': math}
    try:
        exec(widget.get('prelude', ''), ns)
        exec(source, ns)
        if widget.get('postlude'): exec(widget['postlude'], ns)
    except Exception as e:
        return -1
    for i, t in enumerate(widget['tests'], 1):
        try:
            if t.get('setup'): exec(t['setup'], ns)
            a = eval(t['call'], ns)
            e = eval(str(t['expect']), ns)
            tol = None
            if isinstance(t.get('tol'), dict): tol = (float(t['tol'].get('rel', 0) or 0), float(t['tol'].get('abs', 0) or 0))
            ok = _close(a, e, tol) if t.get('compare', 'equal') == 'isclose' else _same(a, e)
        except Exception as ex:
            ok = False
        if not ok: return i
    return 0
def mutate(src, old, new, count=1):
    assert old in src, 'mutant anchor missing: ' + old[:60]
    return src.replace(old, new, count)

# (file, widget path, mistake name, [(old, new), ...], kind) ; kind: 'wrong' = a wrong program that must fail some test
M = [
 ('l1-fixed-horizon', 'screens[2].widget', 'backward return (sign of the past h days)', [('p[h:] / p[:-h] - 1', 'p[:-h] / p[h:] - 1')]),
 ('l1-fixed-horizon', 'screens[2].widget', 'next-day label whatever h is', [('p[h:] / p[:-h] - 1', '(p[1:] / p[:-1] - 1)[:len(p) - h]')]),
 ('l1-fixed-horizon', 'screens[7].widget', 'look-ahead: volatility window reaches day t + 1', [('r[t - vol_window + 1:t + 1].std', 'r[t - vol_window + 2:t + 2].std')]),
 ('l1-fixed-horizon', 'screens[7].widget', 'population sd (ddof=0)', [('std(ddof=1)', 'std(ddof=0)')]),
 ('l1-fixed-horizon', 'screens[7].widget', 'forward sum starts at day t (overlaps the bar window)', [('r[t + 1:t + h + 1].sum()', 'r[t:t + h].sum()')]),
 ('l1-fixed-horizon', 'screens[7].widget', 'bar without sqrt(h)', [('k * sigma * np.sqrt(h)', 'k * sigma')]),
 ('l1-fixed-horizon', 'screens[8].widget', 'classes in the order +1, 0, -1', [('(-1, 0, 1)', '(1, 0, -1)')]),
 ('l2-triple-barrier', 'screens[2].widget', 'strict inequalities: a touch on the barrier is missed', [('<= lower', '< lower'), ('>= upper', '> upper')]),
 ('l2-triple-barrier', 'screens[2].widget', 'time-out returns h, not the last close read', [('return (0, last)', 'return (0, h)')]),
 ('l2-triple-barrier', 'screens[2].widget', 'stops one close early', [('range(1, last + 1)', 'range(1, last)')]),
 ('l2-triple-barrier', 'screens[7].widget', 'look-ahead: tomorrow\'s volatility sets the barriers', [('k * vol[t])', 'k * vol[t + 1])'), ('k * vol[t])', 'k * vol[t + 1])')]),
 ('l2-triple-barrier', 'screens[7].widget', 'barriers widened by sqrt(h)', [('(1 + k * vol[t])', '(1 + k * vol[t] * h ** 0.5)'), ('(1 - k * vol[t])', '(1 - k * vol[t] * h ** 0.5)')]),
 ('l2-triple-barrier', 'screens[7].widget', 'labels entries without a volatility as 0', [('continue   # no volatility yet: no barriers, no label', 'labels.append(0); continue')]),
 ('l2-triple-barrier', 'screens[8].widget', 'order +1, 0, -1', [('(1, -1, 0)', '(1, 0, -1)')]),
 ('l3-meta-labelling', 'screens[3].widget', 'look-ahead: both windows include day t + 1', [('p[t - fast + 1:t + 1].mean()', 'p[t - fast + 2:t + 2].mean()'), ('p[t - slow + 1:t + 1].mean()', 'p[t - slow + 2:t + 2].mean()')]),
 ('l3-meta-labelling', 'screens[3].widget', 'windows exclude day t (one day stale)', [('p[t - fast + 1:t + 1].mean()', 'p[t - fast:t].mean()'), ('p[t - slow + 1:t + 1].mean()', 'p[max(t - slow, 0):t].mean()')]),
 ('l3-meta-labelling', 'screens[4].widget', 'time-out counted as a win', [('s * y == 1', 's * y >= 0')]),
 ('l3-meta-labelling', 'screens[4].widget', 'ignores the side: 1 when the price label is +1', [('s * y == 1', 'y == 1')]),
 ('l3-meta-labelling', 'screens[5].widget', 'strict threshold', [('p >= threshold', 'p > threshold')]),
 ('l3-meta-labelling', 'screens[5].widget', 'precision and recall swapped', [('return (round(float(precision), 4), round(float(recall), 4))', 'return (round(float(recall), 4), round(float(precision), 4))')]),
 ('l3-meta-labelling', 'screens[8].widget', 'column 0: probability of meta-label 0', [('[:, 1]', '[:, 0]')]),
 ('l3-meta-labelling', 'screens[8].widget', 'fits on the test rows (pseudo-labels from the training fit): test-set fitting', [('model = LogisticRegression().fit(X_train, y_meta_train)', 'm0 = LogisticRegression().fit(X_train, y_meta_train)\n    model = LogisticRegression().fit(np.vstack([X_train, X_test]), list(y_meta_train) + list(m0.predict(X_test)))')]),
 ('l3-meta-labelling', 'screens[8].widget', 'scaler fitted on train and test rows together (look-ahead preprocessing)', [('model = LogisticRegression().fit(X_train, y_meta_train)', 'from sklearn.preprocessing import StandardScaler\n    sc = StandardScaler().fit(np.vstack([X_train, X_test]))\n    X_train, X_test = sc.transform(X_train), sc.transform(X_test)\n    model = LogisticRegression().fit(X_train, y_meta_train)')]),
 ('l4-overlapping-labels', 'screens[2].widget', 'exit day left out of the window', [('range(s, e + 1)', 'range(s, e)')]),
 ('l4-overlapping-labels', 'screens[3].widget', 'inverts the mean concurrency', [('sum(1 / c[t] for t in range(s, e + 1)) / (e - s + 1)', '(e - s + 1) / sum(c[t] for t in range(s, e + 1))')]),
 ('l4-overlapping-labels', 'screens[3].widget', 'divides by e - s', [('/ (e - s + 1)', '/ max(e - s, 1)')]),
 ('l4-overlapping-labels', 'screens[6].widget', 'unweighted hit rate with n_eff', [('p = sum(w * h for w, h in zip(weights, hits)) / n_eff', 'p = sum(hits) / len(hits)')]),
 ('l4-overlapping-labels', 'screens[6].widget', 'naive n in the standard error', [('math.sqrt(p * (1 - p) / n_eff)', 'math.sqrt(p * (1 - p) / len(hits))')]),
 ('l5-features-that-do-not-drift', 'screens[2].widget', 'sample sd (ddof=1)', [('b.std()', 'b.std(ddof=1)')]),
 ('l5-features-that-do-not-drift', 'screens[4].widget', 'look-ahead: centred window', [('s.rolling(w).mean()', 's.rolling(w, center=True).mean()')]),
 ('l5-features-that-do-not-drift', 'screens[4].widget', 'look-ahead: full-sample mean', [('s / s.rolling(w).mean() - 1', '(s / s.mean() - 1).where(s.rolling(w).mean().notna())')]),
 ('l5-features-that-do-not-drift', 'screens[4].widget', 'mean excludes today', [('s.rolling(w).mean()', 's.rolling(w).mean().shift(1)')]),
 ('l5-features-that-do-not-drift', 'screens[5].widget', 'look-ahead: centred windows', [('s.rolling(w).mean()', 's.rolling(w, center=True).mean()'), ('s.rolling(w).std()', 's.rolling(w, center=True).std()')]),
 ('l5-features-that-do-not-drift', 'screens[5].widget', 'look-ahead: expanding-to-full-sample z kept where the window is full', [('return ((s - mean) / sd).to_numpy()', 'return ((s - s.mean()) / s.std()).where(sd.notna()).to_numpy()')]),
 ('l5-features-that-do-not-drift', 'screens[5].widget', 'population sd', [('s.rolling(w).std()', 's.rolling(w).std(ddof=0)')]),
 ('l5-features-that-do-not-drift', 'screens[6].widget', 'vol_20 from simple returns', [("f['log_ret'].rolling(20).std()", "f['ret'].rolling(20).std()")]),
 ('l5-features-that-do-not-drift', 'screens[6].widget', 'look-ahead: centred 50-day mean', [('prices.rolling(50).mean() - 1', 'prices.rolling(50, center=True).mean() - 1')]),
 ('l5-features-that-do-not-drift', 'screens[6].widget', 'look-ahead: volume over its full-sample mean', [('volume / volume.rolling(20).mean()', '(volume / volume.mean()).where(volume.rolling(20).mean().notna())')]),
 ('l5-features-that-do-not-drift', 'screens[6].widget', 'look-ahead: centred 20-day volatility', [("f['log_ret'].rolling(20).std()", "f['log_ret'].rolling(20, center=True).std().where(f['log_ret'].rolling(20).std().notna())")]),
 ('l6-fractional-differencing', 'screens[3].widget', 'sign of the recursion dropped', [('-w[-1] * (d - k + 1) / k', 'w[-1] * (d - k + 1) / k')]),
 ('l6-fractional-differencing', 'screens[4].widget', 'weights not reversed: w_0 on the oldest day', [('np.dot(w, window[::-1])', 'np.dot(w, window)')]),
 ('l6-fractional-differencing', 'screens[4].widget', 'look-ahead: window shifted one day forward', [('for t in range(len(w) - 1, len(x)):', 'for t in range(len(w) - 1, len(x) - 1):'), ('window = x[t - len(w) + 1:t + 1]', 'window = x[t - len(w) + 2:t + 2]')]),
 ('l6-fractional-differencing', 'screens[6].widget', 'takes the largest passing d', [('for d in ds:\n        y = frac_diff(x, d)\n        if stat_fn(y[~np.isnan(y)]) < cutoff:\n            return d\n    return None', 'best = None\n    for d in ds:\n        y = frac_diff(x, d)\n        if stat_fn(y[~np.isnan(y)]) < cutoff:\n            best = d\n    return best')]),
 ('l6-fractional-differencing', 'screens[6].widget', 'correlation with the differences of x, not the level', [('np.corrcoef(y[ok], x[ok])[0, 1]', 'np.corrcoef(y[ok][1:], np.diff(x[ok]))[0, 1]')]),
 ('l6-fractional-differencing', 'screens[7].widget', 'lags chosen by AIC (statsmodels default)', [('adfuller(y, maxlag=1, autolag=None)[0]', 'adfuller(y)[0]')]),
 ('l6-fractional-differencing', 'screens[7].widget', 'returns the p-value', [('adfuller(y, maxlag=1, autolag=None)[0]', 'adfuller(y, maxlag=1, autolag=None)[1]')]),
 ('l7-ranking-across-stocks', 'screens[4].widget', 'rank over n (pct=True)', [('((r - 1) / (n - 1))', '(s.rank(pct=True))')]),
 ('l7-ranking-across-stocks', 'screens[4].widget', 'ties take the lowest rank', [('s.rank()', "s.rank(method='min')")]),
 ('l7-ranking-across-stocks', 'screens[5].widget', 'population sd', [('return (x - x.mean()) / x.std(ddof=1)', 'return (x - x.mean()) / x.std()')]),
 ('l7-ranking-across-stocks', 'screens[6].widget', 'look-ahead: ranks within each stock\'s history', [("df.groupby('date')['mom']", "df.groupby('stock')['mom']")]),
 ('l7-ranking-across-stocks', 'screens[6].widget', 'one rank over the whole panel', [('q = (g.rank() - 1) / (n - 1)', "q = (df['mom'].rank() - 1) / (len(df) - 1)")]),
 ('l7-ranking-across-stocks', 'screens[7].widget', 'groups by date only', [("df.groupby(['date', 'sector'])['mom']", "df.groupby('date')['mom']")]),
 ('l7-ranking-across-stocks', 'screens[7].widget', 'look-ahead: groups by sector only, pooling all dates', [("df.groupby(['date', 'sector'])['mom']", "df.groupby('sector')['mom']")]),
 ('l8-hidden-look-ahead', 'screens[1].widget', 'counts every centred value even when ahead is 0', [('int(centred.notna().sum()) if ahead > 0 else 0', 'int(centred.notna().sum())')]),
 ('l8-hidden-look-ahead', 'screens[1].widget', 'centred built as trailing shifted back w // 2 (wrong for even w)', [('s.rolling(w, center=True).mean()', 'trailing.shift(-(w // 2))')]),
 ('l8-hidden-look-ahead', 'screens[3].widget', 'look-ahead: back-fill (next publication)', [("method='ffill'", "method='bfill'")]),
 ('l8-hidden-look-ahead', 'screens[3].widget', 'look-ahead: joins on quarter end', [("return by_pub.reindex(daily_index, method='ffill')", "return features_by_quarter_end.sort_index().reindex(daily_index, method='ffill')")]),
 ('l8-hidden-look-ahead', 'screens[3].widget', 'look-ahead: value appears one business day before publication', [("return by_pub.reindex(daily_index, method='ffill')", "return by_pub.reindex(daily_index, method='ffill').shift(-1)")]),
 ('l8-hidden-look-ahead', 'screens[4].widget', 'bisect_left: an exact time match is not yet known', [('bisect_right(right_times, t)', '__import__("bisect").bisect_left(right_times, t)')]),
 ('l8-hidden-look-ahead', 'screens[4].widget', 'look-ahead: forward join', [('out.append(right_values[i - 1] if i > 0 else None)', 'j = __import__("bisect").bisect_left(right_times, t); out.append(right_values[j] if j < len(right_times) else None)')]),
 ('l8-hidden-look-ahead', 'screens[8].widget', 'honest shifted two days', [('honest = feat.shift(1)', 'honest = feat.shift(2)')]),
 ('l8-hidden-look-ahead', 'screens[8].widget', 'both leak: honest left unshifted', [('honest = feat.shift(1)', 'honest = feat')]),
 ('l9-probability-to-position', 'screens[9].widget', 'returns Phi(z), not 2 Phi(z) - 1', [('return math.erf(z / math.sqrt(2))', 'return 0.5 * (1 + math.erf(z / math.sqrt(2)))')]),
 ('l9-probability-to-position', 'screens[9].widget', 'loss term multiplied by b', [('p - (1 - p) / b', 'p - (1 - p) * b')]),
 ('l9-probability-to-position', 'screens[9].widget', 'no floor at zero', [('max(0.0, frac * kelly_fraction(p, b))', 'frac * kelly_fraction(p, b)')]),
 ('l9-probability-to-position', 'screens[10].widget', 'rounds down to the step', [('round(size / step) * step', '__import__("math").floor(size / step) * step')]),
 ('l9-probability-to-position', 'screens[10].widget', 'adds the open bets', [('sum(open_sizes) / len(open_sizes) if open_sizes else 0.0', 'sum(open_sizes) if open_sizes else 0.0')]),
 ('l9-probability-to-position', 'screens[10].widget', 'end day excluded', [('a <= t <= b', 'a <= t < b')]),
 ('l10-costs-eat-edges', 'screens[8].widget', 'turnover counts the entry from flat', [('changes = [abs(positions[t] - positions[t - 1]) for t in range(1, len(positions))]', 'changes = [abs(positions[0])] + [abs(positions[t] - positions[t - 1]) for t in range(1, len(positions))]')]),
 ('l10-costs-eat-edges', 'screens[8].widget', 'cost on the position, not its change', [('abs(p - prev)', 'abs(p)')]),
 ('l10-costs-eat-edges', 'screens[8].widget', 'no cost on the entry from flat', [('out, prev = [], 0.0', 'out, prev = [], positions[0]')]),
 ('l10-costs-eat-edges', 'screens[8].widget', 'look-ahead: position earns the previous day\'s... next return (returns shifted)', [('for p, r in zip(positions, returns):', 'for p, r in zip(positions, list(returns[1:]) + [0.0]):')]),
 ('l10-costs-eat-edges', 'screens[9].widget', 'band inclusive (>=)', [('abs(x - cur) > band', 'abs(x - cur) >= band')]),
 ('l10-costs-eat-edges', 'screens[9].widget', 'no guard for a losing signal', [('    if sum(net_pnl(positions, returns, 0)) <= 0:\n        return 0.0\n', '')]),
 ('l10-costs-eat-edges', 'screens[10].widget', 'population sd', [('/ (len(x) - 1)', '/ len(x)')]),
 ('l10-costs-eat-edges', 'screens[10].widget', 'not annualised', [(' * math.sqrt(252)', '')]),
 ('l11-deflated-sharpe', 'screens[8].widget', 'skew term added', [('1 - skew * sr', '1 + skew * sr')]),
 ('l11-deflated-sharpe', 'screens[8].widget', 'divides by n', [('/ (n - 1))', '/ n)')]),
 ('l11-deflated-sharpe', 'screens[8].widget', 'kurtosis read as excess (adds 3)', [('(kurt - 1) / 4', '(kurt + 2) / 4')]),
 ('l11-deflated-sharpe', 'screens[8].widget', 'standard error at the benchmark Sharpe', [('sharpe_se(sr, n, skew, kurt)\n', 'sharpe_se(sr_benchmark, n, skew, kurt)\n')]),
 ('l11-deflated-sharpe', 'screens[9].widget', 'variance, not its square root', [('math.sqrt(var_trials) *', 'var_trials *')]),
 ('l11-deflated-sharpe', 'screens[9].widget', 'N in place of N e', [('(n_trials * math.e)', '(n_trials)')]),
 ('l11-deflated-sharpe', 'screens[9].widget', 'dsr ignores the trials (PSR against zero)', [('psr(sr, expected_max_sharpe(n_trials, var_trials), n, skew, kurt)', 'psr(sr, 0.0, n, skew, kurt)')]),
 ('l12-end-to-end', 'screens[2].widget', 'counts runs, not distinct configurations', [('len({tuple(sorted(c.items())) for c in log})', 'len(log)')]),
 ('l12-end-to-end', 'screens[2].widget', 'appends in place', [('return log + [dict(config)]', 'log.append(dict(config)); return log')]),
 ('l12-end-to-end', 'screens[2].widget', 'stores the caller\'s dict', [('[dict(config)]', '[config]')]),
 ('l12-end-to-end', 'screens[2].widget', 'key order matters', [('tuple(sorted(c.items()))', 'tuple(c.items())')]),
 ('l12-end-to-end', 'screens[3].widget', 'no purge: trains up to the test block', [('np.arange(0, start - H)', 'np.arange(0, start)')]),
 ('l12-end-to-end', 'screens[3].widget', 'test-set fitting: trains on rows through the end of the test block', [('np.arange(0, start - H)', 'np.arange(0, stop)')]),
 ('l12-end-to-end', 'screens[3].widget', 'purge one day short', [('np.arange(0, start - H)', 'np.arange(0, start - H + 1)')]),
 ('l12-end-to-end', 'screens[3].widget', 'sizes are raw probabilities minus a half', [('np.array([bet_size(v) for v in p[test]])', 'np.array([2 * v - 1 for v in p[test]])')]),
 ('l12-end-to-end', 'screens[3].widget', 'DSR with one trial', [('len(models)), 4)', '1), 4)')]),
 ('l12-end-to-end', 'screens[3].widget', 'DSR from the gross Sharpe', [('dsr(sharpe(b["net"]), n,', 'dsr(sharpe(b["gross"]), n,')]),
 ('l12-end-to-end', 'screens[3].widget', 'excess kurtosis passed', [('fisher=False', 'fisher=True')]),
 ('l12-end-to-end', 'screens[3].widget', 'cost on the position, not the change', [('np.abs(np.diff(np.concatenate([[0.0], pos])))', 'np.abs(pos)')]),
 ('l12-end-to-end', 'screens[5].widget', 'a 0 treated as missing', [("results.get(k) in (None, '', [], {})", 'not results.get(k)')]),
 ('l12-end-to-end', 'screens[5].widget', 'round() in place of the format', [("f'gross: {gross:.2f}'", "f'gross: {round(gross, 2)}'")]),
 ('homework-1', 'items[2].widget', 'end is always t + h', [('spans.append((t, t + days, label))', 'spans.append((t, t + h, label))')]),
 ('homework-1', 'items[2].widget', 'entries without a volatility kept', [('        if math.isnan(vol[t]):\n            continue\n', '')]),
 ('homework-1', 'items[3].widget', 'look-ahead: volatility window includes the return after day t', [('np.std(r[t - vol_window:t], ddof=1)', 'np.std(r[t - vol_window + 1:t + 1], ddof=1)')]),
 ('homework-1', 'items[3].widget', 'look-ahead: averages include day t + 1', [('p[t - fast + 1:t + 1].mean() > p[t - slow + 1:t + 1].mean()', 'p[t - fast + 2:t + 2].mean() > p[t - slow + 2:t + 2].mean()')]),
 ('homework-1', 'items[3].widget', 'window leaves out the exit day', [('c[s:e + 1] += 1', 'c[s:e] += 1'), ('np.mean(1 / c[s:e + 1])', 'np.mean(1 / c[s:e])')]),
 ('homework-1', 'items[3].widget', 'window leaves out the entry day', [('c[s:e + 1] += 1', 'c[s + 1:e + 1] += 1'), ('np.mean(1 / c[s:e + 1])', 'np.mean(1 / c[s + 1:e + 1])')]),
 ('homework-1', 'items[3].widget', 'profit barrier tested before the stop', [('            if p[t + d] <= lo:\n                label, days = -1, d\n                break\n            if p[t + d] >= up:\n                label, days = 1, d\n                break', '            if p[t + d] >= up:\n                label, days = 1, d\n                break\n            if p[t + d] <= lo:\n                label, days = -1, d\n                break')]),
 ('homework-2', 'items[0].widget', 'fd over the whole column, across stock boundaries', [("g.transform(lambda c: pd.Series(frac_diff(c.to_numpy(), d), index=c.index))", "pd.Series(frac_diff(logc.to_numpy(), d), index=df.index)")]),
 ('homework-2', 'items[0].widget', 'vol_20 over the whole column, across stock boundaries', [("df.groupby('stock')['ret_1'].transform(lambda r: r.rolling(20).std())", "df['ret_1'].rolling(20).std()")]),
 ('homework-2', 'items[0].widget', 'look-ahead: forward join on publication', [("direction='backward'", "direction='forward'")]),
 ('homework-2', 'items[0].widget', 'look-ahead: centred 20-day volatility', [("r.rolling(20).std()", "r.rolling(20, center=True).std()")]),
 ('homework-2', 'items[0].widget', 'look-ahead: momentum ranked within each stock\'s history', [("gr = r20.groupby(df['date'])", "gr = r20.groupby(df['stock'])")]),
 ('homework-2', 'items[0].widget', 'look-ahead: join one day before publication', [("left_on='date', right_on='published', by='stock', direction='backward')", "left_on='date', right_on='published', by='stock', direction='backward', tolerance=None).assign(value=lambda d_: d_.groupby('stock')['value'].shift(-1))")]),
 ('homework-2', 'items[0].widget', 'leak count without the notna guard', [("(df['smooth'].notna() & np.isclose(df['smooth'], ahead))", "(np.isclose(df['smooth'], ahead, equal_nan=True))")]),
 ('homework-2', 'items[1].widget', 'strictly before the date', [("table['as_of'] <= pd.Timestamp(as_of_date)", "table['as_of'] < pd.Timestamp(as_of_date)")]),
 ('homework-2', 'items[1].widget', 'look-ahead: filters on quarter end', [("table['as_of'] <= pd.Timestamp(as_of_date)", "table['quarter_end'] <= pd.Timestamp(as_of_date)")]),
 ('homework-3', 'items[5].widget', 'no cost on the entry from flat', [('net, prev = [], 0.0', 'net, prev = [], pos[0]')]),
 ('homework-3', 'items[5].widget', 'turnover counts the entry', [('sum(abs(pos[t] - pos[t - 1]) for t in range(1, len(pos))) / (len(pos) - 1)', '(abs(pos[0]) + sum(abs(pos[t] - pos[t - 1]) for t in range(1, len(pos)))) / len(pos)')]),
 ('homework-3', 'items[5].widget', 'population sd', [('/ (len(net) - 1))', '/ len(net))')]),
 ('homework-3', 'items[5].widget', 'look-ahead: position from the next day\'s probability', [('pos = [_size(p, rule) for p in probs]', 'pos = [_size(p, rule) for p in list(probs[1:]) + [probs[-1]]]')]),
 ('homework-3', 'items[5].widget', 'half Kelly not halved', [('0.5 * (2 * p - 1)', '(2 * p - 1)')]),
 ('homework-3', 'items[6].widget', 'no purge', [('make().fit(X[:start - h], y[:start - h])', 'make().fit(X[:start], y[:start])')]),
 ('homework-3', 'items[6].widget', 'test-set fitting: trains through the test block', [('make().fit(X[:start - h], y[:start - h])', 'make().fit(X[:stop], y[:stop])')]),
 ('homework-3', 'items[6].widget', 'DSR with one trial', [('float(kurtosis(net, fisher=False)), len(configs))', 'float(kurtosis(net, fisher=False)), 1)')]),
 ('homework-3', 'items[6].widget', 'effective n is the row count', [('"effective_n": round(float(n_eff), 2)', '"effective_n": float(len(test))')]),
 ('homework-3', 'items[6].widget', 'keeps the configuration with the best gross Sharpe', [('max(out, key=lambda k: sharpe(out[k][2]))', 'max(out, key=lambda k: sharpe(out[k][1]))')]),
]

from statistics import NormalDist
ND = NormalDist()
FAILS, NCHECK = [], 0
def check(name, cond, detail=''):
    global NCHECK
    NCHECK += 1
    if not cond:
        FAILS.append(name)
        print(f'FAIL {name}: {detail}')
def says(f, path, *parts):
    """True if every part (a formatted computed value or phrase) appears in the JSON string at path."""
    s = str(at(f, path))
    return all(str(p) in s for p in parts)
def near(a, b, tol): return abs(a - b) <= tol
L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12 = ('l1-fixed-horizon', 'l2-triple-barrier', 'l3-meta-labelling', 'l4-overlapping-labels', 'l5-features-that-do-not-drift',
    'l6-fractional-differencing', 'l7-ranking-across-stocks', 'l8-hidden-look-ahead', 'l9-probability-to-position', 'l10-costs-eat-edges', 'l11-deflated-sharpe', 'l12-end-to-end')
G = 0.5772156649015329
def emax(N): return 0.0 if N <= 1 else (1 - G) * ND.inv_cdf(1 - 1 / N) + G * ND.inv_cdf(1 - 1 / (N * math.e))
def sr_se(sr, n, sk=0.0, ku=3.0): return math.sqrt((1 - sk * sr + (ku - 1) / 4 * sr * sr) / (n - 1))
def afml(p): return 2 * ND.cdf((p - 0.5) / math.sqrt(p * (1 - p))) - 1

# ---------------------------------------------------------------- level 1
v = at(L1, 'screens[0].canvas.params.series[0].values')
check('l1.s0 key: days whose close five days on is higher', sorted(at(L1, 'screens[0].widget.answer')) == sorted(f'd{i}' for i in range(7) if v[i + 5] > v[i]))
check('l1.s0 slip next-day set', sorted(at(L1, 'screens[0].widget.wrong[0].set')) == sorted(f'd{i}' for i in range(11) if v[i + 1] > v[i]))
n1 = ns_of(L1, 'screens[8].widget')
p21 = np.array(n1['make_prices'](750, 21)); R5 = (p21[5:] / p21[:-5] - 1) * 100
data = np.array(at(L1, 'screens[1].canvas.params.data'))
check('l1.s1 canvas data are the 746 five-day returns of the seeded series', len(data) == 746 and np.abs(data - R5).max() < 1e-3)
small = int((np.abs(data) < 1).sum())
check('l1.s1 229 labels (31%) under 1%, 28 under 0.1%', says(L1, 'screens[1].feedback.correct', f'{small} of the 746', f'{round(100 * small / 746)}%') and says(L1, 'screens[1].explain.text', f'{int((np.abs(data) < 0.1).sum())} labels rest on moves under 0.1%'))
hist = np.histogram(data, bins=np.arange(-8, 11))[0]
check('l1.s1 slip: the two tallest bars are b8 and b9', sorted(np.argsort(hist)[-2:].tolist()) == [8, 9] and at(L1, 'screens[1].widget.wrong[1].set') == ['b8', 'b9'])
rp = np.array(n1['make_regime_prices'](500, 11)); lr = np.array(n1['log_returns'](rp.tolist())); S5 = rp[5:] / rp[:-5] - 1
calm, wild = int((np.abs(S5[19:244]) > 0.01).sum()), int((np.abs(S5[270:495]) > 0.01).sum())
rows = at(L1, 'screens[4].widget.rows')
check('l1.s4 counts beyond 1% (225 rows a half) and their shares', (calm, wild) == (int(rows[0][2]), int(rows[1][2])) and near(rows[0][3]['answer'], calm / 225, 5e-5) and near(rows[1][3]['answer'], wild / 225, 5e-5), f'{calm} {wild}')
sc, sw = lr[:250].std(ddof=1), lr[250:].std(ddof=1)
check('l1.s4-5 wild moves about 3.7 times larger; typical 5-day moves 1.24% and 4.55%', says(L1, 'screens[4].prose', f'about {sw / sc:.1f} times') and says(L1, 'screens[5].prose', f'{sc * math.sqrt(5) * 100:.2f}%') and near(sw * math.sqrt(5) * 100, 4.55, 0.02))
check('l1.s5 bar in typical moves 0.81 and 0.22', says(L1, 'screens[5].widget.options[0].text', f'{1 / 1.24:.2f}', f'{1 / 4.55:.2f}'))
dz = np.array(n1['dead_zone_label'](lr.tolist(), 5, 20, 0.5))
check('l1.s7 65% of calm and 56% of wild days get a direction', says(L1, 'screens[7].explain.text', f'{round(100 * (dz[:225] != 0).mean())}% of calm', f'{round(100 * (dz[-225:] != 0).mean())}% of wild'))
check('l1.s6 bar 2.01% and its key', says(L1, 'screens[6].feedback.correct', f'{0.5 * 1.8 * math.sqrt(5):.2f}%') and sorted(at(L1, 'screens[6].widget.answer')) == sorted(pt['id'] for pt in at(L1, 'screens[6].canvas.state.points') if abs(pt['x']) <= 0.5 * 1.8 * math.sqrt(5)))
y = np.array(n1['fixed_horizon_label'](p21.tolist(), 5))
check('l1.s8-9 base rate of the last 224 labels is 62.9%', says(L1, 'screens[9].prose', f'{100 * (y[522:] == 1).mean():.1f}%') and len(y[522:]) == 224)
check('l1.s11 net return per trade', near(at(L1, 'screens[11].widget.answer'), ((350 - 250) * 0.05 + 0 * 1.0) / 1000 / 100 - 0.001, 1e-9))

n2 = ns_of(L2, 'screens[8].widget'); P2 = n2['make_prices'](1000, seed=21); V2 = n2['rolling_vol'](P2, 20)
cp = at(L2, 'screens[3].canvas.params.params')
sh = [n2['barrier_hit_shares'](n2['triple_barrier_labels'](P2, V2, float(k), 10)) for k in np.arange(0.5, 4.01, 0.5)]
check('l2.s3 class shares against k', np.allclose([s[0] for s in sh], cp['U']) and np.allclose([s[1] for s in sh], cp['L']) and np.allclose([s[2] for s in sh], cp['T']))
check('l2.s3 key: smallest k on the slider with over half time-outs', at(L2, 'screens[3].widget.answer') == [k for k, s in zip(np.arange(0.5, 4.01, 0.5), sh) if s[2] > 0.5][0])
path = at(L2, 'screens[1].canvas.params.series[0].values')
def exit_of(k):
    lab, d = n2['first_touch'](path, 100 * (1 + k * 0.015), 100 * (1 - k * 0.015), 10); return lab
check('l2.s1 key 2.5 is the smallest slider step that times out', [k for k in (0.5, 1, 1.5, 2, 2.5, 3) if exit_of(k) == 0][0] == at(L2, 'screens[1].widget.answer'))
# fix pass r2 (finding 6): off the grid k = 2.27 to 2.49 also time out, so the item now asks for the smallest k on the slider
check('l2.s1 the question asks for the smallest k on the slider, and the accept line names the 0.5 steps (k = 2.27 to 2.49 also time out off the grid)',
      says(L2, 'screens[1].question', 'smallest $k$ on the slider') and says(L2, 'screens[1].widget.accept', 'steps of 0.5') and exit_of(2.3) == 0 and exit_of(2.26) != 0,
      'the question must say "on the slider": off the grid a smaller k also times out')
RP = n2['make_regime_prices'](500, 11); RV = n2['rolling_vol'](RP, 20)
def tb(fixed):
    out = []
    for t in range(20, len(RP) - 10):
        w_ = fixed if fixed else 2 * RV[t]
        out.append((t,) + n2['first_touch'](RP[t:t + 11], RP[t] * (1 + w_), RP[t] * (1 - w_), 10))
    return np.array(out)
ev = tb(0.02); c_, w_ = ev[(ev[:, 0] >= 20) & (ev[:, 0] < 240)], ev[(ev[:, 0] >= 270) & (ev[:, 0] < 490)]
vals = at(L2, 'screens[5].canvas.state.values')
check('l2.s5 fixed 2% barriers: shares by half', near((c_[:, 1] == 0).mean(), vals['calm']['tm'], 5e-5) and near((w_[:, 1] == 1).mean(), vals['wild']['up'], 5e-5) and near((w_[:, 1] == 0).mean(), vals['wild']['tm'], 5e-5))
check('l2.s5 days held 8.6 and 2.9', says(L2, 'screens[5].explain.text', f'{c_[:, 2].mean():.1f} days on average', f'wild ones {w_[:, 2].mean():.1f}'))
ev = tb(None); c2_, w2_ = ev[(ev[:, 0] >= 20) & (ev[:, 0] < 240)], ev[(ev[:, 0] >= 270) & (ev[:, 0] < 490)]
check('l2.s5 scaled barriers: time-outs 0.23 and 0.20', says(L2, 'screens[5].explain.text', f'{(c2_[:, 1] == 0).mean():.2f} and {(w2_[:, 1] == 0).mean():.2f}') and near(c2_[:, 2].mean(), 5.6, 0.06) and near(w2_[:, 2].mean(), 5.6, 0.15))
check('l2.s8 94% time-outs at k = 3, h = 2', says(L2, 'screens[8].explain.text', f'{round(100 * n2["barrier_hit_shares"](n2["triple_barrier_labels"](P2, V2, 3, 2))[2])}% of labels'))

def tb_fast(p, k, h, win=20):
    p = np.asarray(p); r = p[1:] / p[:-1] - 1; n = len(p); vol = np.full(n, np.nan)
    cs = np.cumsum(np.concatenate([[0], r])); cs2 = np.cumsum(np.concatenate([[0], r * r])); t = np.arange(win, n)
    m = (cs[t] - cs[t - win]) / win; vv = (cs2[t] - cs2[t - win]) / win - m * m
    vol[win:] = np.sqrt(np.maximum(vv, 0) * win / (win - 1))
    T = np.arange(win, n - h); Mx = p[T[:, None] + np.arange(1, h + 1)[None, :]] / p[T][:, None]
    up = Mx >= (1 + k * vol[T])[:, None]; dn = Mx <= (1 - k * vol[T])[:, None]; hit = up | dn
    any_ = hit.any(1); first = np.where(any_, hit.argmax(1), h - 1)
    return T, T + first + 1, np.where(any_, np.where(dn[np.arange(len(T)), first], -1, 1), 0)
# l2.s3 causal claim: "Profit beats stop at every k here because this share drifted up" (Monte Carlo on fresh seeds)
res = []
for s in range(300, 600):
    q = np.array(n2['make_prices'](1000, seed=s))
    d = [((lab == 1).mean() - (lab == -1).mean()) for lab in (tb_fast(q, k, 10)[2] for k in np.arange(0.5, 4.01, 0.5))]
    res.append((math.log(q[-1] / q[0]), all(x > 0 for x in d)))
res = np.array(res, float); upm = res[:, 0] > 0.3; dnm = res[:, 0] < -0.1
check('l2.s3 MC: a share that drifted up shows profit above stop at every k (fresh seeds)', res[upm, 1].mean() > 0.85 and res[dnm, 1].mean() < 0.2 and math.log(P2[-1] / P2[0]) > 0.3, f'{res[upm, 1].mean():.2f} {res[dnm, 1].mean():.2f}')

n3 = ns_of(L3, 'screens[8].widget'); X3, y3 = n3['meta_dataset'](20); y3 = np.array(y3)
check('l3.s1 1,471 trades; first 900 pay 53%', len(y3) == 1471 and says(L3, 'screens[1].prose', '1,471 trades', f'{round(100 * y3[:900].mean())}% of the time'))
q = np.quantile(X3[:900, 0], [0, .2, .4, .6, .8, 1]); bars = at(L3, 'screens[1].canvas.state.values')
qs = [y3[:900][(X3[:900, 0] >= q[i]) & ((X3[:900, 0] < q[i + 1]) if i < 4 else (X3[:900, 0] <= q[i + 1]))].mean() for i in range(5)]
check('l3.s1 pay rate by volatility quintile', all(near(qs[i], bars[f'v{i}'], 0.006) for i in range(5)), str(np.round(qs, 3)))
pr = np.array(n3['fit_meta_model'](X3[:900], y3[:900].tolist(), X3[900:])); mpr = ns_of(L3, 'screens[5].widget')['meta_precision_recall']
P5, R5_ = mpr(y3[900:].tolist(), pr.tolist(), 0.5); P0, R0 = mpr(y3[900:].tolist(), pr.tolist(), 0.0); P6, R6 = mpr(y3[900:].tolist(), pr.tolist(), 0.6)
check('l3.s5 precision 0.549, recall 0.724 at 0.5; base rate 0.406', says(L3, 'screens[5].explain.text', f'{P5:.3f}', f'{R5_:.3f}', f'{P0:.3f}'))
pts = {pt['id']: pt['y'] for pt in at(L3, 'screens[6].canvas.state.points')}
f1 = {}
for th in (0.3, 0.4, 0.5, 0.6, 0.7):
    a, b = mpr(y3[900:].tolist(), pr.tolist(), th); f1[th] = 2 * a * b / (a + b)
check('l3.s6 F1 by threshold and its key', all(near(f1[t], pts[f't{int(t * 100)}'], 6e-4) for t in f1) and at(L3, 'screens[6].widget.answer') == [f't{int(max(f1, key=f1.get) * 100)}'])
check('l3.s6 192 trades at 68%, 306 at 55%; 29 trades at 0.7', says(L3, 'screens[6].explain.text', f'{int((pr >= 0.6).sum())} trades at {round(100 * P6)}%', f'{int((pr >= 0.5).sum())} at {round(100 * P5)}%') and says(L3, 'screens[6].feedback.byKey.t70', f'{int((pr >= 0.7).sum())} trades'))
from sklearn.linear_model import LogisticRegression
check('l3.s8 slope on volatility -1.38', says(L3, 'screens[8].explain.text', f'{LogisticRegression().fit(X3[:900], y3[:900]).coef_[0][0]:.2f}'))
check('l3.s9 key 232 of 571 and the training-block slip', near(at(L3, 'screens[9].widget.answer'), y3[900:].mean(), 5e-5) and near(at(L3, 'screens[9].widget.wrong[0].value'), y3[:900].mean(), 5e-5) and says(L3, 'screens[9].hints[2].text', f'{int(y3[900:].sum())} of 571'))
try:
    LogisticRegression().fit(X3[:50], [1] * 50); one_class = 'fits'
except ValueError:
    one_class = 'raises'
check('l3.s10 "With one class, the fitted probability is 1 for every trade" (scikit-learn, the lesson\'s own model)', one_class == 'fits' or 'fitted probability is 1' not in at(L3, 'screens[10].widget.options[2].why'), 'LogisticRegression().fit raises ValueError on a single-class target; nothing is fitted')
pt_ = n3['make_trend_prices'](1500, 20); vt_ = n3['rolling_vol'](pt_, 20); labs = np.array([e[0] for e in n3['tb_events'](pt_, vt_, 2.5, 10, 20)])
check('l3 quiz: a coin primary pays about 36%', says(L3, 'quiz[2].prose', f'about {round(100 * 0.5 * (labs != 0).mean())}%'))
check('l3.s11 kept calls average 0.53%, all calls 0.075%; 85% against 30% a year', near(at(L3, 'screens[11].widget.answer'), (0.58 * 2.0 - 0.42 * 1.5) / 100, 1e-9) and says(L3, 'screens[11].explain.text', f'{160 * 0.53:.0f}% against {400 * 0.075:.0f}%'))

n4 = ns_of(L4, 'screens[6].widget')
s_, e_, l_, nd_ = n4['label_windows'](21, 2, 10); u = np.array(n4['average_uniqueness'](s_, e_, nd_)); c = np.array(n4['concurrency'](s_, e_, nd_))
check('l4.s3-4 mean weight 0.1606, effective n 155.9, about six labels a day', says(L4, 'screens[4].prose', f'{u.mean():.4f}') and near(at(L4, 'screens[4].widget.answer'), u.sum(), 0.05) and round(np.median(c[c > 0])) == 6)
hb = np.histogram(u, bins=[0, .1, .2, .3, .4, .5, .6])[0]; hv = at(L4, 'screens[4].canvas.state.values')
check('l4.s4 histogram of weights', [hv[f'u{i}'] for i in range(6)] == hb.tolist())
s_, e_, l_, nd_ = n4['label_windows'](21, 2, 20); u20 = np.array(n4['average_uniqueness'](s_, e_, nd_)); h20 = np.array([1 if y_ == 1 else 0 for y_ in l_])
ph = h20.mean(); se_n = math.sqrt(ph * (1 - ph) / len(h20)); wp, wse = n4['weighted_hit_rate_se'](h20.tolist(), u20.tolist())
check('l4.s5 961 labels, 57.1%, naive se 1.6%, 4.5 se; weights sum to 140', len(h20) == 961 and says(L4, 'screens[5].prose', f'{100 * ph:.1f}%', f'{100 * se_n:.1f}\\%', f'{(ph - .5) / se_n:.1f} standard errors', f'sum to {u20.sum():.0f}'))
check('l4.s5 honest: 0.572, se 0.042, 1.7 se', says(L4, 'screens[5].explain.text', f'{wp:.3f}', f'{wse:.3f}', f'{(wp - .5) / wse:.1f} se'))
# which two hidden tests of screen 6 "differ only in the weights"?
ts = at(L4, 'screens[6].widget.tests'); pairs = []
for i in range(len(ts)):
    for j in range(i + 1, len(ts)):
        a, b = ts[i]['call'], ts[j]['call']
        if a.startswith('weighted_hit_rate_se(') and b.startswith('weighted_hit_rate_se(') and not ts[i].get('setup') and a.rsplit(', [', 1)[0] == b.rsplit(', [', 1)[0] and a != b: pairs.append((i + 1, j + 1))
ordn = {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh'}
check('l4.s6 explain names the two tests that differ only in the weights', len(pairs) == 1 and says(L4, 'screens[6].explain.text', f'The {ordn[pairs[0][0]]} and {ordn[pairs[0][1]]} tests'), f'they are tests {pairs[0]} of the 7 hidden tests; the text says "{at(L4, "screens[6].explain.text")[:32]}"')
w = np.array([0.75, 0.5, 0.6667, 1.0]); tab = at(L4, 'screens[7].canvas.params.rows')
check('l4.s7 weighted bootstrap probabilities', all(f'{x:.3f}' == r[3] for x, r in zip(w / w.sum(), tab)))
check('l4.s10 t with the effective n', near(at(L4, 'screens[10].widget.answer'), 0.03 / math.sqrt(0.53 * 0.47 / 180), 0.005) and says(L4, 'screens[10].explain.text', f'{100 * math.sqrt(0.53 * 0.47 / 180):.2f}%'))
# Monte Carlo: is sqrt(p(1-p)/sum of uniqueness) the standard error of a hit rate on overlapping triple-barrier labels?
def uniq_fast(starts, ends, n):
    cc = np.zeros(n + 1); np.add.at(cc, starts, 1); np.add.at(cc, ends + 1, -1); cc = np.cumsum(cc)[:n]
    inv = np.concatenate([[0], np.cumsum(np.where(cc > 0, 1 / np.maximum(cc, 1), 0))]); return (inv[ends + 1] - inv[starts]) / (ends - starts + 1)
st, en, lab = tb_fast(n4['make_prices'](1000, 21), 2, 20)
check('MC helper reproduces the lesson windows (seed 21, k 2, h 20)', list(st) == s_ and list(en) == e_ and list(lab) == l_)
mc = {}
for k, h in [(2, 20), (2, 10), (1, 20), (3, 10)]:
    hr, sef = [], []
    for s in range(1200):
        rng = np.random.default_rng(5000 + s); pp = 100 * np.exp(np.concatenate([[0.0], np.cumsum(0.0003 + 0.012 * rng.standard_normal(1000))]))
        st, en, lab = tb_fast(pp, k, h); uu = uniq_fast(st, en, len(pp)); hit = (lab == 1).astype(float); wv = (uu * hit).sum() / uu.sum()
        hr.append(hit.mean()); sef.append(math.sqrt(wv * (1 - wv) / uu.sum()))
    mc[(k, h)] = (np.std(hr, ddof=1), np.mean(sef), math.sqrt(np.mean(hr) * (1 - np.mean(hr)) / len(lab)))
check('l4 MC: the uniqueness se is far nearer the true spread than the naive se (all four settings)', all(abs(b / a - 1) < 0.25 and c / a < 0.6 for a, b, c in mc.values()), str({k_: tuple(np.round(v_, 4)) for k_, v_ in mc.items()}))
# fix pass r2 (finding 8): the sum of uniqueness is taught as a working n, a rule of thumb: within 25% of the true spread, not within 10% everywhere
check('l4.s4, problems-1, homework-1: the effective n is a working n, a rule of thumb (uniqueness se within 25% of the true spread in every setting, off by more than 10% in one)',
      all(says(f_, p_, 'rule of thumb') and 'should use' not in str(at(f_, p_)) for f_, p_ in ((L4, 'screens[4].explain.text'), ('problems-1', 'items[2].parts[2].explain.text'), ('homework-1', 'items[3].explain.text')))
      and all(abs(b / a - 1) < 0.25 for a, b, c in mc.values()) and any(abs(b / a - 1) > 0.10 for a, b, c in mc.values()),
      'true sd v uniqueness se: ' + '; '.join(f'k={k_} h={h_}: {a:.4f} v {b:.4f} ({100 * (b / a - 1):+.0f}%)' for (k_, h_), (a, b, c) in mc.items()))
# fixed-horizon sign labels (problems-1 bond item: n = 400, h = 10, n_eff 40.9)
out = []
for s in range(3000):
    rng = np.random.default_rng(9000 + s); cs = np.concatenate([[0], np.cumsum(rng.standard_normal(410))]); out.append(((cs[11:411] - cs[1:401]) > 0).mean())
sd_fh = np.std(out, ddof=1)
check('problems-1 bond MC: n_eff 40.9 gives a rough (conservative) se, as its explain says', 0.75 < sd_fh / math.sqrt(0.25 / 40.9) < 1.0 and says('problems-1', 'items[3].parts[4].explain.text', 'rough gauge'), f'{sd_fh:.4f}')

# ---------------------------------------------------------------- level 2
px = np.array(at(L5, 'screens[0].canvas.params.series[0].values')); tr, te = px[:313], px[313:]
check('l5.s0 154 of 157 test weeks above the training maximum 297.78', says(L5, 'screens[0].explain.text', f'{int((te > tr.max()).sum())} of {len(te)}', f'£{tr.max():.2f}') and says(L5, 'screens[0].feedback.correct', f'{100 * (te > tr.max()).mean():.1f}%'))
lrw = np.diff(np.log(px)) * 100; tabl = at(L5, 'screens[2].canvas.params.rows')
check('l5.s2 block table', all([f'{b.mean():.1f}', f'{b.std():.1f}', f'{r_.mean():.2f}', f'{r_.std():.2f}'] == row[1:] for b, r_, row in zip(np.array_split(px, 5), np.array_split(lrw, 5), tabl)))
z = np.array(at(L5, 'screens[7].canvas.params.series[0].values'))
check('l5.s7 full-sample z averages -0.61 in training and 1.21 in test', says(L5, 'screens[7].explain.text', f'{z[:313].mean():.2f}', f'{z[313:].mean():.2f}') and np.abs(z - (px - px.mean()) / px.std(ddof=1)).max() < 2e-3)
check('l5.s3 key: the drifting features', at(L5, 'screens[3].widget.answer') == ['r0', 'r3', 'r5', 'r7'])
rate = np.array(at(L5, 'screens[8].canvas.params.series[0].values'))
check('l5.s8 rate between 0.1% and 0.75% for twelve years, then 5.25%', rate[:48].min() == 0.1 and rate[:48].max() == 0.75 and rate.max() == 5.25 and rate[50:].min() > 0.75)
n6 = ns_of(L6, 'screens[7].widget'); n66 = ns_of(L6, 'screens[6].widget'); x5 = n6['make_logprice'](5)
check('l6.s4 weights kept at 1e-4', all(str(len(n6['ffd_weights'](float(r[0]), 1e-4))) == r[1] for r in at(L6, 'screens[4].canvas.params.rows')))
check('l6.s8 1,458 weights at 1e-5 (43 days left) and 7,550 at 1e-6', len(n6['ffd_weights'](.4, 1e-5)) == 1458 and at(L6, 'screens[8].widget.answer') == 1500 - 1458 + 1 and says(L6, 'screens[8].explain.text', f'{len(n6["ffd_weights"](.4, 1e-6)):,}'))
check('l6.s5 the fixed window leaves 7% of the level at d = 0.4', says(L6, 'screens[5].explain.text', f'{round(100 * n6["ffd_weights"](.4, 1e-4).sum())}% of the level'))
check('l6.s6 table of VR and correlation', all(r[1] == f'{n6["vr"](n6["frac_diff"](x5, float(r[0]))):.3f}' and r[2] == f'{n66["memory_kept"](x5, float(r[0])):.3f}' for r in at(L6, 'screens[6].canvas.params.rows')))
check('l6.s6 seed 2 passes at 0.35, seed 5 at 0.4', n66['smallest_d'](n6['make_logprice'](2), n6['grid'], n6['vr'], 0.2) == 0.35 and n66['smallest_d'](x5, n6['grid'], n6['vr'], 0.2) == 0.4 and says(L6, 'screens[6].explain.text', 'Seed 2 passes at 0.35'))
from statsmodels.tsa.stattools import adfuller
check('l6.s7 ADF with AIC lags passes from 0.45, one lag from 0.3', str(n6['smallest_d'](x5, n6['grid'], lambda y_: adfuller(y_)[0], -2.86)) == at(L6, 'screens[7].canvas.params.rows')[2][1] and n6['smallest_d'](x5, n6['grid'], lambda y_: adfuller(y_, maxlag=1, autolag=None)[0], -2.86) == 0.3)
Pz = np.exp(x5); ratio = (pd.Series(Pz) / pd.Series(Pz).rolling(200).mean() - 1).to_numpy(); ok = ~np.isnan(ratio); row = at(L6, 'screens[10].canvas.params.rows')[3]
check('l6.s10 ratio to the 200-day mean: correlation 0.420 with the level, VR 1.09', row[1] == f'{np.corrcoef(ratio[ok], x5[ok])[0, 1]:.3f}' and f'{n6["vr"](ratio):.2f}' in row[2])
rng = np.random.default_rng(1); vr_w, vr_n = [], []
for _ in range(300):
    e = rng.standard_normal(1500); vr_w.append(n6['vr'](np.cumsum(e))); vr_n.append(n6['vr'](e))
check('l6.s5 MC: VR is about 1 for a random walk and 1/20 for noise', near(np.mean(vr_w), 1, 0.05) and near(np.mean(vr_n), 0.05, 0.005))
check('l6 weights: d = 0.5 hand values and the d = 2 stop', np.allclose(ns_of(L6, 'screens[3].widget')['frac_weights'](0.5, 4), [at(L6, f'screens[1].widget.rows[{i}][2].answer') for i in range(4)]) and np.allclose(ns_of(L6, 'screens[3].widget')['frac_weights'](2, 4), [1, -2, 1, 0]))
zs = ns_of(L7, 'screens[5].widget')['cs_zscore']([-1.0, 0.5, 0.2, -0.3, 1.1, 40.0]); zv = at(L7, 'screens[3].canvas.left.state.values')
check('l7.s3 z-scores with one outlier; mean 6.75, sd 16.30', all(near(a, b, 0.006) for a, b in zip(zs, zv.values())) and says(L7, 'screens[3].explain.text', '6.75%', f'{np.std([-1.0, 0.5, 0.2, -0.3, 1.1, 40.0], ddof=1):.2f}%'))
cr = ns_of(L7, 'screens[4].widget')['cs_rank']
check('l7.s1-2 percentile ranks of both days', np.allclose(cr([-2.1, -0.4, -3.5, -1.2, -0.9, -5.0]), [at(L7, f'screens[1].widget.rows[{i}][1].answer') for i in range(6)]) and np.allclose(cr([1.0, 2.4, 1.0, 3.1, 0.2, 4.5]), [at(L7, f'screens[2].widget.rows[{i}][1].answer') for i in range(6)]))
n8 = ns_of(L8, 'screens[8].widget')
hon = np.mean([n8['leak_gap_one_day'](n8['make_returns'](s), 1000)[0] for s in range(100, 400)])
check('l8.s8 MC: across 300 other seeds the honest hit rate averages 50.4%', says(L8, 'screens[8].explain.text', f'{100 * hon:.1f}%'), f'{hon:.4f}')
lk0 = np.mean([n8['leak_gap_one_day'](n8['make_returns'](s, phi=0), 1000)[1] for s in range(100, 250)])
check('l8.s8 MC: a one-day leak alone gives about 65% with no momentum (theory 0.5 + asin(1/sqrt 5)/pi)', near(lk0, 0.5 + math.asin(1 / math.sqrt(5)) / math.pi, 0.01) and near(n8['leak_gap_one_day'](n8['make_returns'](7, phi=0), 1000)[1], 0.659, 5e-4))
cal = pd.bdate_range('2024-04-01', '2024-05-07')
check('l8.s2-3 27 weekdays from 1 April to 7 May 2024', len(cal) == 27 and says(L8, 'screens[2].explain.text', '27 weekdays') and says(L8, 'screens[3].explain.text', '27 weekdays'))
check('problems-2 np.convolve mode="same" with 4 weights reaches 1 day ahead', near(np.convolve([5.005, 5.020, 4.997, 5.012], [1, -.35, -.11375, -.0625625], mode='same')[2], at('problems-2', 'items[0].parts[3].widget.answer'), 6e-4) and at('problems-2', 'items[0].parts[4].widget.answer') == 1)
check('problems-2 hand-cut weights sum to 0.474; the 1e-4 threshold leaves 0.095', says('problems-2', 'items[0].parts[3].explain.text', f'{1 - .35 - .11375 - .0625625:.3f}', f'{n6["ffd_weights"](.35, 1e-4).sum():.3f}'))
check('problems-2 Q3 join: 22 weekday rows carry the figure early', len(pd.bdate_range('2025-09-30', '2025-10-29')) == at('problems-2', 'items[2].parts[3].widget.answer') and pd.Timestamp('2025-09-30').day_name() == 'Tuesday')

# ---------------------------------------------------------------- level 3
check('l9 AFML sizes at 0.55, 0.7, 0.8', near(afml(.55), 0.0801, 5e-5) and says(L9, 'screens[1].widget.accept', '0.0801') and says(L9, 'screens[2].widget.accept', f'{afml(.7):.4f}') and says(L9, 'quiz[2].prose', f'{afml(.8):.3f}'))
cross = next(p for p in np.arange(0.501, 0.999, 0.0005) if afml(p) > 2 * p - 1)
check('l9.s3 Kelly at even odds is above the AFML size for p between about 0.12 and 0.88', says(L9, 'screens[3].explain.text', f'{1 - cross:.2f} and {cross:.2f}'))
g = lambda f, p=0.55: p * math.log(1 + f) + (1 - p) * math.log(1 - f)
check('l9.s4 half Kelly keeps 75% of the growth', near(at(L9, 'screens[4].widget.answer'), g(.05) / g(.1), 0.005) and near(at(L9, 'screens[4].canvas.state.points[0].y'), 100 * g(.1), 5e-5))
check('l9.s7 double Kelly on a true 0.55 grows at about zero (-0.0001)', near(g(.2), -0.0001, 5e-5) and says(L9, 'screens[7].explain.text', '-0.0001') and near(at(L9, 'screens[7].canvas.state.points[1].y'), 100 * g(.2), 5e-5))
check('l9.s11 desk at twice Kelly: -1.5% a bet against +4.6%', says(L9, 'screens[11].explain.text', f'{100 * g(.6, .65):.1f}\\%', f'+{100 * g(.3, .65):.1f}\\%', f'{0.3 / 0.16:.1f} times'))
check('homework-3 three-quarter Kelly keeps 0.94', near(at('homework-3', 'items[0].widget.answer'), g(.075) / g(.1), 0.005))
n10 = ns_of(L10, 'screens[10].widget'); rets = np.array(n10['rets']); sig = np.array(n10['signal'], float); ema = n10['ema']
units = np.abs(np.diff(np.concatenate([[0], sig]))).sum(); gross = (sig * rets).sum() * 1000
check('l10.s0 52.5% right, 927 units, gross 731k, net -196k', says(L10, 'screens[0].prose', f'{100 * (np.sign(rets) == sig).mean():.1f}%', f'{units:.0f} units') and says(L10, 'screens[0].explain.text', f'£{gross:.0f}k', f'£{units - gross:.0f}k'))
check('l10.s1-2 break-even 7.9 bp; 7.31 bp a day on turnover 0.927', near(at(L10, 'screens[1].widget.answer'), gross / (units / 10), 0.05) and says(L10, 'screens[2].prose', f'{gross / 100:.2f} bp', f'{np.abs(np.diff(sig)).mean():.3f} units'))
e10 = np.array(ema(sig.tolist(), 10)); band, cur = [], 0.0
for v_ in e10:
    if abs(v_ - cur) > 0.3: cur = v_
    band.append(cur)
rws = at(L10, 'screens[3].widget.rows')
for i, pos in enumerate([sig, e10, np.array(band)]):
    to, gy = np.abs(np.diff(pos)).mean(), (pos * rets).mean() * 25200
    check(f'l10.s3 row {i}: turnover, gross, cost, net', near(to, float(rws[i][1]), 6e-4) and near(gy, float(rws[i][2]), 6e-3) and near(rws[i][3]['answer'], float(rws[i][1]) * 252 * 0.1, 6e-3) and near(rws[i][4]['answer'], float(rws[i][2]) - rws[i][3]['answer'], 1e-9))
bars = at(L10, 'screens[4].canvas.state.values'); nsb = n10['net_sharpe_by_cost']
check('l10.s4 net Sharpe bars', all(np.allclose(nsb(pos, rets.tolist(), [5, 10, 20]), [bars[f'c{c}'][k] for c in (5, 10, 20)]) for k, pos in [('raw', sig.tolist()), ('e3', ema(sig.tolist(), 3)), ('e10', ema(sig.tolist(), 10)), ('e30', ema(sig.tolist(), 30)), ('e100', ema(sig.tolist(), 100))]))
check('l10.s4 EMA 30 is right on 52.3% of days', says(L10, 'screens[4].explain.text', f'{100 * (np.sign(ema(sig.tolist(), 30)) == np.sign(rets)).mean():.1f}%'))
check('l10.s5 capacity: zero at 800k, peak 356k', near(at(L10, 'screens[5].widget.answer'), (0.0008 / 0.02) ** 2 * 500000, 1e-6) and near(at(L10, 'screens[5].canvas.state.points[0].x'), (2 * 0.0008 / (3 * 0.02)) ** 2 * 500000, 0.05))
check('l10.s7 the market made 10.7k', says(L10, 'screens[7].prose', f'£{rets.sum() * 1000:.1f}k'))
n3h = ns_of('homework-3', 'items[5].widget'); probs = n3h['probs']; epu = {}
for rule in ('threshold', 'afml', 'afml_step', 'half_kelly'):
    pos = np.array([n3h['_size'](p_, rule) for p_ in probs]); epu[rule] = (pos * rets).mean() * 1e4 / np.abs(np.diff(pos)).mean()
check('homework-3 simulator: half Kelly\'s edge per unit is no larger than the threshold rule\'s; every rule loses at 10 bp', epu['half_kelly'] <= epu['threshold'] and all(n3h['simulate'](probs, rets.tolist(), r_, 10)[0] < 0 for r_ in epu))
# fix pass r2 (finding 14): sizing lowers the edge per unit traded (it does not raise it); a slower EMA of the same signal raises it
epu_slow = {sp: (np.array(ema(sig.tolist(), sp)) * rets).mean() * 1e4 / np.abs(np.diff(np.array(ema(sig.tolist(), sp)))).mean() for sp in (10, 30)}
check('homework-3 simulator explain: half Kelly 4.9 bp against the threshold rule\'s 7.9 bp a unit traded; no sizing rule raises it; a slower signal (l10 EMA 10, 30) does',
      says('homework-3', 'items[5].explain.text', f"{epu['half_kelly']:.1f} bp a unit traded", f"threshold rule's {epu['threshold']:.1f}", 'does not raise', 'slower signal does')
      and max(epu, key=epu.get) == 'threshold' and near(epu['threshold'], np.mean([(sig * rets).mean() * 1e4 / np.abs(np.diff(sig)).mean()]), 0.01) and min(epu_slow.values()) > epu['threshold'],
      'edge per unit traded, bp: ' + ', '.join(f'{k} {v_:.2f}' for k, v_ in epu.items()) + '; EMA ' + ', '.join(f'{k} {v_:.2f}' for k, v_ in epu_slow.items()))
# l11
check('l11.s0 best of 10 noise searches reaches 1.5 in 4.6% of searches (exact and simulated)', near(at(L11, 'screens[0].widget.answer'), 1 - ND.cdf(1.5 * math.sqrt(3)) ** 10, 5e-4) and near((np.random.default_rng(11).standard_normal((300000, 10)).max(1) / math.sqrt(3) >= 1.5).mean(), 0.0459, 0.002))
sr = 1.5 / math.sqrt(252)
check('l11.s1 standard error 0.03647 and PSR 0.995', near(sr_se(sr, 756), 0.03647, 5e-6) and near(ND.cdf(sr / sr_se(sr, 756)), 0.995, 5e-4) and near(at(L11, 'screens[1].widget.wrong[1].value'), 1 / math.sqrt(755), 5e-5))
check('l11.s2 standard errors for the three rows; +13% and +9%', all(near(at(L11, f'screens[2].widget.rows[{i}][3].answer'), sr_se(.3, 60, sk, ku), 5e-5) for i, (sk, ku) in enumerate([(0, 3), (-1, 3), (0, 12)])) and says(L11, 'screens[2].explain.text', f'{round(100 * (sr_se(.3, 60, -1, 3) / sr_se(.3, 60) - 1))}%', f'{round(100 * (sr_se(.3, 60, 0, 12) / sr_se(.3, 60) - 1))}%'))
check('l11.s2 the skew and kurtosis pairs taught are possible (kurtosis >= skew^2 + 1)', all(ku >= sk * sk + 1 for sk, ku in [(0, 3), (-1, 3), (0, 12), (-0.5, 5), (-2, 10), (-1, 6), (-0.3, 4), (-0.6, 5)]))
em10 = emax(10) / math.sqrt(755) * math.sqrt(252)
check('l11.s3 E[max] for 10 trials is 0.91 a year; rule-of-thumb slip 1.24', near(at(L11, 'screens[3].widget.answer'), em10, 0.005) and near(at(L11, 'screens[3].widget.wrong[1].value'), math.sqrt(2 * math.log(10)) / math.sqrt(3), 0.005))
dsr = lambda N, sr_=sr, n=756, sk=0, ku=3: ND.cdf((sr_ - emax(N) / math.sqrt(n - 1)) / sr_se(sr_, n, sk, ku))
check('l11.s4 DSR 0.959 at N = 3, 0.938 at 4, 0.85 at 10, 0.53 at 100; key 4', says(L11, 'screens[4].widget.accept', f'{dsr(3):.3f}', f'{dsr(4):.3f}') and min(N for N in range(2, 30) if dsr(N) < 0.95) == at(L11, 'screens[4].widget.answer') and near(dsr(10), .85, .005) and near(dsr(100), .53, .005))
bv = at(L11, 'screens[5].canvas.state.values')
check('l11.s5 haircut bars 0.91, 1.46, 1.88', all(near(emax(N) / math.sqrt(755) * math.sqrt(252), bv[k], 0.005) for N, k in [(10, 'n10'), (100, 'n100'), (1000, 'n1000')]))
check('l11.s6 E[max] 0.49 and 1.35; DSR 0.959 and 0.599', at(L11, 'screens[6].canvas.params.rows') == [['3 (reported)', f'{emax(3) / math.sqrt(755) * math.sqrt(252):.2f}', f'{dsr(3):.3f}'], ['60 (logged)', f'{emax(60) / math.sqrt(755) * math.sqrt(252):.2f}', f'{dsr(60):.3f}']])
sr2 = 2.1 / math.sqrt(252)
check('l11.s10 fund pitch DSR 0.772 (normal 0.781, PSR 0.998)', near(at(L11, 'screens[10].widget.answer'), dsr(40, sr2, 504, -.5, 5), 5e-4) and near(at(L11, 'screens[10].widget.wrong[1].value'), dsr(40, sr2, 504), 5e-4) and near(ND.cdf(sr2 / sr_se(sr2, 504, -.5, 5)), .998, 5e-4))
# Monte Carlo: the closed form against the true mean of the best of N standard normals
rng = np.random.default_rng(3); ratio_ = {N: emax(N) / rng.standard_normal((200000, N)).max(1).mean() for N in (2, 10, 100)}
check('l11.s9 for 100 trials the formula gives 2.531 against an exact 2.508 (about 1% high)', says(L11, 'screens[9].explain.text', f'{emax(100):.3f}') and near(ratio_[100], 1.009, 0.004))
# fix pass r2 (finding 10): the gap is stated per N: 1% high at 100, 2% high at 10 (exact 2.3%), 8% low at 2
check('l11.s3 and s9: about 1% high at N = 100, 2% high at N = 10, 8% low at N = 2 (exact mean 1/sqrt(pi) = 0.564)',
      says(L11, 'screens[3].explain.text', '1% high at $N = 100$', '2% high at $N = 10$') and says(L11, 'screens[9].explain.text', '8% low at $N = 2$', f'{1 / math.sqrt(math.pi):.3f}')
      and near(ratio_[100], 1.01, 0.005) and near(ratio_[10], 1.02, 0.008) and near(ratio_[2], 0.92, 0.005) and near(emax(2) / (1 / math.sqrt(math.pi)), 0.92, 0.005),
      'formula over true mean: ' + ', '.join(f'N={N}: {r_:.3f}' for N, r_ in ratio_.items()) + ' (exact E[max of 2] = 1/sqrt(pi) = 0.5642, formula 0.5198)')
rng = np.random.default_rng(21)
def mc_se(draw, n=60, nrep=20000):
    xx = draw((nrep, n)); return (xx.mean(1) / xx.std(1, ddof=1)).std(ddof=1)
se_norm, se_skew = mc_se(lambda s: 0.3 + rng.standard_normal(s)), mc_se(lambda s: 1.3 - rng.exponential(1.0, s))
check('l11 MC: the Sharpe standard error formula holds for normal returns and widens with negative skew and fat tails', near(se_norm, sr_se(.3, 60), 0.003) and se_skew > 1.25 * se_norm and near(sr_se(.3, 60, -2, 9), se_skew, 0.02), f'{se_norm:.4f} {se_skew:.4f}')
out = []
for s in range(3000):
    r_ = np.random.default_rng(12000 + s).standard_normal(766); cs = np.concatenate([[0], np.cumsum(r_)]); f_ = cs[10:766] - cs[:756]; out.append(f_.mean() / f_.std(ddof=1))
check('l11.s7 MC: overlapping 10-day returns make the standard error about 3.2 times too small', near(np.std(out, ddof=1) * math.sqrt(755), at(L11, 'screens[7].widget.answer'), 0.15))
check('review-3 seed-7 study with 10 trials: DSR 0.10', near(at('review-3', 'items[8].widget.answer'), dsr(10, 0.2757 / math.sqrt(252), 271), 0.005))
srp = 1.8 / math.sqrt(252); em25 = emax(25) / math.sqrt(1007)
check('homework-3 pitch: DSR 0.945', near(at('homework-3', 'items[3].widget.answer'), ND.cdf((srp - em25) / sr_se(srp, 1008)), 5e-4))
hand = (0.4228 * 1.751 + 0.5772 * 2.178) / math.sqrt(1007)
check('homework-3 pitch: E[max] a day as printed (4 places) in accept and explain', says('homework-3', 'items[3].widget.accept', f'{em25:.4f}') and says('homework-3', 'items[3].explain.text', f'= {hand:.4f}'),
      f'exact {em25:.5f}; from the printed inputs {hand:.5f}; both round to {em25:.4f}, the text prints 0.0630')
srt = 1.3 / math.sqrt(252)
check('problems-3 trial log: E[max] 0.53, se 0.0286, DSR 0.954 (0.933 with 7 trials)', near(emax(5) / math.sqrt(1259) * math.sqrt(252), at('problems-3', 'items[1].parts[1].widget.answer'), .005) and near(sr_se(srt, 1260, -.3, 4), at('problems-3', 'items[1].parts[2].widget.answer'), 5e-5)
      and near(dsr(5, srt, 1260, -.3, 4), at('problems-3', 'items[1].parts[3].widget.answer'), 5e-4) and near(dsr(7, srt, 1260, -.3, 4), at('problems-3', 'items[1].parts[3].widget.wrong[0].value'), 5e-4))
check('l12.s5 Python prints -1.765 as -1.76', f'{-1.765:.2f}' == '-1.76' and says(L12, 'screens[5].explain.text', '−1.765 prints as −1.76'))
check('l12.s4 a DSR of 0.41 is a Sharpe below the expected better of two noise trials', 0.2757 < emax(2) / math.sqrt(270) * math.sqrt(252) and 0.2757 < (1 / math.sqrt(math.pi)) / math.sqrt(270) * math.sqrt(252))
nh = ns_of('homework-3', 'items[6].widget')
srcx = at('homework-3', 'items[6].widget.solution').replace('"trial_count": len(configs),', '"trial_count": len(configs), "_skew": float(skew(net)), "_kurt": float(kurtosis(net, fisher=False)),')
nsx = {'np': np, 'pd': pd, 'math': math}; exec(at('homework-3', 'items[6].widget.prelude'), nsx); exec(srcx, nsx)
o5, o10, o20 = nsx['full_study'](11, 5), nh['full_study'](11, 10), nh['full_study'](11, 20)
check('homework-3 write-up facts: net Sharpes 0.76, 0.71, 0.59; skew -0.17, kurtosis 8.56; effective n 28', says('homework-3', 'items[7].widget.prompt', f'{o5["net_sharpe"]:.2f}, {o10["net_sharpe"]:.2f} and {o20["net_sharpe"]:.2f}', f'skew −{-o5["_skew"]:.2f}', f'kurtosis {o5["_kurt"]:.2f}') and o5['effective_n'] == 28.0)
s11 = 0.7631 / math.sqrt(252); e2 = emax(2) / math.sqrt(270); se11 = sr_se(s11, 271, -.17, 8.56)
check('homework-3 write-up model: E[max] 0.0316, se 0.0612, DSR 0.61, PSR 0.78', says('homework-3', 'items[7].widget.model', f'{e2:.4f}', f'{se11:.4f}', f'{ND.cdf((s11 - e2) / se11):.2f}', f'only {ND.cdf(s11 / se11):.2f}'))
check('problems-3 sizes and rounding: 1.3 units, cost 3900, break-even 9 bp', near(sum(abs(b - a) for a, b in zip([0] + [round(afml(p) / .1) * .1 for p in (.67, .77, .72, .37, .42)], [round(afml(p) / .1) * .1 for p in (.67, .77, .72, .37, .42)])), at('problems-3', 'items[0].parts[1].widget.answer'), 1e-9))

# ---------------------------------------------------------------- code widgets: solutions, starters, authored mutants, byKey test lines
def widgets():
    import glob
    for fn in sorted(glob.glob(C + '*.json')):
        f = os.path.basename(fn)[:-5]
        if f == 'course': continue
        def walk(o, p, parent=None):
            if isinstance(o, dict):
                if o.get('kind') == 'code' and 'tests' in o: yield f, p, o, parent
                for k, v_ in o.items(): yield from walk(v_, p + '.' + k if p else k, o)
            elif isinstance(o, list):
                for i, v_ in enumerate(o): yield from walk(v_, f'{p}[{i}]', parent)
        yield from walk(J(f), '')
nw = 0
for f, p, w, parent in widgets():
    nw += 1
    check(f'code {f} {p}: solution passes every hidden test, starter fails one', first_fail(w, w['solution']) == 0 and first_fail(w, w['starter']) != 0)
    reached = set()
    for i, m in enumerate(w.get('mutants', [])):
        r = first_fail(w, m['source']); reached.add(r)
        check(f'code {f} {p}: authored mutant {i} ("{m.get("symptom", "")[:50]}") first fails its named test {m["test"]}', r == m['test'], f'first fails {r}')
    for key in ((parent or {}).get('feedback', {}).get('byKey', {}) or {}):
        mm = re.match(r'test-(\d+)$', key)
        if mm: check(f'code {f} {p}: byKey.{key} is reached by a wrong program that first fails test {mm.group(1)}', int(mm.group(1)) in reached)
check('46 Python code widgets found', nw == 46, str(nw))

# ---------------------------------------------------------------- wrong programs of this audit (named mistakes): each must fail a hidden test
EQUIVALENT = {('l10-costs-eat-edges', 'no guard for a losing signal'),            # bisection returns 0.0 anyway
              ('homework-1', 'profit barrier tested before the stop'),           # one close cannot touch both barriers when vol > 0
              ('homework-2', 'vol_20 over the whole column, across stock boundaries')}  # each stock's first ret_1 is NaN, so the windows never mix: same numbers
first = {}
for f, path, name, reps in M:
    if name == 'keeps the configuration with the best gross Sharpe': continue   # checked below with the case that separates it
    w = at(f, path); src = w['solution']
    for old, new in reps: src = mutate(src, old, new)
    r = first_fail(w, src); first[(f, path, name)] = r
    if (f, name) in EQUIVALENT:
        check(f'equivalent program {f} {path} ({name}) passes, as it gives the same output', r == 0)
    else:
        check(f'wrong program fails a hidden test: {f} {path}: {name}', r != 0, 'passes all hidden tests')
w = at('homework-3', 'items[6].widget'); gsrc = mutate(w['solution'], 'max(out, key=lambda k: sharpe(out[k][2]))', 'max(out, key=lambda k: sharpe(out[k][1]))')
check('wrong program fails a hidden test: homework-3 items[6].widget: keeps the configuration with the best gross Sharpe', first_fail(w, gsrc) != 0, 'passes all 12 hidden tests; full_study(4, 20) separates them (net Sharpe: boosting -0.911, logistic -0.958; gross: logistic -0.490, boosting -0.529)')
# fix pass r2 (finding 11): only leaving the purge out changes the hit rate first; a purge one day short first fails the gross Sharpe
check('l12.s3 feedback.generic "leaving out the purge changes the hit rate first": no purge first fails the hit-rate test (2); a purge one day short first fails test 4',
      says(L12, 'screens[3].feedback.generic', 'leaving out the purge changes the hit rate first') and 'a wrong purge' not in at(L12, 'screens[3].feedback.generic')
      and first[(L12, 'screens[3].widget', 'no purge: trains up to the test block')] == 2 and first[(L12, 'screens[3].widget', 'purge one day short')] == 4,
      f"no purge first fails test {first[(L12, 'screens[3].widget', 'no purge: trains up to the test block')]}; a purge one day short first fails test {first[(L12, 'screens[3].widget', 'purge one day short')]} (gross Sharpe)")
# proposed extra hidden tests (for the fixer): solution passes, starter fails, the named wrong program fails
def passes(w_, src, setup, call, expect):
    ns = {'np': np, 'pd': pd, 'math': math}
    try:
        exec(w_.get('prelude', ''), ns); exec(src, ns)
        if setup: exec(setup, ns)
        return _close(eval(call, ns), eval(expect, ns))
    except Exception:
        return False
w = at(L8, 'screens[1].widget'); t8 = ('', 'np.round(trailing_vs_centred(x10, 4)[1][2:9], 6).tolist()', '[3.5, 6.0, 9.5, 14.0, 19.5, 26.0, 33.5]')
check('proposed test l8.s1 (centred values for w = 4) separates solution, starter and the even-w slip', passes(w, w['solution'], *t8) and not passes(w, w['starter'], *t8) and not passes(w, mutate(w['solution'], 's.rolling(w, center=True).mean()', 'trailing.shift(-(w // 2))'), *t8))
w = at('homework-2', 'items[0].widget'); t2 = ('p, fu = make_universe()', "int(build_features(p, fu)['fd'].isna().sum())", '200')
check('proposed test homework-2 builder (fd NaN count over all stocks) separates solution, starter and fd across stock boundaries', passes(w, w['solution'], *t2) and not passes(w, w['starter'], *t2) and not passes(w, mutate(w['solution'], "g.transform(lambda c: pd.Series(frac_diff(c.to_numpy(), d), index=c.index))", "pd.Series(frac_diff(logc.to_numpy(), d), index=df.index)"), *t2))
w = at('homework-3', 'items[6].widget'); t3 = ('', "full_study(4, 20)['model']", "'boosting'")
check('proposed test homework-3 study (seed 4 at 20 bp) separates solution, starter and selection on gross Sharpe', passes(w, w['solution'], *t3) and not passes(w, w['starter'], *t3) and not passes(w, gsrc, *t3))

print(f'{NCHECK} checks, {len(FAILS)} failed')
sys.exit(1 if FAILS else 0)
