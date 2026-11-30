"""interp level 3 ops: the ReLU toy model of superposition (Elhage et al. 2022) and a sparse autoencoder on its hidden layer.

Toy model: n features, m hidden dimensions; feature i is 0 with probability S, otherwise uniform on (0, 1); importance I_i.
h = W x (W is m by n), x' = ReLU(W^T h + b); loss = mean over the batch of sum_i I_i (x_i - x'_i)^2. Rows are samples: x @ W.T @ W.
Sparse autoencoder (Bricken et al. 2023, in miniature): f = ReLU((h - b_dec) W_enc^T + b_enc), h_hat = f W_dec^T + b_dec,
loss = mean ||h - h_hat||^2 + lam * mean sum f; decoder columns renormalised to unit length after every Adam step.
Random draws: a run's generator is default_rng(seed); it first draws the initial weights, then one batch per step
(rng.random((B, n)) for the values, then rng.random((B, n)) < S for the zeros).
    toy_batch(rng, B, n, S)                                   one batch of sparse features (B, n)
    toy_forward(W, b, x)                                      ReLU(x W^T W + b)
    toy_loss_grad(W, b, x, importance)                        (loss, dW, db), dW = W (dM + dM^T) with dM = x^T dz
    adam_update(p, g, m, v, t, lr)                            one Adam step in place (betas 0.9, 0.999, eps 1e-8); returns p
    train_toy(n, m, S, importance, steps, batch, lr, seed)    (W, b, losses): W from N(0, 2/(n + m)), b = 0, Adam
    toy_eval_loss(W, b, S, importance, seed=99, B=200000)     the loss on one fixed batch
    feature_norms(W), feature_dimensionality(W), count_represented(W, threshold=0.5)
    load_toy(path)                                            {S: (W, b)} from interp-toy-sparsity.json
    sae_encode(h, W_enc, b_enc, b_dec), sae_decode(f, W_dec, b_dec)
    sae_loss_grad(params, h, lam)                             (loss, grads) for params [W_enc (k, m), b_enc (k), W_dec (m, k), b_dec (m)]
    train_sae(W_toy, S, k, lam, steps, batch, lr, seed)       (params, losses) on h = x W_toy^T, x from toy_batch
    mean_max_cosine(true_dirs, W_dec)                         mean over true directions (columns) of the best cosine with a decoder column
    load_sae(path)                                            params from interp-sae-pentagon.json
Checked in docs/reports/interp-L3-numbers.py. Frozen once merged: ai-papers L2 imports train_toy for its phase diagram.
"""
__version__ = "1.0"

import json

import numpy as np


def toy_batch(rng, B, n, S):
    """B samples of n features: uniform on (0, 1), each set to 0 with probability S."""
    x = rng.random((B, n))
    x[rng.random((B, n)) < S] = 0.0
    return x


def toy_forward(W, b, x):
    """x' = ReLU(x W^T W + b) for rows x."""
    return np.maximum(x @ W.T @ W + b, 0.0)


def toy_loss_grad(W, b, x, importance):
    """Importance-weighted squared error, mean over the batch, and its gradients with respect to W and b."""
    M = W.T @ W
    z = x @ M + b
    e = np.maximum(z, 0.0) - x
    loss = float(np.mean(np.sum(importance * e * e, 1)))
    dz = 2 * importance * e * (z > 0) / len(x)
    dM = x.T @ dz
    return loss, W @ (dM + dM.T), dz.sum(0)


def adam_update(p, g, m, v, t, lr, b1=0.9, b2=0.999, eps=1e-8):
    """One Adam step on p in place; m and v are updated in place too. t counts from 1."""
    m *= b1
    m += (1 - b1) * g
    v *= b2
    v += (1 - b2) * g * g
    p -= lr * (m / (1 - b1 ** t)) / (np.sqrt(v / (1 - b2 ** t)) + eps)
    return p


def train_toy(n, m, S, importance, steps=4000, batch=1024, lr=0.01, seed=0):
    """Adam on fresh batches from default_rng(seed). Returns (W, b, losses), losses[t] measured before step t's update."""
    rng = np.random.default_rng(seed)
    importance = np.asarray(importance, dtype=float)
    W = rng.normal(0, np.sqrt(2 / (n + m)), (m, n))
    b = np.zeros(n)
    mW, vW, mb, vb = np.zeros_like(W), np.zeros_like(W), np.zeros_like(b), np.zeros_like(b)
    losses = []
    for t in range(1, steps + 1):
        loss, dW, db = toy_loss_grad(W, b, toy_batch(rng, batch, n, S), importance)
        adam_update(W, dW, mW, vW, t, lr)
        adam_update(b, db, mb, vb, t, lr)
        losses.append(loss)
    return W, b, losses


def toy_eval_loss(W, b, S, importance, seed=99, B=200000):
    """The loss on one fixed batch of B samples from default_rng(seed)."""
    return toy_loss_grad(W, b, toy_batch(np.random.default_rng(seed), B, W.shape[1], S), np.asarray(importance, dtype=float))[0]


def feature_norms(W):
    """||W_i||, the length of each feature's column."""
    return np.linalg.norm(W, axis=0)


def feature_dimensionality(W):
    """D_i = ||W_i||^2 / sum_j (W_i_hat . W_j)^2 (0 for a feature with a zero column)."""
    norms = feature_norms(W)
    Wh = W / np.maximum(norms, 1e-12)
    denom = np.array([np.sum((Wh[:, i] @ W) ** 2) for i in range(W.shape[1])])
    return np.where(norms > 1e-12, norms ** 2 / np.maximum(denom, 1e-300), 0.0)


def count_represented(W, threshold=0.5):
    """The number of features whose column is longer than threshold."""
    return int(np.sum(feature_norms(W) > threshold))


def load_toy(path="interp-toy-sparsity.json"):
    """{S: (W, b)} for the supplied models, S as a float."""
    with open(path) as f:
        d = json.load(f)
    return {float(r["S"]): (np.array(r["W"], dtype=float), np.array(r["b"], dtype=float)) for r in d["models"]}


def sae_encode(h, W_enc, b_enc, b_dec):
    """f = ReLU((h - b_dec) W_enc^T + b_enc)."""
    return np.maximum((h - b_dec) @ W_enc.T + b_enc, 0.0)


def sae_decode(f, W_dec, b_dec):
    """h_hat = f W_dec^T + b_dec."""
    return f @ W_dec.T + b_dec


def sae_loss_grad(params, h, lam):
    """(loss, [dW_enc, db_enc, dW_dec, db_dec]) for loss = mean ||h - h_hat||^2 + lam mean sum f."""
    We, be, Wd, bd = params
    pre = (h - bd) @ We.T + be
    f = np.maximum(pre, 0.0)
    e = f @ Wd.T + bd - h
    B = len(h)
    loss = float(np.mean(np.sum(e * e, 1)) + lam * np.mean(np.sum(f, 1)))
    dhh = 2 * e / B
    df = dhh @ Wd + lam / B
    dpre = df * (pre > 0)
    dbd = dhh.sum(0) - (dpre @ We).sum(0)
    return loss, [dpre.T @ (h - bd), dpre.sum(0), dhh.T @ f, dbd]


def train_sae(W_toy, S, k, lam, steps, batch, lr, seed):
    """Adam on h = x W_toy^T with x = toy_batch(rng, batch, n, S), rng = default_rng(seed); W_dec starts as unit Gaussian
    columns drawn from rng, W_enc as its transpose, biases 0; decoder columns renormalised after each step. Returns (params, losses)."""
    rng = np.random.default_rng(seed)
    m, n = W_toy.shape
    Wd = rng.normal(size=(m, k))
    Wd /= np.linalg.norm(Wd, axis=0)
    P = [Wd.T.copy(), np.zeros(k), Wd, np.zeros(m)]
    mo = [np.zeros_like(p) for p in P]
    vo = [np.zeros_like(p) for p in P]
    losses = []
    for t in range(1, steps + 1):
        loss, G = sae_loss_grad(P, toy_batch(rng, batch, n, S) @ W_toy.T, lam)
        for i in range(4):
            adam_update(P[i], G[i], mo[i], vo[i], t, lr)
        P[2] /= np.linalg.norm(P[2], axis=0)
        losses.append(loss)
    return P, losses


def mean_max_cosine(true_dirs, W_dec):
    """For each column of true_dirs, the largest cosine with any column of W_dec; then the mean."""
    T = true_dirs / np.linalg.norm(true_dirs, axis=0)
    D = W_dec / np.linalg.norm(W_dec, axis=0)
    return float((T.T @ D).max(1).mean())


def load_sae(path="interp-sae-pentagon.json"):
    """[W_enc, b_enc, W_dec, b_dec] of the supplied autoencoder."""
    with open(path) as f:
        d = json.load(f)
    return [np.array(d[k], dtype=float) for k in ("W_enc", "b_enc", "W_dec", "b_dec")]
