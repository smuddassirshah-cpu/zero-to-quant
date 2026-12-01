// Concept audit, regression levels 1 to 3 (audit session 14, round 1): code widgets under the page grader.
// Runs the auditor's own wrong programs (one per mistake a feedback line names) and correct alternatives through tools/code-runner.mjs
// (the page's harness, Pyodide 0.27.7), prints the feedback key each one gets, then checks the two test fixes proposed in findings 15 and 16.
// usage, from app/: node ../docs/reports/audit-regression-1-3-mutants.mjs . <pkgs>
// A line "DIFFERS" is a program whose key is not the one its feedback line needs: see findings 14 to 16 of docs/reviews/audit-regression-1-3.md.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const APP = path.resolve(process.argv[2]), PKGS = path.resolve(process.argv[3]);
const { makeRunner } = await import(pathToFileURL(path.join(APP, 'tools', 'code-runner.mjs')).href);
const runner = makeRunner({ pkgs: PKGS, root: APP, jobs: 1 });
const load = (f) => JSON.parse(fs.readFileSync(path.join(APP, 'content', 'courses', 'regression', f + '.json'), 'utf8'));
const at = (f, loc) => { const d = load(f); const [k, i] = [loc[0], +loc.slice(1)]; return (k === 's' ? d.screens[i] : d.items[i]); };
const rep = (s, pairs) => { let out = s; for (const [a, b] of pairs) { if (!out.includes(a)) throw new Error('edit target missing: ' + a); out = out.replace(a, b); } return out; };
// [file, loc, name, expected ('pass' | 'test-N' | '?'), edits on the solution OR {source}]
const M = [];
const add = (f, loc, name, exp, edits) => M.push({ f, loc, name, exp, edits });

// l4 s8 residuals
add('l4-reading-residuals', 's8', 'starter', '?', 'starter');
add('l4-reading-residuals', 's8', 'syntax error (load failure)', 'error', { source: 'def residuals(x, y:\n    return 1\n' });
add('l4-reading-residuals', 's8', 'flipped: fitted minus actual', 'test-1', [['return y - (a + b * x)', 'return (a + b * x) - y']]);
add('l4-reading-residuals', 's8', 'slope through the origin', 'test-1', [['b = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean())**2)', 'b = np.sum(x * y) / np.sum(x**2)']]);
add('l4-reading-residuals', 's8', 'np.cov (n-1) over np.var (n)', 'test-1', [['b = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean())**2)', 'b = np.cov(x, y)[0, 1] / np.var(x)']]);
add('l4-reading-residuals', 's8', 'ALT np.polyfit', 'pass', [['b = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean())**2)', 'b = np.polyfit(x, y, 1)[0]']]);
add('l4-reading-residuals', 's8', 'ALT r*sy/sx', 'pass', [['b = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean())**2)', 'b = np.corrcoef(x, y)[0, 1] * y.std() / x.std()']]);
add('l4-reading-residuals', 's8', 'ALT lstsq', 'pass', { source: 'import numpy as np\n\ndef residuals(x, y):\n    x = np.array(x, dtype=float)\n    y = np.array(y, dtype=float)\n    A = np.column_stack([np.ones(len(x)), x])\n    c = np.linalg.lstsq(A, y, rcond=None)[0]\n    return y - A @ c\n' });

// l6 s9 t_test
const L6 = ['l6-is-slope-zero', 's9'];
add(...L6, 'starter', '?', 'starter');
add(...L6, 'one-sided p', 'test-1', [['p = 2 * stats.t.sf(abs(t), n - 2)', 'p = stats.t.sf(abs(t), n - 2)']]);
add(...L6, 'n - 1 degrees of freedom', 'test-1', [['p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * stats.t.sf(abs(t), n - 1)']]);
add(...L6, 'normal tail', 'test-1', [['p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * stats.norm.sf(abs(t))']]);
add(...L6, 'ignores null', 'test-2', [['t = (est - null) / se', 't = est / se']]);
add(...L6, 'no abs', 'test-4', [['p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * stats.t.sf(t, n - 2)']]);
add(...L6, 'ALT 2*(1-cdf)', 'pass', [['p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * (1 - stats.t.cdf(abs(t), n - 2))']]);
add(...L6, 'ALT 2*cdf(-|t|)', 'pass', [['p = 2 * stats.t.sf(abs(t), n - 2)', 'p = 2 * stats.t.cdf(-abs(t), n - 2)']]);

// l7 s8 fit_line (statsmodels)
const L7 = ['l7-summary-table', 's8'];
add(...L7, 'starter', '?', 'starter');
add(...L7, 'no constant', 'test-1', [['X = sm.add_constant(np.array(x, dtype=float))', 'X = np.array(x, dtype=float)']]);
add(...L7, 'constant appended last', 'test-1', [['X = sm.add_constant(np.array(x, dtype=float))', 'X = sm.add_constant(np.array(x, dtype=float), prepend=False)']]);
add(...L7, 'ALT column_stack ones', 'pass', [['X = sm.add_constant(np.array(x, dtype=float))', 'X = np.column_stack([np.ones(len(x)), np.array(x, dtype=float)])']]);
add(...L7, 'robust errors HC1', 'test-1', [['.fit()', '.fit(cov_type="HC1")']]);

// l8 s10 alpha_beta
const L8 = ['l8-alpha-and-beta', 's10'];
add(...L8, 'starter', '?', 'starter');
add(...L8, 'raw returns (rf not subtracted)', 'test-2', [['y = np.array(rs, dtype=float) - rf', 'y = np.array(rs, dtype=float)'], ['x = np.array(rm, dtype=float) - rf', 'x = np.array(rm, dtype=float)']]);
add(...L8, 'rf subtracted from the stock only', 'test-2', [['x = np.array(rm, dtype=float) - rf', 'x = np.array(rm, dtype=float)']]);
add(...L8, 'ALT polyfit', 'pass', [['a, b = np.linalg.solve(A.T @ A, A.T @ y)', 'b, a = np.polyfit(x, y, 1)']]);
add(...L8, 'ALT lstsq', 'pass', [['a, b = np.linalg.solve(A.T @ A, A.T @ y)', 'a, b = np.linalg.lstsq(A, y, rcond=None)[0]']]);
add(...L8, 'ALT cov over var', 'pass', [['a, b = np.linalg.solve(A.T @ A, A.T @ y)', 'b = np.cov(x, y)[0, 1] / np.var(x, ddof=1); a = y.mean() - b * x.mean()']]);

// l9 s4 fit
const L9 = ['l9-several-predictors', 's4'];
add(...L9, 'starter', '?', 'starter');
add(...L9, 'X @ X.T (the mistake test-1 names)', 'test-1', [['beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.solve(X @ X.T, X.T @ y)']]);
add(...L9, '* instead of @ (the mistake the error line names)', 'error', [['beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.solve(X.T * X, X.T * y)']]);
add(...L9, 'ALT inverse', 'pass', [['beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.inv(X.T @ X) @ X.T @ y']]);
add(...L9, 'ALT lstsq', 'pass', [['beta = np.linalg.solve(X.T @ X, X.T @ y)', 'beta = np.linalg.lstsq(X, y, rcond=None)[0]']]);

// l10 s10 vifs
const L10 = ['l10-collinearity', 's10'];
add(...L10, 'starter', '?', 'starter');
add(...L10, 'residual without A @ coef (the mistake test-1 names): uses others only', 'test-1', [['resid = target - A @ coef', 'resid = target - others @ coef[1:]']]);
add(...L10, 'returns R squared', 'test-1', [['out.append(1 / (1 - r2))', 'out.append(r2)']]);
add(...L10, 'returns the SE factor', 'test-1', [['out.append(1 / (1 - r2))', 'out.append((1 / (1 - r2)) ** 0.5)']]);
add(...L10, 'uncentred total', 'test-1', [['r2 = 1 - (resid @ resid) / (dev @ dev)', 'r2 = 1 - (resid @ resid) / (target @ target)']]);
add(...L10, 'ALT squared correlation of target and fit', 'pass', [['r2 = 1 - (resid @ resid) / (dev @ dev)', 'r2 = np.corrcoef(target, A @ coef)[0, 1] ** 2']]);
add(...L10, 'ALT diagonal of the inverse correlation matrix', 'pass', { source: 'import numpy as np\n\ndef vifs(cols):\n    X = np.column_stack(cols).astype(float)\n    return list(np.diag(np.linalg.inv(np.corrcoef(X.T))))\n' });

// l11 s4 slope_ses
const L11 = ['l11-assumptions-fail', 's4'];
add(...L11, 'starter', '?', 'starter');
add(...L11, 'HC0 for HC1', 'test-1', [['cov_type="HC1"', 'cov_type="HC0"']]);
add(...L11, 'HC3 for HC1', 'test-1', [['cov_type="HC1"', 'cov_type="HC3"']]);
add(...L11, 'maxlags 4', 'test-1', [['{"maxlags": 5}', '{"maxlags": 4}']]);
add(...L11, 'HAC with small-sample correction', 'test-1', [['{"maxlags": 5}', '{"maxlags": 5, "use_correction": True}']]);
add(...L11, 'cov_kwds not a dictionary (the mistake the error line names)', 'error', [['cov_kwds={"maxlags": 5}', 'cov_kwds=5']]);
add(...L11, 'ALT get_robustcov_results', 'pass', [['hc1 = sm.OLS(y, X).fit(cov_type="HC1")', 'hc1 = usual.get_robustcov_results(cov_type="HC1")'], ['hac = sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": 5})', 'hac = usual.get_robustcov_results(cov_type="HAC", maxlags=5)']]);

// l12 s2 beta_and_s2
const L12a = ['l12-matching-statsmodels', 's2'];
add(...L12a, 'starter', '?', 'starter');
add(...L12a, 'divide by n', 'test-1', [['/ (n - k - 1)', '/ n']]);
add(...L12a, 'divide by n - 1', 'test-1', [['/ (n - k - 1)', '/ (n - 1)']]);
add(...L12a, 'divide by n - k', 'test-1', [['/ (n - k - 1)', '/ (n - k)']]);
add(...L12a, 'ALT n - X.shape[1]', 'pass', [['/ (n - k - 1)', '/ (n - X.shape[1])']]);
// l12 s9 ols_summary
const L12b = ['l12-matching-statsmodels', 's9'];
add(...L12b, 'starter', '?', 'starter');
add(...L12b, 'normal p-values (test-5 line)', 'test-5', [['p = 2 * stats.t.sf(np.abs(t), df)', 'p = 2 * stats.norm.sf(np.abs(t))']]);
add(...L12b, 'one tail (test-5 line)', 'test-5', [['p = 2 * stats.t.sf(np.abs(t), df)', 'p = stats.t.sf(np.abs(t), df)']]);
add(...L12b, 'no abs in the p-value', 'test-5', [['p = 2 * stats.t.sf(np.abs(t), df)', 'p = 2 * stats.t.sf(t, df)']]);
add(...L12b, 'F p-value with df swapped (test-9 line)', 'test-9', [['F_p = stats.f.sf(F, k, df)', 'F_p = stats.f.sf(F, df, k)']]);
add(...L12b, 'F p-value with n - k', 'test-9', [['F_p = stats.f.sf(F, k, df)', 'F_p = stats.f.sf(F, k, n - k)']]);
add(...L12b, 'F p-value from chi-squared', 'test-9', [['F_p = stats.f.sf(F, k, df)', 'F_p = stats.chi2.sf(k * F, k)']]);
add(...L12b, 'changed beta (test-1 line)', 'test-1', [['beta = XtX_inv @ X.T @ y', 'beta = XtX_inv @ X.T @ y * 1.01']]);
add(...L12b, 'bse without s2', 'test-3', [['bse = np.sqrt(s2 * np.diag(XtX_inv))', 'bse = np.sqrt(np.diag(XtX_inv))']]);
add(...L12b, 'adjusted R2 with n on top', 'test-7', [['r2_adj = 1 - (1 - r2) * (n - 1) / df', 'r2_adj = 1 - (1 - r2) * n / df']]);
add(...L12b, 'F without degrees of freedom', 'test-8', [['F = ((sst - sse) / k) / (sse / df)', 'F = (sst - sse) / sse']]);
add(...L12b, 'ALT F from R2, 1 - cdf', 'pass', [['F = ((sst - sse) / k) / (sse / df)', 'F = (r2 / k) / ((1 - r2) / df)'], ['F_p = stats.f.sf(F, k, df)', 'F_p = 1 - stats.f.cdf(F, k, df)']]);

// homework-1 i5 fit_line (pure Python)
const H1 = ['homework-1', 'i5'];
add(...H1, 'starter', '?', 'starter');
add(...H1, 'no check for a column of points (test-7 line)', 'test-7', [["    if sxx == 0:\n        raise ValueError('every x is the same')\n", '']]);
add(...H1, 'returns r, not r squared', 'test-1', [['return a, b, 1 - sse / syy', 'return a, b, (1 - sse / syy) ** 0.5']]);
add(...H1, 'raises ZeroDivisionError-derived ArithmeticError', 'test-7', [["raise ValueError('every x is the same')", "raise ArithmeticError('every x is the same')"]]);
add(...H1, 'ALT r2 = sxy^2/(sxx syy), len(set(x)) check', 'pass', [['if sxx == 0:', 'if len(set(x)) == 1:'], ['return a, b, 1 - sse / syy', 'return a, b, sxy * sxy / (sxx * syy)']]);
add(...H1, 'ALT returns a list', 'pass', [['return a, b, 1 - sse / syy', 'return [a, b, 1 - sse / syy]']]);

// homework-2 i4 alpha_beta_se
const H2a = ['homework-2', 'i4'];
add(...H2a, 'starter', '?', 'starter');
add(...H2a, 'divide by n', 'test-1', [['s2 = (e @ e) / (n - 2)', 's2 = (e @ e) / n']]);
add(...H2a, 'no square root', 'test-1', [['se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))', 'se = np.diag(s2 * np.linalg.inv(A.T @ A))']]);
add(...H2a, 'ALT closed forms', 'pass', [['se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))', 'sxx = np.sum((x - x.mean()) ** 2); se = [np.sqrt(s2 * (1 / n + x.mean() ** 2 / sxx)), np.sqrt(s2 / sxx)]']]);

// homework-2 i8 slope_check: one mutant per byKey line
const H2 = ['homework-2', 'i8'];
add(...H2, 'starter', '?', 'starter');
add(...H2, 'test-2 line: level ignored (always 95%)', 'test-2', [['tcrit = stats.t.ppf((1 + level) / 2, n - 2)', 'tcrit = stats.t.ppf(0.975, n - 2)']]);
add(...H2, 'test-2 line: quantile at level, not (1 + level)/2', 'test-2', [['tcrit = stats.t.ppf((1 + level) / 2, n - 2)', 'tcrit = stats.t.ppf(level, n - 2)']]);
add(...H2, 'test-3 line: no column of ones', 'test-3', [['X = np.column_stack([np.ones(n), x])\n    coef = np.linalg.solve(X.T @ X, X.T @ y)\n    resid = y - X @ coef', 'bb = (x @ y) / (x @ x)\n    coef = np.array([0.0, bb])\n    resid = y - bb * x']]);
add(...H2, 'test-4 line: R2 about 0', 'test-4', [['r2 = 1 - sse / np.sum((y - y.mean()) ** 2)', 'r2 = 1 - sse / np.sum(y ** 2)']]);
add(...H2, 'test-5 line: SSE over n', 'test-5', [['se = np.sqrt(sse / (n - 2) / np.sum((x - x.mean()) ** 2))', 'se = np.sqrt(sse / n / np.sum((x - x.mean()) ** 2))']]);
add(...H2, 'test-5 line: Sxx not centred', 'test-5', [['se = np.sqrt(sse / (n - 2) / np.sum((x - x.mean()) ** 2))', 'se = np.sqrt(sse / (n - 2) / np.sum(x ** 2))']]);
add(...H2, 'test-6 line: t against 0', 'test-6', [['t = (b - beta0) / se', 't = b / se']]);
add(...H2, 'test-8 line: normal critical value', 'test-8', [['tcrit = stats.t.ppf((1 + level) / 2, n - 2)', 'tcrit = stats.norm.ppf((1 + level) / 2)']]);
add(...H2, 'test-8 line: n - 1 degrees of freedom (4.30 on three points)', 'test-8', [['tcrit = stats.t.ppf((1 + level) / 2, n - 2)', 'tcrit = stats.t.ppf((1 + level) / 2, n - 1)']]);
add(...H2, 'test-9 line: fitted minus observed', 'test-9', [['resid = y - X @ coef', 'resid = X @ coef - y'], ["'resid': resid.tolist()", "'resid': resid.tolist()"]]);
add(...H2, 'test-11 line: no check for equal x', 'test-11', [['if n < 3 or np.all(x == x[0]):', 'if n < 3:']]);
add(...H2, 'test-12 line: no check for n < 3', 'test-12', [['if n < 3 or np.all(x == x[0]):', 'if np.all(x == x[0]):']]);
add(...H2, 'ALT reject from the p-value, polyfit', 'pass', [["'reject': bool(abs(t) > tcrit)", "'reject': bool(2 * stats.t.sf(abs(t), n - 2) < 1 - level)"]]);
add(...H2, 'ALT numpy scalars and array returned (np.float64, np.bool_, ndarray)', 'pass', [["return {'coef': [float(coef[0]), float(b)], 'resid': resid.tolist(),\n            'r2': float(r2), 'se': float(se),\n            'ci': [float(b - tcrit * se), float(b + tcrit * se)],\n            't': float(t), 'reject': bool(abs(t) > tcrit)}", "return {'coef': [coef[0], b], 'resid': resid, 'r2': r2, 'se': se, 'ci': [b - tcrit * se, b + tcrit * se], 't': t, 'reject': abs(t) > tcrit}"]]);
add(...H2, 'ALT tuples for coef and ci', 'pass', [["'coef': [float(coef[0]), float(b)]", "'coef': (float(coef[0]), float(b))"], ["'ci': [float(b - tcrit * se), float(b + tcrit * se)]", "'ci': (float(b - tcrit * se), float(b + tcrit * se))"]]);

// homework-3 i3 hc1_se
const H3 = ['homework-3', 'i3'];
add(...H3, 'starter', '?', 'starter');
add(...H3, 'HC0: no n/(n-k-1) factor', 'test-1', [['V = bread @ meat @ bread * n / (n - k - 1)', 'V = bread @ meat @ bread']]);
add(...H3, 'factor n/(n-k)', 'test-1', [['V = bread @ meat @ bread * n / (n - k - 1)', 'V = bread @ meat @ bread * n / (n - k)']]);
add(...H3, 'meat with e, not e squared', 'test-1', [['meat = (X * e[:, None] ** 2).T @ X', 'meat = (X * np.abs(e[:, None])).T @ X']]);
add(...H3, 'ALT X.T diag(e^2) X', 'pass', [['meat = (X * e[:, None] ** 2).T @ X', 'meat = X.T @ np.diag(e ** 2) @ X']]);
add(...H3, 'ALT loop of outer products', 'pass', [['meat = (X * e[:, None] ** 2).T @ X', 'meat = sum(ei ** 2 * np.outer(xi, xi) for xi, ei in zip(X, e))']]);

let lastSpec = null, lastKey = '';
for (const m of M) {
  const scr = at(m.f, m.loc), spec = scr.widget;
  let src;
  try { src = m.edits === 'starter' ? spec.starter : m.edits.source ? m.edits.source : rep(spec.solution, m.edits); } catch (e) { console.log(`${m.f} ${m.loc} | ${m.name} | EDIT-ERROR ${e.message}`); continue; }
  const r = await runner.grade(spec, src, 'tests');
  const got = r.ok ? 'pass' : r.key;
  const byKey = (scr.feedback && scr.feedback.byKey) || {};
  const line = r.ok ? '' : (byKey[got] ? 'own line' : 'generic line');
  const firstErr = !r.ok && r.rows ? (r.rows.find((x) => !x.ok) || {}) : {};
  const why = r.error ? String(r.error).split('\n').slice(-1)[0].slice(0, 90) : String(firstErr.error || firstErr.got || '').split('\n').slice(-1)[0].slice(0, 90);
  console.log(`${m.f} ${m.loc} | ${m.name} | expected ${m.exp} | got ${got} | ${got === m.exp || m.exp === '?' ? 'as expected' : 'DIFFERS'} | ${line} | ${why}`);
}

console.log('--- proposed fixes: homework-2 i8 with tests reordered (finding 15), l12 s9 with a fourteenth test (finding 16)');
const d = JSON.parse(fs.readFileSync(path.join(APP, 'content/courses/regression/homework-2.json'), 'utf8'));
const spec = JSON.parse(JSON.stringify(d.items[8].widget));
const order = [3, 4, 5, 9, 8, 6, 7, 2, 10, 11, 12, 1];
spec.tests = order.map((k) => d.items[8].widget.tests[k - 1]);
const sol = spec.solution;
const muts = [
  ['solution', []],
  ['no column of ones -> want 1', [['X = np.column_stack([np.ones(n), x])\n    coef = np.linalg.solve(X.T @ X, X.T @ y)\n    resid = y - X @ coef', 'bb = (x @ y) / (x @ x)\n    coef = np.array([0.0, bb])\n    resid = y - bb * x']]],
  ['R2 about 0 -> want 2', [['r2 = 1 - sse / np.sum((y - y.mean()) ** 2)', 'r2 = 1 - sse / np.sum(y ** 2)']]],
  ['SSE over n -> want 3', [['sse / (n - 2) /', 'sse / n /']]],
  ['Sxx not centred -> want 3', [['np.sum((x - x.mean()) ** 2))', 'np.sum(x ** 2))']]],
  ['fitted minus observed -> want 4', [['resid = y - X @ coef', 'resid = X @ coef - y']]],
  ['normal critical value -> want 5', [['stats.t.ppf((1 + level) / 2, n - 2)', 'stats.norm.ppf((1 + level) / 2)']]],
  ['n - 1 df -> want 5', [['stats.t.ppf((1 + level) / 2, n - 2)', 'stats.t.ppf((1 + level) / 2, n - 1)']]],
  ['t against 0 -> want 6', [['t = (b - beta0) / se', 't = b / se']]],
  ['level ignored -> want 8', [['stats.t.ppf((1 + level) / 2, n - 2)', 'stats.t.ppf(0.975, n - 2)']]],
  ['no equal-x check -> want 10', [['if n < 3 or np.all(x == x[0]):', 'if n < 3:']]],
  ['no n < 3 check -> want 11', [['if n < 3 or np.all(x == x[0]):', 'if np.all(x == x[0]):']]],
];
for (const [name, edits] of muts) { let s = sol; for (const [a, b] of edits) { if (!s.includes(a)) throw new Error(a); s = s.replace(a, b); } const r = await runner.grade(spec, s, 'tests'); console.log(name, '=>', r.ok ? 'pass' : r.key); }
const e = JSON.parse(fs.readFileSync(path.join(APP, 'content/courses/regression/l12-matching-statsmodels.json'), 'utf8'));
const s9 = JSON.parse(JSON.stringify(e.screens[9].widget));
s9.tests.push({ call: "[round(float(v), 4) for v in ols_summary([[1, 2, 3, 4, 5, 6, 7, 8]], [5.1, 5.9, 4.2, 4.8, 3.1, 3.9, 2.6, 2.4])['pvalues']]", expect: '[0.0, 0.003]', compare: 'isclose' });
for (const [name, a, b] of [['solution', '', ''], ['no abs', 'p = 2 * stats.t.sf(np.abs(t), df)', 'p = 2 * stats.t.sf(t, df)']]) { const r = await runner.grade(s9, a ? s9.solution.replace(a, b) : s9.solution, 'tests'); console.log('l12 s9 +test14', name, '=>', r.ok ? 'pass' : r.key); }
await runner.close();
