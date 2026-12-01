#!/usr/bin/env python3
"""Concept audit, Statistical Learning (topic 2.1), levels 1 to 3, round 1.

Recomputes every graded numeric key and every `wrong[]` slip from the mistake its feedback line names,
re-runs every code widget's solution and starter natively (NumPy 2, scikit-learn 1.6.1), rebuilds the canvas
figures from the seeded generators in the widgets' own preludes, and runs a Monte Carlo for each empirical
claim (bias and variance, penalty paths, selection effects, classification metrics, calibration, hit rates).

Every check reads its text, key or slip from the JSON at run time. Exit 0 on correct content; a check that
fails because the content is wrong stays failing and is a finding in docs/reviews/audit-stat-learning-1-3.md
(the finding number is in the check name, as F<n>).

Run from the repository root with the audit venv:  python docs/reports/stat-learning-L1-3-concepts.py [-v]
"""
import json, math, os, re, sys, warnings, itertools
import numpy as np
warnings.filterwarnings('ignore')
from sklearn.linear_model import LinearRegression, Ridge, Lasso, LogisticRegression
from sklearn.neighbors import KNeighborsRegressor, KNeighborsClassifier
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.tree import DecisionTreeRegressor
from sklearn.isotonic import IsotonicRegression
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_curve, roc_auc_score, log_loss as sk_log_loss, brier_score_loss

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'stat-learning')
VERBOSE = '-v' in sys.argv
_J = {}
def L(name):
    if name not in _J: _J[name] = json.load(open(os.path.join(ROOT, name + '.json'), encoding='utf-8'))
    return _J[name]
RES = []
def check(name, ok, detail=''):
    RES.append((name, bool(ok), detail))
    if VERBOSE or not ok: print(('ok   ' if ok else 'FAIL ') + name + ('  :: ' + str(detail) if detail and not ok else ''))
def H(f, lst, i, part=None):
    h = L(f)[lst][i]
    return h if part is None else h['parts'][part]
def tolv(t, ref):
    if isinstance(t, (int, float)): return float(t)
    t = t or {}
    return max(float(t.get('abs', 0)), float(t.get('rel', 0)) * abs(ref))
def near(a, b, tol): return abs(float(a) - float(b)) <= tol + 1e-9 * max(1.0, abs(float(b)))
def numw(tag, h, ans, slips=None):
    """graded key, then each slip recomputed from the mistake its feedback line names"""
    w = h['widget']; a = w['answer']; ta = tolv(w.get('tol'), a)
    check(tag + '.key', near(ans, a, ta), f'key {a} tol {ta} recomputed {ans}')
    slips = slips or {}
    for s in w.get('wrong', []) or []:
        if 'value' not in s: continue
        if s['id'] not in slips: check(f"{tag}.slip.{s['id']}", False, 'slip not recomputed by the script'); continue
        v = slips[s['id']]; ts = tolv(s.get('tol'), s['value'])
        check(f"{tag}.slip.{s['id']}", near(v, s['value'], max(ts, 1e-12)), f"slip {s['value']} tol {ts} recomputed {v}")
        check(f"{tag}.slip.{s['id']}.not-accepted", abs(s['value'] - a) > ta, f"slip {s['value']} lies inside the key's band {a} ± {ta}")
    for k in (h.get('feedback', {}).get('byKey') or {}):
        if w.get('kind') == 'numeric' and k not in [s['id'] for s in w.get('wrong', [])] and k not in ('percent-sign', 'decimal'):
            check(f'{tag}.byKey.{k}.has-slip', False, 'feedback key with no slip')
def tabw(tag, h, vals):
    cells = [c for r in h['widget']['rows'] for c in r if isinstance(c, dict) and c.get('edit')]
    check(tag + '.cells', len(cells) == len(vals), f'{len(cells)} editable cells, {len(vals)} recomputed')
    for k, (c, v) in enumerate(zip(cells, vals)):
        if isinstance(v, str): check(f'{tag}.cell{k}', c['answer'] == v, f"{c['answer']} vs {v}")
        else: check(f'{tag}.cell{k}', near(v, c['answer'], tolv(c.get('tol'), c['answer'])), f"cell {c['answer']} recomputed {v}")
def key_id(h):
    return [o['id'] for o in h['widget']['options'] if o.get('correct')]
def choice(tag, h, ids):
    check(tag + '.key', key_id(h) == list(ids), f'keyed {key_id(h)} expected {ids}')
def txt(h, *path):
    for p in path: h = h[p]
    return h
sig = lambda z: 1 / (1 + math.exp(-z))
def prelude_ns(f, lst, i):
    ns = {}; exec(L(f)[lst][i]['widget'].get('prelude', ''), ns); return ns

# ------------------------------------------------------------------ native runner for the code widgets
def _close(x, y):
    if hasattr(x, 'tolist'): x = x.tolist()
    if hasattr(y, 'tolist'): y = y.tolist()
    if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(_close(p, q) for p, q in zip(x, y))
    if isinstance(x, (str, bytes)) or isinstance(y, (str, bytes)) or x is None or y is None: return x == y
    return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-12)
def _equal(x, y):
    if hasattr(x, 'tolist'): x = x.tolist()
    if isinstance(x, tuple) and isinstance(y, list) or isinstance(x, list) and isinstance(y, tuple): return list(x) == list(y)
    return x == y
def run_widget(w, src, which='tests'):
    """one bool per hidden test, as the page grader would give (an exception inside a test fails that test)"""
    out = []
    try:
        ns = {}; exec(w.get('prelude', ''), ns); exec(src, ns)
    except Exception as e:
        return 'error'
    for c in w[which]:
        try:
            loc = dict(ns)
            if c.get('setup'): exec(c['setup'], loc)
            got = eval(c['call'], loc); exp = eval(c['expect'], loc)
            out.append(_close(got, exp) if c.get('compare') == 'isclose' else _equal(got, exp))
        except Exception:
            out.append(False)
    return out
def first_fail(w, src):
    r = run_widget(w, src)
    if r == 'error': return 'error'
    return 'pass' if all(r) else 'test-%d' % (r.index(False) + 1)

LESSONS = [n[:-5] for n in sorted(os.listdir(ROOT)) if re.match(r'l([1-9]|1[0-4])-', n)]
LESSONS.sort(key=lambda n: int(re.match(r'l(\d+)', n).group(1)))
SETS = [f'{k}-{i}' for k in ('review', 'homework', 'problems') for i in (1, 2, 3)]
def code_widgets():
    for f in LESSONS + SETS:
        for lst in ('screens', 'quiz', 'items'):
            for i, h in enumerate(L(f).get(lst, [])):
                if h.get('widget', {}).get('kind') == 'code': yield f, lst, i, h

def section_code():
    for f, lst, i, h in code_widgets():
        w = h['widget']; tag = f'{f}.{lst}{i}.code'
        r = run_widget(w, w['solution'])
        check(tag + '.solution-passes-natively', r != 'error' and all(r), f'solution under scikit-learn 1.6.1: {r}')
        if w.get('examples'):
            r = run_widget(w, w['solution'], 'examples'); check(tag + '.examples', r != 'error' and all(r), r)
        check(tag + '.starter-fails', first_fail(w, w['starter']) != 'pass')
        err = (h.get('feedback', {}).get('byKey') or {}).get('error')
        if err is not None:
            # F14: `error` fires only when the code fails to load; the starter and every run-time slip give test-N
            loads = first_fail(w, w['starter']) != 'error'
            names_load_time = bool(re.search(r'did not load|could not load|fail(s|ed)? to load|syntax|indent|bracket|colon|quote|import', err, re.I))
            check(tag + '.F14.byKey.error-names-a-load-time-mistake', (not loads) or names_load_time,
                  f'the starter loads and fails a test, so `error` is not the key for: "{err}"')
        for k, line in (h.get('feedback', {}).get('byKey') or {}).items():
            m = re.match(r'test-(\d+)$', k)
            if m: TESTN.append((f, lst, i, int(m.group(1)), line))
TESTN = []

# ------------------------------------------------------------------ level 1
def section_l1():
    f = 'l1-predict-or-explain'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 7); x, y = ns['make_days'](40, 4)
    b1, b0 = np.polyfit(x[:20], y[:20], 1); tr = np.mean((y[:20] - b0 - b1 * x[:20]) ** 2); te = np.mean((y[20:] - b0 - b1 * x[20:]) ** 2)
    pts = S[0]['canvas']['state']['points']
    check('l1.s0.canvas-points-are-make_days(40,4)', np.allclose([p['x'] for p in pts], x[:20]) and np.allclose([p['y'] for p in pts], y[:20]))
    check('l1.s0.printed-train-mse', f'{tr:.3f}' in S[0]['prose'] and f'{te:.3f}' in S[0]['feedback']['correct'], (tr, te))
    check('l1.s0.fitted-line', re.search(r'0\.5666\*x - 0\.0192', S[0]['canvas']['params']['functions'][0]['expr']) and abs(b1 - 0.5666) < 5e-5 and abs(b0 + 0.0192) < 5e-5)
    choice('l1.s0', S[0], ['higher'])
    # Monte Carlo: in-sample optimism of least squares, 20 fitted days against 20 new ones
    rng = np.random.default_rng(101); N = 20000; lower = 0; trs = []; tes = []
    for _ in range(N):
        xs = rng.normal(0, 1, 40); ys = 0.5 * xs + rng.normal(0, 1, 40)
        c1, c0 = np.polyfit(xs[:20], ys[:20], 1)
        a = np.mean((ys[:20] - c0 - c1 * xs[:20]) ** 2); b = np.mean((ys[20:] - c0 - c1 * xs[20:]) ** 2)
        trs.append(a); tes.append(b); lower += b < a
    p_lower = lower / N
    check('l1.s0.mc.expected-test-above-expected-train', np.mean(tes) > np.mean(trs) + 0.1, (np.mean(trs), np.mean(tes)))
    check('l1.s0.mc.higher-is-the-likeliest', p_lower < 0.5, p_lower)
    why = [o for o in S[0]['widget']['options'] if o['id'] == 'lower'][0]['why']
    check('l1.s0.F1.lower-option-why: "rarely lower" against P(test MSE < train MSE)', not (re.search(r'rarely|seldom|almost never', why) and p_lower > 0.10),
          f'P(test MSE below train MSE) = {p_lower:.3f} over {N} draws of 20 + 20 days')
    # s1: the true line's MSE is sigma^2
    cap = S[1]['canvas']['derive']['caption']; k = float(re.search(r's\*s\*([\d.]+)', cap).group(1))
    eps = [float(re.search(r's\*\(([-\d.]+)\)', v).group(1)) for kk, v in S[1]['canvas']['derive'].items() if kk.endswith('.y')]
    check('l1.s1.caption-factor', abs(np.mean(np.square(eps)) - k) < 5e-4, (np.mean(np.square(eps)), k))
    numw('l1.s1', S[1], 0.5 ** 2, {'sd': 0.5, 'zero': 0})
    check('l1.s1.accept-0.248', '0.248' in S[1]['widget']['accept'] and abs(0.25 * k - 0.248) < 5e-4)
    rows = S[2]['canvas']['params']['rows']; yy = np.array([float(r[1]) for r in rows]); yh = np.array([float(r[2]) for r in rows]); m = yy - yh
    numw('l1.s2', S[2], np.mean(m ** 2), {'abs': np.mean(abs(m)), 'sum': np.sum(m ** 2), 'signed': np.mean(m), 'root': math.sqrt(np.mean(m ** 2))})
    numw('l1.s3', S[3], m[3] ** 2 / np.sum(m ** 2), {'abs': abs(m[3]) / np.sum(abs(m)), 'quarter': 0.25})
    g = np.linspace(-5, 15, 20001); d = np.array([1.0, 2.0, 9.0])
    check('l1.s3.mean-minimises-squared-loss', abs(g[np.argmin([np.mean((d - c) ** 2) for c in g])] - d.mean()) < 2e-3)
    check('l1.s3.median-minimises-absolute-loss', abs(g[np.argmin([np.mean(abs(d - c)) for c in g])] - np.median(d)) < 2e-3)
    check('l1.s5.key', S[5]['widget']['answer'] == ['c8', 'c9', 'c10'])
    t = S[8]['canvas']['params']['rows']; r2 = float(t[2][1]); tt = float(t[3][1])
    check('l1.s8.t-from-R2 (n = 250)', abs(math.sqrt(r2 / (1 - r2) * 248) - tt) < 0.06, math.sqrt(r2 / (1 - r2) * 248))
    v = S[8]['explain']['canvas']['values']; check('l1.s8.lagged-t-from-R2', abs(float(v['r3c2'])) ** 2 / (abs(float(v['r3c2'])) ** 2 + 248) < 0.0015)
    choice('l1.s8', S[8], ['mean']); check('l1.s9.order', S[9]['widget']['answer'] == ['s1', 's2', 's3', 's4'])
    numw('l1.q0', Q[0], 2.25, {'sd': 1.5, 'zero': 0}); choice('l1.q1', Q[1], ['leak']); choice('l1.q2', Q[2], ['mean']); choice('l1.q3', Q[3], ['inf'])
    check('l1.q2.explain-figures', abs(np.mean((d - 4) ** 2) - 12.67) < 0.01 and abs(np.mean((d - 2) ** 2) - 16.67) < 0.01)

def section_l2():
    f = 'l2-training-error-lies'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 6); ms, fp = ns['make_spreads'], ns['fit_poly_mse']
    x, y = ms(30, 94); xt, yt = ms(60, 4)
    P = S[0]['canvas']['params']['params']; tr, te = P['tr'], P['te']
    def raw(xa, ya, xb, yb, d):
        lo, hi = xa.min(), xa.max(); z = 2 * (xa - lo) / (hi - lo) - 1; zb = 2 * (xb - lo) / (hi - lo) - 1; c = np.polyfit(z, ya, d)
        return float(np.mean((np.polyval(c, z) - ya) ** 2)), float(np.mean((np.polyval(c, zb) - yb) ** 2))
    rr = [raw(x, y, xt, yt, d) for d in range(16)]
    check('l2.canvas.tr-te-arrays', all(abs(rr[d][0] - tr[d]) < 6e-4 * max(1, tr[d]) and abs(rr[d][1] - te[d]) < 6e-4 * max(1, te[d]) for d in range(16)))
    check('l2.s0.training-mse-never-rises', all(tr[d + 1] <= tr[d] for d in range(15))); choice('l2.s0', S[0], ['never'])
    numw('l2.s1', S[1], int(np.argmin(te)), {'fifteen': int(np.argmin(tr)), 'one': 1, 'three': 3})
    check('l2.s1.degree-15-is-the-worst-on-these-test-rows', int(np.argmax(te)) == 15)
    tabw('l2.s2', S[2], [tr[1], te[1], tr[3], te[3], tr[9], te[9], tr[15], te[15]])
    n_dots = len(S[3]['canvas']['state']['points'])
    numw('l2.s3', S[3], n_dots - 1, {'thirty': n_dots, 'fifteen': 15})
    distinct = len(set(float(v) for v in x))
    stmt = S[3]['question'] + ' ' + S[3]['prose'] + ' ' + S[3]['explain']['text']
    check('l2.s3.F2.interpolation-needs-distinct-times', distinct == n_dots or re.search(r'different times|distinct|no two', stmt),
          f'the {n_dots} training snapshots have {distinct} distinct times (two share 1.2 hours with different spreads), so no polynomial of any degree passes through all of them')
    x3, y3 = ms(300, 2024); t300 = S[5]['canvas']['params']['series'][1]['values']
    r3 = [raw(x3, y3, xt, yt, d)[1] for d in range(16)]
    check('l2.s5.300-day-series', np.allclose(r3, t300, atol=6e-4))
    numw('l2.s5', S[5], r3[15], {'thirty': te[15]})
    noise_on_test = float(np.mean((yt - (4 + 2.5 * np.cos(2 * np.pi * xt / 8.5) + 0.8 * np.sin(4 * np.pi * xt / 8.5))) ** 2))
    e5 = S[5]['explain']['text']; m = re.search(r'about ([\d.]+) on these test days', e5)
    check('l2.s5.printed-noise-on-these-test-days', (not m) or abs(float(m.group(1)) - noise_on_test) < 0.006, noise_on_test)
    below = min(min(te), min(t300)) < noise_on_test
    check('l2.s5.F3.explain: "never closes it below the noise" against the charts', not (re.search(r'never', e5) and below and not re.search(r'on average|expect', e5)),
          f'true-curve MSE on the 60 test snapshots {noise_on_test:.3f}; lowest charted test MSE {min(te):.3f} (30 days), {min(t300):.3f} (300 days)')
    idea = L(f)['summary']['ideas'][2]
    check('l2.summary.F3.idea: "never falls below the noise"', not (re.search(r'never falls below', idea) and below and not re.search(r'on average|expect', idea)), idea)
    trap = L(f)['summary']['trap']
    check('l2.summary.F4.trap: "always ... worst test error" against the 300-day chart', not (re.search(r'always', trap) and re.search(r'worst test error', trap) and int(np.argmax(t300)) != 15),
          f'with 300 training days degree 15 tests at {t300[15]} and the worst is degree {int(np.argmax(t300))} at {max(t300)}')
    hi = "import numpy as np\ndef best_degree(x, y, x_test, y_test, max_degree=12):\n    t = [fit_poly_mse(x, y, x_test, y_test, d)[1] for d in range(max_degree + 1)]\n    return max(d for d in range(max_degree + 1) if t[d] == min(t))\n"
    check('l2.s6.F15.hidden-tests-check-the-stated-tie-rule', first_fail(S[6]['widget'], hi) != 'pass', 'a program that sends ties to the higher degree passes all six hidden tests; the screen says the lower degree wins')
    choice('l2.s7', S[7], ['test']); check('l2.s8.order', S[8]['widget']['answer'] == ['s1', 's2', 's3', 's4', 's5']); choice('l2.s9', S[9], ['unknown'])
    numw('l2.q0', Q[0], 3.516, {'sd': math.sqrt(3.516), 'zero': 0, 'mean': 3.654})
    check('l2.q0.figures-are-the-lesson-data', abs(np.mean(y) - 3.654) < 6e-4 and abs(np.var(y) - 3.516) < 6e-4)
    choice('l2.q1', Q[1], ['b']); choice('l2.q2', Q[2], ['mem']); choice('l2.q3', Q[3], ['near'])
    # Monte Carlo: nested least squares fits; the U in expected test error; more data
    rng = np.random.default_rng(202); f0 = lambda t: 4 + 2.5 * np.cos(2 * np.pi * t / 8.5) + 0.8 * np.sin(4 * np.pi * t / 8.5)
    def draw(n): t = rng.uniform(0, 8.5, n); return t, f0(t) + rng.normal(0, 0.6, n)
    mono = True; med = np.zeros((400, 13)); mins = []; fresh = []
    for i in range(400):
        a, b = draw(30); c, d = draw(60); e, g = draw(60)
        lo, hi = a.min(), a.max(); z = lambda v: 2 * (v - lo) / (hi - lo) - 1
        cs = [np.polyfit(z(a), b, k) for k in range(13)]
        trn = [np.mean((np.polyval(k, z(a)) - b) ** 2) for k in cs]; tst = [np.mean((np.polyval(k, z(c)) - d) ** 2) for k in cs]
        mono &= all(trn[k + 1] <= trn[k] + 1e-9 for k in range(12)); med[i] = tst
        j = int(np.argmin(tst)); mins.append(tst[j]); fresh.append(np.mean((np.polyval(cs[j], z(e)) - g) ** 2))
    mm = np.median(med, axis=0)
    check('l2.mc.training-mse-non-increasing-in-degree', mono)
    check('l2.mc.test-mse-is-U-shaped (median over 400 sets)', 2 <= int(np.argmin(mm)) <= 8 and mm[0] > 5 * mm.min() and mm[12] > 1.5 * mm.min(), list(np.round(mm, 3)))
    big = []
    for i in range(200):
        a, b = draw(3000); c, d = draw(2000); lo, hi = a.min(), a.max(); k = np.polyfit(2 * (a - lo) / (hi - lo) - 1, b, 12)
        big.append(np.mean((np.polyval(k, 2 * (c - lo) / (hi - lo) - 1) - d) ** 2))
    check('l2.q3.mc.degree-12-on-3000-days-is-just-above-the-noise', 0.36 < np.mean(big) < 0.375, np.mean(big))
    gap = np.median(np.array(fresh) - np.array(mins)); pf = np.mean(np.array(fresh) > np.array(mins))
    s6 = S[6]['prose'] + ' ' + S[6]['explain']['text']
    check('l2.s6.F20.choosing-by-test-MSE-called-"the honest way"', not (re.search(r'honest way', s6) and pf > 0.55 and not re.search(r'optimistic|validation|flatter', s6)),
          f'the winning test MSE is below the same curve\'s MSE on fresh rows in {pf:.2f} of 400 sets (median gap {gap:.3f}); lesson 7 calls this the trap')

def section_l3():
    f = 'l3-bias-variance'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 7); P = S[0]['canvas']['params']['params']; f1 = float(ns['true_f'](1.0))
    def preds(deg, n, R, seed):
        r = np.random.default_rng(seed); out = np.empty(R)
        for i in range(R):
            t, y = ns['make_train'](r, n); out[i] = np.polyval(np.polyfit(t / 4.25 - 1, y, deg), 1 / 4.25 - 1)
        return out
    p200 = {d: preds(d, 30, 200, 0) for d in range(10)}
    check('l3.canvas.M-S-B-V-are-200-seeded-fits', all(abs(p200[d].mean() - P['M'][d]) < 6e-5 and abs(p200[d].std() - P['S'][d]) < 6e-5 and abs((p200[d].mean() - f1) ** 2 - P['B'][d]) < 6e-5 and abs(p200[d].var() - P['V'][d]) < 6e-5 for d in range(10)))
    choice('l3.s0', S[0], ['both'])
    # the 20 drawn curves are the first 20 of the 200 fits; their spread at 1 hour is what the picture shows
    sd_drawn = {d: p200[d][:20].std() for d in (1, 9)}; cap = S[0]['canvas']['derive']['caption']
    check('l3.s0.F5.caption-spread-is-not-the-spread-of-the-20-curves-drawn', sd_drawn[9] > sd_drawn[1] or re.search(r'200', cap),
          f'sd of the 20 drawn curves at 1 hour: {sd_drawn[1]:.2f} at degree 1, {sd_drawn[9]:.2f} at degree 9; the caption prints {P["S"][1]:.2f} and {P["S"][9]:.2f} (200 fits) and the key says they spread out more')
    numw('l3.s1', S[1], (4.165 - 6.644) ** 2, {'bias': 4.165 - 6.644, 'absb': 6.644 - 4.165, 'var': 0.739 ** 2})
    check('l3.s1.rounded-inputs', abs(P['M'][1] - 4.165) < 6e-4 and abs(P['S'][1] - 0.739) < 6e-4 and abs(f1 - 6.644) < 6e-4)
    tabw('l3.s2', S[2], [0.739 ** 2, 6.145 + 0.739 ** 2 + 0.36, (6.813 - 6.644) ** 2, 0.361 ** 2, (6.813 - 6.644) ** 2 + 0.361 ** 2 + 0.36, (6.617 - 6.644) ** 2, 0.866 ** 2, (6.617 - 6.644) ** 2 + 0.866 ** 2 + 0.36])
    check('l3.s3.order', S[3]['widget']['answer'] == ['s1', 's2', 's3', 's4', 's5'])
    ser = {s['id']: s['values'] for s in S[4]['canvas']['params']['series']}
    check('l3.s4.total-is-the-sum', np.allclose(np.array(ser['b2']) + np.array(ser['var']) + 0.36, ser['tot'], atol=2e-4))
    numw('l3.s4', S[4], int(np.argmin(ser['tot'])), {'nine': 9, 'zero': 0, 'eight': 8})
    check('l3.s4.bias2-falls-with-degree', all(ser['b2'][d + 1] <= ser['b2'][d] for d in range(9)))
    numw('l3.s5', S[5], (4 - 6.644) ** 2 + 0.36, {'nonoise': (4 - 6.644) ** 2, 'zero': 0.36, 'bias': 6.644 - 4})
    v = S[8]['explain']['canvas']['values']; p1 = preds(1, 300, 200, 0); p9 = preds(9, 300, 200, 0)
    b1 = (np.mean(preds(1, 300, 4000, 5)) - f1) ** 2
    check('l3.s8.300-day-rows (4,000 resamples)', abs(b1 - float(v['r1c1'])) < 0.15 and float(v['r1c2']) < 0.08 and abs(float(v['r1c1']) + float(v['r1c2']) + 0.36 - float(v['r1c3'])) < 2e-3 and abs(float(v['r3c1']) + float(v['r3c2']) + 0.36 - float(v['r3c3'])) < 2e-3, b1)
    choice('l3.s8', S[8], ['bias'])
    t8 = S[8]['feedback']['correct'] + ' ' + S[8]['feedback']['byKey']['noise']
    check('l3.s8.F7.feedback-calls-the-squared-bias-"bias"', not re.search(r'bias stays at 5\.\d|5\.\d above it is bias', t8), 'the 5.6 is bias squared; the bias is about -2.36 bp')
    numw('l3.s9', S[9], 0.05 + 0.80 / 10 + 0.30, {'one': 1.15, 'allten': 1.15 / 10, 'nobias': 0.08 + 0.30})
    choice('l3.q0', Q[0], ['lowhigh']); numw('l3.q1', Q[1], 0.3 ** 2 + 0.4 ** 2 + 0.25, {'sd': 0.3 + 0.4 + 0.25, 'nonoise': 0.09 + 0.16}); choice('l3.q2', Q[2], ['both0'])
    # Monte Carlo: the decomposition, the best degree, averaging, more data
    big = {d: preds(d, 30, 6000, 11) for d in range(10)}
    b2 = {d: (big[d].mean() - f1) ** 2 for d in big}; var = {d: big[d].var() for d in big}; tot = {d: b2[d] + var[d] + 0.36 for d in big}
    rng = np.random.default_rng(12); direct = np.mean((f1 + rng.normal(0, 0.6, 6000) - big[5]) ** 2)
    check('l3.mc.error-equals-noise-plus-variance-plus-bias2 (degree 5)', abs(direct - tot[5]) < 0.04, (direct, tot[5]))
    check('l3.mc.degree-5-has-the-lowest-expected-error-at-1-hour', min(tot, key=tot.get) == 5, {d: round(t, 3) for d, t in tot.items()})
    check('l3.mc.degree-1-loses-on-bias-degree-9-on-variance', b2[1] > 10 * var[1] and var[9] > 10 * b2[9])
    txt4 = S[2]['prose'] + S[4]['prose'] + S[4]['explain']['text'] + S[2]['explain']['text']
    worst = max(var[7], var[8], var[9]) / max(P['V'][7], P['V'][8], P['V'][9])
    check('l3.s4.F6.high-degree-variances-are-200-set-estimates-of-a-heavy-tailed-quantity', worst < 2 or re.search(r'estimat|rare training set|larger still', txt4),
          f'6,000 fresh training sets give variance {var[7]:.2f}, {var[8]:.2f}, {var[9]:.2f} at degrees 7 to 9 against the charted {P["V"][7]}, {P["V"][8]}, {P["V"][9]} (a rare set with no snapshot near the open sends the curve far off)')
    ten = np.array([preds(5, 30, 10, 100 + i).mean() for i in range(1500)])
    one = preds(5, 30, 3000, 99); mad = lambda a: np.median(abs(a - np.median(a)))
    check('l3.s9.mc.averaging-ten-independent-fits-cuts-the-spread-by-about-root-ten', 2.6 < mad(one) / mad(ten) < 3.8, mad(one) / mad(ten))
    v30 = np.var(preds(1, 30, 4000, 3)); v300 = np.var(preds(1, 300, 4000, 3)); bb30 = (np.mean(preds(1, 30, 4000, 3)) - f1) ** 2
    check('l3.s8.mc.data-shrinks-the-line\'s-variance-not-its-bias', v300 < v30 / 5 and b1 > 0.85 * bb30, (v30, v300, bb30, b1))
    # k-NN with k fixed: more data does shrink its bias (summary idea 3 unqualified)
    def knn_bias(n, R=1500):
        r = np.random.default_rng(31); out = []
        for _ in range(R):
            t = r.uniform(0, 8.5, n); yv = ns['true_f'](t) + r.normal(0, 0.6, n); out.append(yv[np.argsort(abs(t - 1.0))[:10]].mean())
        return (np.mean(out) - f1) ** 2
    kb = (knn_bias(30), knn_bias(300)); idea = L(f)['summary']['ideas'][2]
    check('l3.summary.F8.idea: "more data shrinks variance but not bias" unqualified', not (re.search(r'but not bias', idea) and kb[1] < kb[0] / 5 and not re.search(r'stiff|fixed shape|a model too|given model class|same shape', idea)),
          f'10-NN at 1 hour: squared bias {kb[0]:.3f} with 30 rows, {kb[1]:.4f} with 300')

def section_l4():
    f = 'l4-nearest-neighbours'; S = L(f)['screens']; Q = L(f)['quiz']
    cells = S[0]['canvas']['params']['cells']; pts = {}
    for r in range(7):
        for c in range(7):
            v = cells[r][c]
            if v and v != '?': pts[f'r{r + 1}c{c + 1}'] = float(v.replace('−', '-').replace('+', ''))
    d = {k: math.hypot(int(k[1]) - 4, int(k[3]) - 4) for k in pts}; order = sorted(pts, key=lambda k: d[k])
    check('l4.s0.key', set(S[0]['widget']['answer']) == set(order[:3]) and d[order[2]] < d[order[3]])
    check('l4.s0.slip.diag', 'r5c2' in S[0]['widget']['wrong'][0]['set'] and abs(d['r5c2'] - math.sqrt(5)) < 1e-9)
    check('l4.s0.slip.row', 'r4c1' in S[0]['widget']['wrong'][1]['set'] and d['r4c1'] == 3)
    near3 = np.mean([pts[k] for k in order[:3]])
    numw('l4.s1', S[1], near3, {'one': pts[order[0]], 'sum': 3 * near3})
    numw('l4.s2', S[2], np.mean(list(pts.values())), {'k3': near3, 'sum': sum(pts.values())})
    five = [pts[k] for k in order[:5]]; choice('l4.s3', S[3], ['up']); check('l4.s3.votes', sum(v > 0 for v in five) == 3 and abs(np.mean(five) - 0.14) < 1e-9)
    w = S[4]['widget']; ns = {}; exec(w['tests'][0]['setup'], ns); X = np.array(ns['X'], float); yv = np.array(ns['y'], float); dd = np.sqrt((X ** 2).sum(1))
    tie = sorted(range(10), key=lambda i: (dd[i], i)); alt = sorted(range(10), key=lambda i: (dd[i], -i))
    check('l4.s4.explain-tie-at-k-7', abs(yv[tie[:7]].mean() - 2.0 / 7) < 1e-12 and abs(yv[alt[:7]].mean() - 0.2) < 1e-12 and abs(dd[tie[6]] - dd[tie[7]]) < 1e-12)
    cb = '''
import numpy as np
def knn_predict(X_train, y_train, x_query, k):
    X_train = np.asarray(X_train, float); y_train = np.asarray(y_train, float); x_query = np.asarray(x_query, float)
    d = np.abs(X_train - x_query).sum(axis=1)
    return float(y_train[np.argsort(d, kind='stable')[:k]].mean())
'''
    check('l4.s4.F15.hidden-tests-reject-city-block-distance', first_fail(w, cb) != 'pass', 'a k-NN on city-block distance passes all the hidden tests, though the screen asks for Euclidean distance')
    rows = S[5]['canvas']['params']['rows']; t0 = [float(rows[0][1]), float(rows[0][2])]; sdv = [1.0, 20.0]
    dist = lambda r, s: math.sqrt(sum(((float(r[1 + j]) - t0[j]) / s[j]) ** 2 for j in range(2)))
    check('l4.s5.raw-distances', abs(dist(rows[1], [1, 1]) - float(rows[1][3])) < 0.006 and abs(dist(rows[2], [1, 1]) - float(rows[2][3])) < 0.006)
    vv = S[5]['explain']['canvas']['values']; check('l4.s5.scaled-distances', abs(dist(rows[1], sdv) - float(vv['r1c4'])) < 0.006 and abs(dist(rows[2], sdv) - float(vv['r2c4'])) < 0.006); choice('l4.s5', S[5], ['p'])
    pn = prelude_ns(f, 'screens', 8); Xk, yk = pn['make_knn'](300, 11); Xa, ya, Xb, yb = Xk[:200], yk[:200], Xk[200:], yk[200:]
    te = [float(np.mean((KNeighborsRegressor(n_neighbors=k).fit(Xa, ya).predict(Xb) - yb) ** 2)) for k in range(1, 26)]
    trn = [float(np.mean((KNeighborsRegressor(n_neighbors=k).fit(Xa, ya).predict(Xa) - ya) ** 2)) for k in range(1, 26)]
    ser = {s['id']: s['values'] for s in S[7]['canvas']['params']['series']}
    check('l4.s7.series', np.allclose(te, ser['test'], atol=6e-5) and np.allclose(trn, ser['train'], atol=6e-5))
    numw('l4.s7', S[7], int(np.argmin(te)) + 1, {'one': 1, 'big': 25})
    mean_fc = float(np.mean((yb - ya.mean()) ** 2))
    check('l4.s7.mean-forecast-line', abs(mean_fc - S[7]['canvas']['params']['hlines'][0]['y']) < 6e-5 and '1.0082' in S[7]['prose'])
    check('l4.s7.k1-is-the-worst-k', int(np.argmax(te)) == 0 and te[0] > mean_fc and trn[0] == 0)
    check('l4.s6.numpy-knn-gives-the-same-numbers', abs(np.mean([(np.mean(ya[np.argsort(((Xa - q) ** 2).sum(1), kind='stable')[:7]]) - t) ** 2 for q, t in zip(Xb, yb)]) - te[6]) < 1e-12)
    check('l4.s9.k1-fitted-on-all-300-scores-0', np.mean((KNeighborsRegressor(n_neighbors=1).fit(Xk, yk).predict(Xb) - yb) ** 2) == 0); choice('l4.s9', S[9], ['leak'])
    check('l4.k=n-forecasts-the-training-mean', np.allclose(KNeighborsRegressor(n_neighbors=200).fit(Xa, ya).predict(Xb), ya.mean()))
    vol = lambda dim: math.pi ** (dim / 2) / math.gamma(dim / 2 + 1) * 0.5 ** dim; bars = S[10]['canvas']['state']['values']
    check('l4.s10.ball-volumes', all(abs(vol(k) - bars[f'd{k}']) < 6e-5 for k in (1, 2, 3, 5, 10)))
    numw('l4.s10', S[10], 1000 * vol(10), {'d5': 1000 * vol(5), 'all': 1000})
    rng = np.random.default_rng(41); u = rng.uniform(0, 1, (400000, 10)) - 0.5
    check('l4.s10.mc.share-of-the-cube-within-0.5', abs(np.mean((u[:, :5] ** 2).sum(1) <= 0.25) - vol(5)) < 0.003 and abs(np.mean((u ** 2).sum(1) <= 0.25) - vol(10)) < 0.0005)
    choice('l4.s11', S[11], ['cv'])
    numw('l4.q0', Q[0], (4 + 8) / 2, {'first2': (4 + 10) / 2, 'all': 22 / 3})
    try:
        KNeighborsRegressor(n_neighbors=250).fit(Xa, ya); fit_ok = True
        KNeighborsRegressor(n_neighbors=250).fit(Xa, ya).predict(Xb); err = ''
    except ValueError as e: err = str(e)
    check('l4.q1.sklearn-raises-at-predict', fit_ok and 'Expected n_neighbors <= n_samples_fit' in err); choice('l4.q1', Q[1], ['err']); choice('l4.q2', Q[2], ['cap'])
    # Monte Carlo: k = 1 against k = 50 at a point (bias and variance)
    r = np.random.default_rng(42); p1 = []; p50 = []; q = np.array([1.0, 1.0]); truth = 0.8 * math.tanh(2) - 0.3 + 0.3
    for _ in range(1500):
        Xs = r.normal(0, 1, (200, 2)); ys = 0.8 * Xs[:, 0] * np.tanh(2 * Xs[:, 1]) - 0.3 * Xs[:, 1] ** 2 + 0.3 + r.normal(0, 0.7, 200); o = np.argsort(((Xs - q) ** 2).sum(1))
        p1.append(ys[o[0]]); p50.append(ys[o[:50]].mean())
    check('l4.mc.k1-low-bias-high-variance-against-k50', abs(np.mean(p1) - truth) < abs(np.mean(p50) - truth) and np.var(p1) > 5 * np.var(p50), (np.mean(p1), np.mean(p50), truth))

def section_sets1():
    R = L('review-1')['items']
    numw('r1.0', R[0], 1.5, {'mae': 1.0, 'signed': 0.5, 'sum': 6}); numw('r1.1', R[1], 4, {'two': 4.5, 'all': 22 / 4, 'wrong3': 19 / 3}); choice('r1.2', R[2], ['tr'])
    numw('r1.3', R[3], 0.04 + 0.25 + 0.2, {'nosq': 0.2 + 0.5 + 0.2, 'nonoise': 0.29, 'sdnotsq': 0.04 + 0.5 + 0.2}); choice('r1.4', R[4], ['time'])
    numw('r1.5', R[5], 0.10 + 0.60 / 4 + 0.50, {'one': 1.2, 'allquarter': 1.2 / 4, 'biasq': 0.025 + 0.15 + 0.5}); choice('r1.6', R[6], ['both']); choice('r1.7', R[7], ['std'])
    Hh = L('homework-1')['items']
    p = np.array([5.2, 4.8, 5.5, 4.5]); b2 = (p.mean() - 5.5) ** 2
    numw('h1.3', Hh[3], b2 + p.var() + 0.3, {'ddof1': b2 + p.var(ddof=1) + 0.3, 'nonoise': b2 + p.var(), 'nobias': p.var() + 0.3})
    numw('h1.4', Hh[4], math.sqrt(0.1 / math.pi), {'noroot': 0.1 / math.pi, 'tenth': 0.1})
    # audit round 2, finding 1: the 10% radius is the in-cube quantile (about 0.731), not the ball-volume radius 0.7233
    r10 = float(np.quantile(np.sqrt(((np.random.default_rng(41).uniform(0, 1, (2000000, 10)) - 0.5) ** 2).sum(1)), 0.10))
    said10 = [float(v) for v in re.findall(r'radius of about (0\.\d+)', Hh[4]['explain']['text'])]
    check('h1.4.explain.ten-dimension-radius', len(said10) == 1 and abs(r10 - said10[0]) < 0.006, (r10, said10))
    check('h1.2.order', Hh[2]['widget']['answer'] == ['s1', 's2', 's3', 's4', 's5', 's6']); check('h1.5.key', key_id(Hh[5]) == ['a', 'b']); choice('h1.7', Hh[7], ['bias'])
    # h-pipeline: "training MSE at the chosen degree is always below the test MSE that chose it"
    w = Hh[0]['widget']; ns = {}; exec(w['prelude'], ns)
    def pipe(n, nt, seed):
        t, y = ns['make_spreads'](n, seed); x, xt, ya, yb = t[:nt], t[nt:], y[:nt], y[nt:]; lo, hi = x.min(), x.max(); z = 2 * (x - lo) / (hi - lo) - 1; zt = 2 * (xt - lo) / (hi - lo) - 1
        res = []
        for d in range(11):
            c = np.polyfit(z, ya, d); res.append((round(float(np.mean((np.polyval(c, zt) - yb) ** 2)), 4), round(float(np.mean((np.polyval(c, z) - ya) ** 2)), 4)))
        b = int(np.argmin([r[0] for r in res])); return b, res[b][1], res[b][0]
    own = [pipe(*eval(re.search(r'pipeline\((.*?)\)\)', c['call']).group(1))) for c in w['tests']]
    above = sum(tr > te for _, tr, te in own); freq = np.mean([(lambda r: r[1] > r[2])(pipe(80, 60, 1000 + s)) for s in range(300)])
    check('h1.0.F1.explain: "always below the test MSE that chose it"', not (re.search(r'always below', Hh[0]['explain']['text']) and (above or freq > 0)),
          f'training MSE is above the test MSE at the chosen degree in {above} of the item\'s own {len(own)} hidden tests and in {freq:.2f} of 300 other seeds')
    pk = {}; exec(Hh[1]['widget']['prelude'], pk); Xk, yk = pk['make_knn'](300, 11)
    check('h1.1.explain.base-rate-58%', abs(np.mean(yk[200:] > 0) - 0.58) < 1e-9 and '58%' in Hh[1]['explain']['text'])
    P = L('problems-1')['items']; tr = np.array([4, 7, 5, 9, 6, 11.0]); te = np.array([8, 6, 10, 12.0])
    numw('p1.0.0', H('problems-1', 'items', 0, 0), tr.mean(), {'median': np.median(tr), 'midrange': (tr.min() + tr.max()) / 2})
    numw('p1.0.1', H('problems-1', 'items', 0, 1), tr.var(), {'n-minus-1': tr.var(ddof=1), 'absolute': np.mean(abs(tr - 7)), 'sum': np.sum((tr - 7) ** 2)})
    numw('p1.0.2', H('problems-1', 'items', 0, 2), np.mean((te - 7) ** 2), {'test-mean': te.var(), 'carried': np.mean((te - 6.5) ** 2), 'absolute': np.mean(abs(te - 7))})
    numw('p1.0.3', H('problems-1', 'items', 0, 3), 5, {'six': 6, 'coefficients-short': 4}); choice('p1.0.4', H('problems-1', 'items', 0, 4), ['constant'])
    a = np.array([17, 18, 16, 17, 17.0]); b = np.array([23, 18, 19, 17, 23.0])
    numw('p1.1.0', H('problems-1', 'items', 1, 0), (a.mean() - 20) ** 2, {'bias': a.mean() - 20, 'size': 3, 'variance': a.var()})
    numw('p1.1.1', H('problems-1', 'items', 1, 1), 9 + a.var() + 4, {'no-noise': 9 + a.var(), 'ddof1': 9 + a.var(ddof=1) + 4, 'carried': 3 + a.var() + 4})
    numw('p1.1.2', H('problems-1', 'items', 1, 2), (b.mean() - 20) ** 2 + b.var() + 4, {'no-noise': b.var(), 'ddof1': b.var(ddof=1) + 4, 'carried': 13.4})
    numw('p1.1.3', H('problems-1', 'items', 1, 3), 1 + 4 / 5 + 4, {'no-average': 1 + 4 + 4, 'no-noise': 1.8}); choice('p1.1.4', H('problems-1', 'items', 1, 4), ['k5'])
    C = {'A': (13, 340, 7), 'B': (22, 315, 3), 'C': (15, 290, 8), 'D': (9, 312, 4)}; new = (14, 310)
    dr = {k: math.hypot(new[0] - v[0], new[1] - v[1]) for k, v in C.items()}; ds = {k: math.hypot((new[0] - v[0]) / 5, (new[1] - v[1]) / 40) for k, v in C.items()}
    numw('p1.2.0', H('problems-1', 'items', 2, 0), dr['D'], {'squared': dr['D'] ** 2, 'city-block': 5 + 2})
    numw('p1.2.1', H('problems-1', 'items', 2, 1), ds['C'], {'raw': dr['C'], 'variance': math.hypot(1 / 25, 20 / 1600)})
    s2 = sorted(C, key=ds.get)[:2]; r2 = sorted(C, key=dr.get)[:2]
    numw('p1.2.2', H('problems-1', 'items', 2, 2), np.mean([C[k][2] for k in s2]), {'raw': np.mean([C[k][2] for k in r2]), 'all-four': 5.5, 'one': C[s2[0]][2]})
    fc = np.array([7.5, 6, 5]); ac = np.array([7, 6.5, 4])
    numw('p1.2.3', H('problems-1', 'items', 2, 3), np.mean((fc - ac) ** 2), {'carried': np.mean((np.array([3.5, 6, 5]) - ac) ** 2), 'absolute': np.mean(abs(fc - ac)), 'sum': np.sum((fc - ac) ** 2)})
    numw('p1.2.4', H('problems-1', 'items', 2, 4), np.mean((ac - 5.5) ** 2), {'test-mean': ac.var(), 'absolute': np.mean(abs(ac - 5.5)), 'sum': np.sum((ac - 5.5) ** 2)})
    numw('p1.3.0', H('problems-1', 'items', 3, 0), 2, {'training': 6, 'next': 3})
    numw('p1.3.1', H('problems-1', 'items', 3, 1), 1.80 - 1.20, {'training': 1.44 - 1.20, 'carried': 2.60 - 1.20, 'added': 3.0})
    numw('p1.3.2', H('problems-1', 'items', 3, 2), 0.60 - 0.36, {'sd': 0.60 - 0.36 ** 2, 'carried': 1.40 - 0.36, 'added': 0.96})
    numw('p1.3.3', H('problems-1', 'items', 3, 3), 1.2 + 0.24 + 0.036, {'all-shrink': 1.2 + 0.06, 'no-noise': 0.276, 'carried': 1.2 + 1.04 + 0.036})
    numw('p1.3.4', H('problems-1', 'items', 3, 4), 1.2 + 0.02 + 1.38 / 10, {'no-shrink': 2.6, 'all-shrink': 1.2 + 1.4 / 10, 'no-noise': 0.158})

# ------------------------------------------------------------------ level 2
def section_l5():
    f = 'l5-linear-as-learner'; S = L(f)['screens']; Q = L(f)['quiz']
    P = S[0]['canvas']['params']['params']; tr, te = P['tr'], P['te']
    numw('l5.s0', S[0], int(np.argmin(te)), {'train-min': max(k for k in range(41) if tr[k] == min(tr)), 'none': 0}); check('l5.s0.train-mse-falls-with-every-column', all(tr[k + 1] <= tr[k] for k in range(40)))
    mp = prelude_ns(f, 'screens', 1)['make_panel']; X, y = mp(2)
    m = LinearRegression().fit(X[:300], y[:300]); mm = float(np.mean((m.predict(X[300:]) - y[300:]) ** 2)); bm = float(np.mean((y[300:] - y[:300].mean()) ** 2))
    numw('l5.s3', S[3], 1 - mm / bm, {'ratio': mm / bm, 'diff': (bm - mm) / 100})
    acc = S[3]['widget']['accept']; g = re.search(r'([\d.]+)%.*?\$1 - ([\d.]+)/([\d.]+)\$', acc)
    check('l5.s3.F9.accept-line: printed result against its own printed expression', (not g) or abs(100 * (1 - float(g.group(2)) / float(g.group(3))) - float(g.group(1))) < 0.006,
          g and f'1 - {g.group(2)}/{g.group(3)} = {100 * (1 - float(g.group(2)) / float(g.group(3))):.2f}%, printed {g.group(1)}%')
    check('l5.s5.printed-R2-pair', abs((1 - te[40] / te[0]) - (-0.92)) < 0.006 and abs((1 - tr[40] / tr[0]) - 0.7888) < 0.002); choice('l5.s5', S[5], ['nothing']); choice('l5.s6', S[6], ['minnorm'])
    rng = np.random.default_rng(51); Xw = rng.standard_normal((30, 40)); yw = rng.standard_normal(30) + 1; lw = LinearRegression().fit(Xw, yw)
    Xc = Xw - Xw.mean(0); mn = np.linalg.pinv(Xc) @ (yw - yw.mean())
    check('l5.s6.more-columns-than-rows: exact fit, minimum-norm slopes', np.mean((lw.predict(Xw) - yw) ** 2) < 1e-20 and np.allclose(lw.coef_, mn))
    check('l5.s7.order', S[7]['widget']['answer'] == ['min', 'cand', 'pos', 'test']); choice('l5.s8', S[8], ['neg'])
    numw('l5.s9', S[9], 1 - 65.76 / 67.04, {'train': 0.0218, 'ratio': 65.76 / 67.04})
    choice('l5.q0', Q[0], ['zero']); Xk = np.column_stack([np.ones(50), rng.standard_normal(50)]); check('l5.q0.constant-column-gets-0', LinearRegression().fit(Xk, rng.standard_normal(50)).coef_[0] == 0)
    choice('l5.q1', Q[1], ['right']); numw('l5.q2', Q[2], 1 - 8.6 / 8.0, {'flip': 1 - 8.0 / 8.6, 'pos': 0.075}); choice('l5.q3', Q[3], ['future'])
    up = 0; neg = 0; N = 1500; mintr = 1.0
    for i in range(N):
        Xs, ys = mp(70000 + i); z = rng.standard_normal(400); a = LinearRegression().fit(Xs[:300], ys[:300]); X2 = np.column_stack([Xs, z]); b = LinearRegression().fit(X2[:300], ys[:300])
        e0 = np.mean((a.predict(Xs[300:]) - ys[300:]) ** 2); e1 = np.mean((b.predict(X2[300:]) - ys[300:]) ** 2); up += e1 > e0
        neg += e0 > np.mean((ys[300:] - ys[:300].mean()) ** 2); mintr = min(mintr, a.score(Xs[:300], ys[:300]))
    check('l5.q1.mc.a-noise-column-raises-test-MSE-more-often-than-not', 0.53 < up / N < 0.75, up / N)
    check('l5.s7.mc.training-R2-never-negative-test-R2-sometimes', mintr >= 0 and neg > 0, (mintr, neg / N))
    w = S[2]['widget']; line = S[2]['feedback']['byKey'].get('test-2', '')
    tm = "import numpy as np\ndef baseline_mse(y_train, y_test):\n    y_test = np.asarray(y_test, dtype=float)\n    return round(float(np.mean((y_test - y_test.mean()) ** 2)), 6)\n"
    for (ff, lst, i, n, text) in TESTN:
        if ff == f and i == 2 and re.search(r'test mean', text):
            check('l5.s2.F10.byKey.test-%d names "used the test mean"; that program first fails' % n, first_fail(w, tm) == 'test-%d' % n, f'a baseline that uses the test mean first fails {first_fail(w, tm)}')

def section_l6():
    f = 'l6-making-features'; S = L(f)['screens']; Q = L(f)['quiz']
    pts = S[0]['canvas']['state']['points']; px = np.array([p['x'] for p in pts]); py = np.array([p['y'] for p in pts])
    hi = abs(py - (0.1 + 1.2 * px)) < abs(py - (0.5 + 0.2 * px))
    s_hi = np.polyfit(px[hi], py[hi], 1)[0]; s_lo = np.polyfit(px[~hi], py[~hi], 1)[0]
    check('l6.s0.slider-key', abs(S[0]['widget']['answer'] - 0.5) < 1e-9 and hi.sum() == 4 and abs(s_hi - 1.2) < 0.25 and abs(s_lo - 0.2) < 0.25, (s_hi, s_lo))
    rows = S[1]['widget']['rows']; num = lambda s: float(s.replace('−', '-'))
    tabw('l6.s1', S[1], [num(r[1]) * num(r[2]) for r in rows])
    fb = S[1]['feedback']['correct']; D = rows[3]
    check('l6.s1.F11.feedback: share D called volatile', not (re.search(r'volatile', fb) and num(D[2]) < 0), f'share D has vol {D[2]}, so it is a calm share by the lesson\'s own coding (vol = -1 is calm)')
    npoly = lambda p, dg: PolynomialFeatures(degree=dg, include_bias=False).fit(np.zeros((1, p))).n_output_features_
    tabw('l6.s3', S[3], [npoly(5, 2), npoly(5, 3), npoly(10, 2)]); check('l6.s3.formula', all(npoly(p, dg) == math.comb(p + dg, dg) - 1 for p in range(1, 8) for dg in range(1, 5)))
    check('l6.s3.feature-names', list(PolynomialFeatures(degree=2, include_bias=False).fit(np.zeros((1, 2))).get_feature_names_out()) == ['x0', 'x1', 'x0^2', 'x0 x1', 'x1^2'])
    check('l6.s4.order', S[4]['widget']['answer'] == ['lin', 'sq', 'cross', 'sum']); check('l6.s5.column-counts', [npoly(3, k) for k in (1, 2, 3, 4, 5)] == [3, 9, 19, 34, 55]); choice('l6.s5', S[5], ['d2'])
    check('l6.s8.key', S[8]['widget']['answer'] == ['r4']); choice('l6.s9', S[9], ['r']); check('l6.s9.count', npoly(4, 3) == 34 and npoly(3, 4) == 34)
    check('l6.s10.key', key_id(S[10]) == ['mv', 'sec', 'btp', 'cap'])
    numw('l6.q2', Q[2], npoly(3, 3), {'bias': 20, 'pow': 9, 'cube': 27}); choice('l6.q0', Q[0], ['coll']); choice('l6.q1', Q[1], ['exact']); choice('l6.q3', Q[3], ['scaler'])
    rng = np.random.default_rng(61); X = rng.standard_normal((40, 3)); dm = np.zeros(40); dm[7] = 1; y = rng.standard_normal(40)
    check('l6.q1.one-share-dummy-fits-its-row-exactly', abs((LinearRegression().fit(np.column_stack([X, dm]), y).predict(np.column_stack([X, dm])) - y)[7]) < 1e-10)
    sec = rng.integers(0, 3, 40); A = np.column_stack([np.ones(40)] + [(sec == k).astype(float) for k in range(3)])
    check('l6.q0.all-dummies-plus-intercept-is-singular', np.linalg.matrix_rank(A.T @ A) == 3)
    mc = prelude_ns(f, 'screens', 6)['make_curved']; wins = 0
    for s in range(60):
        Xs, ys = mc(600 + s, n=2120); e = []
        for dg in (1, 2, 3, 4):
            pf = PolynomialFeatures(degree=dg, include_bias=False); mdl = LinearRegression().fit(pf.fit_transform(Xs[:120]), ys[:120]); e.append(np.mean((mdl.predict(pf.transform(Xs[120:])) - ys[120:]) ** 2))
        wins += int(np.argmin(e)) == 1
    check('l6.s5.mc.degree-2-usually-tests-best (120 training rows)', wins >= 45, wins)

def section_l7():
    f = 'l7-shrinking'; S = L(f)['screens']; Q = L(f)['quiz']
    P = S[0]['canvas']['params']['params']; sxy, sxx = P['sxy'], P['sxx']
    pts = S[0]['canvas']['state']['points']; px = np.array([p['x'] for p in pts]); py = np.array([p['y'] for p in pts])
    check('l7.s0.sums-from-the-20-points', abs(np.sum(px * py) - sxy) < 0.05 and abs(np.sum(px * px) - sxx) < 0.05, (np.sum(px * py), np.sum(px * px)))
    numw('l7.s0', S[0], sxx, {'half-sxx': sxx / 2, 'sxy': sxy}); check('l7.s0.half-sxx-shrinks-by-a-third', abs(sxx / (sxx + sxx / 2) - 2 / 3) < 1e-12)
    numw('l7.s1', S[1], sxy / (sxx + 10), {'ols': sxy / sxx, 'minus': sxy / (sxx - 10), 'top': (sxy + 10) / sxx})
    check('l7.s2.order', S[2]['widget']['answer'] == ['obj', 'diff', 'zero', 'sol'])
    numw('l7.s3', S[3], 0.6 * 200 / 800, {'zero': 0, 'lin': 0.6 * 200 / 600, 'third': 0.6 * 0.75})
    ex = S[4]['canvas']['params']['functions'][0]['expr'].replace('^', '**'); g = np.arange(0, 400.01, 0.1); vals = np.array([eval(ex, {'x': v}) for v in g])
    tg = S[4]['widget']['points'][0]['target']['x']
    check('l7.s4.drag-target-is-the-minimum', abs(g[np.argmin(vals)] - tg) < 0.11 and '4.0162' in S[4]['feedback']['correct'] and abs(vals.min() - 4.0162) < 6e-5 and abs(vals[0] - 4.0383) < 6e-5)
    rng = np.random.default_rng(71); X = rng.standard_normal((60, 4)) + 3; y = X @ [1, -2, 0.5, 0] + rng.standard_normal(60) + 5
    Xc = X - X.mean(0); b = np.linalg.solve(Xc.T @ Xc + 7 * np.eye(4), Xc.T @ (y - y.mean())); rd = Ridge(alpha=7).fit(X, y)
    check('l7.s5.Ridge(alpha)-is-the-centred-closed-form', np.allclose(b, rd.coef_) and abs(rd.intercept_ - (y.mean() - X.mean(0) @ b)) < 1e-9)
    Qm, _ = np.linalg.qr(rng.standard_normal((200, 6)) - 0); Z = (Qm - Qm.mean(0)); Z = np.linalg.qr(Z)[0] * math.sqrt(200); yy = Z @ [0.6, 0.4, -0.3, 0.12, -0.08, 0.05] + rng.standard_normal(200)
    check('l7.s3.uncorrelated-z-scores: ridge = OLS x n/(n + lambda)', np.allclose(Ridge(alpha=600).fit(Z, yy).coef_, LinearRegression().fit(Z, yy).coef_ * 200 / 800))
    check('l7.q0.Ridge(alpha=0)-is-OLS', np.allclose(Ridge(alpha=0).fit(X, y).coef_, LinearRegression().fit(X, y).coef_, atol=1e-8)); choice('l7.q0', Q[0], ['same'])
    Xw = rng.standard_normal((30, 40)); yw = rng.standard_normal(30) + 2
    check('l7.s8.ridge-with-more-columns-than-rows', np.linalg.matrix_rank(Xw.T @ Xw + 0.1 * np.eye(40)) == 40 and np.allclose(Ridge(alpha=1e12).fit(Xw, yw).predict(Xw), yw.mean(), atol=1e-6)); choice('l7.s8', S[8], ['right']); choice('l7.s9', S[9], ['eig'])
    check('l7.s9.eigenvalues-move-up-by-lambda', np.allclose(np.linalg.eigvalsh(Xw.T @ Xw + 3 * np.eye(40)), np.linalg.eigvalsh(Xw.T @ Xw) + 3))
    lesson5 = [n for n in LESSONS if n.startswith('l5-')][0]
    has3040 = any('(30, 40)' in json.dumps(s) for s in L(lesson5)['screens'])
    check('l7.s8.F12.pointer: "the first lesson" for lesson 5', not (re.search(r'first lesson', S[8]['prose']) and has3040 and '(30, 40)' not in json.dumps(L(LESSONS[0]))), 'the 40 features on 30 rows are lesson 5 (the first lesson of level 2), not lesson 1')
    mp = prelude_ns(f, 'screens', 6)['make_panel']; al = [0.1, 1, 10, 100, 1000, 10000]; mins = []; fresh = []
    for i in range(1000):
        Xs, ys = mp(50000 + i); fits = [Ridge(alpha=a).fit(Xs[:200], ys[:200]) for a in al]; sc = [np.mean((m.predict(Xs[200:300]) - ys[200:300]) ** 2) for m in fits]; j = int(np.argmin(sc))
        mins.append(sc[j]); fresh.append(np.mean((fits[j].predict(Xs[300:]) - ys[300:]) ** 2))
    e7 = S[7]['explain']['text']; g = re.search(r'averaged (\d+\.\d+); the chosen model on a fresh block averaged (\d+\.\d+)', e7)
    check('l7.s7.mc.the-reported-minimum-is-optimistic', np.mean(fresh) - np.mean(mins) > 0.05, (np.mean(mins), np.mean(fresh)))
    check('l7.s7.printed-averages (1,000 panels)', (not g) or (abs(float(g.group(1)) - np.mean(mins)) < 0.15 and abs(float(g.group(2)) - np.mean(fresh)) < 0.15), (np.mean(mins), np.mean(fresh))); choice('l7.s7', S[7], ['opt'])
    row = [float(v) for v in S[7]['canvas']['params']['rows'][0][1:]]; hit = False
    for seed in range(1, 13):
        Xs, ys = mp(seed); hit |= np.allclose([np.mean((Ridge(alpha=a).fit(Xs[:200], ys[:200]).predict(Xs[200:300]) - ys[200:300]) ** 2) for a in al], row, atol=0.006)
    check('l7.s7.table-is-a-seeded-panel', hit)
    mf = prelude_ns(f, 'screens', 10)['make_factors']; F, yf = mf(2); o = LinearRegression().fit(F[:60], yf[:60]); r = Ridge(alpha=30).fit(F[:60], yf[:60]); T = S[10]['canvas']['params']['rows']
    got = [abs(o.coef_).max(), abs(r.coef_).max(), np.linalg.norm(o.coef_), np.linalg.norm(r.coef_), np.mean((o.predict(F[60:]) - yf[60:]) ** 2), np.mean((r.predict(F[60:]) - yf[60:]) ** 2)]
    check('l7.s10.table', np.allclose(got, [float(T[0][1]), float(T[0][2]), float(T[1][1]), float(T[1][2]), float(T[2][1]), float(T[2][2])], atol=0.006), got)
    choice('l7.q1', Q[1], ['no']); choice('l7.q2', Q[2], ['pull']); numw('l7.q3', Q[3], 0.45 * 300 / 450, {'half': 0.45 * 150 / 300, 'minus': 0.45 - 2 * 0.45 / 3})
    pen = lambda A, t, lam: np.linalg.solve(np.column_stack([np.ones(len(A)), A]).T @ np.column_stack([np.ones(len(A)), A]) + lam * np.eye(A.shape[1] + 1), np.column_stack([np.ones(len(A)), A]).T @ t)[1:]
    A = rng.standard_normal((100, 2)); A -= A.mean(0); t = 1 + A @ [0.5, -0.3] + rng.standard_normal(100)
    same_centred = np.allclose(pen(A, t, 10), pen(A, t - 5, 10)); e2 = Q[2]['explain']['text']
    check('l7.q2.F13.explain: "different slopes" against the option\'s own "with centred data the slopes do not depend"', not (re.search(r'different slopes', e2) and same_centred and not re.search(r'uncentred|not centred|unless the features are centred', e2)),
          'with centred features a penalised intercept leaves the slopes unchanged when a constant is taken off the returns; only the forecasts move')
    m3 = Q[3]['feedback']['byKey']['minus']
    check('l7.q3.F16.byKey.minus: "took a third off twice" reads as 0.45 x (2/3)^2 = 0.20', not re.search(r'twice', m3), 'the slip 0.15 is 0.45 x 150/450, the part ridge removes')

def section_l8():
    f = 'l8-setting-to-zero'; S = L(f)['screens']; Q = L(f)['quiz']
    b = np.array([0.6, 0.4, -0.3, 0.12, -0.08, 0.05]); st = lambda v, t: np.sign(v) * np.maximum(abs(v) - t, 0)
    check('l8.s0.canvas-sizes', sorted(float(re.search(r'max\(([\d.]+) - x', fn['expr']).group(1)) for fn in S[0]['canvas']['params']['functions']) == sorted(abs(b)))
    numw('l8.s0', S[0], int((st(b, 0.1) != 0).sum()), {'six': 6, 'three': int((abs(b) > 0.12).sum())}); numw('l8.s1', S[1], st(-0.3, 0.2), {'sign': 0.1, 'away': -0.5, 'zero': 0})
    check('l8.s2.order', S[2]['widget']['answer'] == ['pos', 'neg', 'kink', 'res'])
    rng = np.random.default_rng(81); Z = np.linalg.qr(rng.standard_normal((200, 6)))[0]; Z = np.linalg.qr(Z - Z.mean(0))[0] * math.sqrt(200); y = Z @ b + 0.5 * rng.standard_normal(200) + 1
    ols = LinearRegression().fit(Z, y).coef_
    check('l8.s1.Lasso(alpha)-soft-thresholds-OLS-by-alpha (uncorrelated z-scores; so the objective is RSS/(2n) + alpha |beta|)', np.allclose(Lasso(alpha=0.1, tol=1e-10).fit(Z, y).coef_, st(ols, 0.1), atol=1e-6))
    gr = np.linspace(-2, 2, 400001); check('l8.s2.soft-threshold-minimises-the-one-coefficient-problem', all(abs(gr[np.argmin(0.5 * (gr - v) ** 2 + 0.3 * abs(gr))] - st(v, 0.3)) < 2e-5 for v in (0.8, -0.5, 0.2, -0.3, 0.3)))
    g = lambda x, y_: (x - 0.4) ** 2 + (x - 0.4) * (y_ - 1.6) + (y_ - 1.6) ** 2
    lv = [float(re.search(r'- ([\d.]+)$', fn['implicit']).group(1)) for fn in S[4]['canvas']['params']['functions']]; P4 = {p['id']: (p['x'], p['y']) for p in S[4]['canvas']['state']['points']}
    edge = min((g(a, 1 - abs(a)), a) for a in np.linspace(-1, 1, 20001)); low = min(min((g(a, -(1 - abs(a))), a) for a in np.linspace(-1, 1, 20001)), edge)
    check('l8.s4.key: the diamond is first touched at A', S[4]['widget']['answer'] == ['C1'] and abs(low[1]) < 1e-9 and abs(low[0] - max(lv)) < 1e-9 and P4['C1'] == (0, 1))
    eB = S[4]['feedback']['byKey']['E1']
    check('l8.s4.F17.byKey.E1: B "just inside the outer ellipse"', not (re.search(r'inside the outer ellipse', eB) and g(*P4['E1']) > max(lv)), f'B has level {g(*P4["E1"]):.2f} against the outer ellipse\'s {max(lv)}: it lies outside, which is why its squared error is larger')
    th = np.linspace(0, 2 * math.pi, 400001); cv = g(np.cos(th), np.sin(th)); j = int(np.argmin(cv)); R = S[4]['explain']['canvas']['points']['R']
    check('l8.s4.ridge-touch-point', abs(math.cos(th[j]) - R['x']) < 6e-4 and abs(math.sin(th[j]) - R['y']) < 6e-4)
    X4 = np.array([[1, 0], [0, 1], [-1, 0], [0, -1.0]]); y4 = np.array([2, 1, -2, -1.0])
    check('l8.s6.tiny-case', np.allclose(LinearRegression().fit(X4, y4).coef_, [2, 1]) and Lasso(alpha=0.6).fit(X4, y4).coef_[1] == 0 and Lasso(alpha=0.4).fit(X4, y4).coef_[1] != 0)
    numw('l8.s8', S[8], abs(b).max(), {'inf': 1e6, 'sum': abs(b).sum(), 'small': abs(b).min()})
    amax = abs((Z - Z.mean(0)).T @ (y - y.mean())).max() / 200
    check('l8.s8.alpha-max-formula', (Lasso(alpha=amax * 1.001).fit(Z, y).coef_ == 0).all() and (Lasso(alpha=amax * 0.99).fit(Z, y).coef_ != 0).any())
    choice('l8.s9', S[9], ['r']); numw('l8.s10', S[10], 200 * 0.05, {'zero': 0, 'five': 5, 'one': 20 * 0.05}); choice('l8.s7', S[7], ['right'])
    choice('l8.q0', Q[0], ['zero']); choice('l8.q1', Q[1], ['r']); numw('l8.q2', Q[2], st(-0.45, 0.3), {'sign': 0.15, 'away': -0.75, 'zero': 0})
    Xd = rng.standard_normal((200, 3)); Xd = np.column_stack([Xd, Xd[:, 2]]); yd = Xd[:, 0] + 2 * Xd[:, 2] + rng.standard_normal(200); cl = Lasso(alpha=0.1).fit(Xd, yd).coef_; cr = Ridge(alpha=1).fit(Xd, yd).coef_
    check('l8.q1.duplicate-columns: ridge splits, the lasso loads one copy', abs(cr[2] - cr[3]) < 1e-9 and abs(cl[3]) < 1e-9 and cl[2] > 1)
    tm = [np.mean((Lasso(alpha=a).fit(Z, y).predict(Z) - y) ** 2) for a in (0.01, 0.05, 0.1, 0.2, 0.4)]; check('l8.q0.training-mse-rises-with-alpha', all(tm[k + 1] >= tm[k] for k in range(4)))
    z6 = z12 = 0
    for s in range(300):
        q = np.random.default_rng(8000 + s); a = q.standard_normal(300); c = 0.97 * a + math.sqrt(1 - 0.97 ** 2) * q.standard_normal(300); co = Lasso(alpha=0.1).fit(np.column_stack([a, c]), 0.3 * a + 0.3 * c + 3 * q.standard_normal(300)).coef_
        z6 += co[0] == 0 and co[1] != 0; z12 += co[1] == 0 and co[0] != 0
    check('l8.s7.mc.of-two-near-copies-the-lasso-zeroes-either-one', z6 > 45 and z12 > 45, (z6, z12))
    oos = []; ins = []; passes = []
    for s in range(40):
        q = np.random.default_rng(8500 + s); Xn = q.standard_normal((360, 200)); yn = 3 * q.standard_normal(360)
        for al in np.arange(0.9, 0.2, -0.01):
            co = Lasso(alpha=al).fit(Xn[:240], yn[:240]).coef_
            if (co != 0).sum() >= 5: break
        idx = np.flatnonzero(co); m = LinearRegression().fit(Xn[:240][:, idx], yn[:240]); ins.append(m.score(Xn[:240][:, idx], yn[:240]))
        oos.append(1 - np.mean((m.predict(Xn[240:][:, idx]) - yn[240:]) ** 2) / np.mean((yn[240:] - yn[:240].mean()) ** 2))
        tstat = np.array([np.corrcoef(Xn[:240, k], yn[:240])[0, 1] for k in range(200)]); tstat = tstat * np.sqrt(238 / (1 - tstat ** 2)); passes.append((abs(tstat) > 1.97).sum())
    check('l8.s10.mc.noise-survivors-explain-in-sample-and-fail-out-of-sample', np.mean(ins) > 0.05 and np.mean(oos) < 0, (np.mean(ins), np.mean(oos)))
    check('l8.s10.mc.about-ten-of-200-noise-signals-pass-a-5%-test', 8.5 < np.mean(passes) < 11.5, np.mean(passes))
    check('l8.s3.F18.explain: "every lasso solver" does coordinate descent', not re.search(r'Every lasso solver', S[3]['explain']['text']), 'least-angle regression and proximal-gradient solvers do not cycle one coefficient at a time; scikit-learn\'s Lasso does')
    w = S[6]['widget']; am = "import numpy as np\nfrom sklearn.linear_model import Lasso\ndef first_to_zero(X, y, alphas):\n    coef = Lasso(alpha=alphas[0], max_iter=10000).fit(X, y).coef_\n    return int(np.argmin(np.abs(coef)))\n"
    check('l8.s6.F15.hidden-tests-reject-"smallest coefficient at the first alpha"', first_fail(w, am) != 'pass', 'a program that never walks the grid passes all five hidden tests')

def section_l9():
    f = 'l9-scale-first'; S = L(f)['screens']; Q = L(f)['quiz']
    mr = prelude_ns(f, 'screens', 3)['make_raw']; X, y = mr(2); Xa, ya = X[:300], y[:300]; sd = Xa.std(0)
    raw = Lasso(alpha=0.1, max_iter=100000).fit(Xa, ya); sc = Lasso(alpha=0.1, max_iter=10000).fit(StandardScaler().fit_transform(Xa), ya)
    numw('l9.s0', S[0], raw.coef_[2] * 1000, {'div': raw.coef_[2] / 1000, 'same': raw.coef_[2]})
    T = S[0]['canvas']['params']['rows']; check('l9.s0.table-rows', all(abs(float(T[i][0]) - X[i, 0]) < 0.06 and abs(float(T[i][2].replace(',', '')) - X[i, 2]) < 0.6 for i in range(4)))
    order = ['mom', 'vol', 'size', 'turnover', 'value']; lv = S[1]['canvas']['left']['state']['values']; rv = S[1]['canvas']['right']['state']['values']
    check('l9.s1.bars', all(abs(lv[k] - raw.coef_[i] * sd[i]) < 0.006 and abs(rv[k] - sc.coef_[i]) < 0.006 for i, k in enumerate(order)))
    check('l9.s1.key', S[1]['widget']['answer'] == [max(order, key=lambda k: abs(rv[k] - lv[k]))])
    m_, s_ = float(Xa[:, 2].mean()), float(Xa[:, 2].std()); pr = S[2]['prose']
    check('l9.s2.printed-train-statistics', abs(m_ - 5170) < 5 and abs(s_ - 7410) < 5 and '5,170' in pr and '7,410' in pr, (m_, s_))
    numw('l9.s2', S[2], (12000 - 5170) / 7410, {'nomean': 12000 / 7410, 'zero': 0})
    Zall = StandardScaler().fit_transform(X); leak = np.mean((Ridge(alpha=10).fit(Zall[:300], ya).predict(Zall[300:]) - y[300:]) ** 2)
    scl = StandardScaler().fit(Xa); proper = np.mean((Ridge(alpha=10).fit(scl.transform(Xa), ya).predict(scl.transform(X[300:])) - y[300:]) ** 2)
    e5 = S[5]['explain']['text']; check('l9.s5.printed-pair', f'{leak:.4f}' in e5 and f'{proper:.4f}' in e5 and f'{leak:.4f}' in json.dumps(S[5]['canvas'])); choice('l9.s5', S[5], ['leak'])
    rng = np.random.default_rng(91); Xs = np.column_stack([rng.standard_normal(120), 1000 * rng.standard_normal(120)]); ys = Xs[:, 0] + Xs[:, 1] / 1000 + rng.standard_normal(120); U = Xs * [1, 0.001]; qx = Xs[:20] + 0.3
    same = lambda mk: np.allclose(mk().fit(Xs[20:], ys[20:]).predict(qx), mk().fit(U[20:], ys[20:]).predict(qx * [1, 0.001]), atol=1e-8)
    res = {'ols': same(LinearRegression), 'ridge': same(lambda: Ridge(alpha=10)), 'lasso': same(lambda: Lasso(alpha=0.1)), 'knn': same(lambda: KNeighborsRegressor(n_neighbors=5)), 'tree': same(lambda: DecisionTreeRegressor(max_depth=3, random_state=0))}
    check('l9.s6.key: who changes when units change', set(key_id(S[6])) == {k for k, v in res.items() if not v}, res)
    Fd = np.column_stack([np.ones(300), np.r_[np.ones(30), np.zeros(270)]]); s2 = StandardScaler().fit(Fd); tr2 = s2.transform([[1.0, 1.0], [1.0, 0.0]])
    check('l9.s7.constant-and-dummy', np.allclose(s2.scale_, [1, 0.3]) and np.allclose(tr2, [[0, 3], [0, -1 / 3]])); choice('l9.s7', S[7], ['right'])
    check('l9.s8.alpha-0-pipeline-forecasts-as-raw-OLS', np.allclose(Ridge(alpha=0).fit(scl.transform(Xa), ya).predict(scl.transform(X[300:])), LinearRegression().fit(Xa, ya).predict(X[300:]), atol=1e-6))
    check('l9.s9.order', S[9]['widget']['answer'] == ['def', 'sub', 'ols', 'pen']); choice('l9.s10', S[10], ['right']); choice('l9.q0', Q[0], ['r']); choice('l9.q1', Q[1], ['r'])
    numw('l9.q2', Q[2], (0.016 - 0.006) / 0.004, {'nomean': 0.016 / 0.004, 'mul': (0.016 - 0.006) * 0.004})
    t9 = S[5]['explain']['text'] + ' ' + L(f)['summary']['ideas'][2]
    check('l9.F19.a pipeline "cannot"/"impossible" to leak, without the condition that it is fitted on training rows only', not (re.search(r'the mistake cannot happen|impossible', t9) and not re.search(r'fitted on (the )?training rows|as long as|provided', t9)),
          'a pipeline fitted on all rows, or handed to a search that scores on the test rows, leaks all the same; screen 4 says it correctly')

def section_sets2():
    R = L('review-2')['items']
    numw('r2.0', R[0], 1 - 9.2 / 9.0, {'pos': 0.0222, 'model-base': (9.0 - 9.2) / 9.2, 'flip': 1 - 9.0 / 9.2}); numw('r2.1', R[1], math.comb(8, 2) - 1, {'nosq': 6 + 15, 'bias': 28, 'sq': 36})
    numw('r2.2', R[2], 12 / 60, {'ols': 12 / 40, 'minus': 12 / 20, 'top': 32 / 40}); b = np.array([0.50, -0.20, 0.08, -0.31, 0.14])
    numw('r2.3', R[3], int((abs(b) > 0.15).sum()), {'all': 5, 'pos': int((b > 0.15).sum()), 'two': 2}); choice('r2.4', R[4], ['size']); choice('r2.5', R[5], ['june'])
    numw('r2.6', R[6], 400 / 0.8 - 400, {'eighty': 0.2 * 400, 'twenty': 0.2, 'hundredsixty': 400 / 0.2 - 400}); choice('r2.7', R[7], ['r']); choice('r2.8', R[8], ['pipe'])
    Hh = L('homework-2')['items']
    numw('h2.4', Hh[4], (0.1 ** 2 + 0.2 ** 2) - ((0.5 * 0.8 - 0.4) ** 2 + (0.2 * 0.8) ** 2), {'ols': 4.05, 'ridge': 4 + 0.16 ** 2})
    numw('h2.5', Hh[5], math.hypot(2000 / 8000, 10 / 8), {'raw': math.hypot(2000, 10), 'sum': 0.25 + 1.25}); choice('h2.6', Hh[6], ['en'])
    check('h2.3.order', Hh[3]['widget']['answer'] == ['sort', 'split', 'fit', 'val', 'refit', 'test'])
    I = lambda i, j: H('problems-2', 'items', i, j)
    fcst = lambda x, w, inter=True: 20 + 1.5 * x + 8 * w + (0.5 * x * w if inter else 0); days = [(12, 1, 55), (10, 0, 33), (16, 0, 45), (6, 1, 38)]; yv = np.array([d[2] for d in days], float)
    mse = float(np.mean([(fcst(x, w) - t) ** 2 for x, w, t in days])); car = float(np.mean([(fcst(x, w, False) - t) ** 2 for x, w, t in days])); base = float(np.mean((yv - 40) ** 2))
    numw('p2.0.0', I(0, 0), 2.0, {'weekday': 1.5, 'interaction': 0.5}); numw('p2.0.1', I(0, 1), fcst(12, 1), {'no-interaction': fcst(12, 1, False), 'no-dummy': fcst(12, 1) - 8, 'weekday': fcst(12, 0)})
    numw('p2.0.2', I(0, 2), mse, {'carried': car, 'absolute': np.mean([abs(fcst(x, w) - t) for x, w, t in days]), 'sum': 4 * mse})
    numw('p2.0.3', I(0, 3), base, {'test-mean': yv.var(), 'absolute': np.mean(abs(yv - 40))}); numw('p2.0.4', I(0, 4), 1 - mse / base, {'ratio': mse / base, 'test-mean': 1 - mse / yv.var(), 'carried': 1 - car / base})
    numw('p2.1.0', I(1, 0), 0.9, {'inverse': 100 / 90, 'per-month': 90 / 25}); numw('p2.1.1', I(1, 1), 90 / 120, {'ols': 0.9, 'subtracted': 90 / 80, 'on-top': 110 / 100})
    numw('p2.1.2', I(1, 2), 0.9 / 20.01, {'ols': 90, 'unchanged': 0.75, 'shrunk-units': 0.0075}); numw('p2.1.3', I(1, 3), 45 / (25 + 20), {'unscaled': 0.75, 'variance': 22.5 / (6.25 + 20), 'ols': 45 / 25})
    numw('p2.1.4', I(1, 4), 1.0 / 2, {'times-sd': 2, 'not-converted': 1, 'carried': 0.75 / 2})
    co = np.array([2.0, -1.2, 0.5]); zc = np.array([-0.5, -1.0, 2.0]); st = lambda v, t: np.sign(v) * np.maximum(abs(v) - t, 0); fc = lambda a: 0.2 + st(co, a) @ zc
    numw('p2.2.0', I(2, 0), 0.2 + co @ zc, {'no-intercept': co @ zc, 'sign': 0.2 - 1.0 - 1.2 + 1.0}); numw('p2.2.1', I(2, 1), fc(0.2), {'down': 0.2 + (co - 0.2) @ zc, 'count': 1.4 - 3 * 0.2, 'intercept': fc(0.2) - 0.2})
    g = np.arange(0.2, 2.0, 0.0001); zero = g[np.argmax(np.array([fc(a) for a in g]) <= 1e-9)]
    numw('p2.2.2', I(2, 2), zero, {'straight': 1.4 / 2.5, 'no-intercept': 1.2 / 2.5, 'demand': 0.5}); numw('p2.2.3', I(2, 3), fc(1.0), {'straight': 1.4 - 2.5, 'slope': -2.5 * 0.2, 'ols': 1.4, 'sign': 0.1})
    G = np.array([[50, 40], [40, 50.0]]); r = np.array([60, 30.0]); bo = np.linalg.solve(G, r); br = np.linalg.solve(G + 10 * np.eye(2), r); Hd = np.array([[2, 1], [1, 2], [-2, -1], [1, -1.0]]); yh = np.array([2.0, 1.0, -1.6, 2.5])
    m = lambda bb: float(np.mean((Hd @ bb - yh) ** 2)); sh = bo * 50 / 60; b0 = float(np.mean(yh ** 2))
    numw('p2.3.0', I(3, 0), bo[1], {'alone': 30 / 50, 'swap': bo[0], 'sign': 1.0}); numw('p2.3.1', I(3, 1), br[1], {'factor': sh[1], 'all-entries': np.linalg.solve(G + 10, r)[1], 'ols': bo[1], 'sign': 0.3})
    numw('p2.3.2', I(3, 2), m(br), {'ols': m(bo), 'sse': 4 * m(br), 'carried': m(sh)}); numw('p2.3.3', I(3, 3), 1 - m(br) / b0, {'ratio': m(br) / b0, 'test-mean': 1 - m(br) / yh.var(), 'carried': 1 - m(sh) / b0, 'ols': 1 - m(bo) / b0})

# ------------------------------------------------------------------ level 3
def section_l10():
    f = 'l10-predicting-a-probability'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 9); Xa, ya, Xb, yb = ns['X_train'], ns['y_train'], ns['X_test'], ns['y_test']
    b1, b0 = np.polyfit(Xa[:, 1], ya, 1); g = re.search(r'([\d.]+) - ([\d.]+) \\times', S[0]['prose'])
    check('l10.s0.least-squares-line', abs(b0 - float(g.group(1))) < 6e-4 and abs(-b1 - float(g.group(2))) < 6e-5)
    numw('l10.s0', S[0], 0.472 - 0.0571 * 10, {'sign': 0.099, 'clip': 0}); choice('l10.s1', S[1], ['times-e'])
    numw('l10.s2', S[2], math.log(0.2 / 0.8), {'odds': 0.25, 'lnp': math.log(0.2), 'sign': math.log(4)})
    m = LogisticRegression(C=1.0).fit(Xa, ya); pr3 = S[3]['prose'].replace('−', '-')
    check('l10.s3.fitted-equation', all(k in pr3 for k in ('-1.960', '0.601', '0.536', '0.023')) and abs(m.intercept_[0] + 1.960) < 6e-4 and np.allclose(m.coef_[0], [0.601, -0.536, 0.023], atol=6e-4), (m.intercept_, m.coef_))
    z = -1.960 + 0.601 * 4 - 0.536 * 1.5; numw('l10.s3', S[3], sig(z), {'z': z, 'flip': sig(-z)}); tabw('l10.s4', S[4], [math.exp(0.601), math.exp(-0.536), math.exp(0.023)])
    pa = lambda p: (p / (1 - p) * math.exp(0.601)) / (1 + p / (1 - p) * math.exp(0.601)); o5 = [o for o in S[5]['widget']['options'] if o.get('correct')][0]['text']
    check('l10.s5.key', '0.088' in o5 and '0.646' in o5 and abs(pa(0.05) - 0.088) < 6e-4 and abs(pa(0.5) - 0.646) < 6e-4); check('l10.s6.order', S[6]['widget']['answer'] == ['one', 'prod', 'log', 'loss'])
    pp = m.predict_proba(Xb)[:, 1]; e9 = S[9]['explain']['text']
    h5 = S[5]['hints'][2]['text']; g5 = re.search(r'\$([\d.]+) \\times ([\d.]+) = ([\d.]+)\$', h5)
    check('l10.s5.F29.hint: printed product against its printed factors', (not g5) or round(float(g5.group(1)) * float(g5.group(2)), len(g5.group(3).split('.')[1])) == float(g5.group(3)),
          g5 and f'{g5.group(1)} x {g5.group(2)} = {float(g5.group(1)) * float(g5.group(2)):.5f}, printed {g5.group(3)} (the validator\'s [shown-arithmetic] warning)')
    check('l10.s9.explain-counts', int((pp > 0.5).sum()) == 17 and int(yb.sum()) == 28 and '17' in e9 and '28' in e9 and np.array_equal(m.predict(Xb), (pp > 0.5).astype(int)))
    check('l10.s8.sklearn-log_loss-clips', np.isfinite(sk_log_loss([1, 0], [0.0, 0.0], labels=[0, 1])))
    pd_ = sig(-3.15); numw('l10.s10', S[10], 1e4 * pd_ * 0.6, {'odds': 1e4 * math.exp(-3.15) * 0.6, 'no-lgd': 1e4 * pd_})
    choice('l10.q0', Q[0], ['base']); choice('l10.q1', Q[1], ['diverge']); numw('l10.q2', Q[2], math.exp(-0.536 * 2), {'one': math.exp(-0.536), 'double': 2 * math.exp(-0.536), 'lin': -1.072}); numw('l10.q3', Q[3], 0, {'rate': 30})
    xs = np.r_[np.linspace(1, 4.5, 20), np.linspace(5.5, 9, 20)].reshape(-1, 1); ysep = (xs[:, 0] > 5).astype(int); cf = [LogisticRegression(C=cc, max_iter=20000).fit(xs, ysep).coef_[0, 0] for cc in (1, 1e2, 1e4, 1e6)]
    nll = [float(np.mean(np.log1p(np.exp(-k * abs(xs[:, 0] - 5))))) for k in (1, 10, 100, 1000)]
    check('l10.q1.separable-classes: a steeper curve always fits better, and the fitted slope grows as the penalty is removed', all(nll[k + 1] < nll[k] for k in range(3)) and cf[1] > 1.5 * cf[0] and cf[2] > 1.5 * cf[1], (nll, cf))
    allt = ' '.join(json.dumps(s, ensure_ascii=False) for s in S) + json.dumps(Q, ensure_ascii=False)
    check('l10.F21.convention: `C` is the inverse of the penalty strength, said where `C` first appears', re.search(r'inverse|smaller `?C`? (means|is) a (stronger|heavier)|1/C|larger `?C`? (means|is) a (weaker|lighter)', allt),
          'the lesson says the penalty is "set by `C`, exactly as in level 2", where a larger alpha meant more shrinkage; in scikit-learn a larger C means less')

def section_l11():
    f = 'l11-the-boundary'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 7); yt = np.array(ns['y_test']); pt = np.array(ns['p_test']); yn = np.array(ns['y_train']); pn = np.array(ns['p_train'])
    l10 = prelude_ns('l10-predicting-a-probability', 'screens', 9); m2 = LogisticRegression(C=1.0).fit(l10['X_train'][:, :2], l10['y_train'])
    check('l11.model-is-the-two-feature-fit', abs(m2.intercept_[0] + 1.966) < 6e-4 and np.allclose(m2.coef_[0], [0.602, -0.534], atol=6e-4) and abs(m2.predict_proba(l10['X_test'][:, :2])[:, 1] - pt).max() < 1e-4 and np.array_equal(yt, l10['y_test']))
    cp = S[0]['canvas']['params']; cnt = lambda t: (int((pt >= t).sum()), int(((pt >= t) & (yt == 1)).sum()))
    check('l11.s0.caption-arrays', all(cnt(k / 20) == (cp['flag'][k], cp['tp'][k]) for k in range(21))); choice('l11.s0', S[0], ['right'])
    bd = lambda t, x: (math.log(t / (1 - t)) + 1.966 - 0.602 * x) / (-0.534); shift = bd(0.3, 4) - bd(0.5, 4)
    check('l11.s0.F22.hint: the line moves "down and left" as t falls to 0.3', not (re.search(r'down and left', S[0]['hints'][2]['text']) and shift > 0), f'at leverage 4 the boundary sits at cover {bd(0.5, 4):.2f} for t = 0.5 and {bd(0.3, 4):.2f} for t = 0.3: it moves up (and left)')
    numw('l11.s1', S[1], math.log(0.3 / 0.7), {'p': 0.3, 'lnp': math.log(0.3), 'sign': math.log(7 / 3)})
    cc = lambda t: (int(((pt >= t) & (yt == 1)).sum()), int(((pt >= t) & (yt == 0)).sum()), int(((pt < t) & (yt == 1)).sum())); cost = lambda t, y_=yt, p_=pt: int(((p_ >= t) & (y_ == 0)).sum()) * 2000 + int(((p_ < t) & (y_ == 1)).sum()) * 50000
    tabw('l11.s2', S[2], [cc(0.3)[1], cc(0.3)[2], cc(0.5)[1], cc(0.5)[2], cc(0.7)[1], cc(0.7)[2]]); tabw('l11.s3', S[3], [cost(0), cost(0.3), cost(0.5), cost(0.7), cost(1)])
    check('l11.s4.order', S[4]['widget']['answer'] == ['lend', 'refuse', 'cmp', 'solve']); grid = [i / 100 for i in range(101)]
    bt = min(grid, key=lambda t: (cost(t), t)); bn = min(grid, key=lambda t: (cost(t, yn, pn), t)); pr5 = S[5]['prose']
    check('l11.s5.printed-thresholds-and-costs', bt == 0.15 and cost(bt) == 92000 and bn == 0.04 and cost(bn) == 94000 and '92,000' in pr5 and '94,000' in pr5 and '0.15' in pr5 and '0.04' in pr5); choice('l11.s5', S[5], ['honest'])
    k1 = KNeighborsClassifier(n_neighbors=1).fit(l10['X_train'][:, :2], l10['y_train']); mk = int((k1.predict(l10['X_test'][:, :2]) != yt).sum()); ml = int(((pt >= 0.5).astype(int) != yt).sum())
    o6 = [o for o in S[6]['widget']['options'] if o.get('correct')][0]['text']; check('l11.s6.key: mistakes on the 100 test loans', f'{ml} mistakes against {mk}' in o6, (ml, mk))
    numw('l11.s9', S[9], 300 / 500, {'swap': 200 / 500, 'half': 0.5})
    e9 = S[9]['explain']['text']
    check('l11.s9.F23.explain: "the bank\'s rule again with a missed trade costing nothing"', not re.search(r'missed trade costing nothing', e9), f'in t = c_FP/(c_FP + c_FN) a missed winner must cost the 200 it would have made: 300/(300 + 200) = 0.6; with c_FN = 0 the rule gives t = 1')
    numw('l11.q0', Q[0], 150 / 6150, {'swap': 6000 / 6150, 'ratio': 150 / 6000}); choice('l11.q1', Q[1], ['parab']); choice('l11.q2', Q[2], ['lend-all']); choice('l11.q3', Q[3], ['equal'])
    rng = np.random.default_rng(111); p = rng.beta(1, 6, 400000); yy = rng.uniform(size=p.size) < p; ts = np.arange(0.005, 0.3, 0.0025); cs = [np.sum((p >= t) & ~yy) * 2000 + np.sum((p < t) & yy) * 50000 for t in ts]
    check('l11.s4.mc.calibrated-p: the cheapest threshold is c_FP/(c_FP + c_FN)', abs(ts[int(np.argmin(cs))] - 2000 / 52000) < 0.012, ts[int(np.argmin(cs))])
    gaps = []
    for s in range(300):
        q = np.random.default_rng(11100 + s); pa = q.beta(1.2, 4, 300); ya_ = q.uniform(size=300) < pa; c_ = lambda t, i: np.sum((pa[i] >= t) & ~ya_[i]) * 2000 + np.sum((pa[i] < t) & ya_[i]) * 50000
        a, b_, c2 = np.arange(100), np.arange(100, 200), np.arange(200, 300); tb = min(grid, key=lambda t: c_(t, a)); gaps.append(c_(tb, b_) - c_(tb, a))
    check('l11.s5.mc.a-threshold-tuned-on-100-loans-costs-more-on-the-next-100', np.mean(gaps) > 0, np.mean(gaps))

def section_l12():
    f = 'l12-accuracy-not-enough'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 7); yt = np.array(ns['y_test']); pt = np.array(ns['p_test'])
    mm = LogisticRegression(C=1.0).fit(np.column_stack([ns['lev'], ns['cover']])[:1000], ns['default'][:1000])
    check('l12.scores-come-from-a-fit-on-the-first-1000-firms', abs(mm.intercept_[0] + 3.703) < 6e-4 and np.allclose(mm.coef_[0], [1.210, -0.765], atol=6e-4) and yt.sum() == 50)
    cm = lambda t: (int(((pt >= t) & (yt == 1)).sum()), int(((pt >= t) & (yt == 0)).sum()), int(((pt < t) & (yt == 1)).sum()), int(((pt < t) & (yt == 0)).sum()))
    numw('l12.s0', S[0], 950 / 1000, {'five': 0.05, 'half': 0.5}); tp, fp, fn, tn = cm(0.5); check('l12.s0.explain-94.9%', (tp + tn) / 1000 == 0.949 and '94.9%' in S[0]['explain']['text'])
    tp, fp, fn, tn = cm(0.1); check('l12.s1.prose-counts', tp + fp == 150 and tp == 29); tabw('l12.s1', S[1], [fp, fn, tn]); pr_, rc = tp / (tp + fp), tp / (tp + fn); tabw('l12.s2', S[2], [pr_, rc, 2 * pr_ * rc / (pr_ + rc)])
    cp = S[3]['canvas']['params']; ok = True
    for k, t in enumerate(cp['TS']):
        a, b, c, d = cm(t); ok &= cp['NF'][k] == a + b and abs(cp['TY'][k] - a / 50) < 6e-5 and abs(cp['FX'][k] - b / 950) < 6e-5 and abs(cp['PR'][k] - (a / (a + b) if a + b else 0)) < 6e-5
    check('l12.s3.ROC-slider-arrays', ok); choice('l12.s3', S[3], ['right'])
    rows = S[4]['canvas']['params']['rows']; dfl = [float(r[0]) for r in rows if r[0]]; sv = [float(r[1]) for r in rows if r[1]]; wins = sum(a > b for a in dfl for b in sv)
    numw('l12.s4', S[4], wins / (len(dfl) * len(sv)), {'per-firm': sum(all(a > b for b in sv) for a in dfl) / len(dfl), 'count': wins})
    auc = roc_auc_score(yt, pt); mw = sum((a > b) + 0.5 * (a == b) for a in pt[yt == 1] for b in pt[yt == 0]) / (50 * 950)
    check('l12.s4.AUC-is-the-pair-share-is-the-area', abs(auc - mw) < 1e-12 and abs(auc - 0.828) < 6e-4 and '0.828' in S[4]['explain']['text'])
    A = cm(0.3); B = cm(0.05); pA, rA = A[0] / (A[0] + A[1]), A[0] / 50; pB, rB = B[0] / (B[0] + B[1]), B[0] / 50; f1 = lambda p, r: 2 * p * r / (p + r)
    check('l12.s5.the-two-reports-are-t-0.3-and-t-0.05', abs(pA - 0.38) < 0.006 and abs(rA - 0.16) < 1e-9 and abs(pB - 0.12) < 0.006 and abs(rB - 0.78) < 1e-9 and abs(f1(pA, rA) - 0.23) < 0.006 and abs(f1(pB, rB) - 0.21) < 0.006); choice('l12.s5', S[5], ['cant'])
    whyA = [o for o in S[5]['widget']['options'] if o['id'] == 'a'][0]['why']; PR = cp['PR']; drops = [(cp['TS'][k], PR[k], cp['TS'][k + 1], PR[k + 1]) for k in range(len(PR) - 2) if PR[k + 1] < PR[k]]
    check('l12.s5.F24.option-a-why: "a higher threshold always raises precision"', not (re.search(r'always raises precision', whyA) and drops), f'on the lesson\'s own slider precision falls as t rises, for example {drops[:3]}')
    numw('l12.s6', S[6], 0.05, {'half': 0.5, 'one': 1}); rng = np.random.default_rng(121)
    check('l12.s6.mc.a-random-ranking-has-precision-equal-to-the-base-rate', abs(np.mean([yt[rng.permutation(1000)[:150]].mean() for _ in range(4000)]) - 0.05) < 0.002)
    fpr, tpr, thr = roc_curve(yt, pt); nd = len(set(pt.tolist())); e8 = S[8]['explain']['text']
    check('l12.s8.F25.explain: roc_curve "returns the same points for every distinct score"', not (re.search(r'for every distinct score', e8) and len(thr) < nd and not re.search(r'drop_intermediate', e8)), f'roc_curve returns {len(thr)} points for {nd} distinct scores (drop_intermediate=True by default)')
    full = roc_curve(yt, pt, drop_intermediate=False); mine = {(round(int(((pt >= t) & (yt == 0)).sum()) / 950, 12), round(int(((pt >= t) & (yt == 1)).sum()) / 50, 12)) for t in set(pt.tolist())}
    check('l12.s8.roc_curve(drop_intermediate=False)-gives-our-points', mine <= {(round(a, 12), round(b, 12)) for a, b in zip(full[0], full[1])})
    numw('l12.s10', S[10], 11 / 40, {'prec': 11 / 20, 'fires': 20 / 1000}); check('l12.s10.standard-error', abs(math.sqrt(0.55 * 0.45 / 20) - 0.11) < 0.006)
    numw('l12.q0', Q[0], 1, {'half': 0.5}); choice('l12.q1', Q[1], ['rank']); numw('l12.q2', Q[2], 49 / 50, {'two': 0.02}); choice('l12.q3', Q[3], ['right']); check('l12.q3.counts', B[0] + B[1] == 313 and B[0] == 39 and B[1] == 274)
    check('l12.AUC-is-unchanged-by-a-rising-transform', abs(roc_auc_score(yt, pt ** 3) - auc) < 1e-12)

def section_l13():
    f = 'l13-calibration'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 7); Xa, ya, Xb = ns['X_train'], ns['y_train'], ns['X_test']; yt = np.array(ns['y_test']); pl = np.array(ns['p_logit'])
    mm = LogisticRegression(C=1.0).fit(Xa, ya); check('l13.p_logit-is-the-fit-on-the-training-loans', abs(mm.intercept_[0] + 2.161) < 6e-4 and np.allclose(mm.coef_[0], [0.647, -0.605], atol=6e-4))
    k3 = KNeighborsClassifier(n_neighbors=3).fit(Xa, ya).predict_proba(Xb)[:, 1]; one = np.isclose(k3, 1); pr0 = S[0]['prose']
    check('l13.s0.prose-counts', one.sum() == 48 and yt[one].sum() == 33 and '48' in pr0 and '33' in pr0); numw('l13.s0', S[0], 33 / 48, {'one': 1, 'rest': 15 / 48})
    def bins(p, n):
        out = []
        for i in range(n):
            s = (np.minimum((p * n).astype(int), n - 1) == i)
            out.append((p[s].mean(), yt[s].mean(), int(s.sum()), int(yt[s].sum())) if s.sum() else None)
        return out
    bl = bins(pl, 5); cp = S[1]['canvas']['params']
    check('l13.s1.reliability-dots', np.allclose([b[0] for b in bl], cp['PX'][0], atol=6e-5) and np.allclose([b[1] for b in bl], cp['PY'][0], atol=6e-5) and np.allclose([yt[np.isclose(k3, v)].mean() for v in (0, 1 / 3, 2 / 3, 1)], cp['PY'][1][:4], atol=6e-5)); choice('l13.s1', S[1], ['knn'])
    tabw('l13.s2', S[2], [bl[0][3] / bl[0][2], bl[2][3] / bl[2][2], bl[4][3] / bl[4][2]]); check('l13.s2.within-0.08', max(abs(b[0] - b[1]) for b in bl) < 0.08)
    numw('l13.s3', S[3], np.mean([(0.9 - 1) ** 2, 0.2 ** 2, 0.6 ** 2, 0.1 ** 2]), {'sum': 0.42, 'abs': np.mean([0.1, 0.2, 0.6, 0.1])})
    br = lambda p: float(np.mean((p - yt) ** 2)); k5 = KNeighborsClassifier(n_neighbors=5).fit(Xa, ya).predict_proba(Xb)[:, 1]
    check('l13.printed-Brier-scores', abs(br(pl) - 0.134) < 6e-4 and abs(br(k3) - 0.177) < 6e-4 and abs(br(k5) - 0.160) < 6e-4 and abs(br(pl ** 3) - 0.177) < 6e-4 and abs(br(np.full(1000, 0.233)) - 0.182) < 6e-4 and abs(roc_auc_score(yt, pl) - 0.818) < 6e-4)
    ob = yt.mean(); rel = sum(b[2] * (b[0] - b[1]) ** 2 for b in bl) / 1000; resn = sum(b[2] * (b[1] - ob) ** 2 for b in bl) / 1000; pbin = np.array([bl[min(int(v * 5), 4)][0] for v in pl])
    check('l13.s3.Murphy-decomposition (binned forecasts)', abs(br(pbin) - (rel - resn + ob * (1 - ob))) < 1e-12); choice('l13.s4', S[4], ['vote'])
    b3 = bins(pl ** 3, 5); numw('l13.s5', S[5], b3[1][1], {'trust': 0.3}); check('l13.s5.71-loans-43-defaults', b3[1][2] == 71 and b3[1][3] == 43); choice('l13.s6', S[6], ['useless'])
    cal = CalibratedClassifierCV(KNeighborsClassifier(n_neighbors=5), method='isotonic', cv=5).fit(Xa, ya).predict_proba(Xb)[:, 1]
    base = KNeighborsClassifier(n_neighbors=5).fit(Xa, ya); iso = IsotonicRegression(out_of_bounds='clip').fit(base.predict_proba(Xa)[:, 1], ya).predict(base.predict_proba(Xb)[:, 1])
    check('l13.s7.calibration-on-held-out-folds-beats-calibration-on-training-predictions', br(cal) < br(k5) and br(cal) < br(iso), (br(k5), br(cal), br(iso)))
    pt_, pp_ = calibration_curve([0, 1, 1, 0], [0.2, 0.2, 0.7, 0.9], n_bins=5); check('l13.s8.calibration_curve-puts-an-edge-in-the-lower-bin', len(pt_) == 3 and abs(pp_[0] - 0.2) < 1e-12 and abs(pt_[0] - 0.5) < 1e-12)
    G = lambda fr, p=0.55: p * math.log(1 + fr) + (1 - p) * math.log(1 - fr)
    numw('l13.s10', S[10], G(0.30), {'cal': G(0.10), 'model-p': G(0.30, 0.65), 'sign': -G(0.30)}); check('l13.s10.Kelly-stake-maximises-growth', abs(max(np.arange(0, 0.5, 0.001), key=G) - 0.10) < 1.5e-3)
    rng = np.random.default_rng(131); w = np.where(rng.uniform(size=(2000, 2000)) < 0.55, math.log(1.3), math.log(0.7)).mean(axis=1)
    check('l13.s10.mc.staking-0.30-shrinks-capital', abs(w.mean() - G(0.30)) < 0.001 and (w < 0).mean() > 0.95)
    choice('l13.q0', Q[0], ['cant']); choice('l13.q1', Q[1], ['overfit']); numw('l13.q2', Q[2], (0.04 + 0.09 + 0.25) / 3, {'sum': 0.38}); choice('l13.q3', Q[3], ['cal'])

def section_l14():
    f = 'l14-up-or-down'; S = L(f)['screens']; Q = L(f)['quiz']
    ns = prelude_ns(f, 'screens', 3); ret = ns['returns']; X, y = ns['make_features'](ret)
    up = sum(v > 0 for v in ret[750:]); numw('l14.s0', S[0], up / 250, {'coin': 0.5, 'down': 1 - up / 250}); check('l14.s0.135-up-days', up == 135 and sum(y[730:]) == 135)
    bars = list(S[1]['canvas']['state']['values'].values()); tabw('l14.s1', S[1], [bars[5], sum(bars[1:6]), int(bars[6] > 0)])
    comp = 100 * (np.prod([1 + v / 100 for v in bars[1:6]]) - 1); cell = [c for c in S[1]['widget']['rows'][5] if isinstance(c, dict)][1]
    stated = S[1]['prose'] + ' ' + S[1]['question'] + ' ' + ' '.join(S[1]['widget']['columns'])
    check('l14.s1.F26.convention: the 5-day return is a sum of daily returns', near(comp, cell['answer'], tolv(cell['tol'], cell['answer'])) or re.search(r'\bsum\b|add(s|ing|ed)? (up )?the|added up', stated),
          f'compounding days 2 to 6 gives {comp:.3f}%, outside the key {cell["answer"]} ± {cell["tol"]["abs"]}; only the hint says the returns are added')
    mdl = make_pipeline(StandardScaler(), LogisticRegression(C=1.0)).fit(X[:730], y[:730]); pred = mdl.predict(X[730:]); hits = int((pred == np.array(y[730:])).sum())
    check('l14.s3.140-hits', hits == 140 and '140' in S[3]['explain']['text'])
    numw('l14.s4', S[4], math.sqrt(0.25 / 250), {'var': 0.25 / 250, 'n': 0.5 / 250}); se = math.sqrt(0.54 * 0.46 / 250)
    numw('l14.s5', S[5], 0.02 / se, {'coin': 0.06 / math.sqrt(0.25 / 250)})
    p7 = prelude_ns(f, 'screens', 7); sg = np.array(p7['signal_test']); rt = np.array(p7['ret_test']); pos = np.r_[0, sg]; cost = 0.001 * abs(np.diff(pos)).sum(); ser = {s['id']: s['values'][-1] for s in S[6]['canvas']['params']['series']}
    check('l14.s6.P&L-lines', np.allclose(rt, ret[750:]) and np.array_equal(sg, np.where(pred == 1, 1, -1)) and abs(1e6 * (sg @ rt) - ser['g']) < 1 and abs(1e6 * (sg @ rt - cost) - ser['n']) < 1 and abs(1e6 * (rt.sum() - 0.001) - ser['l']) < 1 and int((np.diff(pos) != 0).sum()) == 63)
    choice('l14.s6', S[6], ['long']); choice('l14.s8', S[8], ['right']); check('l14.s8.option-1.27', abs(0.04 / math.sqrt(0.25 / 250) - 1.27) < 0.006)
    numw('l14.s9', S[9], 4 * 0.25 / 0.02 ** 2, {'one-se': 0.25 / 0.02 ** 2, 'year': 250}); numw('l14.s10', S[10], 0.02 / math.sqrt(0.515 * 0.485 / 750), {'coin': 0.035 / math.sqrt(0.25 / 750)})
    choice('l14.q0', Q[0], ['leak']); numw('l14.q1', Q[1], 0.03 / math.sqrt(0.25 / 250), {'se': math.sqrt(0.25 / 250)}); choice('l14.q2', Q[2], ['none']); choice('l14.q3', Q[3], ['leak'])
    rng = np.random.default_rng(141); hr = (rng.uniform(size=(20000, 250)) < 0.54).mean(axis=1)
    check('l14.s4.mc.standard-error-of-a-hit-rate', abs(hr.std() - se) < 0.0006); check('l14.s9.mc.a-52%-hit-rate-clears-two-SE-about-half-the-time-at-2,500-days', 0.4 < ((rng.uniform(size=(4000, 2500)) < 0.52).mean(axis=1) > 0.5 + 2 * math.sqrt(0.25 / 2500)).mean() < 0.6)
    sim = ns['simulate']; ups0 = np.mean([np.mean(np.array(sim(1000, 900 + s, mu=0.0)) > 0) for s in range(40)]); ups = np.mean([np.mean(np.array(sim(1000, 900 + s)) > 0) for s in range(40)])
    check('l14.s8.mc.zero-drift-gives-about-half-up-days; drift-0.04%-gives-more', abs(ups0 - 0.5) < 0.01 and 0.505 < ups < 0.53, (ups0, ups))
    # shuffled 5-fold cross-validation against blocked folds on the lesson's own process and model
    sh = []; bl = []
    for s in range(120):
        Xs, ys = ns['make_features'](sim(1000, 3000 + s)); Xs = np.array(Xs); ys = np.array(ys); mk = lambda: make_pipeline(StandardScaler(), LogisticRegression(C=1.0))
        sh.append(cross_val_score(mk(), Xs, ys, cv=KFold(5, shuffle=True, random_state=s)).mean()); bl.append(cross_val_score(mk(), Xs, ys, cv=KFold(5, shuffle=False)).mean())
    d = np.array(sh) - np.array(bl); infl = d.mean(); se_d = d.std() / math.sqrt(len(d)); q0 = json.dumps(Q[0], ensure_ascii=False)
    check('l14.q0.F27.shuffled folds "leak the future" through overlapping features (one-day labels)', infl > 3 * se_d or not re.search(r'overlapping features leak the future', q0),
          f'shuffled minus blocked 5-fold accuracy on 120 simulated series: {infl:+.4f} (se {se_d:.4f}); with one-day labels and near-independent returns there is nothing for the overlap to carry')
    r3 = json.dumps(L('review-3')['items'][9], ensure_ascii=False)
    check('r3.9.F27.same-mechanism', infl > 3 * se_d or not re.search(r'the future leaks in', r3), 'as l14.q0')
    w = S[3]['widget']; lk = "import numpy as np\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.preprocessing import StandardScaler\ndef direction_hit_rate(returns, n_train):\n    X, y = make_features(returns)\n    Z = StandardScaler().fit_transform(np.array(X))\n    m = LogisticRegression(C=1.0).fit(Z[:n_train], y[:n_train])\n    p = m.predict(Z[n_train:]); t = y[n_train:]\n    return (round(sum(int(a == b) for a, b in zip(p, t)) / len(t), 4), round(sum(t) / len(t), 4))\n"
    check('l14.s3.F15.hidden-tests-reject-a-scaler-fitted-on-every-row', first_fail(w, lk) != 'pass', 'the leak changes no hit rate at 4 places, so the three hidden tests pass it')

def section_sets3():
    R = L('review-3')['items']
    numw('r3.0', R[0], sig(0.8), {'odds': math.exp(0.8), 'z': 0.8}); od = 0.25 * math.exp(0.3); numw('r3.1', R[1], od / (1 + od), {'add': 0.5, 'ratio-p': 0.2 * math.exp(0.3)})
    numw('r3.2', R[2], 1000 / 10000, {'ratio': 1000 / 9000, 'swap': 0.9, 'half': 0.5}); choice('r3.3', R[3], ['right']); numw('r3.4', R[4], 10 / 40, {'recall': 10 / 25, 'all': 10 / 2000}); choice('r3.5', R[5], ['flip'])
    numw('r3.6', R[6], 0.1 * 0.9 ** 2 + 0.9 * 0.1 ** 2, {'zero': 0, 'one': 0.81}); choice('r3.7', R[7], ['held']); numw('r3.8', R[8], 0.03 / math.sqrt(0.52 * 0.48 / 400), {'coin': 0.05 / math.sqrt(0.25 / 400)}); choice('r3.9', R[9], ['time'])
    Hh = L('homework-3')['items']
    check('h3.2.order', Hh[2]['widget']['answer'] == ['a', 'b', 'c', 'd', 'e']); check('h3.3.order', Hh[3]['widget']['answer'] == ['split', 'fit', 'tune', 'score', 'base'])
    numw('h3.5', Hh[5], 3000 / 33000, {'ratio': 0.1, 'swap': 30000 / 33000}); o3 = math.exp(1.2) / 9; o1 = math.exp(0.4) / 9
    numw('h3.6', Hh[6], o3 / (1 + o3), {'add': 0.1 + 1.2, 'once': o1 / (1 + o1), 'ratio-p': 0.1 * math.exp(1.2)}); numw('h3.7', Hh[7], 4 * 0.51 * 0.49 / 0.02 ** 2, {'one': 0.51 * 0.49 / 0.02 ** 2, 'coin': 4 * 0.25 / 0.03 ** 2})
    G = lambda fr, p=0.58: p * math.log(1 + fr) + (1 - p) * math.log(1 - fr); numw('h3.8', Hh[8], G(0.4), {'kelly': G(0.16), 'model': G(0.4, 0.70), 'sign': -G(0.4)})
    md = Hh[4]['model']; check('h3.4.model-answer-figures', '97%' in md and abs(3 / 31 - 0.10) < 0.006 and abs(math.sqrt(0.25 / 30) - 0.09) < 0.006)
    I = lambda i, j: H('problems-3', 'items', i, j); z = lambda d, v: 1.4 - 0.9 * d + 0.5 * v
    numw('p3.0.0', I(0, 0), sig(z(2, 1)), {'log-odds': z(2, 1), 'sign': sig(-z(2, 1)), 'odds': math.exp(z(2, 1))}); numw('p3.0.1', I(0, 1), math.exp(-0.9), {'beta': -0.9, 'reciprocal': math.exp(0.9), 'prob': sig(-0.9)})
    oo = 0.525 / 0.475 * 0.407; oc = 0.475 / 0.525 * 0.407
    numw('p3.0.2', I(0, 2), sig(z(3, 1)), {'prob-times': 0.525 * 0.407, 'odds': oo, 'carried': oc / (1 + oc)}); numw('p3.0.3', I(0, 3), 120 / 150, {'swapped': 30 / 150, 'ratio': 4, 'half': 0.5})
    numw('p3.0.4', I(0, 4), (1.9 - math.log(4)) / 0.9, {'t-as-z': (1.9 - 0.8) / 0.9, 'carried': (1.9 - math.log(0.25)) / 0.9, 'no-log': (1.9 - 4) / 0.9})
    numw('p3.1.0', I(1, 0), 24 / 100, {'recall': 24 / 40, 'all': 24 / 800}); numw('p3.1.1', I(1, 1), 24 / 40, {'precision': 0.24, 'flag-rate': 100 / 800})
    numw('p3.1.2', I(1, 2), (24 + 760 - 76) / 800, {'always-no': 760 / 800, 'no-fp': (24 + 760) / 800, 'hits-only': 24 / 800}); numw('p3.1.3', I(1, 3), 0.40 - 0.24, {'recall': 0.40 - 0.60, 'base': 0.40 - 0.05})
    gu = abs(0.04 - 16 / 700); numw('p3.1.4', I(1, 4), 0.125 * 0.16 + 0.875 * gu, {'unweighted': (0.16 + gu) / 2, 'flagged-only': 0.125 * 0.16, 'carried': 0.125 * 0.35 + 0.875 * gu})
    numw('p3.2.0', I(2, 0), 99 / 150, {'recall': 99 / 143, 'base': 143 / 260}); numw('p3.2.1', I(2, 1), 165 / 260, {'up-only': 99 / 260, 'precision': 0.66, 'down-calls': 66 / 110})
    numw('p3.2.2', I(2, 2), (0.635 - 0.55) / math.sqrt(0.55 * 0.45 / 260), {'coin': 0.135 / math.sqrt(0.25 / 260), 'own-rate': 0.085 / math.sqrt(0.635 * 0.365 / 260), 'no-root': 0.085 / math.sqrt(0.2475)})
    check('p3.2.2.unrounded-hit-rate-also-inside-the-band', near((165 / 260 - 0.55) / math.sqrt(0.55 * 0.45 / 260), 2.75, 0.011))
    numw('p3.2.3', I(2, 3), 70 * 0.0003 * 2e6, {'one-unit': 70 * 0.00015 * 2e6, 'per-flip': 600}); numw('p3.2.4', I(2, 4), 50000 - 42000, {'carried': 50000 - 21000, 'gross': 50000})
    p = sig(-3.0 + 0.8 * 2.5); numw('p3.3.0', I(3, 0), p, {'log-odds': -1.0, 'odds': math.exp(-1), 'sign': sig(1)}); numw('p3.3.1', I(3, 1), 6000 / 24000, {'swapped': 0.75, 'miss-only': 6000 / 18000})
    numw('p3.3.2', I(3, 2), 18 / 100, {'did-not': 0.82, 'gap': 0.29 - 0.18}); numw('p3.3.3', I(3, 3), 0.82 * 6000, {'model-p': (1 - p) * 6000, 'spike': 0.18 * 6000, 'not-hedge': 0.18 * 18000})
    numw('p3.3.4', I(3, 4), 100 * (4920 - 3240), {'per-day': 1680, 'model-p': 100 * ((1 - p) * 6000 - p * 18000), 'carried': 100 * (1080 - 3240)})

def section_np_alias():
    # F28: a correct solution that does not itself import NumPy fails the tests whose call text uses `np`
    for f, lst, i, h in code_widgets():
        w = h['widget']
        if 'import numpy as np' in w.get('prelude', ''): continue
        uses = any(re.search(r'\bnp\.', c.get('call', '') + c.get('setup', '')) for c in w['tests'])
        if uses and re.search(r'import numpy as np', w['starter']) and (f, i) in (('l1-predict-or-explain', 4), ('l3-bias-variance', 6)):
            pure = {'l1-predict-or-explain': "def mse(y, yhat):\n    return sum((float(a) - float(b)) ** 2 for a, b in zip(y, yhat)) / len(y)\ndef mae(y, yhat):\n    return sum(abs(float(a) - float(b)) for a, b in zip(y, yhat)) / len(y)\n",
                    'l3-bias-variance': "def decompose(true_f, preds, noise_var):\n    p = [float(v) for v in preds]; m = sum(p) / len(p); b2 = (m - true_f) ** 2; v = sum((q - m) ** 2 for q in p) / len(p)\n    return round(b2, 4), round(v, 4), round(b2 + v + noise_var, 4)\n"}[f]
            check(f'{f}.{lst}{i}.F28.a-correct-pure-Python-solution-passes', first_fail(w, pure) == 'pass', f'a correct solution with no `import numpy as np` first fails {first_fail(w, pure)}: the hidden test calls np.array itself and the widget has no prelude')

SECTIONS = [section_code, section_l1, section_l2, section_l3, section_l4, section_sets1, section_l5, section_l6, section_l7, section_l8, section_l9, section_sets2,
            section_l10, section_l11, section_l12, section_l13, section_l14, section_sets3, section_np_alias]
if __name__ == '__main__':
    for s in SECTIONS:
        try: s()
        except Exception as e:
            import traceback; check(s.__name__ + '.ran', False, traceback.format_exc().strip().splitlines()[-1] + ' @ ' + traceback.format_exc().strip().splitlines()[-3].strip())
    bad = [r for r in RES if not r[1]]
    mc = sum(1 for r in RES if '.mc.' in r[0])
    print(f'{len(RES)} checks ({mc} Monte Carlo), {len(RES) - len(bad)} pass, {len(bad)} fail')
    sys.exit(1 if bad else 0)
