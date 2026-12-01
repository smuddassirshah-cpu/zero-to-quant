#!/usr/bin/env python3
"""Concept audit, regression L1 to L3, round 5 (blind).

Every check loads the content JSON, pulls the string or value at its path and
tests it against a recomputation from the item's own printed inputs.
Exit 0 when every check passes; a failing check is a finding.
Run from the repo root or anywhere: paths are resolved from this file.
"""
import ast, json, math, os, re, sys
import numpy as np
from scipy import stats

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
CDIR = os.path.join(ROOT, 'app', 'content', 'courses', 'regression')
FAST = '--fast' in sys.argv
_cache = {}
fails = []
count = 0


def load(f):
    if f not in _cache:
        _cache[f] = json.load(open(os.path.join(CDIR, f + '.json')))
    return _cache[f]


def get(f, path):
    """path like 'screens[3].widget.options[1].why'."""
    o = load(f)
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o


def expv(f, path):
    v = get(f, path)
    return ast.literal_eval(v) if isinstance(v, str) else v


def chk(site, ok, detail=''):
    global count
    count += 1
    if not ok:
        fails.append(site)
        print('FAIL %s :: %s' % (site, detail))


def has(f, path, *needles):
    """Every needle (a string) must occur in the content string at path."""
    s = get(f, path)
    s = s if isinstance(s, str) else json.dumps(s)
    miss = [n for n in needles if n not in s]
    chk('%s | %s' % (f, path), not miss, 'expected %s in: %s' % (miss, s[:160]))


def val(f, path, x, tol=None):
    v = get(f, path)
    t = tol if tol is not None else 0.5 * 10 ** (-dp(v))
    chk('%s | %s' % (f, path), abs(float(v) - x) <= t + 1e-12, 'content %s, recomputed %.6g' % (v, x))


def dp(v):
    s = repr(v)
    return len(s.split('.')[1]) if '.' in s and 'e' not in s else 0


def r(x, n):
    """Round half away from zero at n places, as a reader does by hand."""
    q = 10 ** n
    return math.floor(abs(x) * q + 0.5 + 1e-9) / q * (1 if x >= 0 else -1)


def fmt(x, n):
    return ('%.' + str(n) + 'f') % r(x, n)


def ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x); xb, yb = x.mean(), y.mean()
    sxx = ((x - xb) ** 2).sum(); sxy = ((x - xb) * (y - yb)).sum(); syy = ((y - yb) ** 2).sum()
    b = sxy / sxx; a = yb - b * xb
    e = y - a - b * x; sse = (e ** 2).sum()
    s = math.sqrt(sse / (n - 2)) if n > 2 else float('nan')
    return dict(a=a, b=b, e=e, sse=sse, sst=syy, sxx=sxx, sxy=sxy, r2=1 - sse / syy, s=s,
                seb=s / math.sqrt(sxx), sea=s * math.sqrt(1 / n + xb ** 2 / sxx), n=n, xb=xb, yb=yb)


def pts(f, path):
    p = get(f, path)
    if p and isinstance(p[0], dict):
        return [q['x'] for q in p], [q['y'] for q in p]
    return [q[0] for q in p], [q[1] for q in p]


def dw(e):
    e = np.asarray(e, float)
    return (np.diff(e) ** 2).sum() / (e ** 2).sum()


# ---------------------------------------------------------------- L1 l1
f = 'l1-best-line'
x, y = pts(f, 'screens[0].canvas.params.points')
m = ols(x, y)
val(f, 'screens[0].widget.show.a', m['a'], 1e-9)
val(f, 'screens[0].widget.show.b', m['b'], 1e-9)
val(f, 'screens[0].widget.value', m['sse'], 0.005)
has(f, 'screens[0].explain.text', fmt(m['sse'], 2), 'slope 1.2', 'intercept 0.1')
has(f, 'screens[3].widget.options[0].text', '(%s, %s)' % (fmt(m['xb'], 2), fmt(m['yb'], 2)))
has(f, 'screens[3].widget.options[1].why', fmt(m['sst'], 2), fmt(m['sse'], 2))
xa, ya = np.array(x), np.array(y)
sse = lambda a, b: ((ya - a - b * xa) ** 2).sum()
sae = lambda a, b: np.abs(ya - a - b * xa).sum()
has(f, 'screens[3].explain.text', fmt(sse(0.06, 2), 2))
chk(f + ' | screens[3] slope-2 line has zero residual sum', abs((ya - 0.06 - 2 * xa).sum()) < 1e-9)
chk(f + ' | screens[3] hint line slope 1, intercept 0.11', abs((ya - 0.11 - xa).sum()) < 1e-9)
has(f, 'screens[2].explain.text', fmt(np.abs(m['e']).max(), 1))
chk(f + ' | screens[2].explain news day is largest residual', int(np.argmax(np.abs(m['e']))) == 3)
# least absolute deviations: the optimum passes through two points
best = (9e9, 0, 0)
for i in range(8):
    for j in range(i + 1, 8):
        if xa[i] != xa[j]:
            b = (ya[j] - ya[i]) / (xa[j] - xa[i]); a = ya[i] - b * xa[i]
            best = min(best, (sae(a, b), a, b))
has(f, 'screens[4].explain.text', fmt(best[0], 2), fmt(best[1], 3), fmt(best[2], 2))
has(f, 'screens[4].feedback.byKey.ls', fmt(sae(m['a'], m['b']), 2))
grid = min(sae(-1 + 0.05 * i, -0.5 + 0.05 * j) for i in range(41) for j in range(61))
val(f, 'screens[4].widget.value', grid, 0.005)
val(f, 'screens[4].widget.value', sae(get(f, 'screens[4].widget.show.a'), get(f, 'screens[4].widget.show.b')), 0.005)
has(f, 'screens[6].explain.text', fmt(m['yb'], 2), fmt(m['sst'], 2), fmt(m['sse'], 2))
has(f, 'screens[9].explain.text', '£350')
chk(f + ' | screens[9] 0.7 bp on £5m', abs(0.7e-4 * 5e6 - 350) < 1e-6)
val(f, 'quiz[3].widget.answer', (3.5 - 3) ** 2 + (3.6 - 4) ** 2 + (5.4 - 5) ** 2)

# ---------------------------------------------------------------- L1 l2
f = 'l2-slope-formula'
x, y = pts(f, 'screens[0].canvas.params.points')
m = ols(x, y)
val(f, 'screens[0].widget.value', m['sse'], 1e-9)
val(f, 'screens[0].widget.show.a', m['a'], 1e-9)
val(f, 'screens[0].widget.show.b', m['b'], 1e-9)
rr = m['sxy'] / math.sqrt(m['sxx'] * m['sst'])
has(f, 'screens[5].explain.text', fmt(rr, 3), '3.25', '2.5')
has(f, 'screens[7].explain.text', fmt(m['sxy'] / m['sst'], 2), fmt(1 / m['b'], 2), fmt(m['sst'] / m['sxy'], 2), fmt(rr ** 2, 3))
x8, y8 = pts(f, 'screens[8].canvas.params.points')
m8 = ols(x8, y8)
chk(f + ' | screens[8] S_xy = 0 and mean (1, 0.6)', abs(m8['sxy']) < 1e-12 and abs(m8['yb'] - 0.6) < 1e-12 and m8['xb'] == 1)
val(f, 'screens[10].widget.answer', 0.30 / 0.40 * 5e6)
val(f, 'screens[10].widget.wrong[0].value', 0.30 / 0.36 * 5e6, 0.5)
val(f, 'quiz[3].widget.wrong[0].value', 29 / 14, 5e-5)

# ---------------------------------------------------------------- L1 l3
f = 'l3-how-much-explained'
xl, yl = pts(f, 'screens[6].canvas.left.params.points')
xr, yr = pts(f, 'screens[6].canvas.right.params.points')
ml, mr = ols(xl, yl), ols(xr, yr)
has(f, 'screens[6].canvas.left.state.caption', fmt(ml['r2'], 2))
has(f, 'screens[6].canvas.right.state.caption', fmt(mr['r2'], 2))
has(f, 'screens[6].prose', '%d days' % len(xl), fmt(ml['r2'], 2), fmt(mr['r2'], 2))
chk(f + ' | screens[6] returns panel has one point fewer than levels', len(xr) == len(xl) - 1, '%d vs %d' % (len(xr), len(xl)))
x8, y8 = pts(f, 'screens[8].canvas.params.points')
m8 = ols(x8, y8)
has(f, 'screens[8].prose', '%d days' % len(x8), '$R^2 = %s$' % fmt(m8['r2'], 2))
chk(f + ' | screens[8] slope positive', m8['b'] > 0)
xu, yu = pts(f, 'screens[5].canvas.right.params.points')
has(f, 'screens[5].widget.options[2].why', fmt(ols(xu, yu)['sst'], 1))
val(f, 'screens[7].widget.answer', math.sqrt(0.7 * 4), 5e-4)
val(f, 'screens[7].widget.wrong[2].value', math.sqrt(1.2), 5e-4)
has(f, 'screens[7].explain.text', fmt(math.sqrt(2.8), 2), fmt(math.sqrt(1.2), 2))
# quiz[2]: "Chance alone often gives a high R^2" with n = 4 (Monte Carlo and exact Beta(1/2, 1))
rng = np.random.default_rng(503)
hits = 0; N = 4000 if FAST else 40000
for _ in range(N):
    hits += ols(rng.standard_normal(4), rng.standard_normal(4))['r2'] >= 0.81
p81 = hits / N
print('MC n=4: P(R2 >= 0.81) = %.3f' % p81)
chk(f + ' | quiz[2] P(R2 >= 0.81 | n = 4, no relation) is about 0.10', abs(p81 - 0.10) < 0.015, 'MC %.3f' % p81)

# ---------------------------------------------------------------- L1 l4
f = 'l4-reading-residuals'
x, y = pts(f, 'screens[0].canvas.params.points')
m = ols(x, y)
has(f, 'screens[0].prose', fmt(m['r2'], 2))
_, e1 = pts(f, 'screens[1].canvas.params.points')
chk(f + ' | screens[1] plotted residuals are the fit residuals to 2 places', all(abs(a - b) <= 0.0051 for a, b in zip(e1, m['e'])), str(np.round(m['e'], 3)))
sg = ''.join('+' if v > 0 else '-' for v in m['e'])
chk(f + ' | screens[0] signs: two below, five above, one below', sg == '--+++++-', sg)
chk(f + ' | screens[8].widget.tests[4].expect', expv(f, 'screens[8].widget.tests[4].expect') == int((m['e'] > 0).sum()))
xf, ef = pts(f, 'screens[2].canvas.params.points')
chk(f + ' | screens[2] funnel residuals sum to 0', abs(sum(ef)) < 1e-9)
cf = np.corrcoef(xf, ef)[0, 1]
chk(f + ' | screens[2] funnel residuals show no straight trend against fitted values', abs(cf) < 0.05, 'corr %.3f' % cf)
xs, es = pts(f, 'screens[3].canvas.params.points')
runs = [len(g) for g in re.findall(r'\++|-+', ''.join('+' if v > 0 else '-' for v in es))]
chk(f + ' | screens[3].explain runs 5, 6, 5 then negative', runs[:3] == [5, 6, 5], str(runs))
x4, y4 = pts(f, 'screens[4].canvas.params.points')
b0 = ols(x4, y4)['b']
x4b = list(x4); x4b[6] = 12
b12 = ols(x4b, y4)['b']
has(f, 'screens[4].hints[2].text', fmt(b0, 3), fmt(b12, 3).replace('-', '-'))
has(f, 'screens[4].explain.text', fmt(b12, 2).replace('-', '-'))
for side in ('left', 'right'):
    xs_, ys_ = pts(f, 'screens[5].canvas.%s.params.points' % side)
    ms = ols(xs_, ys_)
    has(f, 'screens[5].canvas.%s.state.caption' % side, fmt(ms['r2'], 2))
    if side == 'right':
        sg = re.sub(r'(.)\1+', r'\1', ''.join('+' if v > 0 else '-' for v in ms['e']))
        chk(f + ' | screens[5] Fit B residual signs: below, above, below', sg == '-+-', sg)
x7, e7 = pts(f, 'screens[7].canvas.params.points')
x7 = np.array(x7); e7 = np.array(e7)
has(f, 'screens[7].prose', '%d days' % len(x7))
chk(f + ' | screens[7] calm-day residuals within 0.25, crisis up to 1.7', np.abs(e7[np.abs(x7) < 1.5]).max() <= 0.25 and 1.65 < np.abs(e7).max() < 1.75)
big = np.argsort(-np.abs(e7))[:6]
chk(f + ' | screens[7].hints[1] biggest residuals on days the market moved 3% or more', np.abs(x7[big]).min() >= 3.0, str(x7[big]))
chk(f + ' | screens[7] residuals of a fit: mean near 0 and no trend in x', abs(e7.mean()) < 0.06 and abs(np.corrcoef(x7, e7)[0, 1]) < 0.08,
    'mean %.3f corr %.3f' % (e7.mean(), np.corrcoef(x7, e7)[0, 1]))

# ---------------------------------------------------------------- L2 l5
f = 'l5-how-sure'
x, y = pts(f, 'screens[0].canvas.params.points')
m = ols(x, y)
has(f, 'screens[0].prose', fmt(m['b'], 2))
has(f, 'screens[3].canvas.state.caption', fmt(m['a'], 2), fmt(m['b'], 2))
val(f, 'screens[3].widget.answer', m['s'], 5e-4)
has(f, 'screens[3].widget.accept', fmt(m['sse'], 3), fmt(m['sse'] / 8, 3))
val(f, 'screens[3].widget.wrong[0].value', math.sqrt(m['sse'] / 10), 5e-5)
val(f, 'screens[3].widget.wrong[1].value', math.sqrt(m['sse'] / 9), 5e-5)
val(f, 'screens[4].widget.answer', 1.102 / math.sqrt(82.5), 5e-5)
val(f, 'screens[4].widget.wrong[0].value', 1.102 / 82.5, 5e-6)
val(f, 'screens[4].widget.wrong[1].value', 1.102 / math.sqrt(10), 5e-5)
has(f, 'screens[4].explain.text', fmt((m['b'] - 0.5) / m['seb'], 1) + ' standard errors', '0.110')
d = np.array(get(f, 'screens[2].canvas.params.data'))
has(f, 'screens[2].prose', '{:,}'.format(len(d)))
has(f, 'screens[2].explain.canvas.caption', fmt(d.std(ddof=1), 2), fmt(1 / math.sqrt(82.5), 3))
lo, hi = np.quantile(d, [0.025, 0.975])
chk(f + ' | screens[2].hints[1] most slopes between about 0.28 and 0.72', abs(lo - 0.28) < 0.02 and abs(hi - 0.72) < 0.02, '%.3f %.3f' % (lo, hi))
has(f, 'screens[2].explain.text', 'about %s standard errors' % fmt((m['b'] - 0.5) / 0.11, 1))
x5, y5 = pts(f, 'screens[5].canvas.params.points')
m5 = ols(x5, y5)
has(f, 'screens[5].prose', fmt(m5['s'], 2))
val(f, 'screens[5].widget.answer', 1.102 / math.sqrt(330), 5e-5)
has(f, 'screens[7].explain.text', '%d%%' % round(100 * (1 - math.sqrt(2 / 3))))
has(f, 'screens[9].prose', fmt(m['sea'], 3))
x10, y10 = pts(f, 'screens[10].canvas.params.points')
m10 = ols(x10, y10)
has(f, 'screens[10].prose', fmt(m10['b'], 2), '{:,.0f}'.format(r(m10['sxx'], 0)), '{:,.0f}'.format(r(m10['sse'], 0)).replace(',', '{,}'))
val(f, 'screens[10].widget.answer', math.sqrt(3480 / 58 / 950), 5e-5)
p12 = 2 * stats.t.sf(1.2, 58)
chk(f + ' | quiz[2].explain a miss of 1.2 SE about a quarter of the time', 0.2 < p12 < 0.27, '%.3f' % p12)
has(f, 'quiz[3].explain.text', fmt(math.sqrt(560), 2), fmt(6 / math.sqrt(560), 3))

# ---------------------------------------------------------------- L2 l6
f = 'l6-is-slope-zero'
x, y = pts(f, 'screens[0].canvas.params.points')
m = ols(x, y)
has(f, 'screens[0].prose', '$\\hat\\beta = %s$' % fmt(m['b'], 2), 'standard error is %s' % fmt(m['seb'], 2))
val(f, 'screens[1].widget.answer', 2 * stats.t.sf(1.5, 10), 5e-5)
has(f, 'screens[3].prose', fmt(stats.t.ppf(0.975, 10), 3))
val(f, 'screens[3].widget.answer', 0.30 + 2.228 * 0.20, 5e-5)
has(f, 'screens[3].feedback.correct', fmt(0.30 - 2.228 * 0.20, 3).replace('-', '-'))
has(f, 'screens[4].explain.text', fmt(2 * stats.t.sf(1.2, 58), 3))
has(f, 'screens[5].widget.options[0].text', fmt(2 * stats.t.sf(4, 1), 3))
has(f, 'screens[5].canvas.state.caption', fmt(stats.t.ppf(0.975, 1), 2))
has(f, 'screens[5].widget.options[2].text', '%.5f' % (2 * stats.norm.sf(4)))
t6 = 0.40 / 0.30; c6 = stats.t.ppf(0.975, 22)
has(f, 'screens[6].prose', fmt(t6, 2), fmt(2 * stats.t.sf(t6, 22), 3), fmt(0.40 - c6 * 0.30, 2), fmt(0.40 + c6 * 0.30, 2))
pw = stats.nct.sf(c6, 22, t6) + stats.nct.cdf(-c6, 22, t6)
chk(f + ' | screens[6].explain power about a quarter (true slope 0.40, SE 0.30, 22 df)', 0.2 < pw < 0.3, '%.3f' % pw)
for i, (est, se, n, null) in enumerate([(0.45, 0.30, 36, 0), (1.30, 0.25, 60, 1), (2.0, 0.5, 3, 0), (-0.40, 0.30, 24, 0), (0.30, 0.20, 12, 0), (0.85, 0.05, 60, 1)]):
    t = (est - null) / se
    exp = expv(f, 'screens[9].widget.tests[%d].expect' % i)
    chk(f + ' | screens[9].widget.tests[%d].expect' % i, abs(exp[0] - t) < 1e-6 and abs(exp[1] - 2 * stats.t.sf(abs(t), n - 2)) < 1e-6, str(exp))
has(f, 'screens[9].explain.text', fmt(2 * stats.t.sf(1.5, 34), 3))
has(f, 'quiz[1].widget.accept', fmt(0.80 - 2.086 * 0.25, 3))
has(f, 'quiz[2].widget.options[0].text', fmt(2 * stats.t.sf(3, 58), 3))
has(f, 'quiz[3].prose', fmt(stats.t.sf(2.5, 30), 4))

# ---------------------------------------------------------------- L2 l7 (statsmodels)
f = 'l7-summary-table'
import statsmodels.api as sm
ns = {}
exec(get(f, 'screens[8].widget.tests[3].setup'), ns)
xx, yy = np.array(ns['x'], float), np.array(ns['y'], float)
res = sm.OLS(yy, sm.add_constant(xx)).fit()
lines = '\n'.join(get(f, 'screens[0].canvas.params.lines'))
tcrit = stats.t.ppf(0.975, 58)
for lab, v, n_ in [('R-squared', res.rsquared, 3), ('Adj. R-squared', res.rsquared_adj, 3), ('F-statistic', res.fvalue, 3),
                   ('Prob (F-statistic)', res.f_pvalue, 5), ('Log-Likelihood', res.llf, 2), ('AIC', res.aic, 1), ('BIC', res.bic, 1)]:
    mm = re.search(re.escape(lab) + r':\s+(-?[\d.]+)', lines)
    chk(f + ' | screens[0] summary ' + lab, mm and abs(float(mm.group(1)) - v) <= 0.6 * 10 ** (-n_), '%s vs %.6g' % (mm and mm.group(1), v))
row = lambda name: [float(t) for t in re.search(name + r'\s+(.*)', lines).group(1).split()]
for name, i in (('const', 0), ('signal', 1)):
    want = [res.params[i], res.bse[i], res.tvalues[i], res.pvalues[i], res.conf_int()[i][0], res.conf_int()[i][1]]
    chk(f + ' | screens[0] summary row ' + name, all(abs(a - b) <= t for a, b, t in zip(row(name), want, [6e-5, 6e-4, 6e-4, 6e-4, 6e-4, 6e-4])), '%s vs %s' % (row(name), np.round(want, 4)))
from statsmodels.stats.stattools import durbin_watson, jarque_bera, omni_normtest
jb = jarque_bera(res.resid); om = omni_normtest(res.resid)
for lab, v in [('Durbin-Watson', durbin_watson(res.resid)), ('Jarque-Bera (JB)', jb[0]), ('Prob(JB)', jb[1]), ('Skew', jb[2]), ('Kurtosis', jb[3]),
               ('Omnibus', om[0]), ('Prob(Omnibus)', om[1]), ('Cond. No.', res.condition_number)]:
    mm = re.search(re.escape(lab) + r':?\s+(-?[\d.]+)', lines)
    chk(f + ' | screens[0] summary ' + lab, mm and abs(float(mm.group(1)) - v) <= 6e-4 + (5e-3 if 'Cond' in lab else 0), '%s vs %.6g' % (mm and mm.group(1), v))
has(f, 'screens[2].steps[4].caption', 'of %s and %s' % (fmt(om[1], 3), fmt(jb[1], 3)))  # quotes the table's Prob(Omnibus) and Prob(JB) at their printed 3 places
has(f, 'screens[2].steps[5].caption', fmt(math.sqrt(res.scale), 2))
has(f, 'screens[2].steps[1].caption', fmt(2.959 ** 2, 2))
has(f, 'screens[1].explain.text', fmt(tcrit, 4), fmt(res.bse[1], 4), fmt(res.conf_int()[1][0], 3), fmt(res.conf_int()[1][1], 3))
val(f, 'screens[3].widget.answer', 1 - 0.8688 * 59 / 58, 5e-5)
r0 = sm.OLS(yy, xx).fit()
l0 = '\n'.join(get(f, 'screens[6].canvas.params.lines'))
for lab, v, n_ in [('R-squared (uncentered)', r0.rsquared, 3), ('Adj. R-squared (uncentered)', r0.rsquared_adj, 3), ('F-statistic', r0.fvalue, 3),
                   ('Prob (F-statistic)', r0.f_pvalue, 5), ('Log-Likelihood', r0.llf, 2), ('AIC', r0.aic, 1), ('BIC', r0.bic, 1), ('Durbin-Watson', durbin_watson(r0.resid), 3)]:
    mm = re.search(re.escape(lab) + r':\s+(-?[\d.]+)', l0)
    chk(f + ' | screens[6] no-constant summary ' + lab, mm and abs(float(mm.group(1)) - v) <= 0.6 * 10 ** (-n_), '%s vs %.6g' % (mm and mm.group(1), v))
want = [r0.params[0], r0.bse[0], r0.tvalues[0], r0.pvalues[0], r0.conf_int()[0][0], r0.conf_int()[0][1]]
got = [float(t) for t in re.search(r'signal\s+(.*)', l0).group(1).split()]
chk(f + ' | screens[6] no-constant row', all(abs(a - b) <= 6e-4 for a, b in zip(got, want)), '%s vs %s' % (got, np.round(want, 4)))
# factor table: internal consistency of the printed block
fl = '\n'.join(get(f, 'screens[9].canvas.params.lines'))
llf = float(re.search(r'Log-Likelihood:\s+(-?[\d.]+)', fl).group(1))
chk(f + ' | screens[9] AIC and BIC from the printed log-likelihood', abs(2 * 4 - 2 * llf - 190.3) < 0.06 and abs(4 * math.log(60) - 2 * llf - 198.7) < 0.06)
chk(f + ' | screens[9] F from R2 = 0.9314 (homework-2 items[3])', abs((0.9314 / 3) / (0.0686 / 56) - get('homework-2', 'items[3].widget.rows[1][1].answer')) < 0.06)
val('homework-2', 'items[3].widget.rows[0][1].answer', 1 - 0.0686 * 59 / 56, 5e-5)
p4 = stats.f.sf(4.444, 3, 40)
chk('l12-matching-statsmodels | quiz[1].explain significant at 1%', p4 < 0.01, '%.4f' % p4)

# ---------------------------------------------------------------- L2 l8
f = 'l8-alpha-and-beta'
x, y = pts(f, 'screens[0].canvas.params.points')
m = ols(x, y)
has(f, 'screens[0].prose', fmt(m['a'], 2), fmt(m['b'], 2))
has(f, 'screens[4].prose', fmt(m['sxx'], 2), '%.0f' % r(m['sse'], 0))
has(f, 'screens[4].canvas.state.caption', fmt(m['s'], 1))
val(f, 'screens[4].widget.answer', 1.44 * 708.81 / (1.44 * 708.81 + 850), 5e-5)
has(f, 'screens[3].explain.text', fmt(m['sea'], 2))
c34 = stats.t.ppf(0.975, 34)
has(f, 'screens[6].explain.text', fmt(m['sea'], 4), fmt(c34, 3), fmt(0.25 - 2.032 * 0.8387, 2).replace('-', '-'), fmt(0.25 + 2.032 * 0.8387, 2),
    fmt(2 * stats.t.sf(0.25 / 0.84, 34), 2))
has(f, 'screens[6].widget.options[2].why', '%d' % round(12 * -1.45), '%d' % round(12 * 1.95))
ns = {}
exec(get(f, 'screens[10].widget.tests[1].setup'), ns)
raw = ols(ns['rm'], ns['rs'])
has(f, 'screens[7].explain.text', '= %s' % fmt(raw['a'], 2))
ex = ols(np.array(ns['rm']) - 0.4, np.array(ns['rs']) - 0.4)
exp = expv(f, 'screens[10].widget.tests[1].expect')
chk(f + ' | screens[10].widget.tests[1].expect', abs(exp[0] - ex['a']) < 1e-6 and abs(exp[1] - ex['b']) < 1e-6, str(exp))
chk(f + ' | screens[10] test data are the lesson\'s 36 months plus cash', np.allclose(np.array(ns['rm']) - 0.4, x) and np.allclose(np.array(ns['rs']) - 0.4, y))
has(f, 'screens[9].feedback.correct', fmt(2 * stats.t.sf(0.75, 34), 2))
has(f, 'screens[9].explain.text', '= %d$ months' % round((2 * 2 / 0.25) ** 2))
val(f, 'screens[9].widget.wrong[3].value', 3 / (2 / 6 * math.sqrt(12)), 5e-4)
has(f, 'quiz[3].widget.options[0].text', fmt(1.5 / math.sqrt(60), 2), fmt(0.30 / (1.5 / math.sqrt(60)), 2), fmt(2 * stats.t.sf(0.30 / (1.5 / math.sqrt(60)), 58), 2))
has(f, 'screens[2].explain.text', fmt(100 * (1.0025 ** 12 - 1), 2))

# ---------------------------------------------------------------- L3 l9
f = 'l9-several-predictors'
x1 = np.arange(1, 7.0); x2 = np.array([3, 3, 2, 2, 1, 1.0]); yv = np.array([float(rw[3]) for rw in get(f, 'screens[0].canvas.params.rows')])
X = np.column_stack([np.ones(6), x1, x2])
bh = np.linalg.solve(X.T @ X, X.T @ yv)
exp = expv(f, 'screens[4].widget.tests[0].expect')
chk(f + ' | screens[4].widget.tests[0].expect', np.allclose(bh, exp, atol=1e-6), str(bh))
chk(f + ' | screens[4] X^T X and X^T y as drawn', np.allclose(X.T @ X, get(f, 'screens[4].canvas.params.matrices[0].rows')) and np.allclose(X.T @ yv, np.ravel(get(f, 'screens[4].canvas.params.matrices[2].rows'))))
sse9 = ((yv - X @ bh) ** 2).sum(); sst9 = ((yv - yv.mean()) ** 2).sum()
has(f, 'screens[6].prose', fmt(sse9, 2), fmt(sst9, 2), fmt(1 - sse9 / sst9, 4))
has(f, 'screens[6].canvas.params.rows', fmt(1 - (sse9 / sst9) * 5 / 3, 4))
val(f, 'screens[6].widget.answer', 1 - 0.0204 * 5 / 2, 5e-4)
b1 = ols(x1, yv)['b']; dl = ols(x1, x2)['b']
has(f, 'screens[7].prose', fmt(b1, 2).replace('-', '-'))
has(f, 'screens[7].explain.text', fmt(dl, 3).replace('-', '-'))
chk(f + ' | screens[8] omitted-variable identity holds exactly in sample', abs(b1 - (bh[1] + bh[2] * dl)) < 1e-9)
b3 = np.linalg.solve(X[:3], yv[:3])
has(f, 'screens[5].explain.text', *['= %s' % fmt(v, 1) for v in b3])
val(f, 'quiz[2].widget.answer', 1 - 0.70 * 39 / 36, 5e-5)

# ---------------------------------------------------------------- L3 l10
f = 'l10-collinearity'
val(f, 'screens[1].widget.answer', 1 / math.sqrt(1 - 0.95 ** 2), 5e-3)
val(f, 'screens[2].widget.answer', 1 / (1 - 0.95 ** 2), 5e-3)
val(f, 'screens[3].widget.answer', 1 / (1 - 0.99 ** 2), 5e-3)
has(f, 'screens[1].canvas.params.functions[0].implicit', fmt(stats.chi2.ppf(0.95, 2) / 100, 4))
l6 = '\n'.join(get(f, 'screens[6].canvas.params.lines'))
F6 = float(re.search(r'F-statistic: ([\d.]+)', l6).group(1)); pF = float(re.search(r'Prob \(F\): ([\d.]+)', l6).group(1))
chk(f + ' | screens[6] Prob (F) from the printed F on 2 and 117 df', abs(stats.f.sf(F6, 2, 117) - pF) < 6e-6, '%.6f' % stats.f.sf(F6, 2, 117))
for nm in ('const', 'mom6', 'mom12'):
    c, se, t, p = [float(v) for v in re.search(nm + r'\s+(.*)', l6).group(1).split()]
    chk(f + ' | screens[6] row %s: t and p agree with coef and std err' % nm, abs(c / se - t) < 0.03 * max(1, abs(t)) and abs(2 * stats.t.sf(abs(t), 117) - p) < 6e-4, '%s %s' % (c / se, 2 * stats.t.sf(abs(t), 117)))
rows = get(f, 'screens[9].canvas.params.rows')
for rw in (rows[0], rows[1], rows[3]):
    t = float(rw[2]); chk(f + ' | screens[9] table R2 = t^2/(t^2 + 118) for ' + rw[0], abs(t * t / (t * t + 118) - float(rw[3])) < 6e-4)
ns = {}
exec(get(f, 'screens[10].widget.tests[0].setup'), ns)
def vifs(cols):
    Xc = np.column_stack(cols).astype(float); out = []
    for j in range(Xc.shape[1]):
        A = np.column_stack([np.ones(len(Xc)), np.delete(Xc, j, axis=1)])
        rs = Xc[:, j] - A @ np.linalg.lstsq(A, Xc[:, j], rcond=None)[0]
        out.append(((Xc[:, j] - Xc[:, j].mean()) ** 2).sum() / (rs @ rs))
    return out
chk(f + ' | screens[10].widget.tests[0].expect', np.allclose(vifs([ns['mom6'], ns['mom12'], ns['size']]), expv(f, 'screens[10].widget.tests[0].expect'), atol=6e-5))
has(f, 'quiz[1].explain.text', fmt(math.sqrt(1 - 1 / 9), 2))

# ---------------------------------------------------------------- L3 l11
f = 'l11-assumptions-fail'
x, y = pts(f, 'screens[0].canvas.params.points')
m = ols(x, y)
has(f, 'screens[0].prose', fmt(m['a'], 2), fmt(m['b'], 3))
ae = np.abs(m['e'])
chk(f + ' | screens[0].widget.answer three largest misses', sorted('p%d' % i for i in np.argsort(-ae)[:3]) == sorted(get(f, 'screens[0].widget.answer')), str(np.round(m['e'], 2)))
has(f, 'screens[0].hints[2].text', fmt(ae[8], 2), fmt(ae[10], 2), fmt(ae[11], 2))
has(f, 'screens[0].feedback.byKey.p4', fmt(ae[4], 2))
has(f, 'screens[0].feedback.byKey.p5', fmt(ae[5], 2))
has(f, 'screens[0].feedback.byKey.p9', fmt(ae[9], 2), fmt(ae[10], 2))
p1 = get(f, 'screens[1].canvas.params.points')
ser = [p1[0][0]] + [q[1] for q in p1]
has(f, 'screens[1].prose', '%d days' % len(ser))
lag = ols([q[0] for q in p1], [q[1] for q in p1])
has(f, 'screens[1].explain.text', fmt(lag['b'], 2), fmt(dw(ser), 2))
e3 = get(f, 'screens[3].canvas.params.series[0].values')
val(f, 'screens[3].widget.answer', dw(e3), 5e-4)
has(f, 'screens[3].question', fmt((np.diff(e3) ** 2).sum(), 2))
has(f, 'screens[3].explain.text', fmt(1 - dw(e3) / 2, 2))
ns = {}
exec(get(f, 'screens[4].widget.prelude'), ns)
def ses(xv, yv_):
    Xs = sm.add_constant(np.array(xv, float)); yv_ = np.array(yv_, float)
    return [sm.OLS(yv_, Xs).fit().bse[1], sm.OLS(yv_, Xs).fit(cov_type='HC1').bse[1], sm.OLS(yv_, Xs).fit(cov_type='HAC', cov_kwds={'maxlags': 5}).bse[1]]
s4 = ses(ns['sig'], ns['ret'])
chk(f + ' | screens[4].widget.tests[0].expect', np.allclose(s4, expv(f, 'screens[4].widget.tests[0].expect'), atol=6e-5), str(s4))
r4 = sm.OLS(np.array(ns['ret'], float), sm.add_constant(np.array(ns['sig'], float))).fit()
has(f, 'screens[4].prose', '$d = %s$' % fmt(durbin_watson(r4.resid), 2))
has(f, 'screens[4].explain.text', 'from %s to %s' % (fmt(r4.params[1] / s4[0], 2), fmt(r4.params[1] / s4[2], 2)))
chk(f + ' | screens[4] drawn residuals are the fit residuals', np.allclose(np.round(r4.resid, 2), get(f, 'screens[4].canvas.params.series[0].values'), atol=0.011))
e5 = get(f, 'screens[5].canvas.params.series[0].values')
has(f, 'screens[5].prose', '%d months' % len(e5), '$d = %s$' % fmt(dw(e5), 2))
l6 = '\n'.join(get(f, 'screens[6].canvas.params.lines'))
has(f, 'screens[6].hints[2].text', fmt(0.1970 / 0.116, 2), fmt(2 * stats.norm.sf(0.1970 / 0.116), 2))
has(f, 'screens[9].feedback.byKey.sqrt20', fmt(math.sqrt(20), 2))
val(f, 'quiz[1].widget.answer', 2.2 / 2.0)

# Monte Carlo, screens[2]: funnel, n = 100, x ~ N(0,1), sd 0.5(0.5 + |x|), true slope 1.2
def funnel(seed, reps):
    rg = np.random.default_rng(seed); b = []; se = []; hc = []; cu = ch = 0
    tc = stats.t.ppf(0.975, 98)
    for _ in range(reps):
        xv = rg.standard_normal(100); yv_ = 1.2 * xv + 0.5 * (0.5 + np.abs(xv)) * rg.standard_normal(100)
        xc = xv - xv.mean(); sxx = xc @ xc; bb = xc @ yv_ / sxx; e = yv_ - yv_.mean() - bb * xc
        s_u = math.sqrt(e @ e / 98 / sxx); s_h = math.sqrt((xc ** 2 * e ** 2).sum() / sxx ** 2 * 100 / 98)
        b.append(bb); se.append(s_u); hc.append(s_h)
        cu += abs(bb - 1.2) < tc * s_u; ch += abs(bb - 1.2) < 1.96 * s_h
    return np.mean(b), np.std(b), np.mean(se), np.mean(hc), cu / reps, ch / reps
reps = 2000 if FAST else 10000
v2 = get(f, 'screens[2].canvas.state.values')
for seed in (11, 2026, 77):
    mb, sd, su, sh, cu, ch = funnel(seed, reps)
    print('MC funnel seed %d: mean slope %.3f, sd %.3f, usual SE %.3f, HC1 SE %.3f, cover %.3f / %.3f' % (seed, mb, sd, su, sh, cu, ch))
    tol = 0.006 if FAST else 0.004
    chk(f + ' | screens[2] funnel Monte Carlo, seed %d' % seed,
        abs(mb - 1.2) < 0.005 and abs(sd - v2['true']) < tol and abs(su - v2['naive']) < tol and abs(sh - v2['hc']) < tol and abs(cu - 0.80) < 0.025 and abs(ch - 0.94) < 0.02,
        'mean %.3f sd %.3f usual %.3f hc %.3f cover %.3f %.3f' % (mb, sd, su, sh, cu, ch))
has(f, 'screens[2].explain.text', '%d%% too small' % round(100 * (1 - v2['naive'] / v2['true'])))

# Monte Carlo, screens[9]: next-20-day on past-20-day return, 1,000 days, no effect
def overlap(seed, reps, h=20, n=1000, lags=40, hac=True):
    rg = np.random.default_rng(seed); ts = []; rj = 0; rh = 0
    for _ in range(reps):
        d_ = rg.standard_normal(n + 2 * h)
        cs = np.concatenate([[0], np.cumsum(d_)])
        past = cs[h:h + n] - cs[0:n]; nxt = cs[2 * h:2 * h + n] - cs[h:h + n]
        Xo = sm.add_constant(past); ro = sm.OLS(nxt, Xo).fit()
        ts.append(ro.tvalues[1]); rj += abs(ro.tvalues[1]) > 1.96
        if hac:
            rh += abs(sm.OLS(nxt, Xo).fit(cov_type='HAC', cov_kwds={'maxlags': lags}).tvalues[1]) > 1.96
    return np.std(ts), rj / reps, rh / reps
reps = 300 if FAST else 2000
v9 = get(f, 'screens[9].canvas.state.values')
for seed in (5, 905):
    sd, rj, rh = overlap(seed, reps)
    print('MC overlap h=20 seed %d: sd of naive t %.2f, naive reject %.3f, HAC(40) reject %.3f' % (seed, sd, rj, rh))
    chk(f + ' | screens[9] overlapping returns Monte Carlo, seed %d' % seed,
        abs(sd - 3.63) < (0.45 if FAST else 0.25) and abs(rj - v9['naive']) < 0.06 and abs(rh - v9['hac']) < (0.06 if FAST else 0.035),
        'sd of naive t %.2f, naive reject %.3f, HAC(40) reject %.3f' % (sd, rj, rh))
chk(f + ' | screens[9] closed-form factor sqrt(1 + 2 sum (1 - j/20)^2) is near 3.63', abs(math.sqrt(1 + 2 * sum((1 - j / 20) ** 2 for j in range(1, 20))) - 3.63) < 0.1)

# ---------------------------------------------------------------- L3 l12
f = 'l12-matching-statsmodels'
ns = {}
exec(get(f, 'screens[2].widget.tests[0].setup'), ns)
Y = np.array(ns['y'], float); Xm = sm.add_constant(np.column_stack([ns['mkt'], ns['value']]))
rs = sm.OLS(Y, Xm).fit()
has(f, 'screens[0].prose', fmt(rs.ssr, 3), fmt(rs.scale, 4))
l0 = '\n'.join(get(f, 'screens[0].canvas.params.lines'))
for lab, v, n_ in [('R-squared', rs.rsquared, 3), ('Adj. R-squared', rs.rsquared_adj, 3), ('F-statistic', rs.fvalue, 2), ('Prob (F)', rs.f_pvalue, 6)]:
    mm = re.search(r'(?<![.\w] )' + re.escape(lab) + r':\s+([\d.]+)', l0)
    chk(f + ' | screens[0] summary ' + lab, mm and abs(float(mm.group(1)) - v) <= 0.6 * 10 ** (-n_), '%s vs %.6g' % (mm and mm.group(1), v))
for i, nm in enumerate(('const', 'mkt', 'value')):
    got = [float(v) for v in re.search(nm + r'\s+(.*)', l0).group(1).split()]
    want = [rs.params[i], rs.bse[i], rs.tvalues[i], rs.pvalues[i]]
    chk(f + ' | screens[0] row ' + nm, all(abs(a - b) <= 6e-4 for a, b in zip(got, want)), '%s vs %s' % (got, np.round(want, 4)))
inv = np.linalg.inv(Xm.T @ Xm)
mat = [[float(c.replace('−', '-')) for c in rw] for rw in get(f, 'screens[3].canvas.params.matrices[0].rows')]
chk(f + ' | screens[3] inverse of X^T X as drawn', np.allclose(inv, mat, atol=6e-6), str(np.round(inv, 5)))
val(f, 'screens[3].widget.answer', math.sqrt(4.2889 * 0.03435), 5e-5)
has(f, 'screens[3].explain.text', fmt(rs.bse[0], 4), fmt(rs.bse[1], 4), fmt(inv[2, 2], 6))
val(f, 'screens[4].widget.answer', 2 * stats.t.sf(2.069, 12), 5e-5)
has(f, 'screens[4].canvas.state.caption', fmt(stats.norm.sf(2.069), 4))
val(f, 'screens[4].widget.wrong[0].value', 2 * stats.norm.sf(2.069), 5e-5)
tb = get(f, 'screens[5].canvas.params.rows')
chk(f + ' | screens[5] sums of squares table', abs(float(tb[0][1]) - rs.ess) < 6e-4 and abs(float(tb[1][1]) - rs.ssr) < 6e-4 and abs(float(tb[2][1]) - rs.centered_tss) < 6e-4)
val(f, 'screens[5].widget.answer', (143.962 / 2) / (51.467 / 12), 5e-3)
has(f, 'screens[5].feedback.correct', '%.6f' % r(stats.f.sf(16.78, 2, 12), 6))
r1 = sm.OLS(Y, sm.add_constant(np.array(ns['mkt'], float))).fit()
t6 = get(f, 'screens[6].canvas.params.rows')
chk(f + ' | screens[6] market-only table', all(abs(float(a) - b) <= 6e-4 for a, b in zip(t6[0][1:], [r1.params[0], r1.bse[0], r1.tvalues[0], r1.pvalues[0]]))
    and all(abs(float(a) - b) <= t for a, b, t in zip(t6[1][1:], [r1.params[1], r1.bse[1], r1.tvalues[1], r1.pvalues[1]], [6e-5, 6e-4, 6e-4, 6e-7])), str(r1.params))
val(f, 'screens[6].widget.answer', r1.fvalue, 5e-3)
has(f, 'screens[6].widget.accept', fmt(r1.tvalues[1], 4), fmt(4.836 ** 2, 2))
has(f, 'screens[2].explain.text', fmt(rs.ssr / 15, 4), '%d%% too small' % round(100 * (1 - math.sqrt(12 / 15))))
has(f, 'screens[0].feedback.byKey.n', fmt(51.467 / 15, 3))
has(f, 'screens[0].feedback.byKey.n1', fmt(51.467 / 14, 3))
has(f, 'screens[10].widget.options[0].text', fmt(2 * stats.t.sf(3.10, 11), 4))
has(f, 'screens[10].canvas.params.rows', fmt(2 * stats.norm.sf(3.10), 4))
has(f, 'quiz[3].explain.text', fmt(2 * stats.t.sf(2.2, 7), 4), fmt(2 * stats.norm.sf(2.2), 4))

# ---------------------------------------------------------------- sets
has('review-2', 'items[2].widget.options[0].text', fmt(2 * stats.t.sf(3, 30), 3))
has('review-2', 'items[3].explain.text', fmt(2 * stats.t.sf(2.5, 248), 3))
has('review-2', 'items[8].explain.text', fmt(2 * stats.t.sf(1.2 / math.sqrt(1 / 5), 2), 3), fmt(stats.t.ppf(0.975, 2), 2))
has('review-3', 'items[7].explain.text', fmt(stats.f.sf(3.0, 4, 35), 3))
has('review-3', 'items[4].widget.options[0].text', fmt(1 - 0.60 * 29 / 27, 3), fmt(1 - 0.57 * 29 / 24, 3))
tab = get('homework-2', 'items[2].canvas.params.rows')
chk('homework-2 | items[2] t table', all(abs(stats.t.ppf(0.975, int(a)) - float(b)) < 6e-4 for a, b in tab))
mdl = get('homework-2', 'items[7].model')
p7 = 2 * stats.t.sf(0.35 / 0.29, 46)
chk('homework-2 | items[7].model (b) p about 0.23 and interval', abs(p7 - 0.23) < 0.006 and fmt(0.35 - 2.013 * 0.29, 2).replace('-', '-') in mdl.replace('$', '') and fmt(0.35 + 2.013 * 0.29, 2) in mdl, '%.4f' % p7)
chk('homework-2 | items[7].model (e) 131 months', round((2 * 2.0 / 0.35) ** 2) == 131 and '131' in mdl)
h1 = get('homework-1', 'items[6].model')
mm6 = ols([-2, -1, 0, 1, 2, 6], [-2.3, -0.3, 0.6, 1.9, 1.6, 1.5]); mm5 = ols([-2, -1, 0, 1, 2], [-2.3, -0.3, 0.6, 1.9, 1.6])
chk('homework-1 | items[6].model numbers', all(s_ in h1 for s_ in [fmt(mm6['sst'], 2), fmt(mm6['sse'], 2), fmt(mm6['r2'], 3), fmt(mm5['r2'], 3)]) and abs(mm6['b'] - 0.4) < 1e-9 and abs(mm5['b'] - 1) < 1e-9)
h8 = get('homework-1', 'items[8].model')
mb = ols([1, 3, 6, 10, 15], [1.3, 1.8, 3.8, 5.4, 8.2])
sc = ((np.array([1.3, 1.8, 3.8, 5.4, 8.2]) - 1 - 0.45 * np.array([1, 3, 6, 10, 15])) ** 2).sum()
chk('homework-1 | items[8].model bonds', abs(mb['a'] - 0.6) < 1e-9 and abs(mb['b'] - 0.5) < 1e-9 and abs(mb['sse'] - 0.22) < 1e-9 and abs(sc - 0.5475) < 1e-9 and '0.5475' in h8)
has('homework-1', 'items[3].explain.text', fmt(100 * 0.88 ** 2, 1), fmt(100 * (1 - 0.88 ** 2), 1))
val('homework-3', 'items[4].widget.answer', 3.2 / math.sqrt(1 + 2 * sum((1 - j / 10) ** 2 for j in range(1, 10))), 5e-4)
h3 = get('homework-3', 'items[7].model')
f37 = math.sqrt(1 + 2 * sum((1 - j / 21) ** 2 for j in range(1, 21)))
chk('homework-3 | items[7].model VIF and inflation factors', fmt(1 / (1 - 0.97 ** 2), 1) in h3 and fmt(f37, 1) in h3 and fmt(math.sqrt(21), 1) in h3, '%.3f %.3f' % (1 / (1 - 0.97 ** 2), f37))
val('problems-2', 'items[1].parts[3].widget.answer', 0.85 - 2.021 * 0.269, 5e-5)
has('problems-2', 'items[0].parts[2].explain.text', fmt(stats.t.ppf(0.975, 16), 3))
chk('problems-2 | items[1] and items[3] printed t cut-offs', abs(stats.t.ppf(0.975, 40) - 2.021) < 6e-4 and abs(stats.t.ppf(0.975, 48) - 2.011) < 6e-4)
val('problems-3', 'items[2].parts[3].widget.answer', 3.5 / math.sqrt(3.4), 5e-5)
e8 = [0.20, 0.30, 0.25, 0.10, -0.10, -0.20, -0.25, -0.30]
val('problems-3', 'items[3].parts[2].widget.answer', dw(e8), 5e-5)
rho1 = sum(a * b for a, b in zip(e8[1:], e8[:-1])) / sum(a * a for a in e8)
has('problems-3', 'items[3].parts[3].explain.text', fmt(rho1, 2))
hw = ols([20, 30, 40, 50, 60], [12, 23, 36, 53, 73])
chk('problems-1 | items[3] stopping distances', abs(hw['b'] - 1.52) < 1e-9 and abs(hw['a'] + 21.4) < 1e-9 and abs(hw['sst'] - 2345.2) < 1e-6 and abs(hw['sse'] - 34.8) < 1e-6)

# Monte Carlo, problems-3 items[2].parts[3].explain: HAC still rejects a true zero about one time in ten
def overlap5(seed, reps, lags):
    rg = np.random.default_rng(seed); rj = 0
    for _ in range(reps):
        n, h = 503, 5
        d_ = rg.standard_normal(n + 2 * h); cs = np.concatenate([[0], np.cumsum(d_)])
        sa = (cs[h:h + n] - cs[0:n]) / h
        d2 = rg.standard_normal(n + h); c2 = np.concatenate([[0], np.cumsum(d2)]); sb = (c2[h:h + n] - c2[0:n]) / h
        nxt = cs[2 * h:2 * h + n] - cs[h:h + n]
        rj += abs(sm.OLS(nxt, sm.add_constant(np.column_stack([sa, sb]))).fit(cov_type='HAC', cov_kwds={'maxlags': lags}).tvalues[1]) > 1.96
    return rj / reps
reps = 300 if FAST else 2000
rates = [overlap5(31 + L, reps, L) for L in (4, 8)]
print('MC overlap h=5, n=503, two signals: HAC(4) reject %.3f, HAC(8) reject %.3f' % tuple(rates))
chk('problems-3 | items[2].parts[3].explain HAC rejects a true zero about one time in ten', all(0.06 < q < 0.14 for q in rates), 'HAC(4) %.3f, HAC(8) %.3f' % tuple(rates))

# ---------------------------------------------------------------- code widgets: wrong programs through the page's test logic
# A local copy of the page harness (js/engine/widgets/code.js: setup, call, compare isclose / equal / raises with subclasses).
# The page itself was run with `grade-all --code --file` (0 failures); this part adds mutants for byKey lines.
import warnings
warnings.simplefilter('ignore')


def _same(a, e, cmp_):
    if cmp_ == 'equal':
        return a == e
    if isinstance(a, bool) or isinstance(e, bool):
        return a == e
    if isinstance(a, (int, float)) and isinstance(e, (int, float)):
        return math.isclose(a, e, rel_tol=1e-9, abs_tol=1e-9)
    if isinstance(a, (list, tuple)) and isinstance(e, (list, tuple)):
        return len(a) == len(e) and all(_same(u, v, cmp_) for u, v in zip(a, e))
    if isinstance(a, dict) and isinstance(e, dict):
        return a.keys() == e.keys() and all(_same(a[k], e[k], cmp_) for k in a)
    return a == e


def first_fail(src, w):
    """0 if every test passes, -1 if the code does not load, else the number of the first failing test."""
    g = {}
    try:
        exec((w.get('prelude') or '') + '\n' + src, g)
    except Exception:
        return -1
    for i, t in enumerate(w['tests'], 1):
        try:
            if t.get('setup'):
                exec(t['setup'], g)
            if t.get('compare') == 'raises':
                try:
                    eval(t['call'], g)
                    return i
                except Exception as x:
                    if str(t['expect']).strip() not in [k.__name__ for k in type(x).__mro__]:
                        return i
                    continue
            if not _same(eval(t['call'], g), eval(str(t['expect']), dict(g)), t.get('compare', 'equal')):
                return i
        except Exception:
            return i
    return 0


def mutate(w, old, new):
    assert old in w['solution'], old
    return w['solution'].replace(old, new)


CODE = [('l4-reading-residuals', 'screens[8]'), ('l6-is-slope-zero', 'screens[9]'), ('l7-summary-table', 'screens[8]'), ('l8-alpha-and-beta', 'screens[10]'),
        ('l9-several-predictors', 'screens[4]'), ('l10-collinearity', 'screens[10]'), ('l11-assumptions-fail', 'screens[4]'), ('l12-matching-statsmodels', 'screens[2]'),
        ('l12-matching-statsmodels', 'screens[9]'), ('homework-1', 'items[5]'), ('homework-2', 'items[4]'), ('homework-2', 'items[8]'), ('homework-3', 'items[3]')]
MINE = {  # (file, path): [(old, new, first failing test)]
    ('l10-collinearity', 'screens[10]'): [('resid = target - A @ coef', 'resid = target - coef[0]', 1)],
    ('l12-matching-statsmodels', 'screens[2]'): [('/ (n - k - 1)', '/ n', 1), ('/ (n - k - 1)', '/ (n - 1)', 1)],
    ('l12-matching-statsmodels', 'screens[9]'): [('beta = XtX_inv @ X.T @ y', 'beta = XtX_inv @ X.T @ y * 1.01', 1),
                                                 ('p = 2 * stats.t.sf(np.abs(t), df)', 'p = stats.t.sf(np.abs(t), df)', 5),
                                                 ('F = ((sst - sse) / k) / (sse / df)', 'F = (sst - sse) / (sse / df)', 8)],
    ('homework-1', 'items[5]'): [("    if sxx == 0:\n        raise ValueError('every x is the same')\n", '', 7)],
    ('l6-is-slope-zero', 'screens[9]'): [('n - 2)', 'n - 1)', 1), ('abs(t)', 't', 4)],
    ('l8-alpha-and-beta', 'screens[10]'): [('y = np.array(rs, dtype=float) - rf', 'y = np.array(rs, dtype=float)', 2)],
}
for f_, path in CODE:
    it = get(f_, path); w = it['widget']; site = '%s | %s.widget' % (f_, path)
    chk(site + ' solution passes its tests', first_fail(w['solution'], w) == 0)
    st = first_fail(w['starter'], w)
    chk(site + ' starter fails', st != 0, 'starter first fails %d' % st)
    bk = it['feedback'].get('byKey', {})
    reached = {st}
    for mdecl in w.get('mutants', []):
        ff = first_fail(mdecl['source'], w)
        if f_ == 'homework-2' and mdecl['symptom'].startswith('no check for equal x'):
            # Native NumPy raises LinAlgError, a subclass of ValueError, so the mutant passes here. In the page's Pyodide the
            # singular solve raises nothing and the mutant fails test 11 as declared (grade-all --code, 0 failures). See the audit.
            chk(site + ' mutant "no check for equal x": native NumPy passes, page fails test 11', ff == 0, 'native first fail %d' % ff)
            reached.add(mdecl['test'])
            continue
        chk(site + ' declared mutant first fails test %d (%s)' % (mdecl['test'], mdecl['symptom'][:40]), ff == mdecl['test'], 'got %d' % ff)
        reached.add(ff)
    for old, new, want in MINE.get((f_, path), []):
        ff = first_fail(mutate(w, old, new), w)
        chk(site + ' mutant [%s -> %s] first fails test %d' % (old[:30].strip(), new[:30].strip(), want), ff == want, 'got %d' % ff)
        reached.add(ff)
    for key in bk:
        if key.startswith('test-'):
            chk(site + ' byKey.%s is reached by a wrong program' % key, int(key[5:]) in reached, 'reached %s' % sorted(reached))
# l12 screens[2].feedback.byKey.test-1 names the two wrong last numbers
w = get('l12-matching-statsmodels', 'screens[2].widget')
for new in ('/ n', '/ (n - 1)'):
    g = {}; exec(mutate(w, '/ (n - k - 1)', new), g); exec(w['tests'][0]['setup'], g)
    last = eval(w['tests'][0]['call'], g)[-1]
    has('l12-matching-statsmodels', 'screens[2].feedback.byKey.test-1', '%.4f' % last)

# ---------------------------------------------------------------- Durbin-Watson sees lag 1 only (l11 screens[3] says so; l7 steps[5] does not)
rg = np.random.default_rng(7); ds = []; r2s = []
for _ in range(400 if FAST else 2000):
    u = rg.standard_normal(260); e = np.zeros(260)
    for t_ in range(2, 260):
        e[t_] = 0.6 * e[t_ - 2] + u[t_]
    e = e[60:]; ds.append(dw(e)); r2s.append(np.corrcoef(e[2:], e[:-2])[0, 1])
print('MC lag-2 AR(0.6), n = 200: mean d %.2f, mean lag-2 correlation %.2f' % (np.mean(ds), np.mean(r2s)))
chk('l11-assumptions-fail | screens[3].prose correlation at longer lags alone can leave d near 2', abs(np.mean(ds) - 2) < 0.1 and np.mean(r2s) > 0.5 and 'longer lags' in get('l11-assumptions-fail', 'screens[3].prose'))
cap = get('l7-summary-table', 'screens[2].steps[5].caption')
sent = [q for q in re.split(r'(?<=[.:]) ', cap) if 'Durbin-Watson' in q][0]
chk('l7-summary-table | screens[2].steps[5].caption Durbin-Watson near 2 is qualified to neighbouring residuals (lag 1)',
    bool(re.search(r'neighbour|lag|first-order|day to day|next', sent)), sent)

print('%d checks, %d failed' % (count, len(fails)))
sys.exit(1 if fails else 0)
