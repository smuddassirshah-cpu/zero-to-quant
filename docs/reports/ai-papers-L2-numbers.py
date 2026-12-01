"""ai-papers level 2 (Replicate one result): every stated number recomputed by a second route.

Data. `--write` writes app/content/data/ai/ai-papers-chinchilla-synthetic.csv (25 synthetic losses from the published law with
1% noise, default_rng(2026)) and ai-papers-l2-runs.json (the 120 phase-diagram runs, the 6 runs of the cell r = 1, S = 0, and
200 bootstrap refits of a). A normal run regenerates the CSV in memory and compares it byte for byte, retrains every seed of the
six cells whose seeds disagree and seed 0 of every other cell (compared with the file on what the screens show: classes, losses to
2e-6, weights to 2e-3, because the last digits move with the BLAS build), refits all 200 bootstrap resamples (bands on the
quantiles, which hold under any thread setting), and reads the phase grid from the file.

Machine dependence. The Huber fit's last digits move with the BLAS thread setting and in Pyodide (A 476.21 to 476.29, B 381.39 to
381.61, beta 0.28153 to 0.28156, the bootstrap upper quantile 0.4945 to 0.5007). The screens state it at the precision that holds
everywhere (A 476, B 381 to 382, alpha 0.3488, beta 0.282, a 0.4466, the interval about 0.39 to about 0.5) and this script checks
bands. Run it through the CI runner and directly with default threads (ZQ_NUMBERS_STRICT=1); both exit 0.

Routes. Closed forms by the module and by plain math; the allocation by closed form and by a bounded search; the law by the module
and by math; the fit by the module (L-BFGS-B, tight stopping rule, 72 starts) and by an independent objective (logaddexp.reduce,
L-BFGS-B then Nelder-Mead polish); the least-squares fit by scipy.least_squares and by L-BFGS-B on the summed squares; the grid
classes by the module rule and by a sign-product rule, with each cell's seed agreement; bootstrap quantiles by numpy and by hand.
Every code widget's hidden tests run in CPython with its solution, its starter and each recorded mutant. Strict coverage.
Run through tools/run-number-scripts.mjs (venv Python, one BLAS thread).
"""
import hashlib, json, math, os, re, sys, time, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
sys.path.insert(0, DATA)
import numpy as np
from scipy import optimize
from numbers_lib import Level, ZQ_LIB
import interp_ops_l3 as io3
import ai_papers_ops_l2 as ap

T0 = time.time()
WRITE = '--write' in sys.argv
lv = Level("ai-papers", 2, coverage="strict")
F = lv.files
L5, L6, L7, L8, RV, HW = 'l5-a-replication-target', 'l6-the-phase-diagram', 'l7-fitting-a-scaling-law', 'l8-when-it-does-not-match', 'review', 'homework'
CSV = os.path.join(DATA, 'ai-papers-chinchilla-synthetic.csv')
RUNS = os.path.join(DATA, 'ai-papers-l2-runs.json')


def near(a, b, t=1e-9):
    return abs(a - b) <= t


def lit(vals, why):
    for v in vals:
        lv.literal(v, why=why)


def r4(x):
    return round(x, 4)


# ------------------------------------------------------------------ the frozen module and the data file
sha = hashlib.sha256(open(os.path.join(DATA, 'interp_ops_l3.py'), 'rb').read()).hexdigest()
lv.claim(sha == '46714ccddcf1eb2a5dfbeb595c8fa4536427027ba41011beb62b4414a971c1d9', 'interp_ops_l3.py is the frozen v1.0 (SHA-256 46714ccddcf1...), shipped byte for byte')
P = dict(ap.PUBLISHED)
E0, A0, B0, AL0, BE0 = P['E'], P['A'], P['B'], P['alpha'], P['beta']
lv.claim((E0, A0, B0, AL0, BE0) == (1.69, 406.4, 410.7, 0.3392, 0.2849), 'published constants in the module are the ones quoted on screen', covers=[1.69, 406.4, 410.7, 0.3392, 0.2849])
NA, DA, LA = ap.make_synthetic(2026)
rng = np.random.default_rng(2026)                                        # route B: the generator written out again
grid = [(n, d) for n in (1e7, 3e7, 1e8, 3e8, 1e9) for d in (2e8, 6e8, 2e9, 6e9, 2e10)]
LB = [(E0 + A0 / n ** AL0 + B0 / d ** BE0) * math.exp(e) for (n, d), e in zip(grid, rng.normal(0, 0.01, 25))]
lv.claim(max(abs(a - b) for a, b in zip(LA, LB)) < 1e-12, 'synthetic losses: module and a second writing of the generator agree to 1e-12')
text = 'params,tokens,loss\n' + ''.join('%d,%d,%.6f\n' % (n, d, l) for n, d, l in zip(NA, DA, LA))
if WRITE:
    open(CSV, 'w').write(text)
lv.claim(open(CSV).read() == text, 'ai-papers-chinchilla-synthetic.csv equals the regenerated text byte for byte')
D0 = np.loadtxt(CSV, delimiter=',', skiprows=1)
N, D, L = D0[:, 0], D0[:, 1], D0[:, 2]
lv.claim(len(L) == 25 and near(L.min(), 2.543416) and near(L[0], 5.137632) and near(L[4], 3.908278) and near(L[12], 3.39343), 'the file: 25 rows; lowest 2.5434; at N = 1e7 the loss falls from 5.14 to 3.91', covers=[2.5434, 5.14, 3.91, 25])

# ------------------------------------------------------------------ published-constant figures (route A module, route B math)
a_pub = BE0 / (AL0 + BE0)
lv.claim(near(r4(a_pub), 0.4565) and r4(0.2849 / 0.6241) == 0.4565, 'a = 0.2849 / 0.6241 = 0.4565', covers=[0.4565, 0.6241])
def alloc_math(C, al, be, A=A0, B=B0):
    G = (al * A / (be * B)) ** (1 / (al + be))
    n = G * (C / 6) ** (be / (al + be))
    return G, n, C / (6 * n), C / (6 * n * n)
C = 5.76e23
G4, N4, D4, R4 = alloc_math(C, AL0, BE0)
G2, N2, D2, R2 = alloc_math(C, 0.34, 0.28)
mA, mB = ap.allocation(C, P), ap.allocation(C, dict(P, alpha=0.34, beta=0.28))
nA, nB = ap.allocation_numeric(C, P), ap.allocation_numeric(C, dict(P, alpha=0.34, beta=0.28))
lv.claim(near(mA[0], N4, 1) and abs(nA[0] / N4 - 1) < 1e-6 and round(N4 / 1e10, 3) == 4.031 and round(D4 / 1e12, 3) == 2.382 and round(R4, 2) == 59.08,
         'four-place: N_opt 4.031e10, D_opt 2.382e12, 59.08 tokens a parameter (closed form, module, bounded search)', covers=[4.031e10, 2.382e12, 59.08, 40.31, 40.3, 4.031, 2.382, 59.1, 2.3815, 4.0310])
lv.claim(near(mB[0], N2, 1) and abs(nB[0] / N2 - 1) < 1e-6 and round(N2 / 1e10, 3) == 3.219 and round(R2, 2) == 92.65,
         'two-place: N_opt 3.219e10 (32.19 billion), 92.65 tokens a parameter', covers=[3.219e10, 32.19, 32.2, 92.65, 92.6, 3.219])
lv.claim(round(G2, 4) == 1.3447 and round(0.28 / 0.62, 5) == 0.45161 and round(G4, 4) == 1.3004, 'G = 1.3447 and a = 0.45161 for the rounded exponents', covers=[1.3447, 0.45161, 0.62])
lv.shown_route(L8, 'screens[2].widget', lambda g, a_, c6: g * c6 ** a_ / 1e9, (1.3447, 0.451613, 9.6e22), exact_inputs=(G2, 0.28 / 0.62, C / 6))
lv.shown_route(L8, 'screens[2].widget', lambda g, a_, c6: g * c6 ** a_ / 1e9, (1.3447, 0.45161, 9.6e22), label='five-place a')
lv.shown_route(L8, 'screens[3].widget', lambda dd, nn: dd / nn, (2.3815e12, 4.0310e10), exact_inputs=(D4, N4))
lv.shown_route(L8, 'screens[3].widget', lambda dd, nn: dd / nn, (2.382e12, 4.031e10), label='four-figure inputs')
lv.claim(round(0.28 / 0.62, 6) == 0.451613, 'l8 hint: a = 0.28 / 0.62 = 0.451613', covers=[0.451613])
lv.claim(round(1 - N2 / N4, 2) == 0.2 and round(N2 / N4, 3) == 0.799, 'rounding moves N_opt by a fifth (0.799 of the four-place answer)', covers=[0.2])
lv.claim(near(C / 6, 9.6e22, 1e9), 'C/6 = 9.6e22', covers=[9.6e22, 5.76e23])
for (n, d, want, a_t, b_t) in [(70e9, 1.4e12, 1.9174, 0.0852, 0.1423), (280e9, 300e9, 1.9639, None, None), (1e8, 2e9, 3.3956, 0.7859, 0.9197), (1e9, 2e10, 2.5271, 0.3599, 0.4773)]:
    la = ap.chinchilla_loss(n, d, P)
    lb = E0 + A0 * math.exp(-AL0 * math.log(n)) + B0 * math.exp(-BE0 * math.log(d))
    ok = near(la, lb, 1e-12) and r4(la) == want and (a_t is None or (r4(A0 / n ** AL0) == a_t and r4(B0 / d ** BE0) == b_t))
    lv.claim(ok, f'law at N = {n:g}, D = {d:g}: {want} (module and math), terms {a_t}, {b_t}', covers=[want] + ([a_t, b_t] if a_t else []))
lv.claim(round(6 * 70e9 * 1.4e12 / 1e23, 2) == 5.88 and round(6 * 280e9 * 300e9 / 1e23, 2) == 5.04, '6ND for the two points: 5.88e23 and 5.04e23')
lv.claim(r4(ap.chinchilla_loss(70e9, 1.4e12, P) - E0) == 0.2274 and r4(E0 + A0 / 70e9 ** BE0 + B0 / 1.4e12 ** AL0) == 2.0517, 'l7 slips: no E 0.2274, swapped exponents 2.0517', covers=[0.2274, 2.0517])
lv.claim(r4(ap.chinchilla_loss(1e8, 2e9, P) - E0) == 1.7056 and r4(ap.chinchilla_loss(1e9, 2e10, P) - E0) == 0.8371, 'quiz and review slips without E: 1.7056 and 0.8371', covers=[1.7056, 0.8371])
lv.claim(near(L[12], 3.39343) and near(L[24], 2.543416), 'the synthetic losses beside the law: 3.3934 at (1e8, 2e9) and 2.5434 at (1e9, 2e10)', covers=[3.3934, 2.5434])
secs = ap.runtime_estimate(C, 2.1e9)
lv.claim(near(secs, C / 2.1e9) and round(secs / 1e14, 3) == 2.743 and round(secs / 3.156e7 / 1e6, 1) == 8.7 and round(secs / (365.25 * 86400) / 1e6, 1) == 8.7,
         'runtime 2.743e14 s, 8.7 million years by 3.156e7 s and by 365.25-day years', covers=[2.743e14, 2.7e14, 8.7, 2.1, 2.1e9, 3.156e7, 3.2e7, 2.743])
lv.claim(round(C / 3.156e7 / 1e16, 3) == 1.825 and round(C / 3.156e7 / 1e16, 2) == 1.83 and round(C / 3.156e7 / 2.1e9 / 1e6, 1) == 8.7 and round(secs / 3.156e7 / 1e6, 2) == 8.69, 'one year needs 1.825e16 FLOPs a second, 8.7 million times the browser', covers=[1.825, 1.83, 1.825e16, 1.83e16, 8.69])
lv.claim(round(C / 86400 / 1e16, 1) == 666.7, 'slip: seconds in a day give 666.7 (units of 1e16)', covers=[666.7])
lv.claim(round(math.log10(2.1e9), 2) == 9.32 and round(math.log10(C / 3.156e7), 2) == 16.26, 'slider: the browser is 10^9.32 FLOPs a second; one year needs 10^16.26', covers=[9.32, 0.32, 16.26])
lv.claim(ap.grid_time(20, 6, 0.75) == 90.0 and 20 * 6 * 0.75 == 90 and ap.grid_time(20, 6, 0.85) == 102.0 and ap.grid_time(4 * 5, 3, 0.75) == 45, 'grid times 90 s, 102 s and 45 s', covers=[90, 102, 45, 0.75, 0.85, 120, 60, 15])
lit(['0.75'], 'the measured time of one 3,000-step toy run in Pyodide 0.27.7 (0.73 s, node on this machine), rounded; not reproducible in CI')
lv.claim(near(1e15 / 2.1e9 / 86400, 5.5114, 1e-4) and round(1e15 / 2.1e9) == 476190 and round(1e15 / 2.1e9 / 3600, 1) == 132.3, 'quiz: 1e15 FLOPs is 476,190 s, 5.5 days, 132.3 hours', covers=[5.5, 476190, 132.3, 86400, 1e15, 476190 / 86400, 24])
se = 3.0 / math.sqrt(120)
lv.claim(round(2 * se, 2) == 0.55 and round(se, 4) == 0.2739 and round(2 * 3.0 / 120, 2) == 0.05 and near(0.70 - 0.52, 0.18) and round(math.sqrt(120), 2) == 10.95,
         'broker band: 2 x 3.0 / sqrt(120) = 0.55%, one se 0.27%, slip 0.05%, gap 0.18', covers=[0.55, 0.0055, 0.0027, 0.0005, 0.18, 10.95, 0.70, 0.52, 3.0, 0.152, 1.248])
lv.claim(near(abs(0.40 - 0.4565), 0.0565) and 2 * 0.03 == 0.06, 'quiz: gap 0.0565 within 2 x 0.03 = 0.06', covers=[0.0565, 0.06, 0.03, 0.40])
lv.claim(near(1.8e17 / 5e12, 36000) and near(1.8e17 / 5e12 / 3600, 10) and near(1.8e17 / 5e12 / 60, 600), 'review: 36,000 s = 10 hours (600 minutes)', covers=[36000, 10, 600, 3600, 1.8e17, 5e12])
lv.claim(near(abs(0.430 - 0.4565), 0.0265), 'review: a miss by 0.0265', covers=[0.0265, 0.430])
lv.claim(r4(0.25 / 0.55) == 0.4545 and r4(0.30 / 0.55) == 0.5455, 'review: a = 0.4545 (alpha share 0.5455)', covers=[0.4545, 0.5455])
Gr, Nr, Dr, Rr = alloc_math(1e22, 0.34, 0.28)
G4b, N4b, _, _ = alloc_math(1e22, AL0, BE0)
lv.claim(round(Nr / 1e9, 2) == 5.16 and round(N4b / 1e9, 2) == 6.34 and round(G2 * 1e22 ** (0.28 / 0.62) / 1e9, 2) == 11.59 and round(1 - Nr / N4b, 3) == 0.185 and round(1e22 / 6 / 1e21, 3) == 1.667,
         'review: 5.16 against 6.34 billion at 1e22 (18.5% lower); slip without /6 11.59', covers=[5.16, 6.34, 11.59, 0.185, 1.667, 18.5, 1e22 / 6, 1e22])
n24 = ap.allocation(1e24, P)[0]
lv.claim(round(n24 / 1e10, 3) == 5.185 and round(1e24 / (6 * 5.185e10 ** 2), 1) == 62.0 and round((5.185e10) ** 2 / 1e21, 3) == 2.688 and round(1e24 / 5.185e10 ** 2, 1) == 372.0,
         'l8 quiz: 5.185e10 at 1e24, 62.0 tokens a parameter (slip 371.9)', covers=[5.185e10, 62.0, 2.689, 372.0, 371.9, 1e24, 5.185, n24 ** 2])
lv.claim(round(alloc_math(1e21, AL0, BE0)[3], 2) == 33.98, 'allocation at 1e21: 33.98 tokens a parameter')
h = lambda r, d: (0.5 * r * r if abs(r) <= d else d * (abs(r) - 0.5 * d))
lv.claim(near(h(0.004, 1e-3), 3.5e-6, 1e-15) and near(0.5 * 0.004 ** 2, 8e-6, 1e-15) and near(1e-3 * 0.004, 4e-6, 1e-15) and near(0.004 - 0.0005, 0.0035), 'Huber at 0.004: 3.5e-6 (half-square 8e-6, no half 4e-6)', covers=[3.5, 8, 4, 0.0035, 0.004, 0.0005])
lv.claim(near(h(-0.0025, 1e-3), 2e-6, 1e-15) and near(0.5 * 0.0025 ** 2, 3.125e-6, 1e-15) and near(1e-3 * (-0.0025 - 0.0005), -3e-6, 1e-15), 'Huber at -0.0025: 2e-6 (half-square 3.125e-6, signed -3e-6)', covers=[2.0, 3.125, -3.0, 0.002, 0.0025])
lv.claim(near(h(0.0005, 1e-3), 1.25e-7, 1e-18) and near(h(0.003, 1e-3), 2.5e-6, 1e-16) and near(h(0.001, 1e-3), 5e-7, 1e-18) and near(h(-0.0002, 1e-3), 2e-8, 1e-18),
         'Huber test values 1.25e-7, 2.5e-6, 5e-7, 2e-8', covers=[1.25e-7, 2.5e-6, 0.003, 3.5e-6, 8e-6, 2e-6, 3.125e-6])
half = lambda p: math.log(0.5) / math.log(p)
lv.claim(round(half(0.95), 1) == 13.5 and round(half(0.95), 2) == 13.51 and round(half(0.945), 2) == 12.25 and round(half(0.9397), 1) == 11.1 and round(math.log(0.945), 4) == -0.0566 and round(math.log(0.5), 4) == -0.6931,
         'half-lives 13.5 (0.95), 12.25 (0.945), 11.1 (0.9397)', covers=[13.5, 13.51, 12.25, 11.1, 0.0566, 0.6931, 0.95, 0.945, 0.9397, 0.06])
lv.claim(0.4 < (half(0.95) - half(0.945)) / (half(0.95) - half(0.9397)) < 0.6, 'rounding alone covers about half the gap to 11.1 days')

# ------------------------------------------------------------------ the fit (route A module, tight; route B independent objective)
fA = ap.fit_law(N, D, L, ap.START_GRID)
def objB(p, lN, lD, lL, dl=1e-3):
    a, b, e, al, be = p
    r = np.logaddexp.reduce([a - al * lN, b - be * lD, np.full(len(lL), e)], axis=0) - lL
    q = np.abs(r)
    return float(np.sum(np.where(q <= dl, 0.5 * r * r, dl * (q - 0.5 * dl))))
lN, lD, lL = np.log(N), np.log(D), np.log(L)
best = min((optimize.minimize(objB, s, args=(lN, lD, lL), method='L-BFGS-B') for s in ap.START_GRID), key=lambda r: r.fun)
pol = optimize.minimize(objB, best.x, args=(lN, lD, lL), method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-16, 'maxiter': 40000, 'maxfev': 40000})
xb = pol.x
fB = {'E': math.exp(xb[2]), 'A': math.exp(xb[0]), 'B': math.exp(xb[1]), 'alpha': xb[3], 'beta': xb[4], 'a': xb[4] / (xb[3] + xb[4]), 'fun': pol.fun}
lv.claim(abs(fA['E'] - 1.702) < 0.002 and 476.0 <= round(fA['A']) <= 476.0 and 381.0 <= fA['B'] <= 382.0 and abs(fA['alpha'] - 0.3488) < 0.00005 and abs(fA['beta'] - 0.282) < 0.0005 and abs(fA['a'] - 0.4466) < 0.00005,
         f'Huber fit (module, 72 starts) at the precision every machine reproduces: ' + ', '.join(f'{k} {fA[k]:.5g}' for k in ('E', 'A', 'B', 'alpha', 'beta', 'a')),
         covers=[1.702, 476, 381, 382, 0.3488, 0.282, 0.4466])
lv.claim(abs(fB['a'] - fA['a']) < 2e-4 and abs(fB['E'] / fA['E'] - 1) < 2e-3 and abs(fB['A'] / fA['A'] - 1) < 5e-3 and abs(fB['alpha'] - fA['alpha']) < 1e-3 and fB['fun'] <= fA['fun'] * (1 + 1e-6),
         f"route B (own objective, L-BFGS-B then Nelder-Mead): a {fB['a']:.5f}, E {fB['E']:.4f}, A {fB['A']:.1f}, objective {fB['fun']:.6e}")
lv.claim(round(fA['fun'] * 1e4, 3) == 1.065 and round(fA['E'], 2) == 1.70, 'objective at the best fit 1.065e-4; E near 1.70', covers=[1.065e-4, 1.70, 1.065, 1e-4])
lv.claim(r4(fA['beta'] / (fA['alpha'] + fA['beta'])) == 0.4466 and r4(fA['alpha'] / (fA['alpha'] + fA['beta'])) == 0.5534 and r4(fA['beta'] / fA['alpha']) == 0.8071 and near(0.3488 + 0.282, 0.6308) and r4(0.282 / 0.6308) == 0.4471 and r4(0.3488 / 0.6308) == 0.5529 and r4(0.282 / 0.3488) == 0.8085,
         'a from the unrounded fit: 0.4466 (slips 0.5534, 0.8071); from the printed 0.3488 and 0.282: 0.4471 (slips 0.5529, 0.8085)', covers=[0.4466, 0.5534, 0.8071, 0.6308, 0.4471, 0.5529, 0.8085])
lv.shown_route(L7, 'screens[6].widget', lambda al, be: be / (al + be), (0.3488, 0.282), exact_inputs=(fA['alpha'], fA['beta']))
lv.claim(abs(0.4471 - 0.4466) < 0.001 and abs(0.5529 - 0.5534) < 0.001 and abs(0.8085 - 0.8071) < 0.002, 'l7 screens[6]: the printed-figure routes sit inside the three bands (key 0.4466 and two slips)')
lv.claim(r4(0.4565 - 0.4466) == 0.0099 and r4(0.0099 / 0.4565) == 0.0217 and round(0.4565 - 0.447, 4) == 0.0095, 'gaps 0.0099 (relative 0.0217) and 0.0095', covers=[0.0099, 0.0217, 0.0095, 0.447, 0.01])
lv.claim(round(fA['a'], 3) == 0.447 and round(fA['alpha'], 3) == 0.349 and round(fA['beta'], 3) == 0.282 and round(fA['alpha'], 2) == 0.35, 'rounded: a 0.447, alpha 0.349 (0.35), beta 0.282', covers=[0.447, 0.349, 0.282, 0.35])
res = optimize.least_squares(lambda p: np.logaddexp.reduce([p[0] - p[3] * lN, p[1] - p[4] * lD, np.full(25, p[2])], axis=0) - lL, [math.log(A0), math.log(B0), math.log(E0), AL0, BE0])
lsA = {'E': math.exp(res.x[2]), 'A': math.exp(res.x[0]), 'B': math.exp(res.x[1]), 'alpha': res.x[3], 'beta': res.x[4], 'a': res.x[4] / (res.x[3] + res.x[4])}
sq = lambda p: float(np.sum((np.logaddexp.reduce([p[0] - p[3] * lN, p[1] - p[4] * lD, np.full(25, p[2])], axis=0) - lL) ** 2))
r2 = optimize.minimize(sq, res.x + 1e-3, method='L-BFGS-B', options=ap.TIGHT)
ls_shown = {'E': 1.674, 'A': 424.0, 'B': 356.8, 'alpha': 0.34208, 'beta': 0.27712, 'a': 0.4475}
lv.claim(all(round(lsA[k], {'E': 3, 'A': 1, 'B': 1, 'alpha': 5, 'beta': 5}.get(k, 4)) == v for k, v in ls_shown.items()) and abs(r2.x[4] / (r2.x[3] + r2.x[4]) - lsA['a']) < 1e-4,
         'least squares from the truth (least_squares and L-BFGS-B on the summed squares): ' + ', '.join(f'{k} {lsA[k]:.5g}' for k in ls_shown), covers=list(ls_shown.values()))
lv.claim(round(476 / 424.0 - 1, 2) == 0.12 and round(476 / 424.0, 3) == 1.123 and round(476 / 424.0, 2) == 1.12 and round(476 / 406.4 - 1, 2) == 0.17 and round(424.0 / 406.4 - 1, 2) == 0.04 and round(fA['A'] / lsA['A'] - 1, 3) == 0.123,
         'A: 12% (12.3%) between the fits, 17% and 4% above 406.4', covers=[0.12, 0.17, 1.123, 1.12, 0.123, 12.3, 17])
lv.claim(round(abs(fA['a'] - lsA['a']), 3) == 0.001 and round(abs(0.4475 - 0.4466) / 0.4475, 3) == 0.002 and round(0.4475 - 0.4466, 4) == 0.0009, 'a: 0.001 apart (0.2%, plain 0.0009)', covers=[0.001, 0.002, 0.0009, 0.2])
lv.claim(round((381.5 - 356.8) / 356.8, 3) == 0.069 and round((381 - 356.8) / 356.8, 3) == 0.068 and round((382 - 356.8) / 356.8, 3) == 0.071 and 381 <= fA['B'] <= 382, 'B: about 7% between fits (6.8% to 7.1% over the machines, 6.9% at 381.5)', covers=[0.069, 0.071, 6.9, 7, 381.5, 0.07])
lv.shown_route(L8, 'screens[4].widget.rows[0][1]', lambda b, ls: (b - ls) / ls, (381.5, 356.8), exact_inputs=(fA['B'], lsA['B']))
lv.shown_route(L8, 'screens[4].widget.rows[0][1]', lambda b, ls: (b - ls) / ls, (381, 356.8), label='low end')
lv.shown_route(L8, 'screens[4].widget.rows[0][1]', lambda b, ls: (b - ls) / ls, (382, 356.8), label='high end')
lv.shown_route(L8, 'screens[4].widget.rows[1][1]', lambda a1, a2: (a1 - a2) / a2, (0.4475, 0.4466), exact_inputs=(lsA['a'], fA['a']))
def fmtfit(f, five=True):
    return [f"{f['E']:.3f}", f"{f['A']:.1f}", f"{f['B']:.1f}", f"{f['alpha']:.5f}" if five else '', f"{f['beta']:.5f}" if five else '', f"{f['a']:.4f}"]
t7 = F[L7]['screens'][6]['canvas']['params']['rows']
t8 = F[L8]['screens'][4]['canvas']['params']['rows']
t5 = F[L5]['screens'][6]['canvas']['params']['rows']
hub = [f"{fA['E']:.3f}", str(round(fA['A'])), '381 to 382', f"{fA['alpha']:.4f}", f"{fA['beta']:.3f}", f"{fA['a']:.4f}"]
lv.claim(t7[0][1:] == hub and t7[1][1:] == fmtfit(lsA) and t8[0][1:] == [hub[1], hub[2], hub[5]] and t8[1][1:] == [f"{lsA['A']:.1f}", f"{lsA['B']:.1f}", f"{lsA['a']:.4f}"]
         and [t5[0][2], t5[1][2], t5[2][2]] == [hub[1], hub[2], f"{fA['a']:.4f}"] and F[L7]['screens'][8]['canvas']['params']['rows'] == t7,
         'the fit tables of l5, l7 (twice) and l8 print the Huber fit at the precision every machine reproduces and the least-squares fit as computed here')
nf = ap.allocation(C, fA)
lv.claim(abs(nf[0] / 1e9 - 36.7) < 0.05 and abs(nf[2] - 71) < 0.5 and round(1 - nf[0] / N4, 2) == 0.09 and round(nf[2] / R4 - 1, 1) == 0.2, f'our fit: 36.7 billion, {nf[2]:.2f} (about 71) tokens a parameter, 9% below 40.3, advice moved by a fifth', covers=[36.7, 71, 0.09, 9])
lv.claim(abs(fA['A'] - 476.3) < 0.2 and abs(fA['B'] - 381.5) < 0.3 and abs(fA['alpha'] - 0.34883) < 5e-5 and abs(fA['beta'] - 0.28155) < 5e-5,
         'homework item 5 gives the fit as constants "as given": within the machine spread of the fit computed here (A 476.3, B 381.5, alpha 0.34883, beta 0.28155)', covers=[476.3, 381.5, 0.34883, 0.28155])
Fr_ = {'A': 476.3, 'B': 381.5, 'alpha': 0.34883, 'beta': 0.28155}      # homework item 5 gives these as inputs 'as given'; they are the CI build's fit, not a claim about any machine
nr = ap.allocation(C, Fr_)
Gf = (0.34883 * 476.3 / (0.28155 * 381.5)) ** (1 / 0.63038)
lv.claim(round(Gf, 5) == 1.99767 and round(nr[0] / 1e9, 2) == 36.75 and round(1.99767 * (C / 6) ** 0.446635 / 1e9, 2) == 36.75 and round(nr[0] * 6 ** (0.28155 / 0.63038) / 1e9, 2) == 81.80 and round(0.28155 / 0.63038, 6) == 0.446635 and round(1 - nr[0] / N4, 2) == 0.09,
         'homework: G 1.9977, N_opt 36.75 billion from the rounded fit (slip 81.80), 9% below', covers=[1.99767, 36.75, 81.8, 0.446635])
# a start in a poor minimum, and the outlier
fs = ap.fit_law(N, D, L, [[0, 10, -1, 0.5, 0.2]])
lv.claim(round(fs['E'], 2) == 2.40 and round(fs['A']) == 118 and fs['beta'] > 1 and 24 < fs['fun'] / fA['fun'] < 26 and fs['B'] / 2e8 ** fs['beta'] < 1e-6,
         f"one start (0, 10, -1, 0.5, 0.2): E {fs['E']:.3f}, A {fs['A']:.1f}, beta {fs['beta']:.3f}, objective {fs['fun'] / fA['fun']:.1f} times the best, data term below 1e-6",
         covers=[2.40, 118, 25, 1e-6, 1e-7])
bad = [ap.fit_law(N, D, L, [s])['fun'] for s in ([0, 5, -1, 0.5, 0.2], [0, 10, -1, 0.5, 0.2])]
lv.claim(all(b > 3e-4 for b in bad) and ap.fit_law(N, D, L, [[5, 0, -1, 0.5, 0.2]])['fun'] < 1.07e-4, 'S3 in the code tests: the first and last starts stop in poor minima, the middle one reaches the best')
f1t = ap.fit_law(N, D, L, [[0, 0, -1, 0.5, 0.5]])['fun']
f1d = ap.fit_law(N, D, L, [[0, 0, -1, 0.5, 0.5]], options={})['fun']
lv.claim(abs(f1t / 1.0648664e-4 - 1) < 1e-5 and f1d > 10 * f1t, f'stopping rule (l7 test 8, H2.3 test 8): one start gives {f1t:.8e} with TIGHT and {f1d:.4e} under SciPy defaults ({f1d / f1t:.0f} times higher)', covers=[1.0649e-4, 1.0649, 1e-5])
nfx = ap.allocation(C, dict(P, alpha=fA['alpha'], beta=fA['beta']))
nfy = ap.allocation(C, dict(P, A=fA['A'], B=fA['B']))
lv.claim(24.5 < nfx[0] / 1e9 < 26.5 and 140 < nfx[2] < 160 and 57 < nfy[0] / 1e9 < 60 and 26 < nfy[2] < 30,
         f'split of the shift: fitted exponents with the paper A, B give {nfx[0] / 1e9:.1f} billion and {nfx[2]:.0f} tokens a parameter; fitted scales with the paper exponents give {nfy[0] / 1e9:.1f} billion and {nfy[2]:.0f}')
Lc = L.copy()
Lc[12] *= 1.3
fo = ap.fit_law(N, D, Lc, ap.START_GRID)
lN2 = np.log(Lc)
sqo = min((optimize.minimize(lambda p: float(np.sum((np.logaddexp.reduce([p[0] - p[3] * lN, p[1] - p[4] * lD, np.full(25, p[2])], axis=0) - lN2) ** 2)), s, method='L-BFGS-B', options=ap.TIGHT) for s in ap.START_GRID), key=lambda r: r.fun)
sa, sb = sqo.x[3], sqo.x[4]
lv.claim(round(fo['alpha'], 2) == 0.35 and round(fo['alpha'], 4) == 0.3478 and round(fo['a'], 4) == 0.4462 and round(sa, 2) == 0.20 and round(sa, 4) == 0.1984 and round(sb / (sa + sb), 4) == 0.3942,
         f'one run 30% high: Huber alpha {fo["alpha"]:.4f} a {fo["a"]:.4f}; squared error alpha {sa:.4f} a {sb / (sa + sb):.4f} (72 starts)', covers=[0.3478, 0.4462, 0.1984, 0.3942, 0.20, 1.3, 0.30])
t10 = F[L7]['screens'][10]['canvas']['params']['rows']
lv.claim(t10 == [['Huber on log L', f"{fo['alpha']:.4f}", f"{fo['a']:.4f}"], ['Squared error on log L', f'{sa:.4f}', f'{sb / (sa + sb):.4f}']], 'the l7 transfer table prints the two outlier fits as computed here')

# ------------------------------------------------------------------ the phase diagram (cached runs; a sample retrained)
RS, SS = [0.1, 0.3, 0.7, 1.5, 3.0], [0.0, 0.5, 0.8, 0.9]
def run(r, S, seed):
    W, b, _ = io3.train_toy(2, 1, S, [1.0, r], 3000, 1024, 0.01, seed)
    return {'w': W[0].tolist(), 'b': b.tolist(), 'loss': io3.toy_eval_loss(W, b, S, [1.0, r]), 'loss97': io3.toy_eval_loss(W, b, S, [1.0, r], 97)}
if WRITE:
    cache = {'phase': {f'{S}|{r}': [run(r, S, s) for s in range(6)] for S in SS + [] for r in RS}}
    cache['edge'] = [run(1.0, 0.0, s) for s in range(6)]
    bs_rng, alist = np.random.default_rng(0), []
    for _ in range(200):
        i = bs_rng.integers(0, 25, 25)
        alist.append(ap.fit_law(N[i], D[i], L[i], [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]])['a'])
    cache['bootstrap'] = {'seed': 0, 'starts': [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]], 'a': alist}
    cache['provenance'] = 'Written by docs/reports/ai-papers-L2-numbers.py --write: interp_ops_l3.train_toy(2, 1, S, [1, r], 3000, 1024, 0.01, seed), losses by toy_eval_loss (seed 99 and 97, 200,000 samples); bootstrap refits by ai_papers_ops_l2.fit_law.'
    with open(RUNS, 'w') as f:
        json.dump(cache, f, separators=(',', ':'))
cache = json.load(open(RUNS))
def cls_sign(w):                                                             # route B rule: products and sizes
    s1, s2 = abs(w[0]) > 0.5, abs(w[1]) > 0.5
    return {(True, True): 'S' if w[0] * w[1] < 0 else '?', (True, False): '1', (False, True): '2', (False, False): '0'}[(s1, s2)]
split = 0
retrain_ok, dloss, dw = True, 0.0, 0.0
for S in SS:
    for r in RS:
        runs = cache['phase'][f'{S}|{r}']
        classes = [ap.classify_cell(x['w']) for x in runs]
        lv.claim(classes == [cls_sign(x['w']) for x in runs], f'cell S={S} r={r}: module rule and sign rule agree on all 6 seeds')
        if len(set(classes)) > 1:
            split += 1
        for s in (range(6) if len(set(classes)) > 1 else [0]):
            x = run(r, S, s)
            retrain_ok = retrain_ok and ap.classify_cell(x['w']) == classes[s]
            dloss = max(dloss, abs(x['loss'] - runs[s]['loss']))
            dw = max(dw, max(abs(a - b) for a, b in zip(x['w'] + x['b'], runs[s]['w'] + runs[s]['b'])))
# the last digits of a weight move with the BLAS build (6e-4 seen); the classes and the printed losses do not
lv.claim(retrain_ok and dloss < 2e-6 and dw < 2e-3, f'retrained runs (every seed of the split cells, seed 0 elsewhere) keep every class, losses to {dloss:.1e}, weights to {dw:.1e}')
lv.claim(split == 6, f'{split} cells have seeds that disagree')
def cell(S, r):
    runs = cache['phase'][f'{S}|{r}']
    k = min(range(6), key=lambda i: runs[i]['loss'])
    c = ap.classify_cell(runs[k]['w'])
    agree = sum(ap.classify_cell(x['w']) == c for x in runs)
    return c, agree, runs
shown_grid = F[L6]['screens'][5]['canvas']['params']['matrices'][0]['rows']
calc_grid = [[(lambda c, a: c if a == 6 else f'{c} {a}/6')(*cell(S, r)[:2]) for r in RS] for S in SS]
lv.claim(shown_grid == calc_grid, f'l6 grid on screen equals the runs: {calc_grid}')
lv.claim(cell(0.9, 0.3)[:2] == ('S', 6) and cell(0.0, 0.1)[:2] == ('1', 6) and cell(0.0, 3.0)[:2] == ('2', 6), 'l6 hook: cells A (r 0.1, S 0) 1, B (r 3, S 0) 2 and C (r 0.3, S 0.9) S, each with 6 of 6 seeds')
nS = sum(cell(S, r)[0] == 'S' for S in SS for r in RS)
n6 = sum(cell(S, r)[0] == 'S' and cell(S, r)[1] == 6 for S in SS for r in RS)
lv.expect(L6, 'screens[5].widget.answer', nS)
lv.expect(L6, 'screens[5].widget.wrong[0].value', n6)
lv.expect(L6, 'screens[5].widget.wrong[1].value', nS - n6)
lv.claim(nS == 11 and [sum(cell(S, r)[0] == 'S' for r in RS) for S in SS] == [0, 2, 4, 5] and 120 == 4 * 5 * 6, '11 of 20 cells superposed; rows 0, 2, 4, 5; 120 runs', covers=[11, 20, 120, 4, 5])
lv.literal('1,024', why='the batch size, an input of the runs')
lv.literal('3,000', why='the number of steps, an input of the runs')
lv.literal('1,000', why='the short-run length used in the code tests, an input')
lit(['0.01', '0.5', '0.1', '0.3', '0.7', '1.5', '0.8', '0.9'], 'an input: learning rate, threshold, or an axis value of the grid')
c07, a07, runs07 = cell(0.8, 0.7)
shown_trap = F[L6]['screens'][6]['canvas']['params']['rows']
calc_trap = [[str(s), ap.classify_cell(x['w']), f"{x['loss']:.4f}"] for s, x in enumerate(runs07)]
lv.claim(shown_trap == calc_trap and c07 == 'S' and a07 == 3, f'l6 trap table equals the runs of r = 0.7, S = 0.8: {calc_trap}', covers=[0.0111, 0.0395, 0.0110])
best07, worst07 = min(x['loss'] for x in runs07), runs07[1]['loss']
lv.claim(round(worst07 / best07, 1) == 3.6 and worst07 / best07 > 3 and ap.classify_cell(runs07[1]['w']) == '1', f'seed 1 loss {worst07:.4f} is {worst07 / best07:.2f} times the best {best07:.4f}', covers=[3.6])
edge = cache['edge']
edge_ok, edge_dl, edge_dw = True, 0.0, 0.0
for s in range(6):
    x = run(1.0, 0.0, s)
    edge_ok = edge_ok and ap.classify_cell(x['w']) == ap.classify_cell(edge[s]['w'])
    edge_dl = max(edge_dl, abs(x['loss'] - edge[s]['loss']), abs(x['loss97'] - edge[s]['loss97']))
    edge_dw = max(edge_dw, max(abs(a - b) for a, b in zip(x['w'], edge[s]['w'])))
lv.claim(edge_ok and edge_dl < 2e-6 and edge_dw < 2e-3, f'the six r = 1, S = 0 runs retrained keep every class, losses to {edge_dl:.1e}, weights to {edge_dw:.1e}')
shown_edge = F[L6]['screens'][7]['canvas']['params']['rows']
fmt3 = lambda v: f'{v:.3f}'.replace('-', '−')
calc_edge = [[str(s), fmt3(x['w'][0]), fmt3(x['w'][1]), ap.classify_cell(x['w']), f"{x['loss']:.5f}"] for s, x in enumerate(edge)]
lv.claim(shown_edge == calc_edge, f'l6 edge table equals the runs: {calc_edge}', covers=[0.08303, 0.08352, 0.08304])
le = [x['loss'] for x in edge]
lv.claim(min(range(6), key=lambda i: le[i]) == 4 and edge[5]['loss97'] < edge[4]['loss97'] and round(le[5] - le[4], 5) == 0.00001 and max(le) - min(le) < 0.0005 and max(range(6), key=lambda i: le[i]) == 0,
         'seed 4 lowest by 0.00001 over seed 5; on batch 97 seed 5 is lower; all six within 0.0005; seed 0 highest', covers=[0.00001, 0.0005, 0.001])
hand = F[L6]['screens'][2]['canvas']['params']['rows']
want_hand = [(cell(0.5, 3.0), '2'), (cell(0.8, 0.7), 'S'), (cell(0.8, 0.1), '1')]
ok = all(fmt3(c[2][min(range(6), key=lambda i: c[2][i]['loss'])]['w'][0]).replace('−0.000', '0.000') == row[3] and fmt3(c[2][min(range(6), key=lambda i: c[2][i]['loss'])]['w'][1]) == row[4] and c[0] == w for (c, w), row in zip(want_hand, hand))
lv.claim(ok, 'l6 hand table: the best runs of (S 0.5, r 3), (0.8, 0.7), (0.8, 0.1) with classes 2, S, 1', covers=[1.015, 1.004, 1.0, 0.007, 1.000, 0.000])
lv.claim(cls_sign([-0.98, 1.01]) == 'S' and cls_sign([0.62, 0.44]) == '1' and cls_sign([0.9, 0.8]) == '?', 'quiz and review vectors: (-0.98, 1.01) S, (0.62, 0.44) 1', covers=[0.98, 1.01, 0.62, 0.44])
lv.claim(min([0.012, 0.011, 0.040, 0.012, 0.039]) == 0.011 and min([0.0204, 0.0071, 0.0069, 0.0203]) == 0.0069 and round(0.0069 / 0.0203, 2) == 0.34,
         'invented seed tables: lowest 0.011 (S, 3 of 5) and 0.0069 (S, 2 of 4), a third of 0.0203', covers=[0.011, 0.0069, 0.0203, 0.012, 0.040, 0.039, 0.0204, 0.0071])
lv.literal('a third', why='0.0069 / 0.0203 = 0.34, checked in the claim above')
VEND = F[L6]['screens'][9]['canvas']['params']['matrices']
diff = [(i, j) for i in range(3) for j in range(4) if VEND[0]['rows'][i][j] != VEND[1]['rows'][i][j]]
lv.expect(L6, 'screens[9].widget.answer', len(diff))
lv.claim(diff == [(0, 3), (2, 1)], 'transfer: the two grids differ in cells (0, 3) and (2, 1)', covers=[2, 12])
lit(['10%', '20%', '30%', '40%'], 'axis labels of an invented regime grid')

# ------------------------------------------------------------------ bootstrap
bs = cache['bootstrap']
rngb, again = np.random.default_rng(bs['seed']), []
for _ in range(200):                                                         # all 200 refits recomputed: the cache cannot hide a machine difference
    i = rngb.integers(0, 25, 25)
    again.append(ap.fit_law(N[i], D[i], L[i], bs['starts'])['a'])
def qhand(vals, p):
    srt = sorted(vals)
    h_ = (len(srt) - 1) * p
    lo_ = math.floor(h_)
    return srt[lo_] + (h_ - lo_) * (srt[lo_ + 1] - srt[lo_])
q1, q2 = float(np.quantile(again, 0.025)), float(np.quantile(again, 0.975))
c1, c2 = float(np.quantile(bs['a'], 0.025)), float(np.quantile(bs['a'], 0.975))
bands = lambda a_, b_: 0.38 < a_ < 0.40 and 0.48 < b_ < 0.51 and a_ < 0.4466 < 0.4565 < b_ and round(b_ - a_, 1) == 0.1
lv.claim(len(bs['a']) == 200 and near(q1, qhand(again, 0.025), 1e-12) and near(q2, qhand(again, 0.975), 1e-12) and bands(q1, q2) and bands(c1, c2),
         f'bootstrap 95% (all 200 refits recomputed {q1:.4f} to {q2:.4f}; the file {c1:.4f} to {c2:.4f}): both inside 0.38 to 0.40 and 0.48 to 0.51, width 0.1, holding 0.4466 and 0.4565',
         covers=[0.39, 0.5, 0.1, 200, 0.36, 0.52])
h10 = ap.bootstrap_exponent(N, D, L, 10, 3, bs['starts'])
lv.claim(round(h10[0], 2) == 0.39 and round(h10[1], 2) == 0.48 and h10[0] < 0.4466 < 0.4565 < h10[1], f'homework: 10 refits with seed 3 give {h10[0]:.4f} to {h10[1]:.4f}', covers=[0.39, 0.48])
Ls = L.copy()
rs3, m = np.random.default_rng(3), []
for _ in range(50):
    i = rs3.integers(0, 25, 25)
    m.append(float(np.mean(Ls[i])))
lv.claim(near(np.quantile(m, 0.025), 3.3627166109999997, 1e-12) and near(np.quantile(m, 0.975), 3.9372829189999994, 1e-12), 'homework stand-in: mean-loss quantiles 3.3627 and 3.9373', covers=[3.3627, 3.9373])
lv.claim(abs((q2 - q1) / 2 - 0.05) < 0.01, f'spread band: half the 95% width is {(q2 - q1) / 2:.3f}, about 0.05 either side', covers=[0.05])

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


def run_tests(w, src, tests=None):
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
            return [False] * len(tests or w['tests'])
        for t in (tests or w['tests']):
            try:
                if t.get('setup'):
                    exec(t['setup'], ns)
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
        r = run_tests(w, w['solution'])
        lv.claim(all(r), f'{fid} {path}: the model solution passes all {len(r)} hidden tests in CPython' + ('' if all(r) else f' (fails {[i + 1 for i, x in enumerate(r) if not x]})'))
        lv.claim(not any(run_tests(w, w['starter'])), f'{fid} {path}: the starter fails every test')
        lv.claim(all(run_tests(w, w['solution'], w['examples'])), f'{fid} {path}: the examples pass with the solution')
        ms = w.get('mutants', [])
        lv.claim(len(ms) >= 2, f'{fid} {path}: {len(ms)} mutants')
        for m in ms:
            rm = run_tests(w, m['source'])
            first = next((i + 1 for i, x in enumerate(rm) if not x), None)
            lv.claim(first == m['test'] and f"test-{m['test']}" in bk, f"{fid} {path}: mutant '{m['symptom'][:44]}' first fails test {m['test']}, which has a byKey line")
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
lv.claim(n_code == 9, f'{n_code} code widgets in the level')
ns = {}
exec(F[L8]['screens'][8]['widget']['solution'], ns)
lv.claim(all(abs(a / b - 1) < 1e-12 for a, b in zip(ns['allocation'](C, P), ap.allocation(C, P))), 'module allocation = lesson solution')
ns = {}
exec(F[L6]['screens'][3]['widget']['solution'], ns)
lv.claim(all(ns['classify_cell'](w_) == ap.classify_cell(w_) for w_ in ([1, -1], [1, 1], [0.6, 0.1], [0.1, -0.7], [0.2, 0.3], [0.5, -0.9])), 'module classify_cell = lesson solution')
c5, W5, b5 = ap.train_cell(1.5, 0.0, 5, 256, 0)
lv.claim(near(W5[0][0], 0.12880089345117277, 1e-12) and near(W5[0][1], -0.15798065693205698, 1e-12), 'the 5-step weights of the code test (module train_cell)')
short = {s: ap.train_cell(1.0, 0.9, 1000, 256, s) for s in (0, 1, 4)}
sl = {s: io3.toy_eval_loss(v[1], v[2], 0.9, [1.0, 1.0], 99, 20000) for s, v in short.items()}
lv.claim([short[s][0] for s in (0, 1, 4)] == ['S', '2', '1'] and round(sl[0], 4) == 0.0037 and sl[0] < min(sl[1], sl[4]),
         f'short runs at r = 1, S = 0.9: seed 0 S ({sl[0]:.4f}, lowest), seed 1 class 2, seed 4 class 1', covers=[0.0037])

# ------------------------------------------------------------------ inputs and words
lit(['2.1 billion', '25', '72', '0.02', '0.005', '1%', '6', '3', '1.4', '0.2', '0.6', '0.25', '0.30', '0.40', '476', '424', '381', '20'], 'an input stated on screen (speed, counts, tolerances, axis values), not a computed result')
lit(['10^16', '10^{16}', '10^18', '10^{18}', '10^9', '10^{9}', '10^7', '10^{7}', '10^8', '10^{8}', '256', '50', 70e9, 1.4e12, 280e9, 300e9, 2e9, 2e10, 1e8, 1e7], 'an input stated on screen: a unit of the answer, a batch size, a resample count, or a point (N, D) at which the law is evaluated')
lit(['10^{-3}', '1e-3', '10^{-4}', '2 \\times 10^{-9}', '10^{-9}', '10^{-6}', '10^{-12}'], 'a tolerance, a Huber delta or an order of magnitude stated as an input')

# ------------------------------------------------------------------ problems-2 (two routes each: the module and plain math, Fractions or a search)
from fractions import Fraction as Fr
PR = 'problems'


def pnode(path):
    doc = F['problems-2']
    for k in re.findall(r'[^.\[\]]+', path):
        doc = doc[int(k)] if k.isdigit() else doc[k]
    return doc


def pkey(path, value, label):
    w = pnode(path)
    t = w['tol']['abs']
    lv.claim(abs(w['answer'] - value) <= t + 1e-12, f'problems-2 {path}: key {w["answer"]} holds {label} = {value:.6g} (tol {t})', covers=[value])


def pslip(path, wid, value, label):
    w = pnode(path)
    e = [x for x in w['wrong'] if x['id'] == wid][0]
    t = e['tol']['abs']
    lv.claim(abs(e['value'] - value) <= t + 1e-12 and abs(value - w['answer']) > w['tol']['abs'],
             f'problems-2 {path}: slip {wid} = {e["value"]} from {label} = {value:.6g}, outside the key band', covers=[value])


lit(['1.80', '300', '500', '0.30', '0.28', '2.78', '520', '420', '0.37', '0.31', '0.55', '0.512', '0.030', '0.545', '0.555', '0.8', '0.6', '0.7', '10'],
    'an input of an invented paper, run or target in problems-2, given in the stem')

# Q1 phase grid: the seed table read from the canvas, classes two ways, the recorded seed, the budget
rows = pnode('items.0.canvas.params.rows')
seeds = [(int(r_[0]), float(r_[1]), float(r_[2]), float(r_[3])) for r_ in rows]
cls_mod = [ap.classify_cell([w1, w2]) for _, w1, w2, _ in seeds]


def cls_sign(w1, w2):                                                   # route B: sizes, then the sign of the product
    on1, on2 = abs(w1) > 0.5, abs(w2) > 0.5
    if on1 and on2:
        return 'S' if w1 * w2 < 0 else '?'
    return '1' if on1 else ('2' if on2 else '0')


cls_b = [cls_sign(w1, w2) for _, w1, w2, _ in seeds]
nS = cls_mod.count('S')
lv.claim(cls_mod == cls_b == ['1', 'S', '1', 'S', '?', '1'] and nS == 2, f'Q1 classes {cls_mod} (module and sign-product rule): 2 S seeds',
         covers=[s_[k] for s_ in seeds for k in (1, 2, 3)] + [2, 6, 0.5])
pkey('items.0.parts.0.widget', nS, 'S seeds')
pslip('items.0.parts.0.widget', 'loose', sum(1 for _, w1, w2, _ in seeds if abs(w1) > 0.45 and abs(w2) > 0.45 and w1 * w2 < 0), 'size test loosened to 0.45 (seed 0 joins)')
pslip('items.0.parts.0.widget', 'loose', sum(1 for _, w1, w2, _ in seeds if abs(w1) > 0.5 and abs(w2) > 0.5), 'sign test dropped (seed 4 joins)')
pslip('items.0.parts.0.widget', 'both', sum(1 for _, w1, w2, _ in seeds if abs(w1) > 0.45 and abs(w2) > 0.45), 'size loosened and sign dropped (seeds 0 and 4 join)')
best = min(seeds, key=lambda s_: s_[3])
best_b = sorted(seeds, key=lambda s_: (s_[3], s_[0]))[0]
agree = cls_mod.count(cls_mod[best[0]])
lv.claim(best == best_b and best[0] == 3 and cls_mod[3] == 'S' and agree == 2 and cls_mod.count('1') == 3 and seeds[4][3] > best[3],
         'Q1 lowest loss seed 3 (0.0288, min and sort), class S, 2 of 6 agree; class 1 has three seeds; seed 4 at 0.0306 is higher', covers=[0.0288, 0.0306, 3])
cells = 3 * 6
others = [3, 3, 2]                                                      # agreeing seeds of 6 in the three other cells named in the stem; the rest show 4 or more
n_rerun = sum(1 for k_ in [agree] + others if k_ <= 6 // 2)             # route A: count with "at most half" of 6
n_rerun_b = len([k_ for k_ in [agree] + others if 2 * k_ <= 6])         # route B: doubled, no division
n_strict = sum(1 for k_ in [agree] + others if k_ < 6 / 2)              # slip: fewer than half
lv.claim(n_rerun == n_rerun_b == 4 and n_strict == 2 and len(others) == 3 and cells - 1 - len(others) == 14 and agree == 2,
         'Q1 cells that qualify: this cell at 2 and the cells at 3, 3 and 2 of 6 (at most half): 4; with "fewer than half" 2; 14 other cells show 4 or more', covers=[4, 3, 2, 14, 4])
pkey('items.0.parts.2.widget', n_rerun, 'cells that get the extra seeds')
pslip('items.0.parts.2.widget', 'fewer-than-half', n_strict, 'fewer than half instead of at most half')
pslip('items.0.parts.2.widget', 'others-only', len(others), 'this cell left out')
t_pass = ap.grid_time(cells, 6, 0.8)
t_all = sum(0.8 for _ in range(cells * 6 + n_rerun * 10))
lv.claim(near(t_pass + ap.grid_time(n_rerun, 10, 0.8), 118.4, 1e-9) and near(t_all, 118.4, 1e-9) and agree <= 6 / 2 and cells == 18 and cells * 6 == 108 and n_rerun * 10 == 40 and cells * 6 + 40 == 148,
         'Q1 grid time (108 + 40) x 0.8 = 118.4 s (module and a run-by-run sum); this cell qualifies (2 <= 3)', covers=[118.4, 18, 108, 40, 148, 4])
pkey('items.0.parts.3.widget', t_pass + ap.grid_time(n_rerun, 10, 0.8), 'grid seconds')
pslip('items.0.parts.3.widget', 'no-rerun', t_pass, 'first pass only')
pslip('items.0.parts.3.widget', 'one-cell', t_pass + ap.grid_time(1, 10, 0.8), 'extra seeds for this cell only')
pslip('items.0.parts.3.widget', 'three-cells', t_pass + ap.grid_time(len(others), 10, 0.8), 'part 3 carried as 3 cells')
pslip('items.0.parts.3.widget', 'every-cell', t_pass + ap.grid_time(cells, 10, 0.8), 'extra seeds for every cell')
lv.claim(6 + 10 == 16 and 5 <= 16 / 2 and cells - 1 == 17, 'Q1: 16 seeds after the extra round; 17 of 18 cells match', covers=[16, 5, 17])

# Q2 the check run: law, log residual, Huber
P2 = {'E': 1.80, 'A': 300.0, 'B': 500.0, 'alpha': 0.30, 'beta': 0.28}
Lp = ap.chinchilla_loss(2e9, 4e10, P2)
tA = 300 * math.exp(-0.30 * math.log(2e9))
tB = 500 * math.exp(-0.28 * math.log(4e10))
lv.claim(near(Lp, 1.80 + tA + tB, 1e-12) and round(tA, 4) == 0.4862 and round(tB, 4) == 0.5375 and round(1.80 + 0.4862 + 0.5375, 4) == 2.8237,
         f'Q2 law at (2e9, 4e10): {Lp:.6f} (module; exp-log route); terms 0.4862 and 0.5375', covers=[Lp, 0.4862, 0.5375, 2e9, 4e10, 2.8237])
pkey('items.1.parts.0.widget', Lp, 'predicted loss')
pslip('items.1.parts.0.widget', 'no-floor', Lp - 1.80, 'no floor')
pslip('items.1.parts.0.widget', 'swapped', ap.chinchilla_loss(2e9, 4e10, {**P2, 'alpha': 0.28, 'beta': 0.30}), 'exponents swapped')
r2 = math.log(Lp) - math.log(2.78)
lv.claim(near(r2, float(np.log1p((Lp - 2.78) / 2.78)), 1e-12) and round(r2, 4) == 0.0156 and round(Lp / 2.78 - 1, 3) == 0.016,
         f'Q2 log residual {r2:.6f} (difference of logs; log1p of the relative gap {Lp / 2.78 - 1:.5f}, about 1.6%)', covers=[r2, 1.6, 0.016])
pkey('items.1.parts.1.widget', r2, 'log residual')
lv.shown_route(PR, 'items[1].parts[1]', lambda a_, b_: math.log(a_ / b_), (2.8237, 2.78), exact_inputs=(Lp, 2.78))
pslip('items.1.parts.1.widget', 'base-ten', math.log10(Lp / 2.78), 'base-10 logs')
pslip('items.1.parts.1.widget', 'raw-gap', Lp - 2.78, 'gap in loss')
pslip('items.1.parts.1.widget', 'sign', -r2, 'measured less predicted')
hb = float(ap.huber(r2, 1e-3)) * 1e6
hb_b = 1e-3 * (abs(r2) - 0.5e-3) * 1e6 if abs(r2) > 1e-3 else 0.5 * r2 * r2 * 1e6
lv.claim(near(hb, hb_b, 1e-9) and round(1e-3 * (0.0156 - 0.0005) * 1e6, 1) == 15.1 and abs(r2) > 1e-3,
         f'Q2 Huber {hb:.4f}e-6 (module; outer piece by hand); printed working 15.1', covers=[15.1, 0.0005, 1e-3, 1e-6])
pkey('items.1.parts.2.widget', hb, 'Huber loss in 1e-6')
lv.shown_route(PR, 'items[1].parts[2]', lambda r_: 1e-3 * (r_ - 0.5e-3) * 1e6, (0.0156,), exact_inputs=(r2,))
pslip('items.1.parts.2.widget', 'half-square', 0.5 * r2 * r2 * 1e6, 'half the square')
pslip('items.1.parts.2.widget', 'no-half-delta', 1e-3 * abs(r2) * 1e6, 'delta times |r|')
lv.claim(round(0.5 * 0.0156 ** 2 * 1e6, 1) == 121.7 and abs(Lp - 2.78) / 2.78 > 0.01 and abs(Lp - 2.78) / 2.78 < 0.02, 'Q2: printed 121.7; the gap is outside 1% (and inside 2%)', covers=[121.7, 0.01, 1, 2, 121.7e-6, 15.1e-6])

# Q3 allocation from the invented constants
P3 = {'E': 1.0, 'A': 520.0, 'B': 420.0, 'alpha': 0.37, 'beta': 0.31}
a3 = Fr('0.31') / (Fr('0.37') + Fr('0.31'))
lv.claim(a3 == Fr(31, 68) and near(float(a3), 0.31 / 0.68, 1e-15), 'Q3 a = 31/68 (Fraction and float)', covers=[float(a3), 0.68, 0.4559, 0.455882])
pkey('items.2.parts.0.widget', float(a3), 'a')
pslip('items.2.parts.0.widget', 'token-exponent', 0.37 / 0.68, 'alpha/(alpha + beta)')
pslip('items.2.parts.0.widget', 'ratio', 0.31 / 0.37, 'beta/alpha')
ratio3 = Fr('0.37') * 520 / (Fr('0.31') * 420)
G3 = float(ratio3) ** (1 / 0.68)
lv.claim(ratio3 == Fr('192.4') / Fr('130.2') and near(G3, math.exp(math.log(192.4 / 130.2) / 0.68), 1e-12) and round(float(ratio3), 4) == 1.4777 and round(G3, 4) == 1.7758,
         f'Q3 G = (192.4/130.2)^(1/0.68) = {G3:.6f} (Fraction then power; exp-log)', covers=[G3, 192.4, 130.2, 1.4777, 1.7758])
pkey('items.2.parts.1.widget', G3, 'G')
lv.shown_route(PR, 'items[2].parts[1]', lambda q: q ** (1 / 0.68), (1.4777,), exact_inputs=(float(ratio3),))
pslip('items.2.parts.1.widget', 'no-power', float(ratio3), 'the ratio without the power')
pslip('items.2.parts.1.widget', 'inverted', float(1 / ratio3) ** (1 / 0.68), 'the ratio upside down')
C3 = 1.8e23
Nm, Dm, tm = ap.allocation(C3, P3)
Nn, Dn, tn = ap.allocation_numeric(C3, P3)
Nc = G3 * (C3 / 6) ** float(a3)
lv.claim(near(Nm, Nc, 1e-3 * Nc / 1e6) and abs(Nn / Nm - 1) < 1e-6 and round(Nm / 1e9, 2) == 31.36,
         f'Q3 N_opt {Nm / 1e9:.5f} billion (module closed form, bounded search, formula)', covers=[Nm / 1e9, 31.36, C3, 3e22, 3.136e10, 6])
pkey('items.2.parts.2.widget', Nm / 1e9, 'N_opt in billions')
lv.shown_route(PR, 'items[2].parts[2]', lambda g, c, a_: g * (c / 6) ** a_ / 1e9, (1.7758, 1.8e23, 0.31 / 0.68), exact_inputs=(G3, C3, float(a3)))
lv.shown_route(PR, 'items[2].parts[2]', lambda g, c, a_: g * (c / 6) ** a_ / 1e9, (1.7758, 1.8e23, 0.4559), label='a typed to 4 places, as part 1 shows it (31.38)')
lv.shown_route(PR, 'items[2].parts[2]', lambda g, c, a_: g * (c / 6) ** a_ / 1e9, (1.7758, 1.8e23, 0.45588), label='a to 5 places (31.35)')
pslip('items.2.parts.2.widget', 'no-six', G3 * C3 ** float(a3) / 1e9, 'C itself to the power a')
pslip('items.2.parts.2.widget', 'no-g', (C3 / 6) ** float(a3) / 1e9, 'G left out')
lv.claim(round((C3 / 6) ** float(a3) / 1e10, 3) == 1.766 and round(Nm / 1e10, 3) == 3.136, 'Q3 printed working: (3e22)^a = 1.766e10, N_opt = 3.136e10', covers=[1.766e10, 1.766])
lv.claim(near(tm, tn, 1e-4) and near(tm, (C3 / 6) / Nm ** 2, 1e-12) and round(tm, 1) == 30.5 and round(Dm / 1e11, 2) == 9.57 and round(3e22 / 3.136e10 / 3.136e10, 1) == 30.5,
         f'Q3 tokens a parameter {tm:.4f} (module; search; (C/6)/N^2); D_opt 9.57e11; from the printed 3.136e10 also 30.5', covers=[tm, 30.5, 9.57e11, 9.57])
pkey('items.2.parts.3.widget', tm, 'tokens a parameter')
lv.shown_route(PR, 'items[2].parts[3]', lambda n_: 3e22 / n_ ** 2, (3.136e10,), exact_inputs=(Nm,))
pslip('items.2.parts.3.widget', 'no-six', C3 / Nm ** 2, 'D = C/N')
Nbad = G3 * C3 ** float(a3)
pslip('items.2.parts.3.widget', 'carried-no-six', (C3 / 6) / Nbad ** 2, 'the no-six N_opt of part 3 carried')
f100 = 100 ** (1 - 2 * float(a3))
t100 = ap.allocation(100 * C3, P3)[2]
lv.claim(near(t100, tm * f100, 1e-9 * t100) and near(t100, ap.allocation_numeric(100 * C3, P3)[2], 1e-3) and round(f100, 4) == 1.5013 and round(1 - 2 * float(a3), 5) == 0.08824
         and round(100 ** 0.08824, 4) == 1.5013 and round(30.5 * 1.5013, 1) == 45.8,
         f'Q3 at 100x: {t100:.4f} tokens a parameter (module at 1.8e25; search; scaling by 100^(1-2a) = {f100:.5f})', covers=[t100, 45.8, 1.5013, 0.08824, 100])
pkey('items.2.parts.4.widget', t100, 'tokens a parameter at 100x')
lv.shown_route(PR, 'items[2].parts[4]', lambda t_, f_: t_ * f_, (30.51, 1.5013), exact_inputs=(tm, f100))
lv.shown_route(PR, 'items[2].parts[4]', lambda t_, f_: t_ * f_, (30.5, 1.5013), label='from the 1-place ratio')
pslip('items.2.parts.4.widget', 'fixed', tm, 'the ratio held fixed')
pslip('items.2.parts.4.widget', 'inverted', tm / f100, 'divided by 100^(1 - 2a)')
lv.claim(float(a3) < 0.5, 'Q3: a is a little under one half')

# Q4 printed exponent: band, rounding range, ratio
hw = 2 * 0.030 / math.sqrt(8)
hw_b = float(np.sqrt(4 * 0.030 ** 2 / 8))
lv.claim(near(hw, hw_b, 1e-15) and round(hw, 4) == 0.0212 and round(0.060 / 2.8284, 4) == 0.0212 and round(math.sqrt(8), 4) == 2.8284 and round(0.030 / math.sqrt(8), 4) == 0.0106,
         f'Q4 half-width {hw:.6f} (formula; root of the variance); printed 0.060/2.8284; one se 0.0106', covers=[hw, 0.060, 2.8284, 0.0106, 8, 2])
pkey('items.3.parts.0.widget', hw, 'half-width')
pslip('items.3.parts.0.widget', 'divide-n', 2 * 0.030 / 8, 'divided by n')
pslip('items.3.parts.0.widget', 'one-se', 0.030 / math.sqrt(8), 'one standard error')
lo, hi = Fr('0.545'), Fr('0.555')
gmin = lo - Fr('0.512')
grid_v = [Fr(5450 + i, 10000) for i in range(100)]                      # route B: every 4-place value that prints as 0.55
lv.claim(gmin == Fr('0.033') and min(v - Fr('0.512') for v in grid_v if round(float(v), 2) == 0.55) == Fr('0.033') and all(round(float(v), 2) == 0.55 for v in grid_v[1:]),
         'Q4 smallest gap 0.545 - 0.512 = 0.033 (Fraction; a scan of the values that print as 0.55)', covers=[0.033, 0.005])
pkey('items.3.parts.1.widget', float(gmin), 'smallest gap')
pslip('items.3.parts.1.widget', 'printed', 0.55 - 0.512, 'gap to 0.55')
pslip('items.3.parts.1.widget', 'largest', 0.555 - 0.512, 'gap to 0.555')
q4 = float(gmin) / hw
lv.claim(round(q4, 2) == 1.56 and round(0.033 / 0.0212, 2) == 1.56 and q4 > 1, f'Q4 the smallest gap is {q4:.4f} half-widths (exact; printed 0.033/0.0212)', covers=[q4, 1.56])
pkey('items.3.parts.2.widget', q4, 'gap over half-width')
lv.shown_route(PR, 'items[3].parts[2]', lambda g, h: g / h, (0.033, 0.0212), exact_inputs=(float(gmin), hw))
pslip('items.3.parts.2.widget', 'printed', 0.038 / hw, 'gap to 0.55 over the half-width')
pslip('items.3.parts.2.widget', 'one-se', float(gmin) / (0.030 / math.sqrt(8)), 'gap over one standard error')
lv.claim(4 * 0.030 / math.sqrt(8) > 0.55 - 0.512, 'Q4 option: k = 4 would make the band (0.0424) cover even the gap to 0.55', covers=[4])

lv.check_wrongs()
print(f'time {time.time() - T0:.1f} s')
lv.report()
