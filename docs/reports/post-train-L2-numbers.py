"""Recompute every number stated in post-train level 2 (Reward models, RLHF and DPO) and check each at its JSON path.

Run through the CI runner from app/: node tools/run-number-scripts.mjs --python <venv> --only post-train-L2
(NumPy, SciPy and scikit-learn 1.6.1; strict coverage; under a minute; exits 0 when every check passes).

Two routes each: sigmoid values by 1/(1 + e^-d) and e^(d/2)/(e^(d/2) + e^(-d/2)); Elo by base 10 and by the converted gap;
Bradley-Terry scores by post_ops_l2.fit_bt (gradient ascent) and by Newton's method; the reward model by fit_reward and by
scikit-learn with a huge C (and C = 1 for the stated shrunk weights); pi* by the closed form and by maximising the objective
numerically, its value also as beta ln Z; REINFORCE and DPO by post_ops_l2 and by loops written out below.
`--write` rebuilds post-train-pairs.json from post_ops_l2.make_pairs and exits.
"""
import json
import math
import os
import shutil
import sys
import tempfile

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..', '..', 'app')
DATA = os.path.join(APP, 'content', 'data', 'ai')
sys.path.insert(0, os.path.join(APP, 'tools'))
from numbers_lib import Level, ZQ_LIB  # noqa: E402

sys.path.insert(0, DATA)
import post_ops_l2 as Q  # noqa: E402

W_TRUE = [1.5, 0.5, -1.0]
TR, TE = Q.make_pairs(W_TRUE, 300, 0), Q.make_pairs(W_TRUE, 100, 1)
PAIRS_DOC = {'credit': 'Invented for this course: pairs of 3-feature answers (accuracy, sources, length, standard normal) labelled by Bradley-Terry with weights (1.5, 0.5, -1). Written by docs/reports/post-train-L2-numbers.py from post_ops_l2.make_pairs, seeds 0 and 1.',
             'w_true': W_TRUE, 'train': TR, 'test': TE}
if '--write' in sys.argv:
    json.dump(PAIRS_DOC, open(os.path.join(DATA, 'post-train-pairs.json'), 'w'))
    sys.exit(0)

lv = Level('post-train', 2, coverage='strict')
LIT = lv.literal


def F(fid):
    return lv._file(fid)[1]


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def two(label, a, b, tol=1e-9, covers=None):
    lv.claim(close(a, b, tol), f'{label}: two routes agree ({a!r} vs {b!r})', covers=[a] if covers is None else covers)
    return a


sig = lambda d: 1 / (1 + math.exp(-d))  # noqa: E731
sig2 = lambda d: math.exp(d / 2) / (math.exp(d / 2) + math.exp(-d / 2))  # noqa: E731
lv.claim(json.load(open(os.path.join(DATA, 'post-train-pairs.json'))) == json.loads(json.dumps(PAIRS_DOC)), 'post-train-pairs.json equals make_pairs seeds 0 and 1')
for fn in ('post-train-pairs.json', 'post_ops_l2.py'):
    lv.claim(os.path.getsize(os.path.join(DATA, fn)) < 262144, f'{fn} under 256 KB')

# ---------------- sigmoids, Elo, odds ----------------
for d in (1, 2, 0, -1, 0.5, 1.5, 3, 0.25, 0.2, 0.3, 1.2):
    two(f'sigma({d})', sig(d), sig2(d), 1e-12, covers=[sig(d), 1 - sig(d)])
EL = 200 * math.log(10) / 400
two('Elo 200 points', 1 / (1 + 10 ** (-200 / 400)), sig(EL), 1e-12, covers=[1 / (1 + 10 ** -0.5), EL, 200, 400])
lv.claim(round(EL, 4) == 1.1513 and round(200 * math.log10(math.e) / 400, 4) == 0.2171, 'gap 1.1513 (slips 0.5 and 0.2171)', covers=[0.5, 200 * math.log10(math.e) / 400, 2.302585])
two('Elo 400 points', 1 / (1 + 0.1), sig(400 * math.log(10) / 400), 1e-12, covers=[1 / 1.1])
D100 = 100 * math.log(10) / 400
two('Elo 100 points', 1 / (1 + 10 ** -0.25), sig(D100), 1e-12, covers=[D100, sig(D100), 0.25, 1 - sig(D100), 2.3026])
two('odds at 100 points', math.exp(D100), sig(D100) / (1 - sig(D100)), 1e-12, covers=[math.exp(D100)])
two('odds at gap 2', math.exp(2), sig(2) / (1 - sig(2)), 1e-12, covers=[math.exp(2), 1 - sig(2)])
lv.claim(round(2 * sig(1) - 0.5, 4) == 0.9621 and round(1 / (1 + math.e), 4) == 0.2689, 'table slips: doubled step 0.9621, e^+d gives 0.2689', covers=[2 * sig(1) - 0.5, 0.3679, 1.3679])
lv.claim(abs(math.exp(math.log(3)) - 3) < 1e-12 and round(math.log(3), 4) == 1.0986, 'odds of ln 3: 3 to 1, chance 0.75', covers=[1.0986, 0.75])

# ---------------- Bradley-Terry fit ----------------
WINS = [[0, 7, 8, 9], [3, 0, 6, 8], [2, 4, 0, 6], [1, 2, 4, 0]]
BT = Q.fit_bt(WINS)


def newton_bt(W):
    W = np.asarray(W, float)
    s = np.zeros(len(W))
    for _ in range(50):
        P = 1 / (1 + np.exp(-(s[:, None] - s[None, :])))
        g = (W * (1 - P)).sum(1) - (W * (1 - P)).sum(0)
        N = (W + W.T) * P * (1 - P)
        H = -np.diag(N.sum(1)) + N
        s[1:] -= np.linalg.solve(H[1:, 1:], g[1:])
    return s


NB = newton_bt(WINS)
lv.claim(np.allclose(BT, NB, atol=1e-9), f'fit_bt equals Newton: {np.round(NB, 4)}', covers=list(BT) + [-b for b in BT])
two('A beats B fitted chance', sig(-BT[1]), sig(NB[0] - NB[1]), 1e-9, covers=[sig(-BT[1])])
lv.claim(np.allclose(Q.fit_bt([[0, 3], [1, 0]]), [0, -math.log(3)], atol=1e-9), 'two models, 3 wins to 1: gap ln 3')
lv.claim(sum(WINS[i][j] + WINS[j][i] == 10 for i in range(4) for j in range(i + 1, 4)) == 6, '10 games per pair', covers=[10])
lv.claim(40 == 4 * 10, 'model E: 40 games', covers=[40])

# ---------------- reward model ----------------
W_FIT = Q.fit_reward(TR, 0.5, 500)
from sklearn.linear_model import LogisticRegression  # noqa: E402
Dm = np.array([Q.pair_features(a, b) for a, b in TR])
Xs, ys = np.vstack([Dm, -Dm]), np.r_[np.ones(len(Dm)), np.zeros(len(Dm))]
SKB = LogisticRegression(fit_intercept=False, C=1e6, max_iter=1000).fit(Xs, ys).coef_[0]
SK1 = LogisticRegression(fit_intercept=False, C=1.0).fit(Xs, ys).coef_[0]
lv.claim(np.allclose(W_FIT, SKB, atol=1e-4), f'fit_reward equals scikit-learn with C = 1e6: {np.round(SKB, 4)}', covers=W_FIT)
lv.claim(np.allclose(Q.fit_reward(TR, 0.5, 2000), W_FIT, atol=1e-9), 'fit_reward converged by step 500')
lv.claim([round(v, 2) for v in W_FIT] == [1.41, 0.66, -1.02] and max(abs(round(v, 2) - u) for v, u in zip(W_FIT, W_TRUE)) < 0.1601 and round(max(abs(round(v, 2) - u) for v, u in zip(W_FIT, W_TRUE)), 2) == 0.16,
         'l6 fitted weights miss the true ones by at most 0.16 (0.09, 0.16, 0.02)', covers=[0.16, 1.41, 0.66, 1.02])
lv.claim(all(abs(a) < abs(b) for a, b in zip(SK1, W_FIT)), f'C = 1 shrinks every weight: {np.round(SK1, 4)}', covers=list(SK1))


def acc(w, pairs):
    m = [sum(wi * (a - b) for wi, a, b in zip(w, xa, xb)) for xa, xb in pairs]
    return sum(1.0 if v > 0 else 0.5 if v == 0 else 0.0 for v in m) / len(m)


A_TR, A_TE, A_TRUE = acc(W_FIT, TR), acc(W_FIT, TE), acc(W_TRUE, TE)
lv.claim(A_TR == Q.reward_accuracy(W_FIT, TR) == 0.82 and A_TE == Q.reward_accuracy(W_FIT, TE) == 0.73 and A_TRUE == Q.reward_accuracy(W_TRUE, TE) == 0.74,
         'accuracies 0.82 (training), 0.73 (held out), 0.74 (true weights)', covers=[0.82, 0.73, 0.74, 300, 100, 0.7])
# l6 s6 ex (audit post-train-1-4 finding 7): the true weights score 0.80 on the training pairs; the fit's edge over them is 0.02
A_TRUE_TR = acc(W_TRUE, TR)
lv.claim(A_TRUE_TR == Q.reward_accuracy(W_TRUE, TR) and round(A_TRUE_TR, 2) == 0.8 and round(A_TR - A_TRUE_TR, 2) == 0.02,
         f'true weights on the training pairs {A_TRUE_TR:.4f}; fitted edge {A_TR - A_TRUE_TR:.4f}', covers=[0.8, 0.80, 0.02])
# l6 s5 ex and summary (audit r2 finding 4): the ceiling over many pairs is about 0.82; 0.74 on 100 pairs is a draw with SE about 0.04.
# Route A: exact, E[sigma(|D|)] with D = w.(a - b) ~ N(0, 2|w|^2), by quadrature. Route B: make_pairs itself, 200,000 seeded pairs.
from scipy import integrate, stats  # noqa: E402
_sd = math.sqrt(2 * float(np.dot(W_TRUE, W_TRUE)))
CEIL_A = integrate.quad(lambda x: stats.norm.pdf(x, 0, _sd) / (1 + math.exp(-abs(x))), -np.inf, np.inf)[0]
CEIL_B = Q.reward_accuracy(W_TRUE, Q.make_pairs(W_TRUE, 200000, 11))
lv.claim(round(CEIL_A, 2) == 0.82 and abs(CEIL_A - CEIL_B) < 0.005, f'true weights over many pairs: {CEIL_A:.4f} (quadrature), {CEIL_B:.4f} (200,000 pairs): about 0.82', covers=[0.82])
SE100 = math.sqrt(CEIL_A * (1 - CEIL_A) / 100)
lv.claim(round(SE100, 2) == 0.04 and (CEIL_A - 0.74) / SE100 > 1.5, f'100 test pairs: SE {SE100:.4f}, about 0.04; 0.74 is {(CEIL_A - 0.74) / SE100:.2f} SE below the ceiling', covers=[0.04, 0.74, 100])
for st in (5, 20, 100):
    w = Q.fit_reward(TR, 0.5, st)
    fr = F('l6-a-reward-model')['screens'][1]['canvas']['controls'][0]['frames']
    lv.claim(any(list(f['values'].values()) == [round(v, 4) for v in w] for f in fr), f'l6 explore frame at step {st}', covers=w)
lv.claim(round(1.5 * 1 + 0.5 * 1 - (-1.0), 4) == 3.0 and round(sig(3), 4) == 0.9526, 'hand pair: gap 3, chance 0.9526 (slip sigma(2) = 0.8808)', covers=[3, 2.0, -1.0, 1.5, 0.5, 0.9526])
lv.claim(round(1 - sig(0.5), 4) == 0.3775 and round(sig(0.5), 4) == 0.6225, 'gap 0.5: worse answer wins 0.3775', covers=[0.3775, 0.6225])
lv.claim(math.comb(4, 2) == 6 and 4 * 3 == 12, 'ranking 4 answers: 6 pairs (slip 12)', covers=[6, 12])
lv.claim(round(sig(1.5), 4) == 0.8176 and 2 * 1 - 1 * 1 == 1 and 2 * 0 - 1 * 0.5 == -0.5, 'review pair: 1 and -0.5, chance 0.8176', covers=[0.8176, 1.5, -0.5])
lv.claim(1 * 2 - 0.5 * 2 == 1 and 1 * 1 == 1, 'quiz pair: both score 1, gap 0', covers=[1.0])
LIT('0.7, 0.2, 1.1', why='invented features of two identical answers; only their equality matters')
LIT('500', why='the number of desk choices in the transfer scenario')

# ---------------- the leashed optimum ----------------
PR, RW = [0.4, 0.3, 0.2, 0.1], [0, 1, 2, -1]


def obj(p, beta):
    return sum(a * b for a, b in zip(p, RW)) - beta * Q.kl(p, PR)


def numeric_opt(beta):
    f = lambda t: -obj(list(np.exp(t - t.max()) / np.exp(t - t.max()).sum()), beta)  # noqa: E731
    t = minimize(f, np.zeros(4), method='BFGS', options={'gtol': 1e-12}).x
    return np.exp(t - t.max()) / np.exp(t - t.max()).sum()


ST = {}
for beta in (0.1, 0.25, 0.5, 1, 2, 4, 8):
    p = Q.optimal_policy(PR, RW, beta)
    Z = sum(a * math.exp(b / beta) for a, b in zip(PR, RW))
    lv.claim(np.allclose(p, numeric_opt(beta), atol=1e-5), f'beta {beta}: closed form equals the numerical maximiser')
    two(f'beta {beta}: objective equals beta ln Z', obj(p, beta), beta * math.log(Z), 1e-12)
    ST[beta] = (p, sum(a * b for a, b in zip(p, RW)), Q.kl(p, PR), obj(p, beta), Z)
    lv._cover(*p, ST[beta][1], ST[beta][2], ST[beta][3], Z)
lv.claim([round(x, 4) for x in ST[1][0]] == [0.1465, 0.2987, 0.5413, 0.0135] and round(ST[1][1], 4) == 1.3678 and round(ST[1][2], 4) == 0.3635 and round(ST[1][3], 4) == 1.0043,
         'planner beta 1: (0.1465, 0.2987, 0.5413, 0.0135), 1.3678, 0.3635, 1.0043')
lv.claim([round(x, 4) for x in ST[0.5][0]] == [0.0295, 0.1636, 0.8059, 0.0010] and round(ST[0.5][1], 4) == 1.7744 and round(ST[0.5][2], 4) == 0.9424, 'planner beta 0.5')
lv.claim([round(x, 4) for x in ST[2][0]] == [0.2669, 0.3300, 0.3627, 0.0405] and round(ST[2][1], 4) == 1.0149 and round(ST[2][2], 4) == 0.1027 and round(ST[2][3], 4) == 0.8095, 'planner beta 2')
lv.claim(round(sum(a * b for a, b in zip(PR, RW)), 4) == 0.6 and round(math.log(5), 4) == 1.6094, 'reference reward 0.6; all-on-C KL ln 5', covers=[0.6, math.log(5), 2])
lv.claim(round(0.2 * math.e ** 2, 4) == 1.4778 and round(0.3 * math.e, 4) == 0.8155 and round(0.1 / math.e, 4) == 0.0368, 'weights 0.4, 0.8155, 1.4778, 0.0368', covers=[0.4, 0.8155, 1.4778, 0.0368])
lv.claim(round(math.e ** 2 / sum(math.e ** r for r in RW), 4) == 0.6439, 'slip with no reference: 0.6439', covers=[math.e ** 2 / sum(math.e ** r for r in RW)])
lv.claim(round(Q.kl(PR, ST[1][0]), 4) == round(sum(a * math.log(a / b) for a, b in zip(PR, ST[1][0])), 4), 'reversed KL slip', covers=[Q.kl(PR, ST[1][0]), Q.kl(PR, ST[2][0]), ST[1][1] + ST[1][2]])
lv.claim(abs((ST[0.5][1] - ST[1][1]) - (obj(numeric_opt(0.5), 0) - obj(numeric_opt(1), 0))) < 1e-5, 'halving beta: extra reward by both routes', covers=[ST[0.5][1] - ST[1][1], ST[0.5][2] - ST[1][2]])
lv.claim(round(0.5 * 3 / (0.5 + 1.5), 2) == 0.75, 'quiz pi*: 0.75 (weights 0.5 and 1.5)', covers=[0.75, 0.25, 1.5, 0.5])
lv.claim(Q.kl(PR, PR) == 0 and np.allclose(Q.optimal_policy(PR, [1, 1, 1, 1], 1), PR) and abs(math.log(sum(a * math.e for a in PR)) - 1) < 1e-12, 'flat reward leaves pi_ref, KL 0 (objective ln e = 1)', covers=[0.0, 1.0])


def reinforce_b(beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    th = [math.log(x) for x in PR]
    for _ in range(steps):
        m = max(th)
        e = [math.exp(t - m) for t in th]
        p = [x / sum(e) for x in e]
        a = rng.choice(4, batch, p=np.array(p))
        R = [RW[i] - beta * math.log(p[i] / PR[i]) for i in a]
        mean = sum(R) / batch
        g = [0.0] * 4
        for i, Ri in zip(a, R):
            for j in range(4):
                g[j] += (Ri - mean) * ((1.0 if j == i else 0.0) - p[j]) / batch
        th = [t + lr * gj for t, gj in zip(th, g)]
    m = max(th)
    e = [math.exp(t - m) for t in th]
    return [x / sum(e) for x in e]


lv.claim(np.allclose(Q.rlhf_toy(PR, RW, 1.0, 3, 0.1, 5), reinforce_b(1.0, 3, 0.1, 5), rtol=1e-12), 'REINFORCE: post_ops_l2 equals the loop (3 steps)')
for beta, sd in ((1.0, 0), (0.5, 1), (1.0, 1), (0.5, 0)):
    err = max(abs(a - b) for a, b in zip(Q.rlhf_toy(PR, RW, beta, 2000, 0.1, sd), ST[beta][0]))
    lv.claim(err < 0.01, f'REINFORCE beta {beta} seed {sd}: within {err:.4f} of pi* (threshold 0.02)', covers=[0.02, 2000])
FRONT = F('l7-reward-on-a-leash')['screens'][8]['canvas']['params']['functions'][0]['points']
lv.claim(FRONT[1:-1] == [[round(ST[b][2], 4), round(ST[b][1], 4)] for b in (8, 4, 2, 1, 0.5, 0.25, 0.1)] and FRONT[-1] == [round(math.log(5), 4), 2], 'l7 frontier points', covers=[v for pt in FRONT for v in pt])
FR7 = F('l7-reward-on-a-leash')['screens'][1]['canvas']['controls'][0]['frames']
lv.claim(all(list(f['values'].values()) == [round(x, 4) for x in ST[b][0]] for f, b in zip(FR7, (0.25, 0.5, 1, 2, 4))), 'l7 explore frames', covers=[v for f in FR7 for v in f['values'].values()])

# ---------------- DPO ----------------
M = 0.1 * ((-12 + 14) - (-15 + 14.5))
two('DPO margin', M, 0.25, 1e-12, covers=[0.25, 2, -0.5, 2.5, 0.3, 0.15])
two('DPO loss at 0.25', Q.dpo_loss(-12, -14, -15, -14.5, 0.1), math.log1p(math.exp(-M)), 1e-12, covers=[-math.log(sig(M)), sig(M), 0.7788, 0.5622])
two('DPO loss at the start', Q.dpo_loss(-3, -3, -7, -7, 0.5), math.log(2), 1e-12, covers=[math.log(2)])
for mm in (0.2, 0.3, 1.0):
    lv._cover(-math.log(sig(mm)), math.log1p(math.exp(-mm)))
two('review DPO loss', -math.log(sig(0.2 * (1.5 - 0.5))), math.log1p(math.exp(-0.2)), 1e-12)
two('problem DPO margin', 0.2 * ((-20 + 21) - (-18 + 17.5)), 0.3, 1e-12, covers=[0.3, 0.30, 0.2 * (-20 + 18), 1.5])


def dpo_b(pairs, beta, steps, lr):
    ref = [math.log(x) for x in PR]
    th = list(ref)
    for _ in range(steps):
        m = max(th)
        lse = m + math.log(sum(math.exp(t - m) for t in th))
        h = [t - lse - r for t, r in zip(th, ref)]
        g = [0.0] * 4
        for w, l in pairs:
            c = -beta * (1 - sig(beta * (h[w] - h[l])))
            g[w] += c
            g[l] -= c
        th = [t - lr * gj / len(pairs) for t, gj in zip(th, g)]
    m = max(th)
    e = [math.exp(t - m) for t in th]
    return [x / sum(e) for x in e]


SMALL = [(2, 0), (1, 3), (2, 1)]
lv.claim(np.allclose(Q.dpo_toy(SMALL, PR, 1.0, 3, 1.0), dpo_b(SMALL, 1.0, 3, 1.0), rtol=1e-12), 'DPO toy: post_ops_l2 equals the loop (3 steps)')
P0, P1 = Q.dpo_pairs(RW, 4000, 0), Q.dpo_pairs(RW, 4000, 1)
D0, D1 = Q.dpo_toy(P0, PR, 1.0, 200, 10.0), Q.dpo_toy(P1, PR, 1.0, 200, 10.0)
lv.claim(np.allclose(D0, dpo_b(P0, 1.0, 200, 10.0), rtol=1e-9), 'DPO 4,000 pairs: post_ops_l2 equals the loop', covers=D0 + [D1[2], 4000])
e0, e1 = (max(abs(a - b) for a, b in zip(D, ST[1][0])) for D in (D0, D1))
lv.claim(e0 < 0.005 and e1 < 0.005, f'DPO seeds 0 and 1 within {e0:.4f} and {e1:.4f} of pi* (threshold 0.02)', covers=[e0])
lv.claim(np.allclose(Q.dpo_toy(P0, PR, 1.0, 400, 10.0), D0, atol=1e-6), 'DPO converged by step 200')
for sd in (3, 4):
    D = Q.dpo_toy(Q.dpo_pairs(RW, 4000, sd), PR, 0.5, 200, 10.0)
    ir = [0.5 * math.log(a / b) for a, b in zip(D, PR)]
    lv.claim(max(abs(x - ir[0] - r) for x, r in zip(ir, RW)) < 0.1, f'homework implicit rewards, seed {sd}, within 0.1 (threshold 0.15)', covers=[0.15])
pa = sig(3.0)
kla = pa * math.log(pa / 0.5) + (1 - pa) * math.log((1 - pa) / 0.5)
two('problem: pi*(a) at beta 0.5', Q.optimal_policy([0.5, 0.5], [1, -0.5], 0.5)[0], pa, 1e-12, covers=[pa, 0.9526, 0.0474])
two('problem: its KL', Q.kl(Q.optimal_policy([0.5, 0.5], [1, -0.5], 0.5), [0.5, 0.5]), kla, 1e-12, covers=[kla, pa * math.log(pa / 0.5)])
lv.claim(round(1 - (-0.5), 1) == 1.5 and 1 - 0.5 == 0.5, 'problem gap 1.5 (slip 0.5)')

# ---------------- code widgets ----------------
def judge(a, ex, cmp, tol=None):
    def flat(x):
        return x.tolist() if hasattr(x, 'tolist') and not isinstance(x, (int, float, complex, str)) else x

    def cl(x, yv):
        x, yv = flat(x), flat(yv)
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
    cwd, dd = os.getcwd(), tempfile.mkdtemp()
    os.chdir(dd)
    try:
        for k, v in (w.get('data') or {}).items():
            shutil.copy(os.path.join(APP, v), os.path.join(dd, k))
        sys.path.insert(0, dd)
        sys.modules.pop('post_ops_l2', None)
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
                    t = c.get('tol')
                    ok = judge(eval(c['call'], ns), eval(c['expect'], ns), c.get('compare', 'isclose'), (t.get('rel') or 0, t.get('abs') or 0) if t else None)
            except Exception:
                ok = False
            if not ok:
                return i + 1
        return 0
    finally:
        os.chdir(cwd)
        sys.path.remove(dd)
        shutil.rmtree(dd, ignore_errors=True)
        sys.modules.pop('post_ops_l2', None)


nw = nm = 0
for fid, doc in lv.files.items():
    units = [(f'screens[{i}]', u) for i, u in enumerate(doc.get('screens', []))] + [(f'items[{i}]', u) for i, u in enumerate(doc.get('items', []))]
    for path, u in units:
        w = u.get('widget') or {}
        if w.get('kind') != 'code':
            continue
        nw += 1
        lab = f'{fid} {path}'
        for k, v in (w.get('data') or {}).items():
            if k.endswith('.py'):
                lv.claim(open(os.path.join(APP, v), 'rb').read() == open(os.path.join(DATA, k), 'rb').read(), f'{lab}: ships {k} byte-identical')
        lv.claim(first_fail(w, w['solution']) == 0, f'{lab}: model solution passes {len(w["tests"])} tests')
        lv.claim(first_fail(w, w['starter']) != 0, f'{lab}: starter fails')
        lv.claim(len(w.get('mutants', [])) >= 2, f'{lab}: at least two mutants')
        for mu in w.get('mutants', []):
            nm += 1
            got = first_fail(w, mu['source'])
            lv.claim(got == mu['test'], f'{lab}: mutant "{mu["symptom"][:48]}" first fails test {mu["test"]} (got {got})')
        for c in w['tests'] + w.get('examples', []):
            lv._cover(c.get('expect', ''), c.get('call', ''))
print(f'code widgets {nw}, mutants {nm}')
LIT('10^{-9}', why='a test tolerance')
LIT('10^{-4}', why='a test tolerance')
LIT('10^6', why="scikit-learn's C set huge to switch the penalty off")
lv.claim(round(100 * sig(2)) == 88, 'about 88 games in 100 at gap 2', covers=[88])
lv.claim(all(abs(b - a - 1) < 1e-12 for a, b in zip([0, -0.9, -1.4], [1, 0.1, -0.4])) and [2 * x for x in [0, -0.9, -1.4]] == [0, -1.8, -2.8], 'quiz shift options', covers=[0.9, 1.4, 0.1, 0.4, 1.8, 2.8])
lv.claim(all(abs(b - a - 2) < 1e-9 for a, b in zip([0, -0.87, -1.44], [2, 1.13, 0.56])), 'review shifted scores', covers=[0.87, 1.44, 1.13, 0.56])
LIT('150', why='a suggested answer length')
LIT('250', why='a suggested answer length')
LIT('10 / 400', why='part of the printed conversion 100 ln 10 / 400')
lv._cover(-20, -21, -18, -17.5)
LIT('-17.5', why='given log-probabilities of the DPO problem; the margin from them is checked')
LIT('600', why='the number of committee choices in the transfer scenario')
LIT('1952', why='the year of Bradley and Terry\'s paper')
lv.check_wrongs()
lv.check_slips()
lv.report()
