"""Concept checks for the llm-apps audit (levels 1 to 3).

Run from the repo root with the venv Python, one BLAS thread:
    OMP_NUM_THREADS=1 python docs/reports/llm-apps-concepts.py
Exit 0 means every simulated, derived or run claim behaves as the content says.
Checks marked FIXED were written as the content's claim at audit time and failed; after the
fix pass they state the corrected claim (Findings in docs/reviews/audit-llm-apps-1-3.md).
"""
import itertools
import json
import math
import os
import random
import statistics
import sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "app", "content", "data", "ai")
COURSE = os.path.join(ROOT, "app", "content", "courses", "llm-apps")
sys.path.insert(0, DATA)
os.chdir(DATA)  # the ops modules open llm-apps-notes.json by its bare name

import llm_apps_ops_l1 as o1  # noqa: E402
import llm_apps_ops_l2 as o2  # noqa: E402
import llm_apps_ops_l3 as o3  # noqa: E402

FAILS = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" :: " + detail if detail else ""))
    if not ok:
        FAILS.append(name)


def lesson(name):
    with open(os.path.join(COURSE, name + ".json"), encoding="utf8") as f:
        return json.load(f)


# ================================================================ level 1
D4 = ["rates rise as inflation stays high", "bank shares rise on higher rates",
      "oil falls as supply grows", "inflation falls and bonds rally"]

# l1 s[3], s[7], s[8]: the smooth IDF is scikit-learn's default; its tokeniser drops one-letter words, keeps digits
from sklearn.feature_extraction.text import TfidfVectorizer  # noqa: E402

v = TfidfVectorizer(token_pattern="[a-z]+").fit(D4)
m = o1.fit_tfidf(D4)
check("l1 idf formula equals scikit-learn's idf_", np.allclose(v.idf_, m["idf"]) and list(v.get_feature_names_out()) == m["vocab"])
check("l1 rows equal scikit-learn's default output", np.allclose(v.transform(D4).toarray(), m["X"]))
dv = TfidfVectorizer().fit(["a q3 profit up 12 as forecast"])
check("l1 default tokeniser drops one-letter words and keeps digits",
      sorted(dv.get_feature_names_out()) == ["12", "as", "forecast", "profit", "q3", "up"])
# l1 s[6]: an IDF fitted on the query alone gives every word 1
q = TfidfVectorizer(token_pattern="[a-z]+").fit(["inflation and rates"])
check("l1 idf fitted on the query alone is 1 for every word", np.allclose(q.idf_, 1.0))
# l1 s[7]: the smooth idf is never below 1 and equals 1 only at df = n
check("l1 smooth idf >= 1 with equality at df = n",
      all(math.log((1 + n) / (1 + d)) + 1 >= 1 - 1e-15 and ((d == n) == (abs(math.log((1 + n) / (1 + d))) < 1e-15))
          for n in range(1, 60) for d in range(1, n + 1)))


def weight(notes, i, word):
    mm = o1.fit_tfidf(notes)
    return mm["X"][i, mm["index"][word]]


# l1 quiz[2].explain, fixed (Finding 9): the weight is count x IDF over the row length, so a shorter note raises it too
base = ["covenant breach at the firm today", "the firm reports sales", "sales fall", "covenant talks"]
shorter = ["covenant breach", "the firm reports sales", "sales fall", "covenant talks"]
w0, w1 = weight(base, 0, "covenant"), weight(shorter, 0, "covenant")
check("l1 quiz[2] FIXED: extra words in the note dilute a word's weight; dropping them raises it",
      w1 > w0, f"dropping four other words from the note, df and count unchanged, raises it {w0:.4f} -> {w1:.4f}")

# l2 s[4], s[7]: doubling a note doubles the raw dot product and leaves the cosine alone; weights are never negative
rng = np.random.default_rng(0)
ok = True
for _ in range(2000):
    a, b = rng.random(6), rng.random(6)
    c0 = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
    c1 = (2 * a) @ b / (np.linalg.norm(2 * a) * np.linalg.norm(b))
    ok &= abs(c0 - c1) < 1e-12 and abs((2 * a) @ b - 2 * (a @ b)) < 1e-12 and a @ b >= 0
check("l2 cosine is scale-free, the dot product is not, TF-IDF dot products are >= 0", bool(ok))
# l2 s[0], s[1]: the ranking with and without the three function words
mk = o1.fit_tfidf(D4)
s_keep = mk["X"] @ o1.embed("inflation and rates", mk)
ms = o1.fit_tfidf(D4, ("and", "as", "on"))
s_stop = ms["X"] @ o1.embed("inflation and rates", ms, ("and", "as", "on"))
check("l2 note 4 leads with 'and' kept, note 1 without it",
      int(np.argmax(s_keep)) == 3 and int(np.argmax(s_stop)) == 0, f"{np.round(s_keep, 4)} {np.round(s_stop, 4)}")
# l2 s[8] mutant: np.argsort does not keep index order among many ties; sorted((-s, i)) does
sc = np.array([0.5, 0.0] * 20)
check("l2 np.argsort (default kind) breaks index order among ties in a long list",
      [int(i) for i in np.argsort(-sc)][:5] != [0, 2, 4, 6, 8]
      and sorted(range(40), key=lambda i: (-sc[i], i))[:5] == [0, 2, 4, 6, 8])

# l3 s[1], s[2], s[7]: LSA on the eight notes
M8 = ["gilt yields rise as rates climb", "rates and inflation push yields higher", "inflation lifts rates again",
      "yields fall as inflation cools", "lenders cut credit lines to the firm", "the firm seeks new funding from lenders",
      "funding gap widens as lenders pull credit", "higher rates squeeze funding for the firm"]
m8 = o1.fit_tfidf(M8, o1.STOP_WORDS)
U, s, Vt = np.linalg.svd(m8["X"], full_matrices=False)
Vk = Vt[:2].T
Dk = m8["X"] @ Vk
check("l3 D = X V_k equals U_k S_k", np.allclose(Dk, U[:, :2] * s[:2]))
check("l3 a query equal to a note's text folds in at that note's direction",
      all(abs(1 - (o1.embed(t, m8, o1.STOP_WORDS) @ Vk) @ Dk[i]
              / (np.linalg.norm(o1.embed(t, m8, o1.STOP_WORDS) @ Vk) * np.linalg.norm(Dk[i]))) < 1e-9
          for i, t in enumerate(M8)))
qv = o1.embed("bond yields", m8, o1.STOP_WORDS)
check("l3 TF-IDF cosine of 'bond yields' with note 3 is 0", abs(qv @ m8["X"][2]) < 1e-12)
qk = qv @ Vk
cos = Dk @ qk / (np.linalg.norm(Dk, axis=1) * np.linalg.norm(qk))
check("l3 LSA puts the four rates notes first for 'bond yields', note 3 near 0.9965",
      set(np.argsort(-cos)[:4]) == {0, 1, 2, 3} and abs(cos[2] - 0.9965) < 2e-4, f"{np.round(cos, 4)}")

# l3 s[10], l4 s[4] to s[6]: the 180-note file
NOTES = o1.load_notes()
TEXTS = [n["text"] for n in NOTES["notes"]]
QS = [(q["text"], q["relevant"]) for q in NOTES["queries"]]
MN = o1.fit_tfidf(TEXTS)
UN, sN, VtN = np.linalg.svd(MN["X"], full_matrices=False)


def tfidf_rank(text):
    sc_ = MN["X"] @ o1.embed(text, MN)
    return sorted(range(len(sc_)), key=lambda i: (-sc_[i], i))


def lsa_rank(text, k):
    V = VtN[:k].T
    D = MN["X"] @ V
    qq = o1.embed(text, MN) @ V
    sc_ = D @ qq / (np.linalg.norm(D, axis=1) * np.linalg.norm(qq))
    return sorted(range(len(sc_)), key=lambda i: (-sc_[i], i))


def recall(ranked, rel, k):
    return len(set(ranked[:k]) & set(rel)) / len(set(rel))


check("l3 s[10] TF-IDF top 3 is 49, 68, 85 and LSA (k = 8) top 3 is 49, 72, 54",
      tfidf_rank("corran refinancing debt")[:3] == [49, 68, 85] and lsa_rank("corran refinancing debt", 8)[:3] == [49, 72, 54])
rt = np.array([recall(tfidf_rank(t), r, 3) for t, r in QS])
rl = np.array([recall(lsa_rank(t, 8), r, 3) for t, r in QS])
d = rl - rt
se_p = d.std(ddof=1) / math.sqrt(len(d))
se_u = math.sqrt(rt.var(ddof=1) / 20 + rl.var(ddof=1) / 20)
check("l4 s[4], s[5] mean gain 0.20, sd 0.2513, standard error 0.0562",
      abs(d.mean() - 0.2) < 1e-9 and abs(d.std(ddof=1) - 0.2513) < 1e-4 and abs(se_p - 0.0562) < 1e-4)
by_d = {k: float(np.mean([recall(lsa_rank(t, k), r, 3) for t, r in QS])) for k in range(4, 17)}
check("l4 s[6] d = 13 and d = 16 both give recall at 3 of 1.0, the best of the 13 settings",
      abs(by_d[13] - 1) < 1e-9 and abs(by_d[16] - 1) < 1e-9 and max(by_d.values()) <= 1.0)
# l4 s[10].explain, fixed (Finding 7): pairing measures the gap more tightly, SE 0.0562 against 0.0741 unpaired
check("l4 s[10] FIXED: paired standard error 0.0562 against 0.0741 from two separate recall figures",
      abs(se_p - 0.0562) < 1e-4 and abs(se_u - 0.0741) < 1e-4 and se_p < se_u,
      f"sd of differences {d.std(ddof=1):.4f}; sd of TF-IDF recall {rt.std(ddof=1):.4f}, of LSA recall {rl.std(ddof=1):.4f}; "
      f"paired SE {se_p:.4f} against unpaired {se_u:.4f}, correlation {np.corrcoef(rt, rl)[0, 1]:.2f}")
# l4 s[8].explain, fixed (Finding 8): they are sure to agree only with equal numbers of relevant notes
hits, rels = [1, 2], [2, 4]  # recall 0.5 and 0.5 with different |R|
macro = statistics.fmean(h / r for h, r in zip(hits, rels))
micro = sum(hits) / sum(rels)
ok = abs(macro - micro) < 1e-12  # unequal counts can still agree, so equal counts are not necessary for agreement
for rs in itertools.product(range(1, 5), repeat=3):  # but with unequal counts some hit pattern makes them differ
    if len(set(rs)) > 1:
        ok &= any(abs(statistics.fmean(h / r for h, r in zip(hs, rs)) - sum(hs) / sum(rs)) > 1e-12
                  for hs in itertools.product(*[range(r + 1) for r in rs]))
check("l4 s[8] FIXED: pooled and per-query recall are sure to agree only when every query has the same number of relevant notes",
      ok, f"|R| = 2 and 4, hits 1 and 2: per-query mean {macro}, pooled {micro}")
# and the sufficient direction holds
ok = True
for _ in range(2000):
    r_ = random.Random(_).randint(1, 5)
    hs = [random.Random(_ * 7 + j).randint(0, r_) for j in range(6)]
    ok &= abs(statistics.fmean(h / r_ for h in hs) - sum(hs) / (6 * r_)) < 1e-12
check("l4 s[8] equal numbers of relevant notes do make the two recalls agree", ok)


# l3 s[3], s[4], quiz[1]: chunks, and what overlap guarantees
def chunk(words, size, overlap):
    out, start = [], 0
    while True:
        out.append((start, min(start + size, len(words)) - 1))
        if start + size >= len(words):
            break
        start += size - overlap
    return out


check("l3 chunk counts: 16 words (6, 2) -> 4; (6, 0) -> 3; 20 words (8, 3) -> 4; 50 words (12, 4) -> 6; 30 words (10, 3) -> 4",
      [len(chunk(range(n), s_, o_)) for n, s_, o_ in ((16, 6, 2), (16, 6, 0), (20, 8, 3), (50, 12, 4), (30, 10, 3))] == [4, 3, 4, 6, 4])


def always_whole(n, size, overlap, L):
    ch = chunk(range(n), size, overlap)
    return all(any(a <= p and p + L - 1 <= b for a, b in ch) for p in range(n - L + 1))


ok = all(always_whole(n, sz, ov, L) == (L <= ov + 1 or n <= sz)
         for n in range(12, 60) for sz in range(4, 12) for ov in range(0, sz) for L in range(1, sz + 1))
check("l3 a phrase of L words is whole in some chunk wherever it falls exactly when L <= overlap + 1", ok)
# l3 quiz[1] option / s[4].explain, fixed (Finding 10; wording fix-pass read 4): overlap keeps whole any phrase up to one word longer than the overlap
check("l3 quiz[1], s[4] FIXED: overlap 2 always keeps a 3-word phrase whole but not a 4-word one",
      always_whole(40, 6, 2, 3) and not always_whole(40, 6, 2, 4), "a 4-word phrase at words 3 to 6 with size 6, overlap 2 is whole in no chunk")
# l3 s[5]: dilution with plain counts
check("l3 s[5] 3/sqrt(3*6) = 0.7071 and 3/sqrt(3*18) = 0.4082",
      abs(3 / math.sqrt(18) - 0.7071) < 1e-4 and abs(3 / math.sqrt(54) - 0.4082) < 1e-4)

# ================================================================ level 2
MK = o2.make_market()
Dm = pd.DataFrame(MK["docs"])
Dm["published"] = pd.to_datetime(Dm["published"])
days = pd.DataFrame({"decision": pd.to_datetime(MK["dates"]) + pd.Timedelta("16:30:00")})


def asof_pnl(market):
    D = pd.DataFrame(market["docs"])
    D["published"] = pd.to_datetime(D["published"])
    dd = pd.DataFrame({"decision": pd.to_datetime(market["dates"]) + pd.Timedelta("16:30:00")})
    J = pd.merge_asof(dd, D.sort_values("published"), left_on="decision", right_on="published", direction="backward")
    return np.nan_to_num(np.sign(J["score"].to_numpy()) * market["ret"]), J


pnl, J = asof_pnl(MK)
check("l6 merge_asof backward never returns a document published after the decision",
      bool((J["published"].dropna() <= days["decision"][J["published"].notna()]).all()))
Jn = pd.merge_asof(days, Dm.sort_values("published"), left_on="decision", right_on="published", direction="nearest")
Jf = pd.merge_asof(days, Dm.sort_values("published"), left_on="decision", right_on="published", direction="forward")
check("l6 quiz[3] 'nearest' and 'forward' can return a document from after the decision",
      bool((Jn["published"] > days["decision"]).any()) and bool((Jf["published"].dropna() > days["decision"][Jf["published"].notna()]).any()))
ex = pd.merge_asof(pd.DataFrame({"t": pd.to_datetime(["2023-03-08 16:29"])}),
                   pd.DataFrame({"p": pd.to_datetime(["2023-03-08 08:40", "2023-03-08 16:29"]), "s": [0.5, 0.1]}),
                   left_on="t", right_on="p", direction="backward")
check("l6 s[2] backward keeps a document published exactly at the decision time", float(ex["s"][0]) == 0.1)
cut = 1500
check("l5 s[2], s[3] Sharpe 9.2 before the cut-off and 1.00 after it",
      abs(o2.long_short_sharpe(pnl[:cut]) - 9.216) < 0.01 and abs(o2.long_short_sharpe(pnl[cut:]) - 0.996) < 0.01)
check("l5 s[1] 500 of 2,000 days come after the cut-off; cut-off is 2021-10-01", MK["cutoff"] == "2021-10-01" and len(pnl[cut:]) == 500)
hit = lambda x: float((x > 0).mean())  # noqa: E731
Jd = np.sign(Dm["score"].to_numpy()) * MK["ret"]  # one document a day: a calendar-date join hands day t its own document
check("l7 s[3] hit rates 52.8% (as-of, clean), 65.6% (date join, clean), 74.6% (as-of, before)",
      abs(hit(pnl[cut:]) - 0.528) < 6e-4 and abs(hit(Jd[cut:]) - 0.656) < 6e-4 and abs(hit(pnl[:cut]) - 0.746) < 6e-4,
      f"{hit(pnl[cut:]):.3f} {hit(Jd[cut:]):.3f} {hit(pnl[:cut]):.3f}")


def walk(market, feat, lo, folds, fit_all=False):
    f = feat[lo:]
    r = market["ret"][lo:]
    n = len(f)
    b = [round(i * n / folds) for i in range(folds + 1)]
    out = []
    for k in range(1, folds):
        past = f if fit_all else f[:b[k]]
        mu = np.nanmean(past)
        out.extend(np.sign(np.nan_to_num(f[b[k]:b[k + 1]] - mu)) * r[b[k]:b[k + 1]])
    return o2.long_short_sharpe(out)


feat = J["score"].to_numpy()
four = (o2.long_short_sharpe(pnl), o2.long_short_sharpe(Jd[cut:]), walk(MK, feat, cut, 5, True), walk(MK, feat, cut, 5))
check("l8 s[2], s[4] the four designs give 6.84, 4.90, 0.27 and 0.47",
      all(abs(a - b) < 0.006 for a, b in zip(four, (6.84, 4.90, 0.27, 0.47))), str(np.round(four, 3)))

# l8 s[5], l5 s[8].explain: a noise strategy's annualised Sharpe over T years has standard error about 1/sqrt(T)
g = np.random.default_rng(1)
for T in (0.5, 2.0):
    n = int(252 * T)
    x = g.standard_normal((40000, n))
    sr = x.mean(axis=1) / x.std(axis=1, ddof=1) * math.sqrt(252)
    check(f"l8 sd of a noise Sharpe over T = {T} years is 1/sqrt(T)", abs(sr.std() * math.sqrt(T) - 1) < 0.03, f"{sr.std():.3f}")
# the seeded market's own clean Sharpe varies by about that much across seeds (500 days, T = 1.98)
clean = [o2.long_short_sharpe(asof_pnl(o2.make_market(seed=sd))[0][cut:]) for sd in range(60)]
check("l8 the clean-window Sharpe across 60 seeds has sd near 1/sqrt(500/252) = 0.71",
      abs(np.std(clean, ddof=1) - 0.71) < 0.2, f"mean {np.mean(clean):.2f}, sd {np.std(clean, ddof=1):.2f}")

# l8 s[0], s[1]: sqrt(2 ln N)/sqrt(T) is a generous allowance for the best of N noise Sharpes
ok, det = True, []
for N, T in ((12, 2), (25, 2), (30, 3), (55, 2)):
    best = g.standard_normal((40000, N)).max(axis=1).mean() / math.sqrt(T)
    bound = math.sqrt(2 * math.log(N)) / math.sqrt(T)
    ok &= best < bound
    det.append(f"N={N},T={T}: mean best {best:.2f} < {bound:.2f}")
check("l8 the haircut allowance exceeds the mean best of N noise strategies", ok, "; ".join(det))
best12 = g.standard_normal((200000, 12)).max(axis=1).mean() / math.sqrt(2)
check("l8 s[0].explain the best of 12 over 2 years averages nearer 1.15", abs(best12 - 1.15) < 0.01, f"{best12:.3f}")
check("l8 s[1] the smallest N with allowance >= 2 at T = 2 is 55",
      min(N for N in range(1, 200) if math.sqrt(2 * math.log(N)) / math.sqrt(2) >= 2) == 55)

# l5 s[4]: n-gram shares, and what an opening given to the model does to them (Finding 2, fixed: no story words given)
story = "lenders to corran refused to extend the credit line on friday and the shares fell sharply".split()
model = "lenders to corran refused to extend the credit line on friday and its bonds fell".split()


def share(a, b, n):
    A = [tuple(a[i:i + n]) for i in range(len(a) - n + 1)]
    B = {tuple(b[i:i + n]) for i in range(len(b) - n + 1)}
    return sum(x in B for x in A) / len(A)


check("l5 s[4] 5-gram share 0.6667, 3-gram share 0.7143", abs(share(story, model, 5) - 8 / 12) < 1e-12 and abs(share(story, model, 3) - 10 / 14) < 1e-12)
# a model that has never seen the story, handed its first p words and echoing them before its own continuation
never = lambda p: story[:p] + ["zz%d" % i for i in range(16 - p)]  # noqa: E731
# fixed: prompted with headline and date only, a model that never saw the story shares no 5-gram;
# an echoed opening would score, which is why the explain says to leave prompted words out of the count
check("l5 s[4] FIXED: with no story words given the share counts only recalled text; an echoed opening would not",
      share(story, never(0), 5) == 0.0 and share(story, never(8), 5) > 0.3,
      f"with an 8-word opening echoed back and nothing remembered, the 5-gram share is already {share(story, never(8), 5):.4f}")

# l7 s[5], s[6]: the masking test's numbers and its band on four headlines (Finding 5)
ch8 = [0.32, 0.04, 0.04, 0.38, 0.03, -0.02, 0.37, 0.04]
ch4 = [0.08, -0.15, -0.01, 0.06]
se8 = statistics.stdev(ch8) / math.sqrt(8)
se4 = statistics.stdev(ch4) / math.sqrt(4)
check("l7 s[4], s[5] mean 0.15, sd 0.1731, standard error 0.0612", abs(statistics.fmean(ch8) - 0.15) < 1e-9 and abs(se8 - 0.0612) < 1e-4)
check("l7 s[6] mean -0.005, standard error 0.0520", abs(statistics.fmean(ch4) + 0.005) < 1e-9 and abs(se4 - 0.0520) < 1e-4)
from scipy import stats  # noqa: E402

t3 = stats.t.ppf(0.975, 3)
gg = np.random.default_rng(3)
x4 = gg.standard_normal((200000, 4))
cover2 = float((np.abs(x4.mean(axis=1)) <= 2 * x4.std(axis=1, ddof=1) / 2).mean())
check("l7 s[6] FIXED: two standard errors (+/-0.10) is a lower bound; the 95% band on four headlines is wider",
      cover2 < 0.9 and t3 * se4 > 2 * se4 and abs(2 * se4 - 0.10) < 0.005,
      f"on n = 4 a two-standard-error band covers the true mean {cover2:.3f} of the time; the 95% multiplier is {t3:.2f}, a band of +/-{t3 * se4:.3f}")

# l5 s[8] option, fixed (Finding 11): four of the eight years are at or before a 2019 cut-off; a one-year buffer takes a fifth
years = list(range(2016, 2024))
check("l5 s[8] FIXED: four of the eight years 2016 to 2023 are at or before a 2019 cut-off, five with a buffer year",
      sum(y <= 2019 for y in years) == 4 and sum(y <= 2020 for y in years) == 5, f"{sum(y <= 2019 for y in years)} of {len(years)}")

# ================================================================ level 3
l11, l12 = lesson("l11-the-agent-loop"), lesson("l12-judging-an-agent")
ns = {}
exec(l11["screens"][8]["widget"]["prelude"], ns)
exec(l11["screens"][8]["widget"]["solution"], ns)
exec(l12["screens"][9]["widget"]["solution"], ns)
ns["parse_question"] = o3.parse_question
exec(l11["screens"][9]["widget"]["solution"], ns)
run_agent, score, run_workflow = ns["run_agent"], ns["score_trajectory"], ns["run_workflow"]


def poor(task):  # the same loop with every error replaced by 'invalid input'
    real = ns["parse_call"], ns["run_call"]
    ns["parse_call"] = lambda r, t: (lambda p: p if p[0] == "ok" else ("error", "invalid input"))(real[0](r, t))
    ns["run_call"] = lambda n, a, t: (lambda p: p if p[0] == "ok" else ("error", "invalid input"))(real[1](n, a, t))
    try:
        return run_agent(task, o3.respond, o3.TOOLS, 8)
    finally:
        ns["parse_call"], ns["run_call"] = real


good = [score(run_agent(t, o3.respond, o3.TOOLS, 8), t) for t in o3.TASKS]
bad = [score(poor(t), t) for t in o3.TASKS]
G = np.array([x["success"] for x in good], dtype=float)
P = np.array([x["success"] for x in bad], dtype=float)
check("l10 s[3], l12 s[1] 16 of 20 succeed with clear errors and 9 with 'invalid input'", G.sum() == 16 and P.sum() == 9)
check("l12 s[1] the four failures are T10, T11, T14 and T20",
      [t["id"] for t, x in zip(o3.TASKS, good) if not x["success"]] == ["T10", "T11", "T14", "T20"])
check("l12 s[6] answer-only grading gives 17 of 20", sum(x["correct"] for x in good) == 17)
dd = G - P
check("l12 s[5] paired gain 0.35 with standard error 0.1094",
      abs(dd.mean() - 0.35) < 1e-12 and abs(dd.std(ddof=1) / math.sqrt(20) - 0.1094) < 1e-4)
check("l12 s[10].explain the paired standard error is below the unpaired one here",
      dd.std(ddof=1) / math.sqrt(20) < math.sqrt(G.var(ddof=1) / 20 + P.var(ddof=1) / 20))
wf = [run_workflow(t, o3.TOOLS)[0] == t["answer"] for t in o3.TASKS]
check("l11 s[9], l12 s[8] the workflow answers 19 of 20 and misses only T12",
      sum(wf) == 19 and [t["id"] for t, w in zip(o3.TASKS, wf) if not w] == ["T12"])
t10 = run_agent(next(t for t in o3.TASKS if t["id"] == "T10"), o3.respond, o3.TOOLS, 8)
check("l11 s[3] the repeat check stops T10 after 3 tool calls", t10["status"] == "repeated" and sum(m_["role"] == "tool" for m_ in t10["messages"]) == 3)

# l11 s[5]: the scripted model reads results from tool messages only
T01 = o3.TASKS[0]
msgs = [o3.task_message(T01), {"role": "assistant", "content": o3.respond([o3.task_message(T01)], [])},
        {"role": "user", "content": {"result": 97.87}}]
check("l11 s[5] a result appended under 'user' is not seen: the scripted model repeats its call",
      o3.respond(msgs, [])["type"] == "tool_call")

# l12 s[3], s[4], s[2]: compounding, and the standard error of a rate and of a difference
gr = np.random.default_rng(5)
sim = (gr.random((200000, 10)) < 0.95).all(axis=1).mean()
check("l12 s[3] ten independent steps at 0.95 succeed 0.5987 of the time", abs(sim - 0.95 ** 10) < 0.004, f"{sim:.4f}")
a = gr.binomial(40, 0.70, 200000) / 40
b = gr.binomial(40, 0.75, 200000) / 40
check("l12 s[4] sd of a rate of 0.70 on 40 tasks is 0.0725 and of the difference of two rates about 0.10",
      abs(a.std() - 0.0725) < 0.001 and abs((b - a).std() - 0.0997) < 0.001, f"{a.std():.4f} {(b - a).std():.4f}")
check("l12 s[4] the higher-rated variant scores no better on about a third of such trials", 0.25 < (b <= a).mean() < 0.40, f"{(b <= a).mean():.3f}")
p20 = gr.binomial(20, 0.8, 200000) / 20
check("l12 s[2] sd of a rate of 0.8 on 20 tasks is 0.0894", abs(p20.std() - 0.0894) < 0.001)


# l9 s[3], s[6], quiz[1]: the validator's verdicts against JSON Schema's own rules (hand-coded from the 2020-12 core)
validate = ns["validate"]
GC = o3.SCHEMAS["get_close"]
check("l9 s[3] three errors for {'ticker': 'Apple Inc.', 'k': 5}", len(validate({"ticker": "Apple Inc.", "k": 5}, GC)) == 3)
check("l9 s[6] only {} passes the no-argument schema",
      validate({}, {"type": "object", "properties": {}, "additionalProperties": False}) == []
      and validate({"when": "now"}, {"type": "object", "properties": {}, "additionalProperties": False}) != []
      and validate("", {"type": "object", "properties": {}, "additionalProperties": False}) != [])
check("l9 quiz[1] true is refused where an integer is wanted (JSON's true is a boolean, not a number)",
      validate({"query": "x", "k": True}, o3.SCHEMAS["search_notes"]) != [] and json.loads("true") is True and isinstance(True, int))

print()
print(f"{len(FAILS)} failing check(s)" + (": " + "; ".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS else 0)
