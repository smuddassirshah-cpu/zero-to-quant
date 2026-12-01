#!/usr/bin/env python3
"""Concept checks for stat-learning L1 to L3, audit round 2 (blind).

Every check loads the content file, pulls the string or value at its JSON path and tests it against a
recomputation, a derivation or a seeded Monte Carlo run. One line per failure, one count line at the end.
Exit 0 only when every check passes. A check that fails because the content is wrong stays failing
(it is a finding in docs/reviews/audit-stat-learning-1-3-r2.md). NOTE lines are measurements behind
`imprecise` findings; they do not fail the run.

Run from the repo root:  python docs/reports/stat-learning-L1-3-concepts-r2.py
Needs NumPy and scikit-learn 1.6 (the session venv). About two minutes.
"""
import ast
import json
import math
import os
import re
import sys
import warnings

import numpy as np

warnings.simplefilter('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', 'app', 'content', 'courses', 'stat-learning'))
_docs = {}
FAILS, NOTES, COUNT = [], [], [0]


def doc(name):
    if name not in _docs:
        with open(os.path.join(ROOT, name + '.json'), encoding='utf-8') as fh:
            _docs[name] = json.load(fh)
    return _docs[name]


def at(name, path):
    """Value at a JSON path such as screens[0].widget.options[1].why"""
    o = doc(name)
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o


def check(cid, ok, msg):
    COUNT[0] += 1
    if not ok:
        FAILS.append(cid)
        print(f'FAIL {cid}: {msg}')


def note(cid, msg):
    NOTES.append(cid)
    print(f'NOTE {cid}: {msg}')


def nums(s):
    return [float(x.replace(',', '').replace('−', '-')) for x in re.findall(r'[-−]?\d[\d,]*\.?\d*', s)]


def close(a, b, tol):
    return abs(a - b) <= tol


def opt(name, path, oid):
    return next(o for o in at(name, path) if o['id'] == oid)


def wrongv(name, path, wid):
    return next(w for w in at(name, path) if w['id'] == wid)['value']


# ---------------------------------------------------------------- test harness for code widgets
def _same(a, b, cmp):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_same(x, y, cmp) for x, y in zip(a, b))
    if cmp == 'isclose' and isinstance(a, (int, float, np.floating, np.integer)) and isinstance(b, (int, float)):
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-12)
    try:
        return bool(a == b)
    except Exception:
        return False


def first_fail(widget, source):
    """1-based index of the first hidden test a program fails (None if it passes all)."""
    for i, t in enumerate(widget['tests'], 1):
        ns = {}
        try:
            exec(widget.get('prelude', ''), ns)
            exec(source, ns)
            if t.get('setup'):
                exec(t['setup'], ns)
            got = eval(t['call'], ns)
            exp = ast.literal_eval(t['expect'])
            if not _same(got, exp, t.get('compare', 'equal')):
                return i
        except Exception:
            return i
    return None


def code_widgets(name):
    d = doc(name)
    out = []
    for key in ('screens', 'quiz', 'items'):
        for i, s in enumerate(d.get(key, [])):
            w = s.get('widget')
            if isinstance(w, dict) and w.get('kind') == 'code':
                out.append((f'{key}[{i}]', s, w))
    return out


LESSONS = ['l1-predict-or-explain', 'l2-training-error-lies', 'l3-bias-variance', 'l4-nearest-neighbours',
           'l5-linear-as-learner', 'l6-making-features', 'l7-shrinking', 'l8-setting-to-zero', 'l9-scale-first',
           'l10-predicting-a-probability', 'l11-the-boundary', 'l12-accuracy-not-enough', 'l13-calibration',
           'l14-up-or-down']


def section_code():
    # every authored mutant first fails the test it names; every byKey test-N line is reached by a mutant
    for name in LESSONS + ['homework-1', 'homework-2', 'homework-3']:
        for where, scr, w in code_widgets(name):
            check(f'{name}:{where}:solution', first_fail(w, w['solution']) is None, 'solution fails a hidden test')
            check(f'{name}:{where}:starter', first_fail(w, w['starter']) is not None, 'starter passes every hidden test')
            reached = set()
            for j, m in enumerate(w.get('mutants', [])):
                ff = first_fail(w, m['source'])
                reached.add(ff)
                check(f'{name}:{where}:mutant{j}', ff == m['test'], f'mutant "{m.get("symptom")}" first fails test {ff}, file says {m["test"]}')
            for k in (scr.get('feedback', {}).get('byKey', {}) or {}):
                mm = re.fullmatch(r'test-(\d+)', k)
                if mm:
                    check(f'{name}:{where}:byKey.{k}', int(mm.group(1)) in reached, 'no mutant first fails this test, so the line is never shown')
    # the auditor's own wrong programs: each teaches a wrong method and must not pass
    own = [
        ('l1-predict-or-explain', 'screens[7]', 'fit on every row, not the training rows',
         lambda s: s.replace('np.polyfit(x[:n_train], y[:n_train], 1)', 'np.polyfit(x, y, 1)')),
        ('l2-training-error-lies', 'screens[4]', 'test rows rescaled with their own minimum and maximum',
         lambda s: s.replace('z_test = 2 * (x_test - lo) / (hi - lo) - 1', 'z_test = 2 * (x_test - x_test.min()) / (x_test.max() - x_test.min()) - 1')),
        ('l3-bias-variance', 'screens[6]', 'variance divided by n - 1', lambda s: s.replace('preds.var()', 'preds.var(ddof=1)')),
        ('l7-shrinking', 'screens[6]', 'alpha scored on the training rows',
         lambda s: s.replace('mean_squared_error(y_val, model.predict(X_val))', 'mean_squared_error(y_train, model.predict(X_train))')),
        ('l9-scale-first', 'screens[3]', 'test rows scaled with their own mean and sd',
         lambda s: s.replace('(X_test - mu) / sd', '(X_test - X_test.mean(axis=0)) / np.where(X_test.std(axis=0) == 0, 1.0, X_test.std(axis=0))')),
        ('l11-the-boundary', 'screens[7]', 'strict > at the threshold', lambda s: s.replace('v >= t', 'v > t')),
        ('l12-accuracy-not-enough', 'screens[9]', 'a tie counted as a full win', lambda s: s.replace('wins += 0.5', 'wins += 1')),
        ('l14-up-or-down', 'screens[2]', 'look-ahead: the 5-day slice ends at t + 2', lambda s: s.replace('returns[t - 4:t + 1]', 'returns[t - 4:t + 2]')),
        ('homework-2', 'items[0]', 'baseline is the test mean', lambda s: s.replace('y_train.mean()', 'y_test.mean()')),
    ]
    for name, where, what, mut in own:
        w = at(name, where + '.widget')
        src = mut(w['solution'])
        check(f'{name}:{where}:own-mutant-applied', src != w['solution'], f'own mutant did not apply ({what})')
        check(f'{name}:{where}:own-mutant', first_fail(w, src) is not None, f'a program with "{what}" passes every hidden test')


# ---------------------------------------------------------------- level 1
def f_true(t):
    return 4 + 2.5 * np.cos(2 * np.pi * t / 8.5) + 0.8 * np.sin(4 * np.pi * t / 8.5)


def section_l1():
    n = 'l1-predict-or-explain'
    # s0: "higher" keyed; why line says "lower about one time in three"
    rng = np.random.default_rng(101)
    N, lower, tr_s, te_s = 40000, 0, 0.0, 0.0
    for _ in range(N):
        x = rng.normal(0, 1, 40).round(2)
        y = (0.5 * x + rng.normal(0, 1, 40)).round(2)
        b1, b0 = np.polyfit(x[:20], y[:20], 1)
        r = y - (b0 + b1 * x)
        tr, te = np.mean(r[:20] ** 2), np.mean(r[20:] ** 2)
        lower += te < tr
        tr_s += tr
        te_s += te
    p = lower / N
    why = opt(n, 'screens[0].widget.options', 'lower')['why']
    check('l1.s0.why-one-in-three', 'one time in three' in why and 0.30 < p < 0.37, f'P(test MSE < train MSE) = {p:.3f} on the lesson process; line says: {why}')
    check('l1.s0.key-higher', opt(n, 'screens[0].widget.options', 'higher').get('correct') is True and te_s > tr_s and p < 0.5, f'mean train {tr_s / N:.3f}, mean test {te_s / N:.3f}, P(lower) {p:.3f}')
    # s1: irreducible error sigma^2
    check('l1.s1.key', close(at(n, 'screens[1].widget.answer'), 0.5 ** 2, 1e-12), 'true line MSE at sigma 0.5 is sigma^2')
    # s2, s3: table arithmetic read from the canvas rows
    rows = at(n, 'screens[2].canvas.params.rows')
    miss = np.array([float(r[1]) - float(r[2]) for r in rows])
    check('l1.s2.key', close(at(n, 'screens[2].widget.answer'), np.mean(miss ** 2), 1e-9), 'MSE of the four misses')
    check('l1.s2.slips', close(wrongv(n, 'screens[2].widget.wrong', 'abs'), np.mean(np.abs(miss)), 1e-9) and close(wrongv(n, 'screens[2].widget.wrong', 'sum'), np.sum(miss ** 2), 1e-9)
          and close(wrongv(n, 'screens[2].widget.wrong', 'signed'), np.mean(miss), 1e-9) and close(wrongv(n, 'screens[2].widget.wrong', 'root'), math.sqrt(np.mean(miss ** 2)), 1e-4), 'slip values of the MSE screen')
    check('l1.s3.key', close(at(n, 'screens[3].widget.answer'), miss[3] ** 2 / np.sum(miss ** 2), 1e-4) and close(wrongv(n, 'screens[3].widget.wrong', 'abs'), abs(miss[3]) / np.sum(np.abs(miss)), 1e-4), 'day 4 share of squared and absolute error')
    # quiz 2: mean minimises squared loss, median absolute loss
    ys = np.array([1.0, 2.0, 9.0])
    grid = np.linspace(0, 10, 10001)
    check('l1.q2.mean', close(grid[np.argmin([np.mean((ys - c) ** 2) for c in grid])], 4, 1e-3) and close(grid[np.argmin([np.mean(np.abs(ys - c)) for c in grid])], 2, 1e-3)
          and opt(n, 'quiz[2].widget.options', [o['id'] for o in at(n, 'quiz[2].widget.options') if o.get('correct')][0])['text'] == '4', 'best constant under squared and absolute loss')
    e = nums(at(n, 'quiz[2].explain.text'))
    check('l1.q2.explain', any(close(v, np.mean((ys - 4) ** 2), 0.006) for v in e) and any(close(v, np.mean((ys - 2) ** 2), 0.006) for v in e), 'MSE of the mean 12.67 and of the median 16.67')


def section_l2():
    n = 'l2-training-error-lies'
    w = at(n, 'screens[4].widget')
    ns = {}
    exec(w['prelude'], ns)
    exec(w['solution'], ns)
    x, y = ns['make_spreads'](30, 94)
    xt, yt = ns['make_spreads'](60, 4)
    tr = [ns['fit_poly_mse'](x, y, xt, yt, d)[0] for d in range(16)]
    te = [ns['fit_poly_mse'](x, y, xt, yt, d)[1] for d in range(16)]
    P = at(n, 'screens[0].canvas.params.params')
    check('l2.arrays', np.allclose(tr, P['tr'], atol=6e-5) and np.allclose(te, P['te'], atol=6e-5), 'chart arrays are the fits of make_spreads(30, 94) scored on make_spreads(60, 4)')
    check('l2.s0.key-never-rises', all(P['tr'][i + 1] <= P['tr'][i] + 1e-12 for i in range(15)) and opt(n, 'screens[0].widget.options', [o['id'] for o in at(n, 'screens[0].widget.options') if o.get('correct')][0])['text'].startswith('It falls'), 'training MSE is non-increasing in degree')
    check('l2.s1.key', int(np.argmin(P['te'])) == at(n, 'screens[1].widget.answer') and all(v > P['te'][5] for i, v in enumerate(P['te']) if i != 5), 'degree 5 has the lowest test MSE')
    check('l2.s2.U', all(P['te'][i + 1] > P['te'][i] for i in range(5, 15)), 'test MSE climbs at every degree after 5')
    u, c = np.unique(x, return_counts=True)
    dup = u[c > 1]
    ex = at(n, 'screens[3].explain.text')
    check('l2.s3.tied-time', len(dup) == 1 and close(dup[0], 1.2, 1e-9) and len(set(y[x == dup[0]])) == 2 and '1.2 hours' in ex, f'tied times in the training set: {dup}')
    check('l2.s3.key', at(n, 'screens[3].widget.answer') == 30 - 1, 'degree n - 1 interpolates n rows at different x')
    xx = np.linspace(-1, 1, 30)
    yy = np.random.default_rng(5).normal(0, 1, 30)
    check('l2.s3.interpolates', np.mean((np.polyval(np.polyfit(xx, yy, 29), xx) - yy) ** 2) < 1e-6, 'degree 29 through 30 distinct points')
    ex5 = at(n, 'screens[5].explain.text')
    x3, y3 = ns['make_spreads'](300, 2024)
    d15 = ns['fit_poly_mse'](x3, y3, xt, yt, 15)[1]
    tc = float(np.mean((yt - f_true(xt)) ** 2))
    check('l2.s5.numbers', close(d15, 0.3644, 5e-5) and close(at(n, 'screens[5].widget.answer'), round(d15, 2), 1e-9) and 'true curve scores 0.33' in ex5 and close(tc, 0.33, 0.005) and close(P['te'][5], 0.31, 0.005), f'300-day degree 15 test MSE {d15}, true curve {tc:.4f}')
    check('l2.q0', close(wrongv(n, 'quiz[0].widget.wrong', 'sd'), math.sqrt(at(n, 'quiz[0].widget.answer')), 1e-3) and close(float(np.var(y)), at(n, 'quiz[0].widget.answer'), 5e-4) and close(float(np.mean(y)), 3.654, 5e-4), 'degree 0: MSE is the variance')
    # s7: "guaranteed with 30 terms on 30 rows" needs independent columns (NOTE, imprecise)
    X = np.vander(2 * (x - x.min()) / (x.max() - x.min()) - 1, 30)
    res = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    why = opt(n, 'screens[7].widget.options', 'best')['why']
    if 'guaranteed' in why:
        note('l2.s7.guaranteed', f'30 polynomial terms on the lesson\'s own 30 rows leave training MSE {np.mean(res ** 2):.4f} > 0 (two rows share t = 1.2); "guaranteed" needs 30 independent columns')


def l3_preds(seed, N, n=30, degs=range(10)):
    rng = np.random.default_rng(seed)
    P = np.full((N, 10), np.nan)
    tmin = np.empty(N)
    ybar = np.empty(N)
    for i in range(N):
        t = rng.uniform(0, 8.5, n)
        y = f_true(t) + rng.normal(0, 0.6, n)
        tmin[i], ybar[i] = t.min(), y.mean()
        for d in degs:
            P[i, d] = np.polyval(np.polyfit(t / 4.25 - 1, y, d), 1.0 / 4.25 - 1)
    return P, tmin, ybar


def section_l3():
    n = 'l3-bias-variance'
    f1 = float(f_true(1.0))
    par = at(n, 'screens[0].canvas.params.params')
    P0, tmin0, ybar0 = l3_preds(0, 200)
    M, S = P0.mean(0), P0.std(0)
    B2, V = (M - f1) ** 2, P0.var(0)
    check('l3.arrays', np.allclose(M, par['M'], atol=6e-5) and np.allclose(S, par['S'], atol=6e-5) and np.allclose(B2, par['B'], atol=6e-5) and np.allclose(V, par['V'], atol=6e-5), 'M, S, B, V are 200 training sets from default_rng(0)')
    # which fits are drawn
    drawn = {}
    for s in (0, 1, 2):
        c0 = [float(re.match(r'd < 0.5 \? \(([-0-9.]+)\)', fn['expr']).group(1)) for fn in at(n, f'screens[{s}].canvas.params.functions') if fn['id'] != 'truth']
        drawn[s] = [int(np.argmin(np.abs(ybar0 - c))) for c in c0]
    check('l3.s0.drawn-are-real-fits', drawn[0] == list(range(60, 80)) and drawn[1] == list(range(20)) and drawn[2] == list(range(20)), f'screen 0 draws fits {drawn[0][0]} to {drawn[0][-1]}, screens 1 and 2 fits {drawn[1][0]} to {drawn[1][-1]}')
    dev9 = np.abs(P0[:, 9] - M[9])
    top = np.argsort(-dev9)[:2]
    keep = np.ones(200, bool)
    keep[top] = False
    ex = at(n, 'screens[0].explain.text')
    check('l3.s0.explain-no-early-snapshot', 'no snapshot before 1.5 hours' in ex and all(tmin0[top] > 1.5), f'the two far-off degree-9 fits ({sorted(top.tolist())}) have first snapshots at {np.round(tmin0[top], 2)} hours')
    # population run: the variance claim itself
    N = 40000
    P, tmin, _ = l3_preds(2026, N)
    var, b2 = P.var(0), (P.mean(0) - f1) ** 2
    tot = var + b2 + 0.36
    key = opt(n, 'screens[0].widget.options', 'both')
    check('l3.s0.key-variance', key.get('correct') is True and 'spread out more' in key['text'] and var[9] > 5 * var[1], f'population variance at 1 hour: degree 1 {var[1]:.3f}, degree 9 {var[9]:.1f} ({N} training sets)')
    check('l3.s0.key-bias', b2[9] < 0.02 < b2[1] and abs(P[:, 9].mean() - f1) < 0.1, f'population bias squared: degree 1 {b2[1]:.3f}, degree 9 {b2[9]:.4f}')
    check('l3.s4.bias-falls', b2[0] > b2[1] > b2[2] > b2[4] > b2[5] > b2[6] > b2[7] and 'falls with degree' in at(n, 'screens[4].prose'), f'population bias squared by degree {np.round(b2, 4)}')
    check('l3.s4.variance-rises', var[9] > var[7] > var[5] > var[0] and 'tends to rise, unevenly' in at(n, 'screens[4].prose'), f'population variance by degree {np.round(var, 3)}')
    check('l3.s4.key', int(np.argmin(tot)) == at(n, 'screens[4].widget.answer') == int(np.argmin(par['B'][d] + par['V'][d] for d in range(10)) if False else np.argmin(np.array(par['B']) + np.array(par['V']))), f'degree 5 has the lowest expected error, population totals {np.round(tot[:8], 3)}')
    Bt = P.reshape(200, 200, 10)
    sdb = Bt.std(1)
    iqr = lambda a: float(np.subtract(*np.percentile(a, [75, 25])))
    far = np.abs(P[:, 9] - f1) > 3
    share = float((sdb[:, 9] > sdb[:, 1]).mean())
    note('l3.s0.tail', f'degree 9 at 1 hour, {N} sets: IQR {iqr(P[:, 9]):.2f} against {iqr(P[:, 1]):.2f} at degree 1; central 95% width {iqr(P[:, 9]) and float(np.subtract(*np.percentile(P[:, 9], [97.5, 2.5]))):.2f} against {float(np.subtract(*np.percentile(P[:, 1], [97.5, 2.5]))):.2f}. '
         f'The typical degree-9 fit is tighter; the variance sits in {100 * far.mean():.1f}% of sets that miss by more than 3 bp (no early snapshot). A random 20 fits hold one with chance {1 - (1 - far.mean()) ** 20:.2f}')
    note('l3.s0.fresh-200', f'fresh batches of 200 sets: sd at degree 9 beats degree 1 in {100 * share:.0f}%; degree-9 sd 5% to 95% range {np.percentile(sdb[:, 9], 5):.2f} to {np.percentile(sdb[:, 9], 95):.1f} bp, median {np.median(sdb[:, 9]):.2f}; '
         f'the lesson\'s {par["S"][9]} sits at the {100 * (sdb[:, 9] <= par["S"][9]).mean():.0f}th percentile; drop the two far-off sets and it is {P0[keep, 9].std():.2f} against {P0[keep, 1].std():.2f}')
    note('l3.s0.drawn', f'drawn block 60 to 79: sd {P0[60:80, 1].std():.2f} at degree 1, {P0[60:80, 9].std():.2f} at degree 9 (one far-off fit, no. 65 at {P0[65, 9]:.2f} bp); block 0 to 19 on the next screens: {P0[:20, 1].std():.2f} and {P0[:20, 9].std():.2f}')
    # s1, s2, s5 arithmetic from the printed inputs
    cap = nums(at(n, 'screens[1].canvas.state.caption'))
    avg, sd, truth = cap[3], cap[4], cap[6]
    check('l3.s1.key', close(at(n, 'screens[1].widget.answer'), (avg - truth) ** 2, 6e-4) and close(wrongv(n, 'screens[1].widget.wrong', 'var'), sd ** 2, 6e-4) and close(truth, f1, 5e-4), 'squared bias of the degree-1 fit from the caption')
    for r in at(n, 'screens[2].widget.rows'):
        a, s_ = float(r[1]), float(r[2])
        b = r[3]['answer'] if isinstance(r[3], dict) else float(r[3])
        v = r[4]['answer']
        check(f'l3.s2.row{r[0]}', close(b, (a - 6.644) ** 2, 6e-4) and close(v, s_ ** 2, 6e-4) and close(r[5]['answer'], round(b, 4) + round(s_ ** 2, 3) + 0.36, 1.2e-3), f'table row degree {r[0]}')
    check('l3.s5.key', close(at(n, 'screens[5].widget.answer'), (4 - 6.644) ** 2 + 0.36, 6e-4) and close(wrongv(n, 'screens[5].widget.wrong', 'nonoise'), (4 - 6.644) ** 2, 6e-4), 'constant rule: bias squared plus noise')
    # s8: 300 days
    P3, _, _ = l3_preds(0, 200, n=300, degs=(1, 9))
    vals = at(n, 'screens[8].explain.canvas.values')
    b1, v1, b9, v9 = (P3[:, 1].mean() - f1) ** 2, P3[:, 1].var(), (P3[:, 9].mean() - f1) ** 2, P3[:, 9].var()
    check('l3.s8.table', close(float(vals['r1c1']), b1, 6e-4) and close(float(vals['r1c2']), v1, 6e-4) and close(float(vals['r3c2']), v9, 6e-4) and close(float(vals['r1c3']), b1 + v1 + 0.36, 1.1e-3) and close(float(vals['r3c3']), b9 + v9 + 0.36, 1.1e-3), f'300-day rows: degree 1 ({b1:.4f}, {v1:.4f}), degree 9 ({b9:.4f}, {v9:.4f})')
    Pb, _, _ = l3_preds(77, 8000, n=300, degs=(1,))
    check('l3.s8.key', opt(n, 'screens[8].widget.options', 'bias').get('correct') is True and (Pb[:, 1].mean() - f1) ** 2 > 5 and Pb[:, 1].var() < 0.1 * var[1], f'degree 1 at 300 days, 8,000 sets: bias squared {(Pb[:, 1].mean() - f1) ** 2:.3f}, variance {Pb[:, 1].var():.4f}')
    # s9 and quiz 1
    pr = nums(at(n, 'screens[9].prose'))
    check('l3.s9.key', close(at(n, 'screens[9].widget.answer'), 0.05 + 0.80 / 10 + 0.30, 1e-9) and 0.05 in pr and 0.8 in pr and 0.3 in pr, 'average of ten independent models')
    rng = np.random.default_rng(9)
    e = 0.05 ** 0.5 + rng.normal(0, 0.8 ** 0.5, (200000, 10)).mean(1)
    check('l3.s9.mc', close(float(np.mean((e + rng.normal(0, 0.3 ** 0.5, 200000)) ** 2)), 0.43, 0.006), 'Monte Carlo of the ten-model average')
    check('l3.q1.key', close(at(n, 'quiz[1].widget.answer'), 0.3 ** 2 + 0.4 ** 2 + 0.25, 1e-9), 'three parts')


def section_l4():
    n = 'l4-nearest-neighbours'
    t0 = at(n, 'screens[4].widget.tests[0]')
    ns = {}
    exec(t0['setup'], ns)
    X, y = np.array(ns['X'], float), np.array(ns['y'], float)
    d = np.sqrt((X ** 2).sum(1))
    o = np.argsort(d, kind='stable')
    check('l4.s1.key', close(at(n, 'screens[1].widget.answer'), y[o[:3]].mean(), 1e-9), '3-NN forecast')
    check('l4.s2.key', close(at(n, 'screens[2].widget.answer'), y.mean(), 1e-9), 'k = n forecasts the training mean')
    check('l4.s3.key', (y[o[:5]] > 0).sum() == 3 and 'Up: 3 of the 5' in opt(n, 'screens[3].widget.options', [q['id'] for q in at(n, 'screens[3].widget.options') if q.get('correct')][0])['text'], '5-NN vote')
    ex = at(n, 'screens[4].explain.text')
    alt = (y[o[:6]].sum() + y[o[7]]) / 7
    check('l4.s4.tie', close(d[o[6]], d[o[7]], 1e-12) and close(y[o[:7]].mean(), 2.0 / 7, 1e-9) and close(alt, 0.2, 1e-9) and 'gives 0.2' in ex, 'the tie at k = 7')
    rows = at(n, 'screens[5].canvas.params.rows')
    today, Pp, Q = [float(v) for v in rows[0][1:3]], [float(v) for v in rows[1][1:3]], [float(v) for v in rows[2][1:3]]
    sdv = (1.0, 20.0)
    dist = lambda a, sc: math.sqrt(sum(((a[i] - today[i]) / sc[i]) ** 2 for i in range(2)))
    ev = at(n, 'screens[5].explain.canvas.values')
    check('l4.s5.scaled', close(dist(Pp, sdv), float(ev['r1c4']), 0.005) and close(dist(Q, sdv), float(ev['r2c4']), 0.005) and close(dist(Pp, (1, 1)), float(rows[1][3]), 0.005) and close(dist(Q, (1, 1)), float(rows[2][3]), 0.005), 'raw and scaled distances')
    vals = at(n, 'screens[10].canvas.state.values')
    vol = lambda k: math.pi ** (k / 2) / math.gamma(k / 2 + 1) * 0.5 ** k
    check('l4.s10.volumes', all(close(vals[f'd{k}'], vol(k), 6e-5) for k in (1, 2, 3, 5, 10)) and close(at(n, 'screens[10].widget.answer'), 1000 * round(vol(10), 4), 1e-6), 'ball volumes of radius 0.5')
    w = at(n, 'screens[8].widget')
    ns = {}
    exec(w['prelude'], ns)
    Xk, yk = ns['make_knn'](300, 11)
    e = [ns['knn_test_mse'](Xk[:200], yk[:200], Xk[200:], yk[200:], k) for k in range(1, 26)]
    base = float(np.mean((yk[200:] - yk[:200].mean()) ** 2))
    check('l4.s7.key', int(np.argmin(e)) + 1 == at(n, 'screens[7].widget.answer') and close(min(e), 0.6079, 1e-9) and int(np.argmax(e)) == 0 and close(e[0], 1.184, 6e-4) and close(e[24], 0.706, 6e-4) and '1.0082' in at(n, 'screens[7].prose') and close(base, 1.0082, 6e-5), f'k by test MSE, baseline {base:.4f}')
    from sklearn.neighbors import KNeighborsRegressor
    m = KNeighborsRegressor(n_neighbors=250).fit(Xk[:200], yk[:200])
    try:
        m.predict(Xk[200:])
        raised = ''
    except ValueError as exn:
        raised = str(exn)
    check('l4.q1', 'Expected n_neighbors <= n_samples_fit' in raised and 'Expected n_neighbors <= n_samples_fit' in at(n, 'quiz[1].explain.text'), 'fit accepts 250 neighbours on 200 rows, predict raises ValueError')
    check('l4.q0', close(at(n, 'quiz[0].widget.answer'), (4 + 8) / 2, 1e-9), 'tie inside the k nearest')
    # homework 1
    h = 'homework-1'
    pr = np.array([5.2, 4.8, 5.5, 4.5])
    check('hw1.i3.key', close(at(h, 'items[3].widget.answer'), (pr.mean() - 5.5) ** 2 + pr.var() + 0.3, 1e-9) and close(wrongv(h, 'items[3].widget.wrong', 'ddof1'), (pr.mean() - 5.5) ** 2 + pr.var(ddof=1) + 0.3, 1e-4), 'four refits')
    check('hw1.i4.key', close(at(h, 'items[4].widget.answer'), math.sqrt(0.1 / math.pi), 5e-5), 'radius of a circle holding 10% of the unit square')
    rng = np.random.default_rng(404)
    r = np.concatenate([np.sqrt(((rng.uniform(0, 1, (1000000, 10)) - 0.5) ** 2).sum(1)) for _ in range(4)])
    need = float(np.quantile(r, 0.10))
    said = [v for v in nums(at(h, 'items[4].explain.text')) if 0.6 < v < 0.9]
    check('hw1.i4.explain-10d-radius', len(said) == 1 and abs(need - said[0]) < 0.005, f'10% of days spread evenly in the 10-D unit cube lie within {need:.3f} of the centre, not {said}: the ball of volume 0.1 has radius {(0.1 * math.gamma(6) / math.pi ** 5) ** 0.1:.4f} but pokes out of the cube and holds only {100 * float((r <= 0.7233).mean()):.1f}% of the days')
    w = at(h, 'items[0].widget')
    ns = {}
    exec(w['prelude'], ns)

    def pipe(nn, ntr, seed):
        t, yv = ns['make_spreads'](nn, seed)
        xx, xt = t[:ntr], t[ntr:]
        lo, hi = xx.min(), xx.max()
        z, zt = 2 * (xx - lo) / (hi - lo) - 1, 2 * (xt - lo) / (hi - lo) - 1
        res = []
        for dd in range(11):
            c = np.polyfit(z, yv[:ntr], dd)
            res.append((round(float(np.mean((np.polyval(c, zt) - yv[ntr:]) ** 2)), 4), round(float(np.mean((np.polyval(c, z) - yv[:ntr]) ** 2)), 4)))
        b = int(np.argmin([q[0] for q in res]))
        return res[b][1], res[b][0]
    ex = at(h, 'items[0].explain.text')
    above = [pipe(*a) for a in ((80, 60, 1), (60, 40, 4), (200, 150, 5))]
    g = np.array([pipe(80, 60, s) for s in range(100, 500)])
    check('hw1.i0.explain', 'seeds 1, 4 and 5' in ex and all(a > b for a, b in above) and g[:, 0].mean() < g[:, 1].mean(), f'training MSE above test MSE at the chosen degree on seeds 1, 4, 5: {above}; on 400 fresh seeds mean train {g[:, 0].mean():.3f}, mean test {g[:, 1].mean():.3f}')


# ---------------------------------------------------------------- level 2
def make_panel(seed, n=400, p=10):
    rng = np.random.default_rng(seed)
    X = rng.standard_normal((n, p))
    beta = np.zeros(p)
    beta[:3] = [0.6, 0.4, -0.3]
    y = 0.5 + X @ beta + 3.0 * rng.standard_normal(n)
    return X, y


def section_l5_l6():
    from sklearn.linear_model import LinearRegression
    from sklearn.preprocessing import PolynomialFeatures
    n = 'l5-linear-as-learner'
    check('l5.prelude', 'beta[:3] = [0.6, 0.4, -0.3]' in at(n, 'screens[1].widget.prelude') and '3.0 * rng.standard_normal(n)' in at(n, 'screens[1].widget.prelude'), 'make_panel in this script is the lesson\'s')
    X, y = make_panel(2)
    m = LinearRegression().fit(X[:300], y[:300])
    mse = float(np.mean((m.predict(X[300:]) - y[300:]) ** 2))
    base = float(np.mean((y[300:] - y[:300].mean()) ** 2))
    check('l5.s3.key', close(at(n, 'screens[3].widget.answer'), 1 - mse / base, 5e-5) and close(wrongv(n, 'screens[3].widget.wrong', 'ratio'), mse / base, 5e-5), f'test R2 on panel 2: 1 - {mse:.4f}/{base:.4f}')
    check('l5.s8.key', '-0.049' in opt(n, 'screens[8].widget.options', [o['id'] for o in at(n, 'screens[8].widget.options') if o.get('correct')][0])['text'] and close(1 - 12.9 / 12.3, -0.049, 5e-4), 'negative test R2')
    rows = at(n, 'screens[9].canvas.params.rows')
    check('l5.s9.key', close(at(n, 'screens[9].widget.answer'), 1 - float(rows[2][2]) / float(rows[3][2]), 5e-5), 'test R2 from the table')
    check('l5.q2.key', close(at(n, 'quiz[2].widget.answer'), 1 - 8.6 / 8.0, 1e-9) and close(wrongv(n, 'quiz[2].widget.wrong', 'flip'), 1 - 8.0 / 8.6, 5e-5), 'test R2 below zero')
    rng = np.random.default_rng(0)
    A, yy = rng.standard_normal((30, 40)), rng.standard_normal(30)
    mm = LinearRegression().fit(A, yy)
    check('l5.s6.key', np.mean((mm.predict(A) - yy) ** 2) < 1e-20 and np.allclose(mm.coef_, np.linalg.pinv(A - A.mean(0)) @ (yy - yy.mean())) and 'smallest coefficients' in opt(n, 'screens[6].widget.options', [o['id'] for o in at(n, 'screens[6].widget.options') if o.get('correct')][0])['text'], 'LinearRegression with more columns than rows: exact fit, minimum-norm slopes')
    A2 = np.column_stack([np.ones(50), rng.standard_normal((50, 2))])
    check('l5.q0.key', LinearRegression().fit(A2, rng.standard_normal(50)).coef_[0] == 0.0, 'a constant column gets coefficient 0')
    # training R2 >= 0 for OLS with an intercept; test R2 can be negative
    r2 = []
    for s in range(200):
        Xs, ys = make_panel(900 + s, n=100, p=20)
        ms = LinearRegression().fit(Xs[:60], ys[:60])
        r2.append((ms.score(Xs[:60], ys[:60]), 1 - np.mean((ms.predict(Xs[60:]) - ys[60:]) ** 2) / np.mean((ys[60:] - ys[:60].mean()) ** 2)))
    r2 = np.array(r2)
    check('l5.s7', r2[:, 0].min() >= 0 and (r2[:, 1] < 0).mean() > 0.5, f'training R2 never below 0 in 200 panels; test R2 below 0 in {100 * (r2[:, 1] < 0).mean():.0f}%')
    # "always lower" in the summary (NOTE)
    s2 = at(n, 'summary.ideas[2]')
    if 'always lower' in s2:
        Xs, ys = make_panel(5, n=60, p=4)
        e1 = np.mean((LinearRegression().fit(Xs, ys).predict(Xs) - ys) ** 2)
        Xd = np.column_stack([Xs, Xs[:, 0] + Xs[:, 1]])
        e2 = np.mean((LinearRegression().fit(Xd, ys).predict(Xd) - ys) ** 2)
        note('l5.summary.always-lower', f'adding a column that is a sum of two others leaves training MSE at {e1:.6f} ({e2:.6f} after): extra columns never raise training error, but do not always lower it')
    # lesson 6
    n = 'l6-making-features'
    cols = lambda p, d: PolynomialFeatures(d, include_bias=False).fit(np.zeros((1, p))).n_output_features_
    rows = at(n, 'screens[3].widget.rows')
    check('l6.s3.key', all(r[2]['answer'] == cols(int(r[0]), int(r[1])) == math.comb(int(r[0]) + int(r[1]), int(r[1])) - 1 for r in rows), 'PolynomialFeatures column counts')
    check('l6.s9.key', cols(4, 3) == 34 and opt(n, 'screens[9].widget.options', [o['id'] for o in at(n, 'screens[9].widget.options') if o.get('correct')][0])['text'] == '34' and [cols(3, d) for d in (1, 2, 3, 4, 5)] == [3, 9, 19, 34, 55], 'four features at degree 3; three features at degrees 1 to 5')
    check('l6.q2.key', at(n, 'quiz[2].widget.answer') == cols(3, 3), 'three features at degree 3')
    check('rev2.i1.key', at('review-2', 'items[1].widget.answer') == cols(6, 2), 'six features at degree 2')
    w = at(n, 'screens[6].widget')
    ns = {}
    exec(w['prelude'], ns)
    best = []
    for s in range(200):
        Xc, yc = ns['make_curved'](1000 + s, n=2120)
        r = []
        for d in (1, 2, 3, 4):
            pf = PolynomialFeatures(d, include_bias=False)
            mm = LinearRegression().fit(pf.fit_transform(Xc[:120]), yc[:120])
            r.append(np.mean((mm.predict(pf.transform(Xc[120:])) - yc[120:]) ** 2))
        best.append(int(np.argmin(r)) + 1)
    share = float(np.mean(np.array(best) == 2))
    check('l6.s5.key-fresh-seeds', opt(n, 'screens[5].widget.options', [o['id'] for o in at(n, 'screens[5].widget.options') if o.get('correct')][0])['text'] == '2' and share > 0.85, f'degree 2 has the lowest test MSE on {100 * share:.0f}% of 200 fresh panels (120 training rows, 2,000 test rows)')
    Xd = np.column_stack([rng.standard_normal(40), (np.arange(40) == 7).astype(float)])
    yd = rng.standard_normal(40)
    check('l6.q1.key', abs((LinearRegression().fit(Xd, yd).predict(Xd) - yd)[7]) < 1e-12, 'a one-row dummy fits its row exactly')


def section_l7():
    from sklearn.linear_model import LinearRegression, Ridge
    n = 'l7-shrinking'
    pr = at(n, 'screens[0].canvas.params.params')
    sxy, sxx = pr['sxy'], pr['sxx']
    check('l7.s0.key', close(at(n, 'screens[0].widget.answer'), sxx, 1e-9) and close(sxy / (sxx + wrongv(n, 'screens[0].widget.wrong', 'half-sxx')), (2 / 3) * sxy / sxx, 1e-3), 'slope halves at lambda = sum of squares; half of it shrinks by a third')
    check('l7.s1.key', close(at(n, 'screens[1].widget.answer'), sxy / (sxx + 10), 5e-5) and close(wrongv(n, 'screens[1].widget.wrong', 'minus'), sxy / (sxx - 10), 5e-5) and close(wrongv(n, 'screens[1].widget.wrong', 'top'), (sxy + 10) / sxx, 5e-5), 'ridge slope at lambda 10')
    check('l7.s3.key', close(at(n, 'screens[3].widget.answer'), 0.6 * 200 / 800, 1e-9), 'uncorrelated z-scores: factor n/(n + lambda)')
    b = np.array([0.6, 0.4, -0.3, 0.12, -0.08, 0.05])
    beta = np.array([0.5, 0.35, -0.25, 0, 0, 0])
    curve = lambda lam: 4 + float(np.sum((b * 200 / (200 + lam) - beta) ** 2))
    lams = np.linspace(0, 400, 40001)
    lb = float(lams[np.argmin([curve(v) for v in lams])])
    fbk = nums(at(n, 'screens[4].feedback.correct'))
    check('l7.s4.key', close(at(n, 'screens[4].widget.points[0].target.x'), lb, 0.06) and any(close(v, curve(lb), 6e-5) for v in fbk) and any(close(v, curve(0), 6e-5) for v in fbk), f'expected test MSE is lowest at lambda {lb:.1f}: {curve(lb):.4f} against {curve(0):.4f} for OLS')
    # ridge = closed form on centred data; Ridge(alpha=0) = OLS; lambda -> infinity gives the training mean; p > n has one answer
    X, y = make_panel(2)
    Xc, yc = X[:300] - X[:300].mean(0), y[:300] - y[:300].mean()
    check('l7.s5.formula', np.allclose(Ridge(alpha=50.0).fit(X[:300], y[:300]).coef_, np.linalg.solve(Xc.T @ Xc + 50 * np.eye(10), Xc.T @ yc), atol=1e-8), 'Ridge(alpha) solves (X\'X + lambda I) b = X\'y on centred data')
    check('l7.q0.key', np.allclose(Ridge(alpha=0).fit(X[:300], y[:300]).coef_, LinearRegression().fit(X[:300], y[:300]).coef_, atol=1e-8), 'Ridge(alpha=0) is OLS')
    rng = np.random.default_rng(3)
    A, yy = rng.standard_normal((30, 40)), rng.standard_normal(30)
    big = Ridge(alpha=1e12).fit(A, yy)
    check('l7.s8.key', np.allclose(big.predict(A), yy.mean(), atol=1e-6) and np.linalg.matrix_rank((A - A.mean(0)).T @ (A - A.mean(0)) + 30 * np.eye(40)) == 40 and np.linalg.eigvalsh(A.T @ A).min() > -1e-9, 'ridge: training mean as lambda grows; invertible for lambda > 0 with 40 columns on 30 rows')
    # s7: 1,000 simulated panels
    al = [0.1, 1, 10, 100, 1000, 10000]
    a, bb = [], []
    for s in range(1000):
        Xs, ys = make_panel(s)
        sc, mods = [], []
        for A_ in al:
            mdl = Ridge(alpha=A_).fit(Xs[:200], ys[:200])
            sc.append(np.mean((mdl.predict(Xs[200:300]) - ys[200:300]) ** 2))
            mods.append(mdl)
        k = int(np.argmin(sc))
        a.append(sc[k])
        bb.append(np.mean((mods[k].predict(Xs[300:]) - ys[300:]) ** 2))
    ex = nums(at(n, 'screens[7].explain.text'))
    diff = np.array(bb) - np.array(a)
    check('l7.s7.explain', any(close(v, np.mean(a), 0.02) for v in ex) and any(close(v, np.mean(bb), 0.02) for v in ex) and diff.mean() / (diff.std() / math.sqrt(1000)) > 3, f'1,000 panels (seeds 0 to 999): reported minimum averages {np.mean(a):.2f}, the chosen model on a fresh block {np.mean(bb):.2f}')
    w = at(n, 'screens[10].widget')
    ns = {}
    exec(w['prelude'], ns)
    F, yv = ns['make_factors'](2)
    o = LinearRegression().fit(F[:60], yv[:60])
    r30 = Ridge(alpha=30).fit(F[:60], yv[:60])
    rows = at(n, 'screens[10].canvas.params.rows')
    check('l7.s10.table', close(float(rows[0][1]), np.abs(o.coef_).max(), 0.006) and close(float(rows[2][1]), np.mean((o.predict(F[60:]) - yv[60:]) ** 2), 0.006) and close(float(rows[2][2]), np.mean((r30.predict(F[60:]) - yv[60:]) ** 2), 0.006) and close(float(rows[1][2]), np.linalg.norm(r30.coef_), 0.006), 'the 50-factor table is make_factors(2)')
    check('l7.q3.key', close(at(n, 'quiz[3].widget.answer'), 0.45 * 300 / 450, 1e-9) and close(wrongv(n, 'quiz[3].widget.wrong', 'minus'), 0.45 * 150 / 450, 1e-9), 'ridge factor n/(n + lambda)')
    # review 2 and problems 2 on ridge
    check('rev2.i2.key', close(at('review-2', 'items[2].widget.answer'), 12 / 60, 1e-9), 'ridge slope')
    check('rev2.i6.key', close(400 / (400 + at('review-2', 'items[6].widget.answer')), 0.8, 1e-9), 'lambda for 80%')
    p2 = 'problems-2'
    G = np.array([[50.0, 40], [40, 50]])
    g = np.array([60.0, 30])
    bo, br = np.linalg.solve(G, g), np.linalg.solve(G + 10 * np.eye(2), g)
    Xh = np.array([[2, 1], [1, 2], [-2, -1], [1, -1]], float)
    yh = np.array([2.0, 1.0, -1.6, 2.5])
    check('pr2.i3', close(at(p2, 'items[3].parts[0].widget.answer'), bo[1], 1e-9) and close(at(p2, 'items[3].parts[1].widget.answer'), br[1], 1e-9) and close(at(p2, 'items[3].parts[2].widget.answer'), np.mean((Xh @ br - yh) ** 2), 1e-9)
          and close(at(p2, 'items[3].parts[3].widget.answer'), 1 - np.mean((Xh @ br - yh) ** 2) / np.mean(yh ** 2), 6e-4), f'two correlated signals: OLS {bo}, ridge {br}')
    check('pr2.i1', close(at(p2, 'items[1].parts[2].widget.answer'), 0.9 / 20.01, 6e-4) and close(at(p2, 'items[1].parts[3].widget.answer'), 45 / 45, 1e-9) and close(at(p2, 'items[1].parts[4].widget.answer'), 0.5, 1e-9), 'ridge and units')
    # homework 2 item 4: where the fall comes from (NOTE)
    h = 'homework-2'
    ols, truth = np.array([0.5, 0.2]), np.array([0.4, 0.0])
    rd = ols * 100 / 125
    fall = (ols - truth) ** 2 - (rd - truth) ** 2
    check('hw2.i4.key', close(at(h, 'items[4].widget.answer'), fall.sum(), 1e-9), 'ridge at lambda 25 lowers expected test MSE by 0.0244')
    if 'from the noise feature' in at(h, 'items[4].explain.text'):
        note('hw2.i4.explain', f'the fall of {fall.sum():.4f} is {fall[0]:.4f} from the real feature (0.5 lands on its true 0.4) and {fall[1]:.4f} from the noise feature; the explain credits the noise feature alone')
    check('hw2.i5.key', close(at(h, 'items[5].widget.answer'), math.hypot(2000 / 8000, 10 / 8), 5e-5), 'distance after standardising')


def section_l8_l9():
    from sklearn.linear_model import Lasso, LinearRegression, Ridge
    from sklearn.neighbors import KNeighborsRegressor
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.tree import DecisionTreeRegressor
    n = 'l8-setting-to-zero'
    soft = lambda b, a: math.copysign(max(abs(b) - a, 0), b)
    sizes = [0.6, 0.4, -0.3, 0.12, -0.08, 0.05]
    check('l8.s0.key', at(n, 'screens[0].widget.answer') == sum(1 for b in sizes if soft(b, 0.1) != 0), 'four coefficients survive alpha 0.1')
    check('l8.s1.key', close(at(n, 'screens[1].widget.answer'), soft(-0.3, 0.2), 1e-9), 'soft threshold keeps the sign')
    check('l8.s8.key', close(at(n, 'screens[8].widget.answer'), max(abs(b) for b in sizes), 1e-9) and close(wrongv(n, 'screens[8].widget.wrong', 'sum'), sum(abs(b) for b in sizes), 1e-9), 'the model empties at the largest OLS size')
    # scikit-learn's Lasso on uncorrelated z-scored columns is soft thresholding of OLS
    rng = np.random.default_rng(8)
    Q, _ = np.linalg.qr(rng.standard_normal((200, 6)) - rng.standard_normal((200, 6)).mean(0))
    Q = Q - Q.mean(0)
    Q, _ = np.linalg.qr(Q)
    Z = Q * math.sqrt(200)
    yy = Z @ np.array(sizes) + 0.0
    ls = Lasso(alpha=0.1, tol=1e-12, max_iter=100000).fit(Z, yy).coef_
    check('l8.s1.soft-threshold', np.allclose(ls, [soft(b, 0.1) for b in sizes], atol=1e-6), f'Lasso(alpha=0.1) on uncorrelated z-scores gives {np.round(ls, 4)}')
    amax = float(np.abs(Z.T @ (yy - yy.mean())).max() / 200)
    check('l8.s8.alpha-max', np.all(Lasso(alpha=amax * 1.001).fit(Z, yy).coef_ == 0) and np.any(Lasso(alpha=amax * 0.99).fit(Z, yy).coef_ != 0) and 'alpha_{\\max}' in at(n, 'screens[8].explain.text'), 'alpha_max = max |x_j\'(y - ybar)| / n')
    # diamond and circle
    Qf = lambda x, y: (x - 0.4) ** 2 + (x - 0.4) * (y - 1.6) + (y - 1.6) ** 2
    check('l8.s4.ellipses', all(f'{c}' in fn['implicit'] for fn, c in zip(at(n, 'screens[4].canvas.params.functions'), ('0.1', '0.35', '0.76'))), 'ellipse levels read from the canvas')
    tt = np.linspace(0, 1, 100001)
    edge = min(min(Qf(s * (1 - tt) * 1.0, tt) for s in (1, -1))[k] if False else float(np.min(Qf(s * (1 - tt), tt))) for s in (1, -1))
    lower = min(float(np.min(Qf(s * (1 - tt), -tt))) for s in (1, -1))
    th = np.linspace(0, 2 * math.pi, 2000001)
    k = int(np.argmin(Qf(np.cos(th), np.sin(th))))
    ex = at(n, 'screens[4].explain.text')
    check('l8.s4.key', close(edge, Qf(0, 1), 1e-9) and close(Qf(0, 1), 0.76, 1e-9) and lower > 0.76 and '(0.43, 0.90)' in ex and close(math.cos(th[k]), 0.43, 0.005) and close(math.sin(th[k]), 0.90, 0.005), f'the smallest squared error on the diamond is at the corner (0, 1); on the circle at ({math.cos(th[k]):.3f}, {math.sin(th[k]):.3f})')
    # tiny cases of first_to_zero
    X1, y1 = np.array([[1.0, 0], [0, 1], [-1, 0], [0, -1]]), np.array([2.0, 1, -2, -1])
    c4, c6 = Lasso(alpha=0.4, max_iter=10000).fit(X1, y1).coef_, Lasso(alpha=0.6, max_iter=10000).fit(X1, y1).coef_
    X2 = X1 * np.array([10.0, 1.0])
    o2 = LinearRegression().fit(X2, y1).coef_
    c26 = Lasso(alpha=0.6, max_iter=10000).fit(X2, y1).coef_
    check('l8.s6.tiny', c4[1] != 0 and c6[1] == 0 and c6[0] != 0 and abs(o2[0]) < abs(o2[1]) and c26[1] == 0 and c26[0] != 0, 'feature 1 reaches 0 between alpha 0.4 and 0.6; in test 6 feature 0 starts smaller yet outlasts it')
    check('l8.s9.key', '40' == opt(n, 'screens[9].widget.options', [o['id'] for o in at(n, 'screens[9].widget.options') if o.get('correct')][0])['text'] and 2 * 200 * 0.1 == 40, 'lambda = 2 n alpha')
    Xa, ya = make_panel(4, n=200, p=5)
    a_sk = 0.1
    co = Lasso(alpha=a_sk, tol=1e-12, max_iter=100000).fit(Xa, ya)
    obj_text = lambda bv, b0: float(np.sum((ya - b0 - Xa @ bv) ** 2) + 2 * 200 * a_sk * np.sum(np.abs(bv)))
    pert = min(obj_text(co.coef_ + 1e-3 * rng.standard_normal(5), co.intercept_) for _ in range(200))
    check('l8.s9.same-minimum', obj_text(co.coef_, co.intercept_) <= pert, 'the scikit-learn solution minimises the textbook objective at lambda = 2 n alpha')
    check('rev2.i7.key', 'alpha=0.02' in opt('review-2', 'items[7].widget.options', [o['id'] for o in at('review-2', 'items[7].widget.options') if o.get('correct')][0])['text'] and close(20 / (2 * 500), 0.02, 1e-12), 'alpha = lambda / (2n)')
    # duplicate columns
    A3 = rng.standard_normal((100, 3))
    A3 = np.column_stack([A3, A3[:, 2]])
    y3 = A3[:, 0] + 2 * A3[:, 2] + rng.standard_normal(100)
    rr, ll = Ridge(alpha=1.0).fit(A3, y3).coef_, Lasso(alpha=0.05).fit(A3, y3).coef_
    check('l8.q1.key', close(rr[2], rr[3], 1e-6) and abs(ll[3]) < 1e-9 and abs(ll[2]) > 1, f'exact copies: ridge {np.round(rr[2:], 3)}, lasso {np.round(ll[2:], 3)}')
    # 200 pure-noise signals at the 5% level
    cnt = []
    for s in range(300):
        r2 = np.random.default_rng(7000 + s)
        Xn, yn = r2.standard_normal((240, 200)), r2.standard_normal(240)
        rcor = (Xn - Xn.mean(0)).T @ (yn - yn.mean()) / (240 * Xn.std(0) * yn.std())
        tstat = rcor * np.sqrt(238 / (1 - rcor ** 2))
        cnt.append(int((np.abs(tstat) > 1.97).sum()))
    check('l8.s10.key', at(n, 'screens[10].widget.answer') == 10 and close(float(np.mean(cnt)), 10, 0.6), f'pure-noise signals passing a 5% test: {np.mean(cnt):.2f} of 200 on average')
    check('l8.q2.key', close(at(n, 'quiz[2].widget.answer'), soft(-0.45, 0.3), 1e-9), 'soft threshold')
    surv = [soft(b, 0.15) for b in (0.50, -0.20, 0.08, -0.31, 0.14)]
    check('rev2.i3.key', at('review-2', 'items[3].widget.answer') == sum(1 for v in surv if v != 0), 'survivors at alpha 0.15')
    # problems 2 item 2: the lasso forecast path
    p2 = 'problems-2'
    co_, zs = np.array([2.0, -1.2, 0.5]), np.array([-0.5, -1.0, 2.0])
    fc = lambda a: 0.2 + sum(soft(c, a) * z for c, z in zip(co_, zs))
    grid = np.linspace(0, 1.5, 150001)
    zero = float(grid[np.argmax(np.array([fc(a) for a in grid]) <= 1e-12)])
    check('pr2.i2', close(at(p2, 'items[2].parts[0].widget.answer'), fc(0), 1e-9) and close(at(p2, 'items[2].parts[1].widget.answer'), fc(0.2), 1e-9) and close(at(p2, 'items[2].parts[2].widget.answer'), zero, 1e-4) and close(at(p2, 'items[2].parts[3].widget.answer'), fc(1.0), 1e-9), f'lasso forecast path: {fc(0):.2f}, {fc(0.2):.2f}, zero at {zero:.3f}, {fc(1.0):.2f}')
    # ---- lesson 9
    n = 'l9-scale-first'
    w = at(n, 'screens[4].widget')
    ns = {}
    exec(w['prelude'], ns)
    X, y = ns['make_raw'](2)
    raw = Lasso(alpha=0.1, max_iter=100000).fit(X[:300], y[:300]).coef_
    sc = Pipeline([('s', StandardScaler()), ('m', Lasso(alpha=0.1, max_iter=10000))]).fit(X[:300], y[:300]).named_steps['m'].coef_
    check('l9.s0.key', close(at(n, 'screens[0].widget.answer'), 1000 * raw[2], 5e-6) and close(wrongv(n, 'screens[0].widget.wrong', 'same'), raw[2], 1e-12), 'size coefficient per GBP 1bn is 1,000 times the one per GBP 1m')
    L_, R_ = at(n, 'screens[1].canvas.left.state.values'), at(n, 'screens[1].canvas.right.state.values')
    eff = raw * X[:300].std(0)
    names = ['mom', 'vol', 'size', 'turnover', 'value']
    check('l9.s1.bars', all(close(L_[k], eff[i], 0.0051) and close(R_[k], sc[i], 0.0051) for i, k in enumerate(names)), f'bars: raw {np.round(eff, 3)}, scaled {np.round(sc, 3)}')
    mu, sd = X[:300, 2].mean(), X[:300, 2].std()
    pr = nums(at(n, 'screens[2].prose'))
    check('l9.s2.key', close(mu, 5170, 5) and close(sd, 7410, 5) and close(at(n, 'screens[2].widget.answer'), (12000 - 5170) / 7410, 5e-5) and 5170 in pr and 7410 in pr, 'standardised size of the test share')
    keepS, keepR = [], []
    for s in range(300):
        Xs, ys = ns['make_raw'](5000 + s)
        keepS.append(Pipeline([('s', StandardScaler()), ('m', Lasso(alpha=0.1, max_iter=10000))]).fit(Xs[:300], ys[:300]).named_steps['m'].coef_ != 0)
        keepR.append(Lasso(alpha=0.1, max_iter=100000).fit(Xs[:300], ys[:300]).coef_ != 0)
    kS, kR = np.mean(keepS, 0), np.mean(keepR, 0)
    check('l9.s1.raw-lasso', kR[2] == 1.0 and kR[3] == 0.0, f'raw lasso at alpha 0.1 on 300 fresh panels: keeps size in {100 * kR[2]:.0f}%, turnover in {100 * kR[3]:.0f}%')
    check('l9.s1.scaled-turnover', kS[3] > 0.95, f'scaled lasso keeps turnover in {100 * kS[3]:.0f}% of fresh panels')
    if 'size, is gone' in at(n, 'screens[4].explain.text'):
        note('l9.s4.size-gone', f'scaled lasso at alpha 0.1 on 300 fresh make_raw panels keeps size (no effect) in {100 * kS[2]:.0f}%, vol in {100 * kS[1]:.0f}%, value in {100 * kS[4]:.0f}%; the lesson\'s own hidden tests keep index 2 on seeds 1, 3, 4 and 5. "Size is gone" holds on seed 2')
    # which models change with units
    Xu = X[:300].copy()
    Xv = Xu.copy()
    Xv[:, 2] /= 1000
    q = X[300:].copy()
    qv = q.copy()
    qv[:, 2] /= 1000
    same = lambda mk: np.allclose(mk().fit(Xu, y[:300]).predict(q), mk().fit(Xv, y[:300]).predict(qv), atol=1e-6)
    res = {'ols': same(LinearRegression), 'ridge': same(lambda: Ridge(alpha=10)), 'lasso': same(lambda: Lasso(alpha=0.1, max_iter=100000)), 'knn': same(lambda: KNeighborsRegressor(n_neighbors=20)), 'tree': same(lambda: DecisionTreeRegressor(max_depth=3, random_state=0))}
    keyed = [bool(o.get('correct')) for o in at(n, 'screens[6].widget.options')]
    check('l9.s6.key', [not res[k] for k in ('ols', 'ridge', 'lasso', 'knn', 'tree')] == keyed, f'forecasts unchanged when size moves from GBP m to GBP bn: {res}')
    F = np.column_stack([np.ones(300), (np.arange(300) < 30).astype(float)])
    scl = StandardScaler().fit(F)
    out = scl.transform([[1.0, 1.0], [1.0, 0.0]])
    check('l9.s7.key', np.allclose(scl.scale_, [1.0, 0.3]) and np.allclose(out, [[0, 3.0], [0, -1 / 3]]), 'StandardScaler on a constant column and a 10% dummy')
    Zall = StandardScaler().fit_transform(X)
    leak = float(np.mean((Ridge(alpha=10).fit(Zall[:300], y[:300]).predict(Zall[300:]) - y[300:]) ** 2))
    pipe = Pipeline([('s', StandardScaler()), ('m', Ridge(alpha=10))]).fit(X[:300], y[:300])
    clean = float(np.mean((pipe.predict(X[300:]) - y[300:]) ** 2))
    ex = nums(at(n, 'screens[5].explain.text'))
    check('l9.s5.explain', any(close(v, leak, 6e-5) for v in ex) and any(close(v, clean, 6e-5) for v in ex), f'scaled on all rows {leak:.4f}, in a pipeline {clean:.4f}')
    p0 = Pipeline([('s', StandardScaler()), ('m', Ridge(alpha=0.0))]).fit(X[:300], y[:300])
    check('l9.s8.explain', np.allclose(p0.predict(X[300:]), LinearRegression().fit(X[:300], y[:300]).predict(X[300:]), atol=1e-6), 'alpha 0 on scaled features forecasts as OLS on raw ones')
    check('l9.q2.key', close(at(n, 'quiz[2].widget.answer'), (0.016 - 0.006) / 0.004, 1e-9), 'standardised turnover')


# ---------------------------------------------------------------- level 3
def sig(z):
    return 1 / (1 + math.exp(-z))


def section_l10_l11():
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import log_loss
    n = 'l10-predicting-a-probability'
    check('l10.s0.key', close(at(n, 'screens[0].widget.answer'), 0.472 - 0.0571 * 10, 1e-9) and '0.472 - 0.0571' in at(n, 'screens[0].prose'), 'the straight line at cover 10')
    check('l10.s2.key', close(at(n, 'screens[2].widget.answer'), math.log(0.2 / 0.8), 5e-4) and close(wrongv(n, 'screens[2].widget.wrong', 'lnp'), math.log(0.2), 5e-4), 'log-odds of 0.2')
    eq = nums(at(n, 'screens[3].prose'))
    b0, bl, bc = -1.960, 0.601, -0.536
    check('l10.s3.key', -1.96 in eq and 0.601 in eq and 0.536 in eq and close(at(n, 'screens[3].widget.answer'), sig(b0 + bl * 4 + bc * 1.5), 5e-4) and close(wrongv(n, 'screens[3].widget.wrong', 'flip'), 1 - sig(b0 + bl * 4 + bc * 1.5), 5e-4), 'log-odds then sigmoid')
    check('l10.s4.key', all(close(r[2]['answer'], math.exp(float(r[1].replace('−', '-'))), 6e-4) for r in at(n, 'screens[4].widget.rows')), 'odds ratios')
    A, B = sig(math.log(0.05 / 0.95) + 0.601), sig(0.601)
    ok5 = opt(n, 'screens[5].widget.options', [o['id'] for o in at(n, 'screens[5].widget.options') if o.get('correct')][0])['text']
    check('l10.s5.key', '0.088' in ok5 and '0.646' in ok5 and close(A, 0.088, 6e-4) and close(B, 0.646, 6e-4) and '0.038' in at(n, 'screens[5].explain.text') and close(A - 0.05, 0.038, 6e-4) and close(B - 0.5, 0.146, 6e-4), f'same log-odds step, different probability steps: {A:.4f}, {B:.4f}')
    w = at(n, 'screens[9].widget')
    ns = {}
    exec(w['prelude'], ns)
    m = LogisticRegression(C=1.0).fit(ns['X_train'], ns['y_train'])
    pp = m.predict_proba(ns['X_test'])[:, 1]
    ex = at(n, 'screens[9].explain.text')
    check('l10.s9.explain', int((pp > 0.5).sum()) == 17 and int(ns['y_test'].sum()) == 28 and '17 of the 100' in ex and '28 defaulted' in ex and np.array_equal(m.predict(ns['X_test']), (pp > 0.5).astype(int)), 'predict is predict_proba cut at 0.5: 17 flagged, 28 defaulted')
    check('l10.s3.model', close(m.intercept_[0], b0, 6e-4) and np.allclose(m.coef_[0], [0.601, -0.536, 0.023], atol=6e-4), 'the printed coefficients are the C = 1.0 fit on the first 300 loans')
    ols = np.polyfit(ns['X_train'][:, 1], ns['y_train'], 1)
    check('l10.s0.line', close(ols[0], -0.0571, 6e-5) and close(ols[1], 0.472, 6e-4), 'the least-squares line of default on cover')
    check('l10.s8.clip', math.isfinite(log_loss([1, 0], [0.0, 0.0], labels=[0, 1])) and 'clips' in at(n, 'screens[8].explain.text'), 'sklearn log_loss stays finite at p = 0')
    check('l10.s10.key', at(n, 'screens[10].widget.answer') == round(sig(-3.15) * 0.6 * 1e4) and wrongv(n, 'screens[10].widget.wrong', 'odds') == round(math.exp(-3.15) * 0.6 * 1e4) and wrongv(n, 'screens[10].widget.wrong', 'no-lgd') == round(sig(-3.15) * 1e4), 'spread = PD times loss given default')
    Xs, ys = np.array([[1.0], [2], [3], [4], [6], [7], [8], [9]]), np.array([0, 0, 0, 0, 1, 1, 1, 1])
    cs = [float(LogisticRegression(C=c, max_iter=100000).fit(Xs, ys).coef_[0, 0]) for c in (1, 1e2, 1e4, 1e6)]
    check('l10.q1.key', all(cs[i + 1] > cs[i] for i in range(3)) and cs[3] > 5 * cs[0], f'separated classes: the slope grows as the penalty is removed, {np.round(cs, 2)}')
    check('l10.q2.key', close(at(n, 'quiz[2].widget.answer'), math.exp(-0.536 * 2), 6e-4), 'odds factor for two units')
    # ---- lesson 11
    n = 'l11-the-boundary'
    w = at(n, 'screens[8].widget')
    ns = {}
    exec(w['prelude'], ns)
    yt, pt, ytr, ptr = (np.array(ns[k]) for k in ('y_test', 'p_test', 'y_train', 'p_train'))
    cost = lambda yv, pv, t, cfp=2000, cfn=50000: int(((pv >= t) & (yv == 0)).sum() * cfp + ((pv < t) & (yv == 1)).sum() * cfn)
    par = at(n, 'screens[0].canvas.params')
    check('l11.s0.arrays', all(int((pt >= k / 20).sum()) == par['flag'][k] and int(((pt >= k / 20) & (yt == 1)).sum()) == par['tp'][k] for k in range(21)) and int(yt.sum()) == 28, 'refused and caught counts at every slider step')
    check('l11.s1.key', close(at(n, 'screens[1].widget.answer'), math.log(0.3 / 0.7), 5e-4), 'boundary log-odds at t = 0.3')
    for r in at(n, 'screens[2].widget.rows'):
        t = float(r[0])
        check(f'l11.s2.row{t}', r[3]['answer'] == int(((pt >= t) & (yt == 0)).sum()) and r[4]['answer'] == int(((pt < t) & (yt == 1)).sum()), f'false positives and negatives at t = {t}')
    for r in at(n, 'screens[3].widget.rows'):
        t = float(r[0])
        check(f'l11.s3.row{t}', r[3]['answer'] == cost(yt, pt, t) if t < 1 else r[3]['answer'] == 28 * 50000, f'total cost at t = {t}')
    bt = min((cost(yt, pt, i / 100), i / 100) for i in range(101))
    btr = min((cost(ytr, ptr, i / 100), i / 100) for i in range(101))
    pr = at(n, 'screens[5].prose')
    check('l11.s5.numbers', bt == (92000, 0.15) and btr == (326000, 0.04) and cost(yt, pt, 0.04) == 94000 and '£92,000' in pr and '£94,000' in pr, f'best threshold on test {bt}, on training {btr}, training choice on test {cost(yt, pt, 0.04)}')
    # the cost rule itself, on calibrated probabilities
    rng = np.random.default_rng(11)
    p = rng.beta(0.6, 6, 400000)
    yv = (rng.uniform(0, 1, 400000) < p).astype(int)
    costs = [cost(yv, p, t) for t in np.arange(0.005, 0.2, 0.005)]
    tbest = float(np.arange(0.005, 0.2, 0.005)[int(np.argmin(costs))])
    said = [v for v in nums(at(n, 'screens[4].widget.lines[3].text')) if 0.03 < v < 0.05]
    check('l11.s4.rule', said == [0.038] and close(2000 / 52000, 0.038, 5e-4) and abs(tbest - 2000 / 52000) <= 0.0051, f'on 400,000 calibrated loans the cheapest threshold is {tbest:.3f}; the rule gives {2000 / 52000:.4f}')
    check('l11.s9.key', close(at(n, 'screens[9].widget.answer'), 300 / 500, 1e-9), 'trade when 200p - 300(1 - p) > 0')
    check('l11.q0.key', close(at(n, 'quiz[0].widget.answer'), 150 / 6150, 5e-4), 'alert threshold')
    check('rev3.i2.key', close(at('review-3', 'items[2].widget.answer'), 1000 / 10000, 1e-9) and close(at('homework-3', 'items[5].widget.answer'), 3000 / 33000, 5e-4), 'cost thresholds in the review and homework')


def section_l12_l13():
    from sklearn.calibration import CalibratedClassifierCV, calibration_curve
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score, roc_curve
    from sklearn.neighbors import KNeighborsClassifier
    n = 'l12-accuracy-not-enough'
    w = at(n, 'screens[7].widget')
    ns = {}
    exec(w['prelude'], ns)
    y, p = np.array(ns['y_test']), np.array(ns['p_test'])
    fl = p >= 0.1
    tp, fp, fn, tn = int((fl & (y == 1)).sum()), int((fl & (y == 0)).sum()), int((~fl & (y == 1)).sum()), int((~fl & (y == 0)).sum())
    rows = at(n, 'screens[1].widget.rows')
    check('l12.s1.key', int(y.sum()) == 50 and tp == int(rows[0][1]) and fp == rows[0][2]['answer'] and fn == rows[1][1]['answer'] and tn == rows[1][2]['answer'], f'confusion matrix at t = 0.1: {tp}, {fp}, {fn}, {tn}')
    r2 = at(n, 'screens[2].widget.rows')
    pr_, rc = tp / (tp + fp), tp / (tp + fn)
    check('l12.s2.key', close(r2[0][1]['answer'], pr_, 6e-4) and close(r2[1][1]['answer'], rc, 6e-4) and close(r2[2][1]['answer'], 2 * pr_ * rc / (pr_ + rc), 6e-4), 'precision, recall, F1')
    acc5 = float(((p >= 0.5) == (y == 1)).mean())
    check('l12.s0.explain', close(at(n, 'screens[0].widget.answer'), 0.95, 1e-9) and '94.9%' in at(n, 'screens[0].explain.text') and close(acc5, 0.949, 1e-9), 'always-no 95%, the model at 0.5 scores 94.9%')
    auc = roc_auc_score(y, p)
    pos, neg = p[y == 1], p[y == 0]
    pairs = float(((pos[:, None] > neg[None, :]).sum() + 0.5 * (pos[:, None] == neg[None, :]).sum()) / (len(pos) * len(neg)))
    fpr, tpr, _ = roc_curve(y, p, drop_intermediate=False)
    area = float(np.trapezoid(tpr, fpr)) if hasattr(np, 'trapezoid') else float(np.trapz(tpr, fpr))
    check('l12.s4.auc', close(pairs, auc, 1e-12) and close(area, auc, 1e-12) and '0.828' in at(n, 'screens[4].explain.text') and close(auc, 0.828, 6e-4), f'AUC as the share of pairs equals the area under the ROC curve: {auc:.4f}')
    t_ = [float(r[0]) for r in at(n, 'screens[4].canvas.params.rows') if r[0]]
    s_ = [float(r[1]) for r in at(n, 'screens[4].canvas.params.rows') if r[1]]
    check('l12.s4.key', close(at(n, 'screens[4].widget.answer'), sum(a > b for a in t_ for b in s_) / (len(t_) * len(s_)), 1e-9), '16 of 20 pairs')
    f2, _, _ = roc_curve(y, p)
    ex8 = at(n, 'screens[8].explain.text')
    check('l12.s8.roc-curve', 'drop_intermediate=False' in ex8 and len(fpr) == len(np.unique(p)) + 1 and len(f2) < len(fpr), f'roc_curve: {len(fpr)} points with drop_intermediate=False for {len(np.unique(p))} distinct scores, {len(f2)} by default')
    for t, rec, prec in ((0.3, 0.16, 0.38), (0.05, 0.78, 0.12)):
        f_ = p >= t
        check(f'l12.s5.team-{t}', close((f_ & (y == 1)).sum() / 50, rec, 0.005) and close((f_ & (y == 1)).sum() / f_.sum(), prec, 0.0051), f'the two reports are the same model at t = {t}')
    rng = np.random.default_rng(12)
    prec = []
    for _ in range(2000):
        sc = rng.uniform(0, 1, 1000)
        yy = np.zeros(1000, int)
        yy[rng.choice(1000, 50, replace=False)] = 1
        prec.append(yy[np.argsort(-sc)[:150]].mean())
    check('l12.s6.key', close(at(n, 'screens[6].widget.answer'), 0.05, 1e-12) and close(float(np.mean(prec)), 0.05, 0.002), f'a random ranking has precision {np.mean(prec):.4f}, the base rate')
    check('l12.s10.key', close(at(n, 'screens[10].widget.answer'), 11 / 40, 1e-9) and any(close(v, math.sqrt(0.55 * 0.45 / 20), 0.006) for v in nums(at(n, 'screens[10].explain.text'))), 'recall 11/40, standard error of the precision')
    f05 = p >= 0.05
    q3 = opt(n, 'quiz[3].widget.options', [o['id'] for o in at(n, 'quiz[3].widget.options') if o.get('correct')][0])['text']
    check('l12.q3.key', int(f05.sum()) == 313 and int((f05 & (y == 1)).sum()) == 39 and '0.125' in q3 and '0.78' in q3, 'precision and recall at t = 0.05')
    # ---- lesson 13
    n = 'l13-calibration'
    w = at(n, 'screens[7].widget')
    ns = {}
    exec(w['prelude'], ns)
    Xtr, ytr, Xte = ns['X_train'], ns['y_train'], ns['X_test']
    yte, pl = np.array(ns['y_test']), np.array(ns['p_logit'])
    k3 = KNeighborsClassifier(3).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    k5 = KNeighborsClassifier(5).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    one = np.isclose(k3, 1.0)
    check('l13.s0.key', int(one.sum()) == 48 and int(yte[one].sum()) == 33 and close(at(n, 'screens[0].widget.answer'), 33 / 48, 1e-9), 'k = 3: 48 loans scored 1, 33 defaulted')
    PY = at(n, 'screens[1].canvas.params.PY')
    check('l13.s1.key', all(close(PY[1][j], yte[np.isclose(k3, v)].mean(), 6e-5) for j, v in enumerate((0, 1 / 3, 2 / 3, 1))) and PY[1][3] < 1 - 0.2 and PY[1][0] > 0.1, 'k-NN is too extreme at both ends')
    for r in at(n, 'screens[2].widget.rows'):
        if isinstance(r[4], dict):
            check(f'l13.s2.{r[0]}', close(r[4]['answer'], int(r[3]) / int(r[1]), 6e-4), 'observed frequency in the bin')
    brier = lambda q: float(np.mean((q - yte) ** 2))
    ex3 = at(n, 'screens[3].explain.text')
    check('l13.s3.key', close(at(n, 'screens[3].widget.answer'), np.mean((np.array([0.9, 0.2, 0.6, 0.1]) - np.array([1, 0, 0, 0])) ** 2), 1e-9) and '0.134' in ex3 and '0.177' in ex3 and close(brier(pl), 0.134, 6e-4) and close(brier(k3), 0.177, 6e-4), f'Brier: logistic {brier(pl):.4f}, k-NN {brier(k3):.4f}')
    # Murphy's decomposition, exact for the four values k = 3 can say
    obar = yte.mean()
    rel = sum(np.isclose(k3, v).mean() * (v - yte[np.isclose(k3, v)].mean()) ** 2 for v in np.unique(k3))
    res = sum(np.isclose(k3, v).mean() * (yte[np.isclose(k3, v)].mean() - obar) ** 2 for v in np.unique(k3))
    check('l13.s3.decomposition', close(rel - res + obar * (1 - obar), brier(k3), 1e-9) and 'minus a resolution part' in ex3, f'Brier = calibration {rel:.4f} - resolution {res:.4f} + uncertainty {obar * (1 - obar):.4f}')
    check('l13.s4.explain', '0.160' in at(n, 'screens[4].explain.text') and close(brier(k5), 0.160, 6e-4), 'k = 5 lowers the Brier score to 0.160')
    p3 = pl ** 3
    grp = (p3 >= 0.2) & (p3 < 0.4)
    check('l13.s5.key', close(roc_auc_score(yte, p3), roc_auc_score(yte, pl), 1e-12) and close(roc_auc_score(yte, pl), 0.818, 6e-4) and int(grp.sum()) == 71 and int(yte[grp].sum()) == 43 and close(at(n, 'screens[5].widget.answer'), 43 / 71, 0.006) and close(brier(p3), 0.177, 6e-4), 'the cubed model: same AUC, 43 of 71 default where it says 0.30')
    check('l13.s6.key', close(float(np.mean((0.233 - yte) ** 2)), 0.182, 6e-4) and close(float(ytr.mean()), 0.233, 1e-9) and close(float(yte.mean()), 0.239, 1e-9) and close(roc_auc_score(yte, np.full(1000, 0.233)), 0.5, 1e-12), 'the constant forecast: calibrated, AUC 0.5, Brier 0.182')
    cal = CalibratedClassifierCV(KNeighborsClassifier(5), method='isotonic', cv=5).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    check('l13.s7.explain', close(brier(cal), 0.149, 6e-4) and '0.160 to 0.149' in at(n, 'screens[7].explain.text'), f'isotonic calibration of k = 5: Brier {brier(cal):.4f}')
    fr, mp = calibration_curve([1, 0, 1, 0], [0.2, 0.1, 0.9, 0.2], n_bins=5)
    check('l13.s8.edge', close(mp[0], (0.2 + 0.1 + 0.2) / 3, 1e-9) and 'lower bin' in at(n, 'screens[8].explain.text'), 'calibration_curve puts a prediction on a bin edge in the lower bin')
    fresh = []
    for s in range(100, 120):
        rng = np.random.default_rng(s)
        lev = np.round(rng.uniform(0.5, 7.5, 2000), 2)
        cov = np.round(np.clip(rng.gamma(3.0, 1.3, 2000), 0.2, 12), 2)
        rng.normal(0, 1, 2000)
        d = (rng.uniform(0, 1, 2000) < 1 / (1 + np.exp(-(-2.0 + 0.6 * lev - 0.55 * cov)))).astype(int)
        X = np.column_stack([lev, cov])
        a, b, c, e = X[:1000], d[:1000], X[1000:], d[1000:]
        q3 = KNeighborsClassifier(3).fit(a, b).predict_proba(c)[:, 1]
        q5 = KNeighborsClassifier(5).fit(a, b).predict_proba(c)[:, 1]
        qc = CalibratedClassifierCV(KNeighborsClassifier(5), method='isotonic', cv=5).fit(a, b).predict_proba(c)[:, 1]
        ql = LogisticRegression(C=1.0).fit(a, b).predict_proba(c)[:, 1]
        fresh.append((np.mean((q3 - e) ** 2), np.mean((q5 - e) ** 2), np.mean((qc - e) ** 2), np.mean((ql - e) ** 2), e[q3 == 1].mean()))
    fresh = np.array(fresh)
    check('l13.fresh-seeds', (fresh[:, 1] < fresh[:, 0]).all() and (fresh[:, 2] < fresh[:, 1]).all() and (fresh[:, 3] < fresh[:, 2]).all() and fresh[:, 4].max() < 0.85, f'20 fresh seeds: Brier k3 {fresh[:, 0].mean():.3f} > k5 {fresh[:, 1].mean():.3f} > calibrated k5 {fresh[:, 2].mean():.3f} > logistic {fresh[:, 3].mean():.3f}; share defaulting where k = 3 says 1: {fresh[:, 4].min():.2f} to {fresh[:, 4].max():.2f}')
    G = lambda f_, pw: pw * math.log(1 + f_) + (1 - pw) * math.log(1 - f_)
    check('l13.s10.key', close(at(n, 'screens[10].widget.answer'), G(0.30, 0.55), 5e-5) and close(wrongv(n, 'screens[10].widget.wrong', 'cal'), G(0.10, 0.55), 5e-5) and close(wrongv(n, 'screens[10].widget.wrong', 'model-p'), G(0.30, 0.65), 5e-5), f'Kelly growth at the overconfident stake {G(0.30, 0.55):.4f}')
    grid = np.linspace(0, 0.9, 9001)
    check('l13.s10.kelly', close(float(grid[np.argmax([G(v, 0.55) for v in grid])]), 2 * 0.55 - 1, 2e-4), 'the growth-optimal stake on an even-money bet is 2p - 1')
    h = 'homework-3'
    check('hw3.i8.key', close(at(h, 'items[8].widget.answer'), G(0.40, 0.58), 5e-5) and close(wrongv(h, 'items[8].widget.wrong', 'kelly'), G(0.16, 0.58), 5e-5), 'Kelly growth in the homework')
    check('hw3.i6.key', close(at(h, 'items[6].widget.answer'), sig(math.log(0.1 / 0.9) + 1.2), 5e-4), 'three turns of leverage')
    check('rev3.keys', close(at('review-3', 'items[0].widget.answer'), sig(0.8), 5e-4) and close(at('review-3', 'items[1].widget.answer'), sig(math.log(0.25) + 0.3), 5e-4) and close(at('review-3', 'items[6].widget.answer'), 0.1 * 0.81 + 0.9 * 0.01, 1e-9) and close(at('review-3', 'items[4].widget.answer'), 10 / 40, 1e-9), 'review 3 keys')


def section_l14():
    n = 'l14-up-or-down'
    w = at(n, 'screens[7].widget')
    ns = {}
    exec(w['prelude'], ns)
    sg, rt = np.array(ns['signal_test']), np.array(ns['ret_test'])
    up = rt > 0
    hits = int(((sg == 1) == up).sum())
    check('l14.s0.key', int(up.sum()) == 135 and close(at(n, 'screens[0].widget.answer'), 135 / 250, 1e-9), 'always up is right on the up days')
    check('l14.s3.explain', hits == 140 and '140 of 250' in at(n, 'screens[3].explain.text'), 'the model calls 140 of 250 days right')
    check('l14.s4.key', close(at(n, 'screens[4].widget.answer'), math.sqrt(0.25 / 250), 5e-5), 'standard error of a hit rate')
    z1 = (hits / 250 - 0.54) / math.sqrt(0.54 * 0.46 / 250)
    check('l14.s5.key', close(at(n, 'screens[5].widget.answer'), z1, 0.005) and close(wrongv(n, 'screens[5].widget.wrong', 'coin'), (0.56 - 0.5) / math.sqrt(0.25 / 250), 0.005), f't against the base rate {z1:.4f}')
    b, c = int(((sg == -1) & ~up).sum()), int(((sg == -1) & up).sum())
    note('l14.s5.paired', f'the hit rate and the base rate come from the same 250 days: the model differs from always up on its {b + c} down calls, right on {b} and wrong on {c}. The paired (McNemar) statistic is ({b} - {c})/sqrt({b + c}) = {(b - c) / math.sqrt(b + c):.2f}, against {z1:.2f} from treating 0.54 as a known chance')
    gross, units = float((sg * rt).sum()), float(np.abs(np.diff(np.r_[0, sg])).sum())
    net = gross - 10 / 1e4 * units
    okt = opt(n, 'screens[6].widget.options', [o['id'] for o in at(n, 'screens[6].widget.options') if o.get('correct')][0])['text']
    ex6 = at(n, 'screens[6].explain.text')
    check('l14.s6.key', '£251k' in okt and close(rt.sum() * 1000, 251, 1.2) and close(gross * 1000, 156, 0.6) and close(net * 1000, 31, 0.6) and int((np.diff(np.r_[0, sg]) != 0).sum()) == 63 and '63 changes' in ex6, f'always long {rt.sum():.4f}, model {gross:.4f} before and {net:.4f} after costs')
    check('l14.s9.key', at(n, 'screens[9].widget.answer') == round(4 * 0.25 / 0.02 ** 2) and wrongv(n, 'screens[9].widget.wrong', 'one-se') == round(0.25 / 0.02 ** 2), 'days for a two-standard-error edge')
    check('l14.s10.key', close(at(n, 'screens[10].widget.answer'), 0.02 / math.sqrt(0.515 * 0.485 / 750), 0.005), 't of 0.535 against 0.515 on 750 days')
    check('l14.q1.key', close(at(n, 'quiz[1].widget.answer'), 0.03 / math.sqrt(0.25 / 250), 0.005), 't of 0.53 on 250 days')
    check('rev3.i8.key', close(at('review-3', 'items[8].widget.answer'), 0.03 / math.sqrt(0.52 * 0.48 / 400), 0.005) and at('homework-3', 'items[7].widget.answer') == round(4 * 0.51 * 0.49 / 0.02 ** 2), 'edge over the base rate in the review and homework')
    # the series: what "drift 0.04% a day" means in the generator
    w3 = at(n, 'screens[3].widget')
    ns3 = {}
    exec(w3['prelude'], ns3)
    r = np.array(ns3['returns'])
    Xf, yf = ns3['make_features'](list(r))
    check('l14.s0.base-rate', sum(yf[730:]) == 135 and len(yf) == 980, 'the test period is the last 250 rows with 135 up days')
    mu, phi, gam = 0.0004, -0.05, -0.03
    mean_r = mu / (1 - phi - 5 * gam)
    long = np.array(ns3['simulate'](400000, 99))
    check('l14.s0.generator-mean', close(float(long.mean()), mean_r, 6e-5), f'long-run mean daily return of simulate: {100 * long.mean():.4f}%, formula mu/(1 - phi - 5 gam) = {100 * mean_r:.4f}%')
    if '0.04% a day' in at(n, 'screens[0].prose'):
        note('l14.s0.drift', f'"Drift is 0.04% a day" is the constant mu in simulate; the pull-back terms make the mean daily return {100 * mean_r:.3f}% ({100 * long.mean():.3f}% over 400,000 simulated days), sd {100 * long.std():.2f}%')
    # with zero drift up days are about half
    z0 = np.array(ns3['simulate'](200000, 5, mu=0.0))
    check('l14.s8.key', close(float((z0 > 0).mean()), 0.5, 0.005), f'zero drift: up days are {100 * (z0 > 0).mean():.1f}% of days')
    # problems 3
    p3 = 'problems-3'
    hr = round(165 / 260, 3)
    check('pr3.i2', close(at(p3, 'items[2].parts[1].widget.answer'), 165 / 260, 6e-4) and close(at(p3, 'items[2].parts[2].widget.answer'), (hr - 0.55) / math.sqrt(0.55 * 0.45 / 260), 0.006) and close(at(p3, 'items[2].parts[3].widget.answer'), 70 * 0.0003 * 2000000, 1e-6), 'hit rate, t and trading cost')
    note('pr3.i2.paired', f'problems-3 item 3: the model differs from always up on 110 down calls, right on 66 and wrong on 44; paired statistic (66 - 44)/sqrt(110) = {(66 - 44) / math.sqrt(110):.2f}, against the keyed {at(p3, "items[2].parts[2].widget.answer")}')
    z = 1.4 - 0.9 * 2 + 0.5
    check('pr3.i0', close(at(p3, 'items[0].parts[0].widget.answer'), sig(z), 6e-4) and close(at(p3, 'items[0].parts[1].widget.answer'), math.exp(-0.9), 6e-4) and close(at(p3, 'items[0].parts[2].widget.answer'), sig(z - 0.9), 6e-4) and close(at(p3, 'items[0].parts[3].widget.answer'), 120 / 150, 1e-9) and close(at(p3, 'items[0].parts[4].widget.answer'), (1.9 - math.log(4)) / 0.9, 6e-4), 'limit-order fill model')
    ece = 100 / 800 * abs(0.40 - 24 / 100) + 700 / 800 * abs(0.04 - 16 / 700)
    check('pr3.i1', close(at(p3, 'items[1].parts[2].widget.answer'), (24 + 760 - 76) / 800, 1e-9) and close(at(p3, 'items[1].parts[4].widget.answer'), ece, 6e-4), f'accuracy and two-bin ECE {ece:.4f}')
    check('pr3.i3', close(at(p3, 'items[3].parts[0].widget.answer'), sig(-1.0), 6e-4) and close(at(p3, 'items[3].parts[1].widget.answer'), 6000 / 24000, 1e-9) and close(at(p3, 'items[3].parts[3].widget.answer'), 0.82 * 6000, 1e-6) and at(p3, 'items[3].parts[4].widget.answer') == round(100 * (0.82 * 6000 - 0.18 * 18000)), 'hedging at the true rate')
    # problems 1 and reviews: bias-variance arithmetic
    p1 = 'problems-1'
    f20, f1 = np.array([17, 18, 16, 17, 17.0]), np.array([23, 18, 19, 17, 23.0])
    check('pr1.i1', close(at(p1, 'items[1].parts[1].widget.answer'), (f20.mean() - 20) ** 2 + f20.var() + 4, 1e-9) and close(at(p1, 'items[1].parts[2].widget.answer'), (f1.mean() - 20) ** 2 + f1.var() + 4, 1e-9) and close(at(p1, 'items[1].parts[3].widget.answer'), 1 + 4 / 5 + 4, 1e-9), 'k-NN bias and variance at the query day')
    tr6, te4 = np.array([4, 7, 5, 9, 6, 11.0]), np.array([8, 6, 10, 12.0])
    check('pr1.i0', close(at(p1, 'items[0].parts[0].widget.answer'), tr6.mean(), 1e-9) and close(at(p1, 'items[0].parts[1].widget.answer'), tr6.var(), 6e-4) and close(at(p1, 'items[0].parts[2].widget.answer'), np.mean((te4 - tr6.mean()) ** 2), 1e-9), 'the ferry constant')
    check('pr1.i3', close(at(p1, 'items[3].parts[3].widget.answer'), 1.20 + 0.24 + 0.36 / 10, 1e-9) and close(at(p1, 'items[3].parts[4].widget.answer'), 1.20 + 0.02 + (2.60 - 1.20 - 0.02) / 10, 1e-9), 'more data shrinks variance only')
    check('rev1.keys', close(at('review-1', 'items[0].widget.answer'), np.mean(np.array([1, -1, 2, 0.0]) ** 2), 1e-9) and close(at('review-1', 'items[3].widget.answer'), 0.2 ** 2 + 0.5 ** 2 + 0.2, 1e-9) and close(at('review-1', 'items[5].widget.answer'), 0.10 + 0.60 / 4 + 0.50, 1e-9) and close(at('review-1', 'items[1].widget.answer'), (5 + 4 + 3) / 3, 1e-9), 'review 1 keys')
    check('rev2.i0.key', close(at('review-2', 'items[0].widget.answer'), 1 - 9.2 / 9.0, 5e-5), 'review 2 test R2')
    p2 = 'problems-2'
    fc = lambda x, wk: 20 + 1.5 * x + 8 * wk + 0.5 * x * wk
    days = [(12, 1, 55), (10, 0, 33), (16, 0, 45), (6, 1, 38)]
    mse = np.mean([(yv - fc(x, wk)) ** 2 for x, wk, yv in days])
    bse = np.mean([(yv - 40) ** 2 for _, _, yv in days])
    check('pr2.i0', close(at(p2, 'items[0].parts[2].widget.answer'), mse, 1e-9) and close(at(p2, 'items[0].parts[3].widget.answer'), bse, 1e-9) and close(at(p2, 'items[0].parts[4].widget.answer'), 1 - mse / bse, 6e-4), 'bike hire: test MSE, baseline and test R2')


def main():
    for sec in (section_code, section_l1, section_l2, section_l3, section_l4, section_l5_l6, section_l7, section_l8_l9, section_l10_l11, section_l12_l13, section_l14):
        try:
            sec()
        except Exception as exn:  # a crash is a failure of the script, not a pass
            COUNT[0] += 1
            FAILS.append(sec.__name__)
            print(f'FAIL {sec.__name__}: script error {type(exn).__name__}: {exn}')
    print(f'{COUNT[0]} checks, {len(FAILS)} failed, {len(NOTES)} notes')
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
