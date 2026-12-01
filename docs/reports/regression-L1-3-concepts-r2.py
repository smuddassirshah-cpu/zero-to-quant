#!/usr/bin/env python3
"""Concept audit, regression levels 1 to 3, round 2 (blind).

Recomputes every key, slip value and printed figure the audit ledger relies on, and runs a Monte Carlo
check for every statistical claim. Exits 0 on correct content. A check that fails because the content is
wrong stays failing and is a finding in docs/reviews/audit-regression-1-3-r2.md.

Run from anywhere with the venv Python (NumPy, SciPy, statsmodels):
    python docs/reports/regression-L1-3-concepts-r2.py [--fast]
"""
import json
import math
import os
import sys

import numpy as np
from scipy import stats

try:
    import statsmodels.api as sm
except Exception:  # pragma: no cover
    sm = None

HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'regression')
FAST = '--fast' in sys.argv
FAILS = []
KNOWN = []          # checks that fail because the content is wrong: findings, listed by number
N_CHECKS = 0


def ex(v):
    import ast
    return ast.literal_eval(v) if isinstance(v, str) else v


def load(name):
    with open(os.path.join(COURSE, name + '.json')) as f:
        return json.load(f)


def check(name, cond, detail=''):
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        FAILS.append(name + ((': ' + detail) if detail else ''))
        print('FAIL', name, detail)


def close(name, got, want, tol):
    check(name, abs(got - want) <= tol, 'got %.6g, content says %.6g (tol %g)' % (got, want, tol))


def finding(name, cond, detail=''):
    """A check the content fails: recorded as a finding, keeps the exit code non-zero."""
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        KNOWN.append(name + ((': ' + detail) if detail else ''))
        print('FINDING', name, detail)


def ls(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x); xb, yb = x.mean(), y.mean()
    sxx = ((x - xb) ** 2).sum(); sxy = ((x - xb) * (y - yb)).sum(); syy = ((y - yb) ** 2).sum()
    b = sxy / sxx; a = yb - b * xb
    e = y - a - b * x; sse = (e ** 2).sum()
    s = math.sqrt(sse / (n - 2)) if n > 2 else float('nan')
    return dict(a=a, b=b, e=e, sse=sse, sst=syy, r2=1 - sse / syy if syy else float('nan'), s=s, sxx=sxx, sxy=sxy,
                se_b=s / math.sqrt(sxx), se_a=s * math.sqrt(1 / n + xb ** 2 / sxx), n=n, xb=xb, yb=yb)


def ols(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    n, p = X.shape
    XtXi = np.linalg.inv(X.T @ X)
    beta = XtXi @ X.T @ y
    e = y - X @ beta
    sse = e @ e
    s2 = sse / (n - p)
    bse = np.sqrt(s2 * np.diag(XtXi))
    return dict(beta=beta, e=e, sse=sse, s2=s2, bse=bse, XtXi=XtXi, n=n, p=p)


def dw(e):
    e = np.asarray(e, float)
    return (np.diff(e) ** 2).sum() / (e ** 2).sum()


def screens(lesson):
    return load(lesson)['screens']


# =====================================================================================================
# LEVEL 1
# =====================================================================================================
def level1():
    L = screens('l1-best-line')
    pts = np.array(L[0]['canvas']['params']['points'])
    x, y = pts[:, 0], pts[:, 1]
    f = ls(x, y)
    close('l1 fit slope 1.2', f['b'], 1.2, 1e-9); close('l1 fit intercept 0.1', f['a'], 0.1, 1e-9)
    close('l1 SSE 3.06', f['sse'], 3.06, 1e-9)
    close('l1 flat-line SSE 18.12', f['sst'], 18.12, 0.005)
    close('l1 xbar', f['xb'], 0.05, 1e-12); close('l1 ybar', f['yb'], 0.16, 1e-12)
    # the slider check polynomial is the SSE
    for a, b in [(0, 0), (0.1, 1.2), (-0.7, 2.1)]:
        poly = 18.3272 - 2.56 * a - 25.232 * b + 8 * a * a + 0.8 * a * b + 10.48 * b * b
        close('l1 s0 check polynomial at (%g,%g)' % (a, b), poly, ((y - a - b * x) ** 2).sum(), 1e-9)
    close('l1 s3 slope-2 line through means costs 9.75', ((y - 0.06 - 2 * x) ** 2).sum(), 9.75, 0.005)
    close('l1 s3 slope 2 intercept 0.06 has zero residual sum', (y - 0.06 - 2 * x).sum(), 0, 1e-9)
    close('l1 s3 slope 1 intercept 0.11 has zero residual sum', (y - 0.11 - 1 * x).sum(), 0, 1e-9)
    close('l1 s1 residual p4', y[4] - (0.1 + 1.2 * x[4]), -0.5, 1e-9)
    close('l1 s2 residual p3 is 1.5', y[3] - (0.1 + 1.2 * x[3]), 1.5, 1e-9)
    check('l1 s2 p3 is the largest residual', np.argmax(np.abs(f['e'])) == 3)
    close('l1 s3 hint: flat line misses p0 by about 2', abs(y[0] - 0.16), 2.12, 1e-9)
    close('l1 s3 hint: flat line misses p7 by about 2', abs(y[7] - 0.16), 2.12, 1e-9)
    # least absolute deviations
    sae = lambda a, b: np.abs(y - a - b * x).sum()
    close('l1 s4 SAE of least squares line 3.60', sae(0.1, 1.2), 3.60, 0.005)
    best = (9, 0, 0)
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            b = (y[j] - y[i]) / (x[j] - x[i]); a = y[i] - b * x[i]
            if sae(a, b) < best[0]: best = (sae(a, b), a, b)
    close('l1 s4 LAD minimum 3.18', best[0], 3.18, 0.005)
    close('l1 s4 LAD intercept -0.228', best[1], -0.228, 0.0005); close('l1 s4 LAD slope 1.32', best[2], 1.32, 0.0005)
    grid = min((sae(a, b), a, b) for a in np.round(np.arange(-1, 1.0001, 0.05), 2) for b in np.round(np.arange(-0.5, 2.5001, 0.05), 2))
    close('l1 s4 slider-grid minimum 3.22', grid[0], 3.22, 0.005)
    check('l1 s4 slider-grid minimiser is (-0.2, 1.3)', abs(grid[1] + 0.2) < 1e-9 and abs(grid[2] - 1.3) < 1e-9, str(grid))
    close('l1 s8 residual', -3.6 - (0.1 + 1.2 * -2.5), -0.7, 1e-9)
    close('l1 s8 slip no-intercept', -3.6 - 1.2 * -2.5, -0.6, 1e-9)
    p9 = np.array(L[9]['canvas']['params']['points'])
    f9 = ls(p9[:, 0], p9[:, 1])
    close('l1 s9 plotted orders have slope 0.8', f9['b'], 0.8, 0.02); close('l1 s9 intercept 1.5', f9['a'], 1.5, 0.06)
    close('l1 s9 residual 0.7 bp on 5m is 350 pounds', 0.7e-4 * 5e6, 350, 1e-9)
    close('l1 quiz sse', 0.5 ** 2 + 0.4 ** 2 + 0.4 ** 2, 0.57, 1e-12)
    close('l1 quiz flat: median 2 scores 17', (1 - 2) ** 2 + 0 + (6 - 2) ** 2, 17, 0)

    # l2
    x = np.array([-1, 0, 1, 2, 3.0]); y = np.array([-2, 0, 2, 1, 4.0])
    f = ls(x, y)
    close('l2 slope 1.3', f['b'], 1.3, 1e-12); close('l2 intercept -0.3', f['a'], -0.3, 1e-12); close('l2 SSE 3.1', f['sse'], 3.1, 1e-9)
    close('l2 Sxy', f['sxy'], 13, 0); close('l2 Sxx', f['sxx'], 10, 0); close('l2 Syy', f['sst'], 20, 0)
    for a, b in [(0, 0), (-0.3, 1.3), (0.4, 0.2)]:
        close('l2 s0 polynomial', 25 - 10 * a - 36 * b + 5 * a * a + 10 * a * b + 15 * b * b, ((y - a - b * x) ** 2).sum(), 1e-9)
    r = 13 / math.sqrt(200)
    close('l2 r 0.919', r, 0.919, 0.0005); close('l2 r*sy/sx', r * math.sqrt(2), 1.3, 1e-9)
    close('l2 s7 reverse slope', 13 / 20, 0.65, 0); close('l2 s7 b*d', 1.3 * 0.65, 0.845, 1e-12)
    close('l2 s7 reverse intercept 0.35', 1 - 0.65 * 1, 0.35, 1e-12)
    xu = np.array([-1, 0, 1, 2, 3.0]); yu = np.array([2, 0, -1, 0, 2.0])
    fu = ls(xu, yu)
    close('l2 s8 U has Sxy 0', fu['sxy'], 0, 1e-12); close('l2 s8 ybar 0.6', fu['yb'], 0.6, 1e-12)
    close('l2 s8 option steep passes ring and last point', -0.1 + 0.7 * 3, 2, 1e-12)
    close('l2 s10 hedge', 0.30 / 0.40 * 5e6, 3750000, 1e-6); close('l2 s10 wrong-way', 0.30 / 0.36 * 5e6, 4166667, 1)
    close('l2 q3 raw slope', (2 + 6 + 21) / 14, 2.0714, 5e-5)
    f3 = ls([1, 2, 3], [2, 3, 7]); close('l2 q3 slope', f3['b'], 2.5, 1e-12); close('l2 q3 intercept', f3['a'], -1, 1e-12)

    # l3
    close('l3 s0 share', (20 - 3.1) / 20, 0.845, 1e-12)
    fitted = -0.3 + 1.3 * x
    close('l3 s1 SSR', ((fitted - 1) ** 2).sum(), 16.9, 1e-9); close('l3 s1 slip raw 21.9', (fitted ** 2).sum(), 21.9, 1e-9)
    close('l3 s4 R2', 144 / 360, 0.4, 1e-12); close('l3 s4 r', math.sqrt(0.4), 0.632, 0.0005)
    close('l3 s5 U SST 7.2', fu['sst'], 7.2, 1e-9)
    L3 = screens('l3-how-much-explained')
    lv = np.array(L3[6]['canvas']['left']['params']['points']); rt = np.array(L3[6]['canvas']['right']['params']['points'])
    close('l3 s6 levels R2 0.92', ls(lv[:, 0], lv[:, 1])['r2'], 0.92, 0.005)
    close('l3 s6 returns R2 0.30', ls(rt[:, 0], rt[:, 1])['r2'], 0.30, 0.005)
    check('l3 s6 61 levels, 60 returns', len(lv) == 61 and len(rt) == 60)
    # the plotted returns are the % changes of the plotted levels
    ret_from_levels = 100 * (lv[1:, 0] / lv[:-1, 0] - 1)
    check('l3 s6 plotted index returns match the plotted levels', np.max(np.abs(ret_from_levels - rt[:, 0])) < 0.06,
          'max gap %.3f' % np.max(np.abs(ret_from_levels - rt[:, 0])))
    close('l3 s7 idio sd', math.sqrt(0.7 * 4), 1.673, 0.0005); close('l3 s7 market sd', math.sqrt(1.2), 1.095, 0.0005)
    s8 = np.array(L3[8]['canvas']['params']['points'])
    f8 = ls(s8[:, 0], s8[:, 1])
    close('l3 s8 plotted R2 0.01', f8['r2'], 0.01, 0.005); check('l3 s8 plotted slope positive', f8['b'] > 0); check('l3 s8 80 days', len(s8) == 80)

    # l4
    xs = [0.5, 1, 2, 3, 4, 6, 8, 10]; ys = [2.3, 3.0, 4.1, 5.3, 6.0, 7.3, 8.5, 9.5]
    f = ls(xs, ys)
    close('l4 s0 R2 0.97', f['r2'], 0.97, 0.005)
    want = [-0.6106, -0.283, 0.0723, 0.5275, 0.4827, 0.2932, 0.0037, -0.4858]
    check('l4 residuals', np.allclose(np.round(f['e'], 4), want, atol=1e-4), str(np.round(f['e'], 4)))
    check('l4 signs: two below, five above, one below', list(np.sign(f['e'])) == [-1, -1, 1, 1, 1, 1, 1, -1])
    L4 = screens('l4-reading-residuals')
    p2 = np.array(L4[2]['canvas']['params']['points'])
    close('l4 s2 funnel residuals sum to 0', p2[:, 1].sum(), 0, 1e-9)
    close('l4 s2 funnel residuals uncorrelated with fitted (claim: no straight trend)', np.corrcoef(p2[:, 0], p2[:, 1])[0, 1], 0, 0.02)
    x6 = np.array([1, 2, 3, 4, 5, 6.0]); y6 = np.array([1.6, 1.9, 2.6, 2.9, 3.6, 3.9])
    close('l4 s4 slope with block at 3.5', ls(np.append(x6, 3.5), np.append(y6, 1.5))['b'], 0.483, 0.0005)
    close('l4 s4 slope with block at 12', ls(np.append(x6, 12), np.append(y6, 1.5))['b'], -0.008, 0.0005)
    close('l4 s4 six orders mean size 3.5', x6.mean(), 3.5, 0)
    A = np.array(L4[5]['canvas']['left']['params']['points']); B = np.array(L4[5]['canvas']['right']['params']['points'])
    fa, fb = ls(A[:, 0], A[:, 1]), ls(B[:, 0], B[:, 1])
    close('l4 s5 fit A R2 0.90', fa['r2'], 0.90, 0.005); close('l4 s5 fit B R2 0.90', fb['r2'], 0.90, 0.005)
    sb = list(np.sign(fb['e']))
    check('l4 s5 fit B residuals negative, positive, negative', sb[0] == -1 and sb[-1] == -1 and 1 in sb[1:-1] and sb == sorted(sb[:sb.index(1)]) + sb[sb.index(1):], str(sb))
    p7 = np.array(L4[7]['canvas']['params']['points'])
    close('l4 s7 residuals sum to 0', p7[:, 1].sum(), 0, 0.05)
    close('l4 s7 residuals uncorrelated with market', np.corrcoef(p7[:, 0], p7[:, 1])[0, 1], 0, 0.05)
    sxx7 = ((p7[:, 0] - p7[:, 0].mean()) ** 2).sum(); sse7 = (p7[:, 1] ** 2).sum()
    close('l4 s7 R2 0.93 from beta 1.10 and these residuals', 1.1 ** 2 * sxx7 / (1.1 ** 2 * sxx7 + sse7), 0.93, 0.006)
    calm = np.abs(p7[np.abs(p7[:, 0]) < 1.5, 1]).max(); wild = np.abs(p7[:, 1]).max()
    close('l4 s7 calm residuals about 0.2', calm, 0.25, 0.01); close('l4 s7 crisis residuals up to 1.7', wild, 1.72, 0.01)
    check('l4 s7 hint: residuals above 1 are all on days the market moved 3% or more', all(abs(px) >= 3 for px, pe in p7 if abs(pe) > 1))
    r3 = np.array(L4[3]['canvas']['params']['points'])[:, 1]
    runs = [int(s) for s in np.sign(r3)]
    check('l4 s3 runs 5, 6, 5, 4', runs == [1] * 5 + [-1] * 6 + [1] * 5 + [-1] * 4)
    close('l4 q3 mean size', np.mean([1, 2, 3, 4, 10]), 4, 0)
    # review-1, homework-1, problems-1
    R = load('review-1')['items']
    p = np.array(R[6]['canvas']['params']['points'])
    close('review-1 i6 residuals sum to 0', p[:, 1].sum(), 0, 0.011)
    close('review-1 i6 residuals uncorrelated with x', (p[:, 0] * p[:, 1]).sum(), 0, 0.2)
    e3, e5 = np.linalg.solve([[1, 1], [3, 5]], [-0.3, -1.6])
    close('review-1 i7 e5', e5, -0.35, 1e-9); close('review-1 i7 e3', e3, 0.05, 1e-9)
    f = ls([-1, 0, 2, 3], [-1.5, 0.5, 1.5, 3.5]); close('hw1 i0 slope', f['b'], 1.1, 1e-12); close('hw1 i0 intercept', f['a'], -0.1, 1e-12)
    close('hw1 i3 hedge', 0.88 * 2.1 / 2.4 * 20e6, 15400000, 1); close('hw1 i3 swapped', 0.88 * 2.4 / 2.1 * 20e6, 20114286, 1)
    close('hw1 i3 rho^2', 0.88 ** 2, 0.774, 0.0005)
    x = [-2, -1, 0, 1, 2, 6]; y = [-2.3, -0.3, 0.6, 1.9, 1.6, 1.5]
    f = ls(x, y)
    close('hw1 i6 b', f['b'], 0.4, 1e-12); close('hw1 i6 a', f['a'], 0.1, 1e-12); close('hw1 i6 SSE', f['sse'], 6.26, 1e-9)
    close('hw1 i6 SST', f['sst'], 12.66, 1e-9); close('hw1 i6 R2', f['r2'], 0.506, 0.0005)
    g = ls(x[:5], y[:5]); close('hw1 i6 refit slope', g['b'], 1.0, 1e-12); close('hw1 i6 refit a', g['a'], 0.3, 1e-12); close('hw1 i6 refit R2', g['r2'], 0.873, 0.0005)
    for xs_, ys_, w in [([-1.8, -1.1, -0.6, -0.2, 0.3, 0.7, 1.2, 1.9], [-1.96, -1.72, -1.02, 1.36, -0.04, 0.64, 1.74, 2.28], [0.1, 1.2, 0.831148]),
                        ([0.5, 1, 2, 3, 4, 6, 8, 10], [2.3, 3.0, 4.1, 5.3, 6.0, 7.3, 8.5, 9.5], [2.538205, 0.744764, 0.972215])]:
        h = ls(xs_, ys_); check('hw1 i5 expected fit', np.allclose([h['a'], h['b'], h['r2']], w, atol=1e-6))
    xb = [1, 3, 6, 10, 15]; yb = [1.3, 1.8, 3.8, 5.4, 8.2]
    f = ls(xb, yb); close('hw1 i8 b', f['b'], 0.5, 1e-12); close('hw1 i8 a', f['a'], 0.6, 1e-12); close('hw1 i8 S', f['sse'], 0.22, 1e-9)
    S2 = ((np.array(yb) - 1 - 0.45 * np.array(xb)) ** 2).sum()
    close('hw1 i8 colleague S', S2, 0.5475, 1e-9); close('hw1 i8 decomposition', 0.22 + 5 * 0.05 ** 2 + 0.05 ** 2 * 126, 0.5475, 1e-9)
    close('hw1 i7 xbar', np.linalg.solve([[-2, 1], [1, -0.3]], [1, 0.5])[0], 2, 1e-9)
    # problems-1
    close('p1 gas slip swapped', 4 - (-12) * 300, 3604, 0); close('p1 gas part 5', 42 / (45 * 0.6), 1.5556, 5e-5)
    ages = [1, 2, 3, 4, 5, 9]; price = [18000, 16600, 15400, 13400, 12400, 6200]
    f = ls(ages, price); close('p1 car slope', f['b'], -1480, 1e-6); close('p1 car Sxx', f['sxx'], 40, 0)
    price2 = price[:5] + [8200]; g = ls(ages, price2)
    close('p1 car corrected slope', g['b'], -1230, 1e-6); close('p1 car corrected mean', np.mean(price2), 14000, 1e-9)
    close('p1 car line at 9', g['a'] + 9 * g['b'], 7850, 1e-6); close('p1 car first line at 9', f['a'] + 9 * f['b'], 6266.67, 0.01)
    f = ls([10, 12, 14, 16, 18], [5.0, 6.6, 6.4, 7.4, 8.6])
    close('p1 smudged slope', f['b'], 0.4, 1e-12); close('p1 smudged a', f['a'], 1.2, 1e-9); close('p1 smudged SSE', f['sse'], 0.64, 1e-9); close('p1 smudged R2', f['r2'], 0.9091, 5e-5)
    sp = [20, 30, 40, 50, 60]; dist = [12, 23, 36, 53, 73]
    f = ls(sp, dist)
    close('p1 stop slope', f['b'], 1.52, 1e-12); close('p1 stop a', f['a'], -21.4, 1e-9); close('p1 stop Syy', f['sst'], 2345.2, 1e-9); close('p1 stop R2', f['r2'], 0.9852, 5e-5)
    check('p1 stop residuals', np.allclose(f['e'], [3.0, -1.2, -3.4, -1.6, 3.2], atol=1e-9))
    close('p1 stop through-origin', np.dot(sp, dist) / np.dot(sp, sp), 1.0444, 5e-5); close('p1 stop at 70', f['a'] + 70 * f['b'], 85, 1e-9)


# =====================================================================================================
# LEVEL 2
# =====================================================================================================
def level2():
    L = screens('l5-how-sure')
    pts = np.array(L[0]['canvas']['params']['points'])
    x, y = pts[:, 0], pts[:, 1]
    f = ls(x, y)
    close('l5 slope 0.66', f['b'], 0.66, 0.005); close('l5 intercept -0.24', f['a'], -0.24, 0.005); close('l5 SSE 9.712', f['sse'], 9.712, 0.0005)
    close('l5 s', f['s'], 1.102, 0.0005); close('l5 Sxx', f['sxx'], 82.5, 0); close('l5 SE', f['se_b'], 0.1213, 0.0001); close('l5 SE alpha 0.753', f['se_a'], 0.753, 0.0005)
    close('l5 s3 slips', math.sqrt(9.712 / 10), 0.9855, 5e-5); close('l5 s3 slip n-1', math.sqrt(9.712 / 9), 1.0388, 5e-5)
    noise = np.array([-1.4, -1.2, -1.3, -0.6, 1.4, -1.6, 0.9, 1.3, -0.4, -0.7])
    check('l5 s1 derived points equal the plotted points at s = w = 1', np.allclose(1 + 0.5 * x + noise, y))
    close('l5 s1 caption slope 0.5 + 0.16 s/w', (noise * (x - 5.5)).sum() / 82.5, 0.16, 1e-12)
    data = np.array(L[2]['canvas']['params']['data'])
    check('l5 s2 1000 slopes', len(data) == 1000); close('l5 s2 sd of the 1,000 slopes 0.11', data.std(ddof=1), 0.11, 0.005)
    close('l5 s2 exact SE 0.110', 1 / math.sqrt(82.5), 0.110, 0.0005)
    close('l5 s2 share of slopes within 0.28 to 0.72 (hint: most)', np.mean((data > 0.28) & (data < 0.72)), 0.95, 0.02)
    # the tiny option: 0.011 is called "the width of one bar" but the bins are 0.05 wide
    finding('F l5 s2 option tiny: 0.011 is not the width of one bar (bins are 0.05 wide)', 'width of one bar' not in L[2]['widget']['options'][0]['why'] or abs(L[2]['canvas']['params']['bins']['width'] - 0.011) < 1e-9,
            'bin width %g' % L[2]['canvas']['params']['bins']['width'])
    close('l5 s2 0.66 is 1.5 exact SEs from 0.5', 0.16 / 0.110, 1.5, 0.05); close('l5 s4 0.66 is 1.3 estimated SEs', 0.16 / 0.1213, 1.3, 0.05)
    p40 = np.array(L[5]['canvas']['params']['points']); f40 = ls(p40[:, 0], p40[:, 1])
    close('l5 s5 this draw gives s = 1.18', f40['s'], 1.18, 0.005); close('l5 s5 Sxx 330', f40['sxx'], 330, 0); close('l5 s5 SE', 1.102 / math.sqrt(330), 0.0607, 5e-5)
    close('l5 s6 mean of stack 3.3', np.mean([p[1] for p in L[6]['canvas']['params']['points']]), 3.3, 1e-9)
    f4 = ls([1, 2, 3, 4], [2.0, 1.5, 2.0, 3.5])
    close('l5 s7 SE', f4['se_b'], 0.3162, 5e-5); close('l5 s7 slip n-1', math.sqrt(1 / 3) / math.sqrt(5), 0.2582, 5e-5); close('l5 s7 understated by 18%', 1 - math.sqrt(2 / 3), 0.18, 0.005)
    p60 = np.array(L[10]['canvas']['params']['points']); f60 = ls(p60[:, 0], p60[:, 1])
    close('l5 s10 plotted beta 1.30', f60['b'], 1.30, 0.02); close('l5 s10 plotted Sxx 950', f60['sxx'], 950, 12); close('l5 s10 plotted SSE 3480', f60['sse'], 3480, 40)
    close('l5 s10 SE', math.sqrt(3480 / 58) / math.sqrt(950), 0.2513, 5e-5)
    close('l5 q2 a miss of 1.2 SEs about a quarter of the time', 2 * stats.t.sf(1.2, 58), 0.25, 0.02)
    close('l5 q1 slip by-n', math.sqrt(100 / 27) / 4, 0.4811, 5e-5); close('l5 q3', 6 / math.sqrt(560), 0.2535, 5e-5)

    L = screens('l6-is-slope-zero')
    pts = np.array(L[0]['canvas']['params']['points']); f = ls(pts[:, 0], pts[:, 1])
    close('l6 s0 plotted slope 0.30', f['b'], 0.30, 0.005); close('l6 s0 plotted SE 0.20', f['se_b'], 0.20, 0.005)
    close('l6 s1 tail', stats.t.sf(1.5, 10), 0.0823, 5e-5); close('l6 s1 p', 2 * stats.t.sf(1.5, 10), 0.1645, 5e-5)
    close('l6 s3 t crit', stats.t.ppf(0.975, 10), 2.228, 0.0005); close('l6 s4 t58 crit', stats.t.ppf(0.975, 58), 2.002, 0.0005); close('l6 s4 p', 2 * stats.t.sf(1.2, 58), 0.235, 0.0005)
    close('l6 s5 t1 crit', stats.t.ppf(0.975, 1), 12.71, 0.005); close('l6 s5 p', 2 * stats.t.sf(4, 1), 0.156, 0.0005); close('l6 s5 normal p', 2 * stats.norm.sf(4), 0.00006, 0.000005)
    close('l6 s6 p', 2 * stats.t.sf(0.4 / 0.3, 22), 0.196, 0.0005)
    tc = stats.t.ppf(0.975, 22); close('l6 s6 CI low', 0.4 - tc * 0.3, -0.22, 0.005); close('l6 s6 CI high', 0.4 + tc * 0.3, 1.02, 0.005)
    power = stats.nct.sf(tc, 22, 0.4 / 0.3) + stats.nct.cdf(-tc, 22, 0.4 / 0.3)
    close('l6 s6 power about a quarter', power, 0.25, 0.03)
    for call, want in [((0.45, 0.30, 36, 0), [1.5, 0.142844]), ((1.30, 0.25, 60, 1), [1.2, 0.235018]), ((2.0, 0.5, 3, 0), [4.0, 0.155958]),
                       ((-0.40, 0.30, 24, 0), [-1.333333, 0.196065]), ((0.30, 0.20, 12, 0), [1.5, 0.164507]), ((0.85, 0.05, 60, 1), [-3.0, 0.003974])]:
        est, se, n, null = call; t = (est - null) / se
        check('l6 s9 test expectations', np.allclose([t, 2 * stats.t.sf(abs(t), n - 2)], want, atol=1e-6))
    close('l6 q1', 0.80 - 2.086 * 0.25, 0.2785, 1e-9); close('l6 q1 t crit 20', stats.t.ppf(0.975, 20), 2.086, 0.0005)
    close('l6 q3 tail', stats.t.sf(2.5, 30), 0.0091, 5e-5)
    check('l6 q3 significant at 5% not at 1%', 0.01 < 2 * stats.t.sf(2.5, 30) < 0.05)

    # l7: the 60 hours, refitted with statsmodels
    L = screens('l7-summary-table')
    t3 = L[8]['widget']['tests'][3]['setup']
    env = {}; exec(t3, env)
    x60, y60 = np.array(env['x']), np.array(env['y'])
    lines = L[0]['canvas']['params']['lines']
    if sm is not None:
        res = sm.OLS(y60, sm.add_constant(x60)).fit()
        want = {'R-squared: ': res.rsquared, 'Adj. R-squared: ': res.rsquared_adj, 'F-statistic: ': res.fvalue, 'Log-Likelihood: ': res.llf, 'AIC: ': res.aic, 'BIC: ': res.bic}
        txt = '\n'.join(lines)
        import re
        for k, v in want.items():
            m = re.search(re.escape(k.strip()) + r'\s+(-?[\d.]+)', txt)
            check('l7 summary ' + k.strip(), m is not None and abs(float(m.group(1)) - v) <= 0.6 * 10 ** -len(m.group(1).split('.')[1]), '%s vs %.5f' % (m and m.group(1), v))
        close('l7 Prob F', res.f_pvalue, 0.00446, 5e-6)
        row = lines[12].split()
        check('l7 signal row', np.allclose([float(v) for v in row[1:]], [res.params[1], res.bse[1], res.tvalues[1], res.pvalues[1], *res.conf_int()[1]], atol=6e-4), str(row))
        row = lines[11].split()
        check('l7 const row', np.allclose([float(v) for v in row[1:]], [res.params[0], res.bse[0], res.tvalues[0], res.pvalues[0], *res.conf_int()[0]], atol=6e-4), str(row))
        from statsmodels.stats.stattools import durbin_watson, jarque_bera, omni_normtest
        close('l7 Durbin-Watson', durbin_watson(res.resid), 2.343, 0.0006)
        jb = jarque_bera(res.resid); close('l7 JB', jb[0], 0.972, 0.0006); close('l7 Prob JB', jb[1], 0.615, 0.0006); close('l7 skew', jb[2], -0.268, 0.0006); close('l7 kurtosis', jb[3], 2.682, 0.0006)
        close('l7 cond no', res.condition_number, 1.30, 0.006)
        close('l7 residual sd 7.85', math.sqrt(res.scale), 7.85, 0.005)
        r0 = sm.OLS(y60, x60).fit(); l6 = '\n'.join(L[6]['canvas']['params']['lines'])
        close('l7 s6 no-constant slope', r0.params[0], 3.9132, 5e-5); close('l7 s6 uncentred R2', r0.rsquared, 0.135, 0.0006); close('l7 s6 F', r0.fvalue, 9.218, 0.0006)
        close('l7 s6 se', r0.bse[0], 1.289, 0.0006); close('l7 s6 llf', r0.llf, -207.90, 0.006); close('l7 s6 aic', r0.aic, 417.8, 0.06)
        for tst in L[8]['widget']['tests']:
            e2 = {}; exec(tst['setup'], e2)
            rr = sm.OLS(np.array(e2['y'], float), sm.add_constant(np.array(e2['x'], float))).fit()
            check('l7 s8 test expectation', np.allclose([*rr.params, *rr.bse, rr.rsquared], ex(tst['expect']), atol=6e-5), str(ex(tst['expect'])))
    close('l7 s1 t', 3.8492 / 1.301, 2.959, 0.0006)
    # shown arithmetic: 3.849 +- 2.002 x 1.301 at printed precision gives 1.244 and 6.454, not the 1.246 and 6.453 quoted
    finding('F l7 s1 explain: 3.849 - 2.002 x 1.301 printed as 1.246', '3.849 \\pm 2.002 \\times 1.301' not in L[1]['explain']['text'] or abs((3.849 - 2.002 * 1.301) - 1.246) < 0.0006, 'gives %.4f' % (3.849 - 2.002 * 1.301))
    close('l7 s3 adj R2', 1 - 0.8688 * 59 / 58, 0.1162, 5e-5); close('l7 s3 slip by-n', 1 - 0.8688 * 60 / 58, 0.1012, 5e-5); close('l7 s3 slip k', 1 - 0.8688 * 59 / 57, 0.1007, 5e-5)
    close('l7 s2 F = t^2', 2.959 ** 2, 8.76, 0.005)
    # factor table internal consistency
    close('l7 s9 AIC', 2 * 91.161 + 2 * 4, 190.3, 0.05); close('l7 s9 BIC', 2 * 91.161 + 4 * math.log(60), 198.7, 0.05)
    close('l7 s9 t crit 56', stats.t.ppf(0.975, 56), 2.003, 0.0005)
    for coef, se, t in [(-0.0068, 0.154, -0.044), (0.9849, 0.038, 25.645), (0.3900, 0.071, 5.482), (-0.2765, 0.059, -4.659)]:
        check('l7 s9 t = coef/se within rounding', abs(coef / se - t) <= abs(t) * 0.0005 / se * 1.0 + 0.001 or abs(coef / t - se) < 0.0006 if t else True)
    close('l7 s9 p const', 2 * stats.t.sf(0.044, 56), 0.965, 0.0006)
    close('l7 q1', 1 - 0.7 * 24 / 21, 0.2, 1e-12); close('l7 q1 slip', 1 - 0.7 * 25 / 21, 0.1667, 5e-5)

    # l8
    L = screens('l8-alpha-and-beta')
    pts = np.array(L[0]['canvas']['params']['points']); x, y = pts[:, 0], pts[:, 1]
    f = ls(x, y)
    close('l8 alpha 0.25', f['a'], 0.25, 0.0005); close('l8 beta 1.20', f['b'], 1.20, 0.0005); close('l8 SSE 850', f['sse'], 850, 1.5)
    close('l8 Sxx 708.75', f['sxx'], 708.75, 0.5); close('l8 s 5.0', f['s'], 5.0, 0.01); close('l8 SE alpha 0.84', f['se_a'], 0.84, 0.005)
    for a in (-0.6, 1.1):
        close('l8 s1 caption: SSE rises 36 (a - 0.25)^2', ((y - a - 1.2 * x) ** 2).sum() - ((y - 0.25 - 1.2 * x) ** 2).sum(), 36 * (a - 0.25) ** 2, 0.05)
    close('l8 s1 rise about 3%', 36 * 0.85 ** 2 / 850, 0.03, 0.002)
    close('l8 s2 compounding', 1.0025 ** 12 - 1, 0.0304, 5e-5)
    close('l8 s4 R2', 1.44 * 708.75 / (1.44 * 708.75 + 850), 0.5456, 5e-5); close('l8 s4 17% a year', 5 * math.sqrt(12), 17.3, 0.05)
    t = f['a'] / f['se_a']; tc = stats.t.ppf(0.975, 34)
    close('l8 s6 t 0.30', 0.25 / 0.84, 0.30, 0.005); close('l8 s6 p 0.77', 2 * stats.t.sf(0.25 / 0.84, 34), 0.77, 0.005); close('l8 s6 t crit 2.03', tc, 2.03, 0.005)
    lo, hi = 0.25 - 2.03 * 0.84, 0.25 + 2.03 * 0.84
    # printed "0.25 +- 2.03 x 0.84 runs from -1.45 to 1.95": at printed precision it is -1.455 and 1.955
    close('l8 s6 interval low -1.45 (from the shown arithmetic)', lo, -1.45, 0.0055); close('l8 s6 interval high 1.95', hi, 1.95, 0.0055)
    close('l8 s6 interval low from the data', f['a'] - tc * f['se_a'], -1.45, 0.006); close('l8 s6 interval high from the data', f['a'] + tc * f['se_a'], 1.95, 0.006)
    # feedback skill: "a stock with no alpha would look this good three times in four"
    one_sided = stats.t.sf(0.30, 34)
    finding('F l8 s6 fb skill: chance a no-alpha stock looks at least this good is three in four', 'look this good three times in four' not in L[6]['feedback']['byKey']['skill'] or abs(one_sided - 0.75) < 0.05,
            'P(T >= 0.30) = %.3f; three in four is the two-sided P(|T| >= 0.30) = %.3f' % (one_sided, 2 * one_sided))
    raw = ls(x + 0.4, y + 0.4)
    close('l8 s7 raw intercept 0.17 (our data confirm)', raw['a'], 0.17, 0.005); close('l8 s7 raw slope unchanged', raw['b'], f['b'], 1e-9)
    close('l8 s9 p 0.46', 2 * stats.t.sf(0.75, 34), 0.46, 0.005); close('l8 s9 months', (2 * 2 / 0.25) ** 2, 256, 0); close('l8 s9 slip annual-se', 3 / (2 / 6 * math.sqrt(12)), 2.598, 0.0005)
    for tst in L[10]['widget']['tests']:
        e2 = {}; exec(tst['setup'], e2)
        rf = np.array(e2['rf'], float); g = ls(np.array(e2['rm'], float) - rf, np.array(e2['rs'], float) - rf)
        check('l8 s10 test expectation', np.allclose([g['a'], g['b']], ex(tst['expect']), atol=1e-6), str(ex(tst['expect'])))
    close('l8 q2', 36 / 52, 0.6923, 5e-5); close('l8 q3 p', 2 * stats.t.sf(0.30 / (1.5 / math.sqrt(60)), 58), 0.13, 0.005)
    # review-2, homework-2, problems-2
    close('review-2 i0', math.sqrt(72 / 18) / math.sqrt(50), 0.2828, 5e-5); close('review-2 i0 slip', math.sqrt(72 / 19) / math.sqrt(50), 0.2753, 5e-5)
    close('review-2 i2 p', 2 * stats.t.sf(3, 30), 0.005, 0.0005); close('review-2 i3 p', 2 * stats.t.sf(2.5, 248), 0.013, 0.0005)
    close('review-2 i4', 1 - 0.6 * 29 / 27, 0.3556, 5e-5); close('review-2 i4 slip k1', 1 - 0.6 * 29 / 28, 0.3786, 5e-5)
    close('review-2 i8 t crit', stats.t.ppf(0.975, 2), 4.30, 0.005); close('review-2 i8 p', 2 * stats.t.sf(1.2 / (1 / math.sqrt(5)), 2), 0.115, 0.0005)
    close('hw2 i0', 1.102 * math.sqrt(0.1 + 5.5 ** 2 / 82.5), 0.7527, 5e-4); close('hw2 i0 slip no-n', 1.102 * math.sqrt(5.5 ** 2 / 82.5), 0.6673, 5e-5)
    for df, v in [(16, 2.120), (17, 2.110), (18, 2.101), (19, 2.093), (20, 2.086), (21, 2.080)]:
        close('hw2 i2 t table df %d' % df, stats.t.ppf(0.975, df), v, 0.0006)
    close('hw2 i3 adj', 1 - 0.0686 * 59 / 56, 0.9277, 5e-5); close('hw2 i3 F', (0.9314 / 3) / (0.0686 / 56), 253.4, 0.05)
    H = load('homework-2')['items']
    for tst in H[4]['widget']['tests']:
        e2 = {}; exec(tst['setup'], e2); g = ls(e2['x'], e2['y'])
        check('hw2 i4 test expectation', np.allclose([g['a'], g['b'], g['se_a'], g['se_b']], ex(tst['expect']), atol=1e-6), str(ex(tst['expect'])))
    close('hw2 i7 p', 2 * stats.t.sf(0.35 / 0.29, 46), 0.23, 0.005); close('hw2 i7 t crit', stats.t.ppf(0.975, 46), 2.013, 0.0005)
    close('hw2 i7 CI low', 0.35 - 2.013 * 0.29, -0.23, 0.005); close('hw2 i7 CI high', 0.35 + 2.013 * 0.29, 0.93, 0.005)
    close('hw2 i7 raw intercept', 0.35 + 0.38 * 0.4, 0.50, 0.005); close('hw2 i7 months', (2 * 2.0 / 0.35) ** 2, 131, 0.5); close('hw2 i7 compounded', 1.0035 ** 12 - 1, 0.043, 0.0005)
    # homework-2 i8: the expected dict
    w = H[8]['widget']; e2 = {}; exec(w['tests'][0]['setup'], e2)
    g = ls(e2['x'], e2['y']); exp = ex(w['tests'][0]['expect']); tcr = stats.t.ppf(0.975, g['n'] - 2)
    check('hw2 i8 example dict', np.allclose([g['a'], g['b'], g['r2'], g['se_b'], g['b'] - tcr * g['se_b'], g['b'] + tcr * g['se_b'], (g['b'] - 2) / g['se_b']],
                                               [*exp['coef'], exp['r2'], exp['se'], *exp['ci'], exp['t']], atol=1e-9))
    t90 = stats.t.ppf(0.95, g['n'] - 2)
    check('hw2 i8: 2 inside the 95% interval, outside the 90% one', g['b'] + tcr * g['se_b'] > 2 > g['b'] + t90 * g['se_b'])
    close('p2 cones t16', stats.t.ppf(0.975, 16), 2.120, 0.0005); close('p2 freight t40', stats.t.ppf(0.975, 40), 2.021, 0.0005); close('p2 grocer t48', stats.t.ppf(0.975, 48), 2.011, 0.0005)
    close('p2 freight lower', 0.85 - 2.021 * 0.269, 0.3064, 5e-5); close('p2 raw months', 100 * (2 / 1.4) ** 2, 204.08, 0.005)
    close('p2 grocer s', math.sqrt(588 / 48), 3.5, 1e-12); close('p2 grocer SE', 3.5 / math.sqrt(49 * 25), 0.10, 1e-12)


# =====================================================================================================
# LEVEL 3
# =====================================================================================================
def level3():
    x1 = np.array([1, 2, 3, 4, 5, 6.0]); x2 = np.array([3, 3, 2, 2, 1, 1.0]); y = np.array([12.0, 13.3, 11.3, 12.3, 10.3, 11.0])
    X = np.column_stack([np.ones(6), x1, x2]); o = ols(X, y)
    check('l9 fit (2.2, 1, 3)', np.allclose(o['beta'], [2.2, 1.0, 3.0])); close('l9 SSE 0.12', o['sse'], 0.12, 1e-9)
    sst = ((y - y.mean()) ** 2).sum(); close('l9 SST 5.62', sst, 5.62, 1e-9); close('l9 R2 0.9786', 1 - o['sse'] / sst, 0.9786, 5e-5)
    check('l9 XtX', np.allclose(X.T @ X, [[6, 21, 12], [21, 91, 34], [12, 34, 28]])); check('l9 Xty', np.allclose(X.T @ y, [70.2, 239.2, 144.4]))
    close('l9 s1 intercept term 11.7', 2.2 + 1.0 * 3.5 + 3.0 * 2, 11.7, 1e-12)
    check('l9 s5 three days', np.allclose(np.linalg.solve(X[:3], y[:3]), [0.8, 1.3, 3.3]))
    close('l9 s6 adj', 1 - (0.12 / 5.62) * 5 / 3, 0.9644, 5e-5); close('l9 s6 answer', 1 - 0.0204 * 5 / 2, 0.949, 1e-12); close('l9 s6 slip old-k', 1 - 0.0204 * 5 / 3, 0.966, 1e-12)
    f = ls(x1, y); close('l9 s7 one-predictor slope -0.37', f['b'], -0.37, 0.005)
    d = ls(x1, x2)['b']; close('l9 s8 delta', d, -8 / 17.5, 1e-12); close('l9 s8 identity', 1.0 + 3.0 * d, f['b'], 1e-12)
    L = screens('l9-several-predictors')
    for tst in L[4]['widget']['tests']:
        e2 = {}
        if 'setup' in tst: exec(tst['setup'], e2); a1, a2, yy = e2['x1'], e2['x2'], e2['y']
        else:
            import ast
            a1, a2, yy = ast.literal_eval(tst['call'][tst['call'].index('fit(') + 3: tst['call'].rindex(')]') + 1])
        Xt = np.column_stack([np.ones(len(a1)), a1, a2]); check('l9 s4 test expectation', np.allclose(np.linalg.lstsq(Xt, np.array(yy, float), rcond=None)[0], ex(tst['expect']), atol=1e-6))
    close('l9 s10', 0.01 + 1.08 - 0.42 * 0.5, 0.88, 1e-12); close('l9 q2', 1 - 0.7 * 39 / 36, 0.2417, 5e-5)

    # l10
    close('l10 s1 SE factor', 1 / math.sqrt(1 - 0.95 ** 2), 3.20, 0.005); close('l10 s2 VIF', 1 / (1 - 0.95 ** 2), 10.26, 0.005); close('l10 s3', 1 / (1 - 0.99 ** 2), 50.25, 0.005)
    close('l10 s1 ellipse constant is chi2_2(0.95) x 0.1^2', stats.chi2.ppf(0.95, 2) * 0.01, 0.0599, 0.00005)
    ev = np.linalg.eigvalsh([[1, 0.95], [0.95, 1]]); close('l10 s4 condition number', ev[1] / ev[0], 39, 1e-9)
    Xc = np.array([[1, 0.3, 0.6], [1, -1.1, -2.2], [1, 0.8, 1.6], [1, -0.2, -0.4]])
    check('l10 s5 XtX', np.allclose(Xc.T @ Xc, [[4, -0.2, -0.4], [-0.2, 1.98, 3.96], [-0.4, 3.96, 7.92]]))
    # code-behaviour claim: solve may raise, or silently return one arbitrary point
    try:
        sol = np.linalg.solve(Xc.T @ Xc, Xc.T @ np.array([1.0, -2.0, 2.0, 0.5])); outcome = 'returned ' + str(np.round(sol, 3))
    except np.linalg.LinAlgError as err:
        outcome = 'raised ' + str(err)
    print('  l10 s5: np.linalg.solve on the exact-copy matrix', outcome)
    L = screens('l10-collinearity')
    lines = L[6]['canvas']['params']['lines']
    close('l10 s6 p mom6', 2 * stats.t.sf(1.682, 117), 0.095, 0.0006); close('l10 s6 p mom12', 2 * stats.t.sf(0.443, 117), 0.659, 0.0006)
    close('l10 s6 Prob F', stats.f.sf(8.299, 2, 117), 0.000426, 5e-6); close('l10 s6 R2 from F', 2 * 8.299 / (2 * 8.299 + 117), 0.124, 0.0006)
    close('l10 s9 R2 alone mom6 from t', 4.06 ** 2 / (4.06 ** 2 + 118), 0.123, 0.0006); close('l10 s9 R2 alone mom12 from t', 3.68 ** 2 / (3.68 ** 2 + 118), 0.103, 0.0006)
    close('l10 s9 R2 average from t', 3.93 ** 2 / (3.93 ** 2 + 118), 0.116, 0.0006)
    # partial F identity: t^2 of mom12 in the joint fit = (R2_both - R2_mom6)/(1 - R2_both) x 117
    close('l10 s6/s9 joint t of mom6 consistent with the R2 column', math.sqrt(max(0, (0.124 - 0.103) / (1 - 0.124) * 117)), 1.68, 0.1)

    def vifs(cols):
        Xv = np.column_stack(cols).astype(float); out = []
        for j in range(Xv.shape[1]):
            tgt = Xv[:, j]; A = np.column_stack([np.ones(len(tgt)), np.delete(Xv, j, axis=1)])
            r = tgt - A @ np.linalg.lstsq(A, tgt, rcond=None)[0]
            out.append(1 / (r @ r / ((tgt - tgt.mean()) ** 2).sum()))
        return out
    mom6 = [1.2, -0.4, 0.8, 2.1, -1.5, 0.3, -0.9, 1.6, 0.1, -2.0]; mom12 = [1.0, -0.6, 1.1, 1.8, -1.2, 0.6, -1.0, 1.3, -0.2, -1.7]; size = [0.5, 1.2, -0.3, 0.8, -0.1, -1.4, 0.9, 0.2, -0.7, 1.0]
    check('l10 s10 VIFs', np.allclose(vifs([mom6, mom12, size]), [34.9197, 36.3583, 1.3979], atol=5e-5))
    check('l10 s10 two columns', np.allclose(vifs([mom6, mom12]), [26.6316, 26.6316], atol=5e-5))
    cap = [8.2, 3.1, 15.6, 1.2, 40.3, 6.5, 2.4, 22.0, 4.8, 11.7]
    check('l10 s10 cap and log cap', np.allclose(vifs([cap, list(np.round(np.log(cap), 4))]), [4.7194, 4.7194], atol=5e-4))
    if sm is not None:
        from statsmodels.stats.outliers_influence import variance_inflation_factor as vif_sm
        Xs = sm.add_constant(np.column_stack([mom6, mom12, size]))
        check('l10 s10 matches statsmodels variance_inflation_factor', np.allclose([vif_sm(Xs, j) for j in (1, 2, 3)], [34.9197, 36.3583, 1.3979], atol=5e-5))
    close('l10 q0', 1 / 0.6, 1.667, 0.0005); close('l10 q3', 1.9 / 0.1, 19, 1e-9)

    # l11
    L = screens('l11-assumptions-fail')
    pts = np.array(L[0]['canvas']['params']['points']); f = ls(pts[:, 0], pts[:, 1])
    close('l11 s0 slope 0.539', f['b'], 0.539, 0.0005); close('l11 s0 intercept 1.86', f['a'], 1.86, 0.005)
    e = pts[:, 1] - (1.86 + 0.539 * pts[:, 0])
    check('l11 s0 three largest misses are the 9m, 11m and 12m orders', set(np.argsort(-np.abs(e))[:3]) == {8, 10, 11}, str(np.round(e, 2)))
    for idx, v in [(8, 1.44), (10, 0.72), (11, 1.10), (4, 0.14), (5, 0.39), (9, 0.44)]:
        close('l11 s0 miss of order %d' % (idx + 1), abs(e[idx]), v, 0.006)
    lag = np.array(L[1]['canvas']['params']['points'])
    close('l11 s1 lag slope 0.72', ls(lag[:, 0], lag[:, 1])['b'], 0.72, 0.005)
    series = np.append(lag[:, 0], lag[-1, 1]); check('l11 s1 41 days, pairs are consecutive', len(series) == 41 and np.allclose(lag[1:, 0], lag[:-1, 1]))
    close('l11 s1 Durbin-Watson 0.58', dw(series), 0.58, 0.005)
    e8 = [0.5, 0.7, 0.4, 0.1, -0.3, -0.6, -0.4, -0.2]
    close('l11 s3 squared changes', (np.diff(e8) ** 2).sum(), 0.55, 1e-9); close('l11 s3 squares', np.sum(np.square(e8)), 1.56, 1e-9); close('l11 s3 d', dw(e8), 0.353, 0.0005)
    w = L[4]['widget']; env = {}; exec(w['prelude'], env)
    drawn = np.array(L[4]['canvas']['params']['series'][0]['values'])
    if sm is not None:
        def ses(xv, yv):
            Xs = sm.add_constant(np.array(xv, float)); yv = np.array(yv, float)
            return [sm.OLS(yv, Xs).fit().bse[1], sm.OLS(yv, Xs).fit(cov_type='HC1').bse[1], sm.OLS(yv, Xs).fit(cov_type='HAC', cov_kwds={'maxlags': 5}).bse[1]]
        check('l11 s4 test 1', np.allclose(ses(env['sig'], env['ret']), [0.1115, 0.1047, 0.1648], atol=5e-5), str(ses(env['sig'], env['ret'])))
        check('l11 s4 test 2', np.allclose(ses(env['mkt'], env['stk']), [0.07, 0.105, 0.0868], atol=5e-5))
        check('l11 s4 test 3', np.allclose(ses(list(range(1, 11)), [1.1, 2.3, 2.8, 4.5, 4.9, 6.8, 6.6, 8.9, 8.7, 11.2]), [0.0614, 0.0618, 0.0241], atol=5e-5))
        check('l11 s4 test 4', np.allclose(ses(env['mkt'][:60], env['stk'][:60]), [0.107, 0.1476, 0.1241], atol=5e-5))
        r = sm.OLS(np.array(env['ret']), sm.add_constant(np.array(env['sig']))).fit()
        close('l11 s4 d = 0.38', dw(r.resid), 0.38, 0.005); check('l11 s4 drawn series are the residuals', np.allclose(drawn, r.resid, atol=0.006))
        close('l11 s4 t 2.13', r.params[1] / 0.1115, 2.13, 0.006); close('l11 s4 t 1.44', r.params[1] / 0.1648, 1.44, 0.006)
        hc0 = sm.OLS(np.array(env['ret']), sm.add_constant(np.array(env['sig']))).fit(cov_type='HC0').bse[1]
        check('l11 s4 mutant HC0 differs at 4 places', round(hc0, 4) != 0.1047, '%.4f' % hc0)
    close('l11 s5 d = 1.81', dw(L[5]['canvas']['params']['series'][0]['values']), 1.81, 0.005)
    close('l11 s6 R2 from t', 4.643 ** 2 / (4.643 ** 2 + 248), 0.080, 0.0006); close('l11 s6 HAC t', 0.1970 / 0.116, 1.70, 0.005); close('l11 s6 HAC p (normal, as statsmodels)', 2 * stats.norm.sf(0.1970 / 0.116), 0.09, 0.005)
    close('l11 s9 slip sqrt20', 4 / math.sqrt(20), 0.894, 0.0005)
    th20 = math.sqrt(1 + 2 * sum((1 - j / 20) ** 2 for j in range(1, 20)))
    close('l11 s9 simulated 3.63 against the formula of homework-3', th20, 3.63, 0.05)
    close('l11 s9 60% from a t with sd 3.63', 2 * stats.norm.sf(1.96 / 3.63), 0.60, 0.015)
    close('l11 q1', 1 - 1.1 / 2, 0.45, 1e-12)

    # l12
    L = screens('l12-matching-statsmodels')
    env = {}; exec(L[2]['widget']['tests'][0]['setup'], env)
    mkt, val, yy = np.array(env['mkt']), np.array(env['value']), np.array(env['y'])
    X = np.column_stack([np.ones(15), mkt, val]); o = ols(X, yy)
    sst = ((yy - yy.mean()) ** 2).sum(); r2 = 1 - o['sse'] / sst
    check('l12 coefficients', np.allclose(o['beta'], [0.1648, 1.0192, 0.7941], atol=5e-5)); close('l12 SSE', o['sse'], 51.467, 0.0005); close('l12 scale', o['s2'], 4.2889, 5e-5)
    check('l12 bse', np.allclose(o['bse'], [0.6059, 0.183, 0.3838], atol=5e-5)); tv = o['beta'] / o['bse']
    check('l12 t', np.allclose(tv, [0.272, 5.5697, 2.0689], atol=5e-5)); pv = 2 * stats.t.sf(np.abs(tv), 12)
    check('l12 p', np.allclose(pv, [0.7903, 0.0001, 0.0608], atol=5e-5)); close('l12 R2', r2, 0.7366, 5e-5); close('l12 adj R2', 1 - (1 - r2) * 14 / 12, 0.6928, 5e-5)
    F = ((sst - o['sse']) / 2) / o['s2']; close('l12 F', F, 16.7829, 5e-5); close('l12 Prob F', stats.f.sf(F, 2, 12), 0.000334, 5e-7)
    close('l12 SSR', sst - o['sse'], 143.962, 0.0005); close('l12 SST', sst, 195.429, 0.0005)
    check('l12 s3 inverse', np.allclose(o['XtXi'], [[0.08561, -0.00997, -0.01635], [-0.00997, 0.00781, 0.00141], [-0.01635, 0.00141, 0.03435]], atol=6e-6))
    close('l12 s3 slips', math.sqrt(51.467 / 15 * 0.03435), 0.3433, 5e-5); close('l12 s3 slip no-s2', math.sqrt(0.03435), 0.1853, 5e-5)
    close('l12 s4 normal tail', stats.norm.sf(2.069), 0.0193, 5e-5); close('l12 s4 t tail', stats.t.sf(2.069, 12), 0.0304, 5e-5)
    g = ls(mkt, yy)
    check('l12 s6 market only', np.allclose([g['a'], g['se_a'], g['a'] / g['se_a'], g['b'], g['se_b'], g['b'] / g['se_b']], [0.5428, 0.647, 0.839, 0.9866, 0.204, 4.836], atol=6e-4))
    close('l12 s6 F', (g['b'] / g['se_b']) ** 2, 23.38, 0.03); close('l12 s6 p', 2 * stats.t.sf(g['b'] / g['se_b'], 13), 0.000325, 5e-7)
    close('l12 s2 11% too small', 1 - math.sqrt(12 / 15), 0.11, 0.005)
    close('l12 s10 t11 p', 2 * stats.t.sf(3.10, 11), 0.0101, 5e-5); close('l12 s10 normal p', 2 * stats.norm.sf(3.10), 0.0019, 5e-5)
    close('l12 q1', (0.25 / 3) / (0.75 / 40), 4.444, 0.0005); check('l12 q1 significant at 1%', stats.f.sf(4.444, 3, 40) < 0.01)
    close('l12 q3 t7', 2 * stats.t.sf(2.2, 7), 0.0637, 5e-5); close('l12 q3 normal', 2 * stats.norm.sf(2.2), 0.0278, 5e-5)
    w = L[9]['widget']
    for tst in w['tests'][9:]:
        import ast
        call = tst['call']; inner = call[call.index('ols_summary(') + 12: call.rindex(")['") if ")['" in call else None]
        cols, yv = ast.literal_eval('(' + inner + ')'); key = call[call.rindex("['") + 2: call.rindex("']")]
        Xt = np.column_stack([np.ones(len(yv))] + [np.array(c, float) for c in cols]); oo = ols(Xt, np.array(yv, float)); k = len(cols); dfr = len(yv) - k - 1
        tt = oo['beta'] / oo['bse']; st = ((np.array(yv) - np.mean(yv)) ** 2).sum(); FF = ((st - oo['sse']) / k) / oo['s2']
        got = {'pvalues': 2 * stats.t.sf(np.abs(tt), dfr), 'fvalue': FF, 'bse': oo['bse'], 'f_pvalue': stats.f.sf(FF, k, dfr)}[key]
        check('l12 s9 test expectation ' + key, np.allclose(np.round(got, 4), ex(tst['expect']), atol=1e-9), str(got))
    # review-3, homework-3, problems-3
    close('review-3 i4 B', 1 - 0.57 * 29 / 24, 0.311, 0.0005); close('review-3 i7 p', stats.f.sf(3.0, 4, 35), 0.031, 0.0005); close('review-3 i3', 0.9 / math.sqrt(0.1), 2.846, 0.0005)
    H = load('homework-3')['items']; w = H[3]['widget']
    if sm is not None:
        import ast
        for tst in w['tests']:
            if 'setup' in tst:
                e2 = {}; exec(tst['setup'], e2); cols, yv = [e2['mkt'], e2['value']], e2['y']
            else:
                call = tst['call']; cols, yv = ast.literal_eval('(' + call[call.index('hc1_se(') + 7: call.rindex(')]')] + ')')
            Xs = sm.add_constant(np.column_stack(cols).astype(float))
            check('hw3 i3 matches statsmodels HC1', np.allclose(sm.OLS(np.array(yv, float), Xs).fit(cov_type='HC1').bse, ex(tst['expect']), atol=5e-5))
    th10 = math.sqrt(1 + 2 * sum((1 - j / 10) ** 2 for j in range(1, 10)))
    close('hw3 i4 factor', th10, 2.588, 0.0005); close('hw3 i4', 3.2 / th10, 1.236, 0.0005); close('hw3 i5', math.sqrt(16 / 20), 0.8944, 5e-5)
    close('hw3 i7 VIF', 1 / (1 - 0.97 ** 2), 16.9, 0.05); th21 = math.sqrt(1 + 2 * sum((1 - j / 21) ** 2 for j in range(1, 21))); close('hw3 i7 factor 3.7', th21, 3.7, 0.05)
    close('p3 solar b', np.linalg.solve([[40, 24], [24, 30]], [88, 45])[0], 2.5, 1e-9); close('p3 solar adj', 1 - 2.5 / (250 / 23), 0.77, 1e-9)
    th5 = math.sqrt(1 + 2 * sum((1 - j / 5) ** 2 for j in range(1, 5))); close('p3 overlap', 3.5 / th5, 1.8981, 5e-5)
    e = np.array([0.20, 0.30, 0.25, 0.10, -0.10, -0.20, -0.25, -0.30])
    close('p3 bond residuals sum to 0', e.sum(), 0, 1e-12); close('p3 bond d', dw(e), 0.2222, 5e-5); close('p3 bond lag-1 correlation 0.73', (e[1:] * e[:-1]).sum() / (e ** 2).sum(), 0.73, 0.005)
    close('p3 bond slip fitted', (0.0875 + (-0.6 + 0.25) ** 2) / (0.315 + 0.36), 0.3111, 5e-5)


# =====================================================================================================
# MONTE CARLO: every statistical claim
# =====================================================================================================
def nw_se(x, e, lags):
    """Newey-West (Bartlett) standard error of the slope in y = a + b x, as statsmodels HAC without small-sample correction."""
    n = len(x); X = np.column_stack([np.ones(n), x]); u = X * e[:, None]
    S = u.T @ u
    for l in range(1, lags + 1):
        w = 1 - l / (lags + 1); G = u[l:].T @ u[:-l]; S += w * (G + G.T)
    B = np.linalg.inv(X.T @ X); V = B @ S @ B
    return math.sqrt(V[1, 1])


def monte_carlo():
    rng = np.random.default_rng(20261201)
    R = 4000 if FAST else 20000

    # MC1 (l5): slope sd = sigma / sqrt(Sxx), unbiased; s^2 = SSE/(n-2) unbiased, SSE/n biased low
    x = np.arange(1, 11.0); Sxx = 82.5
    eps = rng.standard_normal((R, 10)); Y = 1 + 0.5 * x + eps
    b = ((x - 5.5) * (Y - Y.mean(1, keepdims=True))).sum(1) / Sxx
    a = Y.mean(1) - b * 5.5; E = Y - a[:, None] - b[:, None] * x; sse = (E ** 2).sum(1)
    close('MC1 mean slope is 0.5 (unbiased)', b.mean(), 0.5, 4 * 0.11 / math.sqrt(R)); close('MC1 sd of slopes is 0.110', b.std(), 0.1101, 0.004)
    close('MC1 slopes usually within about 0.2 of 0.5', np.mean(np.abs(b - 0.5) < 0.2), 0.93, 0.02)
    close('MC1 E[SSE/(n-2)] = 1', (sse / 8).mean(), 1.0, 0.02); check('MC1 SSE/n understates the noise', (sse / 10).mean() < 0.83)
    close('MC1 sd of intercept matches s sqrt(1/n + xbar^2/Sxx)', a.std(), math.sqrt(0.1 + 30.25 / 82.5), 0.02)
    t = (b - 0.5) / np.sqrt(sse / 8 / Sxx)
    close('MC1 t statistic rejects 5% of the time with the t_8 cut-off', np.mean(np.abs(t) > stats.t.ppf(0.975, 8)), 0.05, 0.008)
    check('MC1 the normal cut-off over-rejects at n = 10', np.mean(np.abs(t) > 1.96) > 0.07)
    lo, hi = b - stats.t.ppf(0.975, 8) * np.sqrt(sse / 8 / Sxx), b + stats.t.ppf(0.975, 8) * np.sqrt(sse / 8 / Sxx)
    close('MC1 95% interval covers 95%', np.mean((lo < 0.5) & (hi > 0.5)), 0.95, 0.008)
    # four times the data halves the sd; twice the spread halves the sd
    x4 = np.tile(x, 4); Y4 = 1 + 0.5 * x4 + rng.standard_normal((R, 40))
    b4 = ((x4 - 5.5) * (Y4 - Y4.mean(1, keepdims=True))).sum(1) / 330
    close('MC1 four times the data halves the sd', b4.std() / b.std(), 0.5, 0.02)
    xw = 5.5 + 2 * (x - 5.5); Yw = 1 + 0.5 * xw + rng.standard_normal((R, 10))
    bw = ((xw - 5.5) * (Yw - Yw.mean(1, keepdims=True))).sum(1) / 330
    close('MC1 twice the spread halves the sd', bw.std() / b.std(), 0.5, 0.02)

    # MC2 (l3 quiz): 4 unrelated points give R2 >= 0.81 about one time in ten
    X4 = rng.standard_normal((R, 4)); Y4 = rng.standard_normal((R, 4))
    r = np.array([np.corrcoef(X4[i], Y4[i])[0, 1] for i in range(min(R, 8000))])
    close('MC2 P(R2 >= 0.81 | n = 4, unrelated) is 0.10', np.mean(r ** 2 >= 0.81), 0.10, 0.015); check('MC2 high R2 by chance is common at n = 4', np.mean(r ** 2 >= 0.5) > 0.25)

    # MC3 (l3 s6): unrelated drifting price levels score a high R2; their returns do not
    reps = 800 if FAST else 3000; hi_lv = []; hi_rt = []
    for _ in range(reps):
        r1 = 0.15 + rng.standard_normal(61); r2 = 0.15 + rng.standard_normal(61)
        p1 = 100 * np.cumprod(1 + r1 / 100); p2 = 50 * np.cumprod(1 + r2 / 100)
        hi_lv.append(np.corrcoef(p1, p2)[0, 1] ** 2); hi_rt.append(np.corrcoef(r1, r2)[0, 1] ** 2)
    check('MC3 unrelated drifting levels: median R2 far above that of their returns', np.median(hi_lv) > 10 * np.median(hi_rt),
          'median levels %.3f, returns %.3f' % (np.median(hi_lv), np.median(hi_rt)))
    check('MC3 unrelated levels reach R2 > 0.5 often', np.mean(np.array(hi_lv) > 0.5) > 0.2, '%.3f' % np.mean(np.array(hi_lv) > 0.5))

    # MC4 (l4, l11 s2): funnel leaves the slope unbiased, usual SE too small, HC1 close; coverage 80% against 94%
    reps = 3000 if FAST else 10000; n = 100
    xs = rng.standard_normal((reps, n)); ys = 1.2 * xs + 0.5 * (0.5 + np.abs(xs)) * rng.standard_normal((reps, n))
    xc = xs - xs.mean(1, keepdims=True); sxx = (xc ** 2).sum(1); bb = (xc * (ys - ys.mean(1, keepdims=True))).sum(1) / sxx
    ee = ys - ys.mean(1, keepdims=True) - bb[:, None] * xc
    se_u = np.sqrt((ee ** 2).sum(1) / (n - 2) / sxx); se_h = np.sqrt((xc ** 2 * ee ** 2).sum(1) / sxx ** 2 * n / (n - 2))
    close('MC4 funnel: mean slope 1.200', bb.mean(), 1.2, 0.005); close('MC4 funnel: actual spread 0.109', bb.std(), 0.109, 0.004)
    close('MC4 funnel: usual SE 0.071', se_u.mean(), 0.071, 0.002); close('MC4 funnel: HC1 SE 0.105', se_h.mean(), 0.105, 0.003)
    close('MC4 funnel: usual 95% intervals cover 80%', np.mean(np.abs(bb - 1.2) < 1.984 * se_u), 0.80, 0.02)
    close('MC4 funnel: robust intervals cover 94%', np.mean(np.abs(bb - 1.2) < 1.96 * se_h), 0.94, 0.015)
    close('MC4 usual SE 35% too small', 1 - se_u.mean() / bb.std(), 0.35, 0.03)

    # MC5 (l4 s3, l11 s3/s6, q1): autocorrelated errors and a persistent predictor: slope unbiased, usual SE too small
    def ar1(rho, size):
        z = rng.standard_normal(size); out = np.empty(size); out[:, 0] = z[:, 0] / math.sqrt(1 - rho ** 2)
        for t_ in range(1, size[1]): out[:, t_] = rho * out[:, t_ - 1] + z[:, t_]
        return out
    reps = 2000 if FAST else 6000; n = 250

    def trial(rx, re):
        xx = ar1(rx, (reps, n)) if rx else rng.standard_normal((reps, n)); er = ar1(re, (reps, n)) if re else rng.standard_normal((reps, n))
        yy = 0.2 * xx + er; xc = xx - xx.mean(1, keepdims=True); sx = (xc ** 2).sum(1); b_ = (xc * (yy - yy.mean(1, keepdims=True))).sum(1) / sx
        e_ = yy - yy.mean(1, keepdims=True) - b_[:, None] * xc; se = np.sqrt((e_ ** 2).sum(1) / (n - 2) / sx)
        return b_.mean(), b_.std(), se.mean()
    m, sd, se = trial(0.9, 0.9)
    close('MC5 persistent x and errors: slope unbiased', m, 0.2, 0.02); check('MC5 persistent x and errors: usual SE far too small', se < 0.5 * sd, 'SE %.3f against spread %.3f' % (se, sd))
    m, sd, se = trial(0.0, 0.9)
    close('MC5 autocorrelated errors with an independent predictor: usual SE about right (the stated hypothesis matters)', se / sd, 1.0, 0.08)
    m, sd, se = trial(0.5, 0.45)
    check('MC5 rho 0.45 with a persistent predictor is enough to make the usual SE too small', se < 0.93 * sd, 'ratio %.3f' % (se / sd))
    # independent residuals switch sign about every other day
    z = rng.standard_normal(200000); close('MC5 independent residuals change sign half the time', np.mean(np.sign(z[1:]) != np.sign(z[:-1])), 0.5, 0.005)
    # d near 2 for independent residuals, about 2(1 - rho) for AR(1)
    zz = ar1(0.8, (400, 500)); close('MC5 d is about 2(1 - rho)', np.mean([dw(v) for v in zz]), 0.4, 0.03)
    close('MC5 d is near 2 for independent residuals', np.mean([dw(v) for v in rng.standard_normal((400, 500))]), 2.0, 0.02)

    # MC6 (l9 s7/s8, homework-3 i0): omitted-variable slope averages beta1 + beta2 delta
    reps = 4000 if FAST else 10000; n = 200
    x1 = rng.standard_normal((reps, n)); x2 = 0.4 * x1 + rng.standard_normal((reps, n)); yy = 0.8 * x1 + 1.5 * x2 + rng.standard_normal((reps, n))
    xc = x1 - x1.mean(1, keepdims=True); bshort = (xc * (yy - yy.mean(1, keepdims=True))).sum(1) / (xc ** 2).sum(1)
    close('MC6 short regression slope averages 0.8 + 1.5 x 0.4 = 1.4', bshort.mean(), 1.4, 0.01)

    # MC7 (l10): collinearity: unbiased, SE inflated by 1/sqrt(1 - r^2), sum stable, R2 unaffected
    reps = 2000 if FAST else 6000; n = 100; out = {}
    for r_ in (0.0, 0.95):
        A = rng.standard_normal((reps, n)); B = r_ * A + math.sqrt(1 - r_ ** 2) * rng.standard_normal((reps, n)); yy = 0.5 * A + 0.5 * B + rng.standard_normal((reps, n))
        bs = np.empty((reps, 2))
        for i in range(reps):
            Xd = np.column_stack([np.ones(n), A[i], B[i]]); bs[i] = np.linalg.lstsq(Xd, yy[i], rcond=None)[0][1:]
        out[r_] = bs
    close('MC7 collinear estimates unbiased', out[0.95][:, 0].mean(), 0.5, 0.02)
    close('MC7 SE inflated 3.2 times at r = 0.95', out[0.95][:, 0].std() / out[0.0][:, 0].std(), 3.2, 0.2)
    check('MC7 the sum is pinned while the split swings', out[0.95].sum(1).std() < 0.4 * out[0.95][:, 0].std())
    check('MC7 estimates of the two coefficients are negatively correlated', np.corrcoef(out[0.95][:, 0], out[0.95][:, 1])[0, 1] < -0.9)
    close('MC7 SE at r = 0 is about 0.1 (the ellipse scale)', out[0.0][:, 0].std(), 0.1, 0.008)
    inside = ((out[0.95][:, 0] - 0.5) ** 2 + 2 * 0.95 * (out[0.95][:, 0] - 0.5) * (out[0.95][:, 1] - 0.5) + (out[0.95][:, 1] - 0.5) ** 2) < 0.0599
    close('MC7 the plotted ellipse holds about 95% of the fitted pairs', inside.mean(), 0.95, 0.025)

    # MC8 (l11 s9, homework-3 i4, problems-3): overlapping h-day returns on overlapping h-day returns
    def overlap(h, n, reps, lags, two=False):
        ts = []; th = []
        for _ in range(reps):
            d1 = rng.standard_normal(n + 2 * h); d2 = rng.standard_normal(n + 2 * h)
            c1 = np.concatenate([[0], np.cumsum(d1)]); c2 = np.concatenate([[0], np.cumsum(d2)])
            past = (c2[h:h + n] - c2[:n]); fut = (c1[2 * h:2 * h + n] - c1[h:h + n])
            g = ls(past, fut); ts.append(g['b'] / g['se_b']); th.append(g['b'] / nw_se(past, g['e'], lags))
        return np.array(ts), np.array(th)
    reps = 500 if FAST else 2000
    ts, th = overlap(20, 1000, reps, 40)
    close('MC8 h = 20: naive t has sd 3.63', ts.std(), 3.63, 0.25); close('MC8 h = 20: naive t clears 1.96 in 60%', np.mean(np.abs(ts) > 1.96), 0.60, 0.04)
    close('MC8 h = 20: HAC with 40 lags still rejects 12%', np.mean(np.abs(th) > 1.96), 0.12, 0.035)
    ts, th = overlap(10, 1000, reps, 20)
    close('MC8 h = 10: naive t inflated by about 2.588', ts.std(), 2.588, 0.2)
    ts, th = overlap(5, 503, reps, 8)
    close('MC8 h = 5: naive t inflated by about 1.844', ts.std(), 1.844, 0.2 if FAST else 0.12)
    rej = {lg: None for lg in (4, 8, 12)}
    for lg in rej:
        _, th_ = overlap(5, 503, reps, lg); rej[lg] = np.mean(np.abs(th_) > 1.96)
    print('  MC8 h = 5, n = 503: HAC rejection of a true zero by lags', {k: round(float(v), 3) for k, v in rej.items()})
    check('MC8 problems-3: HAC still rejects a true zero about one time in ten (0.07 to 0.13 for 4 to 12 lags)', all(0.06 <= v <= 0.14 for v in rej.values()), str(rej))

    # MC9 (homework-3 i7): next-21-day return on a 252-day momentum signal sampled daily. The model answer uses the
    # both-sides-21-day factor 3.7; the signal is far more persistent than a 21-day window.
    reps = 300 if FAST else 1200; ts = []
    for _ in range(reps):
        d = rng.standard_normal(1000 + 252 + 21); c = np.concatenate([[0], np.cumsum(d)])
        mom = c[252:252 + 1000] - c[:1000]; fut = c[252 + 21:252 + 21 + 1000] - c[252:252 + 1000]
        g = ls(mom, fut); ts.append(g['b'] / g['se_b'])
    sd9 = np.std(ts)
    print('  MC9 naive t sd for a 21-day return on 12-month momentum: %.2f (both-sides-21 formula 3.74, sqrt(21) = 4.58)' % sd9)
    finding('F homework-3 i7 (c): inflation "with 21-day overlap on both sides ... about 3.7" fits a 12-month signal', 'with 21-day overlap on both sides' not in load('homework-3')['items'][7]['model'] or abs(sd9 - 3.74) < 0.35,
            'simulated %.2f' % sd9)

    # MC10 (l11 s7): fat-tailed independent errors, n = 2000: t test size stays near 5%
    reps = 1500 if FAST else 5000; n = 2000
    xx = rng.standard_normal((reps, n)); er = rng.standard_t(3, (reps, n)); yy = er
    xc = xx - xx.mean(1, keepdims=True); sx = (xc ** 2).sum(1); b_ = (xc * yy).sum(1) / sx
    e_ = yy - yy.mean(1, keepdims=True) - b_[:, None] * xc; se = np.sqrt((e_ ** 2).sum(1) / (n - 2) / sx)
    close('MC10 fat tails, n = 2000: 5% test rejects about 5%', np.mean(np.abs(b_ / se) > 1.96), 0.05, 0.012)

    # MC11 (l11 s5, review-3 i6): with independent errors HAC adds noise to the SE
    reps = 1000 if FAST else 3000; n = 60; su = []; sh = []
    for _ in range(reps):
        xv = rng.standard_normal(n); yv = 0.8 * xv + rng.standard_normal(n); g = ls(xv, yv); su.append(g['se_b']); sh.append(nw_se(xv, g['e'], 5))
    check('MC11 with independent errors the HAC SE is noisier than the usual one', np.std(sh) > 1.5 * np.std(su), 'sd %.4f against %.4f' % (np.std(sh), np.std(su)))

    # MC12 (l7 s3, l9 s6): adding a noise column never lowers R2; adjusted R2 rises exactly when |t| > 1
    reps = 1000 if FAST else 3000; n = 30; ok = True; agree = 0
    for _ in range(reps):
        xv = rng.standard_normal(n); zv = rng.standard_normal(n); yv = 0.5 * xv + rng.standard_normal(n)
        o1 = ols(np.column_stack([np.ones(n), xv]), yv); o2 = ols(np.column_stack([np.ones(n), xv, zv]), yv)
        if o2['sse'] > o1['sse'] + 1e-9: ok = False
        adj_up = o2['s2'] < o1['s2']; agree += (adj_up == (abs(o2['beta'][2] / o2['bse'][2]) > 1))
    check('MC12 an extra predictor never raises SSE', ok); check('MC12 adjusted R2 rises exactly when |t| > 1', agree == reps, '%d of %d' % (agree, reps))

    # MC13 (l8): SE(alpha) is about s / sqrt(n) when the market mean is small; the alpha t test has size 5%
    reps = 3000 if FAST else 10000; n = 36
    xm = 5 * rng.standard_normal((reps, n)); yy = 1.2 * xm + 5 * rng.standard_normal((reps, n))
    xc = xm - xm.mean(1, keepdims=True); sx = (xc ** 2).sum(1); b_ = (xc * (yy - yy.mean(1, keepdims=True))).sum(1) / sx; a_ = yy.mean(1) - b_ * xm.mean(1)
    close('MC13 sd of alpha over samples is about s / sqrt(n) = 0.83', a_.std(), 5 / 6, 0.04)
    e_ = yy - a_[:, None] - b_[:, None] * xm; s_ = np.sqrt((e_ ** 2).sum(1) / (n - 2)); se_a = s_ * np.sqrt(1 / n + xm.mean(1) ** 2 / sx)
    close('MC13 no-alpha stock lands |t| >= 0.30 three times in four', np.mean(np.abs(a_ / se_a) >= 0.30), 0.77, 0.02)
    close('MC13 no-alpha stock lands t >= 0.30 (looks this good) 38% of the time', np.mean(a_ / se_a >= 0.30), 0.38, 0.02)

    # MC14 (l3 s2): a line not fitted by least squares generally has SST != SSR + SSE, but the flat line at ybar splits exactly
    xv = np.array([-1, 0, 1, 2, 3.0]); yv = np.array([-2, 0, 2, 1, 4.0])
    fit = 0.2 + 1.0 * xv; gap = ((fit - 1) ** 2).sum() + ((yv - fit) ** 2).sum() - 20
    check('MC14 an arbitrary line does not split SST', abs(gap) > 0.1)
    flat = np.full(5, 1.0); gap0 = ((flat - 1) ** 2).sum() + ((yv - flat) ** 2).sum() - 20
    finding('F l3 s2 explain: "a line not fitted by least squares has no such split" (the flat line at ybar splits exactly)', 'has no such split' not in screens('l3-how-much-explained')[2]['explain']['text'] or abs(gap0) > 1e-9, 'gap %.3g' % gap0)

    # MC15 (l1 s5): absolute-deviation fits can fail to be unique (four points on a rectangle)
    xr = np.array([0, 0, 1, 1.0]); yr = np.array([0, 1, 0, 1.0])
    s_a = lambda a, b: np.abs(yr - a - b * xr).sum()
    check('MC15 least absolute deviations has many minimisers on a rectangle', abs(s_a(0.2, 0.3) - s_a(0.5, 0)) < 1e-12 and abs(s_a(0.5, 0) - 2) < 1e-12)


# =====================================================================================================
# Text findings that are not arithmetic on the lesson data
# =====================================================================================================
def text_findings():
    import glob
    # homework-2 items[3] explain: 0.3105/0.001225 printed as 253.4
    finding('F homework-2 i3 explain: 0.3105/0.001225 = 253.4', '0.3105/0.001225 = 253.4' not in load('homework-2')['items'][3]['explain']['text'] or abs(0.3105 / 0.001225 - 253.4) < 0.05, 'gives %.2f' % (0.3105 / 0.001225))
    close('homework-2 i3 fix: 0.31047/0.001225 = 253.4', 0.31047 / 0.001225, 253.4, 0.05)
    # l12 quiz[1] explain: 0.0833/0.01875 printed as 4.444
    finding('F l12 q1 explain: 0.0833/0.01875 = 4.444', '\\frac{0.0833}{0.01875}' not in load('l12-matching-statsmodels')['quiz'][1]['explain']['text'] or abs(0.0833 / 0.01875 - 4.444) < 0.0005, 'gives %.4f' % (0.0833 / 0.01875))
    close('l12 q1 fix: 0.08333/0.01875 = 4.444', 0.08333 / 0.01875, 4.444, 0.0005)
    close('l7 s1 fix: 3.8492/1.301 = 2.959', 3.8492 / 1.301, 2.959, 0.0005)
    close('l7 s1 fix: 3.8492 - 2.0017 x 1.3007 = 1.246', 3.8492 - 2.0017 * 1.3007, 1.246, 0.0005); close('l7 s1 fix: upper 6.453', 3.8492 + 2.0017 * 1.3007, 6.453, 0.0005)
    close('l7 s1 fix: t crit 58 is 2.0017', stats.t.ppf(0.975, 58), 2.0017, 5e-5)
    # l10 screens[4] prose: "The eigenvalues course used it" (the condition number)
    courses = os.path.join(COURSE, '..')
    uses = lambda c: sum('condition number' in open(f).read().lower() for f in glob.glob(os.path.join(courses, c, '*.json')))
    finding('F l10 s4 prose: the eigenvalues course uses the condition number', 'The eigenvalues course used it' not in screens('l10-collinearity')[4]['prose'] or uses('eigen') > 0, 'eigen files naming it: %d; elimination: %d; least-squares: %d' % (uses('eigen'), uses('elimination'), uses('least-squares')))
    check('l10 s4 fix: Elimination and Rank l11 names the condition number', 'condition number' in open(os.path.join(courses, 'elimination', 'l11-squashed.json')).read().lower())
    # l3 quiz[2] explain: the standard error "comes next"; the next lesson is l4
    lv = load('course')['levels']; lessons = [l for L in lv for l in L['lessons']]
    finding('F l3 q2 explain: the standard error comes in the lesson after l3', 'which comes next' not in load('l3-how-much-explained')['quiz'][2]['explain']['text'] or lessons[lessons.index('l3-how-much-explained') + 1] == 'l5-how-sure', 'next lesson is ' + lessons[lessons.index('l3-how-much-explained') + 1])
    # l9 summary.formula.note: "never form the inverse", against the course's own solutions
    inv = [f for f in ('l12-matching-statsmodels', 'homework-2', 'homework-3') if 'np.linalg.inv' in open(os.path.join(COURSE, f + '.json')).read()]
    finding('F l9 summary.formula.note: the course never forms the inverse', 'never form the inverse' not in load('l9-several-predictors')['summary']['formula']['note'] or not inv, 'np.linalg.inv in the solutions of ' + ', '.join(inv))
    # problems-1 stopping distances: plus, minus, plus is called an arch; l4 calls negative, positive, negative the arch
    p = load('problems-1')['items'][3]['parts'][4]; l4 = screens('l4-reading-residuals')[0]
    arch_l4 = [o['text'] for o in l4['widget']['options'] if o.get('correct')][0]
    finding('F problems-1 i3 part 5: "arch" names the same sign pattern as in l4', not ('arch' in p['feedback']['correct'] and 'Negative at both ends' in arch_l4), 'l4 arch: "%s"; problems-1: "%s"' % (arch_l4, p['feedback']['correct']))
    # homework-3 i7 fix: fully persistent signal gives sqrt(1 + 2 sum (1 - j/21)) = sqrt(21)
    close('homework-3 i7 fix: sqrt(21)', math.sqrt(1 + 2 * sum(1 - j / 21 for j in range(1, 21))), math.sqrt(21), 1e-12)
    # pointers that hold
    names = lambda c: json.load(open(os.path.join(courses, c, 'course.json')))['lessonNames']
    check('pointer: Fitting a line by least squares', 'Fitting a line by least squares' in names('least-squares').values())
    check('pointer: The normal equations', 'The normal equations' in names('least-squares').values()); check('pointer: The error is perpendicular', 'The error is perpendicular' in names('least-squares').values())
    check('pointer: least squares lesson 12 is the beta lesson and holds 0.128826', list(names('least-squares'))[11] == 'l12-beta-by-hand' and '0.128826' in open(os.path.join(courses, 'least-squares', 'l12-beta-by-hand.json')).read())
    check('pointer: Moving together (Random Variables)', 'Moving together' in names('random-vars').values())
    check('pointer: Hypothesis Testing lesson 6 is power', list(names('testing'))[5] == 'l6-power')


def main():
    level1(); level2(); level3(); text_findings(); monte_carlo()
    print('\n%d checks; %d unexpected failures; %d content findings' % (N_CHECKS, len(FAILS), len(KNOWN)))
    for k in KNOWN: print('  finding:', k)
    for k in FAILS: print('  FAIL:', k)
    sys.exit(1 if (FAILS or KNOWN) else 0)


if __name__ == '__main__':
    main()
