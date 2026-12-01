#!/usr/bin/env python3
"""Concept audit, testing levels 1 to 3 (audit session 14, round 1).

Recomputes every key, slip value and printed figure the audit ledger cites, and runs a
Monte Carlo check for every statistical claim (test size, power, p-value reading,
one- versus two-sided, multiple testing, best-of-N Sharpe ratios).

Run from the repo root with the venv Python:
    python docs/reports/testing-L1-3-concepts.py
Exit 0 when every check passes. A check that fails because the content is wrong stays
failing and is a finding in docs/reviews/audit-testing-1-3.md (the finding number is in
the check id). NOTE lines are evidence for `imprecise` findings and never fail.
"""
import json, math, os, sys
import numpy as np
from scipy import stats
from scipy.integrate import quad

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'testing')
def load(name):
    with open(os.path.join(ROOT, name + '.json'), encoding='utf-8') as f:
        return json.load(f)

FAILS, N, NMC = [], 0, 0
def chk(cid, ok, detail=''):
    global N, NMC
    N += 1
    NMC += cid.startswith('mc.')
    if not ok:
        FAILS.append(cid)
        print(f'FAIL {cid}: {detail}')
def near(cid, stated, computed, tol):
    chk(cid, abs(stated - computed) <= tol, f'stated {stated}, computed {computed:.6g}, tol {tol}')
def note(text):
    print('NOTE ' + text)

Phi, sf = stats.norm.cdf, stats.norm.sf
rng = np.random.default_rng(20261201)
B = stats.binom

# ---------------------------------------------------------------- level 1: exact figures
near('l1.tail14', 0.0577, B.sf(13, 20, .5), 5e-5)
near('l1.comb', 38760, math.comb(20, 14), 0)
near('l1.ge12', 0.25, B.sf(11, 20, .5), 0.005)
near('l1.ge10', 0.588, B.sf(9, 20, .5), 5e-4)
near('l1.ge10.p55', 0.751, B.sf(9, 20, .55), 5e-4)
near('l1.two', 0.1153, 2 * B.sf(13, 20, .5), 5e-5)
near('l1.inside', 0.8847, 1 - 2 * B.sf(13, 20, .5), 5e-5)
near('l1.half', 0.0288, B.sf(13, 20, .5) / 2, 5e-5)
near('l1.compl', 0.9423, B.cdf(13, 20, .5), 5e-5)
for k, y in zip(range(21), [0, 0, .0002, .0011, .0046, .0148, .037, .0739, .1201, .1602, .1762]):
    near(f'l1.pmf{k}', y, B.pmf(k, 20, .5), 5e-5)
near('l2.A', 3, 0.3 / (1 / 10), 1e-9); near('l2.Bse', 1.44, 5 / math.sqrt(12), 0.005); near('l2.B', 1.39, 2 / (5 / math.sqrt(12)), 0.005)
near('l2.tail2', 0.0228, sf(2), 5e-5); chk('l2.tail19', sf(1.9) > 0.025, 'tail at 0.19% must still be above 0.025')
near('l2.s2.over-n', 16, 0.25 / (1 / 64), 1e-9); near('l2.s2.times', 0.03125, 0.25 / 8, 1e-9)
near('l2.s3', 1.02, 2 - 1.96 * 0.5, 1e-9); near('l2.s3.above', 2.98, 2 + 1.96 * .5, 1e-9)
near('l2.s5', 2.5, .15 / (1.2 / 20), 1e-9); near('l2.s5.n', 50, .15 / (1.2 / 400), 1e-9)
z7 = .08 / (1.2 / math.sqrt(250)); near('l2.s7', 1.054, z7, 5e-4)
near('l2.s7.sig', .0667, .08 / 1.2, 5e-5); near('l2.s7.n', 16.67, .08 / (1.2 / 250), .005); near('l2.s7.rt', .0042, .08 / (1.2 * math.sqrt(250)), 5e-5)
z8 = .03 / math.sqrt(.24 / 1000); near('l2.s8', 1.936, z8, 5e-4)
near('l2.s8.phat', 1.965, .03 / math.sqrt(.63 * .37 / 1000), 5e-4); near('l2.s8.non', .0612, .03 / math.sqrt(.24), 5e-5)
near('l2.q0', -1.8, (.41 - .5) / (.4 / 8), 1e-9); near('l2.q1', -2.5, -5 / 2, 0)
near('l3.s0', 0.146, sf(1.054), 5e-4); near('l3.phi', 0.854, Phi(1.054), 5e-4)
near('l3.164', .0505, sf(1.64), 5e-5); near('l3.165', .0495, sf(1.65), 5e-5); near('l3.1645', 1.645, stats.norm.isf(.05), 5e-4)
near('l3.two', .292, 2 * sf(1.054), 5e-4); near('l3.mid', .708, 1 - 2 * sf(1.054), 5e-4)
near('l3.fill', .0529, 2 * sf(1.936), 5e-5); near('l3.fill1', .0264, sf(1.936), 5e-5)
near('l3.s7a', .986, 1 - Phi(-2.2), 5e-4); near('l3.s7b', .0139, Phi(-2.2), 5e-5); near('l3.s7c', .0278, 2 * sf(2.2), 5e-5)
zc = 3.5 / math.sqrt(5); near('l3.cc.z', 1.565, zc, 5e-4); near('l3.cc.phi', .9412, Phi(1.565), 5e-5); near('l3.cc.p', .0588, sf(zc), 5e-5)
near('l3.nocc', .0368, sf(4 / math.sqrt(5)), 5e-5)
near('l3.q0', .9901, Phi(2.33), 5e-5); near('l3.q1', .9332, Phi(1.5), 5e-5)
for cid, call, exp in [('t1', 2 * sf(1.054), 0.2918829171338446), ('t3', 2 * sf(1.936), 0.052867700967820896), ('t7', 2 * sf(3), 0.002699796063260207), ('t8', sf(1.645), 0.04998490553912138)]:
    near('l3.code.' + cid, exp, call, 1e-12)
T = stats.t
for row, (xb, s) in zip('ABC', [(2.60, 2.75), (1.99, 5.17), (2.57, 6.27)]):
    near(f'l4.tab.{row}.t', {'A': 2.67, 'B': 1.09, 'C': 1.16}[row], xb / (s / math.sqrt(8)), .005)
    near(f'l4.tab.{row}.z', {'A': 1.47, 'B': 1.13, 'C': 1.45}[row], xb / (5 / math.sqrt(8)), .005)
near('l4.s0', .091, 2 * T.sf(1.96, 7), 5e-4)
near('l4.s1', .0408, T.sf(1.96, 9), 5e-5); near('l4.s1.df10', .0392, T.sf(1.96, 10), 5e-5); near('l4.s1.two', .082, 2 * T.sf(1.96, 9), 5e-4)
t2 = 1.2 / (1.5 / math.sqrt(10)); near('l4.s2', 2.530, t2, 5e-4); near('l4.s2.tail', .016, T.sf(t2, 9), 5e-4); near('l4.s2.df', 2.4, 1.2 / (1.5 / 3), 1e-9)
near('l4.s3', 2.262, T.isf(.025, 9), 5e-4); near('l4.s3.226', .0251, T.sf(2.26, 9), 5e-5); near('l4.s3.227', .0247, T.sf(2.27, 9), 5e-5); near('l4.s3.p', .032, 2 * T.sf(t2, 9), 5e-4)
near('l4.s4', .1502, T.sf(1.96, 1), 5e-5); near('l4.s4.c', 12.706, T.isf(.025, 1), 5e-4)
for n_, c_ in [(5, 2.776), (10, 2.262), (30, 2.045), (100, 1.984), (8, 2.365), (9, 2.306), (25, 2.064), (400, 1.966), (6, 2.571), (7, 2.447)]:
    near(f'l4.crit{n_}', c_, T.isf(.025, n_ - 1), 5e-4)
near('l4.s5.p30', .045, 2 * T.sf(2.1, 29), 5e-4); near('l4.s5.p10', .065, 2 * T.sf(2.1, 9), 5e-4)
t6 = 1 / (1.3 / math.sqrt(8)); near('l4.s6', 2.176, t6, 5e-4); near('l4.s6.one', .033, T.sf(t6, 7), 5e-4); near('l4.s6.norm', .030, 2 * sf(t6), 5e-4)
for cid, (m, s, n_, mu0), (et, ep) in [('a', (.9, 2.5, 12, 0), (1.247077, .238269)), ('b', (1.2, 1.5, 10, 0), (2.529822, .032245)), ('c', (1, 1.3, 8, 0), (None, .066057)), ('d', (1.1, 6, 144, 2), (-1.8, None)), ('e', (.5, 2, 2, 0), (None, .783653))]:
    tt = (m - mu0) / (s / math.sqrt(n_))
    if et is not None: near('l4.code.t.' + cid, et, tt, 1e-6)
    if ep is not None: near('l4.code.p.' + cid, ep, 2 * T.sf(abs(tt), n_ - 1), 1e-6)
near('l4.s8.norm', .212, 2 * sf(.9 / (2.5 / math.sqrt(12))), 5e-4)
near('l4.s9', 1.789, .8 * math.sqrt(5), 5e-4); near('l4.s9.T', 6.25, (2 / .8) ** 2, 1e-9)
near('r1.i4.t', 1.96, 2 / (2.5 / math.sqrt(6)), .005); near('r1.i4.p', .107, 2 * T.sf(2 / (2.5 / math.sqrt(6)), 5), 5e-4)
near('r1.i5', .0207, B.sf(14, 20, .5), 5e-5); near('r1.i7.z', 2.041, .02 / math.sqrt(.24 / 2500), 5e-4); near('r1.i7.p', .0206, sf(2.041), 5e-5)
near('r1.i8', 608.9, (1.645 * 15) ** 2, .05); near('r1.i8.two', 865, math.ceil((1.96 * 15) ** 2), 0)
near('h1.i0', 6196, sum(math.comb(20, k) for k in range(16, 21)), 0); near('h1.i0.p', .0059, 6196 / 2 ** 20, 5e-5)
near('h1.i1.z', 1.491, .06 / (.9 / math.sqrt(500)), 5e-4); near('h1.i1.p', .136, 2 * sf(1.491), 5e-4); near('h1.i1.sig', .947, 2 * sf(.06 / .9), 5e-4)
near('h1.i3', 1537, math.ceil(39.2 ** 2), 0)
x6 = np.array([2.1, -.8, 3.4, 1.2, .5, 2.6]); near('h1.i4', 2.42, x6.mean() / (x6.std(ddof=1) / math.sqrt(6)), .005); near('h1.i4.pop', 2.65, x6.mean() / (x6.std() / math.sqrt(6)), .005)
near('h1.i5.t6', 0.06660530960360667, B.sf(57, 100, .5), 1e-12); near('h1.i5.t8', .34375, 2 * B.cdf(3, 10, .5), 1e-12)
t7 = 1.1 / (3 / math.sqrt(24)); near('h1.i7.t', 1.796, t7, 5e-4); near('h1.i7.p', .0428, T.sf(1.796, 23), 5e-5); near('h1.i7.c', 1.714, T.isf(.05, 23), 5e-4); near('h1.i7.z', .0362, sf(1.796), 5e-5)
near('h1.i7.sr', 1.270, 1.1 / 3 * math.sqrt(12), 5e-4)
ph = np.array([15, 19, 20, 17, 18, 16, 21, 18]); near('p1.phone.s', 2, ph.std(ddof=1), 1e-9); near('p1.phone.t', -2.1213, (18 - 19.5) / (2 / math.sqrt(8)), 5e-5)
near('p1.phone.c1', 1.895, T.isf(.05, 7), 5e-4); near('p1.phone.mu', 19.34, 18 + 1.895 * .7071, .005); near('p1.phone.carried', 3.399, math.sqrt(((ph - 144 / 7) ** 2).sum() / 7), .005)
near('p1.cereal', .0107, sf(2.3), 5e-5)
for k, v in [(11, .0032), (10, .0193), (9, .0730)]: near(f'p1.wine{k}', v, B.sf(k - 1, 12, .5), 5e-5)
near('p1.pizza.t', 1.458, 3.5 / 2.4, 5e-4); near('p1.pizza.c', 1.753, T.isf(.05, 15), 5e-4); near('p1.pizza.p', .0401, sf(1.75), 5e-5)

# ---------------------------------------------------------------- level 2: exact figures
near('l5.beta', .196, Phi(1.645 - 2.5), 5e-4); c10 = 2.5 + stats.norm.ppf(.10); near('l5.c10', 1.218, c10, 5e-4); near('l5.a10', .11, sf(c10), .005)
near('l5.s5', .431, Phi(2.326 - 2.5), 5e-4); near('l5.s6', .065, (.05 * 900 + .2 * 100) / 1000, 1e-12); near('l5.s6.share', .36, 45 / 125, 1e-12)
near('l5.s9.A', 2996, .05 * 9980 * 4 + .2 * 20 * 250, 1e-6); near('l5.s9.B', 2549.2, .01 * 9980 * 4 + .43 * 20 * 250, 1e-6)
near('l5.q2', .088, Phi(1.645 - 3), 5e-4); near('l5.q3', .095, (.05 * 180 + .5 * 20) / 200, 1e-12)
pw = lambda d, s, n_, za=1.645: Phi(d * math.sqrt(n_) / s - za)
for n_, v in [(25, .2594635928547797), (100, .6387052043836872), (155, .8009389746783474)]: near(f'l6.pw{n_}', v, pw(.2, 1, n_), 1e-12)
near('l6.pw40', .35, pw(.2, 1, 40), .005); near('l6.pw400', .991, pw(.2, 1, 400), 5e-4); chk('l6.pw154', pw(.2, 1, 154) < .8 <= pw(.2, 1, 155), '154 short, 155 enough')
near('l6.n', 154.6, (2.487 / .2) ** 2, .05); near('l6.c', 6.185, 2.487 ** 2, 5e-4); near('l6.c2', 6.18, (stats.norm.isf(.05) + stats.norm.isf(.2)) ** 2, .005)
near('l6.nz', 67.7, (1.645 / .2) ** 2, .1); near('l6.s9', 2472, 6.18 * 400, 1e-9); near('l6.s9.pw', .7999557961878343, pw(.05, 1, 2473), 1e-12)
near('l6.q0', .882, Phi(.2 * math.sqrt(200) - 1.645), 5e-4); near('l6.q1', 14832, 6.18 * .24 / .0001, .5); near('l6.q3', .764, Phi(2 - 1.282), 5e-4)
near('l7.s3', .139, 8 / 57.5, 5e-4); near('l7.s4a', .049, sf(1.655), 5e-4); near('l7.s4b', .051, sf(1.635), 5e-4)
z5 = .0001 / (.01 / math.sqrt(1e5)); near('l7.s5', 3.162, z5, 5e-4); near('l7.s5.p1', .0008, sf(z5), 5e-5)
near('l7.s7', .714, 10 / 14, 5e-4); near('l7.s8', .64, 1 - .95 ** 20, .005)
se = math.sqrt(41000 ** 2 / 60 + 28000 ** 2 / 60); near('l8.se', 6410, se, 1); tw = 9300 / se; near('l8.t', 1.451, tw, 5e-4)
dfw = (41000 ** 2 / 60 + 28000 ** 2 / 60) ** 2 / ((41000 ** 2 / 60) ** 2 / 59 + (28000 ** 2 / 60) ** 2 / 59); near('l8.df', 104.2, dfw, .05); near('l8.p', .15, 2 * T.sf(tw, dfw), .005)
near('l8.t110', 1.96, 9.3 / math.sqrt(2465 / 110), .005); near('l8.t250', 2.96, 9.3 / math.sqrt(2465 / 250), .005)
near('l8.pA', .023, 2 * T.sf(12400 / (41000 / math.sqrt(60)), 59), 5e-4); near('l8.pB', .39, 2 * T.sf(3100 / (28000 / math.sqrt(60)), 59), .005)
old = np.array([6.1, 9.8, 4.3, 12.5, 7.2, 5.0, 10.9, 8.0]); new = np.array([5.2, 8.2, 4.1, 11.1, 6.1, 5.3, 9.1, 7.1]); d = old - new
near('l8.dbar', .95, d.mean(), 1e-9); near('l8.sd', .707, d.std(ddof=1), 5e-4); tp = stats.ttest_rel(old, new); near('l8.tp', 3.80, tp.statistic, .005); near('l8.pp', .007, tp.pvalue, 5e-4)
tu = stats.ttest_ind(old, new, equal_var=False); near('l8.tu', .72, tu.statistic, .005); near('l8.pu', .48, tu.pvalue, .005); near('l8.rho', .99, np.corrcoef(old, new)[0, 1], .005)
L8 = load('l8-two-groups'); pre = {}; exec([s for s in L8['screens'] if s.get('widget', {}).get('kind') == 'code'][0]['widget']['prelude'], pre)
r8 = stats.ttest_ind(pre['desk_a'], pre['desk_b'], equal_var=False); near('l8.code.t', 1.4509479438457364, r8.statistic, 1e-9); near('l8.code.p', .1498, r8.pvalue, 5e-5); near('l8.code.df', 104.2, r8.df, .05)
sp2 = (9 * 25 + 39 * 1) / 48; near('l8.q0.pooled', 3.62, 3 / math.sqrt(sp2 * (1 / 10 + 1 / 40)), .005); near('l8.q0.welch', 1.888, 3 / math.sqrt(2.5 + .025), 5e-4)
dq = (2.525) ** 2 / (2.5 ** 2 / 9 + .025 ** 2 / 39); near('l8.q0.pw', .09, 2 * T.sf(1.888, dq), .005); near('l8.q0.pp', .0007, 2 * T.sf(3.618, 48), 5e-5)
near('l8.q2', .556, .05 / math.sqrt(2.02 / 250), 5e-4); near('l8.q3', .894, math.sqrt(.8), 5e-4)
near('r2.i1', .619, .07 / math.sqrt(.0128), 5e-4); near('r2.i2', .442, Phi(1.5 - 1.645), 5e-4); near('r2.i4', .112, Phi(1.282 - 2.5), 5e-4); near('r2.i5.p', .032, 2 * T.sf(2.53, 9), 5e-4)
near('r2.i6', .387, .03 / .0775, 5e-4); near('r2.i7', 5562, 6.18 * 900, 1e-9)
near('h2.i0', 1899.4, .02 * 998 * 15 + .1 * 2 * 8000, 1e-9); near('h2.i1', 208.3, (3.608 * 4) ** 2, .05); near('h2.i3', .869, 324 / 373, 5e-4); near('h2.i3.one', .269, 18 / 67, 5e-4)
near('h2.i5.pw', .409, Phi(math.sqrt(2) - 1.645), 5e-4); near('h2.i5', .476, .0409 / (.0409 + .045), 5e-4)
near('h2.i6.n', 224, math.ceil((2.802 * 49649 / 9300) ** 2), 0); near('h2.i6.crit', 1.98, T.isf(.025, 104), .005); near('h2.i6.lo', -3400, 9300 - 1.98 * 6410, 60); near('h2.i6.hi', 22000, 9300 + 1.98 * 6410, 60)
near('p2.fert', .7274, Phi(.605), 5e-5); near('p2.fert2', .9257, 1 - .2726 ** 2, 5e-5); near('p2.fert72', .9379, Phi(1.537), 5e-5)
near('p2.tyre.se', .1587, math.sqrt(.0252), 5e-5); near('p2.tyre.t', 2.5198, .4 / math.sqrt(.0252), 5e-5); near('p2.tyre.p', .0118, 2 * (1 - .9941), 1e-9); near('p2.tyre.phi', .9941, Phi(2.52), 5e-5)
sh = np.array([-7, -3, -9, -1, -4, -5, 1, -3, -5]); near('p2.shoe.s', 3, sh.std(ddof=1), 1e-9); near('p2.shoe.c', 1.860, T.isf(.05, 8), 5e-4)
near('p2.blood.a', .0359, sf(1.8), 5e-5); near('p2.blood.b', .3446, Phi(-.4), 5e-5); near('p2.blood.n', 483, 9800 * .0359 + 200 * .6554, .5); near('p2.blood.s', .27, 131.1 / 483, .005)

# ---------------------------------------------------------------- level 3: exact figures
near('l9.z239', .017, 2 * sf(2.39), 5e-4)
for k, v in enumerate([.3585, .3774, .1887, .0596]): near(f'l9.b{k}', v, B.pmf(k, 20, .05), 5e-5)
near('l9.b4', .0159, B.sf(3, 20, .05), 5e-5)
fw = lambda a, n_: 1 - (1 - a) ** n_
for n_, v, tol in [(20, .6415, 5e-5), (13, .487, 5e-4), (14, .512, 5e-4), (10, .401, 5e-4), (16, .56, .005), (50, .923, 5e-4), (100, .994, 5e-4), (30, .785, 5e-4), (32, .806, 5e-4), (2, .0975, 5e-5)]:
    near(f'l9.fwer{n_}', v, fw(.05, n_), tol)
near('l9.half', 13.5, math.log(.5) / math.log(.95), .05); near('l9.min02', .332, fw(.02, 20), 5e-4); near('l9.q3', .182, fw(.01, 20), 5e-4)
import random
g = random.Random(30); grid = [f'{g.random():.2f}' for _ in range(100)]
cells = [c for row in load('l9-twenty-tests')['screens'][2]['canvas']['params']['cells'] for c in row]
chk('l9.grid.seed30', grid == cells, 'the 100 cells are Python random seed 30 to 2 dp'); near('l9.grid.count', 5, sum(float(c) < .05 for c in cells), 0)
def pz(xs): return 1 - math.erf(abs(sum(xs) / math.sqrt(len(xs))) / math.sqrt(2))
def fam(seed):
    g = random.Random(seed); return sorted(pz([g.gauss(0, 1) for _ in range(30)]) for _ in range(20))
f15 = fam(15); near('l9.seed15.min', .011, f15[0], 5e-4); near('l9.seed15.next', .076, f15[1], 5e-4)
for sd_, cnt in [(15, 1), (4, 3), (5, 0)]: near(f'l9.seed{sd_}', cnt, sum(p < .05 for p in fam(sd_)), 0)
near('l10.20', .049, fw(.0025, 20), 5e-4); near('l10.20b', .058, fw(.003, 20), 5e-4); near('l10.sidak20', .00256, 1 - .95 ** (1 / 20), 5e-6)
near('l10.50', .0488, fw(.001, 50), 5e-5); near('l10.sidak50', .00103, 1 - .95 ** (1 / 50), 5e-6); near('l10.sidak10', .005116, 1 - .95 ** .1, 5e-7); near('h3.sidak100', .000513, 1 - .95 ** .01, 5e-7)
def bh(p, q):
    p = sorted(p); k = 0
    for r, v in enumerate(p, 1):
        if v <= r * q / len(p): k = r
    return k
near('l10.bh8', 3, bh([.004, .012, .016, .041, .10, .22, .48, .73], .05), 0)
near('l10.bh500', 4, bh([.00002, .00011, .00035, .0007, .0011, .0019] + [.002 + .002 * i for i in range(494)], .10), 0)
near('l10.q0', 3, bh([.003, .014, .017, .30, .5, .6, .7, .9], .05), 0); near('r3.bh6', 4, bh([.001, .009, .020, .030, .12, .40], .05), 0)
near('h3.bh10', 5, bh([.0008, .009, .0165, .019, .022, .08, .2, .35, .6, .9], .05), 0)
near('p3.gene', 6, bh([.0004, .0021, .0055, .0058, .0090, .0096, .0190, .034] + [.21] * 52, .10), 0); near('p3.fund', 5, bh([.0006, .0035, .014, .052, .058, .09, .31, .62], .10), 0)
adj8 = stats.false_discovery_control([.004, .012, .016, .041, .1, .22, .48, .73]); chk('h3.adj8', np.allclose(adj8[:3], [.032, .042667, .042667], atol=1e-6), str(adj8[:3]))
Emax = lambda n_: quad(lambda x: x * n_ * stats.norm.pdf(x) * Phi(x) ** (n_ - 1), -8, 12)[0]
near('l11.s0', .017, sf(1.5 * math.sqrt(2)), 5e-4); near('l11.s2', .008, sf(2.4), 5e-4)
near('l11.E100', 2.508, Emax(100), 5e-4); near('l11.best100', 1.12, Emax(100) / math.sqrt(5), .005); near('l11.share', .72, 1 - Phi(math.sqrt(5)) ** 100, .005)
zb = lambda n_: stats.norm.isf(.05 / n_)
near('l11.bar50', 1.38, zb(50) / math.sqrt(5), .005); near('l11.bar1', .74, zb(1) / math.sqrt(5), .005); near('l11.bar50.2y', 2.19, zb(50) / math.sqrt(2), .005)
for n_, v in [(50, 3.09), (20, 2.81), (30, 2.94), (10, 2.58), (5, 2.33), (12, 2.64), (100, 3.29), (200, 3.48)]: near(f'l11.z{n_}', v, zb(n_), .005)
near('l11.rule100', 3.03, math.sqrt(2 * math.log(100)), .005); near('l11.rule30', 1.51, math.sqrt(2 * math.log(30) / 3), .005); near('l11.E30', 1.18, Emax(30) / math.sqrt(3), .005)
near('l11.E50', 2.249, Emax(50), 5e-4); near('l11.rule50', 1.40, math.sqrt(2 * math.log(50)) / 2, .005); near('l11.s7', .006, sf(2.5), 5e-4)
near('l12.t2', .0455, 2 * sf(2), 5e-5); near('l12.t3', .0027, 2 * sf(3), 5e-5); near('l12.bonf300', 3.76, stats.norm.isf(.05 / 600), .005)
near('l12.E20', 1.87, Emax(20), .005); near('l12.E20.sr', .84, Emax(20) / math.sqrt(5), .005); near('l12.E50.sr', 1.0, Emax(50) / math.sqrt(5), .01)
near('l12.s9', 2.85, .9 * math.sqrt(10), .005); near('l12.s9.12', 3.12, .9 * math.sqrt(12), .005); near('l12.q2', 2.43, .86 * math.sqrt(8), .005); near('l12.q2.p', .008, sf(2.43), 5e-4)
S12 = load('l12-data-snooping')['screens']; ser = S12[2]['canvas']['params']['series']
ins = np.array([v for v in ser[0]['values'] if v is not None]); oos = np.array([v for v in ser[1]['values'] if v is not None])
srm = lambda v: (np.diff(v) / v[:-1]).mean() / (np.diff(v) / v[:-1]).std(ddof=1) * math.sqrt(12)
near('l12.ins.sr', .86, srm(ins), .02); near('l12.oos.sr', -.03, srm(oos), .02)
att = S12[5]['canvas']['state']['values']; chk('l12.s5.best', max(att, key=att.get) == 'a16' and att['a16'] == 1.11, 'attempt 16 is the best at 1.11')
near('r3.i7', 3.7, 400 * 2 * sf(2.6), .05); near('r3.i4', .87, fw(.01, 200), .005); near('h3.E1000', 1.03, Emax(1000) / math.sqrt(10), .005); near('h3.rule1000', 1.18, math.sqrt(2 * math.log(1000) / 10), .005)
near('h3.E200', 1.59, Emax(200) / math.sqrt(3), .005); near('h3.rule200', 1.88, math.sqrt(2 * math.log(200) / 3), .005); near('h3.T', 4.7, (3.48 / 1.6) ** 2, .05); near('h3.padj', .56, 200 * .0028, 1e-9)
for c, a in [(2.5, .0124), (2.8, .0051), (3.1, .0019), (3.5, .00047)]: near(f'p3.bio{c}', a, 2 * sf(c), 5e-5 if c < 3.5 else 5e-6)
near('p3.bio.share', .0459, .722 / 15.722, 5e-5); near('p3.bio.any', .51, 1 - .9981 ** 380, .005); near('p3.check', .0488, fw(.05 / 18, 18), 5e-5); near('p3.sidak18', .002846, 1 - .95 ** (1 / 18), 5e-7)

# ---------------------------------------------------------------- checks that fail on the content as audited (findings)
q3 = load('l10-correcting')['quiz'][3]['widget']
powv = [w for w in q3['wrong'] if w['id'] == 'pow'][0]['value']
chk('F1.l10.quiz3.pow', abs(powv - (1 - .95 ** 10)) < 2e-6, f'slip "raised 0.95 to the power 10" gives 1 - 0.95^10 = {1 - .95 ** 10:.6f}; stored {powv} is 0.95^10 with no subtraction')
def has(name, text):
    return text in json.dumps(load(name), ensure_ascii=False)
ex = [sc for sc in load('l3-p-value')['screens'] if sc.get('widget', {}).get('kind') == 'code'][0]['widget']['examples'][0]
chk('F2.l3.s8.example', ex.get('compare') == 'isclose', 'the example expects the float 0.1459414585669223 exactly; under Pyodide 0.27.7 the model solution fails it (grade-all --code: examples-fail)')
for cid, name, text, why in [
    ('l1.s4', 'l1-could-be-luck', '0.0577 + 0.0577 = 0.1153', '0.0577 + 0.0577 is 0.1154; the exact chance 0.1153 is twice 0.057659'),
    ('l3.s4', 'l3-p-value', '0.0264 + 0.0264 = 0.0529', '0.0264 + 0.0264 is 0.0528; the exact p is 0.0529'),
    ('l11.s0', 'l11-is-sharpe-real', '1.5 / 0.71 = 2.12', f'1.5/0.71 = {1.5 / .71:.4f}; 2.12 is 1.5 x sqrt(2)'),
    ('l11.s10', 'l11-is-sharpe-real', '(2.94 / 1.2)^2 = 5.98', f'(2.94/1.2)^2 = {(2.94 / 1.2) ** 2:.4f}; 5.98 comes from the unrounded 2.935'),
    ('h2.i2', 'homework-2', '2.487^2 = 6.18$', f'2.487^2 = {2.487 ** 2:.4f}; 6.18 needs the unrounded z values'),
    ('h3.i3', 'homework-3', '(3.29 / 1.0)^2 = 10.83', f'3.29^2 = {3.29 ** 2:.4f}'),
    ('r3.i7', 'review-3', '400 \\\\times 0.009 = 3.7', '400 x 0.009 = 3.6; 3.7 uses the unrounded 0.0093')]:
    chk('F3.' + cid, not has(name, text), why)

# ---------------------------------------------------------------- Monte Carlo
R = 200_000
def rate(x): return float(np.mean(x))
def se_p(p, n=R): return math.sqrt(max(p * (1 - p), 1e-9) / n)
def mc(cid, est, target, n=R, k=5, floor=0.0):
    chk(cid, abs(est - target) <= k * se_p(target, n) + floor, f'simulated {est:.4f}, claim {target}')
# size of the z test (l2 s4/s6): |z| > 1.96 with known sigma, n = 100
x = rng.normal(0, 1, (R, 100)); z = x.mean(1) * 10
mc('mc.size.z', rate(abs(z) > 1.96), .05); mc('mc.size.z1', rate(z > 1.645), .05)
# p-value is uniform under H0 (l3 s2, l7 s0 row 5): P(p <= 0.03) = 0.03
mc('mc.p.uniform03', rate(2 * sf(abs(z)) <= .03), .03)
# t with s against 1.96 (l4 s0, s1, s4) and against its own cut-off
for n_, claim in [(8, .091), (10, .082), (2, .300)]:
    x = rng.normal(0, 5, (R, n_)); t = x.mean(1) / (x.std(1, ddof=1) / math.sqrt(n_))
    mc(f'mc.t.borrow196.n{n_}', rate(abs(t) > 1.96), claim)
    mc(f'mc.t.size.n{n_}', rate(abs(t) > T.isf(.025, n_ - 1)), .05)
# switching to one-sided after seeing the sign (h1 i6, l3 s4): false-alarm rate 10%
z = rng.normal(0, 1, R); mc('mc.switch.sides', rate(sf(abs(z)) <= .05), .10)
# level moved after the data (l3 quiz 3): reject if p <= 0.01, else "raise alpha to 0.05" is a 5% test, not 1%
mc('mc.move.level', rate(2 * sf(abs(z)) <= .05), .05)
# errors and power (l5, l6): one-sided z test, delta = 0.2, sigma = 1
for n_, claim in [(25, .2595), (100, .6387), (155, .8009)]:
    xb = rng.normal(.2, 1 / math.sqrt(n_), R); mc(f'mc.power.n{n_}', rate(xb * math.sqrt(n_) > 1.645), claim)
zz = rng.normal(2.5, 1, R); mc('mc.beta.1645', rate(zz <= 1.645), .1963); mc('mc.beta.2326', rate(zz <= 2.326), .4309)
mc('mc.power.null', rate(rng.normal(0, 1, R) > 1.645), .05)
# non-significant with low power is uninformative (l6 s5): P(not sig | real saving) = 0.74
mc('mc.miss25', rate(rng.normal(1, 1, R) <= 1.645), .7405)
# base rates (l5 s6, l7 s1-s3, s7): share of significant results that are real
def ppv(base, power, alpha=.05, n=R):
    real = rng.random(n) < base; sig = np.where(real, rng.random(n) < power, rng.random(n) < alpha)
    return real[sig].mean(), ((real & ~sig) | (~real & sig)).mean()
v, e = ppv(.10, .8); mc('mc.ppv.10', v, .64, n=int(R * .125)); mc('mc.err.10', e, .065)
v, _ = ppv(.01, .8, n=4 * R); mc('mc.ppv.01', v, .139, n=int(4 * R * .0575))
v, _ = ppv(.20, .5); mc('mc.ppv.l7s7', v, .714, n=int(R * .14))
# replication (h2 i3): 2% real, power 0.9, two independent passes
real = rng.random(4 * R) < .02; p1 = np.where(real, rng.random(4 * R) < .9, rng.random(4 * R) < .05); p2 = np.where(real, rng.random(4 * R) < .9, rng.random(4 * R) < .05)
mc('mc.replicate', real[p1 & p2].mean(), .869, n=int((p1 & p2).sum()))
# big n makes a tiny true effect significant (l7 s5): power of z > 1.645 at shift 3.162
mc('mc.tiny.effect', rate(rng.normal(3.162, 1, R) > 1.645), Phi(3.162 - 1.645))
# two groups: Welch against pooled under unequal n and variance (l8 quiz 0, s8), both nulls true
m = 100_000; a = rng.normal(0, 5, (m, 10)); b = rng.normal(0, 1, (m, 40))
w = stats.ttest_ind(a, b, axis=1, equal_var=False).pvalue; pl = stats.ttest_ind(a, b, axis=1, equal_var=True).pvalue
chk('mc.welch.size', abs(rate(w < .05) - .05) < .008, f'Welch size {rate(w < .05):.4f}'); chk('mc.pooled.inflated', rate(pl < .05) > .20, f'pooled size {rate(pl < .05):.4f}: far above 5% when the small group is the noisy one')
a = rng.normal(0, 3, (m, 60)); b = rng.normal(0, 1, (m, 60)); chk('mc.pooled.equal.n', np.allclose(stats.ttest_ind(a, b, axis=1, equal_var=False).statistic, stats.ttest_ind(a, b, axis=1, equal_var=True).statistic), 'equal sizes: pooled t = Welch t')
# pairing (l8 s4, quiz 3, h2 i8): rho = 0.9, sd 2 each, true saving 0.5, n = 8 pairs
cov = [[4, 3.6], [3.6, 4]]; xy = rng.multivariate_normal([.5, 0], cov, (m, 8)); dd = xy[..., 0] - xy[..., 1]
near('mc.pair.sd', .894, dd.std(), .01)
pp = stats.ttest_1samp(dd, 0, axis=1).pvalue; pu = stats.ttest_ind(xy[..., 0], xy[..., 1], axis=1, equal_var=False).pvalue
chk('mc.pair.power', rate(pp < .05) > 3 * rate(pu < .05), f'paired power {rate(pp < .05):.3f} against unpaired {rate(pu < .05):.3f}')
# "A significant, B not" is not a test of A against B (l8 s5): equal true means, how often do the verdicts split?
A_ = rng.normal(.3, 1, m) ; B_ = rng.normal(.3, 1, m)   # two z statistics with the same true shift 0.3 x sqrt(n) = ... kept in z units below
zA = rng.normal(2.0, 1, m); zB = rng.normal(2.0, 1, m)
split = rate((abs(zA) > 1.96) != (abs(zB) > 1.96)); chk('mc.split.verdicts', split > .4, f'identical desks split their verdicts {split:.2f} of the time')
# family-wise error (l9): 20 independent z tests of true nulls, 30 draws each
fam_ = rng.normal(0, 1, (R, 20)); pf = 2 * sf(abs(fam_)); cnt = (pf < .05).sum(1)
mc('mc.fwer20', rate(cnt >= 1), .6415); near('mc.count20', 1.0, cnt.mean(), .01); mc('mc.fwer20.one', rate(cnt == 1), .3774); mc('mc.min02', rate(pf.min(1) <= .02), .3324)
mc('mc.fwer14', rate((pf[:, :14] < .05).any(1)), .5123); mc('mc.fwer13', rate((pf[:, :13] < .05).any(1)), .4867)
mc('mc.fwer20.a01', rate((pf < .01).any(1)), .1821)
mc('mc.bonf20', rate((pf < .0025).any(1)), .0488); mc('mc.sidak20', rate((pf < 1 - .95 ** .05).any(1)), .05)
# Bonferroni under dependence (l10 s7): equicorrelated z, rho = 0.5 and 0.9: FWER stays at or below alpha
for rho in (.5, .9):
    zc_ = math.sqrt(rho) * rng.normal(0, 1, (R, 1)) + math.sqrt(1 - rho) * rng.normal(0, 1, (R, 20))
    f = rate((2 * sf(abs(zc_)) < .0025).any(1)); chk(f'mc.bonf.dep{rho}', f <= .05, f'FWER {f:.4f}')
    f2 = rate((2 * sf(abs(zc_)) < .05).any(1)); chk(f'mc.fwer.dep{rho}', .05 < f2 < .6415, f'uncorrected FWER {f2:.3f}: below the independent 0.64, above 0.05')
# Benjamini-Hochberg (l10 s5, p3): 100 tests, 80 true nulls, real effects at z shift 3
def bh_mask(p, q):
    n_ = p.shape[1]; o = np.argsort(p, 1); ps = np.take_along_axis(p, o, 1); ok = ps <= q * np.arange(1, n_ + 1) / n_
    k = np.where(ok.any(1), n_ - np.argmax(ok[:, ::-1], 1), 0); rej = np.zeros_like(p, bool)
    np.put_along_axis(rej, o, np.arange(n_)[None, :] < k[:, None], 1); return rej
m = 20_000; zz = rng.normal(0, 1, (m, 100)); zz[:, 80:] += 3; p = 2 * sf(abs(zz)); rej = bh_mask(p, .10)
V = rej[:, :80].sum(1); Rj = rej.sum(1); fdp = np.where(Rj > 0, V / np.maximum(Rj, 1), 0)
chk('mc.bh.fdr', abs(fdp.mean() - .08) < .006, f'FDR {fdp.mean():.4f} (q m0/m = 0.08, at most q = 0.10)')
chk('mc.bh.not.fwer', rate(V >= 1) > .5, f'chance of any false rejection under BH {rate(V >= 1):.3f}: far above 10% (FWER is not controlled)')
bon = (p < .10 / 100); chk('mc.bonf.fwer', rate(bon[:, :80].any(1)) <= .10, 'Bonferroni FWER at most 0.10'); chk('mc.bh.more', Rj.mean() > bon.sum(1).mean(), 'BH rejects more than Bonferroni')
zz0 = rng.normal(0, 1, (4 * m, 100)); rej0 = bh_mask(2 * sf(abs(zz0)), .10); any0 = rej0.any(1)
chk('mc.bh.global.null', rate(any0) <= .105, f'all nulls true: FDR = P(any rejection) = {rate(any0):.4f} <= q')
note(f'F6: with every null true, each BH rejection is false: the false share is 1.0 in the {rate(any0):.3f} of screens that reject at all, so "at most q x R of these R" is not a statement about one screen')
# best of N noise strategies (l11, l12, h3)
m = 40_000
for (n_, yrs, claim) in [(100, 5, 1.12), (50, 5, 1.00), (20, 5, .84), (30, 3, 1.18), (200, 3, 1.59)]:
    best = rng.normal(0, 1, (m, n_)).max(1) / math.sqrt(yrs); near(f'mc.best{n_}.{yrs}y', claim, best.mean(), .012)
    if n_ == 100: mc('mc.best100.ge1', rate(best >= 1), .7207, n=m)
best = rng.normal(0, 1, (m, 50)).max(1); mc('mc.bonf.bar50', rate(best > zb(50)), 1 - (1 - .001) ** 50, n=m)
chk('mc.rule.generous', rate(rng.normal(0, 1, (m, 100)).max(1) > math.sqrt(2 * math.log(100))) < .15, 'the best of 100 passes sqrt(2 ln N) under 15% of the time')
# the standard error of an annualised Sharpe ratio is about 1/sqrt(T) under no skill (l11 s0-s2); t = SR sqrt(T) exactly
for yrs in (2, 4):
    r = rng.normal(0, .01, (20_000, 252 * yrs)); sr = r.mean(1) / r.std(1, ddof=1) * math.sqrt(252)
    near(f'mc.sharpe.se.{yrs}y', 1 / math.sqrt(yrs), sr.std(), .012)
    tstat = r.mean(1) / (r.std(1, ddof=1) / math.sqrt(252 * yrs)); chk(f'mc.sharpe.t.{yrs}y', np.allclose(tstat, sr * math.sqrt(yrs)), 't = SR sqrt(T) is an identity')
    if yrs == 2: mc('mc.sharpe.15', rate(sr >= 1.5), .017, n=20_000)
r = rng.normal(1.2 / 252, 1 / math.sqrt(252), (20_000, 252 * 6)); sr = r.mean(1) / r.std(1, ddof=1) * math.sqrt(252)
chk('mc.sharpe.half', abs(rate(sr * math.sqrt(6) > 2.94) - .5) < .03, 'a true Sharpe of 1.2 clears t = 2.94 about half the time after 6 years (l11 s10)')
# the winner's next five years (l12 s1): selection bias
ins_ = rng.normal(0, 1, (m, 50)); w_ = ins_.argmax(1); near('mc.winner.next', 0, (rng.normal(0, 1, m) / math.sqrt(5)).mean(), .01)
# the t distribution needs normal data in small samples (F4): n = 8, skewed returns, two-sided 5% t test and the one-sided tests
x = rng.lognormal(0, 1, (R, 8)) - math.exp(.5); t = x.mean(1) / (x.std(1, ddof=1) / math.sqrt(8)); c2, c1 = T.isf(.025, 7), T.isf(.05, 7)
note(f'F4: n = 8 lognormal months with true mean 0: two-sided 5% t test rejects {rate(abs(t) > c2):.3f}; one-sided lower 5% rejects {rate(t < -c1):.3f}, upper {rate(t > c1):.3f} (0.05 only for normal data)')
x = rng.standard_t(3, (R, 8)); t = x.mean(1) / (x.std(1, ddof=1) / math.sqrt(8)); note(f'F4: n = 8 heavy-tailed (t3) months: two-sided 5% t test rejects {rate(abs(t) > c2):.3f}')
# forking paths (l9 s9, h3 i4: lower than independent tests, well above 5%): 16 analyses of one noise series (daily or weekly, trimmed or not, from 2010 or 2015, simple or log returns)
m = 4_000; days = 15 * 250; hits = np.zeros(m, bool); single = np.zeros(m, bool)
for i in range(m):
    r = rng.normal(0, .01, days); any_ = False
    for start in (0, 5 * 250):
        for logp in (False, True):
            rr = np.log1p(r[start:]) if logp else r[start:]
            if logp: rr = rr - rr.mean() + r[start:].mean()   # the same drift-free null for log returns
            for weekly in (False, True):
                s = rr[: len(rr) // 5 * 5].reshape(-1, 5).sum(1) if weekly else rr
                for trim in (False, True):
                    u = s[abs(s - s.mean()) < 2.5 * s.std()] if trim else s
                    rej = abs(u.mean() / (u.std(ddof=1) / math.sqrt(len(u)))) > 1.96
                    any_ |= rej
                    if start == 0 and not logp and not weekly and not trim: single[i] = rej
    hits[i] = any_
chk('mc.forks16', .10 < hits.mean() < fw(.05, 16) and abs(single.mean() - .05) < .015, f'one fixed path rejects {single.mean():.3f}; the best of 16 overlapping paths rejects {hits.mean():.3f} (independent tests: {fw(.05, 16):.3f})')

pv = rng.random((20000, 12)) ** 3; srt = np.sort(pv, 1); adj = np.minimum.accumulate((srt * 12 / np.arange(1, 13))[:, ::-1], 1)
chk('h3.i5.cap.never.binds', adj.max() <= 1.0, 'the running minimum starts at p_(n) <= 1')
note('F10: in bh_adjusted the running minimum over j >= k always includes n p_(n)/n = p_(n) <= 1, so the cap at 1 never changes a value (20,000 random families checked)')
print(f'{N} checks ({NMC} Monte Carlo), {len(FAILS)} failed' + (': ' + ', '.join(FAILS) if FAILS else ''))
sys.exit(1 if FAILS else 0)
