"""Recompute every number stated in post-train level 4 (Evaluation as statistics) and check each at its JSON path.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only post-train-L4
(NumPy, SciPy and statsmodels; strict coverage; under a minute; exits 0 when every check passes).

Two routes each. Route A is app/content/data/ai/post_ops_l4.py (pure Python). Route B is written here with other tools:
NumPy for standard errors and clustered sums (np.bincount), statsmodels for the cluster-robust standard error (CR1, rescaled to
CR0), Wilson intervals, McNemar's test and the Benjamini-Hochberg and Bonferroni corrections, SciPy for normal quantiles,
binomial tests and paired t statistics, and a substring search for n-gram overlap. Code widgets: the model solution passes every
hidden test, the starter fails, and every recorded mutant first fails its named test, run in CPython with the widget's prelude.
"""
import json
import math
import os
import re
import sys

import numpy as np
from scipy import stats
from statsmodels.stats.contingency_tables import mcnemar as sm_mcnemar
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint, proportions_ztest
from scipy import integrate
import statsmodels.api as sm

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402

sys.path.insert(0, DATA)
import post_ops_l4 as P  # noqa: E402

lv = Level('post-train', 4, coverage='strict')
LIT = lv.literal
nd = stats.norm


def F(fid):
    return lv._file(fid)[1]


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


def node(fid, path):
    doc = F(fid)
    for k in re.findall(r'[^.\[\]]+', path):
        doc = doc[int(k)] if k.isdigit() else doc[k]
    return doc


def key(fid, path, value):
    """The numeric widget at path holds value within its own tolerance."""
    w = node(fid, path)
    t = w['tol'].get('abs', 0)
    lv.claim(abs(w['answer'] - value) <= t + 1e-12, f'{fid} {path}: key {w["answer"]} holds {value:.6g} (tol {t})', covers=[value])


def slip(fid, path, wid, value):
    """The wrong entry wid at path is its named slip, recomputed here."""
    w = node(fid, path)
    e = [x for x in w['wrong'] if x['id'] == wid][0]
    t = e.get('tol', {}).get('abs', 0)
    lv.claim(abs(e['value'] - value) <= t + 1e-12, f'{fid} {path}: slip {wid} = {e["value"]} from {value:.6g}', covers=[value])


def se_b(r):
    r = np.asarray(r, float)
    return float(r.std() / math.sqrt(len(r)))


def cl_b(r, g):
    r, g = np.asarray(r, float), np.asarray(g)
    s = np.bincount(g, weights=r - r.mean())
    return float(math.sqrt((s ** 2).sum()) / len(r))


def cl_sm(r, g):
    """statsmodels CR1 on a constant, times sqrt((G - 1) / G): the CR0 the lesson defines."""
    res = sm.OLS(np.asarray(r, float), np.ones(len(r))).fit(cov_type='cluster', cov_kwds={'groups': np.asarray(g)})
    G = len(set(g))
    return float(res.bse[0] * math.sqrt((G - 1) / G))


def paired_b(a, b):
    t = stats.ttest_rel(a, b)
    d = np.asarray(a, float) - np.asarray(b, float)
    se = float(d.std(ddof=1) / math.sqrt(len(d)))
    return float(d.mean()), se, float(t.statistic)


def mcn_b(a, b):
    a, b = np.asarray(a), np.asarray(b)
    tab = [[int(((a == 1) & (b == 1)).sum()), int(((a == 1) & (b == 0)).sum())], [int(((a == 0) & (b == 1)).sum()), int(((a == 0) & (b == 0)).sum())]]
    r = sm_mcnemar(tab, exact=False, correction=False)
    return float(r.statistic), float(r.pvalue)


def share_b(item, text, n):
    """Route B for n-gram overlap: search each joined window as a substring of the joined training words."""
    w, t = re.findall(r'[a-z0-9]+', item.lower()), ' ' + ' '.join(re.findall(r'[a-z0-9]+', text.lower())) + ' '
    wins = [' '.join(w[i:i + n]) for i in range(len(w) - n + 1)]
    return sum((' ' + x + ' ') in t for x in wins) / len(wins) if wins else 0.0


def share_a(item, text, n):
    return P.overlap_share(item, set(P.ngrams(P.words(text), n)), n)


def emax(N):
    """E[max of N independent standard normals] by quadrature: N x phi(x) Phi(x)^(N - 1), integrated over the line."""
    return float(integrate.quad(lambda x: x * N * nd.pdf(x) * nd.cdf(x) ** (N - 1), -12, 12, limit=200)[0])


def emax_mc(N, reps=200000, seed=7):
    """The same mean by seeded simulation (a second tool: NumPy draws)."""
    return float(np.random.default_rng(seed).standard_normal((reps, N)).max(axis=1).mean())


def qn_b(p, delta, power, alpha):
    return math.ceil(2 * p * (1 - p) * (nd.ppf(1 - alpha / 2) + nd.ppf(power)) ** 2 / delta ** 2)


# ======================= l13: error bars =======================
L13 = 'l13-error-bars'
se500 = two('SE at p = 0.8, n = 500', P.accuracy_se([1] * 400 + [0] * 100), math.sqrt(0.8 * 0.2 / 500), covers=[math.sqrt(0.16 / 500), 0.16, 0.8, 0.2, 500])
two('SE route B (NumPy)', se500, se_b([1] * 400 + [0] * 100))
hw = two('95% half-width at n = 500', 1.96 * se500, nd.ppf(0.975) * se500, 1e-4, covers=[1.96 * se500, 1.96])
two('SE at n = 2,000', P.accuracy_se([1] * 1600 + [0] * 400), math.sqrt(0.16 / 2000), covers=[math.sqrt(0.16 / 2000), 2000, 1.96 * math.sqrt(0.16 / 2000)])
two('SE at p = 0.5, n = 1,000', P.accuracy_se([1] * 500 + [0] * 500), se_b([1] * 500 + [0] * 500), covers=[math.sqrt(0.25 / 1000), 0.25, 0.25 / 1000, 1000])
key(L13, 'screens.0.widget', se500)
slip(L13, 'screens.0.widget', 'one', math.sqrt(0.16))
slip(L13, 'screens.0.widget', 'var', 0.16 / 500)
slip(L13, 'screens.0.widget', 'byn', math.sqrt(0.16) / 500)
lv.claim(abs(0.8 - 2 * se500 - 0.764) < 0.0005 and abs(0.8 + 2 * se500 - 0.836) < 0.0005, 'twice the SE either side: 0.764 to 0.836', covers=[0.764, 0.836, 0.018])
lv.claim(abs(0.8 - hw - 0.7649) < 5e-5 and abs(0.8 + hw - 0.8351) < 5e-5, '95% interval 0.7649 to 0.8351', covers=[0.7649, 0.8351, 0.035, 0.0351])
# l13 s3 ex (audit post-train-1-4 finding 4): coverage of the true accuracy about 95 in 100; a second draw inside the first
# band about 83 in 100, by P(|Z| < 1.96/sqrt 2) and by a seeded simulation of pairs of draws at p = 0.8, n = 500
_r = np.random.default_rng(11)
_x1, _x2 = _r.binomial(500, 0.8, 200000) / 500, _r.binomial(500, 0.8, 200000) / 500
_h = 1.96 * np.sqrt(_x1 * (1 - _x1) / 500)
_cov, _in2 = float(np.mean(np.abs(_x1 - 0.8) < _h)), float(np.mean(np.abs(_x2 - _x1) < _h))
_in2t = 2 * nd.cdf(1.96 / math.sqrt(2)) - 1
lv.claim(round(100 * _cov) == 95 and round(100 * _in2t) == 83 and abs(_in2 - _in2t) < 0.005,
         f'interval covers the truth {_cov:.4f}; a second draw lands inside {_in2:.4f} (theory {_in2t:.4f})', covers=[95, 83, 100, 500])
lv.claim(abs(0.017889 - se500) < 1e-6 and abs(0.00032 - 0.16 / 500) < 1e-12, 'hint figures 0.017889 and 0.00032', covers=[0.017889, 0.00032])
key(L13, 'screens.2.widget', math.sqrt(0.25 / 1000))
slip(L13, 'screens.2.widget', 'var', 0.25 / 1000)
slip(L13, 'screens.2.widget', 'one', 0.5)
lv.claim(0.95 * 0.05 == 0.0475 or abs(0.95 * 0.05 - 0.0475) < 1e-12, 'p(1 - p) table: 0.0475 at 0.95', covers=[0.0475, 0.95])
key(L13, 'screens.3.widget', hw)
slip(L13, 'screens.3.widget', 'se', se500)
slip(L13, 'screens.3.widget', 'full', 2 * hw)
lv.claim(abs(math.sqrt(0.16 / 2000) * 1.96 - 0.0175) < 5e-5 and abs(math.sqrt(0.16 / 2000) - 0.0089) < 5e-5, 'explore: 0.0175 and 0.0089 at 2,000', covers=[0.0175, 0.0089])
deff = two('design effect 1 + 9 x 0.3', P.design_effect(10, 0.3), 1 + 9 * 0.3, covers=[3.7, 0.3, 9])
key(L13, 'screens.4.widget', math.sqrt(deff))
slip(L13, 'screens.4.widget', 'var', deff)
slip(L13, 'screens.4.widget', 'm', math.sqrt(1 + 10 * 0.3))
lv.claim(abs(500 / deff - 135) < 0.5, '500 clustered questions are worth about 135', covers=[500 / deff, 135, 4])
# seeded clusters: the module, NumPy bincount and statsmodels
w6 = F(L13)['screens'][6]['widget']
ns6 = {}
exec(w6['prelude'], ns6)
CLUS, IDS = ns6['CLUS'], ns6['IDS']
lv.claim((CLUS, IDS) == P.make_clustered(50, 10, 0.8, 0.3, 32), 'CLUS is make_clustered(50, 10, 0.8, 0.3, seed 32)')
csa = two('clustered SE (module vs NumPy)', P.clustered_se(CLUS, IDS), cl_b(CLUS, IDS))
two('clustered SE (statsmodels CR0)', csa, cl_sm(CLUS, IDS), 1e-8)
nsa = two('naive SE of CLUS', P.accuracy_se(CLUS), se_b(CLUS))
lv.claim(abs(csa / nsa - math.sqrt(3.7)) < 0.02, f'seeded ratio {csa / nsa:.3f} close to sqrt(3.7) = 1.92', covers=[csa / nsa, csa, nsa, 0.802, 50])
rows = F(L13)['screens'][4]['canvas']['params']['rows']
lv.claim(all(r[2] == str(sum(CLUS[g * 10:(g + 1) * 10])) and r[1] == ' '.join(map(str, CLUS[g * 10:(g + 1) * 10])) for g, r in enumerate(rows)), 'passage table rows are the first five passages', covers=[3, 9])
need = two('questions needed (module vs SciPy)', P.questions_needed(0.8, 0.02, 0.8, 0.05), qn_b(0.8, 0.02, 0.8, 0.05), covers=[6280])
key(L13, 'screens.5.widget', need)
slip(L13, 'screens.5.widget', 'one', math.ceil(0.16 * (nd.ppf(0.975) + nd.ppf(0.8)) ** 2 / 0.0004))
slip(L13, 'screens.5.widget', 'onesided', math.ceil(0.32 * (nd.ppf(0.95) + nd.ppf(0.8)) ** 2 / 0.0004))
lv.claim(abs(nd.ppf(0.95) - 1.645) < 5e-4, 'one-sided 5% quantile 1.645', covers=[1.645])
LIT('0.88', why='an axis tick label on the trap number line')
zz = (1.96 + 0.8416) ** 2
lv.claim(abs(zz - 7.849) < 5e-4 and abs(0.32 * zz - 2.512) < 5e-4 and abs(0.32 * 7.849 / 0.0004 - 6279.2) < 0.05 and abs(nd.ppf(0.8) - 0.8416) < 5e-5,
         'power table: 7.849, 2.512, 6279.2, z 0.8416', covers=[7.849, 2.512, 6279.2, 0.8416, 0.32, 0.0004, 0.02])
lv.claim(abs(0.32 * 7.849 / 0.0016 - 1569.8) < 0.05 and P.questions_needed(0.8, 0.04, 0.8, 0.05) == qn_b(0.8, 0.04, 0.8, 0.05) == 1570, 'gain 0.04: 1,570 questions', covers=[1569.8, 1570, 0.04, 0.0016, 3140])
# l13 trap (round 2 fix pass, finding 8): 0.840 = 420/500 and 0.836 = 418/500, whole numbers of questions
lv.claim(round(0.840 * 500, 9) == 420 and round(0.836 * 500, 9) == 418, 'l13 trap: 0.840 and 0.836 are 420 and 418 right of 500', covers=[0.840, 0.836, 500])
se840 = two('SE at 0.840, n = 500', math.sqrt(0.840 * 0.160 / 500), se_b([1] * 420 + [0] * 80), 1e-12, covers=[0.0164, 0.840, 0.160, 0.836])
lv.claim(round(se840, 4) == 0.0164 and abs(0.840 - 0.836 - 0.004) < 1e-12, 'l13 trap: SE 0.0164 and gap 0.004', covers=[0.0164, 0.004])
lv.claim(0.004 < se840 / 3 and round(se840 / 0.004) == 4 and abs(math.sqrt(0.840 * 0.160 / 500 + 0.836 * 0.164 / 500) - 0.023) < 0.0005, 'gap 0.004 under a third of 0.0164 (about a quarter); gap SE about 0.023', covers=[0.004, 0.023, 0.016, se840 / 3])
_iv = F(L13)['screens'][7]['explain']['canvas']['intervals'][0]
lv.claim(abs(_iv['from'] - (0.840 - 1.96 * se840)) < 1e-12 and abs(_iv['to'] - (0.840 + 1.96 * se840)) < 1e-12 and F(L13)['screens'][7]['canvas']['state']['points'][0]['x'] == 0.84,
         'l13 trap canvas: point at 0.840, interval 0.840 +/- 1.96 SE', covers=[_iv['from'], _iv['to']])
wl, wh = P.wilson(197, 200)
sl, sh = proportion_confint(197, 200, alpha=0.05, method='wilson')
two('Wilson low', wl, sl, covers=[wl])
two('Wilson high', wh, sh, covers=[wh, 197, 0.985, 200])
wse = math.sqrt(0.985 * 0.015 / 200)
key(L13, 'screens.8.widget', 0.985 + 1.96 * wse)
slip(L13, 'screens.8.widget', 'se', 0.985 + wse)
lv.claim(abs(wse - 0.008595) < 5e-7 and abs(1.96 * wse - 0.0168) < 5e-5 and abs(0.985 + 1.96 * wse - 1.0018) < 5e-5, 'Wald working: 0.008595, 0.0168, 1.0018', covers=[0.008595, 0.0086, 0.0168, 1.0018, 0.015])
lv.claim(abs(2 ** 0.5 - 1.41) < 0.005, 'twice the questions cut the error by 1.41', covers=[1.41])
zh = 0.06 / math.sqrt(0.25 / 250)
two('hit-rate z (formula vs statsmodels proportions_ztest, null variance 0.25)', zh, float(proportions_ztest(140, 250, value=0.5, prop_var=0.5)[0]), 1e-9, covers=[zh, 0.0316, 0.031623, 140, 250, 0.56, 0.06])
key(L13, 'screens.10.widget', zh)
slip(L13, 'screens.10.widget', 'gap', 0.56 - 0.5)
slip(L13, 'screens.10.widget', 'var', 0.06 / (0.25 / 250))
lv.claim(abs(1 / (2 * nd.sf(zh)) - 17) < 0.5, 'a coin does this about one time in seventeen (two-sided)', covers=[1 / (2 * nd.sf(zh))])
LIT('seventeen', why='one over the two-sided tail at z = 1.90, checked above as a number')
_ex = float(stats.binom.sf(139, 250, 0.5) + stats.binom.cdf(110, 250, 0.5))
_ex2 = sum(math.comb(250, k) for k in list(range(0, 111)) + list(range(140, 251))) / 2 ** 250
two('exact two-sided binomial tail, 140 or more or 110 or fewer of 250 (SciPy vs integer sum)', _ex, _ex2, 1e-9, covers=[_ex])
lv.claim(round(1 / _ex) == 15, f'the exact count gives one time in {1 / _ex:.2f}: fifteen (finding 12)')
LIT('fifteen', why='one over the exact two-sided binomial tail, checked above')
key(L13, 'quiz.0.widget', math.sqrt(0.09 / 400))
slip(L13, 'quiz.0.widget', 'var', 0.09 / 400)
slip(L13, 'quiz.0.widget', 'one', 0.3)
lv.claim(abs(0.3 / 20 - 0.015) < 1e-12, 'quiz: 0.3/20 = 0.015', covers=[0.015, 0.09, 0.9, 400])
key(L13, 'quiz.1.widget', math.sqrt(1 + 4 * 0.2))
slip(L13, 'quiz.1.widget', 'var', 1.8)
lv.claim(abs(math.sqrt(1.8) - 1.34) < 0.005, 'quiz: sqrt(1.8) = 1.34', covers=[1.34, 0.2])
g3 = math.sqrt(0.91 * 0.09 / 300 + 0.89 * 0.11 / 300)
lv.claim(abs(g3 - 0.024) < 0.0005 and abs(0.91 * 0.09 / 300 - 0.000273) < 5e-7 and abs(0.89 * 0.11 / 300 - 0.000326) < 5e-7 and abs(0.02 / g3 - 0.82) < 0.005,
         'quiz: gap SE 0.024, z 0.82', covers=[g3, 0.000273, 0.000326, 0.82, 0.91, 0.89, 300, 1 - 0.89])
key(L13, 'quiz.3.widget', P.questions_needed(0.8, 0.04, 0.8, 0.05))
slip(L13, 'quiz.3.widget', 'twice', 6280 / 2)

lv.shown_route(L13, 'screens[3]', lambda se: 1.96 * se, (0.0179,), exact_inputs=(se500,))
lv.shown_route(L13, 'screens[5]', lambda a, b: math.ceil(a * b / 0.0004), (0.32, 7.849), exact_inputs=(0.32, (1.96 + nd.ppf(0.8)) ** 2))
lv.shown_route(L13, 'screens[8]', lambda p, s_: p + 1.96 * s_, (0.985, 0.0086), exact_inputs=(0.985, wse))
lv.shown_route(L13, 'screens[10]', lambda g, s_: g / s_, (0.06, 0.0316), exact_inputs=(0.06, math.sqrt(0.25 / 250)))

# ======================= l14: comparing two models =======================
L14 = 'l14-comparing-two-models'
A, B = P.from_table(760, 60, 40, 140)
d, se_p, z_p = P.paired_diff(A, B)
db, seb, tb = paired_b(A, B)
two('paired mean', d, db, covers=[0.02, 0.82, 0.8, 760, 140, 60, 40, 100, 900])
two('paired SE (module vs NumPy ddof 1)', se_p, seb, covers=[se_p, 0.00998])
two('paired SE (planner formula)', se_p, math.sqrt(((60 + 40) / 1000 - 0.02 ** 2) / 999))
two('paired z (module vs scipy ttest_rel)', z_p, tb, covers=[z_p, 2.0])
se_u = two('independent SE', P.unpaired_se(A, B), math.sqrt(0.82 * 0.18 / 1000 + 0.8 * 0.2 / 1000), covers=[0.01754, 0.18, 1000])
z_u = 0.02 / se_u
two('independent z', z_u, 0.02 / math.sqrt(se_b(A) ** 2 + se_b(B) ** 2), covers=[z_u, 1.14])
stat, pmc = P.mcnemar(A, B)
sb_, pb_ = mcn_b(A, B)
two('McNemar statistic (module vs statsmodels)', stat, sb_, covers=[4.0, 400])
two('McNemar p', pmc, pb_, covers=[pmc, 0.0455])
two('McNemar p as P(|Z| > 2)', pmc, 2 * nd.sf(2.0))
pex = two('exact binomial p (module vs scipy binomtest)', P.mcnemar_exact(A, B), stats.binomtest(60, 100, 0.5).pvalue, covers=[0.0569])
key(L14, 'screens.0.widget', 100)
slip(L14, 'screens.0.widget', 'agree', 760 + 140)
slip(L14, 'screens.0.widget', 'all', 1000)
slip(L14, 'screens.0.widget', 'aonly', 60)
hu, hp = 1.96 * se_u, 1.96 * se_p
lv.claim(abs(hu - 0.0344) < 5e-5 and abs(hp - 0.0196) < 5e-5 and abs(0.02 - hu + 0.0144) < 5e-5 and abs(0.02 + hu - 0.0544) < 5e-5 and abs(0.02 - hp - 0.0004) < 5e-5 and abs(0.02 + hp - 0.0396) < 5e-5,
         'explore: 0.02 ± 0.0344 (-0.0144 to 0.0544) and ± 0.0196 (0.0004 to 0.0396)', covers=[0.0344, 0.0196, 0.0144, 0.0544, 0.0004, 0.0396])
key(L14, 'screens.2.widget', se_p)
slip(L14, 'screens.2.widget', 'indep', se_u)
slip(L14, 'screens.2.widget', 'nobar', math.sqrt(0.1 / 999))
lv.claim(abs(99.6 / 999 - 0.0997) < 5e-5 and (1000 * 0.02 ** 2 == 0.4 or abs(1000 * 0.02 ** 2 - 0.4) < 1e-12), 's^2 = 99.6/999 = 0.0997; n d^2 = 0.4', covers=[99.6, 0.0997, 0.4, 999])
key(L14, 'screens.3.widget', z_u)
slip(L14, 'screens.3.widget', 'paired', z_p)
slip(L14, 'screens.3.widget', 'se', se_u)
key(L14, 'screens.4.widget', stat)
slip(L14, 'screens.4.widget', 'n', 400 / 1000)
slip(L14, 'screens.4.widget', 'diff', 60 - 40)
w5 = F(L14)['screens'][5]['widget']
ns5 = {}
exec(w5['prelude'], ns5)
SA, SB = ns5['SA'], ns5['SB']
lv.claim((SA, SB) == P.make_paired(1000, 0.8, 0.78, 0.8, 0) and (ns5['A'], ns5['B']) == (A, B), 'code data: the planner table and make_paired(1000, 0.8, 0.78, 0.8, seed 0)')
sd_, sse, _ = P.paired_diff(SA, SB)
two('seeded paired SE', sse, paired_b(SA, SB)[1], covers=[sse])
sus = two('seeded independent SE', P.unpaired_se(SA, SB), math.sqrt(se_b(SA) ** 2 + se_b(SB) ** 2), covers=[sus_ := P.unpaired_se(SA, SB)])
ratio = sse / sus
lv.claim(abs(ratio - 0.5) < 0.01, f'pairing halves the SE: ratio {ratio:.4f}', covers=[ratio, P.accuracy(SA), P.accuracy(SB), sd_, 0.784, 0.772, 0.012])
key(L14, 'screens.6.widget', ratio)
slip(L14, 'screens.6.widget', 'inv', 1 / ratio)
seA, seB = math.sqrt(0.82 * 0.18 / 1000), math.sqrt(0.16 / 1000)
lv.claim(abs(0.82 - 1.96 * seA - 0.7962) < 5e-5 and abs(0.82 + 1.96 * seA - 0.8438) < 5e-5 and abs(0.8 - 1.96 * seB - 0.7752) < 5e-5 and abs(0.8 + 1.96 * seB - 0.8248) < 5e-5,
         'trap intervals 0.7962 to 0.8438 and 0.7752 to 0.8248 overlap', covers=[0.7962, 0.8438, 0.7752, 0.8248])
runs = [0.818, 0.824, 0.815, 0.826, 0.817]
srun = two('run-to-run sd', float(np.std(runs, ddof=1)), math.sqrt(sum((x - 0.82) ** 2 for x in runs) / 4), covers=[0.0047, 0.004743] + runs)
key(L14, 'screens.8.widget', srun / math.sqrt(5))
slip(L14, 'screens.8.widget', 'sd', srun)
slip(L14, 'screens.8.widget', 'byn', srun / 5)
lv.claim(abs(srun / math.sqrt(5) - 0.0021) < 5e-5, 'five-run SE 0.0021', covers=[srun / math.sqrt(5), 0.7])
two('identical models: SE 0 and z 0', P.paired_diff([1] * 790 + [0] * 210, [1] * 790 + [0] * 210)[1], 0.0, covers=[0.0])
lv.claim(abs(math.sqrt(2 * 0.79 * 0.21 / 1000) - 0.0182) < 5e-5, 'independent SE for two identical sheets 0.0182', covers=[0.0182, 0.79, 790, 210])
ztr = two('transfer paired z', 0.9 / (3.1 / math.sqrt(60)), 0.9 / (3.1 / np.sqrt(60)), covers=[0.9, 3.1, 0.4002, 7.746])
lv.claim(abs(3.1 / math.sqrt(60) - 0.4002) < 5e-5 and abs(math.sqrt(60) - 7.746) < 5e-4, 'transfer working 3.1/7.746 = 0.4002')
key(L14, 'screens.11.widget', ztr)
ztu = 0.9 / math.sqrt(36 / 60 + 36 / 60)
slip(L14, 'screens.11.widget', 'indep', ztu)
slip(L14, 'screens.11.widget', 'nosqrt', 0.9 / 3.1)
lv.claim(abs(ztu - 0.82) < 0.005, 'transfer independent z 0.82', covers=[ztu, 36, 60])
key(L14, 'quiz.0.widget', (30 - 15) ** 2 / 45)
slip(L14, 'quiz.0.widget', 'n', 225 / 500)
lv.claim(225 / 45 == 5.0 and 3.84 < 5.0 and abs(stats.chi2.ppf(0.95, 1) - 3.84) < 0.005, 'quiz: 225/45 = 5.0 > 3.84', covers=[225, 45, 3.84, 5.0, 30, 15])
key(L14, 'quiz.1.widget', 0.015 / 0.006)
slip(L14, 'quiz.1.widget', 'inv', 0.006 / 0.015)
lv.claim(abs(0.015 / 0.006 - 2.5) < 1e-12, 'quiz: 0.015/0.006 = 2.50', covers=[0.006])
LIT('2/45', why='the square in (30 - 15)^2/45 read as a fraction; the statistic 5.0 is checked above')

lv.shown_route(L14, 'screens[2]', lambda v: math.sqrt(v / 1000), (0.0997,), exact_inputs=(99.6 / 999,))
lv.shown_route(L14, 'screens[3]', lambda g, s_: g / s_, (0.02, 0.01754), exact_inputs=(0.02, se_u))
lv.shown_route(L14, 'screens[6]', lambda a, b: a / b, (0.00927, 0.01858), exact_inputs=(sse, sus))
lv.shown_route(L14, 'screens[8]', lambda sd: sd / math.sqrt(5), (0.0047,), exact_inputs=(srun,))
lv.shown_route(L14, 'screens[11]', lambda m, s_: m / s_, (0.9, 0.4002), exact_inputs=(0.9, 3.1 / math.sqrt(60)))

# ======================= l15: has it seen the test? =======================
L15 = 'l15-has-it-seen-the-test'
T = 'the quarterly report shows revenue rose eight per cent while costs fell'
TR = 'analysts said the quarterly report shows revenue rose eight per cent in the period'
for n, want in ((3, 0.7), (5, 0.625), (8, 0.4), (1, 0.75), (2, 8 / 11)):
    two(f'planner overlap at n = {n}', share_a(T, TR, n), share_b(T, TR, n), covers=[share_a(T, TR, n)])
    lv.claim(close(share_a(T, TR, n), want), f'n = {n}: {want}')
lv.claim(len(P.ngrams(P.words(T), 3)) == 10 and len(P.ngrams(P.words(T), 5)) == 8 and len(P.ngrams(P.words(T), 8)) == 5, 'counts 10, 8, 5 of 3-, 5-, 8-grams', covers=[0.70, 0.40])
lv.claim(len(P.words(T)) == 12 and len(P.words(TR)) == 14, 'the question has 12 words, the training line 14', covers=[12])
key(L15, 'screens.1.widget', 0.625)
slip(L15, 'screens.1.widget', 'words', 9 / 12)
slip(L15, 'screens.1.widget', 'all', 5 / 10)
key(L15, 'screens.2.widget', 0.7)
slip(L15, 'screens.2.widget', 'words', 9 / 12)
slip(L15, 'screens.2.widget', 'nine', 7 / 9)
key(L15, 'screens.3.widget', 0.4)
slip(L15, 'screens.3.widget', 'one', 1 / 5)
slip(L15, 'screens.3.widget', 'words', 9 / 12)
w15 = F(L15)['screens'][5]['widget']
ns15 = {}
exec(w15['prelude'], ns15)
TRAIN, ITEMS = ns15['TRAIN'], ns15['ITEMS']
EDGE = 'the board approved a buyback in the period'
for n in (1, 2, 3, 5):
    two(f'edge overlap at n = {n}', share_a(EDGE, TRAIN, n), share_b(EDGE, TRAIN, n), covers=[share_a(EDGE, TRAIN, n)])
key(L15, 'screens.4.widget', 2 / 6)
slip(L15, 'screens.4.widget', 'words', 1.0)
slip(L15, 'screens.4.widget', 'one', 1 / 6)
spl = P.split_by_contamination(ITEMS, TRAIN, 5, 0.5)
flag = [share_b(t, TRAIN, 5) >= 0.5 for t, _ in ITEMS]
splb = (np.mean([r for (t, r), f in zip(ITEMS, flag) if not f]), np.mean([r for (t, r), f in zip(ITEMS, flag) if f]))
two('planted split: clean score', spl[0], float(splb[0]), covers=[0.5])
two('planted split: contaminated score', spl[1], float(splb[1]), covers=[1.0])
lv.claim(sum(flag) == 4 and len(ITEMS) == 10, 'four of the 10 planted questions flagged at n = 5', covers=[10, 4, 6])
two('the item at exactly one half', share_a(ITEMS[3][0], TRAIN, 5), share_b(ITEMS[3][0], TRAIN, 5), covers=[0.5])
key(L15, 'screens.6.widget', (0.75 * 200 - 0.95 * 40) / 160)
slip(L15, 'screens.6.widget', 'all', 0.75)
slip(L15, 'screens.6.widget', 'diff', 0.95 - 0.75)
lv.claim(0.75 * 200 == 150 and abs(0.95 * 40 - 38) < 1e-9 and 150 - 38 == 112 and 112 / 160 == 0.7, 'clean subset: (150 - 38)/160 = 112/160', covers=[150, 38, 112, 160, 200, 40, 0.95, 0.75])
r7a = share_a('Which company reported the largest rise in operating margin last quarter?', 'Q12. which company reported the largest rise in operating margin last quarter', 5)
r7b = share_a('By how much did the central bank raise its policy rate in March?', 'how much did the Central Bank raise its policy rate in March', 5)
two('trap row 1 overlap', r7a, share_b('Which company reported the largest rise in operating margin last quarter?', 'Q12. which company reported the largest rise in operating margin last quarter', 5), covers=[r7a])
two('trap row 2 overlap', r7b, share_b('By how much did the central bank raise its policy rate in March?', 'how much did the Central Bank raise its policy rate in March', 5), covers=[r7b, 0.89])
p50 = two('0.99^50', 0.99 ** 50, float(stats.binom.pmf(0, 50, 0.01)), covers=[0.99 ** 50, 0.01, 50, 0.99])
key(L15, 'screens.8.widget', p50)
slip(L15, 'screens.8.widget', 'exp', 50 * 0.01)
slip(L15, 'screens.8.widget', 'one', 0.99)
lv.claim(abs((6 * 11 + 2 * 2) / 8 - 8.75) < 1e-12, 'transfer: (6 x 11 + 2 x 2)/8 = 8.75', covers=[8.75, 11, 2])
LIT('30 random characters', why='an illustrative length in a hint, not a computed figure')
sev = math.sqrt(0.95 * 0.05 / 500)
lv.claim(max(sev, math.sqrt(0.71 * 0.29 / 500)) < 0.021 and 0.24 / 0.021 > 10, 'hook: each SE under 0.021, the gap 0.24 over ten of them', covers=[0.021, 0.24, 0.95, 0.71])
key(L15, 'quiz.0.widget', 15 - 6 + 1)
slip(L15, 'quiz.0.widget', 'words', 15)
slip(L15, 'quiz.0.widget', 'off', 15 - 6)
key(L15, 'quiz.1.widget', (7 - 4 + 1) / (10 - 4 + 1))
slip(L15, 'quiz.1.widget', 'words', 7 / 10)
lv.claim(abs(4 / 7 - 0.571) < 5e-4, 'quiz: 4/7 = 0.571', covers=[0.571])

# ======================= l16: judges and many benchmarks =======================
L16 = 'l16-judges-and-many-benchmarks'
BEN = []
for b in range(10):
    a_, b_ = P.make_paired(1000, 0.70 + {2: 0.06, 6: 0.07}.get(b, 0.0), 0.70, 0.8, 120 + b)
    m_ = P.paired_diff(a_, b_)
    two(f'benchmark {b + 1} paired z', m_[2], paired_b(a_, b_)[2], covers=[m_[2]])
    BEN.append(m_)
bars = F(L16)['screens'][0]['canvas']
lv.claim(all(abs(bars['state']['values'][str(i + 1)] - BEN[i][0]) < 5e-4 for i in range(10)), 'gain bars are the seeded gains')
lv.claim(all(abs(e['y'] - (BEN[int(e['x']) - 1][0] + s * 1.96 * BEN[int(e['x']) - 1][1])) < 1e-9 for e, s in zip(bars['params']['exact'], [-1, 1] * 10)), 'error-bar dashes are gain ± 1.96 SE')
zbar = F(L16)['screens'][1]['canvas']['state']['values']
lv.claim(all(abs(zbar[str(i + 1)] - BEN[i][2]) < 0.005 for i in range(10)), 'z bars are the seeded z', covers=[round(x[2], 2) for x in BEN])
zb = two('Bonferroni bar for 10 tests', float(nd.isf(0.0025)), P.NormalDist().inv_cdf(1 - 0.0025), covers=[2.81])
nwin = sum(b_[0] - 1.96 * b_[1] > 0 for b_ in BEN)
key(L16, 'screens.0.widget', nwin)
slip(L16, 'screens.0.widget', 'two', sum(abs(b_[2]) > zb for b_ in BEN))
slip(L16, 'screens.0.widget', 'pos', sum(b_[0] > 0 for b_ in BEN))
lv.claim(nwin == 3 and abs(BEN[1][2] - 2.31) < 0.005, 'three wins; benchmark 2 at z = 2.31 is planted noise', covers=[2.31])
key(L16, 'screens.1.widget', sum(abs(b_[2]) > zb for b_ in BEN))
slip(L16, 'screens.1.widget', 'three', sum(abs(b_[2]) > 1.96 for b_ in BEN))
fe = two('family error, 20 at 5%', P.family_error(0.05, 20), 1 - float(stats.binom.pmf(0, 20, 0.05)), covers=[fe_ := P.family_error(0.05, 20), 20, 0.05])
key(L16, 'screens.2.widget', fe)
slip(L16, 'screens.2.widget', 'sum', 20 * 0.05)
slip(L16, 'screens.2.widget', 'one', 0.05)
slip(L16, 'screens.2.widget', 'none', 0.95 ** 20)
lv.claim(abs(0.95 ** 20 - 0.3585) < 5e-5, '0.95^20 = 0.3585', covers=[0.3585])
key(L16, 'screens.3.widget', 0.05 / 20)
slip(L16, 'screens.3.widget', 'times', 0.05 * 20)
slip(L16, 'screens.3.widget', 'same', 0.05)
z20 = two('Bonferroni bar for 20 tests', float(nd.isf(0.00125)), P.NormalDist().inv_cdf(1 - 0.00125), covers=[3.02, 0.00125])
PV = [0.2, 0.004, 0.9, 0.035, 0.6, 0.03, 0.7, 0.5]
bh_a = P.benjamini_hochberg(PV, 0.1)
bh_b = list(multipletests(PV, alpha=0.1, method='fdr_bh')[0])
lv.claim(bh_a == bh_b and sum(bh_a) == 3, 'BH at q = 0.1 keeps 3 (module = statsmodels)', covers=[3, 0.1, 0.004, 0.03, 0.035] + PV)
lv.claim(P.bonferroni(PV, 0.1) == list(multipletests(PV, alpha=0.1, method='bonferroni')[0]) and sum(P.bonferroni(PV, 0.1)) == 1, 'Bonferroni at 0.1/8 keeps 1', covers=[0.0125])
lv.claim([round(0.1 * k / 8, 4) for k in range(1, 9)] == [float(r[2]) for r in F(L16)['screens'][4]['canvas']['params']['rows']], 'BH bars kq/m in the table', covers=[0.1 * k / 8 for k in range(1, 9)])
key(L16, 'screens.4.widget', 3)
slip(L16, 'screens.4.widget', 'stop', 1)
slip(L16, 'screens.4.widget', 'all', 8)
lv.claim(0.03 > 0.025 and 0.035 <= 0.0375, 'rank 2 fails, rank 3 passes', covers=[0.025, 0.0375])
key(L16, 'screens.6.widget', (0.70 + 1 - 0.60) / 2)
slip(L16, 'screens.6.widget', 'one', 0.70)
slip(L16, 'screens.6.widget', 'noflip', (0.70 + 0.60) / 2)
lv.claim(abs(0.70 - 0.55 - 0.15) < 1e-12, 'the slot adds 0.15', covers=[0.15, 0.6, 0.4, 0.55])
se16 = math.sqrt(0.25 / 1000)
infl = two('selection inflation, 20 checkpoints', P.selection_inflation(20, 0.0158), 0.0158 * float(np.sqrt(2 * np.log(20))), covers=[0.0158 * math.sqrt(2 * math.log(20)), 0.0158])
fac = two('sqrt(2 ln 20)', math.sqrt(2 * math.log(20)), float(np.sqrt(-2 * np.log(1 / 20))), covers=[2.4477, 2.45])
key(L16, 'screens.7.widget', infl)
slip(L16, 'screens.7.widget', 'se', 0.0158)
slip(L16, 'screens.7.widget', 'factor', fac)
lv.claim(abs(se16 - 0.0158) < 5e-5, 'SE 0.0158 is sqrt(0.25/1000) rounded')
key(L16, 'screens.9.widget', 0.01)
slip(L16, 'screens.9.widget', 'indep', 1 - 0.99 ** 5)
slip(L16, 'screens.9.widget', 'bound', 0.05)
best = two('best of 200 over 4 years', math.sqrt(2 * math.log(200)) / 2, float(np.sqrt(2 * np.log(200)) / np.sqrt(4)), covers=[math.sqrt(2 * math.log(200)) / 2, 3.2552, 200, 1.6])
key(L16, 'screens.11.widget', best)
slip(L16, 'screens.11.widget', 'nosqrt', 2 * best)
slip(L16, 'screens.11.widget', 'byt', best / 2)
key(L16, 'quiz.0.widget', P.family_error(0.05, 10))
slip(L16, 'quiz.0.widget', 'sum', 10 * 0.05)
lv.claim(abs(0.95 ** 10 - 0.5987) < 5e-5, '0.95^10 = 0.5987', covers=[0.5987, 0.4013])
key(L16, 'quiz.1.widget', 0.05 / 25)
slip(L16, 'quiz.1.widget', 'times', 0.05 * 25)
lv.claim(abs(0.05 / 25 - 0.002) < 1e-15, 'quiz: 0.05/25 = 0.002', covers=[25, 0.002])

lv.shown_route(L16, 'screens[7]', lambda se, f: se * f, (0.0158, 2.4477), exact_inputs=(0.0158, fac))
lv.shown_route(L16, 'screens[11]', lambda x, t: x / t, (3.2552, 2), exact_inputs=(math.sqrt(2 * math.log(200)), 2))
# the rule is a ceiling: the expected best of N normals sits below sqrt(2 ln N) (quadrature and a seeded simulation)
EM = {}
for N_, mc_tol in ((12, 0.01), (20, 0.01), (50, 0.01), (200, 0.01)):
    EM[N_] = two(f'expected best of {N_} normals (quadrature vs seeded simulation)', emax(N_), emax_mc(N_), 0.004, covers=[emax(N_)])
    lv.claim(EM[N_] < math.sqrt(2 * math.log(N_)), f'E[max of {N_}] = {EM[N_]:.3f} is under sqrt(2 ln {N_}) = {math.sqrt(2 * math.log(N_)):.3f}: a ceiling, not "about"')
lv.claim(abs(EM[12] - 1.63) < 0.005 and abs(EM[20] - 1.87) < 0.005 and abs(EM[50] - 2.25) < 0.005 and abs(EM[200] - 2.75) < 0.005, 'expected best of 12, 20, 50, 200: 1.63, 1.87, 2.25, 2.75', covers=[1.63, 1.87, 2.25, 2.75])
# l16 s7 and s11 (finding 11): the average best sits under the bound; the best beats the bound in about one draw in nine at 200
lv.claim(round(EM[20], 1) == 1.9 and round(0.0158 * EM[20], 4) == 0.0295 and round(EM[200] / 2, 2) == 1.37,
         f'average best: {EM[20]:.4f} SE for 20 (0.0158 x it = {0.0158 * EM[20]:.5f}); best Sharpe of 200 over 4 years {EM[200] / 2:.4f}',
         covers=[1.9, 0.0295, 1.37, 2.45])
_pb = 1 - nd.cdf(math.sqrt(2 * math.log(200))) ** 200
_pbmc = float((np.random.default_rng(12).standard_normal((100000, 200)).max(axis=1) > math.sqrt(2 * math.log(200))).mean())
lv.claim(round(1 / _pb) == 9 and abs(_pb - _pbmc) < 0.005, f'the best of 200 beats the bound with chance {_pb:.4f} (simulation {_pbmc:.4f}): one time in nine')
LIT('nine', why='one over the chance the best of 200 normals beats sqrt(2 ln 200), checked above')

# ======================= review-4 =======================
R = 'review'
r1 = two('review SE 0.65 on 800', math.sqrt(0.65 * 0.35 / 800), se_b([1] * 520 + [0] * 280), covers=[0.65, 0.35, 800, 0.2275, 0.000284])
key(R, 'items.0.widget', r1)
slip(R, 'items.0.widget', 'var', 0.65 * 0.35 / 800)
slip(R, 'items.0.widget', 'one', math.sqrt(0.65 * 0.35))
key(R, 'items.1.widget', 900 / P.design_effect(3, 0.5))
slip(R, 'items.1.widget', 'raw', 900)
slip(R, 'items.1.widget', 'docs', 300)
key(R, 'items.2.widget', (45 - 25) ** 2 / 70)
slip(R, 'items.2.widget', 'n', 400 / 1500)
slip(R, 'items.2.widget', 'gap', 20)
two('review McNemar via statsmodels', (45 - 25) ** 2 / 70, mcn_b(*P.from_table(1000, 45, 25, 430))[0], covers=[400 / 70, 1500, 70, 3.84, 25])
LIT('2/70', why='the square in (45 - 25)^2/70 read as a fraction; the statistic 5.71 is checked above')
ar, br = P.from_table(400, 30, 20, 50)
rz = two('review paired z', P.paired_diff(ar, br)[2], paired_b(ar, br)[2], covers=[P.paired_diff(ar, br)[1], P.paired_diff(ar, br)[2], 49.8, 0.0998, 0.2, 499])
key(R, 'items.3.widget', rz)
slip(R, 'items.3.widget', 'nobar', 0.02 / math.sqrt(50 / 499 / 500))
key(R, 'items.5.widget', 5 / 9)
slip(R, 'items.5.widget', 'words', 10 / 14)
slip(R, 'items.5.widget', 'off', 4 / 8)
two('review 6-gram share', share_a(' '.join(f'w{i}' for i in range(14)), ' '.join(f'w{i}' for i in range(10)) + ' other text', 6), 5 / 9, covers=[0.556, 14])
key(R, 'items.6.widget', 0.95 ** 20)
slip(R, 'items.6.widget', 'exp', 20 * 0.05)
slip(R, 'items.6.widget', 'fam', 1 - 0.95 ** 20)
PVR = [0.001, 0.012, 0.02, 0.04, 0.3, 0.8]
lv.claim(P.benjamini_hochberg(PVR, 0.05) == list(multipletests(PVR, alpha=0.05, method='fdr_bh')[0]), 'review BH = statsmodels', covers=PVR + [0.05 * k / 6 for k in range(1, 5)])
key(R, 'items.7.widget', sum(P.benjamini_hochberg(PVR, 0.05)))
slip(R, 'items.7.widget', 'bon', sum(P.bonferroni(PVR, 0.05)))
slip(R, 'items.7.widget', 'raw', sum(p < 0.05 for p in PVR))
r9 = two('review selection inflation, 50 prompts', P.selection_inflation(50, 0.012), 0.012 * float(np.sqrt(2 * np.log(50))), covers=[2.797, 0.012])
key(R, 'items.8.widget', r9)
slip(R, 'items.8.widget', 'se', 0.012)
slip(R, 'items.8.widget', 'noroot2', 0.012 * math.sqrt(math.log(50)))
key(R, 'items.9.widget', (0.62 + 1 - 0.58) / 2)
slip(R, 'items.9.widget', 'one', 0.62)
slip(R, 'items.9.widget', 'noflip', (0.62 + 0.58) / 2)
lv.claim(abs(1 - 0.58 - 0.42) < 1e-12, 'review: B first at 0.58 leaves A 0.42', covers=[0.58, 0.42])

lv.shown_route(R, 'items[0]', lambda v, n: math.sqrt(v / n), (0.2275, 800), exact_inputs=(0.65 * 0.35, 800))
lv.shown_route(R, 'items[3]', lambda se: 0.02 / se, (0.014128,), exact_inputs=(P.paired_diff(ar, br)[1],))
lv.shown_route(R, 'items[8]', lambda se, f: se * f, (0.012, 2.797), exact_inputs=(0.012, math.sqrt(2 * math.log(50))))

# ======================= homework-4 =======================
HW = 'homework'
w1 = F(HW)['items'][0]['widget']
nh = {}
exec(w1['prelude'], nh)
for tag in ('1', '2'):
    a_, b_, c_, tr_, q_ = (nh[k + tag] for k in ('A', 'B', 'C', 'TR', 'Q'))
    rA = P.eval_report(a_, b_, c_, tr_, q_)
    two(f'homework set {tag}: clustered SE of A (module vs statsmodels)', rA['se_a'], cl_sm(a_, c_), 1e-8)
    two(f'homework set {tag}: clustered SE of B (module vs NumPy)', rA['se_b'], cl_b(b_, c_))
    two(f'homework set {tag}: paired SE', rA['se_diff'], paired_b(a_, b_)[1])
    two(f'homework set {tag}: McNemar p', rA['p_mcnemar'], mcn_b(a_, b_)[1])
    clean = [i for i, t in enumerate(q_) if share_b(t, tr_, 5) < 0.5]
    two(f'homework set {tag}: clean gap', rA['diff_clean'], float(np.mean([a_[i] - b_[i] for i in clean])))
    if tag == '1':
        R1, n1 = rA, len(q_)
        lv.claim(len(q_) - len(clean) == 10, 'set 1: ten questions flagged')
    else:
        lv.claim(any(share_b(t, tr_, 5) == 0.5 for t in q_), 'set 2 holds a question at exactly one half')
        n2 = len(q_)
lv.claim(n1 == 60 and n2 == 32, 'planted sets of 60 and 32 questions', covers=[60, 32])
lv.claim(abs(R1['diff'] - 0.1167) < 5e-5 and abs(R1['p_mcnemar'] - 0.0348) < 5e-5 and abs(R1['diff_clean'] - 0.06) < 1e-12, 'homework feedback figures', covers=[R1['diff'], R1['p_mcnemar'], R1['diff_clean']])
rows_h2 = [(r[0], float(r[1]), float(r[2])) for r in F(HW)['items'][1]['canvas']['params']['rows']]
nh2 = {}
exec(F(HW)['items'][1]['widget']['prelude'], nh2)
lv.claim([(n, round(g, 3), round(s, 3)) for n, g, s in nh2['ROWS']] == rows_h2, 'BH table shows ROWS', covers=[x for r in rows_h2 for x in r[1:]])
pv2 = [2 * nd.sf(abs(g / s)) for _, g, s in nh2['ROWS']]
lv.claim(all(close(p, math.erfc(abs(g / s) / math.sqrt(2))) for p, (_, g, s) in zip(pv2, nh2['ROWS'])), 'erfc p equals 2 x normal tail')
kept = [r[0] for r, k in zip(nh2['ROWS'], multipletests(pv2, alpha=0.1, method='fdr_bh')[0]) if k]
lv.claim(kept == ['Bench A', 'Bench B', 'Bench C', 'Bench E', 'Bench G'], f'BH at 0.1 keeps {kept}')
deffh = 1 + 3 * 0.25
seh = two('homework clustered SE from the design effect', math.sqrt(0.21 / 1200 * deffh), math.sqrt(0.7 * 0.3 / 1200) * math.sqrt(deffh), covers=[1.75, 0.21, 1200, 0.000175, 0.7, 0.25])
key(HW, 'items.4.widget', seh)
slip(HW, 'items.4.widget', 'naive', math.sqrt(0.21 / 1200))
slip(HW, 'items.4.widget', 'var', math.sqrt(0.21 / 1200) * 1.75)
lv.claim(abs(math.sqrt(0.8 * 0.2 / 600) - 0.016) < 5e-4 and abs(fe - 0.64) < 0.005, 'model answer: 0.016 at 0.8 on 600; 0.64 family error', covers=[0.016, 0.64, 600])
LIT('13-word', why='the window length named in the question, not a computed figure')
LIT('13 words', why='the window length named in the question, not a computed figure')

lv.shown_route(HW, 'items[4]', lambda v, dd: math.sqrt(v * dd), (0.000175, 1.75), exact_inputs=(0.21 / 1200, deffh))

# ======================= problems-4 =======================
PR = 'problems'
pa, pb = P.from_table(1330, 150, 90, 430)
lv.claim(abs(P.accuracy(pa) - 0.74) < 1e-12 and abs(P.accuracy(pb) - 0.71) < 1e-12, 'a 2,000-question table with A 0.74 and B 0.71', covers=[0.74, 0.71, 2000, 150, 90, 15])
key(PR, 'items.0.parts.0.widget', math.sqrt(0.74 * 0.26 / 2000))
slip(PR, 'items.0.parts.0.widget', 'var', 0.74 * 0.26 / 2000)
lv.claim(abs(0.74 * 0.26 - 0.1924) < 1e-12 and abs(0.1924 / 2000 - 0.0000962) < 1e-12, 'problem 1: 0.1924/2000 = 0.0000962', covers=[0.1924, 0.0000962, 0.26])
key(PR, 'items.0.parts.1.widget', P.paired_diff(pa, pb)[0])
slip(PR, 'items.0.parts.1.widget', 'disc', 60 / 240)
slip(PR, 'items.0.parts.1.widget', 'count', 150 - 90)
pz = two('problem 1 paired z', P.paired_diff(pa, pb)[2], paired_b(pa, pb)[2], covers=[P.paired_diff(pa, pb)[1], P.paired_diff(pa, pb)[2], 238.2, 0.11916, 240, 1999, 60, 0.03])
key(PR, 'items.0.parts.2.widget', pz)
slip(PR, 'items.0.parts.2.widget', 'indep', 0.03 / P.unpaired_se(pa, pb))
zc = two('Bonferroni bar for 15 tests', float(nd.isf(0.05 / 30)), P.NormalDist().inv_cdf(1 - 0.05 / 30), covers=[2.94, 0.0033])
zu1 = 0.03 / P.unpaired_se(pa, pb)
lv.claim(pz > zc and abs(1.96 * 15 - 29.4) < 1e-9 and zu1 < zc, f'paired z clears the bar; unpaired z {zu1:.2f} does not', covers=[29.4, 3.89, zu1])
sp = two('problem 2 share', share_a(' '.join(f'u{i}' for i in range(13)), ' '.join(f'u{i}' for i in range(11)) + ' x', 5), 7 / 9, covers=[7 / 9, 13, 11, 9])
key(PR, 'items.1.parts.0.widget', 7 / 9)
slip(PR, 'items.1.parts.0.widget', 'words', 11 / 13)
slip(PR, 'items.1.parts.0.widget', 'seven', 7 / 13)
pc = (0.78 * 600 - 0.9 * 90) / 510
key(PR, 'items.1.parts.1.widget', pc)
slip(PR, 'items.1.parts.1.widget', 'all', 0.78)
slip(PR, 'items.1.parts.1.widget', 'flag', 0.9)
lv.claim(abs(0.78 * 600 - 468) < 1e-9 and abs(0.9 * 90 - 81) < 1e-9 and abs(pc - 387 / 510) < 1e-12, 'problem 2: (468 - 81)/510 = 387/510', covers=[468, 81, 387, 510, 0.78, pc, 0.90])
pse = two('problem 2 clean SE', math.sqrt(pc * (1 - pc) / 510), se_b([1] * 387 + [0] * 123), covers=[math.sqrt(pc * (1 - pc) / 510), 0.2412, 1.96 * math.sqrt(pc * (1 - pc) / 510)])
key(PR, 'items.1.parts.2.widget', pse)
slip(PR, 'items.1.parts.2.widget', 'all', math.sqrt(0.78 * 0.22 / 600))
lv.claim(abs(pc - 0.76) < 0.005 and abs(1.96 * pse - 0.04) < 0.005, 'headline 0.76 ± 0.04', covers=[0.76, 0.04])
deb = (0.66 + 1 - 0.48) / 2
key(PR, 'items.2.parts.0.widget', deb)
slip(PR, 'items.2.parts.0.widget', 'one', 0.66)
slip(PR, 'items.2.parts.0.widget', 'noflip', (0.66 + 0.48) / 2)
lv.claim(abs(1 - 0.48 - 0.52) < 1e-12, 'problem 3: 1 - 0.48 = 0.52', covers=[0.52, 0.48, 0.66, 0.59])
dse = two('problem 3 SE', math.sqrt(0.59 * 0.41 / 400), se_b([1] * 236 + [0] * 164), covers=[math.sqrt(0.59 * 0.41 / 400), 0.41, 400])
key(PR, 'items.2.parts.1.widget', dse)
slip(PR, 'items.2.parts.1.widget', 'var', 0.59 * 0.41 / 400)
pin = two('problem 3 inflation, 50 prompts', P.selection_inflation(50, dse), dse * float(np.sqrt(2 * np.log(50))), covers=[P.selection_inflation(50, dse), 2.7971, 2.80, 50])
key(PR, 'items.2.parts.2.widget', pin)
slip(PR, 'items.2.parts.2.widget', 'factor', math.sqrt(2 * math.log(50)))
slip(PR, 'items.2.parts.2.widget', 'se', dse)
zl = (deb - pin - 0.5) / dse
lv.claim(zl < 2 and abs(zl - 0.86) < 0.005 and abs((0.59 - 0.5) / dse - 3.66) < 0.005, f'after the ceiling {deb - pin:.4f} is {zl:.2f} SE above 0.5; uninflated 3.66', covers=[zl, deb - pin, 0.5212, 0.521, 0.86, 3.66, 2])
zexp = (deb - EM[50] * dse - 0.5) / dse
lv.claim(zexp < 2 and abs(zexp - 1.41) < 0.005, f'even the expected best of 50 ({EM[50]:.3f} SE) leaves {zexp:.2f} SE above 0.5: the answer is No on either route', covers=[zexp, 1.41, 2.25])
lv.shown_route(PR, 'items[0].parts[2]', lambda d_, s_: d_ / s_, (0.03, 0.00772), exact_inputs=(0.03, P.paired_diff(pa, pb)[1]))
lv.shown_route(PR, 'items[1].parts[2]', lambda p, n: math.sqrt(p * (1 - p) / n), (0.7588, 510), exact_inputs=(pc, 510))
lv.shown_route(PR, 'items[2].parts[1]', lambda p: math.sqrt(p * (1 - p) / 400), (0.59,), exact_inputs=(0.59,))
lv.shown_route(PR, 'items[2].parts[2]', lambda se, f: se * f, (0.0246, 2.7971), exact_inputs=(dse, math.sqrt(2 * math.log(50))))


# ======================= code widgets =======================
def judge(a, ex, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def cl(x, yv):
        x, yv = flat(x), flat(yv)
        if isinstance(x, dict) or isinstance(yv, dict):
            return isinstance(x, dict) and isinstance(yv, dict) and set(x) == set(yv) and all(cl(x[k], yv[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(yv, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(yv, (list, tuple)) and len(x) == len(yv) and all(cl(p, q) for p, q in zip(x, yv))
        try:
            if isinstance(x, float) and isinstance(yv, float) and math.isnan(x) and math.isnan(yv):
                return True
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
            t = c.get('tol')
            ok = judge(eval(c['call'], ns), eval(c['expect'], {'nan': float('nan')}), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
        except Exception:
            ok = False
        if not ok:
            return i + 1
    return 0


def check_expects(w, lab):
    """Route B for the hidden tests' expected values: the module (route A) rebuilt them; here the model solution's own
    results must equal them, and for the shared functions the module must agree too."""
    ns = {'__name__': '__zq__'}
    exec(ZQ_LIB, ns)
    exec((w.get('prelude') or '') + '\n', ns)
    exec(w['solution'], ns)
    for i, c in enumerate(w['tests']):
        if c.get('setup'):
            exec(c['setup'], ns)
        got = eval(c['call'], ns)
        exp = eval(c['expect'], {'nan': float('nan')})
        lv.claim(judge(got, exp, c.get('compare', 'isclose')), f'{lab} test {i + 1}: {c["call"][:60]} = {c["expect"][:40]}')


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
        check_expects(w, lab)
        for mu in w.get('mutants', []):
            nm += 1
            got = first_fail(w, mu['source'])
            lv.claim(got == mu['test'], f'{lab}: mutant "{mu["symptom"][:48]}" first fails test {mu["test"]} (got {got})')
        for c in w['tests'] + w.get('examples', []):
            lv._cover(c.get('expect', ''), c.get('call', ''))
        lv._cover(w.get('how', ''))
# the module's own functions against the lesson solutions on the same tests
for fid, path, fns in ((L13, 6, ('accuracy_se', 'clustered_se', 'questions_needed')), (L14, 5, ('paired_diff', 'mcnemar', 'unpaired_se')),
                       (L15, 5, ('ngrams', 'overlap_share', 'split_by_contamination')), (L16, 5, ('family_error', 'bonferroni', 'benjamini_hochberg', 'selection_inflation'))):
    w = F(fid)['screens'][path]['widget']
    ns = {'__name__': '__zq__'}
    exec((w.get('prelude') or '') + '\n', ns)
    for f in fns:
        ns[f] = getattr(P, f)
    ok = all(judge(eval(c['call'], ns), eval(c['expect'], {'nan': float('nan')}), c.get('compare', 'isclose')) for c in w['tests'])
    lv.claim(ok, f'{fid}: post_ops_l4 passes the hidden tests of screen {path}')
h1w = F(HW)['items'][0]['widget']
nsr = {'__name__': '__zq__'}
exec(h1w['prelude'], nsr)
nsr['report'] = P.eval_report
exec(h1w['tests'][8]['setup'], nsr)
lv.claim(all(judge(eval(c['call'], nsr), eval(c['expect'], {'nan': float('nan')}), c.get('compare', 'isclose')) for c in h1w['tests']), 'post_ops_l4.eval_report passes the homework tests')
print(f'code widgets {nw}, mutants {nm}')
lv.claim(os.path.getsize(os.path.join(DATA, 'post_ops_l4.py')) < 262144, 'post_ops_l4.py under 256 KB')
lv.check_wrongs()
lv.check_slips()
lv.report()
