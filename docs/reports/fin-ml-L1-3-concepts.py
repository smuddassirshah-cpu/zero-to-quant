#!/usr/bin/env python
"""Concept audit checks for fin-ml levels 1 to 3 (audit session 14, round 1).

Run from the repo root with the venv Python (NumPy, pandas, SciPy, scikit-learn 1.6.1, statsmodels):
    python docs/reports/fin-ml-L1-3-concepts.py
Every check reads the key, slip or sentence from the content JSON at run time and tests the claim.
Exit 0 only if every check passes. A FAIL is a finding in docs/reviews/audit-fin-ml-1-3.md; a correct
fix of the content makes the check pass without editing this file. Lines marked INFO print the
numbers behind `imprecise` and `misleading` findings that have no single testable figure.
"""
import json, math, os, re, sys, warnings
warnings.filterwarnings('ignore')
import numpy as np
import pandas as pd
from statistics import NormalDist

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, 'app', 'content', 'courses', 'fin-ml')
ND = NormalDist()
Phi, Pinv = ND.cdf, ND.inv_cdf
FAILS, N = [], [0]


def J(n):
    return json.load(open(os.path.join(C, n + '.json'), encoding='utf-8'))


def get(o, p):
    for k in [x for x in re.split(r'[.\[\]]+', p) if x]:
        o = o[int(k)] if isinstance(o, list) else o[k]
    return o


def check(name, ok, detail=''):
    N[0] += 1
    if not ok:
        FAILS.append(name)
    detail = '' if detail is None else str(detail)
    print(('PASS  ' if ok else 'FAIL  ') + name + ((' :: ' + detail) if detail else ''))


def info(name, detail):
    print('INFO  ' + name + ' :: ' + str(detail))


def norm(t):
    return str(t).replace('−', '-').replace(' ', ' ').replace('{,}', ',')


def nums(t):
    return [float(x.replace(',', '')) for x in re.findall(r'-?\d[\d,]*\.?\d*', norm(t))]


def has(t, v, nd):
    """the value v, printed to nd places, appears in the text"""
    s = f'{v:.{nd}f}'
    return s in norm(t) or s.replace('-', '−') in str(t)


def near(a, b, tol):
    return abs(a - b) <= tol


def wrongv(w, wid):
    return next(x for x in w['wrong'] if x['id'] == wid)


def env(*widgets):
    g = {}
    for w in widgets:
        exec(w.get('prelude', ''), g)
        exec(w['solution'], g)
    return g


def key(doc, path, value, rel=0.006, name=None):
    """a graded key equals the value recomputed from the item's own data"""
    w = get(doc, path)
    a = w['answer'] if isinstance(w, dict) else w
    tol = max((w.get('tol') or {}).get('abs', 0) if isinstance(w, dict) else 0, rel * abs(value), 5e-7)
    check(name or f"{doc['id']} {path} key {a}", near(a, value, tol), f'recomputed {value:.6g}')


def slip(doc, path, wid, value, rel=0.006):
    """a wrong[] value equals the result of the mistake its feedback line names"""
    w = get(doc, path)
    x = wrongv(w, wid)
    tol = max((x.get('tol') or {}).get('abs', 0), rel * abs(value), 5e-7)
    check(f"{doc['id']} {path} slip {wid} {x['value']}", near(x['value'], value, tol), f'the named mistake gives {value:.6g}')


l1, l2, l3, l4 = J('l1-fixed-horizon'), J('l2-triple-barrier'), J('l3-meta-labelling'), J('l4-overlapping-labels')
l5, l6, l7, l8 = J('l5-features-that-do-not-drift'), J('l6-fractional-differencing'), J('l7-ranking-across-stocks'), J('l8-hidden-look-ahead')
l9, l10, l11, l12 = J('l9-probability-to-position'), J('l10-costs-eat-edges'), J('l11-deflated-sharpe'), J('l12-end-to-end')
r1, r2, r3 = J('review-1'), J('review-2'), J('review-3')
h1, h2, h3 = J('homework-1'), J('homework-2'), J('homework-3')
p1, p2, p3 = J('problems-1'), J('problems-2'), J('problems-3')


def afml(p):
    return 2 * Phi((p - 0.5) / math.sqrt(p * (1 - p))) - 1


def se_sr(sr, n, sk=0.0, ku=3.0):
    return math.sqrt((1 - sk * sr + (ku - 1) / 4 * sr ** 2) / (n - 1))


def emax(Nt, V):
    g = 0.5772156649015329
    return 0.0 if Nt <= 1 else math.sqrt(V) * ((1 - g) * Pinv(1 - 1 / Nt) + g * Pinv(1 - 1 / (Nt * math.e)))


def gk(p, f, b=1.0):
    return p * math.log(1 + b * f) + (1 - p) * math.log(1 - f)


# ============================================================ LEVEL 1
print('--- level 1: labels')
S = l1['screens']
px = S[0]['canvas']['params']['series'][0]['values']
up = [f'd{t}' for t in range(len(px) - 5) if px[t + 5] > px[t]]
check('l1 s0 key: days whose close five days later is higher', sorted(S[0]['widget']['answer']) == sorted(up), up)
nd_ = [f'd{t}' for t in range(len(px) - 1) if px[t + 1] > px[t]]
check('l1 s0 slip next-day set', sorted(wrongv(S[0]['widget'], 'next-day')['set']) == sorted(nd_), nd_)
d = np.array(S[1]['canvas']['params']['data'])
hist = np.histogram(d, bins=np.arange(-8, 11, 1))[0]
check('l1 s1 key: the two bars beside zero', sorted(S[1]['widget']['answer']) == ['b7', 'b8'] and int(hist[7] + hist[8]) in nums(S[1]['feedback']['correct']), int(hist[7] + hist[8]))
check('l1 s1 slip tallest = the two tallest bars', sorted(wrongv(S[1]['widget'], 'tallest')['set']) == sorted(f'b{i}' for i in np.argsort(hist)[-2:]))
check('l1 s1 explain: labels on moves under 0.1%', int((abs(d) < 0.1).sum()) in nums(S[1]['explain']['text']), int((abs(d) < 0.1).sum()))
g1 = env(S[2]['widget'], S[7]['widget'], S[8]['widget'])
p750 = g1['make_prices'](750, seed=21)
check('l1 s1 histogram is the seeded five-day returns', np.allclose(np.round((np.array(p750[5:]) / np.array(p750[:-5]) - 1) * 100, 3), d, atol=2e-3))
c3 = S[3]['canvas']['params']['series'][0]['values']
firststop = next(i for i, v in enumerate(c3) if i > 0 and v < 97)
check('l1 s3 key: stopped on day 2 at a 3.6% loss while the label is +1', firststop == 2 and has(S[3]['widget']['options'][0]['text'], (1 - c3[2] / c3[0]) * 100, 1) and c3[5] > c3[0])
rp = np.array(g1['make_regime_prices'](500, seed=11))
R5 = rp[5:] / rp[:-5] - 1
calm, wild = R5[20:245], R5[270:495]          # 225 days with the 20-day window and the 5-day future inside one half
rows = [[r_[0], int(r_[1]), int(r_[2]), r_[3]] for r_ in S[4]['widget']['rows']]
check('l1 s4 counts beyond ±1% in each half', (int((abs(calm) > .01).sum()), int((abs(wild) > .01).sum())) == (rows[0][2], rows[1][2]), (int((abs(calm) > .01).sum()), int((abs(wild) > .01).sum())))
key(l1, 'screens[4].widget.rows[0][3]', rows[0][2] / rows[0][1]); key(l1, 'screens[4].widget.rows[1][3]', rows[1][2] / rows[1][1])
sr_ = rp[1:] / rp[:-1] - 1
t5 = (sr_[:250].std(ddof=1) * math.sqrt(5) * 100, sr_[250:].std(ddof=1) * math.sqrt(5) * 100)
n5 = [None, None] + [float(x) for x in re.search(r'is ([\d.]+)% in the calm half and ([\d.]+)% in the wild half', S[5]['prose']).groups()]   # r4 fix pass: the prose now also prints sqrt{5}
check('l1 s5 typical five-day moves are sqrt(5) daily sds of each half', near(t5[0], n5[2], 0.03) and near(t5[1], n5[3], 0.03), t5)
check('l1 s4 "about 3.7 times larger" daily moves', near(sr_[250:].std() / sr_[:250].std(), nums(S[4]['prose'])[1], 0.1), sr_[250:].std() / sr_[:250].std())
check('l1 s5 key: 1% in typical moves', has(S[5]['widget']['options'][0]['text'], 1 / n5[2], 2) and has(S[5]['widget']['options'][0]['text'], 1 / n5[3], 2))
bar = 0.5 * 1.8 * math.sqrt(5)
pts = {p['id']: p['x'] for p in S[6]['canvas']['state']['points']}
check('l1 s6 key: returns inside the scaled dead zone', sorted(S[6]['widget']['answer']) == sorted(k for k, v in pts.items() if abs(v) <= bar), bar)
check('l1 s6 slip no-root (bar k sigma)', sorted(wrongv(S[6]['widget'], 'no-root')['set']) == sorted(k for k, v in pts.items() if abs(v) <= 0.9))
check('l1 s6 slip root-two (sqrt 5 taken as 2)', sorted(wrongv(S[6]['widget'], 'root-two')['set']) == sorted(k for k, v in pts.items() if abs(v) <= 1.8))
lab = np.array(g1['dead_zone_label'](g1['log_returns'](rp.tolist()), 5, 20, 0.5)); tt = np.arange(19, 495)
sh = ((lab[(tt >= 20) & (tt <= 244)] != 0).mean(), (lab[(tt >= 270) & (tt <= 494)] != 0).mean())      # the same 225 days of each half as on screen 4
check('l1 s7 explain: 65% of calm and 56% of wild days get ±1 with the scaled bar', has(S[7]['explain']['text'], sh[0] * 100, 0) and has(S[7]['explain']['text'], sh[1] * 100, 0), sh)
y750 = g1['fixed_horizon_label'](p750, 5)
check('l1 s8/s9: 62.9% of the last 224 labels are +1', has(S[9]['prose'], np.mean(np.array(y750[522:]) == 1) * 100, 1) and len(y750[522:]) == 224)
key(l1, 'screens[11].widget', ((350 - 250) * 0.05 + (200 - 200) * 1.0) / 1000 / 100 - 0.001, name='l1 s11 key: net return per trade')
slip(l1, 'screens[11].widget', 'gross', 100 * 0.05 / 1000 / 100)
slip(l1, 'screens[11].widget', 'hit', (0.55 - 0.45) * 0.01)
key(l1, 'quiz[0].widget', 4 / 5); slip(l1, 'quiz[0].widget', 'one', 1 / 5)
check('l1 quiz q-dead-zone key bar 0.5 x 1.2% x sqrt 4', has(l1['quiz'][2]['widget']['options'][0]['text'], 0.5 * 1.2 * 2, 1) and 0.9 < 1.2)

S = l2['screens']
pa = S[0]['canvas']['params']['series'][0]['values']
ft = lambda path, u, lo, h: next(((1 if path[d_] >= u else -1, d_) for d_ in range(1, min(h, len(path) - 1) + 1) if path[d_] >= u or path[d_] <= lo), (0, min(h, len(path) - 1)))
check('l2 s0 key: the stop on day 7', ft(pa, 103, 97, 10) == (-1, 7) and S[0]['widget']['answer'] == ['mdn'])
ks = [k for k in np.arange(0.5, 3.01, 0.5) if ft(pa, 100 * (1 + k * 0.015), 100 * (1 - k * 0.015), 10)[0] == 0]
key(l2, 'screens[1].widget', min(ks))
g2 = env(S[2]['widget'], S[7]['widget'], S[8]['widget'])
p1000 = g2['make_prices'](1000, seed=21); v1000 = g2['rolling_vol'](p1000, 20)
T = [g2['barrier_hit_shares'](g2['triple_barrier_labels'](p1000, v1000, k, 10)) for k in np.arange(0.5, 4.01, 0.5)]
pr = S[3]['canvas']['params']['params']
check('l2 s3 class shares by k are the seeded labels', np.allclose([t[0] for t in T], pr['U']) and np.allclose([t[1] for t in T], pr['L']) and np.allclose([t[2] for t in T], pr['T']))
key(l2, 'screens[3].widget', min(k for k, t in zip(np.arange(0.5, 4.01, 0.5), T) if t[2] > 0.5))
check('l2 s3 explain: profit beats stop at every k and the path rose', all(t[0] > t[1] for t in T) and p1000[-1] > p1000[0], p1000[-1])
for i, (sg, kk) in enumerate(((0.006, 2), (0.02, 2))):
    key(l2, f'screens[4].widget.rows[{i}][1]', 80 * (1 + kk * sg)); key(l2, f'screens[4].widget.rows[{i}][2]', 80 * (1 - kk * sg))
rpl = rp.tolist(); vr_ = g2['rolling_vol'](rpl, 20)
def halves(scaled):
    out = {}
    for nm, ts in (('calm', range(20, 240)), ('wild', range(270, 490))):
        L = [g2['first_touch'](rpl[t:t + 11], rpl[t] * (1 + (2 * vr_[t] if scaled else .02)), rpl[t] * (1 - (2 * vr_[t] if scaled else .02)), 10) for t in ts]
        out[nm] = dict(up=np.mean([a == 1 for a, _ in L]), dn=np.mean([a == -1 for a, _ in L]), tm=np.mean([a == 0 for a, _ in L]), days=np.mean([b for _, b in L]))
    return out
fx, sc = halves(False), halves(True)
cv = S[5]['canvas']['state']['values']; ev = S[5]['explain']['canvas']['values']
check('l2 s5 fixed ±2% shares, 220 entries wholly inside each half', all(near(fx[h][k], cv[h][k], 6e-4) for h in fx for k in ('up', 'dn', 'tm')), fx)
check('l2 s5 explain: scaled-barrier shares', all(near(sc[h][k], ev[h][k], 6e-4) for h in sc for k in ('up', 'dn', 'tm')))
check('l2 s5 explain: fixed barriers take 8.6 and 2.9 days', has(S[5]['explain']['text'], fx['calm']['days'], 1) and has(S[5]['explain']['text'], fx['wild']['days'], 1), (fx['calm']['days'], fx['wild']['days']))
oh = S[6]['canvas']['params']['series'][0]['ohlc'][3]
check('l2 s6 key: close-only rule does nothing on day 3', 97 < oh[3] < 103 and oh[1] > 103 and oh[2] < 97)
# FINDING: the prose gives the order (spike, then slump); a resting profit order then fills before the stop
m = re.search(r'spikes to .*?slumps to', S[6]['prose'])
check('l2 s6 explain names the order that fills first under the stated intraday path', not (m and re.search(r'stop order would have filled', S[6]['explain']['text'])),
      'prose: the high comes before the low, so the £103.00 profit order fills first; explain says the stop would have filled')
check('l2 s9 key: stop at 1 sigma', has(S[9]['widget']['options'][0]['text'], 50 * (1 - 0.015), 2))
check('l2 quiz q-wide: sqrt(10) x 1% and three spreads', has(l2['quiz'][0]['explain']['text'], math.sqrt(10), 1) and round(10 / math.sqrt(10)) == 3)

S = l3['screens']
g3 = env(S[3]['widget'], S[4]['widget'], S[5]['widget'], S[8]['widget'])
X, ym = g3['meta_dataset'](20); ym = np.array(ym)
tab = S[0]['canvas']['params']['rows']
pays = [f'r{i}' for i, r_ in enumerate(tab) if (r_[1] == 'Long' and r_[2] == 'upper') or (r_[1] == 'Short' and r_[2] == 'lower')]
check('l3 s0 key: trades whose side matches the barrier', sorted(S[0]['widget']['answer']) == sorted(pays))
order = np.argsort(X[:900, 0], kind='stable'); grp = [ym[:900][order[i * 180:(i + 1) * 180]].mean() for i in range(5)]
bars = list(S[1]['canvas']['state']['values'].values())
check('l3 s1 bars: share of calls that paid in five equal volatility groups', all(near(a, b, 0.0051) for a, b in zip(grp, bars)), np.round(grp, 4))
check('l3 s1: 1,471 trades, 53% of the first 900 pay', len(ym) == 1471 and has(S[1]['prose'], ym[:900].mean() * 100, 0))
from sklearn.linear_model import LogisticRegression
mdl = LogisticRegression().fit(X[:900], ym[:900]); pt = mdl.predict_proba(X[900:])[:, 1]; yt = ym[900:]
def prf(th):
    tk = pt >= th; P = yt[tk].mean(); R = yt[tk].sum() / yt.sum(); return int(tk.sum()), P, R, 2 * P * R / (P + R)
st = {th: prf(th) for th in (0.3, 0.4, 0.5, 0.6, 0.7)}
cpts = {p['id']: p['y'] for p in S[6]['canvas']['state']['points']}
check('l3 s6 F1 by threshold (scikit-learn 1.6.1 default LogisticRegression)', all(near(st[t][3], cpts[f't{int(t * 100)}'], 2e-3) for t in st), {t: round(v[3], 4) for t, v in st.items()})
check('l3 s6 key: highest F1', S[6]['widget']['answer'] == [f't{int(max(st, key=lambda t: st[t][3]) * 100)}'])
check('l3 s6 feedback figures at 0.6 and 0.7', has(S[6]['feedback']['byKey']['t60'], st[.6][1], 3) and has(S[6]['feedback']['byKey']['t60'], st[.6][2], 3) and st[.7][0] in nums(S[6]['feedback']['byKey']['t70']) and has(S[6]['feedback']['byKey']['t70'], st[.7][2], 3))
check('l3 s5 explain: precision 0.549 and recall 0.724 at 0.5', has(S[5]['explain']['text'], st[.5][1], 3) and has(S[5]['explain']['text'], st[.5][2], 3))
check('l3 s8 explain: slope on volatility', has(S[8]['explain']['text'], mdl.coef_[0][0], 2), mdl.coef_[0][0])
key(l3, 'screens[9].widget', yt.mean()); slip(l3, 'screens[9].widget', 'train', ym[:900].mean())
key(l3, 'screens[11].widget', (0.58 * 2.0 - 0.42 * 1.5) / 100); slip(l3, 'screens[11].widget', 'all', (0.45 * 2.0 - 0.55 * 1.5) / 100); slip(l3, 'screens[11].widget', 'win', 0.58 * 2.0 / 100)
check('l3 s11 explain: 85% against 30% summed over a year', has(S[11]['explain']['text'], 160 * 0.53, 0) and has(S[11]['explain']['text'], 400 * 0.075, 0))
key(l3, 'quiz[1].widget', sum(1 for s_, y_ in zip([1, -1, 1, -1], [-1, -1, 0, 1]) if s_ * y_ == 1))
ptp = g3['make_trend_prices'](1500, 20); evs = g3['tb_events'](ptp, g3['rolling_vol'](ptp, 20), 2.5, 10, 20)
coin = 0.5 * np.mean([e[0] != 0 for e in evs]) * 100
qn = l3['quiz'][2]['prose']
check('l3 quiz q-no-edge: share of a coin primary\'s calls that reach the profit barrier, as printed', round(coin) in nums(qn), f'expected share {coin:.1f}%, prose: {nums(qn)}')

S = l4['screens']
g4 = env(S[2]['widget'], S[3]['widget'], S[6]['widget'])
u4 = g4['average_uniqueness']([0, 2, 4, 8], [3, 5, 6, 9], 10)
for i in range(4):
    key(l4, f'screens[1].widget.rows[{i}][2]', u4[i])
st_, en_, lb_, n_ = g4['label_windows'](21, 2, 10); uu = g4['average_uniqueness'](st_, en_, n_)
key(l4, 'screens[4].widget', sum(uu)); slip(l4, 'screens[4].widget', 'inv', len(uu) / np.mean(uu)); slip(l4, 'screens[4].widget', 'n', len(uu))
hv = S[4]['canvas']['state']['values']
check('l4 s4 histogram of uniqueness', list(hv.values()) == np.histogram(uu, bins=[0, .1, .2, .3, .4, .5, .6])[0].tolist())
st2, en2, lb2, n2 = g4['label_windows'](21, 2, 20); u2 = g4['average_uniqueness'](st2, en2, n2); hit2 = np.mean(np.array(lb2) == 1)
se_n = math.sqrt(hit2 * (1 - hit2) / len(u2)); pw, se_u = g4['weighted_hit_rate_se']([1 if y_ == 1 else 0 for y_ in lb2], u2)
check('l4 s5: 961 labels, 57.1% hit, naive se 1.6%, 4.5 se; weights sum to 140', len(u2) == 961 and has(S[5]['prose'], hit2 * 100, 1) and has(S[5]['prose'], se_n * 100, 1) and has(S[5]['prose'], (hit2 - .5) / round(se_n, 3), 1) and round(sum(u2)) == 140)
check('l4 s5 key: se about 4.2%, about 1.7 se above 50%', has(S[5]['widget']['options'][0]['text'], se_u * 100, 1) and has(S[5]['feedback']['correct'], (pw - .5) / se_u, 1), (pw, se_u))
key(l4, 'screens[8].widget', (7 * 1 + 3 * 0.5) / 10)
# FINDING: a touch on the next close gives a two-day window under this lesson's own window rule
check('l4 s8 prose: one-day windows are consistent with the stated window rule (entry day to first-touch day)',
      not ('touch on the next close' in S[8]['prose'] and re.search(r'covers only day', S[8]['prose'])), 'a touch on the next close covers the entry day and the next day: two days, not one')
se180 = math.sqrt(.53 * .47 / 180)
key(l4, 'screens[10].widget', 0.03 / se180); slip(l4, 'screens[10].widget', 'claimed', 0.03 / math.sqrt(.53 * .47 / 2000)); slip(l4, 'screens[10].widget', 'ratio', 0.03 / math.sqrt(.53 * .47 / 2000) * 180 / 2000, rel=0.02)
key(l4, 'quiz[1].widget', 0.5); key(l4, 'quiz[3].widget', sum(1 for a, b in ((1, 3), (2, 6), (3, 4)) if a <= 3 <= b))
check('l4 quiz q-bootstrap: ±3.2 and about ±8 points', has(l4['quiz'][2]['explain']['text'], 1.96 * se_u * 100, 0))

# sets, level 1
key(r1, 'items[0].widget', 300 - 10); key(r1, 'items[2].widget', 26 / 50); slip(r1, 'items[2].widget', 'prec', 26 / 40); slip(r1, 'items[2].widget', 'base', 50 / 120)
key(r1, 'items[3].widget', (1 + .5) / 2); key(r1, 'items[5].widget', 200 * (1 + 2 * .012)); slip(r1, 'items[5].widget', 'one', 200 * 1.012); slip(r1, 'items[5].widget', 'stop', 200 * .988)
key(r1, 'items[7].widget', .05 / math.sqrt(.55 * .45 / 120), rel=0.01); slip(r1, 'items[7].widget', 'naive', .05 / math.sqrt(.55 * .45 / 1200))
check('review-1 r-touch key (0, 5)', ft([50, 50.6, 51.3, 49.9, 48.7, 49.5], 51.5, 48.5, 5) == (0, 5))
key(h1, 'items[0].widget', 1 / (2.5 * 2)); slip(h1, 'items[0].widget', 'calm', 1 / (0.5 * 2)); slip(h1, 'items[0].widget', 'noroot', 1 / 2.5)
uh = g4['average_uniqueness']([0, 2, 5, 5], [4, 6, 9, 6], 10)
for i in range(4):
    key(h1, f'items[4].widget.rows[{i}][2]', uh[i])
it = p1['items'][0]['parts']
key(p1, 'items[0].parts[0].widget', .75 * .016 * 2); slip(p1, 'items[0].parts[0].widget', 'no-root', .75 * .016); slip(p1, 'items[0].parts[0].widget', 'times-h', .75 * .016 * 4)
key(p1, 'items[0].parts[1].widget', 0 if abs(65.28 / 64 - 1) <= .024 else 1); key(p1, 'items[0].parts[2].widget', 64 * (1 - 2 * .016))
slip(p1, 'items[0].parts[2].widget', 'root-h', 64 * (1 - 2 * .016 * 2)); slip(p1, 'items[0].parts[2].widget', 'one-sigma', 64 * (1 - .016))
check('problems-1 p-index part 4 key', ft([64, 63.10, 62.40, 61.90, 65.28], 64 * 1.032, 64 * .968, 4) == (-1, 3))
key(p1, 'items[0].parts[4].widget', 61.90 / 64 - 1); slip(p1, 'items[0].parts[4].widget', 'at-barrier', -.032); slip(p1, 'items[0].parts[4].widget', 'day-four', 65.28 / 64 - 1)
sd_ = [1, -1, 1, 1, -1, 1, -1, 1, -1, 1, -1, 1]; bl = [1, -1, -1, 0, 1, 1, -1, -1, 0, 1, 0, -1]; pp = [.74, .61, .58, .33, .47, .69, .52, .63, .29, .81, .41, .66]
z = [1 if a * b == 1 else 0 for a, b in zip(sd_, bl)]; tk = [q >= .55 for q in pp]
P_, R_ = sum(a for a, t in zip(z, tk) if t) / sum(tk), sum(a for a, t in zip(z, tk) if t) / sum(z)
key(p1, 'items[1].parts[0].widget', sum(z)); slip(p1, 'items[1].parts[0].widget', 'price-up', bl.count(1)); slip(p1, 'items[1].parts[0].widget', 'time-wins', sum(z) + bl.count(0))
key(p1, 'items[1].parts[1].widget', sum(z) / 12); key(p1, 'items[1].parts[2].widget', P_); slip(p1, 'items[1].parts[2].widget', 'share-taken', sum(tk) / 12)
key(p1, 'items[1].parts[3].widget', R_); key(p1, 'items[1].parts[4].widget', 2 * P_ * R_ / (P_ + R_)); slip(p1, 'items[1].parts[4].widget', 'mean', (P_ + R_) / 2); slip(p1, 'items[1].parts[4].widget', 'product', P_ * R_)
us = g4['average_uniqueness']([0, 1, 2, 4, 6], [2, 5, 4, 7, 8], 9); ml = [1, 0, 1, 1, 0]; ne = sum(us); pw_ = sum(a * b for a, b in zip(us, ml)) / ne
key(p1, 'items[2].parts[0].widget', g4['concurrency']([0, 1, 2, 4, 6], [2, 5, 4, 7, 8], 9)[4]); key(p1, 'items[2].parts[1].widget', us[0]); key(p1, 'items[2].parts[2].widget', ne)
key(p1, 'items[2].parts[3].widget', pw_); key(p1, 'items[2].parts[4].widget', math.sqrt(pw_ * (1 - pw_) / ne)); slip(p1, 'items[2].parts[4].widget', 'naive-n', math.sqrt(pw_ * (1 - pw_) / 5)); slip(p1, 'items[2].parts[4].widget', 'unweighted', math.sqrt(.6 * .4 / ne))
key(p1, 'items[3].parts[1].widget', 400 + 10 - 1); key(p1, 'items[3].parts[2].widget', 409 / 10); seb = math.sqrt(.605 * .395 / 40.9)
key(p1, 'items[3].parts[3].widget', seb); slip(p1, 'items[3].parts[3].widget', 'naive-n', math.sqrt(.605 * .395 / 400)); slip(p1, 'items[3].parts[3].widget', 'base-p', math.sqrt(.57 * .43 / 40.9))
key(p1, 'items[3].parts[4].widget', .035 / seb, rel=0.012); slip(p1, 'items[3].parts[4].widget', 'coin', .105 / seb, rel=0.012); slip(p1, 'items[3].parts[4].widget', 'naive-n', .035 / math.sqrt(.605 * .395 / 400), rel=0.012)

# ============================================================ LEVEL 2
print('--- level 2: features')
S = l5['screens']
c0 = S[0]['canvas']; px5 = np.array(c0['params']['series'][0]['values'], float); yrs = pd.to_datetime(c0['params']['dates']).year
tr = yrs <= 2020
check('l5 s0: 154 of 157 test weeks above the training maximum £297.78', int((px5[~tr] > px5[tr].max()).sum()) in nums(S[0]['explain']['text']) and has(S[0]['explain']['text'], px5[tr].max(), 2) and int((~tr).sum()) == 157)
bl5 = np.array_split(px5, 5); rb5 = np.array_split(np.diff(np.log(px5)) * 100, 5); trw = S[2]['canvas']['params']['rows']
check('l5 s2 block table', all(near(float(trw[i][1]), bl5[i].mean(), .051) and near(float(trw[i][2]), bl5[i].std(), .051) and near(float(trw[i][3]), rb5[i].mean(), .0051) and near(float(trw[i][4]), rb5[i].std(), .0051) for i in range(5)))
z5 = (px5 - px5.mean()) / px5.std()
check('l5 s7: full-sample z averages -0.61 in training and 1.21 in test', has(S[7]['explain']['text'], z5[tr].mean(), 2) and has(S[7]['explain']['text'], z5[~tr].mean(), 2))
g5 = env(S[5]['widget'])
check('l5 s5 table: 3-day z-scores 1 and 0', np.allclose(g5['rolling_z']([10, 12, 14, 13], 3)[2:], [1, 0]))
key(l5, 'quiz[1].widget', 52.5 / 50 - 1); key(l5, 'quiz[2].widget', (14 - 12) / np.std([10, 12, 14], ddof=1)); slip(l5, 'quiz[2].widget', 'pop', 2 / np.std([10, 12, 14]))
# the NaN warm-up is not what stops look-ahead: a centred window also leaves NaN and reads the future
sr5 = pd.Series([1.0, 2, 4, 7, 11, 16, 22]); cen = sr5.rolling(3, center=True).mean(); sr6 = sr5.copy(); sr6.iloc[-1] = 99
info('l5 s4 explain (imprecise): a centred rolling mean also "leaves NaN until it has w values" yet changes when a later value changes',
     f'NaN count {int(cen.isna().sum())}, earlier value moved: {bool((sr6.rolling(3, center=True).mean() != cen).iloc[-2])}')

S = l6['screens']
g6 = env(S[3]['widget'], S[4]['widget'], S[6]['widget'], S[7]['widget'])
W5 = g6['frac_weights'](0.5, 6)
for i in range(4):
    key(l6, f'screens[1].widget.rows[{i}][2]', W5[i])
kept = {r_[0]: int(r_[1]) for r_ in S[4]['canvas']['params']['rows']}
check('l6 s4 table: weights kept at 1e-4', all(len(g6['ffd_weights'](float(d_), 1e-4)) == n_ for d_, n_ in kept.items()), kept)
x5 = g6['make_logprice'](5); grid = g6['grid']
vrl = [g6['vr'](g6['frac_diff'](x5, d_)) for d_ in grid]; crl = [g6['memory_kept'](x5, d_) for d_ in grid]
cp = S[5]['canvas']['params']['params']
check('l6 s5 VR and correlation curves on the seeded log price', np.allclose(vrl, cp['vr'], atol=6e-4) and np.allclose(crl, cp['corr'], atol=6e-4))
d5 = g6['smallest_d'](x5, grid, g6['vr'], 0.2)
check('l6 s5 key: smallest d with VR below 0.2', near(S[5]['widget']['points'][0]['target'][0], d5, 1e-9), d5)
# FINDING (watch list: canvas feedback against the snapped position): the "habit" region also catches d = 0.95
pk = next(p for p in S[5]['canvas']['state']['points'] if p['id'] == 'pick'); hb = wrongv(S[5]['widget'], 'habit')['region']['x']
snaps = [round(i * pk['snap'], 2) for i in range(int(round(1 / pk['snap'])) + 1) if hb[0] <= round(i * pk['snap'], 2) <= hb[1]]
said = nums(S[5]['feedback']['byKey']['habit'])
check('l6 s5 feedback "habit": every snapped d in its region shows the quoted correlation', all(any(near(crl[grid.index(s_)], v, 6e-4) for v in said) for s_ in snaps), f'snapped positions in region {snaps}: correlations {[crl[grid.index(s_)] for s_ in snaps]}; line quotes {said}')
d11 = g6['smallest_d'](g6['make_logprice'](11), grid, g6['vr'], 0.2)
# FINDING: seed 11 passes at the same d as seed 5
differ = re.search(r'[Ss]eed 11 gives a different', S[6]['explain']['text'])
check('l6 s6 explain: what it says about seed 11 against seed 5 holds', (d11 != d5) if differ else True, f'smallest_d seed 5 = {d5}, seed 11 = {d11}')
qf = l6['quiz'][2]['widget']['options'][1]['why']; sd_m = [int(v) for v in re.findall(r'seed (\d+)', qf)]
check('l6 quiz q-fit-d: the two seeds it names give different d', len({g6['smallest_d'](g6['make_logprice'](s_), grid, g6['vr'], 0.2) for s_ in sd_m}) == len(sd_m) if 'different' in qf and len(sd_m) > 1 else True,
      {s_: g6['smallest_d'](g6['make_logprice'](s_), grid, g6['vr'], 0.2) for s_ in sd_m})
info('l6 seeds whose smallest d differs from seed 5', {s_: g6['smallest_d'](g6['make_logprice'](s_), grid, g6['vr'], 0.2) for s_ in (2, 3, 8, 9)})
from statsmodels.tsa.stattools import adfuller
check('l6 s7: ADF with one lag passes from 0.3, with AIC lags from 0.45', g6['smallest_d'](x5, grid, lambda y_: adfuller(y_, maxlag=1, autolag=None)[0], -2.86) == 0.3 and g6['smallest_d'](x5, grid, lambda y_: adfuller(y_, autolag='AIC')[0], -2.86) == 0.45)
w5_ = len(g6['ffd_weights'](0.4, 1e-5))
key(l6, 'screens[8].widget', 1500 - w5_ + 1); check('l6 s8 explain: 1,458 and 7,550 weights', w5_ in nums(S[8]['explain']['text']) and len(g6['ffd_weights'](0.4, 1e-6)) in nums(S[8]['explain']['text']))
# FINDING: the warm-up of the lesson's own feature (d = 0.4, threshold 1e-4)
wm = re.search(r'([\d,]+)-day warm-up', S[10]['explain']['text']); w4 = len(g6['ffd_weights'](0.4, 1e-4))
check('l6 s10 explain: the warm-up it quotes is that of the d = 0.4 feature', (float(wm.group(1).replace(',', '')) in (w4, w4 - 1)) if wm else True, f'window {w4} days, {w4 - 1} warm-up days; text says {wm.group(1) if wm else None}')
# FINDING: the ratio to a 200-day mean fails the lesson's VR rule
P5 = np.exp(x5); rat = (P5 / pd.Series(P5).rolling(200).mean() - 1).to_numpy(); okr = ~np.isnan(rat); vr200 = g6['vr'](rat[okr])
row = next(r_ for r_ in S[10]['canvas']['params']['rows'] if '200-day' in r_[0])
check('l6 s10 table: "Passes VR rule" for the ratio to the 200-day mean', (row[2].strip().lower() == 'yes') == (vr200 < 0.2), f'VR of the ratio on the seeded series = {vr200:.3f} (rule: below 0.2)')
info('l6 s10 "similar memory"', f'corr(ratio to 200-day mean, level) = {np.corrcoef(rat[okr], x5[okr])[0, 1]:.3f} against 0.864 for d = 0.4; corr with the d = 0.4 series = {np.corrcoef(rat[281:], g6["frac_diff"](x5, .4)[281:])[0, 1]:.3f}')
key(l6, 'quiz[1].widget', -(-0.4) * (0.4 - 2 + 1) / 2); slip(l6, 'quiz[1].widget', 'half', -0.4 / 2)

S = l7['screens']
g7 = env(S[4]['widget'], S[5]['widget'])
def pct(t):
    return float(norm(t).replace('%', '').replace('+', ''))
for sidx in (1, 2):
    vals = [pct(r_[1]) for r_ in S[sidx]['canvas']['params']['rows']]; q = g7['cs_rank'](vals)
    for i in range(6):
        key(l7, f'screens[{sidx}].widget.rows[{i}][1]', q[i])
# FINDING: Birch's place on the second day
vals2 = [pct(r_[1]) for r_ in S[2]['canvas']['params']['rows']]; names = [r_[0] for r_ in S[2]['canvas']['params']['rows']]
place = sorted(vals2, reverse=True).index(vals2[names.index('Birch')]) + 1; words = {1: 'best', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'last'}
mm = re.search(r'Birch was best yesterday and (\w+) today', S[2]['explain']['text'])
check('l7 s2 explain: Birch\'s place today', (mm.group(1) == words[place]) if mm else True, f'Birch is {words[place]} of six by return today (rank {7 - place} from the bottom)')
t3 = [-1.0, 0.5, 0.2, -0.3, 1.1, 40.0]; z3 = g7['cs_zscore'](t3)
check('l7 s3: mean 6.75%, sd 16.30%, z-scores and ranks on the takeover day', has(S[3]['explain']['text'], np.mean(t3), 2) and has(S[3]['explain']['text'], np.std(t3, ddof=1), 2)
      and np.allclose(np.round(z3, 2), list(S[3]['canvas']['left']['state']['values'].values())) and np.allclose(g7['cs_rank'](t3), list(S[3]['canvas']['right']['state']['values'].values())))
key(l7, 'quiz[0].widget', g7['cs_rank']([-1, 2, .5, 3, -4])[2]); slip(l7, 'quiz[0].widget', 'pct', 3 / 5)

S = l8['screens']
pr8 = S[0]['canvas']['params']['series'][0]['values']; cen8 = pd.Series(pr8).rolling(5, center=True).mean()
first = int((cen8 > 100).idxmax()) + 1
key(l8, 'screens[0].widget', first); slip(l8, 'screens[0].widget', 'trailing', int((pd.Series(pr8).rolling(5).mean() > 100).idxmax()) + 1)
# FINDING: what the centred window holds on the slip's day
dv = int(wrongv(S[0]['widget'], 'end')['value']); held = sum(1 for v in pr8[dv - 3:dv + 2] if v == 110)
wn = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5}
mm = re.search(r'holds (\w+) £110 days', S[0]['feedback']['byKey']['end'])
check('l8 s0 feedback "end": the number of £110 days in the centred window on that day', (wn.get(mm.group(1)) == held) if mm else True, f'day {dv}: window days {dv - 2} to {dv + 2} hold {held} days at £110')
wk = len(pd.bdate_range('2024-04-01', '2024-05-07'))
check('l8 s2/s3: 27 weekdays between the quarter end and the first usable session', wk in nums(S[2]['explain']['text']) and wk in nums(S[3]['explain']['text']), wk)
g8 = env(S[8]['widget'])
hon, leak = g8['leak_gap_one_day'](g8['make_returns'](7), 1000)
check('l8 s8: seed 7 honest 54.2%, leaky 66.2%; phi = 0 leaky 65.9%', has(S[8]['feedback']['correct'], hon * 100, 1) and has(S[8]['feedback']['correct'], leak * 100, 1) and has(S[8]['explain']['text'], g8['leak_gap_one_day'](g8['make_returns'](7, phi=0), 1000)[1] * 100, 1))

key(r2, 'items[1].widget', -(-0.105) * (0.3 - 3 + 1) / 3); key(r2, 'items[2].widget', (3.5 - 1) / 4); slip(r2, 'items[2].widget', 'low', (3 - 1) / 4); slip(r2, 'items[2].widget', 'high', (4 - 1) / 4)
key(r2, 'items[5].widget', 250 - 200 + 1)
a35 = [1.0]
for k_ in range(1, 5):
    a35.append(a35[-1] * (k_ - 1 - 0.35) / k_)
key(p2, 'items[0].parts[0].widget', a35[2]); slip(p2, 'items[0].parts[0].widget', 'd-minus-k', a35[1] * (2 - .35) / 2)
key(p2, 'items[0].parts[1].widget', a35[3]); slip(p2, 'items[0].parts[1].widget', 'd-minus-k', a35[2] * (3 - .35) / 3)
key(p2, 'items[0].parts[2].widget', sum(1 for w_ in a35 if abs(w_) >= 0.05))
xg = [5.005, 5.020, 4.997, 5.012]
key(p2, 'items[0].parts[3].widget', float(np.dot(a35[:4], xg[::-1]))); slip(p2, 'items[0].parts[3].widget', 'reversed', float(np.dot(a35[:4], xg))); slip(p2, 'items[0].parts[3].widget', 'return', xg[3] - xg[2])
imp = np.zeros(9); imp[4] = 1; same = np.convolve(imp, a35[:4], mode='same')     # same[t] = sum_j x[j] w[t + off - j]; an impulse at 4 first shows at t = 4 - off
key(p2, 'items[0].parts[4].widget', 4 - int(np.nonzero(same)[0][0]), name='problems-2 gold part 5: days ahead reached by np.convolve mode="same" with 4 weights')
info('problems-2 gold part 4 explain (imprecise): "the weights sum to 0.474 ... the memory d = 0.35 keeps"', f'sum of the 4 hand weights {sum(a35[:4]):.3f}; with the lesson threshold 1e-4 the kept weights sum to {g6["ffd_weights"](.35, 1e-4).sum():.3f}; the full series sums to 0')
rv = [1.38 / 1.20, .82, 1.15, .97, 2.40, .64, 1.06]
key(p2, 'items[1].parts[0].widget', rv[0]); key(p2, 'items[1].parts[1].widget', g7['cs_rank'](rv)[0]); slip(p2, 'items[1].parts[1].widget', 'over-n', 5.5 / 7)
key(p2, 'items[1].parts[2].widget', g7['cs_zscore'](rv)[0], rel=0.02); slip(p2, 'items[1].parts[2].widget', 'population', (rv[0] - np.mean(rv)) / np.std(rv), rel=0.02)
q24 = [9, 2, 6, 7, -1, 5]; key(p2, 'items[2].parts[1].widget', g7['cs_rank'](q24)[2]); slip(p2, 'items[2].parts[1].widget', 'jasper-early', g7['cs_rank']([9, 2, 6, 4, -1, 5])[2])
key(p2, 'items[2].parts[2].widget', g7['cs_rank']([9, 2, 11, 4, -1, 5])[2]); key(p2, 'items[2].parts[3].widget', len(pd.bdate_range('2025-09-30', '2025-10-29')))
check('problems-2 q3 join: the weekdays named in the table', all(pd.Timestamp(d_).day_name()[:3] == n_ for d_, n_ in (('2025-09-30', 'Tue'), ('2025-10-16', 'Thu'), ('2025-10-22', 'Wed'), ('2025-10-29', 'Wed'), ('2025-11-05', 'Wed'), ('2025-10-21', 'Tue'), ('2025-10-20', 'Mon'), ('2025-10-24', 'Fri'))))
wk_ = [20, 22, 21, 25, 30]; s24 = np.std(wk_[1:4], ddof=1); s35 = np.std(wk_[2:5], ddof=1)
key(p2, 'items[3].parts[0].widget', s24); slip(p2, 'items[3].parts[0].widget', 'population', np.std(wk_[1:4])); slip(p2, 'items[3].parts[0].widget', 'variance', s24 ** 2)
key(p2, 'items[3].parts[1].widget', (25 - np.mean(wk_[1:4])) / s24); slip(p2, 'items[3].parts[1].widget', 'population', (25 - np.mean(wk_[1:4])) / np.std(wk_[1:4])); slip(p2, 'items[3].parts[1].widget', 'no-mean', 25 / s24)
key(p2, 'items[3].parts[2].widget', np.mean(wk_[2:5])); key(p2, 'items[3].parts[3].widget', (25 - np.mean(wk_[2:5])) / s35, rel=0.08); slip(p2, 'items[3].parts[3].widget', 'population', (25 - np.mean(wk_[2:5])) / np.std(wk_[2:5]), rel=0.06)

# ============================================================ LEVEL 3
print('--- level 3: sizing, costs, deflated Sharpe')
S = l9['screens']
key(l9, 'screens[0].widget', (2 * .9 - 1) / (2 * .51 - 1)); slip(l9, 'screens[0].widget', 'ratio-p', .9 / .51)
key(l9, 'screens[1].widget', afml(.55), rel=0.02); key(l9, 'screens[2].widget', afml(.7), rel=0.02); slip(l9, 'screens[2].widget', 'z', .2 / math.sqrt(.21)); slip(l9, 'screens[2].widget', 'phi', Phi(.2 / math.sqrt(.21)))
key(l9, 'screens[3].widget', .4 - .6 / 2); slip(l9, 'screens[3].widget', 'even', 2 * .4 - 1)
key(l9, 'screens[4].widget', gk(.55, .05) / gk(.55, .1))
key(l9, 'screens[5].widget', 1 + 3 * 2)
check('l9 s5 explain: AFML sizes at 0.51 and 0.52', has(S[5]['explain']['canvas']['values']['r0c3'], afml(.51), 3) and has(S[5]['explain']['canvas']['values']['r2c3'], afml(.52), 3))
g07 = gk(.55, .2)
check('l9 s7 key: growth at twice Kelly is about zero', abs(g07) < 2e-4 and has(S[7]['explain']['text'], g07, 4), g07)
# FINDING: the "−5% per bet" distractor against the mistake its line names
ru = next(o for o in S[7]['widget']['options'] if o['id'] == 'ruin'); val = [v for v in nums(ru['text']) if v < 0]
loss_alone = [0.45 * math.log(.8) * 100, math.log(.8) * 100]
check('l9 s7 option "ruin": the value matches "the loss side alone"', (any(near(val[0], x, 0.6) for x in loss_alone)) if ('loss side alone' in ru['why'] and val) else True, f'loss side alone: 0.45 ln 0.8 = {loss_alone[0]:.1f}% (ln 0.8 = {loss_alone[1]:.1f}%); option says {val}')
ps_ = np.linspace(0.001, 0.999, 999); above = np.mean([(2 * p_ - 1) > afml(p_) for p_ in ps_]); bigger = np.mean([abs(2 * p_ - 1) > abs(afml(p_)) for p_ in ps_])
cross = next(p_ for p_ in np.linspace(0.51, 0.99, 4801) if afml(p_) > 2 * p_ - 1)
info('l9 s3 explain (imprecise): "2p - 1 sits above the AFML curve for most p"', f'above on {above:.0%} of 0 < p < 1; larger in size on {bigger:.0%}; the curves cross at p = {cross:.3f} and {1 - cross:.3f}')
key(l9, 'screens[11].widget', .6 / (2 * .65 - 1)); slip(l9, 'screens[11].widget', 'afml', .6 / afml(.65)); slip(l9, 'screens[11].widget', 'prob', .6 / .65)
check('l9 s11 explain: growth -1.5% at double Kelly, +4.6% at Kelly', has(S[11]['explain']['text'], gk(.65, .6) * 100, 1) and has(S[11]['explain']['text'], gk(.65, .3) * 100, 1))
key(l9, 'quiz[1].widget', .5 * (2 * .6 - 1)); key(l9, 'quiz[2].widget', -min(afml(.8), .25)); key(l9, 'quiz[3].widget', round(afml(.63), 1) - round(afml(.62), 1))

S = l10['screens']
g10 = env(S[8]['widget'], S[9]['widget'], S[10]['widget'])
rets, sig, ema = np.array(g10['rets']), np.array(g10['signal']), g10['ema']
units = np.abs(np.diff(np.concatenate([[0], sig]))).sum(); gross = (sig * rets).sum()
check('l10 s0: hit rate 52.5%, 927 units, gross £731k', has(S[0]['prose'], np.mean(np.sign(rets) == sig) * 100, 1) and int(units) in nums(S[0]['prose']) and has(S[0]['explain']['text'], gross * 1000, 0))
key(l10, 'screens[0].widget', units * 1e6 * 0.001 / 1000); key(l10, 'screens[1].widget', gross / units * 1e4, rel=0.01); key(l10, 'screens[2].widget', 3 / .25)
e10 = ema(list(sig), 10); bnd = g10['smooth_positions'](e10, 0.3); trw = [[r_[0], float(r_[1]), float(r_[2])] for r_ in S[3]['widget']['rows']]
for i, pos in enumerate((list(sig), e10, bnd)):
    check(f'l10 s3 row {i}: turnover and gross of the seeded positions', near(g10['turnover'](pos), trw[i][1], 6e-4) and near(float(np.mean(np.array(pos) * rets)) * 25200, trw[i][2], 6e-3))
    key(l10, f'screens[3].widget.rows[{i}][3]', trw[i][1] * 252 * 0.1); key(l10, f'screens[3].widget.rows[{i}][4]', trw[i][2] - round(trw[i][1] * 252 * 0.1, 2), rel=0.004)
vs = S[4]['canvas']['state']['values']; spans = {'raw': None, 'e3': 3, 'e10': 10, 'e30': 30, 'e100': 100}
sh_ = {k: g10['net_sharpe_by_cost'](list(sig) if sp is None else ema(list(sig), sp), list(rets), [5, 10, 20]) for k, sp in spans.items()}
check('l10 s4 net Sharpe bars', all(near(sh_[k][i], vs[c][k], 6e-4) for k in spans for i, c in enumerate(('c5', 'c10', 'c20'))))
check('l10 s4 key: bars above zero at 20 bp', sorted(S[4]['widget']['answer']) == sorted(f'{k}-c20' for k in spans if sh_[k][2] > 0))
# FINDING: which version has the best hit rate per day
hits = {k: float(np.mean(np.sign(sig if sp is None else ema(list(sig), sp)) == np.sign(rets))) for k, sp in spans.items()}
claim = re.search(r'fastest signal has the best hit rate', S[4]['explain']['text'])
check('l10 s4 explain: the version with the best hit rate per day', (max(hits, key=hits.get) == 'raw') if claim else True, {k: round(v, 3) for k, v in hits.items()})
key(l10, 'screens[5].widget', (0.0008 / 0.02) ** 2 * 500000); slip(l10, 'screens[5].widget', 'peak', (2 * .0008 / (3 * .02)) ** 2 * 500000); slip(l10, 'screens[5].widget', 'linear', .0008 / .02 * 500000)
key(l10, 'screens[7].widget', 1e6 * .001); check('l10 s7: the market made £10.7k', has(S[7]['prose'], rets.sum() * 1000, 1))
key(l10, 'screens[11].widget', 1.8 - .12 * 16); slip(l10, 'screens[11].widget', 'at8', 1.8 - .12 * 8); key(l10, 'quiz[0].widget', 2 / .4); key(l10, 'quiz[2].widget', sum(1 for b_ in (7.9, 12, 19, 33, 37) if b_ > 30))

S = l11['screens']
key(l11, 'screens[0].widget', 1 - Phi(1.5 * math.sqrt(3)) ** 10, rel=0.3); slip(l11, 'screens[0].widget', 'one', 1 - Phi(1.5 * math.sqrt(3)), rel=0.05)
srd = 1.5 / math.sqrt(252)
key(l11, 'screens[1].widget', se_sr(srd, 756)); slip(l11, 'screens[1].widget', 'nosr', 1 / math.sqrt(755))
# FINDING: the slip value against the mistake its line names
an = wrongv(S[1]['widget'], 'annual'); line = S[1]['feedback']['byKey']['annual']
named = se_sr(1.5, 756) if re.search(r'used the annual Sharpe', line) else se_sr(srd, 756) * math.sqrt(252)
check('l11 s1 slip "annual": the value is what its named mistake gives', near(an['value'], named, max(an.get('tol', {}).get('abs', 0), 0.002)), f'putting the annual 1.5 in the formula gives {se_sr(1.5, 756):.4f}; {an["value"]} is the daily error times sqrt(252) = {se_sr(srd, 756) * math.sqrt(252):.4f}')
check('l11 s1 explain: z 2.59, PSR 0.995', has(S[1]['explain']['text'], srd / se_sr(srd, 756), 2) and has(S[1]['explain']['text'], Phi(srd / se_sr(srd, 756)), 3))
for i, r_ in enumerate(S[2]['widget']['rows']):
    sk_, ku_ = float(norm(r_[1])), float(norm(r_[2]))
    key(l11, f'screens[2].widget.rows[{i}][3]', se_sr(.3, 60, sk_, ku_))
    # FINDING: a distribution's kurtosis is at least its squared skew plus 1 (Pearson's inequality)
    check(f'l11 s2 row "{r_[0]}": skew {sk_} and kurtosis {ku_} can occur together', ku_ >= sk_ ** 2 + 1, f'needs kurtosis >= skew^2 + 1 = {sk_ ** 2 + 1:.2f}')
for nm, doc in (('l11', l11), ('review-3', r3), ('homework-3', h3), ('problems-3', p3)):
    for sk_, ku_ in re.findall(r'skew\s*\$?(-?[\d.]+)\$?(?:,| and)\s*(?:daily |full )?kurtosis\s*\$?([\d.]+)', norm(json.dumps(doc, ensure_ascii=False))):
        check(f'{nm}: skew {sk_} with kurtosis {ku_} satisfies Pearson\'s inequality', float(ku_.rstrip('.')) >= float(sk_) ** 2 + 1)
V3 = 1 / 755
key(l11, 'screens[3].widget', emax(10, V3) * math.sqrt(252)); slip(l11, 'screens[3].widget', 'daily', emax(10, V3)); slip(l11, 'screens[3].widget', 'rule', math.sqrt(2 * math.log(10)) / math.sqrt(3))
dsr = lambda Nt: Phi((srd - emax(Nt, V3)) / se_sr(srd, 756))
key(l11, 'screens[4].widget', min(n_ for n_ in range(1, 40) if dsr(n_) < .95)); check('l11 s4 feedback: DSR 0.85 at 10 trials and 0.53 at 100', has(S[4]['feedback']['byKey']['ten'], dsr(10), 2) and has(S[4]['feedback']['byKey']['hundred'], dsr(100), 2))
bv = S[5]['canvas']['state']['values']
check('l11 s5 bars: expected best noise Sharpe', all(near(emax(n_, V3) * math.sqrt(252), bv[k], 6e-3) for k, n_ in (('n1', 1), ('n10', 10), ('n100', 100), ('n1000', 1000))))
key(l11, 'screens[5].widget', bv['n100'] / 1.5, rel=0.01); slip(l11, 'screens[5].widget', 'ten', bv['n10'] / 1.5, rel=0.01)
t6 = S[6]['canvas']['params']['rows']
check('l11 s6 table: E[max] and DSR for 3 and 60 trials', all(near(emax(n_, V3) * math.sqrt(252), float(t6[i][1]), 6e-3) and near(dsr(n_), float(t6[i][2]), 6e-4) for i, n_ in ((0, 3), (1, 60))))
key(l11, 'screens[7].widget', math.sqrt(755 / 75), rel=0.02)
sr2 = 2.1 / math.sqrt(252); em40 = emax(40, 1 / 503); se40 = se_sr(sr2, 504, -.5, 5)
key(l11, 'screens[10].widget', Phi((sr2 - em40) / se40)); slip(l11, 'screens[10].widget', 'psr', Phi(sr2 / se40)); slip(l11, 'screens[10].widget', 'normal', Phi((sr2 - em40) / se_sr(sr2, 504)))
key(l11, 'quiz[1].widget', se_sr(.4, 60, -2, 10)); slip(l11, 'quiz[1].widget', 'normal', se_sr(.4, 60)); slip(l11, 'quiz[1].widget', 'signflip', se_sr(.4, 60, 2, 10))
check('l11 quiz q-short: se 0.32, z 1.56, PSR 0.94', has(l11['quiz'][2]['explain']['text'], se_sr(.5, 12), 2) and has(l11['quiz'][2]['explain']['text'], Phi(.5 / se_sr(.5, 12)), 2))

S = l12['screens']
key(l12, 'screens[4].widget.rows[1][1]', .5314 - (1 - .4908)); key(l12, 'screens[4].widget.rows[2][1]', .3149 - .2757)
check('l12 s5 explain: Python prints -1.765 to two places as -1.76', f'{-1.765:.2f}' == '-1.76')
key(r3, 'items[0].widget', afml(.8), rel=0.01); key(r3, 'items[1].widget', .5 - .5 / 1.5); slip(r3, 'items[1].widget', 'times', .5 - .5 * 1.5)
key(r3, 'items[2].widget', 4 / .5); key(r3, 'items[3].widget', .3 * 252 * .0012); slip(r3, 'items[3].widget', 'daily', .3 * .0012); slip(r3, 'items[3].widget', 'no-turn', 252 * .0012)
key(r3, 'items[4].widget', se_sr(.2, 48, -1, 6)); slip(r3, 'items[4].widget', 'normal', se_sr(.2, 48)); slip(r3, 'items[4].widget', 'excess', se_sr(.2, 48, -1, 9)); key(r3, 'items[6].widget', 4)
s7 = .2757 / math.sqrt(252)
key(r3, 'items[8].widget', Phi((s7 - emax(10, 1 / 270)) / se_sr(s7, 271)), rel=0.03); slip(r3, 'items[8].widget', 'psr', Phi(s7 / se_sr(s7, 271)), rel=0.01)
key(h3, 'items[0].widget', gk(.55, .075) / gk(.55, .1)); key(h3, 'items[1].widget', (2 * .0006 / (3 * .015)) ** 2 * 200000); slip(h3, 'items[1].widget', 'zero', (.0006 / .015) ** 2 * 200000)
key(h3, 'items[2].widget', 2.5 * 2e6 * .0008); slip(h3, 'items[2].widget', 'turn', .625 * 2e6 * .0008); slip(h3, 'items[2].widget', 'noflip', 1.5 * 2e6 * .0008)
s18 = 1.8 / math.sqrt(252)
key(h3, 'items[3].widget', Phi((s18 - emax(25, 1 / 1007)) / se_sr(s18, 1008))); slip(h3, 'items[3].widget', 'psr', Phi(s18 / se_sr(s18, 1008)))
key(p3, 'items[0].parts[0].widget', afml(.67), rel=0.02); slip(p3, 'items[0].parts[0].widget', 'kelly', 2 * .67 - 1); rs = [round(afml(p_), 1) for p_ in (.67, .77, .72, .37, .42)]
un = float(np.abs(np.diff([0] + rs)).sum()); key(p3, 'items[0].parts[1].widget', un); slip(p3, 'items[0].parts[1].widget', 'raw-sizes', float(np.abs(np.diff([0, .28, .48, .38, -.21, -.13])).sum()))
key(p3, 'items[0].parts[2].widget', un * 5e6 * .0006); key(p3, 'items[0].parts[3].widget', 5850 / (un * 5e6) * 1e4); slip(p3, 'items[0].parts[3].widget', 'per-book', 5850 / 5e6 * 1e4); slip(p3, 'items[0].parts[3].widget', 'net', (5850 - 3900) / (un * 5e6) * 1e4)
sr13 = 1.3 / math.sqrt(252); se13 = se_sr(sr13, 1260, -.3, 4)
key(p3, 'items[1].parts[0].widget', 5); key(p3, 'items[1].parts[1].widget', emax(5, 1 / 1259) * math.sqrt(252), rel=0.01); slip(p3, 'items[1].parts[1].widget', 'runs', emax(7, 1 / 1259) * math.sqrt(252), rel=0.01)
key(p3, 'items[1].parts[2].widget', se13); slip(p3, 'items[1].parts[2].widget', 'annual', se_sr(1.3, 1260, -.3, 4)); slip(p3, 'items[1].parts[2].widget', 'normal', se_sr(sr13, 1260)); slip(p3, 'items[1].parts[2].widget', 'skew-sign', se_sr(sr13, 1260, .3, 4))
key(p3, 'items[1].parts[3].widget', Phi((sr13 - emax(5, 1 / 1259)) / se13)); slip(p3, 'items[1].parts[3].widget', 'runs', Phi((sr13 - emax(7, 1 / 1259)) / se13)); slip(p3, 'items[1].parts[3].widget', 'psr-zero', Phi(sr13 / se13))
key(p3, 'items[2].parts[0].widget', .35 * 9); key(p3, 'items[2].parts[1].widget', (6 - 3.15) / 75 * math.sqrt(252), rel=0.01); slip(p3, 'items[2].parts[1].widget', 'gross', 6 / 75 * math.sqrt(252))
key(p3, 'items[2].parts[2].widget', se_sr(.038, 750, -.6, 5)); slip(p3, 'items[2].parts[2].widget', 'normal', se_sr(.038, 750)); slip(p3, 'items[2].parts[2].widget', 'annual', se_sr(.6, 750, -.6, 5), rel=0.01)
key(p3, 'items[2].parts[3].widget', Phi(.038 / .0370)); slip(p3, 'items[2].parts[3].widget', 'gross', Phi(.08 / se_sr(.08, 750, -.6, 5)))
key(p3, 'items[3].parts[0].widget', .7 - .3 / .8); slip(p3, 'items[3].parts[0].widget', 'even-odds', 2 * .7 - 1); slip(p3, 'items[3].parts[0].widget', 'times-b', .7 - .3 * .8)
key(p3, 'items[3].parts[1].widget', gk(.7, .325, .8)); slip(p3, 'items[3].parts[1].widget', 'even-payout', gk(.7, .325)); slip(p3, 'items[3].parts[1].widget', 'swapped', gk(.3, .325, .8))
key(p3, 'items[3].parts[2].widget', gk(.7, .2, .8)); slip(p3, 'items[3].parts[2].widget', 'even-payout', gk(.7, .2))
key(p3, 'items[3].parts[3].widget', math.ceil(math.log(2) / .0370)); slip(p3, 'items[3].parts[3].widget', 'kelly', math.ceil(math.log(2) / .0439)); slip(p3, 'items[3].parts[3].widget', 'no-log', math.ceil(1 / .0370)); slip(p3, 'items[3].parts[3].widget', 'even-payout', math.ceil(math.log(2) / .0607))

# ============================================================ SIMULATIONS
print('--- simulations (scikit-learn %s)' % __import__('sklearn').__version__)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import KFold, cross_val_score
from sklearn.preprocessing import StandardScaler
rng = np.random.default_rng(14)

# 1. shuffled folds on overlapping labels (l1 quiz q-shuffle, homework-1 longform, review-1 r-meta-train)
def noise_panel(n=1500, h=20):
    r = 0.012 * rng.standard_normal(n); lp = np.cumsum(r)
    t = np.arange(60, n - h)
    Xf = np.column_stack([lp[t] - lp[t - 20], lp[t] - lp[t - 60], np.array([r[i - 20:i].std() for i in t])])
    return Xf, (lp[t + h] > lp[t]).astype(int)
accs, accw = [], []
for _ in range(12):
    Xf, yf = noise_panel()
    accs.append(cross_val_score(RandomForestClassifier(50, random_state=0), Xf, yf, cv=KFold(5, shuffle=True, random_state=0)).mean() - max(yf.mean(), 1 - yf.mean()))
    e = []
    for a in range(700, len(yf) - 100, 100):        # walk forward, purged by the 20-day horizon
        m_ = RandomForestClassifier(50, random_state=0).fit(Xf[:a - 20], yf[:a - 20]); yb = yf[a:a + 100]
        e.append(m_.score(Xf[a:a + 100], yb) - max(yb.mean(), 1 - yb.mean()))
    accw.append(np.mean(e))
check('SIM shuffled 5-fold on 20-day labels of pure noise beats the majority guess; purged walk-forward does not', np.mean(accs) > 0.08 and np.mean(accw) < 0.03,
      f'accuracy minus majority share: shuffled {np.mean(accs):+.3f}, purged walk-forward {np.mean(accw):+.3f} (12 noise series, RandomForest)')

# 2. purging (l4 quiz q-purge, l12 s3): rows just before a test block share most of the first test labels
a_np, a_pg = [], []
for _ in range(1500):
    Xf, yf = noise_panel(700, 10); a = 500
    for store, cut in ((a_np, a), (a_pg, a - 10)):
        store.append(KNeighborsClassifier(1).fit(Xf[:cut], yf[:cut]).score(Xf[a:a + 3], yf[a:a + 3]))
se_ = np.std(a_np) / math.sqrt(len(a_np))
check('SIM without a purge the first test rows are scored on labels that training rows share; with a purge they are not', np.mean(a_np) > 0.5 + 3 * se_ and abs(np.mean(a_pg) - 0.5) < 3 * np.std(a_pg) / math.sqrt(len(a_pg)),
      f'1-NN accuracy on the first 3 test rows of pure noise: no purge {np.mean(a_np):.3f}, purged {np.mean(a_pg):.3f} (1,500 series, se {se_:.3f})')

# 3. meta-labels from the primary's own training block flatter it (l3 quiz q-train-block, review-1 r-meta-train)
ins, oos = [], []
for _ in range(8):
    Xf, yf = noise_panel(1500, 10); pm = RandomForestClassifier(50, random_state=0).fit(Xf[:700], yf[:700])
    ins.append((pm.predict(Xf[:700]) == yf[:700]).mean()); oos.append((pm.predict(Xf[720:]) == yf[720:]).mean())
check('SIM a fitted primary looks right on almost every call in its own training years, and near 50% after them', np.mean(ins) > 0.95 and np.mean(oos) < 0.56, f'share of meta-labels equal to 1: in-sample {np.mean(ins):.3f}, later block {np.mean(oos):.3f}')

# 4. choosing the meta threshold on the test trades (l3 s6, s9): in-sample tuning
gap = []
for seed in range(1, 25):
    Xs, ys = g3['meta_dataset'](seed); ys = np.array(ys)
    if ys[:700].min() == ys[:700].max():
        continue
    def f1(p_, y_, th):
        tk = p_ >= th
        if tk.sum() == 0 or y_.sum() == 0 or y_[tk].sum() == 0:
            return 0.0
        P, R = y_[tk].mean(), y_[tk].sum() / y_.sum(); return 2 * P * R / (P + R)
    pte = LogisticRegression().fit(Xs[:900], ys[:900]).predict_proba(Xs[900:])[:, 1]
    pva = LogisticRegression().fit(Xs[:700], ys[:700]).predict_proba(Xs[700:900])[:, 1]
    ths = (.3, .4, .5, .6, .7); th_v = max(ths, key=lambda t: f1(pva, ys[700:900], t))
    gap.append(max(f1(pte, ys[900:], t) for t in ths) - f1(pte, ys[900:], th_v))
info('l3 s6 (misleading): F1 at the threshold chosen on the test trades minus F1 at the threshold chosen on a validation block (trades 700 to 900)',
     f'mean {np.mean(gap):+.3f}, positive on {np.mean(np.array(gap) > 0):.0%} of {len(gap)} seeds: the test-chosen figure is biased upwards')

# 5. a full-sample StandardScaler followed by a rank within each date changes nothing (review-2 r-scaler)
pan = pd.DataFrame({'date': np.repeat(np.arange(300), 20), 'mom': rng.standard_normal(6000) + np.repeat(np.linspace(0, 3, 300), 20)})
full = StandardScaler().fit(pan[['mom']]).transform(pan[['mom']])[:, 0]; trn = StandardScaler().fit(pan[['mom']][:4000]).transform(pan[['mom']])[:, 0]
same_rank = np.array_equal(pd.Series(full).groupby(pan['date']).rank().to_numpy(), pd.Series(trn).groupby(pan['date']).rank().to_numpy())
info('review-2 r-scaler (misleading): ranks by date after a scaler fitted on all years equal those after a scaler fitted on training years', f'identical: {same_rank}; the rank removes any common shift and scale, so this step cannot explain a backtest "far better than live"')

# 6. uniqueness as an effective n for a hit rate (l4 s4, s5, s6; review-1 r-tstat; problems-1)
def tb_rep(n=1000, k=2, h=20):
    r = 0.0003 + 0.012 * rng.standard_normal(n); p = 100 * np.exp(np.concatenate([[0], np.cumsum(r)])); sr = p[1:] / p[:-1] - 1
    vol = pd.Series(sr).rolling(20).std().to_numpy()                      # vol[t-1]: returns ending on day t
    ts = np.arange(20, n + 1 - h); paths = p[ts[:, None] + np.arange(1, h + 1)[None, :]] / p[ts][:, None] - 1
    b = (k * vol[ts - 1])[:, None]; hitu, hitd = paths >= b, paths <= -b; anyh = hitu | hitd
    first = np.where(anyh.any(1), anyh.argmax(1), h - 1); lab_ = np.where(anyh.any(1), np.where(hitu[np.arange(len(ts)), first], 1, -1), 0)
    ends = ts + first + 1; dd = np.zeros(n + 3); np.add.at(dd, ts, 1); np.add.at(dd, ends + 1, -1); conc = np.cumsum(dd)
    cs = np.concatenate([[0], np.cumsum(1 / np.maximum(conc, 1))]); u = (cs[ends + 1] - cs[ts]) / (ends - ts + 1)
    hit = (lab_ == 1).astype(float); pw_ = (u * hit).sum() / u.sum()
    return hit.mean(), pw_, math.sqrt(hit.mean() * (1 - hit.mean()) / len(hit)), math.sqrt(pw_ * (1 - pw_) / u.sum())
RR = np.array([tb_rep() for _ in range(1500)])
true_sd = RR[:, 0].std(); true_sd_w = RR[:, 1].std()
info('l4 effective n (imprecise): true sd of the hit rate across 1,500 independent series against the two standard errors',
     f'true sd of the plain hit rate {true_sd:.4f}, of the weighted one {true_sd_w:.4f}; naive se {RR[:, 2].mean():.4f} ({RR[:, 2].mean() / true_sd:.2f} of true); uniqueness se {RR[:, 3].mean():.4f} ({RR[:, 3].mean() / true_sd_w:.2f} of true)')
check('SIM the naive se of an overlapping hit rate is several times too small, and the uniqueness se is far closer', RR[:, 2].mean() / true_sd < 0.5 and 0.7 < RR[:, 3].mean() / true_sd_w < 1.45)

# 7. fixed-width fractional differencing and the VR rule (l6 s4, s5, s10; summary)
w4_ = g6['ffd_weights'](0.4, 1e-4); reps = 300; nlong = 6000
Y = np.array([np.convolve(np.cumsum(0.012 * rng.standard_normal(nlong)), w4_, mode='valid') for _ in range(reps)])
v_early, v_mid, v_late = Y[:, 0].var(), Y[:, 1500 - len(w4_)].var(), Y[:, -1].var()
vrs = [g6['vr'](y_[:1219]) for y_ in Y[:200]]
RW = np.cumsum(0.012 * rng.standard_normal((200, 1500)), axis=1); PR = np.exp(RW)
rat_ = np.array([(p_ / pd.Series(p_).rolling(200).mean() - 1).to_numpy()[199:] for p_ in PR]); vr_rat = [g6['vr'](x_) for x_ in rat_]
info('l6 VR rule (imprecise): the d = 0.4 fixed-window series of a pure random walk keeps a unit root (its 282 weights sum to %.3f)' % w4_.sum(),
     f'variance across {reps} walks at the first value {v_early:.5f}, at day 1,500 {v_mid:.5f}, at day 6,000 {v_late:.5f}; yet {np.mean(np.array(vrs) < 0.2):.0%} of them pass VR < 0.2 on 1,219 values')
info('l6 VR rule (imprecise): the ratio to a 200-day mean of a random walk is stationary (variance across walks at day 400: %.5f, at day 1,400: %.5f)' % (rat_[:, 200].var(), rat_[:, 1200].var()),
     f'mean VR {np.mean(vr_rat):.2f}; {np.mean(np.array(vr_rat) < 0.2):.0%} of 200 walks pass VR < 0.2')
check('SIM VR below 0.2 is not a stationarity test: a non-stationary series passes it and a stationary one fails it', v_late > 1.5 * v_early and np.mean(np.array(vrs) < 0.2) > 0.5 and np.mean(np.array(vr_rat) < 0.2) < 0.1)

# 8. the honest hit rate of lesson 8's seeded feature (l8 s8)
hh = np.array([g8['leak_gap_one_day'](g8['make_returns'](s_), 1000) for s_ in range(100, 400)])
info('l8 s8 (misleading): honest and leaky hit rates over 300 other seeds with phi = 0.05', f'honest mean {hh[:, 0].mean():.3f} (sd {hh[:, 0].std():.3f}); leaky mean {hh[:, 1].mean():.3f}; seed 7 honest {hon:.3f} is {(hon - hh[:, 0].mean()) / hh[:, 0].std():.1f} sd above the mean, and scores {g8["leak_gap_one_day"](g8["make_returns"](7, phi=0), 1000)[0]:.3f} with no momentum at all')
check('SIM a one-day leak lifts the hit rate by about 15 points whatever the seed', 0.12 < (hh[:, 1] - hh[:, 0]).mean() < 0.18)

# 9. costs, turnover and smoothing over other seeds of the lesson's market (l10 s2, s3, s4, summary)
be = []
for s_ in range(1, 201):
    rr, fc = g10['make_market'](seed=s_); sg = [1 if f > 0 else -1 for f in fc]; e_ = ema(sg, 10); rr_ = np.array(rr)
    be.append((float((np.array(sg) * rr_).sum()) / max(np.abs(np.diff([0] + sg)).sum(), 1e-9), float((np.array(e_) * rr_).sum()) / max(np.abs(np.diff([0] + e_)).sum(), 1e-9),
               np.mean(np.sign(sg) == np.sign(rr_)), np.mean(np.sign(e_) == np.sign(rr_)), g10['turnover'](sg), g10['turnover'](e_)))
be = np.array(be)
check('SIM smoothing cuts turnover and raises the break-even cost (edge per unit traded)', np.mean(be[:, 1] > be[:, 0]) > 0.75 and be[:, 5].mean() < 0.3 * be[:, 4].mean(), f'EMA 10 break-even above raw on {np.mean(be[:, 1] > be[:, 0]):.0%} of 200 seeds; turnover {be[:, 4].mean():.2f} to {be[:, 5].mean():.2f}')
info('l10 s4 "the fastest signal has the best hit rate per day"', f'over 200 seeds the sign of EMA 10 has the higher hit rate on {np.mean(be[:, 3] > be[:, 2]):.0%}: mean {be[:, 3].mean():.3f} against {be[:, 2].mean():.3f} raw')

# 10. the best of N noise strategies (l11 s0, s3, s5, s9) and correlated trials (l11 s6)
Z = rng.standard_normal((200000, 10)).max(1)
check('SIM best of 10 noise Sharpes over 3 years: share at 1.5 or more, and mean against the formula', near(np.mean(Z / math.sqrt(3) >= 1.5), 1 - Phi(1.5 * math.sqrt(3)) ** 10, 0.003) and near(Z.mean() / math.sqrt(3), emax(10, 1 / 3), 0.03),
      f'share {np.mean(Z / math.sqrt(3) >= 1.5):.4f}; mean best {Z.mean() / math.sqrt(3):.3f} against formula {emax(10, 1 / 3):.3f} ({emax(10, 1 / 3) / (Z.mean() / math.sqrt(3)) - 1:+.1%} at N = 10)')
Z100 = rng.standard_normal((20000, 100)).max(1).mean()
check('l11 s9 explain: exact mean of the best of 100 normals 2.508 against the formula 2.531', has(S11 := l11['screens'][9]['explain']['text'], Z100, 1) and has(S11, emax(100, 1), 3), Z100)
cm = rng.standard_normal((20000, 1)); Zc = (math.sqrt(.9) * cm + math.sqrt(.1) * rng.standard_normal((20000, 60))).max(1).mean()
info('l11 s6 (imprecise): 60 configurations that share 90% of their noise', f'mean best in sd units {Zc:.2f}, against {emax(60, 1):.2f} for 60 independent trials: the formula needs the number of independent trials')

# 11. is daily P&L autocorrelated because positions average 10 bets? (homework-3 h-writeup)
w12 = l12['screens'][3]['widget']; g12 = {}; exec(w12['prelude'], g12)
from sklearn.pipeline import make_pipeline
def pnl_acf(seed, s_mu):
    pr_ = g12['make_prices'](seed, s_mu=s_mu); H_ = 10; days = np.arange(20, len(pr_) - H_); X_ = g12['features'](pr_)[days]
    y_ = np.array([g12['tb_label'](pr_, t, 0.03, H_) for t in days]); rt = np.diff(np.log(pr_)); pp_ = np.full(len(days), np.nan)
    for a in range(300, len(days), 90):
        pp_[a:a + 90] = make_pipeline(StandardScaler(), LogisticRegression(C=1.0)).fit(X_[:a - H_], y_[:a - H_]).predict_proba(X_[a:a + 90])[:, 1]
    sz = np.array([g12['bet_size'](v) for v in pp_[300:]]); pos = np.round(np.convolve(sz, np.ones(H_) / H_)[:len(sz)] * 10) / 10
    net = pos * rt[days[300:]] - 5e-4 * np.abs(np.diff(np.concatenate([[0.0], pos])))
    if net.std() == 0 or pos.std() == 0:
        return None
    ac_ = [np.corrcoef(net[k:], net[:-k])[0, 1] for k in range(1, 11)]
    return np.corrcoef(pos[1:], pos[:-1])[0, 1], ac_[0], sum(ac_)
A = np.array([v for v in (pnl_acf(s_, 0.0015) for s_ in range(20, 80)) if v]); A0 = np.array([v for v in (pnl_acf(s_, 0.0) for s_ in range(20, 80)) if v])
infl = 1 + 2 * A[:, 2].mean()
model = get(h3, 'items[7].widget.model'); says = re.search(r'Daily P&L is autocorrelated because positions average', model)
check('homework-3 h-writeup model: daily net P&L is autocorrelated because positions average 10 days of bets', (A0[:, 1].mean() > 0.1 and A[:, 1].mean() > 0.1) if says else True,
      f'{len(A)} seeds: lag-1 autocorrelation of positions {A[:, 0].mean():.2f}, of daily net P&L {A[:, 1].mean():+.3f} (se {A[:, 1].std() / math.sqrt(len(A)):.3f}); sum over lags 1 to 10 {A[:, 2].mean():+.3f}, so the variance of the mean is inflated {infl:.2f} times. '
      f'With the drift switched off (s_mu = 0) and positions as persistent ({A0[:, 0].mean():.2f}): lag-1 {A0[:, 1].mean():+.3f}, sum {A0[:, 2].mean():+.3f}. Position averaging does not make P&L autocorrelated; the little there is comes from the persistent drift in these returns')

# 12. equal-count long-short momentum is not market neutral (l7 s10)
bs = []
for _ in range(400):
    beta = rng.uniform(0.5, 1.5, 500); mkt = 0.005 + 0.045 * rng.standard_normal(12); past = (beta[:, None] * mkt[None, :] + 0.08 * rng.standard_normal((500, 12))).sum(1)
    o = np.argsort(past); bs.append((mkt.sum(), beta[o[-50:]].mean() - beta[o[:50]].mean()))
bs = np.array(bs)
info('l7 s10 (imprecise): beta of the top decile minus the bottom decile of a 12-month return sort', f'mean {bs[bs[:, 0] > 0, 1].mean():+.2f} after an up year, {bs[bs[:, 0] < 0, 1].mean():+.2f} after a down year: equal counts give pound neutrality, not zero market exposure')

print(f'\n{N[0]} checks, {len(FAILS)} failed')
for f in FAILS:
    print('  FAIL: ' + f)
sys.exit(1 if FAILS else 0)
