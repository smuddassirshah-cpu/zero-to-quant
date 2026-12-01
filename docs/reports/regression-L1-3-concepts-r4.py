#!/usr/bin/env python3
"""Concept audit, regression L1 to L3, round 4 (blind).

Run from the repo root with the venv Python:
    python docs/reports/regression-L1-3-concepts-r4.py

Every check loads a content file, pulls the string or value at a JSON path and tests it. Nothing is hard-coded but
the path and the pattern that finds the printed figure. Four parts:
  A  equation scan: every `a op b = c` chain inside $...$ in every string of the 22 files, the printed right-hand
     side tested at its printed precision against the left-hand side computed from the printed inputs;
     and every `a +/- b x c ... from X to Y` interval.
  B  figures recomputed from the item's own data (canvas points, test data, printed tables).
  C  Monte Carlo for the empirical claims (fixed seeds, fresh seeds beside the lesson's).
  D  code widgets: model solution, starter and wrong programs through the widget's own tests; which test each
     named mistake first fails, and whether each byKey.test-N line is reached.
Exit 0 on correct content. A check that fails because the content is wrong stays failing and is a finding.
"""
import json, math, os, re, sys, glob
import numpy as np
import scipy.stats as st
import statsmodels.api as sm
from statsmodels.stats.stattools import durbin_watson
from numpy.lib.stride_tricks import sliding_window_view as swv

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'regression')
FILES = sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, '*.json')) if not f.endswith('course.json'))
DOC = {f: json.load(open(os.path.join(ROOT, f + '.json'))) for f in FILES}
FAILS = []
N = [0]

def get(f, path):
    o = DOC[f]
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o

def check(ok, f, path, what):
    N[0] += 1
    if not ok:
        FAILS.append('FAIL %s | %s | %s' % (f, path, what))

def has(f, path, needle, what):
    s = get(f, path)
    check(isinstance(s, str) and needle in s, f, path, '%s: expected to find "%s"' % (what, needle))

def lacks(f, path, needle, what):
    s = get(f, path)
    check(isinstance(s, str) and needle not in s, f, path, what)

def val(f, path, expect, tol, what):
    v = get(f, path)
    check(isinstance(v, (int, float)) and abs(v - expect) <= tol, f, path, '%s: key %r, recomputed %.6g' % (what, v, expect))

def rd(x, d):
    """round half away from zero at d places, robust to binary noise"""
    q = 10 ** d
    return math.floor(abs(x) * q + 0.5 + 1e-9) / q * (1 if x >= 0 else -1)

def pts(c):
    p = c['params']['points']
    if isinstance(p[0], dict):
        p = [[q['x'], q['y']] for q in p]
    return np.array(p, float)

def ols(x, y):
    return sm.OLS(np.asarray(y, float), sm.add_constant(np.asarray(x, float))).fit()

# ---------------------------------------------------------------------------------------------------------------
# A. equation scan
# ---------------------------------------------------------------------------------------------------------------
SKIP_KEYS = ('starter', 'solution', 'source', 'setup', 'call', 'expect', 'prelude', 'check', 'expr', 'implicit', 'x', 'y')

def strings(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in SKIP_KEYS and isinstance(v, str):
                continue
            yield from strings(v, p + '.' + k if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from strings(v, '%s[%d]' % (p, i))
    elif isinstance(o, str):
        yield p, o

def to_py(s):
    t = s.strip().replace('{,}', '').replace('\\,', '').replace('\\!', '').replace('\\;', ' ')
    t = t.replace('−', '-').replace('\\%', '').replace('%', '').replace('£', '')
    t = t.replace('\\times', '*').replace('×', '*').replace('\\cdot', '*').replace('\\big', '').replace('\\left', '').replace('\\right', '')
    t = re.sub(r'\\(?:d|t)?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', t)
    t = re.sub(r'\\(?:d|t)?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', t)
    t = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', t)
    t = re.sub(r'\\sqrt\s*(\d+(?:\.\d+)?)', r'sqrt(\1)', t)
    t = re.sub(r'\^\{([^{}]*)\}', r'**(\1)', t)
    t = re.sub(r'\^(\d)', r'**\1', t)
    t = t.replace('{', '(').replace('}', ')')
    t = re.sub(r'(\d|\))\s*\(', r'\1*(', t)
    t = re.sub(r'\)\s*(\d)', r')*\1', t).strip()
    if not t or re.search(r'[A-Za-z_\\]', t.replace('sqrt', '')) or not re.fullmatch(r'[\d\.\s\+\-\*/\(\)sqrt]+', t):
        return None
    return t

def ndec(tok):
    m = re.fullmatch(r'\s*\(?\s*-?\d+(?:\.(\d+))?\s*\)?\s*', tok.replace('{,}', '').replace('−', '-'))
    return None if not m else len(m.group(1) or '')

def ev(e):
    try:
        return eval(e, {'sqrt': math.sqrt})
    except Exception:
        return None

n_eq = 0
for f in FILES:
    for p, s in strings(DOC[f]):
        for seg in re.findall(r'\$\$(.+?)\$\$|\$(.+?)\$', s, flags=re.S):
            seg = (seg[0] or seg[1]).replace('\\\\', ' ; ').replace('&', ' ')
            parts = re.split(r'=|\\approx|≈', seg)
            for a, b in zip(parts, parts[1:]):
                a0 = re.split(r'[;,]\s|\\quad|\\qquad|\\text', a)[-1]
                b0 = re.split(r'[;,]\s|\\quad|\\qquad|\\text', b)[0]
                # sqrt(expr) = sqrt(literal): compare what is under the root
                ma = re.fullmatch(r'\s*\\sqrt\{([^{}]*)\}\s*', a0); mb = re.fullmatch(r'\s*\\sqrt\{([^{}]*)\}\s*', b0)
                if ma and mb and ndec(mb.group(1)) is not None:
                    a0, b0 = ma.group(1), mb.group(1)
                pa, pb = to_py(a0), to_py(b0)
                if pa is None or pb is None:
                    continue
                va, vb, d = ev(pa), ev(pb), ndec(b0)
                if va is None or vb is None:
                    continue
                n_eq += 1
                if d is None:      # literal = expression, or expression = expression
                    da = ndec(a0)
                    tol2 = 0.5 * 10 ** (-da) * (1 + 1e-9) + 1e-12 if da is not None else 1.5e-3 * max(abs(va), 1e-9)
                    check(abs(va - vb) <= tol2, f, p, 'equation %s = %s: %.6g against %.6g' % (a0.strip(), b0.strip(), va, vb))
                    continue
                tol = 0.5 * 10 ** (-d) * (1 + 1e-9) + 1e-12
                ok = abs(va - vb) <= tol or abs(100 * va - vb) <= tol       # second form: a share printed as a percentage
                check(ok, f, p, 'printed arithmetic %s = %s: the left side is %.6g, which is %s at %d places' % (a0.strip(), b0.strip(), va, ('%.*f' % (d, rd(va, d))), d))

# intervals: a +/- b x c ... from X to Y
n_iv = 0
NUM = r'-?\d+(?:\.\d+)?'
IV = re.compile(r'\$(%s)\s*\\pm\s*(%s)(?:\s*\\times\s*(%s))?\$[^$]{0,40}?(?:from|gives)(?: about)?\s*\$?(%s)\$?\s*to\s*\$?(%s)\$?' % ((NUM,) * 5))
for f in FILES:
    for p, s in strings(DOC[f]):
        for m in IV.finditer(s.replace('−', '-')):
            c, h1, h2, lo, hi = m.groups()
            half = float(h1) * (float(h2) if h2 else 1.0)
            for printed, v, name in ((lo, float(c) - half, 'lower'), (hi, float(c) + half, 'upper')):
                d = len(printed.split('.')[1]) if '.' in printed else 0
                n_iv += 1
                check(abs(float(printed) - v) <= 0.5 * 10 ** (-d) + 1e-9, f, p,
                      'interval %s +/- %s%s: %s end is %.4f, which is %.*f at %d places, printed %s' % (c, h1, ' x ' + h2 if h2 else '', name, v, d, rd(v, d), d, printed))

# "v: $t^2 = a^2$" accept lines and their feedback
for f, base in (('l12-matching-statsmodels', 'screens[6]'), ('l7-summary-table', 'quiz[2]'), ('l12-matching-statsmodels', 'quiz[2]')):
    acc = get(f, base + '.widget.accept')
    m = re.search(r'^(-?\d+(?:\.\d+)?):.*?\(?(-?\d+(?:\.\d+)?)\)?\^2', acc)
    check(bool(m), f, base + '.widget.accept', 'accept line has the form "v: t^2 = a^2"')
    if m:
        v, a = m.group(1), float(m.group(2))
        d = len(v.split('.')[1]) if '.' in v else 0
        check(abs(float(v) - a * a) <= 0.5 * 10 ** (-d) + 1e-9, f, base + '.widget.accept',
              'printed arithmetic %s^2 = %s: the square is %.4f, which is %.*f at %d places' % (m.group(2), v, a * a, d, rd(a * a, d), d))

# ---------------------------------------------------------------------------------------------------------------
# B. figures recomputed from the item's own data
# ---------------------------------------------------------------------------------------------------------------
# l1: the eight days
f = 'l1-best-line'; p = pts(get(f, 'screens[0].canvas')); x, y = p.T; r = ols(x, y)
has(f, 'screens[0].explain.text', '%.2f' % r.ssr, 'least sum of squares'); val(f, 'screens[0].widget.value', r.ssr, 0.005, 'slider target')
has(f, 'screens[1].prose', '%.1f + %.1fx' % (r.params[0], r.params[1]), 'fitted line')
has(f, 'screens[3].widget.options[0].text', '(%.2f, %.2f)' % (x.mean(), y.mean()), 'point of means')
has(f, 'screens[3].widget.options[1].why', '%.2f' % ((y - y.mean()) ** 2).sum(), 'flat line sum of squares')
has(f, 'screens[3].explain.text', '%.2f' % ((y - 0.06 - 2 * x) ** 2).sum(), 'slope-2 line sum of squares')
check(abs((y - 0.06 - 2 * x).sum()) < 1e-9 and abs((y - 0.11 - x).sum()) < 1e-9, f, 'screens[3].hints[0].text', 'both named lines have residuals summing to 0')
has(f, 'screens[4].feedback.byKey.ls', '%.2f' % np.abs(r.resid).sum(), 'absolute residuals of the least squares line')
from scipy.optimize import linprog
n = len(x); lp = linprog(np.r_[0, 0, np.ones(n)], A_ub=np.r_[np.c_[-np.ones(n), -x, -np.eye(n)], np.c_[np.ones(n), x, -np.eye(n)]], b_ub=np.r_[-y, y], bounds=[(None, None)] * 2 + [(0, None)] * n)
has(f, 'screens[4].explain.text', '%.2f' % lp.fun, 'least absolute deviations score'); has(f, 'screens[4].explain.text', '%.3f + %.2fx' % (lp.x[0], lp.x[1]), 'LAD line')
check(int(np.sum(np.abs(y - lp.x[0] - lp.x[1] * x) < 1e-7)) == 2, f, 'screens[4].explain.text', 'the LAD line passes through exactly two days')
grid = min(np.abs(y - a - b * x).sum() for a in np.arange(-1, 1.0001, 0.05) for b in np.arange(-0.5, 2.5001, 0.05))
val(f, 'screens[4].widget.value', grid, 0.005, 'lowest absolute score on the slider grid')
has(f, 'screens[2].explain.text', 'misses by %.1f' % np.abs(r.resid).max(), 'largest residual'); check(int(np.argmax(np.abs(r.resid))) == 3, f, 'screens[2].explain.text', 'the news day is the largest residual')
coef = [float(v) for v in re.findall(r'-?\d+\.?\d*', get(f, 'screens[0].widget.check').replace(' - ', ' + -').replace('a*a', 'aa').replace('a*b', 'ab').replace('b*b', 'bb'))]
want = [(y ** 2).sum(), -2 * y.sum(), -2 * (x * y).sum(), n, 2 * x.sum(), (x ** 2).sum()]
check(np.allclose(coef, want, atol=5e-4), f, 'screens[0].widget.check', 'slider polynomial is the sum of squares of these eight days')

# l2 and l3: the five days
f = 'l2-slope-formula'; p = pts(get(f, 'screens[0].canvas')); x, y = p.T; r = ols(x, y)
sxy = ((x - x.mean()) * (y - y.mean())).sum(); sxx = ((x - x.mean()) ** 2).sum(); syy = ((y - y.mean()) ** 2).sum(); rr = sxy / math.sqrt(sxx * syy)
val(f, 'screens[0].widget.value', r.ssr, 0.005, 'least sum'); has(f, 'screens[5].explain.text', '%.3f' % rr, 'correlation')
val(f, 'screens[7].widget.answer', sxy / syy, 1e-9, 'reverse slope'); has(f, 'screens[7].explain.text', '%.3f' % (sxy * sxy / (sxx * syy)), 'b times d')
p8 = pts(get(f, 'screens[8].canvas')); check(abs(((p8[:, 0] - p8[:, 0].mean()) * (p8[:, 1] - p8[:, 1].mean())).sum()) < 1e-9 and abs(p8[:, 1].mean() - 0.6) < 1e-9, f, 'screens[8].prose', 'U points: S_xy = 0 and mean 0.6')
f = 'l3-how-much-explained'
has(f, 'screens[0].explain.text', '%.1f' % (100 * r.rsquared), 'share removed'); val(f, 'screens[1].widget.answer', r.ess, 1e-6, 'SSR')
has(f, 'screens[1].feedback.byKey.raw', '%.1f' % (r.fittedvalues ** 2).sum(), 'raw squares of the fitted values')
has(f, 'screens[5].widget.options[2].why', '%.1f' % ((p8[:, 1] - 0.6) ** 2).sum(), 'SST of the U')
c = get(f, 'screens[6].canvas'); lv, rt = pts(c['left']), pts(c['right'])
has(f, 'screens[6].prose', '%.2f' % ols(lv[:, 0], lv[:, 1]).rsquared, 'R squared in levels'); has(f, 'screens[6].prose', '%.2f' % ols(rt[:, 0], rt[:, 1]).rsquared, 'R squared in returns')
check(len(lv) == 61 and np.abs(100 * (lv[1:] / lv[:-1] - 1) - rt).max() < 0.011, f, 'screens[6].canvas', 'the plotted returns are the returns of the plotted levels, 61 days')
s8 = pts(get(f, 'screens[8].canvas')); r8 = ols(s8[:, 0], s8[:, 1])
check(len(s8) == 80 and abs(r8.rsquared - 0.01) < 0.0005 and r8.params[1] > 0, f, 'screens[8].prose', '80 days, R squared 0.01, positive slope')
# quiz 2: with n = 4, |r| is uniform, so a high R squared by chance is common
check(abs(2 * st.t.sf(math.sqrt(0.81 * 2 / 0.19), 2) - 0.10) < 1e-9, f, 'quiz[2].explain.text', 'P(R^2 >= 0.81 | n = 4, no relation) is exactly 0.10')

# l4
f = 'l4-reading-residuals'; p = pts(get(f, 'screens[0].canvas')); r = ols(p[:, 0], p[:, 1])
has(f, 'screens[0].prose', '%.2f' % r.rsquared, 'R squared'); check(np.abs(np.round(r.resid, 2) - pts(get(f, 'screens[1].canvas'))[:, 1]).max() < 0.0051, f, 'screens[1].canvas', 'plotted residuals are the fit\'s residuals')
check(list(np.sign(np.round(r.resid, 4))) == [-1, -1, 1, 1, 1, 1, 1, -1], f, 'screens[0].widget.options[1].why', 'two below, five above, one below')
q = pts(get(f, 'screens[2].canvas')); check(abs(q[:, 1].sum()) < 1e-9 and abs(np.corrcoef(q.T)[0, 1]) < 0.01, f, 'screens[2].canvas', 'funnel residuals sum to 0 and do not trend')
q = pts(get(f, 'screens[4].canvas')); r0 = ols(q[:, 0], q[:, 1]); q2 = q.copy(); q2[6, 0] = 12; r1 = ols(q2[:, 0], q2[:, 1])
has(f, 'screens[4].hints[2].text', '%.3f' % r0.params[1], 'slope with the block at 3.5'); has(f, 'screens[4].hints[2].text', '%.3f' % abs(r1.params[1]), 'slope with the block at 12')
check(abs(q[:6, 0].mean() - 3.5) < 1e-9 and abs(ols(q[:6, 0], q[:6, 1]).params[1] - r0.params[1]) < 1e-9, f, 'screens[4].widget.options[3].why', 'a point at the mean leaves the slope unchanged')
c = get(f, 'screens[5].canvas'); ra, rb = [ols(pts(c[k])[:, 0], pts(c[k])[:, 1]) for k in ('left', 'right')]
check(abs(ra.rsquared - 0.90) < 0.005 and abs(rb.rsquared - 0.90) < 0.005, f, 'screens[5].prose', 'both fits have R squared 0.90')
check(list(np.sign(rb.resid)) == [-1, -1, 1, 1, 1, 1, -1, -1], f, 'screens[5].hints[2].text', 'Fit B: below, above, below')
q = pts(get(f, 'screens[7].canvas')); check(len(q) == 22 and abs(q[:, 1].sum()) < 0.02 and abs(np.corrcoef(q.T)[0, 1]) < 0.01, f, 'screens[7].canvas', '22 residuals, mean 0, no trend')
big = np.abs(q[:, 1]) > 1; check(np.all(np.abs(q[big, 0]) >= 3), f, 'screens[7].hints[1].text', 'the biggest residuals are on days the market moved 3% or more')

# l5
f = 'l5-how-sure'; p = pts(get(f, 'screens[0].canvas')); r = ols(p[:, 0], p[:, 1]); sxx = ((p[:, 0] - 5.5) ** 2).sum()
has(f, 'screens[0].prose', 'slope %.2f' % r.params[1], 'fitted slope'); has(f, 'screens[3].widget.accept', '%.3f' % r.ssr, 'SSE')
val(f, 'screens[3].widget.answer', math.sqrt(r.scale), 0.0005, 's'); val(f, 'screens[4].widget.answer', r.bse[1], 0.0002, 'SE of the slope')
has(f, 'screens[9].prose', '%.3f' % r.bse[0], 'SE of the intercept'); has(f, 'screens[4].prose', '%.1f' % sxx, 'S_xx')
h = np.array(get(f, 'screens[2].canvas')['params']['data'])
check(len(h) == 1000 and abs(h.std(ddof=1) - 0.11) < 0.005 and abs(1 / math.sqrt(sxx) - 0.110) < 0.0005, f, 'screens[2].explain.canvas', '1,000 slopes with sd 0.11; exact 0.110')
has(f, 'screens[2].explain.text', 'about %.1f standard errors' % rd(0.16 / 0.11, 1), 'first fit in simulated standard errors'); has(f, 'screens[4].explain.text', '%.1f standard errors' % rd(0.16 / 0.121, 1), 'first fit in its own standard errors')
q = pts(get(f, 'screens[5].canvas')); has(f, 'screens[5].prose', '%.2f' % math.sqrt(ols(q[:, 0], q[:, 1]).scale), 's of the 40-point draw')
q = pts(get(f, 'screens[10].canvas')); r60 = ols(q[:, 0], q[:, 1])
check(len(q) == 60 and abs(r60.params[1] - 1.30) < 0.005 and abs(r60.ssr - 3480) < 1 and abs(((q[:, 0] - q[:, 0].mean()) ** 2).sum() - 950) < 1, f, 'screens[10].prose', '60 months: beta 1.30, S_xx 950, SSE 3,480')
has(f, 'quiz[2].explain.text', 'about a quarter', 'two-sided chance of 1.2 standard errors'); check(abs(2 * st.t.sf(1.2, 58) - 0.25) < 0.02, f, 'quiz[2].explain.text', 'P(|t_58| > 1.2) is about a quarter')
has(f, 'screens[7].explain.text', '%.0f%%' % (100 * (1 - math.sqrt(2 / 3))), 'understatement from dividing by 3')

# l6
f = 'l6-is-slope-zero'; p = pts(get(f, 'screens[0].canvas')); r = ols(p[:, 0], p[:, 1])
check(abs(r.params[1] - 0.30) < 0.005 and abs(r.bse[1] - 0.20) < 0.005, f, 'screens[0].prose', '12 months: slope 0.30, SE 0.20')
val(f, 'screens[1].widget.answer', 2 * st.t.sf(1.5, 10), 0.0002, 'two-sided p'); has(f, 'screens[3].prose', '%.3f' % st.t.ppf(0.975, 10), 't cut-off, 10 df')
has(f, 'screens[4].explain.text', '%.3f' % (2 * st.t.sf(1.2, 58)), 'p for beta = 1'); has(f, 'screens[5].canvas.state.caption', '%.2f' % st.t.ppf(0.975, 1), 't cut-off, 1 df')
has(f, 'screens[5].widget.options[0].text', '%.3f' % (2 * st.t.sf(4, 1)), 'p with 1 df'); has(f, 'screens[5].widget.options[2].text', '%.5f' % (2 * st.norm.sf(4)), 'normal p beyond 4')
has(f, 'screens[6].prose', '%.3f' % (2 * st.t.sf(0.4 / 0.3, 22)), 'p, 24 months')
tc = st.t.ppf(0.975, 22); has(f, 'screens[6].prose', '$%.2f$ to $%.2f$' % (0.4 - tc * 0.3, 0.4 + tc * 0.3), '95% interval, 24 months')
pw = st.nct.sf(tc, 22, 0.4 / 0.3) + st.nct.cdf(-tc, 22, 0.4 / 0.3)
has(f, 'screens[6].explain.text', 'about a quarter', 'power'); check(abs(pw - 0.25) < 0.03, f, 'screens[6].explain.text', 'power against a true slope of 0.40 is about a quarter (%.3f)' % pw)
has(f, 'quiz[2].widget.options[0].text', '%.3f' % (2 * st.t.sf(3, 58)), 'p for the utility'); has(f, 'quiz[3].prose', '%.4f' % st.t.sf(2.5, 30), 'one tail of t_30')
has(f, 'screens[9].explain.text', 'One no-skill strategy in seven', 'p as odds'); check(abs(1 / (2 * st.t.sf(1.5, 34)) - 7) < 0.1, f, 'screens[9].explain.text', 'p = 0.143 is one in seven')

# l7: the summary against statsmodels on the lesson's 60 hours
f = 'l7-summary-table'; ns = {}; exec(get(f, 'screens[8].widget.tests[3].setup'), ns); x, y = np.array(ns['x']), np.array(ns['y'])
r = ols(x, y); L = get(f, 'screens[0].canvas')['params']['lines']; T = '\n'.join(L)
lo, hi = r.conf_int()[1]; lo0, hi0 = r.conf_int()[0]
from statsmodels.stats.stattools import omni_normtest, jarque_bera
om = omni_normtest(r.resid); jb = jarque_bera(r.resid)
for name, s in (('R-squared', '%.3f' % r.rsquared), ('Adj', '%.3f' % r.rsquared_adj), ('F', '%.3f' % r.fvalue), ('Prob F', '%.5f' % r.f_pvalue), ('LL', '%.2f' % r.llf),
                ('AIC', '%.1f' % r.aic), ('BIC', '%.1f' % r.bic), ('const row', '%.4f    %.3f   %.3f  %.3f   %.3f   %.3f' % (r.params[0], r.bse[0], r.tvalues[0], r.pvalues[0], lo0, hi0)),
                ('signal row', '%.4f    %.3f   %.3f  %.3f    %.3f   %.3f' % (r.params[1], r.bse[1], r.tvalues[1], r.pvalues[1], lo, hi)),
                ('Omnibus', '%.3f' % om[0]), ('Prob(Omnibus)', '%.3f' % om[1]), ('DW', '%.3f' % durbin_watson(r.resid)), ('JB', '%.3f' % jb[0]), ('Prob(JB)', '%.3f' % jb[1]),
                ('Skew', '%.3f' % jb[2]), ('Kurtosis', '%.3f' % jb[3]), ('Cond', '%.2f' % r.condition_number)):
    check(s in T, f, 'screens[0].canvas.params.lines', 'summary %s: statsmodels gives %s' % (name, s))
has(f, 'screens[2].steps[5].caption', '%.2f bp' % math.sqrt(r.scale), 'residual standard error')
has(f, 'screens[1].explain.text', '%.4f \\times %.4f' % (st.t.ppf(0.975, 58), r.bse[1]), 'interval ingredients')
r0 = sm.OLS(y, x).fit(); T0 = '\n'.join(get(f, 'screens[6].canvas')['params']['lines']); lo, hi = r0.conf_int()[0]
for name, s in (('R2 uncentred', '%.3f' % r0.rsquared), ('adj', '%.3f' % r0.rsquared_adj), ('F', '%.3f' % r0.fvalue), ('Prob F', '%.5f' % r0.f_pvalue), ('LL', '%.2f' % r0.llf),
                ('AIC', '%.1f' % r0.aic), ('BIC', '%.1f' % r0.bic), ('row', '%.4f    %.3f   %.3f  %.3f    %.3f   %.3f' % (r0.params[0], r0.bse[0], r0.tvalues[0], r0.pvalues[0], lo, hi)),
                ('DW', '%.3f' % durbin_watson(r0.resid))):
    check(s in T0, f, 'screens[6].canvas.params.lines', 'no-constant summary %s: statsmodels gives %s' % (name, s))
# the factor table (no data shipped): internal consistency
F3 = get(f, 'screens[9].canvas')['params']['lines']; T3 = '\n'.join(F3)
pF = float(re.search(r'Prob \(F-statistic\):\s*(\S+)', T3).group(1))     # F is printed to 4 figures, so its p is known only to a range
check(st.f.sf(253.55, 3, 56) - 5e-35 <= pF <= st.f.sf(253.45, 3, 56) + 5e-35, f, 'screens[9].canvas.params.lines', 'Prob (F) lies in the range that F = 253.5 (to 4 figures) allows')
check('%.1f' % (2 * 91.161 + 8) in T3 and '%.1f' % (2 * 91.161 + 4 * math.log(60)) in T3, f, 'screens[9].canvas.params.lines', 'AIC and BIC from the log-likelihood')
has(f, 'screens[3].explain.text', 'exceeds 1', 'adjusted R squared rises when |t| > 1')
for tt in (0.9, 1.1):       # adding one predictor with partial t: R2 new = 1 - (1 - R2)/(1 + t^2/df)
    n_, k_, R2 = 60, 2, 0.3; R2n = 1 - (1 - R2) / (1 + tt * tt / (n_ - k_ - 2))
    adj = lambda R, k: 1 - (1 - R) * (n_ - 1) / (n_ - k - 1)
    check((adj(R2n, k_ + 1) > adj(R2, k_)) == (tt > 1), f, 'summary.formula.note', 'adjusted R squared rises exactly when |t| > 1 (t = %.1f)' % tt)

# l8: the 36 months
f = 'l8-alpha-and-beta'; p = pts(get(f, 'screens[0].canvas')); x, y = p.T; r = ols(x, y); sxx = ((x - x.mean()) ** 2).sum()
has(f, 'screens[0].prose', '%.2f + %.2fx' % (r.params[0], r.params[1]), 'fitted line'); has(f, 'screens[4].prose', '%.2f' % sxx, 'S_xx'); has(f, 'screens[4].prose', '= %.0f' % r.ssr, 'SSE')
has(f, 'screens[6].prose', '%.2f%% a month' % r.bse[0], 'SE of alpha'); has(f, 'screens[6].explain.text', '%.2f' % r.pvalues[0], 'p of alpha')
val(f, 'screens[4].widget.answer', 1.44 * 708.81 / (1.44 * 708.81 + 850), 0.0002, 'R squared from the printed inputs')
has(f, 'screens[7].explain.text', '%.2f' % ols(x + 0.4, y + 0.4).params[0], 'raw intercept on the data')
has(f, 'screens[9].feedback.correct', '%.2f' % (2 * st.t.sf(0.75, 34)), 'p of the fund'); has(f, 'quiz[3].widget.options[0].text', '%.2f' % (2 * st.t.sf(0.30 / (1.5 / math.sqrt(60)), 58)), 'p of the quiz fund')
has(f, 'screens[6].feedback.byKey.skill', 'three times in four', 'p of 0.77 in words')
ci = r.conf_int()[0]; has(f, 'screens[6].widget.options[0].text', '$%.2f$ to $%.2f$' % (ci[0], ci[1]), 'interval on the data (option, hedged "about")')

# l9: six days
f = 'l9-several-predictors'; ns = {}; exec(get(f, 'screens[4].widget.tests[0].setup'), ns); x1, x2, y = [np.array(ns[k], float) for k in ('x1', 'x2', 'y')]
X = np.column_stack([np.ones(6), x1, x2]); b = np.linalg.solve(X.T @ X, X.T @ y); sse = ((y - X @ b) ** 2).sum(); sst = ((y - y.mean()) ** 2).sum()
has(f, 'screens[1].feedback.correct', '%.2f' % sse, 'least squared misses'); has(f, 'screens[6].prose', '%.2f' % sst, 'SST'); has(f, 'screens[6].prose', '%.4f' % (1 - sse / sst), 'R squared')
check(np.allclose(X.T @ X, get(f, 'screens[4].canvas')['params']['matrices'][0]['rows']) and np.allclose(X.T @ y, np.ravel(get(f, 'screens[4].canvas')['params']['matrices'][2]['rows'])), f, 'screens[4].canvas', 'X^T X and X^T y')
d = ((x1 - x1.mean()) * (x2 - x2.mean())).sum() / ((x1 - x1.mean()) ** 2).sum(); bs = ols(x1, y).params[1]
has(f, 'screens[7].prose', '%.2f' % abs(bs), 'slope on trades alone'); has(f, 'screens[7].explain.text', '%.3f' % abs(d), 'delta'); check(abs(bs - (b[1] + b[2] * d)) < 1e-9, f, 'screens[8].widget.lines[2].text', 'short slope = b1 + b2 delta exactly')
# the centred cross-product is -8 (r = -0.956): the raw 34 does not measure how the predictors move together
cxy = ((x1 - x1.mean()) * (x2 - x2.mean())).sum()
check(cxy < 0 and (x1 * x2).sum() == 34, f, 'screens[3].explain.text', 'raw sum 34, centred sum %.0f' % cxy)
lacks(f, 'screens[3].explain.text', 'The off-diagonal 34 measures how the two predictors move together',
      'the raw sum of products 34 is said to measure how the predictors move together; centred it is %.0f (r = %.3f): they move oppositely' % (cxy, np.corrcoef(x1, x2)[0, 1]))

# l10
f = 'l10-collinearity'
has(f, 'screens[6].canvas.params.lines[4]', '%.6f' % st.f.sf(8.299, 2, 117), 'Prob (F)'); T = '\n'.join(get(f, 'screens[6].canvas')['params']['lines'])
check('%.3f' % (2 * st.t.sf(1.682, 117)) in T and '%.3f' % (2 * st.t.sf(0.443, 117)) in T, f, 'screens[6].canvas.params.lines', 'p-values of the two t statistics')
rows = get(f, 'screens[9].canvas')['params']['rows']
for i in (0, 1, 3):
    t = float(rows[i][2]); check(abs(t * t / (t * t + 118) - float(rows[i][3])) < 0.0006, f, 'screens[9].canvas.params.rows[%d]' % i, 'R squared = t^2/(t^2 + 118)')
ell = get(f, 'screens[1].canvas')['params']['functions'][0]['implicit']; check('%.4f' % (st.chi2.ppf(0.95, 2) * 0.01) in ell, f, 'screens[1].canvas', '95% ellipse constant 5.991 x 0.01')
ns = {}; exec(get(f, 'screens[10].widget.tests[0].setup'), ns); cap = get(f, 'screens[10].widget.tests[3].call')
has(f, 'quiz[1].explain.text', '%.2f' % math.sqrt(1 - 1 / 9), 'correlation behind a VIF of 9')
G = np.array([[float(v) for v in row] for row in get(f, 'screens[5].canvas')['params']['matrices'][1]['rows']]); Xc = np.array([[float(v) for v in row] for row in get(f, 'screens[5].canvas')['params']['matrices'][0]['rows']])
check(np.allclose(Xc.T @ Xc, G) and abs(np.linalg.det(G)) < 1e-9, f, 'screens[5].canvas', 'X^T X of the copied signal is singular')

# l11
f = 'l11-assumptions-fail'; p = pts(get(f, 'screens[0].canvas')); r = ols(p[:, 0], p[:, 1]); e = np.abs(r.resid)
has(f, 'screens[0].prose', '%.2f + %.3fx' % (r.params[0], r.params[1]), 'fitted line'); check(sorted(np.argsort(e)[-3:]) == [8, 10, 11], f, 'screens[0].widget.answer', 'three largest misses')
has(f, 'screens[0].hints[2].text', '%.2f, %.2f and %.2f' % (e[8], e[10], e[11]), 'the three misses')
q = pts(get(f, 'screens[1].canvas')); es = np.r_[q[:, 0], q[-1, 1]]
has(f, 'screens[1].explain.text', '%.2f' % ols(q[:, 0], q[:, 1]).params[1], 'slope of today on yesterday'); has(f, 'screens[1].explain.text', '%.2f' % durbin_watson(es), 'Durbin-Watson'); check(len(es) == 41, f, 'screens[1].prose', '41 days')
ev8 = np.array(get(f, 'screens[3].canvas')['params']['series'][0]['values']); val(f, 'screens[3].widget.answer', durbin_watson(ev8), 0.0006, 'Durbin-Watson of the eight')
ns = {}; exec(get(f, 'screens[4].widget.prelude'), ns); rs = ols(ns['sig'], ns['ret']); es = np.array(get(f, 'screens[4].canvas')['params']['series'][0]['values'])
has(f, 'screens[4].prose', '%.2f' % durbin_watson(rs.resid), 'd of the slow signal'); check(np.abs(np.round(rs.resid, 2) - es).max() < 0.0051, f, 'screens[4].canvas', 'plotted residuals are the fit\'s')
hac = sm.OLS(np.array(ns['ret']), sm.add_constant(np.array(ns['sig']))).fit(cov_type='HAC', cov_kwds={'maxlags': 5})
has(f, 'screens[4].explain.text', 'from %.2f to %.2f' % (rs.tvalues[1], hac.tvalues[1]), 't before and after HAC')
has(f, 'screens[5].prose', '%.2f' % durbin_watson(np.array(get(f, 'screens[5].canvas')['params']['series'][0]['values'])), 'd of the monthly residuals')
has(f, 'screens[6].explain.text', '%.2f' % (2 * st.norm.sf(0.1970 / 0.116)), 'HAC p-value'); has(f, 'quiz[1].explain.text', '%.2f' % (1 - 1.1 / 2), 'rho from d')

# l12: the 15 months
f = 'l12-matching-statsmodels'; ns = {}; exec(get(f, 'screens[2].widget.tests[0].setup'), ns); mk, va, y = [np.array(ns[k], float) for k in ('mkt', 'value', 'y')]
X = sm.add_constant(np.column_stack([mk, va])); r = sm.OLS(y, X).fit(); T = '\n'.join(get(f, 'screens[0].canvas')['params']['lines'])
for name, s in (('R2', '%.3f' % r.rsquared), ('adj', '%.3f' % r.rsquared_adj), ('F', '%.2f' % r.fvalue), ('Prob F', '%.6f' % r.f_pvalue)) + tuple(
        ('row %d' % i, '%.4f    %.3f  %.3f   %.3f' % (r.params[i], r.bse[i], r.tvalues[i], r.pvalues[i])) for i in range(3)):
    check(s in T, f, 'screens[0].canvas.params.lines', 'summary %s: statsmodels gives %s' % (name, s))
has(f, 'screens[0].prose', '%.3f' % r.ssr, 'SSE'); has(f, 'screens[0].prose', '%.4f' % r.scale, 'scale')
has(f, 'screens[2].feedback.byKey.test-1', '%.4f or %.4f' % (r.ssr / 15, r.ssr / 14), 'what a learner sees after dividing by n or n - 1')
V = np.linalg.inv(X.T @ X); M = get(f, 'screens[3].canvas')['params']['matrices'][0]['rows']
check(np.allclose([[float(v.replace('−', '-')) for v in row] for row in M], V, atol=6e-6), f, 'screens[3].canvas', '(X^T X)^-1')
rows = get(f, 'screens[5].canvas')['params']['rows']; check([rows[0][1], rows[1][1], rows[2][1]] == ['%.3f' % r.ess, '%.3f' % r.ssr, '%.3f' % r.centered_tss], f, 'screens[5].canvas', 'sums of squares')
r1 = ols(mk, y); rows = get(f, 'screens[6].canvas')['params']['rows']
check(rows[1][1:] == ['%.4f' % r1.params[1], '%.3f' % r1.bse[1], '%.3f' % r1.tvalues[1], '%.6f' % r1.pvalues[1]], f, 'screens[6].canvas', 'market-only row')
val(f, 'screens[6].widget.answer', r1.fvalue, 0.006, 'F the summary prints')
has(f, 'screens[10].widget.options[0].text', '%.4f' % (2 * st.t.sf(3.10, 11)), 't_11 p-value'); check('%.4f' % (2 * st.norm.sf(3.10)) == get(f, 'screens[10].canvas')['params']['rows'][0][4], f, 'screens[10].canvas', 'the vendor p is the normal one')
has(f, 'quiz[3].explain.text', '%.4f' % (2 * st.t.sf(2.2, 7)), 't_7 p'); has(f, 'quiz[3].explain.text', '%.4f' % (2 * st.norm.sf(2.2)), 'normal p')
check(st.f.sf(4.444, 3, 40) < 0.01, f, 'quiz[1].explain.text', 'F = 4.444 on 3 and 40 is significant at 1%')

# sets
f = 'review-2'; has(f, 'items[8].feedback.correct', '%.3f' % (2 * st.t.sf(1.2 / (1 / math.sqrt(5)), 2)), 'p on 2 df'); has(f, 'items[2].explain.text', '%.3f' % (2 * st.t.sf(3, 30)), 'p on 30 df'); has(f, 'items[3].explain.text', '%.3f' % (2 * st.t.sf(2.5, 248)), 'p on 248 df')
f = 'review-3'; has(f, 'items[7].explain.text', '%.3f' % st.f.sf(3.0, 4, 35), 'p of F = 3 on 4 and 35')
f = 'homework-2'; has(f, 'items[7].model', '%.2f' % (2 * st.t.sf(0.35 / 0.29, 46)), 'p of the manager\'s alpha'); has(f, 'items[7].prompt', '%.3f' % st.t.ppf(0.975, 46), 't cut-off on 46 df')
rows = get(f, 'items[2].canvas')['params']['rows']; check(all(r_[1] == '%.3f' % st.t.ppf(0.975, int(r_[0])) for r_ in rows), f, 'items[2].canvas', 't table')
f = 'problems-2'; has(f, 'items[1].parts[3].question', '%.3f' % st.t.ppf(0.975, 40), 't cut-off 40 df'); has(f, 'items[3].parts[3].question', '%.3f' % st.t.ppf(0.975, 48), 't cut-off 48 df'); has(f, 'items[0].parts[2].explain.text', '%.3f' % st.t.ppf(0.975, 16), 't cut-off 16 df')
f = 'review-1'; q = pts(get(f, 'items[6].canvas'))
check(abs(q[:, 1].sum()) < 1e-9 and abs(np.corrcoef(q.T)[0, 1]) < 0.01, f, 'items[6].canvas', 'U residuals sum to 0 and do not trend')
# a U (above the line at both ends) means costs sit ABOVE the line at the small end; they do not "rise faster" there
lacks(f, 'items[6].widget.options[0].text', 'costs rise faster than a straight line allows at both ends',
      'residuals %+.2f at the smallest size and %+.2f at the largest: costs are above the line at both ends, but a convex curve rises more slowly than the line at the small end' % (q[0, 1], q[-1, 1]))
f = 'problems-3'; e7 = np.array([0.20, 0.30, 0.25, 0.10, -0.10, -0.20, -0.25, -0.30])
has(f, 'items[3].prose', '0.20, 0.30, 0.25, 0.10, $-0.10$, $-0.20$ and $-0.25$', 'residuals as tested'); val(f, 'items[3].parts[2].widget.answer', durbin_watson(e7), 0.0001, 'd over 8 weeks')
has(f, 'items[3].parts[3].explain.text', '%.2f' % ((e7[1:] * e7[:-1]).sum() / (e7 ** 2).sum()), 'lag-1 correlation worked directly')
f = 'homework-3'
for h, path, pat in ((21, 'items[7].model', r'\\approx (\d\.\d)\$\. For signals'), (10, 'items[4].widget.accept', r'= (\d\.\d+)\$')):
    m = re.search(pat, get(f, path)); fac = math.sqrt(1 + 2 * sum((1 - j / h) ** 2 for j in range(1, h)))
    check(bool(m) and abs(float(m.group(1)) - fac) < 0.06, f, path, 'overlap factor for h = %d is %.3f' % (h, fac))

# ---------------------------------------------------------------------------------------------------------------
# C. Monte Carlo
# ---------------------------------------------------------------------------------------------------------------
def funnel(seed, reps=4000, n=100):
    rng = np.random.default_rng(seed); b = np.empty(reps); se = np.empty(reps); hc = np.empty(reps)
    for i in range(reps):
        x = rng.standard_normal(n); y = 0.3 + 1.2 * x + rng.standard_normal(n) * 0.5 * (0.5 + abs(x))
        X = np.column_stack([np.ones(n), x]); A = np.linalg.inv(X.T @ X); be = A @ X.T @ y; e = y - X @ be
        b[i] = be[1]; se[i] = math.sqrt(e @ e / (n - 2) * A[1, 1]); hc[i] = math.sqrt((A @ ((X * e[:, None] ** 2).T @ X) @ A * n / (n - 2))[1, 1])
    tc = st.t.ppf(0.975, n - 2)
    return b.mean(), b.std(), se.mean(), hc.mean(), np.mean(abs(b - 1.2) < tc * se), np.mean(abs(b - 1.2) < tc * hc)

f = 'l11-assumptions-fail'; vals = get(f, 'screens[2].canvas')['state']['values']; capt = get(f, 'screens[2].canvas')['state']['caption']
cov = [int(v) / 100 for v in re.findall(r'(\d+)%', capt)][-2:]
for seed in (11, 101, 102):       # the lesson's seed and two fresh ones
    m, sd, se, hc, c1, c2 = funnel(seed)
    check(abs(m - 1.2) < 0.006, f, 'screens[2].prose', 'seed %d: slope unbiased under a funnel (mean %.4f)' % (seed, m))
    check(abs(sd - vals['true']) < 0.005 and abs(se - vals['naive']) < 0.003 and abs(hc - vals['hc']) < 0.004, f, 'screens[2].canvas.state.values', 'seed %d: spread %.3f, usual %.3f, HC1 %.3f' % (seed, sd, se, hc))
    check(abs(c1 - cov[0]) < 0.025 and abs(c2 - cov[1]) < 0.02, f, 'screens[2].canvas.state.caption', 'seed %d: coverage %.3f and %.3f' % (seed, c1, c2))
has(f, 'screens[2].explain.text', '%.0f%% too small' % (100 * (1 - vals['naive'] / vals['true'])), 'usual SE too small by')

def overlap(seed, reps, n, h, lags, two=False):
    rng = np.random.default_rng(seed); tn = np.empty(reps); th = np.empty(reps)
    for i in range(reps):
        s = swv(rng.standard_normal(n + 2 * h), h).sum(1); y = s[h:h + n]
        if two:
            X = sm.add_constant(np.column_stack([swv(rng.standard_normal(n + 2 * h), h).mean(1)[:n], swv(rng.standard_normal(n + 2 * h), h).mean(1)[:n]]))
        else:
            X = sm.add_constant(s[:n])
        mod = sm.OLS(y, X); tn[i] = mod.fit().tvalues[1]; th[i] = mod.fit(cov_type='HAC', cov_kwds={'maxlags': lags}).tvalues[1]
    return tn.std(), np.mean(abs(tn) > 1.96), np.mean(abs(th) > 1.96)

bars = get(f, 'screens[9].canvas')['state']['values']; sdp = float(re.search(r'standard deviation ([\d.]+)', get(f, 'screens[9].prose')).group(1))
for seed in (21, 22):
    sd, rn, rh = overlap(seed, 700, 1000, 20, 40)
    check(abs(sd - sdp) < 0.25 and abs(rn - bars['naive']) < 0.05 and abs(rh - bars['hac']) < 0.04, f, 'screens[9].canvas.state.values', 'seed %d: naive t sd %.2f, rejects %.2f; HAC(40) rejects %.2f' % (seed, sd, rn, rh))
check(abs(sdp - math.sqrt(1 + 2 * sum((1 - j / 20) ** 2 for j in range(1, 20)))) < 0.1, f, 'screens[9].prose', 'theory factor for h = 20 is 3.65')
f = 'problems-3'
for seed in (31, 32):
    sd, rn, rh = overlap(seed, 1200, 503, 5, 5, two=True)
    check(abs(sd - math.sqrt(3.4)) < 0.12, f, 'items[2].parts[3].question', 'seed %d: naive t sd %.2f against the formula 1.84' % (seed, sd))
    check(0.07 <= rh <= 0.13, f, 'items[2].parts[3].explain.text', 'seed %d: HAC(5) rejects a true zero %.3f of the time ("about one time in ten")' % (seed, rh))

# s^2 with n - 2 is unbiased, SE formula matches the spread (l5); |t|-test size with fat tails at n = 2000 (l11 screen 7)
rng = np.random.default_rng(41); xs = np.arange(1, 11.0); S = ((xs - 5.5) ** 2).sum(); s2 = []; bb = []
for _ in range(20000):
    yv = 1 + 0.5 * xs + rng.standard_normal(10); b1 = ((xs - 5.5) * yv).sum() / S; a = yv.mean() - b1 * 5.5; s2.append(((yv - a - b1 * xs) ** 2).sum() / 8); bb.append(b1)
check(abs(np.mean(s2) - 1) < 0.02 and abs(np.std(bb) - 1 / math.sqrt(S)) < 0.003, 'l5-how-sure', 'screens[3].explain.text', 'SSE/(n - 2) is unbiased (%.3f); sd of the slope %.4f' % (np.mean(s2), np.std(bb)))
rng = np.random.default_rng(42); rej = 0; R = 3000
for _ in range(R):
    x = rng.standard_normal(2000); y = 1.1 * x + rng.standard_t(3, 2000); xc = x - x.mean(); b1 = (xc * y).sum() / (xc ** 2).sum(); e = y - y.mean() - b1 * xc
    rej += abs((b1 - 1.1) / math.sqrt((e ** 2).sum() / 1998 / (xc ** 2).sum())) > 1.96
check(abs(rej / R - 0.05) < 0.015, 'l11-assumptions-fail', 'screens[7].widget.options[0].text', 't test size with t_3 errors, n = 2,000: %.3f' % (rej / R))
# collinearity: unbiased but noisy, the sum is pinned (l10)
rng = np.random.default_rng(43); est = []
for _ in range(4000):
    z = rng.standard_normal((100, 2)); a = z[:, 0]; b_ = 0.95 * a + math.sqrt(1 - 0.95 ** 2) * z[:, 1]; yv = 0.5 * a + 0.5 * b_ + rng.standard_normal(100)
    X = np.column_stack([np.ones(100), a, b_]); est.append(np.linalg.lstsq(X, yv, rcond=None)[0][1:])
est = np.array(est)
check(abs(est[:, 0].mean() - 0.5) < 0.03 and abs(est[:, 0].std() / 0.1 - 1 / math.sqrt(1 - 0.95 ** 2)) < 0.4 and est.sum(1).std() < 0.12 and np.corrcoef(est.T)[0, 1] < -0.9,
      'l10-collinearity', 'screens[1].canvas', 'r = 0.95: mean %.3f, SE factor %.2f, sd of the sum %.3f, corr of estimates %.2f' % (est[:, 0].mean(), est[:, 0].std() / 0.1, est.sum(1).std(), np.corrcoef(est.T)[0, 1]))

# ---------------------------------------------------------------------------------------------------------------
# D. code widgets
# ---------------------------------------------------------------------------------------------------------------
def close(a, b, tol):
    if isinstance(b, dict):
        return isinstance(a, dict) and sorted(a) == sorted(b) and all(close(a[k], b[k], tol) for k in b)
    if isinstance(b, (list, tuple)):
        try:
            a = list(a)
        except TypeError:
            return False
        return len(a) == len(b) and all(close(u, v, tol) for u, v in zip(a, b))
    if isinstance(b, (bool, str)) or b is None:
        return (bool(a) == b) if isinstance(b, bool) and isinstance(a, (bool, np.bool_)) else a == b
    try:
        return math.isclose(float(a), float(b), rel_tol=tol[0], abs_tol=tol[1])
    except Exception:
        return False

def first_fail(w, src):
    """1-based index of the first failing hidden test, 0 if all pass, -1 if the code does not load"""
    g = {}
    try:
        exec(w.get('prelude', ''), g); exec(src, g)
    except Exception:
        return -1
    for i, t in enumerate(w['tests'], 1):
        tol = (t.get('tol', {}).get('rel', 0), t.get('tol', {}).get('abs', 0)) if 'tol' in t else (1e-9, 1e-12)
        try:
            exec(t.get('setup', ''), g); got = eval(t['call'], g)
            if t['compare'] == 'raises':
                return i
            want = eval(t['expect'], {'nan': float('nan')}) if isinstance(t['expect'], str) else t['expect']
            ok = close(got, want, tol) if t['compare'] == 'isclose' else got == want
        except Exception as ex:
            ok = t['compare'] == 'raises' and type(ex).__name__ == t['expect']
        if not ok:
            return i
    return 0

CODE = []
def walk(o, f, p=''):
    if isinstance(o, dict):
        if o.get('kind') == 'code' and 'tests' in o:
            CODE.append((f, p, o))
        for k, v in o.items():
            walk(v, f, p + '.' + k if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f, '%s[%d]' % (p, i))
for f in FILES:
    walk(DOC[f], f)
import warnings; warnings.filterwarnings('ignore')
W = {}
for f, p, w in CODE:
    W[(f, p)] = w
    check(first_fail(w, w['solution']) == 0, f, p + '.solution', 'model solution passes every hidden test')
    check(first_fail(w, w['starter']) != 0, f, p + '.starter', 'starter fails')
    for i, m in enumerate(w.get('mutants', [])):
        ff = first_fail(w, m['source']); check(ff == m['test'], f, '%s.mutants[%d]' % (p, i), 'mutant "%s" first fails test %d, declared %d' % (m.get('symptom', ''), ff, m['test']))
    m = re.search(r'runs (\d+) hidden tests', w.get('how', '')); check(bool(m) and int(m.group(1)) == len(w['tests']), f, p + '.how', 'test count in the how line')

def mutant(f, p, old, new, expect, line, cnt=1):
    """a wrong program made from the solution by one edit; the byKey line that names the mistake must be the one reached"""
    w = W[(f, p)]; src = w['solution']
    check(old in src, f, p + '.solution', 'mutant anchor present: ' + old)
    ff = first_fail(w, src.replace(old, new, cnt))
    fb = get(f, p.rsplit('.', 1)[0] + '.feedback').get('byKey', {})
    check(ff == expect, f, p, 'wrong program (%s -> %s) first fails test %d, expected %d' % (old.strip(), new.strip(), ff, expect))
    if line:
        check(('test-%d' % ff) in fb, f, p, 'the line byKey.test-%d that names this mistake is reached (first failure: test %d)' % (expect, ff))

mutant('homework-1', 'items[5].widget', "    if sxx == 0:\n        raise ValueError('every x is the same')\n", '', 7, True)
mutant('l4-reading-residuals', 'screens[8].widget', 'a = y.mean() - b * x.mean()', 'a = y.mean()', 1, True)
mutant('l9-several-predictors', 'screens[4].widget', 'X.T @ X, X.T @ y', 'X @ X.T, X.T @ y', 1, True)
mutant('l10-collinearity', 'screens[10].widget', 'resid = target - A @ coef', 'resid = target - others @ coef[1:]', 1, True)
mutant('l10-collinearity', 'screens[10].widget', 'out.append(1 / (1 - r2))', 'out.append(1 / (1 - r2 ** 0.5))', 1, True)
mutant('l11-assumptions-fail', 'screens[4].widget', '"maxlags": 5', '"maxlags": 1', 1, True)
mutant('l11-assumptions-fail', 'screens[4].widget', 'cov_type="HC1"', 'cov_type="HC3"', 1, True)
mutant('l12-matching-statsmodels', 'screens[2].widget', '(n - k - 1)', 'n', 1, True)
mutant('l12-matching-statsmodels', 'screens[2].widget', '(n - k - 1)', '(n - 1)', 1, True)
mutant('l12-matching-statsmodels', 'screens[9].widget', 'p = 2 * stats.t.sf(np.abs(t), df)', 'p = 2 * stats.norm.sf(np.abs(t))', 5, True)
mutant('l12-matching-statsmodels', 'screens[9].widget', 'p = 2 * stats.t.sf(np.abs(t), df)', 'p = stats.t.sf(np.abs(t), df)', 5, True)
mutant('l12-matching-statsmodels', 'screens[9].widget', 'p = 2 * stats.t.sf(np.abs(t), df)', 'p = 2 * stats.t.sf(t, df)', 14, True)
mutant('l12-matching-statsmodels', 'screens[9].widget', 'stats.f.sf(F, k, df)', 'stats.f.sf(F, df, k)', 9, True)
mutant('l12-matching-statsmodels', 'screens[9].widget', 'beta = XtX_inv @ X.T @ y', 'beta = XtX_inv @ X.T @ y * 1.01', 1, True)
mutant('homework-3', 'items[3].widget', ' * n / (n - k - 1)', '', 1, True)
mutant('homework-3', 'items[3].widget', ' * n / (n - k - 1)', ' * n / (n - k)', 1, True)
mutant('homework-2', 'items[8].widget', 'stats.t.ppf((1 + level) / 2, n - 2)', 'stats.t.ppf(0.975, n - 2)', 2, True)
mutant('homework-2', 'items[8].widget', 'n < 3 or np.all(x == x[0])', 'n < 3', 11, True)
mutant('homework-2', 'items[8].widget', 'n < 3 or np.all(x == x[0])', 'np.all(x == x[0])', 12, True)
mutant('homework-2', 'items[8].widget', "bool(abs(t) > tcrit)", "bool(t > tcrit)", 2, False)        # one-sided reject: caught at test 2, whose line says the test must reject
mutant('homework-2', 'items[4].widget', '(n - 2)', 'n', 1, False)
mutant('l6-is-slope-zero', 'screens[9].widget', 'n - 2)', 'n - 1)', 1, False)
mutant('l6-is-slope-zero', 'screens[9].widget', '2 * stats.t.sf(abs(t), n - 2)', '2 * stats.t.sf(t, n - 2)', 4, False)
mutant('l8-alpha-and-beta', 'screens[10].widget', "x = np.array(rm, dtype=float) - rf", "x = np.array(rm, dtype=float)", 2, False)

# fix-pass strings of round 3 (a957be9..506ffae), each tested where it stands
f = 'l8-alpha-and-beta'
has(f, 'screens[1].explain.text', 'adds only %.0f' % (36 * 0.85 ** 2), 'rise for a shift of 0.85'); has(f, 'screens[1].hints[2].text', '%.0f against 850' % (850 + 36 * 0.85 ** 2), 'corner at alpha = 1.1')
has('l5-how-sure', 'screens[7].feedback.byKey.sd', '= %.1f' % math.sqrt(1 / 4), 'sqrt(SSE/n)')

print('%d checks (%d equations, %d interval ends, %d code widgets); %d failed' % (N[0], n_eq, n_iv, len(CODE), len(FAILS)))
for line in FAILS:
    print(line)
sys.exit(1 if FAILS else 0)
