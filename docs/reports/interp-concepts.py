"""Concept checks for the blind audit of `interp` levels 1 to 4 (audit interp-1-4, round 1).

Each check names the ledger rows it backs (docs/reports/audit-interp-1-4-ledger.md). The script exits 0 only when
every check passes. A check that fails because the content is wrong stays failing and is a finding in
docs/reviews/audit-interp-1-4.md. NOTE lines record content that is imprecise or misleading but not false as stated;
they print the measured figure and do not fail the run.

Run from the repo root, one BLAS thread:
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 <venv>/bin/python docs/reports/interp-concepts.py
NumPy only (the venv of docs/briefs/ai-wave-ao.md). About 30 s.
"""
import math
import os
import sys
import warnings

import numpy as np

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "app", "content", "data", "ai")
sys.path.insert(0, DATA)
os.chdir(DATA)

import gpt_ops_l2 as G  # noqa: E402
import interp_ops_l1 as I1  # noqa: E402
import interp_ops_l2 as I2  # noqa: E402
import interp_ops_l3 as I3  # noqa: E402
import interp_ops_l4 as I4  # noqa: E402

rng = np.random.default_rng(20261201)
FAILS, NOTES, N = [], [], 0


def check(name, ok, detail=""):
    global N
    N += 1
    if not ok:
        FAILS.append(name)
    print(("ok   " if ok else "FAIL ") + name + ((" | " + detail) if detail else ""))


def note(name, detail):
    NOTES.append(name)
    print("NOTE " + name + " | " + detail)


def softmax(z):
    z = z - z.max(-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(-1, keepdims=True)


def ln_plain(x):
    x = np.asarray(x, dtype=float)
    return (x - x.mean()) / x.std()


# ================================================================ Level 1: stream, lens, attribution
W = I1.load_tiny_gpt()
text = open("tiny-shakespeare.txt").read()
X, Y = I1.held_out(text)
C = G.forward_cache(W, X)
names, vecs = I1.stream_parts(W, X, C)

check("L1:stream-sum", len(names) == 14 and float(np.abs(sum(vecs) - C["h1.post"]).max()) < 1e-9,
      "14 named writes add to the final residual on 1,984 positions")

# a layer norm does not split over a sum, but centring does (l1 s7, quiz q3)
a, b = np.array([1.0, 0, 0]), np.array([0, 2.0, 0])
check("L1:ln-not-additive", np.allclose(ln_plain(a + b), [0, 1.2247, -1.2247], atol=1e-4)
      and np.allclose(ln_plain(a) + ln_plain(b), [0.7071, 0.7071, -1.4142], atol=1e-4)
      and np.allclose((a - a.mean()) + (b - b.mean()), (a + b) - (a + b).mean()))
bad = 0
for _ in range(20000):
    u, v = rng.normal(size=6), rng.normal(size=6)
    bad += np.allclose(ln_plain(u + v), ln_plain(u) + ln_plain(v), atol=1e-6)
check("L1:ln-never-additive-random", bad == 0, "0 of 20,000 random pairs have LN(u + v) = LN(u) + LN(v)")

# the lens on the final residual is the model; the curve; no-norm reading (l2)
lg = I1.lens_logits(C["h1.post"], W["lnf_g"], W["lnf_b"], W["head_w"], W["head_b"])
check("L1:lens-last-is-model", float(np.abs(lg - C["logits"]).max()) < 1e-9)
curve = I1.lens_curve(W, C, Y)
check("L1:lens-curve", np.allclose(curve, [0.1027, 0.2815, 0.3550], atol=5e-4), str(np.round(curve, 4)))
stages = [C["x0"], C["h0.post"], C["h1.post"]]
nonorm = [float(np.take_along_axis(softmax(r @ W["head_w"] + W["head_b"]), Y[..., None], -1).mean()) for r in stages]
lens_len = [float(np.linalg.norm(r, axis=-1).mean()) for r in stages]
check("L1:no-norm-lens", np.allclose(nonorm, [0.023, 0.105, 0.158], atol=2e-3)
      and np.allclose(lens_len, [1.24, 3.68, 6.20], atol=0.02) and nonorm[0] / curve[0] < min(nonorm[1] / curve[1], nonorm[2] / curve[2]),
      f"no-norm {np.round(nonorm, 3)}, lengths {np.round(lens_len, 2)}")
p0 = softmax(C["x0"] @ W["head_w"] + W["head_b"])
perp = float(np.exp(-(p0 * np.log(p0)).sum(-1)).mean())
note("L1:no-norm-flatness", f"no-norm reading after the embedding: mean perplexity {perp:.1f} of 65, mean top chance {p0.max(-1).mean():.3f} "
     "(l2 s6 hint 'chances near 1/65 for every character')")
# softmax shift invariance (l3 s5)
z = rng.normal(size=(1000, 65))
check("L1:softmax-shift", np.allclose(softmax(z), softmax(z + rng.normal(size=(1000, 1)))))
# tied head: a token's own embedding scores highest (l2 s7), tried on the tiny GPT's own embedding as a tied head
E = W["wte"]
own = float(((E @ E.T).argmax(1) == np.arange(len(E))).mean())
note("L1:tied-head", f"with W_U = W_E^T on this embedding, {own:.3f} of the 65 tokens score themselves highest (the lesson says 'mostly')")

# direct logit attribution: exact with one frozen divisor, broken with per-part divisors (l3)
M, S_ = G.encode("M")[0], G.encode("S")[0]
t = 10
parts = np.stack([v[0, t] for v in vecs])
sc = float(I1.final_scale(C["h1.post"])[0, t, 0])
wd = W["head_w"][:, M] - W["head_w"][:, S_]
contrib = I1.direct_attribution(parts, sc, W["lnf_g"], wd)
bias = float(W["lnf_b"] @ wd + W["head_b"][M] - W["head_b"][S_])
ld = float(C["logits"][0, t, M] - C["logits"][0, t, S_])
check("L1:dla-exact", abs(contrib.sum() + bias - ld) < 1e-9 and abs(sc - 0.5476) < 1e-4 and abs(ld - 2.8341) < 1e-4,
      f"parts {contrib.sum():.4f} + bias {bias:.4f} = {ld:.4f}")
cen = parts - parts.mean(-1, keepdims=True)
own_scale = np.sqrt((cen ** 2).mean(-1, keepdims=True) + 1e-5)
check("L1:dla-per-part-breaks", abs(float(((W["lnf_g"] * cen / own_scale) @ wd).sum()) + bias - ld) > 1.0)


def gpt_logits_zero_head(ids, layer, head, n_head=4):
    """Logits of one window with one head's output set to 0 at every position."""
    x = W["wte"][ids] + W["wpe"][:len(ids)]
    for i in range(2):
        zz = I4._attn_z(W, x, i, n_head)
        if i == layer:
            dh = x.shape[1] // n_head
            zz[:, head * dh:(head + 1) * dh] = 0.0
        x = I4._block(W, x, i, zz, n_head)
    return I4._ln(x, W["lnf_g"], W["lnf_b"]) @ W["head_w"] + W["head_b"]


def ms(z):
    return float(z[t, M] - z[t, S_])


fall_l0h2 = ld - ms(gpt_logits_zero_head(X[0], 0, 2))
fall_l1h0 = ld - ms(gpt_logits_zero_head(X[0], 1, 0))
check("L1:direct-is-not-total", abs(contrib[4] + 0.21) < 0.005 and abs(fall_l0h2 - 2.05) < 0.01,
      f"L0H2 direct {contrib[4]:.2f}, fall when zeroed {fall_l0h2:.2f}")
check("L1:l1h0-reverse", abs(contrib[8] + 0.82) < 0.005 and abs(fall_l1h0 + 0.06) < 0.01,
      f"L1H0 direct {contrib[8]:.2f}; zeroing it changes M - S by {-fall_l1h0:+.2f} (fall {fall_l1h0:+.2f})")
if fall_l1h0 < 0:
    note("L1:l1h0-wording", f"zeroing L1H0 RAISES M - S by {-fall_l1h0:.2f}: l3 s7 explain says it 'moves the difference by only -0.06'; "
         "the table column is a fall, so -0.06 is a rise of 0.06")

# problems-1 p-frozen-divisor: zeroing a late write changes the divisor
emb, mlp, head = np.array([1.0, 0, 2]), np.array([2.0, -1, -1]), np.array([0.0, 3, 0])
w3 = np.array([2.0, -1, 0])
full = emb + mlp + head
s3 = full.std()
d3 = [float(((p - p.mean()) / s3) @ w3) for p in (emb, mlp, head)]
gone = emb + mlp
check("L1:frozen-divisor-problem", np.allclose(d3, [1.2247, 6.1237, -4.8990], atol=1e-4)
      and abs(sum(d3) + 0.25 - 2.6995) < 1e-4 and abs(float(ln_plain(gone) @ w3) + 0.25 - 3.9242) < 1e-4
      and abs(gone.std() / s3 - 2.0) < 1e-9)

# ================================================================ Level 2: attention circuits
model = I2.load_induction()
seqs = I2.induction_seqs(1, 200)
n_par = model["W_E"].size + model["W_pos"].size + model["W_U"].size + sum(h[k].size for l in model["layers"] for h in l for k in h)
check("L2:param-count", n_par == 11900 and math.factorial(10) // 2 == 1814400)
first, second = I2.half_losses(model, seqs)
f5, s5 = I2.half_losses(model, I2.induction_seqs(5, 200))
check("L2:icl-score", abs(second - first + 2.434) < 1e-3 and abs(s5 - second) < 5e-4, f"seed 1: {first:.4f}, {second:.4f}; seed 5: {f5:.4f}, {s5:.4f}")
caches = [I2.run_model(model, q)[1] for q in seqs]
ind = np.mean([np.mean([c["pattern"][(1, 0)][i, i - 7] for i in range(9, 17)]) for c in caches])
prev = np.mean([np.mean([c["pattern"][(0, 0)][i, i - 1] for i in range(1, 17)]) for c in caches])
check("L2:rule-scores", abs(ind - 0.8605) < 1e-3 and abs(prev - 0.9968) < 1e-3, f"induction {ind:.4f}, previous {prev:.4f}")
# the pattern of L0H0 does not depend on the tokens (l6 s6)
gap = max(float(np.abs(caches[0]["pattern"][(0, 0)] - c["pattern"][(0, 0)]).max()) for c in caches[1:20])
check("L2:positional-pattern", gap < 0.01, f"largest gap in any L0H0 weight over 20 sequences: {gap:.4f}")

# composition scores (l8): definitions and the random baseline 1/sqrt(n)
ov, qk = I2.ov_circuit, I2.qk_circuit
L0, L1 = model["layers"]
kc = I2.composition_score(ov(L0[0]), qk(L1[0]).T)
check("L2:k-composition", abs(kc - 0.2678) < 1e-3 and abs(I2.composition_score(ov(L0[1]), qk(L1[0])) - 0.2836) < 1e-3, f"{kc:.4f}")
# K-composition is OV QK^T: the key side of r_q QK r_k^T with r_k = x OV
xq, xk = rng.normal(size=50), rng.normal(size=50)
check("L2:k-comp-algebra", abs(float(xq @ qk(L1[0]) @ (xk @ ov(L0[0]))) - float(xk @ (ov(L0[0]) @ qk(L1[0]).T) @ xq)) < 1e-9)
for n in (50, 25):
    sc_ = [I2.composition_score(rng.normal(size=(n, n)), rng.normal(size=(n, n))) for _ in range(400)]
    se = np.std(sc_) / 20
    check(f"L2:random-baseline-{n}", abs(np.mean(sc_) - 1 / math.sqrt(n)) < max(4 * se, 0.002), f"mean {np.mean(sc_):.4f} against {1 / math.sqrt(n):.4f}")
lowrank = [I2.composition_score(rng.normal(size=(50, 11)) @ rng.normal(size=(11, 50)), rng.normal(size=(50, 17)) @ rng.normal(size=(17, 50)))
           for _ in range(400)]
note("L2:low-rank-baseline", f"random rank-11 and rank-17 products in 50 dimensions (the shape of this model's OV and QK) score {np.mean(lowrank):.4f}, "
     f"against {1 / math.sqrt(50):.4f} for full-rank Gaussians")
P11 = np.zeros((50, 50))
P11[np.arange(11), np.arange(28, 39)] = 1.0
Q11 = np.zeros((50, 50))
Q11[np.arange(28, 39), np.arange(39, 50)] = 1.0
check("L2:slot-map-score", abs(I2.composition_score(P11, Q11) - 1 / math.sqrt(11)) < 1e-12
      and abs(I2.composition_score(np.eye(9), np.eye(9)) - 1 / 3) < 1e-12)

# l7 s6, s0, homework-2 i1, problems-2: "no head can lower the loss at position 8", "nothing reveals the first token of the repeat".
# In these sequences the repeat ALWAYS starts at position 9 with the token of position 1. One extra positional head does it.
losses = np.array([I2.token_losses(I2.run_model(model, q)[0], q) for q in seqs])
c2 = 12.0
extra = []
for q in seqs:
    logits, cache = I2.run_model(model, q)
    r0 = cache["resid"][0]
    qv = np.sqrt(c2) * r0[:, 11 + 8]            # query: am I at position 8?
    kv = np.sqrt(c2) * r0[:, 11 + 1]            # key: am I position 1?
    s = np.outer(qv, kv) + np.triu(np.full((17, 17), -np.inf), 1)
    att = softmax(s)
    out = np.zeros((17, 50))
    out[:, 39:49] = att @ r0[:, 0:10]           # OV: token slot to output slot
    extra.append(I2.token_losses((cache["resid"][-1] + out) @ model["W_U"], q))
extra = np.array(extra)
check("L2:position-8-is-predictable", losses[:, 8].mean() > 2.3 and extra[:, 8].mean() < 0.05 and abs(extra[:, 9:].mean() - losses[:, 9:].mean()) < 0.01,
      f"loss at position 8: {losses[:, 8].mean():.4f} as built, {extra[:, 8].mean():.4f} with one added positional head; "
      f"second half {extra[:, 9:].mean():.4f}")
note("L2:position-8", "l7 s6 keyed 'why can no head lower the loss at position 8': true for repeats of unknown length, not for these "
     "fixed-length sequences (check above). Fix pass: re-keyed to the induction circuit, which has no earlier copy of the token at 8")
ideal_first = float(np.mean([math.log(10 - k) for k in range(8)]))
note("L2:first-half-floor", f"a predictor that knows the 8 tokens are distinct pays ln(10 - k): mean {ideal_first:.4f} nats over the first half, "
     f"against ln 10 = {math.log(10):.4f} (uniform) and the built model's {first:.4f}")
# homework-2 i3: the BOS resting place
check("L2:bos-sink", abs(math.exp(8) / (math.exp(8) + math.exp(4) + 7) - 0.9798) < 1e-4 and math.exp(4) / (math.exp(4) + 8) > 0.85)

# ================================================================ Level 3: superposition and sparse autoencoders
ang = np.deg2rad(90 + 72 * np.arange(5))
P5 = np.stack([np.cos(ang), np.sin(ang)])
check("L3:pentagon-geometry", np.allclose(sorted(set(np.round((P5.T @ P5)[0, 1:], 6))), [-0.809017, 0.309017])
      and np.allclose(I3.feature_dimensionality(P5), 0.4))
hexa = np.stack([np.cos(np.deg2rad(60 * np.arange(6))), np.sin(np.deg2rad(60 * np.arange(6)))])
check("L3:dimensionality-sums-to-m", np.allclose(I3.feature_dimensionality(hexa), 1 / 3) and abs(I3.feature_dimensionality(hexa).sum() - 2) < 1e-9
      and np.allclose(I3.feature_dimensionality(np.array([[1.0, -1.0]])), 0.5))
toy = I3.load_toy()
IMP = 0.9 ** np.arange(5)
counts = [I3.count_represented(toy[S][0]) for S in (0.0, 0.7, 0.9, 0.97, 0.99)]
check("L3:counts-by-sparsity", counts == [2, 4, 5, 5, 5], str(counts))
D07 = I3.feature_dimensionality(toy[0.7][0])
D09 = I3.feature_dimensionality(toy[0.9][0])
check("L3:pairs-then-pentagon", np.allclose(np.delete(D07, 3), 0.5, atol=0.02) and D07[3] < 0.01 and np.allclose(D09, 0.4, atol=0.015),
      f"S 0.7: {np.round(D07, 3)}; S 0.9: {np.round(D09, 3)}")
loss09 = I3.toy_eval_loss(*toy[0.9], 0.9, IMP)
zero_loss = I3.toy_eval_loss(np.zeros((2, 5)), np.zeros(5), 0.9, IMP)
check("L3:do-nothing-baseline", abs(zero_loss - 0.1 * IMP.sum() / 3) < 1e-3 and abs(loss09 - 0.0214) < 5e-4 and abs(1 - loss09 / zero_loss - 0.84) < 0.01,
      f"zero model {zero_loss:.4f}, pentagon {loss09:.4f}")
# the best constant for a dropped feature is its mean (l11 s7, problems-3 hexagon)
xs = rng.random(400000)
cs = np.linspace(0, 1, 101)
check("L3:best-constant-is-mean", abs(cs[np.argmin([((xs - c) ** 2).mean() for c in cs])] - 0.5) < 0.011
      and abs(((xs - 0.5) ** 2).mean() - 1 / 12) < 1e-3 and abs((xs ** 2).mean() - 1 / 3) < 2e-3)
x7 = xs * (rng.random(400000) < 0.1)
check("L3:sparse-constant", abs(x7.mean() - 0.05) < 1e-3 and abs(0.5 * x7.var() - 0.0154) < 3e-4)
# S = 0: two stored, three dropped at their means
check("L3:dense-loss", abs(I3.toy_eval_loss(*toy[0.0], 0.0, IMP) - (0.81 + 0.729 + 0.6561) / 12) < 2e-3)

# With a ReLU, which leaks cost when ONE feature is on? (l9 "worst interference: the most negative dot product"; l10 s9; l11 s1)
Wp, bp = toy[0.9]
G5 = Wp.T @ Wp
leak_pos, leak_neg = [], []
for i in range(5):
    xi = np.zeros((1, 5))
    xi[0, i] = 1.0
    o = I3.toy_forward(Wp, bp, xi)[0]
    for j in range(5):
        if j != i:
            (leak_pos if G5[i, j] > 0 else leak_neg).append(o[j])
check("L3:relu-zeroes-negative-leaks", max(leak_neg) == 0.0 and min(leak_pos) > 0.05,
      f"one feature on at 1 in the trained pentagon: outputs on the 144-degree features {np.round(leak_neg, 3)}, on the 72-degree ones {np.round(leak_pos, 3)}")
Wa = np.array([[1.0, -1.0]])        # an antipodal pair in one dimension, bias 0
xa = I3.toy_batch(np.random.default_rng(3), 200000, 2, 0.7)
la = float(np.mean(np.sum((I3.toy_forward(Wa, np.zeros(2), xa) - xa) ** 2, 1)))
both = (xa > 0).all(1)
lboth = float(np.mean(np.sum((I3.toy_forward(Wa, np.zeros(2), xa[both]) - xa[both]) ** 2, 1)))
check("L3:antipodal-pair-costs-only-on-collisions", abs(la - both.mean() * lboth) < 1e-12 and both.mean() < 0.1,
      f"antipodal pair, S 0.7: loss {la:.4f}, all of it from the {both.mean():.3f} of inputs with both on")
note("L3:worst-interference", "l9 s1, s7 and quiz q1 and review-3 i0 call the most negative dot product the 'worst' interference; with the model's ReLU "
     "a negative leak is zeroed for free and the positive 0.309 is the one that needs a bias (two checks above, and l11 s1's own explain)")

# a linear autoencoder keeps at most m directions (l10 s9): closed form for x' = W^T W x + b
xb = I3.toy_batch(np.random.default_rng(5), 200000, 5, 0.9)
mu = xb.mean(0)
cov = np.cov((xb - mu).T * np.sqrt(IMP)[:, None])       # importance-weighted problem, solved in sqrt(I) coordinates as an upper bound on quality
ev = np.sort(np.linalg.eigvalsh(cov))[::-1]
lin_floor = float(ev[2:].sum())
check("L3:linear-keeps-two", lin_floor > 3 * loss09, f"best rank-2 linear map with any bias leaves at least {lin_floor:.4f}; the ReLU pentagon reaches {loss09:.4f}")

# training reproduces the arrangement (l10 s7)
Wt, bt, _ = I3.train_toy(5, 2, 0.9, IMP, 1000, 256, 0.01, 4)
check("L3:train-toy", I3.count_represented(Wt) == 5 and I3.toy_eval_loss(Wt, bt, 0.9, IMP, 99, 20000) < 0.025)

# sparse autoencoder: the penalty trade-off (l12 s6, review-3 i7) and scale dodge (l12 s8, quiz q2)
WT = toy[0.9][0]
Hh = I3.toy_batch(np.random.default_rng(42), 50000, 5, 0.9) @ WT.T


def sae_stats(P):
    f = I3.sae_encode(Hh, P[0], P[1], P[3])
    err = float(np.mean(np.sum((I3.sae_decode(f, P[2], P[3]) - Hh) ** 2, 1)))
    return err, float((f > 0).sum(1).mean()), I3.mean_max_cosine(WT, P[2]), int((f.max(0) <= 0).sum())


sup = sae_stats(I3.load_sae())
check("L3:supplied-sae", abs(sup[0] - 0.0179) < 5e-4 and abs(sup[1] - 0.524) < 0.01 and abs(sup[2] - 0.9959) < 1e-4 and sup[3] == 0,
      f"error {sup[0]:.4f}, active {sup[1]:.3f}, cosine {sup[2]:.4f}")
big = [sae_stats(I3.train_sae(WT, 0.9, 5, 0.3, 3000, 1024, 0.003, s)[0]) for s in range(4)]
small = [sae_stats(I3.train_sae(WT, 0.9, 5, 0.03, 3000, 1024, 0.003, s)[0]) for s in range(2)]
check("L3:penalty-trade-off", max(s[0] for s in small) < min(b[0] for b in big) / 20 and max(s[2] for s in small) < max(b[2] for b in big)
      and min(s[1] for s in small) > sup[1],
      f"lambda 0.03: error {[round(s[0], 4) for s in small]}, cosine {[round(s[2], 3) for s in small]}, active {[round(s[1], 2) for s in small]}; "
      f"lambda 0.3 cosines {[round(b[2], 4) for b in big]}")
P = I3.load_sae()
f1 = I3.sae_encode(Hh[:1000], P[0], P[1], P[3])
check("L3:scale-dodge", np.allclose(I3.sae_decode(f1 / 2, 2 * P[2], P[3]), I3.sae_decode(f1, P[2], P[3])) and abs((f1 / 2).sum() - f1.sum() / 2) < 1e-9)
dead = {lam: [sae_stats(I3.train_sae(WT, 0.9, 20, lam, 3000, 1024, 0.003, s)[0])[3] for s in range(2)] for lam in (0.03, 0.3, 10.0)}
check("L3:dead-with-strong-penalty", min(dead[10.0]) > max(dead[0.3]) > max(dead[0.03]),
      f"dead latents of 20, two seeds each: lambda 0.03 {dead[0.03]}, 0.3 {dead[0.3]}, 10 {dead[10.0]}")

# ================================================================ Level 4: ablation and patching
full_loss = I4.second_half_loss(model, seqs)
zero = I4.ablation_table(model, seqs, "zero")
mean = I4.ablation_table(model, seqs, "mean")
check("L4:ablation-table", np.allclose([zero[k] for k in I4.HEADS], [2.4034, 0.0046, 2.3530, 0.0101], atol=2e-4)
      and np.allclose([mean[(0, 0)], mean[(1, 0)]], [2.3936, 2.3646], atol=2e-4) and zero[(0, 1)] < full_loss,
      f"full {full_loss:.4f}; zero {[round(zero[k], 4) for k in I4.HEADS]}")
outs = [I2.run_model(model, q)[1]["out"][(0, 0)] for q in seqs]
res = []
for i, q in enumerate(seqs):
    src = outs[(i + 1) % len(seqs)]
    res.append(I2.token_losses(I2.run_model(model, q, lambda l, h, o: src if (l, h) == (0, 0) else None)[0], q)[9:].mean())
check("L4:baseline-matters", abs(np.mean(res) - 5.67) < 0.01 and np.mean(res) > zero[(0, 0)] > mean[(0, 0)], f"resample ablation of L0H0: {np.mean(res):.4f}")
pairs = I4.patching_pairs()
shares, ldc, ldx = I4.patching_table(model, pairs)
check("L4:patching-table", abs(shares[(1, 0)] - 1) < 1e-3 and abs(shares[(0, 0)] - 0.5083) < 1e-3 and abs(ldc - 6.8453) < 1e-3 and abs(ldx + 7.0393) < 1e-3,
      str({k: round(v, 4) for k, v in shares.items()}))
per = []
tok8 = []
for clean, corrupt, tt, oo in pairs:
    a_, b_ = I4.logit_diff(I2.run_model(model, clean)[0], tt, oo), I4.logit_diff(I2.run_model(model, corrupt)[0], tt, oo)
    per.append(I4.share_recovered(a_, b_, I4.logit_diff(I4.patch_head(model, clean, corrupt, 0, 0), tt, oo)))
    tok8.append("clean" if corrupt[8] == tt else "corrupt" if corrupt[8] == oo else "neither")
per = np.array(per)
check("L4:half-is-not-half-important", tok8.count("neither") == 67 and tok8.count("clean") == 16 and tok8.count("corrupt") == 17
      and int(((per > 0.25) & (per < 0.75)).sum()) == 67 and zero[(0, 0)] > zero[(1, 0)],
      f"token at position 8 of the corrupted run: {tok8.count('neither')} neither, {tok8.count('clean')} clean answer, {tok8.count('corrupt')} corrupted answer")
rev = np.mean([I4.logit_diff(I4.reverse_patch(model, c_, x_, 1, 0), t_, o_) for c_, x_, t_, o_ in pairs])
check("L4:reverse-patch", abs(rev + 7.0397) < 1e-3)
# residual sweep on the tiny GPT: the exact cells (l15 s3, quiz q1, review-4 i6)
clean = G.encode("ht.\n\nGLOUCESTER:\nHow now, my lor")
corrupt = G.encode("ht.\n\nGLOUCESTER:\nHow now, my for")
dd, sp = G.encode("d")[0], G.encode(" ")[0]
scl, sxl = I4.gpt_stages(W, clean), I4.gpt_stages(W, corrupt)


def ldl(zz):
    return float(zz[-1, dd] - zz[-1, sp])


lc_, lx_ = ldl(I4.gpt_finish(W, scl[0], 0)), ldl(I4.gpt_finish(W, sxl[0], 0))
grid = np.zeros((3, 32))
for s_i in range(3):
    for p_i in range(32):
        xx = sxl[s_i].copy()
        xx[p_i] = scl[s_i][p_i]
        grid[s_i, p_i] = (ldl(I4.gpt_finish(W, xx, s_i)) - lx_) / (lc_ - lx_)
check("L4:sweep-exact-cells", abs(grid[0, 29] - 1) < 1e-9 and abs(grid[2, 31] - 1) < 1e-9 and float(np.abs(grid[:, :29]).max()) < 1e-12
      and abs(grid[0, 30]) < 1e-12 and abs(grid[0, 31]) < 1e-12 and abs(grid[1, 31] - 0.9985) < 1e-3 and abs(grid[1, 29] - 0.0036) < 1e-3,
      f"after block 0: {np.round(grid[1, 29:], 4)}")
hs = [float((ldl(I4.gpt_patch_head(W, clean, corrupt, 0, h_)) - lx_) / (lc_ - lx_)) for h_ in range(4)]
check("L4:head-shares-need-not-add", np.allclose(hs, [0.0658, 0.7294, 0.0455, 0.0014], atol=2e-4) and abs(sum(hs) - 0.8421) < 5e-4, str(np.round(hs, 4)))

print(f"\n{N} checks, {len(FAILS)} failing, {len(NOTES)} notes")
if FAILS:
    print("FAILING: " + ", ".join(FAILS))
sys.exit(1 if FAILS else 0)
