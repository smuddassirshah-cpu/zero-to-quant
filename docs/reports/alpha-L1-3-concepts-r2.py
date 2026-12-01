#!/usr/bin/env python3
"""Concept checks for alpha L1 to L3, audit round 2 (blind).

Every check loads the content JSON, pulls the value or sentence at its path and tests it.
Three parts:
  A  keys, slips and printed figures recomputed from the item's own inputs or from the mistake a line names;
  B  Monte Carlo on fresh seeds of the lessons' own make_panel(), run with the lessons' own solutions,
     for every claim about what a signal does on the panel (IC, decay, neutralisation, quintile spreads);
  C  code widgets: the count in each `how` against its tests, and (with --pyodide <pkgs>, or ZQ_LOCAL_CDN set)
     extra wrong programs replayed through the page grader, one per mistake a byKey.test-N line names.
Exit 0 when the content is correct. A check that fails because the content is wrong stays failing.
Run from the repo root:  python docs/reports/alpha-L1-3-concepts-r2.py [--seeds 120] [--jobs 4] [--verbose] [--pyodide <pkgs>] [--no-mc]
"""
import json, math, os, re, subprocess, sys, tempfile, warnings
from multiprocessing import Pool

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, "app", "content", "courses", "alpha")
ARGV = sys.argv[1:]


def opt(name, default=None):
    return ARGV[ARGV.index(name) + 1] if name in ARGV and ARGV.index(name) + 1 < len(ARGV) else default


NSEEDS = int(opt("--seeds", "120"))
JOBS = int(opt("--jobs", "4"))
VERBOSE = "--verbose" in ARGV
PYODIDE = opt("--pyodide", os.environ.get("ZQ_LOCAL_CDN"))
_docs = {}


def doc(f):
    if f not in _docs:
        _docs[f] = json.load(open(os.path.join(C, f + ".json"), encoding="utf-8"))
    return _docs[f]


def get(f, path):
    o = doc(f)
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        o = o[int(part[1:-1])] if part.startswith("[") else o[part]
    return o


def slip(f, path, sid):
    for w in get(f, path + ".widget.wrong"):
        if w.get("id") == sid:
            return w["value"]
    raise KeyError(sid)


FAILS, COUNT = [], [0]


def check(name, ok, detail=""):
    COUNT[0] += 1
    if not ok:
        FAILS.append(name)
        print("FAIL %s %s" % (name, detail))
    elif VERBOSE:
        print("ok   %s %s" % (name, detail))


def near(a, b, tol):
    return abs(a - b) <= tol


def has(f, path, pattern):
    """The sentence at the path, if it still makes the claim (else None: the check is skipped)."""
    s = get(f, path)
    return s if re.search(pattern, s) else None


L = {n: f for n, f in zip(range(1, 13), [
    "l1-choosing-a-universe", "l2-splits-and-dividends", "l3-including-the-dead", "l4-returns-panel",
    "l5-momentum-signal", "l6-reversal-signal", "l7-ranks-and-z", "l8-neutralising",
    "l9-information-coefficient", "l10-decay", "l11-quintiles", "l12-combining"])}
CODEFILES = list(L.values()) + ["homework-1", "homework-2", "homework-3"]

# ------------------------------------------------------------------ part A: keys, slips, printed figures


def part_a():
    ln = math.log
    # l1
    check("l1 s5 key", near(get(L[1], "screens[5].widget.answer"), (70 * 2 + 50 * 12.5) / 120, 1e-9))
    check("l1 s5 slip levels", near(slip(L[1], "screens[5]", "levels"), (2 + 12.5) / 2, 1e-9))
    check("l1 q0 key", get(L[1], "quiz[0].widget.answer") == 60 - 1)
    rows = get(L[1], "quiz[1].canvas.params.rows")
    n_in = sum(1 for r in rows if r[1] == "yes" and int(r[2]) >= 60 and float(r[3].strip("£m")) >= 5)
    check("l1 q1 key", get(L[1], "quiz[1].widget.answer") == n_in, str(n_in))
    rows = get(L[1], "screens[2].canvas.params.rows")
    ans = ["r%d" % i for i, r in enumerate(rows) if r[1] == "yes" and int(r[2]) >= 60 and r[3] != "—" and float(r[3].strip("£m")) >= 5]
    check("l1 s2 key", get(L[1], "screens[2].widget.answer") == ans, str(ans))
    # l2
    check("l2 s3 key", near(get(L[2], "screens[3].widget.answer"), (103.66 + 0.52) / 104.39 - 1, 6e-5))
    check("l2 s3 slip price", near(slip(L[2], "screens[3]", "price"), 103.66 / 104.39 - 1, 6e-5))
    check("l2 s3 slip twice", near(slip(L[2], "screens[3]", "twice"), (103.66 + 1.04) / 104.39 - 1, 6e-5))
    t = get(L[2], "screens[4].widget.rows")
    P, S, D = [float(r[1]) for r in t], [float(r[2]) for r in t], [float(r[3]) for r in t]
    for i in range(1, 5):
        check("l2 s4 row %d" % (i + 1), near(t[i][4]["answer"], S[i] * (P[i] + D[i]) / P[i - 1] - 1, 1e-6))
    check("l2 s9 key", near(get(L[2], "screens[9].widget.answer"), 1.005 ** 4 - 1, 3e-4))
    check("l2 q0 key", near(get(L[2], "quiz[0].widget.answer"), 3 * 30.60 / 90 - 1, 1e-9))
    check("l2 q0 slip raw", near(slip(L[2], "quiz[0]", "raw"), 30.60 / 90 - 1, 1e-3))
    check("l2 q2 key", near(get(L[2], "quiz[2].widget.answer"), (39.40 + 0.80) / 40 - 1, 1e-9))
    # l3
    check("l3 s4 key", near(get(L[3], "screens[4].widget.answer"), (12.79 - 11.28) / (13.01 - 11.28), 2e-3))
    check("l3 s9 key", near(get(L[3], "screens[9].widget.answer"), 4 / 187 * 0.709, 1e-4))
    check("l3 s9 slip total", near(slip(L[3], "screens[9]", "total"), 20 / 187 * 0.709, 1e-3))
    check("l3 q1 key", near(get(L[3], "quiz[1].widget.answer"), 10 / 500 * 0.6, 1e-9))
    # l4
    Pp = get(L[4], "screens[1].canvas.params.params.P")
    check("l4 s1 key", near(get(L[4], "screens[1].widget.answer"), Pp[8] / Pp[3] - 1, 1e-6))
    check("l4 s1 slip from4", near(slip(L[4], "screens[1]", "from4"), Pp[4] / Pp[3] - 1, 6e-5))
    r = [0.01, 0.02, -0.01, 0.03, 0.0, 0.01, -0.02]
    t = get(L[4], "screens[3].widget.rows")
    check("l4 s3 row1", near(t[0][2]["answer"], math.prod(1 + x for x in r[1:6]) - 1, 1e-6))
    check("l4 s3 row2", near(t[1][2]["answer"], math.prod(1 + x for x in r[2:7]) - 1, 1e-6))
    check("l4 s4 key", near(get(L[4], "screens[4].widget.answer"), 1.02 * 0.40 - 1, 1e-9))
    check("l4 s4 slip sum", near(slip(L[4], "screens[4]", "sum"), 0.02 - 0.60, 1e-9))
    check("l4 s9 slip log", near(slip(L[4], "screens[9]", "log"), (ln(1.1) + ln(0.9)) / 2, 2e-4))
    check("l4 q1 key", near(get(L[4], "quiz[1].widget.answer"), 1.05 ** 2 - 1, 1e-9))
    check("l4 q3 key", get(L[4], "quiz[3].widget.answer") == 1260 * 200 - 16503)
    # l5
    check("l5 s2 key", get(L[5], "screens[2].widget.answer") == (251 - 21 + 1))
    check("l5 q1 key", near(get(L[5], "quiz[1].widget.answer"), math.exp(0.18) - 1, 1e-4))
    s = get(L[5], "screens[5].explain.text")
    m = re.search(r"score (\d+) trading days after its first return", s)
    check("l5 s5 first score day", m and int(m.group(1)) == 200 + 21 - 1, s[:60])
    # l6
    rr = [-0.02, -0.015, -0.03, 0.005, -0.02]
    check("l6 s2 key", near(get(L[6], "screens[2].widget.answer"), -sum(ln(1 + x) for x in rr), 3e-4))
    check("l6 s2 slip simple", near(slip(L[6], "screens[2]", "simple"), -sum(rr), 2e-4))
    check("l6 s1 key", near(get(L[6], "screens[1].widget.answer"), ln(0.5) / ln(0.8), 0.05))
    check("l6 s8 key", near(get(L[6], "screens[8].widget.answer"), ln(0.5) / ln(0.9), 0.01))
    check("l6 s8 slip inv", near(slip(L[6], "screens[8]", "inv"), ln(0.9) / ln(0.5), 0.01))
    check("l6 q3 key", near(get(L[6], "quiz[3].widget.answer"), 0.8 ** 5, 1e-4))
    # l7
    vals = [12, 8, 5, 180, 2, -3, -6, -10]
    mean = sum(vals) / 8
    check("l7 s0 key", get(L[7], "screens[0].widget.answer") == ["r%d" % i for i, v in enumerate(vals) if v > mean])
    order = sorted(vals)
    score = lambda v: order.index(v) / 7 - 0.5
    t = get(L[7], "screens[2].widget.rows")
    for row, v in zip(t, [-10, 2, 12, 180]):
        check("l7 s2 " + row[0], near(row[1]["answer"], score(v), 6e-4))
    check("l7 s9 key", near(get(L[7], "screens[9].widget.answer"), 0.5 / sum((j + 0.5) / 199 for j in range(100)), 1e-4))
    check("l7 q3 key", near(get(L[7], "quiz[3].widget.answer"), 7 / math.sqrt(8), 1e-3))
    check("l7 q3 slip pop", near(slip(L[7], "quiz[3]", "pop"), 0.875 / math.sqrt((7 * 0.125 ** 2 + 0.875 ** 2) / 8), 2e-3))
    check("l7 q1 key", near(get(L[7], "quiz[1].widget.answer"), (1.5 - 1) / 4 - 0.5, 1e-9))
    # l8
    mom = {"Arc": 0.30, "Bit": 0.27, "Core": 0.24, "Dyn": 0.23, "Ely": 0.10, "Fen": 0.04, "Gar": 0.06, "Hol": -0.04}
    sec = {"Arc": "T", "Bit": "T", "Core": "T", "Dyn": "T", "Ely": "B", "Fen": "B", "Gar": "U", "Hol": "U"}
    sm = {k: sum(mom[x] for x in mom if sec[x] == k) / sum(1 for x in mom if sec[x] == k) for k in "TBU"}
    for row in get(L[8], "screens[2].widget.rows"):
        check("l8 s2 " + row[0], near(row[1]["answer"], mom[row[0]] - sm[sec[row[0]]], 1e-9))
    best = max(mom, key=lambda x: mom[x] - sm[sec[x]])
    check("l8 s1 key", [o["id"] for o in get(L[8], "screens[1].widget.options") if o.get("correct")] == [best], best)
    check("l8 q1 key", near(get(L[8], "quiz[1].widget.answer"), 0.12 - (0.12 + 0.05 - 0.02) / 3, 1e-9))
    # l9
    check("l9 s6 key", near(get(L[9], "screens[6].widget.answer"), 0.0334 * math.sqrt(185 * 12), 0.006))
    check("l9 q0 key", near(get(L[9], "quiz[0].widget.answer"), 1 - 6 * 4 / (5 * 24), 1e-9))
    check("l9 q2 key", near(get(L[9], "quiz[2].widget.answer"), 0.02 / 0.09 * math.sqrt(60), 0.006))
    pts = get(L[9], "screens[4].canvas.params.points")
    import numpy as np
    from scipy import stats
    x, y = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    s = get(L[9], "screens[4].explain.text")
    check("l9 s4 pearson -0.44", near(np.corrcoef(x, y)[0, 1], -0.44, 0.006) and "−0.44" in s, "%.3f" % np.corrcoef(x, y)[0, 1])
    check("l9 s4 rank 0.41", near(stats.spearmanr(x, y)[0], 0.41, 0.006) and "0.41" in s, "%.3f" % stats.spearmanr(x, y)[0])
    check("l9 s4 without takeover", near(np.corrcoef(x[1:], y[1:])[0, 1], 0.92, 0.006) and near(stats.spearmanr(x[1:], y[1:])[0], 0.93, 0.006))
    # l10
    check("l10 s3 key", near(get(L[10], "screens[3].widget.answer"), ln(0.5) / ln(0.995), 0.05))
    check("l10 s5 key", get(L[10], "screens[5].widget.answer") == len(range(0, 1260, 63)))
    check("l10 q2 key", near(get(L[10], "quiz[2].widget.answer"), 0.01 * 4, 1e-9))
    for row in get(L[10], "screens[9].canvas.params.rows"):
        check("l10 s9 table " + row[0], near(float(row[3]), float(row[1]) * math.sqrt(float(row[2])), 0.006))
    # l11
    check("l11 s8 key", get(L[11], "screens[8].widget.answer") == math.ceil(5 * 10 / 23))
    check("l11 q2 key", get(L[11], "quiz[2].widget.answer") == math.ceil(5 * 7 / 12))
    rk = [1, 2, 3, 4.5, 4.5, 6, 7, 8, 9, 10]
    check("l11 s4 key", get(L[11], "screens[4].widget.answer") == sum(1 for r_ in rk if math.ceil(5 * r_ / 10) == 3))
    s = get(L[11], "screens[2].explain.text")
    m = re.search(r"averaged ([\d.]+)% a month with an sd of ([\d.]+)%.*Sharpe of ([\d.]+)", s)
    check("l11 s2 Sharpe from its mean and sd", m and near(float(m.group(1)) / float(m.group(2)) * math.sqrt(12), float(m.group(3)), 0.006))
    # l12
    mix = lambda i1, i2, w1, w2, rho: (w1 * i1 + w2 * i2) / math.sqrt(w1 * w1 + w2 * w2 + 2 * w1 * w2 * rho)
    check("l12 s6 key", near(get(L[12], "screens[6].widget.answer"), mix(0.02, 0.0242, 0.5, 0.5, -0.019), 6e-5))
    rows = get(L[12], "screens[10].canvas.params.rows")
    check("l12 s10 book+A", near(float(rows[1][3]), mix(0.05, 0.03, 0.8, 0.2, 0.8), 6e-4))
    check("l12 s10 book+B", near(float(rows[2][3]), mix(0.05, 0.02, 0.8, 0.2, 0.05), 6e-4))
    check("l12 q0 key", near(get(L[12], "quiz[0].widget.answer"), mix(0.02, 0.02, 0.5, 0.5, 0), 6e-5))
    # reviews and homework
    check("rev1 r-bias", near(get("review-1", "items[2].widget.answer"), 8 / 250 * 0.75, 1e-9))
    check("rev1 r-fwd3", near(get("review-1", "items[3].widget.answer"), 1.01 * 0.98 * 1.03 - 1, 1e-6))
    check("rev1 r-same", near(get("review-1", "items[5].widget.answer"), 2 * (74.25 + 0.75) / 150 - 1, 1e-12))
    check("rev1 r-death", near(get("review-1", "items[7].widget.answer"), (0.04 - 0.02 + 1.03 * 0.5 - 1) / 3, 1e-9))
    k = next(k for k in range(1, 61) if ((60 - k) + 10 * k) / 60 >= 5)
    check("rev1 r-trail", get("review-1", "items[8].widget.answer") == k, str(k))
    check("rev2 r-mom", near(get("review-2", "items[0].widget.answer"), ln(52 / 40), 1e-4))
    check("rev2 r-rank-tie", near(get("review-2", "items[2].widget.answer"), (3 - 1) / 5 - 0.5, 1e-9))
    check("rev2 r-clip-n", get("review-2", "items[7].widget.answer") == next(n for n in range(2, 99) if (n - 1) / math.sqrt(n) > 3))
    check("rev2 r-halflife", near(get("review-2", "items[8].widget.answer"), math.sqrt(0.5), 1e-4))
    d = [a - b for a, b in zip([3, 1, 2, 6, 4, 5], range(1, 7))]
    check("rev3 r-six-ranks", near(get("review-3", "items[0].widget.answer"), 1 - 6 * sum(v * v for v in d) / (6 * 35), 6e-4))
    check("rev3 r-half-life", near(get("review-3", "items[2].widget.answer"), ln(0.5) / ln(0.97), 0.05))
    check("rev3 r-mix", near(get("review-3", "items[3].widget.answer"), mix(0.03, 0.01, 0.75, 0.25, 0.2), 6e-5))
    check("rev3 r-overlap", near(get("review-3", "items[4].widget.answer"), 6.1 / math.sqrt(5), 0.006))
    check("rev3 r-breadth", near(get("review-3", "items[8].widget.answer"), 0.02 * math.sqrt(400 * 52), 0.006))
    check("hw1 h-three", near(get("homework-1", "items[3].widget.answer"), 96 / 3 - 31.60, 1e-9))
    check("hw1 h-infer", near(get("homework-1", "items[4].widget.answer"), 0.024 * 400 / 0.6, 1e-9))
    sig, beta = np.array([0.10, 0.04, 0.07, -0.01]), np.array([1.2, 0.8, 1.0, 1.0])
    X = np.column_stack([np.ones(4), beta])
    res = sig - X @ np.linalg.lstsq(X, sig, rcond=None)[0]
    check("hw2 h-resid", near(get("homework-2", "items[4].widget.answer"), res[0], 1e-9))
    check("hw2 h-first-score", get("homework-2", "items[6].widget.answer") == 150 + 21 - 1)
    check("hw3 h-t-36", near(get("homework-3", "items[0].widget.answer"), 0.025 / 0.07 * 6, 0.006))
    check("hw3 h-overlap-9", near(get("homework-3", "items[1].widget.answer"), 7 / math.sqrt(10), 0.006))
    check("hw3 h-mix-rho", near(get("homework-3", "items[2].widget.answer"), mix(0.03, 0.02, 0.5, 0.5, 0.5), 6e-5))
    check("hw3 h-lag-factor", near(get("homework-3", "items[3].widget.answer"), 0.5 ** (1 / 3), 0.006))
    # Newey-West with the Bartlett weights of the homework, against the true overlap variance h sigma^2 / n
    for f, path, h in [("homework-3", "items[5].explain.text", 21), ("homework-3", "items[8].widget.model", 63)]:
        s = has(f, path, r"about a fifth too small")
        if s:
            kept = (1 + 2 * sum((1 - k / h) ** 2 for k in range(1, h))) / h   # L = h - 1 lags, true rho_k = 1 - k/h
            check("hw3 NW a fifth too small, h=%d" % h, 0.15 <= 1 - math.sqrt(kept) <= 0.25, "%.3f" % (1 - math.sqrt(kept)))
    s = has("homework-3", "items[5].widget.how", r"match statsmodels' HAC t statistic with `use_correction=False`")
    if s:
        import statsmodels.api as sm
        hs = np.array([0.05, -0.02, 0.03, 0.01, 0.04])
        for t in get("homework-3", "items[5].widget.tests")[:2]:
            lags = int(re.search(r"newey_west_t\(hs, (\d+)\)", t["call"]).group(1))
            tv = sm.OLS(hs, np.ones(5)).fit(cov_type="HAC", cov_kwds={"maxlags": lags, "use_correction": False}).tvalues[0]
            check("hw3 Newey-West test with %d lags matches statsmodels HAC" % lags, near(float(t["expect"]), float(tv), 6e-5), "%.4f" % tv)
    s = has(L[12], "quiz[3].explain.text", r"an IC below −0\.0003")
    if s:
        check("l12 q3: a negative weight helps only below rho times momentum's IC", near(-0.019 * 0.0182, -0.0003, 6e-5))
    # review-3 r-half-life: the IC of a component with daily persistence 0.97, by horizon (a derivation, not a simulation)
    s = has("review-3", "items[2].explain.text", r"then flatten")
    if s:
        ich = lambda h: (1 - 0.97 ** h) / (1 - 0.97) / math.sqrt(h)        # edge gathered over h days over noise sqrt(h)
        peak = max(range(1, 400), key=ich)
        check("rev3 r-half-life: IC by horizon flattens after a few weeks", ich(252) / ich(peak) > 0.9,
              "peak at h=%d; by 252 days the IC is %.0f%% of its peak (it falls like 1/sqrt(h), as l10 s8 says)" % (peak, 100 * ich(252) / ich(peak)))
    s = has("review-3", "items[2].explain.text", r"for about two months, then fall slowly")       # fix pass r2: the rewritten sentence
    if s:
        ich = lambda h: (1 - 0.97 ** h) / (1 - 0.97) / math.sqrt(h)
        peak = max(range(1, 400), key=ich)
        check("rev3 r-half-life: IC by horizon peaks near two months (about 42 trading days), then falls", 30 <= peak <= 55 and ich(252) < 0.8 * ich(peak),
              "peak at h=%d; %.0f%% of the peak at 252 days" % (peak, 100 * ich(252) / ich(peak)))


# ------------------------------------------------------------------ part B: Monte Carlo on fresh seeds
NS = {}


def build_ns():
    """The lessons' own code: the last prelude of level 3, then each solution a claim needs."""
    ns = {}
    exec(get(L[12], "screens[8].widget.prelude"), ns)
    for n, sc in [(8, 3), (8, 5), (9, 5), (10, 4), (10, 6), (11, 3), (11, 6)]:
        exec(get(L[n], "screens[%d].widget.solution" % sc), ns)
    return ns


def one_seed(seed):
    import numpy as np, pandas as pd
    if not NS:
        NS.update(build_ns())
    g = NS
    P = g["make_panel"](seed=seed)
    ret = P["ret"]
    lr = np.log1p(ret)
    mom, rev = g["momentum_12_1"](ret), g["reversal_5d"](ret)
    fwd = {h: g["forward_returns"](ret, h) for h in (1, 5, 21, 63)}
    ric = g["rank_ic"]
    t47 = list(range(252, 1238, 21))
    o = {"seed": seed}
    # l5 s6: 12-minus-1 against 12-minus-0
    mom0 = lr.rolling(252, min_periods=200).sum().where(ret.notna())
    icm = ric(mom.iloc[t47], fwd[21].iloc[t47])
    o["mom47"], o["mom0_47"], o["mom47_t"] = icm.mean(), ric(mom0.iloc[t47], fwd[21].iloc[t47]).mean(), icm.mean() / icm.std() * np.sqrt(len(icm))
    # l6 s3: look-backs 1, 5, 21 against the next week, weekly dates
    for k in (1, 5, 21):
        o["rev_look%d" % k] = ric((-lr.rolling(k, min_periods=k).sum()).iloc[::5], fwd[5].iloc[::5]).mean()
    # l8 s7: neutralising
    neu = g["neutralise"](mom.iloc[t47], P["beta"], P["sector"])
    dem = g["demean_by_group"](mom.iloc[t47], P["sector"])
    o["neu47"], o["sec47"] = ric(neu, fwd[21].iloc[t47]).mean(), ric(dem, fwd[21].iloc[t47]).mean()
    o["neu_raw_corr"] = ric(neu, mom.iloc[t47], 3).mean()
    # l10: IC by horizon on dates a horizon apart, both signals
    for h in (1, 5, 21, 63):
        o["mom_h%d" % h] = ric(mom.iloc[::h], fwd[h].iloc[::h]).mean()
        o["rev_h%d" % h] = ric(rev.iloc[::h], fwd[h].iloc[::h]).mean()
    # l10 s1, s2: lagged IC of reversal against the next 5 days
    lag = g["lagged_ic"](rev, fwd[5], list(range(11)))
    for k in range(11):
        o["lag%d" % k] = lag[k]
    # l9 s7: daily dates against 21-day returns
    icd = ric(mom, fwd[21])
    o["mom_daily"], o["mom_daily_se"], o["mom_daily_t"] = icd.mean(), icd.std() / np.sqrt(len(icd)), icd.mean() / icd.std() * np.sqrt(len(icd))
    # l11: quintiles, deciles, whole-sample cut points
    qr = g["quantile_returns"](mom.iloc[t47], fwd[21].iloc[t47], 5)
    st = g["spread_stats"](qr, 12)
    o["q_sharpe"], o["q_mono"] = st["sharpe"], st["monotone"]
    o["d_sharpe"] = g["spread_stats"](g["quantile_returns"](mom.iloc[t47], fwd[21].iloc[t47], 10), 12)["sharpe"]
    m47, f47 = mom.iloc[t47], fwd[21].iloc[t47]
    both = m47.notna() & f47.notna()
    cuts = np.nanquantile(m47.where(both).values, [0.2, 0.4, 0.6, 0.8])
    bucket = pd.DataFrame(np.searchsorted(cuts, m47.values, side="left") + 1, index=m47.index, columns=m47.columns).where(both)
    sp = (f47.where(bucket == 5).mean(axis=1) - f47.where(bucket == 1).mean(axis=1)).dropna()
    o["pool_sharpe"] = sp.mean() / sp.std() * np.sqrt(12)
    top = (bucket == 5).sum(axis=1)
    o["pool_top_min"], o["pool_top_max"] = int(top.min()), int(top.max())
    qrr = g["quantile_returns"](rev.iloc[::5], fwd[5].iloc[::5], 5).mean()
    o["revq_mono"], o["revq_ends"] = bool((qrr.diff().dropna() > 0).all()), bool(qrr[5] > qrr[1])
    # l12: the pair
    wk = slice(0, None, 5)
    o["corr_mr"] = ric(mom.iloc[wk], rev.iloc[wk], 3).mean()
    for w in (0.0, 0.5, 1.0):
        o["mixw_%.1f" % w] = ric(g["combine"]([mom.iloc[wk], rev.iloc[wk]], [w, 1 - w]), fwd[5].iloc[wk]).mean()
    o["rev47"] = ric(rev.iloc[t47], fwd[21].iloc[t47]).mean()
    bef = rev.iloc[t47].index < pd.Timestamp("2022-01-03")          # l12 s9: research months and the months after
    o["rev47_b"] = ric(rev.iloc[t47][bef], fwd[21].iloc[t47][bef]).mean()
    o["rev47_a"] = ric(rev.iloc[t47][~bef], fwd[21].iloc[t47][~bef]).mean()
    for w in [i / 10 for i in range(11)]:
        o["mixm_%.1f" % w] = ric(g["combine"]([mom.iloc[t47], rev.iloc[t47]], [w, 1 - w]), fwd[21].iloc[t47]).mean()
    # l4 s8: a forward return that includes day t
    past5 = lr.rolling(5, min_periods=5).sum()
    b5 = np.expm1(lr.rolling(5, min_periods=5).sum().shift(-4))
    o["leak_a"], o["leak_b"] = ric(past5.iloc[wk], fwd[5].iloc[wk]).mean(), ric(past5.iloc[wk], b5.iloc[wk]).mean()
    b21 = np.expm1(lr.rolling(21, min_periods=21).sum().shift(-20))
    o["momleak_b"] = ric(mom.iloc[t47], b21.iloc[t47]).mean()
    return {k: (float(v) if not isinstance(v, (bool, int)) else v) for k, v in o.items()}


def part_b():
    import numpy as np
    seeds = list(range(1, NSEEDS + 1))                       # fresh seeds; the lessons use 2310
    with Pool(JOBS) as pool:
        rows = pool.map(one_seed, seeds, chunksize=1)
    A = lambda k: np.array([r[k] for r in rows], float)
    mean, se = lambda k: A(k).mean(), lambda k: A(k).std(ddof=1) / math.sqrt(len(rows))
    frac = lambda cond: float(np.mean(cond))
    info = lambda *a: print("  mc", *a) if VERBOSE else None
    n = len(rows)
    info("seeds", n)

    # --- l5 s6: the skip
    p = frac(A("mom0_47") < A("mom47"))
    info("l5 12-1 %.4f, 12-0 %.4f, P(12-0 lower) %.2f" % (mean("mom47"), mean("mom0_47"), p))
    if has(L[5], "screens[6].explain.text", r"falls from 0\.0325 to 0\.0296 when the month is included"):
        check("l5 s6: including the last month lowers momentum's IC on fresh seeds too",
              mean("mom0_47") < mean("mom47") and p > 0.5, "12-1 %.4f, 12-0 %.4f, lower on %.0f%% of seeds" % (mean("mom47"), mean("mom0_47"), 100 * p))

    # --- l6 s3: the 5-day look-back is best
    best5 = frac((A("rev_look5") > A("rev_look1")) & (A("rev_look5") > A("rev_look21")))
    info("l6 look-backs 1/5/21: %.4f %.4f %.4f; 5 best on %.2f" % (mean("rev_look1"), mean("rev_look5"), mean("rev_look21"), best5))
    check("l6 s3: the keyed 5-day look-back has the highest mean IC over fresh seeds",
          mean("rev_look5") > mean("rev_look1") + 2 * se("rev_look1") and mean("rev_look5") > mean("rev_look21") + 2 * se("rev_look21"),
          "%.4f %.4f %.4f" % (mean("rev_look1"), mean("rev_look5"), mean("rev_look21")))

    # --- l8 s7, s9, homework-2 h-cost-of-neutral: neutralising and the IC
    d = A("neu47") - A("mom47")
    p_up = frac(d > 0)
    info("l8 raw %.4f neutral %.4f sector %.4f; change %.4f (se %.4f); P(rise) %.2f; corr %.3f" % (
        mean("mom47"), mean("neu47"), mean("sec47"), d.mean(), d.std(ddof=1) / math.sqrt(n), p_up, mean("neu_raw_corr")))
    for path in ["screens[7].explain.text", "screens[7].feedback.correct", "screens[7].widget.options[2].why", "screens[9].explain.text"]:
        if has(L[8], path, r"about as often"):
            check("l8 %s: on fresh seeds the IC rises about as often as it falls (between a third and two thirds of seeds)" % path, 1 / 3 <= p_up <= 2 / 3,
                  "rose on %.0f%% of %d seeds; mean change %+.4f (se %.4f)" % (100 * p_up, n, d.mean(), d.std(ddof=1) / math.sqrt(n)))
    check("l8 s7 key: the neutral signal keeps most of its order", mean("neu_raw_corr") > 0.85, "%.3f" % mean("neu_raw_corr"))
    check("l8 s7 wrong option 'falls to about zero' is wrong on fresh seeds", mean("neu47") > 0.5 * mean("mom47"))

    # --- l9 s7: overlap inflates t by about sqrt(21)
    infl = A("mom_daily").std(ddof=1) / mean("mom_daily_se")
    info("l9 true se / naive se of the daily mean IC: %.2f (sqrt 21 = 4.58); mean daily t %.1f, monthly t %.2f" % (infl, mean("mom_daily_t"), mean("mom47_t")))
    if has(L[9], "screens[7].explain.text", r"inflated about \$\\sqrt\{21\}"):
        tr = mean("mom_daily_t") / mean("mom47_t")
        check("l9 s7: daily dates against 21-day returns inflate t about sqrt(21) = 4.6 times", 3.5 <= tr <= 5.7,
              "mean daily t over mean monthly t %.2f; true se over naive se %.2f" % (tr, infl))

    # --- l10 s0, s7: the IC by horizon
    info("l10 momentum by horizon: " + " ".join("%.4f" % mean("mom_h%d" % h) for h in (1, 5, 21, 63)))
    info("l10 reversal by horizon: " + " ".join("%.4f" % mean("rev_h%d" % h) for h in (1, 5, 21, 63)))
    check("l10 s0 key: momentum's IC rises from 5 to 63 days", mean("mom_h63") > mean("mom_h5") + 2 * math.hypot(se("mom_h63"), se("mom_h5")))
    check("l10 s0 key: reversal's 63-day IC is about zero", abs(mean("rev_h63")) < 0.012, "%.4f" % mean("rev_h63"))
    per = [mean("mom_h%d" % h) / math.sqrt(h) for h in (1, 5, 21, 63)]
    info("l10 momentum IC/sqrt(h): " + " ".join("%.4f" % v for v in per))
    check("l10 s7 key: momentum's IC over sqrt(h) is flat across horizons (within a third)", max(per) / min(per) < 1.5, " ".join("%.4f" % v for v in per))
    # --- l10 s1, s2: the lagged IC halves at about lag 3
    curve = [mean("lag%d" % k) for k in range(11)]
    info("l10 lagged IC, mean over seeds: " + " ".join("%.4f" % v for v in curve))
    below = next(k for k in range(11) if curve[k] < curve[0] / 2)
    cross = below - 1 + (curve[below - 1] - curve[0] / 2) / (curve[below - 1] - curve[below])
    if has(L[10], "screens[2].explain.text", r"on fresh seeds it halves at about lag 3"):
        check("l10 s2: on fresh seeds the lagged IC halves at about lag 3", 2.4 <= cross <= 3.6, "half crossed at lag %.2f" % cross)
    # --- l10 s9, l12 s7, s9: reversal against a 21-day return
    r21, r5 = mean("rev_h21"), mean("rev_h5")
    info("reversal: 5-day IC %.4f, 21-day IC %.4f (se %.4f), on the 47 monthly dates %.4f (se %.4f)" % (r5, r21, se("rev_h21"), mean("rev47"), se("rev47")))
    info("reversal 21-day IC on the 47 monthly dates: at or above 0.022 on %.0f%% of seeds, at or below 0.0061 on %.0f%%, below 0 on %.0f%%" % (
        100 * frac(A("rev47") >= 0.022), 100 * frac(A("rev47") <= 0.0061), 100 * frac(A("rev47") < 0)))
    info("reversal information a year, IC_h * sqrt(252/h): daily %.2f, weekly %.2f, monthly %.2f" % (
        mean("rev_h1") * math.sqrt(252), r5 * math.sqrt(50.4), r21 * math.sqrt(12)))
    half2 = frac(A("lag2") < A("lag0") / 2)
    info("lagged IC below half its lag-0 value by lag 2 on %.0f%% of seeds" % (100 * half2))
    info_w, info_m = r5 * math.sqrt(252 / 5), r21 * math.sqrt(252 / 21)
    for path, pat in [("screens[9].hints[2].text", r"monthly has almost nothing left"),
                      ("screens[9].widget.options[1].why", r"after its edge has gone: its 21-day IC is 0\.007")]:
        if has(L[10], path, pat):
            check("l10 %s: at monthly dates reversal has almost nothing left (under a fifth of its weekly information a year)" % path,
                  info_m < 0.2 * info_w, "fresh seeds: 21-day IC %.4f (se %.4f), information a year %.2f monthly against %.2f weekly" % (r21, se("rev_h21"), info_m, info_w))
    # fix pass r2: the rewritten l10 s9 and l12 s7 quote fresh-seed figures (the fixer pooled seeds 1 to 120 and 1001 to 1100)
    for f_, path, pat in [(L[10], "screens[9].widget.options[1].why", r"about 0\.018 on fresh seeds"), (L[10], "screens[9].feedback.byKey.monthly", r"about 0\.018 on fresh seeds"),
                          (L[12], "screens[7].prose", r"On fresh seeds it averages about 0\.018, against 0\.028 at 5 days"),
                          (L[12], "screens[7].hints[2].text", r"about 0\.018 on fresh seeds")]:
        if has(f_, path, pat):
            check("%s %s: reversal's 21-day IC is about 0.018 on fresh seeds (and about 0.028 at 5 days)" % (f_, path),
                  abs(r21 - 0.018) < 0.003 and abs(mean("rev47") - 0.018) < 0.003 and abs(r5 - 0.028) < 0.002,
                  "dates 21 apart %.4f, the 47 monthly dates %.4f, 5 days %.4f" % (r21, mean("rev47"), r5))
    for f_, path, pat in [(L[10], "screens[9].explain.text", r"about 0\.30, 0\.20 and 0\.06 on fresh seeds"), (L[10], "screens[9].hints[2].text", r"about 0\.06 on fresh seeds"),
                          (L[12], "screens[7].explain.text", r"falls from about 0\.20 to 0\.06")]:
        if has(f_, path, pat):
            check("%s %s: information a year about 0.30 daily, 0.20 weekly, 0.06 monthly on fresh seeds" % (f_, path),
                  abs(mean("rev_h1") * math.sqrt(252) - 0.30) < 0.015 and abs(info_w - 0.20) < 0.015 and abs(info_m - 0.06) < 0.012,
                  "daily %.3f, weekly %.3f, monthly %.3f" % (mean("rev_h1") * math.sqrt(252), info_w, info_m))
    if has(L[12], "screens[7].widget.options[0].text", r"most of its information a year is lost"):
        im47 = A("rev47") * math.sqrt(12)
        iw5 = A("rev_h5") * math.sqrt(252 / 5)
        check("l12 s7 key: at monthly dates reversal keeps under half its weekly information a year on fresh seeds", im47.mean() < 0.5 * iw5.mean(),
              "monthly %.3f against weekly %.3f; under half on %.0f%% of seeds" % (im47.mean(), iw5.mean(), 100 * frac(im47 < 0.5 * iw5)))
    if has(L[12], "screens[7].widget.options[3].text", r"losing signal"):
        check("l12 s7 wrong option: a monthly date does not turn reversal into a losing signal", mean("rev47") > 2 * se("rev47") and frac(A("rev47") < 0) < 0.1,
              "mean %.4f (se %.4f), negative on %.0f%% of seeds" % (mean("rev47"), se("rev47"), 100 * frac(A("rev47") < 0)))
    if has(L[12], "screens[7].widget.options[2].why", r"from about 0\.028 to 0\.018 on fresh seeds"):
        check("l12 s7 wrong option: the monthly date does not make reversal stronger", mean("rev47") + 2 * se("rev47") < r5, "%.4f against %.4f" % (mean("rev47"), r5))
    if has(L[12], "screens[7].explain.text", r"lifts momentum's IC from about 0\.021 to 0\.028"):
        mm_ = [mean("mixm_%.1f" % (i / 10)) for i in range(11)]
        b_ = mm_.index(max(mm_))
        g_ = A("mixm_%.1f" % (b_ / 10)) - A("mixm_1.0")
        check("l12 s7: at monthly dates the best fixed mix lifts momentum's IC from about 0.021 to 0.028 on fresh seeds",
              abs(mm_[10] - 0.021) < 0.002 and abs(max(mm_) - 0.028) < 0.0015 and g_.mean() > 3 * g_.std(ddof=1) / math.sqrt(n),
              "momentum %.4f, best weight %.1f gives %.4f (gain %.4f, se %.4f)" % (mm_[10], b_ / 10, max(mm_), g_.mean(), g_.std(ddof=1) / math.sqrt(n)))
    if has(L[12], "screens[9].explain.text", r"from a typical 0\.022 to an unusually poor −0\.014 \(fresh seeds average 0\.018\)"):
        pb, pa = frac(A("rev47_b") >= 0.022), frac(A("rev47_a") <= -0.014)
        check("l12 s9: on fresh seeds 0.022 in the research months is typical and -0.014 after is unusual", 0.2 <= pb <= 0.8 and pa < 0.1 and abs(mean("rev47") - 0.018) < 0.003,
              "research months at or above 0.022 on %.0f%% of seeds, months after at or below -0.014 on %.0f%%; full-sample mean %.4f" % (100 * pb, 100 * pa, mean("rev47")))
    lucky = frac(A("rev47") >= 0.022)
    for path, pat in [("screens[9].prose", r"scored 0\.022 at 21 days, by luck"), ("screens[9].explain.text", r"rewarded reversal by luck")]:
        if has(L[12], path, pat):
            check("l12 %s: a 21-day reversal IC of 0.022 is luck (well above its mean on fresh seeds)" % path,
                  mean("rev47") + 2 * A("rev47").std(ddof=1) < 0.022,
                  "fresh-seed mean %.4f (sd %.4f across panels); 0.022 or more on %.0f%% of seeds" % (mean("rev47"), A("rev47").std(ddof=1), 100 * lucky))
    mm = [mean("mixm_%.1f" % (i / 10)) for i in range(11)]
    gain = max(mm) - mm[10]
    info("l12 monthly mix by weight: " + " ".join("%.4f" % v for v in mm) + "; gain of the best fixed weight over momentum %.4f" % gain)
    if has(L[12], "screens[7].widget.options[0].text", r"adds almost nothing"):
        check("l12 s7 key: at monthly dates reversal adds almost nothing to momentum (under 0.002 of IC) on fresh seeds", gain < 0.002,
              "the best fixed weight (%.1f on momentum) lifts the mean IC by %.4f over momentum's %.4f" % (mm.index(max(mm)) / 10, gain, mm[10]))
    # --- l11
    p_pool = frac(A("pool_sharpe") < A("q_sharpe"))
    info("l11 Sharpe per date %.2f, whole-sample cuts %.2f, deciles %.2f; pooled lower on %.2f; deciles lower on %.2f" % (
        mean("q_sharpe"), np.nanmean(A("pool_sharpe")), mean("d_sharpe"), p_pool, frac(A("d_sharpe") < A("q_sharpe"))))
    info("l11 pooled top bucket: min %.0f max %.0f; reversal staircase monotone on %.2f, ends in order on %.2f; momentum monotone on %.2f" % (
        A("pool_top_min").mean(), A("pool_top_max").mean(), frac(A("revq_mono")), frac(A("revq_ends")), frac(A("q_mono"))))
    if has(L[11], "screens[7].explain.text", r"on fresh seeds it falls only about half the time"):
        check("l11 s7: whole-sample cut points lower the spread's Sharpe only about half the time (between a third and two thirds of seeds)", 1 / 3 <= p_pool <= 2 / 3,
              "lower on %.0f%% of %d seeds (mean %.2f against %.2f)" % (100 * p_pool, n, np.nanmean(A("pool_sharpe")), mean("q_sharpe")))
    check("l11 s0 key: reversal's top fifth beats its bottom fifth", frac(A("revq_ends")) > 0.9, "%.2f" % frac(A("revq_ends")))
    if has(L[11], "screens[6].explain.text", r"Fewer shares per bucket means more noise per bucket"):
        check("l11 s6: deciles give a lower spread Sharpe than quintiles on average", mean("d_sharpe") < mean("q_sharpe"))
    # --- l12 s0, s2
    info("l12 corr %.4f; weekly IC mom %.4f rev %.4f equal mix %.4f; mix beats both on %.2f" % (
        mean("corr_mr"), mean("mixw_1.0"), mean("mixw_0.0"), mean("mixw_0.5"), frac((A("mixw_0.5") > A("mixw_1.0")) & (A("mixw_0.5") > A("mixw_0.0")))))
    check("l12 s0 key: momentum and reversal correlate at about zero", abs(mean("corr_mr")) < 0.05, "%.4f" % mean("corr_mr"))
    pred = (0.5 * mean("mixw_1.0") + 0.5 * mean("mixw_0.0")) / math.sqrt(0.5 + 0.5 * mean("corr_mr"))
    check("l12 s5, s6: the mix formula predicts the measured equal-mix IC to within 15%", abs(pred / mean("mixw_0.5") - 1) < 0.15,
          "formula %.4f, measured %.4f" % (pred, mean("mixw_0.5")))
    if has(L[12], "screens[2].prose", r"equal weights give an IC of 0\.0309, above momentum's 0\.0200 and reversal's 0\.0242") \
            and not re.search(r"weaker|smaller|0\.41", get(L[12], "screens[2].explain.text")):
        both = frac((A("mixw_0.5") > A("mixw_1.0")) & (A("mixw_0.5") > A("mixw_0.0")))
        check("l12 s2: the equal mix beats both signals on fresh seeds too (no condition on the weaker IC is stated)", both >= 0.5,
              "it beats both on %.0f%% of seeds: mean IC momentum %.4f, reversal %.4f, equal mix %.4f; (IC1 + IC2)/sqrt 2 beats the larger only above a ratio of 0.41" % (
                  100 * both, mean("mixw_1.0"), mean("mixw_0.0"), mean("mixw_0.5")))
    # --- l4 s8
    info("l4 leak: honest %.4f, with day t %.4f; momentum honest %.4f, one day early %.4f (diff se %.4f)" % (
        mean("leak_a"), mean("leak_b"), mean("mom47"), mean("momleak_b"), (A("momleak_b") - A("mom47")).std(ddof=1) / math.sqrt(n)))
    check("l4 s8 key: a forward return that includes day t fakes a large IC", mean("leak_b") > 0.1 and mean("leak_a") < 0)
    if has(L[4], "screens[8].explain.text", r"is noise, not a leak"):
        dm = A("momleak_b") - A("mom47")
        check("l4 s8: an early 21-day window leaves momentum's IC unchanged on fresh seeds (no shared day, so no leak)",
              abs(dm.mean()) < 3 * dm.std(ddof=1) / math.sqrt(n), "mean change %+.4f (se %.4f)" % (dm.mean(), dm.std(ddof=1) / math.sqrt(n)))
    if has(L[4], "screens[8].explain.text", r"Momentum leaks less this way"):
        dm = A("momleak_b") - A("mom47")
        check("l4 s8: momentum's IC is inflated (a smaller leak) by a forward window that includes day t",
              dm.mean() > 2 * dm.std(ddof=1) / math.sqrt(n), "mean gain %+.4f (se %.4f): no leak, the signal shares no day with either window" % (dm.mean(), dm.std(ddof=1) / math.sqrt(n)))


# ------------------------------------------------------------------ part C: code widgets
def code_widgets():
    for f in CODEFILES:
        d = doc(f)
        for key in ("screens", "quiz", "items"):
            for i, s in enumerate(d.get(key, [])):
                w = s.get("widget") or {}
                if w.get("kind") == "code":
                    yield f, "%s[%d]" % (key, i), s, w


SOL = "{SOLUTION}"
# (file, path, the byKey line that names the mistake, what the mistake is, (old, new) edits of the solution)
EXTRA = [
    (L[2], "screens[5]", 1, "the split day divided by its own ratio (no shift)", [(".shift(-1, fill_value=1.0)", "")]),
    (L[2], "screens[5]", 2, "only the largest later ratio, not the product", [("split[::-1].cumprod()[::-1]", "split[::-1].cummax()[::-1]")]),
    (L[3], "screens[6]", 1, "every cell pooled, not a mean across shares each day", [("ret.mean(axis=1).mean() * 252", "ret.stack().mean() * 252"), ("ret.loc[:, alive].mean(axis=1).mean() * 252", "ret.loc[:, alive].stack().mean() * 252")]),
    (L[3], "screens[6]", 5, "NumPy floats returned", [("round(float(everyone), 4), round(float(survivors), 4)", "round(everyone, 4), round(survivors, 4)")]),
    (L[4], "screens[7]", 1, "rows not sorted by date then name", [('long.sort_values(["date", "name"]).reset_index(drop=True)', "long.reset_index(drop=True)")]),
    (L[4], "screens[7]", 6, "rows sorted by name then date", [('sort_values(["date", "name"])', 'sort_values(["name", "date"])')]),
    (L[4], "screens[7]", 3, "the index not renumbered", [(".reset_index(drop=True)", "")]),
    ("homework-1", "items[1]", 1, "only names entering counted", [("(b & ~a).sum() + (a & ~b).sum()", "(b & ~a).sum()")]),
    ("homework-1", "items[1]", 4, "divided by the later month's size", [("/ a.sum())", "/ b.sum())")]),
    ("homework-1", "items[1]", 3, "an empty month not skipped", [("        if a.sum() == 0:\n            continue\n", "")]),
    ("homework-2", "items[7]", 1, "the weakest ranked highest", [("rank(axis=1, pct=True)", "rank(axis=1, pct=True, ascending=False)")]),
    ("homework-2", "items[7]", 1, "ranked down each column, not across shares", [("rank(axis=1, pct=True)", "rank(axis=0, pct=True)")]),
]


def part_c():
    for f, path, s, w in code_widgets():
        m = re.search(r"Check runs (\d+) hidden tests", w.get("how", ""))
        check("%s %s how count" % (f, path), bool(m) and int(m.group(1)) == len(w["tests"]),
              "how says %s, the widget has %d" % (m.group(1) if m else "nothing", len(w["tests"])))
        for k in (s.get("feedback", {}).get("byKey") or {}):
            t = re.match(r"test-(\d+)$", k)
            if t:
                check("%s %s byKey %s names a test that exists" % (f, path, k), 1 <= int(t.group(1)) <= len(w["tests"]))
    for f, path, test, what, edits in EXTRA:                          # every named mistake has its own byKey line in the JSON
        bk = get(f, path + ".feedback").get("byKey") or {}
        check("%s %s has a byKey test-%d line for: %s" % (f, path, test, what), "test-%d" % test in bk)
    if not PYODIDE:
        print("SKIP the replay of %d extra wrong programs through the page grader (give --pyodide <pkgs> or set ZQ_LOCAL_CDN)" % len(EXTRA))
        return
    tmp = tempfile.mkdtemp(prefix="alpha-r2-")
    byfile = {}
    for f, path, test, what, edits in EXTRA:
        byfile.setdefault(f, json.loads(json.dumps(doc(f))))
    index = {}
    for f, d in byfile.items():
        for key in ("screens", "quiz", "items"):                       # keep only the widgets replayed, with only the extra mutants
            for i, s in enumerate(d.get(key, [])):
                w = s.get("widget") or {}
                if w.get("kind") == "code":
                    w["mutants"] = []
                    s.get("feedback", {}).pop("byKey", None)
    for f, path, test, what, edits in EXTRA:
        s = byfile[f]
        for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
            s = s[int(part[1:-1])] if part.startswith("[") else s[part]
        src = s["widget"]["solution"]
        for old, new in edits:
            if old not in src:
                check("extra mutant applies: %s %s %s" % (f, path, what), False, "the solution no longer holds %r" % old)
            src = src.replace(old, new)
        s["widget"]["mutants"].append({"source": src, "test": test, "symptom": what})
        index[(f, path, len(s["widget"]["mutants"]) - 1)] = (test, what)
    files = []
    for f, d in byfile.items():
        p = os.path.join(tmp, f + ".json")
        json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
        files += ["--file", p]
    r = subprocess.run(["node", "tools/grade-all.mjs", "--local-cdn", PYODIDE, "--code", "--jobs", str(JOBS)] + files,
                       cwd=os.path.join(ROOT, "app"), capture_output=True, text=True)
    out = r.stdout + r.stderr
    if VERBOSE:
        print(out[-3000:])
    for (f, path, i), (test, what) in sorted(index.items()):
        hit = [l for l in out.splitlines() if f + ".json" in l and path + ".widget" in l.replace("#", "") and "mutants[%d]" % i in l]
        hit = hit or [l for l in out.splitlines() if f + ".json" in l and path in l and "mutants[%d]" % i in l]
        detail = re.sub(r"^.*mutants\[\d+\]\s*", "", hit[0]) if hit else ""
        check("%s %s byKey test-%d is the first failure of the mistake it names: %s" % (f, path, test, what), not hit, detail)
    bad = [l for l in out.splitlines() if re.search(r"solution-fails|starter-passes|examples-fail", l)]
    check("the replay files still grade their own solutions", not bad, "; ".join(bad[:3]))


if __name__ == "__main__":
    parts = []
    for name, fn in [("A", part_a), ("C", part_c)] + ([] if "--no-mc" in ARGV else [("B", part_b)]):
        c0, f0 = COUNT[0], len(FAILS)
        fn()
        parts.append("%s %d checks, %d failed" % (name, COUNT[0] - c0, len(FAILS) - f0))
    print("parts: " + "; ".join(parts))
    print("alpha L1-3 concepts r2: %d checks, %d failed" % (COUNT[0], len(FAILS)))
    sys.exit(1 if FAILS else 0)
