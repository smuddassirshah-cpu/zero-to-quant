// Round 2 auditor's own wrong programs and correct alternatives, run under the page grader (Pyodide 0.27.7).
// usage: node own-mutants.mjs <app dir> <pkgs>
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const [APP, PKGS] = process.argv.slice(2);
const { makeRunner } = await import(pathToFileURL(path.join(APP, 'tools/code-runner.mjs')).href);
const C = path.join(APP, 'content/courses/regression');
const get = (file, p) => { let v = JSON.parse(fs.readFileSync(path.join(C, file + '.json'), 'utf8')); for (const k of p) v = v[k]; return v; };
const sub = (spec, from, to) => { const src = typeof spec === 'string' ? spec : spec.solution; if (!src.includes(from)) throw new Error('pattern not in solution: ' + from); return src.replace(from, to); };

const W = [];   // [file, path, name, expectKey (null = passes), source builder]
const add = (file, p, name, expect, build) => W.push({ file, p, name, expect, build });

// l4 s8 residuals
let P = ['screens', 8, 'widget'];
add('l4-reading-residuals', P, 'W through-origin slope', 'test-1', (s) => sub(s, 'b = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean())**2)', 'b = np.sum(x * y) / np.sum(x * x)'));
add('l4-reading-residuals', P, 'W intercept left at ybar', 'test-1', (s) => sub(s, 'a = y.mean() - b * x.mean()', 'a = y.mean()'));
add('l4-reading-residuals', P, 'W fitted minus actual', 'test-1', (s) => sub(s, 'return y - (a + b * x)', 'return (a + b * x) - y'));
add('l4-reading-residuals', P, 'A returns a list (right values)', 'test-5', (s) => sub(s, 'return y - (a + b * x)', 'return (y - (a + b * x)).tolist()'));
add('l4-reading-residuals', P, 'A polyfit', null, () => 'import numpy as np\n\ndef residuals(x, y):\n    x = np.array(x, dtype=float)\n    y = np.array(y, dtype=float)\n    b, a = np.polyfit(x, y, 1)\n    return y - (a + b * x)\n');
add('l4-reading-residuals', P, 'A lstsq', null, () => 'import numpy as np\n\ndef residuals(x, y):\n    x = np.array(x, dtype=float)\n    y = np.array(y, dtype=float)\n    A = np.column_stack([np.ones(len(x)), x])\n    c = np.linalg.lstsq(A, y, rcond=None)[0]\n    return y - A @ c\n');

// l6 s9 t_test
P = ['screens', 9, 'widget'];
add('l6-is-slope-zero', P, 'W one tail', 'test-1', (s) => sub(s, 'p = 2 * stats.t.sf(abs(t), n - 2)', 'p = stats.t.sf(abs(t), n - 2)'));
add('l6-is-slope-zero', P, 'W n - 1 degrees of freedom', 'test-1', (s) => sub(s, 'n - 2)', 'n - 1)'));
add('l6-is-slope-zero', P, 'W normal tail', 'test-1', (s) => sub(s, 'p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * stats.norm.sf(abs(t))'));
add('l6-is-slope-zero', P, 'W ignores null', 'test-2', (s) => sub(s, 't = (est - null) / se', 't = est / se'));
add('l6-is-slope-zero', P, 'W no abs', 'test-4', (s) => sub(s, 'stats.t.sf(abs(t), n - 2)', 'stats.t.sf(t, n - 2)'));
add('l6-is-slope-zero', P, 'W abs on t itself', 'test-4', (s) => sub(s, 't = (est - null) / se', 't = abs(est - null) / se'));
add('l6-is-slope-zero', P, 'A 1 - cdf', null, (s) => sub(s, 'p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * (1 - stats.t.cdf(abs(t), n - 2))'));
add('l6-is-slope-zero', P, 'A cdf of -|t|', null, (s) => sub(s, 'p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * stats.t.cdf(-abs(t), df=n - 2)'));

// l7 s8 fit_line
P = ['screens', 8, 'widget'];
add('l7-summary-table', P, 'W no constant', 'test-1', (s) => sub(s, 'X = sm.add_constant(np.array(x, dtype=float))', 'X = np.array(x, dtype=float)'));
add('l7-summary-table', P, 'W y and X swapped', 'test-1', (s) => sub(s, 'sm.OLS(np.array(y, dtype=float), X)', 'sm.OLS(X, np.array(y, dtype=float))'));
add('l7-summary-table', P, 'W constant appended last', 'test-1', (s) => sub(s, 'sm.add_constant(np.array(x, dtype=float))', 'sm.add_constant(np.array(x, dtype=float), prepend=False)'));
add('l7-summary-table', P, 'A column_stack', null, (s) => sub(s, 'X = sm.add_constant(np.array(x, dtype=float))', 'X = np.column_stack([np.ones(len(x)), x])'));
add('l7-summary-table', P, 'A plain lists', null, (s) => sub(s, 'X = sm.add_constant(np.array(x, dtype=float))\n    res = sm.OLS(np.array(y, dtype=float), X).fit()', 'X = sm.add_constant(x)\n    res = sm.OLS(y, X).fit()'));

// l8 s10 alpha_beta
P = ['screens', 10, 'widget'];
add('l8-alpha-and-beta', P, 'W raw returns (no rf)', 'test-2', (s) => sub(sub(s, 'y = np.array(rs, dtype=float) - rf', 'y = np.array(rs, dtype=float)'), 'x = np.array(rm, dtype=float) - rf', 'x = np.array(rm, dtype=float)'));
add('l8-alpha-and-beta', P, 'W rf taken from the stock only', 'test-2', (s) => sub(s, 'x = np.array(rm, dtype=float) - rf', 'x = np.array(rm, dtype=float)'));
add('l8-alpha-and-beta', P, 'W rf taken from the market only', 'test-2', (s) => sub(s, 'y = np.array(rs, dtype=float) - rf', 'y = np.array(rs, dtype=float)'));
add('l8-alpha-and-beta', P, 'W slope and intercept swapped', 'test-1', (s) => sub(s, 'a, b = np.linalg.solve(A.T @ A, A.T @ y)', 'b, a = np.linalg.solve(A.T @ A, A.T @ y)'));
add('l8-alpha-and-beta', P, 'A lstsq', null, (s) => sub(s, 'a, b = np.linalg.solve(A.T @ A, A.T @ y)', 'a, b = np.linalg.lstsq(A, y, rcond=None)[0]'));
add('l8-alpha-and-beta', P, 'A polyfit', null, (s) => sub(s, 'a, b = np.linalg.solve(A.T @ A, A.T @ y)', 'b, a = np.polyfit(x, y, 1)'));
add('l8-alpha-and-beta', P, 'A covariance over variance', null, (s) => sub(s, 'a, b = np.linalg.solve(A.T @ A, A.T @ y)', 'b = np.cov(x, y)[0, 1] / np.var(x, ddof=1); a = y.mean() - b * x.mean()'));

// l9 s4 fit
P = ['screens', 4, 'widget'];
add('l9-several-predictors', P, 'W X^T y alone', 'test-1', (s) => sub(s, 'beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = X.T @ y'));
add('l9-several-predictors', P, 'W reversed coefficients', 'test-1', (s) => sub(s, 'beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.solve(X.T @ X, X.T @ y)[::-1]'));
add('l9-several-predictors', P, 'W arguments swapped in solve', 'test-1', (s) => sub(s, 'np.linalg.solve(X.T @ X, X.T @ y)', 'np.linalg.solve(X.T @ y, X.T @ X)'));
add('l9-several-predictors', P, 'A inverse', null, (s) => sub(s, 'beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.inv(X.T @ X) @ X.T @ y'));
add('l9-several-predictors', P, 'A lstsq', null, (s) => sub(s, 'beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.lstsq(X, y, rcond=None)[0]'));
add('l9-several-predictors', P, 'A pinv', null, (s) => sub(s, 'beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.pinv(X) @ y'));

// l10 s10 vifs
P = ['screens', 10, 'widget'];
add('l10-collinearity', P, 'W SST about 0', 'test-1', (s) => sub(s, 'r2 = 1 - (resid @ resid) / (dev @ dev)', 'r2 = 1 - (resid @ resid) / (target @ target)'));
add('l10-collinearity', P, 'W returns R squared', 'test-1', (s) => sub(s, 'out.append(1 / (1 - r2))', 'out.append(r2)'));
add('l10-collinearity', P, 'W returns the SE factor', 'test-1', (s) => sub(s, 'out.append(1 / (1 - r2))', 'out.append((1 / (1 - r2)) ** 0.5)'));
add('l10-collinearity', P, 'W 1/R^2', 'test-1', (s) => sub(s, 'out.append(1 / (1 - r2))', 'out.append(1 / r2)'));
add('l10-collinearity', P, 'W residual without the intercept', 'test-1', (s) => sub(s, 'resid = target - A @ coef', 'resid = target - others @ coef[1:]'));
add('l10-collinearity', P, 'A fitted minus target (same squares)', null, (s) => sub(s, 'resid = target - A @ coef', 'resid = A @ coef - target'));
add('l10-collinearity', P, 'A SST over SSE', null, (s) => sub(s, 'out.append(1 / (1 - r2))', 'out.append(float((dev @ dev) / (resid @ resid)))'));

// l11 s4 slope_ses
P = ['screens', 4, 'widget'];
add('l11-assumptions-fail', P, 'W HC3 for HC1', 'test-1', (s) => sub(s, 'cov_type="HC1"', 'cov_type="HC3"'));
add('l11-assumptions-fail', P, 'W HAC with 4 lags', 'test-1', (s) => sub(s, '"maxlags": 5', '"maxlags": 4'));
add('l11-assumptions-fail', P, 'W HAC with the small-sample correction', 'test-1', (s) => sub(s, '{"maxlags": 5}', '{"maxlags": 5, "use_correction": True}'));
add('l11-assumptions-fail', P, 'W HC1 and HAC swapped', 'test-1', (s) => sub(s, 'return [usual.bse[1], hc1.bse[1], hac.bse[1]]', 'return [usual.bse[1], hac.bse[1], hc1.bse[1]]'));
add('l11-assumptions-fail', P, 'A get_robustcov_results', null, (s) => sub(sub(s, 'hc1 = sm.OLS(y, X).fit(cov_type="HC1")', 'hc1 = usual.get_robustcov_results(cov_type="HC1")'), 'hac = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": 5})', 'hac = usual.get_robustcov_results(cov_type="HAC", maxlags=5)'));
add('l11-assumptions-fail', P, 'A HC1_se attribute', null, (s) => sub(s, 'return [usual.bse[1], hc1.bse[1], hac.bse[1]]', 'return [usual.bse[1], usual.HC1_se[1], hac.bse[1]]'));

// l12 s2 beta_and_s2
P = ['screens', 2, 'widget'];
add('l12-matching-statsmodels', P, 'W divide by n', 'test-1', (s) => sub(s, '/ (n - k - 1)', '/ n'));
add('l12-matching-statsmodels', P, 'W divide by n - 1', 'test-1', (s) => sub(s, '/ (n - k - 1)', '/ (n - 1)'));
add('l12-matching-statsmodels', P, 'W divide by n - k', 'test-1', (s) => sub(s, '/ (n - k - 1)', '/ (n - k)'));
add('l12-matching-statsmodels', P, 'A columns of X', null, (s) => sub(s, 's2 = (resid @ resid) / (n - k - 1)', 's2 = float(np.sum(resid ** 2)) / (n - X.shape[1])'));

// l12 s9 ols_summary
P = ['screens', 9, 'widget'];
add('l12-matching-statsmodels', P, 'W one-sided p', 'test-5', (s) => sub(s, 'p = 2 * stats.t.sf(np.abs(t), df)', 'p = stats.t.sf(np.abs(t), df)'));
add('l12-matching-statsmodels', P, 'W p with n - 1 degrees of freedom', 'test-5', (s) => sub(s, 'p = 2 * stats.t.sf(np.abs(t), df)', 'p = 2 * stats.t.sf(np.abs(t), n - 1)'));
add('l12-matching-statsmodels', P, 'W bse without the root', 'test-3', (s) => sub(s, 'bse = np.sqrt(s2 * np.diag(XtX_inv))', 'bse = s2 * np.diag(XtX_inv)'));
add('l12-matching-statsmodels', P, 'W adjusted R2 with n on top', 'test-7', (s) => sub(s, '(n - 1) / df', 'n / df'));
add('l12-matching-statsmodels', P, 'W F with SST on top', 'test-8', (s) => sub(s, 'F = ((sst - sse) / k) / (sse / df)', 'F = (sst / k) / (sse / df)'));
add('l12-matching-statsmodels', P, 'W F p-value with n - 1', 'test-9', (s) => sub(s, 'F_p = stats.f.sf(F, k, df)', 'F_p = stats.f.sf(F, k, n - 1)'));
add('l12-matching-statsmodels', P, 'W F p-value as a two-sided tail', 'test-9', (s) => sub(s, 'F_p = stats.f.sf(F, k, df)', 'F_p = 2 * stats.f.sf(F, k, df)'));
add('l12-matching-statsmodels', P, 'W R2 as SSE over SST', 'test-6', (s) => sub(s, 'r2 = 1 - sse / sst', 'r2 = sse / sst'));
add('l12-matching-statsmodels', P, 'A cdf forms', null, (s) => sub(sub(s, 'p = 2 * stats.t.sf(np.abs(t), df)', 'p = 2 * (1 - stats.t.cdf(np.abs(t), df))'), 'F_p = stats.f.sf(F, k, df)', 'F_p = 1 - stats.f.cdf(F, k, df)'));
add('l12-matching-statsmodels', P, 'A F from R2', null, (s) => sub(s, 'F = ((sst - sse) / k) / (sse / df)', 'F = (r2 / k) / ((1 - r2) / df)'));
add('l12-matching-statsmodels', P, 'starter as given', 'test-3', (s) => s.starter_marker);

// homework-1 i5 fit_line
P = ['items', 5, 'widget'];
add('homework-1', P, 'W no check for equal x', 'test-7', (s) => sub(s, "    if sxx == 0:\n        raise ValueError('every x is the same')\n", ''));
add('homework-1', P, 'W through-origin slope', 'test-1', (s) => sub(s, 'b = sxy / sxx', 'b = sum(xi * yi for xi, yi in zip(x, y)) / sum(xi * xi for xi in x)'));
add('homework-1', P, 'W returns r, not R squared', 'test-1', (s) => sub(s, 'return a, b, 1 - sse / syy', 'return a, b, sxy / (sxx * syy) ** 0.5'));
add('homework-1', P, 'W order (b, a, r2)', 'test-1', (s) => sub(s, 'return a, b, 1 - sse / syy', 'return b, a, 1 - sse / syy'));
add('homework-1', P, 'A r squared from the sums', null, (s) => sub(s, 'return a, b, 1 - sse / syy', 'return a, b, sxy ** 2 / (sxx * syy)'));
add('homework-1', P, 'A set-based check, list returned', null, (s) => sub(sub(s, 'if sxx == 0:', 'if len(set(x)) == 1:'), 'return a, b, 1 - sse / syy', 'return [a, b, 1 - sse / syy]'));
add('homework-1', P, 'A numpy inside', null, () => 'import numpy as np\n\ndef fit_line(x, y):\n    x = np.asarray(x, float); y = np.asarray(y, float)\n    if np.ptp(x) == 0:\n        raise ValueError("no spread in x")\n    b, a = np.polyfit(x, y, 1)\n    r2 = np.corrcoef(x, y)[0, 1] ** 2\n    return float(a), float(b), float(r2)\n');

// homework-2 i4 alpha_beta_se
P = ['items', 4, 'widget'];
add('homework-2', P, 'W n - 1', 'test-1', (s) => sub(s, 's2 = (e @ e) / (n - 2)', 's2 = (e @ e) / (n - 1)'));
add('homework-2', P, 'W no root', 'test-1', (s) => sub(s, 'se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))', 'se = np.diag(s2 * np.linalg.inv(A.T @ A))'));
add('homework-2', P, 'W s, not s squared', 'test-1', (s) => sub(s, 'se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))', 'se = np.sqrt(np.diag(np.sqrt(s2) * np.linalg.inv(A.T @ A)))'));
add('homework-2', P, 'A closed forms', null, (s) => sub(s, 'se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))', 'sxx = np.sum((x - x.mean()) ** 2); se = [np.sqrt(s2 * (1 / n + x.mean() ** 2 / sxx)), np.sqrt(s2 / sxx)]'));

// homework-2 i8 slope_check
P = ['items', 8, 'widget'];
add('homework-2', P, 'W one-sided reject', 'test-1', (s) => sub(s, "'reject': bool(abs(t) > tcrit)", "'reject': bool(t < -stats.t.ppf(level, n - 2))"));
add('homework-2', P, 'W interval centred on beta0', 'test-1', (s) => sub(s, "'ci': [float(b - tcrit * se), float(b + tcrit * se)]", "'ci': [float(beta0 - tcrit * se), float(beta0 + tcrit * se)]"));
add('homework-2', P, 'W relies on solve to refuse equal x (no explicit check)', 'test-11', (s) => sub(s, 'if n < 3 or np.all(x == x[0]):', 'if n < 3:'));
add('homework-2', P, 'A reject from the p-value', null, (s) => sub(s, "'reject': bool(abs(t) > tcrit)", "'reject': bool(2 * stats.t.sf(abs(t), n - 2) < 1 - level)"));
add('homework-2', P, 'A numpy types returned (arrays, np.float64, np.bool_)', null, (s) => sub(s, "return {'coef': [float(coef[0]), float(b)], 'resid': resid.tolist(),\n            'r2': float(r2), 'se': float(se),\n            'ci': [float(b - tcrit * se), float(b + tcrit * se)],\n            't': float(t), 'reject': bool(abs(t) > tcrit)}", "return {'coef': coef, 'resid': resid, 'r2': r2, 'se': se, 'ci': np.array([b - tcrit * se, b + tcrit * se]), 't': t, 'reject': abs(t) > tcrit}"));
add('homework-2', P, 'A set-based refusal, lstsq', null, (s) => sub(sub(s, 'if n < 3 or np.all(x == x[0]):', 'if n < 3 or len(set(x.tolist())) < 2:'), 'coef = np.linalg.solve(X.T @ X, X.T @ y)', 'coef = np.linalg.lstsq(X, y, rcond=None)[0]'));
add('homework-2', P, 'A pure Python sums with scipy t', null, () => `from scipy import stats

def slope_check(x, y, beta0=0.0, level=0.95):
    n = len(x)
    if n < 3 or max(x) == min(x):
        raise ValueError('need three points and some spread in x')
    xb = sum(x) / n; yb = sum(y) / n
    sxx = sum((u - xb) ** 2 for u in x); sxy = sum((u - xb) * (v - yb) for u, v in zip(x, y)); syy = sum((v - yb) ** 2 for v in y)
    b = sxy / sxx; a = yb - b * xb
    resid = [v - a - b * u for u, v in zip(x, y)]
    sse = sum(e * e for e in resid)
    se = (sse / (n - 2) / sxx) ** 0.5
    tc = stats.t.ppf((1 + level) / 2, n - 2)
    t = (b - beta0) / se
    return {'coef': [a, b], 'resid': resid, 'r2': 1 - sse / syy, 'se': se, 'ci': [b - tc * se, b + tc * se], 't': t, 'reject': abs(t) > tc}
`);

// homework-3 i3 hc1_se
P = ['items', 3, 'widget'];
add('homework-3', P, 'W factor n/(n - k)', 'test-1', (s) => sub(s, 'n / (n - k - 1)', 'n / (n - k)'));
add('homework-3', P, 'W absolute residuals in the meat', 'test-1', (s) => sub(s, 'meat = (X * e[:, None] ** 2).T @ X', 'meat = (X * np.abs(e)[:, None]).T @ X'));
add('homework-3', P, 'W usual errors returned', 'test-1', (s) => sub(s, 'V = bread @ meat @ bread * n / (n - k - 1)', 'V = bread * (e @ e) / (n - k - 1)'));
add('homework-3', P, 'A diag form', null, (s) => sub(s, 'meat = (X * e[:, None] ** 2).T @ X', 'meat = X.T @ np.diag(e ** 2) @ X'));
add('homework-3', P, 'A loop of outer products', null, (s) => sub(s, 'meat = (X * e[:, None] ** 2).T @ X', 'meat = sum(ei ** 2 * np.outer(xi, xi) for xi, ei in zip(X, e))'));

const runner = makeRunner({ pkgs: PKGS, root: APP, jobs: 1 });
let bad = 0;
for (const w of W) {
  const spec = get(w.file, w.p);
  let src;
  try { src = w.name === 'starter as given' ? spec.starter : w.build(spec); } catch (e) { console.log(`SETUP  ${w.file} ${w.name}: ${e.message}`); bad++; continue; }
  const r = await runner.grade(spec, src, 'tests');
  const key = r.ok ? null : r.key;
  const row = r.ok ? '' : (r.error ? String(r.error).split('\n').slice(-1)[0] : (r.rows.find((x) => !x.ok) || {}).error || 'value differs');
  const ok = key === w.expect;
  if (!ok) bad++;
  console.log(`${ok ? 'as expected' : 'DIFFERS    '}  ${w.file} ${w.p.join('.')}  ${w.name}: first fails ${key || 'nothing (passes)'}${ok ? '' : ' (expected ' + (w.expect || 'pass') + ')'}${row ? '  [' + String(row).split('\n').slice(-1)[0].slice(0, 90) + ']' : ''}`);
}
await runner.close();
console.log(`${W.length} programs, ${bad} differ from the auditor's expectation`);
