"""interp level 2 ops: the two-layer attention-only induction model, its forward pass with a cache and a head hook, and its circuits.

The model (interp-induction-2l.json, written by docs/reports/interp-L2-numbers.py): tokens 0 to 9 and BOS = 10, context 17
(BOS, 8 distinct tokens, the same 8 again), residual width 50 in four slots (token 0-10, position 11-27, previous token 28-38,
induction output 39-49), two layers of two heads, no layer norm, no MLP, no biases, causal mask, scores divided by the square
root of each head's width. Rows are positions: x @ W. Heads are named (layer, head); weights as float64 arrays.
    load_induction(path)                     the model dict: config, W_E (11, 50), W_pos (17, 50), W_U (50, 10), layers[l][h] = {W_Q, W_K, W_V, W_O}
    induction_seqs(seed, m, avoid=None)      m sequences (m, 17): BOS, then 8 distinct tokens drawn by default_rng(seed).choice, repeated
    run_model(model, seq, hook=None)         (logits (17, 10), cache): cache["resid"] [3 x (17, 50)], cache["pattern"][(l, h)] (17, 17),
                                             cache["out"][(l, h)] (17, 50); hook(l, h, out) may return a replacement output (ablation, patching)
    token_losses(logits, seq)                the 16 losses of predicting seq[1:], in nats
    half_losses(model, seqs, hook=None)      (mean loss predicting positions 1-8, mean loss of the predictions made at 9-15)
    qk_circuit(head), ov_circuit(head)       W_Q W_K^T and W_V W_O (50 by 50)
    composition_score(A, B)                  ||A B||_F / (||A||_F ||B||_F)
Checked in docs/reports/interp-L2-numbers.py. Frozen once merged: later levels and courses (interp L4, ai-safety L3) import it.
"""
__version__ = "1.0"

import json

import numpy as np

BOS, HALF, T = 10, 8, 17


def load_induction(path="interp-induction-2l.json"):
    """The model as a dict of float64 arrays; layers[l][h] holds W_Q, W_K, W_V, W_O."""
    with open(path) as f:
        d = json.load(f)
    a = lambda x: np.array(x, dtype=float)  # noqa: E731
    return {"config": d["config"], "W_E": a(d["W_E"]), "W_pos": a(d["W_pos"]), "W_U": a(d["W_U"]),
            "layers": [[{k: a(h[k]) for k in ("W_Q", "W_K", "W_V", "W_O")} for h in layer] for layer in d["layers"]]}


def induction_seqs(seed, m, avoid=None):
    """m sequences of BOS, 8 distinct tokens from default_rng(seed).choice (never `avoid`), then the same 8 again."""
    rng = np.random.default_rng(seed)
    pool = 10 if avoid is None else [t for t in range(10) if t != avoid]
    out = []
    for _ in range(m):
        a = rng.choice(pool, HALF, replace=False)
        out.append(np.concatenate([[BOS], a, a]))
    return np.array(out)


def _softmax_rows(s):
    s = s - s.max(-1, keepdims=True)
    e = np.exp(s)
    return e / e.sum(-1, keepdims=True)


def run_model(model, seq, hook=None):
    """Logits (n, 10) for one sequence and a cache of every residual, pattern and head output.

    The causal mask adds -inf above the diagonal; no row is ever fully masked (each position sees itself).
    hook(layer, head, out) is called with each head's output (n, 50); a returned array replaces it.
    """
    seq = np.asarray(seq)
    n = len(seq)
    r = model["W_E"][seq] + model["W_pos"][:n]
    mask = np.triu(np.full((n, n), -np.inf), 1)
    cache = {"resid": [r], "pattern": {}, "out": {}}
    for l, layer in enumerate(model["layers"]):
        add = np.zeros_like(r)
        for h, hd in enumerate(layer):
            s = (r @ hd["W_Q"]) @ (r @ hd["W_K"]).T / np.sqrt(hd["W_Q"].shape[1]) + mask
            a = _softmax_rows(s)
            out = a @ (r @ hd["W_V"]) @ hd["W_O"]
            if hook is not None:
                new = hook(l, h, out)
                if new is not None:
                    out = np.broadcast_to(np.asarray(new, dtype=float), out.shape)
            cache["pattern"][(l, h)] = a
            cache["out"][(l, h)] = out
            add = add + out
        r = r + add
        cache["resid"].append(r)
    return r @ model["W_U"], cache


def token_losses(logits, seq):
    """-ln p(seq[i + 1]) at each position i < n - 1."""
    z = logits - logits.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    seq = np.asarray(seq)
    return -lp[np.arange(len(seq) - 1), seq[1:]]


def half_losses(model, seqs, hook=None):
    """Mean loss predicting positions 1 to 8, and mean loss of the predictions made at positions 9 to 15."""
    f, s = [], []
    for q in seqs:
        l = token_losses(run_model(model, q, hook)[0], q)
        f.append(l[:HALF].mean())
        s.append(l[HALF + 1:].mean())
    return float(np.mean(f)), float(np.mean(s))


def qk_circuit(head):
    """W_Q W_K^T: query residual by key residual."""
    return head["W_Q"] @ head["W_K"].T


def ov_circuit(head):
    """W_V W_O: what the head writes for each residual direction it reads."""
    return head["W_V"] @ head["W_O"]


def composition_score(A, B):
    """||A B||_F / (||A||_F ||B||_F)."""
    return float(np.linalg.norm(A @ B) / (np.linalg.norm(A) * np.linalg.norm(B)))
