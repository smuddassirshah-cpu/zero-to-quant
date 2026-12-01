#!/usr/bin/env python
"""Concept checks for alpha levels 1 to 3 (blind audit, round 1, base 8585b9b).

Every check reads the lesson JSON (the string or value at its path) and tests it. Functions under test are the
lessons' own solutions, exec'd from the JSON. Three parts:
  A  deterministic reads and the lesson's seed (2310)
  B  Monte Carlo on fresh seeds 1..N (default 60, fixed) for every keyed or explained claim about a signal
  C  mutants through the page grader under Pyodide (tools/code-runner.mjs), only with --local-cdn <pkgs>
A check that fails because the content is wrong stays failing: it is a finding of docs/reviews/audit-alpha-1-3.md.
Fix pass (round 1): part C names each mutant's test after the byKey line it now belongs to (lines moved to the test
their mistake first fails); B1b, B6b and B12b check the fresh-seed wording the fix wrote.
Prints one line per failure and one count line. Exit 0 only when every check passes.

    python docs/reports/alpha-L1-3-concepts.py [--seeds 60] [--local-cdn <pkgs>]
"""
import argparse, json, math, os, re, subprocess, sys, tempfile, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
APP = os.path.join(ROOT, "app"); C = os.path.join(APP, "content", "courses", "alpha")
ap = argparse.ArgumentParser(); ap.add_argument("--seeds", type=int, default=60); ap.add_argument("--local-cdn", default=os.environ.get("ZQ_LOCAL_CDN"))
A = ap.parse_args()
_cache = {}
def J(f):
    if f not in _cache: _cache[f] = json.load(open(os.path.join(C, f + ".json")))
    return _cache[f]
def at(f, path):
    o = J(f)
    for k in re.findall(r"[^.\[\]]+", path): o = o[int(k)] if k.isdigit() else o[k]
    return o
def nums(s): return [float(x.replace(",", "").replace("−", "-")) for x in re.findall(r"[-−]?\d[\d,]*\.?\d*", s)]
N = [0, 0]
def check(cid, ok, detail):
    N[0] += 1
    if not ok: N[1] += 1; print(f"FAIL {cid}: {detail}")
L1, L2, L3, L4 = "l1-choosing-a-universe", "l2-splits-and-dividends", "l3-including-the-dead", "l4-returns-panel"
L5, L6, L7, L8 = "l5-momentum-signal", "l6-reversal-signal", "l7-ranks-and-z", "l8-neutralising"
L9, L10, L11, L12 = "l9-information-coefficient", "l10-decay", "l11-quintiles", "l12-combining"
H1, H2, H3, R3 = "homework-1", "homework-2", "homework-3", "review-3"

# ---------- the lessons' own code ----------
G = {"np": np, "pd": pd, "warnings": warnings}
exec(at(L1, "screens[6].widget.prelude"), G)
for f, i in [(L1, 6), (L1, 7), (L2, 6), (L4, 6), (L5, 4), (L6, 4), (L7, 5), (L8, 3), (L8, 5), (L9, 3), (L9, 5), (L10, 4), (L10, 6), (L11, 3), (L11, 6), (L12, 4)]:
    exec(at(f, f"screens[{i}].widget.solution"), G)
exec(at(H1, "items[0].widget.solution"), G)
make_panel, forward_returns, momentum_12_1, reversal_5d, rank_ic, ic_summary = (G[k] for k in ["make_panel", "forward_returns", "momentum_12_1", "reversal_5d", "rank_ic", "ic_summary"])
demean_by_group, neutralise, quantile_returns, spread_stats, combine, ic_by_horizon = (G[k] for k in ["demean_by_group", "neutralise", "quantile_returns", "spread_stats", "combine", "ic_by_horizon"])

# ---------- A. deterministic reads and the lesson's seed ----------
toy = G["toy"]; i3 = toy["listed"].index.get_loc(pd.Timestamp("2019-05-03"))
rows = at(L1, "screens[2].canvas.params.rows")
for r in rows:
    true = int(toy["listed"][r[0]].iloc[:i3 + 1].sum())
    check(f"A1 l1 s2 days traded {r[0]}", int(r[2]) == true, f"the table prints {r[2]} days traded for {r[0]} on 3 May 2019; toy_panel() has {true} (3 May is row {i3})")
P = make_panel(); ret = P["ret"]; listed = P["listed"]
pc = P["raw_close"].pct_change(); big = pc < -0.4; lastday = listed & ~listed.shift(-1, fill_value=True)
t = at(L2, "screens[7].explain.text"); n3 = nums(t)[:4]
check("A2 l2 s7 drops", [int(big.sum().sum()), int((big & lastday).sum().sum()), int((big & (P["split"] > 1)).sum().sum())] == [int(n3[0]), int(n3[2]), int(n3[3])], f"34/20/14 expected from the panel, text has {n3}")
check("A3 l4 s5 long rows", int(ret.notna().sum().sum()) == int(at(L4, "quiz[3].widget.answer")), "non-NaN cells of ret differ from the key")
um = G["universe_mask"](P); sz = um.sum(axis=1); late = listed.columns[~listed.iloc[0]]
model = at(H1, "items[6].widget.model")
facts = {"110 shares": int((P["dividend"] > 0).any().sum()) == 110, "14 splits": int(((P["split"] > 1) & listed).sum().sum()) == 14,
         "165 to 180": (int(sz.iloc[59:].min()), int(sz.max())) == (165, 180), "S073": not um["S073"].any() and abs(P["adv_gbp"]["S073"] / 1e6 - 3.3) < 0.05,
         "19 join": sum(um[c].any() and um[c].values.argmax() - listed[c].values.argmax() == 59 for c in late) == 19}
for k, ok in facts.items(): check(f"A4 h1 model {k}", ok and k.split()[0] in model, f"the model paragraph's '{k}' does not match make_panel()")
cp = G["clean_panel"](P["raw_close"], P["split"], P["dividend"], listed, 5e6, P["adv_gbp"]); e = at(H1, "items[0].explain.text")
check("A5 h1 clean_panel", "207,419" in e and int(cp.notna().sum().sum()) == 207419 and "9.58%" in e and round(float(cp.mean(axis=1).mean() * 252), 4) == 0.0958, "kept returns or mean a year differ")
# l10 s5: dates 63 rows apart that carry a 63-day forward return
f63 = forward_returns(ret, 63); have = int(f63.iloc[::63].notna().any(axis=1).sum()); key = at(L10, "screens[5].widget.answer"); ex = at(L10, "screens[5].explain.text")
check("A6 l10 s5 non-overlapping 63-day dates", key == have or str(have) in ex, f"key {key} dates; only {have} rows of iloc[::63] have a full 63-day forward return, and the explanation does not give {have}")
# review-3 breakpoints: a decile study
it = at(R3, "items[5]"); dec = "decile" in it["prose"]
check("A7 r3 breakpoints explain", not (dec and "a fifth" in it["explain"]["text"]), "the item is a decile study but the explanation says every bucket holds a fifth of the shares")
check("A8 r3 breakpoints option", not (dec and "instead of its quintiles" in it["widget"]["options"][1]["text"]), "the item is a decile study but the option speaks of the whole sample's quintiles")
# l9 quiz 0: the 0.9 slip against the mistake its line names
q = at(L9, "quiz[0]"); w = [x for x in q["widget"]["wrong"] if x["id"] == "half"][0]; line = q["feedback"]["byKey"]["half"]
dens = {"n^3": 125, "n(n^2+1)": 130, "n^2(n^2-1)": 600, "n^2-1": 24, "n(n-1)": 20, "(n+1)(n^2-1)": 144}
from_den = any(abs(1 - 24 / d - w["value"]) < 1e-9 for d in dens.values()); from_num = abs(1 - 3 * 4 / 120 - w["value"]) < 1e-9
check("A9 l9 quiz0 slip 0.9", not ("denominator" in line and from_num and not from_den), "0.9 is 1 - 3*4/120 (a 3 for the 6); no wrong denominator gives it, yet the line says to check the denominator")
pts = pd.DataFrame(at(L9, "screens[4].canvas.params.points"), dtype=float); ex = nums(at(L9, "screens[4].explain.text"))
got = [pts[0][1:].corr(pts[1][1:]), pts[0][1:].rank().corr(pts[1][1:].rank()), pts[0].corr(pts[1]), pts[0].rank().corr(pts[1].rank())]
check("A10 l9 s4 takeover", all(abs(a - b) < 0.006 for a, b in zip(got, ex[:4])), f"computed {np.round(got, 3)} against text {ex[:4]}")
hf = pd.DataFrame([[3, 7, 1, 9, 4, 10, 2, 8, 5, 6], [8, 2, 6, 1, 10, 3, 9, 4, 7, 5], [1, 5, 9, 3, 7, 2, 10, 6, 4, 8], [6, 9, 2, 10, 1, 7, 3, 5, 8, 4]], index=pd.bdate_range("2024-03-04", periods=4), dtype=float) / 100
check("A11 l10 s6 hand frames", "−0.64" in at(L10, "screens[6].explain.text") and round(float(rank_ic(hf.shift(-1).shift(-1), hf).mean()), 2) == -0.64, "shift(-k) on the hand frames is not -0.64")
mom = momentum_12_1(ret); hz = ic_by_horizon(mom, ret, [1, 5, 21, 63], 1); why = nums(at(L10, "screens[7].widget.options[3].why"))
check("A12 l10 s7 t statistics", abs(hz["t"][63] - why[0]) < 0.006 and abs(hz["t"][1] - why[3]) < 0.006, f"t at 63 and 1 day are {hz['t'][63]}, {hz['t'][1]}")
# homework-3: Newey-West with L = h - 1 Bartlett lags against the true overlap variance (correlation 1 - k/h)
h, Lg = 21, 20; ratio = (1 + 2 * sum((1 - k / (Lg + 1)) * (1 - k / h) for k in range(1, Lg + 1))) / h
ex = at(H3, "items[5].explain.text")
check("A13 h3 Newey-West 'close to'", not ("close to the 2.76" in ex and ratio < 0.8), f"with 20 Bartlett lags the variance is {ratio:.2f} of the true overlap variance, so t is overstated {ratio ** -0.5:.2f} times (3.38 against 2.76); the text calls them close and names no shortfall")
check("A14 h3 overlap-9 'same correction'", not ("measures the same correction directly" in at(H3, "items[1].explain.text") and ratio < 0.8), "the Newey-West t with h - 1 lags corrects by about sqrt(2h/3), not sqrt(h)")
code = " ".join(at(L2, "screens[9].canvas.params.lines"))
check("A15 l2 s9 yfinance Dividends", not ('df["Dividends"]' in code and "actions=True" not in code), 'yf.download(..., auto_adjust=False) returns no "Dividends" column unless actions=True')
check("A16 l9 s6 fundamental law", abs(0.0334 * math.sqrt(185 * 12) - at(L9, "screens[6].widget.answer")) < 0.006, "IC sqrt(breadth) differs from the key")
check("A17 l12 s6 mix formula", abs((0.5 * 0.02 + 0.5 * 0.0242) / math.sqrt(0.5 + 0.5 * -0.019) - at(L12, "screens[6].widget.answer")) < 6e-5, "mix formula differs from the key")

# ---------- B. fresh seeds ----------
def one(seed):
    o = {}; p = make_panel(seed=seed); r = p["ret"]; Lg_ = np.log1p(r)
    T = list(range(252, 1238, 21)); W = list(range(0, 1260, 5))
    mo = momentum_12_1(r); f21 = forward_returns(r, 21); f5 = forward_returns(r, 5); rv = reversal_5d(r)
    ic = lambda s, f=f21, t=T: float(rank_ic(s.iloc[t], f.iloc[t]).mean())
    o["mom"] = ic(mo); o["neu"] = float(rank_ic(neutralise(mo.iloc[T], p["beta"], p["sector"]), f21.iloc[T]).mean()); o["sec"] = ic(demean_by_group(mo, p["sector"]))
    o["m120"] = ic(Lg_.rolling(252, min_periods=200).sum().where(r.notna()))
    for k in (1, 5, 21): o[f"rev{k}"] = ic(-Lg_.rolling(k, min_periods=k).sum(), f5, W)
    lag = [float(rank_ic(rv.shift(k), f5).mean()) for k in range(0, 5)]; o["lag"] = lag
    o["cross"] = next((k for k in range(1, 5) if lag[k] < lag[0] / 2), 9)
    o["momh"] = ic_by_horizon(mo, r, [1, 5, 21, 63], 1)["mean"].tolist(); o["revh"] = ic_by_horizon(rv, r, [1, 5, 21, 63], 1)["mean"].tolist()
    o["q5"] = spread_stats(quantile_returns(mo.iloc[T], f21.iloc[T]))["sharpe"]; o["q10"] = spread_stats(quantile_returns(mo.iloc[T], f21.iloc[T], 10))["sharpe"]
    mt = mo.iloc[T]; cuts = np.nanquantile(mt.values, [0.2, 0.4, 0.6, 0.8])
    b = pd.DataFrame(np.where(mt.notna(), np.searchsorted(cuts, mt.values) + 1, np.nan), index=mt.index, columns=mt.columns)
    ft = f21.iloc[T]; sp = (ft.where(b == 5).mean(axis=1) - ft.where(b == 1).mean(axis=1)).dropna(); o["qw"] = float(sp.mean() / sp.std() * np.sqrt(12))
    o["top"] = (int((b == 5).sum(axis=1).min()), int((b == 5).sum(axis=1).max()))
    o["rho"] = float(rank_ic(mo.iloc[W], rv.iloc[W], 3).mean()); o["momw"] = ic(mo, f5, W); o["revw"] = ic(rv, f5, W); o["mix"] = ic(combine([mo, rv], [0.5, 0.5]), f5, W)
    alive = p["listed"].iloc[-1]
    def tb(cols): qq = quantile_returns(mo.loc[:, cols].iloc[T], f21.loc[:, cols].iloc[T]).mean() * 12; return float(qq[5]), float(qq[1])
    o["all"] = tb(r.columns); o["surv"] = tb(r.columns[alive.values])
    past5 = Lg_.rolling(5, min_periods=5).sum(); fb = (1 + r).rolling(5).apply(np.prod, raw=True).shift(-4) - 1
    o["leak"] = (float(rank_ic(past5.iloc[W], f5.iloc[W]).mean()), float(rank_ic(past5.iloc[W], fb.iloc[W]).mean()))
    o["zcol"] = ic((rv - rv.mean()) / rv.std(), f5, W) - ic(rv, f5, W)
    mk = Lg_.mean(axis=1).rolling(231).sum().shift(21); cb = mo.iloc[T].corrwith(p["beta"], axis=1); o["cb"] = float(np.corrcoef(cb.values, mk.iloc[T].values)[0, 1])
    o["tr"] = ic_summary(rank_ic(mo, f21), 252)["t"] / ic_summary(rank_ic(mo.iloc[T], f21.iloc[T]), 12)["t"]
    return o
S = [one(s) for s in range(1, A.seeds + 1)]; n = len(S)
col = lambda k, i=None: np.array([x[k] if i is None else x[k][i] for x in S], float)
frac = lambda b: float(np.mean(b)); se = lambda x: float(x.std(ddof=1) / math.sqrt(len(x)))
HOLD = 0.8   # a claim about the panel "holds on fresh seeds" when it is true on at least four seeds in five
# l8 s7: the keyed effect of neutralising on the IC
key = [o for o in at(L8, "screens[7].widget.options") if o.get("correct")][0]; d = col("neu") - col("mom")
falls, rises = frac(d < 0), frac(d > 0); kt = key["text"].lower()
hedged = any(w in kt for w in ("chance", "luck", "this seed", "either way"))
claim = falls if "fall" in kt else rises if "rise" in kt else 1.0
check("B1 l8 s7 key: neutralising and the IC", hedged or claim >= HOLD, f"key '{key['text']}': on {n} fresh seeds the neutral IC is below the raw IC on {falls:.0%} and above on {rises:.0%} (mean change {d.mean():+.4f}, se {se(d):.4f}); the option marked wrong ('rises') is the commoner outcome")
k9 = [o for o in at(L8, "screens[9].widget.options") if o.get("correct")][0]["text"]
check("B2 l8 s9 key: 'at the cost of some IC'", "cost of some IC" not in k9 or falls >= HOLD, f"key '{k9}': the IC falls on only {falls:.0%} of fresh seeds")
for pth in ("screens[7].explain.text", "screens[7].feedback.correct", "screens[7].widget.options[2].why", "screens[9].explain.text"):
    t_ = at(L8, pth)
    check(f"B1b l8 {pth}: 'about as often'", "about as often" not in t_ or 0.3 <= falls <= 0.7, f"the IC falls on {falls:.0%} of fresh seeds")
check("B3 l8 s9 explain: 'trades IC for a cleaner bet'", "trades IC" not in at(L8, "screens[9].explain.text") or falls >= HOLD, f"neutralising lowers the IC on only {falls:.0%} of fresh seeds")
# l5 s6: skipping the month
d = col("mom") - col("m120")
check("B4 l5 s6 12-minus-1 above 12-minus-0", d.mean() > 2 * se(d) and frac(d > 0) > 0.6, f"mean gain {d.mean():+.4f} (se {se(d):.4f}), positive on {frac(d > 0):.0%}")
# l6 s3: five days is the best look-back of 1, 5, 21
best = frac((col("rev5") > col("rev1")) & (col("rev5") > col("rev21")))
check("B5 l6 s3 5-day look-back best", best >= HOLD, f"best on {best:.0%} of fresh seeds")
# l10: the lagged IC of reversal against the planted 0.8 a day
lag = np.array([x["lag"] for x in S]); ratio_k = lag.mean(axis=0) / lag.mean(axis=0)[0]; two = frac(col("cross") <= 2)
for cid, f, pth, phrase in [("B6 l10 s2 explain", L10, "screens[2].explain.text", "within two days"), ("B7 l10 s9 prose", L10, "screens[9].prose", "within two days"), ("B8 l12 s7 hint", L12, "screens[7].hints[1].text", "within two days")]:
    txt = at(f, pth); named = any(w in txt for w in ("On this seed", "on this seed", "On this panel", "on this panel"))
    check(cid + ": reversal's IC 'halves within two days'", phrase not in txt or named or two >= HOLD, f"the lagged IC is below half its lag-0 value by lag 2 on only {two:.0%} of {n} fresh seeds; mean IC ratio at lags 1 to 4 is {np.round(ratio_k[1:], 2).tolist()} against 0.8^k = [0.8, 0.64, 0.51, 0.41], so it halves at about lag 3, as planted")
for f_, pth, ph in [(L10, "screens[2].explain.text", "at about lag 3"), (L12, "screens[7].hints[1].text", "in about three days")]:
    check(f"B6b {f_} {pth}: '{ph}'", ph not in at(f_, pth) or (ratio_k[2] > 0.5 > ratio_k[4]), f"fresh-seed mean IC ratio at lags 2 and 4 is {ratio_k[2]:.2f}, {ratio_k[4]:.2f}: it does not cross half near lag 3")
check("B9 l10 s2 explain: 'related but not the same'", "not the same" not in at(L10, "screens[2].explain.text") or abs(ratio_k[3] - 0.512) > 0.1, f"fresh-seed mean ratio at lag 3 is {ratio_k[3]:.2f}, the planted 0.8^3 = 0.51: the measured decay is the planted one")
mh = np.array([x["momh"] for x in S]); rh = np.array([x["revh"] for x in S]); per = mh.mean(axis=0) / np.sqrt([1, 5, 21, 63])
check("B10 l10 s7 momentum IC/sqrt(h) flat", per.max() / per.min() < 1.3, f"mean IC/sqrt(h) by horizon {np.round(per, 4).tolist()}")
check("B11 l10 s0 momentum rises, reversal spent", frac(mh[:, 3] > mh[:, 1]) >= HOLD and frac(rh[:, 3] < rh[:, 1]) >= HOLD, f"momentum 63 > 5 on {frac(mh[:, 3] > mh[:, 1]):.0%}; reversal 63 < 5 on {frac(rh[:, 3] < rh[:, 1]):.0%}")
# l11
d = col("qw") - col("q5"); lower = frac(d < 0); txt = at(L11, "screens[7].explain.text")
check("B12b l11 s7 explain: 'only about half the time'", "about half the time" not in txt or 0.3 <= lower <= 0.7, f"whole-sample cut points give a lower Sharpe on {lower:.0%} of fresh seeds")
check("B12 l11 s7 explain: whole-sample cut points make 'the spread shrink'", "spread shrinks" not in txt or lower >= HOLD, f"whole-sample cut points give a lower spread Sharpe on only {lower:.0%} of {n} fresh seeds (mean change {d.mean():+.2f}, se {se(d):.2f}); the bucket swing is real (top bucket {col('top', 0).mean():.0f} to {col('top', 1).mean():.0f} shares on average)")
d = col("q10") - col("q5")
check("B13 l11 s6 deciles lower the Sharpe", d.mean() < 0 and frac(d < 0) > 0.5, f"mean change {d.mean():+.2f}, lower on {frac(d < 0):.0%}")
# l12
check("B14 l12 s0 momentum-reversal correlation near 0", float(np.abs(col("rho")).max()) < 0.05, f"largest |rho| {np.abs(col('rho')).max():.3f}")
pred = (0.5 * col("momw") + 0.5 * col("revw")) / np.sqrt(0.5 + 0.5 * col("rho"))
check("B15 l12 s5 mix formula against measured mixes", abs(float((pred - col("mix")).mean())) < 0.003, f"mean gap {float((pred - col('mix')).mean()):+.4f}")
# l3 s3, l4 s8, homework-2, l8 s4, l9 s7
a, s_ = np.array([x["all"] for x in S]), np.array([x["surv"] for x in S]); ch = (s_[:, 0] - s_[:, 1]) - (a[:, 0] - a[:, 1])
check("B16 l3 s3 survivors flatter both fifths, spread barely moves", frac(s_[:, 0] > a[:, 0]) >= 0.95 and frac(s_[:, 1] > a[:, 1]) >= 0.95 and abs(ch.mean()) < 0.005, f"spread change {ch.mean():+.4f}")
lk = np.array([x["leak"] for x in S])
check("B17 l4 s8 a shared day fakes a strong IC", frac(lk[:, 0] < 0) >= HOLD and float(lk[:, 1].min()) > 0.1, f"honest IC negative on {frac(lk[:, 0] < 0):.0%}, leaky IC at least {lk[:, 1].min():.3f}")
check("B18 h2 model: a per-share z-score pushes the IC up", frac(col("zcol") > 0) >= HOLD, f"up on {frac(col('zcol') > 0):.0%}")
check("B19 l8 s4 the beta tilt follows the market", frac(col("cb") > 0.3) >= HOLD, f"correlation above 0.3 on {frac(col('cb') > 0.3):.0%}")
tr = col("tr"); tr = tr[np.isfinite(tr)]
check("B20 l9 s7 daily t inflated about sqrt(21)", 3.5 < float(np.median(tr)) < 5.7, f"median ratio {np.median(tr):.2f}")

# ---------- C. mutants through the page grader ----------
# (id, file, screen or item, named byKey test or 0, [(old, new), ...]) applied to the widget's solution.
# named > 0: the mistake the byKey.test-<named> line describes, which must first fail that test; 0: a wrong program the tests must refuse.
MUTANTS = [
 ("l1s6-nocount", L1, 6, 1, [("& full & ", "& ")]),
 ("l1s6-nolisted", L1, 6, 6, [('p["listed"].loc[date] & full', "full")]),
 ("l1s6-rowcount-nolisted", L1, 6, 6, [("vol.count() == window", "len(vol) == window"), ('p["listed"].loc[date] & full', "full")]),
 ("l1s6-ahead-tail", L1, 6, 1, [(".loc[:date].tail(window)", ".tail(window)")]),
 ("l1s6-ahead-centre", L1, 6, 1, [("vol = daily_volume_gbp(p).loc[:date].tail(window)", "v0 = daily_volume_gbp(p); i0 = v0.index.get_loc(date); vol = v0.iloc[max(i0 - 29, 0):i0 + 31]")]),
 ("l1s6-ahead-wholemean", L1, 6, 2, [("vol.mean() >= min_adv_gbp", "daily_volume_gbp(p).mean() >= min_adv_gbp")]),
 ("l1s7-int", L1, 7, 2, [('return p["listed"] & (adv >= min_adv_gbp)', 'return (p["listed"] & (adv >= min_adv_gbp)).astype(int)')]),
 ("l1s7-wholemean", L1, 7, 1, [(".rolling(window, min_periods=window).mean()", ".mean()")]),
 ("l1s7-centre", L1, 7, 1, [("min_periods=window)", "min_periods=window, center=True)")]),
 ("l1s7-centre-up", L1, 7, 1, [("min_periods=window)", "min_periods=window, center=True)")]),
 ("l1s7-wholemean-fullwin", L1, 7, 1, [("return p", "adv = daily_volume_gbp(p).mean() + 0 * adv\n    return p")]),
 ("l1s7-minp1", L1, 7, 1, [("min_periods=window", "min_periods=1")]),
 ("l2s5-noshift", L2, 5, 1, [(".shift(-1, fill_value=1.0)", "")]),
 ("l2s5-cummax", L2, 5, 2, [("cumprod", "cummax")]),
 ("l2s6-div-per-old-share", L2, 6, 3, [("split * (raw_close + dividend) / raw_close.shift(1) - 1", "split * raw_close / raw_close.shift(1) - 1 + dividend / raw_close.shift(1)")]),
 ("l2s6-firstday-zero", L2, 6, 1, [("return split * (raw_close + dividend) / raw_close.shift(1) - 1", "r = split * (raw_close + dividend) / raw_close.shift(1) - 1\n    return r.where(raw_close.shift(1).notna() | raw_close.isna(), 0.0)")]),
 ("l2s6-bfill", L2, 6, 4, [("raw_close.shift(1)", "raw_close.bfill().shift(1)")]),
 ("l2s6-nosplit", L2, 6, 0, [("split * (", "(")]),
 ("l3s6-pooled", L3, 6, 1, [("ret.mean(axis=1).mean()", "ret.mean().mean()"), ("ret.loc[:, alive].mean(axis=1).mean()", "ret.loc[:, alive].mean().mean()")]),
 ("l3s6-npfloat", L3, 6, 5, [("round(float(everyone), 4)", "np.round(everyone, 4)"), ("round(float(survivors), 4)", "np.round(survivors, 4)")]),
 ("l3s7-wrong-return", L3, 7, 1, [("ret.loc[last, name]", "ret[name].dropna().iloc[-2]")]),
 ("l3s7-late-as-death", L3, 7, 1, [("not listed[name].iloc[-1]", "not listed[name].all()")]),
 ("l4s6-nan-propagates", L4, 6, 3, [("(1 + r.fillna(0.0))", "(1 + r)")]),
 ("l4s6-starts-today", L4, 6, 1, [("range(1, h + 1)", "range(0, h)")]),
 ("l4s6-rolling-shift", L4, 6, 1, [("    fwd = (growth - 1).where(seen)", "    fwd = (1 + ret.fillna(0.0)).rolling(h).apply(np.prod, raw=True).shift(-(h - 1)) - 1")]),
 ("l4s6-notail", L4, 6, 2, [("    fwd.iloc[max(len(ret) - h, 0):] = np.nan   # the window runs past the data\n", "")]),
 ("l4s6-tail-short", L4, 6, 2, [("len(ret) - h, 0", "len(ret) - h + 1, 0")]),
 ("l4s7-nosort", L4, 7, 1, [('long.sort_values(["date", "name"]).reset_index(drop=True)', "long.reset_index(drop=True)")]),
 ("l4s7-noreset", L4, 7, 3, [(".reset_index(drop=True)", "")]),
 ("h1c-shift-wrong-way", H1, 0, 1, [(".shift(1, fill_value=False)", ".shift(-1, fill_value=False)")]),
 ("h1c-drop-last-listed-day", H1, 0, 1, [("return total_return(raw_close, split, dividend).where(held)", "return total_return(raw_close, split, dividend).where(held & listed.shift(-1, fill_value=True))")]),
 ("h1c-frame-as-mean", H1, 0, 4, [('p["volume_gbp"] = adv_gbp ', 'p["adv_gbp"] = adv_gbp.mean() ')]),
 ("h1c-noshift", H1, 0, 1, [(".shift(1, fill_value=False)", "")]),
 ("h1t-enter-only", H1, 1, 1, [("((b & ~a).sum() + (a & ~b).sum())", "(b & ~a).sum()")]),
 ("h1t-noskip", H1, 1, 3, [("        if a.sum() == 0:\n            continue\n", "")]),
 ("h1t-noempty", H1, 1, 0, [(" if fr else 0.0", "")]),
 ("h1u-from-review-day", H1, 7, 2, [("close.index > d ", "close.index >= d"), ("close.index <= reviews[k + 1]", "close.index < reviews[k + 1]")]),
 ("h1u-nolisted", H1, 7, 2, [("return out & listed", "return out")]),
 ("h1u-partial-window", H1, 7, 1, [("min_periods=window", "min_periods=1")]),
 ("h1u-rank-on-shares", H1, 7, 1, [("gbp = close * shares", "gbp = shares")]),
 ("h1u-centred", H1, 7, 1, [("min_periods=window)", "min_periods=window, center=True)")]),
 ("h1u-same-month", H1, 7, 1, [("held = close.index > d ", "held = month == month[close.index.get_loc(d)]"), ("        if k + 1 < len(reviews):\n            held &= close.index <= reviews[k + 1]", "        held = np.asarray(held)")]),
 ("h1u-rank-on-close", H1, 7, 6, [("gbp = close * shares", "gbp = close")]),
 ("h1u-ties-keep-all", H1, 7, 8, [('s.sort_values(ascending=False, kind="mergesort").index[:n]', 's[s.rank(ascending=False, method="min") <= n].index')]),
 ("h1u-mean-product", H1, 7, 12, [("gbp.rolling(window, min_periods=window).mean()", "close.rolling(window, min_periods=window).mean() * shares.rolling(window, min_periods=window).mean()")]),
 ("h2m-noskip", H2, 7, 2, [("px.shift(skip)", "px")]),
 ("h2m-nolisted", H2, 7, 2, [("mom = mom.where(px.notna())", "pass")]),
 ("h2m-window-one-early", H2, 7, 2, [("px.shift(lookback)", "px.shift(lookback + 1)")]),
 ("h2m-ahead", H2, 7, 2, [("px.shift(skip)", "px.shift(-skip)")]),
 ("h2m-not-pct", H2, 7, 1, [("mom.rank(axis=1, pct=True)", "mom.rank(axis=1)")]),
 ("h2m-ties-min", H2, 7, 8, [("pct=True", 'pct=True, method="min"')]),
 ("l5s4-negshift", L5, 4, 0, [("total.shift(skip)", "total.shift(-skip)")]),
 ("l5s4-noskip", L5, 4, 0, [("total.shift(skip)", "total")]),
 ("l5s4-dead-share-keeps-signal", L5, 4, 0, [("mom.where(ret.notna())", "mom")]),
 ("l6s4-sign", L6, 4, 0, [("return -past5", "return past5")]),
 ("l6s4-ahead", L6, 4, 0, [("min_periods=5).sum()", "min_periods=5).sum().shift(-1)")]),
 ("l6s4-minp1", L6, 4, 0, [("min_periods=5", "min_periods=1")]),
 ("l6s6-raw-pearson", L6, 6, 0, [("a.corrwith(b, axis=1)", "signal.corrwith(prev, axis=1)")]),
 ("l7s4-pct", L7, 4, 0, [("r.sub(1).div(n - 1, axis=0) - 0.5", "r.div(n, axis=0) - 0.5")]),
 ("l7s5-columnwise", L7, 5, 0, [("signal.sub(mean, axis=0).div(sd, axis=0)", "(signal - signal.mean()) / signal.std()")]),
 ("l8s3-overall-mean", L8, 3, 0, [("signal.T.groupby(groups).transform('mean').T", "signal.mean(axis=1).values[:, None] + 0 * signal")]),
 ("l8s5-fitted", L8, 5, 0, [("y[ok] - X @ coef", "X @ coef")]),
 ("h2b-no-demean", H2, 0, 0, [("mean(ret * m) - mean(ret) * mean(m)", "mean(ret * m)"), ("mean(m * m) - mean(m) ** 2", "mean(m * m)")]),
 ("h2b-last-date-beta", H2, 0, 0, [("beta_t.loc[d]", "beta_t.iloc[-1]")]),
 ("h2w-pooled-quantiles", H2, 1, 0, [("return signal.clip(lo, hi, axis=0)", "return signal.clip(signal.stack().quantile(lower), signal.stack().quantile(upper))")]),
 ("l9s3-fwd-not-restricted", L9, 3, 0, [("b = fwd.where(both).rank(axis=1)", "b = fwd.rank(axis=1)")]),
 ("l9s3-pearson", L9, 3, 0, [("signal.where(both).rank(axis=1)", "signal.where(both)"), ("fwd.where(both).rank(axis=1)", "fwd.where(both)")]),
 ("l9s3-skips-exactly-min-shares", L9, 3, 0, [("< min_shares", "<= min_shares")]),
 ("l9s5-ir-root-n", L9, 5, 0, [("np.sqrt(periods_per_year)", "np.sqrt(n)")]),
 ("l9s5-hit-counts-zero", L9, 5, 0, [("(ic > 0)", "(ic >= 0)")]),
 ("l9s5-ddof0", L9, 5, 0, [("ic.std(ddof=1)", "ic.std(ddof=0)")]),
 ("l10s4-overlap", L10, 4, 0, [("every = max(step, h)", "every = step")]),
 ("l10s4-every-h", L10, 4, 0, [("every = max(step, h)", "every = h")]),
 ("l10s6-negshift", L10, 6, 0, [("signal.shift(k)", "signal.shift(-k)")]),
 ("l11s3-floor", L11, 3, 0, [("np.ceil(r.mul(q).div(n, axis=0))", "np.floor(r.sub(1).mul(q).div(n, axis=0)) + 1")]),
 ("l11s3-skips-exactly-q-shares", L11, 3, 0, [("qr[n >= q]", "qr[n > q]")]),
 ("l11s3-pooled-cuts", L11, 3, 0, [("bucket = np.ceil(r.mul(q).div(n, axis=0))", "sw = signal.where(both); cuts = np.nanquantile(sw.values, [k / q for k in range(1, q)]); bucket = pd.DataFrame(np.where(sw.notna(), np.searchsorted(cuts, sw.values) + 1, np.nan), index=sw.index, columns=sw.columns)")]),
 ("l11s6-not-annualised", L11, 6, 0, [(" * np.sqrt(periods_per_year)", "")]),
 ("l11s6-flat-step-counts-as-rise", L11, 6, 0, [("m.diff().dropna() > 0", "m.diff().dropna() >= 0")]),
 ("l12s3-pearson", L12, 3, 0, [("rank_ic(a, b, min_shares=3)", "a.corrwith(b, axis=1)")]),
 ("l12s3-min10", L12, 3, 0, [("rank_ic(a, b, min_shares=3)", "rank_ic(a, b)")]),
 ("l12s4-raw-sum", L12, 4, 0, [("w * cs_zscore(s)", "w * s")]),
 ("l12s8-choose-on-after", L12, 8, 0, [("scores = [ic(w, before) for w in grid]", "scores = [ic(w, ~before) for w in grid]")]),
 ("l12s8-choose-on-all", L12, 8, 0, [("scores = [ic(w, before) for w in grid]", "scores = [ic(w, before | ~before) for w in grid]")]),
 ("h3n-no-kernel", H3, 5, 0, [("2 * (1 - k / (lags + 1))", "2")]),
 ("h3n-divide-n-minus-k", H3, 5, 0, [("(d[k:] @ d[:-k]) / n", "(d[k:] @ d[:-k]) / (n - k)")]),
 ("h3n-weight-L", H3, 5, 0, [("k / (lags + 1)", "k / max(lags, 1)")]),
 ("h3r-periods-12", H3, 6, 0, [("spread_stats(qr, 252 / step)", "spread_stats(qr)")]),
 ("h3r-overlapping-buckets", H3, 6, 0, [("quantile_returns(signal.iloc[::step], fwd.iloc[::step], q)", "quantile_returns(signal, fwd, q)")]),
]
DRIVER = r"""
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const [root, pkgs, mf] = process.argv.slice(2);
const { makeRunner } = await import(pathToFileURL(path.join(root, 'tools/code-runner.mjs')).href);
const runner = makeRunner({ pkgs, root, jobs: 4 });
const ms = JSON.parse(fs.readFileSync(mf, 'utf8')); const cache = {};
const spec = (f, p) => { const d = cache[f] || (cache[f] = JSON.parse(fs.readFileSync(path.join(root, 'content/courses/alpha', f), 'utf8'))); let o = d; for (const k of p) o = o[k]; return o; };
await Promise.all(ms.map(async (m) => { let out;
  try { const r = await runner.grade(spec(m.file, m.path), m.source, 'tests'); const fails = (r.rows || []).map((x, i) => (x.ok ? 0 : i + 1)).filter(Boolean);
    out = { id: m.id, ok: !!r.ok, first: r.ok ? 0 : (r.error ? -1 : (fails[0] || -1)) };
  } catch (e) { out = { id: m.id, ok: false, first: -2 }; }
  console.log(JSON.stringify(out)); }));
process.exit(0);
"""
if A.local_cdn:
    ms = []
    for mid, f, i, named, reps in MUTANTS:
        key = "screens" if f.startswith("l") else "items"; src = at(f, f"{key}[{i}].widget.solution")
        for old, new in reps:
            assert old in src, (mid, old)
            src = src.replace(old, new)
        ms.append({"id": mid, "file": f + ".json", "path": [key, i, "widget"], "source": src})
    with tempfile.TemporaryDirectory() as td:
        open(os.path.join(td, "driver.mjs"), "w").write(DRIVER); json.dump(ms, open(os.path.join(td, "m.json"), "w"))
        out = subprocess.run(["node", os.path.join(td, "driver.mjs"), APP, os.path.abspath(A.local_cdn), os.path.join(td, "m.json")], capture_output=True, text=True).stdout
    res = {json.loads(l)["id"]: json.loads(l) for l in out.splitlines() if l.startswith("{")}
    reached = {}
    for mid, f, i, named, reps in MUTANTS:
        r = res.get(mid, {"first": -2, "ok": False}); key = "screens" if f.startswith("l") else "items"
        if named:
            reached.setdefault((f, key, i, named), []).append((mid, r["first"]))
        else:
            check(f"C {f} {key}[{i}] wrong program '{mid}'", not r["ok"], "passes every hidden test")
    for (f, key, i, named), rs in sorted(reached.items(), key=str):
        has = f"test-{named}" in at(f, f"{key}[{i}].feedback.byKey")
        hit = any(first == named for _, first in rs)
        where = ", ".join(f"{m} first fails test {first}" if first > 0 else f"{m} passes every test" if first == 0 else f"{m} stops before the tests" for m, first in rs)
        check(f"C {f} {key}[{i}].feedback.byKey.test-{named}", (not has) or hit, f"the mistake this line names never first fails test {named}: {where}")
else:
    print("note: part C (mutants through the page grader) skipped: give --local-cdn <pkgs>")
print(f"alpha L1-3 concepts: {N[0]} checks, {N[1]} failed (seeds 1..{A.seeds})")
sys.exit(1 if N[1] else 0)
