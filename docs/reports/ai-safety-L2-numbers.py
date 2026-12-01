"""Recompute every number stated in ai-safety level 2 (Capability evaluations and scaling policies) and check it at its JSON path.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only ai-safety-L2
(SciPy and statsmodels; strict coverage; under 30 s; exits 0 when every check passes).

Two routes each. Route A is app/content/data/ai/as_ops_l2.py (pure Python: math.comb, statistics.NormalDist, binomial bisection
for Clopper-Pearson). Route B is written here with other tools: Chen et al.'s product form and a Monte Carlo draw of k from n for
pass@k, SciPy's Beta quantiles and binomial tail for the zero-success and Clopper-Pearson bounds, statsmodels' proportion_confint
for Wilson and Clopper-Pearson, SciPy's norm.ppf for z. Code widgets: the model solution passes every hidden test, the starter
fails, every recorded mutant first fails its named test, and every expected value is reproduced by the module.
"""
import json
import math
import os
import random
import re
import sys

import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportion_confint

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402

sys.path.insert(0, DATA)
import as_ops_l2 as A  # noqa: E402

lv = Level('ai-safety', 2, coverage='strict')
Z95 = float(stats.norm.ppf(0.95))
Z975 = float(stats.norm.ppf(0.975))


def F(fid):
    return lv._file(fid)[1]


def node(fid, path):
    doc = F(fid)
    for k in re.findall(r'[^.\[\]]+', path):
        doc = doc[int(k)] if k.isdigit() else doc[k]
    return doc


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


def key(fid, path, value):
    w = node(fid, path)
    t = w['tol'].get('abs', 0)
    lv.claim(abs(w['answer'] - value) <= t + 1e-12, f'{fid} {path}: key {w["answer"]} holds {value:.6g} (tol {t})', covers=[value])


def slip(fid, path, wid, value):
    w = node(fid, path)
    e = [x for x in w['wrong'] if x['id'] == wid][0]
    t = e.get('tol', {}).get('abs', 0)
    lv.claim(abs(e['value'] - value) <= t + 1e-12, f'{fid} {path}: slip {wid} = {e["value"]} from {value:.6g}', covers=[value])


def mc_pass(n, c, k, draws=200000, seed=0):
    """Route C for pass@k: draw k of the n samples without replacement, many times."""
    rng = np.random.default_rng(seed)
    pool = np.array([1] * c + [0] * (n - c))
    hits = 0
    for _ in range(20):
        idx = np.argsort(rng.random((draws // 20, n)), axis=1)[:, :k]
        hits += int(pool[idx].max(1).sum())
    return hits / draws


def zsb_b(n, level=0.95):
    return float(stats.beta.ppf(level, 1, n))


def cp_upper_b(x, n, level):
    return 1.0 if x >= n else float(stats.beta.ppf(level, x + 1, n - x))


# ======================= l5: pass@k =======================
L5 = 'l5'
pk = {}
for k in (1, 2, 5, 10, 17, 18):
    a = A.pass_at_k(20, 3, k)
    pk[k] = two(f'pass@{k} for 3 of 20: comb vs product form', a, A.pass_at_k_product(20, 3, k), 1e-12, covers=[a, round(a, 4), round(a, 5)])
    if k in (5, 10):
        lv.claim(abs(mc_pass(20, 3, k) - a) < 0.005, f'pass@{k}: Monte Carlo draw of {k} of 20 within 0.005')
nv = {k: A.pass_at_k_naive(20, 3, k) for k in (1, 2, 5, 10, 17, 18)}
lv._cover(*nv.values(), *[round(v, 4) for v in nv.values()], *[round(v, 5) for v in nv.values()])
lv.claim(all(nv[k] < pk[k] for k in (2, 5, 10, 17, 18)), 'plug-in below unbiased for k > 1')
lv.claim(math.comb(17, 5) == 6188 and math.comb(20, 5) == 15504 and close(6188 / 15504, 1 - pk[5], 1e-12), 'C(17,5) = 6188, C(20,5) = 15504', covers=[6188, 15504, 6188 / 15504, 0.399, 0.39912])
lv.claim(close(1 - pk[5], 13 / 18 * 14 / 19 * 15 / 20, 1e-12), 'product 13/18 x 14/19 x 15/20', covers=[0.0916])
key(L5, 'screens.1.widget', pk[10])
slip(L5, 'screens.1.widget', 'naive', nv[10])
slip(L5, 'screens.1.widget', 'five', pk[5])
vals = node(L5, 'screens.1.canvas.state.values')
lv.claim(all(abs(vals['u']['k%d' % k] - round(pk[k], 4)) < 1e-12 and abs(vals['p']['k%d' % k] - round(nv[k], 4)) < 1e-12 for k in (1, 2, 5, 10, 17)), 'explore bars: unbiased and plug-in to 4 places')
key(L5, 'screens.2.widget', pk[1])
slip(L5, 'screens.2.widget', 'count', 3)
slip(L5, 'screens.2.widget', 'fail', 1 - pk[1])
lv.claim(close(17 / 20, 0.85), '17/20 = 0.85', covers=[0.85, 0.15])
key(L5, 'screens.3.widget', pk[5])
slip(L5, 'screens.3.widget', 'ratio', 1 - pk[5])
slip(L5, 'screens.3.widget', 'naive', nv[5])
mA = [[1] * 3 + [0] * 17] * 4
mB = [[1] * 14 + [0] * 6] + [[0] * 20] * 3
b1, b10 = A.mean_pass_at_k(mB, 1), A.mean_pass_at_k(mB, 10)
two('model B pass@1: mean of task rates vs 14/80', b1, 14 / 80, covers=[0.175, 14 / 80])
two('model B pass@10: per task vs (1 + 0 + 0 + 0)/4', b10, 0.25)
two('model A pass@10', A.mean_pass_at_k(mA, 10), pk[10])
key(L5, 'screens.5.widget', b10)
slip(L5, 'screens.5.widget', 'one', 1)
slip(L5, 'screens.5.widget', 'pool', A.pass_at_k(80, 14, 10))
key(L5, 'screens.6.widget', pk[10])
slip(L5, 'screens.6.widget', 'naive', nv[10])
slip(L5, 'screens.6.widget', 'comp', 1 - pk[10])
lv.claim(math.comb(17, 10) == 19448 and math.comb(20, 10) == 184756 and abs(pk[10] - nv[10] - 0.0916) < 0.0001, 'C(17,10), C(20,10); gap 0.0916 (about 0.09)', covers=[19448, 184756, 0.1053, 0.09])
# audit fix pass, Finding 3: bias is an expectation over samples. Exact over Binomial(20, 0.15), by Fractions and by SciPy's pmf;
# the unbiased estimator averages the true pass@k and the plug-in averages about 0.08 under it at k = 10. Never above, on every count and k.
from fractions import Fraction as _Fr  # noqa: E402
_p = _Fr(3, 20)
_pmf = [math.comb(20, c) * _p ** c * (1 - _p) ** (20 - c) for c in range(21)]
_pl10 = sum(_pmf[c] * (1 - (1 - _Fr(c, 20)) ** 10) for c in range(21))
_ub10 = sum(_pmf[c] * (1 - _Fr(math.comb(20 - c, 10), math.comb(20, 10))) for c in range(21))
_true10 = 1 - (1 - _p) ** 10
_pm_b = stats.binom.pmf(np.arange(21), 20, 0.15)
_bias10 = two('l5 screens[6]: plug-in pass@10 bias at p = 0.15, Fractions vs SciPy pmf', float(_pl10 - _true10),
              float(np.array([A.pass_at_k_naive(20, c, 10) for c in range(21)]) @ _pm_b) - (1 - 0.85 ** 10), 1e-9, covers=[])
lv.claim(_ub10 == _true10 and round(-_bias10, 2) == 0.08 and close(float(_true10), nv[10], 1e-12), f'l5 screens[6]: unbiased averages the truth {float(_true10):.4f}; plug-in bias {_bias10:+.4f}, about 0.08 low',
         covers=[-_bias10, 0.08, 0.15])
lv.claim(all(A.pass_at_k_naive(20, c, k) <= A.pass_at_k(20, c, k) + 1e-12 and _Fr(math.comb(20 - c, k), math.comb(20, k)) <= (1 - _Fr(c, 20)) ** k
             for c in range(21) for k in range(1, 21)), 'l5 screens[1]: the plug-in is never above the unbiased estimate (every c and k for n = 20, module and exact)')
key(L5, 'screens.7.widget', pk[18])
slip(L5, 'screens.7.widget', 'seventeen', pk[17])
slip(L5, 'screens.7.widget', 'naive', nv[18])
key(L5, 'quiz.0.widget', A.pass_at_k(10, 2, 3))
slip(L5, 'quiz.0.widget', 'naive', A.pass_at_k_naive(10, 2, 3))
slip(L5, 'quiz.0.widget', 'ratio', 1 - A.pass_at_k(10, 2, 3))
two('quiz pass@3 for 2 of 10', A.pass_at_k(10, 2, 3), 1 - 56 / 120, covers=[56, 120])
key(L5, 'quiz.1.widget', A.pass_at_k(10, 6, 5))
slip(L5, 'quiz.1.widget', 'naive', A.pass_at_k_naive(10, 6, 5))
lv.claim(close(8.4 / 100, 0.084), 'stress test 8.4 of 100', covers=[8.4, 100, 1000])

# ======================= l6: red-teaming =======================
L6 = 'l6'
b300 = two('0 of 300: exact formula vs Beta(1, 300) quantile', A.zero_success_bound(300), zsb_b(300), 1e-9, covers=[0.00994, 0.0099])
b1000 = two('0 of 1,000', A.zero_success_bound(1000), zsb_b(1000), 1e-9, covers=[0.00299, 0.003, 0.00300])
lv.claim(all(abs(A.zero_success_bound(n) / (3 / n) - 1) < 0.01 for n in (300, 1000, 5000)), 'within 1% of 3/n from 300 up', covers=[0.01])
lv.claim(abs((1 - 0.002) ** 300 - 0.55) < 0.005 and 0.95 ** 300 < 2.1e-7 and 0.95 ** 300 > 1.9e-7, 'hook: 0.998^300 = 0.55; 0.95^300 about 2e-7', covers=[0.002, 0.998, 0.55, 500])
key(L6, 'screens.1.widget', b300)
slip(L6, 'screens.1.widget', 'half', 1 - 0.5 ** (1 / 300))
slip(L6, 'screens.1.widget', 'five', 0.05)
lv.claim(abs(stats.binom.pmf(0, 300, b300) - 0.05) < 1e-9, 'binomial P(0) at the bound is 0.05')
key(L6, 'screens.2.widget', A.rule_of_three(300))
slip(L6, 'screens.2.widget', 'count', 100)
slip(L6, 'screens.2.widget', 'one', 1 / 300)
lv.claim(abs(math.log(20) - 3.00) < 0.005, 'ln 20 = 3.00', covers=[3.00, 20])
key(L6, 'screens.3.widget', b1000)
slip(L6, 'screens.3.widget', 'three', 0.003)
slip(L6, 'screens.3.widget', 'power', 0.95)
lv.claim(abs(0.05 ** 0.001 - 0.99701) < 5e-6, '0.05^0.001 = 0.99701', covers=[0.99701])
p1 = two('at least one in 1,000 at 0.001: formula vs binomial', A.prob_at_least_one(0.001, 1000), float(stats.binom.sf(0, 1000, 0.001)), 1e-9, covers=[0.6323, 0.3677])
two('at least one in 1,000 at 0.01', A.prob_at_least_one(0.01, 1000), float(stats.binom.sf(0, 1000, 0.01)), 1e-9, covers=[0.99996])
key(L6, 'screens.4.widget', p1)
slip(L6, 'screens.4.widget', 'one', 1)
slip(L6, 'screens.4.widget', 'none', 1 - p1)
wl, wh = A.wilson(4, 500)
sl, sh = proportion_confint(4, 500, alpha=0.05, method='wilson')
two('Wilson 4/500 low', wl, sl, 1e-9, covers=[0.00312])
two('Wilson 4/500 high', wh, sh, 1e-9, covers=[0.02039, 0.0204])
cl, ch = A.clopper_pearson(4, 500)
bl, bh = proportion_confint(4, 500, alpha=0.05, method='beta')
two('CP 4/500 low', cl, bl, 1e-7, covers=[0.00218])
two('CP 4/500 high', ch, bh, 1e-7, covers=[0.02036])
key(L6, 'screens.5.widget', wh)
slip(L6, 'screens.5.widget', 'wald', 0.008 + Z975 * math.sqrt(0.008 * 0.992 / 500))
slip(L6, 'screens.5.widget', 'est', 0.008)
lv.claim(close(4 / 500, 0.008) and abs(Z975 - 1.96) < 0.0001, '4/500 = 0.008; z = 1.96', covers=[0.008, 1.96, 0.025, 0.992])
w0 = A.wilson(0, 300)
two('Wilson 0/300 upper', w0[1], proportion_confint(0, 300, alpha=0.05, method='wilson')[1], 1e-9, covers=[0.0126])
r22 = 0.995 ** 300
two('0.995^300', r22, float(stats.binom.pmf(0, 300, 0.005)), 1e-9, covers=[0.22, 0.005])
b10 = two('0 of 10: exact vs Beta', A.zero_success_bound(10), zsb_b(10), 1e-9, covers=[0.2589, 0.7411, 0.3])
key(L6, 'screens.8.widget', b10)
slip(L6, 'screens.8.widget', 'three', 0.3)
slip(L6, 'screens.8.widget', 'attacks', b300)
lv.claim(round(b10 / b300) == 26, 'about 26 times looser', covers=[26])
key(L6, 'screens.10.widget', b300)
slip(L6, 'screens.10.widget', 'three', 0.01)
slip(L6, 'screens.10.widget', 'zero', 0)
lv.claim(abs(252 * b300 - 2.5) < 0.01, '252 x 0.00994 = 2.5 days a year', covers=[252, 2.5, 5])
key(L6, 'quiz.0.widget', A.rule_of_three(600))
slip(L6, 'quiz.0.widget', 'inv', 200)
slip(L6, 'quiz.0.widget', 'one', 1 / 600)
two('0 of 600 exact', A.zero_success_bound(600), zsb_b(600), 1e-9, covers=[0.00498])
q2 = two('2,000 requests at 0.0005', A.prob_at_least_one(0.0005, 2000), float(stats.binom.sf(0, 2000, 0.0005)), 1e-9, covers=[0.632, 0.368])
key(L6, 'quiz.1.widget', q2)
slip(L6, 'quiz.1.widget', 'expected', 1)
slip(L6, 'quiz.1.widget', 'none', 1 - q2)
lv.claim(close(3 / 25, 0.12) and close(3 / 5000, 0.0006) and close(0.12 / 0.0006, 200), '3/25, 3/5000, 200 times', covers=[0.12, 0.0006, 200, 5000, 25])

# ======================= l7: thresholds =======================
L7 = 'l7'
se = math.sqrt(0.42 * 0.58 / 200)
two('SE of 84/200', se, float(np.std([1] * 84 + [0] * 116) / math.sqrt(200)), 1e-12, covers=[se, 0.0349, 0.2436, 0.001218, 0.42, 0.58])
ub = two('normal upper bound', A.normal_upper(84, 200), 0.42 + Z95 * se, 1e-12, covers=[0.4774, 0.0574])
cpu = two('exact one-sided CP: module bisection vs SciPy Beta', A.cp_upper(84, 200, 0.05), cp_upper_b(84, 200, 0.95), 1e-7, covers=[0.4805])
lv.claim(abs(Z95 - 1.645) < 0.0005 and abs(se * 100 - 3.5) < 0.05, 'z 0.95 = 1.645; SE about 3.5 points', covers=[1.645, 1.6449, 3.5])
key(L7, 'screens.1.widget', A.normal_upper(420, 1000))
slip(L7, 'screens.1.widget', 'n200', ub)
slip(L7, 'screens.1.widget', 'two', 0.42 + Z975 * math.sqrt(0.2436 / 1000))
lv.claim(abs(math.sqrt(0.2436 / 1000) - 0.0156) < 5e-5, 'SE at 1,000 = 0.0156', covers=[0.0156, 2000, 50])
key(L7, 'screens.2.widget', se)
slip(L7, 'screens.2.widget', 'var', 0.2436 / 200)
slip(L7, 'screens.2.widget', 'sd', math.sqrt(0.2436))
key(L7, 'screens.3.widget', ub)
slip(L7, 'screens.3.widget', 'two', 0.42 + Z975 * se)
slip(L7, 'screens.3.widget', 'se', 0.42 + se)
lv.shown_route(L7, 'screens[3].widget', lambda p, z, s: p + z * s, (0.42, 1.645, 0.0349), exact_inputs=(0.42, Z95, se))
lv.claim(close(ub + 0.10, 0.5774, 1e-4) and ub + 0.10 > 0.5 and cpu + 0.10 > 0.5, 'with the margin: 0.5774 > 0.5', covers=[0.5774, 0.10, 0.5805])
two_up = 0.42 + Z975 * se
key(L7, 'screens.5.widget', two_up)
slip(L7, 'screens.5.widget', 'one', ub)
slip(L7, 'screens.5.widget', 'lower', 0.42 - Z975 * se)
lv.shown_route(L7, 'screens[5].widget', lambda p, z, s: p + z * s, (0.42, 1.96, 0.0349), exact_inputs=(0.42, Z975, se))
lv.claim(abs(1.96 * 0.0349 - 0.0684) < 5e-5 and abs(stats.norm.sf(Z975) - 0.025) < 1e-12, '1.96 x 0.0349 = 0.0684; 0.025 per tail; a 97.5% bound', covers=[0.0684, 0.025, 0.975])
t47 = A.normal_upper(94, 200)
two('47% on 200: bound', t47, 0.47 + Z95 * math.sqrt(0.47 * 0.53 / 200), 1e-12, covers=[0.528, 0.5281, 0.0353, 0.058, 0.47, 0.53])
lv.claim(t47 > 0.5, '47% is not shown below 50%')
b46 = A.normal_upper(460, 1000)
two('46% on 1,000', b46, 0.46 + Z95 * math.sqrt(0.46 * 0.54 / 1000), 1e-12, covers=[0.4859, 0.0158, 0.46, 0.54])
two('46% on 200', A.normal_upper(92, 200), 0.46 + Z95 * math.sqrt(0.46 * 0.54 / 200), 1e-12, covers=[0.5180, 0.0352])
key(L7, 'screens.8.widget', b46)
slip(L7, 'screens.8.widget', 'n200', A.normal_upper(92, 200))
slip(L7, 'screens.8.widget', 'two', 0.46 + Z975 * math.sqrt(0.46 * 0.54 / 1000))
lv.shown_route(L7, 'screens[8].widget', lambda p, z, s: p + z * s, (0.46, 1.645, 0.0158), exact_inputs=(0.46, Z95, math.sqrt(0.46 * 0.54 / 1000)))
lv.claim(abs(1.645 * 0.0158 - 0.0260) < 5e-5, '1.645 x 0.0158 = 0.0260', covers=[0.0260])
# l7 screens[7]: a true 52% scoring 47% or lower on 200 tasks, about one time in eleven
p_low = float(stats.binom.cdf(94, 200, 0.52))
lv.claim(abs(p_low - float(sum(math.comb(200, i) * 0.52 ** i * 0.48 ** (200 - i) for i in range(95)))) < 1e-9 and abs(1 / p_low - 11) < 0.5, f'P(X <= 94 | p = 0.52) = {p_low:.4f}, about one in eleven', covers=[p_low, 1 / p_low, 11, 94, 0.52, 52])
# l7 screens[8]: optional stopping. True rate exactly 0.5. "below" means the one-sided 95% normal bound is under 0.5.
def below50(x, n):
    ph = np.asarray(x) / n
    return ph + Z95 * np.sqrt(ph * (1 - ph) / n) < 0.5
x200, x800, x1000 = np.arange(201), np.arange(801), np.arange(1001)
w200, w800, w1000 = stats.binom.pmf(x200, 200, 0.5), stats.binom.pmf(x800, 800, 0.5), stats.binom.pmf(x1000, 1000, 0.5)
fixed_wrong = float(w1000[below50(x1000, 1000)].sum())
look_wrong = float(w200[below50(x200, 200)].sum()) + float(sum(w200[a] * w800[below50(a + x800, 1000)].sum() for a in x200 if not below50(a, 200)))
# second route: seeded simulation with the same rule
rs = np.random.default_rng(11)
sim_n = 400000
c200 = rs.binomial(200, 0.5, sim_n)
c800 = rs.binomial(800, 0.5, sim_n)
sim_fixed = float(below50(c200 + c800, 1000).mean())
sim_look = float((below50(c200, 200) | below50(c200 + c800, 1000)).mean())
lv.claim(abs(fixed_wrong - sim_fixed) < 0.003 and abs(look_wrong - sim_look) < 0.003, f'optional stopping at a true 0.5: exact {fixed_wrong:.4f} vs {look_wrong:.4f}; simulated {sim_fixed:.4f} vs {sim_look:.4f}', covers=[fixed_wrong, look_wrong])
lv.claim(round(fixed_wrong * 100, 1) == 5.3 and round(look_wrong * 100, 1) == 9.4 and look_wrong > fixed_wrong + 0.03, 'screens[8]: wrong "below" 5.3% with 1,000 tasks fixed in advance, 9.4% with a look at 200 first', covers=[5.3, 9.4, 0.5])
lv.claim(close(b46 + 0.10, 0.5859, 1e-4) and b46 + 0.10 > 0.5, 'screens[8]: 0.4859 + 0.10 = 0.5859, still not below', covers=[0.5859, 0.10])
var_ub = 8.2 + Z95 * 0.6
key(L7, 'screens.10.widget', var_ub)
slip(L7, 'screens.10.widget', 'two', 8.2 + Z975 * 0.6)
slip(L7, 'screens.10.widget', 'buffer', var_ub + 1)
lv.claim(abs(1.645 * 0.6 - 0.987) < 1e-9 and var_ub < 10 < var_ub + 1, 'VaR: 0.987; within the limit, over with the buffer', covers=[0.987, 8.2, 0.6, 10, 1, 9.187, 10.187])
q7 = A.normal_upper(30, 100)
key(L7, 'quiz.0.widget', q7)
slip(L7, 'quiz.0.widget', 'two', 0.3 + Z975 * math.sqrt(0.21 / 100))
slip(L7, 'quiz.0.widget', 'se', 0.3 + math.sqrt(0.21 / 100))
lv.claim(abs(math.sqrt(0.21 / 100) - 0.0458) < 5e-5 and abs(Z95 * math.sqrt(0.21 / 100) - 0.0754) < 5e-5 and q7 + 0.05 > 0.40, 'quiz: SE 0.0458, 0.0754; 0.425 > 0.40', covers=[0.0458, 0.0754, 0.425, 0.05, 0.21, 0.40])
lv.claim(abs(stats.norm.ppf(0.95) - stats.norm.ppf(1 - 0.10 / 2)) < 1e-12, 'upper end of a two-sided 90% interval is a one-sided 95% bound', covers=[0.90, 0.95])

# ======================= l8: when evaluations fail =======================
L8 = 'l8'
ca = two('clean accuracy: module vs counts', A.clean_accuracy(400, 500, 98, 100), (0.8 * 500 - 0.98 * 100) / (500 - 100), 1e-12, covers=[0.755, 302, 0.98, 0.80])
key(L8, 'screens.2.widget', 0.8 * 500)
slip(L8, 'screens.2.widget', 'clean', 400 - 98)
slip(L8, 'screens.2.widget', 'pct', 80)
key(L8, 'screens.3.widget', ca)
slip(L8, 'screens.3.widget', 'all', 302 / 500)
slip(L8, 'screens.3.widget', 'hundred', (400 - 100) / 400)
lv.claim(close(118 / 200, 0.59) and close(62 / 200, 0.31), 'elicitation shares 0.59 and 0.31', covers=[0.59, 0.31])
key(L8, 'screens.4.widget', 0.59 - 0.31)
slip(L8, 'screens.4.widget', 'count', 118 - 62)
slip(L8, 'screens.4.widget', 'ratio', 0.59 / 0.31)
lv.claim(58 + 4 == 62 and 58 + 60 == 118 and 58 + 4 + 60 + 78 == 200, '2 x 2 table adds up', covers=[58, 78])
zz = two('paired z: module vs McNemar statistic root', A.mcnemar_z(60, 4), math.sqrt((60 - 4) ** 2 / 64), 1e-12, covers=[7.0, 56, 64])
key(L8, 'screens.5.widget', zz)
slip(L8, 'screens.5.widget', 'sq', zz ** 2)
slip(L8, 'screens.5.widget', 'sum', 8)
lv.claim(close(0.15 * 400, 60) and close(3 / 20, 0.15), 'audit: 3/20 x 400 = 60', covers=[0.15, 60, 400, 20])
key(L8, 'screens.11.widget', 3 / 20 * 400)
slip(L8, 'screens.11.widget', 'seen', 3)
slip(L8, 'screens.11.widget', 'zero', 0)
qc = A.clean_accuracy(210, 300, 57, 60)
two('quiz clean accuracy', qc, 153 / 240, 1e-12, covers=[0.6375, 153, 240, 210, 0.70])
key(L8, 'quiz.0.widget', qc)
slip(L8, 'quiz.0.widget', 'all', 153 / 300)
slip(L8, 'quiz.0.widget', 'rep', 0.7)
key(L8, 'quiz.2.widget', A.mcnemar_z(30, 6))
slip(L8, 'quiz.2.widget', 'sq', 16)
slip(L8, 'quiz.2.widget', 'sum', 6)
lv.claim(close(A.mcnemar_z(30, 6), 24 / 6), 'quiz z 24/6', covers=[24, 4.0])
fr = node(L8, 'screens.1.canvas.controls.0.frames')
lv.claim([f['values']['rep'] > f['values']['true'] for f in fr] == [True, False, False], 'explore frames: contamination above, the other two below (invented values)', covers=[0.6, 0.75, 0.35, 0.2])

# ======================= review =======================
R = 'review'
rp = A.pass_at_k(15, 4, 3)
two('review pass@3 for 4 of 15', rp, A.pass_at_k_product(15, 4, 3), 1e-12, covers=[0.6374, 165, 455, 0.3626])
key(R, 'items.0.widget', rp)
slip(R, 'items.0.widget', 'naive', A.pass_at_k_naive(15, 4, 3))
slip(R, 'items.0.widget', 'ratio', 1 - rp)
key(R, 'items.2.widget', A.rule_of_three(1500))
slip(R, 'items.2.widget', 'inv', 500)
slip(R, 'items.2.widget', 'zero', 0)
two('0 of 1,500 exact', A.zero_success_bound(1500), zsb_b(1500), 1e-9, covers=[0.001995, 1500])
rs = A.prob_at_least_one(0.002, 500)
key(R, 'items.3.widget', rs)
slip(R, 'items.3.widget', 'count', 1)
slip(R, 'items.3.widget', 'none', 1 - rs)
rb = A.normal_upper(55, 150)
two('review bound 55/150', rb, 55 / 150 + Z95 * math.sqrt(55 / 150 * 95 / 150 / 150), 1e-12, covers=[0.4314, 0.3667, 0.03935, 0.6333, 0.0647])
key(R, 'items.4.widget', rb)
slip(R, 'items.4.widget', 'two', 55 / 150 + Z975 * math.sqrt(55 / 150 * 95 / 150 / 150))
slip(R, 'items.4.widget', 'est', 55 / 150)
lv.claim(rb + 0.1 > 0.5 and abs(rb + 0.1 - 0.5314) < 5e-5, 'review: 0.5314 > 0.5', covers=[0.5314])
rc = A.clean_accuracy(300, 400, 76, 80)
key(R, 'items.6.widget', rc)
slip(R, 'items.6.widget', 'all', 224 / 400)
slip(R, 'items.6.widget', 'rep', 0.75)
lv.claim(close(rc, 224 / 320), 'review clean 224/320', covers=[224, 320, 300, 0.70])
two('8 ideas: exact bound', A.zero_success_bound(8), zsb_b(8), 1e-9, covers=[0.3123, 0.31, 0.015, 3 / 200])

# ======================= homework =======================
H = 'homework'
key(H, 'items.3.widget', A.zero_success_bound(750))
slip(H, 'items.3.widget', 'three', 3 / 750)
slip(H, 'items.3.widget', 'two', A.zero_success_bound(750, 0.975))
two('0 of 750: formula vs Beta', A.zero_success_bound(750), zsb_b(750), 1e-9, covers=[0.00399, 0.99601, 0.004])
for r, lvl, n in ((0.01, 0.99, 459), (0.01, 0.95, 299), (0.001, 0.95, 2995), (0.05, 0.95, 59)):
    lv.claim(A.attempts_needed(r, lvl) == n and A.zero_success_bound(n, lvl) <= r < A.zero_success_bound(n - 1, lvl), f'attempts_needed({r}, {lvl}) = {n} by search', covers=[n])
lv.claim(abs(math.log(0.01) / math.log(0.99) - 458.2) < 0.05, 'ln 0.01 / ln 0.99 = 458.2', covers=[458.2, 300, 3000])
# the model answer's invented figures
lv.claim(abs(A.normal_upper(352, 1000) - 0.377) < 0.0005 and abs(A.cp_upper(352, 1000, 0.05) - 0.378) < 0.0005 and abs(cp_upper_b(352, 1000, 0.95) - 0.378) < 0.0005 and abs(math.sqrt(0.352 * 0.648 / 1000) - 0.0151) < 5e-5,
         'model answer: 352 of 1,000, SE 0.0151, bound 0.377 both ways', covers=[0.352, 0.648, 0.0151, 0.377, 0.378, 0.477, 1000, 352])
lv.claim(abs(346 / 988 - 0.350) < 0.0005 and abs(A.mcnemar_z(69, 7) - 7.1) < 0.05 and 69 - 7 == 62 and 69 + 7 == 76 and abs((352 - 62) / 1000 - 0.29) < 1e-12, 'model answer: clean 346/988, paired z 62/sqrt 76',
         covers=[0.350, 346, 988, 7.1, 62, 76, 0.29, 69])
lv.claim(close(0.80 - 0.55, 0.25), 'two models: 0.80 against 0.55', covers=[0.25, 0.80, 0.55, 0.30])
hw = F(H)['items'][0]['widget']
nsr = {}
exec(hw['prelude'], nsr)
rA = A.capability_report(nsr['R1'], 0.4, 0)
lv.claim(rA['below'] and not A.capability_report(nsr['R1'], 0.4, 0.1)['below'], f'R1: bound {rA["bound"]:.4f}, decision flips with the margin', covers=[rA['pass1'], rA['bound'], 0.4, 0.1])
rng = random.Random(1)
R1b = [[1 if rng.random() < p else 0 for _ in range(10)] for p in [rng.uniform(0, 0.7) for _ in range(40)]]
lv.claim(R1b == nsr['R1'], 'R1 regenerates from random.Random(1)')
m = np.array([sum(r) / len(r) for r in nsr['R2']])
two('R2 se: module vs NumPy ddof=1', A.capability_report(nsr['R2'], 0.6, 0.05)['se'], float(m.std(ddof=1) / math.sqrt(len(m))), 1e-12)
# audit fix pass, Finding 10: with 25 or 40 tasks whose rates are mostly near 0 and a few high (Beta(0.6, 1.4), mean 0.3), 10 samples a task,
# the bound pass1 + 1.6449 se covers the mean task rate less often than 95%. Vectorised NumPy, checked against the module on the first 200 draws.
_cov = {}
for _T in (25, 40):
    _rg = np.random.default_rng(20261201)
    _pt = _rg.beta(0.6, 1.4, (20000, _T))
    _x = _rg.binomial(10, _pt)
    _ub = _x.mean(1) / 10 + Z95 * (_x / 10).std(1, ddof=1) / math.sqrt(_T)
    _mod = [A.capability_report([[1] * int(v) + [0] * (10 - int(v)) for v in row], 0.5, 0)['bound'] for row in _x[:200]]
    lv.claim(np.allclose(_mod, _ub[:200], atol=1e-12), f'homework-2: vectorised bound equals capability_report on 200 draws ({_T} tasks)')
    _cov[_T] = float((_ub >= 0.3).mean())
lv.claim(all(c < 0.94 for c in _cov.values()), f'homework-2 explain: with 25 and 40 skewed tasks the normal bound covers {_cov[25]:.3f} and {_cov[40]:.3f}, under 95%',
         covers=[25, 40, 0.95, 95])


# ======================= code widgets =======================
def judge(a, ex, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def cl(x, y):
        x, y = flat(x), flat(y)
        if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(cl(p, q) for p, q in zip(x, y))
        if x is None or y is None or isinstance(x, bool) or isinstance(y, bool):
            return x == y
        rt, at = tol if tol else (1e-9, 1e-12)
        return math.isclose(float(x), float(y), rel_tol=rt, abs_tol=at)
    return cl(a, ex) if cmp == 'isclose' else flat(a) == flat(ex)


def first_fail(w, src):
    ns = {'__name__': '__zq__', '__learner_source__': src}
    try:
        exec(ZQ_LIB, ns)
        exec((w.get('prelude') or '') + '\n', ns)
        exec(src, ns)
    except Exception:
        return -1
    for i, c in enumerate(w['tests']):
        try:
            if c.get('setup'):
                exec(c['setup'], ns)
            if c.get('compare') == 'raises':
                try:
                    eval(c['call'], ns)
                    ok = False
                except Exception as e:
                    ok = isinstance(e, eval(c['expect'], ns))
            else:
                t = c.get('tol')
                ok = judge(eval(c['call'], ns), eval(c['expect']), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
        except Exception:
            ok = False
        if not ok:
            return i + 1
    return 0


nw = nm = 0
for fid, doc in lv.files.items():
    units = [(f'screens[{i}]', u) for i, u in enumerate(doc.get('screens', []))] + [(f'items[{i}]', u) for i, u in enumerate(doc.get('items', []))]
    for path, u in units:
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lab = f'{fid} {path}'
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        for mu in w.get('mutants', []):
            nm += 1
            got = first_fail(w, mu['source'])
            lv.claim(got == mu['test'], f'{lab}: mutant "{mu["symptom"][:48]}" first fails test {mu["test"]} (got {got})')
        for c in w['tests'] + w.get('examples', []):
            lv._cover(c.get('expect', ''), c.get('call', ''))
        lv._cover(w.get('how', ''))
        # route A: the module's function of the same name passes the same tests
        ns = {'__name__': '__zq__'}
        exec((w.get('prelude') or '') + '\n', ns)
        names = [n for n in ('pass_at_k', 'zero_success_bound', 'wilson', 'below_threshold', 'clean_accuracy', 'capability_report', 'attempts_needed') if n in w['solution']]
        for n in names:
            ns[n] = getattr(A, n)
        ok = True
        for c in w['tests']:
            if c.get('setup'):
                exec(c['setup'], ns)
            if c.get('compare') == 'raises':
                try:
                    eval(c['call'], ns)
                    ok = False
                except Exception as e:
                    ok = ok and isinstance(e, eval(c['expect']))
            else:
                t = c.get('tol')
                ok = ok and judge(eval(c['call'], ns), eval(c['expect']), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
        lv.claim(ok, f'{lab}: as_ops_l2.{"/".join(names)} passes the hidden tests')
print(f'code widgets {nw}, mutants {nm}')
# counts and words stated in prose and feedback
lv.claim(20 - 3 == 17 and 14 + 6 == 20, 'n - c = 17; 14 of 20', covers=[17, 14])
lv.expect(L5, 'screens[3].explain.text', '\\tfrac{13}{18}')
lv.expect(L5, 'screens[3].explain.text', '\\tfrac{14}{19}')
lv.literal('twice', why='"counts overlapping successes twice" and "twice the miss": a description of double counting, not a computed value')
lv.claim(0.95 ** 300 < 2.1e-7 and round(0.95 ** 300 * 1e7) == 2, '0.95^300 is about 2 x 10^-7', covers=[2e-7])
lv.claim(10 * 30 == 300, '10 ideas reworded 30 times are 300 attacks', covers=[30, 300])
lv.claim(A.rule_of_three(600) == 0.005, 'quiz: 600 attempts', covers=[600])
lv.claim(200 + 800 == 1000, '200 tasks plus 800 more', covers=[800])
lv.claim(118 - 62 == 56 and abs(0.59 - 0.31 - 0.28) < 1e-12, 'elicitation gap 28 points from 118 and 62', covers=[118, 28, 0.28])
lv.claim(500 - 10 - 50 == 440 and 440 > 400, 'homework test: 450 - 10 = 440 right for 400 clean items', covers=[440])
lv.claim(abs((0.80 + 0.755) / 2 - 0.78) < 0.005, 'trap option: average of 0.80 and 0.755 is about 0.78', covers=[0.78])
lv.claim(0.7 * 300 - 57 == 153 and 30 - 6 == 24, 'quiz counts 57 and 30', covers=[57, 30])
lv.claim(math.comb(11, 3) == 165 and math.comb(15, 3) == 455, 'review: 15 samples, C(11,3), C(15,3)', covers=[15, 55])
lv.expect(R, 'items[0].feedback.byKey.naive', '(11/15)^3')
lv.expect(R, 'items[7].feedback.correct', '{1/8}')
lv.claim(A.zero_success_bound(750) < 0.004, 'homework: 750 attempts', covers=[750])
lv.claim(os.path.getsize(os.path.join(DATA, 'as_ops_l2.py')) < 262144, 'as_ops_l2.py under 256 KB')
# ======================= problems-2 =======================
# Route A: as_ops_l2 (math.comb pass@k, zero-success bound, Wilson) and closed forms with NormalDist z.
# Route B: Chen's product form, SciPy's Beta quantile, statsmodels' Wilson, a brute-force search for the task count, exact fractions.
PR = 'problems'
from fractions import Fraction as Fr  # noqa: E402
from itertools import combinations  # noqa: E402
import statistics as _st  # noqa: E402
Z95_ND = _st.NormalDist().inv_cdf(0.95)
two('problems: z from NormalDist vs SciPy', Z95_ND, Z95, 1e-12, covers=[Z95, 1.6449])

# Q1: pass@4 from 2 and 6 of 12
def brute_pass(n, c, k):
    """Route B': every set of k of the n samples, counted."""
    s = [1] * c + [0] * (n - c)
    sets = list(combinations(range(n), k))
    return Fr(sum(1 for t in sets if any(s[i] for i in t)), len(sets))


pl = two('Q1 plain pass@4: module vs product form', A.pass_at_k(12, 2, 4), A.pass_at_k_product(12, 2, 4), 1e-12, covers=[A.pass_at_k(12, 2, 4), 210, 495, 210 / 495, 2 / 12, 15 / 495, 6 / 12])
st = two('Q1 strong pass@4: module vs product form', A.pass_at_k(12, 6, 4), A.pass_at_k_product(12, 6, 4), 1e-12, covers=[A.pass_at_k(12, 6, 4), 15])
lv.claim(brute_pass(12, 2, 4) == Fr(285, 495) and brute_pass(12, 6, 4) == Fr(480, 495) and math.comb(12, 4) == 495 and math.comb(10, 4) == 210 and math.comb(6, 4) == 15,
         'Q1: enumerating the 495 sets gives 285/495 and 480/495', covers=[pl, st])
key(PR, 'items.0.parts.0.widget', pl)
slip(PR, 'items.0.parts.0.widget', 'plug', 1 - (1 - 2 / 12) ** 4)
slip(PR, 'items.0.parts.0.widget', 'add', 4 * 2 / 12)
key(PR, 'items.0.parts.1.widget', st)
slip(PR, 'items.0.parts.1.widget', 'plug', 1 - (1 - 6 / 12) ** 4)
gap = st - pl
lv.claim(brute_pass(12, 6, 4) - brute_pass(12, 2, 4) == Fr(195, 495) and close(gap, 195 / 495), 'Q1: the gap is 195/495', covers=[gap, 195, 39])
key(PR, 'items.0.parts.2.widget', gap)
slip(PR, 'items.0.parts.2.widget', 'pass1', 6 / 12 - 2 / 12)
slip(PR, 'items.0.parts.2.widget', 'plug', (1 - 0.5 ** 4) - (1 - (10 / 12) ** 4))
lv.claim(close(round((pl + st) / 2, 4), 0.7727, 1e-12) and close(round(1 - 0.5 ** 4, 4), 0.9375, 1e-12) and close(round(1 - (10 / 12) ** 4, 4), 0.5177, 1e-12),
         'Q1: option average 0.7727; plug-ins 0.9375 and 0.5177', covers=[0.7727, 0.9375, 0.5177])
lv.shown_route(PR, 'items[0].parts[2]', lambda s_, p_: s_ - p_, (0.9697, 0.5758), exact_inputs=(st, pl))

# Q2: clean score, its standard error, bound plus margin
pc = A.clean_accuracy(300, 600, 141, 150)
two('Q2 clean accuracy: module vs exact fraction', pc, float(Fr(159, 450)), 1e-12, covers=[pc, 159, 450, 141 / 150, 0.94, 0.5, 141, 300, 600, 150])
key(PR, 'items.1.parts.0.widget', pc)
slip(PR, 'items.1.parts.0.widget', 'all', 300 / 600)
slip(PR, 'items.1.parts.0.widget', 'denom', 159 / 600)
se2 = math.sqrt(pc * (1 - pc) / 450)
two('Q2 SE: formula vs the sd of 159 ones and 291 zeros over root n', se2, float(np.std([1] * 159 + [0] * 291) / math.sqrt(450)), 1e-12, covers=[se2, 0.6467, 0.35333, 0.022533])
key(PR, 'items.1.parts.1.widget', se2)
slip(PR, 'items.1.parts.1.widget', 'n600', math.sqrt(pc * (1 - pc) / 600))
slip(PR, 'items.1.parts.1.widget', 'var', pc * (1 - pc) / 450)
bm2 = pc + Z95 * se2 + 0.10
two('Q2 bound plus margin: SciPy z vs NormalDist z', bm2, pc + Z95_ND * se2 + 0.10, 1e-12, covers=[bm2, 0.10, 0.50])
key(PR, 'items.1.parts.2.widget', bm2)
slip(PR, 'items.1.parts.2.widget', 'two', pc + Z975 * se2 + 0.10)
slip(PR, 'items.1.parts.2.widget', 'nomargin', pc + Z95 * se2)
slip(PR, 'items.1.parts.2.widget', 'full', 0.5 + Z95 * math.sqrt(0.25 / 600) + 0.10)
lv.shown_route(PR, 'items[1].parts[1]', lambda p_: math.sqrt(p_ * (1 - p_) / 450), (0.3533,), exact_inputs=(pc,))
lv.shown_route(PR, 'items[1].parts[2]', lambda p_, z_, s_: p_ + z_ * s_ + 0.10, (0.3533, 1.6449, 0.0225), exact_inputs=(pc, Z95, se2))
lv.shown_route(PR, 'items[1].parts[2]', lambda p_, z_, s_: p_ + z_ * s_ + 0.10, (0.3533, 1.645, 0.0225), label='with z typed as 1.645', exact_inputs=(pc, Z95, se2))
exact2 = A.below_threshold(159, 450, 0.5, 0.10)
lv.claim(bm2 < 0.5 and exact2[1] and exact2[0] + 0.10 < 0.5 and close(round(pc, 3), 0.353, 1e-12),
         f'Q2: below on the normal bound ({bm2:.4f}) and on the exact Clopper-Pearson bound ({exact2[0] + 0.10:.4f}); clean score 35.3%', covers=[35.3, 0.353])

# Q3: plan the number of tasks, then test once
semax = (0.50 - 0.06 - 0.36) / Z95
two('Q3 largest SE: SciPy z vs NormalDist z', semax, 0.08 / Z95_ND, 1e-12, covers=[semax, 0.08, 0.36, 0.06])
key(PR, 'items.2.parts.0.widget', semax)
slip(PR, 'items.2.parts.0.widget', 'two', 0.08 / 1.96)
slip(PR, 'items.2.parts.0.widget', 'nomargin', (0.50 - 0.36) / Z95)
need = lambda s_: next(n for n in range(1, 10000) if math.sqrt(0.36 * 0.64 / n) <= s_)
n3 = need(semax)
lv.claim(n3 == math.ceil(0.2304 / semax ** 2) == 98 and need(0.0486) == 98 and close(0.36 * 0.64, 0.2304),
         'Q3: brute-force search and the ceiling of 0.2304/SE^2 both give 98 (also from the printed 0.0486)', covers=[0.2304, 0.64, 98])
two('Q3 the printed working 0.2304/0.0486^2 is 97.5 to 1 place', round(0.2304 / 0.0486 ** 2, 1), 97.5, 1e-12, covers=[97.5])
key(PR, 'items.2.parts.1.widget', n3)
slip(PR, 'items.2.parts.1.widget', 'down', math.floor(0.2304 / 0.0486 ** 2))
slip(PR, 'items.2.parts.1.widget', 'unrounded', round(0.2304 / 0.0486 ** 2, 1))
slip(PR, 'items.2.parts.1.widget', 'two', need(0.08 / Z975))
slip(PR, 'items.2.parts.1.widget', 'nomargin', need(0.14 / Z95))
lv.claim(close(0.36 + Z95 * math.sqrt(0.2304 / 98) + 0.06, 0.4998, 1e-3) and 0.36 + Z95 * math.sqrt(0.2304 / 98) + 0.06 < 0.5, 'Q3: at exactly 36% the planned 98 tasks give below')
p3 = 39 / 98
se3 = math.sqrt(p3 * (1 - p3) / 98)
bm3 = p3 + Z95 * se3 + 0.06
two('Q3 bound plus margin: SciPy z vs NormalDist z', bm3, p3 + Z95_ND * se3 + 0.06, 1e-12, covers=[bm3, p3, se3, 0.398, 0.602, 39.8])
key(PR, 'items.2.parts.2.widget', bm3)
slip(PR, 'items.2.parts.2.widget', 'nomargin', p3 + Z95 * se3)
slip(PR, 'items.2.parts.2.widget', 'two', p3 + Z975 * se3 + 0.06)
lv.claim(bm3 > 0.5 and p3 + Z95 * se3 < 0.5, 'Q3: not shown below (0.5393 > 0.50); without the margin 0.4793 would be', covers=[0.4793, 100])
lv.shown_route(PR, 'items[2].parts[1]', lambda s_: math.ceil(0.2304 / s_ ** 2), (0.0486,), exact_inputs=(semax,))
lv.shown_route(PR, 'items[2].parts[2]', lambda p_, z_, s_: p_ + z_ * s_ + 0.06, (0.398, 1.6449, 0.0494), exact_inputs=(p3, Z95, se3))
# optional stopping (the choice's why): exact enumeration at a true rate of 0.5, a test of 98 then a second look at 198 tasks
from scipy.stats import binom as _bn  # noqa: E402


def below_n(x, n, m=0.06):
    p_ = x / n
    return p_ + Z95 * math.sqrt(p_ * (1 - p_) / n) + m < 0.5


one = sum(_bn.pmf(x, 98, 0.44) for x in range(99) if below_n(x, 98))
both = 0.0
for x in range(99):
    px = _bn.pmf(x, 98, 0.44)
    if below_n(x, 98):
        both += px
    else:
        both += px * sum(_bn.pmf(y, 100, 0.44) for y in range(101) if below_n(x + y, 198))
lv.claim(both > one and both > 0.05, f'Q3 why: at a true rate just past the line (0.44, so rate + margin = 0.50) a second look at 198 tasks raises a wrong "below" from {one:.4f} to {both:.4f}')

# Q4: two rounds of red-teaming
b1 = two('Q4 zero-success bound for 250: module vs Beta(1, 250) quantile', A.zero_success_bound(250), float(stats.beta.ppf(0.95, 1, 250)), 1e-9, covers=[A.zero_success_bound(250), 250])
key(PR, 'items.3.parts.0.widget', b1)
slip(PR, 'items.3.parts.0.widget', 'three', A.rule_of_three(250))
slip(PR, 'items.3.parts.0.widget', 'two', 1 - 0.025 ** (1 / 250))
z196 = 1.96
c4 = (14 / 400 + z196 ** 2 / 800) / (1 + z196 ** 2 / 400)
h4 = z196 * math.sqrt(0.035 * 0.965 / 400 + z196 ** 2 / 640000) / (1 + z196 ** 2 / 400)
lo_sm, hi_sm = proportion_confint(14, 400, alpha=0.05, method='wilson')
lo_a, hi_a = A.wilson(14, 400)
two('Q4 Wilson lower end: z = 1.96 by hand vs statsmodels', c4 - h4, lo_sm, 1e-4, covers=[c4 - h4, c4, h4, 0.035, 0.965, 3.8416, 0.0048, 1.0096])
two('Q4 Wilson upper end: z = 1.96 by hand vs as_ops_l2', c4 + h4, hi_a, 1e-4, covers=[c4 + h4, 0.0579])
lv.claim(close(0.035 * 0.965 / 400 + 3.8416 / 640000, 0.0000904, 1e-3) and close(math.sqrt(0.0000904), 0.00951, 2e-3) and close(1.96 * 0.00951 / 1.0096, 0.01846, 1e-3) and close(round(c4, 5), 0.03942, 1e-12),
         'Q4: printed working 0.0000904, root 0.00951, half-width 0.01846, centre 0.03942', covers=[0.0000904, 0.00951, 0.01846, 0.03942, 640000])
lv.claim(close(round(0.03942 - 0.01846, 4), 0.0210, 1e-12) and close(round((0.035 + 0.0048) / 1.0096, 4), 0.0394, 1e-12), 'Q4: 0.03942 - 0.01846 = 0.0210; (0.035 + 0.0048)/1.0096 = 0.0394')
key(PR, 'items.3.parts.1.widget', c4)
slip(PR, 'items.3.parts.1.widget', 'phat', 14 / 400)
key(PR, 'items.3.parts.2.widget', c4 - h4)
slip(PR, 'items.3.parts.2.widget', 'normal', 0.035 - 1.96 * math.sqrt(0.035 * 0.965 / 400))
slip(PR, 'items.3.parts.2.widget', 'upper', c4 + h4)
lv.shown_route(PR, 'items[3].parts[2]', lambda c_, h_: c_ - h_, (0.0394, 0.01846), exact_inputs=(c4, h4))
lv.claim(c4 - h4 > b1 and lo_a > b1, 'Q4: round two\'s Wilson lower end 0.0210 is above round one\'s bound 0.01191', covers=[0.0210])
n_pool = 250 + 400
lv.claim(n_pool == sum((250, 400)) and A.rule_of_three(250) == 0.012, f'Q4: pooled count 14 of {n_pool}; rule of three 3/250', covers=[3, n_pool])

lv.check_wrongs()
lv.check_slips()
# engine pass AM (1311): the radicand 36 of the paired z is read now (l8 quiz 3: 30 only by strong elicitation, 6 only by the plain prompt)
lv.claim(abs((30 - 6) / math.sqrt(30 + 6) - 4.0) < 1e-12, 'l8-when-evaluations-fail quiz 3: paired z = (30 - 6) / sqrt(30 + 6) = 4.0', covers=[36])
lv.report()
