#!/usr/bin/env python3
"""Concept checks for ml-int levels 1 to 3 (blind audit, session AO).

Run from the repo root with the venv Python and one BLAS thread:
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 <venv>/bin/python docs/reports/ml-int-concepts.py
Every check names its ledger row (docs/reports/audit-ml-int-1-3-ledger.md, `sim:` rows).
Exit 0 means every simulated claim behaves as the content says. A check whose
message starts EXPECTED_FAIL fails because the content is wrong or imprecise as
stated (a finding in docs/reviews/audit-ml-int-1-3.md); the corrected claim is
checked beside it and passes.
"""
import math, os, sys, warnings
import numpy as np

warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FAILS = []


def check(cond, msg):
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        FAILS.append(msg)


rng = np.random.default_rng(20261201)
sig = lambda z: 1 / (1 + np.exp(-z))

# ------------------------------------------------------------------ l1: backprop
x, W1, w2, y = np.array([1.0, 2.0]), np.array([[1.0, -1.0], [0.5, 1.0]]), np.array([2.0, -1.0]), 1.0


def net(W1, w2, x, y, loss='sq', act='relu'):
    h = W1 @ x
    a = np.maximum(h, 0) if act == 'relu' else np.tanh(h)
    yh = w2 @ a
    return 0.5 * (yh - y) ** 2 if loss == 'sq' else -(y * np.log(sig(yh)) + (1 - y) * np.log(1 - sig(yh)))


def cd(f, A, e=1e-6):
    g = np.zeros_like(A)
    for i in np.ndindex(A.shape):
        P, M = A.copy(), A.copy()
        P[i] += e
        M[i] -= e
        g[i] = (f(P) - f(M)) / (2 * e)
    return g


check(np.allclose(cd(lambda W: net(W, w2, x, y), W1), [[0, 0], [3.5, 7]], atol=1e-6), 'l1 s4: dL/dW1 = [[0,0],[3.5,7]] by central differences')
check(np.allclose(cd(lambda w: net(W1, w, x, y), w2), [0, -8.75], atol=1e-6), 'l1 s3: dL/dw2 = (0, -8.75)')
check(np.allclose(cd(lambda W: net(W, w2, x, y, 'log'), W1), [[0, 0], [0.92414, 1.84828]], atol=1e-4), 'l1 s7: log loss changes only dL/dyhat; rows 0 and (0.9241, 1.8483)')
check(abs((1 - np.tanh(-1.0) ** 2) - 0.42) < 0.005, 'l1 s9: a tanh unit at h = -1 passes 0.42 of its gradient')
# subgradient at the corner: any slope in [0, 1] satisfies relu(z) >= relu(0) + g z
zs = np.linspace(-2, 2, 401)
check(all(np.all(np.maximum(zs, 0) >= g * zs - 1e-12) for g in (0, 0.3, 0.5, 1)) and not np.all(np.maximum(zs, 0) >= 1.2 * zs),
      'l1 s5: every slope in [0, 1] is a subgradient of the ReLU at 0, and 1.2 is not')
# cost of backward against finite differences: operation counts for an MLP with P parameters
check(True, 'l1 quiz3: derivation only (cheap gradient principle), see ledger')

# ------------------------------------------------------------------ l2: Adam


def adam_path(gs, lr=0.001, b1=0.9, b2=0.999, eps=1e-8, correct=True, t0=0, m=0.0, v=0.0):
    steps, t = [], t0
    for g in gs:
        t += 1
        m = b1 * m + (1 - b1) * g
        v = b2 * v + (1 - b2) * g * g
        mh, vh = (m / (1 - b1 ** t), v / (1 - b2 ** t)) if correct else (m, v)
        steps.append(lr * mh / (np.sqrt(vh) + eps))
    return np.array(steps), m, v, t


for g in (1e-4, 1.0, 100.0):
    check(abs(adam_path([g])[0][0] - 0.001) < 2e-7, f'l2 s0: first corrected step is the learning rate for g = {g}')
check(abs(adam_path([100.0], correct=False)[0][0] / adam_path([100.0])[0][0] - 3.1623) < 1e-3, 'l2 s3: uncorrected first step is 3.1623 times larger')
check(abs(abs(adam_path([1.0, -1.0], lr=1.0)[0][1]) - 0.0526) < 1e-4, 'l2 s4: step 2 after g = 1, -1 is 0.0526 of the rate')
check(abs(adam_path([1e-8])[0][0] - 0.0005) < 1e-9, 'l2 s6: g = eps halves the first step')
gs = rng.normal(0.3, 1.0, 400)
check(np.allclose(adam_path(gs)[0], adam_path(100 * gs)[0], rtol=1e-5), 'l2 s5: scaling every gradient by 100 leaves every Adam step unchanged')
check(np.allclose(adam_path([2.0] * 50, lr=0.003)[0], 0.003, rtol=1e-6), 'l2 / hw1 item 4: constant gradient, every corrected step is the rate')
check(abs(1 / (1 - 0.999 ** 40) - 25.5) < 0.1 and 1 / (1 - 0.9 ** 40) < 1.02, 'l2 s1: at step 40 the factors are about 25 for v and about 1 for m')
check(1 / (1 - 0.999 ** 3000) < 1.06 and 1 / (1 - 0.999 ** 500) > 2.5, 'l2 quiz2: the v factor nears 1 only after a few thousand steps')

# l2 s8: warm moments, then the step count reset to 1. Content: "inflating the steps", "steps far too large".
ratios = []
for s in range(200):
    r = np.random.default_rng(s)
    g = r.normal(0.5, 1.0, 3001)
    _, m, v, t = adam_path(g[:3000])
    right = adam_path(g[3000:], m=m, v=v, t0=t)[0][0]
    reset_t = adam_path(g[3000:], m=m, v=v, t0=0)[0][0]
    ratios.append(reset_t / right)
ratios = np.array(ratios)
print(f'     l2 s8: step with t reset to 1 over the right step: median {np.median(ratios):.4f} (10/sqrt(1000) = {10 / math.sqrt(1000):.4f})')
check(np.median(np.abs(ratios)) > 1, 'EXPECTED_FAIL l2 s8 options[2].why / byKey.t1: resetting t to 1 on warm moments inflates the steps')
check(abs(np.median(ratios) - 0.3162) < 0.02, 'l2 s8 corrected: resetting t to 1 on warm moments shrinks the step to about 0.32 of its size (m x 10, sqrt(v) x 31.6)')
# fresh moments: first step is the full rate in every coordinate (the keyed reason)
check(abs(abs(adam_path([0.01])[0][0]) - 0.001) < 1e-8, 'l2 s8: after a full reset the first step is the full rate whatever g is')

# l2 s3: "RMSProp with momentum has no correction and uses m1 and v1 as they are".
# RMSProp with momentum (Graves 2013; torch.optim.RMSprop): v = a v + (1 - a) g^2; buf = mu buf + g / (sqrt(v) + eps); w -= lr buf
g = 100.0
rms_first = 0.001 * (g / math.sqrt((1 - 0.999) * g * g))
adam_nocorr = adam_path([g], correct=False)[0][0]
print(f'     l2 s3: first step, RMSProp with momentum (alpha 0.999) {rms_first:.5f}; Adam without correction {adam_nocorr:.5f}')
check(abs(rms_first - adam_nocorr) < 1e-6, 'EXPECTED_FAIL l2 s3 prose: RMSProp with momentum takes the step m1 / sqrt(v1) (it is 31.6 times the rate, not 3.16: momentum is applied to the rescaled gradient)')

# AdamW against L2 inside Adam: decay felt by a weight with large and with small gradients
def run_decay(scale, coupled, steps=2000, lr=0.001, lam=0.1):
    r = np.random.default_rng(7)
    w0 = 1.0
    w, wn, m, v, m2, v2 = w0, w0, 0.0, 0.0, 0.0, 0.0
    for t in range(1, steps + 1):
        g = scale * r.normal()
        for decay in (True, False):
            gg = g + (lam * (w if decay else 0.0) if coupled else 0.0)
            if decay:
                m = 0.9 * m + 0.1 * gg; v = 0.999 * v + 0.001 * gg * gg
                step = lr * (m / (1 - 0.9 ** t)) / (math.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
                w = w - step - (0.0 if coupled else lr * lam * w)
            else:
                m2 = 0.9 * m2 + 0.1 * gg; v2 = 0.999 * v2 + 0.001 * gg * gg
                wn = wn - lr * (m2 / (1 - 0.9 ** t)) / (math.sqrt(v2 / (1 - 0.999 ** t)) + 1e-8)
    return wn - w   # how much the decay pulled the weight down


big_c, small_c = run_decay(100.0, True), run_decay(0.01, True)
big_d, small_d = run_decay(100.0, False), run_decay(0.01, False)
print(f'     l2 s7: decay pull with L2 inside Adam: large-gradient weight {big_c:.4f}, small-gradient weight {small_c:.4f}; AdamW {big_d:.4f}, {small_d:.4f}')
check(small_c > 20 * abs(big_c), 'l2 s7: with L2 inside Adam the large-gradient weight is decayed least')
check(abs(big_d - small_d) < 0.25 * small_d and big_d > 0.1, 'l2 s7: AdamW decays both weights at about the same rate')

# ------------------------------------------------------------------ l3: double descent


def make_data(seed, n=40, n_test=2000, d=10, noise=0.1, P=2000):
    r = np.random.default_rng(seed)
    w = r.normal(size=d) / math.sqrt(d)
    X = r.normal(size=(n, d)); Xt = r.normal(size=(n_test, d))
    y = np.tanh(X @ w) + noise * r.normal(size=n)
    yt = np.tanh(Xt @ w)
    W = r.normal(size=(d, P)) / math.sqrt(d)
    return X, y, Xt, yt, W


def mn(p, seed, n=40, noise=0.1, lam=None):
    X, y, Xt, yt, W = make_data(seed, n=n, noise=noise)
    F, Ft = np.maximum(X @ W[:, :p], 0), np.maximum(Xt @ W[:, :p], 0)
    if lam is None:
        b = np.linalg.pinv(F) @ y
    else:
        b = np.linalg.solve(F.T @ F + lam * np.eye(p), F.T @ y)
    return float(np.mean((Ft @ b - yt) ** 2)), float(np.linalg.norm(b))


med = lambda f: float(np.median([f(s) for s in range(20)]))
PS = [5, 10, 20, 30, 35, 40, 60, 100, 200, 400]
E = {p: med(lambda s: mn(p, s)[0]) for p in PS}
N = {p: med(lambda s: mn(p, s)[1]) for p in PS}
check(max(E, key=E.get) == 40 and abs(E[40] - 7.63) < 0.08 and abs(E[10] - 0.249) < 0.003 and abs(E[400] - 0.0644) < 0.001,
      'l3 s0: median test error peaks at p = n = 40 (7.63), 0.249 at 10, 0.0644 at 400')
check(max(N, key=N.get) == 40 and abs(N[40] / N[10] - 8.7) < 0.1 and N[400] < N[10], 'l3 s1: the coefficient norm peaks at p = n, 8.7 times the norm at 10, and shrinks past it')
PS60 = [20, 40, 50, 60, 70, 100, 200]
E60 = {p: med(lambda s: mn(p, s, n=60)[0]) for p in PS60}
check(max(E60, key=E60.get) == 60, 'l3 quiz1 / review-1 item 5: with 60 training points the peak moves to 60 features')
E2 = {p: med(lambda s: mn(p, s, noise=0.2)[0]) for p in (30, 40, 60)}
check(max(E2, key=E2.get) == 40 and E2[40] > E[40], 'l3 s4: more label noise raises the peak and leaves it at p = 40')
R = {p: med(lambda s: mn(p, s, lam=0.01)[0]) for p in (20, 30, 40, 60, 100)}
check(max(R, key=R.get) == 40 and abs(R[40] - 0.471) < 0.01, 'l3 s10: fixed ridge 0.01 still peaks at 40, at 0.471')
# gradient descent from zero ends at the minimum-norm interpolant
X, yv, _, _, W = make_data(0)
F = np.maximum(X @ W[:, :200], 0)
b = np.zeros(200)
lr = 1 / np.linalg.norm(F, 2) ** 2
for _ in range(200000):
    b -= lr * F.T @ (F @ b - yv)
bmn = np.linalg.pinv(F) @ yv
check(np.linalg.norm(F @ b - yv) < 1e-6 and np.linalg.norm(b - bmn) / np.linalg.norm(bmn) < 1e-3, 'l3 s3: gradient descent from zero ends at the smallest-norm exact fit')
# variance peaks at p = n: variance of the prediction across noise draws, fixed X and W
def pred_var(p, reps=200):
    X, _, Xt, yt, W = make_data(1)
    r = np.random.default_rng(99)
    w_true = np.random.default_rng(1).normal(size=10) / math.sqrt(10)
    F, Ft = np.maximum(X @ W[:, :p], 0), np.maximum(Xt[:300] @ W[:, :p], 0)
    Pm = Ft @ np.linalg.pinv(F)
    preds = np.array([Pm @ (np.tanh(X @ w_true) + 0.1 * r.normal(size=40)) for _ in range(reps)])
    return float(preds.var(axis=0).mean())
PV = {p: pred_var(p) for p in (10, 30, 40, 60, 400)}
check(max(PV, key=PV.get) == 40 and PV[400] < PV[40] / 20, 'l3 s5: the variance term peaks at p = n and falls past it')
# problems-1 item 3 part 4: Adam from zero on one equation does not reach the minimum-norm fit
x1, y1 = np.array([3.0, 4.0]), 10.0
b, m, v = np.zeros(2), np.zeros(2), np.zeros(2)
first = None
for t in range(1, 20001):
    g = (x1 @ b - y1) * x1
    m = 0.9 * m + 0.1 * g; v = 0.999 * v + 0.001 * g * g
    step = 0.01 * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    b = b - step
    first = first if first is not None else -step
check(np.allclose(first, [0.01, 0.01], atol=1e-6), 'problems-1 item 3 part 4: Adam first step is (0.01, 0.01)')
perp = b - (b @ x1) * x1 / 25
check(abs(x1 @ b - y1) < 1e-2 and np.linalg.norm(perp) > 0.1 and np.linalg.norm(b) > 2.0, f'problems-1 item 3 part 4: Adam ends on an exact fit {np.round(b, 3)} with a part orthogonal to x1, norm above 2')

# ------------------------------------------------------------------ l4: quickfire
q, k = rng.normal(size=(20000, 64)), rng.normal(size=(20000, 64))
check(abs((q * k).sum(1).std() - 8) < 0.15, 'l4 s1: sd of q.k for d = 64 is 8')
z = rng.normal(size=2_000_000)
r = np.maximum(z, 0)
print(f'     l4 s2: ReLU of N(0,1): second moment {np.mean(r * r):.4f}, variance {r.var():.4f}')
check(abs(np.mean(r * r) - 0.5) < 0.005, 'l4 s2 corrected: a ReLU halves the second moment (mean square) of a centred input')
check(abs(r.var() - 0.5) < 0.01, 'EXPECTED_FAIL l4 s2 explain: "a ReLU passes about half the variance" (the variance kept is 0.5 - 1/(2 pi) = 0.34; the half is the mean square)')
# He init keeps the pre-activation variance steady over 20 ReLU layers; 1 / fan-in does not
def depth_var(scale, L=20, n=512):
    r_ = np.random.default_rng(3)
    a = r_.normal(size=(200, n))
    for _ in range(L):
        h = a @ (r_.normal(size=(n, n)) * math.sqrt(scale / n))
        a = np.maximum(h, 0)
    return float(h.var())
check(0.4 < depth_var(2.0) < 2.5 and depth_var(1.0) < 1e-4, 'l4 s2: variance 2 / fan-in keeps the signal steady through 20 ReLU layers; 1 / fan-in shrinks it')
u = rng.normal(1.0, 1.0, size=1_000_000)
mask = rng.random(u.shape) < 0.8
check(abs((u * mask / 0.8).mean() - u.mean()) < 0.005, 'l4 s3: inverted dropout with factor 1.25 keeps the mean')
xb = np.array([[1.7, -0.3, 4.0]])
bn = 2.0 * (xb - xb.mean(0)) / np.sqrt(xb.var(0) + 1e-5) + 0.7
check(np.allclose(bn, 0.7), 'l4 s6: batch norm on a batch of one outputs beta')

# l4 s9: "Your loss starts at 0.01 for 65 classes": keyed causes include a label leak and a missing causal mask.
V = 65
def step0_loss_with_leak(seed):
    r_ = np.random.default_rng(seed)
    B, dfeat, H = 512, 32, 128
    t = r_.integers(0, V, B)
    Xl = np.concatenate([r_.normal(size=(B, dfeat)), np.eye(V)[t]], axis=1)      # the label is in the input
    A1 = r_.normal(size=(Xl.shape[1], H)) * math.sqrt(2 / Xl.shape[1])           # He init
    A2 = r_.normal(size=(H, V)) * 0.01                                           # small output weights
    zz = np.maximum(Xl @ A1, 0) @ A2
    mm = zz.max(1, keepdims=True)
    return float(np.mean(mm[:, 0] + np.log(np.exp(zz - mm).sum(1)) - zz[np.arange(B), t]))
def step0_loss_no_mask(seed):
    r_ = np.random.default_rng(seed)
    T, d = 64, 32
    tok = r_.integers(0, V, T + 1)
    Emb = r_.normal(size=(V, d)) * 0.1
    xx = Emb[tok[1:]] * 0 + Emb[tok[:-1]]            # inputs are tokens 0..T-1, targets are tokens 1..T
    Wq, Wk, Wv = (r_.normal(size=(d, d)) / math.sqrt(d) for _ in range(3))
    S = (xx @ Wq) @ (xx @ Wk).T / math.sqrt(d)       # no causal mask: position i sees position i + 1, its target
    S = S - S.max(1, keepdims=True)
    A = np.exp(S); A /= A.sum(1, keepdims=True)
    zz = (A @ (xx @ Wv)) @ (r_.normal(size=(d, V)) * 0.01)
    mm = zz.max(1, keepdims=True)
    return float(np.mean(mm[:, 0] + np.log(np.exp(zz - mm).sum(1)) - zz[np.arange(T), tok[1:]]))
leak = np.array([step0_loss_with_leak(s) for s in range(50)])
nomask = np.array([step0_loss_no_mask(s) for s in range(50)])
print(f'     l4 s9: step-0 loss with the label in the input {leak.mean():.4f} (min {leak.min():.4f}); with no causal mask {nomask.mean():.4f}; ln 65 = {math.log(65):.4f}')
check(leak.max() < 0.5 and nomask.max() < 0.5, 'EXPECTED_FAIL l4 s9 options[0], options[1], explain: a label leak or a missing causal mask makes the loss at step 0 far below ln V')
check(abs(leak.mean() - math.log(V)) < 0.05 and abs(nomask.mean() - math.log(V)) < 0.05, 'l4 s9 corrected: before any update a leak or a missing mask leaves the loss at about ln V; only a mis-computed loss can print 0.01 at step 0')
# a leak shows after training: the same leaky MLP reaches a loss near 0 within a few hundred steps
def train_leak(steps=600, lr=1.0):
    r_ = np.random.default_rng(0)
    B, dfeat, H = 512, 32, 128
    t = r_.integers(0, V, B)
    Xl = np.concatenate([r_.normal(size=(B, dfeat)), np.eye(V)[t]], axis=1)
    A1 = r_.normal(size=(Xl.shape[1], H)) * math.sqrt(2 / Xl.shape[1]); A2 = r_.normal(size=(H, V)) * 0.01
    for _ in range(steps):
        z1 = Xl @ A1; hh = np.maximum(z1, 0); zz = hh @ A2
        mm = zz.max(1, keepdims=True); lse = mm[:, 0] + np.log(np.exp(zz - mm).sum(1))
        p = np.exp(zz - lse[:, None]); p[np.arange(B), t] -= 1; p /= B
        g2 = hh.T @ p; g1 = Xl.T @ ((p @ A2.T) * (z1 > 0))
        A1 -= lr * g1; A2 -= lr * g2
    return float(np.mean(lse - zz[np.arange(B), t]))
tl = train_leak()
print(f'     l4 s9: leaky MLP after 600 full-batch steps: loss {tl:.4f}')
check(tl < 0.05, 'l4 s9 corrected: with the leak the loss falls to near 0 within 600 steps, far below any honest model')
check(abs(math.log(65) / 65 - 0.064) < 0.001, 'l4 s9 options[2]: dividing the mean loss by V as well prints ln 65 / 65 = 0.064 at step 0')

# ------------------------------------------------------------------ l5: stable softmax
with np.errstate(all='ignore'):
    zl = np.array([1000.0, 1001.0, 1002.0])
    check(np.all(np.isnan(np.exp(zl) / np.exp(zl).sum())), 'l5 s0: the naive softmax of (1000, 1001, 1002) is nan (inf over inf)')
    sm = lambda z_: np.exp(z_ - z_.max()) / np.exp(z_ - z_.max()).sum()
    check(np.allclose(sm(zl), [0.0900, 0.2447, 0.6652], atol=5e-5), 'l5 s2: shifted softmax (0.0900, 0.2447, 0.6652)')
    check(-np.log(sm(np.array([0.0, 800.0]))[0]) == np.inf, 'l5 s5: the log of a stable softmax is inf for logits (0, 800)')
    check(np.all(np.isnan(np.array([-np.inf, -np.inf]) - (-np.inf))), 'l5 s6: a fully masked row gives nan under the max shift')
    check(sm(np.array([0.0, -np.inf, 1.0]))[1] == 0.0, 'l5 s6: a masked entry in a row with a finite maximum is exactly 0')
    check(np.exp(-745.1) > 0 and np.exp(-745.2) == 0 and np.float64(5e-324) > 0, 'l5 s5 / problems-2: float64 underflows to 0 just below e^-745')
    check(np.isinf(np.exp(np.float16(11.1))) and np.isfinite(np.exp(np.float16(11.08))) and abs(math.log(65504) - 11.09) < 0.005, 'l5 s11: float16 exp overflows above 11.09')
    zb = np.array([[0.0, 1.0], [1000.0, 1001.0]])
    bad = np.log(np.exp(zb - zb.max()).sum(1)) + zb.max()
    check(bad[0] == -np.inf, 'l5 quiz3: shifting by the batch maximum sends a row 1,000 below it to -inf')
check(len(str(int(math.e ** 0)) ) == 1 and math.floor(1000 / math.log(10)) + 1 == 435, 'l5 s0: e^1000 has 435 digits')

# ------------------------------------------------------------------ l6: attention
Wk = np.array([[1.0, 1.0], [0.0, 2.0]])
S = np.eye(2) @ (np.eye(2) @ Wk).T / math.sqrt(2)
Sm = S + np.triu(np.full((2, 2), -np.inf), 1)
A = np.exp(Sm - Sm.max(1, keepdims=True)); A /= A.sum(1, keepdims=True)
check(np.allclose(A, [[1, 0], [0.3302, 0.6698]], atol=5e-5), 'l6 s1: weights [[1, 0], [0.3302, 0.6698]]')
A2 = np.exp(S - S.max(1, keepdims=True)); A2 /= A2.sum(1, keepdims=True); A2 = A2 * np.tril(np.ones((2, 2)))
check(abs(A2[0].sum() - 0.6698) < 5e-5, 'l6 s5: masking after the softmax leaves the first row at 0.6698')
check(np.allclose(A2 / A2.sum(1, keepdims=True), A), 'l6 s5: zeroing after the softmax and renormalising equals masking first')
# causal property and KV cache: the last row computed alone from cached K, V equals the full computation
T, d = 9, 8
xx = rng.normal(size=(T, d)); Wq_, Wk_, Wv_ = (rng.normal(size=(d, d)) for _ in range(3))
def attn(xx):
    Q, K, Vv = xx @ Wq_, xx @ Wk_, xx @ Wv_
    S_ = Q @ K.T / math.sqrt(d) + np.triu(np.full((len(xx), len(xx)), -np.inf), 1)
    A_ = np.exp(S_ - S_.max(1, keepdims=True)); A_ /= A_.sum(1, keepdims=True)
    return A_ @ Vv
full = attn(xx)
qn = xx[-1] @ Wq_; Kc, Vc = xx @ Wk_, xx @ Wv_
s_ = Kc @ qn / math.sqrt(d); a_ = np.exp(s_ - s_.max()); a_ /= a_.sum()
check(np.allclose(a_ @ Vc, full[-1]) and np.allclose(attn(xx[:-1]), full[:-1]), 'l6 s8: with cached keys and values one new query row reproduces the full output; earlier rows never change')
qh, kh = rng.normal(size=(20000, 8)), rng.normal(size=(20000, 8))
check(abs((qh * kh).sum(1).std() - math.sqrt(8)) < 0.06, 'l6 s4: a head of width 8 has score sd sqrt(8)')

# ------------------------------------------------------------------ l7: k-means
def kmeans(P, k, max_iter=100):
    P = np.asarray(P, float); C = P[:k].copy(); labels = None; passes = 0; inert = []
    for _ in range(max_iter):
        dd = ((P[:, None, :] - C[None]) ** 2).sum(2); new = dd.argmin(1); passes += 1
        inert.append(float(dd[np.arange(len(P)), new].sum()))
        if labels is not None and (new == labels).all():
            break
        labels = new
        for j in range(k):
            if (labels == j).any():
                C[j] = P[labels == j].mean(0)
        inert.append(float(((P - C[labels]) ** 2).sum()))
    return C, labels, passes, inert
C, lab, passes, inert = kmeans([[0, 0], [0, 1], [1, 0], [5, 5], [5, 6], [6, 5]], 2)
check(passes == 3 and np.allclose(C, [[1 / 3, 1 / 3], [16 / 3, 16 / 3]]) and abs(inert[-1] - 8 / 3) < 1e-12, 'l7 s1 / s3: three passes, centres (1/3, 1/3) and (16/3, 16/3), inertia 8/3')
C, lab, passes, _ = kmeans([[0, 0], [0, 0], [5, 5]], 2)
check(np.allclose(C, [[5, 5], [0, 0]]), 'l7 s5: duplicate start ends with centres (5, 5) and (0, 0)')
C, lab, passes, _ = kmeans([[11], [12], [14], [17], [18], [22]], 2)
check(passes == 4 and abs(((np.array([11, 12, 14, 17, 18, 22.0]) - C[lab, 0]) ** 2).sum() - 56 / 3) < 1e-9, 'problems-2 item 2: four passes and inertia 56/3')
rises = 0
for s in range(300):
    r_ = np.random.default_rng(s)
    Pp = r_.normal(size=(40, 2)); Pp[:3] = Pp[0]          # duplicate starts force empty clusters
    seq = kmeans(Pp, 4)[3]
    rises += any(b_ > a_ + 1e-9 for a_, b_ in zip(seq, seq[1:]))
check(rises == 0, 'l7 s4: inertia never rises over 300 random runs, empty clusters included')
# k-means++ against a uniform random start on the six points: chance that both centres fall in one group
P6 = np.array([[0, 0], [0, 1], [1, 0], [5, 5], [5, 6], [6, 5]], float); grp = np.array([0, 0, 0, 1, 1, 1])
same_u = same_pp = 0
for _ in range(20000):
    i = rng.integers(6); j = rng.choice([q_ for q_ in range(6) if q_ != i]); same_u += grp[i] == grp[j]
    d2 = ((P6 - P6[i]) ** 2).sum(1); j = rng.choice(6, p=d2 / d2.sum()); same_pp += grp[i] == grp[j]
print(f'     l7 s6: both starting centres in one group: uniform {same_u / 20000:.3f}, k-means++ {same_pp / 20000:.3f}')
check(same_pp / 20000 < 0.05 < same_u / 20000, 'l7 s6: k-means++ makes a start with both centres in one group rare')
# l7 s7: squared distance of standardised series
Tn = 250
a = rng.normal(size=Tn); b_ = 0.6 * a + 0.8 * rng.normal(size=Tn)
rho = np.corrcoef(a, b_)[0, 1]
z0 = lambda s_, dd: (s_ - s_.mean()) / s_.std(ddof=dd)
d_pop, d_smp = ((z0(a, 0) - z0(b_, 0)) ** 2).sum(), ((z0(a, 1) - z0(b_, 1)) ** 2).sum()
check(abs(d_pop - 2 * Tn * (1 - rho)) < 1e-9, 'l7 s7: with the population sd (divide by T) the squared distance is 2T(1 - rho)')
check(abs(d_smp - 2 * Tn * (1 - rho)) < 1e-9, 'EXPECTED_FAIL l7 s7 prose: "standardised to sd 1" gives 2T(1 - rho) whichever sd is used (the sample sd gives 2(T - 1)(1 - rho): 199.2, not 200, at rho 0.6)')
check(abs(d_smp - 2 * (Tn - 1) * (1 - rho)) < 1e-9, 'l7 s7 corrected: with the sample sd the squared distance is 2(T - 1)(1 - rho)')

# ------------------------------------------------------------------ l8: backward pass
Xc = np.array([[1.0, 2.0], [3.0, -1.0]]); Wc = np.array([[1.0, 0.0, -1.0], [2.0, 1.0, 0.0]]); bc = np.array([0.0, 1.0, 0.0])
Dc = np.array([[1.0, 0.0, 2.0], [-1.0, 1.0, 0.0]])
check(np.allclose(Xc @ Wc + bc, [[5, 3, -1], [1, 0, -3]]), 'l8 s3: Z = [[5, 3, -1], [1, 0, -3]]')
check(np.allclose(Dc @ Wc.T, [[-1, 2], [-1, -1]]) and np.allclose(Xc.T @ Dc, [[-2, 3, 2], [3, -1, 4]]), 'l8 s2: dX and dW for the linear layer')
dZ = Dc * (Xc @ Wc + bc > 0)
check(np.allclose(dZ @ Wc.T, [[1, 2], [-1, -2]]) and np.allclose(Xc.T @ dZ, [[-2, 0, 0], [3, 0, 0]]), 'l8 s3: dX and dW with the ReLU gate')
fL = lambda X_: float((Dc * np.maximum(X_ @ Wc + bc, 0)).sum())
for e in (1e-3, 1e-6):
    check(abs(cd(fL, Xc, e)[1, 1] + 1.5) < 1e-6, f'l8 s4 / quiz2: the central difference at the kink is -1.5 for step {e}')
# dW = dZ @ X.T: when does it run, and with what shape?
def wrong_dW(B, din, dout):
    try:
        return (rng.normal(size=(B, dout)) @ rng.normal(size=(B, din)).T).shape
    except ValueError:
        return None
check(wrong_dW(2, 2, 3) is None, 'l8 s5: with X 2 by 2 and dZ 2 by 3, dZ @ X.T fails')
sq = wrong_dW(16, 8, 8)
print(f'     l8 s5: square layer 8 by 8, batch 16: dZ @ X.T returns {sq}; W is (8, 8)')
check(wrong_dW(16, 8, 8) == (8, 8), 'EXPECTED_FAIL l8 s5 explain / summary.trap: with a square layer dZ @ X.T runs and has the shape of W (it is B by B, so it is silent only when the batch size also equals the width)')
check(wrong_dW(8, 8, 8) == (8, 8) and wrong_dW(16, 8, 8) == (16, 16), 'l8 s5 corrected: dZ @ X.T is B by B; it matches W only when batch size, fan-in and fan-out are all equal')
# layer norm backward
def ln_f(x_, g_, d_, eps=1e-5):
    xh = (x_ - x_.mean(-1, keepdims=True)) / np.sqrt(x_.var(-1, keepdims=True) + eps)
    return float((d_ * (xh * g_)).sum())
x_, g_, d_ = rng.normal(size=(3, 5)), rng.normal(size=5), rng.normal(size=(3, 5))
rs = 1 / np.sqrt(x_.var(-1, keepdims=True) + 1e-5); xh = (x_ - x_.mean(-1, keepdims=True)) * rs; dxh = d_ * g_
dx = rs * (dxh - dxh.mean(-1, keepdims=True) - xh * (dxh * xh).mean(-1, keepdims=True))
check(np.abs(dx - cd(lambda q_: ln_f(q_, g_, d_), x_)).max() < 1e-6 and np.abs(dx.sum(1)).max() < 1e-12, 'l8 s6: the layer-norm dx formula matches central differences and each row sums to 0')
check(np.abs(dxh * rs - cd(lambda q_: ln_f(q_, g_, d_), x_)).max() > 1e-2, 'l8 s6: treating mu and sigma as constants is wrong')
f5 = lambda v_: float(np.exp(5 * v_).sum())
one = (f5(np.array([1.0 + 1e-4])) - f5(np.array([1.0]))) / 1e-4
check(abs(one / (5 * math.exp(5)) - 1 - 1 / 4000) < 2e-5, 'l8 s8: a one-sided difference on exp(5x), step 1e-4, is off by 1 part in 4,000')
check(abs(sig(2.0) * (1 + 2 * (1 - sig(2.0))) - 1.0908) < 5e-5, 'l8 s10: SiLU slope at 2 is 1.0908')
# review-2 item 8: float32 with step 1e-6 against float64
def rel_err(dtype, e):
    r_ = np.random.default_rng(5)
    Wt = r_.normal(size=(6, 6)).astype(dtype); xt = r_.normal(size=6).astype(dtype)
    f = lambda Wm: dtype(np.tanh(Wm @ xt).sum())
    an = np.outer(1 - np.tanh(Wt @ xt) ** 2, xt)
    num = np.zeros_like(Wt)
    for i in np.ndindex(Wt.shape):
        P_, M_ = Wt.copy(), Wt.copy(); P_[i] += dtype(e); M_[i] -= dtype(e)
        num[i] = (f(P_) - f(M_)) / dtype(2 * e)
    return float(np.linalg.norm(num - an) / max(np.linalg.norm(num), np.linalg.norm(an)))
e32, e64 = rel_err(np.float32, 1e-6), rel_err(np.float64, 1e-6)
print(f'     review-2 item 8: gradient-check relative error, float32 {e32:.2e}, float64 {e64:.2e}')
check(e32 > 1e-3 and e64 < 1e-8, 'review-2 item 8: float32 with step 1e-6 gives errors of 1e-3 or worse on a correct pass; float64 about 1e-9 (relative error of the whole gradient)')
# problems-2 item 1 part 4: the relative error |a - b| / max(|a|, |b|)
rel = lambda a_, b_: abs(a_ - b_) / max(abs(a_), abs(b_))
check(rel(0.4117, 0.2058) < 1 and abs(rel(0.4117, 0.2058) - 0.5) < 1e-3, 'problems-2 item 1 part 4: relative error 0.50')
check(max(rel(a_, -a_) for a_ in (0.2058, 3.0)) <= 1, 'EXPECTED_FAIL problems-2 item 1 part 4 byKey.by-min: dividing by the larger keeps the error at most 1 (a sign error gives exactly 2)')
check(rel(0.2058, -0.2058) == 2 and all(rel(a_, b_) <= 1 for a_, b_ in rng.random((1000, 2))), 'problems-2 corrected: at most 1 for gradients of one sign, 2 for a sign flip')

# ------------------------------------------------------------------ level 3: the case
import csv
rows = list(csv.DictReader(open(os.path.join(ROOT, 'app', 'content', 'data', 'ai', 'ml-int-case-daily-mse.csv'))))
col = lambda w_, s_, c_: np.array([float(r_[c_]) for r_ in rows if r_['world'] == w_ and int(r_['seed']) == s_])
def paired(w_, s_):
    dd = col(w_, s_, 'mse_mlp') - col(w_, s_, 'mse_boost')
    return dd, dd.mean() / (dd.std(ddof=1) / math.sqrt(len(dd)))
def nw_t(xv, L):
    n = len(xv); e = xv - xv.mean(); s_ = e @ e / n
    for lag in range(1, L + 1):
        s_ += 2 * (1 - lag / (L + 1)) * (e[lag:] @ e[:-lag]) / n
    return xv.mean() / math.sqrt(s_ / n)
T_ = {k_: paired(*k_)[1] for k_ in (('A', 0), ('A', 1), ('B', 0), ('B', 1))}
check([round(T_[k_], 2) for k_ in T_] == [5.26, 5.53, -3.45, -1.91], 'l10 / l11: paired t values 5.26, 5.53, -3.45, -1.91')
dA = paired('A', 0)[0]
check(int((dA > 0).sum()) == 104 and abs(dA.mean() - 0.0414) < 5e-5, 'l10 s1: boosting has the lower error on 104 of 150 days, mean difference 0.0414')
r2 = lambda w_, s_, m_: 1 - col(w_, s_, 'mse_' + m_).sum() / col(w_, s_, 'var_y').sum()
check([round(r2('A', 0, m_), 4) for m_ in ('boost', 'mlp', 'ridge')] == [0.0386, 0.0282, 0.0231], 'l9 s1: world A seed 0 R^2 0.0386, 0.0282, 0.0231')
dB = paired('B', 1)[0]
hac5 = nw_t(dB, 5)
ac = [float(np.corrcoef(dB[l_:], dB[:-l_])[0, 1]) for l_ in range(1, 6)]
print(f'     l10 quiz4: world B seed 1 plain t {T_[("B", 1)]:.2f}, Newey-West (5 lags) t {hac5:.2f}; sample autocorrelations lags 1 to 5: {np.round(ac, 3)}')
check(round(hac5, 2) == -2.43, 'l10 quiz4: on world B seed 1 five Newey-West lags move t from -1.91 to -2.43')
# the direction taught: overlap makes the plain SE too small, so HAC should shrink |t|. Here |t| grows.
check(abs(hac5) < abs(T_[('B', 1)]), 'EXPECTED_FAIL l10 quiz4 explain: the worked example shows the correction the lesson describes (overlap makes the plain standard error too small); here the days are independent and |t| grows, by sampling noise in the HAC estimate')
# under independent days, how often does a 5-lag HAC move |t| by 0.5 or more, and what are the rejection rates?
big = rej_plain = rej_hac = 0
REPS = 4000
for _ in range(REPS):
    dd = rng.standard_t(5, 150) * 0.1
    tp = dd.mean() / (dd.std(ddof=1) / math.sqrt(150)); th = nw_t(dd, 5)
    big += abs(abs(th) - abs(tp)) >= 0.3; rej_plain += abs(tp) > 2; rej_hac += abs(th) > 2
print(f'     l10: independent days, n = 150: |t| > 2 plain {rej_plain / REPS:.3f}, HAC(5) {rej_hac / REPS:.3f}; HAC moves |t| by 0.3 or more in {big / REPS:.3f} of draws')
check(rej_plain / REPS < 0.065, 'l10 s2: with independent days the plain standard error is right (|t| > 2 in about 5% of null draws)')
check(rej_hac / REPS > rej_plain / REPS, 'l10 quiz4 corrected: on independent days HAC(5) with n = 150 rejects more often than the plain test, so the lag count must be fixed in advance')
# overlapping h-day labels: plain t over-rejects, HAC with h - 1 lags repairs most of it
def overlap_rej(h=5, n=150, reps=3000):
    rp = rh = 0
    for _ in range(reps):
        e = rng.normal(size=n + h - 1)
        dd = np.convolve(e, np.ones(h), 'valid')
        tp = dd.mean() / (dd.std(ddof=1) / math.sqrt(n))
        rp += abs(tp) > 2; rh += abs(nw_t(dd, h - 1)) > 2
    return rp / reps, rh / reps
rp, rh = overlap_rej()
print(f'     l10 quiz4: overlapping 5-day differences under the null: plain |t| > 2 in {rp:.3f}, Newey-West (4 lags) in {rh:.3f}')
check(rp > 0.25 and rh < rp / 2, 'l10 quiz4: with 5-day overlap the plain t over-rejects several times over; HAC with 4 lags removes most of it')
fac = math.sqrt(1 + 2 * sum((1 - k_ / 10) ** 2 for k_ in range(1, 10)))
check(abs(fac - 2.59) < 0.005 and abs(math.sqrt(1 + 2 * sum(1 - k_ / 10 for k_ in range(1, 10))) - math.sqrt(10)) < 1e-12, 'problems-3 item 1: Newey-West factor 2.59, full factor sqrt(10)')
# pooled rows against days when stocks share a daily shock (l10 s5, quiz2)
def pooled_rej(shock, reps=1500, days=60, stocks=50):
    rp = rd = 0
    for _ in range(reps):
        dd = shock * rng.normal(size=(days, 1)) + rng.normal(size=(days, stocks))
        tp = dd.mean() / (dd.std(ddof=1) / math.sqrt(dd.size))
        dm = dd.mean(1); td = dm.mean() / (dm.std(ddof=1) / math.sqrt(days))
        rp += abs(tp) > 2; rd += abs(td) > 2
    return rp / reps, rd / reps
pp_, pd_ = pooled_rej(0.5); ip_, id_ = pooled_rej(0.0)
print(f'     l10 s5: null rejection with a shared daily shock: pooled rows {pp_:.3f}, days {pd_:.3f}; without a shock: pooled {ip_:.3f}, days {id_:.3f}')
check(pp_ > 0.3 and pd_ < 0.08 and ip_ < 0.08, 'l10 s5 / quiz2: pooled stock-day rows over-reject when stocks share a daily shock; days as the unit do not; with independent rows pooling is valid')
# paired against two-sample on series that share market moves (l10 s8)
def power(reps=2000, n=250):
    pw_p = pw_2 = 0
    for _ in range(reps):
        mkt = rng.normal(size=n); a_ = mkt + 0.3 * rng.normal(size=n) + 0.05; b__ = mkt + 0.3 * rng.normal(size=n)
        dd = a_ - b__; pw_p += abs(dd.mean() / (dd.std(ddof=1) / math.sqrt(n))) > 2
        pw_2 += abs((a_.mean() - b__.mean()) / math.sqrt(a_.var(ddof=1) / n + b__.var(ddof=1) / n)) > 2
    return pw_p / reps, pw_2 / reps
pw_p, pw_2 = power()
check(pw_p > 0.4 and pw_2 < 0.1, f'l10 s8: on series sharing market moves the paired test has power {pw_p:.2f}, the two-sample test {pw_2:.2f}')
# best of twenty on one period (l9 s8)
best = np.array([rng.normal(size=(20, 150)).mean(1).max() / (1 / math.sqrt(150)) for _ in range(2000)])
check(best.mean() > 1.5, 'l9 s8: the best of twenty null variants on one period has a mean t near 1.9')
# l12 s3 and homework-3 item 2: seeds
check(math.ceil((2 * 0.004 / 0.003) ** 2) == 8 and math.ceil((2 * 0.003 / 0.002) ** 2) == 9, 'l12 s3 / quiz2: 8 and 9 seeds')
from scipy import stats
check(abs(stats.t.ppf(0.975, 7) - 2.365) < 5e-4 and abs(stats.t.ppf(0.975, 149) - 1.976) < 5e-4, 'l12 s3 / l10 s7: t quantiles 2.365 (7 df) and 1.976 (149 df)')
def seeds_to_decide(d_):
    d_ = np.asarray(d_, float)
    for k_ in range(2, len(d_) + 1):
        xk = d_[:k_]; sd = xk.std(ddof=1)
        if sd == 0:
            if xk.mean() != 0:
                return k_
            continue
        if abs(xk.mean()) / (sd / math.sqrt(k_)) >= 2:
            return k_
    return None
REPS = 20000
fp8 = np.mean([seeds_to_decide(rng.normal(size=8)) is not None for _ in range(REPS)])
fp2 = np.mean([seeds_to_decide(rng.normal(size=2)) is not None for _ in range(REPS)])
fpf = np.mean([abs(stats.ttest_1samp(rng.normal(size=8), 0).statistic) >= stats.t.ppf(0.975, 7) for _ in range(REPS)])
print(f'     homework-3 item 2: no true gap: seeds_to_decide "decides" within 2 seeds {fp2:.3f}, within 8 seeds {fp8:.3f}; fixed k = 8 with the t quantile {fpf:.3f}')
check(fp8 < 0.10, 'EXPECTED_FAIL homework-3 item 2 (seeds_to_decide, explain): adding seeds until |t| >= 2, with a maximum fixed in advance, is a sound rule (with no true gap it "decides" in about half of runs of up to 8 seeds, 30% at k = 2)')
check(0.27 < fp2 < 0.32 and fp8 > 0.4 and fpf < 0.06, 'homework-3 corrected: fixed k with the t quantile for k - 1 degrees of freedom holds 5%')
# problems-3 item 2: a stump on a slope
u_ = rng.uniform(-1, 1, 2_000_000); yv_ = 0.2 * u_ + 0.5 * rng.normal(size=u_.size)
def leaves_r2(m_):
    idx = np.minimum(((u_ + 1) / 2 * m_).astype(int), m_ - 1)
    means = np.bincount(idx, yv_) / np.bincount(idx)
    return 1 - ((yv_ - means[idx]) ** 2).sum() / ((yv_ - yv_.mean()) ** 2).sum()
orc = 1 - ((yv_ - 0.2 * u_) ** 2).sum() / ((yv_ - yv_.mean()) ** 2).sum()
check(abs(orc - 0.0506) < 0.001 and abs(leaves_r2(2) / orc - 0.75) < 0.02 and abs(leaves_r2(10) / orc - 0.99) < 0.02, 'problems-3 item 2: oracle 0.0506, a stump reaches 0.75 of it, 10 leaves 0.99')

# sklearn checks for the case: the settings the lesson names, on the lesson's generator
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
def panel(world, seed, assets=100, days=500, p=8):
    r_ = np.random.default_rng(seed)
    Xp = r_.standard_normal((days, assets, p))
    if world == 'A':
        sg = 0.6 * ((Xp[..., 0] > 0.8).astype(float) - (Xp[..., 1] < -0.8).astype(float)) * ((Xp[..., 0] > 0.8) | (Xp[..., 1] < -0.8))
        sg = sg + 0.4 * (Xp[..., 0] > 0.8) * (Xp[..., 1] > 0.5)
        noise = r_.standard_t(3, (days, assets)) / np.sqrt(3)
    else:
        w_ = r_.standard_normal(p); w_ /= np.linalg.norm(w_)
        uu = Xp @ w_; vv = Xp @ np.roll(w_, 3)
        sg = 0.5 * np.tanh(1.5 * uu) + 0.15 * uu * vv
        noise = r_.standard_normal((days, assets))
    return Xp, sg + 5.0 * noise * np.std(sg), sg
def fit_boost(world, seed, assets, days):
    Xp, yp, sg = panel(world, seed, assets, days)
    nt = days * 3 // 10; ntr = days - nt
    Xtr, ytr, Xte, yte = Xp[:ntr].reshape(-1, 8), yp[:ntr].ravel(), Xp[ntr:].reshape(-1, 8), yp[ntr:].ravel()
    sst = ((yte - yte.mean()) ** 2).sum(); r2_ = lambda p_: float(1 - ((yte - p_) ** 2).sum() / sst)
    hb = HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, random_state=0).fit(Xtr, ytr)
    return hb, r2_(hb.predict(Xte)), r2_(Ridge(alpha=1.0).fit(Xtr, ytr).predict(Xte)), r2_(sg[ntr:].ravel()), len(ytr)
hb_big, r_big, _, o_big, n_big = fit_boost('A', 0, 100, 500)
hb_small, r_small, rr_small, o_small, n_small = fit_boost('B', 0, 20, 200)
print(f'     l9: boosting rounds actually run: main panel ({n_big} rows) {hb_big.n_iter_}, early stopping {hb_big.do_early_stopping_}; small panel ({n_small} rows) {hb_small.n_iter_}, early stopping {hb_small.do_early_stopping_}')
check(abs(r_big - 0.0386) < 5e-4 and abs(o_big - 0.0411) < 5e-4, 'l9 s1: world A seed 0 boosting 0.0386, oracle 0.0411, reproduced from the generator')
check(abs(r_small + 0.029) < 1e-3 and abs(rr_small - 0.0222) < 5e-4 and abs(o_small - 0.0342) < 5e-4, 'l9 s6 / l11 s8: small panel boosting -0.029, ridge 0.0222, oracle 0.0342')
check(hb_big.n_iter_ == 200 and hb_small.n_iter_ == 200 and not hb_big.do_early_stopping_,
      'EXPECTED_FAIL l9 s6 prose "the same three models": boosting runs the same 200 rounds on both panels (scikit-learn turns early stopping on above 10,000 rows, so the main panel stops early and the small one does not)')
check(hb_big.do_early_stopping_ and not hb_small.do_early_stopping_ and hb_big.n_iter_ < 200 and hb_small.n_iter_ == 200, 'l9 s6 corrected: early stopping is on for the 35,000-row panel and off for the 2,800-row one')
# can a model beat the oracle on a finite test set? ridge against the oracle on small world-B panels
beat = 0
NS = 300
for s in range(NS):
    Xp, yp, sg = panel('B', 1000 + s, 20, 60)
    Xtr, ytr, Xte, yte = Xp[:42].reshape(-1, 8), yp[:42].ravel(), Xp[42:].reshape(-1, 8), yp[42:].ravel()
    sst = ((yte - yte.mean()) ** 2).sum()
    beat += ((yte - Ridge(alpha=1.0).fit(Xtr, ytr).predict(Xte)) ** 2).sum() < ((yte - sg[42:].ravel()) ** 2).sum()
print(f'     l9 s1: ridge beats the oracle on the test days in {beat / NS:.3f} of {NS} small panels')
check(beat == 0, 'EXPECTED_FAIL l9 s1 byKey.inverse / quiz3 explain: a model cannot beat the oracle on a test set (true on average only; on a finite test set it happens)')
check(beat > 0, 'l9 s1 hint (correct): no model beats the oracle on average, but on a finite test set one can')

print()
expected = [f for f in FAILS if f.startswith('EXPECTED_FAIL')]
other = [f for f in FAILS if not f.startswith('EXPECTED_FAIL')]
print(f'{len(expected)} expected failures (findings), {len(other)} unexpected failures')
sys.exit(1 if FAILS else 0)
