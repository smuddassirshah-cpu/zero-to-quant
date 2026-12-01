#!/usr/bin/env python3
"""Concept audit, round 3 (blind): regression levels 1 to 3.

Independent recomputation of every graded key, slip value and printed figure the ledger
leans on, and a Monte Carlo check of every statistical claim. Every check reads the key,
slip or sentence from the content JSON at run time. Exits 0 when the content is right; a
check that fails because the content is wrong stays failing and is a finding.

Run: python docs/reports/regression-L1-3-concepts-r3.py [--quick]
  --quick cuts the Monte Carlo replications (used while drafting).
"""
import json, math, os, re, sys, itertools
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'regression')
QUICK = '--quick' in sys.argv
rng = np.random.default_rng(20261201)
fails = []
n_checks = 0
FILES = (['l1-best-line', 'l2-slope-formula', 'l3-how-much-explained', 'l4-reading-residuals',
          'l5-how-sure', 'l6-is-slope-zero', 'l7-summary-table', 'l8-alpha-and-beta',
          'l9-several-predictors', 'l10-collinearity', 'l11-assumptions-fail',
          'l12-matching-statsmodels'] +
         ['review-%d' % i for i in (1, 2, 3)] + ['homework-%d' % i for i in (1, 2, 3)] +
         ['problems-%d' % i for i in (1, 2, 3)])


def load(name):
    return json.load(open(os.path.join(C, name + '.json'), encoding='utf-8'))


D = {f: load(f) for f in FILES}
FL = load('fluency-l2-slope-formula')


def check(label, ok, detail=''):
    global n_checks
    n_checks += 1
    if not ok:
        fails.append(label)
    print(('ok   ' if ok else 'FAIL ') + label + (('  [' + str(detail) + ']') if not (isinstance(detail, str) and detail == '') else ''))


def txt(o):
    """All strings under o, joined, with unicode minus normalised."""
    out = []

    def walk(v):
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    walk(o)
    return ' '.join(out).replace('−', '-').replace('{,}', '').replace('\\,', ' ')


def has(o, *needles):
    t = txt(o)
    return all(n in t for n in needles)


def S(f, i):
    return D[f]['screens'][i]


def Q(f, qid):
    return [q for q in D[f]['quiz'] if q['id'] == qid][0]


def I(f, iid):
    return [q for q in D[f]['items'] if q['id'] == iid][0]


def tolv(t):
    if t is None:
        return 0.0
    if isinstance(t, (int, float)):
        return float(t)
    return float(t.get('abs', 0.0))


def keys(node, label, answer=None, **wrong):
    """node holds a numeric widget. Compare its key and each named slip with the value
    recomputed here from the mistake the feedback line names (JSON scale)."""
    w = node['widget']
    if answer is not None:
        t = max(tolv(w.get('tol')), 1e-9)
        if isinstance(w.get('tol'), dict) and 'rel' in w['tol']:
            t = abs(answer) * w['tol']['rel']
        check(label + ' key', abs(w['answer'] - answer) <= t, '%s vs %.6g' % (w['answer'], answer))
    have = {x['id']: x for x in w.get('wrong', [])}
    for k, v in wrong.items():
        k = k.replace('_', '-')
        if k not in have:
            check(label + ' slip ' + k + ' present', False)
            continue
        t = max(tolv(have[k].get('tol')), 1e-9)
        check(label + ' slip ' + k, abs(have[k]['value'] - v) <= t, '%s vs %.6g' % (have[k]['value'], v))


def ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    X = x if x.ndim == 2 else np.column_stack([np.ones(len(x)), x])
    b = np.linalg.solve(X.T @ X, X.T @ y)
    e = y - X @ b
    n, p = X.shape
    sse = float(e @ e)
    sst = float(((y - y.mean()) ** 2).sum())
    s2 = sse / (n - p) if n > p else float('nan')
    cov = s2 * np.linalg.inv(X.T @ X)
    return dict(b=b, e=e, sse=sse, sst=sst, s2=s2, se=np.sqrt(np.diag(cov)), r2=1 - sse / sst, n=n, p=p, X=X)


def pts(node):
    p = node['canvas']['params']['points']
    return np.array([[q['x'], q['y']] if isinstance(q, dict) else q for q in p], float)


def f2(v, d=2):
    return ('%.' + str(d) + 'f') % v


# ------------------------------------------------- generic: every numeric key and slip
def numeric_widgets():
    for f in FILES:
        d = D[f]
        nodes = []
        for i, s in enumerate(d.get('screens', [])):
            nodes.append(('%s s%d' % (f, i), s))
        for q in d.get('quiz', []):
            nodes.append(('%s %s' % (f, q['id']), q))
        for it in d.get('items', []):
            if 'parts' in it:
                for j, p in enumerate(it['parts']):
                    nodes.append(('%s %s p%d' % (f, it['id'], j + 1), p))
            else:
                nodes.append(('%s %s' % (f, it['id']), it))
        for lab, nd in nodes:
            w = nd.get('widget')
            if isinstance(w, dict) and w.get('kind') == 'numeric':
                yield lab, nd, w


n_num = n_slip = 0
for lab, nd, w in numeric_widgets():
    n_num += 1
    a = w['answer']
    ta = tolv(w.get('tol')) if not (isinstance(w.get('tol'), dict) and 'rel' in w['tol']) else abs(a) * w['tol']['rel']
    iv = [('key', a - ta, a + ta)]
    for x in w.get('wrong', []):
        n_slip += 1
        t = tolv(x.get('tol'))
        iv.append((x['id'], x['value'] - t, x['value'] + t))
    bad = [(p[0], q[0]) for p, q in itertools.combinations(iv, 2) if p[1] <= q[2] and q[1] <= p[2]]
    if bad:
        check(lab + ': key and slip windows disjoint', False, bad)
    fb = (nd.get('feedback') or {}).get('byKey') or {}
    ids = {x['id'] for x in w.get('wrong', [])}
    miss = [k for k in ids if k not in fb]
    if miss:
        check(lab + ': every slip has its feedback line', False, miss)
    acc = w.get('accept')
    if acc and 'Anything from' not in acc:
        s = acc.replace('−', '-').replace('$', '').replace('£', '').replace(',', '')
        m = re.search(r'-?\d+(?:\.\d+)?', s)
        v = float(m.group(0))
        rnd = 0.5 * 10 ** (-(len(m.group(0).split('.')[1]) if '.' in m.group(0) else 0))
        if w.get('unit') == '%':
            v /= 100; rnd /= 100
        if abs(v - a) > max(ta, rnd) + 1e-12:
            check(lab + ': accept line states the key', False, '%s vs %s' % (m.group(0), a))
check('generic: %d numeric widgets, %d slips: windows disjoint, slips have lines, accept lines state the key' % (n_num, n_slip), True)

# =============================================================== LEVEL 1
# ---- l1
P1 = pts(S('l1-best-line', 0)); x1, y1 = P1[:, 0], P1[:, 1]
o1 = ols(x1, y1)
check('l1 s0 least squares line 0.1 + 1.2x, SSE 3.06', abs(o1['b'][0] - 0.1) < 1e-9 and abs(o1['b'][1] - 1.2) < 1e-9 and has(S('l1-best-line', 0)['feedback'], f2(o1['sse'])))
w = S('l1-best-line', 0)['widget']
sse_fn = lambda a, b: float(((y1 - a - b * x1) ** 2).sum())
gridmax = max(abs(eval(w['check'], {'a': a, 'b': b, 'abs': abs}) - sse_fn(a, b)) for a in np.arange(-1, 1.01, 0.25) for b in np.arange(-0.5, 2.51, 0.25))
check('l1 s0 check expression is the SSE of the eight points', gridmax < 1e-9, gridmax)
check('l1 s0 graded value is the minimum', abs(w['value'] - o1['sse']) < 0.005)
keys(S('l1-best-line', 1), 'l1 s1', -0.04 - (0.1 + 1.2 * 0.3), flipped=0.5, prediction=0.46, raw=-0.04, decimal=-0.005)
check('l1 s2 news day residual 1.5 is the largest', abs(o1['e'][3] - 1.5) < 1e-9 and np.argmax(np.abs(o1['e'])) == 3 and has(S('l1-best-line', 2)['explain'], '1.5'))
xb, yb = x1.mean(), y1.mean()
s3 = S('l1-best-line', 3)
check('l1 s3 point of means (0.05, 0.16)', has(s3['widget'], f2(xb), f2(yb)))
check('l1 s3 flat line SSE 18.12, slope-2 line through the means costs 9.75', has(s3, f2(sse_fn(0.16, 0)), f2(sse_fn(0.06, 2))) and abs(0.06 + 2 * xb - yb) < 1e-9 and abs(0.11 + 1 * xb - yb) < 1e-9)
cap = s3['canvas']['derive']['caption']
m = re.search(r'fixed\((.*), 2\)', cap).group(1)
check('l1 s3 caption expression is the sum of residuals', all(abs(eval(m, {'a': a, 'b': b}) - float((y1 - a - b * x1).sum())) < 1e-9 for a in (0, .3, -.7) for b in (0, 1, 2.2)))
check('l1 s3 every line through the means has residual sum 0 (40 random lines)', all(abs((y1 - (yb - b * xb) - b * x1).sum()) < 1e-9 for b in rng.normal(size=40)))
s4 = S('l1-best-line', 4)
sad = lambda a, b: float(np.abs(y1 - a - b * x1).sum())
best = min((sad(y1[i] - (y1[j] - y1[i]) / (x1[j] - x1[i]) * x1[i], (y1[j] - y1[i]) / (x1[j] - x1[i])), i, j) for i in range(8) for j in range(i + 1, 8))
bb = (y1[best[2]] - y1[best[1]]) / (x1[best[2]] - x1[best[1]]); aa = y1[best[1]] - bb * x1[best[1]]
check('l1 s4 LAD optimum 3.18 at -0.228 + 1.32x (through two days)', has(s4['explain'], f2(best[0]), '%.3f' % aa, f2(bb)), (best[0], aa, bb))
grid = [(sad(a, b), a, b) for a in np.round(np.arange(-1, 1.001, 0.05), 2) for b in np.round(np.arange(-0.5, 2.501, 0.05), 2)]
gmin = min(grid)
check('l1 s4 slider grid minimum is the graded 3.22 at (-0.2, 1.3)', abs(gmin[0] - s4['widget']['value']) < 0.005 and (gmin[1], gmin[2]) == (s4['widget']['show']['a'], s4['widget']['show']['b']), gmin)
check('l1 s4 least squares line scores 3.60 in absolute terms and is outside the accept window', has(s4['feedback']['byKey']['ls'], f2(sad(0.1, 1.2))) and sad(0.1, 1.2) > s4['widget']['value'] + s4['widget']['tol'])
keys(S('l1-best-line', 5), 'l1 s5', 1.5 ** 2 / 0.5 ** 2, ratio=3)
check('l1 s6 best flat line is the mean, score 18.12', has(S('l1-best-line', 6)['explain'], f2(yb), f2(o1['sst'])))
a_grid = np.linspace(-2, 2, 4001)
check('l1 s6 the mean minimises the flat-line score (grid)', abs(a_grid[np.argmin([((y1 - a) ** 2).sum() for a in a_grid])] - yb) < 1e-3)
p7 = pts(S('l1-best-line', 7)); sl = (p7[1, 1] - p7[0, 1]) / (p7[1, 0] - p7[0, 0])
ans7 = S('l1-best-line', 7)['widget']['answer']
check('l1 s7 two points: slope 1.2, intercept 0.3', abs(ans7['b'] - sl) < 1e-9 and abs(ans7['a'] - (p7[0, 1] - sl * p7[0, 0])) < 1e-9)
keys(S('l1-best-line', 8), 'l1 s8', -3.6 - (0.1 + 1.2 * -2.5), flipped=0.7, prediction=-2.9, no_intercept=-3.6 - 1.2 * -2.5, decimal=-0.007)
s9 = S('l1-best-line', 9); p9 = pts(s9); o9 = ols(p9[:, 0], p9[:, 1])
check('l1 s9 the stated least squares line 1.5 + 0.8x fits the plotted orders (to 0.05 and 0.02)', abs(o9['b'][0] - 1.5) < 0.05 and abs(o9['b'][1] - 0.8) < 0.02, o9['b'])
keys(s9, 'l1 s9', 6.2 - 5.5, flipped=-0.7, prediction=5.5)
check('l1 s9 0.7 bp on 5m is 350 pounds', has(s9['explain'], '£%d' % round(5e6 * 0.7e-4)))
keys(Q('l1-best-line', 'q-flat'), 'l1 q-flat', np.mean([1, 2, 6]), median=np.median([1, 2, 6]), decimal=0.03)
check('l1 q-flat mean scores 14, median 17', has(Q('l1-best-line', 'q-flat')['explain'], str(sum((v - 3) ** 2 for v in (1, 2, 6))), str(sum((v - 2) ** 2 for v in (1, 2, 6)))))
r = np.array([3.5, 3.6, 5.4]) - (2 + 0.5 * np.array([2, 4, 6]))
keys(Q('l1-best-line', 'q-sse'), 'l1 q-sse', float(r @ r), sum=float(r.sum()), abs=float(np.abs(r).sum()))
check('l1 q-abs-vs-sq scores 4 v 9 and 4 v 3', has(Q('l1-best-line', 'q-abs-vs-sq')['widget']['options'][0], '4 against 9', '3 against 4'))

# ---- l2
P2 = pts(S('l2-slope-formula', 0)); x2, y2 = P2[:, 0], P2[:, 1]; o2 = ols(x2, y2)
Sxy = float(((x2 - x2.mean()) * (y2 - y2.mean())).sum()); Sxx = float(((x2 - x2.mean()) ** 2).sum()); Syy = o2['sst']
w = S('l2-slope-formula', 0)['widget']
check('l2 s0 line -0.3 + 1.3x, SSE 3.1, check expression is the SSE', abs(o2['b'][0] + 0.3) < 1e-9 and abs(o2['b'][1] - 1.3) < 1e-9 and abs(w['value'] - o2['sse']) < 1e-9 and all(abs(eval(w['check'], {'a': a, 'b': b}) - float(((y2 - a - b * x2) ** 2).sum())) < 1e-9 for a in (-1, 0, .4) for b in (0, 1.3, 2)))
rows = S('l2-slope-formula', 1)['widget']['rows']
check('l2 s1 deviation table', all(abs(rows[i][3]['answer'] - (x2[i] - 1)) < 1e-9 and abs(rows[i][4]['answer'] - (y2[i] - 1)) < 1e-9 for i in range(5)))
rows = S('l2-slope-formula', 2)['widget']['rows']
check('l2 s2 products, squares, Sxy 13, Sxx 10', all(abs(rows[i][3]['answer'] - (x2[i] - 1) * (y2[i] - 1)) < 1e-9 and abs(rows[i][4]['answer'] - (x2[i] - 1) ** 2) < 1e-9 for i in range(5)) and rows[5][3]['answer'] == Sxy and rows[5][4]['answer'] == Sxx)
keys(S('l2-slope-formula', 3), 'l2 s3', 1 - 1.3 * 1, sign=1.3 - 1, mean=1, added=1 + 1.3)
keys(S('l2-slope-formula', 5), 'l2 s5', Sxy / 4, by_n=Sxy / 5, sum=Sxy)
rr = Sxy / math.sqrt(Sxx * Syy)
check('l2 s5 r = 0.919 and r * sqrt(Syy/Sxx) = 1.3', has(S('l2-slope-formula', 5)['explain'], '%.3f' % rr) and abs(rr * math.sqrt(Syy / Sxx) - 1.3) < 1e-9)
keys(S('l2-slope-formula', 6), 'l2 s6', 0.4 * 2.4 / 1.2, no_r=2.4 / 1.2, swapped=0.4 * 1.2 / 2.4, r_only=0.4)
s7 = S('l2-slope-formula', 7)
keys(s7, 'l2 s7', Sxy / Syy, inverted=1 / 1.3, same=1.3)
orev = ols(y2, x2)
check('l2 s7 reverse line x = 0.35 + 0.65y; b*d = r^2 = 0.845; 1/0.65 = 1.54', abs(orev['b'][0] - 0.35) < 1e-9 and abs(orev['b'][1] - 0.65) < 1e-9 and has(s7['explain'], '%.3f' % (1.3 * 0.65), f2(1 / 0.65)) and abs(1.3 * 0.65 - rr ** 2) < 1e-9 and '(x - 0.35)/0.65' in txt(s7['canvas']))
P8 = pts(S('l2-slope-formula', 8)); o8 = ols(P8[:, 0], P8[:, 1])
check('l2 s8 U points: Sxy = 0, flat line at 0.6; distractor line passes through ring and last point', abs(o8['b'][1]) < 1e-12 and abs(o8['b'][0] - 0.6) < 1e-12 and abs(-0.1 + 0.7 * 1 - 0.6) < 1e-12 and abs(-0.1 + 0.7 * 3 - 2) < 1e-12)
keys(S('l2-slope-formula', 9), 'l2 s9', 0.6 * 30 / 15, no_rho=2, swapped=0.6 * 15 / 30, rho=0.6)
keys(S('l2-slope-formula', 10), 'l2 s10', 0.30 / 0.40 * 5e6, wrong_way=0.30 / 0.36 * 5e6, one_for_one=5e6)
keys(Q('l2-slope-formula', 'q-intercept'), 'l2 q-intercept', 0.5 - 1.5 * 0.2, added=0.5 + 0.3, sign=0.3 - 0.5)
keys(Q('l2-slope-formula', 'q-cov-var'), 'l2 q-cov-var', 1.8 / 1.5, var_y=1.8 / 4, upside=1.5 / 1.8)
check('l2 q-reverse 0.125 and b*d = r^2', has(Q('l2-slope-formula', 'q-reverse')['widget']['options'][0], '0.125') and abs(2 * 0.5 * 1 / 4 - 0.25) < 1e-12)
xq, yq = np.array([1, 2, 3.]), np.array([2, 3, 7.])
keys(Q('l2-slope-formula', 'q-centre'), 'l2 q-centre', ols(xq, yq)['b'][1], raw=float(xq @ yq / (xq @ xq)), upside=2 / 5)
# fluency: brute force every family
fam = {f['id']: f for f in FL['families']}
v = fam['slope-from-sums']['vars']
check('fluency slope-from-sums: every Sxx offered has only factors 2 and 5, so the tol 0 key Sxy/Sxx is an exact decimal', all(s == 2 ** int(round(math.log2(s / 5 ** sum(1 for k in (1, 2) if s % 5 ** k == 0)))) * 5 ** sum(1 for k in (1, 2) if s % 5 ** k == 0) for s in v['sxx']['pick']), v['sxx']['pick'])
v = fam['slope-from-r']['vars']; ok = True; cnt = 0
for r_ in v['r']['pick']:
    for sx in v['sx']['pick']:
        for sy in v['sy']['pick']:
            if sx == sy:
                continue
            k_, i_, q_ = r_ * sy / sx, r_ * sx / sy, sy / sx
            ok &= min(abs(k_ - i_), abs(k_ - q_), abs(i_ - q_)) > 0.0011
            cnt += 1
check('fluency slope-from-r: key, inverted and no-r values pairwise outside each other\'s 0.0005 windows (%d cases)' % cnt, ok)
ok = True; cnt = 0
for bh in range(-20, 31):
    for xh in range(-10, 31):
        for yh in range(-10, 31):
            if bh in (0, 10) or xh == 0 or xh == yh:
                continue
            ok &= abs(2 * bh * xh / 100) > 1e-9
            cnt += 1
check('fluency intercept: key differs from the added slip in every case (%d cases)' % cnt, ok)

# ---- l3
keys(S('l3-how-much-explained', 0), 'l3 s0', (o2['sst'] - o2['sse']) / o2['sst'], left=o2['sse'] / o2['sst'], amount=0.169)
fit2 = o2['b'][0] + o2['b'][1] * x2
s1 = S('l3-how-much-explained', 1)
check('l3 s1 SSR 16.9; raw slip 21.9 inside its window; gap slip is SSE', abs(s1['widget']['answer'] - ((fit2 - 1) ** 2).sum()) < 1e-9 and s1['widget']['wrong'][0]['from'] <= (fit2 ** 2).sum() <= s1['widget']['wrong'][0]['to'] and s1['widget']['wrong'][1]['from'] <= o2['sse'] <= s1['widget']['wrong'][1]['to'] and has(s1['feedback']['byKey']['raw'], '%.1f' % (fit2 ** 2).sum()))
check('l3 s1 fitted values quoted are the fit', has(s1['question'], '-1.6', '-0.3', '1.0', '2.3', '3.6') and np.allclose(fit2, [-1.6, -0.3, 1.0, 2.3, 3.6]))
check('l3 s2 cross term is 0 for the least squares line and not for another line', abs(((fit2 - 1) * o2['e']).sum()) < 1e-12 and abs((((0.2 + 1.0 * x2) - 1) * (y2 - 0.2 - 1.0 * x2)).sum()) > 0.1)
keys(S('l3-how-much-explained', 3), 'l3 s3', math.sqrt(0.845), same=0.845, negative=-math.sqrt(0.845))
keys(S('l3-how-much-explained', 4), 'l3 s4', 144 / 360, r=math.sqrt(0.4), neg_r=-math.sqrt(0.4), slope=-12 / 40, neg=-0.4)
check('l3 s4 SSR 3.6, SSE 5.4, r = -0.63', has(S('l3-how-much-explained', 4)['explain'], '3.6', '5.4', '-0.63'))
c5 = S('l3-how-much-explained', 5)['canvas']
L = np.array(c5['left']['params']['points'], float); R = np.array(c5['right']['params']['points'], float)
check('l3 s5 R^2 is 1 on the left and 0 on the right, SST 7.2', abs(ols(L[:, 0], L[:, 1])['r2'] - 1) < 1e-12 and abs(ols(R[:, 0], R[:, 1])['r2']) < 1e-12 and has(S('l3-how-much-explained', 5), '%.1f' % ols(R[:, 0], R[:, 1])['sst']))
c6 = S('l3-how-much-explained', 6)['canvas']
L = np.array(c6['left']['params']['points'], float); R = np.array(c6['right']['params']['points'], float)
r2L, r2R = ols(L[:, 0], L[:, 1])['r2'], ols(R[:, 0], R[:, 1])['r2']
check('l3 s6 levels R^2 0.92 and returns R^2 0.30 for the plotted data, 61 days', len(L) == 61 and has(c6['left'], f2(r2L)) and has(c6['right'], f2(r2R)), (r2L, r2R))
retL = 100 * (L[1:] / L[:-1] - 1)
check('l3 s6 the returns panel is the levels panel differenced', len(R) == 60 and np.abs(retL - R).max() < 0.06, np.abs(retL - R).max())
keys(S('l3-how-much-explained', 7), 'l3 s7', math.sqrt(0.7 * 4), vol_share=0.7 * 2, r2_vol=0.3 * 2, market=math.sqrt(1.2), variance=2.8, decimal=math.sqrt(2.8) / 100)
s8 = S('l3-how-much-explained', 8); P = pts(s8); o = ols(P[:, 0], P[:, 1])
check('l3 s8 plotted signal: 80 days, R^2 0.01, positive slope', len(P) == 80 and f2(o['r2']) == '0.01' and o['b'][1] > 0, (o['r2'], o['b'][1]))
check('l3 s8 hint days: p58 low signal then fall, p39 high signal then rise', P[58, 0] < -1 and P[58, 1] < -3 and P[39, 0] > 1 and P[39, 1] > 2)
keys(s8, 'l3 s8', math.sqrt(0.01), r2=0.01, sq=0.0001)
keys(Q('l3-how-much-explained', 'q-r2'), 'l3 q-r2', 1 - 35 / 50, flip=35 / 50)
keys(Q('l3-how-much-explained', 'q-sse'), 'l3 q-sse', 0.75 * 12, ssr=3)
N = 20000 if QUICK else 200000
xs = rng.normal(size=(N, 4)); ys = rng.normal(size=(N, 4))
xc = xs - xs.mean(1, keepdims=True); yc = ys - ys.mean(1, keepdims=True)
r2s = (xc * yc).sum(1) ** 2 / ((xc ** 2).sum(1) * (yc ** 2).sum(1))
check('l3 q-luck MC: 4 unrelated points give R^2 >= 0.81 about 10% of the time and R^2 >= 0.5 about 29% (often high)', abs((r2s >= 0.81).mean() - 0.10) < 0.01 and (r2s >= 0.5).mean() > 0.25, ((r2s >= 0.81).mean(), (r2s >= 0.5).mean()))

# ---- l4
s0 = S('l4-reading-residuals', 0); P4 = pts(s0); o4 = ols(P4[:, 0], P4[:, 1])
check('l4 s0 R^2 0.97; signs run two below, five above, one below', f2(o4['r2']) == '0.97' and list(np.sign(o4['e'])) == [-1, -1, 1, 1, 1, 1, 1, -1])
check('l4 s1 residual plot shows the residuals of s0', np.abs(pts(S('l4-reading-residuals', 1))[:, 1] - o4['e']).max() < 0.0051)
F = pts(S('l4-reading-residuals', 2))
check('l4 s2 funnel points: centre near 0, no trend against fitted, spread grows about 0.3 to 2', abs(F[:, 1].mean()) < 0.01 and abs(np.corrcoef(F[:, 0], F[:, 1])[0, 1]) < 0.1 and np.abs(F[:4, 1]).max() <= 0.35 and np.abs(F[-4:, 1]).max() >= 1.85, (F[:, 1].mean(), np.corrcoef(F[:, 0], F[:, 1])[0, 1]))
T = pts(S('l4-reading-residuals', 3))[:, 1]
runs = [len(list(g)) for k, g in itertools.groupby(np.sign(T))]
check('l4 s3 runs 5 positive, 6 negative, 5 positive, then negative', runs == [5, 6, 5, 4] and T[0] > 0, runs)
z = np.sign(rng.normal(size=100000))
check('l4 s3 independent signs change about every other day (MC share of sign changes 0.5)', abs((z[1:] != z[:-1]).mean() - 0.5) < 0.01)
s4 = S('l4-reading-residuals', 4); B = pts(s4)
slope_at = lambda xv: ols(np.r_[B[:6, 0], xv], B[:, 1])['b'][1]
check('l4 s4 slope 0.483 with the block at 3.5 and about -0.008 at 12; six orders alone 0.48', has(s4['hints'][2], '%.3f' % slope_at(3.5), '%.3f' % slope_at(12)) and f2(ols(B[:6, 0], B[:6, 1])['b'][1]) == '0.48' and abs(B[:6, 0].mean() - 3.5) < 1e-12, (slope_at(3.5), slope_at(12)))
c5 = S('l4-reading-residuals', 5)['canvas']
A = np.array(c5['left']['params']['points'], float); Bf = np.array(c5['right']['params']['points'], float)
oA, oB = ols(A[:, 0], A[:, 1]), ols(Bf[:, 0], Bf[:, 1])
check('l4 s5 both fits have R^2 0.90; B is an arch (neg, pos, neg), A mixes', f2(oA['r2']) == '0.90' and f2(oB['r2']) == '0.90' and [k for k, g in itertools.groupby(np.sign(oB['e']))] == [-1, 1, -1] and len([k for k, g in itertools.groupby(np.sign(oA['e']))]) >= 5, (oA['r2'], oB['r2']))
ok = True
for _ in range(200):
    xx = rng.normal(size=9); yy = rng.standard_cauchy(size=9); oo = ols(xx, yy)
    ok &= abs(oo['e'].sum()) < 1e-6 * (1 + np.abs(yy).max()) and abs((xx * oo['e']).sum()) < 1e-6 * (1 + np.abs(yy).max())
check('l4 s6 residuals of any fit with an intercept sum to 0 and are orthogonal to x (200 wild samples)', ok)
xx = rng.normal(size=9) + 2; yy = 3 + rng.normal(size=9); b0 = (xx @ yy) / (xx @ xx)
check('l4 s6 without an intercept the residuals need not sum to 0', abs((yy - b0 * xx).sum()) > 0.1)
K = pts(S('l4-reading-residuals', 7))
big = np.argsort(-np.abs(K[:, 1]))[:6]
check('l4 s7 crisis residuals: calm days within about 0.25, up to 1.7 on crisis days, largest all on moves of 3% or more', np.abs(K[np.abs(K[:, 0]) <= 1.1, 1]).max() <= 0.25 and f2(np.abs(K[:, 1]).max(), 1) == '1.7' and (np.abs(K[big, 0]) >= 3).all())
check('l4 s7 plotted residuals are consistent with a least squares fit (mean and x-correlation near 0)', abs(K[:, 1].mean()) < 0.06 and abs(np.corrcoef(K[:, 0], K[:, 1])[0, 1]) < 0.12, (K[:, 1].mean(), np.corrcoef(K[:, 0], K[:, 1])[0, 1]))
tests = S('l4-reading-residuals', 8)['widget']['tests']
check('l4 s8 code tests: expected residuals recomputed', np.allclose(np.round(o4['e'], 4), eval(tests[1]['expect'])) and np.allclose(np.round(o2['e'], 6), eval(tests[5]['expect'])) and np.allclose(np.round(o1['e'], 6), eval(tests[6]['expect'])) and int((o4['e'] > 0).sum()) == int(tests[4]['expect']))
keys(Q('l4-reading-residuals', 'q-fifth'), 'l4 q-fifth', -(0.4 - 0.3 + 0.1 + 0.5), flip=0.7, zero=0)
xs = np.array([1, 2, 3, 4, 10.]); lev = (xs - xs.mean()) / ((xs - xs.mean()) ** 2).sum()
yb_ = rng.normal(size=5); d = [ols(xs, yb_ + np.eye(5)[k])['b'][1] - ols(xs, yb_)['b'][1] for k in range(5)]
check('l4 q-leverage slope moves by (x_k - xbar)/Sxx per unit error; the 10m order moves it most; mean size 4', np.allclose(d, lev) and np.argmax(np.abs(d)) == 4 and xs.mean() == 4)

# ---- review 1
keys(I('review-1', 'rv-residual'), 'rv1 residual', 0.8 - (0.2 + 0.9 * 1.5), flipped=0.75, prediction=1.55, decimal=-0.0075)
yy = np.array([2, -1, 0, 3.])
keys(I('review-1', 'rv-flat'), 'rv1 flat', float(((yy - yy.mean()) ** 2).sum()), sum=float((yy - yy.mean()).sum()), abs=float(np.abs(yy - yy.mean()).sum()), zero=float((yy ** 2).sum()))
keys(I('review-1', 'rv-r-slope'), 'rv1 r-slope', 0.8 * 1.5, no_r=1.5, swapped=0.8 / 1.5, r=0.8)
keys(I('review-1', 'rv-intercept'), 'rv1 intercept', 0.7 - 1.5 * 0.4, added=0.7 + 0.6, sign=0.6 - 0.7, no_b=0.7)
keys(I('review-1', 'rv-r2'), 'rv1 r2', 24 / 32, flip=8 / 32, ratio=3, wrong_base=1 - 8 / 24)
keys(I('review-1', 'rv-idio'), 'rv1 idio', math.sqrt(0.64 * 9), vol_share=0.64 * 3, market=math.sqrt(0.36 * 9), variance=5.76, decimal=0.024)
Pr = pts(I('review-1', 'rv-plot'))
check('rv1 plot: residuals sum to about 0, uncorrelated with size, U shaped', abs(Pr[:, 1].sum()) < 0.02 and abs((Pr[:, 0] * Pr[:, 1]).sum()) < 0.05 and Pr[0, 1] > 0 and Pr[-1, 1] > 0 and Pr[4, 1] < 0)
sol = np.linalg.solve([[1, 1], [3, 5]], [-(0.2 - 0.5 + 0.6), -(0.2 - 1.0 + 2.4)])
keys(I('review-1', 'rv-missing'), 'rv1 missing', sol[1], flip=-sol[1], sum_only=-(0.2 - 0.5 + 0.6))
check('rv1 missing e3 = 0.05', has(I('review-1', 'rv-missing')['explain'], '%.2f' % sol[0]))

# ---- homework 1
h = I('homework-1', 'h-table'); xh = np.array([-1, 0, 2, 3.]); yh = np.array([-1.5, 0.5, 1.5, 3.5]); oh = ols(xh, yh); rw = h['widget']['rows']
check('hw1 table: products, squares, sums 11 and 10, slope 1.1, intercept -0.1', all(abs(rw[i][3]['answer'] - (xh[i] - 1) * (yh[i] - 1)) < 1e-9 and abs(rw[i][4]['answer'] - (xh[i] - 1) ** 2) < 1e-9 for i in range(4)) and rw[4][3]['answer'] == 11 and rw[4][4]['answer'] == 10 and abs(rw[5][3]['answer'] - oh['b'][1]) < 1e-9 and abs(rw[6][3]['answer'] - oh['b'][0]) < 1e-9 and xh.mean() == 1 and yh.mean() == 1)
ok = True
for _ in range(300):
    xx = rng.normal(size=7) + rng.normal(); yy = rng.normal(size=7) + rng.normal()
    ok &= abs((xx @ yy) / (xx @ xx) - ols(xx, yy)['b'][1]) > 1e-9
xx = rng.normal(size=7); xx -= xx.mean(); yy = rng.normal(size=7)
same0 = abs((xx @ yy) / (xx @ xx) - ols(xx, yy)['b'][1]) < 1e-9
xx = rng.normal(size=7) + 1; ee = rng.normal(size=7); oe = ols(xx, ee); yy = 2 * xx + ee - oe['b'][0] - oe['b'][1] * xx
same1 = abs((xx @ yy) / (xx @ xx) - ols(xx, yy)['b'][1]) < 1e-9
check('hw1 origin: through-origin slope differs from the least squares slope unless xbar = 0 or the fitted intercept is 0', ok and same0 and same1)
keys(I('homework-1', 'h-two-slopes'), 'hw1 two slopes', 0.8 * 0.5, ratio=0.8 / 0.5, sqrt=math.sqrt(0.4), one=0.8)
keys(I('homework-1', 'h-hedge'), 'hw1 hedge', 0.88 * 2.1 / 2.4 * 20e6, no_rho=2.1 / 2.4 * 20e6, swapped=0.88 * 2.4 / 2.1 * 20e6, one=20e6)
check('hw1 hedge removes rho^2 = 77.4% of variance, leaves 22.6%', has(I('homework-1', 'h-hedge')['explain'], '%.1f' % (100 * 0.88 ** 2), '%.1f' % (100 * (1 - round(0.88 ** 2, 3)))))
tc = I('homework-1', 'h-code')['widget']['tests']
xc_ = np.array([-2, -1, 0, 1, 2, 6.]); yc_ = np.array([-2.3, -0.3, 0.6, 1.9, 1.6, 1.5]); oc = ols(xc_, yc_)
check('hw1 code tests: expected fits recomputed', np.allclose(eval(tc[0]['expect']), [o2['b'][0], o2['b'][1], o2['r2']], atol=1e-6) and np.allclose(eval(tc[1]['expect']), [0.1, 1.2, o1['r2']], atol=1e-6) and np.allclose(eval(tc[2]['expect']), [o4['b'][0], o4['b'][1], o4['r2']], atol=1e-6) and np.allclose(eval(tc[5]['expect']), [oc['b'][0], oc['b'][1], oc['r2']], atol=1e-6))
mdl = I('homework-1', 'h-crash-day')['model']
o5 = ols(xc_[:5], yc_[:5])
check('hw1 crash day model: line 0.1 + 0.4x, SST 12.66, SSE 6.26, SSR 6.40, R^2 0.506; without day 6: 0.3 + 1.0x, R^2 0.873', abs(oc['b'][0] - 0.1) < 1e-9 and abs(oc['b'][1] - 0.4) < 1e-9 and has(mdl, f2(oc['sst']), f2(oc['sse']), f2(oc['sst'] - oc['sse']), '%.3f' % oc['r2'], '%.3f' % o5['r2']) and abs(o5['b'][0] - 0.3) < 1e-9 and abs(o5['b'][1] - 1.0) < 1e-9)
check('hw1 crash day residuals -1.6, 0, 0.5, 1.4, 0.7, -1.0; day 6 has 25 of the 40 in Sxx and not the largest residual', np.allclose(oc['e'], [-1.6, 0, 0.5, 1.4, 0.7, -1.0]) and ((xc_ - 1) ** 2)[5] == 25 and np.argmax(np.abs(oc['e'])) != 5)
sol = np.linalg.solve([[-2, 1], [1, -0.3]], [1, 0.5])
keys(I('homework-1', 'h-two-lines'), 'hw1 two lines', sol[0], ybar=sol[1], intercepts=0.5)
xbnd = np.array([1, 3, 6, 10, 15.]); ybnd = np.array([1.3, 1.8, 3.8, 5.4, 8.2]); ob = ols(xbnd, ybnd)
mdl = I('homework-1', 'h-derive-normal-eqs')['model']
Scol = float(((ybnd - 1 - 0.45 * xbnd) ** 2).sum()); cc = (0.6 - 1) + 0.05 * 7
check('hw1 derivation: bonds fit 0.6 + 0.5x, S = 0.22, colleague 0.5475 both ways', abs(ob['b'][0] - 0.6) < 1e-9 and abs(ob['b'][1] - 0.5) < 1e-9 and has(mdl, f2(ob['sse']), '%.4f' % Scol) and abs(ob['sse'] + 5 * cc ** 2 + 0.05 ** 2 * 126 - Scol) < 1e-12)
ok = True
for _ in range(200):
    a_, b_ = rng.normal(size=2) * 3
    dd = (ob['b'][0] - a_) + (ob['b'][1] - b_) * xbnd
    ok &= abs(((ybnd - a_ - b_ * xbnd) ** 2).sum() - ob['sse'] - (dd ** 2).sum()) < 1e-9
check('hw1 derivation: S(a, b) = S(ahat, bhat) + sum d_i^2 for 200 random lines', ok)

# ---- problems 1
g = I('problems-1', 'p-gas-demand')['parts']
keys(g[0], 'p1 gas 1', -0.8 * 45 / 3, no_sign=12, variances=-0.8 * 45 ** 2 / 3 ** 2, no_r=-15)
keys(g[1], 'p1 gas 2', 300 + 48, sign=300 - 48, mean=300, swapped=4 - (-12) * 300)
keys(g[2], 'p1 gas 3', 348 + 60, minus=348 - 60, carried=252 + 60, from_mean=300 + 60)
keys(g[3], 'p1 gas 4', 450 - 408, flipped=-42, carried=450 - 312, minus=450 - 288)
keys(g[4], 'p1 gas 5', 42 / 27, total_sd=42 / 45, no_root=42 / 16.2, explained=42 / 36, carried=138 / 27)
age = np.array([1, 2, 3, 4, 5, 9.]); pr = np.array([18000, 16600, 15400, 13400, 12400, 6200.]); oc_ = ols(age, pr)
c = I('problems-1', 'p-car-prices')['parts']
keys(c[0], 'p1 car 1', 40, no_centre=float((age ** 2).sum()), by_n=40 / 6, n_1=40 / 5)
keys(c[1], 'p1 car 2', oc_['b'][1], no_sign=1480, carried=-59200 / 136, sxy_only=-59200)
pr2 = pr.copy(); pr2[5] = 8200; oc2 = ols(age, pr2)
keys(c[2], 'p1 car 3', oc2['b'][1] - oc_['b'][1], no_deviation=2000 / 40, raw_x=9 * 2000 / 40, carried=10000 / 136)
keys(c[3], 'p1 car 4', oc2['b'][0] + 9 * oc2['b'][1], old_slope=14000 - 1480 * 5, raw_x=14000 - 1230 * 9, wrong_way=14000 - 1730 * 5, old_mean=pr.mean() - 1230 * 5, both_old=pr.mean() - 1480 * 5)
xs_ = np.array([10, 12, 14, 16, 18.]); ys_ = np.array([5.0, 6.6, 6.4, 7.4, 8.6]); os_ = ols(xs_, ys_)
sp = I('problems-1', 'p-smudged-shift')['parts']
check('p1 smudged: with 6.4 the five shifts do fit 1.2 + 0.4x', abs(os_['b'][0] - 1.2) < 1e-9 and abs(os_['b'][1] - 0.4) < 1e-9)
keys(sp[0], 'p1 smudged 1', 6.8, four_known=27.6 / 4, intercept=1.2, mean_x=14)
keys(sp[1], 'p1 smudged 2', 34 - 27.6, carried=5 * 6.9 - 27.6, on_line=6.8, total=34)
keys(sp[2], 'p1 smudged 3', os_['e'][2], flipped=0.4, carried=6.9 - 6.8, on_line=0)
keys(sp[3], 'p1 smudged 4', os_['sse'], abs=float(np.abs(os_['e']).sum()), no_third=os_['sse'] - 0.16, carried=os_['sse'] - 0.16 + 0.01)
keys(sp[4], 'p1 smudged 5', os_['r2'], flipped=1 - os_['r2'], carried=1 - 0.48 / os_['sst'], unsquared=1 - 1.6 / os_['sst'])
v_ = np.array([20, 30, 40, 50, 60.]); dist = np.array([12, 23, 36, 53, 73.]); od = ols(v_, dist)
st = I('problems-1', 'p-stopping-distances')['parts']
keys(st[0], 'p1 stopping 1', od['b'][1], reverse=1000 / 1520, mixed=(1520 / 4) / (1000 / 5), through_origin=float(v_ @ dist / (v_ @ v_)), other_way=1520 / od['sst'])
keys(st[1], 'p1 stopping 2', od['b'][0], sign=39.4 + 60.8, mean=39.4, carried=39.4 - (v_ @ dist / (v_ @ v_)) * 40, no_sign=21.4)
keys(st[2], 'p1 stopping 3', od['e'][2], flipped=3.4, carried=36 - (100.2 + 60.8), no_intercept=36 - 60.8)
keys(st[3], 'p1 stopping 4', od['r2'], unsquared=1520 / od['sst'], root=math.sqrt(od['r2']), flipped=1 - od['r2'])
check('p1 stopping: Syy 2,345.2, SSE 34.8, residuals +3.0 -1.2 -3.4 -1.6 +3.2, line gives 85 m at 70 mph', abs(od['sst'] - 2345.2) < 1e-9 and has(st[3]['explain'], '%.1f' % od['sse']) and np.allclose(od['e'], [3.0, -1.2, -3.4, -1.6, 3.2]) and has(st[4]['explain'], '%d' % round(od['b'][0] + 70 * od['b'][1])))

# =============================================================== LEVEL 2
REP = 4000 if QUICK else 40000
# ---- l5
s0 = S('l5-how-sure', 0); P5 = pts(s0); x5, y5 = P5[:, 0], P5[:, 1]; o5a = ols(x5, y5)
Sxx5 = float(((x5 - x5.mean()) ** 2).sum())
check('l5 s0 the ten points fit slope 0.66 and intercept -0.24', has(s0['prose'], f2(o5a['b'][1])) and has(S('l5-how-sure', 3)['canvas'], f2(o5a['b'][0])), o5a['b'])
dv = S('l5-how-sure', 1)['canvas']['derive']
noise = [float(re.search(r's\*\((-?[\d.]+)\)', dv['p%d.y' % i]).group(1)) for i in range(10)]
check('l5 s1 explore noise terms reproduce the ten plotted points at sigma 1, spread 1', np.allclose(1 + 0.5 * x5 + np.array(noise), y5) and '0.16*s/w' in dv['caption'] and abs(o5a['b'][1] - 0.5 - 0.16) < 0.005)
E = rng.normal(size=(REP, 10)); slopes = 0.5 + (E * (x5 - 5.5)).sum(1) / Sxx5
check('l5 MC: sd of the fitted slope at x = 1..10, sigma 1 is 0.110 = 1/sqrt(82.5); mean slope 0.5 (unbiased)', abs(slopes.std() - 1 / math.sqrt(82.5)) < 0.004 and abs(slopes.mean() - 0.5) < 0.004 and f2(1 / math.sqrt(Sxx5), 3) == '0.110' and has(S('l5-how-sure', 2)['explain'], '0.110'), (slopes.std(), slopes.mean()))
check('l5 s0 MC: a refit lands within 0.2 of 0.5 more than 90% of the time (usually)', (np.abs(slopes - 0.5) < 0.2).mean() > 0.9, (np.abs(slopes - 0.5) < 0.2).mean())
for sg, wd in ((2, 1), (1, 0.5), (0.5, 1.5)):
    xx = 5.5 + wd * (x5 - 5.5); sl_ = (sg * E * (xx - 5.5)).sum(1) / ((xx - 5.5) ** 2).sum()
    check('l5 s1 MC: slope sd scales as noise/spread (sigma %s, spread %s)' % (sg, wd), abs(sl_.std() / slopes.std() - sg / wd) < 0.03 * sg / wd)
hist = np.array(S('l5-how-sure', 2)['canvas']['params']['data'])
check('l5 s2 histogram: 1,000 slopes, sd 0.11, mean 0.5, most between 0.28 and 0.72', len(hist) == 1000 and f2(hist.std(ddof=1)) == '0.11' and abs(hist.mean() - 0.5) < 0.01 and ((hist > 0.28) & (hist < 0.72)).mean() > 0.93, (hist.std(ddof=1), hist.mean(), ((hist > 0.28) & (hist < 0.72)).mean()))
check('l5 s2 first fit 0.66 is about 1.5 simulated standard errors from 0.5', f2((o5a['b'][1] - 0.5) / 0.11, 1) == '1.5' or f2(0.16 / 0.11, 1) == '1.5')
keys(S('l5-how-sure', 3), 'l5 s3', math.sqrt(o5a['sse'] / 8), by_n=math.sqrt(o5a['sse'] / 10), by_n1=math.sqrt(o5a['sse'] / 9), no_root=o5a['sse'] / 8)
check('l5 s3 SSE 9.712', has(S('l5-how-sure', 3)['widget']['accept'], '%.3f' % o5a['sse']), o5a['sse'])
sse_mc = ((E - E.mean(1, keepdims=True)) ** 2).sum(1) - ((E * (x5 - 5.5)).sum(1)) ** 2 / Sxx5
check('l5 s3 MC: SSE/(n - 2) is unbiased for sigma^2 = 1 and SSE/n understates it (0.8)', abs((sse_mc / 8).mean() - 1) < 0.02 and abs((sse_mc / 10).mean() - 0.8) < 0.02, ((sse_mc / 8).mean(), (sse_mc / 10).mean()))
keys(S('l5-how-sure', 4), 'l5 s4', 1.102 / math.sqrt(82.5), no_root=1.102 / 82.5, root_n=1.102 / math.sqrt(10), s=1.102)
check('l5 s4 0.66 sits 1.3 fitted standard errors from 0.5', has(S('l5-how-sure', 4)['explain'], f2(0.16 / 0.121, 1)))
s5 = S('l5-how-sure', 5); P = pts(s5); o40 = ols(P[:, 0], P[:, 1])
check('l5 s5 the 40 plotted points give s = 1.18 and Sxx = 330', f2(math.sqrt(o40['s2'])) == '1.18' and abs(((P[:, 0] - 5.5) ** 2).sum() - 330) < 1e-9 and has(s5['prose'], '1.18'), math.sqrt(o40['s2']))
keys(s5, 'l5 s5', 1.102 / math.sqrt(330), quarter=1.102 / math.sqrt(82.5) / 4, same=1.102 / math.sqrt(82.5), sqrt2=1.102 / math.sqrt(165))
t7 = S('l5-how-sure', 7); xt = np.array([1, 2, 3, 4.]); yt = np.array([2.0, 1.5, 2.0, 3.5]); ot = ols(xt, yt)
check('l5 s7 table: line 1 + 0.5x, residuals +-0.5, Sxx 5', np.allclose(ot['b'], [1, 0.5]) and np.allclose(ot['e'], [0.5, -0.5, -0.5, 0.5]))
keys(t7, 'l5 s7', ot['se'][1], n1=math.sqrt(1 / 3 / 5), n=math.sqrt(1 / 4 / 5), s=math.sqrt(0.5), sd=math.sqrt(1 / 4))
check('l5 s7 dividing by 3 understates the error by 18%', has(t7['explain'], '%d%%' % round(100 * (1 - math.sqrt(2 / 3)))))
check('l5 s9 SE of the intercept for the ten points is 0.753', has(S('l5-how-sure', 9), '%.3f' % o5a['se'][0]), o5a['se'][0])
a_mc = 1 + 0.5 * 5.5 + E.mean(1) - slopes * 5.5
check('l5 s9 MC: sd of the fitted intercept is sigma*sqrt(1/n + xbar^2/Sxx) = 0.683', abs(a_mc.std() - math.sqrt(0.1 + 5.5 ** 2 / 82.5)) < 0.02, a_mc.std())
s10 = S('l5-how-sure', 10); P = pts(s10); ob60 = ols(P[:, 0], P[:, 1])
check('l5 s10 the 60 plotted months give beta 1.30, Sxx about 950, SSE about 3,480', f2(ob60['b'][1]) == '1.30' and abs(((P[:, 0] - P[:, 0].mean()) ** 2).sum() - 950) < 5 and abs(ob60['sse'] - 3480) < 15, (ob60['b'][1], ((P[:, 0] - P[:, 0].mean()) ** 2).sum(), ob60['sse']))
keys(s10, 'l5 s10', math.sqrt(3480 / 58 / 950), s=math.sqrt(60), no_root=math.sqrt(60) / 950, ratio=3480 / 950)
keys(Q('l5-how-sure', 'q-se-numbers'), 'l5 q-se-numbers', 0.5, s=2, no_root=2 / 16, by_n=math.sqrt(100 / 27) / 4)
keys(Q('l5-how-sure', 'q-month-sd'), 'l5 q-month-sd', 6 / math.sqrt(560), no_root=6 / 560, root_n=6 / 6)
check('l5 q-beta-one a miss of 1.2 standard errors has two-sided p about a quarter (0.235 on 58 df)', abs(2 * stats.t.sf(1.2, 58) - 0.235) < 0.001)

# ---- l6
s0 = S('l6-is-slope-zero', 0); P6 = pts(s0); o6 = ols(P6[:, 0], P6[:, 1])
check('l6 s0 the 12 plotted months give slope 0.30 and SE 0.20', f2(o6['b'][1]) == '0.30' and f2(o6['se'][1]) == '0.20', (o6['b'][1], o6['se'][1]))
keys(s0, 'l6 s0', 0.30 / 0.20, product=0.06, gap=0.10, flip=0.2 / 0.3)
keys(S('l6-is-slope-zero', 1), 'l6 s1', 2 * stats.t.sf(1.5, 10), one_tail=stats.t.sf(1.5, 10), inside=1 - 2 * stats.t.sf(1.5, 10), left=stats.t.cdf(1.5, 10))
keys(S('l6-is-slope-zero', 2), 'l6 s2', 10, n1=11, n=12)
tc = stats.t.ppf(0.975, 10)
check('l6 s3 t(0.975, 10) = 2.228', has(S('l6-is-slope-zero', 3)['prose'], '%.3f' % tc))
keys(S('l6-is-slope-zero', 3), 'l6 s3', 0.30 + tc * 0.20, normal=0.30 + 1.96 * 0.20, one_se=0.5, no_se=0.30 + 2.228)
check('l6 s3 interval -0.146 to 0.746', has(S('l6-is-slope-zero', 3)['explain'], '%.3f' % (0.30 - tc * 0.2), '%.3f' % (0.30 + tc * 0.2)))
keys(S('l6-is-slope-zero', 4), 'l6 s4', (1.30 - 1) / 0.25, vs_zero=5.2, no_se=0.3, flip=-1.2)
check('l6 s4 p = 0.235 on 58 df; 2.5% of t58 lies beyond 2.00', has(S('l6-is-slope-zero', 4)['explain'], '%.3f' % (2 * stats.t.sf(1.2, 58))) and abs(stats.t.ppf(0.975, 58) - S('l6-is-slope-zero', 4)['canvas']['state']['shade']['from']) < 0.001)
s5 = S('l6-is-slope-zero', 5)
check('l6 s5 t1 cut-off 12.71, p = 0.156, normal p = 0.00006', has(s5, f2(stats.t.ppf(0.975, 1)), '%.3f' % (2 * stats.t.sf(4, 1)), '%.5f' % (2 * stats.norm.sf(4))))
s6 = S('l6-is-slope-zero', 6); tc22 = stats.t.ppf(0.975, 22)
check('l6 s6 t = 1.33, p = 0.196, interval -0.22 to 1.02', has(s6['prose'], f2(0.4 / 0.3), '%.3f' % (2 * stats.t.sf(0.4 / 0.3, 22)), f2(0.4 - tc22 * 0.3), f2(0.4 + tc22 * 0.3)))
pw = stats.nct.sf(tc22, 22, 0.4 / 0.3) + stats.nct.cdf(-tc22, 22, 0.4 / 0.3)
# MC of the power claim: 24 months, true slope 0.40, sd of the slope 0.30
xx = rng.normal(size=24); xx = (xx - xx.mean()) / math.sqrt(((xx - xx.mean()) ** 2).sum())   # Sxx = 1
Em = 0.30 * rng.normal(size=(REP, 24)); bh = 0.40 + Em @ xx
em = Em - Em.mean(1, keepdims=True) - np.outer(Em @ xx, xx); s_ = np.sqrt((em ** 2).sum(1) / 22)
pmc = (np.abs(bh / s_) > tc22).mean()
check('l6 s6 MC: a 5% test with 24 months catches a true slope of 0.40 (SE 0.30) about a quarter of the time', abs(pw - 0.25) < 0.03 and abs(pmc - pw) < 0.02, (pw, pmc))
# size of the t test, and of the normal cut-off, at n = 12 and n = 3
for n_, cut in ((12, stats.t.ppf(0.975, 10)), (3, stats.t.ppf(0.975, 1))):
    xx = np.arange(n_, dtype=float); xx = (xx - xx.mean()) / math.sqrt(((xx - xx.mean()) ** 2).sum())
    Em = rng.normal(size=(REP, n_)); bh = Em @ xx
    em = Em - Em.mean(1, keepdims=True) - np.outer(bh, xx); tt = bh / np.sqrt((em ** 2).sum(1) / (n_ - 2))
    check('l6 MC: slope t statistic follows t(n - 2) at n = %d: rejects 5%% at its cut-off, more at 1.96' % n_, abs((np.abs(tt) > cut).mean() - 0.05) < 0.012 and (np.abs(tt) > 1.96).mean() > 0.065, ((np.abs(tt) > cut).mean(), (np.abs(tt) > 1.96).mean()))
    if n_ == 12:
        lo, hi = bh - cut * np.sqrt((em ** 2).sum(1) / 10), bh + cut * np.sqrt((em ** 2).sum(1) / 10)
        check('l6 MC: 95% interval covers the true slope 95% of the time and excludes 0 exactly when |t| > cut', abs(((lo < 0) & (hi > 0)).mean() - 0.95) < 0.012 and (((lo > 0) | (hi < 0)) == (np.abs(tt) > cut)).all())
tw = S('l6-is-slope-zero', 9)['widget']['tests']
exp = [((0.45, 0.30, 36, 0), 0), ((1.30, 0.25, 60, 1), 1), ((2.0, 0.5, 3, 0), 2), ((-0.40, 0.30, 24, 0), 3), ((0.30, 0.20, 12, 0), 4), ((0.85, 0.05, 60, 1), 5)]
check('l6 s9 code tests: [t, p] recomputed for all six', all(np.allclose(eval(tw[i]['expect']), [(a - d) / b, 2 * stats.t.sf(abs((a - d) / b), c - 2)], atol=1e-6) for (a, b, c, d), i in exp))
check('l6 s9 p = 0.143 is one in seven', has(S('l6-is-slope-zero', 9)['explain'], '%.3f' % (2 * stats.t.sf(1.5, 34))) and round(1 / (2 * stats.t.sf(1.5, 34))) == 7)
keys(Q('l6-is-slope-zero', 'q-ci-lower'), 'l6 q-ci-lower', 0.80 - stats.t.ppf(0.975, 20) * 0.25, normal=0.80 - 1.96 * 0.25, one_se=0.55)
check('l6 q-ci-lower t(0.975, 20) = 2.086', has(Q('l6-is-slope-zero', 'q-ci-lower')['prose'], '%.3f' % stats.t.ppf(0.975, 20)))
check('l6 q-defensive t = -3.0, p = 0.004 on 58 df', has(Q('l6-is-slope-zero', 'q-defensive')['widget']['options'][0], '%.3f' % (2 * stats.t.sf(3, 58))))
keys(Q('l6-is-slope-zero', 'q-p-value'), 'l6 q-p-value', 2 * stats.t.sf(2.5, 30), one=stats.t.sf(2.5, 30), complement=stats.t.cdf(2.5, 30))

# ---- l7 (the summary table against statsmodels on the lesson's own data)
import statsmodels.api as sm
from statsmodels.stats.stattools import durbin_watson, jarque_bera, omni_normtest
tw = S('l7-summary-table', 8)['widget']['tests']
ns = {}; exec(tw[3]['setup'], ns); x7 = np.array(ns['x'], float); y7 = np.array(ns['y'], float)
res = sm.OLS(y7, sm.add_constant(x7)).fit()
lines = S('l7-summary-table', 0)['canvas']['params']['lines']
T7 = '\n'.join(lines)
jb = jarque_bera(res.resid); om = omni_normtest(res.resid)
want = ['%.3f' % res.rsquared, '%.3f' % res.rsquared_adj, '%.3f' % res.fvalue, '%.5f' % res.f_pvalue, '%.2f' % res.llf, '%.1f' % res.aic, '%.1f' % res.bic,
        '%.4f' % res.params[0], '%.3f' % res.bse[0], '%.3f' % res.tvalues[0], '%.3f' % res.pvalues[0], '%.3f' % res.conf_int()[0][0], '%.3f' % res.conf_int()[0][1],
        '%.4f' % res.params[1], '%.3f' % res.bse[1], '%.3f' % res.tvalues[1], '%.3f' % res.pvalues[1], '%.3f' % res.conf_int()[1][0], '%.3f' % res.conf_int()[1][1],
        '%.3f' % om[0], '%.3f' % om[1], '%.3f' % durbin_watson(res.resid), '%.3f' % jb[0], '%.3f' % jb[1], '%.3f' % jb[2], '%.3f' % jb[3], '%.2f' % res.condition_number]
miss = [v for v in want if v not in T7]
check('l7 s0 every number in the printed summary is what statsmodels gives on the 60 hours (27 figures)', not miss, miss)
keys(S('l7-summary-table', 1), 'l7 s1', 3.8492 / 1.301, flip=1.301 / 3.8492, const=0.589)
check('l7 s1 interval 3.8492 +- 2.0017 * 1.3007', has(S('l7-summary-table', 1)['explain'], '%.4f' % stats.t.ppf(0.975, 58), '%.4f' % res.bse[1]))
st7 = txt(S('l7-summary-table', 2)['steps'])
check('l7 s2 F = t^2 = 8.76, residual standard error 7.85 bp', f2(res.tvalues[1] ** 2) in st7 and f2(math.sqrt(res.scale)) in st7 and abs(res.fvalue - res.tvalues[1] ** 2) < 1e-8 and abs(res.f_pvalue - res.pvalues[1]) < 1e-10)
keys(S('l7-summary-table', 3), 'l7 s3', 1 - (1 - 0.1312) * 59 / 58, raw=0.1312, by_n=1 - 0.8688 * 60 / 58, k=1 - 0.8688 * 59 / 57)
res0 = sm.OLS(y7, x7).fit(); T0 = '\n'.join(S('l7-summary-table', 6)['canvas']['params']['lines'])
want0 = ['%.3f' % res0.rsquared, '%.3f' % res0.rsquared_adj, '%.3f' % res0.fvalue, '%.5f' % res0.f_pvalue, '%.2f' % res0.llf, '%.1f' % res0.aic, '%.1f' % res0.bic, '%.4f' % res0.params[0], '%.3f' % res0.bse[0], '%.3f' % res0.tvalues[0], '%.3f' % res0.conf_int()[0][0], '%.3f' % res0.conf_int()[0][1], '%.3f' % durbin_watson(res0.resid), '%.2f' % res0.condition_number]
miss = [v for v in want0 if v not in T0]
check('l7 s6 the no-constant summary is what statsmodels gives (14 figures); its R^2 is 1 - SSE/sum y^2', not miss and abs(res0.rsquared - (1 - (res0.resid ** 2).sum() / (y7 ** 2).sum())) < 1e-12, miss)
# adjusted R^2 rises exactly when the added predictor has |t| > 1; R^2 never falls
ok = True; okr = True
for _ in range(400):
    n_ = int(rng.integers(8, 40)); X = np.column_stack([np.ones(n_), rng.normal(size=(n_, 2))]); yv = X @ rng.normal(size=3) + rng.normal(size=n_)
    z = rng.normal(size=n_) + 0.3 * yv * rng.normal()
    a_ = ols(X, yv); b_ = ols(np.column_stack([X, z]), yv)
    adj = lambda o_: 1 - (1 - o_['r2']) * (n_ - 1) / (n_ - o_['p'])
    ok &= (adj(b_) > adj(a_)) == (abs(b_['b'][3] / b_['se'][3]) > 1)
    okr &= b_['r2'] >= a_['r2'] - 1e-12
check('l7 s3 adding a predictor never lowers R^2 and raises adjusted R^2 exactly when its |t| > 1 (400 random fits)', ok and okr)
for i, (xs_t, ys_t) in enumerate([((0, 1, 2, 3, 4), (1.1, 2.9, 5.2, 6.8, 9.1)), ((1, 2, 3), (2, 1, 4)), ((-2, -1, 0, 1, 2, 3), (3.0, 2.2, 0.9, 0.1, -1.2, -1.9))]):
    o_ = ols(np.array(xs_t, float), np.array(ys_t, float))
    check('l7 s8 code test %d expected values recomputed' % (i + 1), np.allclose(eval(tw[i]['expect']), [o_['b'][0], o_['b'][1], o_['se'][0], o_['se'][1], o_['r2']], atol=6e-5))
check('l7 s8 code test 4 is the lesson table', np.allclose(eval(tw[3]['expect']), [res.params[0], res.params[1], res.bse[0], res.bse[1], res.rsquared], atol=6e-5))
fac = '\n'.join(S('l7-summary-table', 9)['canvas']['params']['lines'])
gv = lambda pat: float(re.search(pat, fac).group(1))
r2f, adjf, Ff, llf, aicf, bicf = gv(r'R-squared:\s+([\d.]+)'), gv(r'Adj. R-squared:\s+([\d.]+)'), gv(r'F-statistic:\s+([\d.]+)'), gv(r'Log-Likelihood:\s+(-[\d.]+)'), gv(r'AIC:\s+([\d.]+)'), gv(r'BIC:\s+([\d.]+)')
okf = abs(aicf - (-2 * llf + 8)) < 0.06 and abs(bicf - (-2 * llf + 4 * math.log(60))) < 0.06 and abs(adjf - (1 - (1 - 0.9314) * 59 / 56)) < 0.0006 and abs(Ff - (0.9314 / 3) / (0.0686 / 56)) < 0.6
for row in re.findall(r'^(const|mkt|smb|hml)\s+(-?[\d.]+)\s+([\d.]+)\s+(-?[\d.]+)\s+([\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)', fac, re.M):
    cf, se_, t_, p_, lo_, hi_ = map(float, row[1:])
    okf &= abs(abs(cf / t_) - se_) < 0.0006 + 0.00006 / abs(t_) and abs(2 * stats.t.sf(abs(t_), 56) - p_) < 0.0006 and abs(cf - 2.0032 * se_ - lo_) < 0.0025 and abs(cf + 2.0032 * se_ - hi_) < 0.0025
check('l7 s9 factor summary is internally consistent (AIC, BIC, adjusted R^2, F, each t, p and interval on 56 df)', okf)
keys(Q('l7-summary-table', 'q-adj'), 'l7 q-adj', 1 - 0.70 * 24 / 21, raw=0.30, by_n=1 - 0.70 * 25 / 21)
keys(Q('l7-summary-table', 'q-f'), 'l7 q-f', 6.25, neg=-6.25, abs=2.5)

# ---- l8
s0 = S('l8-alpha-and-beta', 0); P8 = pts(s0); o8 = ols(P8[:, 0], P8[:, 1]); Sxx8 = float(((P8[:, 0] - P8[:, 0].mean()) ** 2).sum())
check('l8 s0 the 36 months fit 0.25 + 1.20x; SSE 850, s 5.0, SE(alpha) 0.84', len(P8) == 36 and f2(o8['b'][0]) == '0.25' and f2(o8['b'][1]) == '1.20' and abs(o8['sse'] - 850) < 0.5 and f2(math.sqrt(o8['s2']), 1) == '5.0' and f2(o8['se'][0]) == '0.84', (o8['b'], o8['sse'], o8['se']))
m = re.search(r'S_\{xx\} = ([\d.]+)', S('l8-alpha-and-beta', 4)['prose'])
check('l8 s4 the printed S_xx of the market is the 36 months\' S_xx at its printed precision', m and m.group(1) == f2(Sxx8, len(m.group(1).split('.')[1])), (m.group(1), Sxx8))
keys(s0, 'l8 s0', 0.0025, slope=0.012, zero=0, sum=0.0145)
s1 = S('l8-alpha-and-beta', 1)
check('l8 s1 with the slope fixed SSE = 850 + 36(a - 0.25)^2; 0.85 either way adds about 25, about 3%', all(abs(((P8[:, 1] - a - o8['b'][1] * P8[:, 0]) ** 2).sum() - (o8['sse'] + 36 * (a - o8['b'][0]) ** 2)) < 1e-6 for a in (-0.6, 1.1)) and abs(36 * 0.85 ** 2 - 25) < 1.5 and round(100 * 36 * 0.85 ** 2 / 850) == 3)
keys(S('l8-alpha-and-beta', 2), 'l8 s2', 0.03, root=0.25 * math.sqrt(12) / 100, month=0.0025)
check('l8 s2 compounding gives 3.04%', has(S('l8-alpha-and-beta', 2)['explain'], f2(100 * (1.0025 ** 12 - 1))) and abs(1.0025 ** 12 - 1 - 0.03) <= S('l8-alpha-and-beta', 2)['widget']['tol']['abs'])
keys(S('l8-alpha-and-beta', 3), 'l8 s3', 1 / 6 / 100, by_n=1 / 36 / 100, s=0.01)
check('l8 s3 s/sqrt(n) = 0.833 is close to the exact 0.84 for the stock', abs(5 / 6 - o8['se'][0]) < 0.01)
keys(S('l8-alpha-and-beta', 4), 'l8 s4', 1.44 * 708.75 / (1.44 * 708.75 + 850), no_sq=1.2 * 708.75 / (1.2 * 708.75 + 850), flip=850 / (1.44 * 708.75 + 850), ratio=1.44 * 708.75 / 850)
check('l8 s4 s = 5% a month is about 17% a year', has(S('l8-alpha-and-beta', 4)['explain'], '%d%%' % round(5 * math.sqrt(12))))
Pm = pts(S('l8-alpha-and-beta', 5)); om_ = ols(Pm[:, 0], Pm[:, 1])
check('l8 s5 the market on itself gives 0, 1 and R^2 = 1', abs(om_['b'][0]) < 1e-9 and abs(om_['b'][1] - 1) < 1e-9 and om_['sse'] < 1e-18)
s6 = S('l8-alpha-and-beta', 6); tc34 = stats.t.ppf(0.975, 34); lo, hi = o8['b'][0] - tc34 * o8['se'][0], o8['b'][0] + tc34 * o8['se'][0]
check('l8 s6 explain: t = 0.30, p = 0.77, interval -1.45 to 1.95 (% a month)', has(s6['explain'], f2(o8['b'][0] / o8['se'][0]), f2(2 * stats.t.sf(o8['b'][0] / o8['se'][0], 34)), f2(lo), f2(hi)), (lo, hi))
m = re.search(r'from about \$?(-?[\d.]+)\$? to \$?(-?[\d.]+)\$?', txt(s6['widget']['options'][0]))
dp = len(m.group(1).split('.')[1])
check('l8 s6 correct option: the interval ends it prints are the interval to its printed precision', m and m.group(1) == f2(lo, dp) and m.group(2) == f2(hi, dp), (m.group(1), m.group(2), f2(lo, dp), f2(hi, dp)))
check('l8 s6 alphas from -17% to +23% a year; no-alpha stock this far out three times in four', has(s6, '-17', '+23') and int(12 * lo) == -17 and int(12 * hi) == 23 and abs(2 * stats.t.sf(0.30, 34) - 0.75) < 0.03)
tw = S('l8-alpha-and-beta', 10)['widget']['tests']
ns = {}; exec(tw[1]['setup'], ns); rs_, rm_ = np.array(ns['rs']), np.array(ns['rm'])
oraw = ols(rm_, rs_); oex = ols(rm_ - 0.4, rs_ - 0.4)
check('l8 s7 raw intercept = alpha + (1 - beta) rf on the lesson data: 0.17', abs(oraw['b'][0] - (oex['b'][0] + (1 - oex['b'][1]) * 0.4)) < 1e-9 and abs(oraw['b'][1] - oex['b'][1]) < 1e-9 and has(S('l8-alpha-and-beta', 7)['explain'], f2(oraw['b'][0])) and np.allclose(P8, np.column_stack([rm_ - 0.4, rs_ - 0.4])))
check('l8 s10 code tests: 36 months give 0.250024 and 1.199952; three-point test 0.286667, 1.2', np.allclose(eval(tw[1]['expect']), oex['b'], atol=1e-6) and np.allclose(eval(tw[5]['expect']), ols(np.array([0.4, 1.4, 0.9]), np.array([0.8, 2.0, 1.3]))['b'], atol=1e-6))
ns2 = {}; exec(tw[2]['setup'], ns2)
check('l8 s10 code test 3 (cash rate per month) is the same excess data as test 2', np.allclose(np.array(ns2['rs']) - np.array(ns2['rf']), rs_ - 0.4) and np.allclose(np.array(ns2['rm']) - np.array(ns2['rf']), rm_ - 0.4))
s9 = S('l8-alpha-and-beta', 9)
keys(s9, 'l8 s9', 0.25 / (2 / 6), annual=3 / (2 / 6), se_only=2 / 6, by_n=0.25 / (2 / 36), annual_se=3 / (2 / 6 * math.sqrt(12)))
check('l8 s9 p = 0.46, cut-off 2.03, 256 months for t = 2', has(s9, f2(2 * stats.t.sf(0.75, 34)), f2(tc34), '%d' % round((2 * 2 / 0.25) ** 2)))
keys(Q('l8-alpha-and-beta', 'q-hedge'), 'l8 q-hedge', 120000, same=100000, inv=100000 / 1.2)
keys(Q('l8-alpha-and-beta', 'q-raw'), 'l8 q-raw', 0.5 * 0.4 / 100, zero=0, rf=0.004, neg=-0.002)
keys(Q('l8-alpha-and-beta', 'q-r2'), 'l8 q-r2', 36 / 52, sd=6 / 10, no_sq=30 / 46, flip=16 / 52)
qa = Q('l8-alpha-and-beta', 'q-alpha-sig'); se_ = 1.5 / math.sqrt(60)
check('l8 q-alpha-sig SE 0.19, t = 1.55, p = 0.13', has(qa['widget']['options'][0], f2(se_), f2(0.30 / se_), f2(2 * stats.t.sf(0.30 / se_, 58))))
# MC: SE(alpha) ~ s/sqrt(n) when the market's mean is small against its spread; alpha-hat unbiased
xm = rng.normal(0.5, 4.5, size=36); Em = 5 * rng.normal(size=(REP, 36)); xcm = xm - xm.mean()
ah = 0.25 + Em.mean(1) - (Em @ xcm) / (xcm @ xcm) * xm.mean()
check('l8 MC: sd of alpha-hat over 36 months is s*sqrt(1/n + xbar^2/Sxx), which is s/sqrt(n) when the market mean is 0', abs(ah.std() - 5 * math.sqrt(1 / 36 + xm.mean() ** 2 / (xcm @ xcm))) < 0.02 and abs(ah.mean() - 0.25) < 0.02, (ah.std(), 5 / 6))

# ---- review 2
keys(I('review-2', 'r-se-slope'), 'rv2 se', 2 / math.sqrt(50), n1=math.sqrt(72 / 19 / 50), s=2, no_root=2 / 50)
keys(I('review-2', 'r-design'), 'rv2 design', math.sqrt(2), same=1, double=2, half=1 / math.sqrt(2))
check('rv2 neg slope: t = -3.0 on 30 df, p = 0.005', has(I('review-2', 'r-neg-slope')['widget']['options'][0], '%.3f' % (2 * stats.t.sf(3, 30))))
keys(I('review-2', 'r-beta-one'), 'rv2 beta one', -2.5, zero=22.5, abs=2.5)
check('rv2 beta one p = 0.013 on 248 df', has(I('review-2', 'r-beta-one')['explain'], '%.3f' % (2 * stats.t.sf(2.5, 248))))
keys(I('review-2', 'r-adj'), 'rv2 adj', 1 - 0.6 * 29 / 27, raw=0.4, by_n=1 - 0.6 * 30 / 27, k1=1 - 0.6 * 29 / 28)
keys(I('review-2', 'r-fund-t'), 'rv2 fund t', 0.40 / (2.4 / 6), by_n=0.40 / (2.4 / 36), annual=4.8 / 0.4)
keys(I('review-2', 'r-raw-intercept'), 'rv2 raw', (1 - 1.5) * 0.3 / 100, pos=0.0015, zero=0, rf=0.003)
r4 = I('review-2', 'r-four-points')
check('rv2 four points: SE 0.447, t = 2.68, cut-off 4.30, p = 0.115; n - 1 slip gives 3.29', has(r4, '%.3f' % (1 / math.sqrt(5)), f2(1.2 * math.sqrt(5)), f2(stats.t.ppf(0.975, 2)), '%.3f' % (2 * stats.t.sf(1.2 * math.sqrt(5), 2)), f2(1.2 / math.sqrt(2 / 3 / 5))))

# ---- homework 2
keys(I('homework-2', 'h-se-intercept'), 'hw2 se intercept', 1.102 * math.sqrt(0.1 + 5.5 ** 2 / 82.5), root_n=1.102 / math.sqrt(10), slope=1.102 / math.sqrt(82.5), no_n=1.102 * math.sqrt(5.5 ** 2 / 82.5))
xx = np.arange(1, 11.); w_ = (xx - 5.5) / 82.5
check('hw2 var alpha: Cov(ybar, beta-hat) = (sigma^2/n) sum w_i = 0 (weights sum to 0; MC covariance 0)', abs(w_.sum()) < 1e-12 and abs(np.cov(E.mean(1), slopes)[0, 1]) < 0.002)
hs = I('homework-2', 'h-smallest-n'); rows = hs['canvas']['params']['rows']
check('hw2 smallest n: the t table is right and 21 is the smallest n', all(row[1] == '%.3f' % stats.t.ppf(0.975, int(row[0])) for row in rows) and min(n_ for n_ in range(3, 60) if stats.t.ppf(0.975, n_ - 2) < 2.10) == hs['widget']['answer'])
keys(hs, 'hw2 smallest n', None, df=19, n18=20, normal=3)
rw = I('homework-2', 'h-factor-f')['widget']['rows']
check('hw2 factor F: adjusted R^2 0.9277 and F 253.4 from R^2 0.9314', abs(rw[0][1]['answer'] - (1 - 0.0686 * 59 / 56)) < 0.0006 and abs(rw[1][1]['answer'] - (0.9314 / 3) / (0.0686 / 56)) < 0.6)
tw = I('homework-2', 'h-se-code')['widget']['tests']
check('hw2 se code: tests recomputed (four-point table, 36 months, least squares data)', np.allclose(eval(tw[0]['expect']), [*ot['b'], *ot['se']], atol=1e-6) and np.allclose(eval(tw[1]['expect']), [*o8['b'], *o8['se']], atol=1e-6))
rw = I('homework-2', 'h-hedge')['widget']['rows']
check('hw2 hedge: short 200,000; residual sd 15,000', rw[0][1]['answer'] == 0.8 * 250000 and rw[1][1]['answer'] == 0.06 * 250000)
hm = I('homework-2', 'h-months')
check('hw2 months: 2,500 inside the rel tolerance', abs(hm['widget']['answer'] - (5 / 0.1) ** 2) <= 0.03 * 2500)
keys(hm, 'hw2 months', None, no_sq=50, lin=25 / 0.1)
mdl = I('homework-2', 'h-long-fund')['model']; tc46 = stats.t.ppf(0.975, 46)
check('hw2 long fund model: 4.2%, 4.3% compounded, t 1.21, p 0.23, interval -0.23 to 0.93, -2.8% to 11.2%, t(beta=1) -6.33, raw 0.50, 131 months', has(mdl, '4.2', '%.1f' % (100 * (1.0035 ** 12 - 1)), f2(0.35 / 0.29), f2(2 * stats.t.sf(0.35 / 0.29, 46)), f2(0.35 - tc46 * 0.29), f2(0.35 + tc46 * 0.29), '%.1f' % (12 * (0.35 - tc46 * 0.29)), '%.1f' % (12 * (0.35 + tc46 * 0.29)), f2((0.62 - 1) / 0.06), f2(0.35 + 0.38 * 0.4), '%d' % round((2 * 2 / 0.35) ** 2)) and has(I('homework-2', 'h-long-fund')['prompt'], '%.3f' % tc46) and f2(2 / math.sqrt(48)) == '0.29')
sc = I('homework-2', 'h-slope-check')['widget']; t0 = sc['tests']
ns = {}; exec(t0[0]['setup'], ns); oe = ols(np.array(ns['x']), np.array(ns['y'])); ex = eval(t0[0]['expect'])
tc6 = stats.t.ppf(0.975, 6)
check('hw2 slope check: example dict recomputed (coef, resid, r2, se, ci, t, reject)', np.allclose(ex['coef'], oe['b']) and np.allclose(ex['resid'], oe['e']) and abs(ex['r2'] - oe['r2']) < 1e-12 and abs(ex['se'] - oe['se'][1]) < 1e-12 and np.allclose(ex['ci'], [oe['b'][1] - tc6 * oe['se'][1], oe['b'][1] + tc6 * oe['se'][1]]) and abs(ex['t'] - (oe['b'][1] - 2) / oe['se'][1]) < 1e-12 and ex['reject'] == (abs(ex['t']) > tc6))
ex1 = eval(t0[1]['expect']); tc90 = stats.t.ppf(0.95, 6)
check('hw2 slope check: at 90% the interval excludes 2 and the test rejects; at 95% it does not', np.allclose(ex1[0], [oe['b'][1] - tc90 * oe['se'][1], oe['b'][1] + tc90 * oe['se'][1]]) and ex1[2] is True and ex1[0][1] < 2 < ex['ci'][1])
ns = {}; exec(t0[7]['setup'], ns); o3 = ols(np.array(ns['x'], float), np.array(ns['y']))
check('hw2 slope check: three-point interval and residuals recomputed', np.allclose(eval(t0[7]['expect']), [o3['b'][1] - stats.t.ppf(0.975, 1) * o3['se'][1], o3['b'][1] + stats.t.ppf(0.975, 1) * o3['se'][1]]) and np.allclose(eval(t0[8]['expect']), o3['e']))

# ---- problems 2
p = I('problems-2', 'p-sunny-cones')['parts']
keys(p[0], 'p2 cones 1', 12, by_n=math.sqrt(2304 / 18), n_1=math.sqrt(2304 / 17), no_root=144)
keys(p[1], 'p2 cones 2', 1.5, no_root=12 / 64, variance=144 / 8, carried=math.sqrt(2304 / 18) / 8)
keys(p[2], 'p2 cones 3', 1.6, inverted=1.5 / 2.4, carried=2.4 / 0.1875, carried_n=2.4 / (math.sqrt(2304 / 18) / 8))
check('p2 cones: 5% cut-off on 16 df is 2.120', has(p[2]['explain'], '%.3f' % stats.t.ppf(0.975, 16)))
keys(p[3], 'p2 cones 4', 2.4 / (12 / math.sqrt(256)), no_root=6.4, same=1.6, carried=25.6)
p = I('problems-2', 'p-freight-summary')['parts']
keys(p[0], 'p2 freight 1', 0.2 / 0.8 * 40, no_df=0.25, by_n=0.25 * 42, n_1=0.25 * 41)
keys(p[1], 'p2 freight 2', math.sqrt(10), no_root=10, half=5, carried=math.sqrt(10.5), carried_df=0.5)
keys(p[2], 'p2 freight 3', 0.85 / 3.16, times=0.85 * 3.16, inverted=3.16 / 0.85, carried_f=0.085, carried=0.85 / 3.24)
keys(p[3], 'p2 freight 4', 0.85 - 2.021 * 0.269, normal=0.85 - 1.96 * 0.269, upper=0.85 + 2.021 * 0.269, no_crit=0.85 - 0.269, carried=0.85 - 2.021 * 0.085)
check('p2 freight: t(0.975, 40) = 2.021', has(p[3]['question'], '%.3f' % stats.t.ppf(0.975, 40)))
p = I('problems-2', 'p-raw-intercept')['parts']
keys(p[0], 'p2 raw 1', (0.45 - 0.4 * 0.25) / 100, raw=0.0045, beta=(0.45 - 0.6 * 0.25) / 100, sign=(0.45 + 0.1) / 100)
keys(p[1], 'p2 raw 2', 2.5 / 10 / 100, by_n=2.5 / 100 / 100, variance=2.5 ** 2 / 100 / 100)
keys(p[2], 'p2 raw 3', 0.35 / 0.25, raw=0.45 / 0.25, beta=0.30 / 0.25, carried_n=0.35 / 0.025, inverted=0.25 / 0.35)
keys(p[3], 'p2 raw 4', math.ceil(100 * (2 / 1.4) ** 2), raw=math.ceil(100 * (2 / 1.8) ** 2), linear=math.ceil(100 * 2 / 1.4), beta=math.ceil(100 * (2 / 1.2) ** 2), round_down=204, extra=105)
p = I('problems-2', 'p-grocer-beta')['parts']
keys(p[0], 'p2 grocer 1', math.sqrt(588 / 48) / 100, by_n=math.sqrt(588 / 50) / 100, n_1=math.sqrt(588 / 49) / 100, no_root=12.25 / 100)
keys(p[1], 'p2 grocer 2', 3.5 / math.sqrt(49 * 25), no_n=3.5 / 5, variance=3.5 / math.sqrt(49 * 5), no_root=12.25 / 1225)
keys(p[2], 'p2 grocer 3', (0.74 - 1) / 0.10, zero=7.4, sign=2.6, carried=-0.26 / 0.7, variance=-0.26 / 0.2236)
keys(p[3], 'p2 grocer 4', 0.74 + 2.011 * 0.10, normal=0.74 + 1.96 * 0.10, lower=0.74 - 2.011 * 0.10, carried=0.74 + 2.011 * 0.7)
check('p2 grocer: t(0.975, 48) = 2.011', has(p[3]['question'], '%.3f' % stats.t.ppf(0.975, 48)))

# =============================================================== LEVEL 3
# ---- l9
tb = S('l9-several-predictors', 0)['canvas']['params']['rows']
x1_ = np.array([float(r_[1]) for r_ in tb]); x2_ = np.array([float(r_[2]) for r_ in tb]); y9 = np.array([float(r_[3]) for r_ in tb])
X9 = np.column_stack([np.ones(6), x1_, x2_]); o9m = ols(X9, y9)
keys(S('l9-several-predictors', 0), 'l9 s0', y9[3] - y9[2], reversed=y9[2] - y9[3], level=y9[3], pair12=y9[1] - y9[0])
s1 = S('l9-several-predictors', 1)
check('l9 s1 two-slope fit is (2.2, 1.0, 3.0) with SSE 0.12; the centred plot uses ybar 11.7, 3.5 and 2', np.allclose(o9m['b'], [2.2, 1.0, 3.0]) and f2(o9m['sse']) == '0.12' and has(s1['feedback'], '0.12') and abs(y9.mean() - 11.7) < 1e-9 and s1['widget']['answer'] == {'b1': 1.0, 'b2': 3.0})
capx = re.search(r'fixed\((.*), 2\)\}\}', s1['canvas']['derive']['caption']).group(1)
check('l9 s1 caption expression is the SSE of the centred two-slope fit', all(abs(eval(capx, {'b1': b1, 'b2': b2, 'pow': pow}) - ((y9 - (11.7 + b1 * (x1_ - 3.5) + b2 * (x2_ - 2))) ** 2).sum()) < 1e-9 for b1 in (0, 1, 1.4) for b2 in (0, 3, 2.2)))
G = X9.T @ X9; rw = S('l9-several-predictors', 3)['widget']['rows']
check('l9 s3 X^T X entries 21, 12, 91, 34, 28 and X^T y = (70.2, 239.2, 144.4)', [rw[0][2]['answer'], rw[0][3]['answer'], rw[1][2]['answer'], rw[1][3]['answer'], rw[2][3]['answer']] == [G[0, 1], G[0, 2], G[1, 1], G[1, 2], G[2, 2]] and np.allclose(X9.T @ y9, [r_[0] for r_ in S('l9-several-predictors', 4)['canvas']['params']['matrices'][2]['rows']]))
tw = S('l9-several-predictors', 4)['widget']['tests']
o3d = ols(X9[:3], y9[:3])
check('l9 s4/s5 code tests and the three-day exact fit (0.8, 1.3, 3.3), SSE 0', np.allclose(eval(tw[0]['expect']), o9m['b']) and np.allclose(eval(tw[2]['expect']), o3d['b']) and o3d['sse'] < 1e-20 and np.allclose(eval(tw[1]['expect']), ols(np.column_stack([np.ones(4), [0, 1, 2, 3], [1, 0, 2, 1]]), np.array([0, 3, 3, 6.]))['b']) and np.allclose(eval(tw[4]['expect']), ols(np.column_stack([np.ones(5), [2, 4, 6, 8, 10], [1, 3, 2, 5, 4]]), np.array([5.0, 9.5, 11.0, 17.5, 18.0]))['b'], atol=1e-6))
s6 = S('l9-several-predictors', 6)
check('l9 s6 SST 5.62, R^2 0.9786, adjusted 0.9644', has(s6, f2(o9m['sst']), '%.4f' % o9m['r2'], '%.4f' % (1 - (1 - o9m['r2']) * 5 / 3)))
keys(s6, 'l9 s6', 1 - (1 - 0.9796) * 5 / 2, old_k=1 - 0.0204 * 5 / 3, plain=0.9796, over_n=1 - 0.0204 * 6 / 2)
okn = all(ols(np.column_stack([X9, rng.normal(size=6)]), y9)['r2'] >= o9m['r2'] - 1e-12 for _ in range(300))
check('l9 s6 a random extra column never raises SSE (300 draws)', okn)
o1p = ols(x1_, y9); dl = ols(x1_, x2_)['b'][1]
s7 = S('l9-several-predictors', 7)
check('l9 s7 slope on trades alone -0.37 = 1.0 + 3.0 * (-0.457); delta = -8/17.5', has(s7['prose'], f2(o1p['b'][1])) and has(s7['explain'], '%.3f' % dl) and abs(o1p['b'][1] - (1.0 + 3.0 * dl)) < 1e-12 and abs(dl - (-8 / 17.5)) < 1e-12)
ok = True
for _ in range(200):
    n_ = 12; a1 = rng.normal(size=n_); a2 = 0.6 * a1 + rng.normal(size=n_); yv = 1 + rng.normal() * a1 + rng.normal() * a2 + rng.normal(size=n_)
    full = ols(np.column_stack([np.ones(n_), a1, a2]), yv)
    ok &= abs(ols(a1, yv)['b'][1] - (full['b'][1] + full['b'][2] * ols(a1, a2)['b'][1])) < 1e-9
check('l9 s8 short slope = b1 + b2 * delta holds exactly in every sample (200 random samples)', ok)
keys(S('l9-several-predictors', 10), 'l9 s10', (0.01 + 1.08 - 0.21) / 100, no_value=0.0109, plus=0.0130, no_const=0.0087)
keys(Q('l9-several-predictors', 'q-slippage'), 'l9 q-slippage', 1.5 + 0.8 * 5 + 2.1 * 1.2, no_vol=5.5, no_const=6.52)
keys(Q('l9-several-predictors', 'q-adj'), 'l9 q-adj', 1 - 0.7 * 39 / 36, k_plus=1 - 0.7 * 40 / 36, plain=0.3)

# ---- l10
s0 = S('l10-collinearity', 0); rws = s0['canvas']['params']['rows']
check('l10 s0 sums 1.057 and 1.078, differences 1.727 and -2.042', has(s0, '%.3f' % (float(rws[0][1]) + float(rws[0][2])), '%.3f' % (float(rws[1][1]) + float(rws[1][2])), '%.3f' % (float(rws[0][1]) - float(rws[0][2])), '%.3f' % (float(rws[1][1]) - float(rws[1][2]))))
keys(S('l10-collinearity', 1), 'l10 s1', 1 / math.sqrt(1 - 0.95 ** 2), variance=1 / (1 - 0.95 ** 2), r=0.95)
check('l10 s1 ellipse level 0.0599 is the 95% chi-squared(2) point times sigma^2/n = 0.01', abs(stats.chi2.ppf(0.95, 2) * 0.01 - 0.0599) < 0.0001 and '0.0599' in txt(S('l10-collinearity', 1)['canvas']))
keys(S('l10-collinearity', 2), 'l10 s2', 1 / (1 - 0.95 ** 2), se=1 / math.sqrt(1 - 0.95 ** 2), no_square=1 / (1 - 0.95))
keys(S('l10-collinearity', 3), 'l10 s3', 1 / (1 - 0.99 ** 2), no_sq=1 / (1 - 0.99), det=1 - 0.99 ** 2)
ev = np.linalg.eigvalsh(np.array([[1, 0.95], [0.95, 1]]))
keys(S('l10-collinearity', 4), 'l10 s4', ev[1] / ev[0], vif=1 / (1 - 0.95 ** 2), inv=ev[0] / ev[1])
check('l10 s4 statsmodels Cond. No. is the square root of the eigenvalue ratio of X^T X, constant included (1.30 on the l7 data)', abs(res.condition_number - math.sqrt(np.linalg.eigvalsh(res.model.exog.T @ res.model.exog)[-1] / np.linalg.eigvalsh(res.model.exog.T @ res.model.exog)[0])) < 1e-9)
m5 = S('l10-collinearity', 5)['canvas']['params']['matrices']
Xc = np.array([[float(v) for v in r_] for r_ in m5[0]['rows']]); Gc = np.array([[float(v) for v in r_] for r_ in m5[1]['rows']])
check('l10 s5 X^T X of the copied column is as printed and singular (row 3 = 2 * row 2)', np.allclose(Xc.T @ Xc, Gc) and np.allclose(Gc[2], 2 * Gc[1]) and abs(np.linalg.det(Gc)) < 1e-12)
# MC: two predictors with correlation r, n = 100, true (0.5, 0.5), sigma 1
def collin(r_, reps):
    z = rng.normal(size=(100, 2)); z -= z.mean(0)
    q, _ = np.linalg.qr(z); a = q[:, 0] * 10; b = (r_ * q[:, 0] + math.sqrt(1 - r_ ** 2) * q[:, 1]) * 10    # each sum of squares 100, correlation r
    X = np.column_stack([np.ones(100), a, b]); H = np.linalg.solve(X.T @ X, X.T)
    Y = (0.5 * a + 0.5 * b)[None, :] + rng.normal(size=(reps, 100))
    Bh = Y @ H.T
    E_ = Y - Bh @ X.T; s2_ = (E_ ** 2).sum(1) / 97
    return Bh, s2_, X
B0, _, _ = collin(0.0, REP); B95, s295, X95 = collin(0.95, REP)
check('l10 MC: at r = 0.95 the sd of each slope is 3.2 times its r = 0 value (0.1), VIF 10.26', abs(B95[:, 1].std() / B0[:, 1].std() - 1 / math.sqrt(1 - 0.95 ** 2)) < 0.12 and abs(B0[:, 1].std() - 0.1) < 0.004, (B0[:, 1].std(), B95[:, 1].std()))
check('l10 MC: collinear slopes stay unbiased (means 0.5, 0.5), their sum is pinned (sd about 0.10) and they move oppositely', abs(B95[:, 1].mean() - 0.5) < 0.012 and abs(B95[:, 2].mean() - 0.5) < 0.012 and (B95[:, 1] + B95[:, 2]).std() < 0.12 and np.corrcoef(B95[:, 1], B95[:, 2])[0, 1] < -0.9, ((B95[:, 1] + B95[:, 2]).std(), np.corrcoef(B95[:, 1], B95[:, 2])[0, 1]))
ellipse = ((B95[:, 1] - 0.5) ** 2 + 2 * 0.95 * (B95[:, 1] - 0.5) * (B95[:, 2] - 0.5) + (B95[:, 2] - 0.5) ** 2 < 0.0599).mean()
check('l10 s1 MC: the plotted ellipse holds 95% of the fitted pairs at r = 0.95', abs(ellipse - 0.95) < 0.012, ellipse)
con = '\n'.join(S('l10-collinearity', 6)['canvas']['params']['lines'])
r2c = float(re.search(r'R-squared: ([\d.]+)', con).group(1)); Fc = float(re.search(r'F-statistic: ([\d.]+)', con).group(1)); pFc = float(re.search(r'Prob \(F\): ([\d.]+)', con).group(1))
okc = abs((r2c / 2) / ((1 - r2c) / 117) - Fc) < 0.05 and abs(stats.f.sf(Fc, 2, 117) - pFc) < 2e-6
for row in re.findall(r'^(const|mom6|mom12)\s+(-?[\d.]+)\s+([\d.]+)\s+(-?[\d.]+)\s+([\d.]+)', con, re.M):
    cf, se_, t_, p_ = map(float, row[1:])
    okc &= abs(abs(cf / t_) - se_) < 0.0006 and abs(2 * stats.t.sf(abs(t_), 117) - p_) < 0.0006
check('l10 s6 momentum summary is internally consistent (F from R^2, Prob (F), each t and p on 117 df)', okc)
t9 = S('l10-collinearity', 9)['canvas']['params']['rows']
okc = all(abs(float(r_[3]) - float(r_[2]) ** 2 / (float(r_[2]) ** 2 + 118)) < 0.0006 for r_ in (t9[0], t9[1], t9[3]))
d6 = (0.543 - 0.7245) / -0.1936; d12 = (0.505 + 0.1936) / 0.7245
check('l10 s9 single-signal rows agree with the joint fit: R^2 = t^2/(t^2 + 118), implied correlation 0.95, SE ratio 3.2', okc and abs(math.sqrt(d6 * d12) - 0.95) < 0.005 and abs(0.431 / (0.543 / 4.06) - math.sqrt(10.3)) < 0.05, (math.sqrt(d6 * d12), 0.431 / (0.543 / 4.06)))
tw = S('l10-collinearity', 10)['widget']['tests']
def vifs(cols):
    Xv = np.column_stack(cols).astype(float); out = []
    for j in range(Xv.shape[1]):
        o_ = ols(np.column_stack([np.ones(len(Xv)), np.delete(Xv, j, axis=1)]), Xv[:, j]); out.append(1 / (1 - o_['r2']))
    return out
ns = {}; exec(tw[0]['setup'], ns)
from statsmodels.stats.outliers_influence import variance_inflation_factor
Xs = sm.add_constant(np.column_stack([ns['mom6'], ns['mom12'], ns['size']]))
check('l10 s10 VIF tests recomputed and equal to statsmodels variance_inflation_factor (constant in the design)', np.allclose(eval(tw[0]['expect']), vifs([ns['mom6'], ns['mom12'], ns['size']]), atol=6e-5) and np.allclose(eval(tw[0]['expect']), [variance_inflation_factor(Xs, j) for j in (1, 2, 3)], atol=6e-5) and np.allclose(eval(tw[4]['expect']), vifs([ns['mom6'], ns['mom12']]), atol=6e-5) and np.allclose(eval(tw[2]['expect']), [1, 1]))
cap_ = eval(re.search(r'vifs\(\[(\[.*?\]), ', tw[3]['call']).group(1)); lg = eval(re.search(r'\], (\[.*?\])\]\)\]', tw[3]['call']).group(1))
check('l10 s10 test 4 pairs market cap with its natural log; VIF 4.7194', np.allclose(np.log(cap_), lg, atol=6e-5) and np.allclose(eval(tw[3]['expect']), vifs([cap_, lg]), atol=6e-5))
keys(Q('l10-collinearity', 'q-vif-r'), 'l10 q-vif-r', 1 / 0.6, vif=1 / 0.36, no_sq=1 / 0.2)
keys(Q('l10-collinearity', 'q-cond'), 'l10 q-cond', 1.9 / 0.1, vif=1 / (1 - 0.81), inv=0.1 / 1.9)

# ---- l11
s0 = S('l11-assumptions-fail', 0); P11 = pts(s0); o11 = ols(P11[:, 0], P11[:, 1]); ae = np.abs(o11['e'])
check('l11 s0 fit 1.86 + 0.539x; three largest misses are 9m, 12m, 11m (1.44, 1.10, 0.72); 5m 0.14, 6m 0.39, 10m 0.44', has(s0['prose'], f2(o11['b'][0]), '%.3f' % o11['b'][1]) and sorted(np.argsort(-ae)[:3]) == [8, 10, 11] and s0['widget']['answer'] == ['p8', 'p10', 'p11'] and has(s0, f2(ae[8]), f2(ae[10]), f2(ae[11]), f2(ae[4]), f2(ae[5]), f2(ae[9])), np.round(ae, 3))
L1 = pts(S('l11-assumptions-fail', 1)); series = np.r_[L1[:, 0], L1[-1, 1]]
dw = lambda e: float((np.diff(e) ** 2).sum() / (e ** 2).sum())
check('l11 s1 lag plot: 40 pairs from 41 days, least squares slope 0.72, Durbin-Watson 0.58', len(L1) == 40 and np.allclose(L1[1:, 0], L1[:-1, 1]) and f2(ols(L1[:, 0], L1[:, 1])['b'][1]) == '0.72' and f2(dw(series)) == '0.58' and has(S('l11-assumptions-fail', 1)['explain'], '0.58'), (ols(L1[:, 0], L1[:, 1])['b'][1], dw(series)))
# funnel simulation: n = 100, slope 1.2, x ~ N(0,1), noise sd 0.5(0.5 + |x|)
R2 = 2000 if QUICK else 10000
xf = rng.normal(size=(R2, 100)); yf = 1.2 * xf + 0.5 * (0.5 + np.abs(xf)) * rng.normal(size=(R2, 100))
xcf = xf - xf.mean(1, keepdims=True); sx = (xcf ** 2).sum(1); bf = (xcf * yf).sum(1) / sx
ef = yf - yf.mean(1, keepdims=True) - bf[:, None] * xcf
se_u = np.sqrt((ef ** 2).sum(1) / 98 / sx); se_h = np.sqrt((xcf ** 2 * ef ** 2).sum(1) / sx ** 2 * 100 / 98)
vals = S('l11-assumptions-fail', 2)['canvas']['state']['values']; capf = S('l11-assumptions-fail', 2)['canvas']['state']['caption']
cov_u = (np.abs(bf - 1.2) < 1.96 * se_u).mean(); cov_h = (np.abs(bf - 1.2) < 1.96 * se_h).mean()
check('l11 s2 MC funnel: slope unbiased (1.200), actual sd 0.109, usual SE 0.071, HC1 0.105; coverage 80% and 94%', abs(bf.mean() - 1.2) < 4 * bf.std() / math.sqrt(R2) and abs(bf.std() - vals['true']) < 0.005 and abs(se_u.mean() - vals['naive']) < 0.003 and abs(se_h.mean() - vals['hc']) < 0.004 and abs(cov_u - 0.80) < 0.025 and abs(cov_h - 0.94) < 0.02 and '80%' in capf and '94%' in capf, (bf.mean(), bf.std(), se_u.mean(), se_h.mean(), cov_u, cov_h))
check('l11 s2 usual SE 35% too small', has(S('l11-assumptions-fail', 2)['explain'], '%d%%' % round(100 * (1 - vals['naive'] / vals['true']))))
s3 = S('l11-assumptions-fail', 3); e8 = np.array(s3['canvas']['params']['series'][0]['values'])
keys(s3, 'l11 s3', dw(e8), inv=1 / dw(e8), two=2)
check('l11 s3 squared changes add to 0.55, squares to 1.56, rho about 0.82', has(s3, f2((np.diff(e8) ** 2).sum()), f2((e8 ** 2).sum()), f2(1 - dw(e8) / 2)))
# d ~ 2(1 - rho); d is blind to correlation at lag 2 only
ar = np.zeros(20000); z = rng.normal(size=20000)
for t in range(1, 20000):
    ar[t] = 0.6 * ar[t - 1] + z[t]
ar2 = np.zeros(20000)
for t in range(2, 20000):
    ar2[t] = 0.6 * ar2[t - 2] + z[t]
check('l11 s3 MC: d = 2(1 - rho) for AR(1) residuals (0.8 at rho 0.6); correlation at lag 2 only leaves d near 2', abs(dw(ar) - 0.8) < 0.05 and abs(dw(ar2) - 2) < 0.06 and abs(np.corrcoef(ar2[2:], ar2[:-2])[0, 1] - 0.6) < 0.03, (dw(ar), dw(ar2)))
w4 = S('l11-assumptions-fail', 4)['widget']; ns = {}; exec(w4['prelude'], ns)
sig, ret, mkt, stk = (np.array(ns[k]) for k in ('sig', 'ret', 'mkt', 'stk'))
def ses(xv, yv, lags=5):
    Xv = sm.add_constant(np.asarray(xv, float))
    return [sm.OLS(yv, Xv).fit().bse[1], sm.OLS(yv, Xv).fit(cov_type='HC1').bse[1], sm.OLS(yv, Xv).fit(cov_type='HAC', cov_kwds={'maxlags': lags}).bse[1]]
rs4 = sm.OLS(ret, sm.add_constant(sig)).fit()
check('l11 s4 code tests recomputed with statsmodels (usual, HC1, HAC 5 lags) on all four data sets', all(np.allclose(eval(w4['tests'][i]['expect']), ses(a, b), atol=6e-5) for i, (a, b) in enumerate([(sig, ret), (mkt, stk), (np.arange(1, 11.), np.array([1.1, 2.3, 2.8, 4.5, 4.9, 6.8, 6.6, 8.9, 8.7, 11.2])), (mkt[:60], stk[:60])])))
ex4 = S('l11-assumptions-fail', 4)
check('l11 s4 plotted residuals are the fit residuals, d = 0.38; t falls from 2.13 to 1.44', np.abs(np.array(ex4['canvas']['params']['series'][0]['values']) - rs4.resid).max() < 0.0051 and f2(durbin_watson(rs4.resid)) == '0.38' and has(ex4['explain'], f2(rs4.params[1] / ses(sig, ret)[0]), f2(rs4.params[1] / ses(sig, ret)[2])), (durbin_watson(rs4.resid), rs4.params[1] / ses(sig, ret)[0], rs4.params[1] / ses(sig, ret)[2]))
e5 = np.array(S('l11-assumptions-fail', 5)['canvas']['params']['series'][0]['values'])
check('l11 s5 monthly residuals: 60 months, d = 1.81', len(e5) == 60 and f2(dw(e5)) == '1.81', dw(e5))
con = '\n'.join(S('l11-assumptions-fail', 6)['canvas']['params']['lines'])
check('l11 s6 summary consistent: R^2 = t^2/(t^2 + 248); HAC SE 0.116 gives t 1.70 and p 0.09', abs(4.643 ** 2 / (4.643 ** 2 + 248) - 0.080) < 0.0006 and abs(0.1970 / 4.643 - 0.042) < 0.0006 and has(S('l11-assumptions-fail', 6)['hints'][2], f2(0.1970 / 0.116), f2(2 * stats.norm.sf(0.1970 / 0.116))) and f2(2 * stats.t.sf(0.1970 / 0.116, 248)) == '0.09')
# MC: AR(1) errors with a persistent predictor: slope unbiased, usual SE too small; independent months: HAC only adds noise
R3 = 400 if QUICK else 2000
def ar1(rho, shape):
    z_ = rng.normal(size=shape); out = np.zeros(shape); out[:, 0] = z_[:, 0] / math.sqrt(1 - rho ** 2)
    for t in range(1, shape[1]):
        out[:, t] = rho * out[:, t - 1] + z_[:, t]
    return out
xa = ar1(0.9, (R3, 250)); ea = ar1(0.9, (R3, 250)); ya = 0.2 * xa + ea
xca = xa - xa.mean(1, keepdims=True); ba = (xca * ya).sum(1) / (xca ** 2).sum(1)
ea_ = ya - ya.mean(1, keepdims=True) - ba[:, None] * xca; sea = np.sqrt((ea_ ** 2).sum(1) / 248 / (xca ** 2).sum(1))
check('l11 s6 MC: persistent errors and predictor (rho 0.9, n 250): slope unbiased, usual SE under half the true spread, |t| > 1.96 far above 5%', abs(ba.mean() - 0.2) < 0.02 and sea.mean() < 0.5 * ba.std() and (np.abs((ba - 0.2) / sea) > 1.96).mean() > 0.3, (ba.mean(), ba.std(), sea.mean(), (np.abs((ba - 0.2) / sea) > 1.96).mean()))
def nw_se(xc_, e_, L_):
    """Newey-West (Bartlett) slope SE for a one-predictor fit with intercept, no small-sample factor."""
    u = xc_ * e_; s_ = (u * u).sum(1)
    for j in range(1, L_ + 1):
        s_ = s_ + 2 * (1 - j / (L_ + 1)) * (u[:, j:] * u[:, :-j]).sum(1)
    return np.sqrt(np.maximum(s_, 1e-300)) / (xc_ ** 2).sum(1)
xi = rng.normal(size=(R3 * 5, 60)); yi = 0.6 * xi + rng.normal(size=(R3 * 5, 60))
xci = xi - xi.mean(1, keepdims=True); bi = (xci * yi).sum(1) / (xci ** 2).sum(1); ei = yi - yi.mean(1, keepdims=True) - bi[:, None] * xci
seu = np.sqrt((ei ** 2).sum(1) / 58 / (xci ** 2).sum(1)); sehac = nw_se(xci, ei, 5)
check('l11 s5 MC: with independent months (n 60) the usual SE is right and HAC (5 lags) is the noisier estimate of it', abs(seu.mean() / bi.std() - 1) < 0.05 and sehac.std() > 1.3 * seu.std(), (bi.std(), seu.mean(), seu.std(), sehac.mean(), sehac.std()))
check('l11 s4 hand Newey-West agrees with statsmodels HAC on the lesson data (0.1648)', abs(nw_se((sig - sig.mean())[None, :], rs4.resid[None, :], 5)[0] - ses(sig, ret)[2]) < 2e-4)
# fat tails, n = 2000: t test keeps its size
R4 = 1000 if QUICK else 4000
xt_ = rng.normal(size=(R4, 2000)); et_ = rng.standard_t(3, size=(R4, 2000)); xct = xt_ - xt_.mean(1, keepdims=True)
bt = (xct * et_).sum(1) / (xct ** 2).sum(1); rt = et_ - et_.mean(1, keepdims=True) - bt[:, None] * xct
tt = bt / np.sqrt((rt ** 2).sum(1) / 1998 / (xct ** 2).sum(1))
check('l11 s7 MC: fat-tailed (t3) independent errors, n = 2,000: the 5% t test rejects a true null about 5% of the time', abs((np.abs(tt) > 1.96).mean() - 0.05) < 0.02, (np.abs(tt) > 1.96).mean())
# overlapping returns
def overlap_sim(h, n, reps, hac_lags, slow=False, step=1):
    r_ = rng.normal(size=(reps, n + 2 * h + 5)); cs = np.cumsum(r_, 1)
    past = cs[:, h:h + n] - cs[:, :n]                    # sum of the h days up to and including day t
    fut = cs[:, 2 * h:2 * h + n] - cs[:, h:h + n]         # sum of the next h days
    if slow:
        past = ar1(0.995, (reps, n))
    past, fut = past[:, ::step], fut[:, ::step]; n = past.shape[1]
    xc_ = past - past.mean(1, keepdims=True); b_ = (xc_ * fut).sum(1) / (xc_ ** 2).sum(1)
    e_ = fut - fut.mean(1, keepdims=True) - b_[:, None] * xc_
    t_naive = b_ / np.sqrt((e_ ** 2).sum(1) / (n - 2) / (xc_ ** 2).sum(1))
    t_hac = b_ / nw_se(xc_, e_, hac_lags)
    return t_naive, t_hac
fac = lambda h: math.sqrt(1 + 2 * sum((1 - j / h) ** 2 for j in range(1, h)))
tn, th = overlap_sim(20, 1000, R3, 40)
s9 = S('l11-assumptions-fail', 9); v9 = s9['canvas']['state']['values']
check('l11 s9 MC overlapping 20-day returns, 1,000 days, no effect: naive t has sd 3.63 (formula 3.65), exceeds 1.96 about 60% of the time, HAC 40 lags about 12%', abs(tn.std() - 3.63) < 0.35 and abs(fac(20) - 3.63) < 0.05 and abs((np.abs(tn) > 1.96).mean() - v9['naive']) < 0.06 and abs((np.abs(th) > 1.96).mean() - v9['hac']) < 0.05 and has(s9['prose'], '3.63'), (tn.std(), fac(20), (np.abs(tn) > 1.96).mean(), (np.abs(th) > 1.96).mean()))
keys(s9, 'l11 s9', 4.0 / 3.63, same=4.0, sqrt20=4 / math.sqrt(20), times=4 * 3.63)
tn1, _ = overlap_sim(20, 1000, R3 * 3, 1, step=20)
check('l11 s9 MC: sampling every 20th day removes the overlap: the naive t is back to sd near 1 and rejects about 5%', abs(tn1.std() - 1.02) < 0.08 and abs((np.abs(tn1) > stats.t.ppf(0.975, 48)).mean() - 0.05) < 0.025, (tn1.std(), (np.abs(tn1) > stats.t.ppf(0.975, 48)).mean()))
keys(Q('l11-assumptions-fail', 'q-dw'), 'l11 q-dw', 2.2 / 2.0, inv=2.0 / 2.2)
check('l11 q-dw rho about 0.45', has(Q('l11-assumptions-fail', 'q-dw')['explain'], f2(1 - 1.1 / 2)))

# ---- l12
w2 = S('l12-matching-statsmodels', 2)['widget']; ns = {}; exec(w2['tests'][0]['setup'], ns)
m12, v12, y12 = (np.array(ns[k]) for k in ('mkt', 'value', 'y'))
r12 = sm.OLS(y12, sm.add_constant(np.column_stack([m12, v12]))).fit()
con = '\n'.join(S('l12-matching-statsmodels', 0)['canvas']['params']['lines'])
want = ['%.3f' % r12.rsquared, '%.3f' % r12.rsquared_adj, '%.2f' % r12.fvalue, '%.6f' % r12.f_pvalue] + ['%.4f' % v for v in r12.params] + ['%.3f' % v for v in r12.bse] + ['%.3f' % v for v in r12.tvalues] + ['%.3f' % v for v in r12.pvalues]
miss = [v for v in want if v not in con]
s0 = S('l12-matching-statsmodels', 0)
check('l12 s0 the printed summary is what statsmodels gives on the 15 months (16 figures); SSE 51.467, scale 4.2889', not miss and has(s0['prose'], '%.3f' % r12.ssr, '%.4f' % r12.scale), miss)
keys(s0, 'l12 s0', r12.df_resid, n=15, n1=14)
check('l12 s0 dividing by 15 gives 3.431, by 14 gives 3.676', has(s0['feedback'], '%.3f' % (r12.ssr / 15), '%.3f' % (r12.ssr / 14)))
rw = S('l12-matching-statsmodels', 1)['widget']['rows']
check('l12 s1 degrees of freedom table', [[r_[3]['answer'], r_[4]['answer']] for r_ in rw] == [[2, 12], [3, 56], [1, 248]])
check('l12 s2 code tests recomputed; n and n - 1 divisors give 3.4312 and 3.6762; SE 11% too small', np.allclose(eval(w2['tests'][0]['expect']), [*r12.params, r12.scale], atol=6e-5) and has(S('l12-matching-statsmodels', 2)['feedback']['byKey']['test-1'], '%.4f' % (r12.ssr / 15), '%.4f' % (r12.ssr / 14)) and round(100 * (1 - math.sqrt(12 / 15))) == 11)
inv12 = np.linalg.inv(r12.model.exog.T @ r12.model.exog); mv = S('l12-matching-statsmodels', 3)['canvas']['params']['matrices'][0]['rows']
check('l12 s3 printed (X^T X)^-1 is the inverse to 5 places', np.allclose([[float(v.replace('−', '-')) for v in r_] for r_ in mv], inv12, atol=6e-6))
keys(S('l12-matching-statsmodels', 3), 'l12 s3', r12.bse[2], no_sqrt=4.2889 * 0.03435, n_div=math.sqrt(51.467 / 15 * 0.03435), no_s2=math.sqrt(0.03435))
check('l12 s3 other standard errors 0.6059 and 0.1830', has(S('l12-matching-statsmodels', 3)['explain'], '%.4f' % r12.bse[0], '%.4f' % r12.bse[1]))
keys(S('l12-matching-statsmodels', 4), 'l12 s4', 2 * stats.t.sf(2.069, 12), normal=2 * stats.norm.sf(2.069), one=stats.t.sf(2.069, 12), one_normal=stats.norm.sf(2.069))
t5 = S('l12-matching-statsmodels', 5)['canvas']['params']['rows']
check('l12 s5 sums of squares 143.962, 51.467, 195.429', [t5[0][1], t5[1][1], t5[2][1]] == ['%.3f' % r12.ess, '%.3f' % r12.ssr, '%.3f' % r12.centered_tss])
keys(S('l12-matching-statsmodels', 5), 'l12 s5', r12.fvalue, no_k=143.962 / (51.467 / 12), swap=(51.467 / 12) / (143.962 / 2), raw=143.962 / 51.467)
check('l12 s5 p of F is 0.000334', has(S('l12-matching-statsmodels', 5)['explain'], '%.6f' % stats.f.sf(r12.fvalue, 2, 12)))
r1 = sm.OLS(y12, sm.add_constant(m12)).fit(); t6 = S('l12-matching-statsmodels', 6)['canvas']['params']['rows']
check('l12 s6 market-only table is what statsmodels gives', t6[0][1:] == ['%.4f' % r1.params[0], '%.3f' % r1.bse[0], '%.3f' % r1.tvalues[0], '%.3f' % r1.pvalues[0]] and t6[1][1:] == ['%.4f' % r1.params[1], '%.3f' % r1.bse[1], '%.3f' % r1.tvalues[1], '%.6f' % r1.pvalues[1]], (r1.params, r1.bse, r1.tvalues, r1.pvalues))
keys(S('l12-matching-statsmodels', 6), 'l12 s6', r1.fvalue, t=4.836, old=16.78, twice=2 * 4.836)
u = rng.standard_t(9, size=400000)
check('l12 s7 MC: the square of a t(9) variable has the F(1, 9) distribution (95th percentile)', abs(np.quantile(u ** 2, 0.95) - stats.f.ppf(0.95, 1, 9)) < 0.1)
w9 = S('l12-matching-statsmodels', 9)['widget']['tests']
exp9 = [r12.params, r12.scale, r12.bse, r12.tvalues, r12.pvalues, r12.rsquared, r12.rsquared_adj, r12.fvalue, r12.f_pvalue]
check('l12 s9 code tests 1 to 9 are statsmodels attributes of the 15-month fit', all(np.allclose(eval(w9[i]['expect']), exp9[i], atol=6e-5) for i in range(9)))
rn = sm.OLS(np.array([5.1, 5.9, 4.2, 4.8, 3.1, 3.9, 2.6, 2.4]), sm.add_constant(np.arange(1, 9.))).fit()
check('l12 s9 test 14 has a negative slope (the no-abs mistake shows only there)', rn.tvalues[1] < 0 and np.allclose(eval(w9[13]['expect']), rn.pvalues, atol=6e-5) and all(v > 0 for v in r12.tvalues))
s10 = S('l12-matching-statsmodels', 10)
check('l12 s10 vendor: t11 gives 0.0101, the normal gives 0.0019, about five times', has(s10, '%.4f' % (2 * stats.t.sf(3.10, 11)), '%.4f' % (2 * stats.norm.sf(3.10))) and round(stats.t.sf(3.10, 11) / stats.norm.sf(3.10)) == 5)
keys(Q('l12-matching-statsmodels', 'q-s2'), 'l12 q-s2', 10 / 20, n=10 / 24, n1=10 / 23, nk=10 / 21)
keys(Q('l12-matching-statsmodels', 'q-f-r2'), 'l12 q-f-r2', (0.25 / 3) / (0.75 / 40), no_df=0.25 / 0.75, n1=(0.25 / 3) / (0.75 / 43))
check('l12 q-f-r2 F = 4.444 on 3 and 40 df is significant at 1%', stats.f.sf((0.25 / 3) / (0.75 / 40), 3, 40) < 0.01)
keys(Q('l12-matching-statsmodels', 'q-ft'), 'l12 q-ft', 9, neg=-9, t=-3)
check('l12 q-tails 0.0637 against 0.0278', has(Q('l12-matching-statsmodels', 'q-tails')['explain'], '%.4f' % (2 * stats.t.sf(2.2, 7)), '%.4f' % (2 * stats.norm.sf(2.2))))

# ---- review 3
keys(I('review-3', 'r-ovb'), 'rv3 ovb', 0.5 + 2 * -0.3, true=0.5, plus=0.5 + 0.6, sign=0.1)
keys(I('review-3', 'r-vif'), 'rv3 vif', 2, vif=4, r=1 / 0.75)
keys(I('review-3', 'r-t'), 'rv3 t', 0.9 / math.sqrt(2.5 * 0.04), no_sqrt=0.9 / 0.1, no_s2=0.9 / 0.2)
check('rv3 adj: 0.356 against 0.311', has(I('review-3', 'r-adj')['widget']['options'][0], '%.3f' % (1 - 0.6 * 29 / 27), '%.3f' % (1 - 0.57 * 29 / 24)))
keys(I('review-3', 'r-f'), 'rv3 f', (12 / 4) / (35 / 35), raw=12 / 35, n=3 / (35 / 40), swap=1 / 3)
check('rv3 f: p = 0.031 on 4 and 35 df', has(I('review-3', 'r-f')['feedback'], '%.3f' % stats.f.sf(3.0, 4, 35)))
Dm = np.zeros((9, 3)); Dm[np.arange(9), np.arange(9) % 3] = 1
check('rv3 dummies: intercept plus one column per sector is rank deficient', np.linalg.matrix_rank(np.column_stack([np.ones(9), Dm])) == 3)

# ---- homework 3
keys(I('homework-3', 'h-ovb'), 'hw3 ovb', 0.8 + 1.5 * 0.4, true=0.8, prod=0.6)
xs1 = rng.normal(size=(REP // 4, 60)); xs2 = 0.4 * xs1 + rng.normal(size=xs1.shape); yv = 0.8 * xs1 + 1.5 * xs2 + rng.normal(size=xs1.shape)
xc_ = xs1 - xs1.mean(1, keepdims=True); bshort = (xc_ * yv).sum(1) / (xc_ ** 2).sum(1)
check('hw3 ovb MC: the short regression averages 0.8 + 1.5 * 0.4 = 1.4', abs(bshort.mean() - 1.4) < 0.01, bshort.mean())
keys(I('homework-3', 'h-vif-n'), 'hw3 vif n', 120 * 6.25, sqrt=120 * 2.5, plus=126)
th3 = I('homework-3', 'h-hc1-code')['widget']['tests']
def hc1(cols, yv_):
    Xv = np.column_stack([np.ones(len(yv_))] + list(cols)); br = np.linalg.inv(Xv.T @ Xv); e_ = yv_ - Xv @ (br @ Xv.T @ yv_)
    return np.sqrt(np.diag(br @ ((Xv * e_[:, None] ** 2).T @ Xv) @ br * len(yv_) / (len(yv_) - Xv.shape[1])))
check('hw3 hc1 code: tests recomputed and equal to statsmodels HC1 (15 months and the l11 funnel orders)', np.allclose(eval(th3[0]['expect']), hc1([m12, v12], y12), atol=6e-5) and np.allclose(eval(th3[0]['expect']), sm.OLS(y12, r12.model.exog).fit(cov_type='HC1').bse, atol=6e-5) and np.allclose(eval(th3[1]['expect']), hc1([P11[:, 0]], P11[:, 1]), atol=6e-5))
ho = I('homework-3', 'h-overlap10')
keys(ho, 'hw3 overlap10', 3.2 / fac(10), sqrt10=3.2 / math.sqrt(10), nosqrt=3.2 / fac(10) ** 2)
tn10, _ = overlap_sim(10, 1000, R3, 20)
check('hw3 overlap10 MC: naive t for overlapping 10-day returns has sd near the formula 2.588', abs(tn10.std() - fac(10)) < 0.25 and has(ho['widget']['accept'], '%.3f' % fac(10)), (tn10.std(), fac(10)))
keys(I('homework-3', 'h-s2-trap'), 'hw3 s2 trap', math.sqrt(16 / 20), var=16 / 20, n1=math.sqrt(17 / 20))
check('hw3 s2 trap: every t 12% too large', has(I('homework-3', 'h-s2-trap')['feedback']['correct'], '%d%%' % round(100 * (1 / math.sqrt(16 / 20) - 1))))
check('hw3 collinear reading: VIF 5.3, SE factor 2.3', has(I('homework-3', 'h-collinear-reading')['explain'], '%.1f' % (1 / (1 - 0.81)), '%.1f' % math.sqrt(1 / (1 - 0.81))))
mdl = I('homework-3', 'h-report')['model']
f21 = fac(21); slow21 = math.sqrt(1 + 2 * sum(1 - j / 21 for j in range(1, 21)))
check('hw3 report model: VIF 16.9, SE factor 4.1, rho 0.955, overlap factor 3.7, slow-signal factor sqrt(21) = 4.6, F 41 deflates to about 3 or about 2, 47 observations', has(mdl, '%.1f' % (1 / (1 - 0.97 ** 2)), '%.1f' % math.sqrt(1 / (1 - 0.97 ** 2)), '%.3f' % (1 - 0.09 / 2), '%.1f' % f21, '%.1f' % slow21, '47') and abs(slow21 ** 2 - 21) < 1e-9 and round(41 / 3.7 ** 2) == 3 and round(41 / 21) == 2 and 1000 // 21 == 47)
tslow, _ = overlap_sim(21, 1000, R3, 1, slow=True)
check('hw3 report MC: with a slow signal (AR 0.995) and 21-day forward returns the naive t is spread 4 to 5 times too wide, nearer sqrt(21) than 3.7', 4.0 < tslow.std() < 5.4, tslow.std())

# ---- problems 3
p = I('problems-3', 'p-power-price')['parts']
keys(p[0], 'p3 power 1', (1.74 - 1.5) / 0.8, no_divide=0.24, sign=-0.3, times=0.24 * 0.8)
keys(p[1], 'p3 power 2', 0.30 * 10 / 5, inverted=0.30 * 5 / 10, same=0.3, carried=0.24 * 10 / 5)
keys(p[2], 'p3 power 3', 1 / (1 - 0.36), no_square=1 / 0.4, root=1.25, r2=0.36, carried=1 / (1 - 0.48 ** 2))
keys(p[3], 'p3 power 4', 0.05 / 1.25, by_vif=0.05 / 1.5625, times=0.05 * 1.25, times_vif=0.05 * 1.5625, carried=0.05 / math.sqrt(1 / (1 - 0.48 ** 2)))
p = I('problems-3', 'p-solar-output')['parts']
b12 = np.linalg.solve([[40, 24], [24, 30]], [88, 45]); ess = b12 @ [88, 45]
keys(p[0], 'p3 solar 1', b12[0], simple=88 / 40, cramer_sign=(30 * 88 + 24 * 45) / 624, swapped=b12[1])
keys(p[1], 'p3 solar 2', b12[1], simple=45 / 30, sign=(45 + 60) / 30, carried=(45 - 24 * 2.2) / 30, no_sign=0.5)
keys(p[2], 'p3 solar 3', 250 - ess, sign=250 - (220 + 22.5), ess=ess, carried=250 - (2.2 * 88 - 0.26 * 45))
keys(p[3], 'p3 solar 4', (250 - ess) / 21, by_n=52.5 / 24, n_2=52.5 / 22, n_1=52.5 / 23, carried=68.1 / 21)
keys(p[4], 'p3 solar 5', 1 - 2.5 / (250 / 23), plain=ess / 250, n=1 - 2.5 / (250 / 24), carried=1 - 2.1875 / (250 / 23), carried_n2=1 - 2.3864 / (250 / 23))
check('p3 solar: the sums of squares are a possible data set (positive definite, ESS below Syy)', 40 * 30 > 24 ** 2 and ess < 250)
p = I('problems-3', 'p-overlap-signal')['parts']
keys(p[0], 'p3 overlap 1', 3 / 100, by_n=math.sqrt(4500 / 503) / 100, no_root=9 / 100)
keys(p[1], 'p3 overlap 2', math.sqrt(9 * 0.0004), no_root_c=3 * 0.0004, s2c=9 * 0.0004, carried=9 * 0.02)
keys(p[2], 'p3 overlap 3', 0.21 / 0.06, carried=0.21 / 0.18, no_root=0.21 / 0.0036, inverted=0.06 / 0.21)
keys(p[3], 'p3 overlap 4', 3.5 / fac(5), no_root=3.5 / fac(5) ** 2, no_two=3.5 / math.sqrt(1 + 1.2), times=3.5 * fac(5), carried=(0.21 / 0.18) / fac(5), root_h=3.5 / math.sqrt(5))
R5 = 1500 if QUICK else 6000
# 5-day forward return on a 5-day rolling average signal, 503 days, no effect: naive and HAC rejection rates
tn5, th5 = overlap_sim(5, 503, R5, 5); _, th10 = overlap_sim(5, 503, R5, 10)
rej5, rej10 = (np.abs(th5) > 1.96).mean(), (np.abs(th10) > 1.96).mean()
check('p3 overlap MC: naive t sd near 1.844 for h = 5', abs(tn5.std() - fac(5)) < 0.12, (tn5.std(), fac(5)))
check('p3 overlap MC: HAC errors (5 or 10 lags) still reject a true zero about one time in ten (between 7% and 13%)', 0.07 <= rej5 <= 0.13 and 0.07 <= rej10 <= 0.13, (rej5, rej10))
p = I('problems-3', 'p-bond-fund-weeks')['parts']
e7 = np.array([0.20, 0.30, 0.25, 0.10, -0.10, -0.20, -0.25]); pred = 0.05 - 0.08 * 10 - 0.03 * -5; e8v = np.r_[e7, -0.90 - pred]
keys(p[0], 'p3 bond 1', pred / 100, spread_sign=(0.05 - 0.8 - 0.15) / 100, no_intercept=(-0.8 + 0.15) / 100, all_signs=(0.05 + 0.8 - 0.15) / 100, no_sign=0.006)
keys(p[1], 'p3 bond 2', (-0.90 - pred) / 100, flipped=0.003, carried=0, no_intercept=(-0.90 + 0.65) / 100)
check('p3 bond: eight residuals add to 0; seven squares add to 0.315 and six squared changes to 0.0875', abs(e8v.sum()) < 1e-12 and abs((e7 ** 2).sum() - 0.315) < 1e-12 and abs((np.diff(e7) ** 2).sum() - 0.0875) < 1e-12)
keys(p[2], 'p3 bond 3', dw(e8v), no_week_8=dw(e7), flipped=dw(np.r_[e7, 0.30]), fitted=dw(np.r_[e7, -0.60]), inverted=1 / dw(e8v))
keys(p[3], 'p3 bond 4', 1 - dw(e8v) / 2, half=dw(e8v) / 2, no_two=1 - dw(e8v), carried=1 - dw(e7) / 2, carried_flip=1 - dw(np.r_[e7, 0.30]) / 2)
check('p3 bond: lag-1 correlation worked directly is 0.73', has(p[3]['explain'], f2((e8v[1:] * e8v[:-1]).sum() / (e8v ** 2).sum())))

# ---- late additions (after the blind read of every screen)
s1 = S('l8-alpha-and-beta', 1); add = 36 * 0.85 ** 2
m = re.search(r'adds only (\d+)', s1['explain']['text'])
check('l8 s1 explain: the amount a shift of 0.85 adds is 36 * 0.85^2 at its printed precision (the caption shows it to 1 place)', m and int(m.group(1)) == round(add), (m.group(1), add))
m2 = re.findall(r'about (8\d\d)', txt(s1))
check('l8 s1 hints and why lines: the corner at alpha = 1.1 is 850 plus that amount', m2 and all(int(v) == round(850 + add) for v in m2), (m2, 850 + add))
e7_ = np.array([0.5, -0.5, -0.5, 0.5])
check('l5 s7 sd slip: 0.5 is the divisor-n spread sqrt(SSE/n) of the residuals (the n - 1 standard deviation is 0.577)', abs(e7_.std() - 0.5) < 1e-12 and abs(e7_.std(ddof=1) - 0.5774) < 1e-4)
okx = True
for _ in range(100):
    Xq = np.column_stack([np.ones(5), rng.normal(size=(5, 4))]); yq = rng.standard_cauchy(size=5)
    okx &= np.abs(yq - Xq @ np.linalg.solve(Xq, yq)).max() < 1e-6 * (1 + np.abs(yq).max())
Xd = np.column_stack([np.ones(5), rng.normal(size=(5, 4))]); Xd[1] = Xd[0]; yd = np.array([1., 2, 0, 0, 0])
ed = yd - Xd @ np.linalg.lstsq(Xd, yd, rcond=None)[0]
check('l9 q-exact: five coefficients fit five points exactly when X is invertible (100 draws); with two identical rows and different returns they do not', okx and (ed ** 2).sum() > 0.4)
cap = np.exp(rng.normal(0, 1.5, size=(2000, 300))); lc = np.log(cap)
rr_ = np.array([np.corrcoef(cap[i], lc[i])[0, 1] for i in range(2000)]); vif_ = 1 / (1 - rr_ ** 2)
check('l10 q-size-mcap MC: market cap and its log rank identically, yet for lognormal caps (sigma 1.5) their VIF is typically under 3, so identical ranks do not make VIFs near 9', np.median(vif_) < 3 and all((np.argsort(cap[0]) == np.argsort(lc[0]))), np.median(vif_))

# ---- fix-pass read of the round 2 fix (strings changed between 35305c0 and e7ebe63), added after the blind commit
ex = I('homework-2', 'h-factor-f')['explain']['text']; m = re.search(r'= ([\d.]+)/([\d.]+) = ([\d.]+)\$, against', ex)
check('fix read: homework 2 factor F quotient as printed gives the printed 253.4', m and '%.1f' % (float(m.group(1)) / float(m.group(2))) == m.group(3) and abs(float(m.group(1)) - 0.9314 / 3) < 6e-6, m.groups())
ex = Q('l12-matching-statsmodels', 'q-f-r2')['explain']['text']; m = re.search(r'frac\{([\d.]+)\}\{([\d.]+)\} = ([\d.]+)', ex.split('= \\frac')[-1] if False else ex[ex.index('0.75/40'):])
check('fix read: l12 quiz quotient as printed gives the printed 4.444', m and '%.3f' % (float(m.group(1)) / float(m.group(2))) == m.group(3), m.groups())
wy = S('l5-how-sure', 2)['widget']['options'][0]['why']
check('fix read: l5 s2 tiny option: 0.011 is the key over ten and 0.5 +- 3 * 0.011 is 0.47 to 0.53', has(wy, f2(0.5 - 3 * 0.011), f2(0.5 + 3 * 0.011)) and abs(0.11 / 10 - 0.011) < 1e-12)
ex = S('l7-summary-table', 1)['explain']['text']; m = re.search(r'\$t = ([\d.]+) / ([\d.]+) = ([\d.]+)\$', ex); m2 = re.search(r'\$([\d.]+) \\pm ([\d.]+) \\times ([\d.]+)\$, from (\d+\.\d+) to (\d+\.\d+)', ex)
check('fix read: l7 s1 shown arithmetic holds as printed (t and both interval ends)', m and m2 and '%.3f' % (float(m.group(1)) / float(m.group(2))) == m.group(3) and '%.3f' % (float(m2.group(1)) - float(m2.group(2)) * float(m2.group(3))) == m2.group(4) and '%.3f' % (float(m2.group(1)) + float(m2.group(2)) * float(m2.group(3))) == m2.group(5))
xh_ = rng.normal(size=(R2, 100)); yh_ = 1.2 * xh_ + rng.normal(size=(R2, 100)); xch = xh_ - xh_.mean(1, keepdims=True); sxh = (xch ** 2).sum(1)
bh_ = (xch * yh_).sum(1) / sxh; eh_ = yh_ - yh_.mean(1, keepdims=True) - bh_[:, None] * xch
v_us, v_hc = (eh_ ** 2).sum(1) / 98 / sxh, (xch ** 2 * eh_ ** 2).sum(1) / sxh ** 2
check('fix read: l11 formula note MC: with constant variance the sandwich and s^2 (X^T X)^-1 estimate the same matrix (mean slope variances within 5%, both near the true 0.0101), yet differ sample by sample', abs(v_hc.mean() / v_us.mean() - 1) < 0.05 and abs(v_us.mean() - bh_.var()) < 0.001 and np.abs(v_hc / v_us - 1).mean() > 0.05 and has(D['l11-assumptions-fail']['summary']['formula']['note'], 'estimates the same matrix'), (v_us.mean(), v_hc.mean(), bh_.var()))
el = json.load(open(os.path.join(C, '..', 'elimination', 'course.json'), encoding='utf-8')); sq = open(os.path.join(C, '..', 'elimination', 'l11-squashed.json'), encoding='utf-8').read()
check('fix read: l10 s4 pointer resolves: Elimination and Rank has "Zero determinant, squashed space" and it uses the condition number', el['name'] == 'Elimination and Rank' and el['lessonNames'].get('l11-squashed') == 'Zero determinant, squashed space' and 'condition number' in sq and has(S('l10-collinearity', 4)['prose'], 'Zero determinant, squashed space', 'Elimination and Rank'))
cj = json.load(open(os.path.join(C, 'course.json'), encoding='utf-8'))
check('fix read: l3 quiz pointer: the standard error lesson (l5) opens level 2', cj['levels'][1]['lessons'][0] == 'l5-how-sure' and has(Q('l3-how-much-explained', 'q-luck')['explain'], 'level 2'))
p5 = I('problems-1', 'p-stopping-distances')['parts'][4]
check('fix read: problems 1 stopping part 5 calls plus, minus, plus a U (l4 s0 keeps arch for minus, plus, minus)', list(np.sign(od['e'])) == [1, -1, -1, -1, 1] and 'arch' not in txt(p5) and txt(p5).count(' U') >= 4 and 'Negative at both ends' in txt(S('l4-reading-residuals', 0)['widget']['options'][0]))
check('fix read: l8 s6 skill line reads the two-sided tail as two-sided', has(S('l8-alpha-and-beta', 6)['feedback']['byKey']['skill'], 'above or below', 'three times in four') and abs(2 * stats.t.sf(0.30, 34) - 0.766) < 0.001)
check('fix read: homework 3 rubric band 3 to 5 holds both factors (3.7 and 4.6)', has(I('homework-3', 'h-report')['rubric'][3], '3 to 5') and 3 < f21 < 5 and 3 < slow21 < 5)
check('fix read: l9 summary note allows the inverse for standard errors, as l12 s9 and homework 2 and 3 use it', has(D['l9-several-predictors']['summary']['formula']['note'], 'only when you need its entries') and 'np.linalg.inv' in S('l12-matching-statsmodels', 9)['widget']['solution'])

print('\n%d checks, %d failed' % (n_checks, len(fails)))
for f in fails:
    print('  FAILED: ' + f)
sys.exit(1 if fails else 0)
