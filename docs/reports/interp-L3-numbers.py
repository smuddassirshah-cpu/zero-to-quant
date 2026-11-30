"""Train the toy models of superposition and the sparse autoencoder, check app/content/data/ai/interp-toy-sparsity.json and
interp-sae-pentagon.json byte for byte, and recompute every number stated in interp level 3 (Superposition and sparse
autoencoders) from the rounded files.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only interp-L3
(NumPy only; about a minute; strict coverage; prints ALL AGREE and exits 0 when every check passes). `--write` rewrites both files.

Toy model (Elhage et al. 2022): n = 5, m = 2, importance 0.9^i, S in 0, 0.7, 0.9, 0.97, 0.99; interp_ops_l3.train_toy with Adam at
0.01, batch 1024, 4,000 steps, seeds 0 to 3; the kept seed has the lowest loss on 200,000 samples from default_rng(99).
Sparse autoencoder: 5 latents on h = x W^T from the kept S = 0.9 model as rounded in the file; lambda 0.3, Adam 0.003, batch 1024,
3,000 steps, seeds 0 to 3; the kept seed has the lowest autoencoder loss on 50,000 held-out h from default_rng(42).
Numbers are kept to 6 significant figures. Second methods: central differences for every gradient, per-pair loops for cosines and
dimensionalities, closed forms where they exist, a second seed for trained results. Exact figures are stated only for short
seeded runs (a few steps); trained results are stated to 3 or 4 places and tested by thresholds.
"""
import json
import math
import os
import shutil
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
TOYF, SAEF = os.path.join(DATA, 'interp-toy-sparsity.json'), os.path.join(DATA, 'interp-sae-pentagon.json')
sys.path.insert(0, os.path.join(APP, 'tools'))
sys.path.insert(0, DATA)
import interp_ops_l3 as I3  # noqa: E402

n, m = 5, 2
IMP = 0.9 ** np.arange(n)
SPARS = [0.0, 0.7, 0.9, 0.97, 0.99]


def sig6(a):
    return [sig6(x) for x in a] if np.ndim(a) > 0 else float(f'{float(a):.6g}')


TOY_RUNS = {}
for S in SPARS:
    for seed in range(4):
        W, b, _ = I3.train_toy(n, m, S, IMP, 4000, 1024, 0.01, seed)
        TOY_RUNS[(S, seed)] = (W, b, I3.toy_eval_loss(W, b, S, IMP))
KEPT = {S: min(range(4), key=lambda s: TOY_RUNS[(S, s)][2]) for S in SPARS}
toy_doc = {'about': 'Toy models of superposition, n 5, m 2, importance 0.9^i; best of seeds 0-3 by the loss on 200,000 samples from default_rng(99)',
           'models': [{'S': S, 'seed': KEPT[S], 'W': sig6(TOY_RUNS[(S, KEPT[S])][0]), 'b': sig6(TOY_RUNS[(S, KEPT[S])][1]),
                       'loss': float(f'{TOY_RUNS[(S, KEPT[S])][2]:.6g}')} for S in SPARS]}
TOY_TEXT = json.dumps(toy_doc, separators=(',', ':')) + '\n'
WT = np.array(toy_doc['models'][2]['W'])          # the rounded S = 0.9 model
HV = I3.toy_batch(np.random.default_rng(42), 50000, n, 0.9) @ WT.T


def sae_held(P, lam=0.3):
    f = I3.sae_encode(HV, P[0], P[1], P[3])
    return float(np.mean(np.sum((I3.sae_decode(f, P[2], P[3]) - HV) ** 2, 1)) + lam * np.mean(f.sum(1)))


def sae_held_loop(P, lam=0.3):
    """Second route: explicit per-row loop with plain Python arithmetic, on every 50th row of the held-out batch."""
    tot = 0.0
    rows = range(0, len(HV), 50)
    for r_ in rows:
        h = HV[r_]
        f = [max(0.0, sum((h[k] - P[3][k]) * P[0][j][k] for k in range(2)) + P[1][j]) for j in range(5)]
        hh = [sum(f[j] * P[2][k][j] for j in range(5)) + P[3][k] for k in range(2)]
        tot += sum((hh[k] - h[k]) ** 2 for k in range(2)) + lam * sum(f)
    return tot / len(rows)


SAE_RUNS = {seed: I3.train_sae(WT, 0.9, 5, 0.3, 3000, 1024, 0.003, seed)[0] for seed in range(4)}
SAE_HELD = {seed: sae_held(P) for seed, P in SAE_RUNS.items()}
SAE_KEPT = min(range(4), key=lambda s: SAE_HELD[s])
PS = SAE_RUNS[SAE_KEPT]
sae_doc = {'about': 'Sparse autoencoder, 5 latents, lambda 0.3, on h = x W^T of the S = 0.9 toy model; best of seeds 0-3 by its own held-out loss',
           'seed': SAE_KEPT, 'lam': 0.3, 'W_enc': sig6(PS[0]), 'b_enc': sig6(PS[1]), 'W_dec': sig6(PS[2]), 'b_dec': sig6(PS[3])}
SAE_TEXT = json.dumps(sae_doc, separators=(',', ':')) + '\n'
if '--write' in sys.argv:
    open(TOYF, 'w').write(TOY_TEXT)
    open(SAEF, 'w').write(SAE_TEXT)
    print('wrote', os.path.getsize(TOYF), os.path.getsize(SAEF), 'kept', KEPT, 'sae seed', SAE_KEPT)
    sys.exit(0)

from numbers_lib import Level, ZQ_LIB  # noqa: E402

lv = Level('interp', 3, coverage='strict')
E, LIT = lv.expect, lv.literal


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


# ---------------- the committed files against this run (trained weights: agree to 1e-4 relative, the kept seeds exactly)
def flat(d):
    return np.concatenate([np.ravel(np.asarray(v, dtype=float)) for k, v in sorted(d.items()) if k in ('W', 'b', 'W_enc', 'b_enc', 'W_dec', 'b_dec')])


com_toy, com_sae = json.load(open(TOYF)), json.load(open(SAEF))
lv.claim([r_['seed'] for r_ in com_toy['models']] == [KEPT[S] for S in SPARS] and com_sae['seed'] == SAE_KEPT, f'kept seeds {KEPT} and autoencoder seed {SAE_KEPT} agree with the files')
lv.claim(all(np.allclose(flat(a), flat(b), rtol=1e-4, atol=1e-6) for a, b in zip(com_toy['models'], toy_doc['models'])) and np.allclose(flat(com_sae), flat(sae_doc), rtol=1e-4, atol=1e-6),
         'retrained weights agree with the committed files to 1e-4')
lv.claim(TOY_TEXT == open(TOYF).read() and SAE_TEXT == open(SAEF).read(), 'both files regenerate byte for byte on this machine')

TOY = I3.load_toy(TOYF)
SAE = I3.load_sae(SAEF)
WT = TOY[0.9][0]
FD = WT / np.linalg.norm(WT, axis=0)

# ---------------- gradient checks (central differences) of the shipped toy and autoencoder gradients
rng = np.random.default_rng(5)
W5 = rng.normal(size=(m, n)); b5 = rng.normal(size=n) * 0.1; X5 = I3.toy_batch(rng, 64, n, 0.5)
L5, dW5, db5 = I3.toy_loss_grad(W5, b5, X5, IMP)


def cd(f, P, h=1e-6):
    g = np.zeros_like(P)
    for idx in np.ndindex(P.shape):
        a, b = P.copy(), P.copy()
        a[idx] += h
        b[idx] -= h
        g[idx] = (f(a) - f(b)) / (2 * h)
    return g


NW = cd(lambda W_: I3.toy_loss_grad(W_, b5, X5, IMP)[0], W5)
NB = cd(lambda b_: I3.toy_loss_grad(W5, b_, X5, IMP)[0], b5)
err_full = float(np.abs(NW - dW5).max() / np.abs(NW).max())
M5 = W5.T @ W5; z5 = X5 @ M5 + b5; dz5 = 2 * IMP * (np.maximum(z5, 0) - X5) * (z5 > 0) / len(X5); dM5 = X5.T @ dz5
err_single = float(np.abs(NW - W5 @ dM5).max() / np.abs(NW).max())
lv.claim(err_full < 1e-8 and float(np.abs(NB - db5).max() / np.abs(NB).max()) < 1e-8, f'toy gradient check {err_full:.1e}', covers=[err_full])
lv.claim(err_single > 0.1, f'one-copy dW fails the check ({err_single:.3f})', covers=[err_single])
lv.claim(close(L5, float(np.mean(np.sum(IMP * (np.maximum(X5 @ W5.T @ W5 + b5, 0) - X5) ** 2, 1)))), 'toy loss by a second formula')
P1 = [rng.normal(size=(5, m)), rng.normal(size=5) * 0.1, rng.normal(size=(m, 5)), rng.normal(size=m) * 0.1]
H1 = I3.toy_batch(rng, 64, n, 0.9) @ WT.T
Ls1, Gs1 = I3.sae_loss_grad(P1, H1, 0.1)
errs = []
for i in range(4):
    def f_(Q, i=i):
        PP = [p.copy() for p in P1]
        PP[i] = Q
        return I3.sae_loss_grad(PP, H1, 0.1)[0]
    Ni = cd(f_, P1[i])
    errs.append(float(np.abs(Ni - Gs1[i]).max() / max(np.abs(Ni).max(), 1e-12)))
lv.claim(max(errs) < 1e-7, f'autoencoder gradient check {max(errs):.1e}')

# ---------------- the supplied toy models: counts, norms, dimensionality (vectorised and per-pair loop), biases, losses
SPL = {}
for S in SPARS:
    W_, b_ = TOY[S]
    nrm = I3.feature_norms(W_)
    lv.claim(np.allclose(nrm, [math.sqrt(sum(W_[k, i] ** 2 for k in range(m))) for i in range(n)]), f'norms at S = {S}', covers=list(nrm) + list(nrm ** 2))
    D_ = I3.feature_dimensionality(W_)
    Dl = [(sum(W_[k, i] ** 2 for k in range(m)) / sum((sum(W_[k, i] * W_[k, j] for k in range(m)) / math.sqrt(sum(W_[k, i] ** 2 for k in range(m)))) ** 2 for j in range(n))) for i in range(n)]
    lv.claim(np.allclose(D_, Dl), f'dimensionality at S = {S} by a loop', covers=list(D_) + [min(D_), max(D_)])
    lv.claim(I3.count_represented(W_) == int(sum(1 for x in nrm if x > 0.5)), f'count at S = {S}', covers=[I3.count_represented(W_)])
    SPL[S] = two(f'loss at S = {S}', I3.toy_eval_loss(W_, b_, S, IMP), float(np.mean(np.sum(IMP * (np.maximum(I3.toy_batch(np.random.default_rng(99), 200000, n, S) @ W_.T @ W_ + b_, 0) - I3.toy_batch(np.random.default_rng(99), 200000, n, S)) ** 2, 1))))
    lv.claim(np.allclose(b_, TOY_RUNS[(S, KEPT[S])][1], rtol=1e-4, atol=1e-6), f'biases at S = {S}: file against the run', covers=list(b_))
lv.claim([I3.count_represented(TOY[S][0]) for S in SPARS] == [2, 4, 5, 5, 5], 'counts 2, 4, 5, 5, 5')
G7 = TOY[0.7][0].T @ TOY[0.7][0]
lv.claim(G7[0, 1] < -0.95 and G7[2, 4] < -0.95 and abs(G7[3, 3]) < 0.01, 'S = 0.7: two antipodal pairs and a dropped feature', covers=[round(float(x), 2) for x in G7.ravel()])
for S in SPARS:
    G_ = TOY[S][0].T @ TOY[S][0]
    lv.claim(np.allclose(G_, [[sum(TOY[S][0][k, i] * TOY[S][0][k, j] for k in range(m)) for j in range(n)] for i in range(n)]), f'WtW at S = {S} by a loop', covers=[round(float(x), 2) for x in G_.ravel()])
ang = np.sort(np.degrees(np.arctan2(FD[1], FD[0])) % 360)
gaps = np.diff(np.r_[ang, ang[0] + 360])
order = list(np.argsort(np.degrees(np.arctan2(FD[1], FD[0])) % 360))
cosg = [math.degrees(math.acos(float(FD[:, order[k]] @ FD[:, order[(k + 1) % 5]]))) for k in range(5)]
lv.claim(np.allclose(sorted(gaps), sorted(cosg), atol=1e-9), 'pentagon gaps by angles and by cosines', covers=[min(gaps), max(gaps), 72])
c72, c144 = math.cos(math.radians(72)), math.cos(math.radians(144))
lv.claim(close(c72, (math.sqrt(5) - 1) / 4) and close(c144, -(math.sqrt(5) + 1) / 4), 'cos 72 and cos 144 by closed forms', covers=[c72, c144, c72 ** 2, c144 ** 2, c72 - 0.35, 0.35, 1 + 2 * c72 ** 2 + 2 * c144 ** 2])
P5 = np.array([[math.cos(math.radians(90 + 72 * i)), math.sin(math.radians(90 + 72 * i))] for i in range(5)]).T
lv.claim(np.allclose(I3.feature_dimensionality(P5), 0.4) and close(1 / 2.5, 0.4) and close(1 / 1.5, 0.6667, 1e-4), 'pentagon dimensionality 2/5', covers=[0.4, 2.5, 1 / 1.5, 0.5])
drop = (0.81 + 0.729 + 0.6561) / 12
lv.claim(close(drop, 0.81 * 0.9 ** 0 / 12 + 0.729 / 12 + 0.6561 / 12) and abs(drop - SPL[0.0]) < 0.001, f'S = 0 closed form {drop}', covers=[drop, 1 / 12, 1 / 3, 0.81, 0.729, 0.6561])
zero_sim = I3.toy_eval_loss(np.zeros((2, 5)), np.zeros(5), 0.9, IMP)
zero_closed = (1 - 0.9) * IMP.sum() / 3
lv.claim(abs(zero_sim - zero_closed) < 5e-4, 'zero model at S = 0.9: simulation and closed form', covers=[zero_sim, zero_closed, IMP.sum(), 0.1 * IMP.sum() / 2, 0.5 / 3, round((1 - SPL[0.9] / zero_closed) * 100)])

# seeds at S = 0.7 and 0.9 (the trap): the full runs of the header
s7 = [(s, I3.count_represented(TOY_RUNS[(0.7, s)][0]), TOY_RUNS[(0.7, s)][2]) for s in range(4)]
lv.claim([c for _, c, _ in s7] == [4, 3, 4, 4] and close(sum(c for _, c, _ in s7) / 4, 3.75) and KEPT[0.7] == 3, f'S = 0.7 seeds {s7}', covers=[l_ for _, _, l_ in s7] + [3.75, 0.106, 0.111, 0.137])

# ---------------- the supplied autoencoder
HV = I3.toy_batch(np.random.default_rng(42), 50000, n, 0.9) @ WT.T
F = I3.sae_encode(HV, SAE[0], SAE[1], SAE[3])
REC = float(np.mean(np.sum((I3.sae_decode(F, SAE[2], SAE[3]) - HV) ** 2, 1)))
recb = float(np.mean([sum((sum(SAE[2][k, j] * F[t, j] for j in range(5)) + SAE[3][k] - HV[t, k]) ** 2 for k in range(m)) for t in range(0, 50000, 25)]))
lv.claim(abs(REC - recb) < 0.003, 'reconstruction error, all rows and every 25th row by a loop', covers=[REC])
L0 = float(np.mean(np.sum(F > 0, 1)))
lv.claim(close(L0, float(np.mean([sum(1 for v in row if v > 0) for row in F]))) and int(np.sum(F.max(0) == 0)) == 0, 'L0 and no dead latents', covers=[L0, 0.5])
MMCS = I3.mean_max_cosine(WT, SAE[2])
mml = sum(max(float(FD[:, i] @ SAE[2][:, j]) / math.sqrt(float(SAE[2][:, j] @ SAE[2][:, j])) for j in range(5)) for i in range(5)) / 5
two('mean maximum cosine', MMCS, mml)
Cm = FD.T @ (SAE[2] / np.linalg.norm(SAE[2], axis=0))
lv.claim(np.allclose(Cm.max(1), [max(FD[:, i] @ SAE[2][:, j] for j in range(5)) for i in range(5)]), 'cosine table', covers=[round(float(x), 2) for x in Cm.ravel()])
ANG = [math.degrees(math.acos(min(1.0, float(x)))) for x in Cm.max(1)]
lv.claim(8 < max(ANG) < 9 and min(ANG) > 1, f'every true direction has a decoder column within 9 degrees (largest {max(ANG):.1f})', covers=[9])
# l9 screen 6 and l11: the trained pentagon's biases and which feature S = 0.7 drops
BPENT = TOY[0.9][1]
lv.claim(close(float(BPENT.mean()), -0.21, 0.005) and float(BPENT.min()) > -0.22 and float(BPENT.max()) < -0.19, f'pentagon biases near -0.21 (mean {BPENT.mean():.3f})', covers=[-0.21, float(BPENT.mean())])
N07 = I3.feature_norms(TOY[0.7][0])
lv.claim(int(np.argmin(N07)) == 3 and IMP[3] > IMP[4] and N07[4] > 0.5, f'S = 0.7 drops f4 (importance {IMP[3]:.3f}) and keeps f5 ({IMP[4]:.4f})', covers=[IMP[3], IMP[4]])
hh = WT[:, 0] * 0.8
f_hand = I3.sae_encode(hh, SAE[0], SAE[1], SAE[3])
pre_shown = 0.796 * (0.641 - 0.001) + 0.745 * (0.607 - 0.003) - 0.258
lv.claim(abs(pre_shown - f_hand[0]) < 0.002 and all(f_hand[1:] == 0) and np.allclose(np.round(hh, 3), [0.641, 0.607]) and np.allclose(np.round(SAE[0][0], 3), [0.796, 0.745]) and round(float(SAE[1][0]), 3) == -0.258,
         'hand encoding from the printed values', covers=[pre_shown, f_hand[0], 0.641, 0.607, 0.640, 0.604, 0.796, 0.745, 0.258, 0.001, 0.003, 0.959, pre_shown + 0.258, 0.8])
for s_ in range(4):
    two(f'autoencoder seed {s_} held-out loss (module route against a per-row loop over every 50th row)', SAE_HELD[s_], sae_held_loop(SAE_RUNS[s_]), tol=2e-2, covers=[SAE_HELD[s_], I3.mean_max_cosine(WT, SAE_RUNS[s_][2])])
lv.claim(SAE_KEPT == 1 and max(SAE_HELD, key=SAE_HELD.get) == 0 and I3.mean_max_cosine(WT, SAE_RUNS[0][2]) < 0.95, 'loss rule keeps seed 1; seed 0 is worst and misses a feature')
LAM3 = []
for s_ in (0, 1):
    P_, _ = I3.train_sae(WT, 0.9, 5, 0.03, 3000, 1024, 0.003, s_)
    f_ = I3.sae_encode(HV, P_[0], P_[1], P_[3])
    rc = float(np.mean(np.sum((I3.sae_decode(f_, P_[2], P_[3]) - HV) ** 2, 1)))
    mm_ = I3.mean_max_cosine(WT, P_[2])
    exp_rc, exp_mm = {0: (0.00018, 0.9008), 1: (0.00020, 0.9381)}[s_]
    lv.claim(close(rc, exp_rc, 6e-6) and close(mm_, exp_mm, 2e-3), f'lambda 0.03 seed {s_}: error {rc:.5f}, cosine {mm_:.4f}', covers=[rc, mm_, float(np.mean(np.sum(f_ > 0, 1)))])
    LAM3.append(mm_)
lv.claim(close(round(LAM3[0], 2), 0.90) and close(round(LAM3[1], 2), 0.94) and close(sum(LAM3) / 2, 0.92, 0.005) and LAM3[1] < MMCS, 'lambda 0.03 cosines round to 0.90 and 0.94 (about 0.92 on average), below the 0.996 of lambda 0.3', covers=[0.90, 0.94, 0.92, 0.0002])

# ---------------- short runs graded in the browser (exact early losses, thresholds after training; a second seed each)
Wr, br, Lr = I3.train_toy(n, m, 0.9, IMP, 1000, 256, 0.01, 4)
loss20 = I3.toy_eval_loss(Wr, br, 0.9, IMP, 99, 20000)
lv.claim(loss20 < 0.025 and I3.count_represented(Wr) == 5, f'toy seed 4: {loss20}', covers=[loss20] + [round(x, 4) for x in Lr[::10]])
Wq, bq, _ = I3.train_toy(n, m, 0.9, IMP, 1000, 256, 0.01, 5)
lv.claim(I3.toy_eval_loss(Wq, bq, 0.9, IMP, 99, 20000) < 0.025 and I3.count_represented(Wq) == 5, 'toy seed 5 also passes (second seed)')
Lr5 = I3.train_toy(n, m, 0.9, IMP, 5, 256, 0.01, 4)[2]
lv.claim(np.allclose(Lr5, Lr[:5], rtol=0, atol=0), 'the first 5 losses do not depend on the run length')
Ps, Ls = I3.train_sae(WT, 0.9, 5, 0.3, 500, 256, 0.01, 1)
mm_s = I3.mean_max_cosine(WT, Ps[2])
lv.claim(mm_s > 0.95, f'autoencoder short run seed 1: {mm_s}', covers=[mm_s] + [round(x, 4) for x in Ls[::5]])
mm_s0 = I3.mean_max_cosine(WT, I3.train_sae(WT, 0.9, 5, 0.3, 500, 256, 0.01, 0)[0][2])
lv.claim(I3.mean_max_cosine(WT, I3.train_sae(WT, 0.9, 5, 0.3, 500, 256, 0.01, 2)[0][2]) > 0.95 and close(mm_s0, 0.8901, 2e-3),
         'short runs: seed 2 passes, seed 0 sticks at 0.89', covers=[mm_s0])


def sweep(sp, seeds, steps, batch):
    out = []
    for S in sp:
        best = None
        for sd in seeds:
            W_, b_, _ = I3.train_toy(5, 2, S, IMP, steps, batch, 0.01, sd)
            l_ = I3.toy_eval_loss(W_, b_, S, IMP, 99, 20000)
            if best is None or l_ < best['loss']:
                best = {'S': S, 'seed': sd, 'count': I3.count_represented(W_), 'loss': l_}
        out.append(best)
    return out


sw = sweep([0.0, 0.7, 0.9], [0, 1], 1000, 256)
sw50 = sweep([0.9], [1], 50, 256)[0]
W50 = I3.train_toy(5, 2, 0.9, IMP, 50, 256, 0.01, 1)[0]
lv.claim(sw50['count'] == 5 and I3.count_represented(W50, 0.9) == 2 and I3.count_represented(W50, 0.5) == 5, 'test 5 of the sweep: 50 steps at S = 0.9, seed 1: 5 features at 0.5, 2 at 0.9', covers=[50])
lv.claim([d['count'] for d in sw] == [2, 4, 5], f'sweep counts {sw}', covers=[1000, 256, 20000, 99, 200000, 1024, 4000, 50000, 500])
lv.claim(close(math.cos(math.radians(180)), -1) and close(math.cos(math.radians(90)), 0, 1e-12) and close(math.cos(math.radians(120)), -0.5), 'angles 90, 120, 144, 180', covers=[90, 120, 144, 180, 72, 64, 12, 300, 2 * c72 ** 2, 2 * c144 ** 2])

# hand and quiz figures
lv.claim(close(0.25 * (1 + 0.9 + 0.81), 0.6775) and close(0.5 / 3 * 0 + 0.75, 0.75) and close(0.04 + 0.5 * 0.16, 0.12), 'loss by hand', covers=[0.6775, 0.25, 0.225, 0.2025, 0.75, 1.355, 0.12, 0.04, 0.08, 0.16, 0.2, 0.4, 0.5])
lv.claim(close(0.1 * 0.1, 0.01) and close(0.2 * 0.2, 0.04) and close(0.9 ** 2, 0.81) and close(3 * 0.05 ** 2 * 0.95 + 0.05 ** 3, 0.007250, 1e-6), 'collision chances',
         covers=[0.01, 0.1, 0.2, 0.81, 0.04, 0.64, 3 * 0.05 ** 2 * 0.95 + 0.05 ** 3, 0.0025, 0.0075, 0.000125, 0.05, 0.95])
lv.claim(close((0.99 + 0.98 + 1.00 + 0.95) / 4, 0.98) and close(0.5 - 0.1 - 0.2, 0.2) and close(5 / 6, 0.8333, 1e-4) and close(0.4 + 0.2, 0.6), 'quiz arithmetic', covers=[0.98, 3.92, 0.95, 0.2, 0.4, 0.6, -0.2, 5 / 6, 2.0, 1.5])
for t_, why in [('0.62', 'an illustrative factor loading in a transfer screen'), ('0.55', 'an illustrative factor loading'), ('0.48', 'an illustrative factor loading'),
                ('0.7', 'a planted activation in an illustrative matrix'), ('0.9', 'a planted activation, also the sparsity'), ('0.3', 'a planted activation, also the penalty'),
                ('0.6', 'an illustrative latent direction in a test'), ('0.8', 'an illustrative latent direction in a test'), ('0.03', 'a penalty setting, a given'), ('0.97', 'a sparsity setting, a given'),
                ('0.99', 'a sparsity setting, a given'), ('0.003', 'a learning rate, a given'), ('0.01', 'a learning rate, a given'), ('0.025', 'a test threshold under the measured loss'),
                ('10^-6', 'test tolerances'), ('10^-9', 'test tolerances'), ('10^-12', 'test tolerances'), ('10^-4', 'test tolerances'), ('10^-10', 'rounding level, illustrative'),
                ('3 × 10^-11', 'a hypothetical check result in a quiz'), ('1.02', 'hypothetical column lengths in a quiz'), ('0.51', 'hypothetical column lengths in a quiz'),
                ('0.49', 'hypothetical column lengths in a quiz'), ('412', 'an illustrative latent index'), ('1301', 'an illustrative latent index'), ('77', 'an illustrative latent index')]:
    LIT(t_, why=why)

# ---------------- code widgets
def judge(a, ex, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def cl(x, yv):
        x, yv = flat(x), flat(yv)
        if isinstance(x, dict) and isinstance(yv, dict):
            return set(x) == set(yv) and all(cl(x[k], yv[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(yv, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(yv, (list, tuple)) and len(x) == len(yv) and all(cl(p, q) for p, q in zip(x, yv))
        try:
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
    mods = [k[:-3] for k in (w.get('data') or {}) if k.endswith('.py')]
    cwd, dd = os.getcwd(), tempfile.mkdtemp()
    os.chdir(dd)
    saved = {m: sys.modules.pop(m) for m in mods if m in sys.modules}
    try:
        for k, v in (w.get('data') or {}).items():
            shutil.copy(os.path.join(APP, v), os.path.join(dd, k))
        sys.path.insert(0, dd)
        ns = {'__name__': '__zq__', '__learner_source__': src}
        try:
            with np.errstate(all='ignore'):
                exec(ZQ_LIB, ns)
                exec((w.get('prelude') or '') + '\n', ns)
                exec(src, ns)
        except Exception:
            return -1
        for i, c in enumerate(w['tests']):
            try:
                with np.errstate(all='ignore'):
                    if c.get('setup'):
                        exec(c['setup'], ns)
                    got = eval(c['call'], ns)
                    t = c.get('tol')
                    ok = judge(got, eval(c['expect'], ns), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
            except Exception:
                ok = False
            if not ok:
                return i + 1
        return 0
    finally:
        os.chdir(cwd)
        sys.path.remove(dd)
        shutil.rmtree(dd, ignore_errors=True)
        for m in mods:
            sys.modules.pop(m, None)
        sys.modules.update(saved)


nw = nm = 0
for fid, doc in lv.files.items():
    for u in doc.get('screens', []) + doc.get('items', []):
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lab = f'{fid} {u.get("title") or u.get("id")}'
        for k_, v_ in (w.get('data') or {}).items():
            if k_.endswith('.py'):
                lv.claim(open(os.path.join(APP, v_), 'rb').read() == open(os.path.join(DATA, k_), 'rb').read(), f'{lab}: ships {k_} byte-identical')
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        for mu in w.get('mutants', []):
            nm += 1
            got = first_fail(w, mu['source'])
            lv.claim(got == mu['test'], f'{lab}: mutant "{mu["symptom"][:48]}" first fails test {mu["test"]} (got {got})')
print(f'code widgets {nw}, mutants {nm}')

# ---------------- problem set (problems-3.json): hand cases, route A interp_ops_l3 in NumPy, route B exact fractions and plain loops
from fractions import Fraction as Fq  # noqa: E402


def pw(i, j):
    return f'items[{i}].parts[{j}].widget'


# problem 1: four signals in two numbers
WP = np.array([[1.0, 0, -0.6, 0.6], [0, 1.0, -0.8, -0.8]])
BP, IMP4 = np.full(4, -0.2), np.array([1, 0.9, 0.81, 0.729])
cols_q = [(Fq(1), Fq(0)), (Fq(0), Fq(1)), (Fq(-3, 5), Fq(-4, 5)), (Fq(3, 5), Fq(-4, 5))]
inter = float(WP[:, 2] @ WP[:, 3] / (np.linalg.norm(WP[:, 2]) * np.linalg.norm(WP[:, 3])))
inter_q = cols_q[2][0] * cols_q[3][0] + cols_q[2][1] * cols_q[3][1]
two('problem 1 interference of features 3 and 4', inter, float(inter_q))
E('problems', pw(0, 0) + '.answer', round(inter, 2))
E('problems', pw(0, 0) + '.wrong[0].value', round(float(-abs(cols_q[2][0] * cols_q[3][0]) - abs(cols_q[2][1] * cols_q[3][1])), 2)); E('problems', pw(0, 0) + '.wrong[1].value', float(cols_q[2][0] * cols_q[3][0]))
X3 = np.array([[0, 0, 1.0, 0]])
OUT1 = I3.toy_forward(WP, BP, X3)[0]
out_b = [max(Fq(0), sum(cols_q[j][c] * cols_q[2][c] for c in range(2)) - Fq(1, 5)) for j in range(4)]
lv.claim(np.allclose(OUT1, [float(v) for v in out_b]) and np.allclose(OUT1, [0, 0, 0.8, 0.08]), 'problem 1 outputs (0, 0, 0.8, 0.08): toy_forward and fractions', covers=[float(v) for v in out_b] + [-0.6, -0.8])
E('problems', pw(0, 1) + '.answer', round(float(OUT1[3]), 2))
E('problems', pw(0, 1) + '.wrong[0].value', round(inter, 2)); E('problems', pw(0, 1) + '.wrong[1].value', 0.0)
L1q = sum(Fq(str(IMP4[j])) * (Fq(int(X3[0, j])) - out_b[j]) ** 2 for j in range(4))
L1 = two('problem 1 weighted loss', float(np.sum(IMP4 * (X3[0] - OUT1) ** 2)), float(L1q))
E('problems', pw(0, 2) + '.answer', round(L1, 4))
E('problems', pw(0, 2) + '.wrong[0].value', round(float(np.sum((X3[0] - OUT1) ** 2)), 4)); E('problems', pw(0, 2) + '.wrong[1].value', round(float(IMP4[2] * (1 - OUT1[2]) ** 2), 4))
lv.claim(abs(float(IMP4[2] * (1 - OUT1[2]) ** 2) - 0.0324) < 1e-12 and abs(round(float(IMP4[3] * OUT1[3] ** 2), 4) - 0.0047) < 1e-12 and abs(0.08 ** 2 - 0.0064) < 1e-15,
         'problem 1 terms 0.0324 and 0.0047', covers=[0.0324, round(float(IMP4[3] * OUT1[3] ** 2), 4), float(OUT1[3] ** 2), float((1 - OUT1[2]) ** 2), float(1 - OUT1[2])])
BMAX = -float(inter_q)
E('problems', pw(0, 3) + '.answer', round(BMAX, 2))
lv.claim(max(Fq(0), inter_q + Fq(-7, 25)) == 0 and max(Fq(0), inter_q + Fq(-7, 25) + Fq(1, 10 ** 6)) > 0 and abs(BMAX + 0.28) < 1e-12,
         'problem 1 a bias of -0.28 is the largest that filters the leak (fractions)')
lv.claim(I3.toy_forward(WP, np.array([-0.2, -0.2, -0.2, BMAX - 1e-9]), X3)[0][3] == 0 and I3.toy_forward(WP, np.array([-0.2, -0.2, -0.2, BMAX + 1e-6]), X3)[0][3] > 0,
         'problem 1 the same edge through toy_forward')
E('problems', pw(0, 3) + '.wrong[0].value', round(-BMAX, 2)); E('problems', pw(0, 3) + '.wrong[1].value', float(BP[3]))

# problem 2: a hexagon and a dropped feature
ang = np.deg2rad(60 * np.arange(6))
HEX = np.hstack([np.vstack([np.cos(ang), np.sin(ang)]), np.zeros((2, 1))])
DIM = I3.feature_dimensionality(HEX)
dots = HEX[:, 0] @ HEX[:, :6]
two('problem 2 dot product at 120 degrees', float(dots[2]), math.cos(2 * math.pi / 3))
E('problems', pw(1, 0) + '.answer', round(float(dots[2]), 6))
E('problems', pw(1, 0) + '.wrong[0].value', round(float(dots[1]), 6)); E('problems', pw(1, 0) + '.wrong[1].value', round(float(dots[3]), 6))
D_b = 1 / sum(float(d) ** 2 for d in dots)
two('problem 2 dimensionality of a hexagon corner', float(DIM[0]), D_b)
lv.claim(np.allclose(DIM[:6], 1 / 3) and DIM[6] == 0 and abs(sum(float(d) ** 2 for d in dots) - 3) < 1e-12, 'problem 2 each corner 1/3, the dropped feature 0; squares add to 3',
         covers=[3, 0.25, round(float(dots[1]) ** 2, 6)])
E('problems', pw(1, 1) + '.answer', round(float(DIM[0]), 4))
E('problems', pw(1, 1) + '.wrong[0].value', round(1 / (sum(float(d) ** 2 for d in dots) - 1), 4)); E('problems', pw(1, 1) + '.wrong[1].value', round(1 / sum(abs(float(d)) for d in dots), 4))
SUMD = two('problem 2 the dimensionalities add to m = 2', float(DIM.sum()), 6 * float(Fq(1, 3)))
lv.claim(I3.count_represented(HEX) == 6 and abs(float(np.rad2deg(ang[1])) - 60) < 1e-9 and abs(float(np.rad2deg(ang[2])) - 120) < 1e-9, 'problem 2 six stored columns, 60 degrees apart',
         covers=[I3.count_represented(HEX), float(np.rad2deg(ang[1])), float(np.rad2deg(ang[2]))])
E('problems', pw(1, 2) + '.answer', round(SUMD, 6))
E('problems', pw(1, 2) + '.wrong[0].value', round(7 / 3, 4)); E('problems', pw(1, 2) + '.wrong[1].value', round(5 / 3, 4))
lv.claim(abs(5 * 0.4 - 2) < 1e-12, 'problem 2 the pentagon also shares out 5 x 2/5 = 2', covers=[2 / 5])
EX, EX2 = Fq(1, 10) * Fq(1, 2), Fq(1, 10) * Fq(1, 3)
grid = np.linspace(0, 0.2, 20001)
mse = [float(EX2) - 2 * c * float(EX) + c * c for c in grid]
two('problem 2 the best constant: mean by fractions and by a grid search', float(EX), float(grid[int(np.argmin(mse))]), tol=1e-6)
E('problems', pw(1, 3) + '.answer', round(float(EX), 2))
E('problems', pw(1, 3) + '.wrong[0].value', 0.5); E('problems', pw(1, 3) + '.wrong[1].value', 0.1)
VAR = EX2 - EX ** 2
rng_ = np.random.default_rng(5)
xs7 = np.where(rng_.random(2_000_000) < 0.1, rng_.random(2_000_000), 0.0)
lv.claim(abs(float(np.mean((xs7 - 0.05) ** 2)) - float(VAR)) < 2e-4, f'problem 2 simulated error at 0.05 ({float(np.mean((xs7 - 0.05) ** 2)):.5f}) agrees with 37/1200')
E('problems', pw(1, 4) + '.answer', round(0.5 * float(VAR), 4))
lv.shown_route('problems', pw(1, 4), lambda a: 0.5 * a, (0.03083,), exact_inputs=(float(VAR),))
E('problems', pw(1, 4) + '.wrong[0].value', round(0.5 * float(EX2), 4)); E('problems', pw(1, 4) + '.wrong[1].value', round(float(VAR), 4))
lv.claim(VAR == Fq(37, 1200) and abs(round(float(VAR), 5) - 0.03083) < 1e-12, 'problem 2 variance 37/1200 = 0.03083', covers=[round(float(VAR), 5), float(EX ** 2), round(float(EX2), 4)])

# problem 3: a sparse autoencoder on a three-feature toy
TD = np.array([[1.0, 0, -0.6], [0, 1.0, -0.8]])
WD = np.array([[1.0, 0.6, -0.8], [0, 0.8, -0.6]])
WE, BE, BD = WD.T.copy(), np.full(3, -0.1), np.zeros(2)
H3 = 0.5 * TD[:, 2]
F3 = I3.sae_encode(H3[None], WE, BE, BD)[0]
f_b = [max(0.0, sum(WD[c][k] * H3[c] for c in range(2)) - 0.1) for k in range(3)]
lv.claim(np.allclose(F3, f_b) and np.allclose(F3, [0, 0, 0.38]) and np.allclose(WD.T @ H3, [-0.3, -0.5, 0.48]), 'problem 3 latents (0, 0, 0.38); pre-activations -0.3, -0.5, 0.48',
         covers=[-0.3, -0.4, -0.5, 0.48, 0.24])
E('problems', pw(2, 0) + '.answer', round(float(F3[2]), 2))
E('problems', pw(2, 0) + '.wrong[0].value', round(float(WD[:, 2] @ H3), 2)); E('problems', pw(2, 0) + '.wrong[1].value', round(float(WD[:, 2] @ TD[:, 2]) - 0.1, 2))
HH = I3.sae_decode(F3[None], WD, BD)[0]
ERR = two('problem 3 reconstruction error', float(np.sum((HH - H3) ** 2)), sum((f_b[2] * WD[c][2] - H3[c]) ** 2 for c in range(2)))
lv.claim(np.allclose(HH, [-0.304, -0.228]) and np.allclose(np.abs(HH - H3), [0.004, 0.172]), 'problem 3 rebuilt h and the misses', covers=[-0.304, -0.228, 0.004, 0.172, 0.000016, 0.029584])
E('problems', pw(2, 1) + '.answer', round(ERR, 4))
E('problems', pw(2, 1) + '.wrong[0].value', round(ERR / 2, 4))
tdir = float(F3[2]) * TD[:, 2]
E('problems', pw(2, 1) + '.wrong[1].value', round(float(np.sum((tdir - H3) ** 2)), 4))
lv.claim(np.allclose(np.abs(tdir - H3), [0.072, 0.096]), 'problem 3 slip "truedir" misses 0.072 and 0.096', covers=[0.072, 0.096])
P_ = [WE, BE, WD, BD]
LOSS3 = two('problem 3 loss with the penalty', float(I3.sae_loss_grad(P_, H3[None], 0.3)[0]), ERR + 0.3 * f_b[2])
E('problems', pw(2, 2) + '.answer', round(LOSS3, 4))
E('problems', pw(2, 2) + '.wrong[0].value', round(ERR, 4)); E('problems', pw(2, 2) + '.wrong[1].value', round(ERR + f_b[2], 4))
lv.claim(abs(0.3 * f_b[2] - 0.114) < 1e-12, 'problem 3 the penalty is 0.114', covers=[0.114])
MMC = two('problem 3 mean maximum cosine', I3.mean_max_cosine(TD, WD), sum(max(sum(TD[c][i] * WD[c][k] for c in range(2)) for k in range(3)) for i in range(3)) / 3)
E('problems', pw(2, 3) + '.answer', round(MMC, 3))
cosT = TD.T @ WD
E('problems', pw(2, 3) + '.wrong[0].value', round(float(np.abs(cosT).max(1).mean()), 3)); E('problems', pw(2, 3) + '.wrong[1].value', 1.0)
lv.claim(np.allclose(cosT.max(1), [1, 0.8, 0.96]) and abs(float(cosT[2, 1]) + 1) < 1e-12 and abs(float(cosT.max(1).sum()) - 2.76) < 1e-12, 'problem 3 best cosines 1, 0.8, 0.96; t3 against d2 is -1',
         covers=[0.96, 2.76, 0.8])
H2 = np.array([0.0, 1.0])
F2 = I3.sae_encode(H2[None], WE, BE, BD)[0]
ERR2 = two('problem 3 error with feature 2 on', float(np.sum((I3.sae_decode(F2[None], WD, BD)[0] - H2) ** 2)), (0.7 * 0.6) ** 2 + (1 - 0.7 * 0.8) ** 2)
lv.claim(np.allclose(F2, [0, 0.7, 0]) and np.allclose(WD.T @ H2, [0, 0.8, -0.6]), 'problem 3 only latent 2 fires, at 0.7', covers=[0.7, 0.42, 0.56, 0.44, 0.1764, 0.1936])
E('problems', pw(2, 4) + '.answer', round(ERR2, 4))
E('problems', pw(2, 4) + '.wrong[0].value', round(float(np.sum((0.8 * WD[:, 1] - H2) ** 2)), 4)); E('problems', pw(2, 4) + '.wrong[1].value', 0.0)
lv.claim(abs((0.8 * 0.6) ** 2 - 0.2304) < 1e-12 and abs((1 - 0.64) ** 2 - 0.1296) < 1e-12, 'problem 3 slip "nobias" terms 0.48 and 0.36 squared', covers=[0.36, 0.2304, 0.1296, 0.64])
lv.check_slips('problems')

lv.check_wrongs()
print("ALL AGREE" if all(r_[0] for r_ in lv.results) else "DISAGREE")
lv.report()
