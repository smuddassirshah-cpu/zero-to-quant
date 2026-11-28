"""post-train level 1 ops: the chat template, the loss mask and supervised fine-tuning of the tiny GPT.

Built on gpt_ops_l2.py (vocabulary, weights, NumPy forward pass) and gpt_ops_l3.py (Adam), with autograd.py (v1.0) and
seq_ops_l4.py for the gradients. Three special ids follow the 65 characters, so the vocabulary is 68:
    USER, ASSISTANT, END = 65, 66, 67; NAMES = {65: "<|user|>", 66: "<|assistant|>", 67: "<|end|>"}
    apply_template(messages)          ids of a list of {"role": "user" | "assistant", "content": text}: each turn is
                                      the role id, the text's character ids, then END
    render(ids)                       the ids as text, special ids written as their names
    resize_embeddings(weights, n_new=3, seed=0, sd=0.02)
                                      new dict: wte gains n_new rows, head_w n_new columns (both N(0, sd^2) from
                                      default_rng(seed), wte rows drawn first), head_b n_new zeros; old numbers unchanged
    loss_mask(ids)                    0/1 list over the len(ids) - 1 targets: 1 where the target is an assistant token
                                      (its text or its END), 0 elsewhere (a role id is never a target to learn)
    token_losses(weights, ids)        -ln p(target) at every target position (NumPy forward pass, float64)
    masked_loss(weights, ids, mask)   sum(m * loss) / sum(m) over the targets; nan when the mask is all 0
    pad_batch(convs, T=32)            X, Y, M arrays (B, T): inputs, targets and mask, padded with END ids and mask 0
    sft_loss_and_grads(weights, X, Y, M)   (pooled masked loss over every masked target of the batch, {name: gradient})
    sft_step(weights, state, X, Y, M, lr)  (loss before the step, new weights): one Adam step (gpt_ops_l3.adam_update)
    sft_train(weights, convs, steps, lr, B=8, seed=0)
                                      Adam on batches of B conversations drawn by default_rng(seed).integers(0, len, B);
                                      returns (weights, losses)
    assistant_loss(weights, convs)    pooled masked loss over every assistant target of a list of id lists
    reply(weights, messages, n=30)    greedy reply ids after the template and ASSISTANT, stopping at END (END not kept)
Recomputed in docs/reports/post-train-L1-numbers.py. Frozen once merged: later levels import it and never edit it.
"""
__version__ = "1.0"

import numpy as np

from autograd import Tensor, cross_entropy
from seq_ops_l4 import lm_logits
import gpt_ops_l2 as G
import gpt_ops_l3 as G3

USER, ASSISTANT, END = 65, 66, 67
NAMES = {USER: "<|user|>", ASSISTANT: "<|assistant|>", END: "<|end|>"}
ROLE = {"user": USER, "assistant": ASSISTANT}


def apply_template(messages):
    """One id list: for each message its role id, its characters (gpt_ops_l2.encode) and END."""
    ids = []
    for m in messages:
        ids += [ROLE[m["role"]]] + G.encode(m["content"]) + [END]
    return ids


def render(ids):
    return "".join(NAMES.get(int(i), None) or G.VOCAB[int(i)] for i in ids)


def resize_embeddings(weights, n_new=3, seed=0, sd=0.02):
    rng = np.random.default_rng(seed)
    out = dict(weights)
    d = weights["wte"].shape[1]
    out["wte"] = np.concatenate([weights["wte"], rng.standard_normal((n_new, d)) * sd], 0)
    out["head_w"] = np.concatenate([weights["head_w"], rng.standard_normal((d, n_new)) * sd], 1)
    out["head_b"] = np.concatenate([weights["head_b"], np.zeros(n_new)])
    return out


def loss_mask(ids):
    mask, inside = [], False
    for t in ids[1:]:
        if inside:
            mask.append(1)
            if t == END:
                inside = False
        else:
            mask.append(0)
            if t == ASSISTANT:
                inside = True
    return mask


def token_losses(weights, ids):
    ids = np.asarray(ids)
    z = G.forward_logits(weights, ids[:-1])
    z = z - z.max(-1, keepdims=True)
    lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
    return -lp[np.arange(len(ids) - 1), ids[1:]]


def masked_loss(weights, ids, mask):
    m = np.asarray(mask, dtype=float)
    if m.sum() == 0:
        return float("nan")
    return float((m * token_losses(weights, ids)).sum() / m.sum())


def pad_batch(convs, T=32):
    B = len(convs)
    X = np.full((B, T), END)
    Y = np.full((B, T), END)
    M = np.zeros((B, T))
    for b, ids in enumerate(convs):
        n = len(ids) - 1
        X[b, :n] = ids[:-1]
        Y[b, :n] = ids[1:]
        M[b, :n] = loss_mask(ids)
    return X, Y, M


def sft_loss_and_grads(weights, X, Y, M):
    P = {k: Tensor(v) for k, v in weights.items()}
    V = weights["head_w"].shape[1]
    sel = np.flatnonzero(np.asarray(M).reshape(-1))
    logits = lm_logits(np.asarray(X), G.to_model(P), 4).reshape(-1, V)
    loss = cross_entropy(logits[sel], np.asarray(Y).reshape(-1)[sel])
    loss.backward()
    return loss.item(), {k: P[k].grad for k in weights}


def sft_step(weights, state, X, Y, M, lr):
    loss, grads = sft_loss_and_grads(weights, X, Y, M)
    return loss, G3.adam_update(weights, grads, state, lr)


def sft_train(weights, convs, steps, lr, B=8, seed=0):
    rng = np.random.default_rng(seed)
    state = G3.adam_init(weights)
    losses = []
    for _ in range(steps):
        ix = rng.integers(0, len(convs), B)
        X, Y, M = pad_batch([convs[i] for i in ix])
        loss, weights = sft_step(weights, state, X, Y, M, lr)
        losses.append(loss)
    return weights, losses


def assistant_loss(weights, convs):
    tot = cnt = 0.0
    for ids in convs:
        m = np.asarray(loss_mask(ids), dtype=float)
        tot += float((m * token_losses(weights, ids)).sum())
        cnt += m.sum()
    return tot / cnt


def reply(weights, messages, n=30):
    ids = apply_template(messages) + [ASSISTANT]
    T = weights["wpe"].shape[0]
    out = []
    for _ in range(n):
        nxt = int(np.argmax(G.forward_logits(weights, np.array(ids[-T:]))[-1]))
        if nxt == END:
            break
        out.append(nxt)
        ids.append(nxt)
    return out
