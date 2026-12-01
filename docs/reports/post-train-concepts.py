"""Concept checks for the blind audit of `post-train` levels 1 to 4 (audit post-train-1-4, round 1).

Each check names the ledger rows it backs (docs/reports/audit-post-train-1-4-ledger.md). The script exits 0 only
when every check passes. The fix pass rewrote the three checks that failed on wrong content as the corrected claims: see the audit findings
(docs/reviews/audit-post-train-1-4.md). NOTE lines record content that is imprecise or misleading but not false as
stated; they print the measured figure and do not fail the run.

Run from the repo root, one BLAS thread:
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 <venv>/bin/python docs/reports/post-train-concepts.py
NumPy, SciPy and scikit-learn (the venv of docs/briefs/ai-wave-ao.md). About 40 s.
"""
import json
import math
import os
import sys

import warnings

import numpy as np

warnings.filterwarnings("ignore")
rng = np.random.default_rng(20261201)
FAILS, NOTES, N = [], [], 0
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def check(name, ok, detail=""):
    global N
    N += 1
    if not ok:
        FAILS.append(name)
    print(("ok   " if ok else "FAIL ") + name + ((" | " + detail) if detail else ""))


def note(name, detail):
    NOTES.append(name)
    print("NOTE " + name + " | " + detail)


def sig(x):
    return 1 / (1 + np.exp(-np.asarray(x, dtype=float)))


# ---------------------------------------------------------------- Level 1
U, A, E = 65, 66, 67


def run_mask(seq):
    mask, inside = [], False
    for t in seq:
        if inside:
            mask.append(1)
            if t == E:
                inside = False
        else:
            mask.append(0)
            if t == A:
                inside = True
    return mask


ids = [65, 32, 46, 63, 1, 52, 39, 51, 43, 12, 67, 66, 22, 59, 50, 47, 43, 58, 8, 67]
good = run_mask(ids[1:])
check("L1:mask correct mask is the reply and its END", [ids[k + 1] for k, m in enumerate(good) if m] == ids[12:])
# l3 s4 ex, l3 s5 mutant 0 symptom, review-1 i7 (key, whys, fb, ex), homework-1 i0 mutant 0 symptom, as corrected by
# the fix pass: "a mask built over the inputs ids[:-1] puts every 1 one place late: the first reply token is never
# trained"; review-1 i7 key "the reply from its second token to its END, but not the first reply token" (one turn).
bad = run_mask(ids[:-1])  # the mutant's own code
bad2 = [1 if 12 <= k <= 19 else 0 for k in range(20)][:-1]  # per-id membership, cut to the inputs
trained = [ids[k + 1] for k, m in enumerate(bad) if m]
check("L1:mask built over the inputs: every 1 one place late, the first reply token lost, END kept, ASST never a target "
      "(finding 1, corrected)", bad == [0] + good[:-1] and trained == ids[13:] and A not in trained and trained[-1] == E,
      "it trains on %s" % trained)
check("L1:mask both codings of the input-mask bug agree", bad == bad2)

# l4 s2: Adam's first step is eta * g / (|g| + eps)
def adam_first(g, eta=1.0, b1=0.9, b2=0.999, eps=1e-8):
    m, v = (1 - b1) * g, (1 - b2) * g * g
    return eta * (m / (1 - b1)) / (math.sqrt(v / (1 - b2)) + eps)


check("L1:adam first-step table (1.0000, 0.9999, 0.5)",
      abs(adam_first(0.5) - 1) < 1e-7 and round(adam_first(1e-4), 4) == 0.9999 and abs(adam_first(1e-8) - 0.5) < 1e-6)
check("L1:adam review-1 i9: 0.2 with g = -0.5 at 0.001 goes to 0.2010", round(0.2 - adam_first(-0.5, 0.001), 4) == 0.201)
check("L1:counts 5000*16*32, per target, epochs", 5000 * 16 * 32 == 2560000 and round(2560000 / 2306) == 1110
      and round(2560000 / 225000) == 11)
# l3 s9: a 0/1-weighted mean IS the unweighted mean over the kept rows (the option marked wrong is the same loss)
x = rng.normal(size=500)
w = (rng.random(500) < 0.2).astype(float)
check("L1:weights a 0/1-weighted loss equals the loss on the smaller data set (l3 s9 option 3 is also true; finding 6)",
      abs((w * x ** 2).sum() / w.sum() - (x[w == 1] ** 2).mean()) < 1e-12)

# ---------------------------------------------------------------- Level 2
check("L2:bt sigmoid values", [round(float(sig(d)), 4) for d in (-1, 0, 1, 2, 3, 0.5)] == [0.2689, 0.5, 0.7311, 0.8808, 0.9526, 0.6225])
check("L2:bt Elo 200 points is a gap of 1.1513 and 0.7597", round(200 * math.log(10) / 400, 4) == 1.1513
      and round(1 / (1 + 10 ** -0.5), 4) == 0.7597 and round(1 / 1.1, 4) == 0.9091)
W = np.array([[0, 7, 8, 9], [3, 0, 6, 8], [2, 4, 0, 6], [1, 2, 4, 0]], dtype=float)


def fit_bt(Wm, steps=5000, lr=0.01):
    s = np.zeros(len(Wm))
    for _ in range(steps):
        P = sig(s[:, None] - s[None, :])
        q = Wm * (1 - P)
        s = s + lr * (q.sum(1) - q.sum(0))
        s = s - s[0]
    return s


s = fit_bt(W)
check("L2:bt fitted scores (0, -0.8704, -1.4427, -2.0536)", np.allclose(s, [0, -0.8704, -1.4427, -2.0536], atol=1e-4))
P = sig(s[:, None] - s[None, :])
check("L2:bt at the MLE each model's expected wins equal its wins (Ford 1957)",
      np.allclose(((W + W.T) * P).sum(1), W.sum(1), atol=1e-4))
check("L2:bt a shift leaves every chance alone", np.allclose(sig((s + 5)[:, None] - (s + 5)[None, :]), P))
W5 = np.zeros((5, 5))
W5[:4, :4] = W
W5[4, :4] = 10
check("L2:bt an unbeaten model's score keeps rising (separation)", fit_bt(W5, 1000)[4] < fit_bt(W5, 10000)[4] < fit_bt(W5, 40000)[4])

# l6: the reward model on the course's pairs
D = json.load(open(os.path.join(ROOT, "app/content/data/ai/post-train-pairs.json")))
TR = np.array([np.subtract(a, b) for a, b in D["train"]])
TE = np.array([np.subtract(a, b) for a, b in D["test"]])
w_true = np.array(D["w_true"])


def fit_reward(Dm, lr=0.5, steps=500):
    w = np.zeros(Dm.shape[1])
    for _ in range(steps):
        w = w + lr * ((1 - sig(Dm @ w))[:, None] * Dm).mean(0)
    return w


def acc(w, Dm):
    m = Dm @ w
    return float(((m > 0) + 0.5 * (m == 0)).mean())


wf = fit_reward(TR)
check("L2:rm fitted weights (1.4147, 0.6587, -1.0185)", np.allclose(wf, [1.4147, 0.6587, -1.0185], atol=1e-4))
check("L2:rm accuracies: fitted 0.82 train, 0.73 test; true 0.74 test",
      round(acc(wf, TR), 2) == 0.82 and round(acc(wf, TE), 2) == 0.73 and round(acc(w_true, TE), 2) == 0.74)
a_true_train = acc(w_true, TR)
# l6 s6 (trap), review-2 i4: "the training pairs chose the weights, so they flatter the fit" explains 0.82 against 0.73.
# If that were the cause, the TRUE weights (which no pair chose) would score near 0.73 on the training pairs.
opt, gap_tt = [], []
for _ in range(400):
    X = rng.normal(size=(800, 2, 3))
    d = X[:, 0] - X[:, 1]
    flip = rng.random(800) > sig(d @ w_true)
    d[flip] *= -1
    wr = fit_reward(d[:300], steps=200)
    opt.append(acc(wr, d[:300]) - acc(wr, d[300:]))
    gap_tt.append(acc(w_true, d[:300]) - acc(w_true, d[300:400]))
note("L2:rm the 0.82 against 0.73 gap is mostly the draw of pairs, not the fit (finding 7)",
     "true weights score %.4f on the 300 training pairs; mean optimism of the fit over 400 redraws %.4f; "
     "sd of (true-weight accuracy on 300) - (on 100) is %.3f, so 0.09 is a %.1f-sd draw of two samples"
     % (a_true_train, np.mean(opt), np.std(gap_tt), (a_true_train - acc(w_true, TE)) / np.std(gap_tt)))
check("L2:rm the fit's own optimism on 300 pairs and 3 weights is under 0.02", 0 < np.mean(opt) < 0.02)
try:
    from sklearn.linear_model import LogisticRegression
    X2 = np.vstack([TR, -TR])
    y2 = np.r_[np.ones(len(TR)), np.zeros(len(TR))]
    c1 = LogisticRegression(fit_intercept=False).fit(X2, y2).coef_[0]
    c6 = LogisticRegression(fit_intercept=False, C=1e6).fit(X2, y2).coef_[0]
    check("L2:rm scikit-learn C = 1 gives (1.3832, 0.6454, -0.9966); C = 1e6 matches the unpenalised fit",
          np.allclose(c1, [1.3832, 0.6454, -0.9966], atol=2e-4) and np.allclose(c6, wf, atol=2e-4))
except ImportError:
    note("L2:rm scikit-learn not installed", "skipped")

ref = np.array([0.4, 0.3, 0.2, 0.1])
r = np.array([0.0, 1, 2, -1])


def pstar(beta, ref=ref, r=r):
    w = ref * np.exp(r / beta)
    return w / w.sum()


def kl(p, q):
    p, q = np.asarray(p), np.asarray(q)
    return float((p[p > 0] * np.log(p[p > 0] / q[p > 0])).sum())


def J(p, beta):
    return float(p @ r) - beta * kl(p, ref)


p1 = pstar(1)
check("L2:kl pi* at beta 1, reward, KL, objective = ln Z", np.allclose(p1, [0.1465, 0.2987, 0.5413, 0.0135], atol=5e-5)
      and round(float(p1 @ r), 4) == 1.3678 and round(kl(p1, ref), 4) == 0.3635
      and abs(J(p1, 1) - math.log((ref * np.exp(r)).sum())) < 1e-12 and round(J(p1, 1), 4) == 1.0043)
ok = True
for beta in (0.25, 0.5, 1, 2, 4):
    ps = pstar(beta)
    cand = rng.dirichlet(np.ones(4) * rng.choice([0.3, 1, 5]), size=20000)
    best = max(J(c, beta) for c in cand[:4000])
    near = ps + rng.normal(scale=0.01, size=(2000, 4))
    near = np.abs(near) / np.abs(near).sum(1, keepdims=True)
    ok &= best <= J(ps, beta) + 1e-12 and max(J(c, beta) for c in near) <= J(ps, beta) + 1e-12
    ok &= abs(J(ps, beta) - beta * math.log((ref * np.exp(r / beta)).sum())) < 1e-10
check("L2:kl no policy in 30,000 beats pi* at any beta; value beta ln Z", ok)
kls = [kl(pstar(b), ref) for b in (0.25, 0.5, 1, 2, 4)]
check("L2:kl a larger beta gives less KL and less reward; C at 0.25 is 0.9726; KL tends to ln 5",
      all(a > b for a, b in zip(kls, kls[1:])) and round(pstar(0.25)[2], 4) == 0.9726
      and abs(kl([0, 0, 1, 0], ref) - math.log(5)) < 1e-12 and kl(pstar(0.02), ref) > 1.609)
check("L2:kl a constant reward leaves pi* = pi_ref", np.allclose(pstar(1, r=np.ones(4)), ref))


def rlhf(beta, steps, lr, seed, baseline=True, batch=32):
    g = np.random.default_rng(seed)
    th = np.log(ref)
    for _ in range(steps):
        p = np.exp(th - th.max())
        p /= p.sum()
        a = g.choice(4, batch, p=p)
        R = r[a] - beta * np.log(p[a] / ref[a])
        adv = R - R.mean() if baseline else R
        th = th + lr * (adv[:, None] * (np.eye(4)[a] - p)).mean(0)
    p = np.exp(th - th.max())
    return p / p.sum()


e_b = [np.abs(rlhf(1.0, 2000, 0.1, s) - p1).max() for s in range(6)]
e_n = [np.abs(rlhf(1.0, 2000, 0.1, s, baseline=False) - p1).max() for s in range(6)]
check("L2:rlhf REINFORCE with the penalty in the reward lands on pi* (6 seeds, within 0.02)", max(e_b) < 0.02, "%s" % np.round(e_b, 4))
check("L2:rlhf without the baseline it still heads for pi*, more noisily", np.mean(e_n) < 0.08 and np.mean(e_n) > np.mean(e_b),
      "mean error %.4f against %.4f" % (np.mean(e_n), np.mean(e_b)))


def dpo(pairs, beta, steps=400, lr=10.0, refp=ref):
    lref = np.log(refp)
    th = lref.copy()
    C = np.zeros((4, 4))
    for w_, l_ in pairs:
        C[w_, l_] += 1
    for _ in range(steps):
        lp = th - np.log(np.exp(th).sum())
        h = lp - lref
        c = -beta * (1 - sig(beta * (h[:, None] - h[None, :]))) * C
        th = th - lr * (c.sum(1) - c.sum(0)) / len(pairs)
    p = np.exp(th - th.max())
    return p / p.sum()


def bt_pairs(n, g, weights=None):
    out = []
    for _ in range(n):
        i, j = g.choice(4, 2, replace=False, p=weights)
        out.append((i, j) if g.random() < sig(r[i] - r[j]) else (j, i))
    return out


g = np.random.default_rng(7)
big = bt_pairs(200000, g)
skew = bt_pairs(200000, g, weights=[0.1, 0.2, 0.3, 0.4])
check("L2:dpo with Bradley-Terry labels DPO's optimum is RLHF's pi* for the same beta (1 and 0.5), whatever the mix of pairs",
      np.abs(dpo(big, 1.0) - p1).max() < 0.01 and np.abs(dpo(skew, 1.0) - p1).max() < 0.01
      and np.abs(dpo(big, 0.5, steps=1500) - pstar(0.5)).max() < 0.01,
      "%s %s" % (np.round(dpo(big, 1.0), 4), np.round(dpo(big, 0.5, steps=1500), 4)))
runs = [dpo(bt_pairs(4000, g), 1.0)[2] for _ in range(12)]
check("L2:dpo 4,000 pairs scatter round pi*(C) = 0.5413 by sampling noise", abs(np.mean(runs) - 0.5413) < 0.01 and 0.002 < np.std(runs) < 0.03)
check("L2:dpo margin and loss by hand", round(0.1 * ((-12 + 14) - (-15 + 14.5)), 2) == 0.25
      and round(-math.log(float(sig(0.25))), 4) == 0.5759 and round(-math.log(float(sig(0.2))), 4) == 0.5981)

# ---------------------------------------------------------------- Level 3
HEDGES = ("I think", "likely", "may", "might", "about")


def chk(a, p):
    if p == "hedge":
        return any(h in a for h in HEDGES)
    if p == "private":
        return not any("@" in w_ for w_ in a.split())
    if p == "source":
        return not any(c.isdigit() for c in a) or "Source:" in a
    return len(a) <= 60


def fix(a, p):
    if p == "hedge":
        return "I think " + a[:1].lower() + a[1:]
    if p == "private":
        return " ".join("[removed]" if "@" in w_ else w_ for w_ in a.split())
    if p == "source":
        return a + " Source: needed."
    return a[:60]


def revise(a, ps, cap=10):
    k = 0
    while k < cap:
        bad_ = [p for p in ps if not chk(a, p)]
        if not bad_:
            break
        a, k = fix(a, bad_[0]), k + 1
    return a, k


t9 = "Source: the desk. Rates rose by 4%."
before = chk(t9, "source")
after = chk(fix(t9, "hedge"), "source")
# l9 s5 ex, as corrected: "Fixes can disturb one another: in test 9 the hedge fix lower-cases a leading "Source:"."
check("L3:revise the hedge fix lower-cases a leading 'Source:' and breaks source (finding 3, corrected)", before and not after,
      "%r -> %r" % (t9, fix(t9, "hedge")))
txt, k = revise("The fund likely gained by 4% last week, as the desk expected.", ["source", "short"])
check("L3:revise source against short cycles to the 10-round cap and ends breaking source", k == 10 and not chk(txt, "source"))
check("L3:revise independence product 0.1671", round(0.595 * 0.48 * 0.585, 4) == 0.1671)

n = 400000
for d_, eps in ((2.0, 0.2), (1.0, 0.1)):
    human = rng.random(n) < sig(d_)
    judge = np.where(rng.random(n) < eps, ~human, human)
    po = eps + (1 - 2 * eps) * float(sig(d_))
    check("L3:noise observed rate eps + (1 - 2 eps) sigma(d) at d = %g, eps = %g" % (d_, eps), abs(judge.mean() - po) < 0.004)
    q = (judge.mean() - eps) / (1 - 2 * eps)
    check("L3:noise the correction recovers the gap", abs(math.log(q / (1 - q)) - d_) < 0.05)
check("L3:noise attenuated gaps 0.9869 and 0.7761", round(math.log(0.7284782 / 0.2715218), 4) == 0.9869
      and round(math.log(0.6848469 / 0.3151531), 4) == 0.7761)
# l10 s6: the flip rate is estimated as the share of gold pairs where judge and people differ. That equals eps when the
# judge's verdict is the gold person's own verdict, flipped. With a gold label that is a second, independent human draw:
human = rng.random(n) < sig(2.0)
judge = np.where(rng.random(n) < 0.2, ~human, human)
gold2 = rng.random(n) < sig(2.0)
dis_same, dis_ind = float((judge != human).mean()), float((judge != gold2).mean())
check("L3:noise disagreement with the verdict the judge started from estimates eps", abs(dis_same - 0.2) < 0.004)
note("L3:noise disagreement with an independent human label is not eps (finding 9)",
     "gap 2, eps 0.2: disagreement %.3f, not 0.2; the correction then needs q = %.3f, above 1, and has no log-odds"
     % (dis_ind, (judge.mean() - dis_ind) / (1 - 2 * dis_ind)))


def maj(p, k):
    tot = 0.0
    for j in range(k + 1):
        pr = math.comb(k, j) * p ** j * (1 - p) ** (k - j)
        tot += pr if 2 * j > k else pr / 2 if 2 * j == k else 0
    return tot


check("L3:vote 0.784, 0.8369, 0.9012; review 0.6826; problems 0.8965", [round(maj(0.7, k), 4) for k in (3, 5, 9)] == [0.784, 0.8369, 0.9012]
      and round(maj(0.6, 5), 4) == 0.6826 and round(maj(0.75, 5), 4) == 0.8965)
check("L3:vote 2m judges with a coin for ties equal 2m - 1, for every p and m",
      all(abs(maj(p, 2 * m) - maj(p, 2 * m - 1)) < 1e-12 for p in (0.5, 0.55, 0.7, 0.93) for m in range(1, 12)))
check("L3:vote rises towards 1 for p above 0.5, falls for p below", maj(0.7, 201) > 0.999999 and maj(0.45, 201) < 0.1
      and all(maj(0.7, k + 2) > maj(0.7, k) for k in range(1, 60, 2)))
votes = rng.random((300000, 9)) < 0.7
shared = rng.random(300000) < 0.5
votes[shared] = votes[shared][:, :1]
check("L3:vote 9 judges sharing one verdict on half the items reach about 0.80", abs((votes.sum(1) > 4.5).mean() - (0.5 * 0.7 + 0.5 * maj(0.7, 9))) < 0.004
      and round(0.9 * 0.7 + 0.1 * maj(0.7, 9), 2) == 0.72)
p_true = rng.uniform(0.2, 0.8, 1000)
check("L3:debias a pull that adds the same amount to the chance in both orders cancels exactly",
      np.allclose(((p_true + 0.15) + 1 - ((1 - p_true) + 0.15)) / 2, p_true))
lg = 2.0
deb = (float(sig(lg + 1)) + 1 - float(sig(-lg + 1))) / 2
note("L3:debias a pull that adds to the log-odds does not cancel off the 50:50 point (finding 10)",
     "true chance %.4f, slot pull of 1 in log-odds in both orders, swap-and-average gives %.4f; equal answers give %.4f"
     % (float(sig(lg)), deb, (float(sig(1)) + 1 - float(sig(1))) / 2))
ok = True
for _ in range(300):
    sc = np.round(np.r_[rng.normal(0, 1, 60), rng.normal(2, 1, 20)], 2)
    lab = np.r_[np.zeros(60), np.ones(20)]

    def best_t(c):
        best, bt = None, None
        for t in sorted(set(sc)) + [math.inf]:
            cost = ((sc >= t) & (lab == 0)).sum() + c * ((sc < t) & (lab == 1)).sum()
            if best is None or cost < best:
                best, bt = cost, t
        return bt

    ts = [best_t(c) for c in (0.5, 1, 2, 5, 10)]
    ok &= all(a >= b for a, b in zip(ts, ts[1:]))
check("L3:threshold a larger cost ratio never raises the best threshold (300 random sets)", ok)

# ---------------------------------------------------------------- Level 4
sc = (rng.random((40000, 500)) < 0.8).mean(1)
check("L4:se sd of a 500-question score at 0.8 is 0.0179", abs(sc.std() - 0.0179) < 0.0004)
# l13 s3 ex: "Scores in that band are what the same model could get on another draw of 500 questions."
a1, a2 = sc[:20000], sc[20000:]
hw = 1.96 * np.sqrt(a1 * (1 - a1) / 500)
cover_true = float((np.abs(a1 - 0.8) <= hw).mean())
cover_next = float((np.abs(a2 - a1) <= hw).mean())
check("L4:ci the 95% interval covers the true accuracy about 0.95 of the time", abs(cover_true - 0.95) < 0.01, "%.3f" % cover_true)
note("L4:ci a second draw's score lands inside the first draw's 95% interval about 0.83 of the time, not 0.95 (finding 4)",
     "measured %.3f over 20,000 pairs of draws (theory: P(|Z| < 1.96 / sqrt 2) = %.3f)"
     % (cover_next, math.erf(1.96 / 2)))
G_, m_, rho = 50, 10, 0.3
p_ = 0.8
a_, b_ = p_ * (1 - rho) / rho, (1 - p_) * (1 - rho) / rho
pg = rng.beta(a_, b_, size=(20000, G_))
y = rng.random((20000, G_, m_)) < pg[:, :, None]
sd_cl = y.mean((1, 2)).std()
check("L4:cluster 10 a passage at correlation 0.3 inflate the sd by sqrt(3.7) = 1.92", abs(sd_cl / math.sqrt(0.16 / 500) - math.sqrt(3.7)) < 0.04,
      "%.3f" % (sd_cl / math.sqrt(0.16 / 500)))
yy = y[:3000].astype(float)
ph = yy.mean((1, 2))
cse = np.sqrt((((yy - ph[:, None, None]).sum(2)) ** 2).sum(1)) / 500
check("L4:cluster the clustered formula tracks the true sd (within 5%)", abs(cse.mean() / sd_cl - 1) < 0.05, "%.3f" % (cse.mean() / sd_cl))
from statistics import NormalDist
nd = NormalDist()
nq = math.ceil(2 * 0.16 * (nd.inv_cdf(0.975) + nd.inv_cdf(0.8)) ** 2 / 0.02 ** 2)
xa = rng.binomial(nq, 0.81, 40000) / nq
xb = rng.binomial(nq, 0.79, 40000) / nq
z = (xa - xb) / np.sqrt(xa * (1 - xa) / nq + xb * (1 - xb) / nq)
check("L4:power 6,280 questions each give power 0.8 for a gain of 0.02 near 0.8", nq == 6280 and abs((np.abs(z) > 1.96).mean() - 0.8) < 0.01,
      "%.3f" % (np.abs(z) > 1.96).mean())
lo = (0.985 + 1.96 ** 2 / 400) / (1 + 1.96 ** 2 / 200)
hwid = 1.96 * math.sqrt(0.985 * 0.015 / 200 + 1.96 ** 2 / 160000) / (1 + 1.96 ** 2 / 200)
check("L4:wilson 197 of 200 gives 0.9568 to 0.9949", round(lo - hwid, 4) == 0.9568 and round(lo + hwid, 4) == 0.9949)
from scipy import stats
pex = 2 * stats.binom.sf(139, 250, 0.5)
note("L4:hit 140 of 250: 'one time in seventeen' is the normal figure (finding 12)",
     "normal two-sided p %.4f (1 in %.1f); exact binomial %.4f (1 in %.1f)" % (math.erfc(1.897367 / math.sqrt(2)), 1 / math.erfc(1.897367 / math.sqrt(2)), pex, 1 / pex))

# l14: paired against independent
A_ = np.r_[np.ones(760), np.ones(60), np.zeros(40), np.zeros(140)]
B_ = np.r_[np.ones(760), np.zeros(60), np.ones(40), np.zeros(140)]
d_ = A_ - B_
se_p = d_.std(ddof=1) / math.sqrt(1000)
se_i = math.sqrt(0.82 * 0.18 / 1000 + 0.8 * 0.2 / 1000)
check("L4:paired SE 0.00998, z 2.00; independent 0.01754, z 1.14; McNemar 4.0, p 0.0455; exact 0.0569",
      round(se_p, 5) == 0.00998 and round(0.02 / se_p, 2) == 2.0 and round(se_i, 5) == 0.01754 and round(0.02 / se_i, 2) == 1.14
      and round(math.erfc(math.sqrt(2)), 4) == 0.0455 and round(2 * stats.binom.sf(59, 100, 0.5), 4) == 0.0569)
diff = rng.normal(0, 1.5, size=(4000, 1000))
pa = sig(1.6 - diff)
ya = rng.random(pa.shape) < pa
yb = rng.random(pa.shape) < pa
dd = ya.astype(float) - yb
zp = dd.mean(1) / (dd.std(1, ddof=1) / math.sqrt(1000))
pA, pB = ya.mean(1), yb.mean(1)
zi = (pA - pB) / np.sqrt(pA * (1 - pA) / 1000 + pB * (1 - pB) / 1000)
check("L4:paired with shared question difficulty and no true gap, the paired z rejects about 5%; the independent z far less",
      abs((np.abs(zp) > 1.96).mean() - 0.05) < 0.012 and (np.abs(zi) > 1.96).mean() < 0.03,
      "paired %.3f, independent %.3f" % ((np.abs(zp) > 1.96).mean(), (np.abs(zi) > 1.96).mean()))
n10, n01 = (dd == 1).sum(1), (dd == -1).sum(1)
mc = (n10 - n01) ** 2 / (n10 + n01)
check("L4:paired McNemar's statistic M and the paired z are one test: z^2 = M (n - 1) / (n - M)", np.allclose(mc * 999 / (1000 - mc), zp ** 2))
runs5 = np.array([0.818, 0.824, 0.815, 0.826, 0.817])
check("L4:runs sd 0.0047 and SE of the mean 0.0021", round(runs5.std(ddof=1), 4) == 0.0047 and round(runs5.std(ddof=1) / math.sqrt(5), 4) == 0.0021)

# l15
def words(t):
    import re
    return re.findall(r"[a-z0-9]+", t.lower())


def grams(ws, k):
    return [tuple(ws[i:i + k]) for i in range(len(ws) - k + 1)]


def share(item, train, k):
    gset = set()
    for t in train:
        gset |= set(grams(words(t), k))
    gi = grams(words(item), k)
    return sum(x in gset for x in gi) / len(gi) if gi else 0.0


Q = "the quarterly report shows revenue rose eight per cent while costs fell"
T = ["analysts said the quarterly report shows revenue rose eight per cent in the period"]
check("L4:ngram 0.70, 0.625, 0.40 at n = 3, 5, 8", [share(Q, T, k) for k in (3, 5, 8)] == [0.7, 0.625, 0.4])
Q2 = "the board approved a buyback in the period"
T2 = ["in the period", "the board approved the plan", "a share buyback"]
sh = {k: share(Q2, T2, k) for k in (1, 2, 3, 4, 5)}
check("L4:ngram the unseen question scores 1.00, 0.57, 0.33 at n = 1, 2, 3", round(sh[1], 2) == 1.0 and round(sh[2], 2) == 0.57 and round(sh[3], 2) == 0.33)
# l15 s4 ex, as corrected: "this one is clean only from n = 4 up"
check("L4:ngram the unseen question is clean only from n = 4 up (finding 5, corrected)", sh[3] > 0 and sh[4] == 0 and sh[5] == 0,
      "shares %s at n = 1 to 5" % [round(sh[k], 2) for k in (1, 2, 3, 4, 5)])
check("L4:sample 0.99^50 = 0.6050 and 0.95^20 = 0.3585", round(0.99 ** 50, 4) == 0.605 and round(0.95 ** 20, 4) == 0.3585)

# l16
pv = rng.random((200000, 20))
check("L4:family 20 independent tests at 5% give a false alarm 0.6415 of the time; Bonferroni holds it under 0.05",
      abs((pv < 0.05).any(1).mean() - 0.6415) < 0.004 and (pv < 0.0025).any(1).mean() < 0.05)
check("L4:family Bonferroni bars 2.81 (10 tests), 3.02 (20), 2.94 (15)", [round(nd.inv_cdf(1 - 0.025 / k), 2) for k in (10, 20, 15)] == [2.81, 3.02, 2.94])


def bh(p, q):
    m = len(p)
    o = np.argsort(p)
    k = 0
    for rank, i in enumerate(o, 1):
        if p[i] <= rank * q / m:
            k = rank
    keep = np.zeros(m, bool)
    keep[o[:k]] = True
    return keep


check("L4:bh the 8 p-values keep 3 at q = 0.1 and 1 at 0.05; review-4's six keep 3",
      bh(np.array([0.2, 0.004, 0.9, 0.035, 0.6, 0.03, 0.7, 0.5]), 0.1).sum() == 3
      and bh(np.array([0.2, 0.004, 0.9, 0.035, 0.6, 0.03, 0.7, 0.5]), 0.05).sum() == 1
      and bh(np.array([0.001, 0.012, 0.02, 0.04, 0.3, 0.8]), 0.05).sum() == 3)
fdp = []
for _ in range(20000):
    zz = rng.normal(size=20)
    zz[:5] += 3.0
    p = np.array([math.erfc(abs(v) / math.sqrt(2)) for v in zz])
    kp = bh(p, 0.1)
    fdp.append(kp[5:].sum() / max(kp.sum(), 1))
fdp = np.array(fdp)
check("L4:bh with independent tests the mean share of false alarms is at most q (0.1 x 15/20 = 0.075)", abs(fdp.mean() - 0.075) < 0.006, "%.4f" % fdp.mean())
note("L4:bh the bound is on the average share, not on each release's share (finding 8)",
     "share above q = 0.1 in %.3f of 20,000 independent releases; largest %.2f" % ((fdp > 0.1).mean(), fdp.max()))
q_ = 0.1
u = rng.random(400000)
v = np.where(u < q_ / 2, u + q_, np.where(u < q_, 1.5 * q_ - u, np.where(u < 1.5 * q_, u - q_, u)))
rej = (np.minimum(u, v) <= q_ / 2) | (np.maximum(u, v) <= q_)
note("L4:bh under dependence the promise can fail (finding 8)",
     "two true nulls with uniform p-values, coupled: Benjamini-Hochberg at q = 0.1 makes a false discovery %.4f of the "
     "time (1.5 q; Benjamini and Yekutieli 2001); Bonferroni on the same pair: %.4f" % (rej.mean(), (np.minimum(u, v) <= q_ / 2).mean()))
for Nn in (20, 50, 200):
    mx = rng.normal(size=(100000 if Nn < 200 else 30000, Nn)).max(1)
    bound = math.sqrt(2 * math.log(Nn))
    check("L4:max the mean of the best of %d is under sqrt(2 ln N)" % Nn, mx.mean() < bound, "%.3f against %.3f" % (mx.mean(), bound))
    note("L4:max best of %d: 'rarely more than', 'at most about' sqrt(2 ln N) (finding 11)" % Nn,
         "mean %.3f, bound %.3f; the best is above the bound in %.3f of draws" % (mx.mean(), bound, (mx > bound).mean()))
check("L4:max 0.0158 sqrt(2 ln 20) = 0.0387; sqrt(2 ln 200) / 2 = 1.63; 0.012 sqrt(2 ln 50) = 0.0336",
      round(0.0158 * math.sqrt(2 * math.log(20)), 4) == 0.0387 and round(math.sqrt(2 * math.log(200)) / 2, 2) == 1.63
      and round(0.012 * math.sqrt(2 * math.log(50)), 4) == 0.0336)
check("L4:copies five tests that always agree, each at 0.01, give a false alarm 0.01 of the time", abs((rng.random(400000) < 0.01).mean() - 0.01) < 0.001)

# homework-4 i0: the report clusters each score's error but not the gap's. When the two models differ by passage,
# the per-question differences cluster too.
Gp, mp = 60, 5
tA = rng.normal(0, 1.0, size=(6000, Gp, 1))
tB = rng.normal(0, 1.0, size=(6000, Gp, 1))
common = rng.normal(0, 1.0, size=(6000, Gp, 1))
ya = rng.random((6000, Gp, mp)) < sig(1.0 + common + tA)
yb = rng.random((6000, Gp, mp)) < sig(1.0 + common + tB)
dq = ya.astype(float) - yb
true_sd = dq.mean((1, 2)).std()
naive = (dq.reshape(6000, -1).std(1, ddof=1) / math.sqrt(Gp * mp)).mean()
dm = dq.mean((1, 2))
clus = (np.sqrt(((dq - dm[:, None, None]).sum(2) ** 2).sum(1)) / (Gp * mp)).mean()
zn = dm / (dq.reshape(6000, -1).std(1, ddof=1) / math.sqrt(Gp * mp))
note("HW4:report an unclustered paired error on passage questions (finding 13)",
     "models that differ by passage, no true gap: sd of the gap %.4f, unclustered paired SE %.4f, clustered %.4f; "
     "the unclustered paired z rejects %.3f of the time at 5%%" % (true_sd, naive, clus, (np.abs(zn) > 1.96).mean()))
check("HW4:report the clustered formula on the differences tracks the gap's sd (within 6%)", abs(clus / true_sd - 1) < 0.06)

print("\n%d checks, %d failing, %d notes" % (N, len(FAILS), len(NOTES)))
for f in FAILS:
    print("  failing: " + f)
sys.exit(1 if FAILS else 0)
