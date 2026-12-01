"""Concept checks for the nn-train audit (levels 1 to 4).

Run with the venv Python, one BLAS thread:
    OMP_NUM_THREADS=1 python docs/reports/nn-train-concepts.py
Exit 0 means every simulated or derived claim behaves as the content says.
A check that fails because the content is wrong stays failing (see the audit file).
"""
import math
import sys

import numpy as np

FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- level 1
# l1 s[1]: minibatch mean of B independent draws is unbiased with sd sigma / sqrt(B)
rng = np.random.default_rng(0)
rows = rng.standard_normal(400) * 0.04 - 0.002
for B in (8, 128):
    draws = rows[rng.integers(0, 400, (40000, B))].mean(axis=1)
    check(f"l1 sd of batch mean, B={B}", abs(draws.std() / (rows.std() / math.sqrt(B)) - 1) < 0.02,
          f"ratio {draws.std() / (rows.std() / math.sqrt(B)):.3f}")
    check(f"l1 batch mean unbiased, B={B}", abs(draws.mean() - rows.mean()) < 4 * rows.std() / math.sqrt(B * 40000))

# l1 s[4], l4 s[3]: the stationary excess loss of SGD on least squares grows in proportion to the step
g7 = np.random.default_rng(7)
Xr = g7.standard_normal((1000, 3))
yr = Xr @ np.array([1.5, -2.0, 0.5]) + 0.5 * g7.standard_normal(1000)
w_star = np.linalg.lstsq(Xr, yr, rcond=None)[0]


def ls_loss(w):
    return 0.5 * float(np.mean((Xr @ w - yr) ** 2))


L_star = ls_loss(w_star)


def ls_run(rate_fn, steps, seed, B=8, w0=None):
    r = np.random.default_rng(seed)
    w = np.zeros(3) if w0 is None else w0.copy()
    out = []
    for t in range(steps):
        idx = r.integers(0, 1000, B)
        w = w - rate_fn(t) * Xr[idx].T @ (Xr[idx] @ w - yr[idx]) / B
        out.append(ls_loss(w) - L_star)
    return np.array(out)


band = {}
for eta in (0.05, 0.1, 0.2):
    band[eta] = np.mean([ls_run(lambda t: eta, 300, s)[100:].mean() for s in range(200)])
check("l1 s[4] band roughly doubles when the step doubles (0.05 -> 0.1)", 1.6 < band[0.1] / band[0.05] < 2.6,
      f"{band[0.05]:.5f} {band[0.1]:.5f} {band[0.2]:.5f}")
check("l1 s[4] band roughly doubles when the step doubles (0.1 -> 0.2)", 1.6 < band[0.2] / band[0.1] < 2.8)

# l1 s[7]: which quantity does the linear scaling rule hold fixed?  Compare the band at (eta, B) and (4 eta, 4 B):
# equal bands support "band ~ eta sigma^2 / B" (linear rule); per-step weight noise eta sigma / sqrt(B) doubles instead.
b_small = np.mean([ls_run(lambda t: 0.02, 600, s, B=4)[300:].mean() for s in range(200)])
b_big = np.mean([ls_run(lambda t: 0.08, 600, s, B=16)[300:].mean() for s in range(200)])
b_sqrt = np.mean([ls_run(lambda t: 0.04, 600, s, B=16)[300:].mean() for s in range(200)])
check("l1 s[7] linear rule (eta x4, B x4) keeps the band; the per-step noise eta sigma/sqrt(B) does not stay fixed",
      0.75 < b_big / b_small < 1.5 and b_sqrt / b_small < 0.7,
      f"band(0.02,B4)={b_small:.5f} band(0.08,B16)={b_big:.5f} band(0.04,B16)={b_sqrt:.5f}")

# l4 s[0]: both decays end about ten times below the constant rate
T = 300
const = np.mean([ls_run(lambda t: 0.2, T, s)[-1] for s in range(400)])
step = np.mean([ls_run(lambda t: 0.2 if t < 180 else 0.02, T, s)[-1] for s in range(400)])
cosd = np.mean([ls_run(lambda t: 0.1 * (1 + math.cos(math.pi * t / T)), T, s)[-1] for s in range(400)])
check("l4 s[0] step and cosine decay end well below the constant rate", step < const / 4 and cosd < const / 4,
      f"const {const:.5f} step {step:.5f} cosine {cosd:.5f}")

# l2: heavy ball on f = 0.5 (x^2 + 10 y^2) from (10, 1)
H = np.array([1.0, 10.0])


def hb(s, beta, n, x0=(10.0, 1.0), Hd=H):
    x = np.array(x0, dtype=float)
    v = np.zeros_like(x)
    path = [x.copy()]
    for _ in range(n):
        v = beta * v - s * Hd * x
        x = x + v
        path.append(x.copy())
    return np.array(path)


grid = np.round(np.arange(0, 1.0, 0.01), 2)
dist = [np.linalg.norm(hb(2 / 11, b, 20)[-1]) for b in grid]
best = grid[int(np.argmin(dist))]
check("l2 s[0] best beta at s = 2/11 after 20 steps is near 0.40", abs(best - 0.40) <= 0.03, f"best {best} dist {min(dist):.5f}")
check("l2 s[0] plain descent distance 0.1816", abs(dist[0] - 0.1816) < 2e-4, f"{dist[0]:.4f}")
check("l2 s[5] beta 0.99: 7.62 after 20 steps, 4.72 after 100, and it does not diverge",
      abs(np.linalg.norm(hb(2 / 11, 0.99, 20)[-1]) - 7.62) < 0.01 and abs(np.linalg.norm(hb(2 / 11, 0.99, 100)[-1]) - 4.72) < 0.01
      and np.linalg.norm(hb(2 / 11, 0.99, 5000)[-1]) < 1e-6)
s_opt = 4 / (math.sqrt(10) + 1) ** 2
b_opt = ((math.sqrt(10) - 1) / (math.sqrt(10) + 1)) ** 2
p = hb(s_opt, b_opt, 400)
r = np.linalg.norm(p, axis=1)
check("l2 s[3] best heavy ball: asymptotic rate sqrt(beta)", abs((r[300] / r[250]) ** (1 / 50) - math.sqrt(b_opt)) < 0.01,
      f"measured {(r[300] / r[250]) ** (1 / 50):.4f} sqrt(beta) {math.sqrt(b_opt):.4f}")
check("l2 s[3] iterates lag rate^20 (about 2.3e-5 of the start against 2.0e-6)", abs(r[20] / r[0] - 2.3e-5) < 2e-6, f"{r[20] / r[0]:.2e}")
# any other (s, beta) pair on a coarse grid has a worse spectral radius
def radius(s, beta, lam):
    return max(abs(np.linalg.eigvals(np.array([[1 + beta - s * lam, -beta], [1, 0]]))))
worst = min(max(radius(s, b, 1.0), radius(s, b, 10.0)) for s in np.linspace(0.01, 0.4, 79) for b in np.linspace(0, 0.99, 100))
check("l2 s[3] no grid pair beats the rate sqrt(beta) = 0.519", worst > math.sqrt(b_opt) - 0.01, f"grid best {worst:.4f}")

# l2 s[8]: kappa = 19; the *rate* gives 15 steps; count what the iterates need (the item keys 15)
Hd = np.array([0.1, 1.9])
s19 = 4 / (math.sqrt(1.9) + math.sqrt(0.1)) ** 2
b19 = ((math.sqrt(19) - 1) / (math.sqrt(19) + 1)) ** 2
counts = []
rr = np.random.default_rng(3)
for _ in range(200):
    x0 = rr.standard_normal(2)
    nn = np.linalg.norm(hb(s19, b19, 200, x0=x0, Hd=Hd), axis=1)
    # first step after which the error stays below a thousandth of the start
    k = int(np.max(np.nonzero(nn > 1e-3 * nn[0])[0])) + 1
    counts.append(k)
gd_k = math.ceil(math.log(1000) / math.log(1 / 0.9))
print(f"INFO l2 s[8] heavy-ball iterates need {min(counts)} to {max(counts)} steps (median {int(np.median(counts))}); the rate alone says 15; plain descent {gd_k}")
check("l2 s[8] heavy ball still needs far fewer steps than plain descent's 66", max(counts) < 40 and gd_k == 66)
HB_STEPS_K19 = (min(counts), int(np.median(counts)), max(counts))

# l3 s[3]: uncorrected / corrected Adam step under a constant gradient
f = lambda t: (1 - 0.9 ** t) / math.sqrt(1 - 0.999 ** t)
check("l3 s[3] factors 3.16, 6.53, 3.24, 1.26; review 4.25; hw 5.80",
      all(abs(f(t) - v) < 0.006 for t, v in ((1, 3.162), (10, 6.53), (100, 3.24), (1000, 1.26), (2, 4.25), (5, 5.80))))
# l3 s[0]: Adam is invariant to the loss scale (eps aside)
def adam_path(scale, n=50):
    w = np.array([1.0, -2.0]); m = np.zeros(2); v = np.zeros(2)
    for t in range(1, n + 1):
        g = scale * 2 * H * w
        m = 0.9 * m + 0.1 * g; v = 0.999 * v + 0.001 * g * g
        w = w - 0.1 * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    return w
check("l3 s[0] Adam path unchanged when the loss is multiplied by 1,000", np.allclose(adam_path(1.0), adam_path(1000.0), atol=1e-6))

# ---------------------------------------------------------------- level 2
# l5 s[0]: ten sigmoid layers, width 100, weight sd 0.1, loss mean(h^2)
g1 = np.random.default_rng(1)
Ws = [g1.standard_normal((100, 100)) * 0.1 for _ in range(10)]
x10 = g1.standard_normal((64, 100))
hs = [x10]
for W in Ws:
    hs.append(1 / (1 + np.exp(-(hs[-1] @ W))))
delta = 2 * hs[-1] / hs[-1].size
norms = [0.0] * 10
for k in range(9, -1, -1):
    dz = delta * hs[k + 1] * (1 - hs[k + 1])
    norms[k] = float(np.linalg.norm(hs[k].T @ dz))
    delta = dz @ Ws[k].T
ratios = [norms[k + 1] / norms[k] for k in range(9)]
check("l5 s[0] layer 10 gradient 0.123, layer 1 4.4e-08", abs(norms[9] - 0.1232) < 5e-4 and abs(norms[0] - 4.38e-8) < 1e-9, f"{norms[9]:.4f} {norms[0]:.3e}")
check("l5 s[0] each layer back shrinks the gradient about 4 to 5 times, more at layer 1",
      all(3.5 < q < 5.6 for q in ratios[1:]) and ratios[0] > max(ratios[1:]), " ".join(f"{q:.2f}" for q in ratios))

# l6: variance through a layer
def sd_by_layer(depth, width, w_sd, act, seed):
    r = np.random.default_rng(seed)
    h = r.standard_normal((1000, width))
    out = []
    for _ in range(depth):
        z = h @ (r.standard_normal((width, width)) * w_sd)
        h = {"linear": z, "relu": np.maximum(z, 0), "tanh": np.tanh(z)}[act]
        out.append(float(h.std()))
    return out
lin = [sd_by_layer(10, 100, 0.1, "linear", s)[-1] for s in range(40)]
check("l6 s[0] linear layers at sd 1/sqrt(n) keep the sd near 1", 0.8 < np.mean(lin) < 1.2, f"mean {np.mean(lin):.3f}")
he = np.array([sd_by_layer(10, 100, math.sqrt(2 / 100), "relu", s)[-1] for s in range(200)])
lec = np.array([sd_by_layer(10, 100, 0.1, "relu", s)[-1] for s in range(200)])
print(f"INFO l6 s[3] ReLU, He sd: h.std() after layer 10 mean {he.mean():.3f} (sd over seeds {he.std():.3f}); "
      f"theory sqrt(1 - 1/pi) = {math.sqrt(1 - 1 / math.pi):.3f} when E[h^2] = 1; LeCun sd: {lec.mean():.4f}")
check("l6 s[3] He keeps ReLU activations of order 1 through ten layers while sd 0.1 fades", 0.6 < he.mean() < 1.3 and lec.mean() < 0.06)
z = np.random.default_rng(0).standard_normal(2_000_000)
check("l6 s[3] E[max(0,z)^2] = E[z^2] / 2 for symmetric z", abs(np.mean(np.maximum(z, 0) ** 2) / np.mean(z ** 2) - 0.5) < 0.003)

# l7 s[7], l8 s[3]: the collected backward formula against central differences
def norm_fwd(x, axis):
    mu = x.mean(axis=axis, keepdims=True); s = np.sqrt(x.var(axis=axis, keepdims=True) + 1e-5)
    return (x - mu) / s, s
r8 = np.random.default_rng(8)
x = r8.standard_normal((6, 4)); R = r8.standard_normal((6, 4))
for axis, name in ((0, "l7 batch norm"), (1, "l8 layer norm")):
    xh, s = norm_fwd(x, axis)
    n = x.shape[axis]
    ana = (n * R - R.sum(axis=axis, keepdims=True) - xh * (R * xh).sum(axis=axis, keepdims=True)) / (n * s)
    num = np.zeros_like(x)
    for i in np.ndindex(x.shape):
        e = np.zeros_like(x); e[i] = 1e-6
        num[i] = ((norm_fwd(x + e, axis)[0] * R).sum() - (norm_fwd(x - e, axis)[0] * R).sum()) / 2e-6
    check(f"{name} backward formula matches central differences", np.max(np.abs(ana - num)) < 1e-7)
check("l8 s[5] layer norm of X is batch norm of X^T, transposed", np.allclose(norm_fwd(x, 1)[0], norm_fwd(x.T, 0)[0].T))

# ---------------------------------------------------------------- level 3
# l9 s[1], q[2]: SGD with decay is gradient descent on the ridge objective; for a linear model it converges to ridge
g = np.random.default_rng(5)
X = g.standard_normal((60, 3)); y = X @ np.array([1.0, -2.0, 0.5]) + 0.3 * g.standard_normal(60)
lam, eta = 0.3, 0.05
w = np.zeros(3)
for _ in range(5000):
    w = (1 - eta * lam) * w - eta * X.T @ (X @ w - y) / 60
ridge = np.linalg.solve(X.T @ X / 60 + lam * np.eye(3), X.T @ y / 60)
check("l9 decayed descent on a linear model converges to the ridge solution", np.allclose(w, ridge, atol=1e-10))

# l9 s[4]: with the penalty in the loss Adam's first step ignores it; AdamW keeps it; and the decay Adam gives a
# penalised weight falls as its data gradient grows
def adam1(wv, gv, lr=0.01):
    return wv - lr * gv / (abs(gv) + 1e-8)
check("l9 s[4] step 1: L2-in-loss 0.990, AdamW 0.989, SGD on the penalised loss 0.997",
      abs(adam1(1.0, 0.2 + 0.1) - 0.990) < 1e-6 and abs(adam1(1.0, 0.2) - 0.01 * 0.1 - 0.989) < 1e-6 and abs(1 - 0.01 * 0.3 - 0.997) < 1e-12)
def shrink_l2_adam(gscale, steps=4000, lam=0.1, lr=0.001, seed=0):
    r = np.random.default_rng(seed); wv = 1.0; m = v = 0.0
    for t in range(1, steps + 1):
        gg = gscale * r.standard_normal() + lam * wv      # zero-mean data gradient of size gscale, plus the penalty
        m = 0.9 * m + 0.1 * gg; v = 0.999 * v + 0.001 * gg * gg
        wv -= lr * (m / (1 - 0.9 ** t)) / (math.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    return wv
small = np.mean([shrink_l2_adam(0.1, seed=s) for s in range(20)])
large = np.mean([shrink_l2_adam(10.0, seed=s) for s in range(20)])
check("l9 s[4] Adam with the penalty in the loss decays large-gradient weights less", (1 - large) < 0.3 * (1 - small),
      f"left after 4,000 steps: small-gradient weight {small:.3f}, large-gradient weight {large:.3f}")

# l9 q[1]: a constant c scores Var(y) + (c - mean(y))^2 on validation data, so the excess is the SQUARED gap of the means
yv = np.random.default_rng(2).standard_normal(200) * 0.72 + 0.1
c = 0.33
check("l9 q[1] MSE of a constant = variance + squared gap between the means", abs(np.mean((yv - c) ** 2) - (yv.var() + (c - yv.mean()) ** 2)) < 1e-12)
gap = math.sqrt(0.5702 - 0.5183)
print(f"INFO l9 q[1] 0.5702 - 0.5183 = 0.0519 is a squared gap; the gap between the two means is {gap:.3f}")

# l10 s[1], s[4]: descent from zero for t steps against ridge at 1/(eta t)
g21 = np.random.default_rng(21)
Xp = g21.standard_normal((50, 2)) @ np.array([[1.0, 0.0], [0.8, 0.6]])
yp = Xp @ np.array([1.0, -0.5]) + 0.3 * g21.standard_normal(50)
def gd_w(t, eta=0.1):
    wv = np.zeros(2)
    for _ in range(t):
        wv = wv - eta * Xp.T @ (Xp @ wv - yp) / 50
    return wv
def ridge_w(lam_):
    return np.linalg.solve(Xp.T @ Xp / 50 + lam_ * np.eye(2), Xp.T @ yp / 50)
w40, r40 = gd_w(40), ridge_w(0.25)
check("l10 s[4] step 40: descent (0.888, -0.083), ridge at 0.25 (0.754, -0.061)",
      np.allclose(w40, [0.888, -0.083], atol=6e-4) and np.allclose(r40, [0.754, -0.061], atol=6e-4), f"{w40} {r40}")
ols = np.linalg.lstsq(Xp, yp, rcond=None)[0]
rel = [np.linalg.norm(gd_w(t) - ridge_w(1 / (0.1 * t))) / np.linalg.norm(ols) for t in (5, 10, 20, 40, 80, 160, 320)]
check("l10 s[1] the two paths stay close (within a quarter of the least-squares fit's length) and both end at it",
      max(rel) < 0.25 and np.allclose(gd_w(20000), ols, atol=1e-6) and np.allclose(ridge_w(1e-9), ols, atol=1e-6),
      "relative gaps " + " ".join(f"{q:.2f}" for q in rel))

# l11: inverted dropout keeps the mean; p = 1 in the lesson's own mask expression gives nan, not zeros
r = np.random.default_rng(0)
xx = np.full(400000, 3.0)
out = xx * (r.random(xx.shape) >= 0.4) / 0.6
check("l11 s[3] inverted dropout keeps the expected output (3 at p = 0.4)", abs(out.mean() - 3.0) < 0.02)
with np.errstate(all="ignore"):
    m1 = (r.random(5) >= 1.0) / (1 - 1.0)
print(f"INFO l11 q[2] the lesson's mask at p = 1: {m1} (0/0 is nan in NumPy, not 0)")
check("l11 q[2] at p = 1 the lesson's mask expression gives nan, so 'passes nothing' is not what the code does", bool(np.isnan(m1).all()))

# l12: double descent with minimum-norm least squares on random ReLU features
def dd_curve(ps, n, noise, seed, lam_=0.0):
    gg = np.random.default_rng(seed)
    beta = gg.standard_normal(10); beta /= np.linalg.norm(beta)
    Xa = gg.standard_normal((n, 10)); ya = Xa @ beta + noise * gg.standard_normal(n)
    Xs = gg.standard_normal((2000, 10)); ys = Xs @ beta
    res = []
    for p_ in ps:
        Wf = np.random.default_rng(seed + 1000).standard_normal((10, p_)) / math.sqrt(10)
        Fa, Fs = np.maximum(Xa @ Wf, 0), np.maximum(Xs @ Wf, 0)
        wv = np.linalg.solve(Fa.T @ Fa + lam_ * np.eye(p_), Fa.T @ ya) if lam_ else np.linalg.pinv(Fa) @ ya
        res.append(float(np.mean((Fs @ wv - ys) ** 2)))
    return res
s0 = dd_curve([10, 40, 200], 40, 0.5, 0)
check("l12 s[0] seed 0: 0.874, 10.99, 0.388", np.allclose(s0, [0.874, 10.99, 0.388], atol=6e-3), str(np.round(s0, 3)))
check("l12 s[2] ridge 0.1 at p = 40 gives 0.913", abs(dd_curve([40], 40, 0.5, 0, lam_=0.1)[0] - 0.913) < 2e-3)
PS = list(range(20, 61, 2))
peaks = {}
for noise in (0.1, 0.5, 2.0):
    med = np.median([dd_curve(PS, 40, noise, s) for s in range(60)], axis=0)
    peaks[noise] = (PS[int(np.argmax(med))], float(med.max()))
print("INFO l12 peak of the median curve over 60 seeds, by noise sd:", peaks)
check("l12 the peak stays at p = n = 40 for every noise level; the noise changes its height, not its place",
      all(v[0] == 40 for v in peaks.values()) and peaks[2.0][1] > 3 * peaks[0.1][1])
loc = [PS[int(np.argmax(dd_curve(PS, 40, 0.5, s)))] for s in range(60)]
print(f"INFO l12 worst grid point on single seeds (noise 0.5): min {min(loc)}, max {max(loc)}, share at 38 to 42: {np.mean([38 <= q <= 42 for q in loc]):.2f}")
rid = np.median([dd_curve(PS, 40, 0.5, s, lam_=0.1) for s in range(60)], axis=0)
check("l12 s[2] ridge 0.1 removes the peak (median curve stays below 1.5 at every p)", rid.max() < 1.5, f"max {rid.max():.3f}")
# gradient descent from zero on an underdetermined problem converges to the pseudoinverse solution
g41 = np.random.default_rng(41)
Fw = g41.standard_normal((6, 9)); yw = g41.standard_normal(6)
wv = np.zeros(9)
for _ in range(20000):
    wv = wv - 0.02 * Fw.T @ (Fw @ wv - yw)
check("l12 s[5] descent from zero converges to F^+ y", np.allclose(wv, np.linalg.pinv(Fw) @ yw, atol=1e-8))
wv = np.ones(9)
for _ in range(20000):
    wv = wv - 0.02 * Fw.T @ (Fw @ wv - yw)
check("l12 s[5] from a nonzero start it fits exactly but is not the minimum-norm fit",
      np.allclose(Fw @ wv, yw, atol=1e-8) and np.linalg.norm(wv) > np.linalg.norm(np.linalg.pinv(Fw) @ yw) + 0.1)
conds = [np.median([np.linalg.cond(np.random.default_rng(s).standard_normal((40, p_))) for s in range(200)]) for p_ in (10, 30, 40, 50, 200)]
check("l12 s[3] a square random matrix is far worse conditioned than a rectangular one", conds[2] > 5 * max(conds[1], conds[3]),
      " ".join(f"{q:.0f}" for q in conds))

# ---------------------------------------------------------------- level 4
import json
import os
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = json.load(open(os.path.join(HERE, "..", "..", "app", "content", "data", "ai", "nn-train-seeds.json")))["runs"]


def vals(config, split=0):
    rs = sorted((q for q in RUNS if q["config"] == config and q["split_seed"] == split), key=lambda q: q["seed"])
    return np.array([q["val"] for q in rs])


A, B, BR = vals("A"), vals("B"), vals("B-reshuffled")
check("l13 ten seeds of A: mean 0.108, sd 0.046, range 0.065 to 0.199", abs(A.mean() - 0.1085) < 5e-4 and abs(A.std(ddof=1) - 0.0457) < 5e-4
      and abs(A.min() - 0.0648) < 5e-4 and abs(A.max() - 0.1992) < 5e-4)
check("l13 s[2] seeds 0 to 4: mean 0.0992, sd 0.0373 (n - 1)", abs(A[:5].mean() - 0.0992) < 2e-4 and abs(A[:5].std(ddof=1) - 0.0373) < 2e-4)
splits = np.array([q["val"] for q in sorted((q for q in RUNS if q["config"] == "A" and q["seed"] == 0), key=lambda q: q["split_seed"])])
check("l13 s[4] sd across ten split seeds 0.029", len(splits) == 10 and abs(splits.std(ddof=1) - 0.029) < 1e-3, f"{splits.std(ddof=1):.4f}")
nar = vals("narrow")
check("l13 s[6] narrow net: mean of ten 0.176, of the eight that learn 0.114", abs(nar.mean() - 0.176) < 1e-3 and abs(np.delete(nar, [4, 9]).mean() - 0.114) < 1e-3)

d = B - A
t_p = stats.ttest_rel(B, A)
check("l16 s[2] paired t = -3.63, p = 0.0055, B lower on 10 of 10", abs(t_p.statistic + 3.63) < 0.006 and abs(t_p.pvalue - 0.0055) < 2e-4 and int((d < 0).sum()) == 10)
half = stats.t.ppf(0.975, 9) * d.std(ddof=1) / math.sqrt(10)
check("l16 s[5] 95% interval -0.0334 to -0.0078", abs(d.mean() - half + 0.0334) < 1e-4 and abs(d.mean() + half + 0.0078) < 1e-4)
w = stats.ttest_ind(B, A, equal_var=False)
check("l16 s[4] Welch on the same runs: t = -1.03, p = 0.32", abs(w.statistic + 1.03) < 0.006 and abs(w.pvalue - 0.32) < 0.006)
d5 = np.array([-0.016, -0.016, -0.011, -0.023, -0.063])   # the screen's differences, to 3 places
check("l16 s[3] the screen's five differences are B - A for seeds 0 to 4, rounded", np.allclose(d5, np.round(d[:5], 3)))
t5 = stats.ttest_1samp(d5, 0)
check("l16 s[3] five pairs: mean -0.0258, sd 0.0212, t = -2.72, p = 0.053",
      abs(d5.mean() + 0.0258) < 1e-4 and abs(d5.std(ddof=1) - 0.0212) < 1e-4 and abs(t5.statistic + 2.72) < 0.006 and abs(t5.pvalue - 0.053) < 1e-3)
tr = stats.ttest_rel(BR, A)
check("l16 s[8] batches not fixed: correlation 0.92 to 0.65, t = -2.22, p = 0.053",
      abs(np.corrcoef(A, B)[0, 1] - 0.92) < 0.006 and abs(np.corrcoef(A, BR)[0, 1] - 0.65) < 0.006 and abs(tr.statistic + 2.22) < 0.006 and abs(tr.pvalue - 0.053) < 2e-3)

# l14: removal effects, paired by seed
full = vals("adam+ln+do")
eff = {k: vals(c) - full for k, c in (("adam", "sgd+ln+do"), ("ln", "adam+do"), ("do", "adam+ln"))}
check("l14 removal effects 0.058 (sd 0.066), 0.111 (sd 0.047), -0.024",
      abs(eff["adam"].mean() - 0.0577) < 5e-4 and abs(eff["adam"].std(ddof=1) - 0.066) < 1e-3 and abs(eff["ln"].mean() - 0.1112) < 5e-4
      and abs(eff["ln"].std(ddof=1) - 0.047) < 1e-3 and abs(eff["do"].mean() + 0.0236) < 5e-4)
check("l14 s[3] dropout's effect is 'small but steady': its sd is below its size", eff["do"].std(ddof=1) < abs(eff["do"].mean()),
      f"mean {eff['do'].mean():.4f} sd {eff['do'].std(ddof=1):.4f}")
m = {c: vals(c).mean() for c in ("sgd", "adam", "sgd+ln", "adam+ln")}
check("l14 s[4] Adam's gain 0.121 without layer norm, 0.064 with it; interaction 0.057",
      abs(m["sgd"] - m["adam"] - 0.121) < 1e-3 and abs(m["sgd+ln"] - m["adam+ln"] - 0.064) < 1e-3
      and abs((m["adam+ln"] - m["sgd+ln"]) - (m["adam"] - m["sgd"]) - 0.057) < 1.5e-3)
check("l14 s[6] on seed 6 alone removing Adam (0.237) outranks removing layer norm (0.118)",
      abs(eff["adam"][6] - 0.237) < 1e-3 and abs(eff["ln"][6] - 0.118) < 1e-3)

# l16 s[0], s[4], s[7]: on runs that share seed noise the paired test has the right size and far more power than Welch
r = np.random.default_rng(16)
N, n = 20000, 10
seed_noise = 0.045 * r.standard_normal((N, n))
a = 0.108 + seed_noise + 0.0127 * r.standard_normal((N, n))
for delta, name in ((0.0, "null"), (-0.02, "effect")):
    b = 0.108 + delta + seed_noise + 0.0127 * r.standard_normal((N, n))
    dd = b - a
    tp = dd.mean(1) / (dd.std(1, ddof=1) / math.sqrt(n))
    rej_p = np.mean(np.abs(tp) > stats.t.ppf(0.975, n - 1))
    rej_w = np.mean(stats.ttest_ind(b, a, axis=1, equal_var=False).pvalue < 0.05)
    if name == "null":
        check("l16 paired test rejects a true null about 5% of the time", abs(rej_p - 0.05) < 0.006, f"{rej_p:.3f}")
        check("l16 Welch on paired runs is not 'more cautious but fair': it almost never rejects", rej_w < 0.005, f"{rej_w:.4f}")
    else:
        check("l16 paired test has far more power than Welch on runs that share seeds", rej_p > 0.8 and rej_w < 0.2, f"paired {rej_p:.2f} Welch {rej_w:.2f}")
        cover = np.mean(np.abs(dd.mean(1) - delta) < stats.t.ppf(0.975, n - 1) * dd.std(1, ddof=1) / math.sqrt(n))
        check("l16 s[5] the 95% interval for the mean difference covers it about 95% of the time", abs(cover - 0.95) < 0.006, f"{cover:.3f}")

# l16 s[6]: twenty tests at 5%; independent: 64%; against one shared baseline: a little lower
check("l16 s[6] 1 - 0.95^20 = 0.642, 1 - 0.95^10 = 0.401", abs(1 - 0.95 ** 20 - 0.642) < 5e-4 and abs(1 - 0.95 ** 10 - 0.401) < 5e-4)
N = 20000
base = r.standard_normal((N, 1, n))
others = r.standard_normal((N, 20, n))
dd = others - base
tt = dd.mean(2) / (dd.std(2, ddof=1) / math.sqrt(n))
fw = np.mean((np.abs(tt) > stats.t.ppf(0.975, n - 1)).any(axis=1))
check("l16 s[6] with one shared baseline the chance of any false win is below the independent 64%", fw < 0.63, f"{fw:.3f}")
print(f"INFO l16 s[6] 'a little lower': with equal run noise the tests correlate at 0.5 and the chance is about {fw:.2f}, not about 0.6")
bonf = np.mean((np.abs(tt) > stats.t.ppf(1 - 0.05 / 40, n - 1)).any(axis=1))
check("hw4 i[5] Bonferroni keeps the chance of any false win at or under 5% under dependence", bonf <= 0.052, f"{bonf:.3f}")

# l16 s[10], hw4 i[4]: the normal approximation for the number of pairs, and what the t test needs
def n_normal(sd, delta, alpha=0.05, power=0.8):
    return math.ceil(((stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power)) * sd / delta) ** 2)
def n_t(sd, delta, alpha=0.05, power=0.8):
    k = 2
    while True:
        nc = delta / sd * math.sqrt(k)
        crit = stats.t.ppf(1 - alpha / 2, k - 1)
        if 1 - stats.nct.cdf(crit, k - 1, nc) + stats.nct.cdf(-crit, k - 1, nc) >= power:
            return k
        k += 1
check("l16 s[10] normal approximation asks for 7 and 24 seeds; the t test needs 9 and 26",
      (n_normal(0.0180, 0.02), n_normal(0.0346, 0.02), n_t(0.0180, 0.02), n_t(0.0346, 0.02)) == (7, 24, 9, 26),
      str((n_normal(0.0180, 0.02), n_normal(0.0346, 0.02), n_t(0.0180, 0.02), n_t(0.0346, 0.02))))
check("hw4 i[4] 18 seeds by the normal approximation; the t test asks for one or two more", n_normal(0.015, 0.01) == 18 and n_t(0.015, 0.01) in (19, 20),
      str(n_t(0.015, 0.01)))

# l13 s[5]: the best of ten seeds sits well below a typical run
sim = 0.108 + 0.046 * r.standard_normal((20000, 10))
check("l13 s[5] the minimum of ten draws is about 1.5 sd below the mean", abs((0.108 - sim.min(1).mean()) / 0.046 - 1.54) < 0.05)

# ---------------------------------------------------------------- the four findings, as the fix pass corrected them (these were FINDING checks)
r2_ = (math.sqrt(19) - 1) / (math.sqrt(19) + 1)
check("FIXED l2 s[8]: at exactly the rate 0.6268 a thousandfold cut takes 15 steps; the real iterates need about 22 (20 to 23), a third of 66",
      math.ceil(math.log(1000) / math.log(1 / r2_)) == 15 and HB_STEPS_K19[1] == 22 and 20 <= HB_STEPS_K19[0] and HB_STEPS_K19[2] <= 23 and HB_STEPS_K19[1] / gd_k == 1 / 3,
      f"iterates need {HB_STEPS_K19[0]} to {HB_STEPS_K19[2]} steps, median {HB_STEPS_K19[1]}")
check("FIXED l9 q[1]: constant's error = variance 0.5183 plus the squared gap of the means 0.0519 = 0.5702 (gap 0.228)",
      abs(0.5183 + 0.0519 - 0.5702) < 1e-9 and abs(gap - 0.228) < 5e-4 and abs(round(gap ** 2, 4) - 0.0519) < 1e-9,
      f"gap {gap:.4f}, squared {gap ** 2:.4f}")
check("FIXED l11 q[2]: at p = 1 the lesson's mask is 0/0, which NumPy returns as nan, so no signal passes",
      bool(np.isnan(m1).all()) and bool(np.isnan(np.ones(5) * m1).all()), f"mask {m1[:2]}")
check("FIXED l12: the double-descent peak stays at p = n = 40 and grows with the noise (minimum-norm least squares)",
      all(v[0] == 40 for v in peaks.values()) and peaks[0.1][1] < peaks[0.5][1] < peaks[2.0][1],
      "peak at p = " + ", ".join(f"{v[0]} (height {v[1]:.1f})" for v in peaks.values()) + " for noise sd 0.1, 0.5, 2.0")
check("FIXED l16 s[6]: against one shared baseline the chance of any false win is about 45%", abs(fw - 0.45) < 0.01, f"{fw:.3f}")

print()
print(f"{len(FAILS)} failing check(s)")
for f_ in FAILS:
    print("  " + f_)
sys.exit(1 if FAILS else 0)
