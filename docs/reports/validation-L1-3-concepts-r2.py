#!/usr/bin/env python3
"""Concept checks, validation L1 to L3, audit round 2 (blind).

Every check loads the content JSON, pulls the string or value at its path and tests it against a
recomputation, an exact formula or a seeded Monte Carlo. Exit 0 only when every check passes; a check
that fails because the content is wrong stays failing and is a finding in
docs/reviews/audit-validation-1-3-r2.md.

Run from the repo root:  <venv python> docs/reports/validation-L1-3-concepts-r2.py
ZQ_VALIDATION_DIR=<folder> points it at a scratch copy of the course folder (used to prove the paste-ready fixes close the checks).
"""
import json, math, os, re, sys, warnings
from math import comb, sqrt, log, pi, asin
import numpy as np

warnings.filterwarnings("ignore")
ROOT = os.environ.get("ZQ_VALIDATION_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "app", "content", "courses", "validation")
FAILS, N = [], [0]


def J(name):
    return json.load(open(os.path.join(ROOT, name + ".json")))


def get(obj, path):
    for tok in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        obj = obj[int(tok[1:-1])] if tok.startswith("[") else obj[tok]
    return obj


def check(cid, ok, detail=""):
    N[0] += 1
    if ok and detail and os.environ.get("VERBOSE"):
        print(f"ok   {cid}: {detail}")
    if not ok:
        FAILS.append(cid)
        print(f"FAIL {cid}: {detail}")


def has(text, *needles):
    return all(n in text for n in needles)


def near(a, b, tol):
    return abs(a - b) <= tol


def opt(widget, oid):
    return next(o for o in widget["options"] if o["id"] == oid)


def wrong(widget, wid):
    return next(w for w in widget["wrong"] if w["id"] == wid)["value"]


def emax(n):
    """Exact mean of the largest of n standard normals (numerical integration)."""
    from scipy import integrate, stats
    if n == 1:
        return 0.0
    f = lambda x: x * n * stats.norm.pdf(x) * stats.norm.cdf(x) ** (n - 1)
    return integrate.quad(f, -12, 12, limit=400)[0]


# ---------- a native copy of the page's code harness (setup runs in the learner's globals) ----------
def _close(a, b, tol=None):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    if a is None or b is None:
        return a is b
    try:
        if tol:
            return math.isclose(float(a), float(b), rel_tol=0.0, abs_tol=float(tol.get("abs", 0)))
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-9)
    except Exception:
        return a == b


def run_tests(widget, source):
    """Return the 1-based number of the first failing test, or 0 when all pass."""
    for i, t in enumerate(widget["tests"], 1):
        ns = {}
        try:
            exec(widget.get("prelude", ""), ns)
            exec(source, ns)
            if t.get("setup"):
                exec(t["setup"], ns)
            val = eval(t["call"], ns)
            exp = eval(t["expect"], ns)
            ok = _close(val, exp, t.get("tol")) if t.get("compare") == "isclose" else (val == exp)
            if hasattr(ok, "all"):
                ok = bool(ok.all())
        except Exception:
            ok = False
        if not ok:
            return i
    return 0


def prelude_ns(widget):
    ns = {}
    exec(widget["prelude"], ns)
    return ns


# =====================================================================================================
# LEVEL 1
# =====================================================================================================
l1 = J("l1-holding-back")
s = l1["screens"]
sig2 = 0.2025
check("l1.s8.key", near(s[8]["widget"]["answer"], sig2 * sqrt(2 / 200), s[8]["widget"]["tol"]["abs"]))
check("l1.s8.slip.same", near(wrong(s[8]["widget"], "same"), sig2 * sqrt(2 / 50), 0.0005))
check("l1.s8.slip.linear", near(wrong(s[8]["widget"], "linear"), sig2 * sqrt(2 / 50) / 4, 0.0005))
rng = np.random.default_rng(11)
mc = (rng.normal(0, 0.45, (40000, 50)) ** 2).mean(axis=1).std()
check("l1.s8.mc.sd-formula", near(mc, sig2 * sqrt(2 / 50), 0.0012) and has(s[8]["prose"], "about 0.04"), f"MC sd {mc:.4f}")
sd_series = s[1]["canvas"]["params"]["series"][0]["values"]
avg_series = s[1]["canvas"]["params"]["series"][1]["values"]
check("l1.s8.resplit-0.035", near(sd_series[25 - 10], 0.035, 0.0006) and has(s[8]["explain"]["text"], "0.035 at 50 loans"),
      f"canvas sd at 25% = {sd_series[15]}")
check("l1.s8.fpc", near(sig2 * sqrt(2 / 50) * sqrt(1 - 50 / 200), 0.035, 0.001), "finite-population factor explains 0.035")
check("l1.s1.numbers", near(sd_series[0], 0.058, 0.0006) and near(sd_series[-1], 0.022, 0.0006)
      and near(avg_series[0], 0.207, 0.0006) and near(avg_series[-1], 0.215, 0.0006)
      and sd_series[-1] < sd_series[0] / 2 and avg_series[-1] > avg_series[0])
bars20 = [c["value"] for c in s[6]["canvas"]["params"]["categories"]]
check("l1.s6.mean-sd", near(np.mean(bars20), 0.210, 0.001) and near(np.std(bars20), 0.05, 0.005)
      and min(bars20) == 0.142 and bars20.index(min(bars20)) == 15, f"{np.mean(bars20):.4f} {np.std(bars20):.4f}")
bars5 = [c["value"] for c in s[7]["canvas"]["params"]["categories"]]
check("l1.s7.sd-half", near(np.std(bars5), 0.11, 0.006) and min(bars5) == 0.054 and max(bars5) == 0.411
      and 0.4 < np.std(bars5) / np.mean(bars5) < 0.65, f"sd {np.std(bars5):.3f} mean {np.mean(bars5):.3f}")
e20 = emax(20)
check("l1.s11.emax20", near(e20, 1.87, 0.005) and has(s[11]["prose"], "1.87 sds"), f"{e20:.4f}")
check("l1.s11.key", near(s[11]["widget"]["answer"], 0.6 + 1.87 * 0.4, 0.01) and near(wrong(s[11]["widget"], "nosd"), 0.6 + 1.87, 0.01))
q = l1["quiz"]
check("l1.q2", q[1]["widget"]["answer"] == 0.15 * 500 and wrong(q[1]["widget"], "train") == 350 and wrong(q[1]["widget"], "both") == 150)
check("l1.q4", near(q[3]["widget"]["answer"], 2 * sig2 ** 2 / 0.01 ** 2, 5) and near(wrong(q[3]["widget"], "sq"), sig2 * sqrt(2) / 0.01, 1))
check("l1.s3.rows", [r[2]["answer"] for r in s[3]["widget"]["rows"]] == [240, 80, 80, 1])
check("l1.s5.solution", run_tests(s[5]["widget"], s[5]["widget"]["solution"]) == 0)
check("l1.s9.byKey", run_tests(s[9]["widget"], "def is_touched(log):\n    uses=[e for e in log if e[1]=='test']\n    return len(uses)!=1 or uses[0][0]!='final'\n") == 3
      and run_tests(s[9]["widget"], "def is_touched(log):\n    uses=[e for e in log if e[1]=='test']\n    return any(a!='final' for a,r in uses)\n") == 4)

# ---- l2
l2 = J("l2-rotating-folds")
s = l2["screens"]
from sklearn.model_selection import KFold, TimeSeriesSplit, check_cv, GridSearchCV, cross_val_score, LeaveOneOut
from sklearn.linear_model import LinearRegression, Ridge, Lasso, LogisticRegression
from sklearn.neighbors import KNeighborsRegressor, KNeighborsClassifier
order = [te for _, te in KFold(5, shuffle=True, random_state=0).split(np.zeros(20))]
blocks = " | ".join(", ".join(str(i + 1) for i in te) for te in order)
stated = re.search(r"shuffled order is `([^`]+)`", s[2]["prose"]).group(1)
check("l2.s2.shuffled-order", sorted(map(int, re.findall(r"\d+", stated.split("|")[2]))) == sorted(int(i) + 1 for i in order[2])
      and [sorted(map(int, re.findall(r"\d+", b))) for b in stated.split("|")] == [sorted(int(i) + 1 for i in te) for te in order], stated)
grid = {f"r{r + 1}c{c + 1}": r * 5 + c + 1 for r in range(4) for c in range(5)}
check("l2.s2.key", sorted(grid[i] for i in s[2]["widget"]["answer"]) == sorted(int(i) + 1 for i in order[2]))
vals = [c["value"] for c in s[4]["canvas"]["params"]["categories"]]
check("l2.s4.table", near(s[4]["widget"]["rows"][0][1]["answer"], np.mean(vals), 0.001) and near(s[4]["widget"]["rows"][1][1]["answer"], max(vals) - min(vals), 0.001)
      and near(np.std(vals), 0.028, 0.0006))
p_one = comb(285, 60) / comb(300, 60)
rng = np.random.default_rng(5)
draws = rng.multivariate_hypergeometric([60] * 5, 15, size=400000)
p_some = (draws == 0).any(axis=1).mean()
check("l2.s7.empty-fold", near(p_one, 0.03, 0.005) and near(p_some, 0.16, 0.012) and has(s[7]["explain"]["text"], "3% chance", "16% chance"),
      f"one fold {p_one:.4f}, some fold {p_some:.4f}")
check("l2.s7.key", s[7]["widget"]["answer"] == 15 / 5)
ns = prelude_ns(s[8]["widget"])
X, y = ns["make_loans"](200, 3, 7)
tab = s[5]["canvas"]["params"]["rows"]
got = []
for k in (2, 5, 10):
    got.append(-cross_val_score(LinearRegression(), X, y, cv=KFold(k, shuffle=True, random_state=0), scoring="neg_mean_squared_error").mean())
got.append(-cross_val_score(LinearRegression(), X, y, cv=LeaveOneOut(), scoring="neg_mean_squared_error").mean())
check("l2.s5.table", all(near(g, float(r[2]), 0.00006) for g, r in zip(got, tab)), str([round(g, 4) for g in got]))


def loo_and_kfold(rng, n, p, k):
    Xr = rng.normal(0, 1, (n, p))
    beta = np.zeros(p)
    beta[:3] = [0.6, -0.4, 0.3][:p]
    yr = 2.5 + Xr @ beta + rng.normal(0, 0.45, n)
    A = np.column_stack([np.ones(n), Xr])
    H = A @ np.linalg.solve(A.T @ A, A.T)
    res = yr - H @ yr
    loo = np.mean((res / (1 - np.diag(H))) ** 2)
    idx = rng.permutation(n)
    errs = []
    for f in np.array_split(idx, k):
        m = np.ones(n, bool)
        m[f] = False
        c = np.linalg.lstsq(A[m], yr[m], rcond=None)[0]
        errs.append((A[f] @ c - yr[f]) ** 2)
    return loo, np.concatenate(errs).mean()


rng = np.random.default_rng(202)
sims = np.array([loo_and_kfold(rng, 200, 3, 5) for _ in range(6000)])
ratio = sims[:, 0].std() / sims[:, 1].std()
check("l2.s5.mc.loo-vs-5fold", 0.95 <= ratio <= 1.0 and has(s[5]["explain"]["text"], "a percent or two less"),
      f"sd(LOO)/sd(5-fold) = {ratio:.4f} over 6000 datasets")
check("l2.q3.overlap", has(l2["quiz"][2]["explain"]["text"], "89%") and near(0.8 / 0.9, 0.89, 0.005))
check("l2.q2", l2["quiz"][1]["widget"]["answer"] == 403 // 5 + 1)
check("l2.s11.rmse", near(sqrt(0.21), 0.458, 0.0006) and has(s[11]["explain"]["text"], "0.458"))
check("l2.s3.byKey", {m["test"] for m in s[3]["widget"]["mutants"]} >= {1, 3})

# ---- l3
l3 = J("l3-tuning")
s = l3["screens"]
pts = {p["id"]: p["y"] for p in s[3]["canvas"]["state"]["points"]}
segs = {g["id"]: g for g in s[3]["canvas"]["state"]["segments"]}
sd_best = (segs["e6"]["to"][1] - segs["e6"]["from"][1]) / 2
limit = pts["a6"] + sd_best
qual = [k for k, v in pts.items() if v <= limit]
check("l3.s3.limit", near(limit, 0.2224, 0.0002) and max(qual, key=lambda k: int(k[1:])) == s[3]["widget"]["answer"][0] and min(pts, key=pts.get) == "a6")


def ridge_cv(rng, n=200, p=15, alpha=10.0, k=5):
    Xr = rng.normal(0, 1, (n, p))
    beta = np.zeros(p)
    beta[:3] = [0.6, -0.4, 0.3]
    yr = 2.5 + Xr @ beta + rng.normal(0, 0.45, n)
    idx = rng.permutation(n)
    out = []
    for f in np.array_split(idx, k):
        m = np.ones(n, bool)
        m[f] = False
        mx, my = Xr[m].mean(0), yr[m].mean()
        Xc = Xr[m] - mx
        c = np.linalg.solve(Xc.T @ Xc + alpha * np.eye(p), Xc.T @ (yr[m] - my))
        out.append(np.mean(((Xr[f] - mx) @ c + my - yr[f]) ** 2))
    return np.mean(out), np.std(out)


rng = np.random.default_rng(303)
rc = np.array([ridge_cv(rng) for _ in range(5000)])
ratio = rc[:, 1].mean() / rc[:, 0].std()
check("l3.s3.mc.wider-band", 1.5 <= ratio <= 2.05, f"ratio {ratio:.3f}")
check("l3.s3.mc.nearly-twice", "nearly twice the true noise of the mean" not in s[3]["explain"]["text"] or 1.85 <= ratio <= 2.05,
      f"mean fold sd / sd of the CV mean = {ratio:.3f} over 5000 datasets")
check("l3.s3.mc.se-too-small", rc[:, 1].mean() / sqrt(5) < rc[:, 0].std(), "sd/sqrt(k) understates the noise of the mean")
check("l3.s4.terms", has(s[4]["explain"]["text"], "119 terms") and comb(7 + 3, 3) - 1 == 119 and 15 * 5 == 75)
cells = s[4]["canvas"]["params"]["cells"]
flat = {(r, c): float(cells[r][c]) for r in range(3) for c in range(5)}
check("l3.s4.key", min(flat, key=flat.get) == (1, 2) and s[4]["widget"]["answer"] == ["r2c3"])
check("l3.s6.byKey7", run_tests(s[6]["widget"], "def pick_one_se(means, sds, alphas):\n    b=min(range(len(means)), key=lambda i: means[i])\n    lim=means[b]+sds[b]\n    return [a for a,m in zip(alphas,means) if m<=lim][-1]\n") == 7
      and run_tests(s[6]["widget"], s[6]["widget"]["solution"]) == 0)
Xn = np.random.default_rng(0).normal(size=(60, 3))
yn = Xn[:, 0] + np.random.default_rng(1).normal(size=60)
g = GridSearchCV(Ridge(), {"alpha": [1.0, 1.0, 5.0]}, cv=KFold(5)).fit(Xn, yn)
check("l3.q2.tie-first", g.best_index_ == 0 and has(l3["quiz"][1]["explain"]["text"], "first in the list"))
cvobj = check_cv(5, yn, classifier=False)
check("l3.q4.cv5", isinstance(cvobj, KFold) and cvobj.shuffle is False)
check("l3.s1.key", s[1]["widget"]["answer"] == ["a6"])

# ---- l4
l4 = J("l4-nested")
s = l4["screens"]
v = s[4]["canvas"]["state"]["values"]
gaps = {k: v["nested"][k] - v["inner"][k] for k in ("ridge", "single", "pair")}
check("l4.s4.gaps", near(s[4]["widget"]["answer"], gaps["pair"], 0.0005) and near(wrong(s[4]["widget"], "ridge"), gaps["ridge"], 0.0005)
      and has(s[4]["explain"]["text"], "0.0040", "0.0072", "0.0179") and near(gaps["single"], 0.0072, 0.00006))
check("l4.s3.fits", [r[1]["answer"] for r in s[3]["widget"]["rows"]] == [250, 5, 255] and has(s[3]["explain"]["text"], "needs 51") and 5 * 10 + 1 == 51)
tb = s[8]["canvas"]["params"]["rows"]
check("l4.s8.mean", near(np.mean([float(r[2]) for r in tb[:5]]), float(tb[5][2]), 0.00006))
check("l4.s11.key", near(s[11]["widget"]["answer"], 0.03 / 0.2, 0.005) and near(wrong(s[11]["widget"], "other"), 0.03 / 0.17, 0.005))
check("l4.s10.byKey1", run_tests(s[10]["widget"], "def count_fits(a,b,c):\n    return a*b*c\n") == 1 and run_tests(s[10]["widget"], s[10]["widget"]["solution"]) == 0)
check("l4.q4", l4["quiz"][3]["widget"]["answer"] == 10 * (10 * 20 + 1) and has(opt(l4["quiz"][2]["widget"], "nested")["why"], "510") and 10 * (10 * 5 + 1) == 510)


def cv_mse_cols(Xr, yr, cols, folds):
    n = len(yr)
    tot = 0.0
    for f in folds:
        m = np.ones(n, bool)
        m[f] = False
        A = np.column_stack([np.ones(m.sum()), Xr[m][:, cols]])
        c = np.linalg.lstsq(A, yr[m], rcond=None)[0]
        tot += np.mean((np.column_stack([np.ones(len(f)), Xr[f][:, cols]]) @ c - yr[f]) ** 2)
    return tot / len(folds)


def cv_mse_ridge(Xr, yr, alpha, folds):
    n, p = Xr.shape
    tot = 0.0
    for f in folds:
        m = np.ones(n, bool)
        m[f] = False
        mx, my = Xr[m].mean(0), yr[m].mean()
        Xc = Xr[m] - mx
        c = np.linalg.solve(Xc.T @ Xc + alpha * np.eye(p), Xc.T @ (yr[m] - my))
        tot += np.mean(((Xr[f] - mx) @ c + my - yr[f]) ** 2)
    return tot / len(folds)


def folds_of(idx, seed, k=5):
    return [idx[te] for _, te in KFold(k, shuffle=True, random_state=seed).split(idx)]


def selection_gap(Xr, yr, settings, scorer):
    """(inner best, nested) for 'pick the setting with the lowest 5-fold CV MSE', 5 x 5 folds, seed 0."""
    allidx = np.arange(len(yr))
    outer = folds_of(allidx, 0)
    inner_best = min(scorer(Xr, yr, st, outer) for st in settings)
    nested = 0.0
    for f in outer:
        tr = np.setdiff1d(allidx, f)
        inner = [np.searchsorted(tr, g) for g in folds_of(tr, 0)]
        best = min(settings, key=lambda st: scorer(Xr[tr], yr[tr], st, inner))
        nested += scorer(Xr, yr, best, [f])
    return inner_best, nested / 5


import itertools
ns4 = prelude_ns(s[5]["widget"])
Xz, yz = ns4["make_noise"](200, 15, 71)
alph = [0.1, 1, 10, 100, 1000, 10000]
singles = [[j] for j in range(15)]
pairs = [list(c) for c in itertools.combinations(range(15), 2)]
ib, ne = selection_gap(Xz, yz, alph, cv_mse_ridge)
check("l4.s4.repro.ridge", near(ib, v["inner"]["ridge"], 0.0002) and near(ne, v["nested"]["ridge"], 0.0002), f"{ib:.4f} {ne:.4f}")
ib1, ne1 = selection_gap(Xz, yz, singles, cv_mse_cols)
check("l4.s4.repro.single", near(ib1, v["inner"]["single"], 0.0002) and near(ne1, v["nested"]["single"], 0.0002), f"{ib1:.4f} {ne1:.4f}")
ib2, ne2 = selection_gap(Xz, yz, pairs, cv_mse_cols)
check("l4.s4.repro.pair", near(ib2, v["inner"]["pair"], 0.0002) and near(ne2, v["nested"]["pair"], 0.0002), f"{ib2:.4f} {ne2:.4f}")
bars15 = [c["value"] for c in l4["screens"][0]["canvas"]["params"]["categories"]]
check("l4.s0.best-of-15", min(bars15) == 0.1647 and bars15.index(min(bars15)) == 14 and near(ib1, 0.1647, 0.0002))
A15 = np.column_stack([np.ones(200), Xz[:, 14]])
b15 = np.linalg.lstsq(A15, yz, rcond=None)[0][1]
fb0 = l4["screens"][0]["feedback"]["correct"]
check("l4.s0.fresh-loans", has(fb0, "0.2010", "0.1971") and near(b15 ** 2, 0.2010 - 0.1971, 0.002) and near(0.1971, 0.2025 * (1 + 1 / 200), 0.012),
      f"fitted slope squared {b15 ** 2:.4f} is the extra error a noise slope adds on fresh loans; printed gap {0.2010 - 0.1971:.4f}")
fresh = {"ridge": [], "single": [], "pair": []}
for sd in range(1000, 1040):
    Xf, yf = ns4["make_noise"](200, 15, sd)
    for name, sets, sc in (("ridge", alph, cv_mse_ridge), ("single", singles, cv_mse_cols), ("pair", pairs, cv_mse_cols)):
        a, b = selection_gap(Xf, yf, sets, sc)
        fresh[name].append((b - a) / b)
fm = {k: float(np.mean(x)) for k, x in fresh.items()}
check("l4.s4.mc.gaps-1-4-6", 0.0 <= fm["ridge"] <= 0.03 and 0.02 <= fm["single"] <= 0.065 and 0.04 <= fm["pair"] <= 0.09
      and fm["ridge"] < fm["single"] < fm["pair"] and has(s[4]["explain"]["text"], "average 1%, 4% and 6%"),
      f"fresh-seed mean gaps (share of nested) {fm}")

# ---- review-1, homework-1, problems-1
r1 = J("review-1")["items"]
check("r1.numbers", r1[0]["widget"]["answer"] == 120 and r1[3]["widget"]["answer"] == 9 and r1[6]["widget"]["answer"] == 3 * (4 * 6 + 1))
rows = r1[4]["canvas"]["params"]["rows"]
lim = min(float(r[1]) for r in rows) + 0.02
check("r1.r5.one-se", max(float(r[0]) for r in rows if float(r[1]) <= lim + 1e-12) == 10 and opt(r1[4]["widget"], "a10").get("correct"))
check("r1.r8.12pct", near((0.170 - 0.150) / 0.170, 0.12, 0.005) and has(r1[7]["explain"]["text"], "12% too low"))
h1 = J("homework-1")["items"]
check("h1.h5", near(h1[4]["widget"]["answer"], 0.25 * sqrt(2 / 200), 0.0005) and near(wrong(h1[4]["widget"], "sigma"), 0.5 * 0.1, 0.0005))
pe = comb(400, 25) / comb(500, 25)
check("h1.h6", near(h1[5]["widget"]["answer"], pe, 0.0002) and near(wrong(h1[5]["widget"], "indep"), 0.8 ** 25, 0.0001), f"{pe:.5f}")
check("h1.h9", h1[8]["widget"]["answer"] == 5 * (3 * 8 + 1) and 5 * (5 * 40 + 1) == 1005 and has(h1[3]["model"], "1005"))
nsh = prelude_ns(h1[1]["widget"])
exec(h1[1]["widget"]["solution"], nsh)
Xh, yh = nsh["make_loans"](200, 15, 52)
d13 = nsh["paired_fold_diff"](Xh, yh, 1, 3, 5, 0)
raw = -cross_val_score(Ridge(alpha=1), Xh, yh, cv=KFold(5, shuffle=True, random_state=0), scoring="neg_mean_squared_error")
check("h1.h2.explain", near(d13[1], 0.002, 0.0006) and near(raw.std(), 0.03, 0.003) and has(h1[1]["explain"]["text"], "sd 0.002", "0.027"),
      f"paired sd {d13[1]}, raw fold sd {raw.std():.4f}")
check("h1.h1.noise", abs(0.2253 - 0.2165) < sig2 * sqrt(2 / 100))
p1 = J("problems-1")["items"]
fl = p1[0]["parts"]
pf = comb(864, 12) / comb(1152, 12)
pp = comb(576, 12) / comb(1152, 12)
p3 = comb(288, 12) / comb(1152, 12)
some = 4 * pf - 6 * pp + 4 * p3
check("p1.flood", fl[0]["widget"]["answer"] == 288 and fl[1]["widget"]["answer"] == 648 and fl[2]["widget"]["answer"] == 864
      and near(fl[3]["widget"]["answer"], pf, 6e-5) and near(pp, 0.00023, 0.000006) and near(fl[4]["widget"]["answer"], some, 0.0005)
      and near(wrong(fl[3]["widget"], "independent"), 0.75 ** 12, 5e-5) and near(wrong(fl[4]["widget"], "independent-folds"), 1 - (1 - 0.0311) ** 4, 0.0004),
      f"{pf:.6f} {pp:.6f} {some:.5f}")
van = p1[1]["parts"]
f5 = [1.84, 2.11, 1.97, 2.26, 1.92]
check("p1.van", near(van[0]["widget"]["answer"], np.mean(f5), 0.005) and near(van[1]["widget"]["answer"], np.std(f5), 0.0005)
      and near(wrong(van[1]["widget"], "ddof-one"), np.std(f5, ddof=1), 0.0005) and near(van[2]["widget"]["answer"], 2.02 + 0.149, 0.0005)
      and van[3]["widget"]["answer"] == 10 and near(van[4]["widget"]["answer"], 1000 * sqrt(2.25), 5))
ar = p1[2]["parts"]
check("p1.arrears", ar[0]["widget"]["answer"] == 109 and ar[1]["widget"]["answer"] == 436 and ar[2]["widget"]["answer"] == 400
      and near(ar[3]["widget"]["answer"], 40 / 480 - 40 / 640, 1e-4) and ar[4]["widget"]["answer"] == 10 * 109
      and 0.0625 / 9 <= 0.007 < 0.0625 / 8)
rent = p1[3]["parts"]
e16 = emax(16)
check("p1.rent", near(rent[0]["widget"]["answer"], 0.81 * sqrt(2 / 600), 7e-5) and near(e16, 1.766, 0.0006)
      and near(rent[1]["widget"]["answer"], 0.81 - 1.766 * 0.0468, 0.0005) and near(rent[2]["widget"]["answer"], 0.083 / 0.81, 0.0005)
      and rent[3]["widget"]["answer"] == math.ceil(2 * (1.766 / 0.04) ** 2), f"E max16 {e16:.4f}")
check("p1.rent.fpc", near(0.0468 * sqrt(1 - 600 / 3000), 0.042, 0.0006) and has(rent[1]["explain"]["text"], "nearer 0.042", "nearer 0.74")
      and near(0.81 - 1.766 * 0.042, 0.74, 0.006))

# =====================================================================================================
# LEVEL 2
# =====================================================================================================
l5 = J("l5-shuffling-lies")
s = l5["screens"]
cells = [int(c) for c in s[0]["canvas"]["params"]["cells"][0]]
sand = sum(1 for i in range(15) if 0 < i < 14 and cells[i - 1] != cells[i] and cells[i + 1] != cells[i])
check("l5.s1.key", s[1]["widget"]["answer"] == sand == 13)
both = (800 / 999) * (799 / 998)
one = 1 - (199 / 999) * (198 / 998)
check("l5.s1.shares", near(both, 0.64, 0.006) and near(one, 0.96, 0.006) and has(s[1]["explain"]["text"], "about 64%", "96%"), f"{both:.3f} {one:.3f}")
w6 = s[6]["widget"]
ns5 = prelude_ns(w6)
exec(w6["solution"], ns5)
Xv, yv = ns5["make_vol"](7)
sh, od = ns5["shuffled_vs_ordered"](Xv, yv, 0)
bar = s[2]["canvas"]["state"]["values"]
check("l5.s2.bars", near(sh, bar["shuf"], 1e-4) and near(od, bar["ord"], 1e-4) and near(s[2]["widget"]["answer"], od / sh, 0.02), f"{sh} {od}")
exec(s[4]["widget"]["solution"], ns5)
check("l5.s4.acf", near(ns5["autocorr"](yv, 1), 0.95, 0.005) and near(ns5["autocorr"](yv, 20), 0.70, 0.005))
adj, dist = [], []
for tr, te in KFold(5, shuffle=True, random_state=0).split(Xv):
    nn = KNeighborsRegressor(n_neighbors=1).fit(Xv[tr], yv[tr]).kneighbors(Xv[te], return_distance=False)[:, 0]
    adj += list(np.abs(tr[nn] - te) == 1)
nn = KNeighborsRegressor(n_neighbors=1).fit(Xv[:800], yv[:800]).kneighbors(Xv[800:], return_distance=False)[:, 0]
med = float(np.median(np.arange(800, 1000) - nn))
check("l5.s3.facts", near(np.mean(adj), 0.69, 0.01) and near(med, 272, 1.01) and near(yv[800:].mean(), 22.4, 0.06) and near(yv[:800].mean(), 15.2, 0.06)
      and has(s[3]["prose"], "69%", "median 272", "22.4%", "15.2%"), f"adjacent {np.mean(adj):.3f}, median {med}, means {yv[800:].mean():.2f} {yv[:800].mean():.2f}")
r16 = []
for sd in range(16):
    a, b = ns5["shuffled_vs_ordered"](*ns5["make_vol"](sd), 0)
    r16.append(b / a)
rf = []
for sd in range(100, 140):
    a, b = ns5["shuffled_vs_ordered"](*ns5["make_vol"](sd), 0)
    rf.append(b / a)
luck = opt(s[3]["widget"], "luck")["why"]
check("l5.s3.16-seeds", has(luck, "seeds 0 to 15", "1.2 to 3.4") and near(min(r16), 1.2, 0.06) and near(max(r16), 3.4, 0.06),
      f"seeds 0-15 ratio range {min(r16):.2f} to {max(r16):.2f}")
check("l5.s3.fresh-seeds-same-way", min(rf) > 1.0, f"fresh seeds 100-139: min ratio {min(rf):.2f}, max {max(rf):.2f}, {sum(r <= 1 for r in rf)} of 40 at or below 1")
bl = -cross_val_score(KNeighborsRegressor(n_neighbors=5), Xv, yv, cv=KFold(5), scoring="neg_mean_squared_error").mean()
_tc = sorted(int(c[3:]) for c in s[7]["canvas"]["state"]["shade"]["test"]["ids"])
_ncol = s[7]["canvas"]["params"]["cols"]
check("l5.s7.blocked", near(bl, 7.10, 0.006) and has(s[7]["explain"]["text"], "7.10") and s[7]["widget"]["answer"] == _ncol - _tc[-1], f"{bl:.4f}")
check("l5.s7.later-differs-from-earlier", _ncol - _tc[-1] != _tc[0] - 1 and _tc[0] - 1 in [x["value"] for x in s[7]["widget"]["wrong"]],
      f"fix r2 (standing observation): later training days {_ncol - _tc[-1]}, earlier {_tc[0] - 1}, so counting the wrong side is a slip, not the key")
_ex = s[7]["explain"]["canvas"]["shade"]
check("l5.s7.explain-canvas", sorted(int(c[3:]) for c in _ex["test"]["ids"]) == _tc and len(_ex["future"]["ids"]) == s[7]["widget"]["answer"])
_hl = next(h for h in s[7]["hints"] if h.get("highlight"))["highlight"]
check("fix.l5.s7.reveal-matches-block", sorted(int(c[3:]) for c in _ex["future"]["ids"]) == sorted(int(c[3:]) for c in _hl) == list(range(_tc[-1] + 1, _ncol + 1))
      and "caption" not in s[7]["explain"]["canvas"],
      f"fix-pass read R1: reveal shades test days {_tc} and future days {_tc[-1] + 1} to {_ncol}, as the hint highlight")
Xp, yp = ns5["make_vol"](7, phi=0.0)
a0, b0 = ns5["shuffled_vs_ordered"](Xp, yp, 0)
check("l5.s5.no-memory", near(a0, 2.56, 0.006) and near(b0, 2.62, 0.006) and near(b0 / a0 - 1, 0.02, 0.006) and near(ns5["autocorr"](yp, 1), -0.004, 0.0006))
rs = -cross_val_score(Ridge(), Xv, yv, cv=KFold(5, shuffle=True, random_state=0), scoring="neg_mean_squared_error").mean()
ro = np.mean((Ridge().fit(Xv[:800], yv[:800]).predict(Xv[800:]) - yv[800:]) ** 2)
check("l5.q-ridge", near(rs, 3.21, 0.006) and near(ro, 3.50, 0.006), f"{rs:.3f} {ro:.3f}")
yc = (yv > Xv[:, 0]).astype(int)
hs = cross_val_score(KNeighborsClassifier(n_neighbors=5), Xv, yc, cv=KFold(5, shuffle=True, random_state=0)).mean()
ho = KNeighborsClassifier(n_neighbors=5).fit(Xv[:800], yc[:800]).score(Xv[800:], yc[800:])
check("l5.q-hit", near(hs, 0.581, 0.0011) and near(ho, 0.525, 0.0011) and near(yc[800:].mean(), 0.510, 0.0011), f"{hs:.3f} {ho:.3f} base {yc[800:].mean():.3f}")
check("l5.s10.whose-model", "let your volatility model copy them" not in s[10]["explain"]["text"],
      "screens[10] is about a paper's return model; the learner's volatility model is the earlier example, not the one copying here")
check("l5.q-hit.noise", 0.015 < sqrt(0.25 / 200), "1.5 points is under half a standard error on 200 days")

# ---- l6
l6 = J("l6-walking-forward")
s = l6["screens"]
tss = list(TimeSeriesSplit(5).split(np.zeros(1000)))
starts = [int(te[0]) for _, te in tss]
check("l6.s1.table", starts == [170, 336, 502, 668, 834] and s[0]["widget"]["answer"] == len(tss[4][0])
      and [c["answer"] for r in s[1]["widget"]["rows"] for c in r if isinstance(c, dict)] == [336, 501, 501, 502, 833, 834, 999])
g5 = list(TimeSeriesSplit(5, test_size=100, gap=5).split(np.zeros(1000)))
check("l6.s2.gap", s[2]["widget"]["answer"] == int(g5[0][0][-1]) == 494 and wrong(s[2]["widget"], "default") == int(list(TimeSeriesSplit(5, gap=5).split(np.zeros(1000)))[0][0][-1]))
check("l6.s5.pooled", near(s[5]["widget"]["answer"], (250 * 1.0 + 250 * 1.1 + 250 * 0.9 + 50 * 3.0) / 800, 0.001) and near(wrong(s[5]["widget"], "mean"), 1.5, 0.01))
try:
    TimeSeriesSplit(n_splits=1)
    raised = False
except ValueError:
    raised = True
check("l6.q-one-split", raised and opt(l6["quiz"][1]["widget"], "error").get("correct"))
w7 = s[7]["widget"]
ns6 = prelude_ns(w7)
exec(w7["solution"], ns6)
Xs, ys = ns6["make_signals"](0)
ex, ro_ = ns6["walk_forward_mse"](Xs, ys, 10), ns6["walk_forward_mse"](Xs, ys, 10, 250)
check("l6.s6.joined", near(ex, 1.7351, 1e-4) and near(ro_, 1.3935, 1e-4) and has(s[6]["explain"]["text"], "1.3935", "1.7351"))
fold_e, fold_r = [], []
for mx, out in ((None, fold_e), (250, fold_r)):
    for tr, te in TimeSeriesSplit(10, max_train_size=mx).split(Xs):
        out.append(np.mean((Ridge(alpha=1.0).fit(Xs[tr], ys[tr]).predict(Xs[te]) - ys[te]) ** 2))
ser = {x["id"]: x["values"] for x in s[6]["canvas"]["params"]["series"]}
check("l6.s6.series", np.allclose(fold_e, ser["exp"], atol=6e-5) and np.allclose(fold_r, ser["roll"], atol=6e-5)
      and all(e < r for e, r in zip(fold_e[1:7], fold_r[1:7])) and fold_r[8] < 1.2 and min(fold_e[7:]) > 2.2)
why_always = opt(s[6]["widget"], "always")["why"]
brk_fold = next(i + 1 for i, (_, te) in enumerate(TimeSeriesSplit(10).split(Xs)) if te[0] <= 1000 <= te[-1])
check("l6.s6.folds-before-the-change", "Before the change expanding wins narrowly in folds 2 to 7" not in why_always or brk_fold > 7,
      f"the rule change at day 1,000 falls in the test block of fold {brk_fold}, so only folds 2 to {brk_fold - 1} come before it")
check("l6.s7.explain", near(ns6["walk_forward_mse"](Xs, ys, 10, 100), 1.5710, 1e-4) and near(ns6["walk_forward_mse"](Xs, ys, 10, 500), 1.4928, 1e-4))
one = np.mean((Ridge(alpha=1.0).fit(Xs[:140], ys[:140]).predict(Xs[140:]) - ys[140:]) ** 2)
check("l6.q-once", near(one, 2.2447, 1e-4) and has(l6["quiz"][0]["prose"], "2.2447"), f"{one:.4f}")
check("l6.q-short", near(ns6["walk_forward_mse"](Xs, ys, 10, 15), 3.2993, 1e-4))
# first check of the round: hidden test 6 (index 5) of screens[7]
t6 = w7["tests"][5]
MEAN_OF_FOLDS = w7["solution"].replace("p, a = np.concatenate(preds), np.concatenate(actual)\n    mse = ((p - a) ** 2).mean()",
                                         "mse = np.mean([((p - a) ** 2).mean() for p, a in zip(preds, actual)])")
check("l6.s7.test6.solution", run_tests(w7, w7["solution"]) == 0)
check("l6.s7.test6.mean-of-folds", MEAN_OF_FOLDS != w7["solution"] and run_tests(w7, MEAN_OF_FOLDS) == 6, f"first failing test {run_tests(w7, MEAN_OF_FOLDS)}")
nsx = prelude_ns(w7)
exec(w7["solution"], nsx)
exec(t6["setup"], nsx)
blocks = [len(te) for _, te in nsx["TimeSeriesSplit"](n_splits=10).split(nsx["X"])]
check("l6.s7.test6.block-sizes", blocks == [136] * 9 + [40] and near(eval(t6["call"], nsx), float(t6["expect"]), 1e-9), str(blocks))
OWN_SPLITTER = '''import numpy as np
from sklearn.linear_model import Ridge

def walk_forward_mse(X, y, n_splits, rolling=None):
    from sklearn.model_selection import TimeSeriesSplit
    cv = TimeSeriesSplit(n_splits=n_splits, max_train_size=rolling)
    preds, actual = [], []
    for train, test in cv.split(X):
        model = Ridge(alpha=1.0).fit(X[train], y[train])
        preds.append(model.predict(X[test]))
        actual.append(y[test])
    p, a = np.concatenate(preds), np.concatenate(actual)
    return round(float(((p - a) ** 2).mean()), 4)
'''
warned = "swap" in (w7["how"] + s[7]["feedback"]["byKey"].get("test-6", "")).lower()
check("l6.s7.test6.correct-code-with-local-import", run_tests(w7, OWN_SPLITTER) == 0 or warned,
      f"a correct joined-score solution that imports TimeSeriesSplit inside the function first fails test {run_tests(w7, OWN_SPLITTER)}")
w8 = s[8]["widget"]
check("l6.s8.solution", run_tests(w8, w8["solution"]) == 0)

# ---- l7
l7 = J("l7-purging")
s = l7["screens"]


def overlap_rows(n, s_, e_, h):
    test_days = set(d for t in range(s_, e_) for d in range(t + 1, t + h + 1))
    return [i for i in range(n) if not (s_ <= i < e_) and test_days & set(range(i + 1, i + h + 1))]


ok = True
exec(s[4]["widget"]["solution"], globals())
for (n_, s_, e_, h_) in [(60, 20, 30, 5), (80, 30, 34, 20), (40, 10, 14, 1), (50, 0, 6, 4), (50, 44, 50, 4)]:
    ok &= sorted(set(range(n_)) - set(range(s_, e_)) - set(overlap_rows(n_, s_, e_, h_))) == purged_train_idx(n_, s_, e_, h_, 0)
check("l7.purge-rule", ok and s[1]["widget"]["answer"] == 19, "brute-force label overlap equals h - 1 rows each side")
check("l7.s0.key", sorted(int(t[1:]) for t in s[0]["widget"]["answer"]) == [i for i in overlap_rows(11, 7, 11, 5) if i <= 6 and i >= 1])
check("l7.s2.key", sorted(int(t[1:]) for t in s[2]["widget"]["answer"]) == [i for i in overlap_rows(13, 4, 8, 5) if i >= 8])
w8 = s[8]["widget"]
ns7 = prelude_ns(w8)
exec(w8["solution"], ns7)
X5, y5 = ns7["make_vol"](7, h=5)
nv, pg = ns7["purged_cv_mse"](X5, y5, 50, 5, 5)
bar = s[5]["canvas"]["state"]["values"]
check("l7.s5.bars", near(nv, bar["naive"], 1e-4) and near(pg, bar["purged"], 1e-4) and near(s[5]["widget"]["answer"], pg / nv - 1, 0.003)
      and near(ns7["purged_cv_mse"](X5, y5, 50, 5, 0)[1], 7.0581, 1e-4))
X20, y20 = ns7["make_vol"](7, h=20)
a20, b20 = ns7["purged_cv_mse"](X20, y20, 50, 20, 5)
check("l7.s8.h20", near(b20 / a20 - 1, 0.40, 0.01) and has(s[8]["explain"]["text"], "about 40%"), f"{a20} {b20}")
check("l7.q-embargo", l7["quiz"][1]["widget"]["answer"] == len([i for i in range(100, 200) if i - 59 <= 99]) == 59)
emb = s[7]["explain"]["text"]
rows_5day = len([i for i in range(100, 200) if i - 4 <= 99])       # rows after a block ending at 99 whose 5-day average holds a test day
check("l7.s7.embargo-5-covers-5day", rows_5day > 5 - 1 or "covered only the 5-day average" not in emb,
      f"with h = 5 the purge alone removes the {rows_5day} rows whose 5-day average holds a test day; the embargo of 5 removes rows e+4 to e+8, "
      "whose 5-day averages are clean, so it is not what 'covered the 5-day average'")
check("l7.s7.full-embargo-59", "59 rows for our 60-day average" not in emb or 59 - (5 - 1) == 59,
      "purged_train_idx adds the embargo after the h - 1 purged rows, so with the lesson's h = 5 a full embargo is 55 rows (59 only when h = 1)")
rq = []
for fit_idx in (False, True):
    pred = np.empty(len(y5))
    for tr, te in KFold(50).split(X5):
        keep = ns7["purged_train_idx"](len(y5), te[0], te[-1] + 1, 5, 5) if fit_idx else tr
        pred[te] = Ridge().fit(X5[keep], y5[keep]).predict(X5[te])
    rq.append(np.mean((pred - y5) ** 2))
check("l7.q-ridge", near(rq[0], 3.3600, 2e-4) and near(rq[1], 3.3755, 2e-4), str(rq))
check("l7.s9.gap", opt(s[9]["widget"], "nine").get("correct") and list(TimeSeriesSplit(3, gap=9).split(np.zeros(100)))[0][0][-1] == 25 - 10)

# ---- l8
l8 = J("l8-regime-shift")
s = l8["screens"]
hv = list(s[0]["canvas"]["state"]["values"].values())
rows = s[1]["widget"]["rows"]
check("l8.s1.means", near(rows[0][1]["answer"], np.mean(hv), 0.0006) and near(rows[1][1]["answer"], np.mean(hv[:3]), 0.0006) and near(rows[2][1]["answer"], np.mean(hv[3:]), 0.0006))
se = sqrt(0.25 / 250)
check("l8.s2.se", near(s[2]["widget"]["answer"], se, 0.0005) and near((hv[3] - 0.506) / se, -1.7, 0.05) and near((hv[4] - 0.506) / se, -2.6, 0.05)
      and has(s[2]["explain"]["text"], "1.7 standard errors", "2.6 below"))
check("l8.s10.z", near((hv[2] - 0.506) / se, 1.8, 0.05) and near((hv[0] - 0.506) / se, 3.5, 0.05) and has(s[10]["explain"]["text"], "1.8 to 3.5"))
w3 = s[3]["widget"]
ns8 = prelude_ns(w3)
exec(w3["solution"], ns8)
exec(s[5]["widget"]["solution"], ns8)
Xf, rf_ = ns8["make_flip"](6)
yf = (rf_ > 0).astype(int)
check("l8.s0.bars", np.allclose(ns8["fold_scores"](Xf, yf, 5), hv, atol=6e-4) and near(max(yf.mean(), 1 - yf.mean()), 0.506, 0.0006), f"base {yf.mean():.4f}")
slopes = ns8["coef_by_fold"](Xf, rf_, 10)
check("l8.s4.slopes", np.allclose(slopes, s[4]["canvas"]["params"]["series"][0]["values"], atol=6e-5) and [i for i, b in enumerate(slopes) if b < 0][0] == 7)
full = LogisticRegression().fit(Xf, yf).coef_[0, 0]
exp_c = [round(float(LogisticRegression().fit(Xf[tr], yf[tr]).coef_[0, 0]), 4) for tr, _ in TimeSeriesSplit(5).split(Xf)]
want = [float(x) for x in re.search(r"\[([^\]]+)\]", s[6]["explain"]["text"]).group(1).split(",")]
check("l8.s6.coefs", near(full, 0.15, 0.006) and np.allclose(exp_c, want, atol=6e-4), f"full {full:.3f} folds {exp_c}")
b_all = np.polyfit(Xf[:, 0], rf_, 1)[0]
b_a, b_b = np.polyfit(Xf[:1000, 0], rf_[:1000], 1)[0], np.polyfit(Xf[1000:, 0], rf_[1000:], 1)[0]
check("l8.s7.chow", near(b_all, 0.09, 0.006) and near(b_a, 0.25, 0.006) and near(b_b, -0.21, 0.006), f"{b_all:.3f} {b_a:.3f} {b_b:.3f}")
check("l8.s11", near(s[11]["widget"]["answer"], sqrt(0.25 / 60), 0.0005) and near(sqrt(0.25 / 500), 0.022, 0.0006))
from scipy import stats
e50 = emax(50)
pmax = 1 - stats.norm.cdf(3) ** 50
qn = l8["quiz"][2]
check("l8.q-never", near(e50, 2.25, 0.006) and near(pmax, 0.065, 0.002) and has(qn["explain"]["text"], "2.25", "6.5%") and near(1 / 15, pmax, 0.004), f"{e50:.3f} {pmax:.4f}")
check("l8.q-mean", near(np.mean([0.60, 0.59, 0.61, 0.46, 0.45]), 0.542, 0.0006))
check("l8.q-noise", near((0.57 - 0.53) / 0.032, 1.2, 0.06))
check("l8.s8.byKey7", {m["test"] for m in s[8]["widget"]["mutants"]} == {7} and run_tests(s[8]["widget"], s[8]["widget"]["solution"]) == 0)

# ---- review-2, homework-2, problems-2
r2 = J("review-2")["items"]
check("r2.numbers", r2[1]["widget"]["answer"] == int(list(TimeSeriesSplit(4).split(np.zeros(500)))[-1][1][0]) and r2[2]["widget"]["answer"] == 9 + 9 + 3
      and near(r2[3]["widget"]["answer"], 600 / 240, 0.001) and near(r2[6]["widget"]["answer"], sqrt(0.55 * 0.45 / 100), 5e-5))
check("r2.r-flex", near(7.2578 / 3.3135, 2.2, 0.02) and near(ro / rs, 1.09, 0.006) and has(r2[7]["prose"], "2.2 times", "1.09 times"))
h2 = J("homework-2")["items"]
hh = list(TimeSeriesSplit(4, test_size=50, gap=4).split(np.zeros(400)))
check("h2.table", [[int(tr[-1]), int(te[0])] for tr, te in hh] == [[r[1]["answer"], r[2]["answer"]] for r in h2[1]["widget"]["rows"]])
check("h2.count", h2[2]["widget"]["answer"] == 1000 - 100 - 19 - 19 - 10 and near(148 / 1000, 0.15, 0.003))
z = (0.47 - 0.51) / sqrt(0.25 / 250)
z58 = (0.47 - 0.58) / (sqrt(0.25 / 250) * sqrt(1 + 1 / 4))
check("h2.z", near(h2[3]["widget"]["answer"], z, 0.1) and near(z58, -3.1, 0.1) and has(h2[3]["explain"]["text"], "about 3 standard errors"), f"{z:.2f} {z58:.2f}")
for key in ("h-pks", "h-honest", "h-label-purge"):
    it = next(i for i in h2 if i["id"] == key)
    check(f"h2.{key}.solution", run_tests(it["widget"], it["widget"]["solution"]) == 0)
lp = next(i for i in h2 if i["id"] == "h-label-purge")["widget"]


def mut(widget, old, new):
    assert old in widget["solution"], old
    return run_tests(widget, widget["solution"].replace(old, new))


check("h2.h-label-purge.byKey", mut(lp, "return px.shift(-h) / px - 1", "q = px.ffill()\n    return q.shift(-h) / q - 1") == 3
      and mut(lp, "(pos >= e + h)", "(pos > e)") == 7
      and mut(lp, "labelled = label_table(px, h).notna().any(axis=1).to_numpy()", "labelled = pos < len(px) - h") == 10,
      f"ffill {mut(lp, 'return px.shift(-h) / px - 1', 'q = px.ffill()' + chr(10) + '    return q.shift(-h) / q - 1')}, "
      f"no purge after {mut(lp, '(pos >= e + h)', '(pos > e)')}, tail-only {mut(lp, 'labelled = label_table(px, h).notna().any(axis=1).to_numpy()', 'labelled = pos < len(px) - h')}")
p2 = J("problems-2")["items"]
gas = [2, 4, 8, 9, 10, 9]
d = np.array(gas) - np.mean(gas)
g = p2[0]["parts"]
check("p2.gas", near(g[0]["widget"]["answer"], (d[:-1] * d[1:]).sum() / (d * d).sum(), 0.005) and near(wrong(g[0]["widget"], "pearson"), np.corrcoef(gas[:-1], gas[1:])[0, 1], 0.0006)
      and g[1]["widget"]["answer"] == len(list(TimeSeriesSplit(6).split(np.zeros(1400)))[-1][0])
      and near(g[2]["widget"]["answer"], (200 * (5.2 + 4.6 + 4.4 + 4.9 + 6.1 + 5.6) + 75 * 8.0) / 1275, 0.005) and near(g[3]["widget"]["answer"], 5.30 / 2.12, 0.005))
fw = p2[1]["parts"]
f8 = list(TimeSeriesSplit(8, test_size=140, gap=14).split(np.zeros(1260)))
check("p2.forward", fw[0]["widget"]["answer"] == 14 and fw[1]["widget"]["answer"] == 29 and fw[2]["widget"]["answer"] == 1260 - 140 - 14 - 14 - 29
      and fw[3]["widget"]["answer"] == int(f8[0][0][-1]) and fw[4]["widget"]["answer"] == len(f8[-1][0])
      and has(fw[2]["explain"]["text"], "15 rows after the purge would have been enough") and 29 - 14 == 15)
sb = p2[2]["parts"]
sdm = sqrt(2 / 140)
tail = 1 - stats.chi2.cdf(1.31 * 140, 140)
check("p2.break", near(sb[0]["widget"]["answer"], sdm, 5e-5) and near(sb[1]["widget"]["answer"], 0.31 / 0.1195, 0.05) and sb[2]["widget"]["answer"] == 700
      and near(sb[3]["widget"]["answer"], (np.mean([1.31, 1.38, 1.44]) - 1) / sqrt(2 / 420), 0.05) and near(sb[4]["widget"]["answer"], 1 + 2 * 0.0690, 0.0005)
      and tail < 0.01 and has(sb[1]["explain"]["text"], "less than once in 100"), f"chi-square tail {tail:.4f}")
sp = p2[3]["parts"]
rho = [(8 - k) / 8 for k in range(1, 8)]
check("p2.spread", near(sp[0]["widget"]["answer"], 5 / 8, 0.0005) and near(sp[1]["widget"]["answer"], 14 * 0.8, 0.05) and sp[2]["widget"]["answer"] == 4
      and sp[3]["widget"]["answer"] == 25 and near(200 / (1 + 2 * sum(rho)), 25, 0.01))

# =====================================================================================================
# LEVEL 3
# =====================================================================================================
l9 = J("l9-knows-the-answer")
s = l9["screens"]
hr = s[1]["canvas"]["params"]["params"]["hr"]
theory = [0.5 + asin(k / sqrt(20 * 21)) / pi for k in range(21)]
check("l9.s1.curve", len(hr) == 21 and max(abs(a - b) for a, b in zip(hr, theory)) < 0.012, f"max gap {max(abs(a - b) for a, b in zip(hr, theory)):.4f}")
check("l9.s1.key", s[1]["widget"]["answer"] == next(k for k in range(21) if hr[k] > 0.6) == 7 and near(hr[7], 0.616, 0.0006) and near(hr[6], 0.597, 0.0006) and near(hr[10], 0.667, 0.0006))
w6 = s[6]["widget"]
check("l9.s6.solution", run_tests(w6, w6["solution"]) == 0 and near(0.221 / 0.023, 10, 0.5))
rng = np.random.default_rng(909)
lab = rng.normal(size=(200000, 36))
agree = ((lab.mean(axis=1) > 0) == (lab[:, 0] > 0)).mean()
check("l9.s7.mc.target-encode", near(agree, 0.5 + asin(1 / 6) / pi, 0.004) and near(0.5 + asin(1 / 6) / pi, 0.553, 0.0006) and has(s[7]["explain"]["text"], "55.3%"),
      f"MC {agree:.4f}")
w4 = s[4]["widget"]
check("l9.s4.solution", run_tests(w4, w4["solution"]) == 0 and {m["test"] for m in w4["mutants"]} == {2, 5})
check("l9.s2.key", s[2]["widget"]["answer"] == ["r2", "r6"] and int(s[2]["canvas"]["params"]["rows"][2][2]) > 0 and int(s[2]["canvas"]["params"]["rows"][6][2]) > 0)
check("l9.q-centre", l9["quiz"][2]["widget"]["answer"] == len([d for d in range(-10, 11) if 1 <= d <= 21]))

# ---- l10
l10 = J("l10-scaling-with-future")
s = l10["screens"]
cells = s[0]["canvas"]["params"]["cells"]
check("l10.s0.means", near(np.mean(cells), 28.5, 1e-9) and near(np.mean(cells[:7]), 23.0, 1e-9) and near(s[1]["widget"]["answer"], 19 / 10, 0.05))
w2 = s[2]["widget"]
check("l10.s2.solution", run_tests(w2, w2["solution"]) == 0)
ns10 = prelude_ns(s[7]["widget"])
exec(s[7]["widget"]["solution"], ns10)
pairs20 = [ns10["select_then_cv_vs_cv_then_select"](*ns10["make_noise"](sd), 10, 5) for sd in range(1, 21)]
infl = float(np.mean([a - b for a, b in pairs20]))
bars = s[5]["canvas"]["state"]["values"]
check("l10.s5.selection-0.74", near(infl, bars["sel"], 0.006), f"seeds 1 to 20 mean inflation {infl:.3f}")
# qualitative check of the other three bars (their generator is not on the page): X-only steps leak about nothing,
# a target encoder fitted on all rows manufactures R^2 from noise
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
inf_scale, inf_pca, inf_te = [], [], []
for sd in range(20):
    r_ = np.random.default_rng(5000 + sd)
    Xq = r_.normal(size=(200, 50)) * r_.uniform(0.5, 5, 50)
    yq = Xq[:, :3] @ [0.3, -0.2, 0.1] + r_.normal(size=200)
    cvq = KFold(5, shuffle=True, random_state=0)
    for step, out in ((StandardScaler(), inf_scale), (PCA(n_components=3), inf_pca)):
        leaky = cross_val_score(Ridge(alpha=10.0), step.fit_transform(Xq), yq, cv=cvq).mean()
        honest = cross_val_score(Pipeline([("s", step), ("m", Ridge(alpha=10.0))]), Xq, yq, cv=cvq).mean()
        out.append(leaky - honest)
    grp = r_.permutation(np.repeat(np.arange(100), 2))
    yn_ = r_.normal(size=200)
    enc_all = np.array([yn_[grp == g_].mean() for g_ in grp]).reshape(-1, 1)
    leaky = cross_val_score(LinearRegression(), enc_all, yn_, cv=cvq).mean()
    hs_ = []
    for tr, te in cvq.split(enc_all):
        means = {g_: yn_[tr][grp[tr] == g_].mean() for g_ in set(grp[tr])}
        ftr = np.array([means[g_] for g_ in grp[tr]]).reshape(-1, 1)
        fte = np.array([means.get(g_, yn_[tr].mean()) for g_ in grp[te]]).reshape(-1, 1)
        m_ = LinearRegression().fit(ftr, yn_[tr])
        hs_.append(m_.score(fte, yn_[te]))
    inf_te.append(leaky - np.mean(hs_))
check("l10.s5.qualitative", abs(np.mean(inf_scale)) < 0.02 and abs(np.mean(inf_pca)) < 0.02 and np.mean(inf_te) > 0.2
      and bars["scale"] == 0.0 and abs(bars["pca"]) <= 0.01 and bars["te"] > 0.2,
      f"own design, 20 datasets: scale {np.mean(inf_scale):+.3f}, PCA {np.mean(inf_pca):+.3f}, target encoding {np.mean(inf_te):+.3f}")
check("l10.s6.numbers", pairs20[0] == (0.403, -0.005) and has(s[6]["prose"], "0.403"))
check("l10.s7.feedback-positive-every-seed", run_tests(s[7]["widget"], s[7]["widget"]["solution"]) == 0
      and ("positive on every seed" not in s[7]["feedback"]["correct"] or all(eval(t["expect"])[0] > 0 for t in s[7]["widget"]["tests"])),
      "feedback.correct says leaky scores are positive on every seed; hidden test 8 (one column) expects a leaky score of -0.06")
rng = np.random.default_rng(1010)
Xo = rng.normal(size=(120, 4)) * [1, 5, 0.2, 3] + [0, 10, -3, 2]
yo = Xo @ [0.5, -0.2, 1.0, 0.1] + rng.normal(size=120)
from sklearn.preprocessing import StandardScaler


def test_mse(model, scaler):
    Z = scaler.transform(Xo)
    return np.mean((model.fit(Z[:80], yo[:80]).predict(Z[80:]) - yo[80:]) ** 2)


o_all, o_tr = test_mse(LinearRegression(), StandardScaler().fit(Xo)), test_mse(LinearRegression(), StandardScaler().fit(Xo[:80]))
r_all, r_tr = test_mse(Ridge(alpha=10), StandardScaler().fit(Xo)), test_mse(Ridge(alpha=10), StandardScaler().fit(Xo[:80]))
check("l10.q-ols", near(o_all, o_tr, 1e-9) and abs(r_all - r_tr) > 1e-6 and opt(l10["quiz"][1]["widget"], "affine").get("correct"))
m_, sd_ = yo.mean(), yo.std()


def back(model):
    raw = model.fit(Xo[:80], yo[:80]).predict(Xo[80:])
    z = model.fit(Xo[:80], (yo[:80] - m_) / sd_).predict(Xo[80:]) * sd_ + m_
    return np.abs(raw - z).max()


check("l10.q-target-scale", back(LinearRegression()) < 1e-9 and back(Ridge(alpha=10)) < 1e-9 and back(Lasso(alpha=0.3)) > 1e-4
      and has(opt(l10["quiz"][2]["widget"], "big")["why"], "Least squares and ridge give the same forecasts"))
check("l10.q-select", l10["quiz"][3]["widget"]["answer"] == -0.005)

# ---- l11
l11 = J("l11-dead-companies")
s = l11["screens"]
w2 = s[2]["widget"]
ns11 = prelude_ns(w2)
exec(w2["solution"], ns11)
P = ns11["make_panel"]()
alive = [c for c in P.columns if P[c].notna().iloc[-1]]
sv, al = ns11["survivor_bias"](P, alive)
ser = {x["id"]: x["values"] for x in s[1]["canvas"]["params"]["series"]}
surv_path = 100 * np.cumprod(1 + P[alive].mean(axis=1).to_numpy())
all_path = 100 * np.cumprod(1 + P.mean(axis=1).to_numpy())
check("l11.s1.paths", near(surv_path[-1], 367.24, 0.01) and near(all_path[-1], 207.00, 0.01) and near(s[1]["widget"]["answer"], surv_path[-1] - all_path[-1], 0.5)
      and near(ser["surv"][-1], 367.24, 0.006) and near(ser["all"][-1], 207.0, 0.006))
last = {c: int(P[c].last_valid_index() if not isinstance(P[c].last_valid_index(), (int, np.integer)) else P[c].last_valid_index()) for c in P.columns if c not in alive} if all(isinstance(i, (int, np.integer)) for i in P.index) else None
if last is None:
    pos = {c: int(np.flatnonzero(P[c].notna().to_numpy())[-1]) for c in P.columns if c not in alive}
    base = int(P.index[0]) if str(P.index[0]).isdigit() else 0
    last = {c: p_ + base for c, p_ in pos.items()}
lead29 = ser["surv"][29] / ser["all"][29] - 1
check("l11.s1.explain", len(alive) == 45 and min(last.values()) == 30 and max(last.values()) == 114 and near(lead29, 0.13, 0.006)
      and has(s[1]["explain"]["text"], "month 29", "13%", f"month {min(last.values()) + 1}", f"month {max(last.values()) + 1}"), f"first {min(last.values())} last {max(last.values())} lead {lead29:.3f}")
dead = [c for c in P.columns if c not in alive]
dead_ann = 12 * P[dead].stack().mean()
check("l11.s2.numbers", (sv, al) == (0.1317, 0.074) and near(sv - al, 0.0577, 1e-4) and near(dead_ann, -0.177, 0.0006)
      and has(s[2]["explain"]["text"], "5.77 points", "−17.7%"), f"dead firms {dead_ann:.4f} (mean over firm-months)")
P0 = ns11["make_panel"](delist=0.0)
check("l11.s6", near(ns11["survivor_bias"](P0, alive)[1], 0.0882, 1e-9) and near(s[6]["widget"]["answer"], 0.0882 - 0.074, 0.0005))
f114 = [c for c, m in last.items() if m == 114][0]
lift_all = 12 * (P.drop(columns=[f114]).mean(axis=1).mean() - P.mean(axis=1).mean())
lift_46 = 12 * (P[alive].mean(axis=1).mean() - P[alive + [f114]].mean(axis=1).mean())
ql = l11["quiz"][1]
check("l11.q-last-day.month-114.value", near(lift_46, 0.005, 0.0006), f"{100 * lift_46:.2f}")
check("l11.q-last-day.month-114", "on our panel, leaving out the firm delisted in month 114 lifts the mean by about 0.5 point" not in ql["explain"]["text"] or near(lift_all, 0.005, 0.0006),
      f"leave-out lift: from all 60 {100 * lift_all:.2f} points, from the 45 plus that firm {100 * lift_46:.2f} points")
# first check of the round: the 46th firm of q-last-day, built exactly as the prose states it
m45 = P[alive].mean(axis=1).to_numpy()
f46 = m45.copy()
f46[-1] = -0.5
with46 = (m45 * 45 + f46) / 46
lift = 12 * (m45.mean() - with46.mean())
cagr = (np.prod(1 + m45)) ** (1 / 10) - (np.prod(1 + with46)) ** (1 / 10)
check("l11.q-last-day.key", opt(ql["widget"], "tiny").get("correct") and has(opt(ql["widget"], "tiny")["text"], "0.1 point") and near(100 * lift, 0.1, 0.03) and near(100 * cagr, 0.1, 0.06)
      and has(ql["prose"], "matched the average of the other 45 every month"), f"12 x mean lift {100 * lift:.3f} points; compound lift {100 * cagr:.3f} points")
check("l11.q-last-day.premise", np.allclose(with46[:-1], m45[:-1]) and near(m45[-1] - with46[-1], 0.5 / 46, 0.0015), "the 46th firm changes only the last month, by (0.5 + m)/46")
check("l11.s8", near(s[8]["widget"]["answer"], 0.30 * 0.04, 0.0005))
pS = 45 / 60
check("l11.s8.identity", near(0.3 * (0.10 - 0.06), 0.10 - (0.7 * 0.10 + 0.3 * 0.06), 1e-12))
check("l11.q-rows", opt(l11["quiz"][0]["widget"], "31").get("correct") and len(P.dropna()) == 31, f"dropna leaves {len(P.dropna())} rows")
check("l11.s3.byKey2", run_tests(s[3]["widget"], "def dropna_kills(panel):\n    return int(panel.iloc[-1].isna().sum())\n") == 2 and run_tests(s[3]["widget"], s[3]["widget"]["solution"]) == 0)
sol4 = s[4]["widget"]["solution"]
check("l11.s4.byKey", run_tests(s[4]["widget"], sol4.replace("date < end", "date <= end")) == 2 and run_tests(s[4]["widget"], sol4.replace("start <= date", "start < date")) == 4)

# ---- l12
l12 = J("l12-too-many-models")
s = l12["screens"]
em = s[1]["canvas"]["params"]["params"]["em"]
rt = s[1]["canvas"]["params"]["params"]["rt"]
check("l12.s1.curves", all(near(em[n - 1], emax(n) / sqrt(3), 0.0002) for n in (2, 3, 14, 15, 40, 100)) and all(near(rt[n - 1], sqrt(2 * log(n)) / sqrt(3), 0.0002) for n in (2, 15, 100))
      and s[1]["widget"]["answer"] == next(n for n in range(1, 101) if round(em[n - 1], 2) >= 1.0) and wrong(s[1]["widget"], "thumb") == next(n for n in range(1, 101) if rt[n - 1] >= 1.0))
check("l12.s2.exact", near(emax(100) / sqrt(5), 1.121, 0.0006) and near(emax(100), 2.5076, 0.0002) and has(s[2]["explain"]["text"], "2.5076"))
check("l12.s2.solution", run_tests(s[2]["widget"], s[2]["widget"]["solution"]) == 0)
rng = np.random.default_rng(1212)
c = rng.normal(size=(200000, 1))
corr_best = ((sqrt(0.9) * c + sqrt(0.1) * rng.normal(size=(200000, 40))).max(axis=1) / sqrt(3)).mean()
check("l12.s4.mc.correlated", near(corr_best, 0.39, 0.006) and near(sqrt(0.1) * emax(40) / sqrt(3), 0.39, 0.006) and opt(s[4]["widget"], "low").get("correct"), f"MC {corr_best:.4f}")
check("l12.s5", near(emax(3) / sqrt(3), 0.49, 0.006) and near(emax(30) / sqrt(3), 1.18, 0.006))
check("l12.s7.key", near(s[7]["widget"]["answer"], sqrt(2 * log(40)) / sqrt(3), 0.01))
under = {n: 1 - emax(n) / sqrt(2 * log(n)) for n in (2, 3, 5, 10, 15, 40, 100, 1000)}
check("l12.s7.fifth-at-40", near(under[40], 0.20, 0.02) and has(l12["summary"]["formula"]["note"], "1.25 against 1.57 for 40 tries"))
check("l12.s7.fifth-for-every-N", "averages about a fifth under" not in s[7]["prose"] or all(0.15 <= u <= 0.25 for u in under.values()),
      "share under the rule of thumb by N: " + ", ".join(f"{n}: {u:.0%}" for n, u in under.items()))
rng = np.random.default_rng(88)
pm = {n: (rng.normal(size=(100000, n)).max(axis=1) > sqrt(2 * log(n))).mean() for n in (10, 40, 100)}
check("l12.s8.seldom", all(p < 0.2 for p in pm.values()), f"P(max > sqrt(2 ln N)) = {pm}")
check("l12.s9", near(s[9]["widget"]["answer"], 1.30 - emax(40) / sqrt(3), 0.02))
sol6 = s[6]["widget"]["solution"]
check("l12.s6.byKey", run_tests(s[6]["widget"], "def trials_log_count(log):\n    return len([c for a,c in log if a in ('fit','look')])\n") == 1
      and run_tests(s[6]["widget"], "def trials_log_count(log):\n    s=set()\n    for a,c in log:\n        if a in ('fit','look'): s.add(c)\n        if a=='drop': s.discard(c)\n    return len(s)\n") == 5)
check("l12.s3.byKey4", run_tests(s[3]["widget"], s[2]["widget"]["solution"] + "\n" + s[3]["widget"]["solution"].replace("return round(best_sharpe - noise_best, 2)", "return max(0.0, round(best_sharpe - noise_best, 2))")) == 4)
check("l12.q", near(l12["quiz"][1]["widget"]["answer"], np.mean([0.2, -0.4, 1.6, 0.1, -0.3]), 0.005) and near(1 / sqrt(5), 0.45, 0.006))

# ---- review-3, homework-3, problems-3
r3 = J("review-3")["items"]
check("r3.numbers", near(r3[2]["widget"]["answer"], 0.2 * 0.15, 0.0005) and near(r3[3]["widget"]["answer"], sqrt(2 * log(20)) / 2, 0.01)
      and near(emax(20) / 2, 0.93, 0.006) and near(emax(20), 1.8675, 0.0002) and r3[4]["widget"]["answer"] == 2 and near(hr[2], 0.53, 0.0006))
h3 = J("homework-3")["items"]
rng = np.random.default_rng(33)
z1 = rng.normal(size=400000)
z2 = 0.2 * z1 + sqrt(1 - 0.04) * rng.normal(size=400000)
check("h3.arcsin", near(h3[2]["widget"]["answer"], 0.5 + asin(0.2) / pi, 0.002) and near(((z1 > 0) == (z2 > 0)).mean(), 0.5 + asin(0.2) / pi, 0.003))
check("h3.numbers", h3[0]["widget"]["answer"] == 5 and near(h3[3]["widget"]["answer"], 0.078 - 0.065, 0.0005)
      and near(stats.norm.ppf(1 - 0.05 / 30), 2.94, 0.006) and near(h3[4]["widget"]["answer"], 2.94 / sqrt(3), 0.01)
      and near(h3[5]["widget"]["answer"], (sqrt(2 * log(40)) / 0.5) ** 2, 0.3))
model = h3[8]["widget"]["model"]
check("h3.review-model", near(emax(30), 2.04, 0.006) and near(emax(30) / sqrt(8), 0.72, 0.006) and near(sqrt(2 * log(30)) / sqrt(8), 0.92, 0.006) and has(model, "0.72", "0.92"))
for key in ("h-pit", "h-audit", "h-dead-firms"):
    it = next(i for i in h3 if i["id"] == key)
    check(f"h3.{key}.solution", run_tests(it["widget"], it["widget"]["solution"]) == 0)
pit = next(i for i in h3 if i["id"] == "h-pit")["widget"]
check("h3.h-pit.byKey3", run_tests(pit, pit["solution"].replace("published <= as_of", "published < as_of")) == 3, f"first fail {run_tests(pit, pit['solution'].replace('published <= as_of', 'published < as_of'))}")
LISTPOS = "def pit_value(versions, as_of):\n    best = {}\n    for period, value, published in versions:\n        if published <= as_of:\n            best[period] = value\n    return best\n"
check("h3.h-pit.byKey6", run_tests(pit, LISTPOS) == 6, f"first fail {run_tests(pit, LISTPOS)}")
dfw = next(i for i in h3 if i["id"] == "h-dead-firms")["widget"]
check("h3.h-dead-firms.byKey", mut(dfw, "(months <= last)", "(months < last)") == 2
      and mut(dfw, "(1 + base) * (1 + delist[firm]) - 1", "base + delist[firm]") == 3
      and mut(dfw, "alive = (months >= first) & ((months <= last) if last else True)", "alive = rets[firm].notna().to_numpy() & ((months <= last) if last else True)") == 1,
      f"last month dropped {mut(dfw, '(months <= last)', '(months < last)')}, added not compounded {mut(dfw, '(1 + base) * (1 + delist[firm]) - 1', 'base + delist[firm]')}")
p3 = J("problems-3")["items"]
wk = [12, 15, 11, 14, 13, 16, 12, 15, 14, 13, 17, 16, 20, 22, 18, 24]
ff = p3[0]["parts"]
zl = [(x - np.mean(wk)) / np.std(wk) for x in wk[12:]]
zc = [(x - 14) / np.std(wk[:12]) for x in wk[12:]]
check("p3.disputes", near(ff[0]["widget"]["answer"], np.std(wk), 0.0006) and near(ff[1]["widget"]["answer"], np.std(wk[:12]), 0.0006) and near(ff[2]["widget"]["answer"], zc[0], 0.005)
      and ff[3]["widget"]["answer"] == sum(z_ > 3 for z_ in zc) and max(zl) <= 2.31 and has(ff[3]["feedback"]["byKey"]["leaky"], "2.31")
      and max(abs((x - 21) / np.std(wk[12:])) for x in wk[12:]) <= 1.35, f"max leaky z {max(zl):.4f}")
en = p3[1]["parts"]
rho = 2 / sqrt(15)
rng = np.random.default_rng(15)
yy = rng.normal(size=(300000, 12))
xx = (2 * yy[:, 0] + yy[:, 1:].sum(axis=1)) / 13
check("p3.encoding", near(en[0]["widget"]["answer"], rho, 5e-5) and near(np.corrcoef(xx, yy[:, 0])[0, 1], rho, 0.004) and near(en[1]["widget"]["answer"], 4 / 15, 5e-5)
      and near(en[2]["widget"]["answer"], rho * sqrt(98) / sqrt(1 - rho ** 2), 0.005) and near(stats.norm.ppf(1 - 0.05 / 40), 3.02, 0.006))
cf = p3[2]["parts"]
check("p3.closed", near(cf[0]["widget"]["answer"], (9.2 - 6.68) / 0.18, 0.05) and near(cf[1]["widget"]["answer"], (8.4 - 2.52) / 9, 0.0005) and near(emax(5), 1.16, 0.006) and near(emax(12), 1.63, 0.006)
      and near(cf[2]["widget"]["answer"], 1.63 / sqrt(7), 0.0005) and near(cf[3]["widget"]["answer"], 0.653 - 0.616, 0.005))
cl = p3[3]["parts"]
check("p3.carry", near(cl[0]["widget"]["answer"], 1 / sqrt(6), 6e-5) and near(emax(4), 1.03, 0.006) and near(emax(24), 1.95, 0.006) and near(cl[1]["widget"]["answer"], 1.03 * 0.4082, 0.0006)
      and near(cl[2]["widget"]["answer"], 0.95 - 0.420, 0.005) and near(cl[3]["widget"]["answer"], 0.95 / 0.4082, 0.005)
      and near(stats.norm.ppf(1 - 0.05 / 4), 2.24, 0.006) and near(stats.norm.ppf(1 - 0.05 / 24), 2.87, 0.006) and near(2.24 * 0.4082, 0.91, 0.006))

# ---------- fix pass (round 2): the replacement lines hold ----------
fx = J("l7-purging")["screens"][7]["explain"]["text"]
check("fix.l7.s7.nine-rows", has(fx, "and no embargo, purged and unpurged scores are identical, 4.9685", "59 rows after the block", "ours covered 9 rows")
      and rows_5day == 4 <= (5 - 1) + 5 == 9 < len([i for i in range(100, 200) if i - 19 <= 99]) == 19, "purge 4 plus embargo 5 rows after each block")
fx = J("l12-too-many-models")["screens"][7]["prose"]
check("fix.l12.s7.rule-runs-high", has(fx, "averages less than", "over two fifths below it for 3 tries", "about a fifth below it for 40")
      and under[3] > 0.4 and near(under[40], 0.2, 0.025) and all(u > 0 for u in under.values()), f"3: {under[3]:.3f}, 40: {under[40]:.3f}")
fx = J("l3-tuning")["screens"][3]["explain"]["text"]
check("fix.l3.s3.range", has(fx, "about 1.7 to 1.9 times the true noise of the mean") and 1.65 <= ratio <= 1.95, f"{ratio:.3f}")
fx = J("l11-dead-companies")["quiz"][1]["explain"]["text"]
check("fix.l11.q-last-day", has(fx, "adding the firm delisted in month 114 to today's 45 lowers the mean by about 0.5 point") and near(lift_46, 0.005, 0.0006))
w10 = J("l10-scaling-with-future")["screens"][7]
ok10 = "every test with columns to choose" in w10["feedback"]["correct"]
for t_ in w10["widget"]["tests"]:
    n_ = prelude_ns(w10["widget"]); exec(t_["setup"], n_)
    k_ = int(t_["call"].split(",")[2])
    lk, hn = eval(t_["expect"])
    ok10 &= (n_["X"].shape[1] == k_) or (lk > 0 > hn)
check("fix.l10.s7.choice", ok10, "every test with more columns than k: leaky > 0 > honest")
w6 = [o for o in J("l6-walking-forward")["screens"][6]["widget"]["options"] if o["id"] == "always"][0]["why"]
check("fix.l6.s6.fold-7", has(w6, "folds 2 to 7, up to and including the fold that holds the change") and brk_fold == 7
      and all(e < r for e, r in zip(fold_e[1:7], fold_r[1:7])))
# fix-pass read R2: the reason holds in fold 7 too. Both training windows of folds 2 to 7 end before day 1,000,
# and on fresh seeds 200 to 259 expanding wins fold 7 more often than chance (42 of 60, binomial p 0.003).
_spl = list(TimeSeriesSplit(10).split(Xs))
_w7 = 0
for _sd in range(200, 260):
    _X, _y = ns6["make_signals"](_sd)
    _tr, _te = _spl[6]
    _m = [np.mean((Ridge(alpha=1.0).fit(_X[t], _y[t]).predict(_X[_te]) - _y[_te]) ** 2) for t in (_tr, _tr[-250:])]
    _w7 += _m[0] < _m[1]
from scipy.stats import binomtest
check("fix.l6.s6.fold-7-reason", has(w6, "All six train only on days before the change, so more data gives steadier coefficients")
      and all(tr[-1] < 1000 for tr, _ in _spl[1:7]) and binomtest(_w7, 60, alternative="greater").pvalue < 0.01,
      f"fold 7 trains to day {_spl[6][0][-1]}; expanding wins fold 7 on {_w7} of 60 fresh seeds")
l5f = J("l5-shuffling-lies")
check("fix.l5.s10", has(l5f["screens"][10]["explain"]["text"], "let a flexible model copy them, as your volatility model did"))
check("fix.l5.q-hit.base-rate", has([o for o in l5f["quiz"][1]["widget"]["options"] if o["id"] == "seven"][0]["text"], "7 points better than the base rate")
      and near(100 * (hs - yc[800:].mean()), 7.1, 0.06), f"{100 * (hs - yc[800:].mean()):.2f} points over the base rate")
check("fix.l8.s7.parts", has(J("l8-regime-shift")["screens"][7]["explain"]["text"], "the two parts give"))
w67 = J("l6-walking-forward")["screens"][7]
check("fix.l6.s7.limit", len(w67["widget"]["tests"]) == 6 and has(w67["widget"]["how"], "Test 6 swaps in a splitter")
      and has(w67["feedback"]["byKey"]["test-6"], "keep the starter's import"),
      "test 6 still fails correct code that bypasses the global name; the page now says so (an existing test is never changed)")

# ---------- byKey reachability: every code byKey test-N needs a mutant (in the file or above) ----------
OWN = {("l1-holding-back", "screens[9]"): {3, 4}, ("l3-tuning", "screens[6]"): {7}, ("l4-nested", "screens[10]"): {1},
       ("l11-dead-companies", "screens[3]"): {2}, ("l11-dead-companies", "screens[4]"): {2, 4},
       ("l12-too-many-models", "screens[6]"): {1, 5}, ("l12-too-many-models", "screens[3]"): {4}, ("homework-3", "items[1]"): {3, 6},
       ("homework-2", "items[8]"): {3, 7, 10}, ("homework-3", "items[9]"): {2, 3}}
unreached = []
for name in sorted(f[:-5] for f in os.listdir(ROOT) if f.endswith(".json") and f != "course.json"):
    doc = J(name)
    for coll in ("screens", "items"):
        for i, node in enumerate(doc.get(coll, [])):
            w = node.get("widget") or {}
            if w.get("kind") != "code":
                continue
            keys = {int(k.split("-")[1]) for k in (node.get("feedback", {}).get("byKey") or {}) if k.startswith("test-")}
            have = {m["test"] for m in w.get("mutants", [])} | OWN.get((name, f"{coll}[{i}]"), set()) | {1}
            for k in sorted(keys - have):
                unreached.append(f"{name} {coll}[{i}] test-{k}")
check("byKey.reached-by-a-mutant", len(unreached) <= 4, "; ".join(unreached))
print("byKey test-N lines with no mutant in the file and none run here (read by hand in the ledger): " + ("; ".join(unreached) or "none"))

print(f"{N[0]} checks, {len(FAILS)} failed" + (": " + ", ".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS else 0)
