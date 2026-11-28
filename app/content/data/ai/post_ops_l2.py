"""post-train level 2 ops: Bradley-Terry, a linear reward model, the KL-penalised optimum, REINFORCE on a toy, and DPO.

Pure NumPy and Python floats; every seeded function uses numpy.random.default_rng(seed). Answers are indexed 0, 1, 2, ...
    sigmoid(z)                                  1 / (1 + e^-z) for a float or an array
    bt_prob(ra, rb)                             P(A beats B) = sigmoid(ra - rb)
    elo_to_bt(points)                           an Elo gap in Bradley-Terry units: points * ln 10 / 400
    fit_bt(wins, steps=5000, lr=0.01)           scores from wins[i][j] (times i beat j) by gradient ascent on the
                                                log-likelihood, scores shifted so the first is 0 after every step
    make_pairs(w, n, seed)                      n preference pairs (x_w, x_l) of 3-feature answers: x_a, x_b standard
                                                normal, a preferred with chance sigmoid(w . (x_a - x_b)) (one rng.random())
    pair_features(x_w, x_l)                     x_w - x_l, the feature of a pair
    fit_reward(pairs, lr=0.5, steps=500)        w by full-batch gradient ascent on mean ln sigmoid(w . (x_w - x_l)), from 0
    reward_accuracy(w, pairs)                   share of pairs with w . (x_w - x_l) > 0, a tie counting one half
    optimal_policy(pi_ref, r, beta)             pi* proportional to pi_ref * exp(r / beta)
    kl(p, q)                                    sum p ln(p / q), terms with p = 0 left out
    rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32)
                                                REINFORCE on softmax logits started at ln pi_ref: each step `batch`
                                                answers from rng.choice, reward r[a] - beta ln(pi(a) / pi_ref(a)),
                                                baseline the batch mean; returns the final policy
    dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta)
                                                -ln sigmoid(beta [(lp_w - lpref_w) - (lp_l - lpref_l)])
    dpo_pairs(r, n, seed)                       n pairs (w, l): two distinct answers drawn by rng.choice(k, 2, replace=False),
                                                the first preferred with chance sigmoid(r[i] - r[j]) (one rng.random())
    dpo_toy(pairs, pi_ref, beta, steps, lr)     full-batch gradient descent on the mean DPO loss over softmax logits
                                                started at ln pi_ref; returns the final policy
Recomputed in docs/reports/post-train-L2-numbers.py. Frozen once merged: later levels import it and never edit it.
"""
__version__ = "1.0"

import math

import numpy as np


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-np.asarray(z, dtype=float))) if np.ndim(z) else 1.0 / (1.0 + math.exp(-z))


def bt_prob(ra, rb):
    return sigmoid(ra - rb)


def elo_to_bt(points):
    return points * math.log(10) / 400


def fit_bt(wins, steps=5000, lr=0.01):
    W = np.asarray(wins, dtype=float)
    k = len(W)
    s = np.zeros(k)
    for _ in range(steps):
        P = sigmoid(s[:, None] - s[None, :])
        G = W * (1 - P)
        s = s + lr * (G.sum(1) - G.sum(0))
        s = s - s[0]
    return s.tolist()


def make_pairs(w, n, seed):
    rng = np.random.default_rng(seed)
    w = np.asarray(w, dtype=float)
    out = []
    for _ in range(n):
        a, b = rng.standard_normal(len(w)), rng.standard_normal(len(w))
        if rng.random() < sigmoid(float(w @ (a - b))):
            out.append((a.tolist(), b.tolist()))
        else:
            out.append((b.tolist(), a.tolist()))
    return out


def pair_features(x_w, x_l):
    return (np.asarray(x_w, dtype=float) - np.asarray(x_l, dtype=float)).tolist()


def fit_reward(pairs, lr=0.5, steps=500):
    D = np.array([pair_features(a, b) for a, b in pairs])
    w = np.zeros(D.shape[1])
    for _ in range(steps):
        w = w + lr * ((1 - sigmoid(D @ w))[:, None] * D).mean(0)
    return w.tolist()


def reward_accuracy(w, pairs):
    m = np.array([float(np.dot(w, pair_features(a, b))) for a, b in pairs])
    return float(((m > 0) + 0.5 * (m == 0)).mean())


def optimal_policy(pi_ref, r, beta):
    p = np.asarray(pi_ref, dtype=float) * np.exp(np.asarray(r, dtype=float) / beta)
    return (p / p.sum()).tolist()


def kl(p, q):
    return float(sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0))


def _softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()


def rlhf_toy(pi_ref, r, beta, steps, lr, seed, batch=32):
    rng = np.random.default_rng(seed)
    ref = np.asarray(pi_ref, dtype=float)
    r = np.asarray(r, dtype=float)
    th = np.log(ref)
    for _ in range(steps):
        p = _softmax(th)
        a = rng.choice(len(p), batch, p=p)
        R = r[a] - beta * np.log(p[a] / ref[a])
        adv = R - R.mean()
        g = np.zeros(len(p))
        for ai, ad in zip(a, adv):
            g += ad * (np.eye(len(p))[ai] - p)
        th = th + lr * g / batch
    return _softmax(th).tolist()


def dpo_loss(lp_w, lpref_w, lp_l, lpref_l, beta):
    return -math.log(sigmoid(beta * ((lp_w - lpref_w) - (lp_l - lpref_l))))


def dpo_pairs(r, n, seed):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        i, j = (int(x) for x in rng.choice(len(r), 2, replace=False))
        out.append((i, j) if rng.random() < sigmoid(r[i] - r[j]) else (j, i))
    return out


def dpo_toy(pairs, pi_ref, beta, steps, lr):
    ref = np.log(np.asarray(pi_ref, dtype=float))
    th = ref.copy()
    k = len(th)
    C = np.zeros((k, k))
    for w, l in pairs:
        C[w, l] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th - th.max()).sum()) - th.max()
        h = lp - ref
        c = -beta * (1 - sigmoid(beta * (h[:, None] - h[None, :]))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    return _softmax(th).tolist()
