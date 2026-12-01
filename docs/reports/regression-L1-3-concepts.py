#!/usr/bin/env python3
"""Concept audit, regression levels 1 to 3 (audit session 14, round 1).

Recomputes every graded key, every numeric wrong[] slip (from the mistake its feedback line names),
the printed figures, and checks every statistical claim by Monte Carlo.
Run from anywhere with the venv Python (NumPy, SciPy, statsmodels):

    python docs/reports/regression-L1-3-concepts.py

Exit 0 means every check passed. A check that fails because the content is wrong stays failing
and is a finding in docs/reviews/audit-regression-1-3.md (the finding number is in the check name).
Findings 7 and 11 to 13 are about wording and have no check here. Findings 14 to 16 are about code
widgets and are shown by docs/reports/audit-regression-1-3-mutants.mjs, which runs the auditor's own
wrong programs and correct alternatives under the page grader (Pyodide).
"""
import json, math, os, re, sys, warnings
import numpy as np
from scipy import stats

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'regression')
FAILS, PASSES = [], 0
KEYS = SLIPS = 0
rng = np.random.default_rng(20261201)


def chk(name, cond, detail=''):
    global PASSES
    if cond:
        PASSES += 1
    else:
        FAILS.append(name)
        print('FAIL', name, detail)


def near(a, b, tol=1e-6):
    return abs(a - b) <= tol


_cache = {}


def load(name):
    if name not in _cache:
        _cache[name] = json.load(open(os.path.join(ROOT, name + '.json')))
    return _cache[name]


def node(name, loc):
    d = load(name)
    out = None
    for part in loc.split('.'):
        kind, i = part[0], int(part[1:])
        if kind == 's':
            out = d['screens'][i]
        elif kind == 'q':
            out = d['quiz'][i]
        elif kind == 'i':
            out = d['items'][i]
        elif kind == 'p':
            out = out['parts'][i]
    return out


def tol_of(t, value):
    if isinstance(t, (int, float)):
        return float(t)
    if not t:
        return 0.0
    return float(t.get('abs', 0)) + float(t.get('rel', 0)) * abs(value)


def kw(name, loc, ans=None, wrong=None, slack=1e-9, skip=()):
    """Compare a numeric widget's key and wrong[] values with independently computed figures."""
    global KEYS, SLIPS
    w = node(name, loc)['widget']
    tag = '%s %s' % (name, loc)
    if ans is not None:
        KEYS += 1
        t = max(tol_of(w.get('tol'), w['answer']), slack)
        chk(tag + ' key', abs(w['answer'] - ans) <= t, 'content %r, recomputed %r' % (w['answer'], ans))
    have = {x['id']: x for x in w.get('wrong', [])}
    for k, v in (wrong or {}).items():
        if k not in have:
            chk(tag + ' wrong[%s] exists' % k, False)
            continue
        SLIPS += 1
        t = max(tol_of(have[k].get('tol'), have[k]['value']), slack)
        chk(tag + ' wrong[%s]' % k, abs(have[k]['value'] - v) <= t, 'content %r, recomputed %r' % (have[k]['value'], v))
    missing = set(have) - set(wrong or {}) - set(skip)
    chk(tag + ' every numeric slip recomputed', not missing, 'not recomputed: %s' % sorted(missing))


def ols(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    sxx = ((x - x.mean()) ** 2).sum()
    sxy = ((x - x.mean()) * (y - y.mean())).sum()
    b = sxy / sxx
    a = y.mean() - b * x.mean()
    e = y - a - b * x
    sse = (e ** 2).sum()
    sst = ((y - y.mean()) ** 2).sum()
    s = math.sqrt(sse / (n - 2)) if n > 2 else float('nan')
    return dict(a=a, b=b, e=e, sse=sse, sst=sst, r2=1 - sse / sst if sst else float('nan'), sxx=sxx, sxy=sxy, s=s,
                se_b=s / math.sqrt(sxx), se_a=s * math.sqrt(1 / n + x.mean() ** 2 / sxx), n=n)


def xy(points):
    p = np.array([[q['x'], q['y']] if isinstance(q, dict) else q for q in points], float)
    return p[:, 0], p[:, 1]


def t2(t, df):
    return 2 * stats.t.sf(abs(t), df)


# ----------------------------------------------------------------------------------------------
# Level 1
# ----------------------------------------------------------------------------------------------
def level1():
    # ---- l1 ----
    x, y = xy(node('l1-best-line', 's0')['canvas']['params']['points'])
    f = ols(x, y)
    chk('l1 s0 least squares line 0.1 + 1.2x', near(f['a'], 0.1, 1e-9) and near(f['b'], 1.2, 1e-9))
    chk('l1 s0 least sum 3.06', near(f['sse'], 3.06, 1e-9))
    S = lambda a, b: 18.3272 - 2.56 * a - 25.232 * b + 8 * a * a + 0.8 * a * b + 10.48 * b * b
    chk('l1 s0 check polynomial is the SSE', all(near(S(a, b), ((y - a - b * x) ** 2).sum(), 1e-9) for a, b in [(0, 0), (0.3, 1.7), (-1, 2.5)]))
    chk('l1 s3 means (0.05, 0.16)', near(x.mean(), 0.05) and near(y.mean(), 0.16))
    chk('l1 s3 flat line at 0.16 costs 18.12', near(round(S(0.16, 0), 2), 18.12))
    chk('l1 s3 slope 2, intercept 0.06: residual sum 0, cost 9.75', near((y - 0.06 - 2 * x).sum(), 0, 1e-9) and near(round(S(0.06, 2), 2), 9.75))
    chk('l1 s3 caption expression is the residual sum', near(1.28 - 8 * 0.3 - 0.4 * 0.7, (y - 0.3 - 0.7 * x).sum(), 1e-9))
    chk('l1 s2 news day residual 1.5 is the largest', near(f['e'][3], 1.5, 1e-9) and np.argmax(np.abs(f['e'])) == 3)
    kw('l1-best-line', 's1', -0.04 - (0.1 + 1.2 * 0.3), dict(flipped=0.46 + 0.04, prediction=0.46, raw=-0.04, decimal=-0.5 / 100))
    # least absolute deviations: an optimum passes through two points; enumerate pairs
    A = lambda a, b: np.abs(y - a - b * x).sum()
    best = []
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            b = (y[j] - y[i]) / (x[j] - x[i]); a = y[i] - b * x[i]
            best.append((A(a, b), a, b))
    best.sort()
    chk('l1 s4 LAD line -0.228 + 1.32x, score 3.18', near(best[0][0], 3.18, 0.005) and near(best[0][1], -0.228, 1e-6) and near(best[0][2], 1.32, 1e-6))
    chk('l1 s4 LAD optimum unique among vertex lines', best[1][0] - best[0][0] > 1e-6)
    grid = min((A(a, b), a, b) for a in np.round(np.arange(-1, 1.0001, 0.05), 2) for b in np.round(np.arange(-0.5, 2.5001, 0.05), 2))
    chk('l1 s4 slider grid minimum about 3.22 at (-0.2, 1.3)', near(grid[0], 3.22, 0.005) and near(grid[1], -0.2) and near(grid[2], 1.3))
    chk('l1 s4 least squares line has absolute score 3.60', near(A(0.1, 1.2), 3.60, 0.005))
    # absolute deviations can fail to be unique (s5 prose)
    xs, ys = np.array([0, 0, 1, 1.]), np.array([0, 1, 0, 1.])
    chk('l1 s5 LAD need not be unique (square of points: two different lines both score 2)', near(np.abs(ys - 0.5).sum(), 2) and near(np.abs(ys - 0.2 - 0.6 * xs).sum(), 2))
    kw('l1-best-line', 's5', 1.5 ** 2 / 0.5 ** 2, dict(ratio=1.5 / 0.5))
    chk('l1 s7 two points fit exactly at 0.3 + 1.2x', near(0.3 + 1.2 * -1, -0.9) and near(0.3 + 1.2 * 2, 2.7))
    kw('l1-best-line', 's8', -3.6 - (0.1 + 1.2 * -2.5), dict(flipped=0.7, prediction=0.1 + 1.2 * -2.5, decimal=-0.007, **{'no-intercept': -3.6 - 1.2 * -2.5}))
    x9, y9 = xy(node('l1-best-line', 's9')['canvas']['params']['points'])
    f9 = ols(x9, y9)
    chk('l1 s9 the drawn points have least squares line 1.5 + 0.8x (prose calls it the least squares line)', near(f9['a'], 1.5, 0.06) and near(f9['b'], 0.8, 0.02), 'fit %.3f + %.3fx' % (f9['a'], f9['b']))
    kw('l1-best-line', 's9', 6.2 - (1.5 + 0.8 * 5), dict(flipped=-0.7, prediction=5.5))
    chk('l1 s9 0.7 bp on 5m is 350 pounds', near(0.7e-4 * 5e6, 350))
    kw('l1-best-line', 'q2', (1 + 2 + 6) / 3, dict(median=2, decimal=0.03))
    chk('l1 q2 mean scores 14, median scores 17', sum((v - 3) ** 2 for v in (1, 2, 6)) == 14 and sum((v - 2) ** 2 for v in (1, 2, 6)) == 17)
    r = np.array([3.5, 3.6, 5.4]) - (2 + 0.5 * np.array([2, 4, 6]))
    kw('l1-best-line', 'q3', (r ** 2).sum(), dict(sum=r.sum(), abs=np.abs(r).sum()))

    # ---- l2 ----
    x, y = xy(node('l2-slope-formula', 's0')['canvas']['params']['points'])
    f = ols(x, y)
    chk('l2 s0 line -0.3 + 1.3x, sum 3.1, Sxy 13, Sxx 10, Syy 20', near(f['a'], -0.3) and near(f['b'], 1.3) and near(f['sse'], 3.1) and near(f['sxy'], 13) and near(f['sxx'], 10) and near(f['sst'], 20))
    S = lambda a, b: 25 - 10 * a - 36 * b + 5 * a * a + 10 * a * b + 15 * b * b
    chk('l2 s0 check polynomial is the SSE', all(near(S(a, b), ((y - a - b * x) ** 2).sum(), 1e-9) for a, b in [(0, 0), (0.3, 1.7), (-1, 2.5)]))
    rows = node('l2-slope-formula', 's1')['widget']['rows']
    chk('l2 s1 deviation table', all(near(rows[i][3]['answer'], x[i] - 1) and near(rows[i][4]['answer'], y[i] - 1) for i in range(5)))
    rows = node('l2-slope-formula', 's2')['widget']['rows']
    chk('l2 s2 products and squares table', all(near(rows[i][3]['answer'], (x[i] - 1) * (y[i] - 1)) and near(rows[i][4]['answer'], (x[i] - 1) ** 2) for i in range(5)) and rows[5][3]['answer'] == 13 and rows[5][4]['answer'] == 10)
    kw('l2-slope-formula', 's3', 1 - 1.3 * 1, dict(sign=1.3 - 1, mean=1, added=1 + 1.3))
    kw('l2-slope-formula', 's5', 13 / 4, {'by-n': 13 / 5, 'sum': 13})
    chk('l2 s5 r = 0.919 and r*sy/sx = 1.3', near(13 / math.sqrt(200), 0.919, 5e-4) and near(13 / math.sqrt(200) * math.sqrt(20 / 10), 1.3))
    kw('l2-slope-formula', 's6', 0.4 * 2.4 / 1.2, {'no-r': 2.4 / 1.2, 'swapped': 0.4 * 1.2 / 2.4, 'r-only': 0.4})
    kw('l2-slope-formula', 's7', 13 / 20, dict(inverted=1 / 1.3, same=1.3))
    chk('l2 s7 b*d = r^2 = 0.845; dashed line climbs 1.54', near(1.3 * 0.65, 0.845) and near(1 / 0.65, 1.54, 0.005))
    x8, y8 = xy(node('l2-slope-formula', 's8')['canvas']['params']['points'])
    f8 = ols(x8, y8)
    chk('l2 s8 U data: Sxy = 0, mean (1, 0.6), flat line', near(f8['sxy'], 0) and near(y8.mean(), 0.6) and near(f8['b'], 0))
    chk('l2 s8 option line -0.1 + 0.7x passes through ring and last point', near(-0.1 + 0.7 * 1, 0.6) and near(-0.1 + 0.7 * 3, 2))
    kw('l2-slope-formula', 's9', 0.6 * 30 / 15, {'no-rho': 30 / 15, 'swapped': 0.6 * 15 / 30, 'rho': 0.6})
    kw('l2-slope-formula', 's10', 0.30 / 0.40 * 5e6, {'wrong-way': 0.30 / 0.36 * 5e6, 'one-for-one': 5e6})
    kw('l2-slope-formula', 'q0', 0.5 - 1.5 * 0.2, dict(added=0.5 + 0.3, sign=0.3 - 0.5))
    kw('l2-slope-formula', 'q1', 1.8 / 1.5, {'var-y': 1.8 / 4, 'upside': 1.5 / 1.8})
    chk('l2 q2 reverse slope 0.125 and b*d = r^2', near(0.5 * 1 / 4, 0.125) and near(2 * 0.125, 0.25))
    xq, yq = np.array([1, 2, 3.]), np.array([2, 3, 7.])
    kw('l2-slope-formula', 'q3', ols(xq, yq)['b'], dict(raw=(xq * yq).sum() / (xq ** 2).sum(), upside=2 / 5))

    # ---- l3 ----
    kw('l3-how-much-explained', 's0', (20 - 3.1) / 20, dict(left=3.1 / 20, amount=16.9 / 100))
    fit = -0.3 + 1.3 * x
    w = node('l3-how-much-explained', 's1')['widget']
    chk('l3 s1 SSR 16.9', near(((fit - 1) ** 2).sum(), w['answer'], w['tol']))
    chk('l3 s1 slip raw = sum of squared fitted values 21.9 in band', w['wrong'][0]['from'] <= (fit ** 2).sum() <= w['wrong'][0]['to'], '%r' % (fit ** 2).sum())
    chk('l3 s1 slip gap band holds SSE 3.1', w['wrong'][1]['from'] <= 3.1 <= w['wrong'][1]['to'])
    kw('l3-how-much-explained', 's3', math.sqrt(0.845), dict(same=0.845, negative=-math.sqrt(0.845)))
    r2 = 144 / (40 * 9)
    kw('l3-how-much-explained', 's4', r2, {'r': math.sqrt(r2), 'neg-r': -math.sqrt(r2), 'slope': -12 / 40, 'neg': -r2})
    chk('l3 s4 SSR 3.6, SSE 5.4', near(144 / 40, 3.6) and near(9 - 3.6, 5.4))
    c5 = node('l3-how-much-explained', 's5')['canvas']
    chk('l3 s5 left R2 = 1, right R2 = 0, right SST 7.2', near(ols(*xy(c5['left']['params']['points']))['r2'], 1) and near(ols(*xy(c5['right']['params']['points']))['r2'], 0) and near(ols(*xy(c5['right']['params']['points']))['sst'], 7.2))
    c6 = node('l3-how-much-explained', 's6')['canvas']
    lv, rt = xy(c6['left']['params']['points']), xy(c6['right']['params']['points'])
    chk('l3 s6 levels R2 = 0.92', near(ols(*lv)['r2'], 0.92, 0.006), '%.4f' % ols(*lv)['r2'])
    chk('l3 s6 returns R2 = 0.30', near(ols(*rt)['r2'], 0.30, 0.006), '%.4f' % ols(*rt)['r2'])
    chk('l3 s6 61 days of levels, 60 returns computed from them', len(lv[0]) == 61 and len(rt[0]) == 60 and near(rt[0][0], (lv[0][1] / lv[0][0] - 1) * 100, 0.01) and near(rt[1][0], (lv[1][1] / lv[1][0] - 1) * 100, 0.011))
    kw('l3-how-much-explained', 's7', math.sqrt(0.7 * 4), {'vol-share': 0.7 * 2, 'r2-vol': 0.3 * 2, 'market': math.sqrt(0.3 * 4), 'variance': 0.7 * 4, 'decimal': math.sqrt(2.8) / 100})
    f8 = ols(*xy(node('l3-how-much-explained', 's8')['canvas']['params']['points']))
    chk('l3 s8 signal data: R2 = 0.01, slope positive', near(f8['r2'], 0.01, 0.003) and f8['b'] > 0, 'R2 %.4f b %.3f' % (f8['r2'], f8['b']))
    kw('l3-how-much-explained', 's8', math.sqrt(0.01), dict(r2=0.01, sq=0.01 ** 2))
    kw('l3-how-much-explained', 'q0', 1 - 35 / 50, dict(flip=35 / 50))
    kw('l3-how-much-explained', 'q3', 0.75 * 12, dict(ssr=0.25 * 12))

    # ---- l4 ----
    x, y = xy(node('l4-reading-residuals', 's0')['canvas']['params']['points'])
    f = ols(x, y)
    chk('l4 s0 R2 = 0.97, signs: two below, five above, one below', near(f['r2'], 0.97, 0.005) and list(np.sign(f['e'])) == [-1, -1, 1, 1, 1, 1, 1, -1])
    r1 = xy(node('l4-reading-residuals', 's1')['canvas']['params']['points'])[1]
    chk('l4 s1 plotted residuals are the fit residuals', np.allclose(r1, f['e'], atol=0.006))
    for sc, lab in (('s2', 'funnel'), ('s7', 'crisis beta')):
        xs, es = xy(node('l4-reading-residuals', sc)['canvas']['params']['points'])
        chk('l4 %s %s residuals sum to 0 and are uncorrelated with the plotted x (as s6 proves they must)' % (sc, lab), abs(es.sum()) < 0.06 and abs(np.corrcoef(xs, es)[0, 1]) < 0.05, 'sum %.3f corr %.3f' % (es.sum(), np.corrcoef(xs, es)[0, 1]))
    xs, es = xy(node('l4-reading-residuals', 's3')['canvas']['params']['points'])
    runs = [len(list(g)) for _, g in __import__('itertools').groupby(np.sign(es))]
    chk('l4 s3 runs of 5, 6, 5, 4 and residuals sum to 0', runs == [5, 6, 5, 4] and abs(es.sum()) < 1e-9)
    pts = node('l4-reading-residuals', 's4')['canvas']['params']['points']
    x4, y4 = xy(pts)
    chk('l4 s4 slope 0.483 with block at 3.5', near(ols(x4, y4)['b'], 0.483, 0.0006))
    x4b = x4.copy(); x4b[6] = 12
    chk('l4 s4 slope about -0.008 with block at 12', near(ols(x4b, y4)['b'], -0.008, 0.0006), '%.4f' % ols(x4b, y4)['b'])
    c5 = node('l4-reading-residuals', 's5')['canvas']
    fa, fb = ols(*xy(c5['left']['params']['points'])), ols(*xy(c5['right']['params']['points']))
    chk('l4 s5 both fits R2 = 0.90', near(fa['r2'], 0.90, 0.006) and near(fb['r2'], 0.90, 0.006), '%.4f %.4f' % (fa['r2'], fb['r2']))
    chk('l4 s5 fit B residual signs form an arch (-, +..., -)', np.sign(fb['e'][0]) == -1 and np.sign(fb['e'][-1]) == -1 and (np.sign(fb['e'][2:6]) == 1).all())
    kw('l4-reading-residuals', 'q1', -(0.4 - 0.3 + 0.1 + 0.5), dict(flip=0.7, zero=0))
    xq = np.array([1, 2, 3, 4, 10.]); yq = rng.normal(size=5)
    k = 4; yq2 = yq.copy(); yq2[k] += 1
    chk('l4 q3 an error in y_k moves the slope by (x_k - xbar)/Sxx', near(ols(xq, yq2)['b'] - ols(xq, yq)['b'], (xq[k] - xq.mean()) / ((xq - 4) ** 2).sum(), 1e-9) and xq.mean() == 4)

    # ---- review-1 ----
    kw('review-1', 'i0', 0.8 - (0.2 + 0.9 * 1.5), dict(flipped=0.75, prediction=1.55, decimal=-0.0075))
    v = np.array([2, -1, 0, 3.])
    kw('review-1', 'i1', ((v - v.mean()) ** 2).sum(), dict(sum=(v - v.mean()).sum(), abs=np.abs(v - v.mean()).sum(), zero=(v ** 2).sum()))
    kw('review-1', 'i2', 0.8 * 1.5 / 1.0, {'no-r': 1.5, 'swapped': 0.8 / 1.5, 'r': 0.8})
    kw('review-1', 'i3', 0.7 - 0.9 / 0.6 * 0.4, {'added': 0.7 + 0.6, 'sign': 0.6 - 0.7, 'no-b': 0.7})
    kw('review-1', 'i4', 24 / 32, {'flip': 8 / 32, 'ratio': 24 / 8, 'wrong-base': 1 - 8 / 24})
    kw('review-1', 'i5', math.sqrt(0.64 * 9), {'vol-share': 0.64 * 3, 'market': math.sqrt(0.36 * 9), 'variance': 0.64 * 9, 'decimal': 0.024})
    xs, es = xy(node('review-1', 'i6')['canvas']['params']['points'])
    chk('review-1 i6 residual plot sums to 0, uncorrelated with x, U shaped', abs(es.sum()) < 0.03 and abs(np.corrcoef(xs, es)[0, 1]) < 0.02 and es[0] > 0 and es[-1] > 0 and es[4] < 0)
    sol = np.linalg.solve([[1, 1], [3, 5]], [-(0.2 - 0.5 + 0.6), -(0.2 * 1 - 0.5 * 2 + 0.6 * 4)])
    kw('review-1', 'i7', sol[1], {'flip': -sol[1], 'sum-only': -(0.2 - 0.5 + 0.6)})

    # ---- homework-1 ----
    hx, hy = np.array([-1, 0, 2, 3.]), np.array([-1.5, 0.5, 1.5, 3.5])
    rows = node('homework-1', 'i0')['widget']['rows']
    fh = ols(hx, hy)
    chk('homework-1 i0 table', all(near(rows[i][3]['answer'], (hx[i] - 1) * (hy[i] - 1)) and near(rows[i][4]['answer'], (hx[i] - 1) ** 2) for i in range(4)) and near(rows[4][3]['answer'], fh['sxy']) and near(rows[4][4]['answer'], fh['sxx']) and near(rows[5][3]['answer'], fh['b']) and near(rows[6][3]['answer'], fh['a']))
    kw('homework-1', 'i2', 0.8 * 0.5, dict(ratio=0.8 / 0.5, sqrt=math.sqrt(0.4), one=0.8))
    kw('homework-1', 'i3', 0.88 * 2.1 / 2.4 * 20e6, {'no-rho': 2.1 / 2.4 * 20e6, 'swapped': 0.88 * 2.4 / 2.1 * 20e6, 'one': 20e6})
    chk('homework-1 i3 hedge removes rho^2 = 77.4% of variance', near(0.88 ** 2, 0.774, 5e-4))
    x6, y6 = np.array([-2, -1, 0, 1, 2, 6.]), np.array([-2.3, -0.3, 0.6, 1.9, 1.6, 1.5])
    f6 = ols(x6, y6); f5 = ols(x6[:5], y6[:5])
    chk('homework-1 i6 model answer figures', near(f6['a'], 0.1) and near(f6['b'], 0.4) and near(f6['sxx'], 40) and near(f6['sxy'], 16) and near(f6['sst'], 12.66) and near(f6['sse'], 6.26) and near(f6['r2'], 0.506, 6e-4) and np.allclose(f6['e'], [-1.6, 0, 0.5, 1.4, 0.7, -1.0]) and near(f5['a'], 0.3) and near(f5['b'], 1.0) and near(f5['r2'], 0.873, 6e-4))
    kw('homework-1', 'i7', 0.8 / 0.4, dict(ybar=1 + 2 * 2, intercepts=0.5))
    bx, by = np.array([1, 3, 6, 10, 15.]), np.array([1.3, 1.8, 3.8, 5.4, 8.2])
    fb_ = ols(bx, by)
    S2 = ((by - 1 - 0.45 * bx) ** 2).sum()
    chk('homework-1 i8 bonds: fit 0.6 + 0.5x, S = 0.22, colleague 0.5475 both ways', near(fb_['a'], 0.6) and near(fb_['b'], 0.5) and near(fb_['sse'], 0.22) and near(S2, 0.5475) and near(0.22 + 5 * 0.05 ** 2 + 0.05 ** 2 * 126, 0.5475) and near(fb_['sxx'], 126) and near(fb_['sxy'], 63))
    chk('homework-1 i1 through-origin slope equals the centred slope only if xbar = 0 or the fitted intercept is 0', not near((x6 * y6).sum() / (x6 ** 2).sum(), f6['b'], 1e-3) and near(((x6 - 1) * (y6 - 0.5)).sum() / ((x6 - 1) ** 2).sum(), f6['b']))

    # ---- problems-1 ----
    b = -0.8 * 45 / 3
    kw('problems-1', 'i0.p0', b, {'no-sign': 12, 'variances': -0.8 * 45 ** 2 / 3 ** 2, 'no-r': -45 / 3})
    kw('problems-1', 'i0.p1', 300 - b * 4, {'sign': 300 - 48, 'mean': 300, 'swapped': 4 - b * 300})
    kw('problems-1', 'i0.p2', 348 - 12 * -5, {'minus': 348 - 60, 'carried': 252 + 60, 'from-mean': 300 + 60})
    kw('problems-1', 'i0.p3', 450 - 408, {'flipped': -42, 'carried': 450 - 312, 'minus': 450 - 288})
    sd = 45 * math.sqrt(1 - 0.64)
    kw('problems-1', 'i0.p4', 42 / sd, {'total-sd': 42 / 45, 'no-root': 42 / (45 * 0.36), 'explained': 42 / (45 * 0.8), 'carried': 138 / sd})
    ax, ay = np.array([1, 2, 3, 4, 5, 9.]), np.array([18000, 16600, 15400, 13400, 12400, 6200.])
    fc = ols(ax, ay)
    kw('problems-1', 'i1.p0', fc['sxx'], {'no-centre': (ax ** 2).sum(), 'by-n': fc['sxx'] / 6, 'n-1': fc['sxx'] / 5})
    kw('problems-1', 'i1.p1', fc['b'], {'no-sign': -fc['b'], 'carried': fc['sxy'] / 136, 'sxy-only': fc['sxy']})
    ay2 = ay.copy(); ay2[5] = 8200
    fc2 = ols(ax, ay2)
    kw('problems-1', 'i1.p2', fc2['b'] - fc['b'], {'no-deviation': 2000 / 40, 'raw-x': 9 * 2000 / 40, 'carried': 5 * 2000 / 136})
    kw('problems-1', 'i1.p3', fc2['a'] + fc2['b'] * 9, {'old-slope': 14000 - 1480 * 5, 'raw-x': 14000 - 1230 * 9, 'wrong-way': 14000 - 1730 * 5, 'old-mean': ay.mean() - 1230 * 5, 'both-old': ay.mean() - 1480 * 5})
    px = np.array([10, 12, 14, 16, 18.]); py = np.array([5.0, 6.6, np.nan, 7.4, 8.6])
    ybar = 1.2 + 0.4 * 14
    kw('problems-1', 'i2.p0', ybar, {'four-known': np.nanmean(py), 'intercept': 1.2, 'mean-x': 14})
    miss = 5 * ybar - np.nansum(py)
    kw('problems-1', 'i2.p1', miss, {'carried': 5 * 6.9 - 27.6, 'on-line': 6.8, 'total': 34})
    kw('problems-1', 'i2.p2', miss - 6.8, {'flipped': 0.4, 'carried': 6.9 - 6.8, 'on-line': 0})
    py[2] = miss
    fp = ols(px, py)
    chk('problems-1 i2 the stated line 1.2 + 0.4x is the least squares line of the completed data', near(fp['a'], 1.2) and near(fp['b'], 0.4))
    e4 = np.delete(fp['e'], 2)
    kw('problems-1', 'i2.p3', fp['sse'], {'abs': np.abs(fp['e']).sum(), 'no-third': (e4 ** 2).sum(), 'carried': (e4 ** 2).sum() + 0.1 ** 2})
    kw('problems-1', 'i2.p4', fp['r2'], {'flipped': 0.64 / 7.04, 'carried': 1 - 0.48 / 7.04, 'unsquared': 1 - 1.6 / 7.04})
    sx, sy = np.array([20, 30, 40, 50, 60.]), np.array([12, 23, 36, 53, 73.])
    fs = ols(sx, sy)
    kw('problems-1', 'i3.p0', fs['b'], {'reverse': fs['sxx'] / fs['sxy'], 'mixed': (fs['sxy'] / 4) / (fs['sxx'] / 5), 'through-origin': (sx * sy).sum() / (sx ** 2).sum(), 'other-way': fs['sxy'] / fs['sst']})
    kw('problems-1', 'i3.p1', fs['a'], {'sign': 39.4 + 1.52 * 40, 'mean': 39.4, 'carried': 39.4 - 1.0444 * 40, 'no-sign': 21.4})
    kw('problems-1', 'i3.p2', fs['e'][2], {'flipped': 3.4, 'carried': 36 - (100.2 + 60.8), 'no-intercept': 36 - 60.8})
    kw('problems-1', 'i3.p3', fs['r2'], {'unsquared': 1.52 * 1000 / 2345.2, 'root': math.sqrt(fs['r2']), 'flipped': 1 - fs['r2']})
    chk('problems-1 i3 residuals +3.0, -1.2, -3.4, -1.6, +3.2; SST 2345.2; line gives 85 m at 70 mph', np.allclose(fs['e'], [3.0, -1.2, -3.4, -1.6, 3.2]) and near(fs['sst'], 2345.2) and near(fs['a'] + fs['b'] * 70, 85))


# ----------------------------------------------------------------------------------------------
# Level 2
# ----------------------------------------------------------------------------------------------
def level2():
    L5 = 'l5-how-sure'
    x, y = xy(node(L5, 's0')['canvas']['params']['points'])
    f = ols(x, y)
    chk('l5 s0 fit -0.24 + 0.66x, SSE 9.712, Sxx 82.5', near(f['a'], -0.24, 0.005) and near(f['b'], 0.66, 0.005) and near(f['sse'], 9.712, 0.001) and near(f['sxx'], 82.5))
    eps = np.array([-1.4, -1.2, -1.3, -0.6, 1.4, -1.6, 0.9, 1.3, -0.4, -0.7])
    chk('l5 s1 data are 1 + 0.5x plus the listed noise; caption slope 0.5 + 0.16 s/w', np.allclose(y, 1 + 0.5 * x + eps) and near(((x - 5.5) * eps).sum() / 82.5, 0.16))
    sl = np.array(node(L5, 's2')['canvas']['params']['data'])
    chk('l5 s2 the 1,000 plotted slopes have sd 0.11 and mean 0.5; exact 0.110', len(sl) == 1000 and near(sl.std(ddof=1), 0.11, 0.006) and near(sl.mean(), 0.5, 0.01) and near(1 / math.sqrt(82.5), 0.110, 5e-4))
    chk('l5 s2 most slopes between 0.28 and 0.72', 0.93 < ((sl > 0.28) & (sl < 0.72)).mean() < 0.97)
    kw(L5, 's3', f['s'], {'by-n': math.sqrt(f['sse'] / 10), 'by-n1': math.sqrt(f['sse'] / 9), 'no-root': f['sse'] / 8})
    kw(L5, 's4', f['se_b'], {'no-root': f['s'] / 82.5, 'root-n': f['s'] / math.sqrt(10), 's': f['s']})
    chk('l5 s4 0.66 is 1.3 estimated standard errors, and 1.5 true ones, from 0.5', near((f['b'] - 0.5) / f['se_b'], 1.3, 0.06) and near((f['b'] - 0.5) / 0.110, 1.5, 0.06))
    f40 = ols(*xy(node(L5, 's5')['canvas']['params']['points']))
    chk('l5 s5 the 40-point draw has s = 1.18 and Sxx = 330', near(f40['s'], 1.18, 0.006) and near(f40['sxx'], 330), '%.3f' % f40['s'])
    kw(L5, 's5', 1.102 / math.sqrt(330), {'quarter': 0.1213 / 4, 'same': 0.1213, 'sqrt2': 1.102 / math.sqrt(165)})
    tx, ty = np.array([1, 2, 3, 4.]), np.array([2.0, 1.5, 2.0, 3.5])
    ft = ols(tx, ty)
    chk('l5 s7 table: line 1 + 0.5x, residuals +-0.5', near(ft['a'], 1) and near(ft['b'], 0.5) and np.allclose(ft['e'], [0.5, -0.5, -0.5, 0.5]))
    kw(L5, 's7', ft['se_b'], {'n1': math.sqrt(1 / 3) / math.sqrt(5), 'n': math.sqrt(1 / 4) / math.sqrt(5), 's': ft['s'], 'sd': np.std(ft['e'])})
    chk('l5 s7 dividing by 3 understates by 18%', near(1 - math.sqrt(2 / 3), 0.18, 0.005))
    chk('l5 s9 SE(alpha) = 0.753 for the ten points', near(f['se_a'], 0.753, 0.001))
    f10 = ols(*xy(node(L5, 's10')['canvas']['params']['points']))
    chk('l5 s10 the 60 plotted months give beta 1.30, Sxx 950, SSE 3,480', near(f10['b'], 1.30, 0.01) and near(f10['sxx'], 950, 5) and near(f10['sse'], 3480, 20), 'b %.3f Sxx %.1f SSE %.1f' % (f10['b'], f10['sxx'], f10['sse']))
    s = math.sqrt(3480 / 58)
    kw(L5, 's10', s / math.sqrt(950), {'s': s, 'no-root': s / 950, 'ratio': 3480 / 950})
    kw(L5, 'q1', math.sqrt(100 / 25) / 4, {'s': 2, 'no-root': 2 / 16, 'by-n': math.sqrt(100 / 27) / 4})
    chk('l5 q2 a miss of 1.2 standard errors happens about a quarter of the time', near(t2(1.2, 58), 0.25, 0.03))
    kw(L5, 'q3', 6 / math.sqrt(560), {'no-root': 6 / 560, 'root-n': 6 / 6})

    L6 = 'l6-is-slope-zero'
    f = ols(*xy(node(L6, 's0')['canvas']['params']['points']))
    chk('l6 s0 the twelve plotted months give slope 0.30 with SE 0.20', near(f['b'], 0.30, 0.006) and near(f['se_b'], 0.20, 0.006), 'b %.3f se %.3f' % (f['b'], f['se_b']))
    kw(L6, 's0', 0.30 / 0.20, dict(product=0.30 * 0.20, gap=0.30 - 0.20, flip=0.20 / 0.30))
    p = t2(1.5, 10)
    kw(L6, 's1', p, {'one-tail': p / 2, 'inside': 1 - p, 'left': 1 - p / 2})
    kw(L6, 's2', 12 - 2, dict(n1=11, n=12))
    tc = stats.t.ppf(0.975, 10)
    chk('l6 s3 t(0.975, 10) = 2.228', near(tc, 2.228, 5e-4))
    kw(L6, 's3', 0.30 + tc * 0.20, {'normal': 0.30 + 1.96 * 0.20, 'one-se': 0.50, 'no-se': 0.30 + 2.228})
    kw(L6, 's4', (1.30 - 1) / 0.25, {'vs-zero': 1.30 / 0.25, 'no-se': 0.30, 'flip': -1.2})
    chk('l6 s4 p = 0.235 on 58 df; 2.5% of t58 beyond 2.00', near(t2(1.2, 58), 0.235, 5e-4) and near(stats.t.ppf(0.975, 58), 2.002, 5e-4))
    chk('l6 s5 t1: p = 0.156 at t = 4, cut-off 12.71; normal two-sided tail 0.00006', near(t2(4, 1), 0.156, 5e-4) and near(stats.t.ppf(0.975, 1), 12.71, 0.005) and near(2 * stats.norm.sf(4), 0.00006, 5e-6))
    tc = stats.t.ppf(0.975, 22)
    chk('l6 s6 t = 1.33, p = 0.196, interval -0.22 to 1.02', near(t2(0.4 / 0.3, 22), 0.196, 5e-4) and near(0.4 - tc * 0.3, -0.22, 0.005) and near(0.4 + tc * 0.3, 1.02, 0.005))
    power = stats.nct.sf(tc, 22, 0.4 / 0.3) + stats.nct.cdf(-tc, 22, 0.4 / 0.3)
    chk('l6 s6 power against a true slope of 0.40 is about a quarter', near(power, 0.25, 0.03), '%.3f' % power)
    tests = node(L6, 's9')['widget']['tests']
    mine = [(0.45, 0.30, 36, 0), (1.30, 0.25, 60, 1), (2.0, 0.5, 3, 0), (-0.40, 0.30, 24, 0), (0.30, 0.20, 12, 0), (0.85, 0.05, 60, 1)]
    chk('l6 s9 hidden test values', all(np.allclose(json.loads(t['expect']), [round((e - n0) / se, 6), round(t2((e - n0) / se, n - 2), 6)], atol=1.5e-6) for t, (e, se, n, n0) in zip(tests, mine)))
    chk('l6 s9 p = 0.143 for the strategy', near(t2(1.5, 34), 0.143, 5e-4))
    kw(L6, 'q1', 0.80 - 2.086 * 0.25, {'normal': 0.80 - 1.96 * 0.25, 'one-se': 0.55})
    chk('l6 q1 t(0.975, 20) = 2.086; q2 p = 0.004; q3 tail 0.0091', near(stats.t.ppf(0.975, 20), 2.086, 5e-4) and near(t2(-3, 58), 0.004, 5e-4) and near(stats.t.sf(2.5, 30), 0.0091, 5e-5))
    kw(L6, 'q3', 2 * 0.0091, dict(one=0.0091, complement=1 - 0.0091))

    # ---- l7: the printed summaries, from the hidden-test data, with statsmodels ----
    import statsmodels.api as sm
    from statsmodels.stats.stattools import durbin_watson, jarque_bera, omni_normtest
    L7 = 'l7-summary-table'
    env = {}
    exec(node(L7, 's8')['widget']['tests'][3]['setup'], env)
    X = sm.add_constant(np.array(env['x'], float)); yy = np.array(env['y'], float)
    r = sm.OLS(yy, X).fit()
    lines = '\n'.join(node(L7, 's0')['canvas']['params']['lines'])
    def shows(text, val, fmt):
        return (fmt % val) in text
    jb = jarque_bera(r.resid); om = omni_normtest(r.resid)
    ci = r.conf_int()
    facts = [(r.rsquared, '%.3f'), (r.rsquared_adj, '%.3f'), (r.fvalue, '%.3f'), (r.f_pvalue, '%.5f'), (r.llf, '%.2f'), (r.aic, '%.1f'), (r.bic, '%.1f'),
             (r.params[0], '%.4f'), (r.bse[0], '%.3f'), (r.tvalues[0], '%.3f'), (r.pvalues[0], '%.3f'), (ci[0][0], '%.3f'), (ci[0][1], '%.3f'),
             (r.params[1], '%.4f'), (r.bse[1], '%.3f'), (r.tvalues[1], '%.3f'), (r.pvalues[1], '%.3f'), (ci[1][0], '%.3f'), (ci[1][1], '%.3f'),
             (om[0], '%.3f'), (om[1], '%.3f'), (durbin_watson(r.resid), '%.3f'), (jb[0], '%.3f'), (jb[1], '%.3f'), (jb[2], '%.3f'), (jb[3], '%.3f'), (r.condition_number, '%.2f')]
    bad = [fmt % v for v, fmt in facts if not shows(lines, v, fmt)]
    chk('l7 s0 every figure in the printed summary matches statsmodels on the lesson data', not bad, 'not found: %s' % bad)
    chk('l7 s2 residual standard error 7.85 bp; F = t^2; Prob(F) = slope p', near(math.sqrt(r.scale), 7.85, 0.005) and near(r.fvalue, r.tvalues[1] ** 2, 1e-8) and near(r.f_pvalue, r.pvalues[1], 1e-10))
    r0 = sm.OLS(yy, np.array(env['x'], float)).fit()
    lines0 = '\n'.join(node(L7, 's6')['canvas']['params']['lines'])
    jb0 = jarque_bera(r0.resid); om0 = omni_normtest(r0.resid); ci0 = r0.conf_int()
    facts0 = [(r0.rsquared, '%.3f'), (r0.rsquared_adj, '%.3f'), (r0.fvalue, '%.3f'), (r0.f_pvalue, '%.5f'), (r0.llf, '%.2f'), (r0.aic, '%.1f'), (r0.bic, '%.1f'),
              (r0.params[0], '%.4f'), (r0.bse[0], '%.3f'), (r0.tvalues[0], '%.3f'), (ci0[0][0], '%.3f'), (ci0[0][1], '%.3f'),
              (om0[0], '%.3f'), (om0[1], '%.3f'), (durbin_watson(r0.resid), '%.3f'), (jb0[0], '%.3f'), (jb0[1], '%.3f'), (jb0[2], '%.3f'), (jb0[3], '%.3f'), (r0.condition_number, '%.2f')]
    bad = [fmt % v for v, fmt in facts0 if not shows(lines0, v, fmt)]
    chk('l7 s6 every figure in the no-constant summary matches statsmodels', not bad, 'not found: %s' % bad)
    chk('l7 s6 uncentred R2 compares SSE with sum of y^2', near(r0.rsquared, 1 - (r0.resid ** 2).sum() / (yy ** 2).sum(), 1e-12))
    kw(L7, 's1', 3.8492 / 1.301, dict(flip=1.301 / 3.8492, const=0.5985 / 1.017))
    chk('l7 s1 interval 3.849 +- 2.002 * 1.301', near(stats.t.ppf(0.975, 58), 2.002, 5e-4))
    kw(L7, 's3', 1 - (1 - 0.1312) * 59 / 58, {'raw': 0.1312, 'by-n': 1 - 0.8688 * 60 / 58, 'k': 1 - 0.8688 * 59 / 57})
    # adjusted R2 rises exactly when the new predictor has |t| > 1; R2 never falls (2,000 random data sets)
    ok_adj = ok_r2 = True
    for _ in range(2000):
        n = int(rng.integers(8, 40)); Xa = sm.add_constant(rng.normal(size=(n, 2))); z = rng.normal(size=n); ya = Xa @ [1, 0.5, -0.3] + rng.normal(size=n) + 0.3 * rng.normal() * z
        ra = sm.OLS(ya, Xa).fit(); rb = sm.OLS(ya, np.column_stack([Xa, z])).fit()
        ok_adj &= (rb.rsquared_adj > ra.rsquared_adj) == (abs(rb.tvalues[3]) > 1)
        ok_r2 &= rb.rsquared >= ra.rsquared - 1e-12
    chk('l7 s3 a new predictor raises adjusted R2 exactly when its |t| > 1', ok_adj)
    chk('l7 s3 adding a predictor never lowers R2', ok_r2)
    for nm, loc in ((L7, 's9'), ('review-2', 'i5'), ('homework-2', 'i3')):
        t = '\n'.join(node(nm, loc)['canvas']['params']['lines'])
        chk('%s %s factor summary is internally consistent (AIC, BIC, adj R2, F, intervals)' % (nm, loc),
            near(2 * 91.161 + 2 * 4, 190.3, 0.05) and near(2 * 91.161 + 4 * math.log(60), 198.7, 0.05) and near(1 - (1 - 0.9314) * 59 / 56, 0.928, 6e-4)
            and near((0.9314 / 3) / (0.0686 / 56), 253.5, 0.6) and near(0.9849 - stats.t.ppf(0.975, 56) * 0.038, 0.908, 0.002) and near(-0.2765 / 0.059, -4.659, 0.04) and '253.5' in t)
    tests = node(L7, 's8')['widget']['tests']
    okk = True
    for t in tests:
        e2 = {}; exec(t['setup'], e2)
        rr = sm.OLS(np.array(e2['y'], float), sm.add_constant(np.array(e2['x'], float))).fit()
        okk &= np.allclose(json.loads(t['expect']), [*rr.params, *rr.bse, rr.rsquared], atol=6e-5)
    chk('l7 s8 hidden test values match statsmodels', okk)
    kw(L7, 'q1', 1 - 0.70 * 24 / 21, {'raw': 0.30, 'by-n': 1 - 0.70 * 25 / 21})
    kw(L7, 'q2', (-2.5) ** 2, dict(neg=-6.25, abs=2.5))

    # ---- l8 ----
    L8 = 'l8-alpha-and-beta'
    x, y = xy(node(L8, 's0')['canvas']['params']['points'])
    f = ols(x, y)
    chk('l8 s0 fit 0.25 + 1.20x; SSE 850; Sxx 708.75; s = 5.0; SE(alpha) = 0.84', near(f['a'], 0.25, 0.001) and near(f['b'], 1.20, 0.001) and near(f['sse'], 850, 1) and near(f['sxx'], 708.75, 0.5) and near(f['s'], 5.0, 0.01) and near(f['se_a'], 0.84, 0.005),
        'a %.4f b %.4f sse %.1f sxx %.2f se_a %.4f' % (f['a'], f['b'], f['sse'], f['sxx'], f['se_a']))
    kw(L8, 's0', 0.25 / 100, dict(slope=1.20 / 100, zero=0, sum=(0.25 + 1.20) / 100))
    chk('l8 s1 with the slope fixed the sum of squares is 850 + 36 (alpha - 0.25)^2; a shift of 0.85 adds about 3%', near(((y - 1.1 - f['b'] * x) ** 2).sum() - f['sse'], 36 * (1.1 - f['a']) ** 2, 1e-6) and near(36 * 0.85 ** 2 / 850, 0.03, 0.002))
    kw(L8, 's2', 12 * 0.25 / 100, dict(root=math.sqrt(12) * 0.25 / 100, month=0.0025))
    chk('l8 s2 compounding 3.04% is inside the accepted band', abs((1.0025 ** 12 - 1) - 0.03) <= 0.0005)
    kw(L8, 's3', 1 / math.sqrt(36) / 100, {'by-n': 1 / 36 / 100, 's': 0.01})
    ssr = 1.20 ** 2 * 708.75
    kw(L8, 's4', ssr / (ssr + 850), {'no-sq': 1.2 * 708.75 / (1.2 * 708.75 + 850), 'flip': 850 / (ssr + 850), 'ratio': ssr / 850})
    chk('l8 s4 s = 5% a month is about 17% a year', near(5 * math.sqrt(12), 17, 0.5))
    tc = stats.t.ppf(0.975, 34)
    chk('l8 s6 t = 0.30, p = 0.77, interval -1.45 to 1.95, -17% to +23% a year', near(0.25 / 0.84, 0.30, 0.005) and near(t2(0.25 / 0.84, 34), 0.77, 0.005) and near(0.25 - 2.03 * 0.84, -1.45, 0.006) and near(0.25 + 2.03 * 0.84, 1.95, 0.006) and near(tc, 2.03, 0.005))
    raw = ols(x + 0.4, y + 0.4)
    chk('l8 s7 raw-return intercept is alpha + (1 - beta) rf = 0.17 on the lesson data', near(raw['a'], 0.17, 0.005) and near(raw['a'], f['a'] + (1 - f['b']) * 0.4, 1e-9))
    se = 2 / math.sqrt(36)
    kw(L8, 's9', 0.25 / se, {'annual': 3 / se, 'se-only': se, 'by-n': 0.25 / (2 / 36)}, skip=('annual-se',))   # annual-se: finding 1, below; by-n added by the fix pass
    w = {v['id']: v['value'] for v in node(L8, 's9')['widget']['wrong']}
    named = 12 * 0.25 / (math.sqrt(12) * se)   # "annualised the error with sqrt(12) but not with 12": alpha times 12, error times sqrt 12
    chk('FINDING 1: l8 s9 wrong[annual-se] = 4.5 is the value of the mistake its feedback names (alpha x 12 over error x sqrt 12 = 2.60)', near(w['annual-se'], named, 0.05), 'content %.3f; named mistake gives %.3f; 4.5 is 0.25/(2/36), dividing s by n' % (w['annual-se'], named))
    chk('l8 s9 p = 0.46; 256 months needed', near(t2(0.75, 34), 0.46, 0.005) and near((2 * 2 / 0.25) ** 2, 256))
    kw(L8, 'q0', 1.2 * 100000, dict(same=100000, inv=100000 / 1.2))
    kw(L8, 'q1', (1 - 0.5) * 0.4 / 100, dict(zero=0, rf=0.004, neg=-0.002))
    kw(L8, 'q2', 36 / 52, {'sd': 6 / 10, 'no-sq': 30 / 46, 'flip': 16 / 52})
    chk('l8 q3 SE 0.19, t = 1.55, p = 0.13', near(1.5 / math.sqrt(60), 0.194, 5e-4) and near(0.30 / (1.5 / math.sqrt(60)), 1.55, 0.005) and near(t2(1.549, 58), 0.13, 0.005))
    tests = node(L8, 's10')['widget']['tests']
    okk = True
    for t in tests:
        e2 = {}; exec(t['setup'], e2)
        rf = np.array(e2['rf'], float)
        ff = ols(np.array(e2['rm'], float) - rf, np.array(e2['rs'], float) - rf)
        okk &= np.allclose(json.loads(t['expect'].replace('-0.0', '0.0')), [ff['a'], ff['b']], atol=1e-6)
    chk('l8 s10 hidden test values', okk)

    # ---- review-2 ----
    kw('review-2', 'i0', math.sqrt(72 / 18) / math.sqrt(50), {'n1': math.sqrt(72 / 19) / math.sqrt(50), 's': 2, 'no-root': 2 / 50})
    kw('review-2', 'i1', 1 / math.sqrt(2 * 0.25), {'same': 1, 'double': 1 / math.sqrt(0.25), 'half': math.sqrt(0.5)})
    chk('review-2 i2 p = 0.005; i3 p = 0.013', near(t2(-3, 30), 0.005, 5e-4) and near(t2(-2.5, 248), 0.013, 5e-4))
    kw('review-2', 'i3', (0.90 - 1) / 0.04, dict(zero=0.90 / 0.04, abs=2.5))
    kw('review-2', 'i4', 1 - 0.60 * 29 / 27, {'raw': 0.4, 'by-n': 1 - 0.6 * 30 / 27, 'k1': 1 - 0.6 * 29 / 28})
    kw('review-2', 'i6', 0.40 / (2.4 / 6), {'by-n': 0.40 / (2.4 / 36), 'annual': 12 * 0.40 / (2.4 / 6)})
    kw('review-2', 'i7', (1 - 1.5) * 0.3 / 100, dict(pos=0.0015, zero=0, rf=0.003))
    chk('review-2 i8 s = 1, SE 0.447, t = 2.68, p = 0.115; cut-off 4.30; n-1 slip t = 3.29', near(1 / math.sqrt(5), 0.447, 5e-4) and near(1.2 * math.sqrt(5), 2.68, 0.005) and near(t2(1.2 * math.sqrt(5), 2), 0.115, 5e-4) and near(stats.t.ppf(0.975, 2), 4.30, 0.005) and near(1.2 / (math.sqrt(2 / 3) / math.sqrt(5)), 3.29, 0.005))

    # ---- homework-2 ----
    kw('homework-2', 'i0', 1.102 * math.sqrt(0.1 + 5.5 ** 2 / 82.5), {'root-n': 1.102 / math.sqrt(10), 'slope': 1.102 / math.sqrt(82.5), 'no-n': 1.102 * math.sqrt(5.5 ** 2 / 82.5)})
    ns = [n for n in range(3, 60) if 2.10 > stats.t.ppf(0.975, n - 2)]
    kw('homework-2', 'i2', ns[0], dict(df=ns[0] - 2, n18=20, normal=3))
    rows = node('homework-2', 'i2')['canvas']['params']['rows']
    chk('homework-2 i2 cut-off table', all(near(float(c), stats.t.ppf(0.975, int(d)), 6e-4) for d, c in rows))
    rows = node('homework-2', 'i3')['widget']['rows']
    chk('homework-2 i3 adjusted R2 0.9277 and F 253.4', near(rows[0][1]['answer'], 1 - 0.0686 * 59 / 56, 6e-4) and near(rows[1][1]['answer'], (0.9314 / 3) / (0.0686 / 56), 0.6))
    okk = True
    for t in node('homework-2', 'i4')['widget']['tests']:
        e2 = {}; exec(t['setup'], e2)
        ff = ols(e2['x'], e2['y'])
        okk &= np.allclose(json.loads(t['expect']), [ff['a'], ff['b'], ff['se_a'], ff['se_b']], atol=1e-6)
    chk('homework-2 i4 hidden test values', okk)
    rows = node('homework-2', 'i5')['widget']['rows']
    chk('homework-2 i5 hedge 200,000 and residual sd 15,000', rows[0][1]['answer'] == 0.8 * 250000 and rows[1][1]['answer'] == 0.06 * 250000)
    kw('homework-2', 'i6', (5 / 0.1) ** 2, {'no-sq': 5 / 0.1}, skip=('lin',))   # lin: finding 2, below
    w = {v['id']: v['value'] for v in node('homework-2', 'i6')['widget']['wrong']}
    # fix pass: the check as first written tested 5/0.1^2 = 2,500, a fact that is false whatever the content says; it now checks that the line names 25/0.1 = 250
    lin = node('homework-2', 'i6')['feedback']['byKey']['lin']
    chk('FINDING 2: homework-2 i6 feedback for wrong[lin] names the mistake that gives 250 (25/0.1)', near(5 ** 2 / 0.1, w['lin'], 1e-9) and '25/0.1 = 250' in lin and '(5/0.1)^2 = 2{,}500' in lin, lin)
    tc = stats.t.ppf(0.975, 46)
    chk('homework-2 i7 model answer figures', near(tc, 2.013, 5e-4) and near(0.35 / 0.29, 1.21, 0.005) and near(t2(0.35 / 0.29, 46), 0.23, 0.005) and near(0.35 - tc * 0.29, -0.23, 0.005) and near(0.35 + tc * 0.29, 0.93, 0.005)
        and near((0.62 - 1) / 0.06, -6.33, 0.005) and near(0.35 + 0.38 * 0.4, 0.50, 0.003) and near(2 / math.sqrt(48), 0.29, 0.005) and near((2 * 2 / 0.35) ** 2, 131, 0.6) and near(1.0035 ** 12 - 1, 0.043, 5e-4))
    hx = np.array([-1.2, 0.4, 0.9, -0.3, 1.5, -0.8, 0.2, 1.1]); hy = np.array([-2.28, 0.72, 1.68, -0.73, 2.95, -1.46, 0.35, 2.13])
    fh = ols(hx, hy)
    chk('homework-2 i8 example: slope 1.925, SE 0.0326, t = -2.29, 2 inside the 95% interval and outside the 90% one', near(fh['b'], 1.925, 5e-4) and near(fh['se_b'], 0.0326, 5e-5) and near((fh['b'] - 2) / fh['se_b'], -2.29, 0.005)
        and abs(fh['b'] - 2) < stats.t.ppf(0.975, 6) * fh['se_b'] and abs(fh['b'] - 2) > stats.t.ppf(0.95, 6) * fh['se_b'])

    # ---- problems-2 ----
    P = 'problems-2'
    kw(P, 'i0.p0', math.sqrt(2304 / 16), {'by-n': math.sqrt(2304 / 18), 'n-1': math.sqrt(2304 / 17), 'no-root': 2304 / 16})
    kw(P, 'i0.p1', 12 / 8, {'no-root': 12 / 64, 'variance': 144 / 8, 'carried': math.sqrt(2304 / 18) / 8})
    kw(P, 'i0.p2', 2.4 / 1.5, {'inverted': 1.5 / 2.4, 'carried': 2.4 / 0.1875, 'carried-n': 2.4 / (math.sqrt(128) / 8)})
    kw(P, 'i0.p3', 2.4 / (12 / math.sqrt(256)), {'no-root': 4 * 1.6, 'same': 1.6, 'carried': 2 * 12.8})
    chk('problems-2 i0 cut-off 2.120 on 16 df', near(stats.t.ppf(0.975, 16), 2.120, 5e-4))
    F = 0.2 / 0.8 * 40
    kw(P, 'i1.p0', F, {'no-df': 0.25, 'by-n': 0.25 * 42, 'n-1': 0.25 * 41})
    kw(P, 'i1.p1', math.sqrt(F), {'no-root': 10, 'half': 5, 'carried': math.sqrt(10.5), 'carried-df': math.sqrt(0.25)})
    kw(P, 'i1.p2', 0.85 / 3.16, {'times': 0.85 * 3.16, 'inverted': 3.16 / 0.85, 'carried-f': 0.85 / 10, 'carried': 0.85 / 3.2404})
    kw(P, 'i1.p3', 0.85 - 2.021 * 0.269, {'normal': 0.85 - 1.96 * 0.269, 'upper': 0.85 + 2.021 * 0.269, 'no-crit': 0.85 - 0.269, 'carried': 0.85 - 2.021 * 0.085})
    chk('problems-2 i1 t(0.975, 40) = 2.021; i3 t(0.975, 48) = 2.011', near(stats.t.ppf(0.975, 40), 2.021, 5e-4) and near(stats.t.ppf(0.975, 48), 2.011, 5e-4))
    kw(P, 'i2.p0', (0.45 - 0.4 * 0.25) / 100, {'raw': 0.0045, 'beta': (0.45 - 0.6 * 0.25) / 100, 'sign': (0.45 + 0.1) / 100})
    kw(P, 'i2.p1', 2.5 / 10 / 100, {'by-n': 2.5 / 100 / 100, 'variance': 2.5 ** 2 / 100 / 100})
    kw(P, 'i2.p2', 0.35 / 0.25, {'raw': 0.45 / 0.25, 'beta': 0.30 / 0.25, 'carried-n': 0.35 / 0.025, 'inverted': 0.25 / 0.35})
    kw(P, 'i2.p3', math.ceil(100 * (2 / 1.4) ** 2), {'raw': math.ceil(100 * (2 / 1.8) ** 2), 'linear': math.ceil(100 * 2 / 1.4), 'beta': math.ceil(100 * (2 / 1.2) ** 2), 'round-down': 204, 'extra': 105})
    s = math.sqrt(588 / 48)
    kw(P, 'i3.p0', s / 100, {'by-n': math.sqrt(588 / 50) / 100, 'n-1': math.sqrt(588 / 49) / 100, 'no-root': 588 / 48 / 100})
    kw(P, 'i3.p1', s / math.sqrt(49 * 25), {'no-n': s / 5, 'variance': s / math.sqrt(49 * 5), 'no-root': s ** 2 / (49 * 25)})
    kw(P, 'i3.p2', (0.74 - 1) / 0.10, {'zero': 7.4, 'sign': 2.6, 'carried': -0.26 / 0.7, 'variance': -0.26 / 0.2236})
    kw(P, 'i3.p3', 0.74 + 2.011 * 0.10, {'normal': 0.74 + 1.96 * 0.10, 'lower': 0.74 - 2.011 * 0.10, 'carried': 0.74 + 2.011 * 0.7})


# ----------------------------------------------------------------------------------------------
# Level 3
# ----------------------------------------------------------------------------------------------
def nw_se(x, e, lags):
    """Newey-West (Bartlett) standard error of the slope in y = a + b x, no small-sample correction (statsmodels default)."""
    n = len(x)
    X = np.column_stack([np.ones(n), x])
    u = X * e[:, None]
    S = u.T @ u
    for l in range(1, lags + 1):
        w = 1 - l / (lags + 1)
        G = u[l:].T @ u[:-l]
        S += w * (G + G.T)
    B = np.linalg.inv(X.T @ X)
    return math.sqrt((B @ S @ B)[1, 1])


def level3():
    import statsmodels.api as sm
    from statsmodels.stats.stattools import durbin_watson
    from statsmodels.stats.outliers_influence import variance_inflation_factor
    L9 = 'l9-several-predictors'
    x1 = np.array([1, 2, 3, 4, 5, 6.]); x2 = np.array([3, 3, 2, 2, 1, 1.]); y = np.array([12.0, 13.3, 11.3, 12.3, 10.3, 11.0])
    X = np.column_stack([np.ones(6), x1, x2])
    b = np.linalg.solve(X.T @ X, X.T @ y)
    sse = ((y - X @ b) ** 2).sum(); sst = ((y - y.mean()) ** 2).sum()
    chk('l9 six days: coefficients (2.2, 1.0, 3.0), SSE 0.12, SST 5.62, R2 0.9786, adjusted 0.9644', np.allclose(b, [2.2, 1.0, 3.0]) and near(sse, 0.12) and near(sst, 5.62) and near(1 - sse / sst, 0.9786, 5e-5) and near(1 - (sse / sst) * 5 / 3, 0.9644, 5e-5))
    kw(L9, 's0', 12.3 - 11.3, dict(reversed=-1.0, level=12.3, pair12=13.3 - 12.0))
    rows = node(L9, 's3')['widget']['rows']
    G = X.T @ X
    chk('l9 s3 X^T X entries and s4 X^T y', [rows[0][2]['answer'], rows[0][3]['answer'], rows[1][2]['answer'], rows[1][3]['answer'], rows[2][3]['answer']] == [G[0, 1], G[0, 2], G[1, 1], G[1, 2], G[2, 2]] and np.allclose(X.T @ y, [70.2, 239.2, 144.4]))
    okk = True
    for t in node(L9, 's4')['widget']['tests']:
        e2 = {}; exec(t.get('setup', ''), e2)
        got = eval(t['call'].replace('fit(', '_fit('), dict(e2, _fit=lambda a, c, d: np.linalg.lstsq(np.column_stack([np.ones(len(a)), a, c]), np.array(d, float), rcond=None)[0]))
        okk &= np.allclose(got, json.loads(t['expect']), atol=1e-6)
    chk('l9 s4 hidden test values', okk)
    chk('l9 s5 three days fit exactly with (0.8, 1.3, 3.3)', np.allclose(X[:3] @ [0.8, 1.3, 3.3], y[:3]))
    kw(L9, 's6', 1 - 0.0204 * 5 / 2, {'old-k': 1 - 0.0204 * 5 / 3, 'plain': 0.9796, 'over-n': 1 - 0.0204 * 6 / 2})
    f1 = ols(x1, y); fd = ols(x1, x2)
    chk('l9 s7 one-predictor slope -0.37 = 1.0 + 3.0 * (-0.457), delta = -8/17.5', near(f1['b'], -0.37, 0.005) and near(fd['b'], -8 / 17.5) and near(f1['b'], b[1] + b[2] * fd['b'], 1e-12))
    kw(L9, 's10', (0.01 + 1.08 * 1.0 - 0.42 * 0.5) / 100, {'no-value': (0.01 + 1.08) / 100, 'plus': (0.01 + 1.08 + 0.21) / 100, 'no-const': (1.08 - 0.21) / 100})
    kw(L9, 'q0', 1.5 + 0.8 * 5 + 2.1 * 1.2, {'no-vol': 1.5 + 4.0, 'no-const': 4.0 + 2.52})
    kw(L9, 'q2', 1 - 0.70 * 39 / 36, {'k-plus': 1 - 0.70 * 40 / 36, 'plain': 0.30})
    # "Extra predictors always raise R2" (l9 summary, review-3 i4): R2 need not rise
    # a new column z that is orthogonal to the ones, to x1 and to the residuals of y on x1: a real, non-constant predictor that adds nothing
    Xo = np.column_stack([np.ones(6), x1]); z = np.array([1, -1, -1, 1, 1, -1.]); z = z - Xo @ np.linalg.lstsq(Xo, z, rcond=None)[0]
    ry = y - Xo @ np.linalg.lstsq(Xo, y, rcond=None)[0]
    z = z - (z @ ry) / (ry @ ry) * ry
    r_a = 1 - (ry ** 2).sum() / sst
    Xz = np.column_stack([Xo, z]); r_b = 1 - ((y - Xz @ np.linalg.lstsq(Xz, y, rcond=None)[0]) ** 2).sum() / sst
    # fix pass: the check as first written asserted r_b > r_a, which the construction makes false whatever the content says; it now checks the fact and the wording
    chk('l9: a non-constant predictor orthogonal to the residuals leaves R2 unchanged', near(r_b, r_a, 1e-12), 'R2 %.6f before, %.6f after' % (r_a, r_b))
    txt8 = load(L9)['summary']['ideas'][2] + ' ' + node('review-3', 'i4')['widget']['options'][1]['why']
    chk('FINDING 8: l9 summary and review-3 i4 say extra predictors never lower R2, not that they always raise it', 'always raise' not in txt8 and txt8.count('never lower') == 2, txt8)

    # ---- l10 ----
    L10 = 'l10-collinearity'
    chk('l10 s0 coefficient sums 1.057 and 1.078, differences 1.727 and -2.042', near(1.392 - 0.335, 1.057) and near(-0.482 + 1.560, 1.078) and near(1.392 + 0.335, 1.727) and near(-0.482 - 1.560, -2.042))
    chk('l10 s1 ellipse constant 0.0599 = chi2(2, 0.95)/100', near(stats.chi2.ppf(0.95, 2) / 100, 0.0599, 5e-5))
    kw(L10, 's1', 1 / math.sqrt(1 - 0.95 ** 2), dict(variance=1 / (1 - 0.95 ** 2), r=0.95))
    kw(L10, 's2', 1 / (1 - 0.95 ** 2), {'se': 1 / math.sqrt(1 - 0.95 ** 2), 'no-square': 1 / (1 - 0.95)})
    kw(L10, 's3', np.linalg.inv([[1, 0.99], [0.99, 1]])[0, 0], {'no-sq': 1 / (1 - 0.99), 'det': np.linalg.det([[1, 0.99], [0.99, 1]])})
    ev = np.linalg.eigvalsh([[1, 0.95], [0.95, 1]])
    kw(L10, 's4', ev[1] / ev[0], {'vif': 1 / (1 - 0.95 ** 2), 'inv': ev[0] / ev[1]})
    Xc = np.array([[1, 0.3, 0.6], [1, -1.1, -2.2], [1, 0.8, 1.6], [1, -0.2, -0.4]])
    chk('l10 s5 X^T X as printed and singular', np.allclose(Xc.T @ Xc, [[4, -0.2, -0.4], [-0.2, 1.98, 3.96], [-0.4, 3.96, 7.92]]) and abs(np.linalg.det(Xc.T @ Xc)) < 1e-12)
    chk('l10 s6 summary consistent: t = coef/se, F and p from R2, alone-t from R2 (table s9), VIF 10.3', near(0.7245 / 0.431, 1.682, 0.004) and near(-0.1936 / 0.437, -0.443, 0.002) and near((0.124 / 2) / (0.876 / 117), 8.299, 0.05)
        and near(stats.f.sf(8.299, 2, 117), 0.000426, 2e-6) and near(math.sqrt(0.123 / 0.877 * 118), 4.06, 0.03) and near(math.sqrt(0.103 / 0.897 * 118), 3.68, 0.03) and near(math.sqrt(0.116 / 0.884 * 118), 3.93, 0.03) and near(1 / (1 - 0.95 ** 2), 10.3, 0.05))
    okk = True
    for t in node(L10, 's10')['widget']['tests']:
        e2 = {}; exec(t.get('setup', ''), e2)
        cols = eval(re.search(r'vifs\((.*)\)\]$', t['call']).group(1), e2)
        Xv = sm.add_constant(np.column_stack(cols).astype(float))
        okk &= np.allclose([variance_inflation_factor(Xv, j + 1) for j in range(len(cols))], json.loads(t['expect']), atol=6e-5)
    chk('l10 s10 hidden test values equal statsmodels variance_inflation_factor (with a constant)', okk)
    cap = [8.2, 3.1, 15.6, 1.2, 40.3, 6.5, 2.4, 22.0, 4.8, 11.7]
    chk('l10 s10 test 4 second column is the log of market cap', np.allclose(np.log(cap), [2.1041, 1.1314, 2.7473, 0.1823, 3.6964, 1.8718, 0.8755, 3.091, 1.5686, 2.4596], atol=6e-5))
    kw(L10, 'q0', 1 / math.sqrt(1 - 0.64), {'vif': 1 / 0.36, 'no-sq': 1 / (1 - 0.8)})
    kw(L10, 'q3', 1.9 / 0.1, {'vif': 1 / (1 - 0.81), 'inv': 0.1 / 1.9})
    # l10 s4 / l7 s2: the lesson's condition number (eigenvalue ratio of the correlation matrix) against statsmodels' Cond. No.
    env = {}; exec(node('l7-summary-table', 's8')['widget']['tests'][3]['setup'], env)
    Xs = sm.add_constant(np.array(env['x'], float)); res = sm.OLS(np.array(env['y'], float), Xs).fit()
    eig = np.linalg.eigvalsh(Xs.T @ Xs)
    # fix pass: the check as first written compared two different quantities, so it failed whatever the content said; it now checks the convention and the sentence that reconciles it
    chk('l10 s4 / l7: statsmodels Cond. No. is the square root of the eigenvalue ratio of X^T X (raw X with constant)', near(math.sqrt(eig[1] / eig[0]), res.condition_number, 1e-6), 'sqrt ratio %.4f, Cond. No. %.4f' % (math.sqrt(eig[1] / eig[0]), res.condition_number))
    pr9 = node(L10, 's4')['prose']
    chk('FINDING 9: l10 s4 says statsmodels Cond. No. is on another scale (square root of the eigenvalue ratio of X^T X)', '`Cond. No.`' in pr9 and 'square root of the eigenvalue ratio' in pr9, pr9)

    # ---- l11 ----
    L11 = 'l11-assumptions-fail'
    x, y = xy(node(L11, 's0')['canvas']['params']['points'])
    f = ols(x, y); ae = np.abs(f['e'])
    chk('l11 s0 fit 1.86 + 0.539x; three largest misses at 9, 11, 12 (1.44, 0.72, 1.10); others 0.14, 0.39, 0.44', near(f['a'], 1.86, 0.005) and near(f['b'], 0.539, 5e-4) and set(np.argsort(ae)[-3:]) == {8, 10, 11} and np.allclose(ae[[8, 10, 11, 4, 5, 9]], [1.44, 0.72, 1.10, 0.14, 0.39, 0.44], atol=0.006))
    pts = np.array(node(L11, 's1')['canvas']['params']['points'])
    series = np.append(pts[:, 0], pts[-1, 1])
    chk('l11 s1 41 residuals; slope of today on yesterday 0.72; Durbin-Watson 0.58', len(series) == 41 and np.allclose(pts[1:, 0], pts[:-1, 1]) and near(ols(pts[:, 0], pts[:, 1])['b'], 0.72, 0.01) and near(durbin_watson(series), 0.58, 0.01), 'slope %.3f dw %.3f' % (ols(pts[:, 0], pts[:, 1])['b'], durbin_watson(series)))
    e8 = np.array(node(L11, 's3')['canvas']['params']['series'][0]['values'])
    d = (np.diff(e8) ** 2).sum() / (e8 ** 2).sum()
    kw(L11, 's3', d, {'inv': 1 / d, 'two': 2.0})
    chk('l11 s3 squared changes add to 0.55, squares to 1.56, rho about 0.82', near((np.diff(e8) ** 2).sum(), 0.55) and near((e8 ** 2).sum(), 1.56) and near(1 - d / 2, 0.82, 0.005))
    # fix pass: the values are kept (they sum to 0.2); the check now asks that the question no longer calls them the whole set of a fit's residuals
    q10 = node(L11, 's3')['question']
    chk('FINDING 10: l11 s3 the eight values sum to %.2f, so the question calls them a run from a longer record' % e8.sum(), abs(e8.sum()) < 1e-9 or 'longer record' in q10, q10)
    w = node(L11, 's4')['widget']
    env = {}; exec(w['prelude'], env)
    def ses(xv, yv):
        Xm = sm.add_constant(np.array(xv, float)); yv = np.array(yv, float)
        return [sm.OLS(yv, Xm).fit().bse[1], sm.OLS(yv, Xm).fit(cov_type='HC1').bse[1], sm.OLS(yv, Xm).fit(cov_type='HAC', cov_kwds={'maxlags': 5}).bse[1]]
    exp = [json.loads(t['expect']) for t in w['tests']]
    got = [ses(env['sig'], env['ret']), ses(env['mkt'], env['stk']), ses(range(1, 11), [1.1, 2.3, 2.8, 4.5, 4.9, 6.8, 6.6, 8.9, 8.7, 11.2]), ses(env['mkt'][:60], env['stk'][:60])]
    chk('l11 s4 hidden test values match statsmodels (usual, HC1, HAC 5 lags)', np.allclose(exp, got, atol=6e-5))
    rs = sm.OLS(np.array(env['ret']), sm.add_constant(np.array(env['sig']))).fit()
    chk('l11 s4 d = 0.38; t falls from 2.13 to 1.44; plotted residuals are the fit residuals', near(durbin_watson(rs.resid), 0.38, 0.006) and near(rs.params[1] / got[0][0], 2.13, 0.006) and near(rs.params[1] / got[0][2], 1.44, 0.006)
        and np.allclose(node(L11, 's4')['canvas']['params']['series'][0]['values'], rs.resid, atol=0.006))
    chk('l11 s4 my Newey-West matches statsmodels HAC', near(nw_se(np.array(env['sig']), rs.resid, 5), got[0][2], 1e-9))
    e60 = np.array(node(L11, 's5')['canvas']['params']['series'][0]['values'])
    chk('l11 s5 d = 1.81 for the 60 monthly residuals', near(durbin_watson(e60), 1.81, 0.006), '%.3f' % durbin_watson(e60))
    chk('l11 s6 summary consistent: t = coef/se; HAC SE 0.116 gives t = 1.70, p = 0.09', near(0.1970 / 0.042, 4.643, 0.06) and near(3.1016 / 0.817, 3.795, 0.004) and near(0.197 / 0.116, 1.70, 0.005) and near(2 * stats.norm.sf(0.197 / 0.116), 0.09, 0.005))
    fac = lambda h: math.sqrt(1 + 2 * sum((1 - j / h) ** 2 for j in range(1, h)))
    kw(L11, 's9', 4.0 / 3.63, {'same': 4.0, 'sqrt20': 4.0 / math.sqrt(20), 'times': 4.0 * 3.63})
    chk('l11 s9 simulated factor 3.63 agrees with the homework formula at h = 20 (3.65)', near(fac(20), 3.63, 0.05))
    kw(L11, 'q1', 2.2 / 2.0, {'inv': 2.0 / 2.2})
    chk('l11 q1 rho about 0.45', near(1 - 1.1 / 2, 0.45))

    # ---- l12 ----
    L12 = 'l12-matching-statsmodels'
    env = {}; exec(node(L12, 's2')['widget']['tests'][0]['setup'], env)
    Xm = sm.add_constant(np.column_stack([env['mkt'], env['value']])); yy = np.array(env['y'], float)
    r = sm.OLS(yy, Xm).fit()
    lines = '\n'.join(node(L12, 's0')['canvas']['params']['lines'])
    facts = [(r.rsquared, '%.3f'), (r.rsquared_adj, '%.3f'), (r.fvalue, '%.2f'), (r.f_pvalue, '%.6f')] + [(v, '%.4f') for v in r.params] + [(v, '%.3f') for v in r.bse] + [(v, '%.3f') for v in r.tvalues] + [(v, '%.3f') for v in r.pvalues]
    bad = [fmt % v for v, fmt in facts if (fmt % v) not in lines]
    chk('l12 s0 every figure in the printed summary matches statsmodels on the lesson data', not bad, 'not found: %s' % bad)
    chk('l12 s0 SSE 51.467, scale 4.2889', near(r.ssr, 51.467, 5e-4) and near(r.scale, 4.2889, 5e-5))
    kw(L12, 's0', r.ssr / r.scale, dict(n=15, n1=14))
    chk('l12 s0 slip figures 3.431 and 3.676; s2 11% too small', near(r.ssr / 15, 3.431, 5e-4) and near(r.ssr / 14, 3.676, 5e-4) and near(1 - math.sqrt(12 / 15), 0.11, 0.005))
    rows = node(L12, 's1')['widget']['rows']
    chk('l12 s1 degrees of freedom table', [(q[3]['answer'], q[4]['answer']) for q in rows] == [(2, 12), (3, 56), (1, 248)])
    V = np.linalg.inv(Xm.T @ Xm)
    shown = np.array([[float(c.replace('−', '-')) for c in row] for row in node(L12, 's3')['canvas']['params']['matrices'][0]['rows']])
    chk('l12 s3 printed inverse of X^T X', np.allclose(shown, V, atol=6e-6))
    kw(L12, 's3', r.bse[2], {'no-sqrt': r.scale * V[2, 2], 'n-div': math.sqrt(r.ssr / 15 * V[2, 2]), 'no-s2': math.sqrt(V[2, 2])})
    tv = 0.7941 / 0.3838
    kw(L12, 's4', t2(tv, 12), {'normal': 2 * stats.norm.sf(tv), 'one': stats.t.sf(tv, 12), 'one-normal': stats.norm.sf(tv)})
    chk('l12 s5 ESS 143.962, SST 195.429', near(r.ess, 143.962, 5e-4) and near(r.centered_tss, 195.429, 5e-4))
    kw(L12, 's5', r.fvalue, {'no-k': r.ess / r.scale, 'swap': 1 / r.fvalue, 'raw': r.ess / r.ssr})
    r1 = sm.OLS(yy, sm.add_constant(np.array(env['mkt'], float))).fit()
    tab = node(L12, 's6')['canvas']['params']['rows']
    chk('l12 s6 market-only table', np.allclose([float(v) for v in tab[0][1:]], [r1.params[0], r1.bse[0], r1.tvalues[0], r1.pvalues[0]], atol=6e-4) and np.allclose([float(v) for v in tab[1][1:]], [r1.params[1], r1.bse[1], r1.tvalues[1], r1.pvalues[1]], atol=6e-4))
    kw(L12, 's6', r1.fvalue, {'t': r1.tvalues[1], 'old': r.fvalue, 'twice': 2 * r1.tvalues[1]})
    chk('l12 s6 F p-value equals the slope p-value', near(r1.f_pvalue, r1.pvalues[1], 1e-12))
    chk('l12 s10 t11 gives 0.0101, the normal 0.0019', near(t2(3.10, 11), 0.0101, 5e-5) and near(2 * stats.norm.sf(3.10), 0.0019, 5e-5))
    kw(L12, 'q0', 10 / 20, dict(n=10 / 24, n1=10 / 23, nk=10 / 21))
    kw(L12, 'q1', (0.25 / 3) / (0.75 / 40), {'no-df': 0.25 / 0.75, 'n1': (0.25 / 3) / (0.75 / 43)})
    chk('l12 q1 F = 4.444 on 3 and 40 df is significant at 1%', stats.f.sf(4.444, 3, 40) < 0.01)
    kw(L12, 'q2', 9, dict(neg=-9, t=-3))
    chk('l12 q3 p-values 0.0637 and 0.0278', near(t2(2.2, 7), 0.0637, 5e-5) and near(2 * stats.norm.sf(2.2), 0.0278, 5e-5))
    w9 = node(L12, 's9')['widget']
    summ = lambda cols, yv: sm.OLS(np.array(yv, float), sm.add_constant(np.column_stack(cols).astype(float))).fit()
    okk = True
    for t in w9['tests']:
        e2 = {}; exec(t.get('setup', ''), e2)
        m = re.match(r"(?:\[round\(float\(v\), 4\) for v in |round\(float\()ols_summary\((.*)\)\['(\w+)'\]", t['call'])
        args = eval('(' + m.group(1) + ')', e2); rr = summ(*args)
        val = dict(params=rr.params, scale=rr.scale, bse=rr.bse, tvalues=rr.tvalues, pvalues=rr.pvalues, rsquared=rr.rsquared, rsquared_adj=rr.rsquared_adj, fvalue=rr.fvalue, f_pvalue=rr.f_pvalue)[m.group(2)]
        okk &= np.allclose(np.round(val, 4), json.loads(t['expect']), atol=1e-9)
    chk('l12 s9 hidden test values match statsmodels', okk)

    # ---- review-3 / homework-3 / problems-3 ----
    kw('review-3', 'i0', 0.5 + 2 * -0.3, dict(true=0.5, plus=0.5 + 2 * 0.3, sign=0.6 - 0.5))
    kw('review-3', 'i1', math.sqrt(1 / (1 - 0.75)), dict(vif=4, r=1 / 0.75))
    kw('review-3', 'i3', 0.9 / math.sqrt(2.5 * 0.04), {'no-sqrt': 0.9 / (2.5 * 0.04), 'no-s2': 0.9 / math.sqrt(0.04)})
    chk('review-3 i4 adjusted R2 0.356 and 0.311', near(1 - 0.60 * 29 / 27, 0.356, 5e-4) and near(1 - 0.57 * 29 / 24, 0.311, 5e-4))
    kw('review-3', 'i7', (12 / 4) / (35 / 35), {'raw': 12 / 35, 'n': (12 / 4) / (35 / 40), 'swap': (35 / 35) / (12 / 4)})
    chk('review-3 i7 p = 0.031', near(stats.f.sf(3.0, 4, 35), 0.031, 5e-4))
    H = 'homework-3'
    kw(H, 'i0', 0.8 + 1.5 * 0.4, dict(true=0.8, prod=0.6))
    kw(H, 'i2', 120 * 6.25, dict(sqrt=120 * 2.5, plus=120 + 6))
    okk = True
    for t in node(H, 'i3')['widget']['tests']:
        e2 = {}; exec(t.get('setup', ''), e2)
        args = eval('(' + re.search(r'hc1_se\((.*)\)\]$', t['call']).group(1) + ')', e2)
        okk &= np.allclose(np.round(sm.OLS(np.array(args[1], float), sm.add_constant(np.column_stack(args[0]).astype(float))).fit(cov_type='HC1').bse, 4), json.loads(t['expect']), atol=1e-9)
    chk('homework-3 i3 hidden test values match statsmodels HC1', okk)
    kw(H, 'i4', 3.2 / fac(10), {'sqrt10': 3.2 / math.sqrt(10), 'nosqrt': 3.2 / fac(10) ** 2})
    kw(H, 'i5', math.sqrt(16 / 20), {'var': 16 / 20, 'n1': math.sqrt(17 / 20)})
    chk('homework-3 i6 VIF 5.3, SE factor 2.3; i7 VIF 16.9, factor 4.1, overlap factor 3.7, F about 3', near(1 / (1 - 0.81), 5.3, 0.05) and near(math.sqrt(1 / 0.19), 2.3, 0.05) and near(1 / (1 - 0.97 ** 2), 16.9, 0.05) and near(math.sqrt(1 / (1 - 0.97 ** 2)), 4.1, 0.05) and near(fac(21), 3.7, 0.05) and near(41 / 3.7 ** 2, 3, 0.05))
    P = 'problems-3'
    kw(P, 'i0.p0', (1.74 - 1.5) / 0.8, {'no-divide': 0.24, 'sign': -0.3, 'times': 0.24 * 0.8})
    kw(P, 'i0.p1', 0.30 * 10 / 5, {'inverted': 0.30 * 5 / 10, 'same': 0.30, 'carried': 0.24 * 10 / 5})
    kw(P, 'i0.p2', 1 / (1 - 0.36), {'no-square': 1 / (1 - 0.6), 'root': math.sqrt(1 / 0.64), 'r2': 0.36, 'carried': 1 / (1 - 0.48 ** 2)})
    kw(P, 'i0.p3', 0.05 / 1.25, {'by-vif': 0.05 / 1.5625, 'times': 0.05 * 1.25, 'times-vif': 0.05 * 1.5625, 'carried': 0.05 / math.sqrt(1.2994)})
    bb = np.linalg.solve([[40, 24], [24, 30]], [88, 45])
    kw(P, 'i1.p0', bb[0], {'simple': 88 / 40, 'cramer-sign': (30 * 88 + 24 * 45) / 624, 'swapped': bb[1]})
    kw(P, 'i1.p1', bb[1], {'simple': 45 / 30, 'sign': (45 + 60) / 30, 'carried': (45 - 24 * 2.2) / 30, 'no-sign': 0.5})
    ess = bb @ [88, 45]
    kw(P, 'i1.p2', 250 - ess, {'sign': 250 - (2.5 * 88 + 0.5 * 45), 'ess': ess, 'carried': 250 - (2.2 * 88 - 0.26 * 45)})
    kw(P, 'i1.p3', 52.5 / 21, {'by-n': 52.5 / 24, 'n-2': 52.5 / 22, 'n-1': 52.5 / 23, 'carried': 68.1 / 21})
    kw(P, 'i1.p4', 1 - 2.5 / (250 / 23), {'plain': ess / 250, 'n': 1 - 2.5 / (250 / 24), 'carried': 1 - 2.1875 / (250 / 23), 'carried-n2': 1 - (52.5 / 22) / (250 / 23)})
    kw(P, 'i2.p0', math.sqrt(4500 / 500) / 100, {'by-n': math.sqrt(4500 / 503) / 100, 'no-root': 9 / 100})
    kw(P, 'i2.p1', math.sqrt(9 * 0.0004), {'no-root-c': 3 * 0.0004, 's2c': 9 * 0.0004, 'carried': 9 * math.sqrt(0.0004)})
    kw(P, 'i2.p2', 0.21 / 0.06, {'carried': 0.21 / 0.18, 'no-root': 0.21 / 0.0036, 'inverted': 0.06 / 0.21})
    kw(P, 'i2.p3', 3.5 / fac(5), {'no-root': 3.5 / 3.4, 'no-two': 3.5 / math.sqrt(2.2), 'times': 3.5 * fac(5), 'carried': (0.21 / 0.18) / fac(5), 'root-h': 3.5 / math.sqrt(5)})
    pr = 0.05 - 0.08 * 10 - 0.03 * -5
    kw(P, 'i3.p0', pr / 100, {'spread-sign': (0.05 - 0.8 - 0.15) / 100, 'no-intercept': (-0.8 + 0.15) / 100, 'all-signs': (0.05 + 0.8 - 0.15) / 100, 'no-sign': 0.006})
    kw(P, 'i3.p1', (-0.90 - pr) / 100, {'flipped': 0.003, 'carried': 0.0, 'no-intercept': (-0.90 + 0.65) / 100})
    e7 = np.array([0.20, 0.30, 0.25, 0.10, -0.10, -0.20, -0.25])
    dw = lambda e: (np.diff(e) ** 2).sum() / (e ** 2).sum()
    e8 = np.append(e7, -0.30)
    kw(P, 'i3.p2', dw(e8), {'no-week-8': dw(e7), 'flipped': dw(np.append(e7, 0.30)), 'fitted': dw(np.append(e7, -0.60)), 'inverted': 1 / dw(e8)})
    chk('problems-3 i3 residuals add to 0; stated sums 0.315 and 0.0875; direct lag-1 correlation 0.73', near(e8.sum(), 0) and near((e7 ** 2).sum(), 0.315) and near((np.diff(e7) ** 2).sum(), 0.0875) and near((e8[1:] * e8[:-1]).sum() / (e8 ** 2).sum(), 0.73, 0.005))
    kw(P, 'i3.p3', 1 - 0.2222 / 2, {'half': 0.2222 / 2, 'no-two': 1 - 0.2222, 'carried': 1 - 0.2778 / 2, 'carried-flip': 1 - 0.963 / 2})


# ----------------------------------------------------------------------------------------------
# Monte Carlo: every statistical claim
# ----------------------------------------------------------------------------------------------
def monte_carlo():
    R = 200000
    x = np.arange(1, 11.); xc = x - x.mean(); sxx = (xc ** 2).sum()
    eps = rng.normal(size=(R, 10)); Y = 1 + 0.5 * x + eps
    b = (Y * xc).sum(1) / sxx; a = Y.mean(1) - b * x.mean()
    res = Y - a[:, None] - b[:, None] * x
    sse = (res ** 2).sum(1); s = np.sqrt(sse / 8)
    chk('MC l5: the fitted slope is unbiased (mean 0.5) with sd sigma/sqrt(Sxx) = 0.110', near(b.mean(), 0.5, 0.002) and near(b.std(), 0.110, 0.002), 'mean %.4f sd %.4f' % (b.mean(), b.std()))
    chk('MC l5 s0: refits usually land within about 0.2 of 0.5', (np.abs(b - 0.5) < 0.22).mean() > 0.93)
    chk('MC l5 s3: SSE/(n-2) is unbiased for sigma^2; SSE/n and SSE/(n-1) understate it', near((sse / 8).mean(), 1, 0.01) and near((sse / 10).mean(), 0.8, 0.01) and near((sse / 9).mean(), 0.889, 0.01))
    chk('MC l5 s9: sd of the intercept is sigma sqrt(1/n + xbar^2/Sxx) = 0.683', near(a.std(), math.sqrt(0.1 + 5.5 ** 2 / 82.5), 0.006))
    se = s / math.sqrt(sxx); t = (b - 0.5) / se
    cov_t = (np.abs(t) < stats.t.ppf(0.975, 8)).mean(); cov_z = (np.abs(t) < 1.96).mean()
    chk('MC l6 s3/s8: the t interval covers 95% at n = 10; using 1.96 under-covers (about 91 to 92%)', near(cov_t, 0.95, 0.004) and cov_z < 0.925, 't %.4f z %.4f' % (cov_t, cov_z))
    chk('MC l6 s7: (beta_hat - beta)/SE follows t(n-2): tail beyond 1.5 holds 0.086 at 8 df', near((t > 1.5).mean(), stats.t.sf(1.5, 8), 0.003))
    # size of the test at n = 12 and n = 3
    for n, lab in ((12, 'n = 12'), (3, 'n = 3')):
        xx = rng.normal(size=n); xcc = xx - xx.mean(); sx = (xcc ** 2).sum()
        Yn = rng.normal(size=(R, n)); bn = (Yn * xcc).sum(1) / sx; an = Yn.mean(1) - bn * xx.mean()
        sn = np.sqrt(((Yn - an[:, None] - bn[:, None] * xx) ** 2).sum(1) / (n - 2)); tn = bn / (sn / math.sqrt(sx))
        size = (np.abs(tn) > stats.t.ppf(0.975, n - 2)).mean()
        chk('MC l6: the two-sided 5%% t test of a true zero slope rejects 5%% of the time, %s' % lab, near(size, 0.05, 0.004), '%.4f' % size)
        if n == 3:
            chk('MC l6 s5: with n = 3 the normal cut-off 1.96 rejects a true zero about 30% of the time', near((np.abs(tn) > 1.96).mean(), 2 * stats.t.sf(1.96, 1), 0.006))
    # power, l6 s6: n = 24, true slope 0.40, sigma/sqrt(Sxx) = 0.30
    xx = rng.normal(size=24); xcc = xx - xx.mean(); xcc *= (1 / 0.30) / math.sqrt((xcc ** 2).sum()); sx = (xcc ** 2).sum()
    Yn = 0.40 * xcc + rng.normal(size=(R, 24)); bn = (Yn * xcc).sum(1) / sx
    sn = np.sqrt(((Yn - Yn.mean(1)[:, None] - bn[:, None] * xcc) ** 2).sum(1) / 22)
    pw = (np.abs(bn / (sn / math.sqrt(sx))) > stats.t.ppf(0.975, 22)).mean()
    chk('MC l6 s6: with 24 months a true slope of 0.40 (SE 0.30) is caught about a quarter of the time, so missed more often than not', near(pw, 0.25, 0.03), '%.3f' % pw)
    # l3 q-luck: unrelated data, n = 4
    A = rng.normal(size=(R, 4)); B = rng.normal(size=(R, 4))
    A -= A.mean(1)[:, None]; B -= B.mean(1)[:, None]
    r2 = (A * B).sum(1) ** 2 / ((A ** 2).sum(1) * (B ** 2).sum(1))
    chk('MC l3 q2: four unrelated points give R2 above 0.81 one time in ten and above 0.5 nearly three in ten', near((r2 > 0.81).mean(), 0.10, 0.005) and near((r2 > 0.5).mean(), 1 - math.sqrt(0.5), 0.006))
    # l3 s6: unrelated drifting prices score high in levels, not in returns
    ret = 0.002 + 0.01 * rng.normal(size=(20000, 2, 60)); lev = np.cumsum(ret, axis=2)
    def r2rows(u, v):
        u = u - u.mean(1)[:, None]; v = v - v.mean(1)[:, None]
        return (u * v).sum(1) ** 2 / ((u ** 2).sum(1) * (v ** 2).sum(1))
    hi = (r2rows(lev[:, 0], lev[:, 1]) > 0.5).mean(); med_ret = np.median(r2rows(ret[:, 0], ret[:, 1]))
    chk('MC l3 s6: two unrelated stocks that both drift up often score R2 above 0.5 in levels while their returns score near 0', hi > 0.3 and med_ret < 0.02, 'P(level R2 > 0.5) %.3f, median return R2 %.4f' % (hi, med_ret))
    # l8: SE(alpha) is about s/sqrt(n) when the market mean is near 0
    xm = rng.normal(0, 4.5, size=36); xm -= xm.mean(); xmc = xm
    Yn = 0.25 + 1.2 * xm + 5 * rng.normal(size=(R, 36)); bn = (Yn * xmc).sum(1) / (xmc ** 2).sum(); an = Yn.mean(1) - bn * xm.mean()
    chk('MC l8: sd of alpha_hat is s/sqrt(n) = 0.833 with a zero-mean market, 36 months, s = 5', near(an.std(), 5 / 6, 0.01))
    # l9 / homework-3 i0: omitted-variable bias
    n = 200; x1 = rng.normal(size=n); x2 = 0.4 * x1 + rng.normal(size=n)
    d = ols(x1, x2)['b']
    Yn = 0.8 * x1 + 1.5 * x2 + rng.normal(size=(20000, n)); c1 = x1 - x1.mean()
    short = (Yn * c1).sum(1) / (c1 ** 2).sum()
    chk('MC l9 s8: leaving x2 out gives a slope averaging beta1 + beta2*delta', near(short.mean(), 0.8 + 1.5 * d, 0.004), 'mean %.4f target %.4f' % (short.mean(), 0.8 + 1.5 * d))
    # fix pass: the check as first written asserted the short slope is unbiased, which the simulation shows false whatever the content says; it now checks the fact and the wording
    chk('MC l11 s7: errors that average zero overall are not enough (short regression, true 0.8)', abs(short.mean() - 0.8) > 0.1, 'mean %.3f' % short.mean())
    pr5 = node('l11-assumptions-fail', 's7')['prose']
    chk('FINDING 5: l11 s7 assumption 1 asks the errors to average zero at every value of the predictors', 'zero at every value of the predictors' in pr5, pr5[:120])
    # l10: collinearity inflates standard errors, leaves estimates unbiased and the sum well measured
    n = 100; out = {}
    for r in (0.0, 0.95):
        z = rng.normal(size=(n, 2)); z -= z.mean(0); q, _ = np.linalg.qr(z); q *= math.sqrt(n)
        Xa = q[:, 0]; Xb = r * q[:, 0] + math.sqrt(1 - r * r) * q[:, 1]
        Xd = np.column_stack([Xa, Xb]); Yn = Xd @ [0.5, 0.5] + rng.normal(size=(50000, n))
        est = Yn @ Xd @ np.linalg.inv(Xd.T @ Xd)
        out[r] = (est.mean(0), est.std(0), est.sum(1).std())
    chk('MC l10 s1: at r = 0.95 the SE of each slope is 3.2 times its r = 0 value (0.1/sqrt(1 - r^2))', near(out[0.95][1][0] / out[0.0][1][0], 3.2, 0.06) and near(out[0.0][1][0], 0.1, 0.002))
    chk('MC l10 q1: collinear estimates stay unbiased', np.allclose(out[0.95][0], [0.5, 0.5], atol=0.006))
    chk('MC l10 s1: the sum of the two slopes is pinned down better as r rises', out[0.95][2] < out[0.0][2])
    # l11 s2: the funnel simulation
    reps, n = 10000, 100
    xx = rng.normal(size=(reps, n)); e = 0.5 * (0.5 + np.abs(xx)) * rng.normal(size=(reps, n)); yy = 1.2 * xx + e
    xc = xx - xx.mean(1)[:, None]; sx = (xc ** 2).sum(1); bb = (xc * yy).sum(1) / sx; aa = yy.mean(1) - bb * xx.mean(1)
    rr = yy - aa[:, None] - bb[:, None] * xx
    usual = np.sqrt((rr ** 2).sum(1) / (n - 2) / sx)
    hc1 = np.sqrt((xc ** 2 * rr ** 2).sum(1) / sx ** 2 * n / (n - 2))
    tcrit = stats.t.ppf(0.975, n - 2)
    cu = (np.abs(bb - 1.2) < tcrit * usual).mean(); ch = (np.abs(bb - 1.2) < 1.96 * hc1).mean()
    chk('MC l11 s2: under the funnel the slope is unbiased (mean 1.200)', near(bb.mean(), 1.2, 0.004), '%.4f' % bb.mean())
    chk('MC l11 s2: actual spread 0.109, usual SE 0.071 (35% too small), HC1 0.105', near(bb.std(), 0.109, 0.004) and near(usual.mean(), 0.071, 0.003) and near(hc1.mean(), 0.105, 0.004), 'sd %.4f usual %.4f hc1 %.4f' % (bb.std(), usual.mean(), hc1.mean()))
    chk('MC l11 s2: usual 95% intervals cover about 80%, robust ones about 94%', near(cu, 0.80, 0.02) and near(ch, 0.94, 0.015), 'usual %.3f robust %.3f' % (cu, ch))
    # l4 s3, l11 s3, l11 quiz 1: autocorrelated errors and the usual standard error
    def ar1(rho, shape):
        z = rng.normal(size=shape); out_ = np.empty(shape); out_[:, 0] = z[:, 0] / math.sqrt(1 - rho ** 2)
        for i in range(1, shape[1]):
            out_[:, i] = rho * out_[:, i - 1] + z[:, i]
        return out_
    ratio = {}
    for lab, xgen in (('independent x', lambda: rng.normal(size=(4000, 200))), ('persistent x', lambda: ar1(0.7, (4000, 200)))):
        xx = xgen(); yy = 0.5 * xx + ar1(0.7, (4000, 200))
        xc = xx - xx.mean(1)[:, None]; sx = (xc ** 2).sum(1); bb = (xc * yy).sum(1) / sx; aa = yy.mean(1) - bb * xx.mean(1)
        rr = yy - aa[:, None] - bb[:, None] * xx
        ratio[lab] = np.sqrt((rr ** 2).sum(1) / 198 / sx).mean() / bb.std()
        ratio[lab + ' intercept'] = np.sqrt((rr ** 2).sum(1) / 198 * (1 / 200 + xx.mean(1) ** 2 / sx)).mean() / aa.std()
        chk('MC l11: autocorrelated errors leave the slope unbiased (%s)' % lab, near(bb.mean(), 0.5, 0.01))
    chk('MC problems-3 i3 p4: with residuals and predictor that both echo (rho 0.7 each) the usual SE is far too small', ratio['persistent x'] < 0.75, 'usual SE / true sd = %.3f' % ratio['persistent x'])
    # fix pass: the check as first written asserted the slope SE is too small with an independent predictor, which the simulation shows false whatever the content says; it now checks the facts and the wording
    chk('MC l4 s3 / l11: with an independent predictor the usual slope SE is about right under rho = 0.7 errors', near(ratio['independent x'], 1, 0.05), '%.3f' % ratio['independent x'])
    chk('MC l4 s3 / l11: the usual intercept SE is too small under rho = 0.7 errors even with an independent predictor (so the fix names the slope)', ratio['independent x intercept'] < 0.6, '%.3f' % ratio['independent x intercept'])
    t6 = [node('l4-reading-residuals', 's3')['explain']['text'], node('l11-assumptions-fail', 's3')['explain']['text'], node('l11-assumptions-fail', 'q1')['explain']['text']]
    chk('FINDING 6: l4 s3, l11 s3, l11 quiz 1 tie the too-small slope SE to a predictor that drifts or persists too', all("slope's usual standard error" in t and ('drift' in t or 'persistent' in t) for t in t6), ' | '.join(t6))
    # l11 s5: HAC on independent residuals only adds noise to the SE
    xx = rng.normal(size=(3000, 60)); yy = 0.6 * xx + rng.normal(size=(3000, 60))
    xc = xx - xx.mean(1)[:, None]; sx = (xc ** 2).sum(1); bb = (xc * yy).sum(1) / sx; aa = yy.mean(1) - bb * xx.mean(1); rr = yy - aa[:, None] - bb[:, None] * xx
    us = np.sqrt((rr ** 2).sum(1) / 58 / sx); hac = np.array([nw_se(xx[i], rr[i], 5) for i in range(3000)])
    chk('MC l11 s5: with independent residuals HAC standard errors are noisier than the usual ones (and no more accurate)', hac.std() / hac.mean() > 1.5 * us.std() / us.mean() and abs(us.mean() - bb.std()) <= abs(hac.mean() - bb.std()) + 0.002, 'cv usual %.3f, cv HAC %.3f' % (us.std() / us.mean(), hac.std() / hac.mean()))
    # l11 s7: fat tails, n = 2,000
    reps, n = 3000, 2000
    xx = rng.normal(size=(reps, n)); yy = rng.standard_t(3, size=(reps, n))
    xc = xx - xx.mean(1)[:, None]; sx = (xc ** 2).sum(1); bb = (xc * yy).sum(1) / sx; aa = yy.mean(1) - bb * xx.mean(1)
    tt = bb / np.sqrt(((yy - aa[:, None] - bb[:, None] * xx) ** 2).sum(1) / (n - 2) / sx)
    chk('MC l11 s7: fat-tailed (t3) independent errors, n = 2,000: the 5% t test still rejects about 5%', near((np.abs(tt) > 1.96).mean(), 0.05, 0.012), '%.4f' % (np.abs(tt) > 1.96).mean())
    # l11 s9: overlapping 20-day returns
    reps, T, h = 1000, 1000, 20
    r = rng.normal(size=(reps, T)); cs = np.concatenate([np.zeros((reps, 1)), np.cumsum(r, axis=1)], axis=1)
    past = cs[:, h:T - h + 1] - cs[:, 0:T - 2 * h + 1]; fut = cs[:, 2 * h:T + 1] - cs[:, h:T - h + 1]
    tn = np.empty(reps); th = np.empty(reps)
    for i in range(reps):
        f = ols(past[i], fut[i]); tn[i] = f['b'] / f['se_b']; th[i] = f['b'] / nw_se(past[i], f['e'], 40)
    chk('MC l11 s9: with no true effect the naive t has sd about 3.6 and beats 1.96 in about 60% of backtests', near(tn.std(), 3.63, 0.3) and near((np.abs(tn) > 1.96).mean(), 0.60, 0.05), 'sd %.2f share %.3f' % (tn.std(), (np.abs(tn) > 1.96).mean()))
    chk('MC l11 s9: HAC errors with 40 lags still reject about 12% (problems-3: about one time in ten), above 5%', near((np.abs(th) > 1.96).mean(), 0.12, 0.04), '%.3f' % (np.abs(th) > 1.96).mean())
    chk('MC homework-3 i4: the overlap formula sqrt(1 + 2 sum (1 - j/h)^2) gives the simulated inflation at h = 20', near(tn.std(), math.sqrt(1 + 2 * sum((1 - j / 20) ** 2 for j in range(1, 20))), 0.3))
    # l5 quiz 0 and review-2 i1: design claims follow from sd = sigma/sqrt(Sxx) (checked above); l2: beta the same at any horizon under root-time scaling
    chk('l2 s9: beta from annual or daily volatilities is the same when both scale by the same root of time', near(0.6 * (30 / math.sqrt(252)) / (15 / math.sqrt(252)), 1.2))


# ----------------------------------------------------------------------------------------------
# Accept lines against their own tolerance; pointers; conventions
# ----------------------------------------------------------------------------------------------
def accept_lines():
    files = [f[:-5] for f in sorted(os.listdir(ROOT)) if f.endswith('.json') and f != 'course.json']
    for name in files:
        d = load(name)
        def walk(o, p):
            if isinstance(o, dict):
                if 'accept' in o and isinstance(o['accept'], str) and 'answer' in o and isinstance(o.get('tol'), dict) and 'abs' in o['tol']:
                    m = re.search(r'(?:within|±)\s*([0-9.]+[0-9])', o['accept'])
                    if m:
                        stated = float(m.group(1)); tol = o['tol']['abs'] * (100 if o.get('unit') == '%' else 1)
                        num = 3 if name == 'l5-how-sure' and p.endswith('quiz[3].widget') else None
                        chk('%saccept line states the widget tolerance: %s %s' % ('FINDING 3: ' if num else '', name, p), near(stated, tol, 1e-9), 'line says %s, tol is %s' % (stated, tol))
                for k, v in o.items():
                    walk(v, p + '.' + k)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, '%s[%d]' % (p, i))
        walk(d, '')
    # code-behaviour claims in `how`: the stated number of hidden tests
    for name in files:
        d = load(name)
        for scr in d.get('screens', []) + d.get('items', []):
            w = scr.get('widget', {})
            if w.get('kind') == 'code':
                m = re.search(r'Check runs (\d+) hidden tests', w.get('how', ''))
                chk('code `how` states the number of hidden tests: %s %s' % (name, scr.get('title', scr.get('id'))), bool(m) and int(m.group(1)) == len(w['tests']))
    course = json.load(open(os.path.join(ROOT, 'course.json')))
    order = [l for lev in course['levels'] for l in lev['lessons']]
    chk('pointers: level map has l1..l12 in order, four per level', [int(re.match(r'l(\d+)', l).group(1)) for l in order] == list(range(1, 13)) and all(len(lev['lessons']) == 4 for lev in course['levels']))
    other = os.path.join(ROOT, '..')
    ls = json.load(open(os.path.join(other, 'least-squares', 'course.json')))['lessonNames']
    tg = json.load(open(os.path.join(other, 'testing', 'course.json')))['lessonNames']
    rv = json.load(open(os.path.join(other, 'random-vars', 'course.json')))['lessonNames']
    chk('pointers: cross-course lesson titles exist (least squares l7, l10, l11, l12; testing l6 is power; random variables "Moving together")',
        ls['l7-error-perpendicular'] == 'The error is perpendicular' and ls['l10-normal-equations'] == 'The normal equations' and ls['l11-fitting-a-line'] == 'Fitting a line by least squares'
        and 'l12-beta-by-hand' in ls and tg['l6-power'].startswith('Power') and 'Moving together' in rv.values())
    l12ls = open(os.path.join(other, 'least-squares', 'l12-beta-by-hand.json')).read()
    chk('pointers: l8 s10 data and result (0.128826, 1.275483) come from least squares lesson 12', '1.275483' in l12ls or '1.2755' in l12ls)
    fb = node('l8-alpha-and-beta', 's10')['feedback']['correct']
    chk('FINDING 4: l8 s10 feedback pointer "lesson 12" names the course (in this course lesson 12 is "Matching statsmodels by hand", which has no such data)', 'least squares lesson 12' in fb.lower() or 'least squares' in fb.lower(), fb)


if __name__ == '__main__':
    level1()
    level2()
    level3()
    accept_lines()
    monte_carlo()
    print('%d numeric keys and %d numeric slips recomputed through kw()' % (KEYS, SLIPS))
    print('%d checks passed, %d failed' % (PASSES, len(FAILS)))
    for f in FAILS:
        print('  failing:', f[:150])
    sys.exit(1 if FAILS else 0)
