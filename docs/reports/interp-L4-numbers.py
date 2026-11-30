"""Recompute every number stated in interp level 4 (Ablation and activation patching) from the committed weight files.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only interp-L4
(NumPy only; strict coverage; prints ALL AGREE and exits 0 when every check passes).

Induction model (interp-induction-2l.json, written by interp L2): route A is interp_ops_l4 on interp_ops_l2.run_model; route C is a
vectorised forward written here (einsum, its own mask and softmax); route B is a per-position loop forward written here, run on
subsets. Patching pairs: 100 from default_rng(7), drawn exactly as docs/briefs/ai-36-scripts/induction.py draws them (choice for a,
then permutation for b; a draw is skipped when both runs point to the same answer or when a[6] sits last in b). With that draw the
brief's figures reproduce: clean 6.8453, corrupted -7.0393, shares L1H0 1.0000, L0H0 0.5083, L0H1 0.0035, L1H1 0.0000. (The L2/L3
second read drew a with choice and b with a separate permutation order and got 0.494; the draw, not the model, differs.)
Tiny GPT (gpt-w2-*.json): route A is interp_ops_l4.gpt_stages / gpt_finish / gpt_patch_head; route B is a per-position, per-head
loop forward written here with its own layer norm. Every code widget is run in CPython with the page's judge: the solution passes,
the starter fails and each mutant first fails its named test.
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
sys.path.insert(0, os.path.join(APP, 'tools'))
sys.path.insert(0, DATA)
from numbers_lib import Level, ZQ_LIB  # noqa: E402

_cwd = os.getcwd()
os.chdir(DATA)
import gpt_ops_l2 as G  # noqa: E402
import interp_ops_l1 as I1  # noqa: E402
import interp_ops_l2 as I2  # noqa: E402
import interp_ops_l4 as I4  # noqa: E402
MOD = I2.load_induction()
W = I1.load_tiny_gpt()
TEXT = open('tiny-shakespeare.txt', encoding='utf8').read()[-2000:]
os.chdir(_cwd)

lv = Level('interp', 4, coverage='strict')
E, LIT = lv.expect, lv.literal
HEADS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


def r4(x):
    return round(x + 0.0, 4)


# ---------------- induction model, route C (vectorised, written here) and route B (loop)
Lw = [[(h['W_Q'], h['W_K'], h['W_V'], h['W_O']) for h in lay] for lay in MOD['layers']]


def fwd_c(seq, rep=None):
    """logits and head outputs; rep maps (l, h) to a replacement array (n, 50) or (50,)."""
    seq = np.asarray(seq)
    n = len(seq)
    r = MOD['W_E'][seq] + MOD['W_pos'][:n]
    outs = {}
    for l, lay in enumerate(Lw):
        add = np.zeros_like(r)
        for h, (Q, K, V, O) in enumerate(lay):
            s = np.einsum('id,dk,jk->ij', r, Q, r @ K) / math.sqrt(Q.shape[1])
            s = np.where(np.tril(np.ones((n, n), bool)), s, -1e300)
            a = np.exp(s - s.max(1, keepdims=True))
            a = a / a.sum(1, keepdims=True)
            o = np.einsum('ij,jd->id', a, r @ V @ O)
            if rep and (l, h) in rep:
                o = np.broadcast_to(rep[(l, h)], o.shape)
            outs[(l, h)] = o
            add = add + o
        r = r + add
    return r @ MOD['W_U'], outs


def fwd_b(seq, rep=None):
    """per-position loop forward; rep as fwd_c."""
    seq = list(seq)
    n = len(seq)
    r = [MOD['W_E'][seq[i]] + MOD['W_pos'][i] for i in range(n)]
    outs = {}
    for l, lay in enumerate(Lw):
        new = [x.copy() for x in r]
        for h, (Q, K, V, O) in enumerate(lay):
            o = []
            for i in range(n):
                sc = [float((r[i] @ Q) @ (r[j] @ K)) / math.sqrt(Q.shape[1]) for j in range(i + 1)]
                m = max(sc)
                w = [math.exp(x - m) for x in sc]
                z = sum(w)
                o.append(sum((w[j] / z) * ((r[j] @ V) @ O) for j in range(i + 1)))
            o = np.array(o)
            if rep and (l, h) in rep:
                o = np.broadcast_to(rep[(l, h)], o.shape)
            outs[(l, h)] = o
            for i in range(n):
                new[i] = new[i] + o[i]
        r = new
    return np.array([x @ MOD['W_U'] for x in r]), outs


def tok_losses(z, seq):
    seq = list(seq)
    out = []
    for i in range(len(seq) - 1):
        row = z[i]
        m = max(row)
        out.append(-(row[seq[i + 1]] - m - math.log(sum(math.exp(v - m) for v in row))))
    return np.array(out)


SEQS = I2.induction_seqs(1, 200)
rng_ = np.random.default_rng(1)
own_seqs = []
for _ in range(200):
    a_ = rng_.choice(10, 8, replace=False)
    own_seqs.append([10] + list(a_) + list(a_))
lv.claim(np.array_equal(np.array(own_seqs), SEQS), '200 sequences from default_rng(1)', covers=[200])

RUNC = [fwd_c(q) for q in SEQS]
POS_C = np.array([tok_losses(z, q) for (z, _), q in zip(RUNC, SEQS)])
FULL = two('full second-half loss', I4.second_half_loss(MOD, SEQS), float(POS_C[:, 9:].mean()))
FIRST = two('full first-half loss', I2.half_losses(MOD, SEQS)[0], float(POS_C[:, :8].mean()))
MEANS_C = {k: np.concatenate([o[k] for _, o in RUNC]).mean(0) for k in HEADS}
MEANS_A = I4.head_means(MOD, SEQS)
lv.claim(all(np.allclose(MEANS_A[k], MEANS_C[k], atol=1e-12) for k in HEADS), 'head means by two routes')
ZERO_A, MEAN_A = I4.ablation_table(MOD, SEQS), I4.ablation_table(MOD, SEQS, 'mean')
ZERO, MEAN, POS_Z = {}, {}, {}
for k in HEADS:
    pz = np.array([tok_losses(fwd_c(q, {k: np.zeros(50)})[0], q) for q in SEQS])
    POS_Z[k] = pz
    ZERO[k] = two(f'zero ablation L{k[0]}H{k[1]}', ZERO_A[k], float(pz[:, 9:].mean()))
    two(f'run_with_ablation zero L{k[0]}H{k[1]}', I4.run_with_ablation(MOD, SEQS, *k), ZERO[k])
    MEAN[k] = two(f'mean ablation L{k[0]}H{k[1]}', MEAN_A[k], float(np.mean([tok_losses(fwd_c(q, {k: MEANS_C[k]})[0], q)[9:].mean() for q in SEQS])))
two('run_with_ablation mean L0H0', I4.run_with_ablation(MOD, SEQS, 0, 0, 'mean'), MEAN[(0, 0)])
# route B on the first 20 sequences: per-sequence second-half losses, full and with each head zeroed
for k in [None] + HEADS:
    rep = {k: np.zeros(50)} if k else None
    lb = [tok_losses(fwd_b(q, rep)[0], q)[9:].mean() for q in SEQS[:20]]
    lc = [tok_losses(fwd_c(q, rep)[0], q)[9:].mean() for q in SEQS[:20]]
    lv.claim(np.allclose(lb, lc, rtol=1e-9, atol=1e-12), f'loop forward agrees on 20 sequences ({k or "full"})', covers=[20])
lv.claim(close(math.log(10), 2.302585, 1e-6), 'ln 10', covers=[math.log(10)])
lv.claim(ZERO[(0, 0)] > ZERO[(1, 0)] > math.log(10) > 1 > ZERO[(1, 1)] > ZERO[(0, 1)] and MEAN[(0, 0)] > MEAN[(1, 0)], 'ranking: L0H0, L1H0, then the decoys; both above ln 10')

PROT = {k: ZERO[k] - FULL for k in HEADS}
PROTM = {k: MEAN[k] - FULL for k in HEADS}
for k in HEADS:
    lv.claim(close(round(PROT[k], 6), round(ZERO_A[k] - FULL, 6)), f'protected L{k[0]}H{k[1]} {PROT[k]:.6f}', covers=[PROT[k], round(PROT[k], 3)])
    lv.claim(close(PROTM[k], MEAN_A[k] - FULL), f'protected (mean) L{k[0]}H{k[1]}', covers=[PROTM[k]])

# displayed rounded figures
for k, v in [(0.0104, FULL), (2.4448, FIRST), (2.4034, ZERO[(0, 0)]), (0.0046, ZERO[(0, 1)]), (2.3530, ZERO[(1, 0)]), (0.0101, ZERO[(1, 1)]),
             (2.3936, MEAN[(0, 0)]), (0.0056, MEAN[(0, 1)]), (2.3646, MEAN[(1, 0)]), (0.0103, MEAN[(1, 1)])]:
    lv.claim(r4(v) == k, f'{v:.6f} prints as {k}', covers=[k])
E('l13', 'screens[2].widget.answer', round(round(ZERO[(0, 0)], 4) - round(FULL, 4), 4))
lv.claim(r4(PROT[(0, 0)]) == 2.393, 'L0H0 protected 2.3930 unrounded too', covers=[2.393])
E('l13', 'quiz[0].widget.answer', r4(PROTM[(1, 0)]))
lv.claim(close(round(MEAN[(1, 0)], 4) - round(FULL, 4), 2.3542, 1e-9), 'quiz 1 from printed figures')
E('l13', 'quiz[3].widget.answer', round(round(ZERO[(0, 1)], 4) - round(FULL, 4), 4))
lv.claim(abs(PROT[(0, 1)] - (-0.0058)) <= 0.00015, 'unrounded L0H1 protected within the quiz band', covers=[-0.0058, 0.0058])
E('review', 'items[0].widget.answer', r4(PROTM[(0, 0)]))
lv.claim(close(round(MEAN[(0, 0)], 4) - round(FULL, 4), 2.3832, 1e-9), 'review r1 from printed figures', covers=[2.3832])
gap_zm = two('zero minus mean for L0H0', round(ZERO[(0, 0)], 4) - round(MEAN[(0, 0)], 4), round(ZERO[(0, 0)] - MEAN[(0, 0)], 4))
E('l13', 'screens[6].explain.text', 0.0098)
lv.claim(close(gap_zm, 0.0098), 'gap 0.0098', covers=[0.0098, 0.01])
lv.claim(max(abs(ZERO[k] - MEAN[k]) for k in [(0, 0), (1, 0)]) < 0.02, 'modes differ by about 0.01 for the two circuit heads')
# rank test values
for k, v in [((0, 0), 2.392990), ((1, 0), 2.342576), ((1, 1), -0.000287), ((0, 1), -0.005851)]:
    lv.claim(abs(PROT[k] - v) < 5e-7, f'rank test value {v}', covers=[v])
for k, v in [((0, 0), 2.383166), ((1, 0), 2.354207), ((1, 1), -0.000180), ((0, 1), -0.004825)]:
    lv.claim(abs(PROTM[k] - v) < 5e-7, f'rank mean test value {v}', covers=[v])
lv.claim(sorted(HEADS, key=lambda k: -PROT[k]) == [(0, 0), (1, 0), (1, 1), (0, 1)] and sorted(HEADS, key=lambda k: -abs(PROT[k])) == [(0, 0), (1, 0), (0, 1), (1, 1)], 'rank order, and the abs mutant order')
# the per-position series (l13 screens[4])
PF, PZ0 = POS_C.mean(0), POS_Z[(0, 0)].mean(0)
ser = lv.files['l13-knocking-out-a-head']['screens'][4]['canvas']['params']['series']
lv.claim(ser[0]['values'] == [round(float(x), 3) for x in PF] and ser[1]['values'] == [round(float(x), 3) for x in PZ0], 'per-position series drawn to 3 places',
         covers=[round(float(x), 3) for x in PF] + [round(float(x), 3) for x in PZ0])
F0Z = two('first half with L0H0 zeroed', I2.half_losses(MOD, SEQS, I4.ablation_hook(0, 0))[0], float(POS_Z[(0, 0)][:, :8].mean()))
lv.claim(r4(F0Z) == 2.4213 and r4(FIRST) == 2.4448 and min(PZ0[9:]) > 2.3 and max(PF[9:]) < 0.03, 'second half rises to about 2.4; first half barely moves', covers=[2.4213, 2.4, 0.03])
# l13 mutant values (first half; whole layer; per-position mean; mode ignored)
lv.claim(abs(F0Z - 2.4034) > 1e-3, 'first-half mutant fails test 1')
lay0 = float(np.mean([tok_losses(fwd_c(q, {(0, 0): np.zeros(50), (0, 1): np.zeros(50)})[0], q)[9:].mean() for q in SEQS]))
lv.claim(abs(lay0 - 2.4034) > 1e-3, f'whole-layer mutant {lay0:.4f} fails test 1')
ppm = np.mean([o[(0, 0)] for _, o in RUNC], 0)
lv.claim(abs(float(np.mean([tok_losses(fwd_c(q, {(0, 0): ppm})[0], q)[9:].mean() for q in SEQS])) - 2.3936) > 1e-3, 'per-position-mean mutant fails test 4')
# resample ablation (l13 screens[6]): sequence i takes sequence (i + 1) % 200's unablated output of the head; route C on 200, route B on 20
RESAMP = {k: float(np.mean([tok_losses(fwd_c(q, {k: RUNC[(i + 1) % 200][1][k]})[0], q)[9:].mean() for i, q in enumerate(SEQS)])) for k in [(0, 0), (1, 0)]}
for k in RESAMP:
    lb = [tok_losses(fwd_b(q, {k: fwd_b(SEQS[(i + 1) % 200])[1][k]})[0], q)[9:].mean() for i, q in enumerate(SEQS[:20])]
    lc = [tok_losses(fwd_c(q, {k: RUNC[(i + 1) % 200][1][k]})[0], q)[9:].mean() for i, q in enumerate(SEQS[:20])]
    lv.claim(np.allclose(lb, lc, rtol=1e-9, atol=1e-12), f'resample ablation L{k[0]}H{k[1]}: loop forward agrees with the vectorised one on 20 sequences')
lv.claim(r4(RESAMP[(0, 0)]) == 5.6655 and r4(RESAMP[(1, 0)]) == 6.5336 and RESAMP[(0, 0)] > ZERO[(0, 0)] > math.log(10) and RESAMP[(0, 0)] - ZERO[(0, 0)] > 3,
         'resample ablation of L0H0 (5.6655) is worse than guessing and far above zero or mean ablation', covers=[5.6655, 6.5336])
E('l13', 'screens[6].explain.text', round(RESAMP[(0, 0)], 2))
E('l13', 'screens[6].explain.text', round(ZERO[(0, 0)], 2))
E('l13', 'screens[6].explain.text', round(MEAN[(0, 0)], 2))

# transfer (order-book model, illustrative inputs)
for t_ in ('0.612', '0.951', '0.618'):
    LIT(t_, why='illustrative validation losses of a hypothetical desk model (transfer screen)')
lv.claim(close(0.951 - 0.612, 0.339) and close(0.618 - 0.612, 0.006), 'transfer differences', covers=[0.339, 0.006])

# ---------------- patching pairs
def own_pairs(m):
    rng = np.random.default_rng(7)
    out, same, last, draws = [], 0, 0, 0
    while len(out) < m:
        draws += 1
        a = rng.choice(10, 8, replace=False)
        b = rng.permutation(a)
        pos_b = list(b).index(a[6]) + 1
        if pos_b == 8:
            last += 1
            continue
        if b[pos_b] == a[7]:
            same += 1
            continue
        out.append(([10] + list(a) + list(a), [10] + list(b) + list(a), int(a[7]), int(b[pos_b])))
    return out, same, last, draws


OWN, SAME, LAST, DRAWS = own_pairs(100)
P = I4.patching_pairs()
lv.claim(all(list(c) == oc and list(x) == ox and t == ot and o == oo for (c, x, t, o), (oc, ox, ot, oo) in zip(P, OWN)), '100 pairs by two draws')
lv.claim(SAME == 14 and LAST == 17 and DRAWS == 131 and DRAWS == 100 + SAME + LAST, 'skips 14 and 17 in 131 draws', covers=[131, 100])


def ld(z, t, o, pos=15):
    return float(z[pos, t] - z[pos, o])


LDC, LDX, SH, LDP = [], [], {k: [] for k in HEADS}, {k: [] for k in HEADS}
for c, x, t, o in P:
    zc, oc_ = fwd_c(c)
    zx, _ = fwd_c(x)
    LDC.append(ld(zc, t, o))
    LDX.append(ld(zx, t, o))
    for k in HEADS:
        p_ = ld(fwd_c(x, {k: oc_[k]})[0], t, o)
        LDP[k].append(p_)
        SH[k].append((p_ - LDX[-1]) / (LDC[-1] - LDX[-1]))
TAB, MC, MX = I4.patching_table(MOD, P)
two('mean clean difference', MC, float(np.mean(LDC)))
two('mean corrupted difference', MX, float(np.mean(LDX)))
for k in HEADS:
    two(f'share L{k[0]}H{k[1]}', TAB[k], float(np.mean(SH[k])))
for k, v in [(6.8453, MC), (-7.0393, MX)]:
    lv.claim(r4(v) == k, f'{v} prints as {k}', covers=[k])
for k, v in [((0, 0), 0.5083), ((0, 1), 0.0035), ((1, 0), 1.0), ((1, 1), 0.0)]:
    lv.claim(r4(TAB[k]) == v, f'share L{k[0]}H{k[1]} prints as {v}', covers=[v, 0.51, 0.5])
# route B on the first 5 pairs
for c, x, t, o in P[:5]:
    zc, ocb = fwd_b(c)
    zx, _ = fwd_b(x)
    for k in HEADS:
        a_ = ld(I4.patch_head(MOD, c, x, *k), t, o)
        lv.claim(close(a_, ld(fwd_b(x, {k: ocb[k]})[0], t, o)), 'patched difference by the loop forward (5 pairs)')
CAT = ['tgt' if x[8] == t else ('alt' if x[8] == o else 'other') for c, x, t, o in P]
sh0 = np.array(SH[(0, 0)])
mid = float(np.mean(sh0[[c_ == 'other' for c_ in CAT]]))
lv.claim(CAT.count('tgt') == 16 and CAT.count('alt') == 17 and CAT.count('other') == 67, 'categories 16, 17, 67', covers=[67, 33, 16, 17])
lv.claim(np.sum(sh0 < 0.25) == 17 and np.sum((sh0 >= 0.25) & (sh0 <= 0.75)) == 67 and np.sum(sh0 > 0.75) == 16 and abs(mid - 0.52) < 0.01, f'histogram 17/67/16, middle mean {mid:.4f}', covers=[0.25, 0.75])
# pair A (P[1]), B (P[0]), C (first pair whose position 8 holds the target)
iC = CAT.index('tgt')
lv.claim(iC == 52, 'pair C is pair 53')
cA, xA, tA, oA = P[1]
lv.claim(list(cA[1:9]) == [4, 7, 3, 9, 5, 8, 1, 0] and list(xA[1:9]) == [0, 8, 5, 7, 1, 4, 3, 9] and tA == 0 and oA == 4 and int(xA[8]) == 9 and int(cA[15]) == 1, 'pair A tokens')
LDA = (LDC[1], LDX[1], {k: LDP[k][1] for k in HEADS})
for k, v in [(6.226, LDA[0]), (-5.6919, LDA[1]), (-0.0974, LDA[2][(0, 0)])]:
    lv.claim(r4(v) == k, f'pair A {v} prints as {k}', covers=[k])
lv.claim(int(np.argmax(I4.patch_head(MOD, cA, xA, 0, 0)[15])) == 9, 'pair A with L0H0 patched predicts 9')
frames = {'A': 1, 'B': 0, 'C': iC}
expl = lv.files['l14-activation-patching']['screens'][1]['canvas']['controls'][0]['frames']
for fi, (nm, i_) in enumerate(frames.items()):
    got = expl[fi]['values']
    want = {f'h{k[0]}{k[1]}': r4(SH[k][i_]) for k in HEADS}
    lv.claim(all(abs(got[kk] - want[kk]) < 1e-9 or (want[kk] == 0 and got[kk] == 0) for kk in want), f'explore frame {nm}', covers=list(want.values()))
lv.claim(abs(expl[3]['values']['h00'] - r4(TAB[(0, 0)])) < 1e-9, 'mean frame')
shA = (LDA[2][(0, 0)] - LDA[1]) / (LDA[0] - LDA[1])
E('l14', 'screens[2].widget.answer', r4(shA))
lv.claim(close(r4((-0.0974 + 5.6919) / (6.226 + 5.6919)), 0.4694), 'pair A share from printed figures', covers=[5.5945, 11.9179, 0.4694])
lv.claim(close(1 - 0.4694, 0.5306) and close(round(-0.0974 / 6.226, 4), -0.0156), 'pair A slips: flip and ratio', covers=[0.5306, -0.0156])
midld = MX + 0.5 * (MC - MX)
E('l14', 'screens[4].widget.answer', r4(midld))
lv.claim(close(round(-7.0393 + 0.5 * (6.8453 + 7.0393), 4), -0.097) and close(6.8453 + 7.0393, 13.8846) and close(0.5 * 13.8846, 6.9423) and abs(0.5 * 6.8453 - 3.4227) < 1e-4,
         'halfway from printed figures; slips', covers=[13.8846, 6.9423, 3.4227, 0.097])
# share_recovered tests
lv.claim(close((0 + 4) / 10, 0.4) and close((-0.0974 + 5.6919) / 11.9179, 5.5945 / 11.9179) and close((1.2 - 0) / 1, 1.2), 'share tests', covers=[0.4, 1.2, 1.5, 0.3])
# patch_head tests (10 pairs)
P10 = P[:10]
m10 = {k: float(np.mean(SH[k][:10])) for k in HEADS}
lv.claim(abs(m10[(1, 0)] - 1) < 1e-3 and abs(m10[(0, 0)] - 0.320469) < 5e-7, f'10-pair shares {m10[(1, 0)]:.6f}, {m10[(0, 0)]:.6f}', covers=[0.320469, 0.3205])
row = I4.patch_head(MOD, P[0][0], P[0][1], 0, 1)[15]
lv.claim(np.allclose(row, fwd_c(P[0][1], {(0, 1): fwd_c(P[0][0])[1][(0, 1)]})[0][15], atol=1e-12)
         and np.allclose(row, [0.139330, 0.067465, -0.180490, 0.300814, 7.117491, 0.730234, 0.377976, -0.188619, 0.124433, 0.552686], atol=5e-7), 'L0H1 patched row 15 of pair 1')
lall = I4.patch_heads(MOD, P[0][0], P[0][1], HEADS)
lv.claim(float(np.abs(lall[9:] - fwd_c(P[0][0])[0][9:]).max()) < 1e-9, 'patching every head reproduces the clean logits from position 9')
# reverse direction
REV = {k: float(np.mean([ld(I4.reverse_patch(MOD, c, x, *k), t, o) for c, x, t, o in P])) for k in HEADS}
REVC = {k: float(np.mean([ld(fwd_c(c, {k: fwd_c(x)[1][k]})[0], t, o) for c, x, t, o in P])) for k in HEADS}
for k in HEADS:
    two(f'reverse L{k[0]}H{k[1]}', REV[k], REVC[k])
lv.claim(r4(REV[(1, 0)]) == -7.0397, 'reverse L1H0 -7.0397', covers=[-7.0397])
# share removed by the reverse patch (l14 screens[8]): (LD_clean - LD_patched) / (LD_clean - LD_corrupt), mean over the pairs; two routes
REVSH = {k: float(np.mean([(LDC[i] - ld(I4.reverse_patch(MOD, c, x, *k), t, o)) / (LDC[i] - LDX[i]) for i, (c, x, t, o) in enumerate(P)])) for k in HEADS}
for k in HEADS:
    two(f'reverse share L{k[0]}H{k[1]}', REVSH[k], float(np.mean([(LDC[i] - ld(fwd_c(c, {k: fwd_c(x)[1][k]})[0], t, o)) / (LDC[i] - LDX[i]) for i, (c, x, t, o) in enumerate(P)])))
lv.claim(r4(REVSH[(1, 0)]) == 1.0 and r4(REVSH[(0, 0)]) == 0.443, 'reverse share removed: L1H0 1.0000, L0H0 0.4430', covers=[1.0])
E('l14', 'screens[8].prose', r4(REVSH[(1, 0)]))
R10 = {k: float(np.mean([ld(fwd_c(c, {k: fwd_c(x)[1][k]})[0], t, o) for c, x, t, o in P10])) for k in HEADS}
C10 = float(np.mean([LDC[i] for i in range(10)]))
lv.claim(abs(R10[(1, 0)] - -6.705586) < 5e-7 and abs(R10[(0, 0)] - 2.727354) < 5e-7 and abs(R10[(1, 1)] - 6.579017) < 5e-7 and r4(C10) == 6.584,
         'homework reverse-patch tests', covers=[-6.705586, 2.727354, 6.579017, 6.584, -6.7056, 6.7056, 2.7274])
# returns-model transfer and quizzes (hand arithmetic on stated inputs)
for t_ in ('2.4', '-1.6', '1.4', '3%'):
    LIT(t_, why='inputs of a hypothetical returns model (l14 transfer screen)')
E('l14', 'screens[9].widget.answer', (1.4 + 1.6) / (2.4 + 1.6))
lv.claim(close(1.4 + 1.6, 3.0) and close(2.4 + 1.6, 4.0) and close(round(1.4 / 2.4, 4), 0.5833) and close(1 - 0.75, 0.25), 'returns transfer and slips', covers=[3.0, 4.0, 0.5833, 0.25])
for t_ in ('4.2', '-2.8', '2.1', '1.15'):
    LIT(t_, why='stated inputs of a hand share or a hypothetical overshoot (l14 quiz)')
E('l14', 'quiz[0].widget.answer', (2.1 + 2.8) / (4.2 + 2.8))
lv.claim(close(2.1 + 2.8, 4.9) and close(4.2 + 2.8, 7.0) and close(2.1 / 4.2, 0.5) and close(1 - 0.7, 0.3), 'quiz share and slips', covers=[4.9, 7.0, 0.5, 0.3])
# review r4 (pair 3) and r5, homework numeric
c3, x3, t3, o3 = P[2]
for k, v in [(7.6059, LDC[2]), (-6.6478, LDX[2]), (1.0884, LDP[(0, 0)][2])]:
    lv.claim(r4(v) == k, f'pair 3 {v} prints as {k}', covers=[k])
lv.claim(r4(SH[(0, 0)][2]) == 0.5427 and close(round((1.0884 + 6.6478) / (7.6059 + 6.6478), 4), 0.5428), 'pair 3 share 0.5427 unrounded, 0.5428 from printed figures')
E('review', 'items[3].widget.answer', round((1.0884 + 6.6478) / (7.6059 + 6.6478), 4))
lv.claim(close(1.0884 + 6.6478, 7.7362) and close(7.6059 + 6.6478, 14.2537) and close(round(1.0884 / 7.6059, 4), 0.1431) and close(1 - 0.5427, 0.4573), 'review r4 slips', covers=[7.7362, 14.2537, 0.1431, 0.4573])
lv.claim(close(0.531 - 0.540, -0.009), 'review r3', covers=[-0.009, 0.009, 0.531, 0.540, 0.01])
E('review', 'items[7].widget.answer', 5 * 16)
E('review', 'items[7].widget.wrong[0].value', 4 * 16)
E('review', 'items[9].widget.answer', 0.3 / 1.2)
lv.claim(close(0.9 + 0.3, 1.2) and close(round(0.3 / 0.9, 4), 0.3333), 'review r10', covers=[1.2, 0.3333, 0.9, 0.3])
for t_ in ('5.1', '-3.9', '-2.4'):
    LIT(t_, why='stated inputs of a hand reverse-patch share (homework)')
E('homework', 'items[3].widget.answer', round((5.1 + 2.4) / (5.1 + 3.9), 4))
lv.claim(close(5.1 + 2.4, 7.5) and close(5.1 + 3.9, 9.0) and close(round(1 - 7.5 / 9, 4), 0.1667) and close(round(2.4 / 5.1, 4), 0.4706), 'homework reverse share and slips', covers=[7.5, 9.0, 0.1667, 0.4706])
for t_ in ('2.1', '0.05'):
    LIT(t_, why='a hypothetical head in a third model (homework choice)')
# find_circuit: thresholds on the 200 sequences and 100 pairs
RISE = PROT


def circuit(ms, mr):
    return sorted(k for k in HEADS if TAB[k] >= ms and RISE[k] >= mr)


lv.claim(circuit(0.4, 1.0) == [(0, 0), (1, 0)] and circuit(0.9, 1.0) == [(1, 0)] and circuit(0.4, 2.35) == [(0, 0)]
         and circuit(0.001, -0.01) == [(0, 0), (0, 1), (1, 0)] and circuit(-1, 0.005) == [(0, 0), (1, 0)], 'find_circuit test expectations',
         covers=[0.4, 1.0, 0.9, 2.35, 0.001, -0.01, 0.005])
RATIO = {k: (float(np.mean(LDP[k])) - MX) / (MC - MX) for k in HEADS}      # ratio of means, not the mean of the per-pair ratios
lv.claim(circuit(0.51, 1.0) == [(1, 0)] and sorted(k for k in HEADS if RATIO[k] >= 0.51 and RISE[k] >= 1.0) == [(0, 0), (1, 0)] and r4(RATIO[(0, 0)]) == 0.5127 and r4(TAB[(0, 0)]) == 0.5083,
         'find_circuit test 6: a bar of 0.51 separates the mean of ratios (0.5083) from the ratio of means (0.5127)', covers=[0.51, 0.5127])
lv.claim(sorted(k for k in HEADS if TAB[k] >= 0.9 or RISE[k] >= 1.0) != [(1, 0)] and sorted(k for k in HEADS if TAB[k] >= 0.4 and ZERO[k] >= 2.35) != [(0, 0)]
         and sorted(k for k in HEADS if TAB[k] >= -1 and abs(RISE[k]) >= 0.005) != [(0, 0), (1, 0)], 'find_circuit mutants change their tests')
lv.claim(TAB[(0, 0)] >= 0.4 and float(np.mean(SH[(0, 0)][:30])) < 0.4, 'L0H0 passes 0.4 over 100 pairs but not over the first 30 (so the tests use all 100)')
# methods-note figures
lv.claim(SAME + LAST == 31, '31 skipped draws', covers=[31])

# ---------------- tiny GPT
CLEAN = "ht.\n\nGLOUCESTER:\nHow now, my lor"
CORR = "ht.\n\nGLOUCESTER:\nHow now, my for"
CLEAN2 = "er of our Lord,\nThe citizens are"
CORR2 = "er of our Lord,\nThe citizens gre"
for c_, x_ in [(CLEAN, CORR), (CLEAN2, CORR2)]:
    k_ = TEXT.index(c_) + 32
    lv.claim(TEXT[k_ - 32:k_] == c_ and len(x_) == 32 and sum(a != b for a, b in zip(c_, x_)) == 1 and c_[29] != x_[29], 'held-out window and one-letter corruption at position 29', covers=[32])
NH, DH = 4, 8


def ln_(v, g, b):
    mu = sum(v) / len(v)
    var = sum((x - mu) ** 2 for x in v) / len(v)
    return np.array([g[i] * (v[i] - mu) / math.sqrt(var + 1e-5) + b[i] for i in range(len(v))])


def _att_b(x, blk):
    """per-head z rows and attention rows of one block, by loops."""
    g = lambda k: W[f'h{blk}.{k}']  # noqa: E731
    qkv = [ln_(v, g('ln1_g'), g('ln1_b')) @ g('qkv_w') + g('qkv_b') for v in x]
    z, att = {h: [] for h in range(NH)}, {h: [] for h in range(NH)}
    for i in range(len(x)):
        for h in range(NH):
            q = qkv[i][h * DH:(h + 1) * DH]
            sc = [float(q @ qkv[j][32 + h * DH:32 + (h + 1) * DH]) / math.sqrt(DH) for j in range(i + 1)]
            m = max(sc)
            w = [math.exp(s - m) for s in sc]
            tot = sum(w)
            att[h].append([v / tot for v in w])
            z[h].append(sum((w[j] / tot) * qkv[j][64 + h * DH:64 + (h + 1) * DH] for j in range(i + 1)))
    return z, att


def _blk_b(x, blk, zrep=None):
    g = lambda k: W[f'h{blk}.{k}']  # noqa: E731
    z = _att_b(x, blk)[0]
    if zrep:
        z.update(zrep)
    x = [x[i] + np.concatenate([z[h][i] for h in range(NH)]) @ g('proj_w') + g('proj_b') for i in range(len(x))]
    return [v + np.maximum(ln_(v, g('ln2_g'), g('ln2_b')) @ g('fc_w') + g('fc_b'), 0) @ g('out_w') + g('out_b') for v in x]


def stages_b(ids):
    x = [W['wte'][ids[i]] + W['wpe'][i] for i in range(len(ids))]
    out = [x]
    for blk in range(2):
        x = _blk_b(x, blk)
        out.append(x)
    return out


def finish_b(x, stage, zrep=None):
    """logits from stream x at stage; zrep=(block, {head: z rows}) replaces head slices in that block."""
    x = [np.array(v, dtype=float) for v in x]
    for blk in range(stage, 2):
        x = _blk_b(x, blk, zrep[1] if zrep and zrep[0] == blk else None)
    return np.array([ln_(v, W['lnf_g'], W['lnf_b']) @ W['head_w'] + W['head_b'] for v in x])


def gpt_b(ids):
    return finish_b(stages_b(ids)[0], 0)


def probs(z):
    e = np.exp(z - z.max())
    return e / e.sum()


GRID, HEADSH, ALLH, LDS, PRB = {}, {}, {}, {}, {}
for name, c_, x_, t_, o_ in [('lor', CLEAN, CORR, 'd', ' '), ('are', CLEAN2, CORR2, ' ', 'a')]:
    ci, xi = G.encode(c_), G.encode(x_)
    T_, O_ = G.encode(t_)[0], G.encode(o_)[0]
    zA_c, zA_x = G.forward_logits(W, np.array(ci)), G.forward_logits(W, np.array(xi))
    zB_c, zB_x = gpt_b(ci), gpt_b(xi)
    lv.claim(np.allclose(zA_c, zB_c, atol=1e-9) and np.allclose(zA_x, zB_x, atol=1e-9), f'{name}: loop forward equals gpt_ops_l2 on both prompts')
    ldc = two(f'{name} clean difference', float(zA_c[-1, T_] - zA_c[-1, O_]), float(zB_c[-1, T_] - zB_c[-1, O_]))
    ldx = two(f'{name} corrupted difference', float(zA_x[-1, T_] - zA_x[-1, O_]), float(zB_x[-1, T_] - zB_x[-1, O_]))
    LDS[name] = (ldc, ldx)
    PRB[name] = (two(f'{name} clean top chance', float(probs(zA_c[-1])[T_]), float(probs(zB_c[-1])[T_])), two(f'{name} corrupted top chance', float(probs(zA_x[-1])[O_]), float(probs(zB_x[-1])[O_])))
    lv.claim(int(np.argmax(zA_c[-1])) == T_ and int(np.argmax(zA_x[-1])) == O_, f'{name}: clean top is the target, corrupted top is the other')
    sc, sx = I4.gpt_stages(W, np.array(ci)), I4.gpt_stages(W, np.array(xi))
    SCB, SXB = stages_b(ci), stages_b(xi)
    lv.claim(all(np.allclose(np.array(SCB[s]), sc[s], atol=1e-10) for s in range(3)), f'{name}: stages by two routes')
    g_ = np.zeros((3, 32))
    lp1 = None
    for s in range(3):
        for p in range(32):
            y = sx[s].copy()
            y[p] = sc[s][p]
            v = I4.gpt_finish(W, y, s)[-1]
            g_[s, p] = (v[T_] - v[O_] - ldx) / (ldc - ldx)
            if (s, p) == (1, 31):
                lp1 = float(v[T_] - v[O_])
            if p >= 29:      # loop route on the cells that can differ from 0
                yb = [v.copy() for v in SXB[s]]
                yb[p] = SCB[s][p]
                vb = finish_b(yb, s)[-1]
                lv.claim(close(g_[s, p], (vb[T_] - vb[O_] - ldx) / (ldc - ldx), 1e-8), f'{name} grid cell ({s}, {p}) by the loop forward')
    GRID[name] = (g_, lp1)
    if name == 'lor':
        D29 = (float(np.linalg.norm(sx[1][29] - sc[1][29])), float(np.linalg.norm(sx[0][29] - sc[0][29])))
    lv.claim(np.abs(g_[:, :29]).max() < 1e-12 and abs(g_[0, 30]) < 1e-12 and abs(g_[0, 31]) < 1e-12 and close(g_[0, 29], 1, 1e-12) and close(g_[2, 31], 1, 1e-12) and abs(g_[2, 29]) < 1e-12 and abs(g_[2, 30]) < 1e-12,
             f'{name}: exact 1s and 0s of the grid')
    sh_ = []
    for blk in range(2):
        zc_blk = _att_b(SCB[blk], blk)[0]
        row_ = []
        for h in range(NH):
            va = I4.gpt_patch_head(W, np.array(ci), np.array(xi), blk, h)[-1]
            vb = finish_b(SXB[blk], blk, (blk, {h: zc_blk[h]}))[-1]
            row_.append(two(f'{name} head L{blk}H{h} share', float((va[T_] - va[O_] - ldx) / (ldc - ldx)), float((vb[T_] - vb[O_] - ldx) / (ldc - ldx))))
        sh_.append(row_)
    HEADSH[name] = sh_
    zc0 = _att_b(SCB[0], 0)[0]
    vb = finish_b(SXB[0], 0, (0, dict(zc0)))[-1]
    xc0, x0 = sc[0], sx[0]
    va = I4.gpt_finish(W, I4._block(W, x0, 0, I4._attn_z(W, xc0, 0)), 1)[-1]
    ALLH[name] = two(f'{name} all four block-0 heads together', float((va[T_] - va[O_] - ldx) / (ldc - ldx)), float((vb[T_] - vb[O_] - ldx) / (ldc - ldx)))
    if name == 'lor':
        attA = G.forward_cache(W, np.array(ci))['h0.att'][:, 31, 29]
        attB = [_att_b(SCB[0], 0)[1][h][31][29] for h in range(NH)]
        ATT = two('L0H1 attention from 31 to 29', float(attA[1]), float(attB[1]))

gL, lp1 = GRID['lor']
LDL = LDS['lor']
for k, v in [(9.6188, LDL[0]), (-7.0698, LDL[1]), (9.5939, lp1), (0.9725, PRB['lor'][0]), (0.6918, PRB['lor'][1]), (0.5419, ATT), (0.9982, ALLH['lor']), (1.0004, ALLH['are'])]:
    lv.claim(r4(v) == k, f'{v} prints as {k}', covers=[k])
E('l15', 'screens[2].widget.answer', r4(gL[1, 31]))
lv.claim(close(r4((9.5939 + 7.0698) / (9.6188 + 7.0698)), 0.9985) and close(9.5939 + 7.0698, 16.6637) and close(9.6188 + 7.0698, 16.6886)
         and close(round(9.5939 / 9.6188, 4), 0.9974) and close(round(1 - 0.9985, 4), 0.0015), 'one-cell share from printed figures; slips', covers=[16.6637, 16.6886, 0.9974, 0.0015, 0.999])
mats = [s for s in lv.files['l15-patching-the-tiny-gpt']['screens'] if s.get('canvas', {}).get('kind') == 'matrix']
want_rows = [[round(float(v), 3) for v in gL[s, 24:]] for s in range(3)]
lv.claim(all(m['canvas']['params']['matrices'][0]['rows'] == want_rows for m in mats[1:]) and mats[0]['canvas']['controls'][0]['frames'][2]['rows']['G'] == want_rows,
         'matrix cells are the grid to 3 places', covers=[0.004, 0.999])
for (s, p), v in [((1, 29), 0.003624), ((1, 30), 0.004372), ((1, 31), 0.998506)]:
    lv.claim(abs(gL[s, p] - v) < 5e-7, f'grid test value {v}', covers=[v])
gA = GRID['are'][0]
for (s, p), v in [((1, 29), 0.001234), ((1, 30), 0.003310), ((1, 31), 0.992455)]:
    lv.claim(abs(gA[s, p] - v) < 5e-7, f'second-pair grid test value {v}', covers=[v])
hl = HEADSH['lor'][0]
for v, w_ in zip(hl, [0.0658, 0.7294, 0.0455, 0.0014]):
    lv.claim(r4(v) == w_, f'head share {v} prints as {w_}', covers=[w_])
lv.claim(max(abs(v) for v in HEADSH['lor'][1]) < 0.03, 'block 1 heads small for lor')
E('l15', 'screens[6].widget.answer', round(0.0658 + 0.7294 + 0.0455 + 0.0014, 4))
lv.claim(close(0.0658 + 0.7294, 0.7952) and abs(sum(hl) - 0.8421) < 1e-4, 'head sum 0.8421 (0.8420 unrounded)', covers=[0.7952, 0.8421])
ha = HEADSH['are'][0]
for v, w_ in zip(ha, [0.4428, 0.1642, 0.4466, 0.2154]):
    lv.claim(r4(v) == w_, f'are head share {v} prints as {w_}', covers=[w_])
lv.claim(r4(sum(ha)) == 1.2691 and max(ha) < 0.45, 'are: heads sum to 1.2691, none above 0.45', covers=[1.2691, 0.45, 0.5])
LIVE = int((np.abs(gL[1]) > 1e-3).sum())       # positions of block 0's stream that recover anything
STAGES, POSITIONS, HEADS_ALL = len(GRID['lor'][0]), len(CLEAN), 2 * NH
lv.claim(LIVE == 3 and STAGES * POSITIONS == 96 and HEADS_ALL * POSITIONS == 256 and NH * LIVE == 12 and STAGES * POSITIONS + NH * LIVE < HEADS_ALL * POSITIONS,
         'sweep sizes: 3 x 32 = 96 stream runs, 4 heads x 3 live positions = 12 more, against 8 x 32 = 256 head-position runs', covers=[96, 256, 12, 3])
lv.claim(close(7 * 20, 140) and close(6 * 20, 120), 'sweep sizes of the transfer screen', covers=[140, 120])
# after block 0 the corrupted stream at position 29 still differs from the clean one (the residual keeps the embedding), yet restoring it recovers only 0.0036
lv.claim(D29[0] > 1.0 and D29[1] > 1.0 and r4(gL[1, 29]) == 0.0036 and r4(gL[1, 31]) == 0.9985 and r4(gL[0, 29]) == 1.0,
         f'position 29 still differs after block 0 (norm {D29[0]:.3f} against {D29[1]:.3f} before), restoring it recovers 0.0036; position 31 recovers 0.9985', covers=[0.0036, 0.9985])
E('l15', 'screens[1].explain.text', r4(gL[1, 29]))
E('l15', 'screens[1].explain.text', r4(gL[1, 31]))
# Kate pair: no induction in the tiny GPT
for s_ in ["Kate, sweet Kate, my Ka", "Kale, sweet Kate, my Ka"]:
    ids = G.encode(s_)
    pa, pb = probs(G.forward_logits(W, np.array(ids))[-1]), probs(gpt_b(ids)[-1])
    lv.claim(np.allclose(pa, pb, atol=1e-12), f'{s_}: two routes')
pk = [probs(G.forward_logits(W, np.array(G.encode(s_)))[-1]) for s_ in ["Kate, sweet Kate, my Ka", "Kale, sweet Kate, my Ka"]]
it_, ir_ = G.encode('t')[0], G.encode('r')[0]
lv.claim(round(float(pk[0][it_]), 3) == 0.029 and int(np.argmax(pk[0])) == ir_, "Kate: chance of 't' 0.029; 'r' on top", covers=[0.029])
for t_, why in [('0.97', 'illustrative sweep result of a hypothetical desk model (l15 transfer)'), ('0.61', 'illustrative head share of a hypothetical desk model (l15 transfer)'),
                ('0.95', 'illustrative joint share of a hypothetical desk model (l15 transfer)'), ('0.98', 'hypothetical joint share in a quiz'), ('0.4', 'hypothetical solo share in a quiz')]:
    LIT(t_, why=why)
lv.claim(close(0.5 + 0.4 + 0.3, 1.2), 'quiz sum of solo shares', covers=[1.2])

# ---------------- l16: illustrative attribution graph (our own weights, stated as illustrative)
gr = lv.files['l16-reading-attribution-graphs']['screens'][0]['canvas']['params']
wts = {(e['from'], e['to']): e['w'] for e in gr['edges']}
path = wts[('tD', 'fD')] * wts[('fD', 'fT')] * wts[('fT', 'fA')] * wts[('fA', 'out')]
E('l16', 'screens[3].widget.answer', round(path, 4))
short = wts[('tD', 'fD')] * wts[('fD', 'fA')] * wts[('fA', 'out')]
lv.claim(close(short, 0.072) and close(wts[('tD', 'fD')] + wts[('fD', 'fT')] + wts[('fT', 'fA')] + wts[('fA', 'out')], 3.0)
         and close(wts[('tD', 'fD')] * wts[('fD', 'fT')] * wts[('fT', 'fA')], 0.378), 'shortcut product and path slips', covers=[0.072, 3.0, 0.378])
inA = sum(w for (a, b), w in wts.items() if b == 'fA')
lv.claim(close(inA, 1.15), 'input to say Austin 1.15', covers=[1.15])
E('l16', 'screens[4].widget.answer', round(wts[('fT', 'fA')] / inA, 4))
lv.claim(close(round((inA - wts[('fT', 'fA')]) / inA, 4), 0.4783) and close(inA - 0.6, 0.55), 'share left after suppression', covers=[0.4783, 0.55])
E('l16', 'screens[7].widget.answer', round(wts[('err', 'fA')] / inA, 4))
lv.claim(close(round(1 - 0.15 / 1.15, 4), 0.8696), 'explained share', covers=[0.8696, 0.13])
E('l16', 'quiz[0].widget.answer', 0.5 * 0.8 * 0.5)
lv.claim(close(0.5 + 0.8 + 0.5, 1.8), 'quiz slip: sum', covers=[1.8])
for t_ in ('0.9', '0.7', '0.6', '0.8', '0.1', '0.3', '0.2', '0.15'):
    LIT(t_, why='illustrative edge weights of our own redrawn graph, stated on screen as illustrative')

# ---------------- what the screens say in words
lv.claim(PRB['are'][0] > 0.9 and PRB['are'][1] > 0.7, 'citizens pair: clean wants a space, corrupted wants a')
for t_, why in [('10^-3', 'test tolerances'), ('10^-6', 'test tolerances'), ('10^-9', 'test tolerances'), ('0.1', 'a loose example threshold in a code example'),
                ('0.4', 'the default share threshold of find_circuit, stated in a test')]:
    LIT(t_, why=why)
LIT('15', why='a position index (position 15 reads the prediction), not a computed figure')
for t_ in ('29', '26'):
    LIT(t_, why='a position index in the tiny GPT window, not a computed figure')
LIT('five times', why='the false claim of a distractor in the l15 trap (the sweep cost is unchanged)')
LIT('3.1', why='the name of a head (block 3, head 1) in a hypothetical model')
LIT('50', why='the width of the residual stream, a shape in a feedback line')


# ---------------- keys worked from the rounded figures on screen (shown_route): the printed inputs must reach the key
sub = lambda a_, b_: a_ - b_      # noqa: E731
share = lambda p_, x_, c_: (p_ - x_) / (c_ - x_)      # noqa: E731
lv.shown_route('l13', 'screens[2]', sub, (2.4034, 0.0104), exact_inputs=(ZERO[(0, 0)], FULL))
lv.shown_route('l13', 'quiz[0]', sub, (2.3646, 0.0104), exact_inputs=(MEAN[(1, 0)], FULL))
lv.shown_route('l13', 'quiz[3]', sub, (0.0046, 0.0104), exact_inputs=(ZERO[(0, 1)], FULL))
lv.shown_route('l14', 'screens[2]', share, (-0.0974, -5.6919, 6.2260), exact_inputs=(LDA[2][(0, 0)], LDA[1], LDA[0]))
lv.shown_route('l14', 'screens[4]', lambda x_, c_: x_ + 0.5 * (c_ - x_), (-7.0393, 6.8453), exact_inputs=(MX, MC))
lv.shown_route('l15', 'screens[2]', share, (9.5939, -7.0698, 9.6188), exact_inputs=(lp1, LDL[1], LDL[0]))
lv.shown_route('l15', 'screens[6]', lambda *v_: sum(v_), (0.0658, 0.7294, 0.0455, 0.0014), exact_inputs=tuple(hl))
lv.shown_route('review', 'items[0]', sub, (2.3936, 0.0104), exact_inputs=(MEAN[(0, 0)], FULL))
lv.shown_route('review', 'items[3]', share, (1.0884, -6.6478, 7.6059), exact_inputs=(LDP[(0, 0)][2], LDX[2], LDC[2]))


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
                    if c.get('compare') == 'raises':
                        try:
                            eval(c['call'], ns)
                            ok = False
                        except Exception as e_:
                            ok = isinstance(e_, eval(c['expect'], ns))
                    else:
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
lv.claim(open(os.path.join(DATA, 'interp_ops_l2.py')).read().count('__version__ = "1.0"') == 1, 'interp_ops_l2 v1.0 shipped unchanged')

# ---------------- problem set (problems-4.json): hand cases, route A interp_ops_l4.share_recovered and floats, route B exact fractions
from fractions import Fraction as Fp  # noqa: E402


def pw(i, j):
    return f'items[{i}].parts[{j}].widget'


def q(x):
    return Fp(str(x))


# problem 1: three heads under two baselines, then one patch
rows4 = lv.files['problems-4']['items'][0]['canvas']['params']['rows']
FULL4 = Fp('0.420')
ZER = {r[0]: Fp(r[1]) for r in rows4}
MEA = {r[0]: Fp(r[2]) for r in rows4}
lv.claim(len(rows4) == 3, 'problem 1 three heads in the table', covers=[float(v) for v in list(ZER.values()) + list(MEA.values())] + [0.420])
PZ = {h: ZER[h] - FULL4 for h in ZER}
PM = {h: MEA[h] - FULL4 for h in MEA}
two('problem 1 H1 protected (zero)', float(PZ['H1']), 1.250 - 0.420)
E('problems', pw(0, 0) + '.answer', float(PZ['H1']))
E('problems', pw(0, 0) + '.wrong[0].value', float(ZER['H1'])); E('problems', pw(0, 0) + '.wrong[1].value', float(PM['H1']))
two('problem 1 H3 protected (mean)', float(PM['H3']), 0.458 - 0.420)
E('problems', pw(0, 1) + '.answer', float(PM['H3']))
E('problems', pw(0, 1) + '.wrong[0].value', float(PZ['H3'])); E('problems', pw(0, 1) + '.wrong[1].value', float(MEA['H3']))
SH3 = (PZ['H3'] - PM['H3']) / PZ['H3']
two('problem 1 share of H3 damage from the average write', float(SH3), (0.560 - 0.038) / 0.560)
E('problems', pw(0, 2) + '.answer', round(float(SH3), 3))
E('problems', pw(0, 2) + '.wrong[0].value', round(float(PM['H3'] / PZ['H3']), 3)); E('problems', pw(0, 2) + '.wrong[1].value', round(float((PZ['H3'] - PM['H3']) / ZER['H3']), 3))
lv.claim(PZ['H3'] - PM['H3'] == Fp('0.522') and PZ['H3'] == Fp('0.56'), 'problem 1 H3 gap 0.522 of 0.560', covers=[0.522, 0.560])
two('problem 1 H2 protected (zero), signed', float(PZ['H2']), 0.415 - 0.420)
lv.claim(PZ['H2'] == Fp('-0.005') and PZ['H2'] < 0 and max(PZ, key=PZ.get) == 'H1', 'problem 1 H2 protects a negative amount (-0.005), given in part 4; H1 protects the most', covers=[float(PZ['H2'])])
# part 4: the share of the summed zero-ablation protected loss that H1 holds (chain: parts 1 and 3 and the H2 reading)
SUMP = PZ['H1'] + PZ['H3'] + PZ['H2']
SHH1 = PZ['H1'] / SUMP
lv.claim(SUMP == Fp('1.385') and PZ['H1'] == Fp('0.830') and PZ['H3'] == Fp('0.560'), 'problem 1 the protected losses 0.830, 0.560 and -0.005 add to 1.385', covers=[float(SUMP)])
two('problem 1 H1 share of the summed protected loss', float(SHH1), 0.830 / (0.830 + 0.560 - 0.005))
E('problems', pw(0, 3) + '.answer', round(float(SHH1), 3))
E('problems', pw(0, 3) + '.wrong[0].value', round(float(PZ['H1'] / (PZ['H1'] + PZ['H3'] - PZ['H2'])), 3))
E('problems', pw(0, 3) + '.wrong[1].value', round(float(PZ['H1'] / (PZ['H1'] + PZ['H3'])), 3))
E('problems', pw(0, 3) + '.wrong[2].value', round(float(ZER['H1'] / sum(ZER.values())), 3))
lv.claim(len({round(float(v), 3) for v in (SHH1, PZ['H1'] / (PZ['H1'] + PZ['H3'] - PZ['H2']), PZ['H1'] / (PZ['H1'] + PZ['H3']), ZER['H1'] / sum(ZER.values()))}) == 4,
         'problem 1 part 4 key and its three slips are four different values at three places', covers=[])
# part 5: the patch share minus the ablation share (chain: part 4)
SP1 = two('problem 1 share recovered by H1', I4.share_recovered(3.2, -1.8, 2.05), float((q(2.05) - q(-1.8)) / (q(3.2) - q(-1.8))))
lv.claim(q(2.05) + q(1.8) == Fp('3.85') and q(3.2) + q(1.8) == 5 and abs(SP1 - 0.77) < 1e-12, 'problem 1 patch working 3.85 / 5 = 0.77', covers=[3.85, 5, 0.77])
DIF = two('problem 1 patch share minus ablation share', SP1 - float(SHH1), float((q(2.05) - q(-1.8)) / (q(3.2) - q(-1.8)) - SHH1))
E('problems', pw(0, 4) + '.answer', round(DIF, 3))
lv.shown_route('problems', pw(0, 4), lambda a, b: a - b, (0.77, 0.599), exact_inputs=(SP1, float(SHH1)))
E('problems', pw(0, 4) + '.wrong[0].value', round(2.05 / 3.2 - 0.599, 3)); E('problems', pw(0, 4) + '.wrong[1].value', round(float((q(3.2) - q(2.05)) / 5) - 0.599, 3))
E('problems', pw(0, 4) + '.wrong[2].value', round(SP1, 2)); E('problems', pw(0, 4) + '.wrong[3].value', round(0.599 - SP1, 3))
lv.claim(round(SP1 - 0.599, 3) == 0.171 and round(SP1 - float(SHH1), 3) == 0.171 and 0.77 > 0.599, 'problem 1 patch share 0.77 exceeds ablation share 0.599 by 0.171 from the printed or the exact figures', covers=[0.171, 0.599])

# problem 2: a residual sweep on 24-character messages
NPOS, CHG, NBLK = 24, 17, 3
stages = NBLK + 1
live = [p for p in range(NPOS) if p >= CHG]
RUNS = two('problem 2 runs over every stage at positions 17 to 23', stages * len(live), sum(1 for st in range(stages) for p in range(NPOS) if p >= CHG))
E('problems', pw(1, 0) + '.answer', RUNS)
E('problems', pw(1, 0) + '.wrong[0].value', stages * NPOS); E('problems', pw(1, 0) + '.wrong[1].value', stages * (NPOS - 1 - CHG)); E('problems', pw(1, 0) + '.wrong[2].value', NBLK * len(live))
lv.claim(len(live) == 7 and stages == 4, 'problem 2 seven live positions, four stages', covers=[7, 4])
same_tok = [p for p in range(NPOS) if p > CHG]   # the first stage embeds only the token at each position, so positions 18 to 23 are identical in both runs
lv.claim(len(same_tok) == 6 and min(same_tok) == 18 and max(same_tok) == 23 and len(live) - len(same_tok) == 1, 'problem 2 at the first stage only position 17 can differ: six of the seven runs there recover 0 (positions 18 to 23)', covers=[min(same_tok), len(same_tok)])
LDC, LDX = 5.6, -2.4
GAP = two('problem 2 the gap between the runs', LDC - LDX, float(q(5.6) - q(-2.4)))
S2a = two('problem 2 share after block 1 at the last position', I4.share_recovered(LDC, LDX, 4.8), float((q(4.8) - q(-2.4)) / (q(5.6) - q(-2.4))))
E('problems', pw(1, 1) + '.answer', round(S2a, 2))
E('problems', pw(1, 1) + '.wrong[0].value', round(4.8 / LDC, 2)); E('problems', pw(1, 1) + '.wrong[1].value', round((LDC - 4.8) / GAP, 2))
lv.claim(q(4.8) + q(2.4) == Fp('7.2') and GAP == 8, 'problem 2 working 7.2 / 8', covers=[7.2, 8])
solo = [q(0.35), q(0.42), q(0.08)]
OVER = q(0.95) - sum(solo)
two('problem 2 the whole exceeds the parts', float(OVER), 0.95 - (0.35 + 0.42 + 0.08))
E('problems', pw(1, 2) + '.answer', round(float(OVER), 2))
E('problems', pw(1, 2) + '.wrong[0].value', float(sum(solo))); E('problems', pw(1, 2) + '.wrong[1].value', float(-OVER))
LDH = q(-2.4) + q(0.42) * 8
two('problem 2 patched difference from a share of 0.42', float(LDH), LDX + 0.42 * GAP)
lv.claim(abs(I4.share_recovered(LDC, LDX, float(LDH)) - 0.42) < 1e-12 and q(0.42) * 8 == Fp('3.36'), 'problem 2 the share of 0.96 is 0.42 back again', covers=[3.36])
E('problems', pw(1, 3) + '.answer', round(float(LDH), 2))
E('problems', pw(1, 3) + '.wrong[0].value', round(0.42 * LDC, 2)); E('problems', pw(1, 3) + '.wrong[1].value', round(LDC - 0.42 * GAP, 2))

# problem 3: the illustrative graph and the test of it
INS = [q(0.48), q(0.30), q(0.12), q(0.18)]
TOT = sum(INS)
lv.claim(TOT == Fp('1.08'), 'problem 3 the inputs to say yen add to 1.08', covers=[1.08, 0.90])
two('problem 3 error share', float(INS[3] / TOT), 0.18 / (0.48 + 0.30 + 0.12 + 0.18))
E('problems', pw(2, 0) + '.answer', round(float(INS[3] / TOT), 4))
E('problems', pw(2, 0) + '.wrong[0].value', 0.18); E('problems', pw(2, 0) + '.wrong[1].value', round(float(INS[3] / sum(INS[:3])), 4))
lv.claim(INS[3] / TOT == Fp(1, 6), 'problem 3 a sixth is unexplained')
two('problem 3 Japan share', float(INS[0] / TOT), 0.48 / 1.08)
E('problems', pw(2, 1) + '.answer', round(float(INS[0] / TOT), 4))
E('problems', pw(2, 1) + '.wrong[0].value', 0.48); E('problems', pw(2, 1) + '.wrong[1].value', round(float(INS[0] / sum(INS[:3])), 4))
PATH = q(0.9) * q(0.75) * (INS[0] / TOT) * q(0.85)
two('problem 3 path product', float(PATH), float(np.prod([0.9, 0.75, 0.48 / 1.08, 0.85])))
E('problems', pw(2, 2) + '.answer', round(float(PATH), 4))
lv.shown_route('problems', pw(2, 2), lambda a, b, c, d: a * b * c * d, (0.9, 0.75, 0.4444, 0.85), exact_inputs=(0.9, 0.75, 0.48 / 1.08, 0.85))
E('problems', pw(2, 2) + '.wrong[0].value', round(0.9 * 0.75 * 0.48 * 0.85, 4)); E('problems', pw(2, 2) + '.wrong[1].value', round(0.9 * 0.75 * 0.4444, 4))
REM0 = (q(6.0) - q(3.3)) / q(6.0)
two('problem 3 share removed against 0', float(REM0), (6.0 - 3.3) / 6.0)
E('problems', pw(2, 3) + '.answer', round(float(REM0), 2))
E('problems', pw(2, 3) + '.wrong[0].value', round(3.3 / 6.0, 2)); E('problems', pw(2, 3) + '.wrong[1].value', float(q(6.0) - q(3.3)))
lv.claim(abs(float(REM0) - float(INS[0] / TOT)) < 0.01, 'problem 3 the intervention (0.45) agrees with the graph (0.4444) to within 0.01', covers=[float(q(6.0) - q(3.3))])
REMX = (q(6.0) - q(3.3)) / (q(6.0) - q(-2.4))
two('problem 3 share removed against the corrupted run', float(REMX), 1 - I4.share_recovered(6.0, -2.4, 3.3))
E('problems', pw(2, 4) + '.answer', round(float(REMX), 2))
E('problems', pw(2, 4) + '.wrong[0].value', round(float(REM0), 2)); E('problems', pw(2, 4) + '.wrong[1].value', round(2.7 / (6.0 - 2.4), 2))
lv.claim(q(6.0) - q(-2.4) == Fp('8.4') and q(6.0) + q(-2.4) == Fp('3.6'), 'problem 3 gaps 8.4 and, for the slip, 3.6', covers=[8.4, 3.6])
lv.claim(max(live) == NPOS - 1 == 23 and min(live) == CHG, 'problem 2 live positions run from 17 to the last, 23', covers=[max(live), min(live)])
for g_ in ('3.2', '2.05', '4.8', '0.35', '0.08', '0.12', '6.0', '3.3'):
    LIT(g_, why='a given in the stem or question of a problem-4 part, used as an input to the checks above')
lv.check_slips('problems')

lv.check_wrongs()
print("ALL AGREE" if all(r[0] for r in lv.results) else "DISAGREE")
lv.report()
