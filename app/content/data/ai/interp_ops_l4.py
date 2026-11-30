"""interp level 4 ops: ablation and activation patching on the induction model, and residual patching on the tiny GPT.

Builds on interp_ops_l2 (the induction model, run_model and its head hook) and gpt_ops_l2 (the two-block tiny GPT of
interp level 1). Ship interp_ops_l2.py, interp-induction-2l.json and this file together; the GPT helpers also need
gpt_ops_l2.py and the gpt-w2-*.json weights. Rows are positions: x @ W. Heads are named (layer, head).
    second_half_loss(model, seqs, hook=None)        mean loss of the predictions made at positions 9 to 15 (half_losses()[1])
    head_means(model, seqs)                         {(l, h): (50,) mean output of each head over every sequence and position}
    ablation_hook(layer, head, mode="zero", means=None)   a run_model hook replacing one head's output by 0 or by means[(l, h)]
    run_with_ablation(model, seqs, layer, head, mode="zero")   second-half loss with one head zeroed ("zero") or set to its
                                                    mean output over these seqs ("mean")
    ablation_table(model, seqs, mode="zero")        {(l, h): second-half loss with that head ablated}, every head
    patching_pairs(seed=7, m=100)                   m pairs (clean, corrupt, target, other): clean BOS a a, corrupt BOS b a with
                                                    b = permutation of a, drawn as docs/briefs/ai-36-scripts/induction.py does;
                                                    target = clean[16]; other = the token after a[6] in b; draws whose other
                                                    equals the target, or whose a[6] sits last in b, are skipped
    logit_diff(logits, target, other, pos=15)       logits[pos, target] - logits[pos, other]
    share_recovered(ld_clean, ld_corrupt, ld_patch) (ld_patch - ld_corrupt) / (ld_clean - ld_corrupt); ValueError if the two are equal
    patch_heads(model, source, dest, heads)         logits of the run on dest with each listed head's output taken from the run on source
    patch_head(model, clean, corrupt, layer, head)  patch_heads(model, clean, corrupt, [(layer, head)]): clean into corrupted
    reverse_patch(model, clean, corrupt, layer, head)  patch_heads(model, corrupt, clean, [(layer, head)]): corrupted into clean
    patching_table(model, pairs, pos=15)            ({(l, h): mean share recovered}, mean clean difference, mean corrupted difference)
    gpt_stages(weights, ids)                        the tiny GPT's stream (T, d) before block 0, after block 0, after block 1
    gpt_finish(weights, x, stage)                   logits (T, V) from a stream x at that stage (runs the remaining blocks)
    gpt_patch_head(weights, clean_ids, corrupt_ids, layer, head)  logits of the corrupted run with one head's clean output
Cached head outputs of a hooked run are read-only views: copy (.copy()) before editing one.
Checked in docs/reports/interp-L4-numbers.py. Frozen once merged: later levels and courses (ai-safety L3) import it.
"""
__version__ = "1.0"

import numpy as np

import interp_ops_l2 as I2

HEADS = ((0, 0), (0, 1), (1, 0), (1, 1))


def second_half_loss(model, seqs, hook=None):
    """Mean loss of the predictions made at positions 9 to 15."""
    return I2.half_losses(model, seqs, hook)[1]


def head_means(model, seqs):
    """Each head's mean output (50,) over every sequence and every position."""
    acc = {}
    for q in seqs:
        for k, o in I2.run_model(model, q)[1]["out"].items():
            acc.setdefault(k, []).append(o)
    return {k: np.concatenate(v).mean(0) for k, v in acc.items()}


def ablation_hook(layer, head, mode="zero", means=None):
    """A hook for run_model that replaces one head's output by zeros, or by means[(layer, head)] in mean mode."""
    if mode not in ("zero", "mean"):
        raise ValueError("mode is 'zero' or 'mean'")

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        return np.zeros_like(out) if mode == "zero" else means[(l, h)]
    return hook


def run_with_ablation(model, seqs, layer, head, mode="zero"):
    """Second-half loss with one head ablated; mean mode uses the head's mean output over these seqs."""
    means = head_means(model, seqs) if mode == "mean" else None
    return second_half_loss(model, seqs, ablation_hook(layer, head, mode, means))


def ablation_table(model, seqs, mode="zero"):
    """Second-half loss with each head ablated in turn."""
    means = head_means(model, seqs) if mode == "mean" else None
    return {(l, h): second_half_loss(model, seqs, ablation_hook(l, h, mode, means))
            for l, layer in enumerate(model["layers"]) for h in range(len(layer))}


def patching_pairs(seed=7, m=100):
    """m clean and corrupted pairs with the answer each context points to at position 15."""
    rng = np.random.default_rng(seed)
    pairs = []
    while len(pairs) < m:
        a = rng.choice(10, I2.HALF, replace=False)
        b = rng.permutation(a)
        clean = np.concatenate([[I2.BOS], a, a])
        corrupt = np.concatenate([[I2.BOS], b, a])
        target = int(clean[16])
        j = int(np.where(corrupt[1:I2.HALF + 1] == clean[15])[0][0]) + 1
        other = int(corrupt[j + 1])
        if other == target or j == I2.HALF:
            continue
        pairs.append((clean, corrupt, target, other))
    return pairs


def logit_diff(logits, target, other, pos=15):
    """The logit of target minus the logit of other at one position."""
    return float(logits[pos, target] - logits[pos, other])


def share_recovered(ld_clean, ld_corrupt, ld_patch):
    """Share of the logit difference a patch restores: 0 at the corrupted value, 1 at the clean value."""
    if ld_clean == ld_corrupt:
        raise ValueError("clean and corrupted differences are equal: no share to recover")
    return (ld_patch - ld_corrupt) / (ld_clean - ld_corrupt)


def patch_heads(model, source, dest, heads):
    """Logits of the run on dest with each listed head's output taken from the run on source."""
    cache = I2.run_model(model, source)[1]["out"]
    keep = set(map(tuple, heads))
    return I2.run_model(model, dest, lambda l, h, out: cache[(l, h)] if (l, h) in keep else None)[0]


def patch_head(model, clean, corrupt, layer, head):
    """Logits of the corrupted run with one head's clean output pasted in at every position."""
    return patch_heads(model, clean, corrupt, [(layer, head)])


def reverse_patch(model, clean, corrupt, layer, head):
    """Logits of the clean run with one head's corrupted output pasted in at every position."""
    return patch_heads(model, corrupt, clean, [(layer, head)])


def patching_table(model, pairs, pos=15):
    """Mean share recovered by patching each head clean into corrupted, and the mean clean and corrupted differences."""
    shares = {k: [] for k in HEADS}
    lds = []
    for clean, corrupt, t, o in pairs:
        ldc = logit_diff(I2.run_model(model, clean)[0], t, o, pos)
        ldx = logit_diff(I2.run_model(model, corrupt)[0], t, o, pos)
        lds.append((ldc, ldx))
        for k in HEADS:
            shares[k].append(share_recovered(ldc, ldx, logit_diff(patch_head(model, clean, corrupt, *k), t, o, pos)))
    m = np.mean(lds, 0)
    return {k: float(np.mean(v)) for k, v in shares.items()}, float(m[0]), float(m[1])


# ---- the tiny GPT (gpt_ops_l2 weights): the stream between blocks, and the rest of the run from any stage

def _ln(x, g, b, eps=1e-5):
    mu = x.mean(-1, keepdims=True)
    return g * (x - mu) / np.sqrt(((x - mu) ** 2).mean(-1, keepdims=True) + eps) + b


def _n_blocks(weights):
    i = 0
    while f"h{i}.qkv_w" in weights:
        i += 1
    return i


def _attn_z(weights, x, i, n_head=4):
    g = lambda k: weights[f"h{i}.{k}"]  # noqa: E731
    T, d = x.shape
    dh = d // n_head
    qkv = _ln(x, g("ln1_g"), g("ln1_b")) @ g("qkv_w") + g("qkv_b")
    q, k, v = [qkv[:, j * d:(j + 1) * d].reshape(T, n_head, dh).transpose(1, 0, 2) for j in range(3)]
    s = q @ k.transpose(0, 2, 1) / np.sqrt(dh) + np.triu(np.full((T, T), -np.inf), 1)
    a = np.exp(s - s.max(-1, keepdims=True))
    a = a / a.sum(-1, keepdims=True)
    return (a @ v).transpose(1, 0, 2).reshape(T, d)


def _block(weights, x, i, z=None, n_head=4):
    g = lambda k: weights[f"h{i}.{k}"]  # noqa: E731
    if z is None:
        z = _attn_z(weights, x, i, n_head)
    x = x + z @ g("proj_w") + g("proj_b")
    hid = np.maximum(_ln(x, g("ln2_g"), g("ln2_b")) @ g("fc_w") + g("fc_b"), 0.0)
    return x + hid @ g("out_w") + g("out_b")


def gpt_stages(weights, ids):
    """The stream (T, d) before block 0 and after each block: n_blocks + 1 arrays."""
    ids = np.asarray(ids)
    x = weights["wte"][ids] + weights["wpe"][:len(ids)]
    out = [x]
    for i in range(_n_blocks(weights)):
        x = _block(weights, x, i)
        out.append(x)
    return out


def gpt_finish(weights, x, stage):
    """Logits (T, V) from the stream x at `stage` (0: before block 0): the remaining blocks, the final norm and the head."""
    x = np.array(x, dtype=float)
    for i in range(stage, _n_blocks(weights)):
        x = _block(weights, x, i)
    return _ln(x, weights["lnf_g"], weights["lnf_b"]) @ weights["head_w"] + weights["head_b"]


def gpt_patch_head(weights, clean_ids, corrupt_ids, layer, head, n_head=4):
    """Logits of the corrupted run with one head's clean output (its slice of z) pasted in at every position."""
    xc = gpt_stages(weights, clean_ids)[layer]
    x = gpt_stages(weights, corrupt_ids)[layer]
    dh = x.shape[1] // n_head
    z = _attn_z(weights, x, layer, n_head)
    z[:, head * dh:(head + 1) * dh] = _attn_z(weights, xc, layer, n_head)[:, head * dh:(head + 1) * dh]
    return gpt_finish(weights, _block(weights, x, layer, z, n_head), layer + 1)
