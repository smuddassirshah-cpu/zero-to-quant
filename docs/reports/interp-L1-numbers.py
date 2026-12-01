"""Recompute every number stated in interp level 1 (The residual stream and the logit lens) and check each one.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only interp-L1
(NumPy only; strict coverage; exits 0 when every check passes).

Model: the two-block tiny GPT of gpt level 3 (gpt-w2-embed.json, gpt-w2-block0.json, gpt-w2-block1.json; vocabulary 65,
context 32, width 32, 4 heads of 8, MLP 128). Held-out text: the last 2,000 characters of tiny-shakespeare.txt (never trained
on), cut into 62 windows of 32, 1,984 predictions.
Route A: gpt_ops_l2.forward_cache with interp_ops_l1 (vectorised). Route B: a per-position, per-head loop forward written here
in plain Python floats for the attention, with its own layer norm. Every figure is computed by both and compared.
Every code widget is run in CPython with the page's judge: the solution passes, the starter fails, each mutant first fails
its named test, and every shipped .py file is byte-identical to the data folder's.
"""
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
from numbers_lib import Level, ZQ_LIB  # noqa: E402

sys.path.insert(0, DATA)
import gpt_ops_l2 as G  # noqa: E402
import interp_ops_l1 as I  # noqa: E402

lv = Level('interp', 1, coverage='strict')
E, LIT = lv.expect, lv.literal


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


# ---------------- the model and the held-out text
W = I.load_tiny_gpt([os.path.join(DATA, f) for f in I.WEIGHT_FILES])
TXT = open(os.path.join(DATA, 'tiny-shakespeare.txt')).read()
X, Y = I.held_out(TXT)
lv.claim(X.shape == (62, 32) and X.size == 1984, 'held out: 62 windows of 32, 1,984 predictions', covers=[1984, 2000])
C = G.forward_cache(W, X)
NAMES, VECS = I.stream_parts(W, X, C)
V = G.VOCAB


# ---------------- route B: a loop forward that keeps every part's write
def ln_b(x, g, b):
    mu = sum(x) / len(x)
    var = sum((v - mu) ** 2 for v in x) / len(x)
    s = math.sqrt(var + 1e-5)
    return np.array([g[i] * (x[i] - mu) / s + b[i] for i in range(len(x))]), s


def loop_window(ids):
    """Per position: list of 14 part vectors, the stream after each stage, the final scale and the logits."""
    T = len(ids)
    tok = [W['wte'][ids[t]].copy() for t in range(T)]
    pos = [W['wpe'][t].copy() for t in range(T)]
    xs = [tok[t] + pos[t] for t in range(T)]
    parts = [[tok[t], pos[t]] for t in range(T)]
    stages = [[x.copy() for x in xs]]
    mids = []
    for i in range(2):
        g = lambda k: W[f'h{i}.{k}']  # noqa: E731
        a = [ln_b(x, g('ln1_g'), g('ln1_b'))[0] @ g('qkv_w') + g('qkv_b') for x in xs]
        new = []
        for t in range(T):
            out = xs[t].copy()
            for h in range(4):
                q = a[t][8 * h:8 * h + 8]
                sc = [float(q @ a[j][32 + 8 * h:40 + 8 * h]) / math.sqrt(8) for j in range(t + 1)]
                m = max(sc)
                ex = [math.exp(s - m) for s in sc]
                tot = sum(ex)
                zh = sum(ex[j] / tot * a[j][64 + 8 * h:72 + 8 * h] for j in range(t + 1))
                hw = zh @ g('proj_w')[8 * h:8 * h + 8]
                parts[t].append(hw)
                out = out + hw
            parts[t].append(g('proj_b').copy())
            new.append(out + g('proj_b'))
        mids.append([x.copy() for x in new])
        xs = []
        for t in range(T):
            hid = np.maximum(ln_b(new[t], g('ln2_g'), g('ln2_b'))[0] @ g('fc_w') + g('fc_b'), 0)
            mo = hid @ g('out_w') + g('out_b')
            parts[t].append(mo)
            xs.append(new[t] + mo)
        stages.append([x.copy() for x in xs])
    return parts, stages, mids


def lens_b(x):
    n, s = ln_b(x, W['lnf_g'], W['lnf_b'])
    z = n @ W['head_w'] + W['head_b']
    e = np.exp(z - z.max())
    return z, e / e.sum(), s


LOOP = [loop_window(list(X[k])) for k in range(62)]


def sm(z):
    e = np.exp(z - z.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def lensA(r):
    return I.lens_logits(r, W['lnf_g'], W['lnf_b'], W['head_w'], W['head_b'])


# parts sum to the final residual, both routes
lv.claim(float(np.abs(sum(VECS) - C['h1.post']).max()) < 1e-9, 'route A: the 14 parts add to the final residual')
lv.claim(max(float(np.abs(sum(LOOP[k][0][t]) - LOOP[k][1][2][t]).max()) for k in range(62) for t in range(32)) < 1e-9, 'route B: the 14 parts add to the final residual')
lv.claim(max(float(np.abs(np.stack(LOOP[k][0][t]) - np.stack([v[k, t] for v in VECS])).max()) for k in range(0, 62, 7) for t in range(32)) < 1e-9, 'route A and B parts agree')
# structure: every term named before 'L1.mlp' is one it reads (13 of 14, all but itself); leaving out the attention bias gives the wrong 12
_before = NAMES[:NAMES.index('L1.mlp')]
lv.claim(len(NAMES) == 14 and NAMES.index('L1.mlp') == 13 and len(_before) == 13 and len(_before) == len(NAMES) - 1
         and sum('.bias' in n and n.startswith('L1') for n in _before) == 1 and sum(n.startswith('L0') for n in _before) == 6
         and sum(n.startswith('L1') for n in _before) == 5 and len(_before) - 1 == 12, '14 terms; block 1 MLP reads 13 (12 without its attention bias)',
         covers=[len(NAMES), len(_before), len(_before) - 1])
lv.claim(sum('.bias' not in n for n in NAMES) == 12, 'a stream_parts that drops both attention biases has 12 parts', covers=[12])

# ---------------- stages: lens chances (5 readings), raw chances, norms
stagesA5 = [C['x0'], C['h0.mid'], C['h0.post'], C['h1.mid'], C['h1.post']]
ptA = [float(np.take_along_axis(sm(lensA(r)), Y[..., None], -1).mean()) for r in stagesA5]
stB5 = lambda k, t: [LOOP[k][1][0][t], LOOP[k][2][0][t], LOOP[k][1][1][t], LOOP[k][2][1][t], LOOP[k][1][2][t]]
ptB = [float(np.mean([lens_b(stB5(k, t)[s])[1][Y[k, t]] for k in range(62) for t in range(32)])) for s in range(5)]
pt5 = [two(f'lens mean chance reading {s}', ptA[s], ptB[s]) for s in range(5)]
lc = I.lens_curve(W, C, Y)
lv.claim(close(lc[0], pt5[0]) and close(lc[1], pt5[2]) and close(lc[2], pt5[4]), 'lens_curve equals the stage figures')
lv.claim(close(pt5[4], float(np.take_along_axis(sm(C['logits']), Y[..., None], -1).mean())), 'last reading is the model itself')
rawA = [float(np.take_along_axis(sm(r @ W['head_w'] + W['head_b']), Y[..., None], -1).mean()) for r in (C['x0'], C['h0.post'], C['h1.post'])]
rawB = []
for s in (0, 2, 4):
    acc = []
    for k in range(62):
        for t in range(32):
            z = stB5(k, t)[s] @ W['head_w'] + W['head_b']
            e = np.exp(z - z.max())
            acc.append(e[Y[k, t]] / e.sum())
    rawB.append(float(np.mean(acc)))
raw3 = [two(f'raw head chance {s}', rawA[s], rawB[s]) for s in range(3)]
normA = [float(np.linalg.norm(r, axis=-1).mean()) for r in (C['x0'], C['h0.post'], C['h1.post'])]
normB = [float(np.mean([math.sqrt(sum(v * v for v in stB5(k, t)[s])) for k in range(62) for t in range(32)])) for s in (0, 2, 4)]
norm3 = [two(f'stream norm {s}', normA[s], normB[s]) for s in range(3)]
lv.claim(pt5[2] - pt5[1] > max(pt5[1] - pt5[0], pt5[3] - pt5[2], pt5[4] - pt5[3]), 'block 0 MLP adds most on the mean',
         covers=[pt5[2] - pt5[1], pt5[4] - pt5[3], pt5[1] - pt5[0]])
lv.claim(close(1 / 65, 0.0153846, 1e-5) and close(pt5[0] * 65, 6.677, 1e-3), 'uniform 1/65 and the embedding reading x 65', covers=[1 / 65, pt5[0] * 65, 1 / (pt5[0] * 65)])
lv.claim(norm3[0] < norm3[1] < norm3[2], 'stream grows with depth')
gap3 = [pt5[2 * s] - rawA[s] for s in range(3)]
ratio3 = [pt5[2 * s] / rawA[s] for s in range(3)]
lv.claim(gap3[0] < gap3[1] < gap3[2] and ratio3[0] > ratio3[1] > ratio3[2] and ratio3[0] > 4 and 2.65 < ratio3[1] < 2.75 and 2.2 < ratio3[2] < 2.3,
         'norm gap smallest after the embedding but its ratio largest (over four times)', covers=gap3 + ratio3)

# agreement and first agreeing
L3A = [lensA(r) for r in (C['x0'], C['h0.post'], C['h1.post'])]
fin = L3A[-1].argmax(-1)
agreeA = [float((l.argmax(-1) == fin).mean()) for l in L3A]
topB = np.array([[[int(np.argmax(lens_b(stB5(k, t)[s])[0])) for t in range(32)] for k in range(62)] for s in (0, 2, 4)])
agreeB = [float((topB[s] == topB[2]).mean()) for s in range(3)]
agree3 = [two(f'agreement {s}', agreeA[s], agreeB[s]) for s in range(3)]
firstA = np.argmax(np.stack([l.argmax(-1) == fin for l in L3A]), 0)
firstB = np.argmax(topB == topB[2], 0)
counts = np.bincount(firstA.ravel(), minlength=3).tolist()
lv.claim(counts == np.bincount(firstB.ravel(), minlength=3).tolist() == [289, 837, 858], f'first agreeing counts {counts}', covers=counts + [counts[2] / 1984, counts[1] / 1984, (counts[0] + counts[1]) / 1984, counts[2] / 1984 * 100])
ag10 = [float((topB[s][0, 2:12] == topB[2][0, 2:12]).mean()) for s in range(3)]
lv.claim(ag10 == [0.1, 0.2, 1.0] and firstA[0, 2:12].tolist() == [2, 2, 2, 0, 2, 2, 1, 2, 2, 2] and int((firstA[0, 2:12] == 2).sum()) == 8, 'BUCKINGHAM ten letters', covers=ag10 + [8, 2])
acc_ = float((fin == Y).mean())
same_in = two('lens top after the embedding equals the input', float((L3A[0].argmax(-1) == X).mean()), float((topB[0] == X).mean()), covers=[float((topB[0] == X).mean()) * 100])
wrong = fin != Y
n_wrong = int(wrong.sum())
n_w_s1 = int((wrong & (L3A[1].argmax(-1) == Y)).sum())
lv.claim(n_wrong == int((topB[2] != Y).sum()) == 1040 and n_w_s1 == int(((topB[2] != Y) & (topB[1] == Y)).sum()) == 83, 'wrong positions 1,040; block 0 lens right at 83', covers=[1040, 83])

# ---------------- direct attribution, route A (vectorised) and route B (loop, per position)
SC = I.final_scale(C['h1.post'])
lg = C['logits'].copy()
np.put_along_axis(lg, Y[..., None], -np.inf, -1)
RU = lg.argmax(-1)
WD = np.moveaxis(W['head_w'][:, Y] - W['head_w'][:, RU], 0, -1)
ATT = np.stack([(W['lnf_g'] * (p - p.mean(-1, keepdims=True)) / SC * WD).sum(-1) for p in VECS])
LD = np.take_along_axis(C['logits'], Y[..., None], -1)[..., 0] - np.take_along_axis(C['logits'], RU[..., None], -1)[..., 0]
BIAS = (W['lnf_b'] * WD).sum(-1) + W['head_b'][Y] - W['head_b'][RU]
lv.claim(float(np.abs(ATT.sum(0) + BIAS - LD).max()) < 1e-9, 'route A: contributions plus bias give the logit difference')


def att_b(k, t, a, b):
    parts = LOOP[k][0][t]
    _, _, s = lens_b(LOOP[k][1][2][t])
    w = W['head_w'][:, a] - W['head_w'][:, b]
    out = []
    for p in parts:
        mu = sum(p) / len(p)
        out.append(sum(W['lnf_g'][i] * (p[i] - mu) / s * w[i] for i in range(32)))
    return out, s


ATTB = np.zeros_like(ATT)
for k in range(62):
    for t in range(32):
        ATTB[:, k, t] = att_b(k, t, Y[k, t], RU[k, t])[0]
lv.claim(float(np.abs(ATT - ATTB).max()) < 1e-9, 'route A and route B contributions agree at every position')
means = [two(f'mean contribution {n}', float(ATT[i].mean()), float(ATTB[i].mean()), covers=[float(ATT[i].mean())]) for i, n in enumerate(NAMES)]
sd13 = two('sd of block 1 MLP', float(ATT[13].std()), float(np.sqrt(((ATTB[13] - ATTB[13].mean()) ** 2).mean())))
pos13 = two('share block 1 MLP above 0', float((ATT[13] > 0).mean()), float((ATTB[13] > 0).mean()), covers=[float((ATT[13] > 0).mean()), float((ATT[13] > 0).mean()) * 100])
lv.claim(close(sum(means), float((LD - BIAS).mean())), 'means add to the mean frozen difference', covers=[sum(means)])

# block 1's MLP mean depends on how the rival is chosen (review finding): the runner-up is read from the final logits, which this MLP helped set
RIGHT_A, RIGHT_B = C['logits'].argmax(-1) == Y, topB[2] == Y
lv.claim(bool((RIGHT_A == RIGHT_B).all()) and int(RIGHT_A.sum()) == 944 and int((~RIGHT_A).sum()) == n_wrong == 1040, 'model right at 944 positions, wrong at 1,040', covers=[int(RIGHT_A.sum()), n_wrong])
m_right = two('block 1 MLP mean where the model is right', float(ATT[13][RIGHT_A].mean()), float(ATTB[13][RIGHT_B].mean()))
m_wrong = two('block 1 MLP mean where the model is wrong', float(ATT[13][~RIGHT_A].mean()), float(ATTB[13][~RIGHT_B].mean()))
lv.claim(close(m_right * 944 + m_wrong * 1040, float(ATT[13].sum())) and m_right > 0 > m_wrong, 'right and wrong means recombine into the overall mean; the sign follows the outcome', covers=[m_right, m_wrong])
# a rival fixed before block 1 runs: the best character other than the truth on the lens after block 0
_l0 = lensA(C['h0.post']).copy()
np.put_along_axis(_l0, Y[..., None], -np.inf, -1)
RU0 = _l0.argmax(-1)
WD0 = np.moveaxis(W['head_w'][:, Y] - W['head_w'][:, RU0], 0, -1)
ATT0 = np.stack([(W['lnf_g'] * (p - p.mean(-1, keepdims=True)) / SC * WD0).sum(-1) for p in VECS])
RU0B = np.array([[int(np.argmax([(-np.inf if c == Y[k, t] else v) for c, v in enumerate(lens_b(stB5(k, t)[2])[0])])) for t in range(32)] for k in range(62)])
lv.claim(bool((RU0 == RU0B).all()), 'rival fixed after block 0: both routes pick the same character at every position')
fixed13 = two('block 1 MLP mean against a rival fixed after block 0', float(ATT0[13].mean()),
              float(np.mean([att_b(k, t, Y[k, t], RU0B[k, t])[0][13] for k in range(62) for t in range(32)])))
lv.claim(int(np.argmax(ATT0.mean((1, 2)))) == 13 and fixed13 > 0.9 and fixed13 > means[13] + 1, 'against a fixed rival block 1 MLP has the largest mean of the 14', covers=[fixed13])
NORMS = np.stack([np.linalg.norm(v, axis=-1) for v in VECS])
# L0H2's rows of the output matrix (l1 stream_parts test 6): head 2 of width d/4 owns rows 2*dh to 3*dh - 1
_dh = W['wte'].shape[1] // 4
lv.claim(NAMES[4] == 'L0H2' and (2 * _dh, 3 * _dh - 1) == (16, 23) and np.allclose(VECS[4], C['h0.z'][..., 2 * _dh:3 * _dh] @ W['h0.proj_w'][2 * _dh:3 * _dh], atol=1e-12), 'L0H2 owns rows 16 to 23 of h0.proj_w',
         covers=[2 * _dh, 3 * _dh - 1])
# the explore screen: block 1's MLP write against the token and position writes in each of the three views
for lab_, sel in [('BUCKI', NORMS[:, 0, 6]), ('BUCKINGHA', NORMS[:, 0, 10]), ('mean', NORMS.mean((1, 2)))]:
    lv.claim(sel[13] > 2 * sel[0] and sel[0] < sel[13] / 2 and sel[1] < sel[13] / 5 and sel[13] == sel.max(), f'{lab_}: block 1 MLP over twice the token write, over five times the position write, the longest',
             covers=[float(sel[0]), float(sel[1]), float(sel[13])])
lv.claim(max(float(NORMS[i].mean()) for i in (2, 3, 4, 5, 8, 9, 10, 11)) < 1.4 and max(float(NORMS[i][0, 6]) for i in (2, 3, 4, 5, 8, 9, 10, 11)) < 1.4
         and max(float(NORMS[i][0, 10]) for i in (2, 3, 4, 5, 8, 9, 10, 11)) < 1.4, 'no head writes more than 1.4 in the three views')
lv.claim(all(close(float(NORMS[i].mean()), float(np.mean([np.linalg.norm(LOOP[k][0][t][i]) for k in range(62) for t in range(32)]))) for i in range(14)), 'mean write norms by both routes',
         covers=[float(NORMS[i].mean()) for i in range(14)])
for (k, t) in [(0, 6), (0, 10), (48, 24), (1, 25), (2, 25)]:
    nb = [float(np.linalg.norm(p)) for p in LOOP[k][0][t]]
    lv.claim(np.allclose(nb, NORMS[:, k, t], atol=1e-12), f'write norms at ({k},{t})', covers=nb)
    lens_p = [float(lens_b(stB5(k, t)[s])[1][Y[k, t]]) for s in range(5)]
    lv.claim(np.allclose(lens_p, [float(sm(lensA(r[k, t]))[Y[k, t]]) for r in stagesA5], atol=1e-12), f'lens chances at ({k},{t})', covers=lens_p)
    ab, s = att_b(k, t, Y[k, t], RU[k, t])
    lv.claim(np.allclose(ab, ATT[:, k, t], atol=1e-12) and close(s, float(SC[k, t, 0])), f'contributions at ({k},{t})', covers=ab + [s, float(LD[k, t]), float(BIAS[k, t]), float(LD[k, t] - BIAS[k, t])])
    for s_ in range(5):
        p = sm(lensA(stagesA5[s_][k, t]))
        pb = lens_b(stB5(k, t)[s_])[1]
        lv.claim(np.allclose(sorted(p.tolist())[-2:], sorted(pb.tolist())[-2:], atol=1e-12), f'lens top-2 at ({k},{t}) reading {s_}', covers=sorted(p.tolist())[-2:])
ne = NORMS[:, 48, 24]
lv.claim(round(float(ne[9] / ne[11])) == 7 and float(ne[5] / ne[11]) > 10 and float(NORMS[11].mean() / ne[11]) > 6.5, 'L1H1 about seven times, L0H3 over ten times L1H3; L1H3 a seventh of its mean', covers=[7, 10])
lv.claim(X.shape[1] == 32 == W['wte'].shape[1] and X.shape[0] == 62, 'width 32, 62 windows', covers=[32, 62])
lv.claim(ATT.shape == (14, 62, 32) and close(float(ATT[13].max()), float(ATTB[13].max())), 'attribution grid')
lv.claim(NORMS[:, 48, 24][11] < NORMS[:, 48, 24][9] / 6, 'L1H3 near zero at the edge position')

# raw logits of M and S after BUCKINGHA (the trap)
Mi, Si = G.encode('M')[0], G.encode('S')[0]
P10 = np.stack([v[0, 10] for v in VECS])
rawM = (W['lnf_g'] * (P10 - P10.mean(-1, keepdims=True)) / SC[0, 10]) @ W['head_w'][:, Mi]
rawS = (W['lnf_g'] * (P10 - P10.mean(-1, keepdims=True)) / SC[0, 10]) @ W['head_w'][:, Si]
lv.claim(close(float(rawM[2] - rawS[2]), float(ATT[2, 0, 10])), 'L0H0: raw M minus raw S equals its difference contribution', covers=[float(rawM[2]), float(rawS[2])])

# coordinate c5 table of the l1 trap
c5 = [float(C['x0'][0, 10, 5]), float(C['h0.post'][0, 10, 5]), float(C['h1.post'][0, 10, 5])]
c5b = [float(LOOP[0][1][s][10][5]) for s in range(3)]
lv.claim(np.allclose(c5, c5b, atol=1e-12), 'c5 after each stage', covers=c5 + [c5[1] - c5[0], c5[2] - c5[1]])


# ---------------- zeroing a head (l3 edge, homework model answer): route A zeroes its z slice, route B its rows of proj_w
def fwd_zero(Wt, idx, layer, head, route):
    T = idx.shape[-1]
    Wt = dict(Wt)
    if route == 'B':
        P = Wt[f'h{layer}.proj_w'].copy()
        P[8 * head:8 * head + 8] = 0
        Wt[f'h{layer}.proj_w'] = P
        return G.forward_logits(Wt, idx)
    x = Wt['wte'][idx] + Wt['wpe'][:T]
    mask = np.triu(np.full((T, T), -np.inf), 1)
    for i in range(2):
        g = lambda k: Wt[f'h{i}.{k}']  # noqa: E731
        a = G._ln(x, g('ln1_g'), g('ln1_b'))
        qkv = a @ g('qkv_w') + g('qkv_b')
        q, k_, v = [np.swapaxes(qkv[..., j * 32:(j + 1) * 32].reshape(*idx.shape, 4, 8), -2, -3) for j in range(3)]
        z = np.swapaxes(G._softmax(q @ np.swapaxes(k_, -1, -2) / np.sqrt(8) + mask) @ v, -2, -3).reshape(*idx.shape, 32)
        if i == layer:
            z = z.copy()
            z[..., 8 * head:8 * head + 8] = 0
        x = x + z @ g('proj_w') + g('proj_b')
        x = x + np.maximum(G._ln(x, g('ln2_g'), g('ln2_b')) @ g('fc_w') + g('fc_b'), 0) @ g('out_w') + g('out_b')
    return G._ln(x, Wt['lnf_g'], Wt['lnf_b']) @ Wt['head_w'] + Wt['head_b']


ld0 = float(LD[0, 10])
for L in range(2):
    for h in range(4):
        za, zb = fwd_zero(W, X[:1], L, h, 'A')[0, 10], fwd_zero(W, X[:1], L, h, 'B')[0, 10]
        two(f'fall when L{L}H{h} is zeroed', ld0 - float(za[Mi] - za[Si]), ld0 - float(zb[Mi] - zb[Si]))

# ---------------- hand cases (matrix product and an explicit loop)
WU3 = np.array([[2, 0, -1], [0, 1, 1], [1, -1, 0]], float)
st = [np.array([1, 0, 0.]), np.array([1, 1, 0.]), np.array([0, 1, -1.])]
for s_ in st:
    lv.claim(np.allclose(s_ @ WU3, [sum(s_[i] * WU3[i, j] for i in range(3)) for j in range(3)]), f'hand logits {s_ @ WU3}')
pB = [float(np.exp(s_ @ WU3)[1] / np.exp(s_ @ WU3).sum()) for s_ in st]
two('p(B) after the MLP', pB[2], 1 / (1 + math.exp(-3) + math.exp(-1)))
lv.claim(close(pB[0], 1 / (math.exp(2) + 1 + math.exp(-1))) and close(pB[1], math.e / (math.exp(2) + math.e + 1)), 'p(B) after embedding and head', covers=pB + [2 / 3])
wB, wA = WU3[:, 1], WU3[:, 0]
writes = [np.array([1, 0, 0.]), np.array([0, 1, 0.]), np.array([-1, 0, -1.])]
lv.claim([float(x @ wB) for x in writes] == [0, 1, 1] and [float(x @ (wB - wA)) for x in writes] == [-2, 1, 4] and float(st[2] @ (wB - wA)) == 3, 'hand attributions 0, 1, 1 and -2, 1, 4', covers=[3, 2, 4])
zz, WO = np.array([2., -1.]), np.array([[1., 0, 2], [3, 1, -1]])
lv.claim((zz @ WO).tolist() == [-1, -1, 5] and (2 * WO[0]).tolist() == [2, 0, 4] and (-1 * WO[1]).tolist() == [-3, -1, 1], 'two heads by hand')


def lnv(x):
    x = np.array(x, float)
    m = x.mean()
    return (x - m) / np.sqrt(((x - m) ** 2).mean())


la, lb, lab = lnv([1, 0, 0]), lnv([0, 2, 0]), lnv([1, 2, 0])
lv.claim(np.allclose(lab, [0, math.sqrt(1.5), -math.sqrt(1.5)]) and np.allclose(la + lb, [1 / math.sqrt(2), 1 / math.sqrt(2), -math.sqrt(2)]), 'layer norm of the sum vs sum of norms',
         covers=list(la) + list(lb) + list(lab) + list(la + lb) + [math.sqrt(2 / 9), math.sqrt(8 / 9), math.sqrt(2 / 3), 1 / 3, 2 / 3, 0.5])
# quiz and review hand items
lv.claim(close(1 / (2 * math.e + 1), 0.155, 2e-3) and close(math.exp(3) / (1 + math.e + math.exp(3)), 0.844, 1e-3), 'softmax items', covers=[1 / (2 * math.e + 1), math.exp(3) / (1 + math.e + math.exp(3)), 3 / 4, 1 / 3, math.exp(3)])
lv.claim(close(3 / 4, 0.75) and close(1 / 3, 0.333333, 1e-5), 'quarter and third items', covers=[3 / 4, 1 / 3])
lv.claim(close(1 + math.e + math.exp(3), 23.81, 1e-3), 'denominator', covers=[2.718, 20.09])
lv.claim(close(5.2 - 3.9 - 0.3, 1.0) and close(5.2 - 3.9 + 0.3, 1.6) and close(5.2 - 3.9, 1.3) and close(2.1 - 2.6, -0.5) and close(-(2.1 - 2.6), 0.5) and close((2 - 1) / 0.8, 1.25) and close(2 / 0.8, 2.5) and close(-1 / 0.8, -1.25),
         'hand differences', covers=[5.2 - 3.9 - 0.3, 5.2 - 3.9 + 0.3, 5.2 - 3.9, 2.1 - 2.6, -(2.1 - 2.6), (2 - 1) / 0.8, 2 / 0.8, -1 / 0.8, 2.1, 0.8, 5.2, 3.9, 0.3, 2.6])
lv.claim((60 + 240) / 500 == 0.6 and 240 / 500 == 0.48 and 200 / 500 == 0.4 and 60 + 240 + 200 == 500, 'first agreeing quiz', covers=[0.6, 0.48, 0.4, 500, 60, 240, 200])
lv.claim(len(G.VOCAB) == 65 and len(NAMES) + 1 == 15, 'vocabulary 65; 14 parts plus the bias term', covers=[65, 15])
lv.claim(close(-1 * 3 + 1 * -1, -4) and close(1 + (-4), -3), 'quiz dot -4 and the slip -3', covers=[-1 * 3 + 1 * -1, 1 + (-4)])

# literal givens
for t_, why in [('0.42', 'an illustrative desk attribution in a transfer screen, given in the prompt'), ('0.25', 'an illustrative desk attribution in a transfer screen'),
                ('0.07', 'an illustrative desk attribution in a transfer screen'), ('0.60', 'an illustrative desk score in a transfer screen'),
                ('0.55', 'an illustrative lens curve in a transfer screen'), ('0.83', 'an illustrative lens curve in a transfer screen'),
                ('72.15', 'a quoted price in an example blotter line'), ('3.1', 'a hypothetical head contribution in a quiz prompt'),
                ('10^-9', 'test tolerances'), ('10^-6', 'test tolerances'), ('10^-5', 'the layer-norm epsilon'), ('1e-5', 'the layer-norm epsilon'), ('0.38', 'a test threshold under the measured 0.3944')]:
    LIT(t_, why=why)
R2 = I.held_out(TXT[:100000])
cc2 = G.forward_cache(W, R2[0])
lv.claim(I.lens_curve(W, cc2, R2[1])[2] > 0.38, 'training-slice threshold holds')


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

# ---------------- problem set (problems-1.json): hand cases, route A NumPy, route B exact fractions and plain loops
from fractions import Fraction as Fr  # noqa: E402


def pw(i, j):
    return f'items[{i}].parts[{j}].widget'


def soft(z, k):
    zz = np.array(z, float)
    e = np.exp(zz - zz.max())
    return float(e[k] / e.sum())


def soft_b(z, k):                     # route B: the closed form 1 / sum_j e^(z_j - z_k), plain floats
    return 1.0 / sum(math.exp(v - z[k]) for v in z)


# problem 1: the FX stream, the lens, the first agreeing reading
x0p, zp, WOp, mlp_p = np.array([1.0, 0.0]), np.array([3.0, -1.0]), np.array([[0.5, 0.5], [1.0, -1.0]]), np.array([1.0, -2.0])
WUp = np.array([[1.0, 0.0, -1.0], [0.0, 1.0, 0.5]])             # columns up, flat, down
heads_p = [zp[h] * WOp[h] for h in range(2)]
s_att = x0p + zp @ WOp
two('problem 1 split heads add to z W_O', float(np.abs(sum(heads_p) - zp @ WOp).max()), 0.0)
s_fin = s_att + mlp_p
st_b = [[Fr(1), Fr(0)]]
st_b.append([st_b[0][c] + Fr(3) * Fr(WOp[0][c]).limit_denominator() + Fr(-1) * Fr(WOp[1][c]).limit_denominator() for c in range(2)])
st_b.append([st_b[1][c] + Fr(mlp_p[c]).limit_denominator() for c in range(2)])
lg = [x @ WUp for x in (x0p, s_att, s_fin)]
lg_b = [[sum(float(v[c]) * WUp[c][t] for c in range(2)) for t in range(3)] for v in st_b]
two('problem 1 stream after attention', float(s_att[0]), float(st_b[1][0]))
E('problems', pw(0, 0) + '.answer', float(s_att[0]))
E('problems', pw(0, 0) + '.wrong[0].value', float((zp @ WOp)[0])); E('problems', pw(0, 0) + '.wrong[1].value', float((x0p + heads_p[0])[0]))
E('problems', pw(0, 0) + '.wrong[2].value', float((x0p + heads_p[0] - heads_p[1])[0]))
lv.claim(np.allclose(s_att, [1.5, 2.5]) and np.allclose(heads_p[0], [1.5, 1.5]) and np.allclose(heads_p[1], [-1, 1]) and np.allclose(s_fin, [2.5, 0.5]),
         'problem 1 head writes (1.5, 1.5), (-1, 1); streams (1.5, 2.5), (2.5, 0.5)', covers=list(heads_p[0]) + list(heads_p[1]) + list(s_att) + list(s_fin))
lv.claim(np.allclose(lg[0], [1, 0, -1]) and np.allclose(lg[1], [1.5, 2.5, -0.25]) and np.allclose(lg[2], [2.5, 0.5, -2.25]) and np.allclose(lg, lg_b),
         'problem 1 lens logits by stage, two routes', covers=[float(v) for r in lg for v in r] + [float(-WUp[0][2] * s_att[0]), float(WUp[1][2] * s_att[1]), 3.75, 2.75, 4.75, 1.75])
P_att = two('problem 1 lens flat after attention', soft(lg[1], 1), soft_b(lg_b[1], 1))
E('problems', pw(0, 1) + '.answer', round(P_att, 4))
E('problems', pw(0, 1) + '.wrong[0].value', round(soft(lg[1][:2], 1), 4)); E('problems', pw(0, 1) + '.wrong[1].value', round(float(lg[1][1] / lg[1].sum()), 4))
P_fin = two('problem 1 lens up after the MLP', soft(lg[2], 0), soft_b(lg_b[2], 0))
E('problems', pw(0, 2) + '.answer', round(P_fin, 4))
E('problems', pw(0, 2) + '.wrong[0].value', round(soft(lg[1], 0), 4)); E('problems', pw(0, 2) + '.wrong[1].value', round(soft(lg[2][:2], 0), 4))
tops = [int(np.argmax(r)) for r in lg]
first = next(k for k, t in enumerate(tops) if t == tops[-1])
E('problems', pw(0, 3) + '.answer', first)
lv.claim(tops == [0, 1, 0] and first == 0, 'problem 1 top guesses up, flat, up: first agreeing reading 0 though reading 1 disagrees')
lv.claim(lv.files['problems-1']['items'][0]['parts'][3]['widget']['wrong'][0]['value'] == len(tops) - 1, 'problem 1 slip "stays" is the last reading')

# problem 2: the frozen divisor against a real removal
e_, m_, g_ = np.array([1.0, 0, 2]), np.array([2.0, -1, -1]), np.array([0.0, 3, 0])
wv, BIAS = np.array([2.0, -1, 0]), 0.25


def ln_c(v):
    return v - v.mean()


xs = e_ + m_ + g_
s_ = float(np.std(xs))
s_b = math.sqrt(sum((float(v) - sum(map(float, xs)) / 3) ** 2 for v in xs) / 3)
two('problem 2 divisor', s_, s_b)
two('problem 2 divisor is sqrt(2/3)', s_, math.sqrt(2 / 3))
E('problems', pw(1, 0) + '.answer', round(s_, 4))
E('problems', pw(1, 0) + '.wrong[0].value', round(float(np.std(xs, ddof=1)), 4)); E('problems', pw(1, 0) + '.wrong[1].value', round(float(np.var(xs)), 4))
contrib = [float(ln_c(p) @ wv / s_) for p in (e_, m_, g_)]
contrib_b = [sum((float(p[c]) - sum(map(float, p)) / 3) * float(wv[c]) for c in range(3)) / s_b for p in (e_, m_, g_)]
lv.claim(np.allclose(contrib, contrib_b), 'problem 2 contributions two routes', covers=contrib + [float(ln_c(g_) @ wv), float(ln_c(xs) @ wv), float(xs.mean()), float(g_.mean())])
D1 = two('problem 2 parts add to the normed difference', sum(contrib), float(ln_c(xs) @ wv / s_))
E('problems', pw(1, 1) + '.answer', round(contrib[2], 4))
E('problems', pw(1, 1) + '.wrong[0].value', round(float(g_ @ wv / s_), 4)); E('problems', pw(1, 1) + '.wrong[1].value', round(float(ln_c(g_) @ wv * s_), 4))
E('problems', pw(1, 1) + '.wrong[2].value', round(-contrib[2], 4))
lv.shown_route('problems', pw(1, 1), lambda a, b: a / b, (-4, 0.8165), exact_inputs=(-4, s_))
E('problems', pw(1, 2) + '.answer', round(D1 + BIAS, 4))
E('problems', pw(1, 2) + '.wrong[0].value', round(D1, 4)); E('problems', pw(1, 2) + '.wrong[1].value', round(float(xs @ wv) / 0.8165 + BIAS, 4))
lv.shown_route('problems', pw(1, 2), lambda a, b, c: a / b + c, (2, 0.8165, 0.25), exact_inputs=(2, s_, BIAS))
lv.shown_route('problems', pw(1, 2), lambda a, b, c, d: a + b + c + d, (1.2247, 6.1237, -4.8990, 0.25), label='the three printed contributions plus the bias')
xz = e_ + m_
s2_ = float(np.std(xz))
two('problem 2 divisor without the head', s2_, math.sqrt(8 / 3))
D2 = float(ln_c(xz) @ wv / s2_ + BIAS)
D2b = sum((float(xz[c]) - float(xz.mean())) * float(wv[c]) for c in range(3)) / math.sqrt(sum((float(v) - 1.0) ** 2 for v in xz) / 3) + BIAS
two('problem 2 difference without the head', D2, D2b)
E('problems', pw(1, 3) + '.answer', round(D2, 4))
E('problems', pw(1, 3) + '.wrong[0].value', round(float(ln_c(xz) @ wv / s_ + BIAS), 4)); E('problems', pw(1, 3) + '.wrong[1].value', round(D2 - BIAS, 4))
lv.shown_route('problems', pw(1, 3), lambda a, b, c: a / b + c, (6, 1.6330, 0.25), exact_inputs=(6, s2_, BIAS))
for wid, route in (('frozen', 6 / 0.8165 + 0.25), ('nobias', 6 / 1.633)):
    lv.slip('problems', 'items[1].parts[3]', wid, ('printed', route))
lv.claim(np.allclose(xz, [3, -1, 1]) and np.allclose(ln_c(xz), [2, -2, 0]) and abs(s2_ / s_ - 2) < 1e-12,
         'problem 2 stream (3, -1, 1), centred (2, -2, 0); the divisor doubles', covers=[float(ln_c(xz) @ wv), round(s2_, 4), round(D2 - (D1 + BIAS), 4)])
lv.claim(abs((contrib[0] + contrib[1]) / 2 - (D2 - BIAS)) < 1e-12, 'problem 2 the other writes halve: together 7.3485 to 3.6742',
         covers=[round(contrib[0] + contrib[1], 4), round(D2 - BIAS, 4)])

# problem 3: the six-block table
cnt = [int(r[1].replace(',', '')) for r in lv.files['problems-1']['items'][2]['canvas']['params']['rows']]
chs = [float(r[2]) for r in lv.files['problems-1']['items'][2]['canvas']['params']['rows']]
lv.claim(sum(cnt) == 2000 and cnt == [120, 180, 260, 340, 380, 300, 420], 'problem 3 counts add to the 2,000 positions', covers=cnt + [2000])
rise = [chs[k] - chs[k - 1] for k in range(1, 7)]
fac = [chs[k] / chs[k - 1] for k in range(1, 7)]
best = 1 + int(np.argmax(rise))
best_b = max(range(1, 7), key=lambda k: chs[k] - chs[k - 1])
two('problem 3 largest rise', best, best_b)
E('problems', pw(2, 0) + '.answer', best)
E('problems', pw(2, 0) + '.wrong[0].value', 1 + int(np.argmax(fac))); E('problems', pw(2, 0) + '.wrong[1].value', 1 + int(np.argmax(chs[1:])))
lv.claim(np.allclose(rise, [0.05, 0.06, 0.12, 0.09, 0.05, 0.03]), 'problem 3 rises by block', covers=[round(r, 2) for r in rise] + chs)
E('problems', pw(2, 1) + '.answer', round(chs[3] / chs[2], 2))
E('problems', pw(2, 1) + '.wrong[0].value', round(chs[3] - chs[2], 2)); E('problems', pw(2, 1) + '.wrong[1].value', round(chs[2] / chs[3], 2))
E('problems', pw(2, 2) + '.answer', round(max(fac), 2))
E('problems', pw(2, 2) + '.wrong[0].value', round(fac[2], 2)); E('problems', pw(2, 2) + '.wrong[1].value', round(chs[6] / chs[0], 2))
lv.claim([round(f, 2) for f in fac] == [2.0, 1.6, 1.75, 1.32, 1.14, 1.07] and int(np.argmax(fac)) + 1 == 1, 'problem 3 factors by block; the largest is block 1',
         covers=[round(f, 2) for f in fac])
cum = np.cumsum(cnt)
med = int(np.argmax(cum >= sum(cnt) / 2))
med_b = next(k for k in range(7) if sum(cnt[:k + 1]) >= 1000)
two('problem 3 median first agreeing reading', med, med_b)
E('problems', pw(2, 3) + '.answer', med)
E('problems', pw(2, 3) + '.wrong[0].value', int(np.argmax(cnt))); E('problems', pw(2, 3) + '.wrong[1].value', 3)
lv.claim(list(cum[:5]) == [120, 300, 560, 900, 1280] and cum[3] < 1000 <= cum[4], 'problem 3 running totals', covers=[int(c) for c in cum[:5]] + [1000])
lv.claim(cnt[6] == 420, 'problem 3 positions first agreeing only at reading 6', covers=[420])

# engine pass AM (1308): numbers inside \sqrt{} are now read by coverage; problems-1 item 2 part 4 prints \sqrt{8/3}, the variance of (3, -1, 1) with the n divisor
lv.claim(abs(sum((x - 1) ** 2 for x in (3, -1, 1)) / 3 - 8 / 3) < 1e-12, 'problem 2 part 4: the variance of (3, -1, 1) is 8/3 (divisor n)', covers=[8 / 3])
lv.check_wrongs()
lv.check_slips()
lv.report()
