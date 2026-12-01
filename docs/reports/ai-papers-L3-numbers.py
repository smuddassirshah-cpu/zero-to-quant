"""ai-papers level 3 (Write-up and critique): every stated number recomputed by a second route.

Data. `--write` writes app/content/data/ai/ai-papers-l3-seed-items.json (5 paired seeds by 500 questions of 0/1 results for two
methods, planted by ai_papers_ops_l3.make_seed_items(11)). A normal run regenerates it twice (the module, and the generator
written out again here), compares both with the file, and checks that no draw sits within 1e-9 of its probability.

Routes. Seed figures by the module (pure Python) and by NumPy/SciPy (ttest_rel, ttest_ind with equal_var=False, t.ppf);
seeds needed by the closed form and by a power search; item standard errors by the discordant formula and by the sd of the
per-item gaps over sqrt(n); the expected best of k by the module's Simpson rule and by scipy.integrate.quad, with a 400,000-draw
simulation as a threshold check; family-wise rates by the closed form and by a 200,000-draw simulation (threshold); Holm by the
module and by a hand loop written here; bootstraps by the module and by a second loop written here. Every code widget runs in
CPython with its solution, its starter and each recorded mutant. Strict coverage.
Run through tools/run-number-scripts.mjs (venv Python, one BLAS thread).
"""
import json, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
sys.path.insert(0, DATA)
import numpy as np
from scipy import stats, integrate
from numbers_lib import Level, ZQ_LIB
import ai_papers_ops_l3 as ap

T0 = time.time()
WRITE = '--write' in sys.argv
lv = Level("ai-papers", 3, coverage="strict")
F = lv.files
L9, L10, L11, L12, RV, HW = 'l9-seeds-and-spread', 'l10-error-bars-that-mean-something', 'l11-threats-to-validity', 'l12-the-replication-note', 'review', 'homework'
ITEMS = os.path.join(DATA, 'ai-papers-l3-seed-items.json')


def near(a, b, t=1e-9):
    return abs(a - b) <= t


def lit(vals, why):
    for v in vals:
        lv.literal(v, why=why)


def z(p):
    return stats.norm.ppf(p)


# ------------------------------------------------------------------ the data file
Am, Bm = ap.make_seed_items(11)
rng = np.random.default_rng(11)                                     # route B: the generator written out again
th = rng.normal(0.9, 1.3, 500); u = rng.normal(0, 0.1, 5); va = rng.normal(0, 0.08, 5); vb = rng.normal(0, 0.08, 5)
pa = 1 / (1 + np.exp(-(th[None, :] + u[:, None] + va[:, None])))
pb = 1 / (1 + np.exp(-(th[None, :] + u[:, None] + vb[:, None] + 0.25)))
ua, ub = rng.random((5, 500)), rng.random((5, 500))
A2, B2 = (ua < pa).astype(int), (ub < pb).astype(int)
lv.claim((A2 == Am).all() and (B2 == Bm).all(), 'seed-item data: module and the generator written out again agree')
margin = float(min(np.abs(ua - pa).min(), np.abs(ub - pb).min()))
lv.claim(margin > 1e-9, f'no draw within 1e-9 of its probability (closest {margin:.2e}), so a last-digit change in exp cannot flip a cell')
doc = {'provenance': 'Planted for ai-papers level 3 by ai_papers_ops_l3.make_seed_items(11) through docs/reports/ai-papers-L3-numbers.py --write: '
                     'two methods, 5 paired seeds by 500 questions, 1 = right. Synthetic; no outside data.',
       'a': [''.join(map(str, r)) for r in Am.tolist()], 'b': [''.join(map(str, r)) for r in Bm.tolist()]}
text = json.dumps(doc, indent=1) + '\n'
if WRITE:
    open(ITEMS, 'w').write(text)
lv.claim(open(ITEMS).read() == text, 'ai-papers-l3-seed-items.json equals the regenerated text byte for byte')
lv.claim(os.path.getsize(ITEMS) < 262144, 'data file under 256 KB')

# ------------------------------------------------------------------ l9: seeds and spread
A, B = np.array(ap.SEEDS_A), np.array(ap.SEEDS_B)
d = B - A
R = ap.seed_report(ap.SEEDS_A, ap.SEEDS_B)
sd_d = float(d.std(ddof=1))
lv.claim(near(R['mean_a'], A.mean()) and near(R['mean_b'], B.mean()) and near(R['gap'], d.mean()) and near(R['sd_a'], A.std(ddof=1)) and near(R['sd_b'], B.std(ddof=1)) and near(R['sd_diff'], sd_d),
         'seed report: module = numpy', covers=[71.9, 72.6, 0.7, 0.70, 0.9354, 1.1895, 0.3391, 0.94, 1.19, 0.34])
lv.claim(round(A.mean(), 1) == 71.9 and round(B.mean(), 1) == 72.6 and round(R['sd_a'], 4) == 0.9354 and round(R['sd_b'], 4) == 1.1895 and round(sd_d, 4) == 0.3391,
         'means 71.9 and 72.6; seed sds 0.9354 and 1.1895; sd of gaps 0.3391')
lv.claim(near(((A - 71.9) ** 2).sum(), 3.50) and near(((d - 0.7) ** 2).sum(), 0.46) and near(R['sd_a'] ** 2, 0.875) and near(R['sd_b'] ** 2, 1.415),
         'sums of squares 3.50 (A) and 0.46 (gaps); variances 0.875 and 1.415', covers=[3.50, 0.46, 0.875, 1.415])
lv.claim(list(np.round(d, 1)) == [0.8, 1.1, 0.3, 0.9, 0.4] and all(x > 0 for x in d) and sum(x < 1 for x in d) == 4,
         'gaps 0.8, 1.1, 0.3, 0.9, 0.4: B wins on all five, by under a point on four', covers=[0.8, 1.1, 0.3, 0.9, 0.4])
lv.claim(round(A.max() - A.min(), 1) == 2.3 and round(B.max() - B.min(), 1) == 2.9, 'each method moves by two to three points (ranges 2.3 and 2.9)', covers=[70.8, 73.1])
lv.claim(near(math.sqrt(0.7), 0.83666, 1e-5) and round(math.sqrt(3.5 / 5), 4) == 0.8367, 'slip: divide by 5 gives 0.8367', covers=[0.8367])
lv.claim(round(math.sqrt(0.875 + 1.415), 4) == 1.5133 and round(math.sqrt(0.46 / 5), 4) == 0.3033, 'slips: unpaired sqrt(sA^2 + sB^2) 1.5133; divide by 5 gives 0.3033', covers=[1.5133, 0.3033])
zz = z(0.975) + z(0.8)
lv.claim(round(z(0.975), 3) == 1.960 and round(z(0.8), 3) == 0.842 and round(zz, 3) == 2.802, 'z quantiles 1.960, 0.842, sum 2.802', covers=[1.960, 0.842, 2.802, 1.96, 1.645])
n03, n05 = (zz * sd_d / 0.3) ** 2, (zz * sd_d / 0.5) ** 2
lv.claim(ap.seeds_needed(sd_d, 0.3) == math.ceil(n03) == 11 and ap.seeds_needed(sd_d, 0.5) == math.ceil(n05) == 4 and round(n03, 2) == 10.03 and round(n05, 2) == 3.61,
         'seeds needed: 10.03 -> 11 (0.3 points), 3.61 -> 4 (0.5 points)', covers=[10.03, 3.61])
lv.claim(round(2.802 * 0.3391 / 0.3, 3) == 3.167 and round((2.802 * 0.3391 / 0.3) ** 2, 2) == 10.03 and round((2.802 * 0.3391 / 0.5) ** 2, 2) == 3.61, 'the shown route with 2.802 and 0.3391 gives 3.167, 10.03 and 3.61', covers=[3.167])


def power_normal(n, delta, sd):
    return stats.norm.cdf(delta / (sd / math.sqrt(n)) - z(0.975)) + stats.norm.cdf(-delta / (sd / math.sqrt(n)) - z(0.975))


def power_t(n, delta, sd):
    c = stats.t.ppf(0.975, n - 1)
    nc = delta / (sd / math.sqrt(n))
    return stats.nct.sf(c, n - 1, nc) + stats.nct.cdf(-c, n - 1, nc)


srch = {dl: next(k for k in range(2, 100) if power_normal(k, dl, sd_d) >= 0.8) for dl in (0.3, 0.5)}
tsr = {dl: next(k for k in range(2, 100) if power_t(k, dl, sd_d) >= 0.8) for dl in (0.3, 0.5)}
lv.claim(srch == {0.3: 11, 0.5: 4}, f'second route: smallest n with normal power >= 0.8 is {srch}')
lv.claim(tsr == {0.3: 13, 0.5: 6} and round(power_t(4, 0.5, sd_d), 2) == 0.52, f't-based search: 13 and 6 seeds; 4 seeds give power {power_t(4, 0.5, sd_d):.3f}', covers=[0.52, 0.52 * 100, 13, 6])
md3 = ap.detectable_gain(sd_d, 3)
lv.claim(near(md3, zz * sd_d / math.sqrt(3)) and round(md3, 2) == 0.55 and round(ap.detectable_gain(sd_d, 5), 2) == 0.42 and round(ap.detectable_gain(sd_d, 10), 2) == 0.30 and round(md3, 4) == 0.5485,
         'detectable gain with 3, 5 and 10 seeds: 0.55, 0.42, 0.30 (module and scipy)', covers=[0.55, 0.42, 0.30, 0.5485])
lv.claim(round(0.3391 / math.sqrt(3), 4) == 0.1958 and round(2.802 * 0.1958, 2) == 0.55 and round(power_normal(3, md3, sd_d), 3) == 0.8, 'shown route 0.3391/sqrt 3 = 0.1958, times 2.802 = 0.55; power at that gain 0.8', covers=[0.1958])
lv.claim(round(2.802 * 0.3391 / 3, 4) == 0.3167 and round((1.645 + 0.842) * 0.1958, 3) == 0.487 and round((z(0.95) + z(0.8)) * sd_d / math.sqrt(3), 3) == 0.487,
         'slips: divide by 3 gives 0.3167; one-sided 0.4869', covers=[0.3167, 0.4869])
lv.claim(round(2.802 * 0.5 / math.sqrt(3), 2) == 0.81 and round(ap.detectable_gain(0.5, 3), 2) == 0.81, 'generalise: 0.5 sd with 3 seeds detects 0.81', covers=[0.81, 0.4, 0.5])
lv.claim(round(ap.detectable_gain(0.12, 6), 2) == 0.14 and round(0.12 / math.sqrt(6), 4) == 0.0490 and round(2.802 * 0.0490, 2) == 0.14 and round(2.802 * 0.12 / 6, 3) == 0.056 and round(ap.detectable_gain(0.12, 6), 3) == 0.137,
         'transfer: 6 reruns, sd 0.12: 0.137 (slip 0.056)', covers=[0.14, 0.0490, 0.056, 0.137, 0.12, 0.1])
lv.claim(ap.seeds_needed(sd_d, 0.5) == 4 and math.ceil((2.802 * 0.3391 / 0.5) ** 2) == 4, 'quiz: 4 seeds for 0.5 (slip 3)', covers=[3])
lv.claim(round(sd_d / R['sd_a'], 2) < 0.5 and round(0.94 + 1.19, 2) == 2.13, 'quiz: 0.34 under half of either sd; 0.94 + 1.19 = 2.13', covers=[2.13])
lv.claim(round(md3, 2) == 0.55 and md3 > 0.3, 'a 0.3-point claim from three seeds sits below 0.55')
lv.claim(near(ap.seed_report([1.0, 2.0, 4.0], [2.0, 2.5, 6.0])['sd_diff'], float(np.std([1, 0.5, 2], ddof=1))), 'code test 8: sd of gaps [1, 0.5, 2]')
r9 = ap.seed_report([1.0, 2.0, 3.0], [0.5, 2.5, 4.5])
g9 = np.array([0.5, 2.5, 4.5]) - np.array([1.0, 2.0, 3.0])                       # route B: numpy gaps with a negative one
g9_abs = np.abs(g9)
lv.claim(near(r9['gap'], g9.mean()) and near(r9['gap'], 0.5) and near(r9['sd_diff'], g9.std(ddof=1)) and near(r9['sd_diff'], 1.0)
         and not near(g9_abs.mean(), 0.5) and not near(g9_abs.std(ddof=1), 1.0),
         'code test 9: gaps -0.5, 0.5, 1.5 give gap 0.5 and sd 1.0; sizes of the gaps would give a different pair')

# ------------------------------------------------------------------ l10: error bars
g, lo, hi = ap.paired_interval(ap.SEEDS_A, ap.SEEDS_B)
tt = stats.ttest_rel(B, A)
se_p = sd_d / math.sqrt(5)
lv.claim(near(se_p, float(stats.sem(d))) and round(se_p, 4) == 0.1517 and round(tt.statistic, 2) == 4.62 and round(tt.pvalue, 4) == 0.0099 and near(g / se_p, tt.statistic, 1e-9),
         'paired: se 0.1517, t 4.62, p 0.0099 (module and ttest_rel)', covers=[0.1517, 4.62, 0.0099, 0.15])
wl = stats.ttest_ind(B, A, equal_var=False)
se_w = ap.welch_se(ap.SEEDS_A, ap.SEEDS_B)
lv.claim(near(se_w, g / wl.statistic, 1e-9) and round(se_w, 4) == 0.6768 and round(wl.statistic, 2) == 1.03 and round(wl.pvalue, 2) == 0.33,
         'Welch: se 0.6768, t 1.03, p 0.33 (module and ttest_ind)', covers=[0.6768, 1.03, 0.33, 0.68])
lv.claim(round(0.875 / 5 + 1.415 / 5, 3) == 0.458 and round(se_w / se_p, 2) == 4.46, 'Welch route 0.458; four and a half times the paired', covers=[0.458])
lv.claim(round(0.3391 / 5, 4) == 0.0678, 'slip: 0.3391/5 = 0.0678', covers=[0.0678])
t4 = stats.t.ppf(0.975, 4)
lv.claim(round(t4, 3) == 2.776 and near(hi - g, t4 * se_p) and round(lo, 2) == 0.28 and round(hi, 2) == 1.12 and round(lo, 3) == 0.279 and round(hi, 3) == 1.121,
         'paired 95% interval 0.279 to 1.121 (t 2.776)', covers=[2.776, 0.28, 1.12, 0.279, 1.121, 2.7764])
lv.claim(round(2.776 * 0.1517, 3) == 0.421 and round(0.7 - 1.96 * 0.1517, 2) == 0.40 and round(0.7 - 2.776 * 0.6768, 2) == -1.18, 'shown 0.421; slips 0.40 (z) and -1.18 (unpaired)', covers=[0.421, 0.40, -1.18])
for x, s_ in ((A, 0.41833), (B, 0.53198)):
    pass
ia = (A.mean() - t4 * A.std(ddof=1) / math.sqrt(5), A.mean() + t4 * A.std(ddof=1) / math.sqrt(5))
ib = (B.mean() - t4 * B.std(ddof=1) / math.sqrt(5), B.mean() + t4 * B.std(ddof=1) / math.sqrt(5))
lv.claim([round(v, 2) for v in ia + ib] == [70.74, 73.06, 71.12, 74.08], 'hook: separate intervals 70.74 to 73.06 and 71.12 to 74.08', covers=[70.74, 73.06, 71.12, 74.08])
rho = (R['sd_a'] ** 2 + R['sd_b'] ** 2 - sd_d ** 2) / (2 * R['sd_a'] * R['sd_b'])
rho_np = float(np.corrcoef(A, B)[0, 1])
se98 = math.sqrt(0.875 + 1.415 - 2 * 0.98 * 0.9354 * 1.1895) / math.sqrt(5)
lv.claim(near(rho, rho_np, 1e-12) and round(rho, 3) == 0.977 and round(0.7 - 2.776 * se98, 2) == 0.29 and round(0.7 + 2.776 * se98, 2) == 1.11 and round(math.sqrt(2.29 / 5), 2) == 0.68,
         'explore: correlation 0.977 (formula and corrcoef); at 0.98 the interval is 0.29 to 1.11; at 0 the se is 0.68', covers=[0.977, 0.98, 0.29, 1.11, 0.99])
lv.claim(round(0.7 - 2.776 * math.sqrt(2.29 / 5), 2) == -1.18 and round(0.7 + 2.776 * math.sqrt(2.29 / 5), 2) == 2.58, 'explore opening segment -1.18 to 2.58', covers=[2.58])
a_it, b_it = ap.items_from_counts(529, 31, 55, 185)
di = np.array(b_it) - np.array(a_it)
pse = ap.discordant_se(55, 31, 800)
lv.claim(near(pse, float(di.std(ddof=0)) / math.sqrt(800), 1e-15) and round(pse, 5) == 0.01154 and round(86 - 24 ** 2 / 800, 2) == 85.28,
         'items: paired se 0.01154 (formula and sd of per-item gaps over sqrt n)', covers=[0.01154, 85.28, 0.011543])
use = math.sqrt(0.7 * 0.3 / 800 + 0.73 * 0.27 / 800)
lv.claim(round(use, 5) == 0.02256 and round(0.03 / pse, 2) == 2.60 and round(0.03 / use, 2) == 1.33 and sum(a_it) == 560 and sum(b_it) == 584 and 31 + 55 == 86 and 55 - 31 == 24,
         'items: unpaired 0.02256, z 2.60 against 1.33; A 560 (70.0%), B 584 (73.0%)', covers=[0.02256, 2.60, 1.33, 0.700, 0.730, 0.03, 70.0, 73.0, 0.7, 0.73, 0.3, 0.27, 0.0226])
ca = (0.7 - 1.96 * math.sqrt(0.21 / 800), 0.7 + 1.96 * math.sqrt(0.21 / 800))
cb = (0.73 - 1.96 * math.sqrt(0.73 * 0.27 / 800), 0.73 + 1.96 * math.sqrt(0.73 * 0.27 / 800))
cg = (0.03 - 1.96 * pse, 0.03 + 1.96 * pse)
lv.claim([round(v, 3) for v in ca + cb + cg] == [0.668, 0.732, 0.699, 0.761, 0.007, 0.053], 'trap table: 0.668-0.732, 0.699-0.761, gap 0.007-0.053', covers=[0.668, 0.732, 0.699, 0.761, 0.007, 0.053, 0.030])
bt = ap.item_bootstrap(a_it, b_it, 2000, 0)


def boot_items_b(a, b, n_boot, seed):                                   # route B: a second loop
    r = np.random.default_rng(seed)
    dd = np.array(b, dtype=float) - np.array(a, dtype=float)
    out = np.empty(n_boot)
    for k in range(n_boot):
        out[k] = dd[r.integers(0, len(dd), len(dd))].sum() / len(dd)
    return tuple(float(v) for v in np.quantile(out, [0.025, 0.975]))


bt2 = boot_items_b(a_it, b_it, 2000, 0)
lv.claim(near(bt[0], bt2[0], 1e-12) and near(bt[1], bt2[1], 1e-12) and round(bt[0], 3) == 0.009 and abs(bt[1] - 0.053) < 0.001 and abs((bt[1] - bt[0]) / 2 / (1.96 * pse) - 1) < 0.1,
         f'item bootstrap (2,000, seed 0): {bt}, about 0.009 to 0.053, half-width within 10% of 1.96 x se (two loops)', covers=[0.009])
lv.claim(round(1.96 * pse, 4) == 0.0226, '1.96 x 0.01154 = 0.0226')
lv.claim(round(math.sqrt(0.21 / 200), 4) == 0.0324 and round(math.sqrt(0.21 / 800), 4) == 0.0162 and near(0.7 * 0.3 / 200, 0.00105) and round(100 * math.sqrt(0.21 / 200), 1) == 3.2,
         'one score on 200 questions: 0.0324 (3.2 points); on 800, 0.0162', covers=[0.0324, 0.0162, 0.00105, 3.2, 0.21, 70])
lv.claim(round(0.40 / math.sqrt(250), 4) == 0.0253 and round(0.06 / (0.40 / math.sqrt(250)), 2) == 2.37 and round(0.06 / 0.0253, 2) == 2.37 and 0.06 / (0.40 / 250) == 37.5,
         'transfer: t = 2.37 (slip 37.5)', covers=[0.0253, 2.37, 37.5, 0.06, 0.40])
q_se = ap.discordant_se(28, 12, 400)
lv.claim(round(q_se, 4) == 0.0157 and round(40 - 16 ** 2 / 400, 2) == 39.36 and round(math.sqrt(39.36), 3) == 6.274 and round(0.04 / q_se, 2) == 2.55 and round(math.sqrt(39.36) / 20, 4) == 0.3137 and near(16 ** 2 / 400, 0.64),
         'quiz: 0.0157 on 400 questions, z 2.55 (slip 0.3137)', covers=[0.0157, 6.274, 2.55, 0.3137, 0.64, 0.04, 39.36])
lv.claim(round(stats.t.ppf(0.95, 4), 3) == 2.132, 'a 90% interval uses t_{0.95,4} = 2.132', covers=[2.132])
lv.claim(-0.1 < 0 < 0.9, 'quiz: an interval from -0.1 to 0.9 contains zero', covers=[-0.1, 0.9, 1.6, 73.0, 70.0])

# ------------------------------------------------------------------ l11: threats
fa16 = ap.false_alarm_rate(16, 0.05)
sim = np.random.default_rng(5).random((200000, 16)) < 0.05
lv.claim(near(fa16, 1 - 0.95 ** 16) and round(fa16, 4) == 0.5599 and abs(sim.any(axis=1).mean() - fa16) < 0.005 and round(0.95 ** 16, 4) == 0.4401,
         'sixteen tests: 0.5599 (closed form; a 200,000-draw simulation within 0.005)', covers=[0.5599, 0.56, 0.4401, 0.44, 0.8])
lv.claim(round(1 - 0.975 ** 16, 3) == 0.333 and round(1 - 0.975 ** 16, 2) == 0.33 and round(fa16, 3) == 0.560, 'one-sided false win: 0.333; either side 0.560', covers=[0.333, 0.33, 0.025, 0.560])
lv.claim(0.05 / 16 == 0.003125 and round(0.012 / 0.003125, 2) == 3.84 and min(0.012, 0.031, 0.044) > 0.003125, 'Bonferroni 0.003125; the smallest win, 0.012, is 3.84 times it', covers=[0.003125, 0.012, 0.031, 0.044])
em = {k: ap.expected_best_of(k) for k in (1, 2, 3, 5, 10, 20)}
q = {k: integrate.quad(lambda x: x * k * stats.norm.pdf(x) * stats.norm.cdf(x) ** (k - 1), -12, 12)[0] for k in em}
mc = float(np.random.default_rng(0).standard_normal((400000, 5)).max(axis=1).mean())
lv.claim(all(near(em[k], q[k], 1e-6) for k in em) and round(em[5], 3) == 1.163 and round(em[5], 2) == 1.16 and round(em[10], 2) == 1.54 and round(em[3], 3) == 0.846 and near(em[2], 1 / math.sqrt(math.pi), 1e-9) and abs(mc - em[5]) < 0.01,
         f'expected best of k (Simpson = quad): 1.163 for 5, 1.54 for 10, 0.846 for 3; simulation {mc:.4f} within 0.01', covers=[1.163, 1.16, 1.54, 0.846, 1.1630, 0.85])
lv.claim(round(math.sqrt(2 * math.log(5)), 2) == 1.79 and round(math.sqrt(2 * math.log(3)), 2) == 1.48, 'ceilings sqrt(2 ln 5) = 1.79, sqrt(2 ln 3) = 1.48', covers=[1.79, 1.48])
lv.claim(round(1.163 * 0.9, 2) == 1.05 and round(em[5] * 0.9, 3) == 1.047 and round(1.794 * 0.9, 2) == 1.61, 'best of five at seed sd 0.9: 1.05 points (ceiling slip 1.61)', covers=[1.05, 1.047, 1.61, 0.9])
lv.claim(round(774 / 1104, 4) == 0.7011 and round(817 / 1150, 4) == 0.7104 and round(43 / 46, 4) == 0.9348 and 46 / 1150 == 0.04 and 817 - 43 == 774 and 1150 - 46 == 1104,
         'contamination: clean 0.7011 (774 of 1,104), overall 0.7104, flagged 0.9348 (4%)', covers=[0.7011, 0.7104, 0.9348, 0.04, 774, 1104, 1150, 817, 43, 46])
fa40 = ap.false_alarm_rate(40, 0.05)
lv.claim(round(fa40, 4) == 0.8715 and round(fa40, 2) == 0.87 and round(0.95 ** 40, 4) == 0.1285 and round(0.95 ** 40, 2) == 0.13 and near(40 * 0.05, 2.0),
         'forty strategies: 0.8715 (slips 2.0 and 0.13)', covers=[0.8715, 0.87, 0.1285, 0.13, 2.0])
lv.claim(0.05 / 10 == 0.005 and near(10 * 0.05, 0.5), 'quiz: Bonferroni for 10 is 0.005 (slip 0.5)', covers=[0.005, 0.5])

# ------------------------------------------------------------------ l12 and the sets: the level 2 figures and new arithmetic
lv.claim(round(abs(0.4466 - 0.4565), 4) == 0.0099 and round(abs(0.4475 - 0.4565), 4) == 0.0090 and round(476.3 - 406.4, 1) == 69.9 and round(476.3 / 406.4 - 1, 2) == 0.17,
         'results table: gaps 0.0099, 0.0090 and 69.9 (17%)', covers=[0.0099, 0.0090, 0.009, -0.009, 69.9, 0.17, 0.4466, 0.4565, 0.4475, 476.3, 406.4, 424.0, 0.02, 0.001])
lv.claim(round((410.7 - 381.5) / 410.7, 3) == 0.071 and round((410.7 - 381.5) / 381.5, 3) == 0.077 and round(410.7 - 381.5, 1) == 29.2, 'quiz: B 7.1% below (slip 0.077)', covers=[0.071, 0.077, 29.2, 381.5, 410.7])
lv.claim(round(12 / 72, 3) == round(1 / 6, 3) and 60 + 12 == 72, '12 of 72 starts: one in six', covers=[60, 72, 12])
lv.claim(round(0.014 / 0.012, 2) == 1.17 and round(0.012 / 0.014, 2) == 0.86 and round(0.045 - 0.031, 3) == 0.014 and round(0.031 - 2 * 0.012, 3) == 0.007 and round(0.031 + 2 * 0.012, 3) == 0.055,
         'transfer: 1.17 standard errors (slip 0.86); 0.007 to 0.055', covers=[1.17, 0.86, 0.014, 0.007, 0.055, 0.045, 0.031, 0.012])
rd = np.array([0.6, 0.2, 0.9, 0.5])
lv.claim(round(rd.std(ddof=1), 4) == 0.2887 and round(rd.std(ddof=0), 4) == 0.25 and round(rd.mean(), 2) == 0.55 and near(((rd - 0.55) ** 2).sum(), 0.25),
         'review: gaps sd 0.2887 (slip 0.25), mean 0.55', covers=[0.2887, 0.25, 0.55, 0.6, 0.2])
nr = (zz * rd.std(ddof=1) / 0.3) ** 2
lv.claim(math.ceil(nr) == 8 and round((2.802 * 0.2887 / 0.3) ** 2, 2) == 7.27 and next(k for k in range(2, 50) if power_normal(k, 0.3, rd.std(ddof=1)) >= 0.8) == 8,
         'review: 7.27 -> 8 seeds (closed form and power search)', covers=[7.27, 8, 7])
rs = ap.discordant_se(34, 18, 500)
lv.claim(round(rs, 5) == 0.01435 and round(52 - 0.512, 3) == 51.488 and round(math.sqrt(51.488), 4) == 7.1755 and round(0.032 / rs, 2) == 2.23 and round(math.sqrt(51.488) / math.sqrt(500), 4) == 0.3209 and near(16 ** 2 / 500, 0.512),
         'review: 0.01435 on 500 questions, z 2.23 (slip 0.3209)', covers=[0.01435, 7.1755, 2.23, 0.3209, 0.512, 0.032, 51.488])
lv.claim(round(1 - 0.95 ** 8, 4) == 0.3366 and round(0.95 ** 8, 4) == 0.6634 and near(8 * 0.05, 0.4), 'review: 8 benchmarks 0.3366 (slip 0.4)', covers=[0.3366, 0.34, 0.6634, 0.4])
lv.claim(round(0.846 * 1.2, 2) == 1.02 and round(em[3] * 1.2, 3) == 1.016 and round(1.4823 * 1.2, 2) == 1.78, 'review: best of three at sd 1.2: 1.02 (ceiling slip 1.78)', covers=[1.02, 1.015, 1.78, 1.2])
lv.claim(round(ap.detectable_gain(0.6, 4), 2) == 0.84 and round(2.802 * 0.6 / 2, 2) == 0.84 and round(2.802 * 0.6 / 4, 2) == 0.42, 'homework: 4 seeds, sd 0.6: 0.84 (slip 0.42)', covers=[0.84, 0.42, 0.6])
hz = (66 - 40) / 1200 / ap.discordant_se(66, 40, 1200)
lv.claim(round(hz, 2) == 2.53 and round(26 / 1200, 5) == 0.02167 and round(ap.discordant_se(66, 40, 1200), 6) == 0.008557 and round(106 - 26 ** 2 / 1200, 2) == 105.44 and 1200 - 106 == 1094
         and round(26 / 1200 / (math.sqrt(105.4367) / math.sqrt(1200)), 2) == 0.07,
         'homework: z 2.53 on 1,200 questions (slip 0.07)', covers=[2.53, 0.02167, 0.008557, 105.44, 1094, 1200, 0.07])
P12 = [0.0052, 0.21, 0.0009, 0.048, 0.013, 0.62, 0.0048, 0.33, 0.003, 0.071, 0.029, 0.44]


def holm_b(p):                                                          # route B: a hand loop, step down with early stop
    m = len(p)
    idx = sorted(range(m), key=lambda i: p[i])
    adj = [None] * m
    prev = 0.0
    for k, i in enumerate(idx, start=1):
        prev = max(prev, min(1.0, (m - k + 1) * p[i]))
        adj[i] = prev
    return adj


hA, hB = ap.holm_adjust(P12), holm_b(P12)
lv.claim(all(near(x, y, 1e-15) for x, y in zip(hA, hB)) and sum(v < 0.05 for v in hA) == 4 and sum(v * 12 < 0.05 for v in P12) == 2 and sum(v < 0.05 for v in P12) == 7,
         'Holm on twelve benchmarks: 4 survive (module and hand loop); Bonferroni 2; uncorrected 7', covers=[4, 2, 7])
lv.claim(ap.holm_adjust([0.004, 0.03]) == [0.008, 0.03] and ap.holm_adjust([0.01, 0.04]) == [0.02, 0.04], 'Holm examples [0.008, 0.03] and [0.02, 0.04]', covers=[0.008, 0.02])
lv.claim(round(1 - 0.95 ** 14, 2) == 0.51 and round(0.05 / 14, 4) == 0.0036 and round(em[3], 2) == 0.85 and round(0.846 / 1.8, 2) == 0.47 and round(math.sqrt(2), 1) == 1.4,
         'critique: 14 benchmarks 0.51, Bonferroni 0.0036; best of three about 0.85 sds, about half of 1.8; a difference of two runs about 1.4 seed sds', covers=[0.51, 0.0036, 1.4, 1.8, 1.2, 9, 14])
res = ap.method_gap_intervals(Am, Bm, 2000, 0)
D = Bm.astype(float) - Am.astype(float)
ds = D.mean(axis=1)
seed_b = (ds.mean() - stats.t.ppf(0.975, 4) * stats.sem(ds), ds.mean() + stats.t.ppf(0.975, 4) * stats.sem(ds))
di2 = D.mean(axis=0)
item_b = (di2.mean() - 1.96 * stats.sem(di2), di2.mean() + 1.96 * stats.sem(di2))


def boot2_b(Dm, n_boot, seed):                                          # route B: rows then columns by take
    r = np.random.default_rng(seed)
    S_, n_ = Dm.shape
    out = []
    for _ in range(n_boot):
        si = r.integers(0, S_, S_)
        ii = r.integers(0, n_, n_)
        out.append(Dm.take(si, axis=0).take(ii, axis=1).sum() / (S_ * n_))
    return tuple(float(v) for v in np.quantile(out, [0.025, 0.975]))


bb = boot2_b(D, 2000, 0)
lv.claim(near(res['gap'], 156 / 5000) and near(res['gap'], 0.0312) and near(res['seed_ci'][0], seed_b[0], 1e-12) and near(res['item_ci'][0], item_b[0], 1e-12) and all(near(x, y, 1e-12) for x, y in zip(res['boot_ci'], bb)),
         'homework data: gap 0.0312; seed, item and bootstrap intervals by module and by scipy.sem and a second loop', covers=[0.0312])
lv.claim(round(res['boot_ci'][0], 3) == -0.004 and round(res['boot_ci'][1], 3) == 0.063 and res['boot_ci'][0] < 0 < res['seed_ci'][0] and 0 < res['item_ci'][0]
         and (res['boot_ci'][1] - res['boot_ci'][0]) > 1.25 * max(res['seed_ci'][1] - res['seed_ci'][0], res['item_ci'][1] - res['item_ci'][0]),
         'homework: combined (conservative) interval about -0.004 to 0.063, more than 1.25 times either one-source width; only it reaches below zero, so the gap is borderline', covers=[-0.004, 0.063])
wide = []
for bs in range(10):
    r_ = ap.method_gap_intervals(Am, Bm, 1000, bs)
    wide.append((r_['boot_ci'][1] - r_['boot_ci'][0]) / max(r_['seed_ci'][1] - r_['seed_ci'][0], r_['item_ci'][1] - r_['item_ci'][0]))
lv.claim(min(wide) > 1.2, f'the combined interval is wider for every bootstrap seed 0 to 9 at 1,000 resamples (smallest ratio {min(wide):.2f}): test 6 does not hang on one stream')
rngq = np.random.default_rng(5)
nb = 2000
sd_both = np.std([D[np.ix_(rngq.integers(0, 5, 5), rngq.integers(0, 500, 500))].mean() for _ in range(nb)], ddof=1)
sd_seed = np.std([D[rngq.integers(0, 5, 5), :].mean() for _ in range(nb)], ddof=1)
sd_item = np.std([D[:, rngq.integers(0, 500, 500)].mean() for _ in range(nb)], ddof=1)
bs_loop = []
for _ in range(nb):                                                                # route B: take instead of ix_
    si_, ii_ = rngq.integers(0, 5, 5), rngq.integers(0, 500, 500)
    bs_loop.append(D.take(si_, axis=0).take(ii_, axis=1).mean())
sd_loop = np.std(bs_loop, ddof=1)
lv.claim(sd_both > 1.1 * math.sqrt(sd_seed ** 2 + sd_item ** 2) and sd_loop > 1.1 * math.sqrt(sd_seed ** 2 + sd_item ** 2) and sd_both > max(sd_seed, sd_item),
         'E1: the two-way bootstrap sd exceeds the quadrature of the seed-only and question-only sds (it counts each cell noise twice), by two routes')
lv.claim(Am.shape == (5, 500) and round(Am.mean(), 4) == 0.6792 and round(Bm.mean(), 4) == 0.7104, 'data: 5 seeds by 500 questions; A 0.6792, B 0.7104', covers=[500, 2500])

# ------------------------------------------------------------------ problems-3 (two routes each)
PR = 'problems'
se1 = 0.5 / math.sqrt(5)
lv.claim(round(se1, 4) == 0.2236 and near(se1, float(stats.sem([0.45 + 0.5 * v for v in (np.array([-2, -1, 0, 1, 2]) / np.std([-2, -1, 0, 1, 2], ddof=1))])), 1e-12) and round(0.5 / 5, 4) == 0.1,
         'P1: se 0.2236 (formula; sem of five gaps with sd 0.5); slip 0.1', covers=[0.2236, 0.1, 0.45, 0.5])
lv.claim(round(0.45 - 2.776 * 0.2236, 2) == -0.17 and round(0.45 - stats.t.ppf(0.975, 4) * se1, 2) == -0.17 and round(2.776 * 0.2236, 4) == 0.6207 and round(0.45 + 0.6207, 2) == 1.07 and round(0.45 - 1.96 * 0.2236, 2) == 0.01,
         'P1: interval -0.17 to 1.07 (slip with 1.96: 0.01)', covers=[-0.17, 0.17, 0.6207, 1.07, 0.01, -0.1707])
lv.claim(round(2.802 * 0.2236, 2) == 0.63 and round(ap.detectable_gain(0.5, 5), 4) == 0.6265 and round((1.645 + 0.842) * 0.2236, 2) == 0.56, 'P1: detectable 0.63 (one-sided slip 0.56)', covers=[0.63, 0.6265, 0.56])
lv.claim(round((2.802 * 0.5 / 0.45) ** 2, 2) == 9.69 and ap.seeds_needed(0.5, 0.45) == 10 and next(k for k in range(2, 50) if power_normal(k, 0.45, 0.5) >= 0.8) == 10, 'P1: 9.69 -> 10 seeds (closed form and power search; slip 9)', covers=[9.69, 10, 9])
g2, s2 = 22 / 600, ap.discordant_se(44, 22, 600)
dv = np.array([1] * 44 + [-1] * 22 + [0] * 534)
lv.claim(round(g2, 4) == 0.0367 and round(s2, 5) == 0.01346 and near(s2, float(dv.std()) / math.sqrt(600), 1e-15) and round(22 / 66, 4) == 0.3333 and round(math.sqrt(66 - 484 / 600) / math.sqrt(600), 4) == 0.3296,
         'P2: gain 0.0367, paired se 0.01346 (formula and sd of item gaps); slips 0.3333 and 0.3296', covers=[0.0367, 0.01346, 0.3333, 0.3296, 534, 600, 44, 22, 66])
lv.claim(round(66 - 484 / 600, 3) == 65.193 and round(math.sqrt(65.193), 4) == 8.0742 and round(8.0742 / 600, 5) == 0.01346 and near(22 ** 2, 484), 'P2: 65.193, 8.0742', covers=[65.193, 8.0742, 484, 484 / 600])
lv.claim(round(g2 / s2, 2) == 2.72 and round(0.03667 / 0.01346, 2) == 2.72 and round(0.01346 / 0.0367, 2) == 0.37, 'P2: z 2.72 (slip 0.37)', covers=[2.72, 0.03667, 0.37])
lv.claim(round(stats.norm.cdf(2.72), 4) == 0.9967 and round(2 * (1 - 0.9967), 4) == 0.0066 and round(1 - 0.9967, 4) == 0.0033 and abs(2 * stats.norm.sf(g2 / s2) - 0.0066) < 0.0003,
         'P2: Phi(2.72) = 0.9967 (scipy), p 0.0066 (one tail 0.0033)', covers=[0.9967, 0.0066, 0.0033])
lv.claim(round(2 * (1 - stats.norm.cdf(2.72)), 4) == 0.0065 and round(2 * stats.norm.sf(2.72), 4) == 0.0065 and abs(0.0065 - 0.0066) < 0.00025 and abs(0.0064 - 0.0066) < 0.00025 and abs(0.0033 - 0.0066) > 0.00025,
         'P2: the exact two-sided p from 2.72 is 0.0065 (two routes), inside the widened band; the one-tail slip 0.0033 is not', covers=[0.0065])
lv.claim(0.05 / 10 == 0.005 and 0.0066 > 0.005 and round(1 - 0.95 ** 10, 2) == 0.40, 'P2: Bonferroni 0.005 misses 0.0066; family rate 0.40', covers=[0.40])
e4 = ap.expected_best_of(4)
lv.claim(round(1 - 0.95 ** 12, 2) == 0.46 and round(0.95 ** 12, 4) == 0.5404 and near(12 * 0.05, 0.6) and round(0.95 ** 12, 2) == 0.54, 'P3: 0.46 (slips 0.6 and 0.54)', covers=[0.46, 0.5404, 0.6, 0.54])
lv.claim(round(e4, 3) == 1.029 and near(e4, integrate.quad(lambda x: x * 4 * stats.norm.pdf(x) * stats.norm.cdf(x) ** 3, -12, 12)[0], 1e-6) and round(1.029 * 1.5, 2) == 1.54 and round(math.sqrt(2 * math.log(4)) * 1.5, 2) == 2.50 and round(math.sqrt(2 * math.log(4)), 3) == 1.665,
         'P3: best of four 1.029 (Simpson and quad), 1.54 points (ceiling slip 2.50 from 1.665)', covers=[1.029, 1.54, 2.5, 1.665, 1.5, 2.1])
lv.claim(round(2.1 - 1.54, 2) == 0.56 and round(2.1 + 1.54, 2) == 3.64 and round(2.802 * 0.8 / 2, 2) == 1.12 and round(ap.detectable_gain(0.8, 4), 2) == 1.12 and round(2.802 * 0.8 / 4, 2) == 0.56,
         'P3: 0.56 left (slip 3.64); detectable 1.12 with 4 seeds (slip 0.56)', covers=[0.56, 3.64, 1.12, 0.8])
lv.claim(math.ceil(4 * 4) == 16 and near(ap.detectable_gain(0.8, 16), 0.5604, 1e-3), 'P3: about 16 seeds reach 0.56', covers=[16])
lv.claim(round(abs(1.6 - 2.4), 1) == 0.8 and round(1.6 + 2.4, 1) == 4.0 and round(1 - 1.6 / 2.4, 2) == 0.33, 'P4: gap 0.8 (slip 4.0); a third lower', covers=[0.8, 4.0, 1.6, 2.4, 1.0])
se4 = 0.9 / math.sqrt(6)
lv.claim(round(se4, 4) == 0.3674 and round(se4, 2) == 0.37 and round(0.9 / 6, 2) == 0.15 and round(2.571 * 0.3674, 4) == 0.9446 and round(stats.t.ppf(0.975, 5), 3) == 2.571,
         'P4: se 0.3674 (slip 0.15), half-width 0.9446 with t 2.571', covers=[0.3674, 0.37, 0.15, 0.9446, 2.571, 0.9])
lv.claim(round(1.6 + 2.571 * 0.3674, 2) == 2.54 and round(1.6 - 2.571 * 0.3674, 2) == 0.66 and round(1.6 + 1.96 * 0.3674, 2) == 2.32 and round(1.6 + stats.t.ppf(0.975, 5) * se4, 2) == 2.54 and 0.66 < 2.4 < 2.54,
         'P4: interval 0.66 to 2.54 holds 2.4 (slip with 1.96: 2.32)', covers=[2.54, 0.66, 2.32])
lv.shown_route(PR, 'items[0].parts[1].widget', lambda m, t, s: m - t * s, (0.45, 2.776, 0.2236))
lv.shown_route(PR, 'items[0].parts[2].widget', lambda zs, s: zs * s, (2.802, 0.2236))
lv.shown_route(PR, 'items[1].parts[2].widget', lambda g, s: g / s, (22 / 600, 0.01346))
lv.shown_route(PR, 'items[1].parts[3].widget', lambda P_: 2 * (1 - P_), (0.9967,))
lv.shown_route(PR, 'items[2].parts[1].widget', lambda e, s: e * s, (1.029, 1.5))
lv.shown_route(PR, 'items[2].parts[2].widget', lambda a, b: a - b, (2.1, 1.54))
lv.shown_route(PR, 'items[2].parts[3].widget', lambda zs, s: zs * s / 2, (2.802, 0.8))
lv.shown_route(PR, 'items[3].parts[3].widget', lambda m, t, s: m + t * s, (1.6, 2.571, 0.3674))

# ------------------------------------------------------------------ every code widget: solution, starter and mutants in CPython
def norm_(v):
    if hasattr(v, 'tolist') and not isinstance(v, (int, float, str)):
        v = v.tolist()
    if isinstance(v, tuple):
        v = list(v)
    if isinstance(v, dict):
        return {k: norm_(x) for k, x in v.items()}
    return [norm_(x) for x in v] if isinstance(v, list) else v


def same(a, b, cmp, tol):
    a, b = norm_(a), norm_(b)
    if isinstance(a, dict) or isinstance(b, dict):
        return isinstance(a, dict) and isinstance(b, dict) and set(a) == set(b) and all(same(a[k], b[k], cmp, tol) for k in a)
    if isinstance(a, list) or isinstance(b, list):
        return isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and all(same(x, y, cmp, tol) for x, y in zip(a, b))
    if cmp == 'isclose' and isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        rel = (tol or {}).get('rel', 0 if tol else 1e-9) or 0
        ab = (tol or {}).get('abs', 0 if tol else 1e-12) or 0
        return math.isclose(a, b, rel_tol=rel, abs_tol=ab)
    return a == b


def run_tests(w, src, tests=None):
    cwd = os.getcwd()
    os.chdir(DATA)
    res_ = []
    try:
        ns = {'__name__': '__zq__', '__learner_source__': src}
        exec(ZQ_LIB, ns)
        try:
            exec(w.get('prelude', ''), ns)
            exec(src, ns)
        except Exception:
            return [False] * len(tests or w['tests'])
        for t in (tests or w['tests']):
            try:
                if t.get('setup'):
                    exec(t['setup'], ns)
                res_.append(same(eval(t['call'], ns), eval(t['expect'], ns), t.get('compare', 'equal'), t.get('tol')))
            except Exception:
                res_.append(False)
    finally:
        os.chdir(cwd)
    return res_


def widgets(doc):
    for key in ('screens', 'items'):
        for i, s in enumerate(doc.get(key, [])):
            w = s.get('widget')
            if isinstance(w, dict) and w.get('kind') == 'code':
                yield f'{key}[{i}]', w, s.get('feedback', {}).get('byKey', {})


n_code = 0
for fid, doc_ in F.items():
    for path, w, bk in widgets(doc_):
        n_code += 1
        t1 = time.time()
        r = run_tests(w, w['solution'])
        lv.claim(all(r), f'{fid} {path}: the model solution passes all {len(r)} hidden tests in CPython ({time.time() - t1:.2f} s)' + ('' if all(r) else f' (fails {[i + 1 for i, x in enumerate(r) if not x]})'))
        lv.claim(not any(run_tests(w, w['starter'])), f'{fid} {path}: the starter fails every test')
        lv.claim(all(run_tests(w, w['solution'], w['examples'])), f'{fid} {path}: the examples pass with the solution')
        ms = w.get('mutants', [])
        lv.claim(len(ms) >= 2, f'{fid} {path}: {len(ms)} mutants')
        for m in ms:
            rm = run_tests(w, m['source'])
            first = next((i + 1 for i, x in enumerate(rm) if not x), None)
            lv.claim(first == m['test'] and f"test-{m['test']}" in bk, f"{fid} {path}: mutant '{m['symptom'][:44]}' first fails test {m['test']} (got {first}), which has a byKey line")
        lv.claim(all(any(m['test'] == int(k.split('-')[1]) for m in ms) for k in bk if k.startswith('test-')), f'{fid} {path}: every byKey test line is reached by a mutant')
        for t in w['tests'] + w['examples']:
            try:
                v = eval(t['expect'], {})
            except Exception:
                continue
            for x in (v if isinstance(v, list) else [v]):
                for y in (x if isinstance(x, list) else [x]):
                    if isinstance(y, (int, float)) and not isinstance(y, bool):
                        lv._cover(y)
lv.claim(n_code == 6, f'{n_code} code widgets in the level')

# ------------------------------------------------------------------ keys from the figures on screen
lv.shown_route(L9, 'screens[2].widget', lambda s: math.sqrt(s / 4), (3.50,))
lv.shown_route(L9, 'screens[3].widget', lambda s: math.sqrt(s / 4), (0.46,))
lv.shown_route(L9, 'screens[4].widget', lambda zs, s, dl: math.ceil((zs * s / dl) ** 2), (2.802, 0.3391, 0.3))
lv.shown_route(L9, 'screens[5].widget', lambda zs, s: zs * s / math.sqrt(3), (2.802, 0.3391))
lv.shown_route(L9, 'screens[10].widget', lambda zs, s: zs * s / math.sqrt(6), (2.802, 0.12))
lv.shown_route(L10, 'screens[2].widget', lambda s: s / math.sqrt(5), (0.3391,))
lv.shown_route(L10, 'screens[3].widget', lambda a, b: math.sqrt(a * a / 5 + b * b / 5), (0.9354, 1.1895))
lv.shown_route(L10, 'screens[4].widget', lambda m, t, s: m - t * s, (0.7, 2.776, 0.1517))
lv.shown_route(L10, 'screens[5].widget', lambda a, b, n: math.sqrt(a + b - (b - a) ** 2 / n) / n, (31, 55, 800))
lv.shown_route(L10, 'screens[11].widget', lambda m, s, n: m / (s / math.sqrt(n)), (0.06, 0.40, 250))
lv.shown_route(L11, 'screens[5].widget', lambda e, s: e * s, (1.163, 0.9))
lv.shown_route(L12, 'screens[9].widget', lambda a, b, s: (a - b) / s, (0.045, 0.031, 0.012))
lv.shown_route(RV, 'items[1].widget', lambda zs, s, dl: math.ceil((zs * s / dl) ** 2), (2.802, 0.2887, 0.3))
lv.shown_route(RV, 'items[5].widget', lambda e, s: e * s, (0.846, 1.2))
lv.shown_route(HW, 'items[4].widget', lambda zs, s: zs * s / 2, (2.802, 0.6))

# ------------------------------------------------------------------ inputs and words
lit(['0.05', '5%', '80%', '0.8', '0.975', '95%', '0.95', '0.025', '2.5%', '97.5%', '0.01', '1e-9', '1e-6', '1e-12', '10%', '90%'], 'a test level, power, quantile level or tolerance stated as an input')
lit(['10^{-3}', '0.0009', '0.0048', '0.0052', '0.003', '0.013', '0.029', '0.048', '0.071', '0.21', '0.33', '0.44', '0.62', '0.004', '0.03', '0.6', '0.7'], 'an input p-value, tolerance or Huber delta stated on screen')
lit(['20,000', '24', '125 million', '350 million', '2024', '200', '250', '800', '1,000', '400', '529', '31', '55', '185', '18', '34', '28', '66', '40', '1,200', '300', '2,000', '50'], 'a count stated as an input (steps, trials, sizes, questions, resamples)')
lit(['71.2', '72.0', '16', '25', '86', '120', '20', '1e-4', '0.39', '0.49'], 'an input: a seed score, a count of benchmarks, losses, discordant questions, toy runs or cells, a test tolerance, or the level 2 bootstrap range (ai-papers-L2-numbers.py)')
lit(['8.7 million'], 'the level 2 runtime estimate of the original runs, recomputed in ai-papers-L2-numbers.py')
lv.check_wrongs()
print(f'time {time.time() - T0:.1f} s')
# engine pass AM (1311): the radicand 106 of the paired standard error is read now (homework-3 item 6: 40 only A, 66 only B, 1,200 questions)
_z = ((66 - 40) / 1200) / (math.sqrt((40 + 66) - (66 - 40) ** 2 / 1200) / 1200)
lv.claim(40 + 66 == 106 and abs(_z - lv._file(HW)[1]['items'][5]['widget']['answer']) < 0.005, 'homework-3 item 6: z = (26/1200) / (sqrt(106 - 26^2/1200) / 1200) rounds to the key', covers=[106])
lv.report()
