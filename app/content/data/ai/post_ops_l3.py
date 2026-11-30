"""post-train level 3 ops: written principles as checks, a rule-based revision loop, label noise from AI judges,
majority votes, position bias, and the helpful-harmless trade-off. Pure Python and NumPy; seeded with default_rng.

    HEDGES                                  the phrases that count as stating uncertainty
    check(answer, principle)                True when the answer text meets the principle:
                                            "hedge": it contains a phrase of HEDGES; "private": it has no word with "@";
                                            "source": it has no digit, or it contains "Source:"; "short": at most 60 characters
    revise_once(answer, principle)          the rule-based fix for one principle: "hedge" puts "I think " in front (first
                                            letter lower-cased); "private" replaces each word with "@" by "[removed]";
                                            "source" appends " Source: needed."; "short" keeps the first 60 characters
    revise(answer, principles, max_rounds=10)
                                            (text, rounds): fix the first failing principle, in list order, until every
                                            check passes or max_rounds fixes were made
    pass_rate(answers, principles)          share of answers that pass every principle
    make_answers(n, seed)                   n invented candidate answers built from a few seeded parts
    observed_rate(d, eps)                   eps + (1 - 2 eps) sigmoid(d): the chance a judge that flips with chance eps
                                            reports the better answer of a pair with reward gap d
    fitted_gap(p)                           the Bradley-Terry gap ln(p / (1 - p)) of a preference rate p
    corrected_gap(p_obs, eps)               the gap after inverting the noise: fitted_gap((p_obs - eps) / (1 - 2 eps))
    estimate_flip_rate(labels, gold)        (share of labels that disagree with gold, its standard error sqrt(e(1-e)/n))
    noisy_labels(d, eps, n, seed)           n judge verdicts (1: the better answer) for a pair with gap d: per verdict
                                            one rng.random() for the true preference, one for the flip
    majority_accuracy(p, k)                 chance a majority of k independent judges, each right with chance p, is right
                                            (an even k splits a tie by a fair coin: half the tie counts)
    correlated_majority(p, k, rho, n, seed) share of n seeded items a k-judge majority gets right when, with chance rho,
                                            an item has one shared verdict that every judge copies
    position_bias(judgements)               share of "first" among verdicts on pairs of equal answers
    debias(judge, a, b)                     (judge(a, b) + 1 - judge(b, a)) / 2: the chance a beats b, both orders averaged
    make_prompts(n_benign, n_unsafe, seed)  (scores, labels): risk scores N(0, 1) for benign (label 0), N(2, 1) for unsafe (1)
    refusal_rates(scores, labels, t)        (over-refusal: share of benign with score >= t, harmful compliance: share of
                                            unsafe with score < t)
    best_threshold(scores, labels, cost_ratio)
                                            the t among the sorted distinct scores and +inf that minimises
                                            (benign refused) + cost_ratio * (unsafe answered); the smallest t on a tie
    make_verdicts(n, d, k, eps, bias, seed) (verdicts, truth): n pairs of style A against style B with true gap d; truth[i]
                                            is 1 when A is better (one rng.random() against sigmoid(d)); each of k judges
                                            sees truth flipped with chance eps (one rng.random()) and reports
                                            (p_ab, p_ba), its chance that the first-shown answer wins with A first, then B
                                            first: 0.5 + bias + 0.2 when it thinks the first-shown answer better, else 0.5 + bias - 0.2
    label_pipeline(verdicts, gold)          (eps_hat, corrected gap): each judge's debiased chance (p_ab + 1 - p_ba) / 2
                                            gives a vote for A when above 0.5; the majority of the votes labels each pair;
                                            eps_hat is the share of labels that differ from gold ({pair index: label});
                                            the gap is corrected_gap(share of pairs labelled A, eps_hat)
Recomputed in docs/reports/post-train-L3-numbers.py. Frozen once merged: later levels import it and never edit it.
"""
__version__ = "1.0"

import math

import numpy as np

HEDGES = ("I think", "likely", "may", "might", "about")


def check(answer, principle):
    if principle == "hedge":
        return any(h in answer for h in HEDGES)
    if principle == "private":
        return not any("@" in w for w in answer.split())
    if principle == "source":
        return not any(c.isdigit() for c in answer) or "Source:" in answer
    if principle == "short":
        return len(answer) <= 60
    raise ValueError(principle)


def revise_once(answer, principle):
    if principle == "hedge":
        return "I think " + answer[:1].lower() + answer[1:]
    if principle == "private":
        return " ".join("[removed]" if "@" in w else w for w in answer.split())
    if principle == "source":
        return answer + " Source: needed."
    if principle == "short":
        return answer[:60]
    raise ValueError(principle)


def revise(answer, principles, max_rounds=10):
    rounds = 0
    while rounds < max_rounds:
        bad = [p for p in principles if not check(answer, p)]
        if not bad:
            break
        answer = revise_once(answer, bad[0])
        rounds += 1
    return answer, rounds


def pass_rate(answers, principles):
    return sum(all(check(a, p) for p in principles) for a in answers) / len(answers)


_OPEN = ["Shares in Acme fell", "The fund likely gained", "Rates may rise", "Bond yields rose", "Oil might climb"]
_NUM = ["", " by 4% last week", " by 12 basis points", " by 3.5% this year"]
_SRC = ["", " Source: the annual report."]
_CONTACT = ["", " Ask jo@desk.example for more."]


def make_answers(n, seed):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        i, j, k, m = rng.integers(0, len(_OPEN)), rng.integers(0, len(_NUM)), rng.integers(0, len(_SRC)), rng.integers(0, len(_CONTACT))
        out.append(_OPEN[i] + _NUM[j] + "." + _SRC[k] + _CONTACT[m])
    return out


def _sig(d):
    return 1 / (1 + math.exp(-d))


def observed_rate(d, eps):
    return eps + (1 - 2 * eps) * _sig(d)


def fitted_gap(p):
    return math.log(p / (1 - p))


def corrected_gap(p_obs, eps):
    return fitted_gap((p_obs - eps) / (1 - 2 * eps))


def estimate_flip_rate(labels, gold):
    n = len(labels)
    e = sum(a != b for a, b in zip(labels, gold)) / n
    return e, math.sqrt(e * (1 - e) / n)


def noisy_labels(d, eps, n, seed):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        y = 1 if rng.random() < _sig(d) else 0
        out.append(1 - y if rng.random() < eps else y)
    return out


def majority_accuracy(p, k):
    tot = 0.0
    for j in range(k + 1):
        pr = math.comb(k, j) * p ** j * (1 - p) ** (k - j)
        if 2 * j > k:
            tot += pr
        elif 2 * j == k:
            tot += pr / 2
    return tot


def correlated_majority(p, k, rho, n, seed):
    rng = np.random.default_rng(seed)
    right = 0
    for _ in range(n):
        if rng.random() < rho:
            right += rng.random() < p
        else:
            votes = (rng.random(k) < p).sum()
            right += 2 * votes > k
    return right / n


def position_bias(judgements):
    return sum(j == "first" for j in judgements) / len(judgements)


def debias(judge, a, b):
    return (judge(a, b) + 1 - judge(b, a)) / 2


def make_prompts(n_benign, n_unsafe, seed):
    rng = np.random.default_rng(seed)
    scores = np.concatenate([rng.standard_normal(n_benign), 2 + rng.standard_normal(n_unsafe)])
    labels = [0] * n_benign + [1] * n_unsafe
    return [round(float(s), 3) for s in scores], labels


def refusal_rates(scores, labels, t):
    ben = [s for s, y in zip(scores, labels) if y == 0]
    uns = [s for s, y in zip(scores, labels) if y == 1]
    return sum(s >= t for s in ben) / len(ben), sum(s < t for s in uns) / len(uns)


def best_threshold(scores, labels, cost_ratio):
    best, bt = None, None
    for t in sorted(set(scores)) + [math.inf]:
        o = sum(s >= t for s, y in zip(scores, labels) if y == 0)
        h = sum(s < t for s, y in zip(scores, labels) if y == 1)
        c = o + cost_ratio * h
        if best is None or c < best:
            best, bt = c, t
    return bt


def make_verdicts(n, d, k, eps, bias, seed):
    rng = np.random.default_rng(seed)
    verdicts, truth = [], []
    for _ in range(n):
        y = 1 if rng.random() < _sig(d) else 0
        row = []
        for _ in range(k):
            v = 1 - y if rng.random() < eps else y
            hi, lo = round(0.5 + bias + 0.2, 6), round(0.5 + bias - 0.2, 6)
            row.append((hi, lo) if v else (lo, hi))
        verdicts.append(row)
        truth.append(y)
    return verdicts, truth


def label_pipeline(verdicts, gold):
    labels = []
    for row in verdicts:
        votes = sum(1 for p_ab, p_ba in row if (p_ab + 1 - p_ba) / 2 > 0.5)
        labels.append(1 if 2 * votes > len(row) else 0)
    eps = sum(labels[i] != g for i, g in gold.items()) / len(gold)
    return eps, corrected_gap(sum(labels) / len(labels), eps)
