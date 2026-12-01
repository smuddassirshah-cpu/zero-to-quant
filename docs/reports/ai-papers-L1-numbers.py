"""ai-papers level 1 (How to read an ML paper): every stated number recomputed by a second route.

Route A is how the content was built (closed forms in plain Python). Route B here: exact Fractions for the 6ND counts, the
ablation sums and the parity ratios; numpy.polyfit on the logged points for every slope and exponent; a brute-force scan of
pairs for the homework table; and the shipped module ai_papers_ops_l1 as a third check. Every code widget's hidden tests are
rerun in CPython with its solution, its starter and each recorded mutant (each must first fail its named test, which has a
byKey line). Strict coverage. Run through tools/run-number-scripts.mjs (venv Python, one BLAS thread).
"""
import json, math, os, re, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
sys.path.insert(0, DATA)
import numpy as np
from numbers_lib import Level, ZQ_LIB
import ai_papers_ops_l1 as ops

lv = Level("ai-papers", 1, coverage="strict")
F = lv.files
L1, L2, L3, L4, RV, HW = 'l1-the-claim', 'l2-baselines', 'l3-ablations', 'l4-plots-on-log-axes', 'review', 'homework'


def near(a, b, t=1e-9):
    return abs(a - b) <= t


def slope_pf(x, y):                                   # route B: numpy least squares on log10
    return float(np.polyfit(np.log10(np.array(x, float)), np.log10(np.array(y, float)), 1)[0])


def ffl(p, t):                                        # route B: exact 6ND
    return 6 * Fr(p) * Fr(t)


def nums(ref, path):                                  # the numbers a screen's own text states, read from the data
    return [float(x.replace(',', '')) for x in re.findall(r'\d[\d,]*(?:\.\d+)?', lv.text(ref, path))]


def lit(vals, why):
    for v in vals:
        lv.literal(v, why=why)


# ------------------------------------------------------------------ l1: the claim
INV = 'an input of an invented abstract or table, given on screen, not computed'
lit(['2.1', '125', '350', '30%', '450', '760', '15', '0.1', '64.8', '63.1', '61.9', '7', '1.2', '0.4', '1.3', '0.05', '0.8', '1.1', '5', '61.4', '63.0'], INV)
lv.expect(L1, 'screens[3].widget.rows[1][1].answer', float(Fr('64.8') - Fr('63.1')))
lv.claim(near(64.8 - 63.1, 1.7, 1e-9) and Fr('64.8') - Fr('63.1') == Fr('1.7'), 'l1 ShiftNorm gain 64.8 - 63.1 = 1.7 (float and Fraction)', covers=[1.7])
lv.expect(L1, 'screens[3].widget.rows[1][1].wrong[0].value', float(Fr('64.8') - Fr('61.9')))
lv.claim(Fr('64.8') - Fr('61.9') == Fr('2.9'), 'l1 untuned gap 64.8 - 61.9 = 2.9', covers=[2.9])
lv.expect(L1, 'screens[3].widget.rows[3][1].answer', 350)
mean3 = (Fr('2.1') + Fr('1.2') + Fr('0.4')) / 3
lv.claim(round(float(mean3), 2) == 1.23 and near(sum([2.1, 1.2, 0.4]) / 3, 1.2333333, 1e-6), 'l1 Table 3 mean gain 1.23', covers=[1.23])
lv.stated(L1, 'screens[4].widget.options', '1.23 points', round(float(mean3), 2) == 1.23)
tb = {row[0]: float(row[1]) for row in F[L1]['screens'][5]['canvas']['params']['rows']}
run_n, won_n = tb['Benchmarks run, from the appendix'], tb['Benchmarks where it scored best']
lv.claim(run_n - won_n == 28 and tb['Benchmarks named in the abstract'] == won_n, 'l1 trap: appendix count minus reported count (read from the table) is 28 unreported', covers=[run_n, won_n, 28])
lv.expect(L1, 'quiz[0].widget.answer', float(Fr('63.0') - Fr('61.4')))
rel = (63.0 - 61.4) / 61.4 * 100
lv.expect(L1, 'quiz[0].widget.wrong[0].value', round(rel, 1))
lv.claim(near(rel, 2.6059, 1e-3) and round(float((Fr('63.0') - Fr('61.4')) / Fr('61.4') * 100), 1) == 2.6, 'l1 quiz relative slip 1.6/61.4 = 2.6%', covers=[2.6, 1.6])
qn = next(i for i, x in enumerate(F[L1]['quiz']) if 'state of the art on 5 benchmarks' in x['question'])
q5, q30 = nums(L1, f'quiz[{qn}].question')[:2]
lv.claim(q30 - q5 == 25 and (q5, q30) == (5, 30), 'l1 quiz: counts read from the question, 30 run and 5 reported leave 25', covers=[q30, q5, 25])

# ------------------------------------------------------------------ l2: baselines
c_m, c_b = ffl('125e6', '2.5e9'), ffl('125e6', '1e9')
lv.claim(c_m == Fr(1875, 1) * 10 ** 15 and float(c_m) == ops.training_flops(125e6, 2.5e9) == 1.875e18, 'l2 GateNorm 6ND = 1.875e18 (Fraction, module)', covers=[1.875e18, 1.875])
lv.claim(c_b == 75 * 10 ** 16 and ops.training_flops(125e6, 1e9) == 7.5e17, 'l2 baseline 6ND = 7.5e17', covers=[7.5e17, 7.5])
lv.expect(L2, 'screens[2].widget.answer', float(c_m) / 1e18)
lv.expect(L2, 'screens[2].widget.wrong[0].value', float(2 * Fr('125e6') * Fr('2.5e9')) / 1e18)
lv.expect(L2, 'screens[2].widget.wrong[1].value', float(Fr('125e6') * Fr('2.5e9')) / 1e18)
lv.claim(float(c_m) / 1e17 == 18.75, 'l2 explore: GateNorm bar 18.75 (units of 1e17)', covers=[18.75, 1e17])
lv.claim(float(c_b) / 1e17 == 7.5, 'l2 explore: baseline bar 7.5 per billion tokens', covers=[7.5])
lv.expect(L2, 'screens[1].widget.answer', float(c_m / (6 * Fr('125e6')) / 10 ** 9))
lv.expect(L2, 'screens[3].widget.answer', float(c_m / c_b))
lv.expect(L2, 'screens[3].widget.wrong[0].value', float(c_b / c_m))
lv.claim(c_m / c_b == Fr(5, 2) and ops.compute_ratio(1.875e18, 7.5e17) == 2.5, 'l2 ratio 2.5 and its inverse 0.4 (two fifths)', covers=[2.5, 0.4, 2.0, 1.0])
lv.literal('two fifths', why='the token ratio 1.0/2.5 = 0.4, checked as the inverse ratio above')
lit(['58.4', '56.4', '57.6', '2.5', '1.0', '20', '200', '1.3', '0.9', '26', '60'], INV)
lv.claim(near(58.4 - 56.4, 2.0) and near(58.9 - 58.4, 0.5), 'l2 headline gap 2.0, retuned baseline ahead by 0.5', covers=[2.0, 0.5, 58.9])
lv.claim(near(63.0 - 61.2, 1.8) and Fr('63.0') - Fr('61.2') == Fr('1.8'), 'l2 copied-baseline gap 1.8', covers=[1.8, 61.2])
gq = nums(L2, 'screens[7].question')
gN, gD, gm, gb = gq[0] * 1e9, gq[1] * 1e9, gq[2], gq[3]
lv.claim(gm / gb == 12 and ops.training_flops(gN, gD) == float(ffl(repr(gN), repr(gD))) == 2.028e20, 'l2 generalise: both rows share N and D (one 6ND, 2.028e20), trials 60/5 = 12', covers=[12, 2.028e20])
q1 = ffl('3.5e8', '7e9')
lv.expect(L2, 'quiz[0].widget.answer', float(q1) / 1e19)
lv.claim(q1 == Fr(147, 10) * 10 ** 18 and near(ops.training_flops(3.5e8, 7e9), 1.47e19, 1e7), 'l2 quiz 6 x 3.5e8 x 7e9 = 1.47e19', covers=[1.47e19, 3.5e8])
lv.expect(L2, 'quiz[0].widget.wrong[0].value', float(2 * Fr('3.5e8') * Fr('7e9')) / 1e19)
qa, qb = ffl('7.6e8', '1.5e10'), ffl('1.3e9', '5e9')
lv.claim(qa == Fr(684, 10) * 10 ** 18 and qb == Fr(39, 10) * 10 ** 19, 'l2 quiz 6.84e19 and 3.9e19', covers=[6.84e19, 3.9e19, 7.6e8, 1.5e10, 5e9])
lv.expect(L2, 'quiz[1].widget.answer', round(float(qa / qb), 2))
lv.expect(L2, 'quiz[1].widget.wrong[0].value', round(float(qb / qa), 2))
lv.expect(L2, 'quiz[1].widget.wrong[1].value', round(760 / 1300, 2))
lv.claim(round(float(qa / qb), 4) == 1.7538, 'l2 quiz ratio 1.7538, about 1.75', covers=[1.75])
lit(['10', '40'], 'a count in an invented footnote')

# ------------------------------------------------------------------ l3: ablations
y0, ya, yb, yab = Fr('70.0'), Fr('72.0'), Fr('71.0'), Fr('75.0')
I = yab - ya - yb + y0
e = ops.ablation_effects(70.0, 72.0, 71.0, 75.0)
lv.claim(I == 2 and e['interaction'] == 2.0 and (yab - y0) - (ya - y0) - (yb - y0) == 2, 'l3 interaction 2.0 by two routes', covers=[2.0, 75.0, 72.0, 71.0, 70.0])
lv.expect(L3, 'screens[2].widget.answer', float(I))
lv.expect(L3, 'screens[2].widget.wrong[0].value', float(yab - y0))
lv.expect(L3, 'screens[2].widget.wrong[1].value', float((ya - y0) + (yb - y0)))
lv.expect(L3, 'screens[1].widget.answer', float(y0 + (ya - y0) + (yb - y0)))
lv.claim(e['main_a'] == 3.0 and e['main_b'] == 2.0 and ((ya - y0) + (yab - yb)) / 2 == 3 and ((yb - y0) + (yab - ya)) / 2 == 2, 'l3 main effects 3.0 and 2.0', covers=[3.0, 2.0, 4.0, 1.0])
lv.expect(L3, 'screens[3].widget.rows[0][1].answer', 3.0)
lv.expect(L3, 'screens[3].widget.rows[1][1].answer', 2.0)
lv.claim(e['loo_a'] == 4.0 and e['loo_b'] == 3.0 and yab - yb == 4 and yab - ya == 3, 'l3 leave-one-out 4.0 and 3.0', covers=[4.0, 3.0])
lv.expect(L3, 'screens[4].widget.rows[0][1].answer', 4.0)
lv.expect(L3, 'screens[4].widget.rows[1][1].answer', 3.0)
lv.claim((yab - yb) + (yab - ya) == (yab - y0) + I == 7, 'l3 trap: LOO sum 7.0 = gain 5.0 + interaction 2.0', covers=[7.0, 5.0])
lv.expect(L3, 'screens[5].widget.answer', 5.0)
lv.expect(L3, 'screens[5].widget.wrong[0].value', 7.0)
seeds = [68.5, 70.0, 71.2, 69.1, 71.2]
sd = float(np.std(seeds, ddof=1))
sd2 = math.sqrt(sum((x - sum(seeds) / 5) ** 2 for x in seeds) / 4)
lv.claim(near(sd, sd2) and round(sd, 2) == 1.22 and round(sd, 1) == 1.2 and near(sum(seeds) / 5, 70.0), 'l3 seed spread: mean 70.0, sd 1.22 (about 1.2)', covers=[1.22, 1.2, 70.0] + seeds)
sh = [Fr('0.60'), Fr('0.75'), Fr('0.70'), Fr('0.80')]
Is = sh[3] - sh[1] - sh[2] + sh[0]
es = ops.ablation_effects(0.60, 0.75, 0.70, 0.80)
rng = np.random.default_rng(7)
sim = rng.normal(0.0, sd, (400000, 4))                # route B: simulate four single runs of spread sd
sd_diff, sd_four = float(np.std(sim[:, 0] - sim[:, 1], ddof=1)), float(np.std(sim[:, 3] - sim[:, 1] - sim[:, 2] + sim[:, 0], ddof=1))
lv.claim(near(sd_diff, math.sqrt(2) * sd, 0.01) and near(sd_four, 2 * sd, 0.02) and round(math.sqrt(2) * sd, 1) == 1.7 and round(2 * sd, 1) == 2.4 and round(math.sqrt(2), 1) == 1.4
         and 1.0 < math.sqrt(2) * sd and 2.0 < 2 * sd,
         'l3 seed screen: a solo gain (two runs) has spread 1.41 x 1.22 = 1.72 and the interaction (four runs) 2 x 1.22 = 2.44, by formula and simulation; 1.0 and 2.0 lie inside them', covers=[1.7, 2.4, 1.4, 1.0, 2.0])
lv.claim(Is == Fr(-1, 20) and near(es['interaction'], -0.05), 'l3 transfer interaction -0.05', covers=[-0.05, 0.6, 0.75, 0.7, 0.8])
lv.expect(L3, 'screens[9].widget.answer', float(Is))
lv.claim((sh[1] - sh[0]) + (sh[2] - sh[0]) == Fr(1, 4) and sh[3] - sh[0] == Fr(1, 5), 'l3 transfer solo gains 0.15 + 0.10 = 0.25, joint 0.20', covers=[0.25, 0.2, 0.15, 0.1])
lv.expect(L3, 'screens[9].widget.wrong[1].value', 0.25)
lv.expect(L3, 'screens[9].widget.wrong[2].value', 0.2)
gb0, ga0, gb1 = nums(L3, 'screens[8].question')[:3]
lv.claim(ga0 + gb1 - gb0 == 83.0 and (ga0 - gb0) + (gb1 - gb0) == 3.0 and (gb0, ga0, gb1) == (80.0, 82.0, 81.0), 'l3 generalise: base, A and B read from the question; the additive guess is 83.0 and the solo gains add to 3.0', covers=[83.0, 80.0, 82.0, 81.0, 3.0])
q = [Fr('50.0'), Fr('53.0'), Fr('51.5'), Fr('56.0')]
lv.expect(L3, 'quiz[0].widget.answer', float(q[3] - q[1] - q[2] + q[0]))
lv.claim(q[3] - q[0] == 6 and (q[1] - q[0]) + (q[2] - q[0]) == Fr(9, 2), 'l3 quiz joint 6.0 and solo 4.5', covers=[6.0, 4.5, 1.5, 3.0, 50.0, 53.0, 51.5, 56.0])
lv.expect(L3, 'quiz[1].widget.answer', float(q[3] - q[1]))
lv.expect(L3, 'quiz[1].widget.wrong[1].value', float(q[3] - q[2]))
qi = next(i for i, x in enumerate(F[L3]['quiz']) if x['id'] == 'q-seed')
q04, q09 = nums(L3, f'quiz[{qi}].question')[:2]
lv.claim(q04 < q09 / 2 and (q04, q09) == (0.4, 0.9), 'l3 quiz: the cost and the spread read from the question; 0.4 is less than half of 0.9', covers=[q04, q09])

# ------------------------------------------------------------------ l4: log axes
f = lambda n: 10 * n ** -0.1
g = lambda n: 1.69 + 406.4 * n ** -0.34
lv.literal('1.69', why='Chinchilla third-approach constant E as gpt level 4 quotes it; the screen tells the learner to check the paper')
lv.literal('406.4', why='Chinchilla third-approach constant A as gpt level 4 quotes it')
lv.literal('0.34', why='Chinchilla third-approach exponent alpha as gpt level 4 quotes it (recomputed as the slope below)')
s_clean = math.log10(f(1e10) / f(1e8)) / 2
lv.claim(near(s_clean, -0.1) and near(slope_pf([1e8, 1e9, 1e10], [f(1e8), f(1e9), f(1e10)]), -0.1), 'l4 clean slope -0.1 (closed form, polyfit)', covers=[-0.1, 0.2])
lv.claim(round(f(1e8), 4) == 1.5849 and near(f(1e10), 1.0), 'l4 hook readings 1.5849 and 1.0000', covers=[1.5849, 1.0])
lv.expect(L4, 'screens[0].widget.answer', round(s_clean, 4))
lv.expect(L4, 'screens[0].widget.wrong[1].value', round(2 * s_clean, 4))
G = [round(g(10.0 ** k), 6) for k in range(7, 12)]
txt = lv.text(L4, 'screens[1].canvas.state.points')
lv.claim(all(abs(p['y'] - gv) < 1e-12 for p, gv in zip(F[L4]['screens'][1]['canvas']['state']['points'], G)), 'l4 explore points are 1.69 + 406.4 N^-0.34 to 6 places', covers=G)
lv.claim(all(near(gv - 1.69, 406.4 * (10.0 ** k) ** -0.34, 1e-6) for gv, k in zip(G, range(7, 12))), 'l4 explore: at E = 1.69 the points lie on 406.4 N^-0.34', covers=[1.69])


def drops(E):                                         # successive log10 drops of L - E per decade of N
    z = [math.log10(gv - E) for gv in G]
    return [z[i + 1] - z[i] for i in range(4)]


d100, d169, d175 = drops(1.00), drops(1.69), drops(1.75)
lv.claim(all(abs(d100[i + 1]) < abs(d100[i]) for i in range(3)) and all(abs(x + 0.34) < 1e-4 for x in d169) and all(abs(d175[i + 1]) > abs(d175[i]) for i in range(3)) and abs(d175[3]) > 0.8,
         'l4 explore: at E = 1.00 the drops per decade shrink (still curved, flattening right), at 1.69 they are all -0.34, at 1.75 they grow and the last point drops below the line', covers=[1.00, 1.75])
r8, r10 = g(1e8), g(1e10)
lv.claim(round(r8, 4) == 2.4644 and round(r10, 4) == 1.8518, 'l4 curve readings 2.4644 and 1.8518', covers=[2.4644, 1.8518])
naive = math.log10(r10 / r8) / 2
naive_pf = slope_pf([1e8, 1e10], [r8, r10])
lv.claim(near(naive, naive_pf) and round(naive, 4) == -0.0621 and round(math.log10(1.8518 / 2.4644) / 2, 4) == -0.0621, 'l4 naive slope -0.0621 (closed form, polyfit, printed readings)', covers=[-0.0621])
lv.claim(round(math.log10(r10 / r8), 4) == -0.1241 and round(math.log10(1.8518 / 2.4644), 4) == -0.1241, 'l4 naive rise -0.1241', covers=[-0.1241])
lv.expect(L4, 'screens[2].widget.answer', round(naive, 4))
lv.expect(L4, 'screens[2].widget.wrong[1].value', round(2 * naive, 4))
red = slope_pf([1e8, 1e10], [r8 - 1.69, r10 - 1.69])
lv.claim(near(red, -0.34) and round(math.log10(0.1618 / 0.7744) / 2, 4) == -0.34, 'l4 reduced slope -0.34 (polyfit; printed 0.1618 / 0.7744)', covers=[-0.34, 0.7744, 0.1618, -0.68])
lv.claim(round(r8 - 1.69, 4) == 0.7744 and round(r10 - 1.69, 4) == 0.1618 and Fr('2.4644') - Fr('1.69') == Fr('0.7744') and Fr('1.8518') - Fr('1.69') == Fr('0.1618'), 'l4 reduced readings 0.7744 and 0.1618', covers=[0.7744, 0.1618])
lv.expect(L4, 'screens[3].widget.answer', round(red, 4))
ratio = 0.34 / -naive
lv.claim(ratio > 5 and -naive / 0.34 < 0.2, 'l4 trap: naive exponent under a fifth of 0.34 (over five times smaller)', covers=[ratio])
lv.literal('a fifth', why='the trap says the naive exponent is under a fifth of 0.34: 0.0621/0.34 = 0.183, checked by the claim above')
lv.claim(round(1 - 10 ** naive, 2) == 0.13 and round(10 ** -0.062, 2) == 0.87, 'l4 trap: the blog\'s 13% lower loss per tenfold', covers=[0.13, 0.062])
lv.claim(near(slope_pf([1e17, 1e23], [10 * c ** -0.05 for c in (1e17, 1e23)]), -0.05), 'l4 edge: the drawn compute line has slope -0.05', covers=[-0.05])
lit(['120', '20'], 'constants of the invented plot line, 120 N^2 and 20 tokens per parameter, given on the screen')
N = np.array([1e8, 1e9, 1e10]); C = 120 * N ** 2
lv.claim(near(slope_pf(N, 3 * C ** -0.05), -0.1) and near(2 * -0.05, -0.1), 'l4 edge: slope against N is twice that against C = 120N^2', covers=[-0.1, -0.025])
lv.claim(near(slope_pf(N, 3 * (6 * N * 1e10) ** -0.08), -0.08), 'l4 quiz: at fixed tokens the slope against N equals that against C', covers=[-0.08, 1e10])
lv.claim(near(slope_pf(N, 3 * (120 * N ** 2) ** -0.06), -0.12), 'review: at 20 tokens per parameter -0.06 against C is -0.12 against N', covers=[-0.06, -0.12, -0.36, -0.03])
ex = [int(x) for x in re.findall(r'10\^\{?(\d+)', lv.text(L4, 'screens[7].question'))]       # exponents read from the question: 7, 9 and 12
big, far = 10.0 ** ex[1], 10.0 ** ex[2]
lv.claim(ex == [7, 9, 12] and far / big == 1000 and math.log10(far / big) == 3 and far / (2 * big) == 500,
         'l4 generalise: the largest run and the target are read from the question; the target is 1,000 times the largest run and three decades past it (500 would be times twice the run)', covers=[1000])
lv.stated(L4, 'screens[7].widget.options', '1,000 times the largest run', far / big == 1000)
lv.stated(L4, 'screens[7].widget.options', 'is 1,000 times the largest run', far / big == 1000)
v = [20.0, 14.0, 9.8]
lv.claim(near(v[1] / v[0], 0.7) and near(v[2] / v[1], 0.7) and near(slope_pf([1e9, 1e10, 1e11], v), math.log10(0.7)), 'l4 transfer: factor 0.7 a decade (ratios, polyfit)', covers=[0.7, 20.0, 14.0, 9.8])
pred = v[2] * 0.7
lv.claim(round(pred, 2) == 6.86 and near(20 * (1e12 / 1e9) ** math.log10(0.7), pred, 1e-9), 'l4 transfer: 9.8% x 0.7 = 6.86% (and 20% x 0.7^3)', covers=[6.86, 0.0686])
lv.expect(L4, 'screens[8].widget.answer', round(pred / 100, 4))
lv.claim(near(v[2] - (v[1] - v[2]), 5.6) and round(math.log10(0.7), 3) == -0.155, 'l4 transfer slips: 9.8 - 4.2 = 5.6%; log10 0.7 = -0.155', covers=[0.056, 4.2, -0.155])
qs = math.log10(2.0 / 4.0) / 3
lv.claim(round(qs, 4) == -0.1003 and near(qs, slope_pf([1e6, 1e9], [4.0, 2.0])), 'l4 quiz slope -0.1003', covers=[-0.1003, 4.0, -0.301])
lv.expect(L4, 'quiz[0].widget.answer', round(qs, 4))
lv.expect(L4, 'quiz[0].widget.wrong[1].value', round(math.log10(0.5), 3))
h = lambda n: 2.0 + 50 * n ** -0.25
lv.claim(near(h(1e8), 2.5) and near(h(1e12), 2.05) and near(slope_pf([1e8, 1e12], [h(1e8) - 2, h(1e12) - 2]), -0.25), 'l4 quiz floor: 2.5, 2.05, reduced slope -0.25', covers=[2.5, 2.05, -0.25, 0.5, 0.05, 50])
lv.expect(L4, 'quiz[1].widget.wrong[0].value', round(math.log10(2.05 / 2.5) / 4, 4))
lv.claim(round(slope_pf([1e8, 1e12], [2.5, 2.05]), 4) == -0.0215, 'l4 quiz naive slope -0.0215', covers=[-0.0215])
lv.claim(near(slope_pf([1e8, 1e10], [1.5849, 1.0]), -0.1, 1e-5), 'l4 code example: -0.1 to 1e-5', covers=[-0.1])

# ------------------------------------------------------------------ review
lv.expect(RV, 'items[1].widget.options', '1.6')
lv.claim(round((2.8 + 1.5 + 0.6) / 3, 1) == 1.6, 'review: mean of 2.8, 1.5, 0.6 is about 1.6', covers=[1.6, 2.8, 1.5, 0.6])
ra, rb = ffl('4.1e8', '8.2e9'), ffl('1.6e8', '2.1e10')
lv.claim(ra == Fr(20172, 1000) * 10 ** 18 and rb == Fr(2016, 100) * 10 ** 18, 'review parity: 2.0172e19 and 2.016e19', covers=[2.0172e19, 2.016e19, 4.1e8, 8.2e9, 1.6e8, 2.1e10])
lv.expect(RV, 'items[2].widget.answer', round(float(ra / rb), 2))
lv.expect(RV, 'items[2].widget.wrong[0].value', round(410 / 160, 2))
lv.expect(RV, 'items[2].widget.wrong[1].value', round(8.2 / 21, 2))
lv.claim(round(float(ra / rb), 2) == 1.0, 'review parity ratio 1.00', covers=[1.0])
lit(['760', '0.8', '14.2', '50', '3'], INV)
r = [Fr('81.0'), Fr('82.5'), Fr('83.0'), Fr('83.5')]
Ir = r[3] - r[1] - r[2] + r[0]
lv.expect(RV, 'items[4].widget.answer', float(Ir))
lv.claim(Ir == -1 and r[3] - r[0] == Fr(5, 2) and (r[1] - r[0]) + (r[2] - r[0]) == Fr(7, 2), 'review interaction -1.0, joint 2.5, solo 3.5', covers=[-1.0, 2.5, 3.5, 1.5, 2.0, 81.0, 82.5, 83.0, 83.5])
loo = (r[3] - r[2]) + (r[3] - r[1])
lv.expect(RV, 'items[5].widget.answer', float(loo))
lv.claim(loo == (r[3] - r[0]) + Ir and r[3] - r[2] == Fr(1, 2), 'review LOO sum 0.5 + 1.0 = 1.5 = gain + interaction', covers=[0.5, 1.0, 1.5])
rs = math.log10(1.2 / 3.0) / 4
lv.claim(round(rs, 4) == -0.0995 and near(rs, slope_pf([1e7, 1e11], [3.0, 1.2])) and round(math.log10(0.4), 4) == -0.3979, 'review slope -0.0995, rise -0.3979', covers=[-0.0995, -0.3979, 0.4, 3.0, 1.2])
lv.expect(RV, 'items[6].widget.answer', round(rs, 4))
rf = math.log10(0.15 / 0.50) / 2
lv.claim(round(rf, 4) == -0.2614 and near(rf, slope_pf([1e8, 1e10], [2.30 - 1.8, 1.95 - 1.8])) and round(slope_pf([1e8, 1e10], [2.30, 1.95]), 4) == -0.0358,
         'review floor slope -0.2614, naive -0.0358', covers=[-0.2614, -0.0358, 0.15, 0.5, 0.3, 2.3, 1.95, 1.8])
lv.expect(RV, 'items[7].widget.answer', round(rf, 4))

# ------------------------------------------------------------------ homework
qt, qb2 = ffl('1.3e9', '3e10'), ffl('1.3e9', '2e10')
lv.claim(qt == 234 * 10 ** 18 and qb2 == 156 * 10 ** 18 and qt / qb2 == Fr(3, 2), 'homework longform: 2.34e20 against 1.56e20, 1.5 times', covers=[2.34e20, 1.56e20, 1.5, 1.3])
lv.claim(near(71.4 - 68.4, 3.0) and 2.5 + 2.0 == 4.5 and 4.5 - 3.0 == 1.5, 'homework longform: gain 3.0, LOO sum 4.5, implied interaction 1.5', covers=[71.4, 68.4, 3.0, 4.5, 2.5, 2.0, 1.5])
lit(['30', '20', '125'], INV + ' (tokens and parameters of the longform prompt)')
Nh = math.sqrt(1.2e21 / 120)
lv.claim(near(Nh, 10 ** 9.5, 1) and near(math.isqrt(12 * 10 ** 20 // 120), Nh, 1), 'homework FLOPs axis: N = sqrt(1.2e21/120) = 3.16e9', covers=[3.16e9, 1.2e21, 1e19])
lv.expect(HW, 'items[5].widget.answer', round(Nh / 1e9, 2))
lv.expect(HW, 'items[5].widget.wrong[0].value', round(math.sqrt(1.2e21 / 6) / 1e9, 2))
lv.expect(HW, 'items[5].widget.wrong[1].value', round(20 * Nh / 1e9, 2))
lv.claim(round(20 * Nh / 1e9, 2) == 63.25, 'homework: tokens 20N = 63.25 billion', covers=[63.25])
lit(['1.25'], 'the factor in the homework rule, given in the question')
lit(['10^-9', '10^-4', '10^6', '10^7', '10^8', '10^9', '10^11', '10^12', '10^18'], 'a test tolerance, a unit or an axis position (a power of ten), not a computed result')
lit(['1.25 \\times 10^8', '2.5 \\times 10^9', '7 \\times 10^9', '1.3 \\times 10^9', '1300', '410', '8.2', '160', '1.4'], INV + ' (parameters and tokens restated in another unit)')
lv.claim(ffl('1e8', '1e9') == ffl('2e8', '5e8') == 6 * 10 ** 17, 'l2 code test 6: a tie at 6e17', covers=['6 \\times 10^17'])
lv.claim(ffl('3.5e8', '7e9') / ffl('1.25e8', '1e9') == Fr(98, 5), 'l2 code test 5: Big is 19.6 times M', covers=[19.6])

# planted table: brute force over pairs, Fractions for compute
P = [('A', 3.5e8, 7e9, 10, 64.2), ('B', 4e8, 6e9, 10, 63.5), ('C', 3.5e8, 7e9, 1, 62.0), ('D', 7.6e8, 1.5e10, 10, 66.1), ('E', 2e8, 1.1e10, 10, 63.9)]
pairs = []
for i, a in enumerate(P):
    for b in P[i + 1:]:
        ca, cb = ffl(repr(a[1]), repr(a[2])), ffl(repr(b[1]), repr(b[2]))
        if max(ca, cb) / min(ca, cb) <= Fr(5, 4) and a[3] == b[3]:
            pairs.append([a[0], b[0], float(Fr(repr(a[4])) - Fr(repr(b[4])))])
lv.claim(pairs == [['A', 'B', 0.7], ['A', 'E', 0.3], ['B', 'E', -0.4]], 'homework planted table: exactly A-B 0.7, A-E 0.3, B-E -0.4 (3 of 10 pairs)', covers=[0.7, 0.3, -0.4])
lv.claim(ffl('1e8', '1.25e9') / ffl('1e8', '1e9') == Fr(5, 4) and ops.compute_ratio(6e17, 7.5e17) == 1.25, 'homework: boundary pair at exactly 1.25', covers=[1.25])
# fit_exponent on rounded readings: route B polyfit
P4 = [(1e7, 3.38), (1e8, 2.46), (1e9, 2.04), (1e10, 1.85), (1e11, 1.76)]
sl, ic = np.polyfit(np.log10([n for n, _ in P4]), np.log10([L - 1.69 for _, L in P4]), 1)
exp4 = eval(F['homework-1']['items'][2]['widget']['tests'][5]['expect'])
lv.claim(near(exp4['alpha'], -sl, 1e-12) and near(exp4['a'], 10 ** ic, 1e-9) and round(exp4['alpha'], 2) == 0.34 and exp4['n_min'] == 1e7 and exp4['n_max'] == 1e11,
         'homework perf: rounded readings give alpha 0.3448 (0.34 to two places), polyfit agrees', covers=[exp4['alpha'], exp4['a']])

# ------------------------------------------------------------------ every code widget: solution, starter and mutants in CPython
def norm(v):
    if hasattr(v, 'tolist') and not isinstance(v, (int, float, str)):
        v = v.tolist()
    if isinstance(v, tuple):
        v = list(v)
    if isinstance(v, dict):
        return {k: norm(x) for k, x in v.items()}
    return [norm(x) for x in v] if isinstance(v, list) else v


def same(a, b, cmp, tol):
    a, b = norm(a), norm(b)
    if isinstance(a, dict) or isinstance(b, dict):
        return isinstance(a, dict) and isinstance(b, dict) and set(a) == set(b) and all(same(a[k], b[k], cmp, tol) for k in a)
    if isinstance(a, list) or isinstance(b, list):
        return isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and all(same(x, y, cmp, tol) for x, y in zip(a, b))
    if cmp == 'isclose' and isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        rel = (tol or {}).get('rel', 0 if tol else 1e-9) or 0
        ab = (tol or {}).get('abs', 0 if tol else 1e-12) or 0
        return math.isclose(a, b, rel_tol=rel, abs_tol=ab)
    return a == b


def run(w, src):
    cwd = os.getcwd()
    os.chdir(DATA)
    res = []
    try:
        ns = {'__name__': '__zq__', '__learner_source__': src}
        exec(ZQ_LIB, ns)
        try:
            exec(w.get('prelude', ''), ns)
            exec(src, ns)
        except Exception:
            return [False] * len(w['tests'])
        for t in w['tests']:
            try:
                if t.get('setup'):
                    exec(t['setup'], ns)
                if t.get('compare') == 'raises':
                    try:
                        eval(t['call'], ns)
                        res.append(False)
                    except Exception as x:
                        res.append(t['expect'] in [k.__name__ for k in type(x).__mro__])
                    continue
                res.append(same(eval(t['call'], ns), eval(t['expect'], ns), t.get('compare', 'equal'), t.get('tol')))
            except Exception:
                res.append(False)
    finally:
        os.chdir(cwd)
    return res


def widgets(doc):
    for key in ('screens', 'items'):
        for i, s in enumerate(doc.get(key, [])):
            w = s.get('widget')
            if isinstance(w, dict) and w.get('kind') == 'code':
                yield f'{key}[{i}]', w, s.get('feedback', {}).get('byKey', {})


n_code = 0
for fid, doc in F.items():
    for path, w, bk in widgets(doc):
        n_code += 1
        r = run(w, w['solution'])
        lv.claim(all(r), f'{fid} {path}: the model solution passes all {len(r)} hidden tests in CPython' + ('' if all(r) else f' (fails {[i + 1 for i, x in enumerate(r) if not x]})'))
        lv.claim(not any(run(w, w['starter'])), f'{fid} {path}: the starter fails every test')
        ex = run({**w, 'tests': w['examples']}, w['solution'])
        lv.claim(all(ex), f'{fid} {path}: the examples pass with the solution')
        ms = w.get('mutants', [])
        lv.claim(len(ms) >= 2, f'{fid} {path}: {len(ms)} mutants')
        for m in ms:
            rm = run(w, m['source'])
            first = next((i + 1 for i, x in enumerate(rm) if not x), None)
            lv.claim(first == m['test'] and f"test-{m['test']}" in bk, f"{fid} {path}: mutant '{m['symptom'][:44]}' first fails test {m['test']}, which has a byKey line")
        lv.claim(all(any(m['test'] == int(k.split('-')[1]) for m in ms) for k in bk if k.startswith('test-')), f'{fid} {path}: every byKey test line is reached by a mutant')
lv.claim(n_code == 6, f'{n_code} code widgets in the level')

# the module agrees with the lesson solutions
ns = {}
exec(F[L4]['screens'][6]['widget']['solution'], ns)
lv.claim(near(ns['loglog_slope']([1e7, 1e8, 3e8, 1e10], [2.0, 1.6, 1.5, 1.0]), ops.loglog_slope([1e7, 1e8, 3e8, 1e10], [2.0, 1.6, 1.5, 1.0]), 1e-12)
         and near(ops.loglog_slope([1e7, 1e8, 3e8, 1e10], [2.0, 1.6, 1.5, 1.0]), slope_pf([1e7, 1e8, 3e8, 1e10], [2.0, 1.6, 1.5, 1.0]), 1e-12),
         'module loglog_slope = lesson solution = numpy polyfit (-0.100078)', covers=[-0.100078, 0.0621, 1.6, 1.5, 2.0])
lv.claim(near(ops.slope_after_offset([1e8, 1e10], [r8, r10], 1.69), -0.34, 1e-9), 'module slope_after_offset gives -0.34')


# ------------------------------------------------------------------ problems-1 (two routes each: exact Fractions or closed forms, then numpy or the module)
PR = 'problems'


def pnode(path):
    doc = F['problems-1']
    for k in re.findall(r'[^.\[\]]+', path):
        doc = doc[int(k)] if k.isdigit() else doc[k]
    return doc


def pkey(path, value, label):
    w = pnode(path)
    t = w['tol']['abs']
    lv.claim(abs(w['answer'] - value) <= t + 1e-12, f'problems-1 {path}: key {w["answer"]} holds {label} = {value:.6g} (tol {t})', covers=[value])


def pslip(path, wid, value, label):
    w = pnode(path)
    e = [x for x in w['wrong'] if x['id'] == wid][0]
    t = e['tol']['abs']
    lv.claim(abs(e['value'] - value) <= t + 1e-12 and abs(value - w['answer']) > w['tol']['abs'],
             f'problems-1 {path}: slip {wid} = {e["value"]} from {label} = {value:.6g}, outside the key band', covers=[value])


lit(['1.1', '0.9', '58.2', '60.6', '30', '24', '64.0', '65.5', '66.0', '66.3', '0.4', '3.10', '2.60', '7.2', '1.90',
     '3.20', '3.04', '2.70', '0.16'], 'an input of an invented abstract, table or plot in problems-1, given in the stem')

# P1 KiteNorm: claim size, 6ND, ratio
g1 = Fr('60.6') - Fr('58.2')
lv.claim(g1 == Fr('2.4') and near(60.6 - 58.2, 2.4, 1e-9), 'P1 claim size 60.6 - 58.2 = 2.4 (Fraction and float)', covers=[2.4])
pkey('items.0.parts.0.widget', float(g1), 'gap in points')
pslip('items.0.parts.0.widget', 'relative', float(g1 / Fr('58.2') * 100), 'gain as a per cent of 58.2')
ck = ffl('1.1e9', '30e9')
cb = ffl('0.9e9', '24e9')
lv.claim(ck == Fr('1.98e20') and near(ops.training_flops(1.1e9, 30e9), 1.98e20, 1e6) and cb == Fr('1.296e20') and near(ops.training_flops(0.9e9, 24e9), 1.296e20, 1e6),
         'P1 6ND: KiteNorm 1.98e20, baseline 1.296e20 (Fraction and module)', covers=[1.98, 1.296, 6, 1.98e20, 1.296e20, 1.1e9, 30e9, 0.9e9, 24e9, 1e20])
pkey('items.0.parts.1.widget', float(ck / Fr('1e20')), 'KiteNorm 6ND / 1e20')
pslip('items.0.parts.1.widget', 'forward', float(2 * Fr('1.1e9') * Fr('30e9') / Fr('1e20')), '2ND / 1e20')
pslip('items.0.parts.1.widget', 'no-six', float(Fr('1.1e9') * Fr('30e9') / Fr('1e20')), 'ND / 1e20')
rk = ck / cb
lv.claim(rk == Fr(55, 36) and near(ops.compute_ratio(1.98e20, 1.296e20), 1.5277777, 1e-6) and round(float(rk), 2) == 1.53 and round(1.98 / 1.296, 2) == 1.53,
         'P1 ratio 55/36 = 1.5278 (Fraction, module, printed 1.98/1.296)', covers=[1.53, 1.5278])
pkey('items.0.parts.2.widget', float(rk), 'compute ratio')
pslip('items.0.parts.2.widget', 'params', 1.1 / 0.9, 'parameter ratio')
pslip('items.0.parts.2.widget', 'tokens', 30 / 24, 'token ratio')
pslip('items.0.parts.2.widget', 'inverse', float(1 / rk), 'baseline over KiteNorm')
lv.shown_route(PR, 'items[0].parts[2]', lambda a, b: a / b, (1.98, 1.296), exact_inputs=(float(ck) / 1e20, float(cb) / 1e20))
lv.claim(round(float(1 / rk), 2) == 0.65 and round(1 / 1.53, 2) == 0.65, 'P1 option: the baseline had 0.65 of KiteNorm\'s compute (1/1.53)', covers=[0.65])
lv.claim(round(float(g1 / Fr('58.2') * 100), 1) == 4.1, 'P1 option and slip: 2.4/58.2 = 4.1%', covers=[4.1])

# P2 TidyMix: interaction, leave-one-out sum, main effect, spread of the interaction
y0, yc, yr, ycr = Fr('64.0'), Fr('65.5'), Fr('66.0'), Fr('66.3')
I2 = ycr - yc - yr + y0
e2 = ops.ablation_effects(64.0, 65.5, 66.0, 66.3)
lv.claim(I2 == Fr('-1.2') and near(e2['interaction'], -1.2, 1e-9), 'P2 interaction -1.2 (Fraction and module)', covers=[-1.2, 1.2])
pkey('items.1.parts.0.widget', float(I2), 'interaction')
pslip('items.1.parts.0.widget', 'sign', float(-I2), 'sign turned round')
pslip('items.1.parts.0.widget', 'solo-sum', float((yc - y0) + (yr - y0)), 'solo gains added')
pslip('items.1.parts.0.widget', 'joint', float(ycr - y0), 'joint gain')
loo = (ycr - yr) + (ycr - yc)
lv.claim(loo == (ycr - y0) + I2 == Fr('1.1') and near(e2['loo_a'] + e2['loo_b'], 1.1, 1e-9) and ycr - yr == Fr('0.3') and ycr - yc == Fr('0.8'),
         'P2 leave-one-out costs 0.3 + 0.8 = 1.1 = 2.3 - 1.2 (Fraction identity and module)', covers=[1.1, 0.3, 0.8, 2.3])
pkey('items.1.parts.1.widget', float(loo), 'sum of leave-one-out costs')
pslip('items.1.parts.1.widget', 'joint', float(ycr - y0), 'joint gain')
pslip('items.1.parts.1.widget', 'solo-sum', float((yc - y0) + (yr - y0)), 'solo gains added')
mr = ((yr - y0) + (ycr - yc)) / 2
lv.claim(mr == (yr - y0) + I2 / 2 == Fr('1.4') and near(e2['main_b'], 1.4, 1e-9) and yr - y0 == Fr('2.0') and yc - y0 == Fr('1.5') and I2 / 2 == Fr('-0.6'),
         'P2 main effect of R (2.0 + 0.8)/2 = 2.0 - 0.6 = 1.4 (Fraction and module)', covers=[1.4, 2.0, 1.5, 0.6, 3.5])
pkey('items.1.parts.2.widget', float(mr), 'main effect of R')
pslip('items.1.parts.2.widget', 'solo', float(yr - y0), 'R alone')
pslip('items.1.parts.2.widget', 'loo', float(ycr - yc), 'R beside C')
sdI = math.sqrt(4 * 0.4 ** 2)
rng_p = np.random.default_rng(11)
sim = rng_p.normal(0, 0.4, (200000, 4)) @ np.array([1, -1, -1, 1])
lv.claim(near(sdI, 0.8, 1e-12) and abs(sim.std() - 0.8) < 0.005, f'P2 spread of the interaction 2 x 0.4 = 0.8 (formula; simulation {sim.std():.4f})', covers=[0.8])
z2 = abs(float(I2)) / sdI
pkey('items.1.parts.3.widget', z2, '1.2 / 0.8')
pslip('items.1.parts.3.widget', 'one-run', abs(float(I2)) / 0.4, '1.2 / 0.4')
pslip('items.1.parts.3.widget', 'two-runs', abs(float(I2)) / (math.sqrt(2) * 0.4), '1.2 / (sqrt 2 x 0.4)')
lv.claim(near(z2, 1.5, 1e-9) and abs(float(I2)) / float(np.std(sim) ) < 1.52, 'P2: the interaction is 1.5 of its own spreads (and by simulation)', covers=[1.5])
lv.claim(ycr > yr, 'P2 harm option: the full model 66.3 still beats R alone 66.0')

# P3 compute axis: N, slope against C, slope against N, extrapolation
k3 = 6 * 30
N_hi = math.sqrt(7.2e20 / k3)
N_lo = math.sqrt(7.2e18 / k3)
lv.claim(k3 == 180 and Fr('7.2e20') / 180 == Fr('4e18') and near(N_hi, 2e9, 1e-3) and near(N_lo, 2e8, 1e-4) and near(6 * N_hi * 30 * N_hi, 7.2e20, 1e8),
         'P3 C = 180N^2: N = sqrt(4e18) = 2.00e9 and 2e8 (closed form; back through 6ND)', covers=[180, 4, 2.0, 2, 4e18, 2e8, 2e9, 7.2e20, 7.2e18])
pkey('items.2.parts.0.widget', N_hi / 1e9, 'N of the larger run in billions')
pslip('items.2.parts.0.widget', 'no-thirty', math.sqrt(7.2e20 / 6) / 1e9, 'sqrt(C/6) in billions')
pslip('items.2.parts.0.widget', 'no-six', math.sqrt(7.2e20 / 30) / 1e9, 'sqrt(C/30) in billions')
Cs, Ls, E3 = [7.2e18, 7.2e20], [3.10, 2.60], 1.90
sC = (math.log10(Ls[1] - E3) - math.log10(Ls[0] - E3)) / (math.log10(Cs[1]) - math.log10(Cs[0]))
lv.claim(near(sC, ops.slope_after_offset(Cs, Ls, E3), 1e-12) and near(sC, float(np.polyfit(np.log10(Cs), np.log10(np.array(Ls) - E3), 1)[0]), 1e-12),
         f'P3 slope of log(L - E) against log C {sC:.6f} (closed form, module, polyfit)', covers=[-0.1170, 1.20, 0.70, -0.11704])
lv.claim(round(math.log10(0.70) - math.log10(1.20), 5) == -0.23408 and round(-0.23408 / 2, 5) == -0.11704, 'P3 printed working: -0.23408 / 2 = -0.11704', covers=[-0.23408])
pkey('items.2.parts.1.widget', sC, 'slope against C')
lv.shown_route(PR, 'items[2].parts[1]', lambda a_, b_: (a_ - b_) / 2, (round(math.log10(0.70), 4), round(math.log10(1.20), 4)), exact_inputs=(math.log10(0.70), math.log10(1.20)), label='4-place logs, as W1 of the second read')
lv.shown_route(PR, 'items[2].parts[1]', lambda a_: a_ / 2, (-0.23408,), label='the printed -0.23408 halved')
lv.claim(all(abs(v - -0.11705) <= 1e-4 for v in (-0.1170, -0.1171, -0.11704, -0.11705, sC)) and abs(-0.0382 - -0.11705) > 1e-4 and abs(-0.2341 - -0.11705) > 1e-4,
         'P3 slope band: 1e-4 about -0.11705 holds -0.1170, -0.1171, -0.11704 and the exact value, with margin; the slips lie outside', covers=[-0.11705])
pslip('items.2.parts.1.widget', 'no-floor', ops.loglog_slope(Cs, Ls), 'slope of log L against log C')
pslip('items.2.parts.1.widget', 'one-decade', 2 * sC, 'change in log(L - E) over one decade')
pslip('items.2.parts.1.widget', 'sign', -sC, 'sign dropped')
sN = ops.slope_after_offset([N_lo, N_hi], Ls, E3)
lv.claim(near(sN, 2 * sC, 1e-12) and round(sN, 4) == -0.2341 and round(2 * -0.1170, 4) == -0.2340, f'P3 slope against N {sN:.6f} = 2 x slope against C (module on N; doubling)', covers=[-0.2341])
pkey('items.2.parts.2.widget', sN, 'slope against N')
lv.shown_route(PR, 'items[2].parts[2]', lambda s: 2 * s, (-0.1170,), exact_inputs=(sC,))
lv.shown_route(PR, 'items[2].parts[2]', lambda s: 2 * s, (-0.1171,), label='the typed slope -0.1171')
lv.shown_route(PR, 'items[2].parts[2]', lambda s: 2 * s, (-0.11705,), label='the 4-place route of part 2')
pslip('items.2.parts.2.widget', 'same', sC, 'slope against C kept')
pslip('items.2.parts.2.widget', 'halved', sC / 2, 'slope against C halved')
pslip('items.2.parts.2.widget', 'sign', -sN, 'sign dropped')
L10 = E3 + (Ls[1] - E3) * 10 ** sN
lv.claim(near(L10, 1.90 + 0.70 * 0.70 / 1.20, 1e-12) and round(L10, 4) == 2.3083 and round(10 ** -0.2341, 4) == 0.5833 and round(0.70 * 0.5833, 4) == 0.4083 and round(1.90 + 0.4083, 4) == 2.3083,
         f'P3 law at 2e10: {L10:.6f} = 1.90 + 0.70 x (0.70/1.20) (power and exact ratio); printed 0.5833, 0.4083', covers=[2.3083, 0.5833, 0.4083, 2.31])
pkey('items.2.parts.3.widget', L10, 'loss at 2e10')
lv.shown_route(PR, 'items[2].parts[3]', lambda e, d, s: e + d * 10 ** s, (1.90, 0.70, -0.2341), exact_inputs=(E3, 0.70, sN))
lv.shown_route(PR, 'items[2].parts[3]', lambda e, d, s: e + d * 10 ** s, (1.90, 0.70, -0.2340), label='slope carried as -0.2340 from -0.1170')
pslip('items.2.parts.3.widget', 'compute-slope', E3 + (Ls[1] - E3) * 10 ** sC, 'one decade of N at the slope against C')
raw = Ls[1] * 10 ** ops.loglog_slope([N_lo, N_hi], Ls)
pslip('items.2.parts.3.widget', 'no-floor', raw, 'straight line through the raw losses')
lv.claim(near(raw, 2.60 * 2.60 / 3.10, 1e-12) and round(raw, 2) == 2.18, 'P3 floor option: the raw straight line gives 2.18', covers=[2.18])
lv.claim(2e10 / N_hi > 9.99 and round(math.log10(2e10 / N_hi), 6) == 1.0, 'P3: 2e10 is one decade past the larger run', covers=[2e10])

# P4 gain shrinks with size: interaction with size, slope, extrapolated cut
b8, a8, b9, a9 = Fr('3.20'), Fr('3.04'), Fr('2.70'), Fr('2.60')
I4 = a9 - a8 - b9 + b8
e4 = ops.ablation_effects(3.20, 3.04, 2.70, 2.60)
lv.claim(I4 == Fr('0.06') and near(e4['interaction'], 0.06, 1e-9) and b8 - a8 == Fr('0.16') and b9 - a9 == Fr('0.10'),
         'P4 interaction with size 0.06 (Fraction and module); cuts 0.16 and 0.10', covers=[0.06, 0.16, 0.10])
pkey('items.3.parts.0.widget', float(I4), 'interaction with size')
pslip('items.3.parts.0.widget', 'reversed', float((b9 - a9) - (b8 - a8)), 'cut at 1e9 less cut at 1e8')
pslip('items.3.parts.0.widget', 'summed', float((b9 - a9) + (b8 - a8)), 'cuts added')
sb = ops.loglog_slope([1e8, 1e9], [3.20, 2.70])
sa = ops.loglog_slope([1e8, 1e9], [3.04, 2.60])
lv.claim(near(sb, math.log10(0.84375), 1e-12) and near(sb, slope_pf([1e8, 1e9], [3.20, 2.70]), 1e-12) and Fr('2.70') / Fr('3.20') == Fr('0.84375') and round(sa, 4) == -0.0679,
         f'P4 slopes {sb:.6f} and {sa:.6f} (module, polyfit, exact ratio 0.84375)', covers=[-0.0738, -0.0679, 0.84375])
pkey('items.3.parts.1.widget', sb, 'base slope')
pslip('items.3.parts.1.widget', 'natural', math.log(2.70 / 3.20), 'natural-log slope')
pslip('items.3.parts.1.widget', 'sign', -sb, 'sign dropped')
pb, pa = 2.70 * 10 ** sb, 2.60 * 10 ** sa
cut = pb - pa
lv.claim(near(pb, float(b9 * b9 / b8), 1e-12) and near(pa, float(a9 * a9 / a8), 1e-12) and round(cut, 3) == 0.054 and round(cut, 4) == 0.0544 and round(pb, 4) == 2.2781 and round(pa, 4) == 2.2237,
         f'P4 one decade on: base {pb:.5f}, A {pa:.5f}, cut {cut:.5f} (power and exact ratio)', covers=[0.054, 0.0544, 2.2781, 2.2237])
lv.claim(round(2.70 * 10 ** -0.0738, 4) == 2.2781 and round(2.60 * 10 ** -0.0679, 4) == 2.2237 and round(2.2781 - 2.2237, 3) == 0.054, 'P4 printed working from the 4-place slopes')
pkey('items.3.parts.2.widget', cut, 'cut at 1e10')
lv.shown_route(PR, 'items[3].parts[2]', lambda s1, s2: 2.70 * 10 ** s1 - 2.60 * 10 ** s2, (-0.0738, -0.068), label='A slope rounded to 3 places')
lv.shown_route(PR, 'items[3].parts[2]', lambda s1, s2: 2.70 * 10 ** s1 - 2.60 * 10 ** s2, (-0.0738, -0.0679), exact_inputs=(sb, sa))
pslip('items.3.parts.2.widget', 'linear', float((b9 - a9) - I4), 'the cut shrinking by 0.06 again')
pslip('items.3.parts.2.widget', 'base-slope', pb - 2.60 * 10 ** sb, 'base slope used for A')
lv.claim(float((b8 - a8 + b9 - a9) / 2) == 0.13 and sa > sb, 'P4 options: the average cut 0.13; A\'s line is shallower', covers=[0.13])

lv.check_wrongs()
lv.report()
