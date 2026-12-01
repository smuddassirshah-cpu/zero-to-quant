#!/usr/bin/env python3
"""Concept checks for testing L4 (l13 to l18, review-4, homework-4, problems-4, four fluency files).

Blind audit, session 15, round 1. Every check reads the JSON: it loads the file, pulls the
value or string at its path and tests it against a recomputation, an exact probability or a
seeded Monte Carlo run. Exit 0 only when every check passes; a check that fails because the
content is wrong stays failing and is a finding in docs/reviews/audit-testing-4.md.

Run from the repo root:  <venv python> docs/reports/testing-L4-concepts.py   (ZQ_VERBOSE=1 prints the Monte Carlo figures)
"""
import json, math, os, re, random, statistics, sys
import numpy as np
from scipy import stats

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'content', 'courses', 'testing')
FILES = {
    'l13': 'l13-matching-moments.json', 'l14': 'l14-what-data-can-forget.json',
    'l15': 'l15-sharpness-of-the-peak.json', 'l16': 'l16-best-possible-precision.json',
    'l17': 'l17-ratio-of-likelihoods.json', 'l18': 'l18-counts-against-expectations.json',
    'rev': 'review-4.json', 'hw': 'homework-4.json', 'ps': 'problems-4.json',
    'f13': 'fluency-l13-matching-moments.json', 'f15': 'fluency-l15-sharpness-of-the-peak.json',
    'f17': 'fluency-l17-ratio-of-likelihoods.json', 'f18': 'fluency-l18-counts-against-expectations.json',
}
DOC = {k: json.load(open(os.path.join(ROOT, v), encoding='utf-8')) for k, v in FILES.items()}
fails, total = [], 0


def get(f, path):
    o = DOC[f]
    for tok in re.findall(r'[^.\[\]]+|\[\d+\]', path):
        o = o[int(tok[1:-1])] if tok.startswith('[') else o[tok]
    return o


def chk(name, cond, detail=''):
    global total
    total += 1
    if not cond:
        fails.append(name)
        print(f'FAIL {name}: {detail}')
    elif os.environ.get('ZQ_VERBOSE') and detail and 'MC' in name:
        print(f'ok   {name}: {detail}')


def num(f, path, value, tol=None):
    """The number stored at path equals the recomputed value (within the item's own tolerance)."""
    got = get(f, path)
    if tol is None:
        tp = path.rsplit('.', 1)[0] + '.tol.abs'
        try:
            tol = max(float(get(f, tp)), 1e-9)
        except Exception:
            tol = 1e-9
    chk(f'{f} {path}', abs(float(got) - value) <= tol + 1e-12, f'stored {got}, recomputed {value:.6g}')


def says(f, path, *needles):
    """The string at path prints each needle (a figure formatted as the content prints it)."""
    s = get(f, path)
    for n in needles:
        chk(f'{f} {path} says {n}', n in s, f'"{n}" not in: {s[:110]}')


def wrongs(f, base, table):
    """Each slip value at base.wrong[] equals the value of the mistake its feedback line names."""
    ws = {w['id']: w['value'] for w in get(f, base + '.wrong')}
    for k, v in table.items():
        chk(f'{f} {base}.wrong {k}', k in ws and abs(ws[k] - v) <= max(1e-9, 6e-4 * max(1, abs(v))), f'stored {ws.get(k)}, slip gives {v:.6g}')


rng = np.random.default_rng(20261201)
N = 200_000
ln = math.log
Phi = stats.norm.cdf

# ---------------------------------------------------------------- l13 method of moments
num('l13', 'screens[0].widget.answer', 1 / 0.5)
wrongs('l13', 'screens[0].widget', {'mean-as-rate': 0.5, 'double': 1})
num('l13', 'screens[2].widget.answer', 6 * 0.5)
wrongs('l13', 'screens[2].widget', {'inverted': 12 / 36, 'divided': 6 / 0.5})
opts = {o['id']: o for o in get('l13', 'screens[1].widget.options')}
chk('l13 s1 key', opts['half'].get('correct') is True and abs(6 / 12 - 0.5) < 1e-12)
says('l13', 'screens[1].widget.options[1].why', '$a = 12$', 'variance is 3')      # 12/4
says('l13', 'screens[1].widget.options[2].why', '$a = 1.5$', 'then 24')           # 1.5/0.0625
n = 10
mse_mom, mse_mle = 1 / (3 * n), 2 / ((n + 1) * (n + 2))
num('l13', 'screens[4].widget.answer', mse_mom / mse_mle)
wrongs('l13', 'screens[4].widget', {'inverted': mse_mle / mse_mom, 'just-one': mse_mom})
u = rng.random((N, n))
mc_mom, mc_mle = np.mean((2 * u.mean(1) - 1) ** 2), np.mean((u.max(1) - 1) ** 2)
chk('l13 s4 MC mse ratio', abs(mc_mom / mc_mle - get('l13', 'screens[4].widget.answer')) < 0.06, f'MC ratio {mc_mom / mc_mle:.3f}')
chk('l13 s4 MC formulas', abs(mc_mom - 1 / 30) < 6e-4 and abs(mc_mle - 1 / 66) < 4e-4, f'{mc_mom:.5f} {mc_mle:.5f}')
chk('l13 s4 max less variable', u.max(1).var() < (2 * u.mean(1)).var() / 3 and u.max(1).mean() < 1)
num('l13', 'screens[5].widget.answer', math.sqrt(2 / 2))
wrongs('l13', 'screens[5].widget', {'no-half': math.sqrt(2), 'squared': 2})
lap = rng.laplace(0, 1.0, N)
chk('l13 s5 MC Laplace second moment 2b^2', abs(np.mean(lap ** 2) - 2) < 0.04)
m_, v_ = 0.52, 0.0016
ab = m_ * (1 - m_) / v_ - 1
num('l13', 'screens[9].widget.answer', m_ * ab)
wrongs('l13', 'screens[9].widget', {'no-minus-one': m_ * (ab + 1), 'swapped': (1 - m_) * ab, 'sum': ab})
a_, b_ = m_ * ab, (1 - m_) * ab
chk('l13 s9 beta sd 0.04', abs(math.sqrt(a_ * b_ / ((a_ + b_) ** 2 * (a_ + b_ + 1))) - 0.04) < 1e-9)
says('l13', 'screens[9].explain.text', '155', '80.6', '74.4', 'sd 0.04')
# A cross-section of OBSERVED hit rates is wider than the true hit rates (finding 6):
true_p = rng.beta(a_, b_, 200_00)
obs_p = rng.binomial(250, true_p) / 250
chk('l13 s9 observed hit rates overstate the prior variance (expected: holds)', obs_p.var() > 1.4 * v_, f'observed var {obs_p.var():.5f}')
s9 = get('l13', 'screens[9].prose')
chk('l13 s9 says the hit rates are long-run or true (finding 6)', any(w in s9 for w in ('long-run', 'true hit', 'underlying')), 'prose matches a prior to "the hit rates" with no word on sampling noise')
num('l13', 'quiz[0].widget.answer', 1 / 4)
num('l13', 'quiz[1].widget.answer', 100 / 25)
wrongs('l13', 'quiz[1].widget', {'rate': 10 / 25, 'inverted': 25 / 100})
num('l13', 'quiz[2].widget.answer', max(2, 3, 4, 11))
chk('l13 quiz2 prose 2xbar', 2 * (2 + 3 + 4 + 11) / 4 == 10 and '= 10' in get('l13', 'quiz[2].prose'))

# ---------------------------------------------------------------- l14 sufficiency
says('l14', 'screens[1].canvas.state.caption', f'{0.7**7*0.3**3:.5f}', f'{120*0.7**7*0.3**3:.4f}', f'{1/120:.4f}')
says('l14', 'screens[1].explain.canvas.caption', f'{0.5**10:.5f}', f'{120*0.5**10:.4f}')
num('l14', 'screens[2].widget.answer', math.comb(10, 6))
wrongs('l14', 'screens[2].widget', {'seven': math.comb(10, 7), 'all': 2 ** 10})
num('l14', 'screens[6].widget.answer', 0.6 * 0.4 / 10)
wrongs('l14', 'screens[6].widget', {'one-trade': 0.24, 'n-squared': 0.24 / 100})
# Rao-Blackwell by simulation: E[X1 | K] = K/10 and the variance falls tenfold
x = rng.random((N, 10)) < 0.6
k = x.sum(1)
cond = np.array([x[k == j, 0].mean() for j in range(3, 10)])
chk('l14 s6 MC E[X1|K=k]=k/10', np.max(np.abs(cond - np.arange(3, 10) / 10)) < 0.02, str(cond.round(3)))
chk('l14 s6 MC var', abs((k / 10).var() - 0.024) < 5e-4 and abs(x[:, 0].var() - 0.24) < 3e-3)
num('l14', 'quiz[1].widget.answer', 5 / 2.5)
chk('l14 quiz1 totals', abs(sum([0.1, 0.2, 0.2, 0.5, 1.5]) - 2.5) < 1e-12)
num('l14', 'quiz[2].widget.answer', 0.25 / 20)
wrongs('l14', 'quiz[2].widget', {'none': 0.25, 'n2': 0.25 / 400})
says('l14', 'screens[9].explain.text', f'{1.95/390:.3f}\\%')

# ---------------------------------------------------------------- l15 Fisher information
fall = lambda nn, p: -(0.7 * nn * ln(p / 0.7) + 0.3 * nn * ln((1 - p) / 0.3))
says('l15', 'screens[0].explain.text', f'{fall(100, 0.6):.3f}', f'{fall(10, 0.6):.3f}')
num('l15', 'screens[1].widget.answer', 7 / 0.6 - 3 / 0.4)
wrongs('l15', 'screens[1].widget', {'sign': -(7 / 0.6 - 3 / 0.4), 'plus': 7 / 0.6 + 3 / 0.4})
num('l15', 'screens[2].widget.answer', 100 / 0.21)
wrongs('l15', 'screens[2].widget', {'one': 1 / 0.21, 'binvar': 21, 'inv': 0.0021})
row = get('l15', 'screens[3].widget.rows')
chk('l15 s3 keys', abs(row[0][3]['answer'] - 1 / 4) < 1e-9 and abs(row[1][3]['answer'] - 1 / 4) < 1e-9 and abs(row[2][3]['answer'] - 1 / 2) < 1e-9)
# Var(score) = -E[l''] by simulation for the three models and the Bernoulli
xs = rng.normal(0.3, 2, N); chk('l15 s3 MC normal I', abs(((xs - 0.3) / 4).var() - 0.25) < 0.005)
xs = rng.exponential(1 / 2, N); chk('l15 s3 MC exponential I', abs((1 / 2 - xs).var() - 0.25) < 0.006)
xs = rng.poisson(2, N); chk('l15 s3 MC Poisson I', abs((xs / 2 - 1).var() - 0.5) < 0.01)
xs = (rng.random(N) < 0.7).astype(float); sc = xs / 0.7 - (1 - xs) / 0.3
chk('l15 s1/s2 MC Bernoulli score', abs(sc.mean()) < 0.02 and abs(sc.var() - 1 / 0.21) < 0.06)
num('l15', 'screens[4].widget.answer', math.sqrt(0.21 / 100))
wrongs('l15', 'screens[4].widget', {'var': 0.0021, 'no-n': math.sqrt(0.21), 'info': 100 / 0.21})
ph = rng.binomial(100, 0.7, N) / 100
chk('l15 s4 MC sd of p-hat', abs(ph.std() - get('l15', 'screens[4].widget.answer')) < 6e-4, f'{ph.std():.5f}')
says('l15', 'screens[4].explain.text', f'{0.7-math.sqrt(0.0021):.3f}', f'{0.7+math.sqrt(0.0021):.3f}')
num('l15', 'screens[5].widget.answer', 1 / math.sqrt(504))
wrongs('l15', 'screens[5].widget', {'no-two': 1 / math.sqrt(252), 'var': 1 / 504, 'decimal': 0.01 / math.sqrt(504)})
r = rng.normal(0, 1, (40_000, 252)); sig = np.sqrt((r ** 2).mean(1))
chk('l15 s5 MC SE(sigma-hat)', abs(sig.std() - get('l15', 'screens[5].widget.answer')) < 8e-4, f'{sig.std():.5f}')
chk('l15 s7 MC SE(sigma-hat^2)', abs((sig ** 2).std() - get('l15', 'screens[7].widget.answer')) < 2e-3, f'{(sig**2).std():.5f}')
num('l15', 'screens[7].widget.answer', math.sqrt(2 / 252))
wrongs('l15', 'screens[7].widget', {'used-sigma': 1 / math.sqrt(504), 'no-chain': 1 / math.sqrt(504) / 2, 'decimal': math.sqrt(2 / 252) * 1e-4})
num('l15', 'screens[6].widget.answer', -1 / 2)
r100, r400 = rng.random((20_000, 100)).max(1), rng.random((20_000, 400)).max(1)
ratio = math.sqrt(np.mean((r100 - 1) ** 2) / np.mean((r400 - 1) ** 2))
chk('l15 s6 MC uniform MLE error ~ 1/n', 3.5 < ratio < 4.5, f'rmse ratio n=100 to 400: {ratio:.2f} (1/n gives 4, root-n gives 2)')
num('l15', 'screens[10].widget.answer', 1 / (2 * 0.05 ** 2))
wrongs('l15', 'screens[10].widget', {'no-two': 1 / 0.05 ** 2, 'no-root': 1 / (2 * 0.05)})
num('l15', 'quiz[0].widget.answer', math.sqrt(4 / 25))
wrongs('l15', 'quiz[0].widget', {'var': 4 / 25, 'info': 25 / 4})
num('l15', 'quiz[2].widget.answer', 2 / math.sqrt(100))
wrongs('l15', 'quiz[2].widget', {'var': 4 / 100, 'poisson': math.sqrt(2 / 100)})
d = rng.normal(0, 1, (40_000, 254)); c5 = np.cumsum(d, 1)
five = c5[:, 4:] - np.concatenate([np.zeros((40_000, 1)), c5[:, :-5]], 1)
chk('l15 quiz1 250 windows', five.shape[1] == 250)
shrink = five.mean(1).std() / math.sqrt(5 / 250)
chk('l15 quiz1 MC naive SE too small by about root 5', abs(shrink - math.sqrt(5)) < 0.12 and 'sqrt5' in get('l15', 'quiz[1].explain.text').replace('\\', '').replace('{', '').replace('}', ''), f'{shrink:.3f}')

# ---------------------------------------------------------------- l16 Cramér-Rao
z = rng.normal(0, 1, (40_000, 101))
sd_mean, sd_med, sd_ends = z.mean(1).std(), np.median(z, 1).std(), ((z[:, 0] + z[:, -1]) / 2).std()
fb = get('l16', 'screens[0].feedback.correct')
printed = [float(t) for t in re.findall(r'\d\.\d{3}', fb)]
chk('l16 s0 simulated sds plausible', len(printed) == 3 and abs(printed[0] - sd_mean) < 0.004 and abs(printed[1] - sd_med) < 0.005 and abs(printed[2] - sd_ends) < 0.02, f'printed {printed}, MC {sd_mean:.4f} {sd_med:.4f} {sd_ends:.4f}')
chk('l16 s0 all three unbiased', max(abs(z.mean(1).mean()), abs(np.median(z, 1).mean()), abs(((z[:, 0] + z[:, -1]) / 2).mean())) < 0.012)
num('l16', 'screens[2].widget.answer', 1 / 101)
wrongs('l16', 'screens[2].widget', {'sd': 1 / math.sqrt(101), 'info': 101})
chk('l16 s3 MC median variance ratio near pi/2', abs(sd_med ** 2 / sd_mean ** 2 - math.pi / 2) < 0.06, f'{sd_med**2/sd_mean**2:.3f}')
says('l16', 'screens[3].prose', f'{2/math.pi:.4f}', f'{math.pi/2:.4f}')
num('l16', 'screens[3].widget.answer', 101 * math.pi / 2)
wrongs('l16', 'screens[3].widget', {'inverse': 101 * 2 / math.pi, 'same': 101})
num('l16', 'screens[4].widget.answer', 10 * 2 / 9)
wrongs('l16', 'screens[4].widget', {'unbiased': 2, 'n-plus': 20 / 11})
e = rng.exponential(1 / 2, (N, 10)); tot = e.sum(1)
chk('l16 s4 MC E[1/xbar]', abs((10 / tot).mean() - 20 / 9) < 0.008, f'{(10/tot).mean():.4f}')
chk('l16 s5 MC unbiased fix and its variance', abs((9 / tot).mean() - 2) < 0.008 and abs((9 / tot).var() - 0.5) < 0.02, f'{(9/tot).mean():.4f} {(9/tot).var():.4f}')
num('l16', 'screens[5].widget.answer', (4 / 10) / (4 / 8))
wrongs('l16', 'screens[5].widget', {'inverted': 1.25, 'diff': 0.1})
g = rng.normal(0, 1, (N, 10)); ss = ((g - g.mean(1, keepdims=True)) ** 2).sum(1)
vals = get('l16', 'screens[6].canvas.state.values')
chk('l16 s6 MC MSE n+1 below bound', abs(np.mean((ss / 11 - 1) ** 2) - vals['np1']) < 0.004 and abs(np.mean((ss / 9 - 1) ** 2) - vals['nm1']) < 0.005 and vals['np1'] < vals['cr'] == 0.2, f'{np.mean((ss/11-1)**2):.4f} {np.mean((ss/9-1)**2):.4f}')
chk('l16 s6 n+1 estimator biased low', abs((ss / 11).mean() - 9 / 11) < 0.005)
num('l16', 'screens[9].widget.answer', (2 / 0.04) ** 2)
wrongs('l16', 'screens[9].widget', {'no-square': 50, 'no-two': 625})
says('l16', 'screens[9].explain.text', f'{2500/252:.1f} years')
um = 1.1 * rng.random((N, 10)).max(1)
chk('l16 quiz0 MC unbiased uniform estimator beats 1/(nI) form', abs(um.mean() - 1) < 0.002 and abs(um.var() - 1 / 120) < 3e-4, f'{um.var():.5f}')
num('l16', 'quiz[1].widget.answer', 0.25 / 100)
num('l16', 'quiz[2].widget.answer', 2 / 50)
wrongs('l16', 'quiz[2].widget', {'sigma': 1 / 100, 'sd': math.sqrt(2 / 50)})
k50 = rng.normal(0, 1, (N, 50)); chk('l16 quiz2 MC known-mean variance estimator attains bound', abs((k50 ** 2).mean(1).var() - 0.04) < 0.001)

# ---------------------------------------------------------------- l17 likelihood ratios
lr = lambda kk: 1.2 ** kk * 0.8 ** (20 - kk)
num('l17', 'screens[0].widget.answer', lr(15))
wrongs('l17', 'screens[0].widget', {'inverse': 1 / lr(15), 'ten': lr(10)})
num('l17', 'screens[1].widget.answer', min(kk for kk in range(21) if lr(kk) > 1))
says('l17', 'screens[1].feedback.correct', f'{lr(11):.3f}', f'{lr(12):.3f}')
B5, B6 = stats.binom(20, 0.5), stats.binom(20, 0.6)
says('l17', 'screens[2].prose', f'{B5.sf(14):.4f}', f'{B5.sf(13):.4f}')
num('l17', 'screens[2].widget.answer', B6.sf(14), 6e-5)
wrongs('l17', 'screens[2].widget', {'size': B5.sf(14), 'beta': B6.cdf(14), 'fourteen': B6.sf(13)})
says('l17', 'screens[3].prose', f'{B5.cdf(5):.4f}', f'{B6.cdf(5):.4f}', f'{0.5**6:.4f}')
says('l17', 'screens[3].explain.text', f'{0.6**6:.4f}')
# Neyman-Pearson, exhaustively over tests that are functions of k: no region of size <= size(k>=15) beats its power
order = sorted(range(21), key=lambda kk: -lr(kk))
best = 0.0
for mask in range(1 << 10):                       # any subset of the ten highest-ratio counts plus none of the rest
    reg = [order[i] for i in range(10) if mask >> i & 1]
    if sum(B5.pmf(reg)) <= B5.sf(14) + 1e-12:
        best = max(best, sum(B6.pmf(reg)))
chk('l17 s2 NP: k>=15 is most powerful at its size', abs(best - B6.sf(14)) < 1e-12, f'best {best:.5f}')
stat = lambda s, nn, l0: 2 * (s * ln(s / nn / l0) - (s - nn * l0)) if s > 0 else 2 * nn * l0
num('l17', 'screens[4].widget.answer', stat(120, 50, 2))
wrongs('l17', 'screens[4].widget', {'no-two': stat(120, 50, 2) / 2, 'no-drift': 2 * 120 * ln(1.2)})
says('l17', 'screens[4].explain.text', f'{stats.chi2.sf(stat(120, 50, 2), 1):.4f}')
sv = np.arange(0, 400); pm = stats.poisson(100).pmf(sv)
size_lrt = sum(pm[i] for i in sv if stat(int(i), 50, 2) > 3.841)
chk('l17 s4 exact size of the Poisson LRT at n=50 near 5%', 0.04 < size_lrt < 0.06, f'{size_lrt:.4f}')
rows = get('l17', 'screens[5].canvas.params.rows')
z0, z1 = 0.4 / math.sqrt(2 / 50), 0.4 / math.sqrt(2.4 / 50)
chk('l17 s5 table', rows[0][2] == f'{2*stats.norm.sf(z0):.4f}' and rows[2][1] == f'{z1:.3f}' and rows[2][2] == f'{2*stats.norm.sf(z1):.4f}' and rows[1][2] == f'{stats.chi2.sf(stat(120, 50, 2), 1):.4f}', str(rows))
num('l17', 'screens[6].widget.answer', 4 - 3)
says('l17', 'screens[7].explain.text', f'{0.2/1.2:.3f}')
t1, t2 = 100 * ln(1.345 / 1.00), 100 * ln(1.345 / 1.69)
num('l17', 'screens[10].widget.answer', t1 + t2)
wrongs('l17', 'screens[10].widget', {'one-term': t1, 'sign': -(t1 + t2)})
says('l17', 'screens[10].feedback.correct', f'{stats.chi2.sf(t1 + t2, 1):.4f}')


def var_lrt(a, b):
    va, vb = (a ** 2).mean(1), (b ** 2).mean(1)
    vp = (va * a.shape[1] + vb * b.shape[1]) / (a.shape[1] + b.shape[1])
    return a.shape[1] * np.log(vp / va) + b.shape[1] * np.log(vp / vb)


st = var_lrt(rng.normal(0, 1, (N // 2, 100)), rng.normal(0, 1, (N // 2, 100)))
chk('l17 s10 MC size of the two-variance LRT, normal iid, near 5%', abs((st > 3.841).mean() - 0.05) < 0.006, f'{(st>3.841).mean():.4f}')
R = 20_000; h = np.ones(R); gg = np.empty((R, 200)); eps = rng.normal(0, 1, (R, 200))
for t in range(200):                                  # GARCH(1,1), alpha 0.1, beta 0.85: volatility clustering
    gg[:, t] = np.sqrt(h) * eps[:, t]; h = 0.05 + 0.10 * gg[:, t] ** 2 + 0.85 * h
stg = var_lrt(gg[:, :100], gg[:, 100:])
chk('l17 s10 MC clustering makes the p-value optimistic', (stg > 3.841).mean() > 0.10 and 'optimistic' in get('l17', 'screens[10].explain.text'), f'{(stg>3.841).mean():.3f}')
num('l17', 'quiz[3].widget.answer', 2 * (-509.1 + 512.4))
# boundary null: x ~ N(0, 1 + tau2), tau2 >= 0, H0 tau2 = 0 (a variance parameter at 0)
s = (rng.normal(0, 1, (N // 4, 200)) ** 2).mean(1)
bst = np.where(s > 1, 200 * (s - 1 - np.log(s)), 0.0)
chk('l17 quiz2 MC 50:50 mix at the boundary, 3.841 too strict', abs((bst == 0).mean() - 0.5) < 0.03 and abs((bst > 3.841).mean() - 0.025) < 0.006 and '50:50' in get('l17', 'quiz[2].explain.text'), f'P0 {(bst==0).mean():.3f}, reject {(bst>3.841).mean():.4f}')
# normal against Student t on normal data: the statistic piles up at 0, unlike chi-squared(1)
zero = 0; reps = 200
for i in range(reps):
    xx = rng.normal(0, 1, 400)
    l0 = stats.norm.logpdf(xx, xx.mean(), xx.std()).sum()
    df_, lo_, sc_ = stats.t.fit(xx, 30, loc=xx.mean(), scale=xx.std())
    l1 = stats.t.logpdf(xx, df_, lo_, sc_).sum()
    zero += 2 * (l1 - l0) < 0.01
chk('l17 quiz1 MC normal vs t is not chi-squared(1)', zero / reps > 0.3, f'share of statistics under 0.01: {zero/reps:.2f} (chi-squared(1) gives 0.08)')
w4 = get('l17', 'screens[4].prose').lower(); w5 = get('l17', 'summary.ideas[1]').lower()
chk('l17 s4 Wilks names the null being true (finding 5)', any(t in w4 for t in ('null is true', 'under the null', 'if the null holds', 'when the null holds')), 'the theorem is stated with no "when the null is true"')
chk('l17 summary Wilks names the null being true (finding 5)', any(t in w5 for t in ('null is true', 'under the null', 'if the null holds', 'when the null holds')), 'same omission in the summary')
ncp = 50 * 2 * (1.2 * ln(1.2) - 0.2)      # mean drift of the statistic when lambda is 2.4, not 2
alt = np.array([stat(int(v), 50, 2) for v in rng.poisson(120, 20_000)])
chk('l17 s4 MC under the alternative the statistic is not chi-squared(1) (expected: holds)', (alt > 3.841).mean() > 0.4, f'reject rate {(alt>3.841).mean():.3f}, mean {alt.mean():.2f}')

# ---------------------------------------------------------------- l18 chi-squared
O = np.array([62, 45, 48, 41, 54]); E = np.full(5, 50.0)
rws = get('l18', 'screens[0].widget.rows')
chk('l18 s0 table keys', all(abs(rws[i][3]['answer'] - (O[i] - 50) ** 2 / 50) < 1e-9 and rws[i][2]['answer'] == 50 for i in range(5)) and abs(rws[5][3]['answer'] - ((O - E) ** 2 / E).sum()) < 1e-9)
num('l18', 'screens[1].widget.answer', stats.chi2.sf(5.4, 4), 6e-5)
wrongs('l18', 'screens[1].widget', {'cdf': stats.chi2.cdf(5.4, 4), 'one-df': stats.chi2.sf(5.4, 1)})
says('l18', 'screens[1].canvas.state.caption', f'{stats.chi2.sf(9.5, 4):.4f}')
says('l18', 'screens[1].explain.text', f'{stats.chi2.ppf(0.95, 4):.3f}')
zmon = (62 - 50) / math.sqrt(250 * 0.2 * 0.8)
says('l18', 'screens[2].prose', f'{zmon:.3f}')
cnt = rng.multinomial(250, [0.2] * 5, N)
x2 = ((cnt - 50) ** 2 / 50).sum(1)
chk('l18 s1 MC size of Pearson test, 5 cells, n=250', abs((x2 > 9.488).mean() - 0.05) < 0.004, f'{(x2>9.488).mean():.4f}')
chk('l18 s1 MC one year in four', abs((x2 >= 5.4).mean() - get('l18', 'screens[1].widget.answer')) < 0.006, f'{(x2>=5.4).mean():.4f}')
zz = (cnt - 50) / math.sqrt(40)
p_any_hi, p_any_abs = (zz.max(1) >= zmon - 1e-9).mean(), (np.abs(zz).max(1) >= zmon - 1e-9).mean()
why = get('l18', 'screens[2].widget.options[1].why')
chk('l18 s2 Monday why: "one of five days will look this extreme" (finding 1)', 'will look this extreme' not in why, f'MC: some day reaches z >= 1.897 in {p_any_hi:.3f} of years, |z| >= 1.897 in {p_any_abs:.3f}; not a certainty')
# Fix pass: the why now says some day lands "this far from 50" (12 or more either way) "in more than one year in four"
p_far = (np.abs(cnt - 50).max(1) >= 12).mean()
chk('l18 s2 Monday why: some day 12 or more from 50 in more than one year in four (fix pass)', 'this far from 50 in more than one year in four' in why and abs(p_far - p_any_abs) < 1e-12 and p_far - 4 * math.sqrt(p_far * (1 - p_far) / N) > 0.25, f'{p_far:.4f}')
G = 2 * (O * np.log(O / E)).sum()
num('l18', 'screens[3].widget.answer', G)
wrongs('l18', 'screens[3].widget', {'half': G / 2, 'abs': 2 * np.abs(O * np.log(O / E)).sum()})
says('l18', 'screens[3].explain.text', f'{stats.chi2.sf(G, 4):.4f}')
tr = get('l18', 'screens[3].canvas.params.rows')
chk('l18 s3 table', all(tr[i][3] == f'{O[i]*ln(O[i]/50):.3f}' for i in range(5)), str([r_[3] for r_ in tr]))
t22 = np.array([[70, 50], [50, 70]])
x22 = stats.chi2_contingency(t22, correction=False)
num('l18', 'screens[4].widget.answer', x22[0])
wrongs('l18', 'screens[4].widget', {'one': 100 / 60, 'no-e': 400})
zp = (70 / 120 - 50 / 120) / math.sqrt(0.5 * 0.5 * (2 / 120))
says('l18', 'screens[4].explain.text', f'{zp:.3f}', f'{x22[1]:.4f}')
chk('l18 s4 X2 = z^2', abs(zp ** 2 - x22[0]) < 1e-9)
x32 = stats.chi2_contingency(np.array([[45, 35], [60, 60], [15, 25]]), correction=False)
num('l18', 'screens[5].widget.answer', x32[0])
says('l18', 'screens[5].explain.text', f'{x32[1]:.4f}', f'{stats.chi2.ppf(0.95, 2):.3f}')
pk = stats.poisson(1.8); pr = np.array([pk.pmf(0), pk.pmf(1), pk.pmf(2), pk.pmf(3), pk.sf(3)])
ob = np.array([30, 62, 56, 32, 20]); ex = 200 * pr
says('l18', 'screens[6].prose', *[f'{v:.2f}' for v in ex], f'{((ob-ex)**2/ex).sum():.3f}')
num('l18', 'screens[6].widget.answer', 5 - 1 - 1)
says('l18', 'screens[6].feedback.correct', f'{stats.chi2.sf(((ob-ex)**2/ex).sum(), 3):.3f}')
# estimated mean: size with 3 and with 4 degrees of freedom (raw-count MLE, as the lesson fits it)
rej3 = rej4 = 0; reps = 40_000
cc = rng.poisson(1.8, (reps, 200)); lam = cc.mean(1)
pp = np.stack([np.exp(-lam) * lam ** j / math.factorial(j) for j in range(4)], 1)
pp = np.concatenate([pp, 1 - pp.sum(1, keepdims=True)], 1)
oo = np.stack([(cc == j).sum(1) for j in range(4)] + [(cc >= 4).sum(1)], 1)
xg = ((oo - 200 * pp) ** 2 / (200 * pp)).sum(1)
s3, s4 = (xg > stats.chi2.ppf(0.95, 3)).mean(), (xg > stats.chi2.ppf(0.95, 4)).mean()
chk('l18 s6 MC estimated mean: 3 df holds size, 4 df is too lenient', abs(s3 - 0.05) < 0.008 and s4 < 0.03, f'size on 3 df {s3:.4f}, on 4 df {s4:.4f}')
num('l18', 'screens[10].widget.rows[0][1].answer', ((np.array([112, 95, 88, 120, 85]) - 100) ** 2 / 100).sum())
ven = stats.chi2_contingency(np.array([[90, 22], [80, 15], [60, 28], [100, 20], [70, 15]]), correction=False)
num('l18', 'screens[10].widget.rows[1][1].answer', ven[0], 0.006)
says('l18', 'screens[10].feedback.correct', f'{stats.chi2.sf(9.38, 4):.3f}', f'{ven[1]:.3f}')
chk('l18 s10 slips', abs(get('l18', 'screens[10].widget.rows[0][1].wrong[0].value') - 9.38 / 2) < 1e-9 and abs(get('l18', 'screens[10].widget.rows[1][1].wrong[0].value') - sum((np.array([22, 15, 28, 20, 15]) - np.array([22.4, 19, 17.6, 24, 17])) ** 2 / np.array([22.4, 19, 17.6, 24, 17]))) < 0.02)
says('l18', 'quiz[1].explain.text', f'{4*9.5**2/60:.3f}')
chk('l18 quiz1 scipy Yates', abs(stats.chi2_contingency(t22)[0] - 4 * 9.5 ** 2 / 60) < 1e-9)
dd = rng.normal(0, 1, (4_000, 1260)); cs = np.cumsum(dd, 1)
win = cs[:, 19:] - np.concatenate([np.zeros((4_000, 1)), cs[:, :-20]], 1)
ups = (win > 0).sum(1); nw = win.shape[1]
xo = (ups - nw / 2) ** 2 / (nw / 2) * 2
chk('l18 quiz3 MC overlapping windows: size far above 5%', abs(nw - 1240) < 5 and (xo > 3.841).mean() > 0.5, f'{nw} windows, reject rate {(xo>3.841).mean():.3f}')

# ---------------------------------------------------------------- review-4
num('rev', 'items[0].widget.answer', 16 / 2)
wrongs('rev', 'items[0].widget', {'rate': 2, 'inverted': 2 / 16})
se = math.sqrt(0.55 * 0.45 / 400)
num('rev', 'items[2].widget.answer', se)
wrongs('rev', 'items[2].widget', {'var': se ** 2, 'one': math.sqrt(0.2475)})
says('rev', 'items[2].explain.text', f'{1.96*se:.3f}')
kk = np.arange(401); phat = kk / 400; half = 1.96 * np.sqrt(phat * (1 - phat) / 400)
cover = stats.binom(400, 0.55).pmf(kk)[(phat - half <= 0.55) & (0.55 <= phat + half)].sum()
chk('rev r-se-hit exact coverage of the 95% interval at n=400', abs(cover - 0.95) < 0.01, f'{cover:.4f}')
num('rev', 'items[3].widget.answer', 0.03 / 0.05)
lrc = 2 * (60 * ln(1.2) + 40 * ln(0.8))
num('rev', 'items[4].widget.answer', lrc)
wrongs('rev', 'items[4].widget', {'half': lrc / 2, 'wins': 2 * 60 * ln(1.2)})
says('rev', 'items[4].feedback.correct', f'{stats.chi2.sf(lrc, 1):.4f}')
kb = np.arange(101); pb = stats.binom(100, 0.5).pmf(kb)
lrk = np.array([2 * ((q * ln(q / 50) if q else 0) + ((100 - q) * ln((100 - q) / 50) if q < 100 else 0)) for q in kb])
chk('rev r-lrt-coin exact size at n=100', 0.03 < pb[lrk > 3.841].sum() < 0.07, f'{pb[lrk>3.841].sum():.4f}')
c23 = stats.chi2_contingency(np.array([[30, 50, 20], [20, 30, 50]]), correction=False)
num('rev', 'items[5].widget.answer', c23[0])
wrongs('rev', 'items[5].widget', {'on-row': c23[0] / 2, 'no-e': 700})
chk('rev r-chi-23 p', f'{c23[1]:.5f}' in get('rev', 'items[5].feedback.correct'), f'{c23[1]:.6f}')
num('rev', 'items[7].widget.answer', 4 / 8)
num('rev', 'items[8].widget.answer', 2 / math.sqrt(50))
wrongs('rev', 'items[8].widget', {'rate': 0.5 / math.sqrt(50), 'var': 4 / 50})

# ---------------------------------------------------------------- homework-4
num('hw', 'items[0].widget.answer', 0.8 ** 10, 6e-5)
wrongs('hw', 'items[0].widget', {'plugin': math.exp(-2), 'one-fifth': 0.2, 'wrong-power': 0.8 ** 5})
T = rng.poisson(2, (N, 5)).sum(1)
chk('hw h-rb-zero MC: (4/5)^T unbiased, plug-in biased up', abs((0.8 ** T).mean() - math.exp(-2)) < 0.001 and np.exp(-T / 5).mean() > math.exp(-2) + 0.01, f'{(0.8**T).mean():.4f} {np.exp(-T/5).mean():.4f}')
num('hw', 'items[1].widget.answer', 1 - 5 / 4)
says('hw', 'items[1].explain.text', f'= {int(4/(1-5/4))}')
num('hw', 'items[2].widget.answer', 1 / 20)
mn = 20 * rng.exponential(3, (N, 20)).min(1)
chk('hw h-eff-min MC', abs(mn.mean() - 3) < 0.03 and abs(mn.var() - 9) < 0.25)
lre = 2 * (40 * ln(2.6 / 2) + 60 * ln(2.6 / 3))
num('hw', 'items[3].widget.answer', lre)
wrongs('hw', 'items[3].widget', {'half': lre / 2, 'one-term': 2 * 40 * ln(1.3), 'sign': -lre})
says('hw', 'items[3].feedback.correct', f'{stats.chi2.sf(lre, 1):.4f}')
a = rng.exponential(1, (N // 2, 40)).mean(1); b = rng.exponential(1, (N // 2, 60)).mean(1); pool = (40 * a + 60 * b) / 100
se_ = 2 * (40 * np.log(pool / a) + 60 * np.log(pool / b))
chk('hw h-lrt-exp MC size of the two-rate LRT near 5%', abs((se_ > 3.841).mean() - 0.05) < 0.006, f'{(se_>3.841).mean():.4f}')
num('hw', 'items[6].widget.answer', Phi(0.5 * 4 - stats.norm.ppf(0.95)), 3e-4)
wrongs('hw', 'items[6].widget', {'size': 0.05, 'beta': 1 - Phi(2 - 1.645), 'cut': 1.645 / 4})
model = get('hw', 'items[7].model')
for needle in (f'{1.44/250:.5f}', f'{math.pi/2*1.44/250:.5f}', 'standard error of ' + f'{math.sqrt(math.pi/2*1.44/250):.3f}', f'{1.2/math.sqrt(250):.3f}', f'{1.2/math.sqrt(500):.3f}', f'{stats.chi2.ppf(0.95, 7):.3f}'):
    chk(f'hw h-analyst model says {needle}', needle in model or needle in get('hw', 'items[7].prompt'))
edges = np.arange(-6, 6.0001, 0.3)
small = (250 * np.diff(stats.norm.cdf(edges, 0.05, 1.2)) < 1).sum()
chk('hw h-analyst 20 cells expect under 1', small == 20 and "20 cells had expected counts below 1" in get('hw', 'items[7].prompt'), str(small))
# the model answer's corrected test: 10 equally likely cells under the FITTED normal, chi-squared(7)
reps = 40_000; xx = rng.normal(0.05, 1.2, (reps, 250))
zs = (xx - xx.mean(1, keepdims=True)) / xx.std(1, keepdims=True)
cells = np.floor(stats.norm.cdf(zs) * 10).clip(0, 9).astype(int)
cnts = np.stack([(cells == j).sum(1) for j in range(10)], 1)
xa = ((cnts - 25) ** 2 / 25).sum(1)
sz7 = (xa > stats.chi2.ppf(0.95, 7)).mean()
chk('hw h-analyst MC cells - 1 would be too lenient', (xa > stats.chi2.ppf(0.95, 9)).mean() < 0.03)
chk('hw h-analyst MC size of the corrected test (10 equally likely cells, chi-squared(7)) near 5%', abs(sz7 - 0.05) < 0.01, f'size {sz7:.4f} at nominal 5%')

# ---------------------------------------------------------------- problems-4
P = lambda i, j: f'items[{i}].parts[{j}].widget'
num('ps', P(0, 0) + '.answer', 40 / 100); wrongs('ps', P(0, 0), {'mean-gap': 2.5, 'over-total': 0.01})
num('ps', P(0, 1) + '.answer', 40 / 0.16); wrongs('ps', P(0, 1), {'one-gap': 6.25, 'no-square': 100, 'carried': 40 / 2.5 ** 2})
num('ps', P(0, 2) + '.answer', 1 / math.sqrt(250)); wrongs('ps', P(0, 2), {'variance': 1 / 250, 'root-of-info': math.sqrt(250), 'carried': 1 / math.sqrt(6.4)})
num('ps', P(0, 3) + '.answer', 1 / 250)
num('ps', P(0, 4) + '.answer', min(q for q in range(3, 1000) if (q - 2) / q >= 0.99 - 1e-12))
num('ps', P(1, 1) + '.answer', 54 / 12); wrongs('ps', P(1, 1), {'total': 54, 'n-minus-one': 54 / 11})
num('ps', P(1, 2) + '.answer', 4.5 / 12); wrongs('ps', P(1, 2), {'one-hour': 4.5, 'n-squared': 4.5 / 144, 'sd': math.sqrt(0.375)})
num('ps', P(1, 3) + '.answer', 1 / 12, 5e-5)
num('ps', P(1, 4) + '.answer', math.ceil(4.5 / 0.09 - 1e-9)); wrongs('ps', P(1, 4), {'no-square': 15, 'carried': math.ceil(0.375 / 0.09)})
pc = rng.poisson(4.5, (N, 12)); tt = pc.sum(1)
chk('ps p1 MC E[X1|T=54]=4.5', abs(pc[tt == 54, 0].mean() - 4.5) < 0.12, f'{pc[tt==54,0].mean():.3f}')
bk = np.array([[50, 40, 30], [20, 40, 20]]); cb = stats.chi2_contingency(bk, correction=False)
num('ps', P(2, 0) + '.answer', cb[3][1][0]); wrongs('ps', P(2, 0), {'averaged': 75, 'weekday-cell': 42, 'chance': 0.14})
num('ps', P(2, 1) + '.answer', cb[0]); wrongs('ps', P(2, 1), {'no-divide': 256, 'over-observed': 64 / 50 + 64 / 40 + 64 / 20 + 64 / 40, 'weekdays-only': 64 / 42 + 64 / 48})
num('ps', P(2, 2) + '.answer', cb[2])
num('ps', P(2, 3) + '.answer', math.exp(-7.143 / 2)); wrongs('ps', P(2, 3), {'no-half': math.exp(-7.143), 'lower-tail': 1 - math.exp(-7.143 / 2), 'carried': math.exp(-2.857 / 2)})
gb = stats.chi2_contingency(bk, correction=False, lambda_='log-likelihood')[0]
says('ps', 'items[2].parts[4].question', f'{gb:.3f}')
num('ps', P(3, 0) + '.answer', 3.8)
num('ps', P(3, 1) + '.answer', stat(38, 10, 3)); wrongs('ps', P(3, 1), {'not-doubled': stat(38, 10, 3) / 2, 'no-mean-term': 2 * 38 * ln(3.8 / 3), 'no-n': 2 * (38 * ln(3.8 / 3) - 0.8)})
num('ps', P(3, 2) + '.answer', math.sqrt(0.38)); wrongs('ps', P(3, 2), {'variance': 0.38, 'information-flipped': 1 / math.sqrt(38), 'null-value': math.sqrt(0.3)})
num('ps', P(3, 3) + '.answer', 0.8 / 0.6164); wrongs('ps', P(3, 3), {'squared': (0.8 / 0.6164) ** 2, 'null-se': 0.8 / math.sqrt(0.3), 'carried': 0.8 / 0.38})
num('ps', P(3, 4) + '.answer', math.ceil(3.841 / 0.1966)); wrongs('ps', P(3, 4), {'rounded-down': 19, 'wald': math.ceil(3.841 / 0.1684), 'carried': math.ceil(3.841 / 0.0983)})

# ---------------------------------------------------------------- fluency: every key and slip formula against a direct computation
def ev(expr, env):
    e = dict(env); e.update(ln=math.log, sqrt=math.sqrt, abs=abs)
    return eval(expr.replace('^', '**'), {'__builtins__': {}}, e)


def fam(f, i):
    return get(f, f'families[{i}]')


pr_ = random.Random(15)
for _ in range(300):
    m, v = pr_.randint(2, 30), pr_.randint(2, 80)
    L = fam('f13', 1)['let']; chk('f13 gamma-shape', abs(ev(L['key'], dict(m=m, v=v)) - (m / v) * m) < 1e-9 and abs(ev(L['rate'], dict(m=m, v=v)) - m / v) < 1e-12, '') if _ < 3 else None
    L = fam('f13', 2)['let']; chk('f13 gamma-rate', abs(ev(L['key'], dict(m=m, v=v)) - m / v) < 1e-12, '') if _ < 3 else None
    a, b, c, d = (pr_.randint(10, 70) for _i in range(4))
    if a * d == b * c:
        continue
    L = fam('f18', 2)['let']; tab = np.array([[a, b], [c, d]]); env = dict(a=a, b=b, c=c, d=d)
    ref = stats.chi2_contingency(tab, correction=False); refg = stats.chi2_contingency(tab, correction=False, lambda_='log-likelihood')[0]
    ok = abs(ev(L['key'], env) - ref[0]) < 1e-8 and abs(ev(L['g'], env) - refg) < 1e-8 and abs(ev(L['one'], env) - (a - ref[3][0][0]) ** 2 / ref[3][0][0]) < 1e-8
    ok = ok and abs(ev(L['nodiv'], env) - ((tab - ref[3]) ** 2).sum()) < 1e-8 and abs(ev(L['obs'], env) - ((tab - ref[3]) ** 2 / tab).sum()) < 1e-8
    if _ < 40:
        chk('f18 two-by-two formulas', ok, str(env))
    nn, l0, dv = pr_.randrange(20, 81, 5), pr_.choice([1, 2, 3, 4]), pr_.choice([x for x in range(-30, 31) if x])
    L = fam('f17', 3)['let']; env = dict(n=nn, lam0=l0, dv=dv)
    if _ < 40:
        chk('f17 poisson-ratio formulas', abs(ev(L['key'], env) - stat(nn * l0 + dv, nn, l0)) < 1e-8 and abs(ev(L['score'], env) - dv ** 2 / (nn * l0)) < 1e-12, str(env))
for sig, nn in ((1, 252), (2.5, 100)):
    L = fam('f15', 3)['let']; env = dict(sig=sig, n=nn)
    chk('f15 volatility-se formulas', abs(ev(L['key'], env) - sig / math.sqrt(2 * nn)) < 1e-12 and abs(ev(L['varse'], env) - math.sqrt(2 * sig ** 4 / nn)) < 1e-12)
for lam_, nn in ((2, 100), (0.5, 35)):
    chk('f15 poisson/exponential SE', abs(ev(fam('f15', 1)['let']['key'], dict(lam=lam_, n=nn)) - math.sqrt(lam_ / nn)) < 1e-12 and abs(ev(fam('f15', 2)['let']['key'], dict(lam=lam_, n=nn)) - lam_ / math.sqrt(nn)) < 1e-12)
chk('f15 bernoulli info', abs(ev(fam('f15', 0)['let']['key'], dict(p=0.7, n=100)) - 100 / 0.21) < 1e-9)
chk('f17 binomial ratio', abs(ev(fam('f17', 0)['let']['key'], dict(p1=0.6, k=15, n=20)) - lr(15)) < 1e-9)
chk('f17 wilks-df key is the number fixed', fam('f17', 2)['widget']['answer'] == '{r}' and fam('f17', 2)['let']['free'] == 'p - r')
chk('f18 independence df', ev(fam('f18', 3)['let']['key'], dict(r=3, c=5)) == 8 and ev(fam('f18', 0)['let']['key'], dict(rt=80, ct=70, tot=200)) == 28)
chk('f18 goodness-of-fit key', abs(ev(fam('f18', 1)['let']['key'], dict(ee=50, d1=12, d2=-5, d3=-2, ss=ev(fam('f18', 1)['let']['ss'], dict(d1=12, d2=-5, d3=-2)))) - 198 / 50) < 1e-9)
# slip collisions: two different named mistakes with one value (finding 8)
# Fix pass: every (m, v) draw the family's own `where` list admits (read from the JSON) is enumerated; the key and each
# slip, typed exactly or rounded to the places the prompt asks for, must fall inside no other value's tolerance window.
def f13_clashes(i, dp):
    F = fam('f13', i); out = []
    for m in range(2, 31):
        for v in range(2, 81):
            env = dict(m=m, v=v)
            if not all(ev(w, env) for w in F['where']):
                continue
            vals = [('key', ev(F['let']['key'], env), F['widget']['tol']['abs'])]
            vals += [(w['id'], ev(w['value'].strip('{}'), {**env, **{k: ev(x, env) for k, x in F['let'].items()}}), w['tol']['abs']) for w in F['wrong']]
            for (a, x, tx) in vals:
                for (b, y, _t) in vals:
                    if a != b and min(abs(y - x), abs(round(y, dp) - x)) <= tx + 1e-12:
                        out.append((m, v, b, a))
    return out
coll = f13_clashes(1, 2)
chk('f13 gamma-shape: the key and the two slips never share a grading window (finding 8)', not coll, f'clashes (m, v, typed, matched) = {coll[:6]}; the first line wins')
coll2 = f13_clashes(2, 3)
chk('f13 gamma-rate: the key and the two slips never share a grading window (finding 8)', not coll2, f'clashes (m, v, typed, matched) = {coll2[:6]}')

# ---------------------------------------------------------------- code widgets: solution, starter, mutants (the page's compare rules)
def close(x, y, tol):
    if isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and len(x) == len(y) and all(close(p, q, tol) for p, q in zip(x, y))
    if isinstance(y, bool) or isinstance(x, bool):
        return x == y
    try:
        return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=tol if tol else 1e-12)
    except Exception:
        return False


def first_fail(src, spec):
    """1-based number of the first hidden test the source fails; 0 if none; 'error' if it does not load."""
    env = {}
    try:
        exec(src, env)
    except Exception:
        return 'error'
    for i, t in enumerate(spec['tests'], 1):
        try:
            if t.get('setup'):
                exec(t['setup'], env)
            got = eval(t['call'], env)
            exp = eval(str(t['expect']), {}) if isinstance(t['expect'], str) else t['expect']
            ok = (got == exp) if t.get('compare') == 'equal' else close(got, exp, (t.get('tol') or {}).get('abs'))
        except Exception:
            ok = False
        if not ok:
            return i
    return 0


def code(f, path, mutants):
    spec = get(f, path)
    chk(f'{f} {path} solution passes', first_fail(spec['solution'], spec) == 0, str(first_fail(spec['solution'], spec)))
    chk(f'{f} {path} starter fails', first_fail(spec['starter'], spec) != 0)
    out = {}
    for name, (old, new) in mutants.items():
        chk(f'{f} {path} mutant {name} applies', old in spec['solution'])
        out[name] = first_fail(spec['solution'].replace(old, new), spec)
    return spec, out


spec, mu = code('l13', 'screens[8].widget', {'n-1': ('** 2 for x in xs) / n', '** 2 for x in xs) / (n - 1)'), 'swap': ('round(m * m / v, 4), round(m / v, 4)', 'round(m / v, 4), round(m * m / v, 4)')})
chk('l13 s8 generic line (divisor) is where the n-1 mutant fails first', mu['n-1'] == 1 and 'divisor' in get('l13', 'screens[8].feedback.generic'), str(mu))
env = {}; exec(spec['solution'], env)
says('l13', 'screens[8].explain.text', '3.75 and 0.75')
m4 = [2, 4, 6, 8]; chk('l13 s8 explain n-1 figures', abs(25 / (20 / 3) - 3.75) < 1e-9 and abs(5 / (20 / 3) - 0.75) < 1e-9)
rr = random.Random(7); gx = [rr.gammavariate(3, 2) for _ in range(2000)]
chk('l13 s8 seeded estimates', env['mom_gamma'](gx) == (2.9035, 0.4911) and '2.9035' in get('l13', 'screens[8].explain.text'), str(env['mom_gamma'](gx)))
spec, mu = code('l15', 'screens[9].widget', {'sign': ('return -(loglik', 'return (loglik'), 'stdev': ('statistics.pstdev', 'statistics.stdev'), 'no-n': ('return n / (p * (1 - p))', 'return 1 / (p * (1 - p))')})
chk('l15 s9 generic line names the sign and the divisor: mutants fail tests 4 and 7', mu['sign'] == 4 and mu['stdev'] == 7, str(mu))
env = {}; exec(spec['solution'], env)
sd = env['mle_sd'](0.7, 100, 2000, 1)
says('l15', 'screens[9].explain.text', f'{sd:.4f}', f'{1/math.sqrt(100/0.21):.4f}')
chk('l15 s9 explain within 0.002', abs(sd - math.sqrt(0.0021)) < 0.002)
spec, mu = code('l17', 'screens[9].widget', {'log0': ('term = total * log(lam / lam0) if total > 0 else 0.0', 'term = total * log(lam / lam0)'), 'tail+1': ('range(k_min, n + 1)', 'range(k_min + 1, n + 1)')})
err17 = get('l17', 'screens[9].feedback.byKey.error')
chk('l17 s9 byKey.error names a log of 0, which fails test 8 and never gives key error (finding 2)', not ('log of 0' in err17 and mu['log0'] == 8), f'the log-of-0 program first fails test {mu["log0"]}; the page gives key test-{mu["log0"]}, and byKey has no such line')
chk('l17 s9 tail mutant fails test 3', mu['tail+1'] == 3, str(mu))
t8 = get('l17', 'screens[9].feedback.byKey.test-8'); env = {}; exec(spec['solution'], env)
chk('l17 s9 byKey.test-8 names the log of 0, and the recorded mutant (no guard) first fails test 8 (fix pass)', mu['log0'] == 8 and 'log of 0' in t8 and [m['test'] for m in spec['mutants']] == [8] and first_fail(spec['mutants'][0]['source'], spec) == 8, str(mu))
chk('l17 s9 byKey.test-8: with every count 0 the statistic is 2 n lam0 = 8 (fix pass)', '2n\\lambda_0 = 8' in t8 and env['lrt_poisson']([0, 0, 0, 0], 1)[0] == 2 * 4 * 1 == 8)
spec, mu = code('l18', 'screens[9].widget', {'cells-1': ('df = (len(table) - 1) * (len(table[0]) - 1)', 'df = len(table) * len(table[0]) - 1')})
chk('l18 s9 generic line (df) is where the cells-1 mutant fails first', mu['cells-1'] == 5, str(mu))
env = {}; exec(spec['solution'], env)
chk('l18 s9 explain', abs(math.exp(-3.75 / 2) - env['chi2_test']([[45, 35], [60, 60], [15, 25]])[2]) < 1e-12)
spec, mu = code('hw', 'items[4].widget', {'empty': ('while len(obs) > 2 and exp_[-1] < 5', 'while exp_[-1] < 5'), 'no-front': ('while len(obs) > 2 and exp_[0] < 5', 'while False and exp_[0] < 5'), 'df-1': ('df = len(obs) - 2', 'df = len(obs) - 1')})
errh = get('hw', 'items[4].feedback.byKey.error')
chk('hw h-gof-code byKey.error names an emptied list, a run-time fault that gives test-N if it fails at all (finding 3)', 'empties the list' not in errh, f'dropping the guard first fails test {mu["empty"]} (0 = passes all four); an IndexError inside a test would give test-N, never error')
chk('hw h-gof-code mutants are caught', mu['no-front'] != 0 and mu['df-1'] == 1, str(mu))
env = {}; exec(spec['solution'], env)
gof = env['gof_poisson']
reps = 3000; rej = 0
for cnts_ in rng.poisson(1.8, (reps, 200)):
    rej += gof([int(q) for q in cnts_])[2] < 0.05
chk('hw h-gof-code MC size of the taught procedure (cells - 2) near 5%', abs(rej / reps - 0.05) < 0.015, f'{rej/reps:.4f}')
for f, path in (('l13', 'screens[8]'), ('l15', 'screens[9]'), ('l18', 'screens[9]')):
    line = get(f, path + '.feedback.byKey.error'); sp = get(f, path + '.widget')
    ff = first_fail(sp['starter'], sp)
    chk(f'{f} {path} byKey.error blames an unreplaced "...", which runs without error (finding 4)', not ('stopped with an error' in line and '`...`' in line and ff != 'error'), f'the starter, every ... unreplaced, loads and first fails test {ff}: key test-{ff}, not error')

# Fix pass: every byKey.error of the level is load-only, and a syntax slip in the model solution reaches it
for f, path in (('l13', 'screens[8]'), ('l15', 'screens[9]'), ('l17', 'screens[9]'), ('l18', 'screens[9]'), ('hw', 'items[4]')):
    line = get(f, path + '.feedback.byKey.error'); sp = get(f, path + '.widget')
    chk(f'{f} {path} byKey.error is load-only and a syntax slip gives key error (fix pass)', line.startswith('Your code did not load') and first_fail(sp['solution'].replace('):', ')', 1), sp) == 'error', line)
# Fix pass, finding 7: the volatility figures are read as relative standard errors, sigma / sqrt(2n) over sigma
for f, path, n_, fig in (('l15', 'screens[5].explain.text', 252, '4.45%'), ('l16', 'screens[9].explain.text', 200, '5%')):
    s = get(f, path)
    chk(f'{f} {path} reads {fig} as a standard error, not a bound (finding 7, fix pass)', 'standard error of $\\hat\\sigma$' in s and fig in s and 'within' not in s and 'known to' not in s and f'{100 / math.sqrt(2 * n_):.2f}'.rstrip('0').rstrip('.') + '%' == fig, s[-160:])

print(f'{total} checks, {len(fails)} failed')
sys.exit(1 if fails else 0)
