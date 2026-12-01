#!/usr/bin/env python3
"""Concept checks for fin-ml L1 to L3, audit round 3 (blind).

Every check loads the content JSON, pulls the value or string at its path and tests it against a
recomputation (closed form, the lesson's own seeded generator executed from the JSON, quadrature
or a seeded Monte Carlo). Nothing is hard-coded from the sentence under test.
Exit 0 when every check passes. A check that fails because the content is wrong stays failing.
Run from the repo root:  <venv python> docs/reports/fin-ml-L1-3-concepts-r3.py
"""
import json, math, os, re, sys, warnings
import numpy as np
import pandas as pd
from scipy import integrate
from scipy.optimize import brentq
from scipy.stats import norm

warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CD = os.path.join(ROOT, 'app', 'content', 'courses')
FAILS, N, SITES = [], [0], []
_cache = {}


def doc(name, course='fin-ml'):
    k = (course, name)
    if k not in _cache:
        _cache[k] = json.load(open(os.path.join(CD, course, name + '.json')))
    return _cache[k]


def get(name, path):
    o = doc(name)
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o


def check(site, cond, detail=''):
    N[0] += 1
    SITES.append((site, bool(cond)))
    if not cond:
        FAILS.append((site, detail))
        print('FAIL %s :: %s' % (site, detail))


def dec(s):
    s = s.replace(',', '')
    return len(s.split('.')[1]) if '.' in s else 0


def printed(name, path, pattern, true, scale=1.0, what=''):
    """The first number captured by `pattern` in the string at path must equal `true` at its printed precision."""
    txt = get(name, path)
    m = re.search(pattern, txt)
    site = '%s | %s' % (name, path)
    if not m:
        check(site, False, 'pattern %r not found (%s)' % (pattern, what))
        return
    s = m.group(1).replace('−', '-').replace(',', '').rstrip('.')
    v = true * scale
    ok = abs(round(v, dec(s)) - float(s)) < 0.5 * 10 ** (-dec(s)) + 1e-12
    check(site, ok, '%s: prints %s, recomputed %.6g' % (what or pattern, s, v))


def keyed(name, path, true, what=''):
    """A numeric widget (or table cell) at path: the key must be within its own tolerance of `true`."""
    w = get(name, path)
    tol = w.get('tol', {}).get('abs', 0) if isinstance(w, dict) else 0
    a = w['answer'] if 'answer' in w else w['value']
    check('%s | %s' % (name, path), abs(a - true) <= tol + 1e-9, '%s: key %s, recomputed %.6g, tol %s' % (what, a, true, tol))


def env(name, path, sol=True):
    w = get(name, path)
    g = {}
    exec(w.get('prelude', ''), g)
    if sol:
        exec(w['solution'], g)
    return g


Phi, Pinv = norm.cdf, norm.ppf
EG = 0.5772156649015329
afml = lambda p: 2 * Phi((p - 0.5) / math.sqrt(p * (1 - p))) - 1
sr_se = lambda sr, n, g3=0.0, g4=3.0: math.sqrt((1 - g3 * sr + (g4 - 1) / 4 * sr * sr) / (n - 1))
emax = lambda Nn, V=1.0: 0.0 if Nn <= 1 else math.sqrt(V) * ((1 - EG) * Pinv(1 - 1 / Nn) + EG * Pinv(1 - 1 / (Nn * math.e)))
exact_max = lambda Nn: integrate.quad(lambda x: x * Nn * norm.pdf(x) * Phi(x) ** (Nn - 1), -10, 12)[0]
S252 = math.sqrt(252)

# ------------------------------------------------------------------ l1
L1 = 'l1-fixed-horizon'
px = get(L1, 'screens[0].canvas.params.series[0].values')
up5 = ['d%d' % t for t in range(len(px) - 5) if px[t + 5] > px[t]]
check(L1 + ' | screens[0].widget.answer', sorted(get(L1, 'screens[0].widget.answer')) == sorted(up5), 'five-day-up set %s' % up5)
nd = ['d%d' % t for t in range(len(px) - 1) if px[t + 1] > px[t]]
check(L1 + ' | screens[0].widget.wrong[0].set', sorted(get(L1, 'screens[0].widget.wrong[0].set')) == sorted(nd), 'next-day set %s' % nd)
d5 = np.array(get(L1, 'screens[1].canvas.params.data'))
g = env(L1, 'screens[7].widget'); g.update(env(L1, 'screens[2].widget')); g.update(env(L1, 'screens[8].widget'))
p21 = g['make_prices'](750, seed=21)
fh = (np.array(p21[5:]) / np.array(p21[:-5]) - 1) * 100
check(L1 + ' | screens[1].canvas.params.data', len(d5) == len(fh) and np.allclose(d5, fh, atol=6e-4), 'chart data are the seeded five-day returns')
n_small = int(((d5 >= -1) & (d5 < 1)).sum())
printed(L1, 'screens[1].feedback.correct', r'hold (\d+) of', n_small, what='labels within 1%')
printed(L1, 'screens[1].feedback.correct', r'(\d+)%', n_small / len(d5) * 100, what='share within 1%')
printed(L1, 'screens[1].explain.text', r'(\d+) labels rest on moves under 0\.1%', int((np.abs(d5) < 0.1).sum()), what='labels under 0.1%')
check(L1 + ' | screens[1].widget.answer', get(L1, 'screens[1].widget.answer') == ['b7', 'b8'] and get(L1, 'screens[1].canvas.params.bins.min') == -8, 'bars b7, b8 are -1..0 and 0..1')
rp = np.array(g['make_regime_prices'](500, seed=11))
sr1 = rp[1:] / rp[:-1] - 1
typ = [sr1[:250].std(ddof=1) * math.sqrt(5) * 100, sr1[250:].std(ddof=1) * math.sqrt(5) * 100]
printed(L1, 'screens[5].prose', r'is ([\d.]+)% in the calm', typ[0], what='calm typical 5-day move (daily sd x root 5)')
printed(L1, 'screens[5].prose', r'and ([\d.]+)% in the wild', typ[1], what='wild typical 5-day move (daily sd x root 5)')
printed(L1, 'screens[4].prose', r'about ([\d.]+) times larger', typ[1] / typ[0], what='wild over calm daily sd')
rows = get(L1, 'screens[4].widget.rows')
R5 = rp[5:] / rp[:-5] - 1
cnt = lambda a: int((np.abs(R5[a:a + 225]) > 0.01).sum())
check(L1 + ' | screens[4].widget.rows', any(cnt(a) == int(rows[0][2]) for a in range(0, 30)) and any(cnt(a) == int(rows[1][2]) for a in range(250, 272)), 'a 225-day window in each half gives the printed counts')
for i in (0, 1):
    keyed(L1, 'screens[4].widget.rows[%d][3]' % i, int(rows[i][2]) / int(rows[i][1]), 'share beyond 1%')
o = get(L1, 'screens[5].widget.options[0].text')
m = re.findall(r'(\d+\.\d+)', o)
check(L1 + ' | screens[5].widget.options[0].text', abs(float(m[0]) - round(1 / round(typ[0], 2), 2)) < 1e-9 and abs(float(m[1]) - round(1 / round(typ[1], 2), 2)) < 1e-9, 'one per cent in typical moves: %s' % m)
bar = 0.5 * 1.8 * math.sqrt(5)
printed(L1, 'screens[6].feedback.correct', r'bar is ([\d.]+)%', bar, what='dead-zone bar')
pts = {q['id']: q['x'] for q in get(L1, 'screens[6].canvas.state.points')}
check(L1 + ' | screens[6].widget.answer', sorted(get(L1, 'screens[6].widget.answer')) == sorted(k for k, v in pts.items() if abs(v) <= bar), 'returns inside the bar')
check(L1 + ' | screens[6].widget.wrong', sorted(get(L1, 'screens[6].widget.wrong[0].set')) == sorted(k for k, v in pts.items() if abs(v) <= 0.9) and sorted(get(L1, 'screens[6].widget.wrong[1].set')) == sorted(k for k, v in pts.items() if abs(v) <= 1.8), 'slips: no root, root rounded to 2')
lab = np.array(g['dead_zone_label'](g['log_returns'](rp.tolist()), 5, 20, 0.5)); tt = np.arange(19, 19 + len(lab))
# the lesson counts 225 labelled days in each half: the printed shares must hold on such a window of each half
wins = lambda lo, hi: [round(float((lab[(tt >= a) & (tt < a + 225)] != 0).mean() * 100)) for a in range(lo, hi)]
e7 = get(L1, 'screens[7].explain.text')
check(L1 + ' | screens[7].explain.text (calm)', int(re.search(r'Here (\d+)% of calm', e7).group(1)) in wins(19, 26), 'calm share with the scaled bar, 225-day windows: %s' % sorted(set(wins(19, 26))))
check(L1 + ' | screens[7].explain.text (wild)', int(re.search(r'and (\d+)% of wild', e7).group(1)) in wins(250, 271), 'wild share with the scaled bar, 225-day windows: %s' % sorted(set(wins(250, 271))))
check(L1 + ' | screens[7].explain.text (fixed 1%)', '46% and 79%' in e7 and round(100 * int(rows[0][2]) / 225) == 46 and round(100 * int(rows[1][2]) / 225) == 79, 'fixed 1 per cent shares')
y5 = np.array(g['fixed_horizon_label'](p21, 5))
printed(L1, 'screens[8].explain.text', r'split ([\d.]+) down', (y5 == -1).mean(), what='down share')
printed(L1, 'screens[8].explain.text', r'split is ([\d.]+) up', (y5[522:] == 1).mean(), what='up share of last 224')
printed(L1, 'screens[9].prose', r'([\d.]+)% of labels are', (y5[522:] == 1).mean() * 100, what='base rate of test rows')
keyed(L1, 'screens[11].widget', ((350 - 250) * 0.05 + (200 - 200) * 1.0) / 1000 / 100 - 0.001, 'net per trade')
keyed(L1, 'screens[11].widget.wrong[0]', 100 * 0.05 / 1000 / 100, 'gross slip')
keyed(L1, 'quiz[0].widget', 4 / 5, 'overlap of neighbouring 5-day labels')
check(L1 + ' | quiz[1].widget.options[0].text', '19 of their 20' in get(L1, 'quiz[1].widget.options[0].text'), 'neighbouring 20-day labels share 19 days')

# empirical: shuffled folds and out-of-bag scores flatter a model on overlapping labels (l1 quiz[1], l4 screens[7])
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import KFold, cross_val_score
accs_shuf, accs_oob, accs_wf = [], [], []
for seed in range(6):
    rng = np.random.default_rng(900 + seed)
    r = 0.01 * rng.standard_normal(1200); c = np.cumsum(r)
    t = np.arange(20, 1180)
    X = np.c_[c[t] - c[t - 10], c[t] - c[t - 20], [r[i - 19:i + 1].std() for i in t]]
    y = (c[t + 20] - c[t] > 0).astype(int)
    rf = RandomForestClassifier(n_estimators=120, oob_score=True, random_state=0, min_samples_leaf=1).fit(X, y)
    accs_oob.append(rf.oob_score_)
    accs_shuf.append(cross_val_score(RandomForestClassifier(n_estimators=60, random_state=0), X, y, cv=KFold(5, shuffle=True, random_state=0)).mean())
    cut = 800
    accs_wf.append(RandomForestClassifier(n_estimators=60, random_state=0).fit(X[:cut - 20], y[:cut - 20]).score(X[cut:], y[cut:]))
check(L1 + ' | quiz[1].explain.text (Monte Carlo, 6 seeds of pure noise)', np.mean(accs_shuf) > 0.6 and min(accs_shuf) > 0.55, 'shuffled 5-fold accuracy on noise %.3f, purged later block %.3f' % (np.mean(accs_shuf), np.mean(accs_wf)))
check('l4-overlapping-labels | screens[7].widget.options[0].text (Monte Carlo)', np.mean(accs_oob) > 0.6 and abs(np.mean(accs_wf) - 0.5) < 0.08, 'out-of-bag accuracy on noise %.3f against %.3f on a purged later block' % (np.mean(accs_oob), np.mean(accs_wf)))

# ------------------------------------------------------------------ l2
L2 = 'l2-triple-barrier'
g2 = env(L2, 'screens[7].widget'); g2.update(env(L2, 'screens[8].widget')); g2.update(env(L2, 'screens[2].widget'))
path = get(L2, 'screens[0].canvas.params.series[0].values')
ft = g2['first_touch'](path, 103, 97, 10)
check(L2 + ' | screens[0].widget.answer', ft == (-1, 7) and get(L2, 'screens[0].widget.answer') == ['mdn'], 'first touch %s' % (ft,))
printed(L2, 'screens[0].explain.text', r'for a ([\d.]+)% loss', (1 - path[7] / path[0]) * 100, what='loss at the stop')
labs = get(L2, 'screens[1].canvas.params.params.labs')
ks = [0.5 + 0.5 * i for i in range(6)]
res = [g2['first_touch'](path, 100 * (1 + k * 0.015), 100 * (1 - k * 0.015), 10) for k in ks]
okl = all((('profit' in s and r[0] == 1) or ('stop' in s and r[0] == -1) or ('time' in s and r[0] == 0)) and ('day %d' % r[1]) in s for s, r in zip(labs, res))
check(L2 + ' | screens[1].canvas.params.params.labs', okl, 'slider captions against first_touch: %s' % res)
keyed(L2, 'screens[1].widget', min(k for k, r in zip(ks, res) if r[0] == 0), 'smallest k that times out')
P21 = g2['make_prices'](1000, seed=21); v21 = g2['rolling_vol'](P21, 20)
cp = get(L2, 'screens[3].canvas.params.params')
sh = [g2['barrier_hit_shares'](g2['triple_barrier_labels'](P21, v21, 0.5 + 0.5 * i, 10)) for i in range(8)]
check(L2 + ' | screens[3].canvas.params.params', [s[0] for s in sh] == cp['U'] and [s[1] for s in sh] == cp['L'] and [s[2] for s in sh] == cp['T'], 'class shares by k')
keyed(L2, 'screens[3].widget', min(0.5 + 0.5 * i for i in range(8) if sh[i][2] > 0.5), 'smallest k with over half time-outs')
check(L2 + ' | screens[3].explain.text', all(s[0] > s[1] for s in sh), 'profit beats stop at every k')
for i, (u, l) in enumerate(((80.96, 79.04), (83.2, 76.8))):
    sg = (0.006, 0.02)[i]
    keyed(L2, 'screens[4].widget.rows[%d][1]' % i, 80 * (1 + 2 * sg)); keyed(L2, 'screens[4].widget.rows[%d][2]' % i, 80 * (1 - 2 * sg))
rpl = rp.tolist(); vr_ = g2['rolling_vol'](rpl, 20)


def half(kind, s, e):
    E = [g2['first_touch'](rpl[t:t + 11], rpl[t] * (1 + (0.02 if kind == 'fix' else 2 * vr_[t])), rpl[t] * (1 - (0.02 if kind == 'fix' else 2 * vr_[t])), 10) for t in range(s, e)]
    lb = [x[0] for x in E]
    return {'up': lb.count(1) / len(lb), 'dn': lb.count(-1) / len(lb), 'tm': lb.count(0) / len(lb), 'days': float(np.mean([x[1] for x in E])), 'n0': lb.count(0), 'n': len(lb)}

fx = {'calm': half('fix', 20, 240), 'wild': half('fix', 270, 490)}
sgm = {'calm': half('sig', 20, 240), 'wild': half('sig', 270, 490)}
cv = get(L2, 'screens[5].canvas.state.values'); ev = get(L2, 'screens[5].explain.canvas.values')
check(L2 + ' | screens[5].canvas.state.values', all(abs(cv[h][k] - fx[h][k]) < 6e-5 for h in fx for k in ('up', 'dn', 'tm')), 'fixed 2% shares by half')
check(L2 + ' | screens[5].explain.canvas.values', all(abs(ev[h][k] - sgm[h][k]) < 6e-5 for h in sgm for k in ('up', 'dn', 'tm')), '2 sigma shares by half')
wild_to = fx['wild']['tm']
printed(L2, 'screens[5].widget.options[2].why', r'So (\d+)% of calm', fx['calm']['tm'] * 100, what='calm time-outs')
printed(L2, 'screens[5].widget.options[2].why', r'against ([\d.]+)% of wild', wild_to * 100, what='wild time-outs (%d of %d)' % (fx['wild']['n0'], fx['wild']['n']))
printed(L2, 'screens[5].feedback.byKey.same', r'and ([\d.]+)% of wild', wild_to * 100, what='wild time-outs (%d of %d)' % (fx['wild']['n0'], fx['wild']['n']))
printed(L2, 'screens[5].hints[2].text', r'Wild: ([\d.]+)\.', wild_to, what='wild time-out share (%d of %d)' % (fx['wild']['n0'], fx['wild']['n']))
printed(L2, 'screens[5].hints[2].text', r'Calm: ([\d.]+) time-outs', fx['calm']['tm'], what='calm time-out share')
dsd = [sr1[:250].std(ddof=1) * 100, sr1[250:].std(ddof=1) * 100]
printed(L2, 'screens[5].widget.options[2].why', r'It is ([\d.]+) daily standard deviations when calm', 2 / dsd[0], what='2% in calm daily sds')
printed(L2, 'screens[5].widget.options[2].why', r'and (\d+) when wild', 2 / dsd[1], what='2% in wild daily sds')
printed(L2, 'screens[5].explain.text', r'take ([\d.]+) days on average', fx['calm']['days'], what='calm days held, fixed')
printed(L2, 'screens[5].explain.text', r'wild ones ([\d.]+)\.', fx['wild']['days'], what='wild days held, fixed')
printed(L2, 'screens[5].explain.text', r'time-outs ([\d.]+) and', sgm['calm']['tm'], what='calm time-outs, scaled')
printed(L2, 'screens[5].explain.text', r'and ([\d.]+), holding', sgm['wild']['tm'], what='wild time-outs, scaled')  # r4 fix pass: text now 'holding 5.6 and 5.7 days'
printed(L2, 'screens[5].explain.text', r'holding ([\d.]+) and', sgm['calm']['days'], what='calm days held, scaled')
printed(L2, 'screens[5].explain.text', r'holding [\d.]+ and ([\d.]+) days', sgm['wild']['days'], what='wild days held, scaled')
check(L2 + ' | screens[5].explain.text (about 5.6 days each)', abs(sgm['calm']['days'] - 5.6) < 0.15 and abs(sgm['wild']['days'] - 5.6) < 0.15, 'days held with scaled barriers %.2f, %.2f' % (sgm['calm']['days'], sgm['wild']['days']))
sh32 = g2['barrier_hit_shares'](g2['triple_barrier_labels'](P21, v21, 3, 2))
printed(L2, 'screens[8].explain.text', r'(\d+)% of labels are', sh32[2] * 100, what='time-outs at k=3, h=2')
check(L2 + ' | screens[9].widget.options', '49.25' in get(L2, 'screens[9].widget.options[0].text') and abs(50 * 0.985 - 49.25) < 1e-9 and '48.50' in get(L2, 'screens[9].widget.options[1].text') and '51.50' in get(L2, 'screens[9].widget.options[2].text'), 'asymmetric barriers')
printed(L2, 'quiz[0].explain.text', r'approx ([\d.]+)\\%', math.sqrt(10), what='10-day spread at 1% a day')
# quiz[3]: "in calm spells most labels time out". Monte Carlo of driftless daily returns at the item's own numbers
q3 = get(L2, 'quiz[3].prose')
mlim = re.search(r'(\d+)-day (?:time )?limit', q3)
hq = int(mlim.group(1)) if mlim else 10        # the lesson's standing limit when the item states none
rng = np.random.default_rng(31)
pth = np.cumprod(1 + 0.005 * rng.standard_normal((200000, hq)), axis=1) - 1
calm_to = 1 - (np.abs(pth).max(axis=1) >= 0.015).mean()
pth = np.cumprod(1 + 0.03 * rng.standard_normal((200000, 2)), axis=1) - 1
wild_hit2 = (np.abs(pth).max(axis=1) >= 0.015).mean()
check(L2 + ' | quiz[3].widget.options[0].text (Monte Carlo, 200,000 paths)', calm_to > 0.5 and wild_hit2 > 0.5, 'limit %s: at sigma 0.5%% the 1.5%% barriers time out on %.3f of entries (needs over half); wild two-day hits %.3f' % (('%d days stated' % hq) if mlim else 'not stated, lesson standard 10 days', calm_to, wild_hit2))

# ------------------------------------------------------------------ l3
L3 = 'l3-meta-labelling'
g3 = env(L3, 'screens[8].widget'); g3.update(env(L3, 'screens[5].widget')); g3.update(env(L3, 'screens[4].widget'))
tbl = get(L3, 'screens[0].canvas.params.rows')
paid = ['r%d' % i for i, r in enumerate(tbl) if (r[1], r[2]) in (('Long', 'upper'), ('Short', 'lower'))]
check(L3 + ' | screens[0].widget.answer', sorted(get(L3, 'screens[0].widget.answer')) == sorted(paid), 'paying trades %s' % paid)
Xm, ym = g3['meta_dataset'](20); ym = np.array(ym)
printed(L3, 'screens[1].prose', r'pays (\d+)% of the time', ym[:900].mean() * 100, what='training base rate')
grp = np.array_split(np.argsort(Xm[:900, 0], kind='stable'), 5)
vals = get(L3, 'screens[1].canvas.state.values')
check(L3 + ' | screens[1].canvas.state.values', all(abs(vals['v%d' % i] - ym[:900][gi].mean()) < 0.0051 for i, gi in enumerate(grp)), 'pay rate by volatility quintile %s' % [round(float(ym[:900][gi].mean()), 3) for gi in grp])
pm = np.array(g3['fit_meta_model'](Xm[:900], ym[:900].tolist(), Xm[900:]))
pr = {th: g3['meta_precision_recall'](ym[900:], pm, th) for th in (0, 0.3, 0.4, 0.5, 0.6, 0.7)}
printed(L3, 'screens[5].explain.text', r'precision ([\d.]+) and recall', pr[0.5][0], what='precision at 0.5')
printed(L3, 'screens[5].explain.text', r'recall ([\d.]+)\.', pr[0.5][1], what='recall at 0.5')
printed(L3, 'screens[5].explain.text', r'and precision ([\d.]+), the primary', pr[0][0], what='base rate')
f1 = lambda a: 2 * a[0] * a[1] / (a[0] + a[1])
ptsc = {q['id']: q for q in get(L3, 'screens[6].canvas.state.points')}
check(L3 + ' | screens[6].canvas.state.points', all(abs(ptsc['t%d' % int(th * 100)]['y'] - f1(pr[th])) < 2e-4 for th in (0.3, 0.4, 0.5, 0.6, 0.7)), 'F1 by threshold %s' % {th: round(f1(pr[th]), 4) for th in pr if th})
check(L3 + ' | screens[6].widget.answer', get(L3, 'screens[6].widget.answer') == ['t%d' % int(100 * max((0.3, 0.4, 0.5, 0.6, 0.7), key=lambda th: f1(pr[th])))], 'threshold with the highest F1')
printed(L3, 'screens[6].feedback.byKey.t70', r'only (\d+) trades', int((pm >= 0.7).sum()), what='trades at 0.7')
printed(L3, 'screens[6].explain.text', r'(\d+) trades at', int((pm >= 0.6).sum()), what='trades at 0.6')
printed(L3, 'screens[6].explain.text', r'not (\d+) at', int((pm >= 0.5).sum()), what='trades at 0.5')
from sklearn.linear_model import LogisticRegression
printed(L3, 'screens[8].explain.text', r'volatility is (-[\d.]+)', LogisticRegression().fit(Xm[:900], ym[:900]).coef_[0][0], what='slope on volatility')
keyed(L3, 'screens[9].widget', ym[900:].mean(), 'test base rate')
printed(L3, 'screens[9].hints[2].text', r'(\d+) of 571', int(ym[900:].sum()), what='paying test trades')
keyed(L3, 'screens[9].widget.wrong[0]', ym[:900].mean(), 'training base rate slip')
try:
    LogisticRegression().fit(Xm[:50], np.ones(50)); one_class = False
except ValueError:
    one_class = True
check(L3 + ' | screens[10].widget.options[2].why', one_class, 'default LogisticRegression refuses a one-class target')
keyed(L3, 'screens[11].widget', (0.58 * 2.0 - 0.42 * 1.5) / 100, 'kept calls'); keyed(L3, 'screens[11].widget.wrong[0]', (0.45 * 2.0 - 0.55 * 1.5) / 100, 'all calls')
printed(L3, 'screens[11].explain.text', r'year (\d+)% against', 160 * (0.58 * 2.0 - 0.42 * 1.5), what='summed kept returns')
printed(L3, 'screens[11].explain.text', r'against (\d+)% in', 400 * (0.45 * 2.0 - 0.55 * 1.5), what='summed all returns')
pt = g3['make_trend_prices'](1500, 20); evs = g3['tb_events'](pt, g3['rolling_vol'](pt, 20), 2.5, 10, 20); lb = np.array([e[0] for e in evs])
printed(L3, 'quiz[2].prose', r'about (\d+)% of its calls', ((lb == 1).mean() + (lb == -1).mean()) / 2 * 100, what='coin-toss primary pay rate')
printed(L3, 'quiz[3].explain.text', r'precision ([\d.]+) on', pr[0.6][0], what='precision at 0.6')

# ------------------------------------------------------------------ l4
L4 = 'l4-overlapping-labels'
g4 = env(L4, 'screens[6].widget'); g4.update(env(L4, 'screens[3].widget'))
u4 = g4['average_uniqueness']([0, 2, 4, 8], [3, 5, 6, 9], 10)
for i in range(4):
    keyed(L4, 'screens[1].widget.rows[%d][2]' % i, u4[i], 'uniqueness')
printed(L4, 'screens[1].explain.text', r'add up to \$([\d.]+)\$', sum((0.75, 0.5, 2 / 3, 1.0)), what='effective labels')
st, en, lbs, nd_ = g4['label_windows'](21, 2, 10); u10 = np.array(g4['average_uniqueness'](st, en, nd_))
hist = np.histogram(u10, bins=[0, .1, .2, .3, .4, .5, .6])[0]
vv = get(L4, 'screens[4].canvas.state.values')
check(L4 + ' | screens[4].canvas.state.values', [vv['u%d' % i] for i in range(6)] == hist.tolist(), 'uniqueness histogram %s' % hist.tolist())
printed(L4, 'screens[4].prose', r'mean weight is ([\d.]+)', u10.mean(), what='mean uniqueness')
keyed(L4, 'screens[4].widget', u10.sum(), 'effective n'); keyed(L4, 'screens[4].widget.wrong[1]', len(u10) / round(u10.mean(), 4), 'inverted slip')
st, en, lbs, nd_ = g4['label_windows'](21, 2, 20); u20 = g4['average_uniqueness'](st, en, nd_); h20 = [1 if z == 1 else 0 for z in lbs]
pn = float(np.mean(h20)); sen = math.sqrt(pn * (1 - pn) / len(h20)); pw, sew = g4['weighted_hit_rate_se'](h20, u20)
T5 = 'screens[5].prose'
printed(L4, T5, r'([\d.]+)% of the series', pn * 100, what='profit share'); printed(L4, T5, r"series' (\d+) labels", len(h20), what='labels')
printed(L4, T5, r'= ([\d.]+)\\%', sen * 100, what='naive se'); printed(L4, T5, r'are ([\d.]+) standard errors', (pn - 0.5) / sen, what='naive z'); printed(L4, T5, r'sum to (\d+)', sum(u20), what='effective n')
printed(L4, 'screens[5].explain.text', r'hit rate is ([\d.]+) and', pw, what='weighted hit rate'); printed(L4, 'screens[5].explain.text', r'its se ([\d.]+),', sew, what='weighted se')
printed(L4, 'screens[5].explain.text', r'That is ([\d.]+) se', (pw - 0.5) / sew, what='honest z')
iv = get(L4, 'screens[5].explain.canvas.intervals.honest')
check(L4 + ' | screens[5].explain.canvas.intervals.honest', abs(iv['from'] - (pw - 2 * sew)) < 6e-4 and abs(iv['to'] - (pw + 2 * sew)) < 6e-4, 'honest interval')
rw = get(L4, 'screens[7].canvas.params.rows')
check(L4 + ' | screens[7].canvas.params.rows', all(abs(float(r[3]) - float(r[1]) / sum(float(x[1]) for x in rw)) < 6e-4 for r in rw), 'weighted bootstrap probabilities')
keyed(L4, 'screens[8].widget', (7 + 3 * 0.5) / 10, 'uniqueness of A'); printed(L4, 'screens[8].explain.text', r': ([\d.]+) in all', 0.85 + 1.5, what='total')
se180 = math.sqrt(0.53 * 0.47 / 180)
keyed(L4, 'screens[10].widget', 0.03 / se180, 't with n_eff'); keyed(L4, 'screens[10].widget.wrong[0]', 0.03 / math.sqrt(0.53 * 0.47 / 2000), 'claimed t'); keyed(L4, 'screens[10].widget.wrong[1]', 0.03 / math.sqrt(0.53 * 0.47 / 2000) * 180 / 2000, 'ratio slip')
printed(L4, 'screens[10].explain.text', r'to ([\d.]+)%', se180 * 100, what='se with 180')
printed(L4, 'quiz[2].explain.text', r'about ±(\d+) points', 2 * sew * 100, what='honest 2 se interval')
# Monte Carlo: is the sum of uniqueness a fair working n? 300 fresh seeds of the lesson's own generator
shs, ses = [], []
for s in range(1000, 1300):
    st, en, lbs, nd_ = g4['label_windows'](s, 2, 20); hh = [1 if z == 1 else 0 for z in lbs]
    shs.append(np.mean(hh)); ses.append(g4['weighted_hit_rate_se'](hh, g4['average_uniqueness'](st, en, nd_))[1])
true_sd = float(np.std(shs, ddof=1)); nv = math.sqrt(np.mean(shs) * (1 - np.mean(shs)) / 961)
check(L4 + ' | screens[4].explain.text, summary.trap (Monte Carlo, 300 seeds)', 0.75 < true_sd / np.mean(ses) < 1.33 and true_sd / nv > 2, 'sampling sd of the hit rate %.4f; n_eff se %.4f; naive se %.4f' % (true_sd, np.mean(ses), nv))

# ------------------------------------------------------------------ l5
L5 = 'l5-features-that-do-not-drift'
c0 = get(L5, 'screens[0].canvas.params'); pxw = np.array(c0['series'][0]['values']); dts = c0['dates']
ntr = sum(1 for d in dts if d < '2021')
printed(L5, 'screens[0].feedback.correct', r'(\d+) of the', int((pxw[ntr:] > pxw[:ntr].max()).sum()), what='test weeks above the training max')
printed(L5, 'screens[0].feedback.correct', r'of the (\d+) test', len(pxw) - ntr, what='test weeks')
printed(L5, 'screens[0].feedback.correct', r'\(([\d.]+)%\)', (pxw[ntr:] > pxw[:ntr].max()).mean() * 100, what='share above')
printed(L5, 'screens[0].explain.text', r'maximum of £([\d.]+)\.', pxw[:ntr].max(), what='training maximum')
from sklearn.tree import DecisionTreeRegressor
rw_ = np.diff(np.log(pxw)) * 100
tr = DecisionTreeRegressor(max_depth=4, random_state=0).fit(pxw[:ntr - 1].reshape(-1, 1), rw_[:ntr - 1])
above = pxw[ntr:][pxw[ntr:] > pxw[:ntr].max()]
check(L5 + ' | screens[0].widget.options[0].text', len(set(tr.apply(above.reshape(-1, 1)))) == 1, 'a fitted tree sends every test week above the training max to one leaf')
tb = get(L5, 'screens[2].canvas.params.rows'); bp = np.array_split(pxw, 5); br = np.array_split(rw_, 5)
check(L5 + ' | screens[2].canvas.params.rows', all(abs(float(tb[i][1]) - bp[i].mean()) < 0.051 and abs(float(tb[i][2]) - bp[i].std()) < 0.051 and abs(float(tb[i][3]) - br[i].mean()) < 0.0051 and abs(float(tb[i][4]) - br[i].std()) < 0.0051 for i in range(5)), 'block means and sds')
zc = (pxw - pxw.mean()) / pxw.std(ddof=1)
printed(L5, 'screens[7].explain.text', r'averaging (-[\d.]+) in training', zc[:ntr].mean(), what='training mean of z'); printed(L5, 'screens[7].explain.text', r'and ([\d.]+) in test', zc[ntr:].mean(), what='test mean of z')
check(L5 + ' | screens[7].canvas.params.series[0].values', np.allclose(get(L5, 'screens[7].canvas.params.series[0].values'), zc, atol=6e-4), 'full-sample z of the price')
rt = get(L5, 'screens[8].canvas.params'); rv = np.array(rt['series'][0]['values']); rd = rt['dates']
pre = rv[[d < '2022' for d in rd]]; post = rv[[d >= '2022' for d in rd]]
printed(L5, 'screens[8].prose', r'between ([\d.]+)% and', pre.min(), what='low of the rate'); printed(L5, 'screens[8].prose', r'and ([\d.]+)% for twelve', pre.max(), what='high before 2022'); printed(L5, 'screens[8].prose', r'rose to ([\d.]+)%', post.max(), what='final rate')
check(L5 + ' | screens[8].widget.options[0].why (mean under 1% for twelve years)', pre.mean() < 1 and len(pre) == 48, 'mean before 2022 %.2f%% over %d quarters' % (pre.mean(), len(pre)))
printed(L5, 'screens[8].widget.options[0].why', r'and ([\d.]+)% over the two years after', post.mean(), what='mean of the rate after the twelve years')
check(L5 + ' | screens[8].widget.options[0].why (two years after)', len(post) == 8, '%d quarters after 2021' % len(post))
printed(L5, 'screens[8].explain.text', r'under 1% to ([\d.]+)% within two years', post.max(), what='level the rate rose to after the twelve years (fix pass r3)')
check(L5 + ' | screens[8].explain.text (rose from under 1% within two years)', len(post) == 8 and post[0] < 1, 'first quarter of 2022 at %.2f%%, %d quarters' % (post[0], len(post)))
g5 = env(L5, 'screens[6].widget'); cst, vst = g5['make_stock'](1); F = g5['stationary_features'](cst, vst)
printed(L5, 'screens[6].explain.text', r'so (\d+) of 300', len(F.dropna()), what='complete rows')
check(L5 + ' | screens[6].feedback.correct', str(F.dropna().index[0].date()) == '2023-03-10' and '10 March 2023' in get(L5, 'screens[6].feedback.correct'), 'first complete row')
keyed(L5, 'quiz[1].widget', 52.5 / 50 - 1); keyed(L5, 'quiz[2].widget', (14 - 12) / np.std([10, 12, 14], ddof=1)); keyed(L5, 'quiz[2].widget.wrong[0]', (14 - 12) / np.std([10, 12, 14]))
for i, (pp, mm) in enumerate(((11, 10.5), (12, 11.5), (13, 12.5)), 1):
    check(L5 + ' | screens[4].canvas.params.rows[%d]' % i, abs(float(get(L5, 'screens[4].canvas.params.rows[%d][3]' % i)) - (pp / mm - 1)) < 6e-5, 'ratio to 2-day mean')

# ------------------------------------------------------------------ l6
L6 = 'l6-fractional-differencing'
g6 = env(L6, 'screens[6].widget'); g6.update(env(L6, 'screens[7].widget')); g6.update(env(L6, 'screens[3].widget'))
w05 = g6['frac_weights'](0.5, 6)
for k in range(4):
    keyed(L6, 'screens[1].widget.rows[%d][2]' % k, w05[k], 'w_%d at d=0.5' % k)
sv = get(L6, 'screens[2].canvas.state.values')
check(L6 + ' | screens[2].canvas.state.values', all(abs(sv[key][str(k)] - g6['frac_weights'](dd, 8)[k]) < 6e-5 for key, dd in (('d03', 0.3), ('d05', 0.5), ('d1', 1.0)) for k in range(8)), 'first eight weights')
w3, w5 = g6['frac_weights'](0.3, 400), g6['frac_weights'](0.5, 400)
check(L6 + ' | screens[2].prose (smaller d fades more slowly)', abs(w3[1]) < abs(w5[1]) and all(abs(w3[k]) > abs(w5[k]) for k in range(6, 400)), 'weights at d=0.3 against d=0.5')
for r in get(L6, 'screens[4].canvas.params.rows'):
    check(L6 + ' | screens[4].canvas.params.rows d=%s' % r[0], len(g6['ffd_weights'](float(r[0]), 1e-4)) == int(r[1]), 'weights kept at 1e-4: %d' % len(g6['ffd_weights'](float(r[0]), 1e-4)))
x5 = g6['make_logprice'](5)
cp6 = get(L6, 'screens[5].canvas.params.params')
vr5 = [round(g6['vr'](g6['frac_diff'](x5, dd)), 3) for dd in g6['grid']]; co5 = [g6['memory_kept'](x5, dd) for dd in g6['grid']]
check(L6 + ' | screens[5].canvas.params.params', vr5 == cp6['vr'] and co5 == cp6['corr'], 'VR and correlation by d')
dstar = g6['smallest_d'](x5, g6['grid'], g6['vr'], 0.2)
check(L6 + ' | screens[5].widget.points[0].target', abs(get(L6, 'screens[5].widget.points[0].target')[0] - dstar) < 1e-9, 'smallest passing d %s' % dstar)
printed(L6, 'screens[5].explain.text', r'leaves (\d+)% of the level', g6['ffd_weights'](0.4, 1e-4).sum() * 100, what='sum of the kept weights')
printed(L6, 'screens[6].explain.text', r'Seed 2 passes at ([\d.]+),', g6['smallest_d'](g6['make_logprice'](2), g6['grid'], g6['vr'], 0.2), what='seed 2')
from statsmodels.tsa.stattools import adfuller
d_aic = g6['smallest_d'](x5, g6['grid'], lambda yy: adfuller(yy)[0], -2.86); d_one = g6['smallest_d'](x5, g6['grid'], lambda yy: adfuller(yy, maxlag=1, autolag=None)[0], -2.86)
check(L6 + ' | screens[7].canvas.params.rows', abs(float(get(L6, 'screens[7].canvas.params.rows[2][1]')) - d_aic) < 1e-9 and abs(float(get(L6, 'screens[7].explain.canvas.values.r1c1')) - d_one) < 1e-9, 'ADF picks: one lag %s, AIC %s' % (d_one, d_aic))
n5 = len(g6['ffd_weights'](0.4, 1e-5))
printed(L6, 'screens[8].prose', r'keeps ([\d,]+) weights', n5, what='weights at 1e-5'); keyed(L6, 'screens[8].widget', 1500 - n5 + 1, 'days with a value')
printed(L6, 'screens[8].explain.text', r'([\d,]+) at \$10\^\{-6\}', len(g6['ffd_weights'](0.4, 1e-6)), what='weights at 1e-6')
Pp = pd.Series(np.exp(x5)); ra = (Pp / Pp.rolling(200).mean() - 1).to_numpy(); okr = ~np.isnan(ra)
r10 = get(L6, 'screens[10].canvas.params.rows[3]')
check(L6 + ' | screens[10].canvas.params.rows[3]', abs(float(r10[1]) - np.corrcoef(ra[okr], x5[okr])[0, 1]) < 6e-4 and abs(float(re.search(r'VR ([\d.]+)', r10[2]).group(1)) - g6['vr'](ra[okr])) < 6e-3, 'ratio to 200-day mean: correlation and VR')
vrs = []
for s in range(200, 230):
    xx = g6['make_logprice'](s); q_ = pd.Series(np.exp(xx)); vrs.append(g6['vr']((q_ / q_.rolling(200).mean() - 1).dropna().to_numpy()))
check(L6 + ' | screens[10].explain.text (fresh seeds 200 to 229)', min(vrs) > 0.2, 'VR of the ratio to a 200-day mean: min %.2f, mean %.2f' % (min(vrs), np.mean(vrs)))
rng = np.random.default_rng(4); wk = np.cumsum(rng.standard_normal((2000, 1500)), axis=1); nz = rng.standard_normal((2000, 1500))
vrf = lambda yy: (np.var(yy[:, 20:] - yy[:, :-20], axis=1) / (20 * np.var(yy[:, 1:] - yy[:, :-1], axis=1))).mean()
check(L6 + ' | screens[5].prose (Monte Carlo, 2,000 series)', abs(vrf(wk) - 1) < 0.05 and abs(vrf(nz) - 1 / 20) < 0.003, 'VR: walk %.3f, noise %.4f' % (vrf(wk), vrf(nz)))
keyed(L6, 'quiz[1].widget', g6['frac_weights'](0.4, 3)[2])

# ------------------------------------------------------------------ l7
L7 = 'l7-ranking-across-stocks'
g7 = env(L7, 'screens[4].widget'); g7.update(env(L7, 'screens[5].widget'))
pc = lambda s: float(s.replace('−', '-').replace('%', '').replace('+', ''))
for sc in (1, 2):
    rr = [pc(r[1]) for r in get(L7, 'screens[%d].canvas.params.rows' % sc)]
    for i, q_ in enumerate(g7['cs_rank'](rr)):
        keyed(L7, 'screens[%d].widget.rows[%d][1]' % (sc, i), q_, 'percentile rank')
t1 = get(L7, 'screens[5].widget.tests[1].call'); day3 = json.loads(re.search(r'\[.*?\]', t1).group(0))
z3 = g7['cs_zscore'](day3); q3 = g7['cs_rank'](day3)
names = get(L7, 'screens[3].canvas.left.params.categories')
check(L7 + ' | screens[3].canvas', all(abs(get(L7, 'screens[3].canvas.left.state.values')[n_] - z3[i]) < 0.0051 and abs(get(L7, 'screens[3].canvas.right.state.values')[n_] - q3[i]) < 1e-9 for i, n_ in enumerate(names)), 'takeover-day z-scores and ranks')
printed(L7, 'screens[3].explain.text', r'mean to ([\d.]+)%', np.mean(day3), what='mean'); printed(L7, 'screens[3].explain.text', r'sd to ([\d.]+)%', np.std(day3, ddof=1), what='sd'); printed(L7, 'screens[3].explain.text', r'near (-[\d.]+)\.', np.mean(z3[:5]), what='mean z of the five')
keyed(L7, 'quiz[0].widget', g7['cs_rank']([-1, 2, 0.5, 3, -4])[2])

# ------------------------------------------------------------------ l8
L8 = 'l8-hidden-look-ahead'
s8 = pd.Series(get(L8, 'screens[0].canvas.params.series[0].values'))
cen = s8.rolling(5, center=True).mean(); tra = s8.rolling(5).mean()
keyed(L8, 'screens[0].widget', int((cen > 100).idxmax()) + 1, 'first day the centred mean rises'); keyed(L8, 'screens[0].widget.wrong[0]', int((tra > 100).idxmax()) + 1); keyed(L8, 'screens[0].widget.wrong[1]', int((cen >= 110).idxmax()) + 1)
xs = pd.Series(np.arange(12.0) ** 2)
check(L8 + ' | screens[1].explain.text (pandas centring)', all(np.allclose(xs.rolling(w, center=True).mean().dropna().to_numpy(), xs.rolling(w).mean().shift(-((w - 1) // 2)).dropna().to_numpy()) for w in (2, 3, 4, 5, 6)), 'centred mean is the trailing mean moved back (w - 1) // 2')
dd8 = pd.to_datetime(get(L8, 'screens[2].canvas.params.dates')); mk = {m_['id']: m_['i'] for m_ in get(L8, 'screens[2].canvas.state.markers')}
check(L8 + ' | screens[2].canvas.state.markers', str(dd8[mk['qe']].date()) == '2024-03-28' and str(dd8[mk['rep']].date()) == '2024-05-07' and str(dd8[mk['next']].date()) == '2024-05-08', 'marker dates')
early = len(pd.bdate_range('2024-04-01', '2024-05-07'))
printed(L8, 'screens[3].explain.text', r'(\d+) weekdays early', early, what='weekdays from 1 April to 7 May'); printed(L8, 'screens[2].explain.text', r'(\d+) weekdays', early, what='weekdays')
g8 = env(L8, 'screens[8].widget')
hon, leak = g8['leak_gap_one_day'](g8['make_returns'](7), 1000)
printed(L8, 'screens[8].feedback.correct', r'rate is ([\d.]+)% and', hon * 100, what='honest'); printed(L8, 'screens[8].feedback.correct', r'leaky one ([\d.]+)%', leak * 100, what='leaky')
hs = [g8['leak_gap_one_day'](g8['make_returns'](s), 1000)[0] for s in range(100, 400)]
printed(L8, 'screens[8].explain.text', r'averages ([\d.]+)%', float(np.mean(hs)) * 100, what='honest hit rate over 300 other seeds (100 to 399)')
printed(L8, 'screens[8].explain.text', r'still scores ([\d.]+)%', g8['leak_gap_one_day'](g8['make_returns'](7, phi=0), 1000)[1] * 100, what='leaky at phi 0')
check(L8 + ' | screens[8].explain.text (one fifth of the return)', abs(np.mean([g8['leak_gap_one_day'](g8['make_returns'](s, phi=0), 1000)[1] for s in range(100, 160)]) - (0.5 + math.asin(1 / math.sqrt(5)) / math.pi)) < 0.01, 'leaky hit rate against 0.5 + asin(1/root 5)/pi')
check(L8 + ' | screens[10].widget.options[1].why', 2 <= (pd.Timestamp('2024-08-02') - pd.Timestamp('2024-07-15')).days / 7 <= 3, 'restatement about three weeks away')

# ------------------------------------------------------------------ l9
L9 = 'l9-probability-to-position'
keyed(L9, 'screens[0].widget', (2 * 0.9 - 1) / (2 * 0.51 - 1)); keyed(L9, 'screens[1].widget', afml(0.55)); keyed(L9, 'screens[2].widget', afml(0.7))
printed(L9, 'screens[2].widget.accept', r'exactly ([\d.]+)\)', afml(0.7), what='AFML size at 0.7')
keyed(L9, 'screens[3].widget', 0.4 - 0.6 / 2)
lo_, hi_ = brentq(lambda p: afml(p) - (2 * p - 1), 0.01, 0.4), brentq(lambda p: afml(p) - (2 * p - 1), 0.6, 0.99)
printed(L9, 'screens[3].explain.text', r'about ([\d.]+) and', lo_, what='lower crossing'); printed(L9, 'screens[3].explain.text', r'and ([\d.]+)\.', hi_, what='upper crossing')
gk = lambda f, p=0.55: p * math.log(1 + f) + (1 - p) * math.log(1 - f)
keyed(L9, 'screens[4].widget', gk(0.05) / gk(0.1), 'half Kelly share of growth')
ptk = {q['id']: q['y'] for q in get(L9, 'screens[4].canvas.state.points')}
check(L9 + ' | screens[4].canvas.state.points', abs(ptk['K'] - 100 * gk(0.1)) < 6e-5 and abs(ptk['Hf'] - 100 * gk(0.05)) < 6e-5, 'growth at Kelly and half Kelly')
sw = lambda f: math.sqrt(0.55 * 0.45) * (math.log(1 + f) - math.log(1 - f))
check(L9 + ' | screens[4].explain.text (half the swings)', abs(sw(0.05) / sw(0.1) - 0.5) < 0.01, 'sd of log growth at half Kelly over Kelly %.3f' % (sw(0.05) / sw(0.1)))
keyed(L9, 'screens[5].widget', 1 + 3 * 2)
ev5 = get(L9, 'screens[5].explain.canvas.values')
check(L9 + ' | screens[5].explain.canvas.values', all(abs(pc(ev5['r%dc3' % i]) - afml(p_)) < 6e-4 and round(afml(p_), 1) == 0 for i, p_ in enumerate((0.51, 0.49, 0.52, 0.48))), 'AFML sizes of the four days')
for r_, val in ((1, 0.6), (3, 0.3), (5, -0.2)):
    keyed(L9, 'screens[6].widget.rows[%d][2]' % r_, val)
ptm = {q['id']: q['y'] for q in get(L9, 'screens[7].canvas.state.points')}
check(L9 + ' | screens[7].canvas.state.points.M', abs(ptm['M'] - 100 * gk(0.2)) < 6e-5, 'growth at double Kelly %.5f%%' % (100 * gk(0.2)))
printed(L9, 'screens[7].explain.text', r'= (-[\d.]+)\$', gk(0.2), what='growth at f=0.2')
keyed(L9, 'screens[11].widget', 0.6 / (2 * 0.65 - 1)); keyed(L9, 'screens[11].widget.wrong[0]', 0.6 / afml(0.65))
printed(L9, 'screens[11].explain.text', r'bets ([\d.]+) times', 0.3 / (2 * 0.58 - 1), what='multiple of Kelly at 0.58')
printed(L9, 'screens[11].explain.text', r'= (-[\d.]+)\\%', gk(0.6, 0.65) * 100, what='growth at double Kelly'); printed(L9, 'screens[11].explain.text', r'\+([\d.]+)\\%', gk(0.3, 0.65) * 100, what='growth at Kelly')
printed(L9, 'quiz[2].prose', r'size is ([\d.]+)\.', afml(0.8), what='AFML at 0.8'); printed(L9, 'quiz[3].prose', r'are ([\d.]+) and', afml(0.62), what='AFML at 0.62'); printed(L9, 'quiz[3].prose', r'and ([\d.]+)\. The desk', afml(0.63), what='AFML at 0.63')
slope = (afml(0.5005) - afml(0.4995)) / 0.001
check(L9 + ' | screens[1].explain.text ("Near 0.5 it is flat")', not ('it is flat' in get(L9, 'screens[1].explain.text') and slope > 0.5), 'the curve has slope %.2f at p = 0.5 (Kelly at even odds has 2): its shallowest point, not flat' % slope)

# ------------------------------------------------------------------ l10
L10 = 'l10-costs-eat-edges'
g10 = env(L10, 'screens[10].widget'); g10.update(env(L10, 'screens[8].widget')); g10.update(env(L10, 'screens[9].widget'))
rets, sig = g10['rets'], g10['signal']
units = sum(abs(a - b) for a, b in zip(sig, [0] + sig[:-1])); gross = sum(p_ * r_ for p_, r_ in zip(sig, rets)) * 1000
printed(L10, 'screens[0].prose', r'right ([\d.]+)% of', float(np.mean(np.sign(sig) == np.sign(rets))) * 100, what='hit rate'); printed(L10, 'screens[0].prose', r'(\d+) units of the book', units, what='units traded')
keyed(L10, 'screens[0].widget', units * 1e6 * 0.001 / 1000, 'costs in £k')
printed(L10, 'screens[0].feedback.correct', r'profit of £(\d+)k', gross, what='gross £k'); printed(L10, 'screens[0].explain.text', r'loses £(\d+)k', units - gross, what='net loss £k')
keyed(L10, 'screens[1].widget', gross / (units / 10), 'break-even bp'); keyed(L10, 'screens[2].widget', 3 / 0.25)
e10 = g10['ema'](sig, 10); e10b = g10['smooth_positions'](e10, 0.3)
for i, pos in enumerate((sig, e10, e10b)):
    row = get(L10, 'screens[3].widget.rows[%d]' % i); to = g10['turnover'](pos); gr = sum(p_ * r_ for p_, r_ in zip(pos, rets)) / len(rets) * 252 * 100
    check(L10 + ' | screens[3].widget.rows[%d] inputs' % i, abs(float(row[1]) - to) < 6e-4 and abs(float(row[2]) - gr) < 6e-3, 'turnover %.4f, gross %.3f' % (to, gr))
    keyed(L10, 'screens[3].widget.rows[%d][3]' % i, float(row[1]) * 252 * 0.10); keyed(L10, 'screens[3].widget.rows[%d][4]' % i, float(row[2]) - float(row[1]) * 252 * 0.10)
cv10 = get(L10, 'screens[4].canvas.state.values'); grid = {'raw': sig, 'e3': g10['ema'](sig, 3), 'e10': e10, 'e30': g10['ema'](sig, 30), 'e100': g10['ema'](sig, 100)}
sh10 = {k: g10['net_sharpe_by_cost'](v, rets, [5, 10, 20]) for k, v in grid.items()}
check(L10 + ' | screens[4].canvas.state.values', all(abs(cv10['c%d' % c][k] - sh10[k][j]) < 1e-9 for k in grid for j, c in enumerate((5, 10, 20))), 'net Sharpe grid')
check(L10 + ' | screens[4].widget.answer', sorted(get(L10, 'screens[4].widget.answer')) == sorted('%s-c20' % k for k in grid if sh10[k][2] > 0), 'survivors at 20 bp')
printed(L10, 'screens[4].explain.text', r"EMA 30's ([\d.]+)%", float(np.mean(np.sign(grid['e30']) == np.sign(rets))) * 100, what='EMA 30 hit rate')
keyed(L10, 'screens[5].widget', (0.0008 / 0.02) ** 2 * 500000, 'zero-profit size'); qpk = (2 * 0.0008 / (3 * 0.02)) ** 2 * 500000
mx = get(L10, 'screens[5].canvas.state.points[0]')
check(L10 + ' | screens[5].canvas.state.points[0]', abs(mx['x'] - qpk) < 0.06 and abs(mx['y'] - 1000 * qpk * (0.0008 - 0.02 * math.sqrt(qpk / 500000))) < 0.06, 'peak of the profit curve')
printed(L10, 'screens[7].prose', r'made £([\d.]+)k', sum(rets) * 1000, what='buy and hold gross'); keyed(L10, 'screens[7].widget', 1e6 * 0.001)
keyed(L10, 'screens[11].widget', 1.8 - 0.12 * 16); printed(L10, 'quiz[3].explain.text', r'nearly (\d+)% a year', 1.5 * 10 * 252 / 100, what='yearly cost')
bet = []
for s in range(1, 41):
    rr_, fc_ = g10['make_market'](seed=s); sg_ = [1 if f_ > 0 else -1 for f_ in fc_]
    bet.append(g10['net_sharpe_by_cost'](g10['ema'](sg_, 10), rr_, [10])[0] > g10['net_sharpe_by_cost'](sg_, rr_, [10])[0])
check(L10 + ' | screens[3].feedback.correct (fresh seeds 1 to 40)', np.mean(bet) > 0.9, 'EMA 10 beats the raw signal at 10 bp on %.0f%% of fresh seeds' % (100 * np.mean(bet)))

# ------------------------------------------------------------------ l11
L11 = 'l11-deflated-sharpe'
sr = 1.5 / S252; se = sr_se(sr, 756)
ex0 = 1 - Phi(1.5 * math.sqrt(3)) ** 10
keyed(L11, 'screens[0].widget', ex0, 'share of noise searches reaching 1.5')
rng = np.random.default_rng(11); mc0 = ((rng.standard_normal((400000, 10)).max(axis=1) / math.sqrt(3)) >= 1.5).mean()
check(L11 + ' | screens[0].widget.accept (Monte Carlo, 400,000 searches)', abs(mc0 - ex0) < 0.0015, 'simulated %.4f, exact %.4f' % (mc0, ex0))
printed(L11, 'screens[0].explain.text', r'only ([\d.]+)% of the time', (1 - Phi(1.5 * math.sqrt(3))) * 100, what='single strategy')
keyed(L11, 'screens[1].widget', se, 'se of the daily Sharpe'); keyed(L11, 'screens[1].widget.wrong[0]', sr_se(1.5, 756)); keyed(L11, 'screens[1].widget.wrong[1]', 1 / math.sqrt(755))
printed(L11, 'screens[1].explain.text', r'= ([\d.]+)\$ and', sr / round(se, 4), what='z'); printed(L11, 'screens[1].explain.text', r'\) = ([\d.]+)\$', Phi(sr / se), what='PSR')
for i, (a, b) in enumerate(((0, 3), (-1, 3), (0, 12))):
    keyed(L11, 'screens[2].widget.rows[%d][3]' % i, sr_se(0.3, 60, a, b))
printed(L11, 'screens[2].explain.text', r'adds (\d+)% to', (sr_se(0.3, 60, -1, 3) / sr_se(0.3, 60) - 1) * 100, what='skew'); printed(L11, 'screens[2].explain.text', r'12 adds (\d+)%', (sr_se(0.3, 60, 0, 12) / sr_se(0.3, 60) - 1) * 100, what='kurtosis')
em10 = emax(10, 1 / 755)
keyed(L11, 'screens[3].widget', em10 * S252, 'E[max] of 10, annual'); keyed(L11, 'screens[3].widget.wrong[0]', em10); keyed(L11, 'screens[3].widget.wrong[1]', math.sqrt(2 * math.log(10)) / math.sqrt(3))
tst = doc('l11-is-sharpe-real', 'testing'); t112 = [s_ for s_ in tst['screens'] if isinstance(s_.get('widget'), dict) and 'Average best Sharpe' in str(s_['widget'].get('label', ''))]
check(L11 + ' | screens[3].explain.text (testing course figure)', len(t112) == 1 and abs(t112[0]['widget']['answer'] - exact_max(100) / math.sqrt(5)) < 0.006 and ('%.2f' % t112[0]['widget']['answer']) in get(L11, 'screens[3].explain.text'), 'testing lesson 11 key against the exact mean %.3f' % (exact_max(100) / math.sqrt(5)))
printed(L11, 'screens[3].explain.text', r'\(seed 77\); the formula gives ([\d.]+)\.', emax(100) / math.sqrt(5), what='formula at N=100, 5 years')
printed(L11, 'screens[3].explain.text', r'about (\d+)% high at \$N = 100\$', (emax(100) / exact_max(100) - 1) * 100, what='formula error at 100'); printed(L11, 'screens[3].explain.text', r'and (\d+)% high at \$N = 10\$', (emax(10) / exact_max(10) - 1) * 100, what='formula error at 10')
dsr_ = lambda Nn, s_=sr, n_=756, a=0.0, b=3.0: Phi((s_ - emax(Nn, 1 / (n_ - 1))) / sr_se(s_, n_, a, b))
keyed(L11, 'screens[4].widget', min(Nn for Nn in range(2, 31) if dsr_(Nn) < 0.95), 'smallest N with DSR under 0.95')
printed(L11, 'screens[4].widget.accept', r'DSR is ([\d.]+) at \$N = 3', dsr_(3), what='DSR at 3'); printed(L11, 'screens[4].widget.accept', r'and ([\d.]+) at \$N = 4', dsr_(4), what='DSR at 4')
printed(L11, 'screens[4].feedback.byKey.ten', r'DSR is ([\d.]+),', dsr_(10), what='DSR at 10'); printed(L11, 'screens[4].feedback.byKey.hundred', r'DSR is ([\d.]+)\.', dsr_(100), what='DSR at 100'); printed(L11, 'screens[4].explain.text', r'zero, ([\d.]+)\.', dsr_(1), what='PSR against zero')
# the page draws the curve with a rational approximation of the inverse normal: its captions must agree with the exact DSR to 3 places
expr = get(L11, 'screens[4].canvas.derive')['P.y']
js = lambda Nn: eval(expr.replace('^', '**'), {'Phi': Phi, 'sqrt': math.sqrt, 'ln': math.log, 'e': math.e, 'N': Nn})
check(L11 + ' | screens[4].canvas.derive (page formula against exact, N = 2 to 30)', all(round(js(Nn), 3) == round(dsr_(Nn), 3) or abs(js(Nn) - dsr_(Nn)) < 6e-4 for Nn in range(2, 31)), 'max gap %.5f' % max(abs(js(Nn) - dsr_(Nn)) for Nn in range(2, 31)))
bars = get(L11, 'screens[5].canvas.state.values')
check(L11 + ' | screens[5].canvas.state.values', all(abs(bars['n%d' % Nn] - emax(Nn, 1 / 755) * S252) < 0.0051 for Nn in (1, 10, 100, 1000)), 'E[max] bars')
keyed(L11, 'screens[5].widget', round(emax(100, 1 / 755) * S252, 2) / 1.5)
r6 = get(L11, 'screens[6].canvas.params.rows')
check(L11 + ' | screens[6].canvas.params.rows', all(abs(float(r_[1]) - emax(Nn, 1 / 755) * S252) < 0.0051 and abs(float(r_[2]) - dsr_(Nn)) < 0.00051 for r_, Nn in zip(r6, (3, 60))), 'E[max] and DSR at 3 and 60')
keyed(L11, 'screens[7].widget', math.sqrt(755 / 75))
rng = np.random.default_rng(3); rr_ = rng.standard_normal((20000, 766)) * 0.01 + 0.0006; cs = np.cumsum(rr_, axis=1); xo = (cs[:, 10:] - cs[:, :-10])[:, :756]
infl = float((xo.mean(1) / xo.std(1, ddof=1)).std() * math.sqrt(755))
check(L11 + ' | screens[7].explain.text (Monte Carlo, 20,000 samples)', abs(infl - math.sqrt(755 / 75)) < 0.35, 'se of a Sharpe on overlapping 10-day returns is %.2f times the naive one' % infl)
printed(L11, 'screens[9].explain.text', r'gives ([\d.]+); the exact', emax(100), what='formula at 100'); printed(L11, 'screens[9].explain.text', r'normals is ([\d.]+)\.', exact_max(100), what='exact at 100')
printed(L11, 'screens[9].explain.text', r'is (\d+)% low at', (1 - emax(2) / exact_max(2)) * 100, what='formula error at 2'); printed(L11, 'screens[9].explain.text', r'= ([\d.]+)\$\. With', 1 / math.sqrt(math.pi), what='exact mean of the larger of two')
s21 = 2.1 / S252; t10 = get(L11, 'screens[10].canvas.params.rows')
check(L11 + ' | screens[10].canvas.params.rows', abs(float(t10[0][1]) - s21) < 6e-5 and abs(float(t10[1][1]) - emax(40, 1 / 503)) < 6e-6 and abs(float(t10[2][1]) - sr_se(s21, 504, -0.5, 5)) < 6e-5, 'fund pitch inputs')
keyed(L11, 'screens[10].widget', dsr_(40, s21, 504, -0.5, 5)); keyed(L11, 'screens[10].widget.wrong[0]', Phi(s21 / sr_se(s21, 504, -0.5, 5))); keyed(L11, 'screens[10].widget.wrong[1]', dsr_(40, s21, 504))
keyed(L11, 'quiz[1].widget', sr_se(0.4, 60, -2, 10)); keyed(L11, 'quiz[1].widget.wrong[0]', sr_se(0.4, 60)); keyed(L11, 'quiz[1].widget.wrong[1]', math.sqrt((1 - 0.8 + 2.25 * 0.16) / 59))
printed(L11, 'quiz[2].widget.options[0].text', r'No: ([\d.]+),', Phi(0.5 / sr_se(0.5, 12)), what='PSR with 12 months')
# Monte Carlo: the standard error formula with skew and kurtosis, n = 60, a negative-skew mixture
rng = np.random.default_rng(2)


def skewed(shape):
    z = rng.standard_normal(shape); j = rng.random(shape) < 0.05
    return 0.36 + 0.8 * z - 3.0 * j * np.abs(rng.standard_normal(shape))

big = skewed((3000000,)); mu_, s_ = big.mean(), big.std(); g3_ = ((big - mu_) ** 3).mean() / s_ ** 3; g4_ = ((big - mu_) ** 4).mean() / s_ ** 4
smp = skewed((150000, 60)); mcse = float((smp.mean(1) / smp.std(1, ddof=1)).std())
check(L11 + ' | screens[1].prose, screens[2].explain.text (Monte Carlo, 150,000 samples of 60)', abs(mcse / sr_se(mu_ / s_, 60, g3_, g4_) - 1) < 0.05 and mcse > 1.1 * sr_se(mu_ / s_, 60), 'simulated se %.4f; formula %.4f; normal formula %.4f' % (mcse, sr_se(mu_ / s_, 60, g3_, g4_), sr_se(mu_ / s_, 60)))

# ------------------------------------------------------------------ l12
L12 = 'l12-end-to-end'
cons = ' '.join(get(L12, 'screens[4].canvas.params.lines')); o12 = {k: float(v) for k, v in re.findall(r"'(\w+)': ([\d.]+)", cons)}
keyed(L12, 'screens[4].widget.rows[1][1]', o12['hit_rate'] - max(o12['base_rate'], 1 - o12['base_rate'])); keyed(L12, 'screens[4].widget.rows[2][1]', o12['gross_sharpe'] - o12['net_sharpe']); keyed(L12, 'screens[4].widget.rows[3][1]', o12['dsr'])
check(L12 + ' | screens[4].explain.text', (o12['dsr'] < 0.5) == (o12['net_sharpe'] < emax(2, 1 / 270) * S252), 'DSR under one half exactly when the Sharpe is under E[max] of two (%.3f a year)' % (emax(2, 1 / 270) * S252))
check(L12 + ' | screens[4].canvas.params.lines', 'test days: %d' % (601 - 10 - 20 - 300) in cons, 'test days')
check(L12 + ' | screens[5].explain.text', f'{-1.765:.2f}' == '-1.76' and '−1.76' in get(L12, 'screens[5].explain.text'), 'Python formats -1.765 to 2 places')

# ------------------------------------------------------------------ code widgets: the stated number of hidden tests
for name in sorted(f[:-5] for f in os.listdir(os.path.join(CD, 'fin-ml')) if f.endswith('.json') and f != 'course.json'):
    d = doc(name)
    for grp in ('screens', 'items'):
        for i, s_ in enumerate(d.get(grp, [])):
            w = s_.get('widget')
            if isinstance(w, dict) and w.get('kind') == 'code':
                m = re.search(r'Check runs (\d+) hidden tests', w.get('how', ''))
                check('%s | %s[%d].widget.how' % (name, grp, i), m is not None and int(m.group(1)) == len(w['tests']), 'states %s hidden tests, has %d' % (m.group(1) if m else None, len(w['tests'])))

# ------------------------------------------------------------------ review sets
keyed('review-1', 'items[0].widget', 300 - 10); keyed('review-1', 'items[2].widget', 26 / 50); keyed('review-1', 'items[2].widget.wrong[0]', 26 / 40); keyed('review-1', 'items[2].widget.wrong[1]', 50 / 120)
keyed('review-1', 'items[3].widget', (1 + 0.5) / 2); keyed('review-1', 'items[5].widget', 200 * (1 + 2 * 0.012)); keyed('review-1', 'items[5].widget.wrong[1]', 200 * (1 - 0.012))
keyed('review-1', 'items[7].widget', 0.05 / math.sqrt(0.55 * 0.45 / 120)); keyed('review-1', 'items[7].widget.wrong[0]', 0.05 / math.sqrt(0.55 * 0.45 / 1200))
rc = get('review-1', 'items[1].canvas.params.series[0].values')
check('review-1 | items[1].widget.options[0]', g2['first_touch'](rc, 51.5, 48.5, 5) == (0, 5) and '(0, 5)' in get('review-1', 'items[1].widget.options[0].text'), 'first touch of the five closes')
keyed('review-2', 'items[1].widget', g6['frac_weights'](0.3, 4)[3]); keyed('review-2', 'items[2].widget', g7['cs_rank']([4, 7, 7, 1, 9])[1]); keyed('review-2', 'items[5].widget', 250 - 200 + 1)
check('review-2 | items[5].prose', len(g6['ffd_weights'](0.5, 1e-4)) == 200, 'weights at d=0.5')
from sklearn.preprocessing import StandardScaler
rng = np.random.default_rng(5); A_ = rng.standard_normal((300, 1)) * 3 + 2; dts_ = np.repeat(np.arange(30), 10)
ra_ = pd.Series(A_[:, 0]).groupby(dts_).rank(); rb_ = pd.Series(StandardScaler().fit_transform(A_)[:, 0]).groupby(dts_).rank()
check('review-2 | items[3].explain.text', ra_.equals(rb_), 'a rank by date is unchanged by a full-sample scaler')
keyed('review-3', 'items[0].widget', afml(0.8)); keyed('review-3', 'items[1].widget', 0.5 - 0.5 / 1.5); keyed('review-3', 'items[2].widget', 4 / 0.5); keyed('review-3', 'items[3].widget', 0.3 * 252 * 0.0012)
keyed('review-3', 'items[4].widget', sr_se(0.2, 48, -1, 6)); keyed('review-3', 'items[4].widget.wrong[0]', sr_se(0.2, 48)); keyed('review-3', 'items[4].widget.wrong[1]', sr_se(0.2, 48, -1, 9)); keyed('review-3', 'items[6].widget', 4)
s7_ = o12['net_sharpe'] / S252
keyed('review-3', 'items[8].widget', Phi((s7_ - emax(10, 1 / 270)) / sr_se(s7_, 271)), 'DSR of the seed-7 study with 10 trials'); keyed('review-3', 'items[8].widget.wrong[1]', Phi(s7_ / sr_se(s7_, 271)))
gk58 = lambda f: 0.58 * math.log(1 + f) + 0.42 * math.log(1 - f)
ratio58 = gk58(2 * 0.65 - 1) / gk58(2 * 0.58 - 1)
for pth_ in ('items[7].widget.options[1].why', 'items[7].explain.text'):
    check('review-3 | %s ("growth is about zero")' % pth_, not ('about zero' in get('review-3', pth_) and ratio58 > 0.1), 'staking 0.3 at a true 0.58 grows %.4f a bet, %.0f%% of the Kelly growth %.4f' % (gk58(0.3), 100 * ratio58, gk58(0.16)))

# ------------------------------------------------------------------ homework
keyed('homework-1', 'items[0].widget', 1 / (2.5 * 2)); keyed('homework-1', 'items[0].widget.wrong[1]', 1 / 2.5)
uh = g4['average_uniqueness']([0, 2, 5, 5], [4, 6, 9, 6], 10)
for i in range(4):
    keyed('homework-1', 'items[4].widget.rows[%d][2]' % i, uh[i])
mdl = get('homework-1', 'items[6].model')
check('homework-1 | items[6].model', '3.5\\%' in mdl and abs(math.sqrt(0.54 * 0.46 / 200) - 0.035) < 0.0005 and '0.6 se' in mdl and abs(0.02 / math.sqrt(0.54 * 0.46 / 200) - 0.6) < 0.05, 'se and distance from the base rate')
gh = env('homework-1', 'items[2].widget'); sp = gh['label_spans'](P21, v21, 2, 10)
printed('homework-1', 'items[2].explain.text', r'about ([\d.]+) days', float(np.mean([e_ - s_ for s_, e_, _ in sp])), what='mean days beyond entry')
gp = env('homework-1', 'items[3].widget'); tp = gp['labelling_pipeline'](gp['make_trend_prices'](1500, seed=20))
check('homework-1 | items[3].feedback.correct', str(tp) in get('homework-1', 'items[3].feedback.correct') and abs(tp[1] - ym.mean()) < 6e-5, 'pipeline tuple %s' % (tp,))
keyed('homework-3', 'items[0].widget', gk(0.075) / gk(0.1)); keyed('homework-3', 'items[1].widget', (2 * 0.0006 / (3 * 0.015)) ** 2 * 200000); keyed('homework-3', 'items[1].widget.wrong[0]', (0.0006 / 0.015) ** 2 * 200000)
posh = [0, 0.5, 1, 1, -0.5]; uh3 = sum(abs(a - b) for a, b in zip(posh, [0] + posh[:-1]))
keyed('homework-3', 'items[2].widget', uh3 * 2e6 * 0.0008); keyed('homework-3', 'items[2].widget.wrong[0]', g10['turnover'](posh) * 2e6 * 0.0008)
s18 = 1.8 / S252
keyed('homework-3', 'items[3].widget', dsr_(25, s18, 1008)); printed('homework-3', 'items[3].widget.accept', r'= ([\d.]+)\$ a day', emax(25, 1 / 1007), what='E[max] of 25')
h5 = env('homework-3', 'items[5].widget')
per = {}
for rule in ('threshold', 'afml', 'afml_step', 'half_kelly'):
    pos = [h5['_size'](p_, rule) for p_ in h5['probs']]; gr = sum(a * b for a, b in zip(pos, h5['rets'])); u_ = sum(abs(pos[t_] - pos[t_ - 1]) for t_ in range(1, len(pos)))
    per[rule] = (u_ / (len(pos) - 1), gr / u_ * 1e4, h5['simulate'](h5['probs'], h5['rets'], rule, 0)[0], h5['simulate'](h5['probs'], h5['rets'], rule, 10)[0])
E5 = 'items[5].explain.text'
printed('homework-3', E5, r'least \(([\d.]+) a day', per['half_kelly'][0], what='half Kelly turnover'); printed('homework-3', E5, r'earns ([\d.]+) bp', per['half_kelly'][1], what='half Kelly bp per unit'); printed('homework-3', E5, r"rule's ([\d.]+)\.", per['threshold'][1], what='threshold bp per unit')
check('homework-3 | ' + E5, all(v[2] > 0 and v[3] < 0 for v in per.values()) and per['half_kelly'][0] == min(v[0] for v in per.values()), 'every rule earns gross and loses at 10 bp; half Kelly trades least')
wm = get('homework-3', 'items[7].widget.model'); s11 = 0.7631 / S252; em2 = emax(2, 1 / 270); se11 = sr_se(s11, 271, -0.17, 8.56)
check('homework-3 | items[7].widget.model', '= 0.0316' in wm and abs(em2 - 0.0316) < 6e-5 and '= 0.0612' in wm and abs(se11 - 0.0612) < 6e-5 and 'DSR $= \\Phi(0.27) = 0.61$' in wm and abs(Phi((s11 - em2) / se11) - 0.61) < 0.006 and 'only 0.78' in wm and abs(Phi(s11 / se11) - 0.78) < 0.006 and 'about 9 points' in wm and abs(math.sqrt(0.5277 * 0.4723 / 28) - 0.09) < 0.006, 'worked DSR of the model answer')
# fix-pass read: the number of runs named in the feedback of the full study
runs = set(re.findall(r'_run\((\d+), (\d+)\)', ' '.join(t_['call'] for t_ in get('homework-3', 'items[6].widget.tests'))))
words = {'four': 4, 'five': 5, 'six': 6, 'three': 3}
mfc = re.search(r'all (\w+) runs', get('homework-3', 'items[6].feedback.correct'))
check('homework-3 | items[6].feedback.correct', mfc is None or words.get(mfc.group(1)) == len(runs), 'says "%s runs"; the hidden tests use %d runs' % (mfc.group(1) if mfc else '-', len(runs)))
mhow = re.search(r'on (\w+) runs', get('homework-3', 'items[6].widget.how'))
check('homework-3 | items[6].widget.how', mhow is not None and words.get(mhow.group(1)) == len(runs), 'runs named in how')
hv = get('homework-2', 'items[3].widget.options[0].text')
check('homework-2 | items[3].widget.options[0].text', 'VR = 0.3' in hv and abs(0.0036 / (20 * 0.0006) - 0.3) < 1e-12, 'variance ratio')
check('homework-2 | items[5].model (9 future days)', '9 future days' in get('homework-2', 'items[5].model') and (20 - 1) // 2 == 9, 'centred 20-day window')

# ------------------------------------------------------------------ problem sets


def part(name, i, j):
    return 'items[%d].parts[%d].widget' % (i, j)

P1 = 'problems-1'
keyed(P1, part(P1, 0, 0), 0.75 * 0.016 * 2); keyed(P1, part(P1, 0, 1), 0 if abs(65.28 / 64 - 1) <= 0.024 else 1); keyed(P1, part(P1, 0, 2), 64 * (1 - 0.032))
cl = [64.0, 63.10, 62.40, 61.90, 65.28]
check(P1 + ' | items[0].parts[3]', g2['first_touch'](cl, 64 * 1.032, 64 * 0.968, 4) == (-1, 3) and get(P1, 'items[0].parts[3].widget.options[0].text') == '`(-1, 3)`', 'first touch')
keyed(P1, part(P1, 0, 4), 61.90 / 64 - 1)
tb1 = re.findall(r'\| (\d+) \| \$([+-]?\d)\$ \| \$([+-]?\d)\$ \| ([\d.]+) \|', get(P1, 'items[1].prose'))
zz = [(int(a_), int(b_), float(c_)) for _, a_, b_, c_ in tb1]; meta = [1 if a_ * b_ == 1 else 0 for a_, b_, _ in zz]; take = [c_ >= 0.55 for _, _, c_ in zz]
check(P1 + ' | items[1].prose', len(zz) == 12, 'twelve trades parsed')
tp_ = sum(m_ and t_ for m_, t_ in zip(meta, take)); prec = tp_ / sum(take); rec = tp_ / sum(meta)
keyed(P1, part(P1, 1, 0), sum(meta)); keyed(P1, part(P1, 1, 1), sum(meta) / 12); keyed(P1, part(P1, 1, 2), prec); keyed(P1, part(P1, 1, 3), rec); keyed(P1, part(P1, 1, 4), 2 * prec * rec / (prec + rec))
tb2 = re.findall(r'\| ([A-E]) \| (\d+) \| (\d+) \| (\d) \|', get(P1, 'items[2].prose'))
st_ = [int(b_) for _, b_, _, _ in tb2]; en_ = [int(b_) + int(c_) for _, b_, c_, _ in tb2]; ml = [int(d_) for _, _, _, d_ in tb2]
c_ = g4['concurrency'](st_, en_, 10); us = [sum(1 / c_[t_] for t_ in range(a_, b_ + 1)) / (b_ - a_ + 1) for a_, b_ in zip(st_, en_)]
keyed(P1, part(P1, 2, 0), c_[4]); keyed(P1, part(P1, 2, 1), us[0]); keyed(P1, part(P1, 2, 2), sum(us)); pwh = sum(u_ * m_ for u_, m_ in zip(us, ml)) / sum(us); keyed(P1, part(P1, 2, 3), pwh); keyed(P1, part(P1, 2, 4), math.sqrt(pwh * (1 - pwh) / sum(us)))
check(P1 + ' | items[2].parts[2].question', all(('%.4f' % u_) in get(P1, 'items[2].parts[2].question') for u_ in us[1:]), 'the four given weights')
stb = list(range(1, 401)); cb = g4['concurrency']([s_ + 1 for s_ in stb], [s_ + 10 for s_ in stb], 412); ub = [sum(1 / cb[t_] for t_ in range(s_ + 1, s_ + 11)) / 10 for s_ in stb]
keyed(P1, part(P1, 3, 0), ub[200]); keyed(P1, part(P1, 3, 1), sum(1 for x_ in cb if x_ > 0)); keyed(P1, part(P1, 3, 2), sum(ub)); seb = math.sqrt(0.605 * 0.395 / 40.9); keyed(P1, part(P1, 3, 3), seb); keyed(P1, part(P1, 3, 4), (0.605 - 0.57) / round(seb, 4))
P2 = 'problems-2'
wg = [1.0]
for k in range(1, 6):
    wg.append(wg[-1] * (k - 1 - 0.35) / k)
check(P2 + ' | items[0].prose (recursion)', np.allclose(wg, g6['frac_weights'](0.35, 6)), 'the stated recursion equals the lesson one')
xg = [5.005, 5.020, 4.997, 5.012]; kept = next(k for k in range(1, 6) if abs(wg[k]) < 0.05)
keyed(P2, part(P2, 0, 0), wg[2]); keyed(P2, part(P2, 0, 1), wg[3]); keyed(P2, part(P2, 0, 2), kept); keyed(P2, part(P2, 0, 3), sum(wg[k] * xg[3 - k] for k in range(4))); keyed(P2, part(P2, 0, 3) + '.wrong[0]', sum(wg[k] * xg[k] for k in range(4)))
printed(P2, 'items[0].parts[3].explain.text', r'leaves ([\d.]+),', g6['ffd_weights'](0.35, 1e-4).sum(), what='sum of weights at the lesson threshold'); printed(P2, 'items[0].parts[3].explain.text', r'sum to ([\d.]+) only', sum(wg[:4]), what='sum of four weights')
cvx = np.arange(1.0, 11.0) ** 2; same = np.convolve(cvx, wg[:4], mode='same'); full = np.convolve(cvx, wg[:4])
keyed(P2, part(P2, 0, 4), next(sft for sft in range(4) if np.allclose(same, full[sft:sft + 10])), 'days ahead under mode=same')
rvv = [1.38 / 1.20, 0.82, 1.15, 0.97, 2.40, 0.64, 1.06]
keyed(P2, part(P2, 1, 0), rvv[0]); keyed(P2, part(P2, 1, 1), g7['cs_rank'](rvv)[0]); keyed(P2, part(P2, 1, 2), g7['cs_zscore'](rvv)[0]); keyed(P2, part(P2, 1, 2) + '.wrong[0]', (rvv[0] - np.mean(rvv)) / np.std(rvv))
check(P2 + ' | items[1].parts[3].widget.options[0]', all(z_ < 0 for z_ in np.delete(g7['cs_zscore'](rvv), 4)), 'all six others score below 0')
tb3 = re.findall(r'\| (\w+) \| (-?−?\d+)% \| (-?−?\d+)% \| \w+ (\d+) (Oct|Nov) \|', get(P2, 'items[2].prose'))
co = {n_: (pc(a_), pc(b_), pd.Timestamp('2025-%s-%s' % ({'Oct': 10, 'Nov': 11}[mo], d_))) for n_, a_, b_, d_, mo in tb3}
check(P2 + ' | items[2].prose', len(co) == 6 and pd.Timestamp('2025-09-30').day_name() == 'Tuesday' and pd.Timestamp('2025-10-24').day_name() == 'Friday', 'six companies, weekdays as printed')
known = {n_: (q3_ if pub + pd.offsets.BDay(1) <= pd.Timestamp('2025-10-24') else q2_) for n_, (q2_, q3_, pub) in co.items()}
nm = list(co); keyed(P2, part(P2, 2, 0), known['Coral'] / 100); keyed(P2, part(P2, 2, 1), g7['cs_rank']([known[n_] for n_ in nm])[nm.index('Coral')]); keyed(P2, part(P2, 2, 2), g7['cs_rank']([co[n_][1] for n_ in nm])[nm.index('Coral')])
keyed(P2, part(P2, 2, 3), len(pd.bdate_range('2025-09-30', co['Coral'][2])))
wk_ = [20, 22, 21, 25, 30]; sd24 = np.std(wk_[1:4], ddof=1); sd35 = np.std(wk_[2:5], ddof=1)
keyed(P2, part(P2, 3, 0), sd24); keyed(P2, part(P2, 3, 1), (25 - np.mean(wk_[1:4])) / sd24); keyed(P2, part(P2, 3, 2), np.mean(wk_[2:5])); keyed(P2, part(P2, 3, 3), (25 - np.mean(wk_[2:5])) / sd35)
P3 = 'problems-3'
pr5 = [0.67, 0.77, 0.72, 0.37, 0.42]; sz = [afml(p_) for p_ in pr5]; rd_ = [round(s_ / 0.1) * 0.1 for s_ in sz]; un = sum(abs(a - b) for a, b in zip(rd_, [0] + rd_[:-1]))
keyed(P3, part(P3, 0, 0), sz[0]); keyed(P3, part(P3, 0, 1), un); keyed(P3, part(P3, 0, 2), un * 5e6 * 0.0006); keyed(P3, part(P3, 0, 3), 5850 / (un * 5e6) * 1e4)
check(P3 + ' | items[0].parts[1].question', all(('%.2f' % abs(s_)) in get(P3, 'items[0].parts[1].question') for s_ in sz[1:]), 'the four given sizes')
sr13 = 1.3 / S252; e5 = emax(5, 1 / 1259); se13 = sr_se(sr13, 1260, -0.3, 4)
keyed(P3, part(P3, 1, 0), 5); keyed(P3, part(P3, 1, 1), e5 * S252); keyed(P3, part(P3, 1, 1) + '.wrong[0]', emax(7, 1 / 1259) * S252); keyed(P3, part(P3, 1, 2), se13); keyed(P3, part(P3, 1, 2) + '.wrong[1]', sr_se(sr13, 1260)); keyed(P3, part(P3, 1, 3), Phi((sr13 - e5) / se13)); keyed(P3, part(P3, 1, 3) + '.wrong[0]', Phi((sr13 - emax(7, 1 / 1259)) / se13))
keyed(P3, part(P3, 2, 0), 0.35 * 9); keyed(P3, part(P3, 2, 1), (6 - 3.15) / 75 * S252); sef = sr_se(0.038, 750, -0.6, 5); keyed(P3, part(P3, 2, 2), sef); keyed(P3, part(P3, 2, 3), Phi(0.038 / round(sef, 4))); keyed(P3, part(P3, 2, 3) + '.wrong[0]', Phi(0.08 / sr_se(0.08, 750, -0.6, 5)))
gb = lambda f, p=0.7, b=0.8: p * math.log(1 + b * f) + (1 - p) * math.log(1 - f)
fk = 0.7 - 0.3 / 0.8
check(P3 + ' | items[3].parts[0] (Kelly is the peak of the growth curve)', abs(brentq(lambda f: (gb(f + 1e-6) - gb(f - 1e-6)), 0.05, 0.9) - fk) < 1e-4, 'argmax of growth %.4f' % fk)
keyed(P3, part(P3, 3, 0), fk); keyed(P3, part(P3, 3, 1), gb(fk)); keyed(P3, part(P3, 3, 2), gb(0.2)); keyed(P3, part(P3, 3, 3), math.ceil(math.log(2) / round(gb(0.2), 4))); keyed(P3, part(P3, 3, 3) + '.wrong[0]', math.ceil(math.log(2) / gb(fk)))

if os.environ.get('CONCEPTS_SITES'):          # optional: the list of checked sites, for the ledger
    json.dump(SITES, open(os.environ['CONCEPTS_SITES'], 'w'))
print('fin-ml L1-3 concepts r3: %d checks, %d failed' % (N[0], len(FAILS)))
sys.exit(1 if FAILS else 0)
