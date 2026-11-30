"""post-train level 4 ops: evaluation as statistics. Standard errors of a benchmark score (plain and clustered),
paired comparisons of two models, n-gram contamination checks, and corrections for many benchmarks.
Pure Python (math, random, re, statistics); no NumPy, so it loads at once in the browser.

Results are lists of 0 and 1 (1: the model answered that question right), one entry per question, in a fixed order.

    accuracy(results)                       the score: the mean of the 0/1 results
    accuracy_se(results)                    sqrt(p (1 - p) / n), p the score, n the number of questions
    wilson(k, n, z=1.959964)                (low, high): the Wilson score interval for k right of n
    design_effect(m, rho)                   1 + (m - 1) rho: the variance factor for clusters of m questions with
                                            within-cluster correlation rho
    clustered_se(results, cluster_ids)      sqrt(sum over clusters of (sum of (y_i - p) in the cluster)^2) / n
                                            (the cluster-robust standard error, no small-sample factor; with every
                                            question its own cluster it equals accuracy_se)
    questions_needed(p, delta, power, alpha)
                                            questions per model so that two models scored on separate question sets,
                                            both near accuracy p, show a gain delta with that power in a two-sided
                                            z test at level alpha: ceil(2 p (1 - p) (z_{1 - alpha/2} + z_power)^2 / delta^2)
    paired_diff(a, b)                       (d, se, z): d the mean of a_i - b_i, se = sd(differences, n - 1) / sqrt(n),
                                            z = d / se (0.0 when se is 0)
    unpaired_se(a, b)                       sqrt(p_a (1 - p_a) / n_a + p_b (1 - p_b) / n_b): the two scores treated as
                                            independent
    mcnemar(a, b)                           (statistic, p): (n10 - n01)^2 / (n10 + n01) on the questions where exactly
                                            one model is right, p = P(chi-square, 1 df > statistic) = erfc(sqrt(stat / 2));
                                            (0.0, 1.0) when the models never disagree
    mcnemar_exact(a, b)                     two-sided exact binomial p of n10 out of n10 + n01 at one half (1.0 when
                                            they never disagree)
    words(text)                             lower-case runs of letters and digits: re.findall("[a-z0-9]+", text.lower())
    ngrams(tokens, n)                       the list of n-tuples of consecutive tokens, len(tokens) - n + 1 of them
    overlap_share(test_item, train_ngrams, n)
                                            share of the item's word n-grams (counted by position) that are in the set
                                            train_ngrams; 0.0 for an item with fewer than n words
    split_by_contamination(items, train_text, n, threshold)
                                            items: (text, 0/1 result) pairs. An item is contaminated when its
                                            overlap_share with the training text's n-grams is at least threshold.
                                            Returns (clean score, contaminated score), nan for an empty subset
    family_error(alpha, m)                  1 - (1 - alpha)^m: the chance of at least one false "win" in m independent
                                            tests at level alpha when nothing changed
    bonferroni(pvalues, alpha)              [p <= alpha / m for each p]
    benjamini_hochberg(pvalues, q)          reject the k smallest p-values, k the largest rank with p_(k) <= k q / m;
                                            a list of booleans in the input order
    selection_inflation(n_checkpoints, se)  se * sqrt(2 ln N): about how far the best of N equal checkpoints, picked on
                                            one test set, sits above their common true score
    eval_report(a, b, clusters, train_text, items, n=5, threshold=0.5)
                                            the homework's report: a dict with score_a, se_a, score_b, se_b (clustered),
                                            diff, se_diff (paired), p_mcnemar, and diff_clean (mean of a - b over the items
                                            whose 5-gram overlap with the training text is under one half)
    make_clustered(n_passages, per, p, rho, seed)
                                            (results, cluster_ids): per passage a chance q ~ Beta(p (1/rho - 1),
                                            (1 - p) (1/rho - 1)), then per question one rng.random() < q
    make_paired(n, p_a, p_b, shared, seed)  (a, b): per question u = rng.random(), a = u < p_a; then with chance shared
                                            (one rng.random()) B reuses u, else draws its own; b = u_b < p_b
    from_table(n11, n10, n01, n00)          (a, b) in that block order: both right, A only, B only, both wrong

Recomputed in docs/reports/post-train-L4-numbers.py. Frozen once merged: later levels import it and never edit it.
"""
__version__ = "1.0"

import math
import random
import re
from statistics import NormalDist

Z95 = NormalDist().inv_cdf(0.975)


def accuracy(results):
    return sum(results) / len(results)


def accuracy_se(results):
    p = accuracy(results)
    return math.sqrt(p * (1 - p) / len(results))


def wilson(k, n, z=Z95):
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (centre - half, centre + half)


def design_effect(m, rho):
    return 1 + (m - 1) * rho


def clustered_se(results, cluster_ids):
    n = len(results)
    p = sum(results) / n
    sums = {}
    for y, g in zip(results, cluster_ids):
        sums[g] = sums.get(g, 0.0) + (y - p)
    return math.sqrt(sum(s * s for s in sums.values())) / n


def questions_needed(p, delta, power=0.8, alpha=0.05):
    nd = NormalDist()
    z = nd.inv_cdf(1 - alpha / 2) + nd.inv_cdf(power)
    return math.ceil(2 * p * (1 - p) * z * z / (delta * delta))


def paired_diff(a, b):
    n = len(a)
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / n
    var = sum((x - m) ** 2 for x in d) / (n - 1)
    se = math.sqrt(var / n)
    return (m, se, m / se if se > 0 else 0.0)


def unpaired_se(a, b):
    pa, pb = accuracy(a), accuracy(b)
    return math.sqrt(pa * (1 - pa) / len(a) + pb * (1 - pb) / len(b))


def _discordant(a, b):
    n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0)
    n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    return n10, n01


def mcnemar(a, b):
    n10, n01 = _discordant(a, b)
    if n10 + n01 == 0:
        return (0.0, 1.0)
    stat = (n10 - n01) ** 2 / (n10 + n01)
    return (stat, math.erfc(math.sqrt(stat / 2)))


def mcnemar_exact(a, b):
    n10, n01 = _discordant(a, b)
    m = n10 + n01
    if m == 0:
        return 1.0
    k = max(n10, n01)
    tail = sum(math.comb(m, j) for j in range(k, m + 1)) / 2 ** m
    return min(1.0, 2 * tail)


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def ngrams(tokens, n):
    return [tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]


def overlap_share(test_item, train_ngrams, n):
    grams = ngrams(words(test_item), n)
    if not grams:
        return 0.0
    return sum(1 for g in grams if g in train_ngrams) / len(grams)


def split_by_contamination(items, train_text, n, threshold):
    train = set(ngrams(words(train_text), n))
    clean, dirty = [], []
    for text, r in items:
        (dirty if overlap_share(text, train, n) >= threshold else clean).append(r)
    mean = lambda xs: sum(xs) / len(xs) if xs else float("nan")  # noqa: E731
    return (mean(clean), mean(dirty))


def family_error(alpha, m):
    return 1 - (1 - alpha) ** m


def bonferroni(pvalues, alpha):
    m = len(pvalues)
    return [p <= alpha / m for p in pvalues]


def benjamini_hochberg(pvalues, q):
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    k = 0
    for rank, i in enumerate(order, start=1):
        if pvalues[i] <= rank * q / m:
            k = rank
    keep = set(order[:k])
    return [i in keep for i in range(m)]


def selection_inflation(n_checkpoints, se):
    return se * math.sqrt(2 * math.log(n_checkpoints))


def eval_report(a, b, clusters, train_text, items, n=5, threshold=0.5):
    train = set(ngrams(words(train_text), n))
    clean = [i for i, t in enumerate(items) if overlap_share(t, train, n) < threshold]
    d, se, _ = paired_diff(a, b)
    return {
        "score_a": accuracy(a), "se_a": clustered_se(a, clusters),
        "score_b": accuracy(b), "se_b": clustered_se(b, clusters),
        "diff": d, "se_diff": se, "p_mcnemar": mcnemar(a, b)[1],
        "diff_clean": sum(a[i] - b[i] for i in clean) / len(clean) if clean else float("nan"),
    }


def make_clustered(n_passages, per, p, rho, seed):
    rng = random.Random(seed)
    k = 1 / rho - 1
    results, ids = [], []
    for g in range(n_passages):
        q = rng.betavariate(p * k, (1 - p) * k)
        for _ in range(per):
            results.append(1 if rng.random() < q else 0)
            ids.append(g)
    return results, ids


def make_paired(n, p_a, p_b, shared, seed):
    rng = random.Random(seed)
    a, b = [], []
    for _ in range(n):
        u = rng.random()
        v = u if rng.random() < shared else rng.random()
        a.append(1 if u < p_a else 0)
        b.append(1 if v < p_b else 0)
    return a, b


def from_table(n11, n10, n01, n00):
    a = [1] * n11 + [1] * n10 + [0] * n01 + [0] * n00
    b = [1] * n11 + [0] * n10 + [1] * n01 + [0] * n00
    return a, b
