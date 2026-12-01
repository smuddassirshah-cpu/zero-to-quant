#!/usr/bin/env python3
"""Concept checks for ml-int levels 1 to 3, round 2 blind audit (session AO).

Run from the repo root with the venv Python and one BLAS thread:
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 <venv>/bin/python docs/reports/ml-int-concepts-r2.py
Each check names its ledger row (docs/reports/audit-ml-int-1-3-r2-ledger.md, `sim S<n>`).
Exit 0 means every simulated claim behaves as the content says. A check whose message
starts EXPECTED_FAIL fails because the content is wrong as stated (a finding in
docs/reviews/audit-ml-int-1-3-r2.md). The fix pass turned the four EXPECTED_FAIL checks
(S4, S17, S30, S32) into checks of the corrected wording; the script exits 0.
Runtime: about two minutes (scikit-learn fits on eight seeds of world B).
"""
import csv, json, math, os, sys, warnings
import numpy as np
from scipy import stats

warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COURSE = os.path.join(ROOT, 'app', 'content', 'courses', 'ml-int')
FAILS, XFAILS = [], []


def check(cond, msg):
    cond = bool(cond)
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        (XFAILS if msg.startswith('EXPECTED_FAIL') else FAILS).append(msg)


def lesson(name):
    return json.load(open(os.path.join(COURSE, name + '.json')))


rng = np.random.default_rng(20261202)

# ---------------------------------------------------------------- L1: Adam (l2, problems-1)
def adam_run(grads, lr=0.001, b1=0.9, b2=0.999, eps=1e-8, m=0.0, v=0.0, t0=0):
    steps, t = [], t0
    for g in grads:
        t += 1
        m = b1 * m + (1 - b1) * g
        v = b2 * v + (1 - b2) * g * g
        steps.append(lr * (m / (1 - b1 ** t)) / (math.sqrt(v / (1 - b2 ** t)) + eps))
    return np.array(steps), m, v, t


g = rng.normal(size=200) + 0.3
s1, *_ = adam_run(g)
s100, *_ = adam_run(100 * g)
check(np.allclose(s1, s100, rtol=1e-5), 'S1 l2 s5: scaling every gradient by 100 leaves every Adam step unchanged (200 steps)')
s_const, *_ = adam_run([2.0] * 50, lr=0.003)
check(np.allclose(s_const, 0.003, rtol=1e-6), 'S2 homework-1 item 3: with a constant gradient every corrected step is the learning rate')
# l2 s8: warm state, t reset to 1 against the true t
warm, m, v, t = adam_run(rng.normal(size=5000) * 0.1 + 0.05)
true_next, *_ = adam_run([0.05], m=m, v=v, t0=t)
reset_next, *_ = adam_run([0.05], m=m, v=v, t0=0)
ratio = reset_next[0] / true_next[0]
check(0.25 < ratio < 0.34, f'S3 l2 s8: with warm m, v and t reset to 1 the step is about a third of its size or less (ratio {ratio:.3f})')
fresh_next, *_ = adam_run([0.05])
check(abs(fresh_next[0] - 0.001) < 1e-6 and abs(true_next[0]) < 0.001, 'S3 l2 s8: with fresh moments the first step is the full rate; the warm step was smaller')
# l2 s1: which curve is lower at t = 1
ser = {s['id']: s['values'][0] for s in lesson('l2-why-adam')['screens'][1]['canvas']['params']['series']}
hint = lesson('l2-why-adam')['screens'][1]['hints'][0]['text']
check('upper curve' in hint and 'lower curve' not in hint and ser['cv'] > ser['cm'],
      f"S4 l2 s1 hint (fix pass): 'Read the upper curve' points at the v factor, whose curve is the upper one ({ser['cv']:g} against {ser['cm']:g})")
check(ser['cv'] == 1000 and ser['cm'] == 10, 'S4 corrected: the v factor at t = 1 is 1000, on the upper curve; the lower curve reads 10')
# problems-1 item 2 part 4: gradient descent and Adam from zero on one equation
xv, yv = np.array([3.0, 4.0]), 10.0
b = np.zeros(2)
for _ in range(5000):
    b -= 0.01 * (xv @ b - yv) * xv
check(np.allclose(b, [1.2, 1.6], atol=1e-9), 'S5 problems-1 2.4: gradient descent from zero ends at the minimum-norm fit (1.2, 1.6)')
b, m, v = np.zeros(2), np.zeros(2), np.zeros(2)
first = None
for t in range(1, 20001):
    gr = (xv @ b - yv) * xv
    m = 0.9 * m + 0.1 * gr
    v = 0.999 * v + 0.001 * gr * gr
    b -= 0.01 * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    first = b.copy() if t == 1 else first
check(np.allclose(first, [0.01, 0.01], atol=1e-6) and abs(xv @ b - yv) < 1e-6 and np.linalg.norm(b) > 2.01,
      f'S5 problems-1 2.4: Adam from zero steps (0.01, 0.01), fits exactly, and is not the minimum-norm fit (norm {np.linalg.norm(b):.4f} > 2)')

# ---------------------------------------------------------------- L1: double descent (l3)
def make_data(seed, n=40, n_test=2000, d=10, noise=0.1, P=2000):
    r = np.random.default_rng(seed)
    w = r.normal(size=d) / math.sqrt(d)
    X = r.normal(size=(n, d))
    Xt = r.normal(size=(n_test, d))
    y = np.tanh(X @ w) + noise * r.normal(size=n)
    yt = np.tanh(Xt @ w)
    W = r.normal(size=(d, P)) / math.sqrt(d)
    return X, y, Xt, yt, W, w


def mn_err(seed, p, n=40):
    X, y, Xt, yt, W, _ = make_data(seed, n=n)
    F, Ft = np.maximum(X @ W[:, :p], 0), np.maximum(Xt @ W[:, :p], 0)
    return float(np.mean((Ft @ (np.linalg.pinv(F) @ y) - yt) ** 2))


grid = [20, 40, 50, 56, 60, 64, 70, 90, 200]
med60 = {p: float(np.median([mn_err(s, p, n=60) for s in range(20)])) for p in grid}
check(max(med60, key=med60.get) == 60 and med60[60] > 5 * med60[56], f'S6 l3 quiz 0: with 60 training points the peak moves to p = 60 (median {med60[60]:.2f})')
# bias-variance over training sets (X and label noise redrawn; target w, features W and test points fixed)
def bias_var(p, reps=300, seed=0):
    _, _, Xt, yt, W, w = make_data(seed)
    r = np.random.default_rng(500 + seed)
    Ft = np.maximum(Xt @ W[:, :p], 0)
    preds = []
    for _ in range(reps):
        X = r.normal(size=(40, 10))
        y = np.tanh(X @ w) + 0.1 * r.normal(size=40)
        preds.append(Ft @ (np.linalg.pinv(np.maximum(X @ W[:, :p], 0)) @ y))
    preds = np.array(preds)
    # the variance at each test point across training sets; its median over test points (heavy tails at p = n)
    return None, float(np.median(np.var(preds, axis=0)))


bv = {p: bias_var(p) for p in (10, 30, 40, 60, 400)}
check(bv[40][1] > 10 * bv[30][1] and bv[40][1] > 10 * bv[60][1] and bv[400][1] < bv[60][1],
      f'S7 l3 s5: over training sets the variance of the minimum-norm fit peaks at p = n and falls past it (10: {bv[10][1]:.3f}, 30: {bv[30][1]:.3f}, 40: {bv[40][1]:.2f}, 60: {bv[60][1]:.3f}, 400: {bv[400][1]:.3f})')
X, y, Xt, yt, W, _ = make_data(0)
F = np.maximum(X @ W[:, :400], 0)
bb = np.zeros(400)
Lc = np.linalg.norm(F, 2) ** 2
for _ in range(20000):
    bb -= (1 / Lc) * F.T @ (F @ bb - y)
check(np.linalg.norm(bb - np.linalg.pinv(F) @ y) < 1e-8, 'S8 l3 s3: gradient descent from zero on the overparameterised fit ends at the pseudo-inverse solution')

# ---------------------------------------------------------------- L1: quickfire (l4)
def preact_var(scale, layers=20, n=512):
    h = rng.standard_normal((200, n))
    out = []
    for _ in range(layers):
        z = h @ (rng.standard_normal((n, n)) * math.sqrt(scale / n))
        out.append(float(z.var()))
        h = np.maximum(z, 0)
    return out


he, lecun = preact_var(2), preact_var(1)
check(0.5 < he[-1] / he[0] < 2 and 0.45 < lecun[1] / lecun[0] < 0.55 and lecun[-1] < 1e-4 * lecun[0],
      f'S9 l4 s2: variance 2/fan-in keeps ReLU pre-activation variance steady over 20 layers; 1/fan-in halves it each layer ({he[0]:.2f} to {he[-1]:.2f}; {lecun[0]:.2f} to {lecun[-1]:.1e})')
xb = rng.normal(size=(1, 7))
bn = 1.3 * (xb - xb.mean(0)) / np.sqrt(xb.var(0) + 1e-5) + 0.4
check(np.allclose(bn, 0.4), 'S10 l4 s6: batch norm on a batch of one outputs beta for every input')
mask = rng.random((200000, 8)) > 0.2
check(abs((mask * 1.0 / 0.8).mean() - 1) < 0.005, 'S11 l4 s3: inverted dropout with p = 0.2 keeps the mean of a unit (factor 1.25)')
qk = (rng.standard_normal((20000, 64)) * rng.standard_normal((20000, 64))).sum(1)
check(abs(qk.std() - 8) < 0.2 and abs((qk / 8).std() - 1) < 0.03, f'S12 l4 s1: sd of q.k is root d = 8 for d = 64 (got {qk.std():.3f})')

# ---------------------------------------------------------------- L2: softmax, attention, k-means, backward
z = np.array([0.0, 800.0])
with np.errstate(all='ignore'):
    p = np.exp(z - z.max()) / np.exp(z - z.max()).sum()
    naive = -np.log(p[0])
    # torch.log backward: upstream gradient times 1/p; a wrong class with p = 0 has upstream 0
    back = np.float64(0.0) * (1.0 / p[0])
check(np.isinf(naive) and np.isnan(back) and (z.max() + math.log(np.exp(z - z.max()).sum()) - z[0]) == 800.0,
      'S13 l5 s5, s8: log of a stable softmax gives inf at a gap of 800, its backward pass 0 times inf = nan; log-sum-exp gives 800')
# l6 s5: zero after the softmax then renormalise equals mask-first, until the future score is large
row = np.array([0.3, -0.2, 0.9, 2.0])
keep = np.array([1, 1, 1, 0.0])
sm = lambda r: np.exp(r - r.max()) / np.exp(r - r.max()).sum()
post = sm(row) * keep
first = sm(np.where(keep > 0, row, -np.inf))
check(np.allclose(post / post.sum(), first), 'S14 l6 s5: zeroing after the softmax and renormalising equals masking first, in exact arithmetic')
row2 = np.array([0.3, -0.2, 0.9, 900.0])
with np.errstate(all='ignore'):
    post2 = sm(row2) * keep
    bad = post2 / post2.sum()
check(np.isnan(bad).all() and np.isfinite(sm(np.where(keep > 0, row2, -np.inf))).all(),
      'S14 l6 s5 (finding 6): with a future score of 900 the renormalised route is 0/0 = nan, while masking first stays finite; that, not saved exponentials, is why the mask goes first')
# k-means
def kmeans(P, C, max_iter=200):
    C = C.copy()
    labels, hist = None, []
    for _ in range(max_iter):
        d = ((P[:, None, :] - C[None, :, :]) ** 2).sum(2)
        new = d.argmin(1)
        hist.append(float(d[np.arange(len(P)), new].sum()))
        if labels is not None and (new == labels).all():
            break
        labels = new
        for j in range(len(C)):
            if (labels == j).any():
                C[j] = P[labels == j].mean(0)
    return C, labels, float(((P - C[labels]) ** 2).sum()), hist


def pp_start(P, k, r):
    C = [P[r.integers(len(P))]]
    for _ in range(k - 1):
        D = np.min(((P[:, None] - np.array(C)[None]) ** 2).sum(2), 1)
        C.append(P[r.choice(len(P), p=D / D.sum())])
    return np.array(C)


rises, res = 0, []
for s in range(300):
    r = np.random.default_rng(s)
    cen = r.normal(size=(5, 2)) * 6
    P = np.concatenate([c + r.normal(size=(30, 2)) for c in cen])
    _, _, i_fix, hist = kmeans(P, P[:5])
    rises += any(b > a + 1e-9 for a, b in zip(hist, hist[1:]))
    res.append((i_fix, kmeans(P, pp_start(P, 5, r))[2]))
res = np.array(res)
check(rises == 0, 'S15 l7 s4: inertia never rises from pass to pass (300 runs, empty clusters keep their centre)')
check(res[:, 1].mean() < 0.6 * res[:, 0].mean(), f'S16 l7 s6: k-means++ starts end lower on average than the first-k start (mean inertia {res[:, 1].mean():.0f} against {res[:, 0].mean():.0f})')
six = np.array([[0, 0], [0, 1], [1, 0], [5, 5], [5, 6], [6, 5]], float)
C1 = np.array([six[[0, 2]].mean(0), six[[1, 3, 4, 5]].mean(0)])
txt = lesson('l7-k-means-against-the-clock')['screens'][2]['explain']['text']
check('(16/4, 17/4) = (4, 4.25)' in txt and '(20/4' not in txt, 'S17 l7 s2 explain (fix pass): writes the centre as (16/4, 17/4) = (4, 4.25); the x-coordinates sum to 16')
check(np.allclose(C1[1], [4, 4.25]) and six[[1, 3, 4, 5], 0].sum() == 16, 'S17 corrected: cluster 1 moves to (16/4, 17/4) = (4, 4.25)')
a, bser = rng.normal(size=250), rng.normal(size=250)
a, bser = (a - a.mean()) / a.std(), (bser - bser.mean()) / bser.std()
check(abs(((a - bser) ** 2).sum() - 2 * 250 * (1 - np.corrcoef(a, bser)[0, 1])) < 1e-9, 'S18 l7 s7: squared distance of standardised series is 2T(1 - rho)')
# layer norm backward against central differences, and row sums
xl, gl, dl = rng.normal(size=(3, 5)), rng.normal(size=5), rng.normal(size=(3, 5))
eps = 1e-5


def ln_loss(x):
    xh = (x - x.mean(-1, keepdims=True)) / np.sqrt(x.var(-1, keepdims=True) + eps)
    return float((dl * (gl * xh)).sum())


rs = 1 / np.sqrt(xl.var(-1, keepdims=True) + eps)
xh = (xl - xl.mean(-1, keepdims=True)) * rs
dxh = dl * gl
dx = rs * (dxh - dxh.mean(-1, keepdims=True) - xh * (dxh * xh).mean(-1, keepdims=True))
num = np.zeros_like(xl)
for i in np.ndindex(xl.shape):
    P_, M_ = xl.copy(), xl.copy()
    P_[i] += 1e-6
    M_[i] -= 1e-6
    num[i] = (ln_loss(P_) - ln_loss(M_)) / 2e-6
check(np.abs(dx - num).max() < 1e-6 and np.abs(dx.sum(1)).max() < 1e-12, 'S19 l8 s6: the layer-norm dx formula matches central differences and each row sums to 0')
Xk, Wk, bk, Dk = np.array([[1.0, 2.0], [3.0, -1.0]]), np.array([[1.0, 0.0, -1.0], [2.0, 1.0, 0.0]]), np.array([0.0, 1.0, 0.0]), np.array([[1.0, 0.0, 2.0], [-1.0, 1.0, 0.0]])
fk = lambda X_: float((Dk * np.maximum(X_ @ Wk + bk, 0)).sum())
cds = []
for e in (1e-2, 1e-4, 1e-6):
    P_, M_ = Xk.copy(), Xk.copy()
    P_[1, 1] += e
    M_[1, 1] -= e
    cds.append((fk(P_) - fk(M_)) / (2 * e))
check(np.allclose(cds, -1.5, atol=1e-6), 'S20 l8 s4, quiz 1: at the kink the central difference is -1.5 for every step size')

# ---------------------------------------------------------------- L3: the case
rows = list(csv.DictReader(open(os.path.join(ROOT, 'app', 'content', 'data', 'ai', 'ml-int-case-daily-mse.csv'))))
col = lambda w, s, c: np.array([float(r[c]) for r in rows if r['world'] == w and int(r['seed']) == s])


def nw_t(d, L):
    n, e = len(d), d - d.mean()
    lr = e @ e / n + sum(2 * (1 - k / (L + 1)) * (e[k:] @ e[:-k]) / n for k in range(1, L + 1))
    return d.mean() / math.sqrt(lr / n)


dB1 = col('B', 1, 'mse_mlp') - col('B', 1, 'mse_boost')
tB1 = dB1.mean() / (dB1.std(ddof=1) / math.sqrt(len(dB1)))
check(round(tB1, 2) == -1.91 and round(nw_t(dB1, 5), 2) == -2.43, f'S21 l10 quiz 3: on world B seed 1 five Newey-West lags move t from -1.91 to {nw_t(dB1, 5):.2f}')
dA0 = col('A', 0, 'mse_mlp') - col('A', 0, 'mse_boost')
check(int((dA0 > 0).sum()) == 104, 'S22 l10 s1: boosting has the lower error on 104 of 150 days (world A, seed 0)')
# paired against two-sample, and pooled rows with a shared day shock
n_days, reps = 150, 4000
pw_pair = pw_two = 0
for _ in range(reps):
    common = rng.normal(size=n_days)
    ea, eb = common + 0.3 * rng.normal(size=n_days) + 0.08, common + 0.3 * rng.normal(size=n_days)
    d = ea - eb
    pw_pair += abs(d.mean() / (d.std(ddof=1) / math.sqrt(n_days))) > 1.976
    pw_two += abs(stats.ttest_ind(ea, eb).statistic) > 1.968
check(pw_pair / reps > 0.6 and pw_two / reps < 0.2, f'S23 l10 s0, s8: with shared daily shocks the paired test finds the gap far more often than a two-sample test (power {pw_pair / reps:.2f} against {pw_two / reps:.2f})')
fp_rows = fp_days = 0
for _ in range(2000):
    dd = 0.3 * rng.normal(size=(n_days, 1)) + rng.normal(size=(n_days, 100))      # row differences with a shared day shock, no true gap
    fp_rows += abs(dd.mean() / (dd.std(ddof=1) / math.sqrt(dd.size))) > 1.96
    dm = dd.mean(1)
    fp_days += abs(dm.mean() / (dm.std(ddof=1) / math.sqrt(n_days))) > 1.976
check(fp_rows / 2000 > 0.3 and fp_days / 2000 < 0.08, f'S24 l10 s5: pooling stock-day rows with a shared day shock rejects a true null {fp_rows / 2000:.2f} of the time; the day-level test {fp_days / 2000:.3f}')
n_eff = 15000 / (1 + 99 * 0.09 / 1.09)
check(150 < n_eff < 15000, f'S24 l10 s5 (finding 9): with within-day correlation {0.09 / 1.09:.3f} the 15,000 rows are worth about {n_eff:.0f} independent ones: between 150 and 15,000, not "about 150"')
# overlapping h-day labels: plain t rejects too often, Newey-West with h - 1 lags repairs most of it
h, fp_plain, fp_nw = 10, 0, 0
for _ in range(2000):
    e = rng.normal(size=250 + h - 1)
    d = np.convolve(e, np.ones(h), 'valid')                       # autocorrelation 1 - k/h
    fp_plain += abs(d.mean() / (d.std(ddof=1) / math.sqrt(len(d)))) > 1.97
    fp_nw += abs(nw_t(d, h - 1)) > 1.97
check(fp_plain / 2000 > 0.4 and fp_nw / 2000 < 0.2, f'S25 l10 quiz 3, problems-3 item 1: with 10-day overlap the plain t rejects a true null {fp_plain / 2000:.2f} of the time, Newey-West with 9 lags {fp_nw / 2000:.2f}')
rho = np.array([1 - k / 10 for k in range(1, 10)])
check(abs((1 + 2 * (rho * rho).sum()) - 6.7) < 1e-9 and abs((1 + 2 * rho.sum()) - 10) < 1e-9, 'S26 problems-3 1.3, 1.5: Bartlett factor 6.7 on the variance; the full long-run factor is h = 10, root 3.16')
# homework-3 item 2: optional stopping
zz = rng.standard_normal((200000, 8))
stop2 = np.zeros(len(zz), bool)
stopq = np.zeros(len(zz), bool)
for k in range(2, 9):
    t = np.abs(zz[:, :k].mean(1) / (zz[:, :k].std(1, ddof=1) / math.sqrt(k)))
    stop2 |= t >= 2
    stopq |= t >= stats.t.ppf(0.975, k - 1)
check(abs(stop2.mean() - 0.44) < 0.01 and abs(stopq.mean() - 0.18) < 0.01, f'S27 homework-3 item 2: with no gap the stop-at-2 rule decides in {stop2.mean():.3f} of runs of up to 8 seeds; with per-k quantiles {stopq.mean():.3f}')
# l12 s3: the planning rule k >= (2 s / g)^2
xx = 0.003 + 0.004 * rng.standard_normal((200000, 8))
tt = xx.mean(1) / (xx.std(1, ddof=1) / math.sqrt(8))
x14 = 0.003 + 0.004 * rng.standard_normal((200000, 16))
t16 = x14.mean(1) / (x14.std(1, ddof=1) / math.sqrt(16))
check(0.4 < (tt >= 2.365).mean() < 0.6 and (t16 >= stats.t.ppf(0.975, 15)).mean() > 0.78,
      f'S28 l12 s3 (finding 10): if the true gap is 0.003 with sd 0.004, eight seeds clear the 2.36 bar only {(tt >= 2.365).mean():.2f} of the time; about 16 seeds give 0.8')
# problems-3 item 2: steps keep 1 - 1/m^2 of a line's variance
u = rng.uniform(-1, 1, 2_000_000)
shares = {}
for mleaf in (2, 4, 10):
    edges = np.linspace(-1, 1, mleaf + 1)
    idx = np.clip(np.digitize(u, edges) - 1, 0, mleaf - 1)
    means = np.array([u[idx == j].mean() for j in range(mleaf)])
    shares[mleaf] = means[idx].var() / u.var()
check(all(abs(shares[m_] - (1 - 1 / m_ ** 2)) < 0.003 for m_ in shares), f'S29 problems-3 2.4: m equal leaves keep 1 - 1/m^2 of a slope ({shares[2]:.3f}, {shares[4]:.3f}, {shares[10]:.3f})')

# l11 s9 and l9 s6: what makes the trees catch up on world B (scikit-learn, eight panel seeds)
from sklearn.ensemble import HistGradientBoostingRegressor as HGB
from sklearn.linear_model import Ridge


def panel(world, seed, assets=100, days=500, p=8):
    r = np.random.default_rng(seed)
    X = r.standard_normal((days, assets, p))
    if world == 'A':
        sig = 0.6 * ((X[..., 0] > 0.8).astype(float) - (X[..., 1] < -0.8).astype(float)) * ((X[..., 0] > 0.8) | (X[..., 1] < -0.8))
        sig = sig + 0.4 * (X[..., 0] > 0.8) * (X[..., 1] > 0.5)
        noise = r.standard_t(3, (days, assets)) / np.sqrt(3)
    else:
        w = r.standard_normal(p)
        w /= np.linalg.norm(w)
        u_, v_ = X @ w, X @ np.roll(w, 3)
        sig = 0.5 * np.tanh(1.5 * u_) + 0.15 * u_ * v_
        noise = r.standard_normal((days, assets))
    return X, sig + 5.0 * noise * np.std(sig), sig


BASE = dict(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, random_state=0)
out = {k: [] for k in ('boost', 'deeper', 'rounds', 'randproj', 'residual', 'linfeat')}
n_iter_main = []
for seed in range(8):
    X, y, _ = panel('B', seed)
    Xtr, ytr, Xte, yte = X[:350].reshape(-1, 8), y[:350].ravel(), X[350:].reshape(-1, 8), y[350:].ravel()
    sst = ((yte - yte.mean()) ** 2).sum()
    r2 = lambda pr: float(1 - ((yte - pr) ** 2).sum() / sst)
    m0 = HGB(**BASE).fit(Xtr, ytr)
    n_iter_main.append(m0.n_iter_)
    out['boost'].append(r2(m0.predict(Xte)))
    out['deeper'].append(r2(HGB(max_iter=1000, learning_rate=0.05, max_leaf_nodes=63, early_stopping=True, random_state=0).fit(Xtr, ytr).predict(Xte)))
    out['rounds'].append(r2(HGB(max_iter=1000, learning_rate=0.05, max_leaf_nodes=15, early_stopping=True, random_state=0).fit(Xtr, ytr).predict(Xte)))
    R = np.random.default_rng(99 + seed).standard_normal((8, 3))
    out['randproj'].append(r2(HGB(**BASE).fit(np.c_[Xtr, Xtr @ R], ytr).predict(np.c_[Xte, Xte @ R])))
    rg = Ridge(alpha=1.0).fit(Xtr, ytr)
    out['residual'].append(r2(rg.predict(Xte) + HGB(**BASE).fit(Xtr, ytr - rg.predict(Xtr)).predict(Xte)))
    out['linfeat'].append(r2(HGB(**BASE).fit(np.c_[Xtr, rg.predict(Xtr)], ytr).predict(np.c_[Xte, rg.predict(Xte)])))
diff = {k: np.array(v) - np.array(out['boost']) for k, v in out.items()}
wins = {k: int((d > 0).sum()) for k, d in diff.items()}
print('     world B, 8 seeds, test R2 minus baseline boosting: ' + ', '.join(f'{k} {diff[k].mean():+.4f} ({wins[k]}/8)' for k in diff if k != 'boost'))
opts9 = {o['id']: o for o in lesson('l11-when-the-net-wins')['screens'][9]['widget']['options']}
check(not opts9['depth'].get('correct') and 'why' in opts9['depth'] and diff['deeper'].mean() < 0 and diff['rounds'].mean() <= 0,
      f"S30 l11 s9 (fix pass): 'depth' is a distractor, and deeper trees or more rounds with early stopping do not help on world B (deeper {diff['deeper'].mean():+.4f}, {wins['deeper']}/8 seeds; more rounds {diff['rounds'].mean():+.4f})")
check(diff['deeper'].mean() < 0 and wins['deeper'] <= 2 and abs(diff['rounds'].mean()) < 1e-9,
      'S30 corrected: 63 leaves lower the test R2 on most seeds, and extra rounds change nothing because early stopping already halts before round 200')
check(not opts9['rot'].get('correct') and opts9['rot'].get('why') and 'three random projections' in opts9['rot']['text'] and diff['randproj'].mean() < 0.3 * diff['linfeat'].mean(),
      f"S31 l11 s9 'rot' (fix-pass read): a distractor; three random projections gain {diff['randproj'].mean():+.4f} ({wins['randproj']}/8), under a third of the ridge feature's {diff['linfeat'].mean():+.4f}")
check(opts9['lin'].get('correct') and 'prediction to the trees as an extra feature' in opts9['lin']['text'] and 'base learner' not in opts9['lin']['text'] and not (diff['residual'].mean() > 0.0005 and wins['residual'] >= 6),
      f"S32 l11 s9 key 'lin' (fix pass): the key names the feature form; boosting the residuals of a ridge fit does not reliably beat plain boosting on world B ({diff['residual'].mean():+.4f}, {wins['residual']}/8)")
check(diff['linfeat'].mean() > 0.002 and wins['linfeat'] == 8, f"S32 corrected: the ridge prediction added as a feature does help ({diff['linfeat'].mean():+.4f}, {wins['linfeat']}/8)")
Xs, ys, _ = panel('B', 0, 20, 200)
small = HGB(**BASE).fit(Xs[:140].reshape(-1, 8), ys[:140].ravel())
check(small.n_iter_ == 200 and max(n_iter_main) < 150, f'S33 l9 s6: on 2,800 rows boosting runs all 200 rounds; on 35,000 its automatic early stopping halts at {min(n_iter_main)} to {max(n_iter_main)}')
XA = np.random.default_rng(0).standard_normal((200000, 2))
sigA = 0.6 * ((XA[:, 0] > 0.8).astype(float) - (XA[:, 1] < -0.8)) * ((XA[:, 0] > 0.8) | (XA[:, 1] < -0.8)) + 0.4 * (XA[:, 0] > 0.8) * (XA[:, 1] > 0.5)
check(len(np.unique(np.round(sigA, 6))) == 4, "S34 l11 s0 (finding 8): world A's signal takes four levels (-0.6, 0, 0.6, 1.0) from three thresholds (0.8 on feature 1; -0.8 and 0.5 on feature 2), not two")

# l12 summary note (fix-pass read, finding 4): at k = (2s/g)^2 the true-gap t statistic has ncp 2; the t bar is reached at most about half the time
pw = {}
for k in (4, 8, 16, 40):
    zk = (2 / math.sqrt(k)) + rng.standard_normal((100000, k))
    pw[k] = float((np.abs(zk.mean(1) / (zk.std(1, ddof=1) / math.sqrt(k))) >= stats.t.ppf(0.975, k - 1)).mean())
check(max(pw.values()) < 0.53 and 0.35 < pw[8] < 0.47, f"S35 l12 summary note: if the true gap is g-bar, k = (2s/g-bar)^2 seeds reach the t bar in {', '.join(f'{v:.2f} (k = {k})' for k, v in pw.items())} of runs")

print()
print(f'{len(XFAILS)} expected failures (findings), {len(FAILS)} unexpected failures')
sys.exit(1 if (FAILS or XFAILS) else 0)
