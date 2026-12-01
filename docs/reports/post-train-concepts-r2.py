"""Concept checks for the round 2 blind audit of post-train L1 to L4 (docs/reviews/audit-post-train-1-4-r2.md).

Every empirical or statistical claim the ledger marks "sim Cn" is recomputed here, by exact enumeration where one exists
and by Monte Carlo otherwise, with enough replications to separate the claim from its negation.

Run with the venv Python and one BLAS thread, from anywhere:
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 <venv>/bin/python docs/reports/post-train-concepts-r2.py
Exit 0 means every simulated claim behaves as the content says. A check that fails because the content is wrong stays
failing. At the audit commit finding 1 failed three C1 lines (exit 1); the fix pass rewrote those checks, and the NOTE
lines that supported the other findings, as checks of the corrected sentences, so the script exits 0 on the fixed text.
Lines marked NOTE report a figure without testing a sentence.
"""
import json
import math
import os
import re
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "..", "..", "app")
DATA = os.path.join(APP, "content", "data", "ai")
COURSE = os.path.join(APP, "content", "courses", "post-train")
sys.path.insert(0, DATA)

FAILS = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + (" | " + detail if detail else ""))
    if not ok:
        FAILS.append(name)


def note(name, detail):
    print("NOTE " + name + " | " + detail)


def sig(z):
    return 1.0 / (1.0 + np.exp(-np.asarray(z, dtype=float)))


def lesson(name):
    return json.load(open(os.path.join(COURSE, name + ".json")))


# ---------------------------------------------------------------- C1: l1 next-character chances on the base model
def c1():
    import gpt_ops_l2 as G
    W = G.read_weights(os.path.join(DATA, "gpt-w-embed.json"), os.path.join(DATA, "gpt-w-block0.json"))
    for prompt in ["QUESTION: what is thy name?\n", "Who art thou?\n", "Tell me thy name.\n"]:
        z = G.forward_logits(W, np.array(G.encode(prompt)))[-1]
        p = np.exp(z - z.max())
        p /= p.sum()
        nl = p[G.VOCAB.index("\n")]
        caps = sum(p[G.VOCAB.index(c)] for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        top5 = [G.VOCAB[i] for i in np.argsort(-p)[:5]]
        check("C1 new line 0.76 to 0.80 after %r" % prompt[:12], 0.755 <= nl <= 0.805, "%.4f" % nl)
        shown = sum(p[G.VOCAB.index(c)] for c in "WAHT")
        check("C1 the four capitals on the canvas (W, A, H, T) together under a tenth", shown < 0.1, "%.4f" % shown)
        check("C1 all 26 capitals together take about a fifth (finding 1, fixed)", 0.15 <= caps <= 0.25 and round(caps, 1) == 0.2, "%.4f" % caps)
        check("C1 the line names four capitals shown and all 26", "The four capitals shown get under a tenth between them, and all 26 about a fifth."
              in lesson("l1-base-or-assistant")["screens"][1]["widget"]["options"][1]["why"] and len([c for c in G.VOCAB if c.isupper()]) == 26)
        check("C1 space not among the five likeliest", " " not in top5, repr(top5))
    return W


# ---------------------------------------------------------------- C2: l2 resize (18,212 numbers, loss barely moves)
def c2(W):
    import gpt_ops_l2 as G
    import gpt_ops_l3 as G3
    from post_ops_l1 import resize_embeddings
    W2 = resize_embeddings(W, 3, 0)
    check("C2 18,017 numbers at 65 ids", sum(v.size for v in W.values()) == 18017)
    check("C2 18,212 numbers at 68 ids", sum(v.size for v in W2.values()) == 18212)
    text = open(os.path.join(DATA, "tiny-shakespeare.txt")).read()[225000:]
    ids = G.encode(text[:5000])
    a, b = G3.eval_loss(W, ids), G3.eval_loss(W2, ids)
    check("C2 resizing raises plain-text loss by under 0.005 nats", 0 < b - a < 0.005, "%.4f -> %.4f" % (a, b))
    check("C2 the stated 1.6898 and 1.6922", abs(a - 1.6898) < 6e-4 and abs(b - 1.6922) < 6e-4, "%.4f %.4f" % (a, b))
    # l3: the masked loss of one reply after three different questions (finding 10)
    from post_ops_l1 import apply_template, loss_mask, masked_loss
    S = G.read_weights(os.path.join(DATA, "post-train-w-sft-embed.json"), os.path.join(DATA, "post-train-w-sft-block0.json"))
    vals = []
    for qn in ["Who is Romeo?", "Who is Pistol?", "Speak."]:
        ids = apply_template([{"role": "user", "content": qn}, {"role": "assistant", "content": "I know Romeo."}])
        vals.append(masked_loss(S, ids, loss_mask(ids)))
    check("C2 the first is homework-1's 0.9070", abs(vals[0] - 0.9070) < 5e-5)
    marks = [sum(loss_mask(apply_template([{"role": "user", "content": qn}, {"role": "assistant", "content": "I know Romeo."}])))
             for qn in ["Who is Romeo?", "Who is Pistol?", "Speak."]]
    check("C2 finding 10, fixed: same 14 marked targets, yet the question's content moves the masked loss (only its length drops out)",
          marks == [14, 14, 14] and max(vals) - min(vals) > 0.2, "%s" % np.round(vals, 4))
    l3 = lesson("l3-loss-masking")
    check("C2 l3 no longer says only the reply decides the loss", "only the reply decides" not in json.dumps(l3) and "whatever the question" not in json.dumps(l3))


# ---------------------------------------------------------------- C3: l4 Adam's first step
def c3():
    import gpt_ops_l3 as G3
    for g in [0.5, 1e-4, 1e-8, -0.5]:
        w = {"x": np.array([0.2])}
        st = G3.adam_init(w)
        new = G3.adam_update(w, {"x": np.array([g])}, st, 0.001)["x"][0]
        want = 0.2 - 0.001 * g / (abs(g) + 1e-8)
        check("C3 Adam first step is lr g / (|g| + eps), g = %g" % g, abs(new - want) < 1e-12, "%.10f" % new)


# ---------------------------------------------------------------- C4: l5 Bradley-Terry
def c4():
    wins = np.array([[0, 7, 8, 9], [3, 0, 6, 8], [2, 4, 0, 6], [1, 2, 4, 0]], dtype=float)

    def ll(s):
        return sum(wins[i, j] * math.log(sig(s[i] - s[j])) for i in range(4) for j in range(4) if i != j)

    def grad(s):
        P = sig(s[:, None] - s[None, :])
        return (wins * (1 - P)).sum(1) - (wins * (1 - P)).sum(0)

    s = np.zeros(4)
    for _ in range(200000):
        s = s + 0.01 * grad(s)
        s = s - s[0]
    check("C4 ML scores (0, -0.8704, -1.4427, -2.0536)", np.allclose(s, [0, -0.8704, -1.4427, -2.0536], atol=6e-5), str(np.round(s, 4)))
    check("C4 gradient is zero there", np.abs(grad(s)).max() < 1e-8)
    t = np.array([0.3, -0.2, 0.1, -0.7])
    fd = np.array([(ll(t + 1e-6 * np.eye(4)[i]) - ll(t - 1e-6 * np.eye(4)[i])) / 2e-6 for i in range(4)])
    check("C4 stated gradient matches a finite difference", np.allclose(fd, grad(t), atol=1e-5))
    check("C4 a shift by 5 leaves the likelihood unchanged", abs(ll(s) - ll(s + 5)) < 1e-9)
    # a fifth model that won all 40 games: its score keeps rising
    w5 = np.zeros((5, 5))
    w5[:4, :4] = wins
    w5[4, :4] = 10
    s5, track = np.zeros(5), []
    for step in range(1, 100001):
        P = sig(s5[:, None] - s5[None, :])
        s5 = s5 + 0.01 * ((w5 * (1 - P)).sum(1) - (w5 * (1 - P)).sum(0))
        s5 = s5 - s5[0]
        if step in (1000, 10000, 100000):
            track.append(s5[4])
    check("C4 unbeaten model's score still rising at 1,000, 10,000, 100,000 steps", track[0] < track[1] < track[2], str(np.round(track, 2)))
    check("C4 sigma(0.8704) = 0.7048 and Elo 200 = 0.7597", abs(sig(0.8704) - 0.7048) < 5e-5 and abs(1 / (1 + 10 ** -0.5) - 0.7597) < 5e-5)


# ---------------------------------------------------------------- C5: l6 reward model
def c5():
    from sklearn.linear_model import LogisticRegression
    d = json.load(open(os.path.join(DATA, "post-train-pairs.json")))
    D = np.array([np.subtract(a, b) for a, b in d["train"]], dtype=float)
    T = np.array([np.subtract(a, b) for a, b in d["test"]], dtype=float)
    w, hist = np.zeros(3), {}
    for step in range(1, 501):
        w = w + 0.5 * ((1 - sig(D @ w))[:, None] * D).mean(0)
        hist[step] = w.copy()
    check("C5 fitted weights (1.4147, 0.6587, -1.0185)", np.allclose(w, [1.4147, 0.6587, -1.0185], atol=6e-5), str(np.round(w, 4)))
    check("C5 weights within 0.16 of the true (1.5, 0.5, -1)", np.abs(w - [1.5, 0.5, -1]).max() <= 0.16)
    check("C5 gradient ascent had stopped moving well before step 500", np.abs(hist[500] - hist[300]).max() < 1e-4, "%.1e" % np.abs(hist[500] - hist[300]).max())
    true = np.array([1.5, 0.5, -1.0])
    acc = lambda v, X: float(((X @ v > 0) + 0.5 * (X @ v == 0)).mean())
    got = (acc(w, D), acc(w, T), acc(true, D), acc(true, T))
    check("C5 accuracies 0.82 / 0.73 fitted and 0.80 / 0.74 true", np.allclose(np.round(got, 2), [0.82, 0.73, 0.80, 0.74]), str(np.round(got, 4)))
    X, y = np.vstack([D, -D]), np.r_[np.ones(len(D)), np.zeros(len(D))]
    sk = LogisticRegression(fit_intercept=False).fit(X, y).coef_[0]
    check("C5 scikit-learn default gives (1.3832, 0.6454, -0.9966)", np.allclose(sk, [1.3832, 0.6454, -0.9966], atol=2e-4), str(np.round(sk, 4)))
    check("C5 the default penalty shrinks every weight", bool(np.all(np.abs(sk) < np.abs(w))))
    big = LogisticRegression(fit_intercept=False, C=1e6, tol=1e-10, max_iter=1000).fit(X, y).coef_[0]
    check("C5 C = 1e6 matches the unpenalised fit to 4 places", np.abs(big - w).max() < 5e-5, "%.1e" % np.abs(big - w).max())
    # Bayes accuracy of the true weights on fresh pairs from the same generator
    rng = np.random.default_rng(1)
    dd = rng.standard_normal((400000, 3)) - rng.standard_normal((400000, 3))
    m = dd @ true
    lab = rng.random(400000) < sig(m)
    bayes = np.mean((m > 0) == lab)
    check("C5 noisy labels cap accuracy well below 1", 0.6 < bayes < 0.9, "%.4f" % bayes)
    se = math.sqrt(bayes * (1 - bayes) / 100)
    check("C5 finding 4, fixed: over many pairs the true weights score about 0.82; on 100 pairs SE about 0.04",
          round(bayes, 2) == 0.82 and round(se, 2) == 0.04, "%.4f, SE %.4f" % (bayes, se))


# ---------------------------------------------------------------- C6: l7 the KL-penalised optimum
def c6():
    ref, r = np.array([0.4, 0.3, 0.2, 0.1]), np.array([0.0, 1.0, 2.0, -1.0])
    kl = lambda p, q: float(np.sum(p * np.log(p / q)))

    def opt(beta):
        w = ref * np.exp(r / beta)
        return w / w.sum(), w.sum()

    rows = {0.25: (1.9720, 1.4695), 0.5: (1.7744, 0.9424), 1: (1.3678, 0.3635), 2: (1.0149, 0.1027), 4: (0.8105, 0.0263)}
    for beta, (er, k) in rows.items():
        p, Z = opt(beta)
        check("C6 beta %g: reward %.4f, KL %.4f" % (beta, er, k), abs(p @ r - er) < 6e-5 and abs(kl(p, ref) - k) < 6e-5)
        check("C6 beta %g: objective equals beta ln Z" % beta, abs(p @ r - beta * kl(p, ref) - beta * math.log(Z)) < 1e-12)
    p1, Z1 = opt(1)
    check("C6 pi* at beta 1 and Z = 2.7301", np.allclose(p1, [0.1465, 0.2987, 0.5413, 0.0135], atol=6e-5) and abs(Z1 - 2.7301) < 6e-5)
    check("C6 reverse KL slip 0.4043", abs(kl(ref, p1) - 0.4043) < 6e-5, "%.4f" % kl(ref, p1))
    p2, _ = opt(2)
    check("C6 beta 2: pi*(C) 0.3627, reverse KL 0.1047", abs(p2[2] - 0.3627) < 6e-5 and abs(kl(ref, p2) - 0.1047) < 6e-5)
    # pi* is the maximiser: no random policy beats it, and gradient ascent on logits lands on it
    rng = np.random.default_rng(0)
    J = lambda p, b: p @ r - b * kl(p, ref)
    best = max(J(q, 1.0) for q in rng.dirichlet(np.ones(4), 200000))
    check("C6 no random policy beats pi* at beta 1", best <= J(p1, 1.0) + 1e-12, "%.4f <= %.4f" % (best, J(p1, 1.0)))
    ks = [kl(opt(b)[0], ref) for b in np.linspace(0.05, 10, 400)]
    check("C6 KL of the optimum falls as beta rises", all(a > b for a, b in zip(ks, ks[1:])))
    check("C6 beta to 0: KL tends to ln 5", abs(kl(opt(0.02)[0], ref) - math.log(5)) < 1e-3)
    p05 = opt(0.5)[0]
    check("C6 halving beta buys 0.4065 reward for 0.5788 nats", abs((p05 @ r - p1 @ r) - 0.4065) < 1e-4 and abs(kl(p05, ref) - kl(p1, ref) - 0.5788) < 1e-4,
          "%.5f %.5f" % (p05 @ r - p1 @ r, kl(p05, ref) - kl(p1, ref)))
    # the bound behind "limits total drift": beta KL(pi*||ref) <= max r - E_ref r
    check("C6 beta KL(pi*||ref) <= r_max - E_ref[r] on a grid", all(b * kl(opt(b)[0], ref) <= 2 - 0.6 + 1e-12 for b in np.linspace(0.05, 10, 400)))
    # REINFORCE gradient estimate with and without the batch-mean baseline at theta = ln(ref)
    def est(baseline, reps=20000, batch=32):
        a = rng.choice(4, (reps, batch), p=ref)
        R = r[a] - 1.0 * np.log(ref[a] / ref[a])
        adv = R - R.mean(1, keepdims=True) if baseline else R
        return (adv[:, :, None] * (np.eye(4)[a] - ref)).mean(1)
    g1, g0 = est(True), est(False)
    exact = ref * (r - ref @ r)
    check("C6 both estimators point along the exact gradient", np.allclose(g0.mean(0), exact, atol=0.01) and np.allclose(g1.mean(0) * 32 / 31, exact, atol=0.01))
    check("C6 the baseline cuts the gradient noise", g1.var(0).sum() < 0.8 * g0.var(0).sum(), "variance ratio %.2f" % (g1.var(0).sum() / g0.var(0).sum()))
    # problems-2: two replies
    pa = sig(3.0)
    check("C6 problems-2: pi*(a) = sigma(3), KL 0.5023", abs(pa * math.log(pa / 0.5) + (1 - pa) * math.log((1 - pa) / 0.5) - 0.5023) < 6e-5)


# ---------------------------------------------------------------- C7: l8 DPO
def c7():
    ref, r = np.array([0.4, 0.3, 0.2, 0.1]), np.array([0.0, 1.0, 2.0, -1.0])
    lref = np.log(ref)
    C = sig(r[:, None] - r[None, :])            # expected share of verdicts i over j, uniform pairs
    np.fill_diagonal(C, 0)

    def run(beta, use_ref, start):
        th = np.log(np.asarray(start, dtype=float))
        for _ in range(60000):
            lp = th - np.log(np.exp(th).sum())
            h = lp - lref if use_ref else lp
            c = -beta * (1 - sig(beta * (h[:, None] - h[None, :]))) * C
            th = th - 2.0 * (c.sum(1) - c.sum(0)) / C.sum()
        p = np.exp(th - th.max())
        return p / p.sum()

    for beta in (0.5, 1.0, 2.0):
        star = ref * np.exp(r / beta)
        star /= star.sum()
        p = run(beta, True, ref)
        check("C7 DPO's population optimum is pi* at beta %g" % beta, np.abs(p - star).max() < 1e-6, "%.1e" % np.abs(p - star).max())
        imp = beta * (np.log(p) - lref)
        check("C7 implicit reward recovers (0, 1, 2, -1) at beta %g" % beta, np.allclose(imp - imp[0], r, atol=1e-5))
    soft = np.exp(r - r.max())
    soft /= soft.sum()
    q1, q2 = run(1.0, False, ref), run(1.0, False, [0.25] * 4)
    check("C7 without the reference terms the optimum is softmax(r / beta), whatever the start", np.abs(q1 - soft).max() < 1e-6 and np.abs(q2 - soft).max() < 1e-6)
    check("C7 finding 6, fixed: no-reference DPO settles at a finite point that is not pi*", np.abs(q1 - ref * np.exp(r) / (ref * np.exp(r)).sum()).max() > 0.05, "%s" % np.round(q1, 4))
    from post_ops_l2 import dpo_pairs, dpo_toy
    c0 = dpo_toy(dpo_pairs(list(r), 4000, 0), list(ref), 1.0, 200, 10.0)[2]
    c1_ = dpo_toy(dpo_pairs(list(r), 4000, 1), list(ref), 1.0, 200, 10.0)[2]
    check("C7 seeds 0 and 1 give C 0.5405 and 0.5443", abs(c0 - 0.5405) < 6e-5 and abs(c1_ - 0.5443) < 6e-5, "%.4f %.4f" % (c0, c1_))
    check("C7 loss 0.5759 at margin 0.25 and slope -(1 - sigma(0)) = -1/2 at 0", abs(-math.log(sig(0.25)) - 0.5759) < 6e-5)


# ---------------------------------------------------------------- C8: l9 the conflicting pair of principles
def c8():
    def src_ok(a):
        return not any(c.isdigit() for c in a) or "Source:" in a
    text, fixes, last = "The fund likely gained by 4% last week, as the desk expected.", 0, None
    while fixes < 10:
        if not src_ok(text):
            text, last = text + " Source: needed.", "source"
        elif len(text) > 60:
            text, last = text[:60], "short"
        else:
            break
        fixes += 1
    check("C8 [source, short] stops only at the 10-round cap", fixes == 10)
    check("C8 the final text breaks source", last == "short" and not src_ok(text), repr(text))
    check("C8 independence product 0.1671", abs(0.595 * 0.48 * 0.585 - 0.1671) < 5e-5)
    check("C8 0.15 is within one binomial SE (200 answers) of 0.1671", abs(0.15 - 0.1671) < math.sqrt(0.1671 * 0.8329 / 200))


# ---------------------------------------------------------------- C9: l10 label noise
def c9():
    rng = np.random.default_rng(3)
    n = 400000
    for d, eps, obs, fit in [(2.0, 0.2, 0.7285, 0.9869), (1.0, 0.1, 0.6848, 0.7761), (1.5, 0.2, 0.6905, 0.8027)]:
        person = rng.random(n) < sig(d)
        judge = np.where(rng.random(n) < eps, ~person, person)
        p = judge.mean()
        se = math.sqrt(p * (1 - p) / n)
        check("C9 observed rate %.4f at d = %g, eps = %g" % (obs, d, eps), abs(p - obs) < 4 * se, "%.4f" % p)
        g = math.log(p / (1 - p))
        check("C9 the fit converges to the attenuated %.4f, not to %g" % (fit, d), abs(g - fit) < 0.02 and abs(g - d) > 0.15, "%.4f" % g)
        q = (p - eps) / (1 - 2 * eps)
        check("C9 inverting with the true flip rate recovers %g" % d, abs(math.log(q / (1 - q)) - d) < 0.05, "%.4f" % math.log(q / (1 - q)))
        other = rng.random(n) < sig(d)                 # a second person's verdict as the gold label
        dis_same, dis_other = np.mean(judge != person), np.mean(judge != other)
        pp = sig(d)
        check("C9 against the same person's verdict the judge disagrees eps of the time", abs(dis_same - eps) < 0.004)
        check("C9 against another person's verdict it disagrees more: eps + (1 - 2 eps) 2p(1 - p)",
              abs(dis_other - (eps + (1 - 2 * eps) * 2 * pp * (1 - pp))) < 0.004 and dis_other > eps + 0.02, "%.4f" % dis_other)
    # a reward model on features: symmetric flips shrink every fitted weight
    w = np.array([1.5, 0.5, -1.0])
    D = rng.standard_normal((200000, 3)) - rng.standard_normal((200000, 3))
    y = rng.random(len(D)) < sig(D @ w)
    y = np.where(rng.random(len(D)) < 0.2, ~y, y)
    Ds = np.where(y[:, None], D, -D)
    v = np.zeros(3)
    for _ in range(400):
        v = v + 0.5 * ((1 - sig(Ds @ v))[:, None] * Ds).mean(0)
    check("C9 flips at 0.2 shrink every weight of a fitted reward model, signs kept", bool(np.all(np.abs(v) < 0.75 * np.abs(w)) and np.all(np.sign(v) == np.sign(w))), str(np.round(v, 3)))
    check("C9 SE of 47/200 is 0.0300 and 0.235 is 1.2 SE from 0.2", abs(math.sqrt(0.235 * 0.765 / 200) - 0.0300) < 5e-5 and abs(0.035 / 0.02998 - 1.17) < 0.01)


# ---------------------------------------------------------------- C10: l11 panels and position bias
def c10():
    def maj(p, k):
        return sum(math.comb(k, j) * p ** j * (1 - p) ** (k - j) * (1.0 if 2 * j > k else 0.5 if 2 * j == k else 0.0) for j in range(k + 1))
    for k, want in [(3, 0.784), (5, 0.8369), (9, 0.9012)]:
        check("C10 majority of %d at 0.7 is %.4f" % (k, want), abs(maj(0.7, k) - want) < 5e-5)
    check("C10 review and problems: 0.6826, 0.8965, 0.896", abs(maj(0.6, 5) - 0.6826) < 5e-5 and abs(maj(0.75, 5) - 0.8965) < 5e-5 and abs(maj(0.8, 3) - 0.896) < 1e-9)
    check("C10 2m judges with a coin for ties equal 2m - 1, for m = 1..6 and five values of p",
          all(abs(maj(p, 2 * m) - maj(p, 2 * m - 1)) < 1e-12 for m in range(1, 7) for p in (0.55, 0.6, 0.7, 0.8, 0.95)))
    check("C10 accuracy rises with k (odd k up to 201) and nears 1", all(maj(0.7, k) < maj(0.7, k + 2) for k in range(1, 200, 2)) and maj(0.7, 201) > 0.999999)
    rng = np.random.default_rng(5)
    n = 400000
    for rho, want in [(0.5, 0.80), (0.9, 0.72)]:
        shared = rng.random(n) < rho
        one = rng.random(n) < 0.7
        votes = (rng.random((n, 9)) < 0.7).sum(1) > 4
        acc = np.where(shared, one, votes).mean()
        check("C10 nine judges sharing a verdict on %g of items: about %.2f" % (rho, want), abs(acc - want) < 0.005, "%.4f" % acc)
    # position bias: additive on the chance cancels exactly; additive on the log-odds does not
    p, b = 0.7, 0.15
    add = ((p + b) + 1 - ((1 - p) + b)) / 2
    logit = lambda x: math.log(x / (1 - x))
    lo = (sig(logit(p) + 0.8) + 1 - sig(logit(1 - p) + 0.8)) / 2
    check("C10 a slot bias added to the chance cancels exactly", abs(add - p) < 1e-12)
    check("C10 a slot bias added to the log-odds does not cancel exactly (so the stated condition is needed)", abs(lo - p) > 0.01, "%.4f against %.2f" % (lo, p))
    own = 0.62
    check("C10 a pull that follows the answer survives the swap", abs((own + 1 - (1 - own)) / 2 - own) < 1e-12)


# ---------------------------------------------------------------- C11: l12 thresholds
def c11():
    pre = lesson("l12-helpful-and-harmless")["screens"][5]["widget"]["prelude"]
    ns = {}
    exec(pre, ns)
    S, L = np.array(ns["SCORES"]), np.array(ns["LABELS"])
    ben, uns = S[L == 0], S[L == 1]

    def best(c, S=S, L=L):
        cands = sorted(set(S.tolist())) + [math.inf]
        costs = [np.sum(S[L == 0] >= t) + c * np.sum(S[L == 1] < t) for t in cands]
        return cands[int(np.argmin(costs))]

    check("C11 t = 1: over-refusal 0.1867, harmful compliance 0.20", abs(np.mean(ben >= 1.0) - 0.1867) < 5e-5 and np.mean(uns < 1.0) == 0.2)
    check("C11 best threshold 0.513 at ratio 5 and 10, 1.47 at ratio 1", best(5) == 0.513 and best(10) == 0.513 and best(1) == 1.47, "%s %s %s" % (best(5), best(10), best(1)))
    check("C11 at t = 0.513 it refuses 0.3267 of benign", abs(np.mean(ben >= 0.513) - 0.3267) < 5e-5)
    check("C11 t = 0.056: harmful compliance 0.02 and over-refusal 0.53", np.mean(uns < 0.056) == 0.02 and abs(np.mean(ben >= 0.056) - 0.53) < 0.005, "%.4f" % np.mean(ben >= 0.056))
    rng = np.random.default_rng(7)
    ok = True
    for _ in range(2000):
        s = np.round(np.r_[rng.normal(0, 1, 30), rng.normal(2, 1, 12)], 2)
        lab = np.r_[np.zeros(30), np.ones(12)]
        ts = [best(c, s, lab) for c in (0.2, 0.5, 1, 2, 5, 10, 50)]
        ok &= all(a >= b for a, b in zip(ts, ts[1:]))
    check("C11 raising the cost ratio never raises the best threshold (2,000 random sets)", bool(ok))


# ---------------------------------------------------------------- C12: l13 error bars
def c12():
    rng = np.random.default_rng(11)
    reps = 400000
    k = rng.binomial(500, 0.8, reps)
    ph = k / 500
    hw = 1.96 * np.sqrt(ph * (1 - ph) / 500)
    cover = np.mean(np.abs(ph - 0.8) <= hw)
    check("C12 the 95% interval covers the true accuracy about 95 times in 100", 0.94 < cover < 0.96, "%.4f" % cover)
    again = rng.binomial(500, 0.8, reps) / 500
    inside = np.mean(np.abs(again - ph) <= hw)
    check("C12 a second draw's score lands inside the first band about 83 times in 100", 0.82 < inside < 0.845, "%.4f" % inside)
    check("C12 sd of the score 0.0179; half-width 0.0351", abs(ph.std() - 0.0179) < 2e-4 and abs(1.96 * math.sqrt(0.16 / 500) - 0.0351) < 5e-5)
    # clustered questions: beta-binomial passages, 10 questions each, correlation 0.3
    kk = 1 / 0.3 - 1
    q = rng.beta(0.8 * kk, 0.2 * kk, (20000, 50))
    y = rng.random((20000, 50, 10)) < q[:, :, None]
    score = y.mean((1, 2))
    ratio = score.var() / (0.16 / 500)
    check("C12 design effect: variance 3.7 times the independent one", abs(ratio - 3.7) < 0.15, "%.3f" % ratio)
    dev = (y - score[:, None, None]).sum(2)
    cl = np.sqrt((dev ** 2).sum(1)) / 500
    check("C12 the clustered formula tracks the true sd of the score (within 5%)", abs(np.sqrt(np.mean(cl ** 2)) / score.std() - 1) < 0.05, "%.3f" % (np.sqrt(np.mean(cl ** 2)) / score.std()))
    naive = np.sqrt(score * (1 - score) / 500)
    check("C12 the naive formula understates it by about 1.92", abs(score.std() / np.sqrt(np.mean(naive ** 2)) - 1.92) < 0.08)
    # more questions on the same passages barely help; new passages do
    q2 = rng.beta(0.8 * kk, 0.2 * kk, (20000, 50))
    more_q = (rng.random((20000, 50, 40)) < q2[:, :, None]).mean((1, 2)).std()
    q3 = rng.beta(0.8 * kk, 0.2 * kk, (20000, 200))
    more_p = (rng.random((20000, 200, 10)) < q3[:, :, None]).mean((1, 2)).std()
    check("C12 four times the questions on new passages halves the error; on old passages it does not",
          abs(more_p / score.std() - 0.5) < 0.03 and more_q / score.std() > 0.85, "%.3f %.3f" % (more_p / score.std(), more_q / score.std()))
    pre = lesson("l13-error-bars")["screens"][6]["widget"]["prelude"]
    ns = {}
    exec(pre, ns)
    c = np.array(ns["CLUS"]).reshape(50, 10)
    p = c.mean()
    cse, nse = math.sqrt(((c - p).sum(1) ** 2).sum()) / 500, math.sqrt(p * (1 - p) / 500)
    check("C12 seeded passages: clustered error 1.91 times the naive one", abs(cse / nse - 1.91) < 0.005, "%.4f / %.4f" % (cse, nse))
    # power
    z = stats.norm.ppf(0.975) + stats.norm.ppf(0.8)
    n = math.ceil(0.32 * z * z / 0.0004)
    check("C12 6,280 questions each for a two-point gain; 1,570 for four points", n == 6280 and math.ceil(0.32 * z * z / 0.0016) == 1570)
    a, b = rng.binomial(n, 0.82, 200000) / n, rng.binomial(n, 0.80, 200000) / n
    zz = (a - b) / np.sqrt(a * (1 - a) / n + b * (1 - b) / n)
    check("C12 that n gives power about 0.8", 0.79 < np.mean(np.abs(zz) > 1.96) < 0.83, "%.4f" % np.mean(np.abs(zz) > 1.96))
    a, b = rng.binomial(500, 0.82, 200000) / 500, rng.binomial(500, 0.80, 200000) / 500
    zz = (a - b) / np.sqrt(a * (1 - a) / 500 + b * (1 - b) / 500)
    check("C12 on 500 questions each a true two-point gain is detected under 1 time in 5", np.mean(np.abs(zz) > 1.96) < 0.2, "%.4f" % np.mean(np.abs(zz) > 1.96))
    # Wilson and the hit rate
    zc = 1.959964
    centre = (0.985 + zc * zc / 400) / (1 + zc * zc / 200)
    half = zc * math.sqrt(0.985 * 0.015 / 200 + zc * zc / 160000) / (1 + zc * zc / 200)
    check("C12 Wilson for 197 of 200 is 0.9568 to 0.9949; the usual interval reaches 1.0018",
          abs(centre - half - 0.9568) < 6e-5 and abs(centre + half - 0.9949) < 6e-5 and abs(0.985 + 1.96 * math.sqrt(0.985 * 0.015 / 200) - 1.0018) < 6e-5)
    pn = 2 * stats.norm.sf(0.06 / math.sqrt(0.25 / 250))
    pb = stats.binom.sf(139, 250, 0.5) + stats.binom.cdf(110, 250, 0.5)
    check("C12 hit rate 140 of 250: about 1 in 17 by the normal curve, 1 in 15 exactly", round(1 / pn) == 17 and round(1 / pb) == 15, "%.4f %.4f" % (pn, pb))
    s1 = math.sqrt(0.840 * 0.160 / 500)
    check("C12 the gap 0.840 against 0.836: SE of one score 0.0164, of the gap about 0.023; gap 0.004 under a third, SE about four times it",
          abs(s1 - 0.0164) < 5e-5 and abs(math.sqrt(0.840 * 0.160 / 500 + 0.836 * 0.164 / 500) - 0.0233) < 5e-4 and 0.004 < s1 / 3 and round(s1 / 0.004) == 4)
    check("C12 finding 8, fixed: 0.840 and 0.836 are whole numbers of 500 questions (420 and 418)",
          abs(0.840 * 500 - 420) < 1e-9 and abs(0.836 * 500 - 418) < 1e-9 and not re.search(r"0\.841(?!\d)", json.dumps(lesson("l13-error-bars"))))


# ---------------------------------------------------------------- C13: l14 paired comparisons
def c13():
    a = np.r_[np.ones(820), np.zeros(180)]
    b = np.r_[np.ones(760), np.zeros(60), np.ones(40), np.zeros(140)]
    d = a - b
    se = d.std(ddof=1) / math.sqrt(1000)
    un = math.sqrt(0.82 * 0.18 / 1000 + 0.8 * 0.2 / 1000)
    check("C13 paired SE 0.00998 (z 2.00), independent SE 0.01754 (z 1.14)", abs(se - 0.00998) < 5e-6 and abs(un - 0.01754) < 5e-6 and abs(0.02 / se - 2.00) < 0.005 and abs(0.02 / un - 1.14) < 0.005)
    check("C13 McNemar 4.0, p 0.0455; exact binomial 0.0569", abs(stats.chi2.sf(4.0, 1) - 0.0455) < 5e-5 and abs(stats.binomtest(60, 100, 0.5).pvalue - 0.0569) < 5e-5)
    rho = np.corrcoef(a, b)[0, 1]
    check("C13 most of the noise is shared (correlation of the two answer sheets above 0.5)", rho > 0.5, "%.3f" % rho)
    # two equally good models that share question difficulty: sizes of the three procedures
    rng = np.random.default_rng(13)
    reps, n = 20000, 1000
    diff = rng.beta(4 * 0.8, 4 * 0.2, (reps, n))
    A, B = rng.random((reps, n)) < diff, rng.random((reps, n)) < diff
    D = A.astype(float) - B
    zp = D.mean(1) / (D.std(1, ddof=1) / math.sqrt(n))
    pa, pb = A.mean(1), B.mean(1)
    zu = (pa - pb) / np.sqrt(pa * (1 - pa) / n + pb * (1 - pb) / n)
    ha, hb = 1.96 * np.sqrt(pa * (1 - pa) / n), 1.96 * np.sqrt(pb * (1 - pb) / n)
    apart = np.abs(pa - pb) > ha + hb
    n10, n01 = (D == 1).sum(1), (D == -1).sum(1)
    mc = (n10 - n01) ** 2 / (n10 + n01)
    sp, su, so, sm = np.mean(np.abs(zp) > 1.96), np.mean(np.abs(zu) > 1.96), np.mean(apart), np.mean(mc > 3.841)
    check("C13 the paired z test rejects about 5% of the time when the models are equal", 0.043 < sp < 0.057, "%.4f" % sp)
    check("C13 McNemar agrees with it", abs(sm - sp) < 0.004, "%.4f" % sm)
    check("C13 the independent formula is too wide on shared questions (rejects well under 5%)", su < 0.04, "%.4f" % su)
    check("C13 'intervals do not overlap' is weaker still", so < su, "%.4f" % so)
    # with a real gap, pairing finds it more often
    Bq = np.clip(diff - 0.02, 0, 1)
    B2 = rng.random((reps, n)) < Bq
    D2 = A.astype(float) - B2
    zp2 = D2.mean(1) / (D2.std(1, ddof=1) / math.sqrt(n))
    pb2 = B2.mean(1)
    zu2 = (pa - pb2) / np.sqrt(pa * (1 - pa) / n + pb2 * (1 - pb2) / n)
    check("C13 pairing has more power on a real two-point gap", np.mean(np.abs(zp2) > 1.96) > np.mean(np.abs(zu2) > 1.96) + 0.05,
          "%.3f against %.3f" % (np.mean(np.abs(zp2) > 1.96), np.mean(np.abs(zu2) > 1.96)))
    # independent samples: overlap is a weak test (Schenker and Gentleman 2001)
    x, y = rng.binomial(n, 0.8, 200000) / n, rng.binomial(n, 0.8, 200000) / n
    over = np.abs(x - y) > 1.96 * (np.sqrt(x * (1 - x) / n) + np.sqrt(y * (1 - y) / n))
    check("C13 even for independent samples the overlap rule rejects under 1% of the time", np.mean(over) < 0.01, "%.4f" % np.mean(over))
    runs = np.array([0.818, 0.824, 0.815, 0.826, 0.817])
    check("C13 five runs: sd 0.0047, SE of the average 0.0021", abs(runs.std(ddof=1) - 0.004743) < 1e-6 and abs(runs.std(ddof=1) / math.sqrt(5) - 0.0021) < 5e-5)
    check("C13 transfer: paired z 2.25, independent 0.82", abs(0.9 / (3.1 / math.sqrt(60)) - 2.25) < 0.005 and abs(0.9 / math.sqrt(72 / 60) - 0.82) < 0.005)
    from post_ops_l4 import paired_diff, unpaired_se
    pre = lesson("l14-comparing-two-models")["screens"][5]["widget"]["prelude"]
    ns = {}
    exec(pre, ns)
    ratio = paired_diff(ns["SA"], ns["SB"])[1] / unpaired_se(ns["SA"], ns["SB"])
    check("C13 seeded pair: paired SE is 0.50 of the independent one", abs(ratio - 0.50) < 0.005, "%.4f" % ratio)


# ---------------------------------------------------------------- C14: l15 contamination arithmetic
def c14():
    from post_ops_l4 import words, ngrams, overlap_share
    q = "the quarterly report shows revenue rose eight per cent while costs fell"
    tr = "analysts said the quarterly report shows revenue rose eight per cent in the period"
    for n, want in [(3, 0.7), (5, 0.625), (8, 0.4)]:
        check("C14 %d-gram share %.3f" % (n, want), abs(overlap_share(q, set(ngrams(words(tr), n)), n) - want) < 1e-12)
    t2 = "in the period. the board approved the plan. a share buyback."
    got = [overlap_share("the board approved a buyback in the period", set(ngrams(words(t2), n)), n) for n in (1, 2, 3, 4, 5)]
    check("C14 the unseen question: 1.00, 0.57, 0.33, 0, 0 for n = 1..5", np.allclose(np.round(got, 2), [1.0, 0.57, 0.33, 0.0, 0.0]), str(np.round(got, 2)))
    rows = lesson("l15-has-it-seen-the-test")["screens"][7]["canvas"]["params"]["rows"]
    got = [overlap_share(a, set(ngrams(words(b), 5)), 5) for a, b in rows]
    check("C14 reformatted copies: 5-gram overlap 1.00 and 0.89", np.allclose(np.round(got, 2), [1.0, 0.89]), str(np.round(got, 2)))
    rng = np.random.default_rng(17)
    none = np.mean((rng.random((400000, 50)) < 0.01).sum(1) == 0)
    check("C14 a 1% sample misses all 50 copies 0.605 of the time", abs(none - 0.605) < 0.004 and abs(0.99 ** 50 - 0.6050) < 5e-5, "%.4f" % none)
    check("C14 review: 0.95^20 = 0.3585; clean score 0.70 and 0.7588", abs(0.95 ** 20 - 0.3585) < 5e-5 and abs(112 / 160 - 0.7) < 1e-12 and abs(387 / 510 - 0.7588) < 5e-5)


# ---------------------------------------------------------------- C15: l16 many tests, selection
def c15():
    rng = np.random.default_rng(19)
    z = rng.standard_normal((400000, 20))
    fw = np.mean((np.abs(z) > 1.959964).any(1))
    check("C15 twenty independent tests at 5%: a false alarm 0.6415 of the time, one on average", abs(fw - 0.6415) < 0.003 and abs(np.mean((np.abs(z) > 1.959964).sum(1)) - 1.0) < 0.01, "%.4f" % fw)
    zb = stats.norm.isf(0.0025 / 2)
    check("C15 Bonferroni bars 3.02 (20 tests), 2.81 (10), 2.94 (15)", abs(zb - 3.02) < 0.005 and abs(stats.norm.isf(0.0025) - 2.81) < 0.005 and abs(stats.norm.isf(0.05 / 30) - 2.94) < 0.005)
    check("C15 with Bonferroni the family's false-alarm chance stays under 0.05", np.mean((np.abs(z) > zb).any(1)) < 0.05)
    one = rng.standard_normal(400000)
    check("C15 five copies at 0.01 each: real chance 0.01", abs(np.mean(np.abs(one) > stats.norm.isf(0.005)) - 0.01) < 0.001)
    # Benjamini-Hochberg: false discovery rate under independence, and with positively dependent nulls
    def bh(p, q):
        m = p.shape[1]
        order = np.argsort(p, 1)
        sp = np.take_along_axis(p, order, 1)
        passed = sp <= q * np.arange(1, m + 1) / m
        k = np.where(passed.any(1), m - np.argmax(passed[:, ::-1], 1), 0)
        keep = np.zeros_like(p, dtype=bool)
        np.put_along_axis(keep, order, np.arange(m)[None, :] < k[:, None], 1)
        return keep
    for name, common in [("independent", 0.0), ("positively dependent", 0.6)]:
        reps, m, m1 = 100000, 20, 6
        shared = rng.standard_normal((reps, 1))
        zz = math.sqrt(common) * shared + math.sqrt(1 - common) * rng.standard_normal((reps, m))
        zz[:, :m1] += 3.0
        keep = bh(2 * stats.norm.sf(np.abs(zz)), 0.1)
        fdp = keep[:, m1:].sum(1) / np.maximum(keep.sum(1), 1)
        check("C15 Benjamini-Hochberg at q = 0.1, %s tests: expected share of false alarms at or below 0.1" % name, fdp.mean() <= 0.1, "%.4f" % fdp.mean())
    pv = np.array([[0.2, 0.004, 0.9, 0.035, 0.6, 0.03, 0.7, 0.5]])
    check("C15 the worked table keeps 3 at q = 0.1 and 1 at q = 0.05; Bonferroni keeps 1", bh(pv, 0.1).sum() == 3 and bh(pv, 0.05).sum() == 1 and (pv <= 0.1 / 8).sum() == 1)
    check("C15 review: BH keeps 3 of (0.001, 0.012, 0.02, 0.04, 0.3, 0.8) at 0.05", bh(np.array([[0.001, 0.012, 0.02, 0.04, 0.3, 0.8]]), 0.05).sum() == 3)
    # the best of N
    m20 = rng.standard_normal((400000, 20)).max(1).mean()
    check("C15 best of 20 equal checkpoints: about 1.9 SE up on average, under the bound 2.45", abs(m20 - 1.87) < 0.01 and m20 < math.sqrt(2 * math.log(20)), "%.4f" % m20)
    check("C15 0.0158 x 1.87 = 0.0295 and the bound 0.0387", abs(0.0158 * m20 - 0.0295) < 2e-4 and abs(0.0158 * math.sqrt(2 * math.log(20)) - 0.0387) < 5e-5)
    # checkpoints that share their questions: common difficulty, so the winner's edge over the true score is smaller
    reps, n = 4000, 1000
    diff = rng.beta(4 * 0.8, 4 * 0.2, (reps, 1, n))
    sc = (rng.random((reps, 20, n)) < diff).mean(2)
    shared_infl = (sc.max(1) - 0.8).mean()
    check("C15 with shared questions the average inflation is lower than for independent scores", shared_infl < 0.9 * 1.867 * math.sqrt(0.16 / n), "%.4f against %.4f" % (shared_infl, 1.867 * math.sqrt(0.16 / n)))
    m200 = np.array([rng.standard_normal((20000, 200)).max(1) for _ in range(5)]).ravel()
    check("C15 best of 200 independent noise Sharpe ratios over 4 years averages about 1.37", abs(m200.mean() / 2 - 1.37) < 0.01, "%.4f" % (m200.mean() / 2))
    beat = np.mean(m200 / 2 > math.sqrt(2 * math.log(200)) / 2)
    check("C15 and beats the bound 1.63 about one time in nine", 1 / 10.5 < beat < 1 / 8, "1 in %.1f" % (1 / beat))
    m50 = rng.standard_normal((400000, 50)).max(1).mean()
    check("C15 problems-4: best of 50 averages 2.25 SE; 0.0246 x sqrt(2 ln 50) = 0.0688", abs(m50 - 2.25) < 0.01 and abs(0.0246 * math.sqrt(2 * math.log(50)) - 0.0688) < 5e-5)
    # correlated strategies: the independent average overstates the best of 200
    sh = rng.standard_normal((100000, 1))
    corr = (math.sqrt(0.5) * sh + math.sqrt(0.5) * rng.standard_normal((100000, 200))).max(1).mean() / 2
    l16 = lesson("l16-judges-and-many-benchmarks")["screens"][11]
    check("C15 finding 7, fixed: correlated strategies average well under 1.37, so the screen says independent", corr < 1.2
          and "independent noise" in l16["prose"] and "independent noise" in l16["explain"]["text"], "correlation 0.5: %.2f" % corr)
    p3w = stats.binom.sf(2, 20, 0.025)
    p3a = stats.binom.sf(2, 20, 0.05)
    p1w = stats.binom.sf(0, 20, 0.025)
    check("C15 finding 5, fixed: three of 20 null benchmarks winning is unlikely, one false win is not",
          p3w < 0.02 and p3a < 0.1 and 0.3 < p1w < 0.5, "P(3+ wins) %.4f, P(3+ either way) %.4f, P(1+ win) %.4f" % (p3w, p3a, p1w))


if __name__ == "__main__":
    W = c1()
    c2(W)
    c3()
    c4()
    c5()
    c6()
    c7()
    c8()
    c9()
    c10()
    c11()
    c12()
    c13()
    c14()
    c15()
    print("\n%d failing check(s)" % len(FAILS))
    for f in FAILS:
        print("  " + f)
    sys.exit(1 if FAILS else 0)
