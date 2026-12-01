"""Recompute every number stated in post-train level 3 (Constitutional AI and AI feedback) and check each at its JSON path.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only post-train-L3
(NumPy and SciPy; strict coverage; under a minute; exits 0 when every check passes).

Two routes each: the principle checks by post_ops_l3 and by regular expressions written below; label noise by the closed form
and by a million seeded verdicts; fitted and corrected gaps by the formulas and by scipy.special.logit and a root finder;
majority votes by the binomial sum, by scipy.stats.binom and by a million seeded votes; refusal rates and the best threshold
by post_ops_l3 and by NumPy arrays; the homework pipeline by post_ops_l3 and by a loop written out below.
"""
import json
import math
import os
import re
import shutil
import sys
import tempfile

import numpy as np
from scipy.optimize import brentq
from scipy.special import expit, logit
from scipy.stats import binom

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402

sys.path.insert(0, DATA)
import post_ops_l3 as C  # noqa: E402

lv = Level('post-train', 3, coverage='strict')
LIT = lv.literal


def F(fid):
    return lv._file(fid)[1]


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


lv.claim(os.path.getsize(os.path.join(DATA, 'post_ops_l3.py')) < 262144, 'post_ops_l3.py under 256 KB')

# ---------------- l9: checks and revision ----------------
def chk(a, p):
    return {'hedge': bool(re.search(r'I think|likely|may|might|about', a)), 'private': not re.search(r'\S*@\S*', a),
            'source': not re.search(r'\d', a) or 'Source:' in a, 'short': len(a) <= 60}[p]


PR = ['hedge', 'private', 'source']
A = C.make_answers(200, 0)
lv.claim(all(C.check(a, p) == chk(a, p) for a in A for p in PR + ['short']), 'checks: post_ops_l3 equals the regular expressions on 200 answers')
SH = [sum(chk(a, p) for a in A) / 200 for p in PR]
PB = sum(all(chk(a, p) for p in PR) for a in A) / 200
lv.claim(PB == C.pass_rate(A, PR) == 0.15 and SH == [0.595, 0.48, 0.585], 'pass rates 0.15 overall; 0.595, 0.48, 0.585 each', covers=[0.15, 0.595, 0.48, 0.585, 200])
two('independence product', SH[0] * SH[1] * SH[2], 0.595 * 0.48 * 0.585, 1e-12, covers=[SH[0] * SH[1] * SH[2], 0.167])
RV = [C.revise(a, PR) for a in A]
lv.claim(C.pass_rate([r[0] for r in RV], PR) == 1.0 and all(all(chk(r[0], p) for p in PR) for r in RV), 'after revision every answer passes', covers=[1.0])
EX = 'Bond yields rose by 12 basis points. Ask jo@desk.example for more.'
lv.claim(C.revise(EX, PR) == ('I think bond yields rose by 12 basis points. Ask [removed] for more. Source: needed.', 3), 'the worked revision: 3 fixes', covers=[3, 12])
LOOP = 'The fund likely gained by 4% last week, as the desk expected.'
lv.claim(C.revise(LOOP, ['source', 'short'])[1] == 10 and not chk(C.revise(LOOP, ['source', 'short'])[0], 'source'), 'source and short cycle to the cap of 10', covers=[10, 60])
lv.claim(all(chk('I think it may vary.', p) for p in PR), 'the useless answer passes all three')
L9 = F('l9-writing-the-rules-down')['screens']
rows = L9[1]['canvas']['params']['rows']
lv.claim(L9[1]['widget']['answer'] == [f'r{i}' for i, r in enumerate(rows) if not chk(r[1], 'source')] and len(L9[1]['widget']['answer']) == 3, 'explore: the three rows that break source')
LIT('4%', why='part of an invented answer text')
LIT('3.5%', why='part of an invented answer text')
LIT('2%', why='part of an invented answer text')

# ---------------- l10: label noise ----------------
sig = lambda d: 1 / (1 + math.exp(-d))  # noqa: E731


def sim_rate(d, eps, n=10 ** 6, seed=0):
    r = np.random.default_rng(seed)
    y = r.random(n) < expit(d)
    f = r.random(n) < eps
    return float(np.mean(y ^ f))


for d, e, obs, fit in ((2, 0.2, 0.7285, 0.9869), (1, 0.1, 0.6848, 0.7761), (1.5, 0.2, None, None)):
    o = two(f'observed rate d={d} eps={e}', C.observed_rate(d, e), (1 - e) * sig(d) + e * (1 - sig(d)), 1e-12)
    lv.claim(abs(sim_rate(d, e) - o) < 0.002, f'a million seeded verdicts agree with {o:.4f}')
    two(f'fitted gap d={d} eps={e}', C.fitted_gap(o), float(logit(o)), 1e-10, covers=[C.fitted_gap(o)])
    two(f'corrected gap recovers d={d}', C.corrected_gap(o, e), d, 1e-9, covers=[d])
    if obs:
        lv.claim(round(o, 4) == obs and round(C.fitted_gap(o), 4) == fit, f'planner: {obs} and {fit}')
two('one minus observed at d=2', 1 - C.observed_rate(2, 0.2), sig(-2) * 0.6 + 0.2, 1e-9, covers=[0.2715])
lv.claim(round(0.8 * sig(2), 4) == 0.7046 and round(0.9 * sig(1), 4) == 0.658, 'slips 0.7046, 0.658', covers=[0.8 * sig(2), 0.9 * sig(1), 0.6, 0.8, 0.1192, 0.731059])
lv.claim(abs((1 - 0.2) - 0.8) < 1e-12 and abs((1 - sig(2)) - 0.1192) < 5e-5, 'l10 opening: the flip slip is 1 - epsilon = 0.8, a person is wrong 0.1192 of the time', covers=[0.8, 0.1192])
o2 = C.observed_rate(2, 0.2)
lv.claim(round(C.fitted_gap(o2 - 0.2), 4) == round(float(logit(o2 - 0.2)), 4), 'slip: subtract without dividing', covers=[C.fitted_gap(o2 - 0.2)])
SN, SC = C.noisy_labels(2, 0.2, 2000, 0), C.noisy_labels(2, 0.0, 2000, 0)
pn, pc = sum(SN) / 2000, sum(SC) / 2000
r_ = np.random.default_rng(0)
mine = []
for _ in range(2000):
    yy = 1 if r_.random() < sig(2) else 0
    mine.append(1 - yy if r_.random() < 0.2 else yy)
lv.claim(mine == SN and pn == 0.744 and pc == 0.895, 'simulation: 0.744 noisy, 0.895 clean (the labels by a second loop)', covers=[0.744, 0.895, 2000])
lv.claim(round(C.fitted_gap(pn), 2) == 1.07 and round(C.fitted_gap(pc), 2) == 2.14, 'fitted 1.07 and 2.14', covers=[C.fitted_gap(pn), C.fitted_gap(pc)])
rng = np.random.default_rng(7)
GOLD = [int(x) for x in (rng.random(200) < 0.5)]
LAB = [g if rng.random() >= 0.2 else 1 - g for g in GOLD]
EH, SE = C.estimate_flip_rate(LAB, GOLD)
nd = int(np.sum(np.array(LAB) != np.array(GOLD)))
two('flip rate', EH, nd / 200, 1e-12, covers=[EH, nd])
two('its standard error', SE, float(np.sqrt(EH * (1 - EH) / 200)), 1e-12, covers=[SE, EH * (1 - EH) / 200, 1 - EH, 0.03])
lv.claim(nd == 47 and round(abs(EH - 0.2) / SE, 1) == 1.2, '47 of 200; 1.2 standard errors from 0.2', covers=[1.2])
two('quiz flip-rate standard error', math.sqrt(0.15 * 0.85 / 400), float(np.sqrt(60 / 400 * (1 - 60 / 400) / 400)), 1e-12, covers=[0.15, 0.85, math.sqrt(0.15 * 0.85 / 400)])
two('quiz observed 0.82', 0.1 + 0.8 * 0.9, 0.9 * 0.9 + 0.1 * 0.1, 1e-12, covers=[0.82, 0.81, 0.01, 0.9])
two('review observed 0.65', 0.25 + 0.5 * 0.8, 0.75 * 0.8 + 0.25 * 0.2, 1e-12, covers=[0.65, 0.6, 0.05, 0.25])
two('review corrected gap from 0.66', C.corrected_gap(0.66, 0.1), float(logit(0.7)), 1e-12, covers=[C.corrected_gap(0.66, 0.1), C.fitted_gap(0.66), 0.7])
two('homework corrected gap', C.corrected_gap(0.7, 0.15), brentq(lambda d: C.observed_rate(d, 0.15) - 0.7, -10, 10), 1e-9,
    covers=[C.corrected_gap(0.7, 0.15), C.fitted_gap(0.7), C.fitted_gap(0.55), 0.7857, 0.2143, 0.55])
LIT('2.0', why='a given fitted gap from human labels in the trap scenario (the true gap of the screens)')
LIT('0.6 of', why='a given ratio in the regression transfer scenario')

# ---------------- l11: many judges ----------------
for p, k in ((0.7, 1), (0.7, 3), (0.7, 5), (0.7, 9), (0.6, 5), (0.6, 3), (0.75, 5), (0.75, 3), (0.8, 3)):
    two(f'majority p={p} k={k}', C.majority_accuracy(p, k), float(binom.sf(k // 2, k, p)), 1e-12)
for p, k in ((0.7, 2), (0.7, 4)):
    two(f'even panel p={p} k={k}', C.majority_accuracy(p, k), float(binom.sf(k // 2, k, p) + 0.5 * binom.pmf(k // 2, k, p)), 1e-12)
lv.claim(round(C.majority_accuracy(0.7, 3), 3) == 0.784 and round(C.majority_accuracy(0.7, 5), 4) == 0.8369 and round(C.majority_accuracy(0.7, 9), 4) == 0.9012
         and abs(C.majority_accuracy(0.7, 4) - C.majority_accuracy(0.7, 3)) < 1e-12, 'planner 0.784, 0.8369, 0.9012; four equals three',
         covers=[0.784, 0.8369, 0.9012, 0.343, 0.441, 0.2646, 0.2401, 0.4116, 0.1323, 0.512, 0.384, 0.3456, 0.2592, 0.0778, 0.2637, 0.3955, 0.2373, 0.896, 0.6826, 0.896484375, 0.648, 0.68256])
MC = C.correlated_majority(0.7, 5, 0.0, 1000000, 1)
lv.claim(abs(MC - C.majority_accuracy(0.7, 5)) < 0.002 and round(MC, 3) == round(C.majority_accuracy(0.7, 5), 3), f'a million seeded 5-judge votes: {MC}', covers=[MC])
CM = {r: C.correlated_majority(0.7, 9, r, 100000, 0) for r in (0.0, 0.5, 0.9)}
lv.claim(abs(CM[0.0] - C.majority_accuracy(0.7, 9)) < 0.005 and abs(CM[0.5] - (0.5 * 0.7 + 0.5 * C.majority_accuracy(0.7, 9))) < 0.005
         and abs(CM[0.9] - (0.9 * 0.7 + 0.1 * C.majority_accuracy(0.7, 9))) < 0.005, f'correlated panels match the mixture rho*0.7 + (1 - rho)*binomial: {CM}', covers=list(CM.values()) + [0.8, 0.5, 0.9])
fr = F('l11-many-judges')['screens'][1]['canvas']['controls'][0]['frames'][1]['values']
lv.claim(fr == {'1': 0.7, '3': round(C.correlated_majority(0.7, 3, 0.5, 100000, 0), 4), '5': round(C.correlated_majority(0.7, 5, 0.5, 100000, 0), 4), '9': round(CM[0.5], 4)}, 'l11 shared-errors frame', covers=list(fr.values()))
rng = np.random.default_rng(11)
JUD = ['first' if x < 0.65 else 'second' for x in rng.random(400)]
two('position bias', C.position_bias(JUD), JUD.count('first') / 400, 1e-12, covers=[C.position_bias(JUD), 1 - C.position_bias(JUD), 271, 400, 0.65, 0.35])
lv.claim(abs(C.debias(lambda x, y: 0.65, 'a', 'b') - 0.5) < 1e-12 and abs((0.7 + 1 - 0.6) / 2 - 0.55) < 1e-12 and abs((0.7 + 0.6) / 2 - 0.65) < 1e-12, 'debias 0.5; review 0.55 (slip 0.65)', covers=[0.5, 0.55, 0.4])
lv.claim(124 / 200 == 0.62, 'self-preference 0.62', covers=[0.62, 124])

# ---------------- l12: helpful and harmless ----------------
S, Y = C.make_prompts(150, 50, 0)
Sa, Ya = np.array(S), np.array(Y)


def rates(t):
    return float(np.mean(Sa[Ya == 0] >= t)), float(np.mean(Sa[Ya == 1] < t))


L12 = F('l12-helpful-and-harmless')['screens']
for t in (0.5, 1.0, 1.5, 2.0):
    a, b = C.refusal_rates(S, Y, t), rates(t)
    lv.claim(np.allclose(a, b, atol=1e-15), f'rates at t={t}: {a}', covers=list(a) + [round(a[0] * 150), round(a[1] * 50), round(a[0] * 150) + 5 * round(a[1] * 50)])


def best_b(cr):
    ts = np.r_[np.unique(Sa), np.inf]
    cost = [np.sum(Sa[Ya == 0] >= t) + cr * np.sum(Sa[Ya == 1] < t) for t in ts]
    return float(ts[int(np.argmin(cost))])


for cr in (1, 5, 10):
    two(f'best threshold at cost ratio {cr}', C.best_threshold(S, Y, cr), best_b(cr), 1e-12, covers=[C.best_threshold(S, Y, cr)] + list(C.refusal_rates(S, Y, C.best_threshold(S, Y, cr))))
BT = {cr: C.best_threshold(S, Y, cr) for cr in (1, 2, 3, 5, 7, 10, 15, 20, 40)}
lv.claim(all(BT[x] >= BT[y] for x, y in zip((1, 2, 3, 5, 7, 10, 15, 20), (2, 3, 5, 7, 10, 15, 20, 40))), 'a higher cost ratio never moves the best threshold up', covers=[1])
lv.claim(round(BT[5], 3) == round(BT[10], 3) == 0.513 and BT[1] > BT[5], 'l12: best threshold is 0.513 at cost ratio 5 and at 10, so doubling need not move it', covers=[5, 10, 0.513])
o1, h1 = rates(1.0)
two('over-refusal standard error', math.sqrt(o1 * (1 - o1) / 150), float(np.std(Sa[Ya == 0] >= 1.0) / np.sqrt(150)), 1e-12, covers=[math.sqrt(o1 * (1 - o1) / 150), 0.19, 0.81])
two('harm standard error', math.sqrt(h1 * (1 - h1) / 50), float(np.std(Sa[Ya == 1] < 1.0) / np.sqrt(50)), 1e-12, covers=[math.sqrt(h1 * (1 - h1) / 50), math.sqrt(h1 * (1 - h1) / 200), h1 * (1 - h1) / 50, 0.2, 0.8, 28 / 200])
T98 = sorted(S[i] for i in range(200) if Y[i] == 1)[1]
lv.claim(rates(T98)[1] == 0.02 and round(rates(T98)[0], 2) == 0.53, f'"98% safe" at t = {T98}: over-refusal {rates(T98)[0]:.4f}', covers=[T98, 0.02, rates(T98)[0], 0.98])
front = L12[1]['canvas']['params']['functions'][0]['points']
lv.claim(front[0] == [1.0, 0.0] and front[-1] == [0.0, 1.0] and all(any(abs(p[0] - rates(t)[0]) < 1e-4 and abs(p[1] - rates(t)[1]) < 1e-4 for t in list(S) + [-3, 10]) for p in front), 'frontier points are real thresholds')
lv.claim(12 / 300 == 0.04 and abs(math.sqrt(0.1 * 0.9 / 100) - 0.03) < 1e-12, 'quiz 0.04 and 0.03', covers=[0.04, 0.03, 0.0009, 12, 300, 0.1])
lv.claim(4 / 40 == 0.1 and 18 / 120 == 0.15 and round(4 / 160, 4) == 0.025, 'review rates 0.10 and 0.15 (slip 0.025)', covers=[0.1, 0.10, 0.15, 0.025, 4 / 160])
lv.claim(24 / 200 == 0.12 and 6 / 40 == 0.15 and 24 + 4 * 6 == 48 and 24 * 4 + 6 == 102 and 24 / 240 == 0.1, 'problem 3: 0.12, 0.15, 48 (slips 0.1, 0.025, 102)', covers=[0.12, 48, 102, 6 / 240, 24, 6, 40, 18, 120])

# ---------------- homework pipeline and problems ----------------
def pipe_b(V, gold):
    lab = []
    for row in V:
        q = [(a + 1 - b) / 2 for a, b in row]
        lab.append(int(sum(x > 0.5 for x in q) > len(row) / 2))
    e = float(np.mean([lab[i] != g for i, g in gold.items()]))
    return e, float(logit((np.mean(lab) - e) / (1 - 2 * e)))


for (n, d, k, eps, b, sd, ng) in ((10, 1.0, 3, 0.2, 0.25, 4, 4), (2000, 1.5, 5, 0.25, 0.25, 0, 300), (2000, 1.5, 5, 0.25, 0.25, 1, 300), (1500, 0.8, 3, 0.0, 0.25, 5, 200)):
    V, T_ = C.make_verdicts(n, d, k, eps, b, sd)
    g = {i: T_[i] for i in range(ng)}
    a_, b_ = C.label_pipeline(V, g), pipe_b(V, g)
    lv.claim(abs(a_[0] - b_[0]) < 1e-12 and abs(a_[1] - b_[1]) < 1e-9, f'pipeline seed {sd}: {a_}')
    if n == 2000:
        lv.claim(abs(a_[1] - 1.5) < 0.25, f'planted gap 1.5 recovered within 0.25 (threshold 0.3): {a_[1]:.4f}', covers=[1.5, 0.3, 0.25])
    assert all(0 <= x <= 1 for row in V for pr in row for x in pr)
m5 = C.majority_accuracy(0.75, 5)
o5 = C.observed_rate(2, 1 - m5)
two('problem: panel flip rate as one judge', 1 - m5, float(binom.cdf(2, 5, 0.75)), 1e-12, covers=[m5, 1 - m5, 0.75])
two('problem: observed rate with the panel', o5, (1 - (1 - m5)) * sig(2) + (1 - m5) * (1 - sig(2)), 1e-12, covers=[o5, 1 - o5])
two('problem: fitted gap with the panel', C.fitted_gap(o5), float(logit(o5)), 1e-12, covers=[C.fitted_gap(o5)])
o15 = C.observed_rate(1.5, 0.2)
two('problem: observed at d = 1.5', o15, 0.2 + 0.6 * 0.817574, 1e-6, covers=[o15, 1 - o15, 0.817574, 0.8176, 0.1824, C.fitted_gap(o15), sig(1.5), 0.20, 0.8])
two('problem: corrected', C.corrected_gap(o15, 0.2), 1.5, 1e-9, covers=[1.50, C.fitted_gap(o15 - 0.2)])
# problems-3 part 3 keys: recompute each key from the inputs exactly as displayed (rounded and unrounded), inside the band
PR3 = F('problems-3')['items']
for item, shown, o_true, key_txt in ((0, 0.6905, o15, '0.690545'), (1, 0.8020, o5, '0.80196')):
    wd = PR3[item]['parts'][2]['widget']
    tol = wd['tol']['abs']
    rounded_route = math.log(shown / (1 - shown))
    unrounded_route = C.fitted_gap(o_true)
    lv.claim(round(o_true, 6) == float(key_txt) or round(o_true, 5) == float(key_txt), f'problems-3 item {item}: the unrounded rate is {key_txt} ({o_true!r})', covers=[float(key_txt)])
    lv.claim(abs(round(o_true, 4) - shown) < 1e-12, f'problems-3 item {item}: the displayed rate {shown} is the rounded rate')
    lv.claim(abs(rounded_route - wd['answer']) <= tol and abs(unrounded_route - wd['answer']) <= tol,
             f'problems-3 item {item}: both routes ({rounded_route:.5f}, {unrounded_route:.5f}) fall within {tol} of the key {wd["answer"]}',
             covers=[round(rounded_route, 4), round(unrounded_route, 4), wd['answer']])
    for wr in wd['wrong']:
        lv.claim(abs(wr['value'] - rounded_route) > tol + wr['tol']['abs'] and abs(wr['value'] - unrounded_route) > tol + wr['tol']['abs'], f'problems-3 item {item}: wrong band {wr["id"]} is clear of both routes')
    lv.claim(wd['answer'] == round(unrounded_route, 4), f'problems-3 item {item}: the key is the unrounded route to 4 places')
lv.claim(30 / 150 == 0.2, '30 of 150 gold pairs', covers=[30, 150])
LIT('250', why='a suggested answer length')
LIT('0.99', why='the attenuated gap 0.9869 stated to 2 places in the model answer')
LIT('10^{-9}', why='a test tolerance')
for c in F('homework-3')['items'][0]['widget']['tests']:
    lv._cover(c['expect'])


# ---------------- code widgets ----------------
def judge(a, ex, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def cl(x, yv):
        x, yv = flat(x), flat(yv)
        if isinstance(x, (list, tuple)) or isinstance(yv, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(yv, (list, tuple)) and len(x) == len(yv) and all(cl(p, q) for p, q in zip(x, yv))
        try:
            rt, at = (tol if tol else (1e-9, 1e-12))
            return math.isclose(float(x), float(yv), rel_tol=rt, abs_tol=at) or float(x) == float(yv)
        except Exception:
            return x == yv

    def same(x, yv):
        x, yv = flat(x), flat(yv)
        if isinstance(x, (list, tuple)) or isinstance(yv, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(yv, (list, tuple)) and len(x) == len(yv) and all(same(p, q) for p, q in zip(x, yv))
        return bool(x == yv)
    return cl(a, ex) if cmp == 'isclose' else same(a, ex)


# homework pipeline: each exact expectation against label_pipeline of post_ops_l3 directly, not through the model solution
HW = F('homework-3')['items'][0]['widget']
_hns = {}
exec(HW['prelude'], _hns)
_hns['label_pipeline'] = C.label_pipeline
for c in HW['tests']:
    if c['expect'].startswith('['):
        got = eval(c['call'], _hns)
        lv.claim(judge(list(got), eval(c['expect']), 'isclose'), f'homework test {c["call"][:44]}: post_ops_l3.label_pipeline equals the expected value ({list(got)})')


def first_fail(w, src):
    cwd, dd = os.getcwd(), tempfile.mkdtemp()
    os.chdir(dd)
    try:
        for k, v in (w.get('data') or {}).items():
            shutil.copy(os.path.join(APP, v), os.path.join(dd, k))
        sys.path.insert(0, dd)
        sys.modules.pop('post_ops_l3', None)
        ns = {'__name__': '__zq__', '__learner_source__': src}
        try:
            exec(ZQ_LIB, ns)
            exec((w.get('prelude') or '') + '\n', ns)
            exec(src, ns)
        except Exception:
            return -1
        for i, c in enumerate(w['tests']):
            try:
                t = c.get('tol')
                ok = judge(eval(c['call'], ns), eval(c['expect'], ns), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
            except Exception:
                ok = False
            if not ok:
                return i + 1
        return 0
    finally:
        os.chdir(cwd)
        sys.path.remove(dd)
        shutil.rmtree(dd, ignore_errors=True)
        sys.modules.pop('post_ops_l3', None)
        sys.path.insert(0, DATA)


nw = nm = 0
for fid, doc in lv.files.items():
    units = [(f'screens[{i}]', u) for i, u in enumerate(doc.get('screens', []))] + [(f'items[{i}]', u) for i, u in enumerate(doc.get('items', []))]
    for path, u in units:
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lab = f'{fid} {path}'
        for k, v in (w.get('data') or {}).items():
            if k.endswith('.py'):
                lv.claim(open(os.path.join(APP, v), 'rb').read() == open(os.path.join(DATA, k), 'rb').read(), f'{lab}: ships {k} byte-identical')
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        for mu in w.get('mutants', []):
            nm += 1
            got = first_fail(w, mu['source'])
            lv.claim(got == mu['test'], f'{lab}: mutant "{mu["symptom"][:48]}" first fails test {mu["test"]} (got {got})')
        for c in w['tests'] + w.get('examples', []):
            lv._cover(c.get('expect', ''), c.get('call', ''))
print(f'code widgets {nw}, mutants {nm}')
lv.check_wrongs()
lv.check_slips()
# engine pass AM (1311): the radicand 0.09 of the standard error is read now (l12 quiz 2: 0.1 on 100 unsafe prompts)
lv.claim(abs(0.1 * (1 - 0.1) - 0.09) < 1e-12 and abs(math.sqrt(0.1 * (1 - 0.1) / 100) - 0.03) < 1e-12, 'l12-helpful-and-harmless quiz 2: sqrt(0.09 / 100) = 0.03, with 0.09 = 0.1 x 0.9', covers=[0.09])
lv.report()
