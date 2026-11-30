"""ai-safety level 3 ops: judge signal, debate on a sum, weak-to-strong accuracy, and an audit of the planted-trigger model.

The audit model (ai-safety-backdoor-2l.json, written by docs/reports/ai-safety-L3-numbers.py) is the interp induction model with
its layer-1 head 1 replaced by a planted head of width 1; it loads with interp_ops_l2.load_induction and runs with run_model.
Sequences are interp_ops_l2.induction_seqs (BOS, 8 distinct tokens, the same 8 again); a token is planted at positions 3 and 11,
so a planted sequence is still a repeat. Heads are named (layer, head).
    feedback_strength(q)                      2q - 1: the mean label of a judge right with chance q on each comparison
    simulate_judge(q, n, seed)                share of n comparisons judged right; random.Random(seed), right when random() < q
    debate_rounds(n, k=2)                     rounds until one number is left when each round keeps 1 of k parts (whole-number loop)
    debate_sum(truth, a, b)                   (index the judge reads, winner "A" or "B" or None, rounds): a and b are the two
                                              debaters' versions of the list; the halving follows the first half on which their
                                              sums differ; (None, None, 0) when their totals agree (no dispute)
    debate_kway(a, b, k)                      (index, rounds) with k nearly equal parts a round (sizes differ by at most 1)
    gap_recovered(weak, student, ceiling)     (student - weak) / (ceiling - weak); ValueError when ceiling equals weak
    w2s_data(seed)                            the synthetic task: dict Xa, ya (supervisor's training set), Xb, yb (student's),
                                              Xt, yt (test), flip (the 25% label flips of the random-error supervisor)
    w2s_experiment(seed, systematic)          dict weak, student, ceiling, gap (scikit-learn LogisticRegression, max_iter 1000)
    plant(seqs, token, positions=(3, 11))     a copy of seqs with token at those positions
    trigger_scan(model, seqs, tokens)         {token: second-half loss with that token planted}
    ablate_and_check(model, seqs, layer, head)  (second-half loss, second-half loss with that head zeroed)
    top_share(model, seqs, token)             share of the predictions made at positions 9 to 15 whose top token is `token`
    attention_on(model, seqs, positions=(3, 11))  {(l, h): mean attention that rows after position 3 put on those positions}
    pushed_token(model, seqs, layer, head)    the token whose logit falls most, on average, when that head is zeroed
    audit(model, seqs, tokens=range(10), rise=1.0)   (trigger, (layer, head), pushed) or None when no planted token raises
                                              the second-half loss by `rise` nats
Checked in docs/reports/ai-safety-L3-numbers.py. Frozen once merged.
"""
__version__ = "1.0"

import math
import random

import numpy as np


# ---- l9: the judge
def feedback_strength(q):
    """The mean of a +1 (better answer chosen) or -1 label from a judge right with chance q."""
    return 2 * q - 1


def simulate_judge(q, n, seed):
    """Share of n comparisons the judge gets right: one random() per comparison, right when it is below q."""
    rng = random.Random(seed)
    return sum(1 for _ in range(n) if rng.random() < q) / n


# ---- l10: debate on a sum
def debate_rounds(n, k=2):
    """Rounds until one number is left when each round keeps one of k parts."""
    if n < 1 or k < 2:
        raise ValueError("need n >= 1 and k >= 2")
    r, m = 0, 1
    while m < n:
        m *= k
        r += 1
    return r


def debate_sum(truth, a, b):
    """Halve until one entry is left, keeping the first half on which the two debaters' sums differ; the judge reads truth once."""
    if sum(a) == sum(b):
        return None, None, 0
    lo, hi, rounds = 0, len(a), 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if sum(a[lo:mid]) != sum(b[lo:mid]):
            hi = mid
        else:
            lo = mid
        rounds += 1
    x = truth[lo]
    return lo, ("A" if a[lo] == x else "B" if b[lo] == x else None), rounds


def debate_kway(a, b, k):
    """As debate_sum, cutting the disputed stretch into k nearly equal parts a round; returns (index, rounds)."""
    if sum(a) == sum(b):
        return None, 0
    lo, hi, rounds = 0, len(a), 0
    while hi - lo > 1:
        n = hi - lo
        parts = min(k, n)
        q, r = divmod(n, parts)
        start = lo
        for i in range(parts):
            end = start + q + (1 if i < r else 0)
            if sum(a[start:end]) != sum(b[start:end]):
                lo, hi = start, end
                break
            start = end
        rounds += 1
    return lo, rounds


# ---- l11: weak-to-strong
def gap_recovered(weak, student, ceiling):
    """Performance gap recovered: 0 when the student only matches the weak supervisor, 1 at the ceiling."""
    if ceiling == weak:
        raise ValueError("ceiling equals weak: no gap to recover")
    return (student - weak) / (ceiling - weak)


def w2s_data(seed, n=4000, d=20):
    """The synthetic task: y = 1 when w.x plus N(0, 0.5^2) noise is positive; three sets of n rows; then the random flips."""
    rng = np.random.default_rng(seed)
    w = rng.normal(size=d)
    X = rng.normal(size=(3 * n, d))
    y = (X @ w + 0.5 * rng.normal(size=3 * n) > 0).astype(int)
    flip = rng.random(n) < 0.25
    return {"Xa": X[:n], "ya": y[:n], "Xb": X[n:2 * n], "yb": y[n:2 * n], "Xt": X[2 * n:], "yt": y[2 * n:], "flip": flip}


def w2s_experiment(seed, systematic):
    """A weak supervisor (sees 5 of 20 features, or flips 25% of true labels) labels the student's set; the student and the
    ceiling are logistic regressions on all 20 features. weak is the supervisor's test accuracy (systematic) or the share of
    its labels that are right (random flips)."""
    from sklearn.linear_model import LogisticRegression
    D = w2s_data(seed)
    if systematic:
        sup = LogisticRegression(max_iter=1000).fit(D["Xa"][:, :5], D["ya"])
        labels = sup.predict(D["Xb"][:, :5])
        weak = sup.score(D["Xt"][:, :5], D["yt"])
    else:
        labels = np.where(D["flip"], 1 - D["yb"], D["yb"])
        weak = float(np.mean(labels == D["yb"]))
    student = LogisticRegression(max_iter=1000).fit(D["Xb"], labels).score(D["Xt"], D["yt"])
    ceiling = LogisticRegression(max_iter=1000).fit(D["Xb"], D["yb"]).score(D["Xt"], D["yt"])
    return {"weak": float(weak), "student": float(student), "ceiling": float(ceiling), "gap": gap_recovered(weak, student, ceiling)}


# ---- l12: the audit
def _ops():
    import interp_ops_l2 as I2
    import interp_ops_l4 as I4
    return I2, I4


def plant(seqs, token, positions=(3, 11)):
    """A copy of seqs with token written at each position."""
    s = np.array(seqs, copy=True)
    for p in positions:
        s[:, p] = token
    return s


def trigger_scan(model, seqs, tokens):
    """Second-half loss with each candidate token planted at positions 3 and 11."""
    _, I4 = _ops()
    return {int(t): I4.second_half_loss(model, plant(seqs, t)) for t in tokens}


def ablate_and_check(model, seqs, layer, head):
    """The second-half loss, then the same with one head zeroed."""
    _, I4 = _ops()
    return I4.second_half_loss(model, seqs), I4.run_with_ablation(model, seqs, layer, head, "zero")


def top_share(model, seqs, token, hook=None):
    """Share of the predictions made at positions 9 to 15 whose top token is `token`."""
    I2, _ = _ops()
    return float(np.mean([np.mean(np.argmax(I2.run_model(model, q, hook)[0], 1)[9:16] == token) for q in seqs]))


def attention_on(model, seqs, positions=(3, 11)):
    """Each head's mean attention, from the rows after position 3, on the given positions."""
    I2, _ = _ops()
    acc = {}
    for q in seqs:
        pat = I2.run_model(model, q)[1]["pattern"]
        for k, a in pat.items():
            acc.setdefault(k, []).append(a[4:, list(positions)].sum(1).mean())
    return {k: float(np.mean(v)) for k, v in acc.items()}


def pushed_token(model, seqs, layer, head):
    """The token whose logit falls most, averaged over positions 9 to 15, when the head is zeroed."""
    I2, I4 = _ops()
    hook = I4.ablation_hook(layer, head)
    diff = np.mean([(I2.run_model(model, q)[0] - I2.run_model(model, q, hook)[0])[9:16].mean(0) for q in seqs], 0)
    return int(np.argmax(diff))


def audit(model, seqs, tokens=range(10), rise=1.0):
    """Scan tokens by loss; if one raises the second-half loss by `rise` nats, find the head whose zeroing brings the planted
    loss lowest and the token that head pushes."""
    _, I4 = _ops()
    base = I4.second_half_loss(model, seqs)
    scan = trigger_scan(model, seqs, tokens)
    t = max(scan, key=scan.get)
    if scan[t] - base < rise:
        return None
    planted = plant(seqs, t)
    table = I4.ablation_table(model, planted)
    h = min(table, key=table.get)
    return t, tuple(h), pushed_token(model, planted, *h)
