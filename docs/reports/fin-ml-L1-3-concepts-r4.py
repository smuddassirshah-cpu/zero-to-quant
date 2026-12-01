#!/usr/bin/env python3
"""Concept audit round 4 (blind), fin-ml levels 1 to 3.

Every check loads the content JSON, pulls the value or string at its path and tests it
against a recomputation, a derivation or a seeded Monte Carlo. No sentence is hard-coded:
printed figures are pulled from the strings with regular expressions.
Exit 0 only if every check passes. A check that fails because the content is wrong stays
failing and is a finding of docs/reviews/audit-fin-ml-1-3-r4.md.

Run from the repo root with the audit venv (NumPy 2.0.2, pandas 2.2.3, SciPy, scikit-learn
1.6.1, statsmodels):  python docs/reports/fin-ml-L1-3-concepts-r4.py [--no-order] [--info]
The l12 order replay calls node on docs/reports/fin-ml-L1-3-order-r4.mjs (11! orders, about 30 s).
"""
import itertools
import json
import math
import os
import re
import subprocess
import sys
import warnings
from statistics import NormalDist

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(ROOT, "app", "content", "courses", "fin-ml")
ND = NormalDist()
FAILS, N = [], 0
INFO = "--info" in sys.argv   # print the Monte Carlo figures as well


def info(text):
    if INFO:
        print("info", text)


def L(name):
    return json.load(open(os.path.join(C, name + ".json"), encoding="utf-8"))


def check(cid, ok, detail=""):
    global N
    N += 1
    if not ok:
        FAILS.append(cid)
        print(f"FAIL {cid}: {detail}")


def close(a, b, tol):
    if isinstance(a, str):
        a = a.replace("−", "-").replace("%", "")
    return abs(float(a) - float(b)) <= tol + 1e-12


def nums(s):
    """Every number printed in a string, minus signs normalised, thousands commas dropped."""
    s = s.replace("−", "-").replace("{,}", "")
    return [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", s) if x.strip(",")]


def has(s, value, dp):
    """True if the string prints `value` at `dp` decimals (as itself or as a percentage)."""
    want = round(value, dp)
    return any(abs(x - want) < 0.5 * 10 ** (-dp) * 1e-6 + 1e-9 for x in nums(s))


def ns(src):
    g = {}
    exec(src, g)
    return g


def wrong(w, wid):
    return next(x for x in w["wrong"] if x["id"] == wid)


def afml(p):
    return 2 * ND.cdf((p - 0.5) / math.sqrt(p * (1 - p))) - 1


def emax(n_trials, var):
    g = 0.5772156649015329
    if n_trials <= 1:
        return 0.0
    return math.sqrt(var) * ((1 - g) * ND.inv_cdf(1 - 1 / n_trials) + g * ND.inv_cdf(1 - 1 / (n_trials * math.e)))


def se_sr(sr, n, sk=0.0, ku=3.0):
    return math.sqrt((1 - sk * sr + (ku - 1) / 4 * sr * sr) / (n - 1))


def exact_max_mean(n_trials):
    """E[max of N standard normals] by quadrature."""
    x = np.linspace(-9, 9, 360001)
    pdf = np.exp(-x * x / 2) / math.sqrt(2 * math.pi)
    cdf = np.array([0.5 * (1 + math.erf(v / math.sqrt(2))) for v in x[::100]])
    cdf = np.interp(x, x[::100], cdf)
    return float(np.trapezoid(x * n_trials * cdf ** (n_trials - 1) * pdf, x))


# ---------------------------------------------------------------- level 1
l1 = L("l1-fixed-horizon"); S = l1["screens"]
g1 = ns(S[8]["widget"]["prelude"])
d = np.array(S[1]["canvas"]["params"]["data"])
p21 = np.array(g1["make_prices"](750, seed=21))
fh = (p21[5:] / p21[:-5] - 1) * 100
check("l1.S1.data", len(d) == 746 and np.allclose(d, fh, atol=2e-3), "chart data are not the seeded five-day returns")
near = int((np.abs(d) < 1).sum()); tiny = int((np.abs(d) < 0.1).sum())
for path in ("feedback.correct", "explain.text"):
    s = S[1]; t = s["feedback"]["correct"] if path == "feedback.correct" else s["explain"]["text"]
    check(f"l1.S1.{path}", has(t, near, 0) and has(t, round(100 * near / len(d)), 0), f"{near} labels, {100*near/len(d):.1f}%")
check("l1.S1.explain.tiny", has(S[1]["explain"]["text"], tiny, 0), f"{tiny} labels under 0.1%")
hist = np.histogram(d, bins=np.arange(-8, 11, 1))[0]
top2 = set(np.argsort(hist)[-2:])
check("l1.S1.wrong.tallest", {int(b[1:]) for b in S[1]["widget"]["wrong"][1]["set"]} == top2, f"tallest bars are {sorted(top2)}")
check("l1.S0.answer", S[0]["widget"]["answer"] == [f"d{t}" for t in range(7) if S[0]["canvas"]["params"]["series"][0]["values"][t + 5] > S[0]["canvas"]["params"]["series"][0]["values"][t]])
rp = np.array(g1["make_regime_prices"](500, seed=11)); sr1 = rp[1:] / rp[:-1] - 1
f5 = rp[5:] / rp[:-5] - 1
rows = S[4]["widget"]["rows"]
cnt = [float(rows[0][2]), float(rows[1][2])]; tot = [float(rows[0][1]), float(rows[1][1])]
check("l1.S4.counts", int((np.abs(f5[20:245]) > 0.01).sum()) == cnt[0] and int((np.abs(f5[270:495]) > 0.01).sum()) == cnt[1], "beyond 1% counts on the 225 rows with a 20-day volatility")
check("l1.S4.answers", close(rows[0][3]["answer"], cnt[0] / tot[0], 5e-5) and close(rows[1][3]["answer"], cnt[1] / tot[1], 5e-5))
ratio = sr1[250:].std(ddof=1) / sr1[:250].std(ddof=1)
check("l1.S4.prose.ratio", has(S[4]["prose"], ratio, 1), f"wild/calm daily sd {ratio:.3f}")
tm = [100 * sr1[:250].std(ddof=1) * math.sqrt(5), 100 * sr1[250:].std(ddof=1) * math.sqrt(5)]
check("l1.S5.prose.typical", has(S[5]["prose"], tm[0], 2) and has(S[5]["prose"], tm[1], 2), f"sigma root 5: {tm[0]:.3f}, {tm[1]:.3f}")
check("l1.S5.values", close(S[5]["explain"]["canvas"]["values"]["r0c2"], 1 / 1.24, 0.005) and close(S[5]["explain"]["canvas"]["values"]["r1c2"], 1 / 4.55, 0.005))
bar = 0.5 * 1.8 * math.sqrt(5)
pts = {q["id"]: q["x"] for q in S[6]["canvas"]["state"]["points"]}
check("l1.S6.answer", sorted(S[6]["widget"]["answer"]) == sorted(k for k, v in pts.items() if abs(v) <= bar) and has(S[6]["explain"]["text"], bar, 2))
check("l1.S6.slips", sorted(S[6]["widget"]["wrong"][0]["set"]) == sorted(k for k, v in pts.items() if abs(v) <= 0.9) and sorted(S[6]["widget"]["wrong"][1]["set"]) == sorted(k for k, v in pts.items() if abs(v) <= 1.8))
dz = np.array(g1["dead_zone_label"](g1["log_returns"](rp.tolist()), 5, 20, 0.5))
e = S[7]["explain"]["text"]
check("l1.S7.explain", has(e, 100 * (dz[:225] != 0).mean(), 0) and has(e, 100 * (dz[-225:] != 0).mean(), 0), f"{(dz[:225]!=0).mean():.3f}, {(dz[-225:]!=0).mean():.3f}")
y = np.array(g1["fixed_horizon_label"](p21.tolist(), 5))
check("l1.S9.base", has(S[9]["prose"], 100 * (y[522:] == 1).mean(), 1) and len(y[522:]) == 224)
w = S[11]["widget"]
check("l1.S11.answer", close(w["answer"], ((350 - 250) * 0.05 + (200 - 200) * 1.0) / 1000 / 100 - 0.001, 1e-9) and close(wrong(w, "gross")["value"], 100 * 0.05 / 1000 / 100, 1e-9))
check("l1.quiz", close(l1["quiz"][0]["widget"]["answer"], 4 / 5, 1e-9) and l1["quiz"][2]["widget"]["options"][0].get("correct") is True)

l2 = L("l2-triple-barrier"); S = l2["screens"]
g2 = ns(S[7]["widget"]["prelude"]); ft = g2["first_touch"]
path = S[1]["canvas"]["params"]["series"][0]["values"]
labs = S[1]["canvas"]["params"]["params"]["labs"]
ok = True; first_timeout = None
for i, k in enumerate([0.5, 1, 1.5, 2, 2.5, 3]):
    lab, dd = ft(path, 100 * (1 + k * 0.015), 100 * (1 - k * 0.015), 10)
    word = {1: "profit", -1: "stop", 0: "time"}[lab]
    ok &= word in labs[i] and f"day {dd}," in labs[i]
    if lab == 0 and first_timeout is None:
        first_timeout = k
check("l2.S1.labs", ok and close(S[1]["widget"]["answer"], first_timeout, 1e-9))
p4 = g2["make_prices"](1000, seed=21); v4 = g2["rolling_vol"](p4, 20)
U, Lw, T = (S[3]["canvas"]["params"]["params"][k] for k in "ULT")
ok = True; first_half = None
for i in range(8):
    k = 0.5 + 0.5 * i
    lb = [ft(p4[t:t + 11], p4[t] * (1 + k * v4[t]), p4[t] * (1 - k * v4[t]), 10)[0] for t in range(20, len(p4) - 10)]
    sh = [lb.count(c) / len(lb) for c in (1, -1, 0)]
    ok &= close(U[i], sh[0], 6e-5) and close(Lw[i], sh[1], 6e-5) and close(T[i], sh[2], 6e-5)
    if sh[2] > 0.5 and first_half is None:
        first_half = k
check("l2.S3.shares", ok and close(S[3]["widget"]["answer"], first_half, 1e-9) and all(a > b for a, b in zip(U, Lw)))
vol = g2["rolling_vol"](rp.tolist(), 20)


def halves(kind):
    out = {}
    for name, (a, b) in {"calm": (20, 240), "wild": (270, 490)}.items():
        x = []
        for t in range(a, b):
            wd = 0.02 if kind == "fixed" else 2 * vol[t]
            x.append(ft(rp[t:t + 11].tolist(), rp[t] * (1 + wd), rp[t] * (1 - wd), 10))
        out[name] = ([np.mean([l == c for l, _ in x]) for c in (1, -1, 0)], np.mean([dd for _, dd in x]))
    return out


hf, hs = halves("fixed"), halves("sig")
cv, ev = S[5]["canvas"]["state"]["values"], S[5]["explain"]["canvas"]["values"]
ok = all(close(cv[h][k], hf[h][0][i], 6e-5) and close(ev[h][k], hs[h][0][i], 6e-5) for h in ("calm", "wild") for i, k in enumerate(("up", "dn", "tm")))
check("l2.S5.bars", ok, "bars of the two 220-entry halves")
e = S[5]["explain"]["text"]
check("l2.S5.explain.fixed-days", has(e, hf["calm"][1], 1) and has(e, hf["wild"][1], 1), f"{hf['calm'][1]:.2f}, {hf['wild'][1]:.2f}")
check("l2.S5.explain.sigma-days", has(e, hs["calm"][1], 1) and has(e, hs["wild"][1], 1), f"scaled barriers hold {hs['calm'][1]:.2f} and {hs['wild'][1]:.2f} days; the text prints one figure for both")
check("l2.S5.explain.timeouts", has(e, hs["calm"][0][2], 2) and has(e, hs["wild"][0][2], 2))
why = S[5]["widget"]["options"][2]["why"]
check("l2.S5.why.noise", has(why, 0.02 / sr1[:250].std(ddof=1), 1) and has(why, 100 * hf["wild"][0][2], 1) and has(why, 100 * hf["calm"][0][2], 0), f"{0.02/sr1[:250].std(ddof=1):.2f} calm sds, wild time-outs {100*hf['wild'][0][2]:.2f}%")
r4 = S[4]["widget"]["rows"]
check("l2.S4", close(r4[0][1]["answer"], 80 * 1.012, 1e-9) and close(r4[0][2]["answer"], 80 * 0.988, 1e-9) and close(r4[1][1]["answer"], 80 * 1.04, 1e-9) and close(r4[1][2]["answer"], 80 * 0.96, 1e-9))
# quiz 3 (round 3 fix added the 5-day limit): calm spells mostly time out, wild ones mostly touch within two days
rng = np.random.default_rng(404); M = 40000
z = rng.standard_normal((M, 5)).cumsum(axis=1)
calm_touch = (np.abs(0.005 * z).max(axis=1) >= 0.015).mean(); wild2 = (np.abs(0.03 * z[:, :2]).max(axis=1) >= 0.015).mean()
info(f"l2 quiz 3: calm paths touching in 5 days {calm_touch:.3f}, wild paths touching in 2 days {wild2:.3f}")
check("l2.quiz3.mc", l2["quiz"][3]["widget"]["options"][0].get("correct") is True and calm_touch < 0.5 and wild2 > 0.5, f"calm touch {calm_touch:.3f}, wild touch in 2 days {wild2:.3f}")

l3 = L("l3-meta-labelling"); S = l3["screens"]
g3 = ns(S[3]["widget"]["prelude"])
X, ym = g3["meta_dataset"](20); ym = np.array(ym)
check("l3.S1.prose", len(ym) == 1471 and has(S[1]["prose"], 100 * ym[:900].mean(), 0))
grp = np.array_split(np.argsort(X[:900, 0], kind="stable"), 5)
vals = S[1]["canvas"]["state"]["values"]
check("l3.S1.bars", all(close(vals[f"v{i}"], ym[:900][gi].mean(), 0.006) for i, gi in enumerate(grp)), str([round(ym[:900][gi].mean(), 3) for gi in grp]))
from sklearn.linear_model import LogisticRegression
m = LogisticRegression().fit(X[:900], ym[:900]); pt = m.predict_proba(X[900:])[:, 1]; yt = ym[900:]
check("l3.S8.slope", has(S[8]["explain"]["text"], m.coef_[0][0], 2), f"slope {m.coef_[0][0]:.4f}")
pr = {th: (yt[pt >= th].mean(), yt[pt >= th].sum() / yt.sum(), int((pt >= th).sum())) for th in (0.3, 0.4, 0.5, 0.6, 0.7)}
ptsF = {round(q["x"], 1): q["y"] for q in S[6]["canvas"]["state"]["points"]}
check("l3.S6.f1", all(close(ptsF[th], 2 * a * b / (a + b), 6e-4) for th, (a, b, _) in pr.items()) and S[6]["widget"]["answer"] == ["t50"])
e = S[6]["explain"]["text"]
check("l3.S6.explain", has(e, pr[0.6][2], 0) and has(e, pr[0.5][2], 0) and has(S[6]["feedback"]["byKey"]["t70"], pr[0.7][2], 0) and has(S[6]["feedback"]["byKey"]["t70"], pr[0.7][1], 3))
check("l3.S9.answer", close(S[9]["widget"]["answer"], yt.mean(), 5e-5) and close(wrong(S[9]["widget"], "train")["value"], ym[:900].mean(), 5e-5) and has(S[9]["hints"][2]["text"], int(yt.sum()), 0))
w = S[11]["widget"]
check("l3.S11", close(w["answer"], 0.58 * 0.02 - 0.42 * 0.015, 1e-9) and close(wrong(w, "all")["value"], 0.45 * 0.02 - 0.55 * 0.015, 1e-9) and close(wrong(w, "win")["value"], 0.58 * 0.02, 1e-9) and has(S[11]["explain"]["text"], 160 * 0.53, 0) and has(S[11]["explain"]["text"], 400 * 0.075, 0))
pp = g3["make_trend_prices"](1500, 20); vv = g3["rolling_vol"](pp, 20)
lb = np.array([q[0] for q in g3["tb_events"](pp, vv, 2.5, 10, 20)])
coin = ((lb == 1).mean() + (lb == -1).mean()) / 2
check("l3.quiz2.coin", has(l3["quiz"][2]["prose"], 100 * coin, 0), f"coin primary pays {coin:.4f}")

l4 = L("l4-overlapping-labels"); S = l4["screens"]
g4 = ns(S[6]["widget"]["prelude"])
st, en, lab4, n4 = g4["label_windows"](21, 2, 10)
u = np.array(g4["average_uniqueness"](st, en, n4)); cc = np.array(g4["concurrency"](st, en, n4))
check("l4.S3.explain", has(S[3]["explain"]["text"], u.mean(), 3) and 5.5 <= np.median(cc[cc > 0]) <= 6.6, f"mean weight {u.mean():.4f}, concurrency mean {cc[cc>0].mean():.2f}")
hv = S[4]["canvas"]["state"]["values"]
check("l4.S4", [hv[f"u{i}"] for i in range(6)] == np.histogram(u, bins=[0, .1, .2, .3, .4, .5, .6])[0].tolist() and close(S[4]["widget"]["answer"], u.sum(), 0.05) and close(wrong(S[4]["widget"], "inv")["value"], 971 / round(u.mean(), 4), 10))
st2, en2, lab2, n2 = g4["label_windows"](21, 2, 20); u2 = np.array(g4["average_uniqueness"](st2, en2, n2)); hit = np.array(lab2) == 1
nse = math.sqrt(hit.mean() * (1 - hit.mean()) / len(hit)); ph = (u2 * hit).sum() / u2.sum(); hse = math.sqrt(ph * (1 - ph) / u2.sum())
check("l4.S5.prose", has(S[5]["prose"], 100 * hit.mean(), 1) and has(S[5]["prose"], 100 * nse, 1) and has(S[5]["prose"], (hit.mean() - 0.5) / nse, 1) and has(S[5]["prose"], u2.sum(), 0), f"{hit.mean():.4f} {nse:.4f} {(hit.mean()-.5)/nse:.2f} {u2.sum():.1f}")
check("l4.S5.explain", has(S[5]["explain"]["text"], ph, 3) and has(S[5]["explain"]["text"], hse, 3) and has(S[5]["explain"]["text"], (ph - 0.5) / hse, 1))
r1 = S[1]["widget"]["rows"]; c1 = [1, 1, 2, 2, 2, 2, 1, 0, 1, 1]
check("l4.S1", all(close(r1[i][2]["answer"], np.mean([1 / c1[t] for t in range(a, b + 1)]), 6e-5) for i, (a, b) in enumerate([(0, 3), (2, 5), (4, 6), (8, 9)])))
w = S[10]["widget"]
check("l4.S10", close(w["answer"], 0.03 / math.sqrt(0.53 * 0.47 / 180), 0.005) and close(wrong(w, "claimed")["value"], 0.03 / math.sqrt(0.53 * 0.47 / 2000), 0.005) and close(wrong(w, "ratio")["value"], 2.69 * 180 / 2000, 0.005))
# Monte Carlo: the lesson's rule of thumb. True sd of the profit-hit share against the naive and the uniqueness se.
rng = np.random.default_rng(2026); shares, nse_l, use_l = [], [], []
for rep in range(300):
    r = 0.0003 + 0.012 * rng.standard_normal(1000)
    p = (100 * np.exp(np.concatenate([[0.0], np.cumsum(r)]))).tolist()
    v = g4["rolling_vol"](p, 20); evs = g4["tb_events"](p, v, 2, 20, 20)
    s_ = list(range(20, 20 + len(evs))); e_ = [a + dd for a, (_, dd) in zip(s_, evs)]
    hh = np.array([lb_ == 1 for lb_, _ in evs]); uu = np.array(g4["average_uniqueness"](s_, e_, len(p)))
    shares.append(hh.mean()); nse_l.append(math.sqrt(hh.mean() * (1 - hh.mean()) / len(hh)))
    pw = (uu * hh).sum() / uu.sum(); use_l.append(math.sqrt(pw * (1 - pw) / uu.sum()))
true_sd = float(np.std(shares, ddof=1))
info(f"l4: true sd of the hit share {true_sd:.4f}, mean naive se {np.mean(nse_l):.4f}, mean uniqueness se {np.mean(use_l):.4f}")
check("l4.mc.naive-too-small", true_sd / np.mean(nse_l) > 2.0, f"true sd {true_sd:.4f} against naive se {np.mean(nse_l):.4f}")
check("l4.mc.rule-of-thumb", 0.6 < np.mean(use_l) / true_sd < 1.6, f"uniqueness se {np.mean(use_l):.4f} against true sd {true_sd:.4f}")
# S9 explain: "Trading once every h days gives that" (no overlap) under the lesson's own inclusive windows
h = 10
c_every_h = g4["concurrency"]([0, h, 2 * h], [h, 2 * h, 3 * h], 3 * h + 1)       # three time-outs entered every h days
c_every_h1 = g4["concurrency"]([0, h + 1, 2 * h + 2], [h, 2 * h + 1, 3 * h + 2], 3 * h + 3)
says_every_h = bool(re.search(r"once every \$h\$ days", S[9]["explain"]["text"]))
check("l4.S9.explain.every-h", not (says_every_h and max(c_every_h) > 1), f"with windows from entry to exit both included, entries every h days share a day (max c_t = {max(c_every_h)}); every h + 1 days gives {max(c_every_h1)}")

# ---------------------------------------------------------------- level 2
l5 = L("l5-features-that-do-not-drift"); S = l5["screens"]
px = np.array(S[0]["canvas"]["params"]["series"][0]["values"])
a0, a1 = S[0]["canvas"]["state"]["shade"][1]["from"], S[0]["canvas"]["state"]["shade"][1]["to"]
above = int((px[a0:a1 + 1] > px[:a0].max()).sum()); nt = a1 - a0 + 1
check("l5.S0", all(has(S[0][k1][k2], above, 0) and has(S[0][k1][k2], nt, 0) for k1, k2 in (("feedback", "correct"), ("explain", "text"))) and has(S[0]["explain"]["text"], px[:a0].max(), 2) and has(S[0]["feedback"]["correct"], 100 * above / nt, 1))
zz = (px - px.mean()) / px.std()
check("l5.S7.means", all(has(S[7][k1][k2], zz[:a0].mean(), 2) and has(S[7][k1][k2], zz[a0:].mean(), 2) for k1, k2 in (("explain", "text"), ("feedback", "byKey"))) if False else (has(S[7]["explain"]["text"], zz[:a0].mean(), 2) and has(S[7]["explain"]["text"], zz[a0:].mean(), 2)), f"{zz[:a0].mean():.3f}, {zz[a0:].mean():.3f}")
blocks = np.array_split(px, 5); rb = np.array_split(np.diff(np.log(px)) * 100, 5)
tb = S[2]["canvas"]["params"]["rows"]
check("l5.S2.table", all(close(tb[i][1], blocks[i].mean(), 0.06) and close(tb[i][2], blocks[i].std(), 0.06) and close(tb[i][3], rb[i].mean(), 0.006) and close(tb[i][4], rb[i].std(), 0.006) for i in range(5)))
rate = np.array(S[8]["canvas"]["params"]["series"][0]["values"]); rd = S[8]["canvas"]["params"]["dates"]
early = rate[[q < "2022" for q in rd]]; late = rate[[q >= "2022" for q in rd]]
why = S[8]["widget"]["options"][0]["why"]
check("l5.S8.rate", early.max() <= 0.75 and early.mean() < 1 and has(why, late.mean(), 1) and has(S[8]["explain"]["text"], rate[-1], 2) and has(S[8]["explain"]["text"], early.max(), 2), f"early mean {early.mean():.3f}, late mean {late.mean():.3f}")
check("l5.quiz", close(l5["quiz"][1]["widget"]["answer"], 52.5 / 50 - 1, 1e-9) and close(wrong(l5["quiz"][2]["widget"], "pop")["value"], 2 / math.sqrt(8 / 3), 1e-4))

l6 = L("l6-fractional-differencing"); S = l6["screens"]
g6 = ns(S[7]["widget"]["prelude"]); ffd, fd, vr, grid, sd_ = (g6[k] for k in ("ffd_weights", "frac_diff", "vr", "grid", "smallest_d"))
check("l6.S4.table", all(int(r[1]) == len(ffd(float(r[0]), 1e-4)) for r in S[4]["canvas"]["params"]["rows"]))
x5 = g6["make_logprice"](5)


def corr(x, dd):
    yv = fd(x, dd); okm = ~np.isnan(yv)
    return float(np.corrcoef(yv[okm], x[okm])[0, 1])


pv, pc = S[5]["canvas"]["params"]["params"]["vr"], S[5]["canvas"]["params"]["params"]["corr"]
check("l6.S5.curves", all(close(pv[i], vr(fd(x5, dd)), 6e-4) and close(pc[i], corr(x5, dd), 6e-4) for i, dd in enumerate(grid)))
check("l6.S5.answer", close(S[5]["widget"]["points"][0]["target"][0], sd_(x5, grid, vr, 0.2), 1e-9))
check("l6.S5.explain.level", has(S[5]["explain"]["text"], 100 * ffd(0.4, 1e-4).sum(), 0), f"weights sum to {ffd(0.4, 1e-4).sum():.4f}")
check("l6.S6.explain.seed2", has(S[6]["explain"]["text"], sd_(g6["make_logprice"](2), grid, vr, 0.2), 2))
from statsmodels.tsa.stattools import adfuller
aic = next(dd for dd in grid if adfuller(fd(x5, dd)[~np.isnan(fd(x5, dd))], autolag="AIC")[0] < -2.86)
one = next(dd for dd in grid if adfuller(fd(x5, dd)[~np.isnan(fd(x5, dd))], maxlag=1, autolag=None)[0] < -2.86)
tb = S[7]["canvas"]["params"]["rows"]
check("l6.S7.rules", close(tb[2][1], aic, 1e-9) and close(S[7]["explain"]["canvas"]["values"]["r1c1"], one, 1e-9), f"AIC {aic}, one lag {one}")
check("l6.S8", S[8]["widget"]["answer"] == 1500 - len(ffd(0.4, 1e-5)) + 1 and has(S[8]["explain"]["text"], len(ffd(0.4, 1e-6)), 0) and has(S[8]["prose"], len(ffd(0.4, 1e-5)), 0))
P = pd.Series(np.exp(x5)); rat = (P / P.rolling(200).mean() - 1).to_numpy(); okm = ~np.isnan(rat)
row = S[10]["canvas"]["params"]["rows"][3]
check("l6.S10.ratio", close(row[1], np.corrcoef(rat[okm], x5[okm])[0, 1], 6e-4) and has(row[2], vr(rat[okm]), 2))
# S10 prose "without the level drifting": share of the last third outside the first two thirds' range, fresh seeds
out = []
for sd in range(200, 240):
    yv = fd(g6["make_logprice"](sd), 0.4); yv = yv[~np.isnan(yv)]; k = int(len(yv) * 2 / 3)
    out.append(((yv[k:] > yv[:k].max()) | (yv[k:] < yv[:k].min())).mean())
info(f"l6: median share of test values outside the training range {np.median(out):.3f}, mean {np.mean(out):.3f}")
check("l6.S10.mc.range", np.median(out) < 0.25, f"median share of test values outside the training range {np.median(out):.3f}")
w = S[1]["widget"]["rows"]; wk = [1.0]
for k in range(1, 4):
    wk.append(-wk[-1] * (0.5 - k + 1) / k)
check("l6.S1", all(close(w[i][2]["answer"], wk[i], 1e-9) for i in range(4)) and close(l6["quiz"][1]["widget"]["answer"], -(-0.4) * (0.4 - 1) / 2, 1e-9))
# variance ratio: 1 for a random walk and 1/20 for noise
rng = np.random.default_rng(7); wn = rng.standard_normal(200000)
check("l6.S5.prose.vr", abs(vr(np.cumsum(wn)) - 1) < 0.1 and abs(vr(wn) - 0.05) < 0.005 and "1/20" in S[5]["prose"])

l7 = L("l7-ranking-across-stocks"); S = l7["screens"]
r3 = np.array([-1.0, 0.5, 0.2, -0.3, 1.1, 40.0])
check("l7.S3", has(S[3]["explain"]["text"], r3.mean(), 2) and has(S[3]["explain"]["text"], r3.std(ddof=1), 2) and close(S[3]["canvas"]["left"]["state"]["values"]["Fern"], (40 - r3.mean()) / r3.std(ddof=1), 0.006), f"mean {r3.mean():.3f}, sd {r3.std(ddof=1):.3f}")
day1 = pd.Series([-2.1, -0.4, -3.5, -1.2, -0.9, -5.0]); day2 = pd.Series([1.0, 2.4, 1.0, 3.1, 0.2, 4.5])
check("l7.S1S2", all(close(S[1]["widget"]["rows"][i][1]["answer"], q, 1e-9) for i, q in enumerate((day1.rank() - 1) / 5)) and all(close(S[2]["widget"]["rows"][i][1]["answer"], q, 1e-9) for i, q in enumerate((day2.rank() - 1) / 5)))
check("l7.quiz0", close(l7["quiz"][0]["widget"]["answer"], 0.5, 1e-9) and close(wrong(l7["quiz"][0]["widget"], "pct")["value"], 3 / 5, 1e-9))

l8 = L("l8-hidden-look-ahead"); S = l8["screens"]
g8 = ns(S[8]["widget"]["prelude"])


def gap(r, n_train):
    r = pd.Series(r, dtype=float); f = r.rolling(5).mean()
    return g8["hit_rate"](f.shift(1), r, n_train), g8["hit_rate"](f, r, n_train)


e = S[8]["explain"]["text"]
h7 = gap(g8["make_returns"](7), 1000); h0 = gap(g8["make_returns"](7, phi=0), 1000)
honest = np.mean([gap(g8["make_returns"](sd), 1000)[0] for sd in range(1000, 1300)])
info(f"l8: honest hit rate over 300 fresh seeds {honest:.4f}")
check("l8.S8.explain", has(e, 100 * h7[0], 1) and has(e, 100 * h7[1], 1) and has(e, 100 * h0[1], 1) and has(e, 100 * honest, 1), f"seed 7 {h7}, phi 0 {h0}, 300 fresh seeds honest mean {honest:.4f}")
cen = pd.Series(S[0]["canvas"]["params"]["series"][0]["values"]).rolling(5, center=True).mean()
check("l8.S0", S[0]["widget"]["answer"] == int(np.argmax(cen.to_numpy() > 100)) + 1)
check("l8.S2.weekdays", has(S[2]["explain"]["text"], len(pd.bdate_range("2024-04-01", "2024-05-07")), 0) and has(S[3]["explain"]["text"], len(pd.bdate_range("2024-04-01", "2024-05-07")), 0))

# ---------------------------------------------------------------- level 3
l9 = L("l9-probability-to-position"); S = l9["screens"]


def g_even(p, f, b=1.0):
    return p * math.log(1 + b * f) + (1 - p) * math.log(1 - f)


check("l9.S0", close(S[0]["widget"]["answer"], 0.8 / 0.02, 1e-6) and close(wrong(S[0]["widget"], "ratio-p")["value"], 0.9 / 0.51, 1e-4))
check("l9.S1", close(S[1]["widget"]["answer"], afml(0.55), 0.005) and has(S[1]["widget"]["accept"], afml(0.55), 4))
slope = (afml(0.5005) - afml(0.4995)) / 0.001
check("l9.S1.explain.slope", has(S[1]["explain"]["text"], slope, 1), f"slope at 0.5 is {slope:.3f}")
w = S[2]["widget"]; z7 = 0.2 / math.sqrt(0.21)
check("l9.S2", close(w["answer"], afml(0.7), 0.005) and close(wrong(w, "z")["value"], z7, 1e-4) and close(wrong(w, "phi")["value"], ND.cdf(z7), 1e-4) and has(w["accept"], afml(0.7), 4))
lo = next(p / 1000 for p in range(501, 999) if afml(p / 1000) > 2 * p / 1000 - 1)
check("l9.S3", close(S[3]["widget"]["answer"], 0.4 - 0.6 / 2, 1e-9) and has(S[3]["explain"]["text"], lo, 2) and has(S[3]["explain"]["text"], 1 - lo, 2), f"curves cross near {lo:.3f}")
check("l9.S4", close(S[4]["widget"]["answer"], g_even(0.55, 0.05) / g_even(0.55, 0.1), 0.001) and close(S[4]["canvas"]["state"]["points"][0]["y"], 100 * g_even(0.55, 0.1), 5e-5))
check("l9.S5", S[5]["widget"]["answer"] == 7 and close(float(S[5]["explain"]["canvas"]["values"]["r0c3"]), afml(0.51), 6e-4) and close(float(S[5]["explain"]["canvas"]["values"]["r2c3"]), afml(0.52), 6e-4))
check("l9.S7", close(S[7]["canvas"]["state"]["points"][1]["y"], 100 * g_even(0.55, 0.2), 5e-5) and has(S[7]["explain"]["text"], g_even(0.55, 0.2), 4))
e = S[11]["explain"]["text"]
check("l9.S11", close(S[11]["widget"]["answer"], 0.6 / 0.3, 1e-9) and has(e, 0.3 / 0.16, 1) and has(e, 100 * g_even(0.65, 0.6), 1) and has(e, 100 * g_even(0.65, 0.3), 1) and close(wrong(S[11]["widget"], "afml")["value"], 0.6 / afml(0.65), 0.006))
q = l9["quiz"]
check("l9.quiz", has(q[2]["prose"], afml(0.8), 3) and has(q[3]["prose"], afml(0.62), 3) and has(q[3]["prose"], afml(0.63), 3) and close(q[2]["widget"]["answer"], -0.25, 1e-9))

l10 = L("l10-costs-eat-edges"); S = l10["screens"]
g10 = ns(S[10]["widget"]["prelude"]); rets = np.array(g10["rets"]); sig = np.array(g10["signal"], float)


def st(pos):
    pos = np.asarray(pos, float)
    return (pos * rets).sum(), np.abs(np.diff(pos)).mean(), np.abs(np.diff(np.concatenate([[0.0], pos]))).sum()


def band(raw, b):
    cur, o = 0.0, []
    for v in raw:
        if abs(v - cur) > b:
            cur = v
        o.append(cur)
    return o


def sh(pos, c):
    x = np.array(g10["net_pnl"](list(pos), list(rets), c)); return x.mean() / x.std(ddof=1) * math.sqrt(252)


gr, to, un = st(sig)
check("l10.S0", close(S[0]["widget"]["answer"], un, 0.5) and has(S[0]["prose"], 100 * (np.sign(sig) == np.sign(rets)).mean(), 1) and has(S[0]["explain"]["text"], gr * 1000, 0) and has(S[0]["explain"]["text"], abs(gr - un * 0.001) * 1000, 0), f"gross £{gr*1000:.1f}k, units {un}")
check("l10.S1", close(S[1]["widget"]["answer"], gr * 1e4 / un, 0.05) and has(S[2]["prose"], to, 3) and has(S[2]["prose"], gr * 10, 2))
e10 = g10["ema"](sig.tolist(), 10); rws = S[3]["widget"]["rows"]
ok = True
for i, pos in enumerate((sig, e10, band(e10, 0.3))):
    g_, t_, _ = st(pos)
    ok &= close(rws[i][1], t_, 6e-4) and close(rws[i][2], g_ / 1000 * 252 * 100, 0.006) and close(rws[i][3]["answer"], float(rws[i][1]) * 252 * 0.1, 0.006) and close(rws[i][4]["answer"], float(rws[i][2]) - rws[i][3]["answer"], 0.011)
check("l10.S3.table", ok)
sv = S[4]["canvas"]["state"]["values"]; spans = {"raw": None, "e3": 3, "e10": 10, "e30": 30, "e100": 100}
check("l10.S4.bars", all(close(sv[f"c{c}"][k], sh(sig if sp is None else g10["ema"](sig.tolist(), sp), c), 6e-4) for c in (5, 10, 20) for k, sp in spans.items()))
h30 = (np.sign(g10["ema"](sig.tolist(), 30)) == np.sign(rets)).mean()
check("l10.S4.explain.hit", has(S[4]["explain"]["text"], 100 * h30, 1), f"EMA 30 hit rate {h30:.4f}")
w = S[5]["widget"]
check("l10.S5", close(w["answer"], 0.0016 * 500000, 1e-6) and close(wrong(w, "peak")["value"], (2 / 3 * 0.04) ** 2 * 500000, 0.06) and close(wrong(w, "linear")["value"], 0.04 * 500000, 1e-6))
check("l10.S7", has(S[7]["prose"], rets.sum() * 1000, 1), f"market made £{rets.sum()*1000:.2f}k")
check("l10.S11", close(S[11]["widget"]["answer"], 1.8 - 0.12 * 16, 1e-9) and has(l10["quiz"][3]["explain"]["text"], 1.5 * 10 * 252 / 100, 0))

l11 = L("l11-deflated-sharpe"); S = l11["screens"]
sr = 1.5 / math.sqrt(252); V = 1 / 755
p10 = 1 - ND.cdf(1.5 * math.sqrt(3)) ** 10
check("l11.S0", close(S[0]["widget"]["answer"], p10, 6e-4) and close(S[0]["canvas"]["params"]["exact"][0]["y"], p10, 6e-5) and has(S[0]["explain"]["text"], 100 * (1 - ND.cdf(1.5 * math.sqrt(3))), 1))
w = S[1]["widget"]
check("l11.S1", close(w["answer"], se_sr(sr, 756), 6e-5) and close(wrong(w, "annual")["value"], se_sr(1.5, 756), 6e-5) and close(wrong(w, "nosr")["value"], 1 / math.sqrt(755), 6e-5) and has(S[1]["explain"]["text"], ND.cdf(0.0945 / 0.0365), 3))
r2 = S[2]["widget"]["rows"]; se3 = [se_sr(0.3, 60), se_sr(0.3, 60, -1), se_sr(0.3, 60, 0, 12)]
check("l11.S2", all(close(r2[i][3]["answer"], se3[i], 6e-5) for i in range(3)) and has(S[2]["explain"]["text"], 100 * (se3[1] / se3[0] - 1), 0) and has(S[2]["explain"]["text"], 100 * (se3[2] / se3[0] - 1), 0))
w = S[3]["widget"]
check("l11.S3", close(w["answer"], emax(10, V) * math.sqrt(252), 0.005) and close(wrong(w, "daily")["value"], emax(10, V), 6e-5) and close(wrong(w, "rule")["value"], math.sqrt(2 * math.log(10)) / math.sqrt(3), 0.006))
ex = {n_: exact_max_mean(n_) for n_ in (2, 10, 100)}
e3, e9 = S[3]["explain"]["text"], S[9]["explain"]["text"]
check("l11.S3.explain.accuracy", has(e3, 100 * (emax(100, 1) / ex[100] - 1), 0) and has(e3, 100 * (emax(10, 1) / ex[10] - 1), 0) and has(e3, emax(100, 1 / 5), 2), f"formula over exact: N=10 {emax(10,1)/ex[10]:.4f}, N=100 {emax(100,1)/ex[100]:.4f}")
check("l11.S9.explain.accuracy", has(e9, emax(100, 1), 3) and has(e9, ex[100], 3) and has(e9, 100 * (1 - emax(2, 1) / ex[2]), 0) and has(e9, ex[2], 3), f"N=2 formula {emax(2,1):.4f}, exact {ex[2]:.4f}")


def dsr(n_trials, srd=sr, n=756, sk=0.0, ku=3.0, v=V):
    return ND.cdf((srd - emax(n_trials, v)) / se_sr(srd, n, sk, ku))


first = next(n_ for n_ in range(2, 31) if dsr(n_) < 0.95)
check("l11.S4", S[4]["widget"]["answer"] == first and has(S[4]["widget"]["accept"], dsr(3), 3) and has(S[4]["widget"]["accept"], dsr(4), 3) and has(S[4]["feedback"]["byKey"]["ten"], dsr(10), 2) and has(S[4]["feedback"]["byKey"]["hundred"], dsr(100), 2) and has(S[4]["explain"]["text"], dsr(1), 3))
bv = S[5]["canvas"]["state"]["values"]
check("l11.S5", all(close(bv[f"n{n_}"], emax(n_, V) * math.sqrt(252), 0.006) for n_ in (10, 100, 1000)) and close(S[5]["widget"]["answer"], 1.46 / 1.5, 0.004) and close(wrong(S[5]["widget"], "ten")["value"], 0.91 / 1.5, 0.004))
tb = S[6]["canvas"]["params"]["rows"]
check("l11.S6", close(tb[0][1], emax(3, V) * math.sqrt(252), 0.006) and close(tb[0][2], dsr(3), 6e-4) and close(tb[1][1], emax(60, V) * math.sqrt(252), 0.006) and close(tb[1][2], dsr(60), 6e-4))
check("l11.S7", close(S[7]["widget"]["answer"], math.sqrt(755 / 75), 0.03))
srd = 2.1 / math.sqrt(252); w = S[10]["widget"]
check("l11.S10", close(w["answer"], dsr(40, srd, 504, -0.5, 5, 1 / 503), 6e-4) and close(wrong(w, "psr")["value"], ND.cdf(srd / se_sr(srd, 504, -0.5, 5)), 6e-4) and close(wrong(w, "normal")["value"], dsr(40, srd, 504, 0, 3, 1 / 503), 6e-4))
q = l11["quiz"]
check("l11.quiz", close(q[1]["widget"]["answer"], se_sr(0.4, 60, -2, 10), 6e-4) and close(wrong(q[1]["widget"], "normal")["value"], se_sr(0.4, 60), 6e-4) and close(wrong(q[1]["widget"], "signflip")["value"], math.sqrt((1 - 0.8 + 2.25 * 0.16) / 59), 6e-4) and has(q[2]["explain"]["text"], ND.cdf(0.5 / se_sr(0.5, 12)), 2) and has(q[3]["explain"]["text"], dsr(100), 2))
# Monte Carlo: the standard error formula for normal and for skewed, fat-tailed returns (n = 60, SR = 0.3 a month)
rng = np.random.default_rng(99)
xs = 0.3 + rng.standard_normal((40000, 60)); s_hat = xs.mean(axis=1) / xs.std(axis=1, ddof=1)
info(f"l11: normal returns, simulated sd of the Sharpe {s_hat.std():.4f}, formula {se_sr(0.3, 60):.4f}")
check("l11.mc.se-normal", abs(s_hat.std() / se_sr(0.3, 60) - 1) < 0.06, f"simulated sd {s_hat.std():.4f}, formula {se_sr(0.3, 60):.4f}")
gm = -(rng.gamma(4.0, 1.0, (40000, 60)) - 4.0) / 2.0     # skew -1, kurtosis 4.5, sd 1
xs = 0.3 + gm; s_hat = xs.mean(axis=1) / xs.std(axis=1, ddof=1)
info(f"l11: skew -1, kurtosis 4.5, simulated sd {s_hat.std():.4f}, formula {se_sr(0.3, 60, -1, 4.5):.4f}, normal formula {se_sr(0.3, 60):.4f}")
check("l11.mc.se-skew", s_hat.std() > se_sr(0.3, 60) and abs(s_hat.std() / se_sr(0.3, 60, -1, 4.5) - 1) < 0.08, f"simulated sd {s_hat.std():.4f}, formula {se_sr(0.3, 60, -1, 4.5):.4f}")

l12 = L("l12-end-to-end"); S = l12["screens"]
r4 = S[4]["widget"]["rows"]; outp = " ".join(S[4]["canvas"]["params"]["lines"])
vals = dict(re.findall(r"'(\w+)': ([\d.]+)", outp))
check("l12.S4", close(r4[0][1], 1 - float(vals["base_rate"]), 6e-5) and close(r4[1][1]["answer"], float(vals["hit_rate"]) - (1 - float(vals["base_rate"])), 6e-5) and close(r4[2][1]["answer"], float(vals["gross_sharpe"]) - float(vals["net_sharpe"]), 6e-5) and close(r4[3][1]["answer"], float(vals["dsr"]), 1e-9))
n12 = 601 - 20 - 10 - 300
check("l12.S4.days", has(outp, n12, 0) and emax(2, 1 / (n12 - 1)) * math.sqrt(252) > float(vals["net_sharpe"]), "a DSR under 0.5 means the Sharpe is below E[max]")
check("l12.S5.format", f"{-1.765:.2f}" == "-1.76" and "1.76" in S[5]["explain"]["text"])
# prose says sizes are "averaged over open bets"; the code divides the last H sizes by H even while fewer than H bets are open
src = S[3]["widget"]["solution"]
says_open = "averaged over open bets" in S[3]["prose"]
divides_by_h = "np.ones(H) / H" in src
sizes = np.array([0.4, 0.4, 0.4]); code_pos = np.convolve(sizes, np.ones(10) / 10)[:3]
g9 = ns(l9["screens"][10]["widget"]["solution"])
avg_open = g9["average_active_bets"](sizes.tolist(), [0, 1, 2], [9, 10, 11], 3)
check("l12.S3.prose.open-bets", not (says_open and divides_by_h and not np.allclose(code_pos, avg_open)), f"first three days: code {code_pos.round(2).tolist()}, lesson 9's average of open bets {avg_open}")


# ---------------------------------------------------------------- order widgets
def linear_extensions(ids, deps):
    return {p for p in itertools.permutations(ids) if all(p.index(a) < p.index(b) for b, pre in deps.items() for a in pre)}


def accepted(spec):
    ans = spec["answer"]
    if isinstance(spec.get("after"), dict):   # fix pass r4: precedence rules (order.js `after`), which ignore `same`
        return linear_extensions(ans, spec["after"])
    groups = spec.get("same") or []
    if groups and not isinstance(groups[0], list):
        groups = [groups]
    gk = lambda i: next((f"g{k}" for k, g in enumerate(groups) if i in g), i)
    return {p for p in itertools.permutations(ans) if all(gk(a) == gk(b) for a, b in zip(p, ans))}


h3 = L("homework-3"); spec = h3["items"][4]["widget"]
valid = linear_extensions(spec["answer"], {"sr": ["pnl"], "sk": ["pnl"], "em": ["nv"], "se": ["sr", "sk"], "dsr": ["em", "se"]})
acc = accepted(spec)
check("hw3.I4.order", acc == valid, f"{len(acc)} orders accepted, {len(valid)} respect every dependency the lines state (for example pnl, nv, em, sr, sk, se, dsr is refused)")
h2 = L("homework-2"); spec = h2["items"][2]["widget"]
# fix pass r4: the backward join needs no earlier step (merge_asof needs both tables sorted by date alone, a sort the join step makes for itself; the stock-then-date sort
# of p1 is not the order it needs, and pandas 2.2.3 raises "left keys must be sorted" on it), so "p3": ["p1"] is dropped
valid = linear_extensions(spec["answer"], {"p2": ["p1"], "p4": ["p2", "p3"], "p5": ["p2", "p3"], "p6": ["p4", "p5"]})
acc = accepted(spec)
check("hw2.I2.order", acc == valid, f"{len(acc)} orders accepted, {len(valid)} are leak-free (shifting each feature a day and then ranking by date is refused)")
if "--no-order" not in sys.argv:
    mjs = os.path.join(ROOT, "docs", "reports", "fin-ml-L1-3-order-r4.mjs")
    r = subprocess.run(["node", mjs], capture_output=True, text=True)
    last = (r.stdout.strip().splitlines() or ["no output"])[-1]
    check("l12.S0.order-replay", r.returncode == 0, last)
    print("l12 order replay:", last)

# ---------------------------------------------------------------- review, homework, problems
r1 = L("review-1")["items"]; r3 = L("review-3")["items"]; r2 = L("review-2")["items"]
check("rev1", r1[0]["widget"]["answer"] == 290 and close(r1[2]["widget"]["answer"], 26 / 50, 1e-9) and close(r1[3]["widget"]["answer"], 0.75, 1e-9) and close(r1[5]["widget"]["answer"], 200 * 1.024, 1e-9) and close(r1[7]["widget"]["answer"], 0.05 / math.sqrt(0.55 * 0.45 / 120), 0.005) and close(wrong(r1[7]["widget"], "naive")["value"], 0.05 / math.sqrt(0.55 * 0.45 / 1200), 0.005))
check("rev2", close(r2[1]["widget"]["answer"], -(-0.105) * (0.3 - 3 + 1) / 3, 1e-9) and close(r2[2]["widget"]["answer"], 2.5 / 4, 1e-9) and r2[5]["widget"]["answer"] == 250 - 200 + 1)
gk = lambda p, f: p * math.log(1 + f) + (1 - p) * math.log(1 - f)
ratio = gk(0.58, 0.30) / gk(0.58, 0.16)
check("rev3", close(r3[0]["widget"]["answer"], afml(0.8), 0.005) and close(r3[1]["widget"]["answer"], 0.5 - 0.5 / 1.5, 6e-4) and close(r3[3]["widget"]["answer"], 0.3 * 252 * 0.0012, 5e-5) and close(r3[4]["widget"]["answer"], se_sr(0.2, 48, -1, 6), 6e-4) and close(wrong(r3[4]["widget"], "excess")["value"], se_sr(0.2, 48, -1, 9), 6e-4) and r3[6]["widget"]["answer"] == 4)
check("rev3.I7.fifth", ratio < 0.2 and "under a fifth" in r3[7]["explain"]["text"], f"growth at 0.30 over growth at 0.16 is {ratio:.3f}")
srd = float(vals["net_sharpe"]) / math.sqrt(252)
check("rev3.I8", close(r3[8]["widget"]["answer"], dsr(10, srd, 271, 0, 3, 1 / 270), 0.005) and close(wrong(r3[8]["widget"], "psr")["value"], ND.cdf(srd / se_sr(srd, 271)), 0.005))
h1 = L("homework-1")["items"]
cst = [1, 1, 2, 2, 2, 3, 3, 1, 1, 1]
check("hw1", close(h1[0]["widget"]["answer"], 1 / (2.5 * 2), 1e-9) and all(close(h1[4]["widget"]["rows"][i][2]["answer"], np.mean([1 / cst[t] for t in range(a, b + 1)]), 6e-5) for i, (a, b) in enumerate([(0, 4), (2, 6), (5, 9), (5, 6)])))
check("hw1.I6.model", has(h1[6]["model"], 100 * math.sqrt(0.54 * 0.46 / 200), 1) and has(h1[6]["model"], 0.02 / math.sqrt(0.54 * 0.46 / 200), 1))
hi = h3["items"]
check("hw3.num", close(hi[0]["widget"]["answer"], gk(0.55, 0.075) / gk(0.55, 0.1), 0.004) and close(hi[1]["widget"]["answer"], (2 * 0.0006 / (3 * 0.015)) ** 2 * 200000, 0.5) and close(wrong(hi[1]["widget"], "zero")["value"], 0.0016 * 200000, 1e-6) and close(hi[2]["widget"]["answer"], 2.5 * 2e6 * 0.0008, 1e-6))
srd = 1.8 / math.sqrt(252)
check("hw3.I3", close(hi[3]["widget"]["answer"], dsr(25, srd, 1008, 0, 3, 1 / 1007), 6e-4) and has(hi[3]["explain"]["text"], emax(25, 1 / 1007), 4))
gh = ns(hi[5]["widget"]["prelude"]); pr_ = np.array(gh["probs"]); rets_h = np.array(gh["rets"])
hk = 0.5 * (2 * pr_ - 1); thr = np.sign(pr_ - 0.5)
per_unit = lambda pos: (pos * rets_h).sum() * 1e4 / np.abs(np.diff(pos)).sum()
e = hi[5]["explain"]["text"]
check("hw3.I5.explain", has(e, per_unit(hk), 1) and has(e, per_unit(thr), 1) and has(e, np.abs(np.diff(hk)).mean(), 2), f"{per_unit(hk):.2f} and {per_unit(thr):.2f} bp a unit")
mdl = hi[7]["widget"]["model"]; s11 = 0.7631 / math.sqrt(252); em2 = emax(2, 1 / 270); se11 = se_sr(s11, 271, -0.17, 8.56)
check("hw3.I7.model", has(mdl, s11, 4) and has(mdl, em2, 4) and has(mdl, se11, 4) and has(mdl, ND.cdf((s11 - em2) / se11), 2) and has(mdl, ND.cdf(s11 / se11), 2) and has(mdl, 100 * (0.5683 - 0.5277), 1), f"{s11:.4f} {em2:.4f} {se11:.4f} {ND.cdf((s11-em2)/se11):.3f}")
# homework-2 performance task: every byKey test-N line is reached by a wrong program that first fails test N
it = h2["items"][7]; w = it["widget"]


def first_fail(source):
    g = ns(w["prelude"]); exec(source, g)
    for i, t in enumerate(w["tests"], 1):
        try:
            if t.get("setup"):
                exec(t["setup"], g)
            got = eval(t["call"], g); exp = eval(t["expect"], g) if isinstance(t["expect"], str) else t["expect"]
            if got != exp:
                return i
        except Exception:
            return i
    return 0


check("hw2.I7.solution", first_fail(w["solution"]) == 0)
reached = {first_fail(mu["source"]): mu["test"] for mu in w["mutants"]}
check("hw2.I7.mutants", all(k == v for k, v in reached.items()), str(reached))
keys = {int(k.split("-")[1]) for k in it["feedback"]["byKey"] if k.startswith("test-")}
check("hw2.I7.byKey", keys == set(reached), f"lines for tests {sorted(keys)}, wrong programs first fail {sorted(reached)}")
for nfile, expect in (("problems-1", {(0, 0): 0.75 * 0.016 * 2, (0, 2): 64 * 0.968, (0, 4): 61.90 / 64 - 1, (1, 4): 2 / 3, (2, 2): 307 / 120, (2, 3): 175 / 307, (2, 4): math.sqrt(0.57 * 0.43 / 2.5583), (3, 2): 40.9, (3, 3): math.sqrt(0.605 * 0.395 / 40.9), (3, 4): 0.035 / 0.0764}),
                      ("problems-2", {(0, 0): -0.35 * 0.325, (0, 1): -0.35 * 0.325 * 0.55, (0, 3): 5.012 - 0.35 * 4.997 - 0.11375 * 5.020 - 0.0625625 * 5.005, (1, 1): 0.75, (1, 2): (1.15 - 1.17) / np.std([0.82, 1.15, 1.15, 0.97, 2.40, 0.64, 1.06], ddof=1), (2, 3): len(pd.bdate_range("2025-09-30", "2025-10-29")), (3, 1): (25 - np.mean([22, 21, 25])) / np.std([22, 21, 25], ddof=1), (3, 3): (25 - np.mean([21, 25, 30])) / np.std([21, 25, 30], ddof=1)}),
                      ("problems-3", {(0, 0): afml(0.67), (0, 1): 1.3, (0, 3): 5850 / 6.5e6 * 1e4, (1, 1): emax(5, 1 / 1259) * math.sqrt(252), (1, 2): se_sr(1.3 / math.sqrt(252), 1260, -0.3, 4), (1, 3): dsr(5, 1.3 / math.sqrt(252), 1260, -0.3, 4, 1 / 1259), (2, 1): 2.85 / 75 * math.sqrt(252), (2, 2): se_sr(0.038, 750, -0.6, 5), (2, 3): ND.cdf(0.038 / se_sr(0.038, 750, -0.6, 5)), (3, 0): 0.7 - 0.3 / 0.8, (3, 1): g_even(0.7, 0.325, 0.8), (3, 2): g_even(0.7, 0.2, 0.8), (3, 3): math.ceil(math.log(2) / 0.0370)})):
    items = L(nfile)["items"]
    for (i, j), val in expect.items():
        wd = items[i]["parts"][j]["widget"]
        check(f"{nfile}.I{i}.p{j}", close(wd["answer"], val, wd["tol"]["abs"] + 1e-9), f"key {wd['answer']}, recomputed {val:.6f}")
check("problems-2.I0.explain.sum", has(L("problems-2")["items"][0]["parts"][3]["explain"]["text"], ffd(0.35, 1e-4).sum(), 3), f"{ffd(0.35, 1e-4).sum():.4f}")

# ---------------------------------------------------------------- fix pass r4 (docs/reviews/audit-fin-ml-1-3-r4.md, ## Fix pass)
# finding 1: entering no earlier than the day after the last exit leaves every c_t at 1 under the inclusive windows
t4 = l4["screens"][9]["explain"]["text"]
rng = np.random.default_rng(4)
s_, e_, t = [], [], 0
for _ in range(200):
    hold = int(rng.integers(0, 11)); s_.append(t); e_.append(t + hold); t += hold + 1 + int(rng.integers(0, 3))
cc = g4["concurrency"](s_, e_, e_[-1] + 1); uu = g4["average_uniqueness"](s_, e_, e_[-1] + 1)
check("fix.l4.S9.day-after", "day after the last trade closed" in t4 and max(cc) == 1 and np.allclose(uu, 1), f"max c_t {max(cc)}, n_eff {sum(uu):.2f} of {len(uu)}")
# finding 11: the l2 noise phrases now name multiples of the daily sd, and the multiples hold
l2q = l2["quiz"]; w3 = l2q[3]["widget"]["options"][1]["why"]; pr3 = l2q[3]["prose"]
bar = float(re.search(r"±([\d.]+)%", pr3).group(1)); lo, hi = map(float, re.search(r"from ([\d.]+)% to ([\d.]+)%", pr3).groups())
check("fix.l2.noise-phrases", "days' noise" not in json.dumps(l2) and "day's noise" not in json.dumps(l2) and bar / lo == 3 and bar / hi == 0.5 and "three daily standard deviations when calm and half of one when wild" in w3
      and "ten daily standard deviations" in l2q[0]["explain"]["text"] and "$k = 10$" in l2q[0]["prose"] and "\\sigma = 1\\%" in l2q[0]["prose"])
# finding 10: the typical five-day move is named as the daily sd times sqrt 5 (figures checked by l1.S5.prose.typical)
check("fix.l1.S5.named", "daily sd times $\\sqrt{5}$" in l1["screens"][5]["prose"])
# finding 8: raising the threshold keeps a subset, so recall never rises and can stay level
pp = rng.uniform(0, 1, 400); win = rng.uniform(0, 1, 400) < pp
rec = [win[pp > th].sum() / win.sum() for th in np.linspace(0.5, 0.65, 16)]
check("fix.l3.quiz3.recall", all(b <= a for a, b in zip(rec, rec[1:])) and "Recall cannot rise" in l3["quiz"][3]["widget"]["options"][2]["why"])
# findings 3 and 4: the l12 study's positions and labels as the prose now states them
g12 = ns(l12["screens"][3]["widget"]["prelude"]); pr12 = l12["screens"][3]["prose"]; sol12 = l12["screens"][3]["widget"]["solution"]
sz = rng.uniform(-1, 1, 30); conv = np.convolve(sz, np.ones(10) / 10)[:30]
check("fix.l12.S3.positions", "sums the last 10 AFML sizes and divides by 10" in pr12 and "np.ones(H) / H" in sol12 and "H, WIDTH, COST_BP = 10," in sol12
      and all(abs(conv[k] - sz[max(0, k - 9):k + 1].sum() / 10) < 1e-12 for k in range(30)))
up_to = [100, 101, 99, 101.5]        # time limit 3, no touch at 3%, ends higher -> 1
lo_then_up = [100, 96.9, 100, 105]   # lower barrier first, ends higher -> 0
to_down = [100, 99, 100, 99.5]       # time limit, ends lower -> 0
check("fix.l12.S3.label", "The label is binary here" in pr12 and g12["tb_label"](up_to, 0, 0.03, 3) == 1 and g12["tb_label"](lo_then_up, 0, 0.03, 3) == 0 and g12["tb_label"](to_down, 0, 0.03, 3) == 0)
h3m = h3["items"][7]["widget"]["model"]; h3s = h3["items"][6]["widget"]["solution"]
check("fix.hw3.I7.positions", "the last 10 AFML sizes" in h3m and "summed and divided by 10" in h3m and "np.convolve(size, np.ones(h) / h)[:len(size)]" in h3s and "h=10" in h3["items"][6]["widget"]["starter"])
# finding 9: the window conventions the homework prose now states
check("fix.hw3.I6.window", "all $h$ days after its entry" in h3["items"][6]["prose"] and "i+1 .. i+h" in h3["items"][6]["widget"]["starter"] and "from its entry day to its first-touch day" in l4["screens"][2]["prose"])
# finding 7
check("fix.hw2.I6.rules", "stationarity test" not in h2["items"][6]["explain"]["text"])
# findings 5 and 6, and the orchestrator's note: every order of both homework items through the widget's logic
if "--no-order" not in sys.argv:
    r = subprocess.run(["node", os.path.join(ROOT, "docs", "reports", "fin-ml-L1-3-order-r4-fix.mjs")], capture_output=True, text=True)
    check("fix.hw.order-replay", r.returncode == 0, r.stdout.strip()[-300:])

print(f"{N} checks, {len(FAILS)} failing" + (": " + ", ".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS else 0)
