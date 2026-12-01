#!/usr/bin/env python3
"""ml-int L1 to L3, round 3 blind concept audit: simulations and derivations.

Run with the venv Python, one BLAS thread:
    OMP_NUM_THREADS=1 <venv>/bin/python docs/reports/ml-int-concepts-r3.py
Exit 0 means every simulated claim behaves as the content says. A check tagged
FINDING encodes what the content says or implies; it fails while the content is
wrong and names the finding in docs/reviews/audit-ml-int-1-3-r3.md. The fix pass
turned the three finding checks (l2.s8.reset-t, l11.s5.ridge-beats-boosting-is-typical,
l9.s5.tuning-chases-noise) into checks of the corrected wording; the script exits 0.
Fresh seeds start at 100, so none is a seed the lessons or the authors' scripts use.
ZQ_R3_SEEDS (default 10) sets the number of fresh world B panels; ZQ_R3_FAST=1 skips
the model fits (derivations and the small simulations only).
"""
import csv, json, math, os, sys, warnings
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy import stats
warnings.filterwarnings("ignore")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, "app", "content", "courses", "ml-int")
FAST = os.environ.get("ZQ_R3_FAST") == "1"
NB = int(os.environ.get("ZQ_R3_SEEDS", "10"))
fails, n_checks = [], 0


def check(cid, ok, detail="", finding=None):
    global n_checks
    n_checks += 1
    tag = "ok  " if ok else ("FAIL (finding %s)" % finding if finding else "FAIL")
    print(f"[{tag}] {cid}: {detail}")
    if not ok:
        fails.append((cid, finding))


def lesson(name):
    return json.load(open(os.path.join(C, name + ".json")))


def close(a, b, rel=0.0, ab=0.0):
    return abs(a - b) <= max(ab, rel * abs(b))


# ---------------------------------------------------------------- L1: l1 backprop
x = np.array([1.0, 2.0]); W1 = np.array([[1.0, -1.0], [0.5, 1.0]]); w2 = np.array([2.0, -1.0])
h = W1 @ x; a = np.maximum(h, 0); yh = w2 @ a
check("l1.forward", (h.tolist(), a.tolist(), yh) == ([-1.0, 2.5], [0.0, 2.5], -2.5) and 0.5 * (yh - 1) ** 2 == 6.125)
d = (yh - 1) * w2 * (h > 0)
check("l1.dW1", np.outer(d, x).tolist() == [[0, 0], [3.5, 7.0]] and ((yh - 1) * a).tolist() == [-0.0, -8.75])
sig = lambda z: 1 / (1 + math.exp(-z))
check("l1.logloss", close(sig(-2.5) - 1, -0.9241, ab=5e-5) and close(1 - math.tanh(-1) ** 2, 0.42, ab=5e-3))

# ---------------------------------------------------------------- L1: l2 Adam
def adam_steps(gs, lr=1.0, b1=0.9, b2=0.999, eps=0.0):
    m = v = 0.0; out = []
    for t, g in enumerate(gs, 1):
        m = b1 * m + (1 - b1) * g; v = b2 * v + (1 - b2) * g * g
        out.append(lr * (m / (1 - b1 ** t)) / (math.sqrt(v / (1 - b2 ** t)) + eps))
    return out
check("l2.first-step-sign", all(close(adam_steps([g])[0], 1.0, rel=1e-12) for g in (1e-4, 1.0, 100.0)))
check("l2.uncorrected", close(0.1 / math.sqrt(0.001), 3.1623, ab=5e-5))
check("l2.noisy", close(abs(adam_steps([1.0, -1.0])[1]), 0.0526, ab=5e-5))
check("l2.factors", close(1 / (1 - 0.9 ** 40), 1.0, ab=0.02) and close(1 / (1 - 0.999 ** 40), 25, ab=1) and close(1 / (1 - 0.999 ** 2), 500.25, ab=5e-3))
check("l2.eps-half", close(0.001 * 1e-8 / (1e-8 + 1e-8), 0.0005, rel=1e-12))
# s[8] option t1: "the steps shrink to a third of their size or less" after resetting t to 1 on warm m, v.
# ratio of the reset step to the true step at true step count T, constant gradient:
def reset_ratio(T, b1=0.9, b2=0.999):
    cm, cv = 1 / (1 - b1 ** T), 1 / (1 - b2 ** T)
    return (10 / math.sqrt(1000)) * math.sqrt(cv) / cm
rr = {T: reset_ratio(T) for T in (50, 500, 1000, 2300, 10000)}
# fix pass (finding 3): the content now states the condition, "past about 2,300 steps of training"; early in a run the reset enlarges the steps
l2s8 = lesson("l2-why-adam")["screens"][8]
t1why = next(o["why"] for o in l2s8["widget"]["options"] if o["id"] == "t1")
check("l2.s8.reset-t", all(r <= 1 / 3 for T, r in rr.items() if T > 2300) and all(r > 1 / 3 for T, r in rr.items() if T < 2300) and abs(rr[2300] - 1 / 3) < 1e-3 and rr[50] > 1
      and "2,300 steps" in t1why and "enlarge" in t1why and "2,300 steps" in l2s8["feedback"]["byKey"]["t1"],
      "reset/true step ratio by true t: " + ", ".join(f"{T}: {r:.2f}" for T, r in rr.items()) + "; content says a third or less past about 2,300 steps, larger early on")
# homework-1 h4, problems-1 p1
check("hw1.const-g", close(adam_steps([2.0, 2.0], lr=0.003)[1], 0.003, rel=1e-9))
s = adam_steps([3.056, -1.0], lr=0.01)
check("p1.adam-two-steps", close(0.5 - s[0], 0.49, ab=1e-9) and close(0.5 - s[0] - s[1], 0.4859, ab=5e-5), f"{0.5 - s[0] - s[1]:.5f}")
# problems-1 p3 part 4: Adam from zero on one equation does not reach the minimum-norm fit; gradient descent does
x1 = np.array([3.0, 4.0]); y1 = 10.0
bgd = np.zeros(2)
for _ in range(2000): bgd -= 0.01 * (x1 @ bgd - y1) * x1
bad = np.zeros(2); m = np.zeros(2); v = np.zeros(2)
for t in range(1, 20001):
    g = (x1 @ bad - y1) * x1; m = 0.9 * m + 0.1 * g; v = 0.999 * v + 0.001 * g * g
    bad -= 0.01 * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
check("p1.gd-min-norm", np.allclose(bgd, [1.2, 1.6], atol=1e-6), str(bgd.round(4)))
check("p1.adam-not-min-norm", abs(x1 @ bad - y1) < 1e-2 and np.linalg.norm(bad) > 2.01 and abs(bad[0] - bad[1]) < 1e-3, f"Adam ends at {bad.round(4)}, norm {np.linalg.norm(bad):.4f} > 2")

# ---------------------------------------------------------------- L1: l3 double descent
def make_data(seed, n=40, n_test=2000, d=10, noise=0.1, P=2000):
    rng = np.random.default_rng(seed)
    w = rng.normal(size=d) / math.sqrt(d)
    X = rng.normal(size=(n, d)); Xt = rng.normal(size=(n_test, d))
    y = np.tanh(X @ w) + noise * rng.normal(size=n); yt = np.tanh(Xt @ w)
    W = rng.normal(size=(d, P)) / math.sqrt(d)
    return X, y, Xt, yt, W

def dd(p, seed, lam=None, **kw):
    X, y, Xt, yt, W = make_data(seed, **kw)
    F = np.maximum(X @ W[:, :p], 0); Ft = np.maximum(Xt @ W[:, :p], 0)
    b = np.linalg.pinv(F) @ y if lam is None else F.T @ np.linalg.solve(F @ F.T + lam * np.eye(len(y)), y)
    return float(np.mean((Ft @ b - yt) ** 2)), float(np.linalg.norm(b))

def med(p, seeds=range(20), **kw):
    return np.median(np.array([dd(p, s, **kw) for s in seeds]), axis=0)

PS = [5, 10, 20, 30, 36, 40, 44, 60, 100, 400, 2000]
l3 = lesson("l3-double-descent")
shown = l3["screens"][2]["canvas"]["params"]["series"][0]["values"]
norms = l3["screens"][1]["canvas"]["params"]["series"][0]["values"]
got = [med(p) for p in PS]
check("l3.curve", all(close(g[0], s, rel=0.006) for g, s in zip(got, shown)), "medians of 20 seeds match the chart")
check("l3.norms", all(close(g[1], s, rel=0.006) for g, s in zip(got, norms)))
n2 = l3["screens"][4]["canvas"]["params"]["series"][1]["values"]
check("l3.noise02", all(close(med(p, noise=0.2)[0], s, rel=0.006) for p, s in zip(PS, n2)))
r01 = l3["screens"][10]["canvas"]["params"]["series"][1]["values"]
check("l3.ridge001", all(close(med(p, lam=0.01)[0], s, rel=0.006) for p, s in zip(PS[:-1], r01[:-1])))
check("l3.ridge0001-peak", close(med(40, lam=0.001)[0], 1.64, rel=0.01))
z = [med(p, noise=0.0)[0] for p in (40, 2000)]
check("l3.no-noise", close(z[0], 2.5, rel=0.02) and close(z[1], 0.0461, rel=0.01), f"peak {z[0]:.3f}, floor {z[1]:.4f}")
check("l3.noise-part-x4", close((med(2000, noise=0.2)[0] - z[1]) / (med(2000)[0] - z[1]), 4.0, rel=0.06))
fresh = {p: med(p, range(100, 300))[0] for p in PS}
left_min = min(fresh[p] for p in PS if p < 40)
check("l3.fresh.peak-at-n", max(fresh, key=fresh.get) == 40 and fresh[40] > 10 * left_min, f"fresh median peak {fresh[40]:.2f} at p = 40")
check("l3.fresh.second-descent", fresh[400] < 0.5 * left_min and fresh[2000] < 0.5 * left_min, f"{fresh[400]:.3f} against first minimum {left_min:.3f}")
check("l3.fresh.ridge-shrinks-peak", med(40, range(100, 200), lam=0.01)[0] < 0.2 * med(40, range(100, 200))[0])
f60 = {p: med(p, range(100, 200), n=60)[0] for p in (40, 50, 56, 60, 64, 70, 80, 120)}
check("l3.q1.n60", max(f60, key=f60.get) == 60, "with 60 training points the peak is at 60 features")

# ---------------------------------------------------------------- L1: l4 quickfire
rng = np.random.default_rng(7)
qk = (rng.standard_normal((200000, 64)) * rng.standard_normal((200000, 64))).sum(1)
check("l4.qk-sd", close(qk.std(), 8.0, rel=0.01) and close((qk / 8).std(), 1.0, rel=0.01), f"sd {qk.std():.3f}")
check("l4.numbers", close(math.log(65), 4.1744, ab=5e-5) and math.sqrt(2 / 512) == 0.0625 and close(9.7 / math.log(65), 2.32, ab=5e-3))
hh = np.maximum(rng.standard_normal(400000), 0)
check("l4.relu-halves-mean-square", close((hh ** 2).mean(), 0.5, rel=0.02))
bn = np.array([[0.3, -1.2, 5.0]]); bnc = bn - bn.mean(0)
check("l4.batch-of-one", np.all(bnc == 0))
# problems-1 p2
p_lo, p_sc = 1 / (1 + math.exp(6)), 1 / (1 + math.exp(1))
check("p1.attention-scale", close(p_lo, 0.002473, ab=5e-7) and close(p_sc, 0.2689, ab=5e-5) and close(p_sc * (1 - p_sc) / 6 / (p_lo * (1 - p_lo)), 13.3, ab=0.05))

# ---------------------------------------------------------------- L2: floats, softmax, attention, k-means, backward
with np.errstate(all="ignore"):
    zz = np.array([1000.0, 1001.0, 1002.0])
    check("l5.naive-nan", np.isnan(np.exp(zz) / np.exp(zz).sum()).all())
    sm = np.exp(zz - zz.max()); sm /= sm.sum()
    check("l5.shifted", np.allclose(sm, [0.0900, 0.2447, 0.6652], atol=5e-5) and close(1002 + math.log(np.exp(zz - 1002).sum()), 1002.4076, ab=5e-5))
    e = np.exp(np.array([0.0, 800.0]) - 800.0); p = e / e.sum()
    check("l5.log-of-softmax-inf", p[0] == 0.0 and np.isinf(-np.log(p[0])) and 800 + math.log(1 + math.exp(-800)) - 0 == 800.0)
    fm = np.array([-np.inf, -np.inf]); check("l5.full-mask-nan", np.isnan(fm - fm.max()).all())
    check("l5.float16", np.isinf(np.exp(np.float16(12))) and np.isfinite(np.exp(np.float16(11))) and close(math.log(65504), 11.09, ab=5e-3))
    check("l5.digits", int(1000 / math.log(10)) + 1 == 435, "e^1000 has 435 digits")
    d2 = np.array([(60 - 37 / 3) ** 2, 41.0 ** 2])
    check("p2.soft-kmeans-nan", np.isnan(np.exp(-d2) / np.exp(-d2).sum()).all() and close(-d2[0] + d2[1], -591.11, ab=5e-3))
S2 = np.array([[1, 0], [1, 2]]) / math.sqrt(2)
A_after = np.exp(S2) / np.exp(S2).sum(1, keepdims=True) * np.tril(np.ones((2, 2)))
check("l6.mask-after", close(A_after[0].sum(), 0.6698, ab=5e-5) and close(1 / (1 + math.exp(1 / math.sqrt(2))), 0.3302, ab=5e-5))

def kmeans(P, k, max_iter=100):
    P = np.asarray(P, float); Cn = P[:k].copy(); lab = None; passes = 0
    for _ in range(max_iter):
        new = ((P[:, None, :] - Cn[None]) ** 2).sum(2).argmin(1); passes += 1
        if lab is not None and (new == lab).all(): break
        lab = new
        for j in range(k):
            if (lab == j).any(): Cn[j] = P[lab == j].mean(0)
    return Cn, lab, float(((P - Cn[lab]) ** 2).sum()), passes
Cn, lab, inert, passes = kmeans([[0, 0], [0, 1], [1, 0], [5, 5], [5, 6], [6, 5]], 2)
check("l7.six-points", passes == 3 and close(inert, 8 / 3, rel=1e-12) and np.allclose(Cn, [[1 / 3, 1 / 3], [16 / 3, 16 / 3]]))
Cn, lab, inert, passes = kmeans([[0, 0], [0, 0], [5, 5]], 2)
check("l7.empty-cluster", Cn.tolist() == [[5, 5], [0, 0]])
Cn, lab, inert, passes = kmeans([[11], [12], [14], [17], [18], [22]], 2)
check("p2.one-d", passes == 4 and close(inert, 56 / 3, rel=1e-12))
rng = np.random.default_rng(3)
aa = rng.standard_normal((2, 250)); aa[1] = 0.6 * aa[0] + 0.8 * aa[1]
aa = (aa - aa.mean(1, keepdims=True)) / aa.std(1, keepdims=True); rho = (aa[0] * aa[1]).mean()
check("l7.distance-correlation", close(((aa[0] - aa[1]) ** 2).sum(), 2 * 250 * (1 - rho), rel=1e-12))
X = np.array([[1.0, 2.0], [3.0, -1.0]]); W = np.array([[1.0, 0.0, -1.0], [2.0, 1.0, 0.0]]); b = np.array([0.0, 1.0, 0.0])
D = np.array([[1.0, 0.0, 2.0], [-1.0, 1.0, 0.0]]); Z = X @ W + b
f = lambda Xv: float((D * np.maximum(Xv @ W + b, 0)).sum())
Xp, Xm = X.copy(), X.copy(); Xp[1, 1] += 1e-6; Xm[1, 1] -= 1e-6
dZ = D * (Z > 0)
check("l8.layer", Z.tolist() == [[5, 3, -1], [1, 0, -3]] and (dZ @ W.T).tolist() == [[1, 2], [-1, -2]] and (X.T @ dZ).tolist() == [[-2, 0, 0], [3, 0, 0]])
check("l8.kink", close((f(Xp) - f(Xm)) / 2e-6, -1.5, ab=1e-6))
# layer norm backward against central differences, and row sums
rng = np.random.default_rng(9); xl = rng.normal(size=(3, 5)); gl = rng.normal(size=5); dl = rng.normal(size=(3, 5)); eps = 1e-5
def ln_loss(xv):
    xh = (xv - xv.mean(-1, keepdims=True)) / np.sqrt(xv.var(-1, keepdims=True) + eps); return float((dl * (xh * gl)).sum())
rs = 1 / np.sqrt(xl.var(-1, keepdims=True) + eps); xh = (xl - xl.mean(-1, keepdims=True)) * rs; dxh = dl * gl
dx = rs * (dxh - dxh.mean(-1, keepdims=True) - xh * (dxh * xh).mean(-1, keepdims=True))
num = np.zeros_like(xl)
for i in np.ndindex(xl.shape):
    P_, M_ = xl.copy(), xl.copy(); P_[i] += 1e-6; M_[i] -= 1e-6; num[i] = (ln_loss(P_) - ln_loss(M_)) / 2e-6
check("l8.layernorm", np.abs(dx - num).max() < 1e-6 and np.abs(dx.sum(1)).max() < 1e-9 and np.abs((dxh * rs).sum(1)).max() > 1e-3)
check("l8.silu", close(sig(2) * (1 + 2 * (1 - sig(2))), 1.0908, ab=5e-5))
check("l8.one-sided-error", close((math.exp(5 * (1 + 1e-4)) - math.exp(5)) / 1e-4 / (5 * math.exp(5)) - 1, 2.5e-4, rel=0.01))

# ---------------------------------------------------------------- L3: tests on the case file
rows = list(csv.DictReader(open(os.path.join(ROOT, "app", "content", "data", "ai", "ml-int-case-daily-mse.csv"))))
def col(w, s, c): return np.array([float(r[c]) for r in rows if r["world"] == w and int(r["seed"]) == s])
def paired(w, s):
    dd_ = col(w, s, "mse_mlp") - col(w, s, "mse_boost"); return dd_, dd_.mean() / (dd_.std(ddof=1) / math.sqrt(len(dd_)))
def nw_t(dv, L):
    n = len(dv); e = dv - dv.mean(); v = e @ e / n
    for k in range(1, L + 1): v += 2 * (1 - k / (L + 1)) * (e[k:] @ e[:-k]) / n
    return dv.mean() / math.sqrt(v / n)
ts = {k: paired(*k)[1] for k in (("A", 0), ("A", 1), ("B", 0), ("B", 1))}
check("l10.t-values", [round(ts[k], 2) for k in ts] == [5.26, 5.53, -3.45, -1.91])
dA0 = paired("A", 0)[0]
check("l10.days-won", int((dA0 > 0).sum()) == 104 and close(dA0.mean(), 0.0414, ab=5e-5) and close(dA0.std(ddof=1), 0.0964, ab=5e-5))
q = stats.t.ppf(0.975, 149); se = dA0.std(ddof=1) / math.sqrt(150)
check("l10.interval", close(q, 1.976, ab=5e-4) and close(dA0.mean() - q * se, 0.0258, ab=5e-5) and close(dA0.mean() + q * se, 0.0569, ab=5e-5))
check("l10.q4.newey-west", close(nw_t(paired("B", 1)[0], 5), -2.43, ab=5e-3))
# problems-3 p1
wsum = sum((1 - k / 10) ** 2 for k in range(1, 10))
check("p3.nw-factor", close(math.sqrt(1 + 2 * wsum), 2.59, ab=5e-3) and close(math.sqrt(1 + 2 * sum(1 - k / 10 for k in range(1, 10))), math.sqrt(10), rel=1e-12))
rng = np.random.default_rng(11); eps_ = rng.standard_normal((4000, 1009)); ma = sum(eps_[:, k:k + 1000] for k in range(10))
check("p3.overlap-true-factor", close(ma.mean(1).std() / (ma.std(1, ddof=1).mean() / math.sqrt(1000)), math.sqrt(10), rel=0.06), "the sd of a mean of 10-day overlapping sums is about sqrt(10) times the plain standard error")
# problems-3 p2: steps on a slope
u = np.random.default_rng(12).uniform(-1, 1, 2_000_000)
def step_share(m_):
    edges = np.linspace(-1, 1, m_ + 1); idx = np.clip(np.digitize(u, edges) - 1, 0, m_ - 1)
    means = np.bincount(idx, u, m_) / np.bincount(idx, minlength=m_); return means[idx].var() / u.var()
check("p3.steps", close(step_share(2), 0.75, ab=0.003) and close(step_share(10), 0.99, ab=0.001) and close((0.04 / 3) / (0.04 / 3 + 0.25), 0.0506, ab=5e-5))
# l12 seeds, homework-3 optional stopping
pw = {k: 1 - stats.nct.cdf(stats.t.ppf(0.975, k - 1), k - 1, 0.003 / (0.004 / math.sqrt(k))) for k in (8, 16)}
check("l12.power", 0.4 < pw[8] < 0.6 and 0.75 < pw[16] < 0.85 and close(stats.t.ppf(0.975, 7), 2.36, ab=5e-3), f"power {pw[8]:.2f} at 8 seeds, {pw[16]:.2f} at 16")
xs = np.random.default_rng(13).standard_normal((400000, 8)); s2 = np.zeros(len(xs), bool); sq = s2.copy()
for k in range(2, 9):
    tt = np.abs(xs[:, :k].mean(1) / (xs[:, :k].std(1, ddof=1) / math.sqrt(k))); s2 |= tt >= 2; sq |= tt >= stats.t.ppf(0.975, k - 1)
check("hw3.optional-stopping", close(s2.mean(), 0.44, ab=0.01) and close(sq.mean(), 0.18, ab=0.01) and close(stats.t.ppf(0.975, 1), 12.7, ab=0.01), f"{s2.mean():.3f} and {sq.mean():.3f}")
g5 = np.array([0.0021, 0.0004, 0.0035, -0.0008, 0.0018])
check("p3.five-seeds", close(g5.std(ddof=1), 0.00165, ab=5e-6) and close(g5.mean() / (g5.std(ddof=1) / math.sqrt(5)), 1.90, ab=5e-3))

# ---------------------------------------------------------------- L3: the panels
if not FAST:
    from sklearn.ensemble import HistGradientBoostingRegressor as HGB
    from sklearn.neural_network import MLPRegressor
    from sklearn.linear_model import Ridge

    def panel(world, seed, assets=100, days=500, p=8):
        rng = np.random.default_rng(seed)
        X = rng.standard_normal((days, assets, p))
        if world == "A":
            sg = 0.6 * ((X[..., 0] > 0.8).astype(float) - (X[..., 1] < -0.8).astype(float)) * ((X[..., 0] > 0.8) | (X[..., 1] < -0.8))
            sg = sg + 0.4 * (X[..., 0] > 0.8) * (X[..., 1] > 0.5)
            noise = rng.standard_t(3, (days, assets)) / np.sqrt(3)
        else:
            w = rng.standard_normal(p); w /= np.linalg.norm(w)
            u_ = X @ w; v_ = X @ np.roll(w, 3)
            sg = 0.5 * np.tanh(1.5 * u_) + 0.15 * u_ * v_
            noise = rng.standard_normal((days, assets))
        return X, sg + 5.0 * noise * np.std(sg), sg

    def boost(**kw):
        d_ = dict(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, random_state=0); d_.update(kw); return HGB(**d_)

    def mlp(**kw):
        d_ = dict(hidden_layer_sizes=(32, 32), alpha=1e-3, max_iter=300, early_stopping=True, random_state=0); d_.update(kw); return MLPRegressor(**d_)

    def split(world, seed, assets=100, days=500):
        X, y, sg = panel(world, seed, assets, days); nt = days * 3 // 10; ntr = days - nt
        return X, y, sg, ntr, nt

    def run(world, seed, assets=100, days=500, extra=False):
        X, y, sg, ntr, nt = split(world, seed, assets, days)
        Xtr, ytr, Xte, yte = X[:ntr].reshape(-1, 8), y[:ntr].ravel(), X[ntr:].reshape(-1, 8), y[ntr:].ravel()
        sst = np.sum((yte - yte.mean()) ** 2); r2 = lambda p_: float(1 - np.sum((yte - p_) ** 2) / sst)
        o = {}
        bm = boost().fit(Xtr, ytr); pb = bm.predict(Xte); o["boost"] = r2(pb); o["iters"] = int(bm.n_iter_)
        pm = mlp().fit(Xtr, ytr).predict(Xte); o["mlp"] = r2(pm)
        rg = Ridge(alpha=1.0).fit(Xtr, ytr); o["ridge"] = r2(rg.predict(Xte)); o["oracle"] = r2(sg[ntr:].ravel())
        day = lambda p_: ((yte - p_) ** 2).reshape(nt, assets).mean(1)
        dv = day(pm) - day(pb); o["t"] = dv.mean() / (dv.std(ddof=1) / math.sqrt(nt)); o["d"] = dv
        ev = (yte - pm) ** 2 - (yte - pb) ** 2; o["t_pooled"] = ev.mean() / (ev.std(ddof=1) / math.sqrt(len(ev)))
        o["day_mse"] = {"boost": day(pb), "mlp": day(pm), "ridge": day(rg.predict(Xte))}
        if extra:
            fl = lambda A_: np.column_stack([A_, rg.predict(A_)])
            o["lin"] = r2(boost().fit(fl(Xtr), ytr).predict(fl(Xte)))
            o["rot"] = []
            for k in range(3):
                Pj = np.random.default_rng(5000 + 10 * seed + k).standard_normal((8, 3)); fr = lambda A_: np.column_stack([A_, A_ @ Pj])
                o["rot"].append(r2(boost().fit(fr(Xtr), ytr).predict(fr(Xte))))
            for nm, kw in (("deep31", dict(max_leaf_nodes=31)), ("deep63", dict(max_leaf_nodes=63)), ("rounds400", dict(max_iter=400)), ("fewshallow", dict(max_iter=50, max_leaf_nodes=7))):
                o[nm] = r2(boost(**kw).fit(Xtr, ytr).predict(Xte))
        return o

    # the lesson's four runs reproduce the bars, the captions and the data file
    l9 = lesson("l9-net-or-boosting"); l11 = lesson("l11-when-the-net-wins")
    bars = {("A", 0): l9["screens"][1]["canvas"]["controls"][0]["frames"][0], ("A", 1): l9["screens"][1]["canvas"]["controls"][0]["frames"][1],
            ("B", 0): l11["screens"][1]["canvas"]["controls"][0]["frames"][0], ("B", 1): l11["screens"][1]["canvas"]["controls"][0]["frames"][1]}
    base = {k: run(k[0], k[1], extra=(k[0] == "B")) for k in bars}
    check("l3.case.bars", all(close(base[k][m_], bars[k]["values"][m_], ab=5.1e-5) for k in bars for m_ in ("boost", "mlp", "ridge")), "world A and B, seeds 0 and 1, reproduce the charts")
    check("l3.case.csv", all(np.allclose(base[k]["day_mse"][m_], col(k[0], k[1], "mse_" + m_), atol=1e-6) for k in bars for m_ in ("boost", "mlp", "ridge")), "the data file is these runs' daily errors")
    check("l10.s5.pooled-valid-here", all(abs(base[k]["t_pooled"] - base[k]["t"]) < 1.0 for k in bars), "pooled and by-day t agree on this generator: " + ", ".join(f"{base[k]['t_pooled']:.2f}/{base[k]['t']:.2f}" for k in bars))
    check("l9.s6.early-stopping-main-panel", all(base[k]["iters"] < 120 for k in bars), "rounds run: " + str([base[k]["iters"] for k in bars]))
    lead01 = [base[("B", s_)]["mlp"] - base[("B", s_)]["boost"] for s_ in (0, 1)]; lin01 = [base[("B", s_)]["lin"] - base[("B", s_)]["boost"] for s_ in (0, 1)]
    check("l11.s9.lesson-seeds", all(l_ > n_ for l_, n_ in zip(lin01, lead01)), f"linear-fit feature gains {lin01[0]:.4f}, {lin01[1]:.4f}; network leads {lead01[0]:.4f}, {lead01[1]:.4f}")

    # fresh world B panels: every keyed claim of l11 s[9], and the ridge edge case
    FB = [run("B", 100 + i, extra=True) for i in range(NB)]
    g = lambda k: np.array([o[k] for o in FB]); bb = g("boost")
    lead = g("mlp") - bb; lin = g("lin") - bb; rot = np.array([o["rot"] for o in FB]) - bb[:, None]
    check("l11.fresh.net-leads", lead.mean() > 0 and (lead > 0).mean() >= 0.6, f"network minus boosting: mean {lead.mean():+.4f}, ahead on {(lead > 0).mean():.0%} of {NB} fresh panels; t < -2 on {(g('t') < -2).mean():.0%}")
    check("l11.s9.lin", (lin > 0).mean() >= 0.8 and 0.002 <= lin.mean() <= 0.006 and (g("lin") - g("mlp")).mean() > 0,
          f"linear fit as a feature: mean {lin.mean():+.4f}, up on {(lin > 0).mean():.0%}; against the network {(g('lin') - g('mlp')).mean():+.4f}; network lead {lead.mean():+.4f}")
    check("l11.s9.rot", np.median(np.abs(rot)) < 0.001 and (rot < 0).mean() >= 0.15, f"three random projections: median |change| {np.median(np.abs(rot)):.4f}, lower on {(rot < 0).mean():.0%} of draws, mean {rot.mean():+.4f}")
    check("l11.s9.depth", ((g("deep63") - bb) < 0).mean() >= 0.6 and ((g("deep31") - bb) < 0).mean() >= 0.5 and np.all(g("rounds400") == bb) and g("iters").max() < 200,
          f"63 leaves lower on {((g('deep63') - bb) < 0).mean():.0%}, 31 leaves on {((g('deep31') - bb) < 0).mean():.0%}; 400 rounds identical; most rounds run {g('iters').max()}")
    check("l11.s9.fewer", ((g("fewshallow") - bb) < 0).mean() >= 0.7, f"50 rounds of 7 leaves lower on {((g('fewshallow') - bb) < 0).mean():.0%}")
    rb = g("ridge") - bb
    # fix pass (finding 2): the explain now says the trees edge ridge on more than nine redraws in ten; the quiz why says on most redraws
    s5x = l11["screens"][5]["explain"]["text"]; q3w = next(o["why"] for o in l11["quiz"][2]["widget"]["options"] if o["id"] == "luck")
    check("l11.s5.ridge-beats-boosting-is-typical", (rb < 0).mean() >= 0.8 and "more than nine redraws" in s5x and "on this seed" in s5x and "most redraws" in q3w,
          f"ridge minus boosting on fresh world B panels: mean {rb.mean():+.4f}, ridge ahead on {(rb > 0).mean():.0%}; the lesson now labels seeds 0 and 1 as rare draws")

    # fresh world A panels
    FA = [run("A", 100 + i) for i in range(max(6, NB // 2 + 1))]
    ga = lambda k: np.array([o[k] for o in FA])
    check("l9.fresh.trees-win-A", (ga("boost") > ga("mlp")).mean() >= 0.75 and (ga("t") > 2).mean() >= 0.75 and np.median(ga("boost") / ga("oracle")) > 0.85,
          f"boosting ahead on {(ga('boost') > ga('mlp')).mean():.0%}, t > 2 on {(ga('t') > 2).mean():.0%}, median share of the oracle {np.median(ga('boost') / ga('oracle')):.2f}")

    # l9 s[5]: "more tuning chases noise" (why of the option 'agree', and feedback 'agree')
    grid = [dict(), dict(alpha=0.1), dict(alpha=1.0), dict(hidden_layer_sizes=(64, 64), alpha=1.0)]
    gains, closed = [], []
    for sd in (0, 1, 100, 101, 102):
        X, y, sg, ntr, nt = split("A", sd); nv = 70
        Xtr, ytr, Xte, yte = X[:ntr].reshape(-1, 8), y[:ntr].ravel(), X[ntr:].reshape(-1, 8), y[ntr:].ravel()
        Xa, ya, Xv, yv = X[:ntr - nv].reshape(-1, 8), y[:ntr - nv].ravel(), X[ntr - nv:ntr].reshape(-1, 8), y[ntr - nv:ntr].ravel()
        r2v = lambda yy, p_: float(1 - np.sum((yy - p_) ** 2) / np.sum((yy - yy.mean()) ** 2))
        val = [r2v(yv, mlp(**c).fit(Xa, ya).predict(Xv)) for c in grid]
        pick = int(np.argmax(val)); tuned = r2v(yte, mlp(**grid[pick]).fit(Xtr, ytr).predict(Xte))
        dflt = r2v(yte, mlp().fit(Xtr, ytr).predict(Xte)); bst = r2v(yte, boost().fit(Xtr, ytr).predict(Xte))
        gains.append(tuned - dflt); closed.append((tuned - dflt) / (bst - dflt))
    # fix pass (finding 1): the why and feedback now say tuning lifts the network but recovers only part of the gap
    l9o = next(o for o in l9["screens"][5]["widget"]["options"] if o["id"] == "agree"); l9f = l9["screens"][5]["feedback"]["byKey"]["agree"]
    check("l9.s5.tuning-chases-noise", min(gains) > 0 and max(closed) < 1.0 and "noise" not in l9o["why"] + l9f and "lifts the network" in l9o["why"] and "only part" in l9o["why"],
          f"four settings chosen on the last 70 training days lift the network's test R2 by {np.mean(gains):+.4f} on average (each panel: {', '.join(f'{x:+.4f}' for x in gains)}), {np.mean(closed):.0%} of the gap to boosting; the content says tuning helps, recovers only part, the trees stay ahead")
    check("l9.s5.gap-not-closed", max(closed) < 1.0, "the option stays wrong: the tuned network is still behind on every panel")

    # the small panel of l9 s[6] and l11 s[8]
    sm0 = run("B", 0, 20, 200)
    check("l9.s6.small-panel", close(sm0["boost"], -0.029, ab=5e-4) and close(sm0["mlp"], 0.0236, ab=5e-5) and close(sm0["ridge"], 0.0222, ab=5e-5) and close(sm0["oracle"], 0.0342, ab=5e-5) and sm0["iters"] == 200)
    b200, b20, rdg = [], [], []
    for sd in range(100, 100 + NB):
        X, y, sg, ntr, nt = split("B", sd, 20, 200)
        Xtr, ytr, Xte, yte = X[:ntr].reshape(-1, 8), y[:ntr].ravel(), X[ntr:].reshape(-1, 8), y[ntr:].ravel()
        r2 = lambda p_: float(1 - np.sum((yte - p_) ** 2) / np.sum((yte - yte.mean()) ** 2))
        b200.append(r2(boost().fit(Xtr, ytr).predict(Xte))); b20.append(r2(boost(max_iter=20).fit(Xtr, ytr).predict(Xte))); rdg.append(r2(Ridge(alpha=1.0).fit(Xtr, ytr).predict(Xte)))
    check("l9.s6.fresh.shrink-the-trees", (np.array(b20) > np.array(b200)).mean() >= 0.7 and np.mean(b200) < 0 < np.mean(b20) and np.mean(rdg) > np.mean(b20),
          f"200 rounds {np.mean(b200):+.4f}, 20 rounds {np.mean(b20):+.4f}, ridge {np.mean(rdg):+.4f} (means over {NB} fresh small panels)")

print(f"\n{n_checks} checks, {len(fails)} failing" + (": " + ", ".join(f"{c} (finding {f})" if f else c for c, f in fails) if fails else ""))
sys.exit(1 if fails else 0)
