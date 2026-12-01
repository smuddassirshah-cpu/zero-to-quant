#!/usr/bin/env python3
"""Concept audit, round 2 (blind), course `ensembles`, levels 1 to 3.

Every check loads the content JSON, pulls the string or value at its path and tests it
against a recomputation, a derivation or a Monte Carlo with fixed seeds. Nothing here
hard-codes a content sentence: where a number is expected inside a sentence, the number is
recomputed and then looked for in the string read from the file.

Run from the repo root with the audit venv:
    OMP_NUM_THREADS=1 <venv>/bin/python docs/reports/ensembles-L1-3-concepts-r2.py
Exit 0 only if every check passes. A check that fails because the content is wrong stays
failing: it is a finding of docs/reviews/audit-ensembles-1-3-r2.md.
Prints one line per failure and one count line.
"""
import json, math, os, re, sys, time, warnings

os.environ.setdefault("OMP_NUM_THREADS", "1")
warnings.filterwarnings("ignore")
import numpy as np
from sklearn.ensemble import (BaggingClassifier, GradientBoostingClassifier, GradientBoostingRegressor,
                              HistGradientBoostingClassifier, RandomForestClassifier)
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import log_loss, roc_auc_score
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, export_text

T0 = time.time()
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CDIR = os.path.join(ROOT, "app", "content", "courses", "ensembles")
_cache = {}


def doc(name):
    if name not in _cache:
        with open(os.path.join(CDIR, name + ".json"), encoding="utf-8") as fh:
            _cache[name] = json.load(fh)
    return _cache[name]


def get(name, path):
    """Value at a JSON path such as screens[3].explain.text."""
    o = doc(name)
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        o = o[int(part[1:-1])] if part.startswith("[") else o[part]
    return o


N = 0
FAILS = []


def check(cid, cond, detail=""):
    global N
    N += 1
    if not cond:
        FAILS.append(cid)
        print(f"FAIL {cid}: {detail}")


def has(text, value, nd):
    """The number, formatted to nd places, appears in the string (minus sign as hyphen or U+2212)."""
    s = f"{value:.{nd}f}"
    t = str(text).replace("−", "-")
    return s in t


def close(a, b, tol):
    return abs(float(a) - float(b)) <= tol


mse = lambda a, b: float(np.mean((np.asarray(a, float) - np.asarray(b, float)) ** 2))
gini2 = lambda p: 2 * p * (1 - p)
H = lambda p: 0.0 if p in (0, 1) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))

L1, L2, L3, L4 = "l1-yes-no-questions", "l2-good-split", "l3-memorising", "l4-predicting-numbers"
L5, L6, L7, L8 = "l5-bagging", "l6-random-forest", "l7-out-of-bag", "l8-which-features"
L9, L10, L11, L12 = "l9-fixing-mistakes", "l10-small-steps", "l11-gradient-boosting", "l12-trees-on-returns"


def prelude(name, path):
    ns = {}
    exec(get(name, path + ".prelude"), ns)
    return ns


# ====================================================================================
# 1. Graded numbers and slips, recomputed from the mistake each line names
# ====================================================================================
e1 = math.exp(-1)
EXPECT = {
    # (file, widget path): (answer, {wrong id: value})
    (L2, "screens[0].widget"): (10, {"twenty": 20, "zero": 0}),
    (L2, "screens[1].widget"): (gini2(.75), {"nosq": 1 - .75 - .25, "err": .25, "sumsq": .75 ** 2 + .25 ** 2}),
    (L2, "screens[2].widget"): (H(.2), {"gini": gini2(.2), "half": H(.5)}),
    (L2, "screens[5].widget"): (gini2(.75) - 22 / 40 * gini2(12 / 22), {"zero": 0, "unw": gini2(.75) - (0 + gini2(12 / 22)) / 2}),
    (L2, "screens[6].widget"): (1 - .25 - .09 - .04, {"sumsq": .38, "two": .5}),
    (L2, "screens[7].widget"): (1 - H(.75), {"sum": 2 - 2 * H(.75), "child": H(.75)}),
    (L2, "screens[11].widget"): (gini2(.4) - (.6 * gini2(15 / 120) + .4 * gini2(65 / 80)),
                                 {"child": .6 * gini2(15 / 120) + .4 * gini2(65 / 80), "unw": gini2(.4) - (gini2(15 / 120) + gini2(65 / 80)) / 2}),
    (L2, "quiz[0].widget"): (.5 * gini2(.8) + .5 * gini2(.1), {"parent": gini2(.45), "gain": gini2(.45) - .5 * gini2(.8) - .5 * gini2(.1)}),
    (L2, "quiz[3].widget"): (2 / 3, {"half": .5, "third": 1 / 3}),
    (L3, "screens[2].widget"): (300 / 20, {"twenty": 20, "split": 300 - 20}),
    (L3, "screens[3].widget"): (1, {"stump": 2}),
    (L3, "screens[7].widget"): (.028 / 2, {"nodiv": .028, "three": .028 / 3}),
    (L3, "screens[10].widget"): (300 / 2 ** 14, {"lin": 300 / 14, "half": 150}),
    (L4, "screens[2].widget"): (2 ** 3, {"three": 3, "six": 6}),
    (L4, "quiz[1].widget"): (.21, {"median": .205, "mid": .215}),
    (L5, "screens[9].widget"): (.30 / 3, {"overB": .30 / 9, "var": .09 / 9, "same": .30}),
    (L5, "quiz[1].widget"): (1000 * (1 - e1), {"all": 1000, "miss": 1000 * e1, "half": 500}),
    (L6, "screens[1].widget"): (.5, {"zero": 0, "b100": .5 + .5 / 100, "one": 1}),
    (L6, "screens[3].widget"): (.04 * .175, {"bag": .11 * .146, "sig": .175, "rho": .04}),
    (L6, "screens[5].widget"): (1 - math.comb(7, 2) / math.comb(8, 2), {"one": 1 / 8, "pair": 1 / 28, "miss": .75}),
    (L6, "screens[10].widget"): (5 / 30, {"sqrt": math.sqrt(30) / 30, "one": 1 / 30, "miss": 25 / 30}),
    (L6, "quiz[3].widget"): (.3 * .04 + .7 * .04 / 50, {"ind": .04 / 50, "floor": .012}),
    (L7, "screens[3].widget"): (.632 ** 5, {"oob5": .368 ** 5, "lin": .632, "miss": 1 - .632 ** 5}),
    (L7, "screens[6].widget"): (.765 - .7425, {"m8": .7775 - .7725, "zero": 0}),
    (L7, "quiz[0].widget"): (200 * .368, {"in": 200 * .632, "half": 100}),
    (L7, "quiz[2].widget"): (500 * .632 ** 3, {"miss": 500 * .368 ** 3, "one": 500 * .632}),
    (L8, "screens[0].widget"): (.12 / .18, {"raw": .12, "third": 1 / 3, "ratio": .12 / .04}),
    (L8, "screens[2].widget"): (.76 - .5992, {"ratio": (.76 - .5992) / .76, "shuf": .5992}),
    (L8, "screens[7].widget"): (.6641 - .1906, {"end": .6641, "full": .7624 - .1641}),
    (L9, "screens[8].widget"): (1 / (1 + math.exp(-.3)), {"raw": .3, "add-p": .5 + .3}),
    (L9, "quiz[3].widget"): (4 * .04 + .64, {"sum": 0, "abs": 4 * .2 + .8}),
    (L10, "screens[7].widget"): (21.75, {"same": 12.75, "best": 14.63}),
    (L11, "screens[0].widget"): (-.5, {"pos": .5, "loss": math.log(2)}),
    (L11, "screens[5].widget"): (254, {"bins": 255, "plain": 999999}),
    (L12, "screens[3].widget"): (730 - 1 - 1, {"nogap": 729, "test": 730}),
    ("review-1", "items[1].widget"): (gini2(.75), {"err": .25, "sumsq": .625}),
    ("review-1", "items[3].widget"): (.17, {"median": .15}),
    ("review-1", "items[4].widget"): (200 / 25, {"twentyfive": 25}),
    ("review-1", "items[6].widget"): (.31, {"seventy": .7}),
    ("review-1", "items[7].widget"): (64, {"parent": 68, "child": 4}),
    ("review-1", "items[8].widget"): (.03 / 3, {"nodiv": .03, "four": .03 / 4}),
    ("review-2", "items[0].widget"): ((49 / 50) ** 50, {"one": 1 / 50, "in": 1 - (49 / 50) ** 50}),
    ("review-2", "items[1].widget"): (.25 * .2 + .75 * .2 / 200, {"ind": .2 / 200, "floor": .05}),
    ("review-2", "items[2].widget"): (2 / 5, {"acc": 3 / 5, "one": 1 / 5}),
    ("review-2", "items[7].widget"): ((2.9 ** 2 - 16 / 50) / (16 - 16 / 50), {"ratio": 2.9 / 4, "sq": 2.9 ** 2 / 16}),
    ("review-3", "items[0].widget"): (9 - 10, {"flip": 1, "all": 9 - 6.5}),
    ("review-3", "items[4].widget"): (.85, {"grad": -.85, "p": .15}),
    ("review-3", "items[6].widget"): (.03 / math.sqrt(.52 * .48 / 400), {"sd": .03 / .5, "fifty": .05 / math.sqrt(.25 / 400)}),
    ("review-3", "items[7].widget"): (10000 + 4000 - 1000 - 2000, {"gross": 14000, "onecost": 14000 - 2000}),
    ("homework-1", "items[0].widget"): (1 - H(.75), {"child": H(.75), "gini": .5 - gini2(.75)}),
    ("homework-1", "items[2].widget"): (121.5, {"parent": 125.5, "left": 4}),
    ("homework-2", "items[0].widget"): (1000 * .632 ** 10, {"miss": 1000 * .368 ** 10, "one": 632}),
    ("homework-2", "items[1].widget"): (math.ceil(.89 / (.05 * .11)), {"floor": math.floor(.89 / (.05 * .11)), "ratio": .89 / .11}),
    ("homework-3", "items[3].widget"): (.08 / math.sqrt(.25 / 120), {"sd": .08 / .5, "n250": .08 / math.sqrt(.25 / 250)}),
    ("homework-3", "items[4].widget"): (math.log(.2 / .8), {"p": .2, "odds": .25, "sign": math.log(4)}),
    # problems-1
    ("problems-1", "items[0].parts[0].widget"): (8 + 4, {"parent": 18, "majority": 14 + 34, "one-side": 8}),
    ("problems-1", "items[0].parts[1].widget"): (gini2(.3), {"error-rate": .3, "sum-squares": .58, "no-two": .21}),
    ("problems-1", "items[0].parts[2].widget"): ((22 * gini2(14 / 22) + 38 * gini2(4 / 38)) / 60,
                                                 {"unweighted": (gini2(14 / 22) + gini2(4 / 38)) / 2, "yes-only": gini2(14 / 22), "gain": .42 - .289}),
    ("problems-1", "items[0].parts[3].widget"): (.42 - .289, {"child": .289, "carried": .42 - .326, "mistakes": 6 / 60}),
    ("problems-1", "items[0].parts[4].widget"): (1 + 2 + 4, {"no-leaf": 3, "carried": 12, "spoof-only": 2 + 4}),
    ("problems-1", "items[1].parts[0].widget"): (160, {"unsquared": 26, "mean-error": 160 / 6, "median": 184}),
    ("problems-1", "items[1].parts[1].widget"): (120, {"left-over": 40, "even": 96, "first": 30}),
    ("problems-1", "items[1].parts[2].widget"): (20, {"root": 10, "left": 8, "carried": 14}),
    ("problems-1", "items[1].parts[3].widget"): (96, {"no-floor": 120, "left-over": 64, "next-door": 60.75}),
    ("problems-1", "items[1].parts[4].widget"): (14, {"carried": 20, "left": 6, "root": 10}),
    ("problems-1", "items[2].parts[0].widget"): (4 / 9, {"error-rate": 1 / 3, "sum-squares": 5 / 9, "no-two": 2 / 9}),
    ("problems-1", "items[2].parts[1].widget"): (27 / 400 * 4 / 9, {"unweighted": 4 / 9, "carried": 27 / 400 / 3, "carried-squares": 27 / 400 * 5 / 9}),
    ("problems-1", "items[2].parts[2].widget"): (.05 * .18 - 5 / 400 * .48, {"no-subtract": .009, "halved": .0015, "leaf-only": .006}),
    ("problems-1", "items[2].parts[3].widget"): (.03 - .009, {"three-leaves": (.03 - .006) / 2, "no-subtract": .03, "halved": .0105}),
    ("problems-1", "items[2].parts[4].widget"): (11 - 1, {"carried": 9, "not-cut": 11, "three": 8}),
    ("problems-1", "items[3].parts[0].widget"): (9, {"per-day": 10, "boundaries": 4}),
    ("problems-1", "items[3].parts[1].widget"): (.48 - .6 * 4 / 9, {"child": .6 * 4 / 9, "unweighted": .48 - (4 / 9) / 2, "other": .48 - (.6 * gini2(1 / 6) + .4 * .375)}),
    ("problems-1", "items[3].parts[2].widget"): (.48 - (.6 * gini2(1 / 6) + .4 * .375), {"child": .6 * gini2(1 / 6) + .4 * .375, "unweighted": .48 - (gini2(1 / 6) + .375) / 2, "carried": .48 - .6 * 4 / 9}),
    ("problems-1", "items[3].parts[3].widget"): (H(.4) - .6 * H(1 / 3), {"other": H(.4) - (.6 * H(1 / 6) + .4 * H(.25)), "gini": .213, "child": .6 * H(1 / 3)}),
    ("problems-1", "items[3].parts[4].widget"): (5, {"per-day": 10, "boundaries": 4, "depth": 8}),
    # problems-2
    ("problems-2", "items[0].parts[0].widget"): (.96 ** 25, {"one-draw": 1 / 25, "limit": e1, "drawn": 1 - .96 ** 25}),
    ("problems-2", "items[0].parts[1].widget"): (8 * .3604, {"in-bag": 8 * .6396, "limit": 8 * e1, "per-draw": 8 / 25}),
    ("problems-2", "items[0].parts[2].widget"): (25 * .6396 ** 8, {"one-bond": .6396 ** 8, "all-missed": 25 * .3604 ** 8, "one-tree": 25 * .6396}),
    ("problems-2", "items[0].parts[3].widget"): (6 / 25, {"skipped": 5 / 24, "counted-right": 5 / 25, "accuracy": 19 / 25}),
    ("problems-2", "items[1].parts[0].widget"): (3 / 10, {"one": .1, "unrounded": math.sqrt(10) / 10, "miss": .7}),
    ("problems-2", "items[1].parts[1].widget"): (.15 * .12 + .85 * .12 / 50, {"independent": .12 / 50, "floor": .018, "one-tree": .12}),
    ("problems-2", "items[1].parts[2].widget"): (.06 * .15 + .94 * .15 / 50, {"floor": .009, "independent": .15 / 50, "swapped": .15 * .15 + .85 * .15 / 50}),
    ("problems-2", "items[1].parts[3].widget"): (math.floor(.039 / .009) + 1, {"round-down": 4, "one": 1, "ratio": round(.141 / .009)}),
    ("problems-2", "items[2].parts[0].widget"): ((.6 + .8 + .7 + .78) / 4, {"sum": 2.88, "max": .8, "vote": 1.0}),
    ("problems-2", "items[2].parts[1].widget"): (2.7 / 6, {"sum": 2.7, "first": .72, "five": 1.98 / 5}),
    ("problems-2", "items[2].parts[2].widget"): (.45 - 1.2 / 6, {"start": .2, "ratio": .45 / .2, "sum": .65}),
    ("problems-2", "items[2].parts[3].widget"): (2 * .25 - .04, {"pd": .25, "double": .5, "added": .29}),
    ("problems-2", "items[3].parts[1].widget"): (3, {"no-repeats": 2.5, "own-value": 4, "no-split": 0}),
    ("problems-2", "items[3].parts[2].widget"): (-1, {"no-repeats": -2 / 3, "own-value": -4, "wrong-split": -5 / 3, "sign": 1}),
    ("problems-2", "items[3].parts[3].widget"): (11 / 4, {"all-six": 11 / 6, "sum": 11, "unsquared": 5 / 4}),
    ("problems-2", "items[3].parts[4].widget"): (1, {"tree-a": 3, "tree-b": -1, "sum": 2}),
    # problems-3
    ("problems-3", "items[0].parts[0].widget"): (11, {"median": 9, "zero": 0, "midrange": 12.5}),
    ("problems-3", "items[0].parts[1].widget"): (-5, {"times": 6, "sign": 5, "shrunk": -.5}),
    ("problems-3", "items[0].parts[2].widget"): (10.5, {"full-step": 6, "sign": 11.5, "from-zero": -.5}),
    ("problems-3", "items[0].parts[3].widget"): (178.375, {"full-step": 26.5, "before": 214, "mean": 178.375 / 5}),
    ("problems-3", "items[0].parts[4].widget"): (10.5 - .45, {"same-step": 10.0, "full-step": 6, "unchanged": 10.5}),
    ("problems-3", "items[1].parts[0].widget"): (math.log(1 / 3), {"rate": .25, "sign": math.log(3), "odds": 1 / 3}),
    ("problems-3", "items[1].parts[1].widget"): (.75, {"slope": -.75, "p": .25, "log-odds": 1 - math.log(1 / 3)}),
    ("problems-3", "items[1].parts[2].widget"): (1.25 / .5625, {"mean-residual": 1.25 / 3, "sum": 1.25, "one-weight": 1.25 / .1875}),
    ("problems-3", "items[1].parts[3].widget"): (-1.0986 + .22222, {"full-step": -1.0986 + 2.2222, "carried": -1.0986 + .04167, "sign": -1.0986 - .2222, "abs": .8764}),
    ("problems-3", "items[1].parts[4].widget"): (1 / (1 + math.exp(.8764)), {"sign": 1 / (1 + math.exp(-.8764)), "added-p": .25 + .2222, "carried": 1 / (1 + math.exp(-1.1236))}),
    ("problems-3", "items[2].parts[0].widget"): (460 - 2 - 1, {"no-gap": 459, "gap-one": 458, "test-row": 460}),
    ("problems-3", "items[2].parts[1].widget"): (.05 / math.sqrt(.525 * .475 / 240), {"fifty": .075 / math.sqrt(.25 / 240), "one-day": .05 / .5, "hit-se": .05 / math.sqrt(.575 * .425 / 240)}),
    ("problems-3", "items[2].parts[2].widget"): (.15 * 16000, {"edge-only": .05 * 16000, "half": .075 * 16000, "hit-only": .575 * 16000}),
    ("problems-3", "items[2].parts[3].widget"): (2400 - 2800 / 4, {"gross": 2400, "flip-one": 2400 - 1400 / 4, "every-day": 2400 - 2800}),
    ("problems-3", "items[3].parts[0].widget"): (2, {"zero": 0, "positive-only": 8, "no-sign": 7}),
    ("problems-3", "items[3].parts[1].widget"): (6, {"mean-not-residual": 8, "small-only": 12, "sign": -6}),
    ("problems-3", "items[3].parts[2].widget"): (8, {"truth": 14, "leaf-only": 6, "carried": 10}),
    ("problems-3", "items[3].parts[3].widget"): (36, {"unsquared": 6, "sum": 144, "before": 72}),
}
for (name, path), (ans, wrong) in EXPECT.items():
    w = get(name, path)
    tol = (w.get("tol") or {}).get("abs", 0)
    check(f"key {name} {path}", close(w["answer"], ans, tol + 1e-9), f"authored {w['answer']} recomputed {ans:.6g}")
    authored = {x["id"]: x for x in w.get("wrong", [])}
    check(f"slip ids {name} {path}", set(authored) == set(wrong), f"{sorted(authored)} vs {sorted(wrong)}")
    for wid, val in wrong.items():
        if wid in authored:
            t = (authored[wid].get("tol") or {}).get("abs", 0)
            check(f"slip {name} {path} {wid}", close(authored[wid]["value"], val, t + 1e-9), f"authored {authored[wid]['value']} recomputed {val:.6g}")
            # a slip must not sit inside the key's band
            check(f"slip-not-key {name} {path} {wid}", abs(authored[wid]["value"] - w["answer"]) > tol, "slip value inside the key band")

# table widgets with numeric answers
tab = get(L2, "screens[3].widget.rows")
check("L2.s3 table", close(tab[3][2]["answer"], .375, .003) and close(tab[4][2]["answer"], 4 / 9, .003) and tab[5][2]["answer"] == 0
      and close(tab[6][2]["answer"], 1 / 3, .003) and tab[7][2]["answer"] == "B", "weighted Gini cells")
tab = get(L7, "screens[1].widget.rows")
counts = [[int(c) for c in r[1:]] for r in get(L7, "screens[0].canvas.params.rows")]
defaulted = [int(r[1]) for r in tab[:6]]
votes = [dict((v.split(":")[0].strip(), int(v.split(":")[1])) for v in r[2].split(",")) for r in tab[:6]]
pred = []
for i in range(6):
    oob_trees = {f"T{j + 1}" for j in range(4) if counts[i][j] == 0}
    check(f"L7.s1 OOB trees row {i + 1}", set(votes[i]) == oob_trees, f"{votes[i]} vs zeros {oob_trees}")
    pred.append(int(np.mean(list(votes[i].values())) > .5))
check("L7.s1 OOB predictions", [r[3]["answer"] for r in tab[:6]] == pred, str(pred))
check("L7.s1 OOB error", close(tab[6][3]["answer"], np.mean(np.array(pred) != np.array(defaulted)), .004))
check("L7.s0 zeros", sorted(get(L7, "screens[0].widget.answer")) == sorted(f"r{i}c{j + 1}" for i in range(6) for j in range(4) if counts[i][j] == 0))
check("L7.s0 each column is a resample of 6", all(sum(r[j] for r in counts) == 6 for j in range(4)))
t = get(L7, "screens[0].feedback.correct")
exp6 = (5 / 6) ** 6
check("L7.s0 expected out-of-bag share for a book of 6", has(t, 100 * exp6, 1),
      f"line gives 36.8% as what 'we expect' for this table; a book of 6 expects (5/6)^6 = {100 * exp6:.1f}% (36.8% is the large-book limit): {t!r}")
tab = get(L9, "screens[0].widget.rows")
ys9 = np.array([float(r[1]) for r in tab]); xs9 = np.array([float(r[0]) for r in tab])
st = DecisionTreeRegressor(max_depth=1, random_state=0).fit(xs9.reshape(-1, 1), ys9)
p1 = st.predict(xs9.reshape(-1, 1))
check("L9.s0 stump and residuals", all(close(r[2]["answer"], a, .01) and close(r[3]["answer"], b, .01) for r, a, b in zip(tab, p1, ys9 - p1)))
st2 = DecisionTreeRegressor(max_depth=1, random_state=0).fit(xs9.reshape(-1, 1), ys9 - p1)
p2 = st2.predict(xs9.reshape(-1, 1))
tab = get(L9, "screens[1].widget.rows")
check("L9.s1 second stump and sum", all(close(r[3]["answer"], a, .01) and close(r[4]["answer"], b, .01) for r, a, b in zip(tab, p2, p1 + p2)))
t = get(L9, "screens[1].explain.text")
check("L9.s1 SSE 14 to 2", close(((ys9 - p1) ** 2).sum(), 14, 1e-9) and close(((ys9 - p1 - p2) ** 2).sum(), 2, 1e-9) and "14 to 2" in t)
tab = get(L11, "screens[1].widget.rows")
check("L11.s1 pseudo-residuals", [r[3]["answer"] for r in tab] == [5 - 3, -1 - 2, round(1 - .8, 6), round(0 - .3, 6), 1 - .5])
tab = get(L12, "screens[6].widget.rows")
se250 = math.sqrt(.516 * .484 / 250)
hits_t = [float(r[1]) for r in get(L12, "screens[6].canvas.params.rows")[:3]]
check("L12.s6 edges and t", all(close(r[1]["answer"], h - .516, .001) and close(r[2]["answer"], (h - .516) / se250, .02) for r, h in zip(tab, hits_t)))

# ====================================================================================
# 2. Level 1: single trees
# ====================================================================================
ns1 = prelude(L1, "screens[9].widget")
X12, y12 = np.array(ns1["X12"]), np.array(ns1["y12"])
rows = get(L1, "screens[0].canvas.params.rows")
check("L1.s0 table equals X12", all(close(float(r[1]), X12[i, 0], 1e-9) and close(float(r[2]), X12[i, 1], 1e-9) and (r[3] == "Default") == bool(y12[i]) for i, r in enumerate(rows)))
check("L1.s0 rule mistakes", sorted(get(L1, "screens[0].widget.answer")) == sorted(f"r{i}" for i in range(12) if (X12[i, 0] > 3) != bool(y12[i])))


def mistakes(mask):
    a, b = y12[mask], y12[~mask]
    return int(min(a.sum(), len(a) - a.sum()) + min(b.sum(), len(b) - b.sum()))


cands = [X12[:, 0] > 3, X12[:, 1] < 2.7, X12[:, 0] > 4.25, X12[:, 1] < 1.65]
ms = [mistakes(c) for c in cands]
check("L1.s1 best question", get(L1, "screens[1].widget.answer") == [f"r{int(np.argmin(ms))}"] and all(str(m) in get(L1, "screens[1].explain.text") for m in ms), str(ms))
for i, c in enumerate(cands):
    r = get(L1, "screens[1].canvas.params.rows")[i]
    check(f"L1.s1 row {i}", r[1] == f"{int(y12[c].sum())} D, {int((1 - y12[c]).sum())} R" and r[2] == f"{int(y12[~c].sum())} D, {int((1 - y12[~c]).sum())} R")
tree12 = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X12, y12)
lines = export_text(tree12, feature_names=["leverage", "cover"]).rstrip().split("\n")
check("L1.s9 export_text", get(L1, "screens[9].canvas.params.lines")[4:] == lines, "console tree differs from scikit-learn's")
check("L1.s9 example", [int(v) for v in tree12.predict(eval(re.search(r"\[\[.*\]\]", get(L1, "screens[9].widget.examples[0].call")).group(0)))] == eval(get(L1, "screens[9].widget.examples[0].expect")))
check("L1.s4 same leaf as new loan", get(L1, "screens[4].widget.answer") == [f"L{i + 1}" for i in range(12) if tree12.apply(X12[[i]])[0] == tree12.apply([[1.4, .9]])[0]])
# q-copies: columns lev, lev_copy, cover
Xc = np.column_stack([X12[:, 0], X12[:, 0], X12[:, 1]])
roots = [int(DecisionTreeClassifier(max_depth=1, random_state=s).fit(Xc, y12).tree_.feature[0]) for s in range(12)]
t = get(L1, "quiz[0].explain.text")
check("L1.q0 seed 0 picks lev_copy, other seeds lev", roots[0] == 1 and 0 in roots and 2 not in roots and "`lev_copy` here" in t, str(roots))
Xp = X12.copy(); Xp[:, 0] *= 100
tp = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xp, y12)
check("L1.q1 rescaled tree", close(tp.tree_.threshold[0], 300, 1e-6) and (tp.predict(Xp) == tree12.predict(X12)).all() and "300" in get(L1, "quiz[1].widget.options[0].text"))
# greedy and XOR (screens[6].explain, quiz[3]): no first split cuts a mistake, depth 2 is perfect
Xx = np.array([[a, b] for a in (0, 1) for b in (0, 1)] * 5, float); yx = (Xx[:, 0] != Xx[:, 1]).astype(int)
root_m = min(yx.sum(), len(yx) - yx.sum())
best1 = min(int(min(yx[Xx[:, f] <= .5].sum(), (1 - yx[Xx[:, f] <= .5]).sum()) + min(yx[Xx[:, f] > .5].sum(), (1 - yx[Xx[:, f] > .5]).sum())) for f in (0, 1))
check("L1.s6 XOR: no first question helps, two classify all", best1 == root_m and DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xx, yx).score(Xx, yx) == 1.0
      and "one flag but not both" in get(L1, "screens[6].explain.text"))

# ---------------- level 1, lesson 2
ns2 = prelude(L2, "screens[10].widget")
X40, y40 = np.array(ns2["X40"]), np.array(ns2["y40"])
Xg, yg = ns1["make_loans"](4, 40)
check("L2.s10 X40 is make_loans(4, 40)", np.allclose(X40, Xg) and (y40 == yg).all())


def root_gain(X, y, crit):
    t = DecisionTreeClassifier(max_depth=1, random_state=0, criterion=crit).fit(X, y).tree_
    return int(t.feature[0]), float(t.threshold[0]), float(t.impurity[0] - (t.n_node_samples[1] * t.impurity[1] + t.n_node_samples[2] * t.impurity[2]) / t.n_node_samples[0])


f, th, g = root_gain(X12, y12, "gini")
check("L2.s9 Gini gain at the 12-loan root is scikit-learn's", f == 0 and close(th, 3, 1e-6) and close(float(get(L2, "screens[9].widget.tests[7].expect")), g, 1e-6) and has(get(L2, "screens[9].explain.text"), g, 6))
f, th, g = root_gain(X12, y12, "entropy")
check("L2.s9 entropy gain at the 12-loan root", close(float(get(L2, "screens[9].widget.tests[8].expect")), g, 1e-6))
f, th, g = root_gain(X40, y40, "gini")
exp40 = eval(get(L2, "screens[10].widget.tests[1].expect"))
check("L2.s10 40-loan root is scikit-learn's", exp40[0] == f and close(exp40[1], th, 1e-5) and close(exp40[2], g, 1e-6) and has(get(L2, "screens[10].explain.text"), th, 3))
t = get(L2, "screens[3].explain.text")
check("L2.s3 gains", has(t, .5 - .375, 3) and has(t, .5 - .75 * 4 / 9, 3))
t = get(L2, "screens[4].explain.text")
gC = gini2(19 / 39)
check("L2.s4 split C", has(t, gC, 4) and has(t, 39 / 40 * gC, 3) and has(t, .5 - 39 / 40 * gC, 3) and has(get(L2, "screens[4].prose"), (0 + .5) / 2, 2))
t = get(L2, "screens[7].feedback.correct")
check("L2.s7 B's information gain", has(t, 1 - .75 * H(1 / 3), 3))
t = get(L2, "screens[6].explain.text")
check("L2.s6 maxima for K = 3", has(t, 1 - 1 / 3, 3) and has(t, math.log2(3), 3))
t = get(L2, "screens[11].explain.text")
check("L2.s11 share of impurity removed", "47%" in t and round(100 * get(L2, "screens[11].widget.answer") / .48) == 47)
# gain is never negative (quiz[1] option why): random nodes and splits, Gini and entropy
rng = np.random.default_rng(1)
worst = 0.0
for _ in range(4000):
    n = int(rng.integers(2, 60)); yv = rng.integers(0, 3, n); k = int(rng.integers(0, n + 1))


    def imp(v, ent):
        if len(v) == 0:
            return 0.0
        p = np.bincount(v, minlength=3) / len(v); p = p[p > 0]
        return float(-(p * np.log2(p)).sum()) if ent else float(1 - (p ** 2).sum())
    for ent in (False, True):
        worst = min(worst, imp(yv, ent) - (k * imp(yv[:k], ent) + (n - k) * imp(yv[k:], ent)) / n)
check("L2.q1 gain never negative (4,000 random splits, 3 classes)", worst > -1e-12 and "never negative" in get(L2, "quiz[1].widget.options[2].why"), f"min gain {worst}")


# Gini against entropy: pairwise ranking of two candidate splits, and the chosen root split
def cand_gains(X, y):
    out = []
    for f in range(X.shape[1]):
        v = np.unique(X[:, f])
        for a, b in zip(v, v[1:]):
            m = X[:, f] <= (a + b) / 2
            pl, pr, w = y[m].mean(), y[~m].mean(), m.mean()
            out.append((gini2(y.mean()) - w * gini2(pl) - (1 - w) * gini2(pr), H(y.mean()) - w * H(pl) - (1 - w) * H(pr)))
    return np.array(out)


ns3 = prelude(L3, "screens[4].widget")
mk2 = ns3["make_loans"]
rng = np.random.default_rng(2)
pair_agree, same_root, reps = [], {150: 0, 300: 0}, 300
for s in range(reps):
    for n in (150, 300):
        Xs, ys_ = mk2(1000 + s, n)
        G = cand_gains(Xs, ys_)
        same_root[n] += int(np.argmax(G[:, 0]) == np.argmax(G[:, 1]))
        if n == 150:
            i, j = rng.integers(0, len(G), 400), rng.integers(0, len(G), 400)
            k = (G[i, 0] != G[j, 0])
            pair_agree.append(np.mean(np.sign(G[i, 0] - G[j, 0])[k] == np.sign(G[i, 1] - G[j, 1])[k]))
pair = float(np.mean(pair_agree))
check("L2 summary: Gini and entropy rank two splits the same way nearly always (MC, 300 books)", pair > .95 and "nearly always rank" in get(L2, "summary.ideas[1]"), f"pairwise agreement {pair:.3f}")
r150, r300 = same_root[150] / reps, same_root[300] / reps
t = get(L2, "screens[7].explain.text")
check("L2.s7 'they nearly always choose the same split' (MC on make_loans, 300 books each of 150 and 300 loans)",
      not ("nearly always choose the same split" in t) or min(r150, r300) > .95,
      f"Gini and entropy choose the same root split on {r150:.0%} of books of 150 loans and {r300:.0%} of books of 300 (pairwise ranking agrees {pair:.1%})")
# fix pass (round 2): the new lines state 97 in 100 for a pair of candidate splits and one root in five
check("L2.s7 / q2 fix pass: 'about 97 times in 100' and 'different root splits about one time in five'",
      "about 97 times in 100" in t and "about one time in five" in t and "150 to 300 loans" in t and abs(pair - .97) < .015 and .15 < 1 - r150 < .25 and .15 < 1 - r300 < .25
      and "about 97 times in 100" in get(L2, "quiz[2].widget.options[1].why") and "rarely rank two splits differently" in get(L2, "quiz[2].feedback.correct"),
      f"pairwise {pair:.3f}, root disagreement {1 - r150:.2f} and {1 - r300:.2f}")

# ---------------- level 1, lesson 3
X3, y3 = mk2(3, 500); Xtr3, ytr3, Xte3, yte3 = X3[:300], y3[:300], X3[300:], y3[300:]
tr, te = [], []
for d in range(1, 16):
    m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr3, ytr3)
    tr.append(round(1 - m.score(Xtr3, ytr3), 4)); te.append(round(1 - m.score(Xte3, yte3), 4))
ser = get(L3, "screens[0].canvas.params.series")
check("L3.s0 curves", np.allclose(ser[0]["values"], tr) and np.allclose(ser[1]["values"], te))
full3 = DecisionTreeClassifier(random_state=0).fit(Xtr3, ytr3)
check("L3.s0 depth 15 is the unlimited tree", full3.get_depth() <= 15 and get(L3, "screens[0].widget.answer") == int(np.argmin(te)) + 1)
check("L3.s5 accuracies are 1 minus the s0 errors", np.allclose(get(L3, "screens[5].canvas.params.series[0].values"), 1 - np.array(te)))
X1, y1 = Xtr3[:120], ytr3[:120]
t120 = {d: DecisionTreeClassifier(max_depth=d, random_state=0).fit(X1, y1) for d in (1, 3, None)}
w = get(L3, "screens[1].widget")
t = get(L3, "screens[1].explain.text")
check("L3.s1 120 loans", t120[None].get_n_leaves() == 32 and "32 rectangles" in t and has(t, 100 * t120[None].score(Xte3, yte3), 0) and close(1 - yte3.mean(), t120[None].score(Xte3, yte3), 1e-9)
      and close(w["wrong"][0]["value"], t120[1].score(X1, y1), 1e-9) and close(w["wrong"][1]["value"], t120[3].score(X1, y1), 1e-9) and t120[None].score(X1, y1) == 1.0)
m20 = DecisionTreeClassifier(min_samples_leaf=20, random_state=0).fit(Xtr3, ytr3)
t = get(L3, "screens[2].explain.text")
check("L3.s2 floor of 20", m20.get_n_leaves() == 10 and "10 leaves" in t and has(t, 100 * m20.score(Xte3, yte3), 0) and has(t, 100 * full3.score(Xte3, yte3), 0))
m151 = DecisionTreeClassifier(min_samples_leaf=151, random_state=0).fit(Xtr3, ytr3)
check("L3.s3 floor of 151", m151.get_n_leaves() == 1 and has(get(L3, "screens[3].explain.text"), 100 * m151.score(Xte3, yte3), 0) and m151.predict(Xte3).max() == 0)
X5, y5 = mk2(5, 300)
acc5 = [DecisionTreeClassifier(max_depth=d, random_state=0).fit(X5[:200], y5[:200]).score(X5[200:], y5[200:]) for d in (1, 2, 3, 4, 5, 6, 8, None)]
check("L3.s4 on make_loans(5, 300) the peak is at depths 1 and 2", max(acc5) == acc5[0] == acc5[1] and "depths 1 and 2" in get(L3, "screens[4].explain.text"), str(acc5))
cv = [cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xtr3, ytr3, cv=5).mean() for d in (1, 2, 3, 4, 6, 8)]
check("L3.s6 CV table", [f"{v:.4f}" for v in cv] == get(L3, "screens[6].canvas.params.rows[0]")[1:])
Xo, yo = ns3["make_one_threshold"](2)
cvo = [cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xo, yo, cv=5).mean() for d in (1, 2, 3, 4, 6)]
t = get(L3, "screens[6].explain.text")
check("L3.s6 explain", has(t, 100 * cv[2], 1) and has(t, 100 * DecisionTreeClassifier(max_depth=3, random_state=0).fit(Xtr3, ytr3).score(Xte3, yte3), 1) and has(t, 100 * cvo[0], 1) and has(t, 100 * cvo[1], 1))
check("L3.q3 one-threshold CV", has(get(L3, "quiz[3].widget.options[1].why"), 100 * cvo[4], 1) and all(has(get(L3, "quiz[3].explain.text"), 100 * v, 1) for v in cvo[:3]) and int(np.argmax(cvo)) == 0)
path3 = DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(Xtr3, ytr3)
con = get(L3, "screens[8].canvas.params.lines")
check("L3.s8 pruning path", f"({len(path3.ccp_alphas)}, array({[float(v) for v in path3.ccp_alphas[-4:].round(4)]}))".replace("[", "[").replace("'", "") == con[2], con[2])
pr = DecisionTreeClassifier(ccp_alpha=.01, random_state=0).fit(Xtr3, ytr3)
t = get(L3, "screens[8].explain.text")
check("L3.s8 pruned at 0.01", pr.get_n_leaves() == 5 and has(t, 100 * pr.score(Xtr3, ytr3), 1) and has(t, 100 * pr.score(Xte3, yte3), 1) and full3.get_n_leaves() == 79)
a = float(path3.ccp_alphas[-3])
check("L3.s8 'prunes every branch whose break-even is at most alpha'",
      DecisionTreeClassifier(ccp_alpha=a, random_state=0).fit(Xtr3, ytr3).get_n_leaves() < DecisionTreeClassifier(ccp_alpha=a - 1e-9, random_state=0).fit(Xtr3, ytr3).get_n_leaves()
      and "at most `alpha`" in get(L3, "screens[8].prose"))
# s9: two bootstrap samples of the 120 loans (default_rng(11), two draws in turn)
r11 = np.random.default_rng(11); got = []
for _ in range(2):
    idx = r11.integers(0, 120, 120)
    t2 = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X1[idx], y1[idx])
    got.append((int(y1[idx].sum()), ["leverage", "cover"][int(t2.tree_.feature[0])], round(float(t2.tree_.threshold[0]), 2), int(DecisionTreeClassifier(random_state=0).fit(X1[idx], y1[idx]).get_n_leaves())))
pair9 = get(L3, "screens[9].canvas")
t = get(L3, "screens[9].explain.text")
check("L3.s9 two resamples", pair9["left"]["params"]["rootLabel"].startswith(f"{got[0][0]} D") and pair9["right"]["params"]["rootLabel"].startswith(f"{got[1][0]} D")
      and f"{got[0][1]} ≤ {got[0][2]}" in t and f"{got[1][1]} ≤ {got[1][2]}" in t and f"{got[0][3]} and {got[1][3]} leaves" in t, str(got))
# s5: a test score that chose the depth is optimistic (MC: 300 books, fresh 2,000 loans each)
opt = []
for s in range(300):
    Xs, ys_ = mk2(3000 + s, 2500)
    accs, fresh = [], []
    for d in range(1, 16):
        m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xs[:300], ys_[:300])
        accs.append(m.score(Xs[300:500], ys_[300:500])); fresh.append(m.score(Xs[500:], ys_[500:]))
    k = int(np.argmax(accs)); opt.append(accs[k] - fresh[k])
opt = np.array(opt)
check("L3.s5 the best-of-15 test score is optimistic (MC, 300 books)", opt.mean() / (opt.std() / math.sqrt(len(opt))) > 2.5 and get(L3, "screens[5].widget.options[0].correct") is True
      and "optimistic" in get(L3, "screens[5].widget.options[0].text"), f"mean optimism {opt.mean():.4f}, se {opt.std() / math.sqrt(len(opt)):.4f}")

# ---------------- level 1, lesson 4
ns4 = prelude(L4, "screens[7].widget")
pts = {p["id"]: p for p in get(L4, "screens[0].canvas.state.points")}
x8 = np.array([pts[f"d{i}"]["x"] for i in range(1, 9)], float); y8 = np.array([pts[f"d{i}"]["y"] for i in range(1, 9)], float)
check("L4.s0 left mean", close(get(L4, "screens[0].widget.points[0].target")[1], y8[x8 <= 20.5].mean(), 1e-9) and close(y8[x8 > 20.5].mean(), 24, 1e-9)
      and close(get(L4, "screens[0].widget.wrong[0].region.y")[0] + .15, np.median(y8[x8 <= 20.5]), 1e-9))


def sse_left(tv):
    a, b = y8[x8 <= tv], y8[x8 > tv]
    return float(((a - a.mean()) ** 2).sum() + ((b - b.mean()) ** 2).sum())


rows = get(L4, "screens[1].canvas.params.rows")
check("L4.s1 table", all(close(float(r[1]), sse_left(float(r[0].rstrip("%"))), .051) for r in rows) and get(L4, "screens[1].widget.answer") == [f"r{int(np.argmin([float(r[1]) for r in rows]))}"]
      and close(((y8 - y8.mean()) ** 2).sum(), 270, 1e-9) and close(DecisionTreeRegressor(max_depth=1).fit(x8.reshape(-1, 1), y8).tree_.threshold[0], 20.5, 1e-9))
Xv, yv = ns4["make_vol"](1, 300); Xvt, yvt, Xve, yve = Xv[:200], yv[:200], Xv[200:], yv[200:]
v1, v1e = Xvt[:, [0]], Xve[:, [0]]
dm = {d: DecisionTreeRegressor(max_depth=d, random_state=0).fit(v1, yvt) for d in (2, 3, 4)}
t = get(L4, "screens[2].explain.text")
check("L4.s2 test MSE by depth", all(has(t, mse(yve, dm[d].predict(v1e)), 2) for d in (2, 3, 4)) and dm[3].get_n_leaves() == get(L4, "screens[2].widget.answer")
      and len(set(np.round(dm[3].tree_.value[dm[3].tree_.feature < 0].ravel(), 6))) == 8)
lm = {k: DecisionTreeRegressor(min_samples_leaf=k, random_state=0).fit(v1, yvt) for k in (1, 10, 40)}
t = get(L4, "screens[3].explain.text")
check("L4.s3 leaf size", [lm[k].get_n_leaves() for k in (1, 10, 40)] == get(L4, "screens[3].canvas.params.nl") and has(t, mse(yvt, lm[1].predict(v1)), 2) and has(t, mse(yve, lm[1].predict(v1e)), 1)
      and has(t, mse(yve, lm[40].predict(v1e)), 2) and "197 leaves" in t and len(np.unique(v1)) == 197)
lin = LinearRegression().fit(v1, yvt)
t = get(L4, "screens[4].explain.text")
opts = get(L4, "screens[4].widget.options")
check("L4.s4 beyond the data", has(get(L4, "screens[4].prose"), lin.intercept_, 3) and has(get(L4, "screens[4].prose"), lin.coef_[0], 4) and has(t, dm[3].predict([[60.0]])[0], 2)
      and has(t, lin.predict([[60.0]])[0], 2) and has(opts[0]["text"], dm[3].predict([[40.0]])[0], 2) and has(opts[3]["text"], yvt.max(), 2))
both = DecisionTreeRegressor(max_depth=2, random_state=0).fit(Xvt, yvt)
check("L4.s10 crisis tree", get(L4, "screens[10].canvas.params.lines") == [l.replace("volume", "volume") for l in export_text(both, feature_names=["vol", "volume"], decimals=1).rstrip().split("\n")]
      and close(get(L4, "screens[10].widget.answer"), both.predict([[80.0, 4.0]])[0] / 100, .0005) and has(get(L4, "screens[10].explain.text"), yvt.max(), 1)
      and round(yvt.min()) == 3 and round(yvt.max()) == 39)
check("L4.s7 'split at 26.0 matches scikit-learn's root'", ((v1.ravel() <= 26.0) == (v1.ravel() <= dm[2].tree_.threshold[0])).all())
# s5 tree against line on fresh seeds (keyed claim about model effect: must hold beyond seed 1)
wl = ws = wq = 0; R = 200
for s in range(100, 100 + R):
    Xl, yl = ns4["make_linear"](s); tr_ = DecisionTreeRegressor(max_depth=3, random_state=0).fit(Xl[:60], yl[:60]); ln = LinearRegression().fit(Xl[:60], yl[:60])
    wl += mse(yl[60:], ln.predict(Xl[60:])) < mse(yl[60:], tr_.predict(Xl[60:]))
    Xs, ys_ = ns4["make_step"](s); tr_ = DecisionTreeRegressor(max_depth=3, random_state=0).fit(Xs[:60], ys_[:60]); ln = LinearRegression().fit(Xs[:60], ys_[:60])
    ws += mse(ys_[60:], tr_.predict(Xs[60:])) < mse(ys_[60:], ln.predict(Xs[60:]))
    Xl, yl = ns4["make_linear"](s, 140); tr_ = DecisionTreeRegressor(max_depth=4, random_state=0).fit(Xl[:40], yl[:40]); ln = LinearRegression().fit(Xl[:40], yl[:40])
    wq += mse(yl[40:], ln.predict(Xl[40:])) < mse(yl[40:], tr_.predict(Xl[40:]))
check("L4.s5 line wins on steady data, tree on the jump (200 fresh seeds)", wl / R > .8 and ws / R > .8 and get(L4, "screens[5].widget.options[0].correct") is True, f"line wins {wl / R:.2f}, tree wins {ws / R:.2f}")
check("L4.q2 line beats a depth-4 tree on 40 rows (200 fresh seeds)", wq / R > .9 and get(L4, "quiz[2].widget.options[0].correct") is True, f"{wq / R:.2f}")
rows = get(L4, "screens[5].canvas.params.rows")
exp_lin = eval(get(L4, "screens[9].widget.tests[0].expect")); exp_step = eval(get(L4, "screens[9].widget.tests[1].expect"))
check("L4.s5 table equals the graded tests", [f"{exp_lin[0]:.2f}", f"{exp_lin[1]:.2f}"] == rows[0][1:] and [f"{exp_step[0]:.2f}", f"{exp_step[1]:.2f}"] == rows[1][1:])

# ====================================================================================
# 3. Level 2: bagging, forests, out-of-bag, importance
# ====================================================================================
ns5 = prelude(L5, "screens[10].widget"); mk8 = ns5["make_loans"]
Xb1, yb1 = mk8(1, 400); Xn2, yn2 = mk8(2, 2000)
one_deep = 1 - DecisionTreeClassifier(random_state=0).fit(Xb1, yb1).score(Xn2, yn2)
bag = BaggingClassifier(DecisionTreeClassifier(), n_estimators=100, random_state=0).fit(Xb1, yb1)
Pb = np.array([e.predict_proba(Xn2)[:, 1] for e in bag.estimators_])
errs = [float(np.mean((Pb[:b].mean(0) > .5) != yn2)) for b in range(1, 101)]
ser = get(L5, "screens[1].canvas.params.series")
check("L5.s1 bagging curve", np.allclose(ser[0]["values"], errs, atol=1e-9) and np.allclose(ser[1]["values"], one_deep, atol=1e-9))
t = get(L5, "screens[1].explain.text")
check("L5.s1 explain", all(has(t, errs[b - 1], 4) for b in (1, 20, 100)) and has(get(L5, "screens[8].prose"), errs[92], 4))
bst = BaggingClassifier(DecisionTreeClassifier(max_depth=1), n_estimators=100, random_state=0).fit(Xb1, yb1)
Ps = np.array([e.predict_proba(Xn2)[:, 1] for e in bst.estimators_])
es = [float(np.mean((Ps[:b].mean(0) > .5) != yn2)) for b in range(1, 101)]
one_stump = DecisionTreeClassifier(max_depth=1, random_state=0).fit(Xb1, yb1)
vals = get(L5, "screens[7].canvas.state.values")
check("L5.s7 bars", close(vals["one"]["stump"], 1 - one_stump.score(Xn2, yn2), 1e-9) and close(vals["one"]["deep"], one_deep, 1e-9) and close(vals["bag"]["stump"], es[99], 1e-9) and close(vals["bag"]["deep"], errs[99], 1e-9))
check("L5.s7 bagged stumps wobble between 0.24 and 0.26 from 10 to 100", .235 <= min(es[9:]) and max(es[9:]) <= .265 and "0.24 and 0.26" in get(L5, "screens[7].widget.options[3].why"))
agree = float(np.mean(np.array([e.predict(Xn2) for e in bst.estimators_]) == one_stump.predict(Xn2)))
agree_deep = float(np.mean(np.array([e.predict(Xn2) for e in bag.estimators_]) == DecisionTreeClassifier(random_state=0).fit(Xb1, yb1).predict(Xn2)))
check("L5.s7 every bootstrap stump splits on leverage and votes like the plain stump", all(e.tree_.feature[0] == 0 for e in bst.estimators_) and agree > .9 and agree_deep < .8
      and "splits on leverage" in get(L5, "screens[7].explain.text"), f"stump agreement {agree:.3f}, deep {agree_deep:.3f}")
# 'no trend after about 10 trees, only a wobble': the vote flips between two levels (about 0.243 and 0.259) and ends on the
# upper one, so more stumps never lower the error; read as 'no improving trend'
levels = sorted(set(round(v, 3) for v in es[9:]))
check("homework-2 hw-stumps / L5.s7: bagged stumps do not improve after about 10 trees", es[99] >= es[9] and np.mean(es[54:]) >= np.mean(es[9:54]) and levels[-1] - levels[0] < .02
      and "after about 10 trees" in get("homework-2", "items[6].widget.options[1].why"), f"levels {levels}")
corr_b = float(np.corrcoef(np.arange(10, 101), es[9:])[0, 1])
t5, th2 = get(L5, "screens[7].widget.options[3].why"), get("homework-2", "items[6].widget.options[1].why")
check("L5.s7 / homework-2 hw-stumps 'with no trend' (fix-pass text): the bagged stump error has no drift from 10 to 100 trees", not ("no trend" in t5 or "no trend" in th2) or abs(corr_b) < .3,
      f"the error is {es[9]:.4f} at 10 to 20 trees and {es[99]:.4f} from about 70 trees on (also at 2 trees: {es[1]:.4f}); correlation with B over 10 to 100 is {corr_b:+.2f}. "
      "It does not improve, but it does drift up and settle: 'no improving trend' is what the data show")
# fix pass (round 2): lesson 5 'end at 0.2585, the same as at 2 trees'; homework 2 'do not improve after about 10 trees'
check("L5.s7 / homework-2 hw-stumps fix pass: end at 0.2585 as at 2 trees; no improvement after 10", "end at 0.2585, the same as at 2 trees" in t5 and has(t5, es[99], 4) and es[1] == es[99]
      and "between about 0.24 and 0.26" in t5 and "do not improve after about 10 trees" in th2 and es[99] >= es[9] and min(es[9:]) >= min(es[:9]) - .001, f"{es[1]} {es[99]} {min(es[9:])}")
# s2: one bootstrap tree against the tree on all rows, 30 books by 5 resamples
dd = []
for book in range(20, 50):
    Xb, yb = mk8(book, 400); Xt, yt = mk8(book + 1000, 2000)
    full = 1 - DecisionTreeClassifier(random_state=0).fit(Xb, yb).score(Xt, yt)
    for s in range(5):
        idx = np.random.default_rng(1000 * book + s).integers(0, 400, 400)
        dd.append((1 - DecisionTreeClassifier(random_state=0).fit(Xb[idx], yb[idx]).score(Xt, yt)) - full)
dd = np.array(dd)
check("L5.s2 one resampled tree is worse on average than the tree on all 400 (MC, 150 trees)", dd.mean() / (dd.std() / math.sqrt(len(dd))) > 3 and "still worse" in get(L5, "screens[2].feedback.byKey.seed"), f"mean {dd.mean():.4f}")
book = [int(i["label"]) for i in get(L5, "screens[3].canvas.params.containers[0].items")]; draw = [int(i["label"]) for i in get(L5, "screens[3].canvas.params.containers[1].items")]
check("L5.s3 never drawn", sorted(get(L5, "screens[3].widget.answer")) == sorted(f"k{b}" for b in book if b not in draw) and draw == np.random.default_rng(10).integers(0, 10, 10).tolist()
      and sorted(get(L5, "screens[3].widget.wrong[0].set")) == sorted(f"k{b}" for b in set(draw) if draw.count(b) == 2))
t = get(L5, "screens[4].explain.text")
check("L5.s4 miss chances", has(t, .9 ** 10, 3) and has(t, (1 - 1 / 400) ** 400, 3) and has(t, e1, 3))
check("L5.s2 about 253 distinct loans", "253" in get(L5, "screens[2].explain.text") and round(400 * (1 - (1 - 1 / 400) ** 400)) == 253)
check("L5.s11 independent consensus", has(get(L5, "screens[11].prose"), 4 / math.sqrt(50), 2))
check("L5.q2 soft vote", has(get(L5, "quiz[2].explain.text"), (.95 + 4 * .45) / 5, 2) and (.95 + 4 * .45) / 5 > .5)
# BaggingClassifier averages probabilities and calls class 1 only above 0.5 (screens[6].prose, quiz[2])
bg = BaggingClassifier(DecisionTreeClassifier(max_depth=3), n_estimators=7, random_state=0).fit(Xb1, yb1)
avgp = np.mean([e.predict_proba(Xn2)[:, 1] for e in bg.estimators_], axis=0)
check("L5.s6 scikit-learn's bagging averages predict_proba", np.allclose(bg.predict_proba(Xn2)[:, 1], avgp) and (bg.predict(Xn2) == (avgp > .5)).all() and "average exceeds 0.5" in get(L5, "screens[6].prose"))

# ---------------- lesson 6
ns6 = prelude(L6, "screens[7].widget"); NAMES = ns6["NAMES"]
X9, y9 = mk8(9, 400)
f8 = RandomForestClassifier(n_estimators=100, max_features=None, random_state=0).fit(X9, y9)
f2 = RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(X9, y9)
rootstr = lambda e: f"{NAMES[e.tree_.feature[0]]} ≤ {e.tree_.threshold[0]:.2f}".replace("-", "−").replace("−0.00", "0.00")
rows = get(L6, "screens[0].canvas.params.rows")
check("L6.s0 root splits", all(r[1] == rootstr(a) and r[2] == rootstr(b) for r, a, b in zip(rows, f8.estimators_, f2.estimators_)), str([rootstr(e) for e in f2.estimators_[:6]]))
nlev = sum(e.tree_.feature[0] == 0 for e in f2.estimators_)
check("L6.s0/s5 leverage roots", all(e.tree_.feature[0] == 0 for e in f8.estimators_) and f"{nlev} split on leverage" in get(L6, "screens[5].canvas.state.caption") and nlev == 25)
check("L6.s7 same resamples for every m", all((a == b).all() for a, b in zip(f8.estimators_samples_, f2.estimators_samples_)) and "same resamples" in get(L6, "screens[7].prose"))
mcurve = [1 - RandomForestClassifier(n_estimators=100, max_features=m, random_state=0).fit(X9, y9).score(Xn2, yn2) for m in range(1, 9)]
check("L6.s6 m curve", np.allclose(get(L6, "screens[6].canvas.params.series[0].values"), mcurve, atol=1e-9) and int(np.argmin(mcurve)) == 1 and "1.6 points" in get(L6, "screens[6].explain.text")
      and close(100 * (mcurve[7] - mcurve[1]), 1.55, .06))
check("L6.s6 default m for a classifier", RandomForestClassifier(n_estimators=3, random_state=0).fit(X9, y9).estimators_[0].max_features_ == 2)
# gain of m = 2 over bagging on fresh books: the line says 'modest and steady' over 12 unnamed books
gains, lowgap, highgap, d3gap = [], [], [], []
for b in range(100, 124):
    Xb, yb = mk8(b, 400); Xt, yt = mk8(b + 5000, 2000)
    a2 = RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(Xb, yb)
    a8 = RandomForestClassifier(n_estimators=100, max_features=None, random_state=0).fit(Xb, yb)
    gains.append(a2.score(Xt, yt) - a8.score(Xt, yt))
    pp = a2.predict_proba(Xt)[:, 1]
    lowgap.append(pp[pp < .3].mean() - yt[pp < .3].mean()); highgap.append(pp[pp > .7].mean() - yt[pp > .7].mean())
    d3gap.append(RandomForestClassifier(n_estimators=100, max_depth=3, max_features=2, random_state=0).fit(Xb, yb).score(Xt, yt)
                 - RandomForestClassifier(n_estimators=100, max_depth=3, max_features=1, random_state=0).fit(Xb, yb).score(Xt, yt))
gains = np.array(gains)
t = get(L6, "screens[6].explain.text")
check("L6.s6 m = 2 beats bagging on average (24 fresh books)", gains.mean() / (gains.std() / math.sqrt(len(gains))) > 2.5, f"mean {100 * gains.mean():.2f} points")
check("L6.s6 'Across 12 books the average gain was 0.7 points: modest and steady' (24 fresh books, seeds 100 to 123)",
      not ("steady" in t) or (gains > 0).mean() >= .9,
      f"the 12 books are not named; on 24 fresh books the mean gain is {100 * gains.mean():.2f} points, m = 2 wins on {(gains > 0).sum()} of 24 and the range is {100 * gains.min():.1f} to {100 * gains.max():.1f} points")
# fix pass (round 2): the line now names seeds 100 to 123 and states 0.5 points and 17 wins
check("L6.s6 fix pass: 'seeds 100 to 123 ... 0.5 points, and m = 2 won on 17'", not ("seeds 100 to 123" in t) or ("2,000 new loans" in t and has(t, 100 * gains.mean(), 1)
      and f"won on {int((gains > 0).sum())}" in t and "not on every book" in t and (gains <= 0).any()), f"mean {100 * gains.mean():.2f}, wins {int((gains > 0).sum())}")
# fix pass (fix-pass read follow-ups): 200 fresh books, make_loans seeds 1000 to 1199, each scored on
# make_loans(seed + 50000, 2000), forests with random_state 0 (the fixer's second set, seeds 3000 to 3199,
# test seeds + 70000, random_state = seed, gave 0.761 points and 168 wins)
g200 = []
for b in range(1000, 1200):
    Xb, yb = mk8(b, 400); Xt, yt = mk8(b + 50000, 2000)
    g200.append(RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(Xb, yb).score(Xt, yt)
                - RandomForestClassifier(n_estimators=100, max_features=None, random_state=0).fit(Xb, yb).score(Xt, yt))
g200 = 100 * np.array(g200)
check("L6.s6 fix pass (follow-up): '200 fresh books ... about 0.8 points ... won on about five in six ... not on every book'",
      "On 200 fresh books, each scored on 2,000 new loans" in t and "about 0.8 points" in t and "about five in six" in t and "not on every book" in t
      and round(g200.mean(), 1) == .8 and abs((g200 > 0).mean() - 5 / 6) < .05 and (g200 < 0).any(),
      f"mean {g200.mean():.3f} points, wins {(g200 > 0).sum()}, ties {(g200 == 0).sum()}, losses {(g200 < 0).sum()} of 200")
# calibration table of the m = 2 forest, bins [lo, hi)
p2 = f2.predict_proba(Xn2)[:, 1]; edges = [0, .1, .3, .5, .7, .9, 1.0001]
rows = get(L6, "screens[8].canvas.params.rows")
okc = True
for r, a, b in zip(rows, edges, edges[1:]):
    k = (p2 >= a) & (p2 < b)
    okc &= int(r[1]) == int(k.sum()) and close(float(r[2]), p2[k].mean(), .0006) and close(float(r[3]), yn2[k].mean(), .0006)
check("L6.s8 calibration table", okc)
check("L6.s8 votes pulled towards 0.5 on every fresh book (24 books)", min(lowgap) > 0 and max(highgap) < 0 and get(L6, "screens[8].widget.options[0].correct") is True, f"low {np.mean(lowgap):.3f}, high {np.mean(highgap):.3f}")
vote = np.mean([e.predict(Xn2) for e in f2.estimators_], axis=0)
check("L6.s9 for deep trees the vote share is predict_proba", np.allclose(vote, p2) and "equals `forest.predict_proba" in get(L6, "screens[9].feedback.correct"))
# quiz[2]: depth-3 forests on book 9
d3 = {m: RandomForestClassifier(n_estimators=100, max_depth=3, max_features=m, random_state=0).fit(X9, y9) for m in (1, 2, 8)}
t = get(L6, "quiz[2].prose")
check("L6.q2 depth-3 accuracies", all(has(t, d3[m].score(Xn2, yn2), 4) or has(t, d3[m].score(Xn2, yn2), 3) for m in (1, 2, 8)))
check("L6.q2 m = 1 falls behind m = 2 at depth 3 on fresh books (24 books)", np.mean(d3gap) > 0 and np.mean(np.array(d3gap) > 0) > .7, f"mean gap {np.mean(d3gap):.4f}")
use_tree = float(np.mean([0 in e.tree_.feature for e in d3[1].estimators_]))
use_path = float(np.mean([(e.decision_path(Xn2).toarray()[:, np.where(e.tree_.feature == 0)[0]].sum(1) > 0).mean() if (e.tree_.feature == 0).any() else 0.0 for e in d3[1].estimators_]))
t = get(L6, "quiz[2].widget.options[0].text")
check("L6.q2 'with only 3 levels the trees rarely reach leverage'", not ("rarely reach leverage" in t) or use_tree < .2,
      f"{use_tree:.0%} of the 100 m = 1 depth-3 trees split on leverage somewhere and {use_path:.0%} of root-to-leaf paths use it (theory 1 - (7/8)^7 = {1 - (7 / 8) ** 7:.0%} and 1 - (7/8)^3 = {1 - (7 / 8) ** 3:.0%}): often missed, not rarely reached")
# fix pass (round 2): 'most paths never use leverage'
check("L6.q2 fix pass: 'most paths never use leverage'", "most paths never use leverage" in t and use_path < .5 and (7 / 8) ** 3 > .5, f"{use_path:.0%} of paths use leverage")
# s3: rho and sigma^2 of single trees across 200 fresh books (pairs of trees per book, 300 fixed loans)
xq = mk8(777, 300)[0]; est = {}
for mf in (None, 2):
    A, B = [], []
    for b in range(1000, 1200):
        Xb, yb = mk8(b, 400)
        fr = RandomForestClassifier(n_estimators=2, max_features=mf, random_state=b).fit(Xb, yb)
        A.append(fr.estimators_[0].predict_proba(xq)[:, 1]); B.append(fr.estimators_[1].predict_proba(xq)[:, 1])
    A, B = np.array(A), np.array(B)
    var = (A.var(0) + B.var(0)) / 2; cov = ((A - A.mean(0)) * (B - B.mean(0))).mean(0)
    est[mf] = (float(cov.mean() / var.mean()), float(var.mean()))
t = get(L6, "screens[3].prose")
rb, sb, rf, sf = [float(v) for v in re.findall(r"= (0\.\d+)", t)]
check("L6.s3 measured rho and sigma^2 (MC, 200 fresh books)", abs(est[None][0] - rb) < .04 and abs(est[None][1] - sb) < .02 and abs(est[2][0] - rf) < .03 and abs(est[2][1] - sf) < .02
      and est[2][0] * est[2][1] < .6 * est[None][0] * est[None][1], f"bagged {est[None]}, m=2 {est[2]}")

# ---------------- lesson 7
cur = get(L7, "screens[2].canvas.params")
ser7 = {s["id"]: s["values"] for s in cur["series"]}
okk = True
for B in (1, 5, 20, 50, 100, 150):
    with warnings.catch_warnings(record=True) as wrn:
        warnings.simplefilter("always")
        fo = RandomForestClassifier(n_estimators=B, oob_score=True, random_state=0).fit(X9, y9)
    dfun = fo.oob_decision_function_
    okk &= close(ser7["oob"][B - 1], 1 - fo.oob_score_, 1e-9) and close(ser7["te"][B - 1], 1 - fo.score(Xn2, yn2), 1e-9) and cur["params"]["z"][B - 1] == int((dfun.sum(1) == 0).sum())
    if B == 5:
        k5 = dfun.sum(1) == 0
        msg = " ".join(str(x.message) for x in wrn)
        check("L7.s3 scikit-learn warns, writes a row of zeros and scores the row as class 0", "Some inputs do not have OOB scores" in msg and not np.isnan(dfun).any()
              and close(fo.oob_score_, np.mean(np.argmax(dfun, 1) == y9), 1e-12) and "row of zeros" in get(L7, "screens[3].prose") and int(k5.sum()) == 36 and "this forest had 36" in get(L7, "screens[3].explain.text"))
        cov_acc = np.mean(np.argmax(dfun[~k5], 1) == y9[~k5])
        check("L7.s3 scoring uncovered rows as class 0 inflates the error here", np.mean(y9[k5] == 0) < cov_acc and "inflates the error" in get(L7, "screens[3].explain.text"))
check("L7.s2 OOB and test curves, loans with no OOB tree", okk)
t = get(L7, "quiz[1].widget.options[1].why")
check("L7.q1 'Every row gets an OOB prediction' (the lesson's own 5-tree forest leaves 36 loans without one)", not t.startswith("Every row gets an OOB prediction.") or int(k5.sum()) == 0,
      f"at B = 5 on book 9, {int(k5.sum())} of 400 loans have no OOB tree (screens[3]); the line holds only once the forest has enough trees")
# fix pass (round 2): 'With enough trees every row gets an OOB prediction': at 20 trees on book 9 every loan has one
f20 = RandomForestClassifier(n_estimators=20, oob_score=True, random_state=0).fit(X9, y9)
check("L7.q1 fix pass: 'With enough trees every row gets an OOB prediction'", t.startswith("With enough trees every row gets an OOB prediction.") and int((f20.oob_decision_function_.sum(1) == 0).sum()) == 0)
bars = get(L7, "screens[6].canvas.state.values")
okb = True
for m in (1, 2, 4, 8):
    fo = RandomForestClassifier(n_estimators=100, max_features=m, oob_score=True, random_state=0).fit(X9, y9)
    cvv = cross_val_score(RandomForestClassifier(n_estimators=100, max_features=m, random_state=0), X9, y9, cv=5).mean()
    okb &= close(bars["oob"][f"m{m}"], fo.oob_score_, 1e-9) and close(bars["cv"][f"m{m}"], cvv, 1e-9)
check("L7.s6 OOB against CV bars", okb and has(get(L7, "screens[6].explain.text"), math.sqrt(.77 * .23 / 400), 2))
check("L7 summary: chance of no OOB tree", has(get(L7, "summary.formula.note"), 100 * .632 ** 5, 0) and .632 ** 50 < 1e-9 and "10^{-10}" in get(L7, "screens[3].explain.text"))


# s8: OOB on overlapping 10-day labels of pure noise (MC, 20 series)
def noise_days(seed, n=500, h=10):
    r = np.random.default_rng(seed).standard_normal(n + 60) * .01
    Xr = np.array([[r[t - 9:t + 1].sum(), r[t - 19:t + 1].std(), r[t - 4:t + 1].sum()] for t in range(30, 30 + n)])
    return Xr, np.array([int(r[t + 1:t + 1 + h].sum() > 0) for t in range(30, 30 + n)])


oobs, wfs, cors = [], [], []
for s in range(20):
    Xs, ys_ = noise_days(s)
    oobs.append(RandomForestClassifier(n_estimators=100, oob_score=True, random_state=0).fit(Xs[:300], ys_[:300]).oob_score_)
    wfs.append(np.mean([RandomForestClassifier(n_estimators=100, random_state=0).fit(Xs[:a - 10], ys_[:a - 10]).score(Xs[a:a + 50], ys_[a:a + 50]) for a in range(300, 500, 50)]))
    cors.append(np.corrcoef(ys_[:-1], ys_[1:])[0, 1])
check("L7.s8 OOB flatters on overlapping labels of pure noise; walk-forward does not (MC, 20 series)", min(oobs) > .52 and np.mean(oobs) > .6 and abs(np.mean(wfs) - .5) < .04
      and get(L7, "screens[8].widget.options[0].correct") is True, f"OOB {np.mean(oobs):.3f}, walk-forward {np.mean(wfs):.3f}")
check("L7.s8 neighbouring 10-day labels: correlation near 0.71 in theory, 0.73 stated for this sample", abs(np.mean(cors) - 2 / math.pi * math.asin(.9)) < .03 and abs(.73 - 2 / math.pi * math.asin(.9)) < .05
      and "0.73" in get(L7, "screens[8].explain.text"))

# ---------------- lesson 8
ns8 = prelude(L8, "screens[3].widget"); mkb = ns8["make_book"]
Xk, yk = mkb(1, 400); Xkt, ykt = mkb(2, 2000)
fk = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xk, yk)
COLS = ns8["COLS"]
pair8 = get(L8, "screens[1].canvas")
pit = permutation_importance(fk, Xkt, ykt, n_repeats=10, random_state=0); ptr = permutation_importance(fk, Xk, yk, n_repeats=10, random_state=0)
check("L8.s1 impurity and permutation importances", all(close(pair8["left"]["state"]["values"][c], fk.feature_importances_[i], 6e-5) and close(pair8["right"]["state"]["values"][c], pit.importances_mean[i], 6e-5) for i, c in enumerate(COLS))
      and has(get(L8, "screens[1].prose"), fk.score(Xkt, ykt), 3))
ra = np.argsort(np.argsort(-fk.feature_importances_, kind="stable"), kind="stable"); rb_ = np.argsort(np.argsort(-pit.importances_mean, kind="stable"), kind="stable")
check("L8.s1 loan_id moves most", get(L8, "screens[1].widget.answer") == [COLS[int(np.argmax(np.abs(ra - rb_)))]])
tr8 = get(L8, "screens[6].canvas.left.state.values")
check("L8.s6 training-row permutation importances", all(close(tr8[c], ptr.importances_mean[i], 6e-5) for i, c in enumerate(COLS)) and fk.score(Xk, yk) == 1.0 and "100%" in get(L8, "screens[6].explain.text")
      and abs(ptr.importances_std[4] / math.sqrt(10) - .003) < .0015 and "0.003" in get(L8, "screens[6].widget.options[3].why"))
abl = {}
for nm, cols in (("ttm", [0, 1, 3, 4, 5, 6]), ("cov", [0, 2, 3, 4, 5, 6]), ("both", [0, 3, 4, 5, 6])):
    g = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xk[:, cols], yk); abl[nm] = g.score(Xkt[:, cols], ykt)
    if nm == "ttm":
        cov_after = permutation_importance(g, Xkt[:, cols], ykt, n_repeats=10, random_state=0).importances_mean[1]
v5 = get(L8, "screens[5].canvas.state.values"); t = get(L8, "screens[5].explain.text")
check("L8.s5 ablation", close(v5["ttm"], abl["ttm"], 1e-9) and close(v5["cov"], abl["cov"], 1e-9) and has(t, abl["both"], 4) and has(t, cov_after, 3)
      and has(get(L8, "screens[5].prose"), np.corrcoef(Xk[:, 1], Xk[:, 2])[0, 1], 2) and "9.5 points" in t and close(100 * (fk.score(Xkt, ykt) - abl["both"]), 9.55, .06))


def pdp(v):
    Z = Xkt.copy(); Z[:, 0] = v
    return float(fk.predict_proba(Z)[:, 1].mean())


w = get(L8, "screens[7].widget")
check("L8.s7 partial dependence", close(w["answer"], pdp(1.0) - pdp(-1.0), 1e-4) and close(w["wrong"][1]["value"], pdp(2.5) - pdp(-2.5), 1e-4) and f"Only {(Xk[:, 0] > 1.5).sum()} of 400" in get(L8, "screens[7].explain.text"))
ii, oi, trp, tep = [], [], [], []
for b in range(50, 62):
    Xb, yb = mkb(b, 400); Xt, yt = mkb(b + 900, 2000)
    fo = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xb, yb)
    ii.append(fo.feature_importances_[4]); oi.append(fo.feature_importances_[5])
    trp.append(permutation_importance(fo, Xb, yb, n_repeats=5, random_state=0).importances_mean[4]); tep.append(permutation_importance(fo, Xt, yt, n_repeats=5, random_state=0).importances_mean[4])
check("L8 impurity importance favours the continuous noise column; training-row shuffles credit it; held-out shuffles do not (12 fresh books)",
      min(ii) > 3 * max(oi) and min(trp) > .03 and abs(np.mean(tep)) < .01 and get(L8, "quiz[2].widget.options[0].correct") is True and get(L8, "screens[6].widget.options[0].correct") is True,
      f"loan_id impurity {np.mean(ii):.3f}, odd_day {np.mean(oi):.3f}, train perm {np.mean(trp):.3f}, test perm {np.mean(tep):.4f}")
# screens[8].explain: 'A zero importance means this model never used the column.' The lesson's own forest splits on loan_id
# in every tree, yet its held-out permutation importance is at or below zero.
uses_id = float(np.mean([4 in e.tree_.feature for e in fk.estimators_]))
t = get(L8, "screens[8].explain.text")
check("L8.s8 'A zero importance means this model never used the column' (permutation importance of loan_id)",
      not ("A zero importance means this model never used the column" in t) or not (uses_id > .5 and pit.importances_mean[4] <= 0),
      f"{uses_id:.0%} of the 100 trees split on loan_id (impurity share {fk.feature_importances_[4]:.3f}), yet its held-out permutation importance is {pit.importances_mean[4]:.4f}: "
      "a zero permutation importance means the model does not rely on the column, not that it never used it")
# fix pass (round 2): 'Here both zeros mean this model never used the column' (a constant column: no tree splits on it, a shuffle returns it)
Xc_ = np.column_stack([Xk, np.ones(len(Xk))]); fc_ = RandomForestClassifier(n_estimators=20, random_state=0).fit(Xc_, yk)
check("L8.s8 fix pass: a constant column is never split on and has zero importance under both methods", "Here both zeros mean this model never used the column" in t
      and all(Xc_.shape[1] - 1 not in e.tree_.feature for e in fc_.estimators_) and fc_.feature_importances_[-1] == 0
      and permutation_importance(fc_, np.column_stack([Xkt, np.ones(len(Xkt))]), ykt, n_repeats=3, random_state=0).importances_mean[-1] == 0)
# quiz[0]: XOR interaction, flat partial dependence yet large permutation importance
rng = np.random.default_rng(5); Xi = rng.standard_normal((3000, 2)); yi = ((Xi[:, 0] > 0) != (Xi[:, 1] > 0)).astype(int)
fx = RandomForestClassifier(n_estimators=50, random_state=0).fit(Xi[:2000], yi[:2000])
pd_a = []
for v in (-1.5, -.5, .5, 1.5):
    Z = Xi[2000:].copy(); Z[:, 0] = v; pd_a.append(fx.predict_proba(Z)[:, 1].mean())
check("L8.q0 an XOR interaction: flat partial dependence, large permutation importance", max(pd_a) - min(pd_a) < .1 and permutation_importance(fx, Xi[2000:], yi[2000:], n_repeats=5, random_state=0).importances_mean[0] > .3
      and get(L8, "quiz[0].widget.options[0].correct") is True)

# ====================================================================================
# 4. Level 3: boosting
# ====================================================================================
ns9 = prelude(L9, "screens[3].widget"); mkt = ns9["make_trades"]


def boost(x, y, xv, yv, depth, rounds):
    Xa, Xb_ = x.reshape(-1, 1), xv.reshape(-1, 1); p, pv, tr_, te_ = np.zeros(len(y)), np.zeros(len(yv)), [], []
    for _ in range(rounds):
        tt = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(Xa, y - p); p = p + tt.predict(Xa); pv = pv + tt.predict(Xb_)
        tr_.append(mse(y, p)); te_.append(mse(yv, pv))
    return tr_, te_


x7, y7 = mkt(7); xv7, yv7 = mkt(107, n=400)
trs, tes = boost(x7, y7, xv7, yv7, 1, 100); tr4, te4 = boost(x7, y7, xv7, yv7, 4, 30)
pm = get(L9, "screens[2].canvas.params.params")
check("L9.s2 stage MSEs", np.allclose(pm["tr"], [trs[i - 1] for i in pm["ns"]], atol=.006) and np.allclose(pm["te"], [tes[i - 1] for i in pm["ns"]], atol=.006)
      and get(L9, "screens[2].widget.options")[int(np.argmin(pm["te"]))].get("correct") is True)
ser = get(L9, "screens[6].canvas.params.series")
check("L9.s6 stumps against depth 4", np.allclose(ser[0]["values"], tes[:30], atol=.006) and np.allclose(ser[1]["values"], te4, atol=.006) and has(get(L9, "screens[6].prose"), tr4[5], 2)
      and has(get(L9, "screens[6].feedback.byKey.same"), min(tes), 2) and min(i for i in range(30) if te4[i] > tes[i]) == 2)
w4 = 0
for s in range(200, 260):
    a_, b_ = mkt(s); av, bv = mkt(s + 5000, n=400)
    w4 += min(boost(a_, b_, av, bv, 1, 60)[1]) < min(boost(a_, b_, av, bv, 4, 30)[1])
check("L9.s6 stumps reach a lower test MSE than depth-4 trees (60 fresh seeds)", w4 / 60 > .85 and get(L9, "screens[6].widget.options[0].correct") is True, f"{w4 / 60:.2f}")
Xa7 = x7.reshape(-1, 1); p50 = np.zeros(len(y7))
for _ in range(50):
    s50 = DecisionTreeRegressor(max_depth=1, random_state=0).fit(Xa7, y7 - p50); out50 = s50.predict(Xa7); p50 = p50 + out50
t = get(L9, "quiz[2].prose")
check("L9.q2 the 50th stump's outputs and the range of impact", -.4 <= out50.min() and out50.max() <= .1 and "−0.4 and +0.1" in t and math.floor(y7.min()) == 2 and math.floor(y7.max()) == 27 and "2 to 27" in t,
      f"{out50.min():.3f} {out50.max():.3f} {y7.min()} {y7.max()}")
t = get(L9, "screens[8].explain.text")
check("L9.s8 logistic boosting numbers", has(t, 1 / (1 + math.exp(-.3)), 4) and has(t, 1 - 1 / (1 + math.exp(-.3)), 4))
check("L9.s9 desk forecast", "0.85" in get(L9, "screens[9].widget.options[0].text") and "0.43" in get(L9, "screens[9].widget.options[1].text") and close((1.2 - .35) / 2, .425, 1e-9))

# ---------------- lesson 10
ns10 = prelude(L10, "screens[2].widget")
Xm, ym = ns10["make_vol"](11); Xmt, ymt, Xmv, ymv = Xm[:300], ym[:300], Xm[300:], ym[300:]


def gcurve(lr, n, depth=2, rs=0, sub=1.0):
    g = GradientBoostingRegressor(learning_rate=lr, n_estimators=n, max_depth=depth, random_state=rs, subsample=sub).fit(Xmt, ymt)
    return [mse(ymv, p) for p in g.staged_predict(Xmv)], g


C10 = {lr: gcurve(lr, 200) for lr in (1, .1, .01)}
ser = {s["label"]: s["values"] for s in get(L10, "screens[0].canvas.params.series")}
check("L10.s0 three curves", all(np.allclose(v, C10[lr][0], atol=6e-4) for v, lr in zip(ser.values(), (1, .1, .01))))
tab = get(L10, "screens[1].widget.rows")
check("L10.s1 best stages", all(r[1]["answer"] == int(np.argmin(C10[lr][0])) + 1 and close(r[2]["answer"], min(C10[lr][0]), .01) for r, lr in zip(tab, (1, .1, .01))))
check("L10.s7 nu 0.01 at 55 trees", close(get(L10, "screens[7].widget.answer"), C10[.01][0][54], .05))
c1000, _ = gcurve(.01, 1000)
t = get(L10, "screens[7].explain.text")
check("L10.s7 retuned nu 0.01", f"{int(np.argmin(c1000)) + 1} trees" in t and has(t, min(c1000), 2))
t = get(L10, "quiz[0].prose")
check("L10.q0 training MSEs", has(t, mse(ymt, C10[1][1].predict(Xmt)), 3) and has(t, mse(ymt, gcurve(.1, 55)[1].predict(Xmt)), 2) and has(get(L10, "quiz[0].explain.text"), C10[1][0][-1], 2))
rows = get(L10, "screens[4].canvas.params.rows")
full_col, half_col = [], []
for rs in range(5):
    full_col.append(min(gcurve(.1, 200, rs=rs)[0])); half_col.append(min(gcurve(.1, 200, rs=rs, sub=.5)[0]))
check("L10.s4 subsampling table", all(close(float(r[1]), a_, .006) and close(float(r[2]), b_, .006) for r, a_, b_ in zip(rows, full_col, half_col))
      and close(float(rows[5][1]), np.mean(full_col), .006) and close(float(rows[5][2]), np.mean(half_col), .006)
      and has(get(L10, "screens[4].widget.options[0].text"), max(float(r[2]) for r in rows[:5]) - min(float(r[2]) for r in rows[:5]), 2)
      and has(get(L10, "screens[4].widget.options[0].text"), float(rows[5][2]) - float(rows[5][1]), 2))
t = get(L10, "screens[4].prose")
spread_full = max(full_col) - min(full_col)
check("L10.s4 'random_state now changes the answer' (it already moves the all-rows column)", not ("now changes the answer" in t) or spread_full == 0,
      f"with all rows the five seeds already give {min(full_col):.2f} to {max(full_col):.2f} (tie-breaking between equal splits); subsampling widens the spread to {max(half_col) - min(half_col):.2f}")
# fix pass (round 2): 'now moves the answer far more; with all rows it only breaks ties between equal splits'
check("L10.s4 fix pass: the seed moves the all-rows column a little and the half-rows column far more", "moves the answer far more" in t and "breaks ties between equal splits" in t
      and 0 < spread_full and max(half_col) - min(half_col) > 10 * spread_full, f"spreads {spread_full:.3f} and {max(half_col) - min(half_col):.3f}")
grid = [["%.2f (%d)" % (min(c), int(np.argmin(c)) + 1) for c in (gcurve(lr, 200, depth=d)[0] for lr in (1, .3, .1, .03))] for d in (1, 2, 3, 4)]
cells = get(L10, "screens[8].canvas.params.cells")
flat = [(float(c.split()[0]), i, j) for i, r in enumerate(cells) for j, c in enumerate(r)]
bi = min(flat)
check("L10.s8 grid", cells == grid and get(L10, "screens[8].widget.answer") == [f"r{bi[1] + 1}c{bi[2] + 1}"])
ns10b = prelude(L10, "screens[6].widget"); mkr = ns10b["make_regime"]
rr = []
for s in range(20, 40):
    Xr, yr = mkr(s); o = []
    for d in (1, 2):
        g = GradientBoostingRegressor(learning_rate=.1, n_estimators=200, max_depth=d, random_state=0).fit(Xr[:300], yr[:300]); o.append(mse(yr[300:], g.predict(Xr[300:])))
    rr.append((o[0], o[1], float(np.var(yr[300:]))))
rr = np.array(rr)
check("L10.s6 stumps near the variance of y or worse, depth 2 far below, on every fresh seed (20 seeds)", (rr[:, 0] / rr[:, 2]).min() > .85 and (rr[:, 1] < .6 * rr[:, 0]).all()
      and get(L10, "screens[5].widget.options[0].correct") is True, f"stump/var min {(rr[:, 0] / rr[:, 2]).min():.2f}")
t = get(L10, "screens[6].explain.text")
check("L10.s6 'Depth 2 lands near the noise floor of 1' (20 fresh seeds)", not ("lands near the noise floor of 1" in t) or rr[:, 1].mean() < 1.3,
      f"depth-2 test MSE runs {rr[:, 1].min():.2f} to {rr[:, 1].max():.2f}, mean {rr[:, 1].mean():.2f}, on 20 fresh seeds (the lesson's own three are 1.85, 1.39 and 2.09): about twice the floor of 1")
# fix pass (round 2): 'Depth 2 scores 1.39 to 2.09' on the screen's three panels, all above the floor of 1 and far below the stumps
d2 = [eval(c["expect"])[1] for c in get(L10, "screens[6].widget.tests")]; d1 = [eval(c["expect"])[0] for c in get(L10, "screens[6].widget.tests")]
check("L10.s6 fix pass: 'Depth 2 scores 1.39 to 2.09 ... still above the noise floor of 1'", f"{min(d2):.2f} to {max(d2):.2f}" in t and min(d2) > 1 and max(d2) < .5 * min(d1), f"{d1} {d2}")
# fix pass (fix-pass read follow-ups): the range is scoped to the screen's three panels (fresh panels run wider)
check("L10.s6 fix pass (follow-up): 'On these three panels depth 2 scores 1.39 to 2.09'", f"On these three panels depth 2 scores {min(d2):.2f} to {max(d2):.2f}" in t
      and len(d2) == 3 and rr[:, 1].max() > max(d2), f"panels {d2}; 20 fresh seeds {rr[:, 1].min():.2f} to {rr[:, 1].max():.2f}")
Xr3, yr3 = mkr(3)
check("L10.s5 guessing the mean", has(get(L10, "screens[5].explain.text"), mse(yr3[300:], yr3[:300].mean()), 2))

# ---------------- lesson 11
ns11 = prelude(L11, "screens[4].widget"); ns11.update(prelude(L11, "screens[7].widget"))
Xc1, yc1 = ns11["make_credit"](1)
hg = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=.2, n_iter_no_change=10, random_state=0).fit(Xc1[:1500], yc1[:1500])
vs = -hg.validation_score_
t = get(L11, "screens[4].explain.text")
check("L11.s4 early stopping trace", has(t, vs.min(), 4) and f"after {int(np.argmin(vs))} trees" in t and f"stopped at {hg.n_iter_}" in t and has(t, vs[0], 4) and len(vs) == hg.n_iter_ + 1
      and has(get(L11, "screens[4].feedback.correct"), vs[-1], 4) and close(vs[0], log_loss(yc1[:1500], [yc1[:1500].mean()] * 1500), .01) and f"{yc1.mean():.4f}" in get(L11, "screens[4].canvas.params.lines"))
ll = {}
for nm, cst in (("up", [1, 0, 0, 0, 0]), ("free", None), ("down", [-1, 0, 0, 0, 0])):
    g = HistGradientBoostingClassifier(monotonic_cst=cst, max_depth=2, max_iter=100, early_stopping=False, random_state=0).fit(Xc1[:1000], yc1[:1000])
    ll[nm] = log_loss(yc1[1000:], g.predict_proba(Xc1[1000:])[:, 1])
t = get(L11, "screens[8].explain.text")
check("L11.s8 monotone constraint", has(t, ll["up"], 4) and has(t, ll["free"], 4) and has(t, ll["down"], 4) and has(t, log_loss(yc1[1000:], [yc1[:1000].mean()] * 1000), 4) and ll["down"] > ll["free"])
n_full = HistGradientBoostingClassifier(early_stopping=True, learning_rate=.01, random_state=0).fit(Xc1, yc1).n_iter_
n_1500 = HistGradientBoostingClassifier(early_stopping=True, learning_rate=.01, random_state=0).fit(Xc1[:1500], yc1[:1500]).n_iter_
t = get(L11, "quiz[0].prose")
check("L11.q0 n_iter_ = 100 at learning rate 0.01 on all 2,000 firms of make_credit(1)", n_full == 100 and "n_iter_ = 100" in t)
check("L11.q0 'On the credit data ... n_iter_ = 100' also holds on the lesson's own 1,500 training firms", not t.startswith("On the credit data") or n_1500 == 100,
      f"on X[:1500] of make_credit(1), the split every fit of this lesson uses, the same call stops early with n_iter_ = {n_1500}; only the full 2,000 rows give 100")
# fix pass (round 2): the prose now names all 2,000 firms of make_credit(1)
check("L11.q0 fix pass: 'On all 2,000 firms of make_credit(1)'", t.startswith("On all 2,000 firms of `make_credit(1)`") and len(yc1) == 2000 and n_full == 100)
Xd4, yd4 = ns11["make_daily"](4)
hd = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=.2, n_iter_no_change=10, random_state=0).fit(Xd4[:1200], yd4[:1200])
con = get(L11, "screens[6].canvas.params.lines")
vv = -hd.validation_score_[[0, -1]]
check("L11.s6 random validation fraction on noise", con[4] == str(hd.n_iter_) and con[6] == f"[{vv[0]:.4f}, {vv[1]:.4f}]" and con[8] == f"{log_loss(yd4[1200:], hd.predict_proba(Xd4[1200:])[:, 1]):.4f}"
      and con[10] == f"{log_loss(yd4[1200:], [yd4[:1200].mean()] * 300):.4f}" and vv[1] < vv[0])
gd = GradientBoostingClassifier(n_estimators=100, learning_rate=.1, max_depth=2, random_state=0).fit(Xd4[:960], yd4[:960])
ls = [log_loss(yd4[960:1200], p[:, 1], labels=[0, 1]) for p in gd.staged_predict_proba(Xd4[960:1200])]
g2 = GradientBoostingClassifier(n_estimators=int(np.argmin(ls)) + 1, learning_rate=.1, max_depth=2, random_state=0).fit(Xd4[:1200], yd4[:1200])
t = get(L11, "screens[7].explain.text")
check("L11.s7 later-block stopping", f"{int(np.argmin(ls)) + 1} trees" in t and has(t, min(ls), 4) and has(t, ls[-1], 4) and has(t, log_loss(yd4[1200:], g2.predict_proba(Xd4[1200:])[:, 1]), 4))
hl = HistGradientBoostingClassifier(early_stopping=False, max_iter=100, random_state=0).fit(Xd4[:960], yd4[:960])
lh = [log_loss(yd4[960:1200], p[:, 1], labels=[0, 1]) for p in hl.staged_predict_proba(Xd4[960:1200])]
check("L11.s7 'the later block picks 2 trees, not 24': the histogram model itself also stops within 3 trees on the later block", int(np.argmin(lh)) + 1 <= 3 and "not 24" in get(L11, "screens[7].feedback.correct"))
# screens[9] and quiz[1]: 'boosted probabilities are often off in the tails' (20 fresh books, 20,000 fresh firms each)
topgap = []
for s in range(20, 40):
    Xc, yc = ns11["make_credit"](s); Xf, yf = ns11["make_credit"](s + 700, n=20000)
    pf = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=.2, n_iter_no_change=10, random_state=0).fit(Xc[:1500], yc[:1500]).predict_proba(Xf)[:, 1]
    k = pf >= np.quantile(pf, .95); topgap.append(pf[k].mean() - yf[k].mean())
check("L11.s9/q1 early-stopped boosting is off in the top tail on every fresh book (20 books)", min(topgap) > .03 and "off in the tails" in get(L11, "screens[9].widget.options[2].why")
      and "often in the tails" in get(L11, "quiz[1].widget.options[2].why"), f"top 5% predicted minus observed {np.mean(topgap):.3f}")
# the log-loss slope is p - y (screens[0], [1], [2]) and Newton leaf step (problems-3)
F = np.linspace(-3, 3, 13); num = (np.log1p(np.exp(-(F + 1e-6))) - np.log1p(np.exp(-(F - 1e-6)))) / 2e-6
check("L11.s0 slope of ln(1 + e^-F) is p - 1", np.allclose(num, 1 / (1 + np.exp(-F)) - 1, atol=1e-6) and "p - 1" in get(L11, "screens[0].feedback.correct"))

# ---------------- lesson 12
ns12 = prelude(L12, "screens[4].widget"); bfit = ns12["boost_fit"]
Xs4, ys4, nx4 = ns12["make_study"](4)
vol, mv = Xs4[:, 1], np.abs(Xs4[:, 0])
vals = get(L12, "screens[2].canvas.state.values"); cap = get(L12, "screens[2].canvas.state.caption")
grp = {"lo": vol <= .012, "hs": (vol > .012) & (mv <= .015), "hb": (vol > .012) & (mv > .015)}
check("L12.s2 planted signal", all(close(vals[k], ys4[m].mean(), .0006) and f"({int(m.sum())})" in cap for k, m in grp.items()))


def three(Xa, ya):
    return [make_pipeline(StandardScaler(), LogisticRegression()).fit(Xa, ya), RandomForestClassifier(n_estimators=30, max_depth=3, min_samples_leaf=20, random_state=0).fit(Xa, ya), bfit(Xa, ya)]


P, Tt, Rr, folds = [[], [], []], [], [], []
first_train_last = None
for trn, tst in TimeSeriesSplit(n_splits=5, test_size=50, gap=1).split(Xs4):
    if first_train_last is None:
        first_train_last = int(trn[-1])
    row = []
    for j, m in enumerate(three(Xs4[trn], ys4[trn])):
        p = m.predict_proba(Xs4[tst])[:, 1]; P[j].extend(p); row.append(float(np.mean((p > .5) == ys4[tst])))
    folds.append(row + [float(ys4[tst].mean())]); Tt.extend(ys4[tst]); Rr.extend(nx4[tst])
P, Tt, Rr = np.array(P), np.array(Tt), np.array(Rr)
hits = [float(np.mean((p > .5) == Tt)) for p in P]
check("L12.s3 first fold", first_train_last == get(L12, "screens[3].widget.answer"))
rows = get(L12, "screens[6].canvas.params.rows")
check("L12.s6 hit rates and AUC", all(close(float(r[1]), h, .0006) and close(float(r[2]), roc_auc_score(Tt, p), .0006) for r, h, p in zip(rows, hits, P)) and close(float(rows[3][1]), 1 - Tt.mean(), .0006))
rows = get(L12, "screens[10].canvas.params.rows")
check("L12.s10 fold table", all(all(close(float(c), v, .0051) for c, v in zip(r[1:], f)) for r, f in zip(rows, folds)))
consts = [max(f[3], 1 - f[3]) for f in folds]
t = get(L12, "screens[10].widget.options[0].text")
check("L12.s10 forest against the best constant by fold", round(100 * (folds[1][1] - consts[1])) == 12 and round(100 * (folds[2][1] - consts[2])) == 8 and round(100 * (folds[3][1] - consts[3])) == -6
      and "12 and 8 points" in t and "by 6" in t and round(100 * math.sqrt(.25 / 50)) == 7)
pnl = {}
for nm, p in zip("lfb", P):
    pos = np.where(p > .5, 1.0, -1.0); prev = np.concatenate([[0.0], pos[:-1]])
    pnl[nm] = ((pos * Rr).sum() * 1e3, (.001 * np.abs(pos - prev)).sum() * 1e3, np.cumsum(pos * Rr - .001 * np.abs(pos - prev)) * 1e3)
ser = {s["id"]: s["values"] for s in get(L12, "screens[7].canvas.params.series")}
t = get(L12, "screens[7].explain.text")
check("L12.s7 P&L after costs", all(np.allclose(ser[k], pnl[k][2], atol=.06) for k in "lfb") and f"£{pnl['f'][0]:.0f}k" in t and f"£{pnl['b'][0]:.0f}k" in t and f"£{pnl['f'][1]:.0f}k" in t
      and f"£{pnl['b'][1]:.0f}k" in t and f"£{pnl['l'][1]:.0f}k" in get(L12, "screens[7].widget.options[2].why") and get(L12, "screens[7].widget.options[0].correct") is True
      and pnl["b"][2][-1] > pnl["f"][2][-1] > pnl["l"][2][-1])
Psh = [np.zeros(len(ys4)) for _ in range(3)]
for trn, tst in KFold(5, shuffle=True, random_state=0).split(Xs4):
    for j, m in enumerate(three(Xs4[trn], ys4[trn])):
        Psh[j][tst] = m.predict_proba(Xs4[tst])[:, 1]
bsh = max(ys4.mean(), 1 - ys4.mean())
rows = get(L12, "screens[9].canvas.params.rows")
tsh = lambda h, b, n: (h - b) / math.sqrt(b * (1 - b) / n)
hsh = [float(np.mean((p > .5) == ys4)) for p in Psh]
check("L12.s9 shuffled folds", rows[0][2] == f"{bsh:.3f}" and rows[1][2] == f"{hsh[0]:.3f}" and rows[2][2] == f"{hsh[1]:.3f} ($t$ = {tsh(hsh[1], bsh, 980):.2f})" and rows[3][2] == f"{hsh[2]:.3f} ($t$ = {tsh(hsh[2], bsh, 980):.2f})",
      f"{hsh} {bsh}")
t = get(L12, "screens[9].widget.options[1].why")
study_text = json.dumps(get(L12, "screens[9].prose")) + get(L12, "screens[4].widget.prelude") + json.dumps(get(L12, "screens[9].canvas"))
check("L12.s9 'The models scoring 2019 were trained on 2020' (the study has 980 numbered days and no calendar years)", not re.search(r"20\d\d", t) or re.search(r"20\d\d", study_text) is not None,
      "the line names calendar years that the item, its table and make_study never define; the hint beside it speaks of day 400 and days 401 to 979")
# fix pass (round 2): 'The model scoring day 400 was trained on most of days 401 to 979' under KFold(5, shuffle=True, random_state=0)
tr400 = next(tr for tr, te in KFold(5, shuffle=True, random_state=0).split(np.arange(980)) if 400 in te)
later = int(np.isin(np.arange(401, 980), tr400).sum())
check("L12.s9 fix pass: the shuffled-fold model for day 400 trains on most of days 401 to 979", "day 400 was trained on most of days 401 to 979" in t and later > 579 / 2, f"{later} of 579")
check("L12.q1 no-signal study in standard errors", has(get(L12, "quiz[1].widget.options[1].why"), (.516 - .512) / math.sqrt(.512 * .488 / 250), 1) and has(get(L12, "quiz[1].widget.options[2].why"), (.512 - .46) / math.sqrt(.512 * .488 / 250), 1))
# best of k unskilled models (quiz[2], homework-3 colleague): P(max of 4 z >= 1.26) and E[max of 5 z]
z = np.random.default_rng(3).standard_normal((200000, 5))
p4 = float(np.mean(z[:, :4].max(1) >= 1.26)); m5 = float(z.max(1).mean()); p5 = float(np.mean(z.max(1) >= 1.2))
check("L12.q2 'the best of four, even with no skill, often scores this well'", p4 > .25 and "often scores this well" in get(L12, "quiz[2].explain.text"), f"P = {p4:.3f}")
check("homework-3 colleague: best of five unskilled reaches t of 1.2 to 1.5 often", 1.0 < m5 < 1.4 and p5 > .35 and "1.2$ to $1.5" in get("homework-3", "items[7].model"), f"E max {m5:.2f}, P(>=1.2) {p5:.2f}")

# ====================================================================================
# 5. Review, homework and problem sets: claims beyond the keys
# ====================================================================================
nsh = prelude("homework-1", "items[5].widget")
Xu, yu = nsh["make_updays"](3)
t = get("homework-1", "items[5].explain.text")
check("homework-1 h-honest explain", has(t, 100 * (1 - yu[300:].mean()), 0) and "always-down" in t)
t = get("homework-2", "items[3].explain.text")
oob30 = eval(get("homework-2", "items[3].widget.tests[1].expect"))[0]
full_oob = [RandomForestClassifier(n_estimators=100, oob_score=True, random_state=s).fit(Xb1, yb1).oob_score_ for s in range(5)]
full_bag_oob = BaggingClassifier(DecisionTreeClassifier(), n_estimators=100, oob_score=True, random_state=0).fit(Xb1, yb1).oob_score_
check("homework-2 hw-scratch-forest explain: OOB of thirty depth-2 trees", has(t, oob30, 4))
check("homework-2 hw-scratch-forest explain: '0.7725 on book 1, close to a full forest'", not ("close to a full forest" in t) or min(min(full_oob), full_bag_oob) - oob30 < .02,
      f"a full forest of 100 deep trees on book 1 has OOB accuracy {min(full_oob):.4f} to {max(full_oob):.4f} over five seeds (bagged deep trees {full_bag_oob:.4f}); thirty depth-2 trees score {oob30}: "
      f"{100 * (np.mean(full_oob) - oob30):.1f} points lower, over two standard errors of a 400-loan accuracy")
# fix pass (round 2): 'a full forest of 100 deep trees reaches about 0.82 there'
check("homework-2 hw-scratch-forest fix pass: 'a full forest of 100 deep trees reaches about 0.82'", "reaches about 0.82 there" in t and abs(full_oob[0] - .82) < .005 and abs(np.mean(full_oob) - .82) < .015, str(full_oob))
t = get("homework-2", "items[8].widget.model")
v = lambda s2, r, B: r * s2 + (1 - r) * s2 / B
check("homework-2 hw-floor-derive numbers", all(has(t, x, nd) for x, nd in ((v(40, .2, 100), 2), (v(40, .2, 1000), 3), (v(50, .08, 1000), 3), (v(50, .08, 3), 2), (v(40, .2, 3), 2), (v(50, .08, 4), 1), (v(40, .2, 1000) - v(50, .08, 1000), 3)))
      and v(50, .08, 4) < v(40, .2, 4) and v(50, .08, 3) > v(40, .2, 3))
t = get("review-2", "items[7].explain.text")
check("review-2 implied rho", has(t, 4 * math.sqrt(.516), 2))
t = get("problems-1", "items[1].parts[1].explain.text")
cost = np.array([5, 7, 6, 13, 9, 20.]); term = np.array([1, 2, 4, 6, 9, 15.])
drops = []
for a_, b_ in zip(term, term[1:]):
    m = term <= (a_ + b_) / 2
    drops.append(((cost - cost.mean()) ** 2).sum() - ((cost[m] - cost[m].mean()) ** 2).sum() - ((cost[~m] - cost[~m].mean()) ** 2).sum())
check("problems-1 repo drops", all(f"{d:g}" in t for d in drops) and int(np.argmax(drops)) == 4, str(drops))
# problems-1 opening gaps: each pure leaf is one run of a label (every best split falls at a label change)
gaps = np.array([-1.4, -.9, -.6, -.2, .5, 2.4, .3, .9, 1.2, 1.7]); lab = np.array([0] * 6 + [1] * 4)
check("problems-1 opening gaps: unlimited tree has one leaf per run", DecisionTreeClassifier(random_state=0).fit(gaps.reshape(-1, 1), lab).get_n_leaves() == get("problems-1", "items[3].parts[4].widget.answer")
      and close(DecisionTreeClassifier(max_depth=1, random_state=0).fit(gaps.reshape(-1, 1), lab).tree_.threshold[0], .05, 1e-6))
# problems-2 stumps
xi = np.array([-.6, -.4, -.3, .2, .6, .8]); yi_ = np.array([-4, -1, -2, 1, 4, 4.])
A_, B_ = [0, 0, 1, 3, 4, 4], [1, 2, 2, 3, 5, 5]
sa = DecisionTreeRegressor(max_depth=1).fit(xi[A_].reshape(-1, 1), yi_[A_]); sb_ = DecisionTreeRegressor(max_depth=1).fit(xi[B_].reshape(-1, 1), yi_[B_])
oob_a = [i for i in range(6) if i not in A_]; oob_b = [i for i in range(6) if i not in B_]
se_ = [(sa.predict([[xi[i]]])[0] - yi_[i]) ** 2 for i in oob_a] + [(sb_.predict([[xi[i]]])[0] - yi_[i]) ** 2 for i in oob_b]
check("problems-2 imbalance stumps", get("problems-2", "items[3].parts[0].widget.answers") == oob_a and close(sa.predict([[.8]])[0], get("problems-2", "items[3].parts[1].widget.answer"), 1e-9)
      and close(sb_.predict([[-.6]])[0], get("problems-2", "items[3].parts[2].widget.answer"), 1e-9) and close(np.mean(se_), get("problems-2", "items[3].parts[3].widget.answer"), 1e-9)
      and close((sa.predict([[.3]])[0] + sb_.predict([[.3]])[0]) / 2, get("problems-2", "items[3].parts[4].widget.answer"), 1e-9))
# problems-3: GradientBoostingClassifier's first tree uses the Newton leaf step sum(y - p) / sum(p (1 - p))
Xcb = np.array([[0.]] * 3 + [[1.]] * 5); ycb = np.array([1, 1, 0, 0, 0, 0, 0, 0])
gb = GradientBoostingClassifier(n_estimators=1, learning_rate=.1, max_depth=1, random_state=0).fit(Xcb, ycb)
check("problems-3 callable bonds: scikit-learn's leaf value and probability", close(gb.estimators_[0, 0].tree_.value[gb.estimators_[0, 0].apply(np.array([[0.]], dtype=np.float32))[0]].ravel()[0], get("problems-3", "items[1].parts[2].widget.answer"), 5e-5)
      and close(gb.predict_proba([[0.]])[0, 1], get("problems-3", "items[1].parts[4].widget.answer"), 5e-5))
check("problems-3 futures split", int(list(TimeSeriesSplit(n_splits=4, test_size=60, gap=2).split(np.zeros(700)))[0][0][-1]) == get("problems-3", "items[2].parts[0].widget.answer"))

# ====================================================================================
# 6. Code widgets: wrong programs (mutants) through the same test harness as the page
#    (per-test exception = that test fails; the key shown is test-N of the first failure)
# ====================================================================================
def _flat(v):
    return v.tolist() if hasattr(v, "tolist") and not isinstance(v, (int, float, complex, str)) else v


def _same(x, y):
    x, y = _flat(x), _flat(y)
    if isinstance(x, dict) or isinstance(y, dict):
        return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(_same(x[k], y[k]) for k in x)
    if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(_same(p, q) for p, q in zip(x, y))
    return bool(x == y)


def _close(x, y):
    x, y = _flat(x), _flat(y)
    if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(_close(p, q) for p, q in zip(x, y))
    if isinstance(x, (str, bytes)) and not isinstance(y, (str, bytes)):
        return False
    try:
        return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-12)
    except Exception:
        return x == y


def first_fail(name, path, source):
    """1-based index of the first failing hidden test, or None if all pass."""
    w = get(name, path)
    ns = {}
    exec(w.get("prelude", ""), ns)
    exec(source, ns)
    for i, c in enumerate(w["tests"], 1):
        try:
            if c.get("setup"):
                exec(c["setup"], ns)
            a = eval(c["call"], ns)
            ok = (_close if c.get("compare") == "isclose" else _same)(a, eval(c["expect"], ns))
        except Exception:
            ok = False
        if not ok:
            return i
    return None


def mutant(name, path, old, new, count=1):
    src = get(name, path + ".solution")
    assert src.count(old) >= 1, f"mutant pattern not in solution: {name} {path} {old!r}"
    return src.replace(old, new, count)


CODE = []  # every Python code widget: solution passes, starter fails


def walk(name, o, p):
    if isinstance(o, dict):
        if o.get("kind") == "code" and "tests" in o:
            CODE.append((name, p))
        for k, v_ in o.items():
            walk(name, v_, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        for i, v_ in enumerate(o):
            walk(name, v_, f"{p}[{i}]")


FILES = [L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, "review-1", "review-2", "review-3", "homework-1", "homework-2", "homework-3", "problems-1", "problems-2", "problems-3"]
for nm in FILES:
    walk(nm, doc(nm), "")
for nm, p in CODE:
    check(f"code {nm} {p}: solution passes the hidden tests", first_fail(nm, p, get(nm, p + ".solution")) is None)
    try:
        sf = first_fail(nm, p, get(nm, p + ".starter"))
    except Exception:
        sf = 1
    check(f"code {nm} {p}: starter fails", sf is not None)
    for k, mu in enumerate(get(nm, p).get("mutants", [])):
        check(f"code {nm} {p}: recorded mutant {k} first fails test {mu['test']}", first_fail(nm, p, mu["source"]) == mu["test"], mu.get("symptom", ""))

# (file, widget path, pattern, replacement, expected first failing test or 'any' or None=must fail somewhere, byKey line it should reach or None)
MUT = [
    (L1, "screens[7].widget", "row[feature] <= threshold", "row[feature] < threshold", 4, "test-4"),
    (L1, "screens[7].widget", "left[label] += 1", "left[1 - label] += 1", "any", None),
    (L1, "screens[8].widget", "if m < best[1]", "if m <= best[1]", 4, "test-4"),
    (L1, "screens[8].widget", "left = [lab for v, lab in zip(x, y) if v <= t]", "left = [lab for v, lab in zip(sorted(x), y) if v <= t]", "any", None),
    (L2, "screens[8].widget", " if c > 0", "", 9, "test-9"),
    (L2, "screens[8].widget", "(c / n) ** 2", "(c / n)", "any", None),
    (L2, "screens[9].widget", "+ len(y_right) * impurity(y_right, criterion)) / n", "+ len(y_left) * impurity(y_right, criterion)) / n", 4, "test-4"),
    (L2, "screens[10].widget", "if g > best[2]", "if g >= best[2]", 3, "test-3"),
    (L2, "screens[10].widget", "best = (None, None, 0.0)", "best = (None, None, -1.0)", 5, "test-5"),
    (L3, "screens[4].widget", "model.score(X_test, y_test)", "model.score(X_train, y_train)", "any", None),
    (L3, "screens[6].widget", "cross_val_score(model, X, y, cv=folds).mean()", "model.fit(X, y).score(X, y)", "any", None),
    (L3, "screens[8].widget", "ccp_alpha=alpha, ", "", "any", None),
    (L4, "screens[7].widget", "mean_right = sum(right) / len(right)", "mean_right = sum(right) / len(left)", 2, "test-2"),
    # round 3 fix pass: a right leaf built with >= counts a row at the threshold on both sides (test 4, added then)
    (L4, "screens[7].widget", "right = [y for x, y in pairs if x > threshold]", "right = [y for x, y in pairs if x >= threshold]", 4, "test-4"),
    (L4, "screens[8].widget", " - sse(list(y_right))", "", "any", None),
    (L4, "screens[9].widget", "LinearRegression().fit(X_train, y_train)", "LinearRegression().fit(X_test, y_test)", "any", None),
    (L5, "screens[6].widget", "np.mean(probs, axis=0)", "(np.mean([m.predict_proba(X)[:, 1] > 0.5 for m in models], axis=0))", "any", None),
    (L5, "screens[10].widget", "random_state=0).fit(X_train, y_train)", "random_state=0).fit(X_test, y_test)", "any", None),
    (L6, "screens[7].widget", "max_features=m,", "", "any", None),
    (L6, "screens[9].widget", "tree.predict(x)[0]", "tree.predict_proba(x)[0, 0]", "any", None),
    (L7, "screens[5].widget", "total[out] += tree.predict_proba(X[out])[:, 1]\n            count[out] += 1", "total += tree.predict_proba(X)[:, 1]\n            count += 1", "any", None),
    (L7, "screens[5].widget", "seen = count > 0", "seen = count >= 0; count = np.maximum(count, 1)", "any", None),
    (L7, "screens[7].widget", ", X, y, cv=5).mean()", ", X, y, cv=5).max()", "any", None),
    (L8, "screens[3].widget", "rng.permutation(X_test[:, feature])", "X_test[:, feature]", "any", None),
    (L8, "screens[9].widget", "np.abs(ranks(imp_a) - ranks(imp_b))", "(ranks(imp_a) - ranks(imp_b))", "any", None),
    (L9, "screens[3].widget", ".fit(X, y - pred)", ".fit(X, y)", "any", None),
    (L9, "screens[5].widget", "total = total + tree.predict(X)", "total = tree.predict(X)", "any", None),
    (L10, "screens[2].widget", "model.staged_predict(X_val)", "model.staged_predict(X_train)", "any", None),
    (L10, "screens[3].widget", "if losses[i] < losses[best]", "if losses[i] <= losses[best]", 3, None),
    (L10, "screens[6].widget", "max_depth=depth", "max_depth=1", "any", None),
    (L11, "screens[4].widget", "-model.validation_score_[-1]", "-max(model.validation_score_)", "any", None),
    (L11, "screens[7].widget", "X_val, y_val = X[n_train:n_train + n_val], y[n_train:n_train + n_val]", "X_val, y_val = X[n_train:], y[n_train:]", "any", None),
    (L11, "screens[7].widget", "X_val, y_val = X[n_train:n_train + n_val], y[n_train:n_train + n_val]", "X_val, y_val = X[:n_train], y[:n_train]", "any", None),
    (L11, "screens[8].widget", "[1, 0, 0, 0, 0]", "[-1, 0, 0, 0, 0]", "any", None),
    (L12, "screens[1].widget", "r[t - vol_window + 1:t + 1].std()", "r[t - vol_window + 2:t + 2].std()", "any", None),
    (L12, "screens[1].widget", "int(r[t + 1] > 0)", "int(r[t] > 0)", "any", None),
    (L12, "screens[4].widget", "TimeSeriesSplit(n_splits=n_splits, test_size=50, gap=1)", "__import__('sklearn.model_selection').model_selection.KFold(n_splits, shuffle=True, random_state=0)", "any", None),
    (L12, "screens[4].widget", "Xtr, ytr = X[train], y[train]", "Xtr, ytr = X, y", "any", None),
    (L12, "screens[5].widget", "base_rate * (1 - base_rate)", "hit_rate * (1 - hit_rate)", "any", None),
    (L12, "screens[8].widget", "np.abs(pos - prev)", "(pos != prev)", "any", None),
    (L12, "screens[8].widget", "p > threshold, 1.0", "p >= threshold, 1.0", "any", None),
    ("homework-1", "items[4].widget", "if depth == 0 or len(set(y)) == 1:", "if depth == 0:", None, None),
    ("homework-1", "items[5].widget", "cross_val_score(model, X_train, y_train, cv=cv).mean()", "cross_val_score(model, X, y, cv=cv).mean()", "any", None),
    ("homework-2", "items[3].widget", "total[out] += tree.predict_proba(X[out])[:, 1]\n            count[out] += 1", "total += tree.predict_proba(X)[:, 1]\n            count += 1", "any", None),
    ("homework-2", "items[4].widget", "f.oob_score_ > best[0]:\n                best = (f.oob_score_, m, d, f)", "f.score(Xte, yte) > best[0]:\n                best = (f.score(Xte, yte), m, d, f)", "any", None),
    ("homework-3", "items[0].widget", "losses.append(float(np.mean((yv - fv) ** 2)))", "losses.append(float(np.mean((yt - ft) ** 2)))", "any", None),
    ("homework-3", "items[0].widget", "fit(Xt, yt - ft)", "fit(Xv, yv - fv) if False else DecisionTreeRegressor(max_depth=1, random_state=0).fit(Xt, yt)", "any", None),
    ("homework-3", "items[1].widget", "base = max(up, 1 - up)", "base = up", "any", None),
    ("homework-3", "items[1].widget", "TimeSeriesSplit(n_splits=5, test_size=50, gap=1)", "__import__('sklearn.model_selection').model_selection.KFold(5, shuffle=True, random_state=0)", "any", None),
]
PASSING = []
for nm, p, old, new, exp, line in MUT:
    ff = first_fail(nm, p, mutant(nm, p, old, new))
    tag = f"mutant {nm} {p} [{old[:34]!r} -> {new[:34]!r}]"
    if exp is None:  # informational: recorded below
        if ff is None:
            PASSING.append(tag)
        continue
    if exp == "any":
        check(tag + " fails a hidden test", ff is not None, "a wrong program passes every hidden test")
    else:
        check(tag + f" first fails test {exp}", ff == exp, f"first fails {ff}")
    if line:
        by = get(nm, p.replace(".widget", ".feedback.byKey"))
        check(tag + f" reaches its byKey line {line}", line in by and ff is not None and f"test-{ff}" == line, f"first failing test {ff}; byKey has {sorted(by)}")
# every byKey test-N line of a code widget is reached by some mutant above or a recorded one
for nm, p in CODE:
    try:
        by = get(nm, p.replace(".widget", ".feedback.byKey"))
    except (KeyError, TypeError):
        continue
    reached = {f"test-{first_fail(nm, p, mutant(nm, p, old, new))}" for a_, b_, old, new, e_, l_ in MUT if (a_, b_) == (nm, p)}
    reached |= {f"test-{mu['test']}" for mu in get(nm, p).get("mutants", [])}
    for k in by:
        if k.startswith("test-"):
            if (nm, p, k) == ("homework-1", "items[4].widget", "test-7"):
                continue  # checked on its own just below
            check(f"byKey {nm} {p} {k} is reached by a wrong program", k in reached, f"reached {sorted(reached)}")
# homework-1 builder, byKey test-7 names 'a pure node must be a leaf at once': which program first fails test 7?
hb = ("homework-1", "items[4].widget")
no_pure = first_fail(*hb, mutant(*hb, "if depth == 0 or len(set(y)) == 1:", "if depth == 0:"))
no_pure_ge = first_fail(*hb, mutant(*hb, "if depth == 0 or len(set(y)) == 1:", "if depth == 0:").replace("if g > best[2]", "if g >= best[2]"))
no_pure_none = first_fail(*hb, mutant(*hb, "if depth == 0 or len(set(y)) == 1:", "if depth == 0:").replace("    if f is None:\n        return {\"leaf\": majority(y)}\n", ""))
t = get("homework-1", "items[4].feedback.byKey.test-7")
check("homework-1 h-builder byKey test-7 ('a pure node must be a leaf at once') is reached by a program without the pure-node stop",
      7 in (no_pure, no_pure_ge, no_pure_none),
      f"dropping the pure-node stop alone passes all tests ({no_pure}); with >= it first fails test {no_pure_ge}; without the no-gain stop it first fails test {no_pure_none}")
# fix pass (fix-pass read follow-ups): the test-7 line names the mistakes that first fail test 7, and two recorded mutants show them
rec7 = [mu for mu in get(*hb).get("mutants", []) if mu["test"] == 7]
check("homework-1 h-builder fix pass: byKey test-7 names a pure node plus a split that gains nothing, and a one-leaf tree in predict_one",
      "Stop at a pure node and never take a split that gains nothing" in t and "whole tree is one leaf" in t and no_pure is None
      and len(rec7) == 2 and all(first_fail(*hb, mu["source"]) == 7 for mu in rec7),
      f"no pure stop alone: {no_pure}; recorded test-7 mutants: {[first_fail(*hb, mu['source']) for mu in rec7]}")
ge = first_fail(*hb, mutant(*hb, "if g > best[2]", "if g >= best[2]"))
check("homework-1 h-builder: 'keep the first best split on a tie' (prose) and 'Check the strict > for ties' (generic feedback) are enforced by a hidden test",
      ge is not None, "a program that replaces on >= (keeps the last best split on a tie, and splits when nothing gains) passes all 7 hidden tests")
# homework-1 honest tree, byKey test-4 (fix pass): the test rows prefer depth 8 on make_updays(7)
Xu7, yu7 = nsh["make_updays"](7)
acc7 = {d: DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xu7[:300], yu7[:300]).score(Xu7[300:], yu7[300:]) for d in (1, 2, 3, 5, 8)}
check("homework-1 h-honest byKey test-4: test rows prefer depth 8, walk-forward CV picks 2", max(acc7, key=acc7.get) == 8 and eval(get("homework-1", "items[5].widget.tests[3].expect"))[0] == 2
      and "prefer depth 8" in get("homework-1", "items[5].feedback.byKey.test-4"))
# homework-1 honest tree: a program that cross-validates with shuffled folds instead of walking forward
hh = ("homework-1", "items[5].widget")
shuf = first_fail(*hh, mutant(*hh, "cv = TimeSeriesSplit(n_splits=folds)", "from sklearn.model_selection import KFold; cv = KFold(folds, shuffle=True, random_state=0)"))
strat = first_fail(*hh, mutant(*hh, "cv = TimeSeriesSplit(n_splits=folds)", "cv = folds"))
check("homework-1 h-honest: shuffled or unordered folds in place of TimeSeriesSplit fail a hidden test", shuf is not None and strat is not None,
      f"KFold(shuffle=True) first fails {shuf}; cv=folds (stratified, unordered) first fails {strat}: None means the wrong program passes")
# homework-3 full study and lesson 12: dropping the purge gap
for nm, p, pat in (("homework-3", "items[1].widget", "TimeSeriesSplit(n_splits=5, test_size=50, gap=1)"),):
    ff = first_fail(nm, p, mutant(nm, p, pat, pat.replace(", gap=1", "")))
    if ff is None:
        PASSING.append(f"mutant {nm} {p} [no gap]")
for tag in PASSING:
    print("NOTE passes every hidden test:", tag)

print(f"{N} checks, {len(FAILS)} failing, {time.time() - T0:.0f} s")
sys.exit(1 if FAILS else 0)
