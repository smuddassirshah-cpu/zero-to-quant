#!/usr/bin/env python3
"""Concept audit, ensembles levels 1 to 3, round 1 (audit14). Blind recomputation and simulation.

Run with the venv Python (NumPy 2.0.2, scikit-learn 1.6.1):
    python docs/reports/ensembles-L1-3-concepts.py [--fast]
Exit 0 only when every check passes. A check that fails because the content is
wrong stays failing: each FAIL line below is a finding in
docs/reviews/audit-ensembles-1-3.md. --fast halves the Monte Carlo sizes.
Sections: A keys and slips, B code widgets run natively, C wrong programs,
D level 1 simulations, E level 2, F level 3.
"""
import json, math, os, sys, time, warnings
import numpy as np
warnings.filterwarnings("ignore")
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import (BaggingClassifier, RandomForestClassifier, GradientBoostingRegressor,
                              GradientBoostingClassifier, HistGradientBoostingClassifier)
from sklearn.model_selection import cross_val_score, TimeSeriesSplit, KFold
from sklearn.inspection import permutation_importance
from sklearn.metrics import log_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FAST = "--fast" in sys.argv
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "app", "content", "courses", "ensembles")
T0 = time.time()
RES = []


def L(name):
    return json.load(open(os.path.join(ROOT, name + ".json"), encoding="utf-8"))


def chk(cid, ok, detail=""):
    RES.append((cid, bool(ok)))
    print(("PASS  " if ok else "FAIL  ") + cid + ("  " + str(detail) if detail else ""))


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def W(doc, loc):
    """loc: 's3', 'q1', 'i4', 'i2p3' -> the widget."""
    if loc[0] == "s":
        return doc["screens"][int(loc[1:])]["widget"]
    if loc[0] == "q":
        return doc["quiz"][int(loc[1:])]["widget"]
    if "p" in loc:
        i, p = loc[1:].split("p")
        return doc["items"][int(i)]["parts"][int(p)]["widget"]
    return doc["items"][int(loc[1:])]["widget"]


DOCS = {}
COVER = set(); NSLIP = [0]


def D(name):
    if name not in DOCS:
        DOCS[name] = L(name)
    return DOCS[name]


def key(fname, loc, value, slips=None, pct=False):
    """The key equals `value` inside the widget's own band; each slip id equals its value inside its band."""
    w = W(D(fname), loc)
    COVER.add((fname, loc)); NSLIP[0] += len(slips or {})
    tol = (w.get("tol") or {}).get("abs", 0) or 0
    ans = w["answer"]
    ok = abs(ans - value) <= tol + 1e-9
    msg = "" if ok else f"key {ans} vs recomputed {value} (tol {tol})"
    for sid, sval in (slips or {}).items():
        e = [x for x in w.get("wrong", []) if x["id"] == sid]
        if not e:
            ok = False; msg += f" no slip {sid};"; continue
        st = (e[0].get("tol") or {}).get("abs", 0) or 0
        if abs(e[0]["value"] - sval) > st + 1e-9:
            ok = False; msg += f" slip {sid}: {e[0]['value']} vs {sval} (tol {st});"
    chk(f"key.{fname}.{loc}", ok, msg)


def gini(*c):
    n = sum(c); return 1 - sum((x / n) ** 2 for x in c)


def ent(*c):
    n = sum(c); return -sum(x / n * math.log2(x / n) for x in c if x)


def wavg(parts, f):
    n = sum(sum(p) for p in parts); return sum(sum(p) * f(*p) for p in parts) / n


def sse(v):
    v = np.asarray(v, float); return float(((v - v.mean()) ** 2).sum()) if len(v) else 0.0


# ---------------------------------------------------------------- A. keys and slips
X12 = [[1.2, 5.0], [3.8, 2.2], [2.4, 2.5], [4.1, 4.5], [2.2, 1.2], [1.6, 4.0],
       [5.0, 3.5], [2.8, 1.8], [3.2, 1.5], [2.0, 3.0], [4.4, 2.9], [2.6, 2.0]]
y12 = [0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0]
lev = np.array([r[0] for r in X12]); cov = np.array([r[1] for r in X12]); yy = np.array(y12)


def mistakes(mask):
    return sum(min(yy[m].sum(), (1 - yy[m]).sum()) for m in (mask, ~mask))


wrong = [i for i in range(12) if (lev[i] > 3) != bool(yy[i])]
chk("l1.rule", wrong == [3, 4] and D("l1-yes-no-questions")["screens"][0]["widget"]["answer"] == ["r3", "r4"])
chk("l1.splits", [mistakes(lev > 3), mistakes(cov < 2.7), mistakes(lev > 4.25), mistakes(cov < 1.65)] == [2, 5, 3, 3])
chk("l1.leaf", [i for i in range(12) if lev[i] <= 3 and cov[i] <= 1.5] == [4])
t12 = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X12, y12)
tr_ = t12.tree_
chk("l1.sklearn_tree", (tr_.feature[0], round(tr_.threshold[0], 2)) == (0, 3.0) and sorted(round(float(x), 2) for x in tr_.threshold if x > 0) == [1.5, 3.0, 4.0]
    and t12.score(X12, y12) == 1.0 and t12.predict([[2.0, 1.0], [3.5, 3.0], [4.5, 5.0], [1.0, 6.0], [3.3, 4.4]]).tolist() == [1, 1, 0, 0, 0])
X3 = np.array([[a, a, b] for a, b in X12])
roots = [int(DecisionTreeClassifier(max_depth=1, random_state=s).fit(X3, y12).tree_.feature[0]) for s in range(20)]
chk("l1.copies", roots[0] == 1 and set(roots) == {0, 1}, f"root column by seed 0..19: {roots}")
chk("l1.copies_other_seeds [fix pass: 'some other seeds pick lev']", 0 in roots[1:] and 1 in roots[1:] and "some other seeds pick `lev`" in D("l1-yes-no-questions")["quiz"][0]["explain"]["text"],
    f"root column by seed: {roots}")
Xs = np.array(X12) * [100, 1]
ts = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xs, y12)
chk("l1.scale", round(float(ts.tree_.threshold[0]), 2) == 300.0 and (ts.apply(Xs) == t12.apply(X12)).all())

F2 = "l2-good-split"
key(F2, "s0", 10, {"twenty": 20, "zero": 0})
key(F2, "s1", gini(15, 5), {"nosq": 1 - .75 - .25, "err": 0.25, "sumsq": .75 ** 2 + .25 ** 2})
chk("l2.s1_two_loans [fix pass: two loans drawn with replacement differ with chance G]", close(2 * .75 * .25, 0.375) and round(2 * 15 * 5 / (20 * 19), 4) == .3947
    and "drawn from the node at random, with replacement," in D(F2)["screens"][1]["explain"]["text"])
key(F2, "s2", ent(1, 4), {"gini": gini(1, 4), "half": 1.0})
A_, B_, C_ = [(15, 5), (5, 15)], [(10, 20), (10, 0)], [(1, 0), (19, 20)]
t3 = D(F2)["screens"][3]["widget"]["rows"]
chk("l2.s3", close(t3[3][2]["answer"], wavg(A_, gini), .003) and close(t3[4][2]["answer"], gini(10, 20), .003) and close(t3[6][2]["answer"], wavg(B_, gini), .003)
    and close(0.5 - wavg(A_, gini), 0.125) and close(0.5 - wavg(B_, gini), 1 / 6))
chk("l2.s4", round(gini(19, 20), 4) == 0.4997 and round(wavg(C_, gini), 3) == 0.487 and round(0.5 - wavg(C_, gini), 3) == 0.013)
key(F2, "s5", gini(30, 10) - wavg([(18, 0), (12, 10)], gini), {"zero": 0, "unw": gini(30, 10) - gini(12, 10) / 2})
key(F2, "s6", gini(10, 6, 4), {"sumsq": .25 + .09 + .04, "two": 0.5})
chk("l2.s6_max", close(1 - 1 / 3, gini(1, 1, 1)) and round(math.log2(3), 3) == 1.585)
key(F2, "s7", 1 - ent(15, 5), {"sum": 2 - 2 * 0.811, "child": 0.811})
chk("l2.s7_B", round(1 - wavg(B_, ent), 3) == 0.311)
key(F2, "s11", gini(80, 120) - wavg([(15, 105), (65, 15)], gini), {"child": wavg([(15, 105), (65, 15)], gini), "unw": 0.48 - (gini(15, 105) + gini(65, 15)) / 2})
key(F2, "q0", wavg([(8, 2), (1, 9)], gini), {"parent": gini(9, 11), "gain": gini(9, 11) - 0.25})
key(F2, "q3", 2 / 3, {"half": .5, "third": 1 / 3})

F3 = "l3-memorising"
key(F3, "s2", 300 / 20, {"twenty": 20, "split": 280})
key(F3, "s3", 1, {"stump": 2})
key(F3, "s7", 0.028 / 2, {"nodiv": 0.028, "three": 0.028 / 3})
chk("l3.s7_weakest_link", (0.040 - 0.012) / 2 < (0.016 - 0) / 1)
key(F3, "s10", 300 / 2 ** 14, {"lin": 300 / 14, "half": 150})

F4 = "l4-predicting-numbers"
xs = np.array([10, 13, 16, 19, 22, 26, 30, 34.]); ys = np.array([11, 13, 12, 16, 24, 27, 22, 23.])
chk("l4.s0", ys[:4].mean() == 13 and sse(ys[:4]) == 14 and np.median(ys[:4]) == 12.5 and ys[4:].mean() == 24)
rows = D(F4)["screens"][1]["canvas"]["params"]["rows"]
calc = [round(sse(ys[xs <= float(r[0].rstrip("%"))]) + sse(ys[xs > float(r[0].rstrip("%"))]), 1) for r in rows]
chk("l4.s1", sse(ys) == 270 and calc == [float(r[1]) for r in rows] and round(float(DecisionTreeRegressor(max_depth=1).fit(xs.reshape(-1, 1), ys).tree_.threshold[0]), 2) == 20.5)
line = D(F4)["screens"][1]["feedback"]["byKey"]["r4"]
chk("l4.s1_r4 [content: a split at 24% puts the day at 22% with the high days]", "with the high days" not in line,
    f"x = 22 <= 24 goes LEFT with 10, 13, 16, 19 (left targets {ys[xs <= 24].tolist()}, right {ys[xs > 24].tolist()})")
key(F4, "s2", 2 ** 3, {"three": 3, "six": 6})
key(F4, "s10", 0.3121, {"max": 0.327, "eighty": 0.8})
key(F4, "q1", 0.21, {"median": 0.205, "mid": 0.215})
chk("l4.s8_hand", sse([1, 2, 3, 4]) - sse([1, 2]) - sse([3, 4]) == 4 and sse([10, 0]) == 50 and sse([3, 1, 2]) - sse([1, 2]) == 1.5)

F5 = "l5-bagging"
draws = [7, 9, 2, 2, 7, 8, 5, 1, 8, 5]
chk("l5.s3", sorted(set(range(10)) - set(draws)) == [0, 3, 4, 6] and sorted(v for v in set(draws) if draws.count(v) == 2) == [2, 5, 7, 8]
    and np.random.default_rng(10).integers(0, 10, size=10).tolist() == draws)
chk("l5.s4", round(0.9 ** 10, 3) == 0.349 and round((1 - 1 / 400) ** 400, 3) == 0.367 and round(400 * (1 - (1 - 1 / 400) ** 400)) == 253)
chk("l5.s6", np.round(np.mean([[.2, 1, 0], [.4, 0, 0], [.9, 1, 1]], 0), 4).tolist() == [0.5, 0.6667, 0.3333])
key(F5, "s9", 0.30 / 3, {"overB": 0.30 / 9, "var": 0.09 / 9, "same": 0.3})
rho = (2.9 ** 2 / 16 - 1 / 50) / (1 - 1 / 50)
chk("l5.s11", round(4 / math.sqrt(50), 2) == 0.57 and 0.5 < rho < 0.53)
key(F5, "q1", 1000 * (1 - 0.999 ** 1000), {"all": 1000, "miss": 1000 * 0.999 ** 1000, "half": 500})
chk("l5.q2", close((0.95 + 4 * 0.45) / 5, 0.55))

F6 = "l6-random-forest"
av = lambda s2, r, B: r * s2 + (1 - r) * s2 / B
key(F6, "s1", 0.5, {"zero": 0, "b100": av(1, .5, 100), "one": 1})
key(F6, "s3", 0.04 * 0.175, {"bag": 0.11 * 0.146, "sig": 0.175, "rho": 0.04})
chk("l6.s4", close(av(.146, .11, 100), 0.0173594) and close(av(.175, .04, 100), 0.00868) and close(av(.04, .3, 50), 0.01256) and round(av(.175, .04, 100) / av(.146, .11, 100), 2) == 0.5)
B = 7.0; lhs = (B * 1.0 + B * (B - 1) * 0.3) / B ** 2
chk("l6.s2", close(lhs, av(1.0, 0.3, 7)))
key(F6, "s5", 1 - math.comb(7, 2) / math.comb(8, 2), {"one": 1 / 8, "pair": 1 / 28, "miss": .75})
key(F6, "s10", 5 / 30, {"sqrt": math.sqrt(30) / 30, "one": 1 / 30, "miss": 25 / 30})
key(F6, "q3", av(.04, .3, 50), {"ind": .04 / 50, "floor": .012})

F7 = "l7-out-of-bag"
tab = np.array([[2, 0, 1, 0], [0, 1, 1, 2], [1, 2, 0, 1], [1, 0, 2, 1], [0, 1, 2, 0], [2, 2, 0, 2]])
zeros = sorted(f"r{i}c{j+1}" for i in range(6) for j in range(4) if tab[i, j] == 0)
ones = sorted(f"r{i}c{j+1}" for i in range(6) for j in range(4) if tab[i, j] == 1)
w0 = D(F7)["screens"][0]["widget"]
chk("l7.s0", (tab.sum(0) == 6).all() and zeros == sorted(w0["answer"]) and ones == sorted(w0["wrong"][0]["set"]))
votes = {0: [1, 1], 1: [0], 2: [0], 3: [0], 4: [1, 1], 5: [1]}; act = [1, 0, 1, 0, 0, 1]
pred = [int(np.mean(votes[i]) > .5) for i in range(6)]
r1 = D(F7)["screens"][1]["widget"]["rows"]
chk("l7.s1", pred == [r1[i][3]["answer"] for i in range(6)] and close(np.mean(np.array(pred) != act), r1[6][3]["answer"], .004))
key(F7, "s3", 0.632 ** 5, {"oob5": 0.368 ** 5, "lin": 0.632, "miss": 1 - 0.632 ** 5})
key(F7, "s6", 0.765 - 0.7425, {"m8": 0.005, "zero": 0})
key(F7, "q0", 200 * 0.368, {"in": 200 * 0.632, "half": 100})
key(F7, "q2", 500 * 0.632 ** 3, {"miss": 500 * 0.368 ** 3, "one": 316})

F8 = "l8-which-features"
key(F8, "s0", .12 / .18, {"raw": .12, "third": 1 / 3, "ratio": 3})
key(F8, "s2", .76 - .5992, {"ratio": (.76 - .5992) / .76, "shuf": .5992})
key(F8, "s7", 0.6641 - 0.1906, {"end": 0.6641, "full": 0.5983})

F9 = "l9-fixing-mistakes"
key(F9, "s8", 1 / (1 + math.exp(-0.30)), {"raw": 0.3})
e = [x for x in W(D(F9), "s8")["wrong"] if x["id"] == "add-p"][0]
chk("l9.s8_slip [fix pass: add-p line names 0.5 + 0.30]", close(e["value"], 0.5 + 0.10 + 0.35 - 0.15, e["tol"]["abs"]) and "$0.5 + 0.30 = 0.8$" in D(F9)["screens"][8]["feedback"]["byKey"]["add-p"],
    f"stored value {e['value']}")
key(F9, "q3", 4 * .04 + .64, {"sum": 0, "abs": 1.6})
chk("l9.s9", close(1.20 - 0.35, 0.85) and round((1.20 - 0.35) / 2, 2) in (0.42, 0.43))

F10 = "l10-small-steps"
c4 = [[12.75, 12.89], [12.75, 12.84], [12.75, 12.12], [12.76, 13.27], [12.77, 12.93]]
chk("l10.s4", round(np.mean([a for a, b in c4]), 2) == 12.76 and round(np.mean([b for a, b in c4]), 2) == 12.81 and round(13.27 - 12.12, 2) == 1.15)
key(F10, "s7", 21.75, {"same": 12.75, "best": 14.63})

F11 = "l11-gradient-boosting"
key(F11, "s0", -0.5, {"pos": 0.5, "loss": math.log(2)})
h = 1e-6; f = lambda F: math.log(1 + math.exp(-F))
chk("l11.s0", all(close((f(F + h) - f(F - h)) / (2 * h), 1 / (1 + math.exp(-F)) - 1, 1e-6) for F in (-2, 0, 1.3)))
r1 = D(F11)["screens"][1]["widget"]["rows"]
chk("l11.s1", [r1[i][3]["answer"] for i in range(5)] == [5 - 3, -1 - 2, round(1 - .8, 1), -0.3, 0.5])
key(F11, "s5", 254, {"bins": 255, "plain": 999999})

F12 = "l12-trees-on-returns"
key(F12, "s3", 730 - 1 - 1, {"nogap": 729, "test": 730})
sp = list(TimeSeriesSplit(n_splits=5, test_size=50, gap=1).split(np.zeros(980)))
chk("l12.s3", [(int(a[-1]), int(b[0]), int(b[-1])) for a, b in sp] == [(728, 730, 779), (778, 780, 829), (828, 830, 879), (878, 880, 929), (928, 930, 979)])
se250 = math.sqrt(.516 * .484 / 250)
r6 = D(F12)["screens"][6]["widget"]["rows"]
chk("l12.s6", all(close(r6[i][1]["answer"], hr - .516, .001) and close(r6[i][2]["answer"], (hr - .516) / se250, .02) for i, hr in enumerate([.476, .568, .532])) and round(se250, 4) == 0.0316)
se980 = math.sqrt(.513 * .487 / 980)
chk("l12.s9_t", abs((.567 - .513) / se980 - 3.39) < 0.03 and abs((.579 - .513) / se980 - 4.09) < 0.06)
fold = {"logit": [.50, .46, .50, .46, .46], "forest": [.58, .64, .64, .46, .52], "boost": [.54, .48, .66, .52, .46], "up": [.54, .48, .44, .48, .48]}
const = [max(u, 1 - u) for u in fold["up"]]
margin = [round(a - b, 2) for a, b in zip(fold["forest"], const)]
chk("l12.s10", [round(np.mean(fold[k]), 3) for k in ("logit", "forest", "boost")] == [.476, .568, .532] and margin[1:4] == [.12, .08, -.06] and round(math.sqrt(.25 / 50), 2) == .07)
chk("l12.s11_two_of_five [fix pass: 'Its edge comes mostly from two of five folds']", sorted(margin)[-2:] == [.08, .12] and sum(sorted(margin)[-2:]) > sum(margin) - sum(sorted(margin)[-2:])
    and "Its edge comes mostly from two of five folds." in D(F12)["screens"][11]["widget"]["options"][0]["text"], f"forest minus best constant by fold: {margin}")

# reviews, homework, problem sets
key("review-1", "i1", gini(6, 2), {"err": .25, "sumsq": .625})
chk("review-1.i2", close(wavg([(9, 3), (1, 7)], gini), .3125) and close(.5 - .3125, .1875) and wavg([(5, 5), (5, 5)], gini) == .5)
key("review-1", "i3", .17, {"median": .15})
key("review-1", "i4", 8, {"twentyfive": 25})
key("review-1", "i6", .31, {"seventy": .7})
key("review-1", "i7", sse([2, 4, 10, 12]) - sse([2, 4]) - sse([10, 12]), {"parent": 68, "child": 4})
key("review-1", "i8", .03 / 3, {"nodiv": .03, "four": .03 / 4})
key("homework-1", "i0", 1 - ent(6, 2), {"child": ent(6, 2), "gini": .5 - gini(6, 2)})
hy = [3, 5, 4, 12, 14, 13]
key("homework-1", "i2", max(sse(hy) - sse(hy[:k]) - sse(hy[k:]) for k in range(1, 6)), {"parent": sse(hy), "left": 4})
key("review-2", "i0", (49 / 50) ** 50, {"one": 1 / 50, "in": 1 - (49 / 50) ** 50})
key("review-2", "i1", av(.2, .25, 200), {"ind": .2 / 200, "floor": .05})
key("review-2", "i2", .4, {"acc": .6, "one": .2})
key("review-2", "i7", (8.41 - .32) / 15.68, {"ratio": 2.9 / 4, "sq": 8.41 / 16})
key("homework-2", "i0", 1000 * .632 ** 10, {"miss": 1000 * .368 ** 10, "one": 632})
key("homework-2", "i1", math.ceil(.89 / (.05 * .11)), {"floor": 161, "ratio": 8})
m8 = lambda s2, r, B: r * s2 + (1 - r) * s2 / B
chk("homework-2.i8", close(m8(40, .2, 100), 8.32) and close(m8(40, .2, 1000), 8.032) and close(m8(50, .08, 1000), 4.046) and m8(50, .08, 3) > m8(40, .2, 3) and m8(50, .08, 4) < m8(40, .2, 4)
    and round((8.32 - 8.032) / 8.32 * 100, 1) == 3.5)
key("review-3", "i0", 9 - 10, {"flip": 1, "all": 9 - 6.5})
key("review-3", "i4", .85, {"grad": -.85, "p": .15})
key("review-3", "i6", .03 / math.sqrt(.52 * .48 / 400), {"sd": .03 / .5, "fifty": .05 / math.sqrt(.25 / 400)})
key("review-3", "i7", 10000 + 4000 - 1000 - 2000, {"gross": 14000, "onecost": 12000})
key("homework-3", "i3", .08 / math.sqrt(.25 / 120), {"sd": .16})
key("homework-3", "i4", math.log(.25), {"p": .2, "odds": .25, "sign": -math.log(.25)})
P1 = "problems-1"
key(P1, "i0p0", 8 + 4, {"parent": 18, "majority": 14 + 34, "one-side": 8})
key(P1, "i0p1", gini(18, 42), {"error-rate": .3, "sum-squares": .58, "no-two": .21})
sp_ = [(14, 8), (4, 34)]
key(P1, "i0p2", wavg(sp_, gini), {"unweighted": (gini(14, 8) + gini(4, 34)) / 2, "yes-only": gini(14, 8), "gain": .42 - wavg(sp_, gini)})
key(P1, "i0p3", .42 - .289, {"child": .289, "carried": .42 - .326, "mistakes": 6 / 60})
key(P1, "i0p4", 1 + 2 + 4, {"no-leaf": 3, "carried": 12, "spoof-only": 6})
rc = np.array([5, 7, 6, 13, 9, 20.])
drops = [sse(rc) - sse(rc[:k]) - sse(rc[k:]) for k in range(1, 6)]
key(P1, "i1p0", sse(rc), {"unsquared": np.abs(rc - 10).sum(), "mean-error": sse(rc) / 6, "median": ((rc - 8) ** 2).sum()})
key(P1, "i1p1", max(drops), {"left-over": 40, "even": drops[2], "first": drops[0]})
chk("problems-1.i1_drops", [round(d, 2) for d in drops] == [30, 48, 96, 60.75, 120])
key(P1, "i1p2", 20, {"root": 10, "left": 8, "carried": 14})
key(P1, "i1p3", max(drops[1:4]), {"no-floor": 120, "left-over": 64, "next-door": 60.75})
key(P1, "i1p4", rc[3:].mean(), {"carried": 20, "left": 6, "root": 10})
key(P1, "i2p0", gini(18, 9), {"error-rate": 1 / 3, "sum-squares": 5 / 9, "no-two": 2 / 9})
key(P1, "i2p1", 27 / 400 * 4 / 9, {"unweighted": 4 / 9, "carried": 27 / 400 / 3, "carried-squares": 27 / 400 * 5 / 9})
Rin, Rlv = 20 / 400 * gini(18, 2), 5 / 400 * gini(3, 2)
key(P1, "i2p2", Rin - Rlv, {"no-subtract": Rin, "halved": (Rin - Rlv) / 2, "leaf-only": Rlv})
key(P1, "i2p3", .03 - Rin, {"three-leaves": (.03 - Rlv) / 2, "no-subtract": .03, "halved": (.03 - Rin) / 2})
key(P1, "i2p4", 10, {"carried": 9, "not-cut": 11, "three": 8})
gaps = sorted([(-1.4, 0), (-.9, 0), (-.6, 0), (-.2, 0), (.5, 0), (2.4, 0), (.3, 1), (.9, 1), (1.2, 1), (1.7, 1)])
gl = [l for _, l in gaps]
cnt = lambda a: (a.count(0), a.count(1))
g05, g07 = [cnt(gl[:4]), cnt(gl[4:])], [cnt(gl[:6]), cnt(gl[6:])]
key(P1, "i3p0", 9, {"per-day": 10, "boundaries": sum(a != b for a, b in zip(gl, gl[1:]))})
key(P1, "i3p1", gini(6, 4) - wavg(g05, gini), {"child": wavg(g05, gini), "unweighted": .48 - (gini(*g05[0]) + gini(*g05[1])) / 2, "other": gini(6, 4) - wavg(g07, gini)})
key(P1, "i3p2", gini(6, 4) - wavg(g07, gini), {"child": wavg(g07, gini), "unweighted": .48 - (gini(*g07[0]) + gini(*g07[1])) / 2, "carried": .213})
key(P1, "i3p3", ent(6, 4) - wavg(g05, ent), {"other": ent(6, 4) - wavg(g07, ent), "gini": .213, "child": wavg(g05, ent)})
full_tree = DecisionTreeClassifier(random_state=0).fit(np.array([[g] for g, _ in gaps]), gl)
key(P1, "i3p4", full_tree.get_n_leaves(), {"per-day": 10, "boundaries": 4, "depth": 8})
P2 = "problems-2"
q = .96 ** 25
key(P2, "i0p0", q, {"one-draw": 1 / 25, "limit": math.exp(-1), "drawn": 1 - q})
key(P2, "i0p1", 8 * .3604, {"in-bag": 8 * .6396, "limit": 8 * .368, "per-draw": 8 / 25})
key(P2, "i0p2", 25 * .6396 ** 8, {"one-bond": .6396 ** 8, "all-missed": 25 * .3604 ** 8, "one-tree": 25 * .6396})
key(P2, "i0p3", 6 / 25, {"skipped": 5 / 24, "counted-right": 5 / 25, "accuracy": 19 / 25})
key(P2, "i1p0", int(math.sqrt(10)) / 10, {"one": .1, "unrounded": math.sqrt(10) / 10, "miss": .7})
key(P2, "i1p1", av(.12, .15, 50), {"independent": .12 / 50, "floor": .018, "one-tree": .12})
key(P2, "i1p2", av(.15, .06, 50), {"floor": .009, "independent": .15 / 50, "swapped": av(.15, .15, 50)})
key(P2, "i1p3", min(B for B in range(1, 50) if av(.15, .06, B) < av(.12, .15, B)), {"round-down": 4, "one": 1, "ratio": round(.141 / .009)})
key(P2, "i2p0", np.mean([.6, .8, .7, .78]), {"sum": 2.88, "max": .8, "vote": 1.0})
p20, p5 = [.72, .84, .66, .14, .22, .12], [.28, .36, .20, .10, .14, .12]
key(P2, "i2p1", np.mean(p20), {"sum": sum(p20), "first": .72, "five": np.mean(p20[1:])})
key(P2, "i2p2", np.mean(p20) - np.mean(p5), {"start": np.mean(p5), "ratio": np.mean(p20) / np.mean(p5), "sum": np.mean(p20) + np.mean(p5)})
key(P2, "i2p3", np.mean(p20[:3]) - np.mean(p5[:3]), {"pd": .25, "double": .5, "added": .29})
chk("problems-2.i2_domestic", close(np.mean(p20[3:]) - np.mean(p5[3:]), .04))
ix = np.array([-.6, -.4, -.3, .2, .6, .8]); iy = np.array([-4, -1, -2, 1, 4, 4.])


def stump(rows):
    xr, yr = ix[rows], iy[rows]; u = np.unique(xr); best = None
    for a, b in zip(u, u[1:]):
        t = (a + b) / 2; s = sse(yr[xr <= t]) + sse(yr[xr > t])
        if best is None or s < best[0] - 1e-12:
            best = (s, t, yr[xr <= t].mean(), yr[xr > t].mean())
    return best


sA, sB = stump([0, 0, 1, 3, 4, 4]), stump([1, 2, 2, 3, 5, 5])
pa = lambda s, x: s[2] if x <= s[1] else s[3]
chk("problems-2.i3_stumps", np.allclose(sA, (12, -.1, -3, 3)) and np.allclose(sB, (6, .5, -1, 4)))
key(P2, "i3p1", pa(sA, .8), {"no-repeats": 2.5, "own-value": 4, "no-split": 0})
key(P2, "i3p2", pa(sB, -.6), {"no-repeats": -2 / 3, "own-value": -4, "wrong-split": -5 / 3, "sign": 1})
oobs = [(pa(sA, ix[2]) - iy[2]) ** 2, (pa(sA, ix[5]) - iy[5]) ** 2, (pa(sB, ix[0]) - iy[0]) ** 2, (pa(sB, ix[4]) - iy[4]) ** 2]
key(P2, "i3p3", np.mean(oobs), {"all-six": sum(oobs) / 6, "sum": sum(oobs), "unsquared": np.mean(np.sqrt(oobs))})
key(P2, "i3p4", (pa(sA, .3) + pa(sB, .3)) / 2, {"tree-a": 3, "tree-b": -1, "sum": 2})
P3 = "problems-3"
fy = np.array([4, 5, 9, 16, 21.]); res = fy - 11
key(P3, "i0p0", fy.mean(), {"median": 9, "zero": 0, "midrange": 12.5})
chk("problems-3.i0_split", int(np.argmin([sse(res[:k]) + sse(res[k:]) for k in range(1, 5)])) == 2 and sse(res[:3]) + sse(res[3:]) == 26.5)
key(P3, "i0p1", res[:3].mean(), {"times": 6, "sign": 5, "shrunk": -.5})
key(P3, "i0p2", 11 + .1 * -5, {"full-step": 6, "sign": 11.5, "from-zero": -.5})
F1_ = np.array([10.5, 10.5, 10.5, 11.75, 11.75])
key(P3, "i0p3", ((fy - F1_) ** 2).sum(), {"full-step": 26.5, "before": sse(fy), "mean": ((fy - F1_) ** 2).mean()})
key(P3, "i0p4", 10.5 + .1 * (fy - F1_)[:3].mean(), {"same-step": 10, "full-step": 6, "unchanged": 10.5})
F0 = math.log(.25 / .75); nw = (.75 + .75 - .25) / (3 * .1875); F1c = F0 + .1 * nw
sig = lambda F: 1 / (1 + math.exp(-F))
key(P3, "i1p0", F0, {"rate": .25, "sign": -F0, "odds": 1 / 3})
key(P3, "i1p1", .75, {"slope": -.75, "p": .25, "log-odds": 1 - F0})
key(P3, "i1p2", nw, {"mean-residual": 1.25 / 3, "sum": 1.25, "one-weight": 1.25 / .1875})
key(P3, "i1p3", F1c, {"full-step": F0 + nw, "carried": F0 + .1 * 1.25 / 3, "sign": F0 - .1 * nw, "abs": -F1c})
key(P3, "i1p4", sig(F1c), {"sign": sig(-F1c), "added-p": .25 + .2222, "carried": sig(F0 + nw)})
sp2 = list(TimeSeriesSplit(n_splits=4, test_size=60, gap=2).split(np.zeros(700)))
key(P3, "i2p0", int(sp2[0][0][-1]), {"no-gap": 459, "gap-one": 458, "test-row": int(sp2[0][1][0])})
hr, br = 138 / 240, 126 / 240
w21 = W(D(P3), "i2p1"); fifty = [x for x in w21["wrong"] if x["id"] == "fifty"][0]
key(P3, "i2p1", (hr - br) / math.sqrt(br * (1 - br) / 240), {"one-day": .05 / .5, "hit-se": (hr - br) / math.sqrt(hr * (1 - hr) / 240)})
routes = [(hr - .5) / math.sqrt(.25 / 240), (hr - .5) / math.sqrt(br * (1 - br) / 240)]
chk("problems-3.i2p1_fifty", all(abs(fifty["value"] - r) <= fifty["tol"]["abs"] + 1e-9 for r in routes), f"value {fifty['value']} tol {fifty['tol']['abs']} routes {[round(r, 4) for r in routes]}")
key(P3, "i2p2", (hr - (1 - hr)) * 16000, {"edge-only": .05 * 16000, "half": .075 * 16000, "hit-only": hr * 16000})
key(P3, "i2p3", 2400 - 2 * 1400 / 4, {"gross": 2400, "flip-one": 2400 - 350, "every-day": 2400 - 2800})
chk("problems-3.i2p4", close((br - (1 - br)) * 16000 - 700, 100))
cells = np.array([14, -10, 2, 2.])
key(P3, "i3p0", cells.mean(), {"zero": 0, "positive-only": 8, "no-sign": 7})
key(P3, "i3p1", ((14 - 2) + (2 - 2)) / 2, {"mean-not-residual": 8, "small-only": 12, "sign": -6})
key(P3, "i3p2", 8, {"truth": 14, "leaf-only": 6, "carried": 10})
r3 = cells - np.array([8, -4, 8, -4])
key(P3, "i3p3", (r3 ** 2).mean(), {"unsquared": 6, "sum": (r3 ** 2).sum(), "before": ((cells - 2) ** 2).mean()})
chk("problems-3.i3p4", r3[[0, 1]].mean() == 0 and r3[[2, 3]].mean() == 0 and r3[[0, 2]].mean() == 0 and r3[[1, 3]].mean() == 0)

# ---------------------------------------------------------------- B. every Python code widget, natively
def code_widgets(doc):
    out = []

    def go(v, p):
        if isinstance(v, list):
            for i, x in enumerate(v): go(x, f"{p}[{i}]")
        elif isinstance(v, dict):
            if v.get("kind") == "code" and "tests" in v: out.append((p, v))
            for k, x in v.items(): go(x, f"{p}.{k}" if p else k)
    go(doc, ""); return out


def run_tests(w, source):
    """Index (1-based) of the first failing hidden test under native CPython, or 0."""
    for n, t in enumerate(w["tests"], 1):
        env = {}
        try:
            exec(w.get("prelude", ""), env); exec(source, env)
            if t.get("setup"): exec(t["setup"], env)
            got = eval(t["call"], env); exp = eval(t["expect"], env)
            if t.get("compare") == "isclose":
                g, e2 = np.asarray(got, dtype=object).ravel().tolist(), np.asarray(exp, dtype=object).ravel().tolist()
                ok = len(g) == len(e2) and all((a is None and b is None) or math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-9) for a, b in zip(g, e2))
            else:
                ok = got == exp if not isinstance(got, np.ndarray) else got.tolist() == exp
        except Exception:
            ok = False
        if not ok: return n
    return 0


FILES = ["l%d-%s" % x for x in [(1, "yes-no-questions"), (2, "good-split"), (3, "memorising"), (4, "predicting-numbers"), (5, "bagging"), (6, "random-forest"),
                                 (7, "out-of-bag"), (8, "which-features"), (9, "fixing-mistakes"), (10, "small-steps"), (11, "gradient-boosting"), (12, "trees-on-returns")]] + \
        ["homework-1", "homework-2", "homework-3"]
nW = 0; bad = []
for fn in FILES:
    for p, w in code_widgets(D(fn)):
        nW += 1
        first = run_tests(w, w["solution"])
        if first: bad.append(f"{fn}#{p} test {first}")
chk(f"code.native_solutions ({nW} widgets, sklearn 1.6.1 outside Pyodide)", not bad, "; ".join(bad))

# ---------------------------------------------------------------- C. wrong programs and correct alternatives
def mutant(fn, loc, old, new):
    w = W(D(fn), loc); assert old in w["solution"], (fn, loc, old)
    return run_tests(w, w["solution"].replace(old, new))


F1 = "l1-yes-no-questions"
chk("mut.l1.s7.test-4 (strict <)", mutant(F1, "s7", "row[feature] <= threshold", "row[feature] < threshold") == 4)
chk("mut.l1.s8.test-4 (<= on ties)", mutant(F1, "s8", "if m < best[1]", "if m <= best[1]") == 4)
m6 = mutant(F1, "s8", "    y = list(y)\n", "    y = list(y)\n    x = sorted(x)\n")
bk1 = D(F1)["screens"][8]["feedback"]["byKey"]
chk("mut.l1.s8 [fix pass: the line for 'sorting one list alone' sits at the test that program first fails]", "sorting one list alone" in bk1.get(f"test-{m6}", "") and "test-6" not in bk1, f"first fails test {m6}")
chk("mut.l2.s8.test-9 (no zero filter)", mutant(F2, "s8", " for c in counts if c > 0", " for c in counts") == 9)
m4 = mutant(F2, "s9", "child = (len(y_left) * impurity(y_left, criterion)\n             + len(y_right) * impurity(y_right, criterion)) / n",
            "child = (impurity(y_left, criterion) + impurity(y_right, criterion)) / 2")
bk2 = D(F2)["screens"][9]["feedback"]["byKey"]
chk("mut.l2.s9 [fix pass: the line for 'sides averaged without weights' sits at the test that program first fails]", "without weights" in bk2.get(f"test-{m4}", "") and "without weights" not in bk2.get("test-4", ""), f"first fails test {m4}")
chk("mut.l2.s10.test-3 (>= on ties)", mutant(F2, "s10", "if g > best[2]", "if g >= best[2] and g > 0") == 3)
chk("mut.l2.s10.test-5 (best starts below 0)", mutant(F2, "s10", "best = (None, None, 0.0)\n    for f", "best = (None, None, -1.0)\n    for f") == 5)
chk("mut.l4.s7.test-2 (wrong denominator)", mutant(F4, "s7", "mean_right = sum(right) / len(right)", "mean_right = sum(right) / len(left)") == 2)
chk("alt.l5.s5 rng.choice(n, size=n) passes", mutant(F5, "s5", "rng.integers(0, n, size=n)", "rng.choice(n, size=n)") == 0)
chk("mut.l12.s1 look-ahead window fails", mutant(F12, "s1", "r[t - vol_window + 1:t + 1].std()", "r[t - vol_window + 2:t + 2].std()") == 1)
chk("mut.l12.s1 label of today fails", mutant(F12, "s1", "int(r[t + 1] > 0)", "int(r[t] > 0)") > 0)
chk("mut.l11.s7 stop on training loss fails", mutant(F11, "s7", "for proba in model.staged_predict_proba(X_val):\n        losses.append(log_loss(y_val, proba[:, 1], labels=[0, 1]))",
                                                     "for proba in model.staged_predict_proba(X[:n_train]):\n        losses.append(log_loss(y[:n_train], proba[:, 1], labels=[0, 1]))") > 0)
chk("mut.l3.s6 depth by training accuracy fails", mutant(F3, "s6", "score = cross_val_score(model, X, y, cv=folds).mean()", "score = model.fit(X, y).score(X, y)") > 0)
chk("mut.hw2.i4 m and depth by test accuracy fails", mutant("homework-2", "i4", "if best is None or f.oob_score_ > best[0]:\n                best = (f.oob_score_, m, d, f)",
                                                             "if best is None or f.score(Xte, yte) > best[0]:\n                best = (f.score(Xte, yte), m, d, f)") > 0)
chk("mut.hw1.i5 shuffled-free stratified K-fold fails", mutant("homework-1", "i5", "cv = TimeSeriesSplit(n_splits=folds)", "cv = folds") > 0)
mt = mutant("homework-1", "i5", "score = cross_val_score(model, X_train, y_train, cv=cv).mean()", "score = model.fit(X_train, y_train).score(X_test, y_test)")
chk("mut.hw1.i5 [depth chosen on the TEST rows must fail a hidden test]", mt > 0, f"a program that tunes depth on the test rows first fails test {mt}" if mt else "a program that tunes depth on the test rows passes every hidden test")
w5 = dict(W(D("homework-1"), "i5")); w5["tests"] = [{"setup": "X, y = make_updays(7)", "call": "honest_tree_accuracy(X, y, 300, [1, 2, 3, 5, 8], 5)", "expect": "(2, 0.53)", "compare": "isclose"}]
chk("fix.hw1.i5 proposed test: solution passes, test-tuned program fails",
    run_tests(w5, w5["solution"]) == 0 and run_tests(w5, w5["solution"].replace("score = cross_val_score(model, X_train, y_train, cv=cv).mean()", "score = model.fit(X_train, y_train).score(X_test, y_test)")) == 1)

# ---------------------------------------------------------------- D. level 1 simulations
def loans2(seed, n=400):
    rng = np.random.default_rng(seed)
    lv = np.round(rng.uniform(0.5, 6.0, n), 2); cv_ = np.round(rng.uniform(0.5, 8.0, n), 2)
    p = np.where(lv > 3.5, np.where(cv_ < 3.0, 0.8, 0.3), np.where(cv_ < 1.5, 0.5, 0.08))
    return np.column_stack([lv, cv_]), (rng.random(n) < p).astype(int)


def one_thr(seed, n=300):
    rng = np.random.default_rng(seed)
    lv = np.round(rng.uniform(0.5, 6.0, n), 2); cv_ = np.round(rng.uniform(0.5, 8.0, n), 2)
    return np.column_stack([lv, cv_]), (rng.random(n) < np.where(lv > 3.5, 0.85, 0.1)).astype(int)


DT = lambda **k: DecisionTreeClassifier(random_state=0, **k)
rng = np.random.default_rng(5); agree = 0; N = 2000
for _ in range(N):
    n = int(rng.integers(20, 200)); xx = rng.standard_normal((n, 3)); lab = (xx[:, 0] + rng.standard_normal(n) > 0).astype(int)
    if lab.min() == lab.max(): agree += 1; continue
    a = DecisionTreeClassifier(max_depth=1, random_state=0).fit(xx, lab).tree_; b = DecisionTreeClassifier(max_depth=1, criterion="entropy", random_state=0).fit(xx, lab).tree_
    agree += (a.feature[0] == b.feature[0] and abs(a.threshold[0] - b.threshold[0]) < 1e-9)
chk("l2.agree (Gini and entropy pick the same root split)", agree / N > 0.75, f"same split in {agree/N:.1%} of {N} random nodes")
X, y = loans2(3, 500); Xtr, ytr, Xte, yte = X[:300], y[:300], X[300:], y[300:]
s0 = D(F3)["screens"][0]["canvas"]["params"]["series"]
tr = [1 - DT(max_depth=d).fit(Xtr, ytr).score(Xtr, ytr) for d in range(1, 16)]; te = [1 - DT(max_depth=d).fit(Xtr, ytr).score(Xte, yte) for d in range(1, 16)]
full = DT().fit(Xtr, ytr)
chk("l3.depth_curve", np.allclose(tr, s0[0]["values"], atol=6e-5) and np.allclose(te, s0[1]["values"], atol=6e-5) and int(np.argmin(te)) == 1 and full.get_depth() <= 15 and round(1 - full.score(Xte, yte), 2) == 0.34)
f120 = [(DT(max_depth=d).fit(X[:120], y[:120]).get_n_leaves(), round(DT(max_depth=d).fit(X[:120], y[:120]).score(X[:120], y[:120]), 3)) for d in (1, 3, None)]
chk("l3.first120", f120 == [(2, .725), (8, .8), (32, 1.0)] and round(DT().fit(X[:120], y[:120]).score(Xte, yte), 2) == .71 and round(1 - yte.mean(), 2) == .71)
m20 = DT(min_samples_leaf=20).fit(Xtr, ytr)
chk("l3.minleaf", m20.get_n_leaves() == 10 and round(m20.score(Xte, yte), 2) == .77)
chk("l3.minleaf151", DT(min_samples_leaf=151).fit(Xtr, ytr).get_n_leaves() == 1)
cvs = [round(cross_val_score(DT(max_depth=d), Xtr, ytr, cv=5).mean(), 4) for d in (1, 2, 3, 4, 6, 8)]
Xo, yo = one_thr(2); cvo = [round(cross_val_score(DT(max_depth=d), Xo, yo, cv=5).mean(), 3) for d in (1, 2, 3, 6)]
chk("l3.cv", cvs == [.6933, .7567, .77, .7367, .7033, .71] and round(DT(max_depth=3).fit(Xtr, ytr).score(Xte, yte), 3) == .805 and cvo == [.893, .89, .87, .857])
path = DT().cost_complexity_pruning_path(Xtr, ytr); pr = DT(ccp_alpha=.01).fit(Xtr, ytr)
chk("l3.prune", len(path.ccp_alphas) == 35 and path.ccp_alphas[-4:].round(4).tolist() == [.0152, .0192, .0234, .0621] and [DT(ccp_alpha=a).fit(Xtr, ytr).get_n_leaves() for a in (0, .0045, .01, .02)] == [79, 23, 5, 3]
    and round(pr.score(Xtr, ytr), 3) == .793 and round(pr.score(Xte, yte), 3) == .805)
rng = np.random.default_rng(0); rts = [DT(max_depth=2).fit(X[i], y[i]).tree_.feature[0] for i in (rng.integers(0, 120, 120) for _ in range(300))]
chk("l3.bootstrap_roots (root feature changes across resamples)", 0.1 < np.mean(np.array(rts) == 0) < 0.9, f"leverage at the root in {np.mean(np.array(rts)==0):.0%} of 300 resamples")
gap = []
for s in range(100 if FAST else 200):
    A, b = loans2(1000 + s, 2300); ms = [DT(max_depth=d).fit(A[:300], b[:300]) for d in range(1, 16)]; ac = [m.score(A[300:500], b[300:500]) for m in ms]; k = int(np.argmax(ac))
    gap.append(ac[k] - ms[k].score(A[500:], b[500:]))
chk("l3.testset_selection (best-of-15 test accuracy is optimistic)", np.mean(gap) > 2 * np.std(gap) / math.sqrt(len(gap)), f"optimism {np.mean(gap):.4f} (se {np.std(gap)/math.sqrt(len(gap)):.4f})")


def vol(seed, n=300):
    rng = np.random.default_rng(seed); v = np.round(rng.uniform(8, 40, n), 2); vm = np.round(rng.standard_normal(n), 2)
    lvl = np.where(v < 16, 12.0, np.where(v < 26, 20.0, 32.0))
    return np.column_stack([v, vm]), np.round(lvl + 1.5 * (vm > 1) + rng.normal(0, 2.5, n), 2)


V, vy = vol(1); Vt, vt, Ve, ve = V[:200, :1], vy[:200], V[200:, :1], vy[200:]
R = lambda **k: DecisionTreeRegressor(random_state=0, **k)
mse = lambda m, a, b: float(np.mean((m.predict(a) - b) ** 2))
vd = [(R(max_depth=d).fit(Vt, vt).get_n_leaves(), round(mse(R(max_depth=d).fit(Vt, vt), Ve, ve), 2)) for d in (1, 2, 3, 4)]
chk("l4.vol_depth", [a for a, _ in vd] == [2, 4, 8, 15] and [b for _, b in vd][1:] == [7.04, 7.02, 7.8])
vm_ = [(R(min_samples_leaf=k).fit(Vt, vt).get_n_leaves(), round(mse(R(min_samples_leaf=k).fit(Vt, vt), Vt, vt), 2), round(mse(R(min_samples_leaf=k).fit(Vt, vt), Ve, ve), 2)) for k in (1, 10, 40)]
chk("l4.vol_minleaf", [a for a, _, _ in vm_] == [197, 16, 4] and vm_[0][1:] == (.16, 13.86) and vm_[2][2] == 7.04)
chk("l4.s3_alone [fix pass: days that share a vol share a leaf]", len(np.unique(Vt[:, 0])) == 197 and "Days that share a vol share a leaf." in D(F4)["screens"][3]["hints"][2]["text"]
    and "unless another day shares its vol" in D(F4)["screens"][3]["widget"]["options"][0]["text"], f"{len(np.unique(Vt[:,0]))} distinct vols among 200 days")
t3 = R(max_depth=3).fit(Vt, vt); ln = LinearRegression().fit(Vt, vt)
chk("l4.extrap", np.round(t3.predict([[60.], [40.]]), 2).tolist() == [35.71, 35.71] and vt.max() == 38.82 and round(ln.intercept_, 3) == 3.051 and round(ln.coef_[0], 4) == .8356 and round(float(ln.predict([[60.]])[0]), 2) == 53.19)
t2 = R(max_depth=2).fit(V[:200], vt)
chk("l4.s10", sorted(np.round(t2.tree_.value[t2.tree_.feature < 0].ravel(), 1).tolist()) == [11.6, 20.0, 31.2, 32.7] and round(float(t2.predict([[80., 4.]])[0]), 2) == 31.21 and 3 < vt.min() < 3.5)


def lin(seed, n=100):
    rng = np.random.default_rng(seed); x = np.round(rng.uniform(8, 40, n), 2); return x.reshape(-1, 1), np.round(4 + 0.8 * x + rng.normal(0, 3, n), 2)


def stp(seed, n=100):
    rng = np.random.default_rng(seed); x = np.round(rng.uniform(8, 40, n), 2); return x.reshape(-1, 1), np.round(14 + 12 * (x > 25) + rng.normal(0, 3, n), 2)


def tvl(mk, s):
    A, b = mk(s); return mse(R(max_depth=3).fit(A[:60], b[:60]), A[60:], b[60:]), mse(LinearRegression().fit(A[:60], b[:60]), A[60:], b[60:])


chk("l4.tree_vs_line", np.round(tvl(lin, 1), 2).tolist() == [17.24, 10.29] and np.round(tvl(stp, 1), 2).tolist() == [11.46, 21.42])
wl = np.mean([tvl(lin, s)[1] < tvl(lin, s)[0] for s in range(200)]); wt = np.mean([tvl(stp, s)[0] < tvl(stp, s)[1] for s in range(200)])
chk("l4.tree_vs_line_seeds", wl > .8 and wt > .8, f"line wins on linear data in {wl:.0%} of seeds, tree on the step in {wt:.0%}")
chk("l4.q0", DecisionTreeRegressor().fit([[1], [2], [3]], [15, 15, 15]).get_n_leaves() == 1)
# homework-1 claims
lg = np.array(X12); lg2 = lg.copy(); lg2[:, 0] = np.log(lg2[:, 0])
ta, tb = DT(max_depth=2).fit(lg, y12), DT(max_depth=2).fit(lg2, y12)
qs = np.column_stack([np.linspace(1.0, 5.0, 4001), np.full(4001, 3.0)]); ql = qs.copy(); ql[:, 0] = np.log(ql[:, 0])
diff = qs[ta.predict(qs) != tb.predict(ql), 0]
chk("hw1.i3_training_rows", (ta.apply(lg) == tb.apply(lg2)).all())
hx = D("homework-1")["items"][3]["explain"]["text"]
chk("hw1.i3_every_prediction [fix pass: training loans keep their prediction; a new loan near a threshold could switch]", len(diff) > 0 and 2.8 < diff.min() and diff.max() < 3.2
    and "every prediction is unchanged" not in hx and "every training loan keeps its prediction" in hx, f"new loans in [{diff.min():.3f}, {diff.max():.3f}] switch sides")
chk("hw1.i6_greedy [fix pass: 'need not be the best depth-3 tree']", t12.score(X12, y12) == 1.0 and "so it need not be the best depth-3 tree" in D("homework-1")["items"][6]["model"],
    "counterexample: the greedy depth-2 tree on the 12 loans has 0 training errors, so it is a best tree; greedy need not be best, it can be")


def updays(seed, n=400):
    rng = np.random.default_rng(seed); mom = np.round(rng.standard_normal(n), 2); vz = np.round(rng.standard_normal(n), 2)
    return np.column_stack([mom, vz]), (rng.random(n) < 0.5 + 0.12 * (mom > 0.5) - 0.12 * ((mom < -0.5) & (vz > 0.5))).astype(int)


chk("hw1.i5_base", round(1 - updays(3)[1][300:].mean(), 2) == .52)

# ---------------------------------------------------------------- E. level 2 simulations
def loans8(seed, n=400):
    rng = np.random.default_rng(seed); Xq = rng.standard_normal((n, 8))
    z = -0.3 + 2.5 * Xq[:, 0] + 0.7 * (-Xq[:, 1] - Xq[:, 2] + Xq[:, 3] + Xq[:, 4] + Xq[:, 5])
    return Xq, (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)


X, y = loans8(1); Xn, yn = loans8(2, 2000)


def bag_curve(depth):
    bg = BaggingClassifier(DecisionTreeClassifier(max_depth=depth), n_estimators=100, random_state=0).fit(X, y)
    P = np.array([e.predict_proba(Xn)[:, 1] for e in bg.estimators_]); c = np.cumsum(P, 0) / np.arange(1, 101)[:, None]
    return np.array([np.mean((r > .5) != yn) for r in c]), bg


ec, bg = bag_curve(None); ser = D(F5)["screens"][1]["canvas"]["params"]["series"]
one = 1 - DT().fit(X, y).score(Xn, yn)
chk("l5.curve", np.allclose(ec, ser[0]["values"], atol=6e-5) and [round(ec[i - 1], 4) for i in (1, 20, 50, 93, 100)] == [.2965, .229, .216, .2045, .2075] and round(one, 4) == .2595
    and abs(np.polyfit(np.arange(60), ec[40:], 1)[0]) < 3e-4 and ec[40:].max() - ec[40:].min() < .015)
rng = np.random.default_rng(0); d = []
for s in range(20 if FAST else 40):
    A, b = loans8(100 + s); T, u = loans8(900 + s, 2000); fl = DT().fit(A, b).score(T, u)
    for _ in range(5):
        i = rng.integers(0, 400, 400); d.append(DT().fit(A[i], b[i]).score(T, u) - fl)
chk("l5.one_bootstrap_tree (worse than the full-sample tree on average)", np.mean(d) < -2 * np.std(d) / math.sqrt(len(d)), f"mean accuracy gap {np.mean(d):.4f} (se {np.std(d)/math.sqrt(len(d)):.4f})")
es, bgs = bag_curve(1); st1 = 1 - DT(max_depth=1).fit(X, y).score(Xn, yn)
chk("l5.stump_vs_deep", round(st1, 4) == .266 and round(es[99], 4) == .2585 and {int(e.tree_.feature[0]) for e in bgs.estimators_} == {0})
chk("l5.stumps_flat [fix pass: from 10 to 100 trees the bagged stumps 'wobble between 0.24 and 0.26, with no trend']", (round(es[9:].min(), 2), round(es[9:].max(), 2)) == (.24, .26) and abs(np.polyfit(np.arange(91), es[9:], 1)[0]) * 90 < .02
    and "between about 0.24 and 0.26" in D(F5)["screens"][7]["widget"]["options"][3]["why"] and "do not improve after about 10 trees" in D("homework-2")["items"][6]["widget"]["options"][1]["why"],
    f"bagged-stump test error is {es[9]:.4f} at 10 trees and {es[99]:.4f} at 100; from 10 on it ranges {es[9:].min():.4f} to {es[9:].max():.4f}, wider than the 0.0075 gain the screen shows")
rng = np.random.default_rng(1); q = Xn[:200]; vv = {}
for dep in (1, None):
    sg, bp = [], []
    for _ in range(30 if FAST else 60):
        ps = [DT(max_depth=dep).fit(X[i], y[i]).predict_proba(q)[:, 1] for i in (rng.integers(0, 400, 400) for _ in range(15))]
        sg.append(ps[0]); bp.append(np.mean(ps, 0))
    vv[dep] = (np.var(sg, 0).mean(), np.var(bp, 0).mean())
chk("l5.var_average (deep trees vary far more; averaging 15 cuts variance)", vv[None][0] > 5 * vv[1][0] and vv[None][1] < vv[None][0] / 5,
    f"variance of P(default): stump {vv[1][0]:.4f}, deep {vv[None][0]:.4f}; average of 15 deep {vv[None][1]:.4f}")
rng = np.random.default_rng(2); zz = rng.standard_normal((200000, 9)); ind = zz[:, :9].mean(1)
chk("l5.var_independent", abs(ind.var() - 1 / 9) < 2e-3)
X9, y9 = loans8(9)
RF = lambda **k: RandomForestClassifier(random_state=0, **k)
bgf, f2 = RF(n_estimators=100, max_features=None).fit(X9, y9), RF(n_estimators=100, max_features=2).fit(X9, y9)
root = lambda f_: [(int(e.tree_.feature[0]), round(float(e.tree_.threshold[0]), 2)) for e in f_.estimators_]
chk("l6.roots", sum(a == 0 for a, _ in root(bgf)) == 100 and [t for _, t in root(bgf)[:6]] == [.4, .34, -.14, 0.0, -.57, -.18] and sum(a == 0 for a, _ in root(f2)) == 25
    and root(f2)[:6] == [(3, -.54), (2, .99), (0, -.14), (0, 0.0), (5, -1.33), (3, -.41)])
chk("l6.same_resamples", all((a.tree_.n_node_samples[0] == b.tree_.n_node_samples[0]) for a, b in zip(bgf.estimators_, f2.estimators_)) and root(bgf)[2] == root(f2)[2])
mc = [round(1 - RF(n_estimators=100, max_features=m).fit(X9, y9).score(Xn, yn), 4) for m in range(1, 9)]
chk("l6.m_curve", mc == D(F6)["screens"][6]["canvas"]["params"]["series"][0]["values"])
chk("l6.depth3", [round(RF(n_estimators=100, max_depth=3, max_features=m).fit(X9, y9).score(Xn, yn), 4) for m in (1, 2, 8)] == [.7815, .792, .7775])
g = [RF(n_estimators=100, max_features=2).fit(*loans8(s)).score(Xn, yn) - RF(n_estimators=100, max_features=8).fit(*loans8(s)).score(Xn, yn) for s in range(1, 13)]
chk("l6.m_gain (m = 2 over m = 8 across 12 books)", .004 < np.mean(g) < .011, f"mean gain {np.mean(g):.4f}")
p = f2.predict_proba(Xn)[:, 1]; cal = []
for lo, hi in [(0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, .9), (.9, 1.01)]:
    k = (p >= lo) & (p < hi); cal.append([int(k.sum()), round(p[k].mean(), 3), round(yn[k].mean(), 3)])
rows8 = D(F6)["screens"][8]["canvas"]["params"]["rows"]
chk("l6.calibration", cal == [[int(r[1]), float(r[2]), float(r[3])] for r in rows8] and cal[1][1] > cal[1][2] and cal[4][1] < cal[4][2])
chk("l6.vote_share", np.allclose(np.mean([e.predict(Xn[:100]) for e in f2.estimators_], 0), f2.predict_proba(Xn[:100])[:, 1]))
q = Xn[:300]; rs = {}
for m in (8, 2):
    a, c = [], []
    for s in range(100 if FAST else 200):
        fr = RandomForestClassifier(n_estimators=2, max_features=m, random_state=s).fit(*loans8(5000 + s))
        a.append(fr.estimators_[0].predict(q)); c.append(fr.estimators_[1].predict(q))
    a, c = np.array(a), np.array(c); var = (a.var(0) + c.var(0)) / 2; cv2 = ((a - a.mean(0)) * (c - c.mean(0))).mean(0)
    rs[m] = (var.mean(), cv2.mean() / var.mean())
chk("l6.rho_sigma (content: bagged rho 0.11, var 0.146; m = 2 rho 0.04, var 0.175)", abs(rs[8][1] - .11) < .04 and abs(rs[8][0] - .146) < .012 and abs(rs[2][1] - .04) < .03 and abs(rs[2][0] - .175) < .012,
    f"measured bagged rho {rs[8][1]:.3f}, var {rs[8][0]:.3f}; m = 2 rho {rs[2][1]:.3f}, var {rs[2][0]:.3f}")
par = D(F7)["screens"][2]["canvas"]["params"]["params"]; okc = True; zrows = None
for Bn in (1, 2, 3, 5, 6, 50, 75, 100, 150):
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always"); fo = RF(n_estimators=Bn, oob_score=True).fit(X9, y9)
    dz = fo.oob_decision_function_; nz = int((dz.sum(1) == 0).sum())
    okc &= (round(1 - fo.oob_score_, 4), round(1 - fo.score(Xn, yn), 4), nz) == (par["o"][Bn - 1], par["t"][Bn - 1], par["z"][Bn - 1])
    if Bn == 5: zrows = (dz, fo.oob_score_, any("Some inputs do not have OOB scores" in str(w_.message) for w_ in ws))
chk("l7.oob_curve", okc and par["z"][4] == 36 and .22 <= min(par["o"][74:]) and max(par["o"][74:]) <= .24)
dz, sc, warned = zrows; zero = dz.sum(1) == 0; pr5 = dz.argmax(1)
chk("l7.no_oob_rows (zero row, scored as class 0, warning)", warned and not np.isnan(dz).any() and close(sc, np.mean(pr5 == y9)) and (pr5[zero] == 0).all())
chk("l7.s5_skip [fix pass: 'Apart from the skipped rows, which scikit-learn scores as class 0']", not close(sc, np.mean(pr5[~zero] == y9[~zero])) and close(sc, np.mean(np.where(zero, 0, pr5) == y9))
    and "Apart from the skipped rows, which scikit-learn scores as class 0" in D(F7)["screens"][5]["explain"]["text"],
    f"at B = 5 sklearn reports {sc:.4f} (36 uncovered rows scored as class 0); skipping them gives {np.mean(pr5[~zero]==y9[~zero]):.4f}")
ov = [(round(RF(n_estimators=100, max_features=m, oob_score=True).fit(X9, y9).oob_score_, 4), round(cross_val_score(RF(n_estimators=100, max_features=m), X9, y9, cv=5).mean(), 4)) for m in (1, 2, 4, 8)]
chk("l7.oob_vs_cv", ov == [(.7425, .765), (.7725, .7725), (.7675, .7725), (.7775, .7725)] and round(math.sqrt(.77 * .23 / 400), 3) == .021)


def noise_days(seed, n=500, h=10):
    rng = np.random.default_rng(seed); r = 0.01 * rng.standard_normal(n + 40 + h); rw, lb = [], []
    for t in range(29, 29 + n):
        w_ = r[t - 19:t + 1]; rw.append([w_.sum(), w_.std(), r[t - 4:t + 1].sum(), r[t - 9:t + 1].sum()]); lb.append(int(r[t + 1:t + 1 + h].sum() > 0))
    return np.array(rw), np.array(lb)


oo, wf, cc = [], [], []
for s in range(10 if FAST else 20):
    A, b = noise_days(s); oo.append(RF(n_estimators=100, oob_score=True).fit(A[:300], b[:300]).oob_score_)
    wf.append(np.mean([RF(n_estimators=100).fit(A[:st - 10], b[:st - 10]).score(A[st:st + 50], b[st:st + 50]) for st in range(300, 500, 50)])); cc.append(np.corrcoef(b[:-1], b[1:])[0, 1])
chk("l7.ts_oob (pure noise, 10-day labels: OOB far above 0.5, walk-forward at 0.5)", np.mean(oo) > .62 and abs(np.mean(wf) - .5) < .06 and abs(np.mean(cc) - 2 / math.pi * math.asin(.9)) < .05,
    f"OOB {np.mean(oo):.3f}, walk-forward {np.mean(wf):.3f}, label lag-1 correlation {np.mean(cc):.3f}")


def book(seed, n=400):
    rng = np.random.default_rng(seed); lv = rng.standard_normal(n); cv_ = rng.standard_normal(n)
    c1 = cv_ + 0.3 * rng.standard_normal(n); c2 = cv_ + 0.3 * rng.standard_normal(n); sec = rng.integers(0, 2, n); lid = rng.random(n); odd = rng.integers(0, 2, n)
    z = -0.3 + 1.8 * lv - 1.2 * cv_ - 0.5 * sec
    yb_ = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return np.column_stack([lv, c1, c2, sec, lid, odd, np.ones(n)]), yb_


Xb, yb = book(1); Xt, yt = book(2, 2000); fb = RF(n_estimators=100).fit(Xb, yb)
pt = permutation_importance(fb, Xt, yt, n_repeats=10, random_state=0); ptr = permutation_importance(fb, Xb, yb, n_repeats=10, random_state=0)
imp = [.3437, .2333, .2226, .0219, .1581, .0203, 0.0]
chk("l8.charts", np.round(fb.feature_importances_, 4).tolist() == imp and round(fb.score(Xt, yt), 4) == .76 and np.round(pt.importances_mean, 4).tolist() == [.1608, .0289, .0146, .0002, -.0078, -.0023, 0.0])
chk("l8.train_perm", np.round(ptr.importances_mean, 4).tolist() == [.2858, .1542, .1175, .0387, .08, .064, 0.0] and fb.score(Xb, yb) == 1.0)
se_l = ptr.importances_std[4] / math.sqrt(10)
chk("l8.se_shuffle [fix pass: 'a standard error near 0.003']", round(se_l, 3) == .003 and "standard error near 0.003" in D(F8)["screens"][6]["widget"]["options"][3]["why"], f"measured standard error of loan_id's mean drop: {se_l:.4f}")
abl = {}
for nm, cols in (("ttm", [0, 1, 3, 4, 5, 6]), ("cov", [0, 2, 3, 4, 5, 6]), ("both", [0, 3, 4, 5, 6])):
    gq = RF(n_estimators=100).fit(Xb[:, cols], yb); abl[nm] = round(gq.score(Xt[:, cols], yt), 4)
    if nm == "ttm": abl["cover_after"] = round(permutation_importance(gq, Xt[:, cols], yt, n_repeats=10, random_state=0).importances_mean[1], 3)
chk("l8.ablation", abl == {"ttm": .7695, "cover_after": .087, "cov": .7655, "both": .6645} and round(np.corrcoef(Xb[:, 1], Xb[:, 2])[0, 1], 2) == .92)
pd = {}
for v in (-2.5, -1, 1, 1.5, 2.5):
    Z = Xt.copy(); Z[:, 0] = v; pd[v] = fb.predict_proba(Z)[:, 1].mean()
chk("l8.pdp", round(pd[-1], 4) == .1906 and round(pd[1], 4) == .6641 and round(pd[2.5] - pd[-2.5], 4) == .5983)
chk("l8.pdp_flat [fix pass: 'Only 17 of 400 training loans have leverage above 1.5']", Xb[:, 0].max() > 2.5 and int((Xb[:, 0] > 1.5).sum()) == 17 and pd[2.5] - pd[1.5] < .05
    and "Only 17 of 400 training loans have leverage above 1.5" in D(F8)["screens"][7]["explain"]["text"] and "cannot extrapolate" not in D(F8)["screens"][7]["explain"]["text"],
    f"the curve is flat from 1.5 ({pd[1.5]:.3f}) to 2.5 ({pd[2.5]:.3f}), inside the training range (max leverage {Xb[:,0].max():.2f}, {int((Xb[:,0]>1.5).sum())} loans above 1.5)")
rng = np.random.default_rng(3); xa = rng.integers(0, 2, 4000); xb_ = rng.integers(0, 2, 4000); yx = ((xa ^ xb_) ^ (rng.random(4000) < .1)).astype(int)
fx = RF(n_estimators=50).fit(np.column_stack([xa, xb_]), yx); pdx = [fx.predict_proba(np.column_stack([np.full(4000, v), xb_]))[:, 1].mean() for v in (0, 1)]
chk("l8.xor_pdp (flat one-way curve, large permutation importance)", abs(pdx[0] - pdx[1]) < .05 and permutation_importance(fx, np.column_stack([xa, xb_]), yx, n_repeats=3, random_state=0).importances_mean[0] > .3)
rr = np.array([RF(n_estimators=50).fit(*book(700 + s)).feature_importances_[[4, 5]] for s in range(20 if FAST else 40)])
chk("l8.noise_bias (continuous noise column out-scores binary noise column)", (rr[:, 0] > rr[:, 1]).all() and rr[:, 0].mean() > 5 * rr[:, 1].mean(), f"impurity importance: loan_id {rr[:,0].mean():.3f}, odd_day {rr[:,1].mean():.3f}")

# ---------------------------------------------------------------- F. level 3 simulations
def trades(seed, n=40):
    rng = np.random.default_rng(seed); x = np.sort(np.round(rng.uniform(0.2, 10.0, n), 2)); return x, np.round(8 * np.sqrt(x) + 3 * rng.standard_normal(n), 2)


def boost(x, yv_, xv, yv2, depth, rounds):
    Xa, Xv_ = x.reshape(-1, 1), xv.reshape(-1, 1); p, pv, tr_, te_ = np.zeros(len(x)), np.zeros(len(xv)), [], []
    for _ in range(rounds):
        t = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(Xa, yv_ - p); p = p + t.predict(Xa); pv = pv + t.predict(Xv_)
        tr_.append(np.mean((yv_ - p) ** 2)); te_.append(np.mean((yv2 - pv) ** 2))
    return np.array(tr_), np.array(te_)


x6, y6 = np.arange(1., 7), np.array([3, 3, 6, 6, 7, 11.])
tr6, _ = boost(x6, y6, x6, y6, 1, 5)
chk("l9.six", np.round(tr6 * 6, 3).tolist() == [14, 2, .8, .32, .128] and sse(y6[:5]) + 0 == 14 and min(sse(y6[:k]) + sse(y6[k:]) for k in (2, 4)) == 17)
xt_, yt_ = trades(7); xv_, yv_ = trades(107, 400)
trs, tes = boost(xt_, yt_, xv_, yv_, 1, 100); tr4, te4 = boost(xt_, yt_, xv_, yv_, 4, 30)
s6 = D(F9)["screens"][6]["canvas"]["params"]["series"]
chk("l9.stages (test set found: make_trades(107, 400))", np.round(trs[[0, 4, 19, 99]], 2).tolist() == [16.68, 6.53, 4.1, 1.64] and np.round(tes[[0, 4, 19, 99]], 2).tolist() == [17.28, 10.59, 10.2, 11.34] and round(tes.min(), 2) == 9.86)
chk("l9.monotone", (np.diff(trs) <= 1e-12).all())
chk("l9.depth4", np.allclose(np.round(tes[:30], 2), s6[0]["values"], atol=.011) and np.allclose(np.round(te4, 2), s6[1]["values"], atol=.011) and round(tr4[5], 2) == .05 and round(te4.min(), 1) == 13.1 and round(te4[-1], 1) == 15.1
    and (te4[2:] > tes[2:30]).all() and te4[1] < tes[1])
chk("l9.q0", np.allclose(DecisionTreeRegressor(max_depth=1, random_state=0).fit(xt_.reshape(-1, 1), yt_).predict(xt_.reshape(-1, 1)) ** 1, yt_ - (yt_ - DecisionTreeRegressor(max_depth=1, random_state=0).fit(xt_.reshape(-1, 1), yt_ - 0).predict(xt_.reshape(-1, 1)))))


def vol5(seed, n=600):
    rng = np.random.default_rng(seed); Xq = rng.standard_normal((n, 5))
    return np.round(Xq, 4), np.round(20 + 4 * Xq[:, 0] + 3 * np.tanh(2 * Xq[:, 1]) + 2.5 * Xq[:, 0] * Xq[:, 2] + 3 * rng.standard_normal(n), 4)


Xv5, yv5 = vol5(11); Xa, ya, Xc_, yc_ = Xv5[:300], yv5[:300], Xv5[300:], yv5[300:]


def gcurve(lr, n, depth=2, rs=0, sub=1.0):
    m = GradientBoostingRegressor(learning_rate=lr, n_estimators=n, max_depth=depth, random_state=rs, subsample=sub).fit(Xa, ya)
    return np.array([np.mean((yc_ - p_) ** 2) for p_ in m.staged_predict(Xc_)]), m


sr = D(F10)["screens"][0]["canvas"]["params"]["series"]; cur = {lr: gcurve(lr, 200) for lr in (1, .1, .01)}
chk("l10.curves", all(np.allclose(np.round(cur[lr][0], 3), sr[i]["values"], atol=2e-3) for i, lr in enumerate((1, .1, .01)))
    and [(round(cur[lr][0].min(), 2), int(cur[lr][0].argmin()) + 1) for lr in (1, .1, .01)] == [(16.91, 26), (12.75, 55), (14.63, 200)] and round(cur[1][0][-1], 2) == 21.46 and round(cur[.01][0][54], 2) == 21.75
    and round(float(np.mean((ya - cur[1][1].predict(Xa)) ** 2)), 3) == .007 and round(float(np.mean((ya - gcurve(.1, 55)[1].predict(Xa)) ** 2)), 2) == 6.66)
lc = gcurve(.01, 1000)[0]
chk("l10.curves_retuned", (round(lc.min(), 2), int(lc.argmin()) + 1) == (12.67, 571))
cells = D(F10)["screens"][8]["canvas"]["params"]["cells"]
grid = [[f"{gcurve(lr, 200, d)[0].min():.2f} ({int(gcurve(lr, 200, d)[0].argmin()) + 1})" for lr in (1, .3, .1, .03)] for d in (1, 2, 3, 4)]
chk("l10.grid", grid == cells and min(float(c.split()[0]) for r in cells for c in r) == 11.54, "" if grid == cells else str(grid))
sub = [[round(gcurve(.1, 200, 2, rs)[0].min(), 2), round(gcurve(.1, 200, 2, rs, .5)[0].min(), 2)] for rs in range(5)]
chk("l10.subsample", sub == c4)


def regime(seed, n=400):
    rng = np.random.default_rng(seed); Xq = rng.standard_normal((n, 2)); return np.round(Xq, 4), np.round(2.0 * Xq[:, 0] * np.sign(Xq[:, 1]) + rng.standard_normal(n), 4)


Xr, yr = regime(3)
chk("l10.regime", round(float(np.mean((yr[300:] - yr[:300].mean()) ** 2)), 2) == 4.61)


def credit(seed, n=2000):
    rng = np.random.default_rng(seed); lv = rng.uniform(0.05, 0.95, n); cvr = np.exp(rng.normal(1.0, 0.8, n)); sz = rng.normal(0, 1, n); nz_ = rng.normal(0, 1, (n, 2))
    z = -4.2 + 4.0 * lv + 1.2 * (lv > 0.7) - 0.6 * np.log(cvr) - 0.3 * sz
    return np.round(np.column_stack([lv, cvr, sz, nz_]), 4), (rng.uniform(size=n) < 1 / (1 + np.exp(-z))).astype(int)


Xc, yc = credit(1)
H = lambda **k: HistGradientBoostingClassifier(random_state=0, **k)
hm = H(early_stopping=True, validation_fraction=.2, n_iter_no_change=10).fit(Xc[:1500], yc[:1500]); vs = -hm.validation_score_
chk("l11.hgb_stop", round(yc.mean(), 4) == .1555 and hm.n_iter_ == 24 and len(vs) == 25 and int(vs.argmin()) == 14 and [round(v, 4) for v in (vs[0], vs.min(), vs[-1])] == [.4341, .3582, .3776])
chk("l11.q_never", H(early_stopping=True, learning_rate=.01).fit(Xc, yc).n_iter_ == 100)
ml = [round(log_loss(yc[1000:], H(monotonic_cst=c, max_depth=2, max_iter=100, early_stopping=False).fit(Xc[:1000], yc[:1000]).predict_proba(Xc[1000:])[:, 1]), 4) for c in ([1, 0, 0, 0, 0], None, [-1, 0, 0, 0, 0])]
chk("l11.monotone", ml == [.3259, .3267, .457] and round(log_loss(yc[1000:], np.full(1000, yc[:1000].mean())), 4) == .44)


def daily(seed, n=1500, h=10):
    rng = np.random.default_rng(seed); r = 0.0003 + 0.01 * rng.standard_normal(n + 30 + h); rw, lb = [], []
    for t in range(29, 29 + n):
        w_ = r[t - 19:t + 1]; rw.append([w_.sum(), w_.std(), r[t - 4:t + 1].sum()]); lb.append(int(r[t + 1:t + 1 + h].sum() > 0))
    return np.round(np.array(rw), 6), np.array(lb)


Xd, yd = daily(4)
hd = H(early_stopping=True, validation_fraction=.2, n_iter_no_change=10).fit(Xd[:1200], yd[:1200])
chk("l11.daily_leak", hd.n_iter_ == 24 and np.round(-hd.validation_score_[[0, -1]], 4).tolist() == [.6897, .6629] and round(log_loss(yd[1200:], hd.predict_proba(Xd[1200:])[:, 1]), 4) == .8038
    and round(log_loss(yd[1200:], [yd[:1200].mean()] * 300), 4) == .6654)
GB = lambda n=100: GradientBoostingClassifier(n_estimators=n, learning_rate=.1, max_depth=2, random_state=0)
ls = [log_loss(yd[960:1200], p_[:, 1], labels=[0, 1]) for p_ in GB().fit(Xd[:960], yd[:960]).staged_predict_proba(Xd[960:1200])]
chk("l11.daily_block", (int(np.argmin(ls)) + 1, round(min(ls), 4), round(ls[-1], 4)) == (2, .6922, .8744) and round(log_loss(yd[1200:], GB(2).fit(Xd[:1200], yd[:1200]).predict_proba(Xd[1200:])[:, 1]), 4) == .6697)
gn, lk = [], []
for s in range(1, 7 if FAST else 13):
    A, b = daily(s); o = []
    for ntr in (960, 950):
        l2 = [log_loss(b[960:1200], p_[:, 1], labels=[0, 1]) for p_ in GB().fit(A[:ntr], b[:ntr]).staged_predict_proba(A[960:1200])]; o += [int(np.argmin(l2)) + 1, min(l2)]
    gn.append(o); hq = H(early_stopping=True, validation_fraction=.2, n_iter_no_change=10).fit(A[:1200], b[:1200]); v = -hq.validation_score_
    lk.append((v[0] - v[-1], log_loss(b[1200:], hq.predict_proba(A[1200:])[:, 1]) - log_loss(b[1200:], [b[:1200].mean()] * 300)))
gn, lk = np.array(gn), np.array(lk)
chk("l11.daily_leak_mc (random validation fraction: loss 'improves' on noise, test loss worse than base rate)", lk[:, 0].mean() > 0 and lk[:, 1].mean() > .03, f"mean validation gain {lk[:,0].mean():.4f}, test loss minus base rate {lk[:,1].mean():.4f}")
tb = D(F11)["screens"][7]["canvas"]["params"]["rows"]
chk("l11.gap [fix pass: the prose says a real run would drop the last 10 training days]", "961" in tb[1][0] and "drop the last 10 training days" in D(F11)["screens"][7]["prose"] and abs(gn[:, 1].mean() - gn[:, 3].mean()) < .002,
    f"train 1 to 960, block from 961: the last 10 training labels use returns from days 961 to 970. Measured effect here is small: mean best loss {gn[:,1].mean():.4f} without a gap, {gn[:,3].mean():.4f} with 10 rows purged")


def returns(seed, n=1000, kind="threshold"):
    rng = np.random.default_rng(seed); lv, hh = np.log(0.01), np.zeros(n); hh[0] = lv
    for t in range(1, n): hh[t] = lv + 0.98 * (hh[t - 1] - lv) + 0.12 * rng.standard_normal()
    z = rng.standard_normal(n); dd = np.zeros(n)
    for t in range(1, n): dd[t] = 0.995 * dd[t - 1] + 0.00003 * rng.standard_normal()
    r = np.zeros(n)
    for t in range(n):
        m = 0.0003 + dd[t]
        if t >= 20:
            v = r[t - 20:t].std()
            if kind == "threshold" and v > 0.012: m += np.exp(hh[t]) * (0.6 if abs(r[t - 1]) > 0.015 else -0.48)
            if kind == "linear": m += -0.3 * r[t - 1]
        r[t] = m + np.exp(hh[t]) * z[t]
    return np.round(r, 6), dd, hh


def study(seed, kind="threshold", n=1000):
    r, dd, hh = returns(seed, n, kind); rw = [[r[t], r[t - 19:t + 1].std()] for t in range(19, len(r) - 1)]; lab = (r[20:] > 0).astype(int)
    nz_ = np.random.default_rng(seed + 1000).standard_normal((len(lab), 3))
    return np.round(np.column_stack([rw, nz_]), 6), lab, r[20:], dd, hh


class Stopped:
    def __init__(self, m, k): self.m, self.k = m, k

    def predict_proba(self, Xq):
        for i, p_ in enumerate(self.m.staged_predict_proba(Xq), 1):
            if i == self.k: return p_


def boost_fit(Xq, yq):
    k = int(len(yq) * 0.8); m = H(max_iter=100, max_depth=2, learning_rate=.1, early_stopping=False).fit(Xq[:k], yq[:k]); yv_ = yq[k:]
    ls_ = [-np.mean(yv_ * np.log(np.clip(p_[:, 1], 1e-15, 1)) + (1 - yv_) * np.log(np.clip(p_[:, 0], 1e-15, 1))) for p_ in m.staged_predict_proba(Xq[k:])]
    return Stopped(m, int(np.argmin(ls_)) + 1)


def fit3(Xq, yq):
    return [make_pipeline(StandardScaler(), LogisticRegression()).fit(Xq, yq), RF(n_estimators=30, max_depth=3, min_samples_leaf=20).fit(Xq, yq), boost_fit(Xq, yq)]


def walk(Xq, yq, splits):
    P = [[], [], []]; T = []; I = []
    for tr_i, te_i in splits:
        for j, m in enumerate(fit3(Xq[tr_i], yq[tr_i])): P[j].extend(m.predict_proba(Xq[te_i])[:, 1])
        T.extend(yq[te_i]); I.extend(te_i)
    return np.array(P), np.array(T), np.array(I)


Xs_, ys_, nxt, dd, hh = study(4)
hi = Xs_[:, 1] > .012; big = np.abs(Xs_[:, 0]) > .015
chk("l12.signal", [int((~hi).sum()), int((hi & ~big).sum()), int((hi & big).sum())] == [616, 202, 162] and [round(ys_[k].mean(), 3) for k in (~hi, hi & ~big, hi & big)] == [.526, .297, .735])
P, T, I = walk(Xs_, ys_, list(TimeSeriesSplit(n_splits=5, test_size=50, gap=1).split(Xs_)))
hits = [round(float(np.mean((p_ > .5) == T)), 3) for p_ in P]
pnl = []
for p_ in P:
    pos = np.where(p_ > .5, 1.0, -1.0); prev = np.concatenate([[0.], pos[:-1]]); pnl.append((round((pos * nxt[I]).sum() * 1000), round(.001 * np.abs(pos - prev).sum() * 1000)))
chk("l12.table", hits == [.476, .568, .532] and round(T.mean(), 3) == .484 and [round(roc_auc_score(T, p_), 3) for p_ in P] == [.456, .572, .536])
chk("l12.pnl", [g_ - c_ for g_, c_ in pnl] == [-204, 80, 102] and pnl[1] == (201, 121) and pnl[2] == (171, 69), str(pnl))
chk("l12.logit_turns [fix pass: logistic turns most; costs of £217k turn a £13k gain into a £204k loss]", pnl[0][1] == max(c_ for _, c_ in pnl) and pnl[0] == (13, 217)
    and "Costs of £217k turn a £13k gain before costs into a £204k loss." in D(F12)["screens"][7]["widget"]["options"][2]["why"],
    f"logistic pays the MOST in costs (£{pnl[0][1]}k against £{pnl[1][1]}k and £{pnl[2][1]}k) and is £{pnl[0][0]}k up before costs")
P2_, T2_, _ = walk(Xs_, ys_, list(KFold(5, shuffle=True, random_state=0).split(Xs_)))
chk("l12.shuffled_table", [round(float(np.mean((p_ > .5) == T2_)), 3) for p_ in P2_] == [.45, .567, .579] and round(max(T2_.mean(), 1 - T2_.mean()), 3) == .513)
chk("l12.drift_size", dd.std() / np.exp(hh).mean() < .05, f"sd of the drifting mean is {dd.std():.5f} against a daily vol near {np.exp(hh).mean():.4f}")
out = {}
for kind, ns in (("threshold", 6 if FAST else 12), ("none", 4 if FAST else 8)):
    o = []
    for s in range(100, 100 + ns):
        Xq, yq, _, _, _ = study(s, kind, n=1520); Xa_, ya_, Xf, yf = Xq[:980], yq[:980], Xq[1000:], yq[1000:]
        Pk, Tk, _ = walk(Xa_, ya_, list(KFold(5, shuffle=True, random_state=0).split(Xa_)))
        o.append(float(np.mean((Pk[2] > .5) == Tk)) - float(np.mean((fit3(Xa_, ya_)[2].predict_proba(Xf)[:, 1] > .5) == yf)))
    out[kind] = (np.mean(o), np.std(o) / math.sqrt(len(o)))
s9 = json.dumps({k: D(F12)["screens"][9][k] for k in ("widget", "hints", "feedback", "explain")}, ensure_ascii=False) + D(F12)["summary"]["trap"]
claims = [p_ for p_ in ("measures a leak", "learn each period from its neighbours", "only ever flatter", "leak in", "keeps the leak", "inflate the tree models") if p_ in s9]
detected = out["threshold"][0] > 2 * out["threshold"][1] or out["none"][0] > 2 * out["none"][1]
chk("l12.shuffle_leak [fix pass: screen 10 claims no leak this generator cannot show; the larger t is put down to 980 days and the real signal]",
    (detected or not claims) and "980 scored days halve the standard error of 250" in D(F12)["screens"][9]["explain"]["text"],
    f"leak phrases left: {claims}; "
    "boosting, shuffled 5-fold accuracy minus true accuracy on the next 500 days of the same series: "
    f"threshold data {out['threshold'][0]:+.4f} (se {out['threshold'][1]:.4f}), no-signal data {out['none'][0]:+.4f} (se {out['none'][1]:.4f}). "
    + ("Inflation detected at two standard errors." if detected else "No inflation detectable at two standard errors."))

# printed chains at their printed precision (validator [shown-arithmetic] leads)
chk("print.review-1.i2 [fix pass: 1 - 0.015625 - 0.765625 = 0.21875; 0.6 x 0.375 + 0.4 x 0.21875 = 0.3125]", close(1 - 0.015625 - 0.765625, 0.21875) and close(0.6 * 0.375 + 0.4 * 0.21875, 0.3125)
    and "0.4 \\times 0.21875 = 0.3125" in D("review-1")["items"][2]["explain"]["text"])
chk("print.l7.q2 [fix pass: 0.632^3 = 0.252]", round(0.632 ** 3, 3) == 0.252 and 500 * 0.252 == 126 and "0.632^3 = 0.252" in D(F7)["quiz"][2]["explain"]["text"] and "500 \\times 0.252" in D(F7)["quiz"][2]["widget"]["accept"])
chk("print.l12.q2 [fix pass: 0.04 / sqrt(0.25/250) = 1.26]", round(0.04 / math.sqrt(0.25 / 250), 2) == 1.26 and "0.04 / \\sqrt{0.25/250} = 1.26" in D(F12)["quiz"][2]["explain"]["text"])

# coverage of numeric widgets by section A
tot_k = tot_s = 0
for fn in FILES + ["review-1", "review-2", "review-3", "problems-1", "problems-2", "problems-3"]:
    def cnt_(v):
        global tot_k, tot_s
        if isinstance(v, list):
            for x_ in v: cnt_(x_)
        elif isinstance(v, dict):
            if v.get("kind") == "numeric" and "answer" in v:
                tot_k += 1; tot_s += sum(1 for e_ in v.get("wrong", []) if "value" in e_)
            for x_ in v.values(): cnt_(x_)
    cnt_(D(fn))
print(f"numeric widgets in the 21 files: {tot_k} keys, {tot_s} slips; recomputed by key(): {len(COVER)} keys, {NSLIP[0]} slips")

bad = [c for c, ok in RES if not ok]
print(f"\n{len(RES)} checks, {len(bad)} failing, {time.time() - T0:.0f} s")
for c in bad: print("  finding: " + c)
sys.exit(1 if bad else 0)
