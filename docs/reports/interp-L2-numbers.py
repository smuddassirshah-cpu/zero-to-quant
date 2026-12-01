"""Build the induction model, check app/content/data/ai/interp-induction-2l.json byte for byte, and recompute every number
stated in interp level 2 (Induction heads) from the rounded file.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only interp-L2
(NumPy only; strict coverage; prints ALL AGREE and exits 0 when every check passes). `--write` rewrites the weights file.

The model is hand-built (docs/briefs/interp.md, "The induction model", after build(seed=0, noise=0.02) in
docs/briefs/ai-36-scripts/induction.py): L0H0 a previous-token head on positions, L0H1 a uniform decoy, L1H0 an induction head,
L1H1 a duplicate-token decoy; every matrix then gets N(0, 0.02^2) noise from default_rng(0) in the order listed; numbers kept
to 6 significant figures. Route A: interp_ops_l2.run_model (vectorised). Route B: a per-position loop forward written here.
Every code widget is run in CPython with the page's judge (solution passes, starter fails, each mutant first fails its test).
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
FILE = os.path.join(DATA, 'interp-induction-2l.json')
sys.path.insert(0, os.path.join(APP, 'tools'))
sys.path.insert(0, DATA)

V, H = 10, 8
BOS, VV, T = V, V + 1, 2 * H + 1
tok, pos, prv, out = slice(0, VV), slice(VV, VV + T), slice(VV + T, 2 * VV + T), slice(2 * VV + T, 3 * VV + T)
D = 3 * VV + T
BETA = 8.0


def build(seed=0, noise=0.02):
    rng = np.random.default_rng(seed)
    WE = np.zeros((VV, D)); WE[:, tok] = np.eye(VV)
    WP = np.zeros((T, D)); WP[:, pos] = np.eye(T)
    c0, c1, c3 = np.sqrt(BETA * np.sqrt(T)), np.sqrt(BETA * np.sqrt(VV)), np.sqrt(2 * np.sqrt(VV))
    Q0 = np.zeros((D, T)); Q0[pos, :] = np.eye(T) * c0
    K0 = np.zeros((D, T)); K0[pos, :] = np.eye(T, k=1) * c0
    V0 = np.zeros((D, VV)); V0[tok, :] = np.eye(VV)
    O0 = np.zeros((VV, D)); O0[:, prv] = np.eye(VV)
    Q1 = np.zeros((D, T)); K1 = np.zeros((D, T))
    V1 = np.zeros((D, VV)); V1[tok, :] = np.eye(VV)
    O1 = np.zeros((VV, D)); O1[:, tok] = 0.3 * np.eye(VV)
    Q2 = np.zeros((D, VV)); Q2[tok, :] = np.eye(VV) * c1
    K2 = np.zeros((D, VV)); K2[prv, :] = np.eye(VV) * c1
    Q2[tok, BOS] = c1
    K2[tok, :] = 0; K2[BOS, BOS] = c1 / 2
    Q2[BOS, :] = 0; K2[prv.start + BOS, :] = 0
    V2 = np.zeros((D, VV)); V2[tok, :] = np.eye(VV); V2[BOS, BOS] = 0
    O2 = np.zeros((VV, D)); O2[:, out] = np.eye(VV)
    Q3 = np.zeros((D, VV)); Q3[tok, :] = np.eye(VV) * c3
    K3 = np.zeros((D, VV)); K3[tok, :] = np.eye(VV) * c3
    V3 = np.zeros((D, VV)); V3[tok, :] = np.eye(VV)
    O3 = np.zeros((VV, D)); O3[:, prv] = 0.1 * np.eye(VV)
    WU = np.zeros((D, V)); WU[out.start:out.start + V, :] = np.eye(V) * BETA
    heads = [[(Q0, K0, V0, O0), (Q1, K1, V1, O1)], [(Q2, K2, V2, O2), (Q3, K3, V3, O3)]]
    nz = lambda a: a + noise * rng.standard_normal(a.shape)  # noqa: E731
    return dict(WE=nz(WE), WP=nz(WP), WU=nz(WU), heads=[[tuple(nz(m) for m in h) for h in L] for L in heads])


def sig6(a):
    return [sig6(x) for x in a] if isinstance(a, (list, np.ndarray)) and np.ndim(a) > 0 else float(f'{float(a):.6g}')


def file_text(Wb):
    d = {'config': {'vocab': 11, 'bos': BOS, 'T': T, 'D': D, 'slots': {'token': [0, 10], 'position': [11, 27], 'previous': [28, 38], 'output': [39, 49]},
                    'heads': {'L0H0': 'previous token', 'L0H1': 'decoy', 'L1H0': 'induction', 'L1H1': 'decoy'}},
         'W_E': sig6(Wb['WE']), 'W_pos': sig6(Wb['WP']), 'W_U': sig6(Wb['WU']),
         'layers': [[{k: sig6(m) for k, m in zip(('W_Q', 'W_K', 'W_V', 'W_O'), h)} for h in L] for L in Wb['heads']]}
    return json.dumps(d, separators=(',', ':')) + '\n'


TEXT = file_text(build(0))
if '--write' in sys.argv:
    open(FILE, 'w').write(TEXT)
    print('wrote', FILE, os.path.getsize(FILE))
    sys.exit(0)

from numbers_lib import Level, ZQ_LIB  # noqa: E402
import interp_ops_l2 as I2  # noqa: E402

lv = Level('interp', 2, coverage='strict')
E, LIT = lv.expect, lv.literal
lv.claim(open(FILE).read() == TEXT, 'interp-induction-2l.json regenerates byte for byte')
lv.claim(os.path.getsize(FILE) < 256 * 1024, f'file size {os.path.getsize(FILE)} under 256 KB')


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


MOD = I2.load_induction(FILE)
L = MOD['layers']
SEQS = I2.induction_seqs(1, 200)
HEADS = [(0, 0), (0, 1), (1, 0), (1, 1)]
lv.claim(sum(m.size for m in [MOD['W_E'], MOD['W_pos'], MOD['W_U']] + [h[k] for lay in L for h in lay for k in h]) == 11900, '11,900 numbers in the file', covers=[11900])


# ---------------- route B: a per-position loop forward
def loop_forward(seq):
    n = len(seq)
    r = [MOD['W_E'][seq[i]] + MOD['W_pos'][i] for i in range(n)]
    pats = {}
    for l, layer in enumerate(L):
        new = [x.copy() for x in r]
        for h, hd in enumerate(layer):
            dh = hd['W_Q'].shape[1]
            P = np.zeros((n, n))
            for i in range(n):
                q = r[i] @ hd['W_Q']
                sc = [float(q @ (r[j] @ hd['W_K'])) / math.sqrt(dh) for j in range(i + 1)]
                m = max(sc)
                e = [math.exp(s - m) for s in sc]
                tot = sum(e)
                for j in range(i + 1):
                    P[i, j] = e[j] / tot
                    new[i] = new[i] + P[i, j] * ((r[j] @ hd['W_V']) @ hd['W_O'])
            pats[(l, h)] = P
        r = new
    return np.array([x @ MOD['W_U'] for x in r]), pats


def losses_b(logits, seq):
    out = []
    for i in range(len(seq) - 1):
        z = logits[i]
        m = max(z)
        out.append(-(z[seq[i + 1]] - m - math.log(sum(math.exp(v - m) for v in z))))
    return out


def rule_scores(a, half=8):
    n = a.shape[0]
    return {'previous': float(np.mean([a[i, i - 1] for i in range(1, n)])), 'bos': float(np.mean([a[i, 0] for i in range(1, n)])),
            'same_token': float(np.mean([a[i, i - half] for i in range(half + 1, n)])), 'induction': float(np.mean([a[i, i - half + 1] for i in range(half + 1, n)]))}


RUN_A = [I2.run_model(MOD, q) for q in SEQS]
RUN_B = [loop_forward(list(q)) for q in SEQS]
lv.claim(max(float(np.abs(a[0] - b[0]).max()) for a, b in zip(RUN_A, RUN_B)) < 1e-9, 'route A and route B logits agree on all 200 sequences')
POSA = np.array([I2.token_losses(a[0], q) for a, q in zip(RUN_A, SEQS)])
POSB = np.array([losses_b(b[0], list(q)) for b, q in zip(RUN_B, SEQS)])
FIRST = two('first-half loss', float(POSA[:, :8].mean()), float(POSB[:, :8].mean()))
SECOND = two('second-half loss', float(POSA[:, 9:].mean()), float(POSB[:, 9:].mean()))
hl_ = I2.half_losses(MOD, SEQS)
lv.claim(close(FIRST, hl_[0]) and close(SECOND, hl_[1]), 'half_losses agrees')
# Olsson et al. (2022): ICL score = loss on a late token minus loss on an early token, so negative means in-context learning
icl = two('in-context learning score (late minus early)', SECOND - FIRST, float(POSB[:, 9:].mean() - POSB[:, :8].mean()), covers=[SECOND - FIRST])
lv.claim(round(SECOND - FIRST, 3) == -2.434 and round(round(SECOND, 4) - round(FIRST, 4), 3) == -2.434, 'stated -2.434 from both the exact and the rounded halves', covers=[-2.434, 2.434])
pm = [two(f'mean loss at position {i}', float(POSA[:, i].mean()), float(POSB[:, i].mean())) for i in range(16)]
lv.claim(pm[8] > 1 and pm[9] < 1 and all(x > 1 for x in pm[:9]) and max(pm[9:]) < 0.02, 'loss first below 1 at position 9', covers=[max(pm[9:])])
lv.claim(close(math.log(10), 2.302585, 1e-6), 'ln 10', covers=[math.log(10)])
# l7 s6 (audit fix pass): the token at 8 has no earlier copy, so the induction circuit cannot help there; but the repeat always
# starts at 9 with the token at 1, so a positional head could (docs/reports/interp-concepts.py 'L2:position-8-is-predictable')
lv.claim(bool((SEQS[:, 9] == SEQS[:, 1]).all()) and all(len(set(x[1:9].tolist())) == 8 for x in SEQS) and pm[8] > math.log(10),
         'l7 s6: position 8 has no earlier copy of its token, the repeat starts at 9 with the token at 1, and the loss at 8 sits above ln 10', covers=[])


# l7 s6 (fix-pass read, finding 1): each distractor is false on the shipped model, so the key is the only true option
def _row8_hook(fn):
    def hk(l, h, o):
        if (l, h) == (1, 0):
            o = o.copy()
            o[8] = fn(o[8])
            return o
    return hk


_x5, _nobos, _maxw, _copy = [], [], [], []
for q, (lg_, c_) in zip(SEQS, RUN_A):
    _x5.append(float(I2.token_losses(I2.run_model(MOD, q, hook=_row8_hook(lambda v: 5 * v))[0], q)[8]))
    hd_, r_ = L[1][0], c_['resid'][1]
    sc_ = ((r_ @ hd_['W_Q']) @ (r_ @ hd_['W_K']).T / math.sqrt(hd_['W_Q'].shape[1]))[8, 1:9]   # L1H0 row 8 with BOS masked out
    w_ = np.exp(sc_ - sc_.max())
    w_ /= w_.sum()
    _maxw.append(float(w_.max()))
    new8 = w_ @ (r_[1:9] @ hd_['W_V']) @ hd_['W_O']
    _nobos.append(float(I2.token_losses(I2.run_model(MOD, q, hook=_row8_hook(lambda v, n=new8: n))[0], q)[8]))
    _copy.append(float(np.mean([c_['pattern'][(1, 0)][i][i - 7] for i in range(9, 16)])))
_row8 = {hd: np.array([c_['pattern'][hd][8] for _, c_ in RUN_A]) for hd in HEADS}
# `weak`: five times L1H0's output at row 8 raises the loss there instead of lowering it, while the same head copies at rows 9 to 15
lv.claim(np.mean(_x5) > pm[8] > 2 and np.mean(_copy) > 0.8,
         f'l7 s6 `weak` false: L1H0 row-8 output x5 takes the loss at 8 from {pm[8]:.4f} to {np.mean(_x5):.4f}; copy weight at rows 9 to 15 {np.mean(_copy):.4f}', covers=[])
# `mask`: the causal mask leaves positions 0 to 8 open to row 8 of every head; L0H0 reads position 7
lv.claim(all(bool((_row8[hd][:, :9] > 0).all()) for hd in HEADS) and float(_row8[(0, 0)][:, 7].min()) > 0.99,
         'l7 s6 `mask` false: row 8 of every head weights all of positions 0 to 8; L0H0 puts over 0.99 on position 7', covers=[])
# `bos`: there is no earlier copy to be drawn from. With BOS masked out of L1H0's row 8 the weight spreads (no position above 0.5,
# against a mean copy weight over 0.8 at rows 9 to 15) and the loss at 8 stays far above the second half's
lv.claim(all(q[8] not in q[:8] for q in SEQS.tolist()) and float(_row8[(1, 0)][:, 0].min()) > 0.9 and max(_maxw) < 0.5 < 0.8 < np.mean(_copy)
         and np.mean(_nobos) > 1 > 10 * max(pm[9:]),
         f'l7 s6 `bos` false: no earlier copy at 8; L1H0 rests on BOS (min {float(_row8[(1, 0)][:, 0].min()):.4f}); without BOS its row 8 '
         f'puts at most {max(_maxw):.4f} on a position and the loss at 8 is {np.mean(_nobos):.4f}', covers=[])
SCA = {hd: {k: float(np.mean([rule_scores(a[1]['pattern'][hd])[k] for a in RUN_A])) for k in ('previous', 'bos', 'same_token', 'induction')} for hd in HEADS}
SCB = {hd: {k: float(np.mean([rule_scores(b[1][hd])[k] for b in RUN_B])) for k in ('previous', 'bos', 'same_token', 'induction')} for hd in HEADS}
for hd in HEADS:
    for k in SCA[hd]:
        two(f'L{hd[0]}H{hd[1]} {k} score', SCA[hd][k], SCB[hd][k])
c0, p0 = RUN_A[0][1], RUN_B[0][1]
for hd in HEADS:
    for k, v in rule_scores(c0['pattern'][hd]).items():
        two(f'sequence 1 L{hd[0]}H{hd[1]} {k}', v, rule_scores(p0[hd])[k])
lv.claim(SEQS[0].tolist() == [10, 5, 1, 0, 9, 8, 7, 3, 2, 5, 1, 0, 9, 8, 7, 3, 2], 'first sequence')
two('L0H0 weight from 1 to BOS', float(c0['pattern'][(0, 0)][1, 0]), float(p0[(0, 0)][1, 0]))
lv.claim(np.allclose(c0['pattern'][(1, 0)][12], p0[(1, 0)][12], atol=1e-12), 'L1H0 row 12', covers=[float(c0['pattern'][(1, 0)][12][5]), float(c0['pattern'][(1, 0)][12][0])])
for hd in HEADS:
    lv.claim(np.allclose(c0['pattern'][hd], p0[hd], atol=1e-12), f'L{hd[0]}H{hd[1]} pattern on sequence 1 (every cell drawn)',
             covers=[round(float(x), 2) for x in np.unique(np.round(c0['pattern'][hd], 2))] + [round(float(x), 1) for x in np.unique(np.round(c0['pattern'][hd], 1))])
gap = two('largest gap between the L0H0 patterns of sequences 1 and 2', float(np.abs(c0['pattern'][(0, 0)] - RUN_A[1][1]['pattern'][(0, 0)]).max()), float(np.abs(p0[(0, 0)] - RUN_B[1][1][(0, 0)]).max()))
for k in (0, 1):
    two(f'sequence {k + 1} L0H0 previous', rule_scores(RUN_A[k][1]['pattern'][(0, 0)])['previous'], rule_scores(RUN_B[k][1][(0, 0)])['previous'])
S5Q = I2.induction_seqs(5, 200)
F5, S5 = I2.half_losses(MOD, S5Q)
F5b = [losses_b(loop_forward(list(q))[0], list(q)) for q in S5Q]
two('seed 5 first half', F5, float(np.mean([np.mean(x[:8]) for x in F5b])))
two('seed 5 second half', S5, float(np.mean([np.mean(x[9:]) for x in F5b])))
f20, s20 = I2.half_losses(MOD, I2.induction_seqs(5, 20))
lv.claim(close(f20 - s20, float(np.mean([np.mean(x[:8]) for x in F5b[:20]]) - np.mean([np.mean(x[9:]) for x in F5b[:20]]))), 'seed 5, 20 sequences')
lv.claim(math.factorial(10) // 2 == 1814400, '10!/2! orderings', covers=[1814400])

# ---------------- circuits: matrix products against explicit loops
PQK = MOD['W_pos'] @ L[0][0]['W_Q'] @ L[0][0]['W_K'].T @ MOD['W_pos'].T / np.sqrt(17)
pq_loop = np.array([[sum(float(MOD['W_pos'][i] @ L[0][0]['W_Q'][:, k]) * float(MOD['W_pos'][j] @ L[0][0]['W_K'][:, k]) for k in range(17)) / math.sqrt(17) for j in range(17)] for i in range(17)])
lv.claim(np.allclose(PQK, pq_loop, atol=1e-10), 'positional QK by two routes', covers=[round(float(x), 1) for x in np.unique(np.round(PQK, 1))])
band = [float(PQK[i, i - 1]) for i in range(1, 17)]
lv.claim(abs(np.mean(band) - 8) < 0.2 and min(band) > 7.5, 'band near 8', covers=[float(np.mean(band)), min(band), max(band), float(PQK[5, 4])])
TQK = MOD['W_E'] @ L[0][0]['W_Q'] @ L[0][0]['W_K'].T @ MOD['W_E'].T / np.sqrt(17)
lv.claim(0.04 < float(np.abs(TQK).max()) < 0.05, 'token QK largest size 0.0436, so under 0.05', covers=[0.05, float(np.abs(TQK).max())] + [round(float(x), 2) for x in np.unique(np.round(TQK, 2))])
OV0 = (MOD['W_E'] @ L[0][0]['W_V'] @ L[0][0]['W_O'])[:, 28:39]
ov_loop = np.array([[sum(MOD['W_E'][t] @ L[0][0]['W_V'][:, k] * L[0][0]['W_O'][k, 28 + s] for k in range(11)) for s in range(11)] for t in range(11)])
lv.claim(np.allclose(OV0, ov_loop, atol=1e-10) and 0.07 < float(np.abs(OV0 - np.diag(np.diag(OV0))).max()) < 0.08, 'OV by two routes; largest off-diagonal 0.0732, so under 0.08', covers=[0.08, float(np.mean(np.diag(OV0))), float(np.abs(OV0 - np.diag(np.diag(OV0))).max())] + [round(float(x), 2) for x in np.unique(np.round(OV0, 2))])
c0sq = 8 * math.sqrt(17)
lv.claim(close(c0sq / math.sqrt(17), 8) and close(math.exp(8), 2980.958, 1e-6), 'c^2 / sqrt 17 = 8', covers=[c0sq, math.sqrt(c0sq) / math.sqrt(17), math.exp(8)])


def comp_einsum(A, B):
    P = np.einsum('ik,kj->ij', A, B)
    return float(np.sqrt((P ** 2).sum()) / (np.sqrt((A ** 2).sum()) * np.sqrt((B ** 2).sum())))


OVc, QKc = I2.ov_circuit, I2.qk_circuit
KC = [[two(f'K-comp L0H{a} to L1H{b}', I2.composition_score(OVc(L[0][a]), QKc(L[1][b]).T), comp_einsum(OVc(L[0][a]), QKc(L[1][b]).T)) for b in range(2)] for a in range(2)]
QC = [[two(f'Q-comp L0H{a} to L1H{b}', I2.composition_score(OVc(L[0][a]), QKc(L[1][b])), comp_einsum(OVc(L[0][a]), QKc(L[1][b]))) for b in range(2)] for a in range(2)]
VC = [[two(f'V-comp L0H{a} to L1H{b}', I2.composition_score(OVc(L[0][a]), OVc(L[1][b])), comp_einsum(OVc(L[0][a]), OVc(L[1][b]))) for b in range(2)] for a in range(2)]
A_, B_ = OVc(L[0][0]), QKc(L[1][0]).T
num_ = math.sqrt(sum(sum(A_[r_, k] * B_[k, c] for k in range(50)) ** 2 for r_ in range(50) for c in range(50)))
lv.claim(close(num_ / (np.linalg.norm(A_) * np.linalg.norm(B_)), KC[0][0]), 'K-comp L0H0 to L1H0 by a triple loop')
lv.claim(KC[1][1] > KC[0][0] > 0.25 > 0.05 > KC[0][1], 'the decoy pair tops the K table; L0H0 to L1H1 is low')
ovU = [two(f'L1H{h} OV with the unembedding', I2.composition_score(OVc(L[1][h]), MOD['W_U']), comp_einsum(OVc(L[1][h]), MOD['W_U'])) for h in range(2)]
rng = np.random.default_rng(0)
base_sim = float(np.mean([I2.composition_score(rng.normal(size=(50, 50)), rng.normal(size=(50, 50))) for _ in range(200)]))
lv.claim(abs(base_sim - 1 / math.sqrt(50)) < 0.002, f'random baseline {base_sim} near 1/sqrt 50', covers=[base_sim, 1 / math.sqrt(50), math.sqrt(50), 0.02])
_slot = np.eye(11)  # a clean identity map from one 11-wide slot into another 11-wide slot, embedded in 50 dimensions
_A = np.zeros((50, 50)); _A[:11, :11] = _slot
_B = np.zeros((50, 50)); _B[:11, :11] = _slot
lv.claim(close(I2.composition_score(_A, _B), 1 / math.sqrt(11)) and close(1 / math.sqrt(11), 0.3015, 1e-4), 'a clean identity map between 11-wide slots scores 1/sqrt(11) = 0.30', covers=[0.30, 1 / math.sqrt(11), 11])
lv.claim(close(2 / math.sqrt(5), 0.894427, 1e-5) and close(1 / math.sqrt(9), 1 / 3) and close(1 / math.sqrt(25), 0.2) and close(0.2 ** 2, 0.04) and close(1 / 3 ** 2, 1 / 9) and 5 ** 2 == 25 and close(2 / 5, 0.4),
         'hand composition scores', covers=[2 / math.sqrt(5), 0.4, 1 / 3, 1 / 9, 0.2, 0.04, 5, 25])
lv.claim(13 - 8 == 5 and 13 - 8 + 1 == 6, 'position 13 attends to 13 - 8 + 1 = 6, the token after the earlier copy at 5', covers=[13, 5, 6])
lv.claim(math.comb(4, 2) * 10 * 10 == 600 and len(SEQS) == 200 and len(F5b[:20]) == 20, 'earlier-to-later pairs of 40 heads in 4 layers of 10; 200 and 20 sequences', covers=[600, 200, 20, 15, 1000, 40, 6, 10, 4, 30])
lv.claim(MOD['W_E'].shape == (11, 50) and MOD['W_pos'].shape == (17, 50) and (prv.start, prv.stop - 1) == (28, 38) and T - 1 == 16, 'widths 11, 17, 50; previous-token slot columns 28 to 38; 16 predictions', covers=[11, 17, 50, 28, 38, 16])

PL = np.zeros((7, 7)); PL[0, 0] = 1
PL[1] = [0.5, 0.5, 0, 0, 0, 0, 0]; PL[2] = [0.2, 0.6, 0.2, 0, 0, 0, 0]; PL[3] = [0.1, 0.1, 0.7, 0.1, 0, 0, 0]
PL[4] = [0.1, 0.1, 0.1, 0.4, 0.3, 0, 0]; PL[5] = [0.0, 0.1, 0.6, 0.1, 0.2, 0.0, 0]; PL[6] = [0.2, 0.0, 0.0, 0.7, 0.0, 0.1, 0.0]
pl = rule_scores(PL, 3)
lv.claim(close(pl['previous'], (0.5 + 0.6 + 0.7 + 0.4 + 0.2 + 0.1) / 6) and close(pl['induction'], 0.2 / 3) and close(pl['same_token'], (0.1 + 0.6 + 0.7) / 3) and close(pl['bos'], 1.1 / 6), 'planted scores',
         covers=list(pl.values()) + [2.5, (1 + 2.5) / 7, 0.9])
wm = math.exp(8) / (math.exp(8) + math.exp(4) + 7)
lv.claim(close(wm, 2980.958 / (2980.958 + 54.598 + 7), 1e-6), 'match weight with a BOS sink', covers=[wm, math.exp(8) / (math.exp(8) + 8), 8 / 12, 2981.0, 54.6, math.exp(4)])
lv.claim(close(3.4 / 4, 0.85) and close(2.0 / 5, 0.4) and close(0.41 - 2.31, -1.9) and close(2.38 - 0.95, 1.43) and close(2.38 / 0.95, 2.505, 1e-3) and close(18 / 3, 6) and close(4.4 / 5, 0.88) and close(2.31 + 0.41, 2.72), 'quiz and review arithmetic',
         covers=[0.85, 3.4, 0.88, 0.4, 2.0, 0.5, 1.9, -1.9, 2.72, 1.43, -1.43, 2.51, 2.31, 0.41, 2.38, 0.95, 6, 18, 2])
u17 = float(np.mean([1 / (i + 1) for i in range(1, 17)]))
lv.claim(u17 < 0.95, 'uniform previous score at beta 0', covers=[u17])
for t_, why in [('0.71', 'an illustrative head score in a transfer screen'), ('0.83', 'an illustrative head score in a transfer screen'), ('0.12', 'an illustrative head score'),
                ('0.05', 'an illustrative head score'), ('0.04', 'an illustrative head score'), ('0.02', 'an illustrative head score'), ('0.18', 'an illustrative head score'),
                ('0.16', 'an illustrative head score'), ('0.19', 'an illustrative head score'), ('0.31', 'a hypothetical score in a quiz'), ('0.14', 'the baseline rounded in a quiz prompt'),
                ('0.3', 'the decoy write scale, a built constant'), ('0.1', 'the decoy write scale, a built constant'), ('0.02', 'the noise scale, a built constant'),
                ('10^-9', 'test tolerances'), ('10^-4', 'test tolerances'), ('10^-3', 'test tolerances'), ('0.25', 'a test threshold under 0.2678')]:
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

# ---------------- problem set (problems-2.json): hand cases, route A NumPy matrices, route B closed forms and plain loops
def pw(i, j):
    return f'items[{i}].parts[{j}].widget'


# problem 1: a previous-token head with one-back score 2 on 7 positions
T7 = 7
SC = np.where(np.eye(T7, k=-1) > 0, 2.0, 0.0) + np.triu(np.full((T7, T7), -np.inf), 1)
PAT = np.exp(SC - SC.max(1, keepdims=True))
PAT = PAT / PAT.sum(1, keepdims=True)
one_back = [float(PAT[i, i - 1]) for i in range(1, T7)]
one_back_b = [math.exp(2) / (math.exp(2) + i) for i in range(1, T7)]
lv.claim(np.allclose(one_back, one_back_b, rtol=0, atol=1e-12), 'problem 1 one-back weights: masked softmax and e^2/(e^2 + i)', covers=[round(v, 4) for v in one_back] + [round(math.exp(2), 4), round(math.exp(2) + 3, 4)])
E('problems', pw(0, 0) + '.answer', round(one_back[2], 4))
nomask = math.exp(2) / (math.exp(2) + T7 - 1)
E('problems', pw(0, 0) + '.wrong[0].value', round(nomask, 4)); E('problems', pw(0, 0) + '.wrong[1].value', round(math.exp(2) / (math.exp(2) + 4), 4))
PREV = two('problem 1 previous-token score', float(np.mean(one_back)), sum(one_back_b) / 6)
lv.claim(abs(float(PAT[0, 0]) - 1.0) < 1e-15, 'problem 1 row 0 puts weight 1 on itself')
E('problems', pw(0, 1) + '.answer', round(PREV, 4))
E('problems', pw(0, 1) + '.wrong[0].value', round(one_back[2], 4)); E('problems', pw(0, 1) + '.wrong[1].value', round(nomask, 4))
lv.claim(abs(sum(one_back) - 4.1761) < 5e-5, 'problem 1 the six weights add to 4.1761', covers=[round(sum(one_back), 4)])
W0 = two('problem 1 score with row 0 counted', float(np.mean([PAT[0, 0]] + one_back)), (6 * PREV + 1) / 7)
E('problems', pw(0, 2) + '.answer', round(W0, 4))
lv.shown_route('problems', pw(0, 2), lambda a: (6 * a + 1) / 7, (0.6960,), exact_inputs=(PREV,))
E('problems', pw(0, 2) + '.wrong[0].value', round(6 * 0.6960 / 7, 4)); E('problems', pw(0, 2) + '.wrong[1].value', round((0.6960 + 1) / 2, 4))
S95 = math.log(0.95 * 6 / 0.05)
lv.claim(abs(math.exp(S95) / (math.exp(S95) + 6) - 0.95) < 1e-12 and abs(0.95 * 6 / 0.05 - 114) < 1e-9, 'problem 1 e^s = 114 gives row 6 the weight 0.95', covers=[114, round(S95, 4)])
C2 = two('problem 1 c^2 = 3 ln 114', 3 * S95, math.sqrt(9) * math.log(114))
E('problems', pw(0, 3) + '.answer', round(C2, 2))
E('problems', pw(0, 3) + '.wrong[0].value', round(S95, 2)); E('problems', pw(0, 3) + '.wrong[1].value', round(3 * math.log(0.95 * 1 / 0.05), 2))
lv.shown_route('problems', pw(0, 3), lambda a: 3 * a, (4.7362,), exact_inputs=(S95,))

# problem 2: five tokens repeated, the induction column and the in-context learning score
tb = [[float(c) for c in r[1:]] for r in lv.files['problems-2']['items'][1]['canvas']['params']['rows']]
COPY, AFTER, BOSW = (np.array([r[k] for r in tb]) for k in range(3))
lv.claim(all(sum(r) <= 1 for r in tb), 'problem 2 each row of weights sums to at most 1', covers=[float(v) for r in tb for v in r])
HALF5, N11 = 5, 11
pred = [i for i in range(N11 - 1) if i > HALF5]                 # positions whose current token appeared in the first half
pred_b = [i for i in range(N11 - 1) if any(j < i and j >= 1 and (j % HALF5) == (i % HALF5) for j in range(1, HALF5 + 1)) and i >= HALF5 + 1]
two('problem 2 predictable positions', len(pred), len(pred_b))
lv.claim(pred == [6, 7, 8, 9], 'problem 2 positions 6 to 9 are the predictable ones')
E('problems', pw(1, 0) + '.answer', len(pred))
E('problems', pw(1, 0) + '.wrong[0].value', len(pred) + 1); E('problems', pw(1, 0) + '.wrong[1].value', N11 - 1)
E('problems', pw(1, 1) + '.answer', round(float(AFTER.mean()), 2))
E('problems', pw(1, 1) + '.wrong[0].value', round(float(COPY.mean()), 2)); E('problems', pw(1, 1) + '.wrong[1].value', round(float(BOSW.mean()), 2))
lv.claim(abs(float(AFTER.sum()) - 3.6) < 1e-12, 'problem 2 induction column adds to 3.6', covers=[3.6])
LOSS = [-math.log(w) for w in AFTER]
LATE = two('problem 2 late loss', float(np.mean(-np.log(AFTER))), sum(LOSS) / 4)
lv.claim(np.allclose([round(v, 4) for v in LOSS], [0.0834, 0.1278, 0.0513, 0.1625]) and abs(round(sum(LOSS), 4) - 0.4250) < 1e-12, 'problem 2 the four losses and their sum',
         covers=[round(v, 4) for v in LOSS] + [round(sum(LOSS), 4)])
E('problems', pw(1, 2) + '.answer', round(LATE, 4))
E('problems', pw(1, 2) + '.wrong[0].value', round(-math.log(float(AFTER.mean())), 4)); E('problems', pw(1, 2) + '.wrong[1].value', round(LATE / math.log(2), 4))
EARLY = two('problem 2 uniform early loss', math.log(20), -math.log(1 / 20))
ICL = LATE - EARLY
E('problems', pw(1, 3) + '.answer', round(ICL, 3))
lv.shown_route('problems', pw(1, 3), lambda a, b: a - b, (0.1063, 2.9957), exact_inputs=(LATE, EARLY))
E('problems', pw(1, 3) + '.wrong[0].value', round(-ICL, 3)); E('problems', pw(1, 3) + '.wrong[1].value', round(0.1063 - math.log(10), 3))
lv.claim(ICL < 0, 'problem 2 the score is late minus early, negative for a model that learns in context', covers=[round(EARLY, 4)])

# problem 3: a rank-one OV circuit and two K-composition scores
WVp, WOp = np.array([[1.0], [2.0], [2.0]]), np.array([[0.0, 0.6, 0.8]])
A_ = WVp @ WOp
B1, B2 = np.diag([0.0, 1, 1]), np.diag([1.0, 0, 1])
wr = np.array([0.0, 0, 1]) @ A_
E('problems', pw(2, 0) + '.answer', float(wr[2]))
two('problem 3 the write by rows of W_V', float(wr[2]), float(WVp[2, 0] * WOp[0, 2]))
E('problems', pw(2, 0) + '.wrong[0].value', float(WOp[0, 2]))
lv.claim(np.allclose(wr, [0, 1.2, 1.6]) and np.allclose(A_[0], [0, 0.6, 0.8]), 'problem 3 rows of A', covers=[1.2, 1.6, 0.6, 0.8])
FA = two('problem 3 Frobenius norm of A', float(np.linalg.norm(A_)), float(np.linalg.norm(WVp)) * float(np.linalg.norm(WOp)))
E('problems', pw(2, 1) + '.answer', round(FA, 6))
E('problems', pw(2, 1) + '.wrong[0].value', round(FA ** 2, 6)); E('problems', pw(2, 1) + '.wrong[1].value', round(float(A_.sum()), 6))


def comp(Am, Bm):
    return float(np.linalg.norm(Am @ Bm) / (np.linalg.norm(Am) * np.linalg.norm(Bm)))


def comp_b(Am, Bm):                       # loops over entries, plain floats
    AB = [[sum(Am[i][k] * Bm[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    fro = lambda M: math.sqrt(sum(v * v for r in M for v in r))  # noqa: E731
    return fro(AB) / (fro(Am) * fro(Bm))


S1 = two('problem 3 score with B1', comp(A_, B1), comp_b(A_.tolist(), B1.tolist()))
S2 = two('problem 3 score with B2', comp(A_, B2), comp_b(A_.tolist(), B2.tolist()))
E('problems', pw(2, 2) + '.answer', round(S1, 4))
E('problems', pw(2, 2) + '.wrong[0].value', round(float(np.linalg.norm(A_ @ B1) / np.linalg.norm(A_)), 4)); E('problems', pw(2, 2) + '.wrong[1].value', round(S1 ** 2, 4))
E('problems', pw(2, 3) + '.answer', round(S2, 4))
E('problems', pw(2, 3) + '.wrong[0].value', round(float(np.linalg.norm(A_ @ B2) / np.linalg.norm(A_)), 4)); E('problems', pw(2, 3) + '.wrong[1].value', round(S1, 4))
lv.claim(np.allclose(A_ @ B1, A_) and abs(float(np.linalg.norm(A_ @ B2)) - 2.4) < 1e-12 and np.allclose((A_ @ B2)[:, 2], [0.8, 1.6, 1.6]),
         'problem 3 A B1 = A; A B2 keeps the third column, length 2.4', covers=[2.4, 0.64, 2.56, round(S1, 4), round(S2, 4)])
lv.check_slips('problems')

lv.check_wrongs()
print("ALL AGREE" if all(r[0] for r in lv.results) else "DISAGREE")
lv.report()
