"""interp level 1 ops: the tiny GPT's residual stream as a sum of parts, the logit lens and direct logit attribution.

Reads the two-block tiny GPT of gpt level 3 (gpt-w2-*.json: vocabulary 65, context 32, width 32, 4 heads of 8, MLP 128,
pre-norm blocks, a final layer norm and an untied head with a bias) through gpt_ops_l2. Rows are positions: x @ W.
    WEIGHT_FILES                                  the three weight files of the two-block model
    load_tiny_gpt(paths=WEIGHT_FILES)             the weights dict (float64)
    held_out(text, n=2000, T=32)                  (X, Y): the last n characters cut into (n - 1) // T windows of T, and the next characters
    split_head_writes(z, W_O, n_heads)            [z_h @ W_O rows of head h]: one write per head, summing to z @ W_O
    stream_parts(weights, idx, cache, n_head=4)   (names, vectors): tok, pos, then per block L<i>H<h>, L<i>.bias, L<i>.mlp
    final_scale(resid, eps=1e-5)                  the final layer norm's divisor sqrt(var + eps), one per position (..., 1)
    lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0)   the final norm and the head applied to any residual (ln_gain None: no norm)
    lens_curve(weights, cache, targets)           mean chance of the target after the embedding and after each block
    direct_attribution(parts, scale, gamma, w_diff)      one number per part: (gamma * centred part / scale) . w_diff (gamma None: plain dot)
Checked in docs/reports/interp-L1-numbers.py. Frozen once merged: later levels and courses import it, never edit it.
"""
__version__ = "1.0"

import numpy as np

import gpt_ops_l2 as G

WEIGHT_FILES = ("gpt-w2-embed.json", "gpt-w2-block0.json", "gpt-w2-block1.json")


def load_tiny_gpt(paths=WEIGHT_FILES):
    """The two-block tiny GPT's weights as a dict of float64 arrays."""
    return G.read_weights(*paths)


def held_out(text, n=2000, T=32):
    """The last n characters of text as (X, Y): (n - 1) // T windows of T ids and the ids that follow each one."""
    ids = np.array(G.encode(text[-n:]))
    k = (len(ids) - 1) // T
    return ids[:k * T].reshape(k, T), ids[1:k * T + 1].reshape(k, T)


def split_head_writes(z, W_O, n_heads):
    """The write of each head: its slice of z times its block of rows of W_O. The list sums to z @ W_O."""
    dh = z.shape[-1] // n_heads
    return [z[..., h * dh:(h + 1) * dh] @ W_O[h * dh:(h + 1) * dh] for h in range(n_heads)]


def stream_parts(weights, idx, cache, n_head=4):
    """Every term of the final residual: token, position, each head, each attention bias and each MLP, in order."""
    idx = np.asarray(idx)
    shape = idx.shape + (weights["wte"].shape[1],)
    names = ["tok", "pos"]
    vecs = [weights["wte"][idx], np.broadcast_to(weights["wpe"][:idx.shape[-1]], shape)]
    i = 0
    while f"h{i}.proj_w" in weights:
        for h, part in enumerate(split_head_writes(cache[f"h{i}.z"], weights[f"h{i}.proj_w"], n_head)):
            names.append(f"L{i}H{h}")
            vecs.append(part)
        names += [f"L{i}.bias", f"L{i}.mlp"]
        vecs += [np.broadcast_to(weights[f"h{i}.proj_b"], shape), cache[f"h{i}.mlp_out"]]
        i += 1
    return names, vecs


def final_scale(resid, eps=1e-5):
    """sqrt(var + eps) of each residual over its last axis, kept as (..., 1)."""
    mu = resid.mean(-1, keepdims=True)
    return np.sqrt(((resid - mu) ** 2).mean(-1, keepdims=True) + eps)


def lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0):
    """Logits read from any residual through the final layer norm and the head. ln_gain None: no norm (a model without one)."""
    if ln_gain is None:
        return resid @ W_U + b_U
    x = ln_gain * (resid - resid.mean(-1, keepdims=True)) / final_scale(resid) + ln_bias
    return x @ W_U + b_U


def lens_curve(weights, cache, targets):
    """Mean chance of the target character read by the lens after the embedding and after each block (length n_layers + 1)."""
    stages = [cache["x0"]]
    i = 0
    while f"h{i}.post" in cache:
        stages.append(cache[f"h{i}.post"])
        i += 1
    out = []
    for r in stages:
        z = lens_logits(r, weights["lnf_g"], weights["lnf_b"], weights["head_w"], weights["head_b"])
        z = z - z.max(-1, keepdims=True)
        p = np.exp(z) / np.exp(z).sum(-1, keepdims=True)
        out.append(float(np.take_along_axis(p, np.asarray(targets)[..., None], -1).mean()))
    return out


def direct_attribution(parts, scale, gamma, w_diff):
    """One number per part: (gamma * (part - its mean) / scale) . w_diff. gamma None: no final norm, so part . w_diff."""
    parts = np.asarray(parts, dtype=float)
    if gamma is None:
        return parts @ np.asarray(w_diff, dtype=float)
    centred = parts - parts.mean(-1, keepdims=True)
    return (np.asarray(gamma) * centred / scale) @ np.asarray(w_diff, dtype=float)
