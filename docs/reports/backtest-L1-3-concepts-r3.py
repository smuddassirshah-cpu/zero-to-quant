#!/usr/bin/env python3
"""Concept audit, backtest L1 to L3, round 3 (blind). Every check reads the JSON: it loads the file, pulls the
value or string at its path and tests it against a recomputation, a derivation or a seeded Monte Carlo.

  python docs/reports/backtest-L1-3-concepts-r3.py [--pkgs <local cdn>] [--no-mutants]

Parts: A keys and slips recomputed from the mistake each line names; B slip windows against key windows;
C figures quoted in prose, hints, why, explain and feedback lines, recomputed with the course's own engine code
(taken from the widgets' preludes and solutions); D Monte Carlo and fresh-seed checks (fixed seeds);
E wrong programs: one mutant per byKey.test-N line not covered by an authored mutant, run through the page
grader under Pyodide (tools/code-runner.mjs, needs --pkgs or ZQ_LOCAL_CDN) and, for the pytest widget
l8 screens[7], natively. Prints one line per failure and one count line. Exit 0 only when every check passes;
a check that fails because the content is wrong stays failing (see docs/reviews/audit-backtest-1-3-r3.md).
"""
import json, math, os, re, subprocess, sys, tempfile, warnings
import numpy as np, pandas as pd

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CDIR = os.path.join(ROOT, "app", "content", "courses", "backtest")
ARGV = sys.argv[1:]
PKGS = ARGV[ARGV.index("--pkgs") + 1] if "--pkgs" in ARGV else os.environ.get("ZQ_LOCAL_CDN")
FILES = {"l1": "l1-one-bar-at-a-time", "l2": "l2-data-layer", "l3": "l3-signal-to-position", "l4": "l4-accounting",
         "l5": "l5-next-open", "l6": "l6-commissions-and-spread", "l7": "l7-slippage", "l8": "l8-catching-look-ahead",
         "l9": "l9-sharpe", "l10": "l10-drawdown-calmar", "l11": "l11-turnover", "l12": "l12-benchmark",
         "r1": "review-1", "r2": "review-2", "r3": "review-3", "h1": "homework-1", "h2": "homework-2", "h3": "homework-3"}
DOC = {k: json.load(open(os.path.join(CDIR, v + ".json"), encoding="utf-8")) for k, v in FILES.items()}

def at(f, path):
    """value at a JSON path such as screens[3].widget.wrong[1].value or feedback.byKey.test-2"""
    v = DOC[f]
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        v = v[int(part[1:-1])] if part.startswith("[") else v[part]
    return v

N = {"run": 0, "fail": 0}
def check(name, ok, detail=""):
    N["run"] += 1
    if not ok:
        N["fail"] += 1
        print(f"FAIL {name}: {detail}")

def says(f, path, *frags):
    s = at(f, path).replace("\\%", "%")
    for frag in frags:
        check(f"{FILES[f]} {path} says '{frag}'", frag in s, f"string is: {s[:160]}")

def W(f, path):
    return at(f, path + ".widget")

# ------------------------------------------------------------------ the course's own engine, from the JSON
def ns_of(f, path):
    w = W(f, path); g = {}
    exec(w["prelude"], g); exec(w["solution"], g)
    return g
G = ns_of("h3", "items[6]")            # every piece of levels 1 to 3, metrics and tear_sheet
G7 = ns_of("l7", "screens[8]")
G8 = ns_of("l8", "screens[4]")
G11 = ns_of("l11", "screens[10]")
mb, sh, bt, tp, ms, tc = G["make_bars"], G["sharpe"], G["backtest"], G["target_positions"], G["momentum_signal"], G["trade_cost"]
bars = mb(); close, open_ = bars["close"], bars["open"]
SQ = math.sqrt(252)
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))

def run(lb, units=10_000, costs=None, b=None):
    b = bars if b is None else b
    return bt(b, tp(ms(b["close"], lb), units), costs=costs)

gross1 = run(1)["equity"]
tgt1 = tp(ms(close, 1), 10_000); od1 = G["orders_from_targets"](tgt1); fills1 = G["fill_at_next_open"](od1, bars)
q1 = od1.shift(1).reindex(fills1.index)
traded1 = float((q1.abs() * fills1).sum()); comm1 = float(sum(max(0.005 * abs(x), 1.0) for x in q1))
gross_pnl1 = float(gross1.iloc[-1] - 1e6)
ea = G["equity_a"]; ra = ea.pct_change(); dda = G["drawdown"](ea)
bh = G["buy_and_hold"](bars, 1_000_000); rbh = bh.pct_change()
beta_a, alpha_a = G["beta_alpha"](ra, rbh)
lr = np.log(close).diff()
same_bar = (np.sign(lr) * lr).fillna(0); honest = (np.sign(lr).shift(1) * lr).fillna(0)
up, orr, ct = G11["unit_positions"], G11["open_returns"], G11["capacity_table"]
def vec(lb, b=None):
    b = bars if b is None else b
    p = up(b, lb); dp = p.diff().fillna(p.iloc[0]).abs(); r = orr(b)
    return p, dp, r
p1, dp1, r1 = vec(1); g1bp = float((p1 * r1).iloc[:-1].mean() * 1e4); tau1 = float(dp1.iloc[:-1].mean())
p2, dp2, r2 = vec(2); g2bp = float((p2 * r2).iloc[:-1].mean() * 1e4); tau2 = float(dp2.iloc[:-1].mean())

# ------------------------------------------------------------------ A. keys and slips, recomputed
def sse_slope(pts):
    x, y = np.array(pts)[:, 0], np.array(pts)[:, 1]
    return float(np.polyfit(x, y, 1)[0]), float((x * y).sum() / (x * x).sum())
ols12, origin12 = sse_slope(at("l12", "screens[1].canvas.params.points"))
lo_se = lambda sr, years, periods=252: math.sqrt((1 + (sr / math.sqrt(periods)) ** 2 / 2) / (years * periods)) * math.sqrt(periods)
bp7 = lambda q, v, s, c=1.0: c * s * math.sqrt(q / v) * 1e4
fill7 = (2000 * 100.02 + 2500 * 100.03 + 1500 * 100.05) / 6000
ten = [0.5, -0.3, 0.8, 0.1, -0.6, 0.4, 0.2, -0.1, 0.7, -0.2]
m10, s10 = float(np.mean(ten)), float(np.std(ten, ddof=1))
cagr_a = (ea.iloc[-1] / ea.iloc[0]) ** (252 / (len(ea) - 1)) - 1
nx05 = float(sh((np.sign(lr).shift(1) * (np.log(open_).shift(-1) - np.log(open_))).fillna(0)))
EXP = {   # "file|path": (key, {slip id: value}) ; each value recomputed here from the mistake the line names
    "l1|screens[2]": (8, {"seven": 7, "all": 12}),
    "l1|quiz[0]": (1, {"zero": 0}),
    "l1|quiz[1]": (int(close.pct_change(20).isna().sum()), {"nineteen": 19, "twentyone": 21}),
    "l2|screens[0]": (1, {"all": 40, "none": 0}),
    "l2|quiz[1]": (len({("A", 19, 21), ("A", 19, 23), ("M", 19, 23)}), {"tickers": 2, "all": 5}),
    "l3|screens[0]": (0.4 * 10000 - 0.25 * 10000, {"target": 4000, "signal": 0.4}),
    "l3|screens[1]": (-0.5 * 10000 - 2500, {"target": -5000, "sign": 7500}),
    "l3|screens[7]": (10 * 4000, {"intended": 4000, "zero": 0}),
    "l3|quiz[0]": (0.6 * 5000, {"max": 5000}),
    "l3|quiz[1]": (-3000 - 2000, {"target": -3000, "add": -3000 + 2000, "sign": 5000}),
    "l3|quiz[3]": (sum(abs(x) for x in np.diff([0, 0, 3000, 3000, -2000, -2000, 1000])), {"sum": 1000, "noflip": 3000 + 2000 + 3000}),
    "l4|screens[1]": ((10000 - 4989) / 100, {"fill": 50.10, "start": 50.00}),
    "l4|screens[2]": (4989 + 100 * 50.10 - 10000, {"cash": 4989 - 10000, "zero": 0, "sign": 1}),
    "l4|screens[5]": (-80 * (50.80 - 51.30), {"sign": 80 * (50.80 - 51.30), "cash": 0}),
    "l4|quiz[0]": (10000 - 200 * 25.05 - 1, {"nofee": 10000 - 5010, "addfee": 10000 - 5010 + 1}),
    "l4|quiz[1]": (4989 + 200 * 25.30, {"fill": 4989 + 200 * 25.05}),
    "l4|quiz[3]": (-120 * (37.10 - 36.75), {"sign": 42}),
    "l5|screens[1]": (nx05, {"close": float(sh(honest)), "leak": float(sh(same_bar))}),
    "l5|screens[3]": (1000 * (101.10 - 100.40), {"tue-close": 1000 * (100.90 - 100.40), "intraday": 1000 * (101.10 - 100.90), "per-share": 0.70}),
    "l5|quiz[1]": (2000 * 49.60, {"close": 2000 * 50.0}),
    "l5|quiz[3]": (39, {"all": 40}),
    "l6|screens[0]": (500 * (100.02 - 100.00), {"full": 500 * 0.04, "per-share": 0.02, "total": 500 * 100.02}),
    "l6|screens[1]": ((gross_pnl1 - comm1) / (traded1 / 1e4), {"no-comm": gross_pnl1 / (traded1 / 1e4)}),
    "l6|screens[3]": (max(0.5, 1) + 10000 * 2e-4, {"no-min": 0.5 + 2, "min-only": 1}),
    "l6|screens[8]": (tc(1000, 20.0, half_spread_bp=5.0), {"no-comm": 10}),
    "l6|screens[10]": (2e6 * 3e-4 - (100 + 2e6 * 2e-4), {"minus": -100, "spread-only": 2e6 * 1e-4}),
    "l6|quiz[0]": (tc(2000, 25.0, half_spread_bp=4.0), {"full": 10 + 50000 * 8e-4}),
    "l6|quiz[2]": (2 * tc(1000, 50.0), {"one": tc(1000, 50.0), "full": 2 * (5 + 50000 * 4e-4)}),
    "l6|quiz[3]": (30000 / 60e6 * 1e4, {"pct": 30000 / 60e6 * 100}),
    "l7|screens[0]": (fill7, {"best": 100.02, "plain-mean": (100.02 + 100.03 + 100.05) / 3, "last": 100.05}),
    "l7|screens[1]": ((fill7 - 100.02) / 100 * 1e4, {"from-mid": (fill7 - 100) / 100 * 1e4, "pence": fill7 - 100.02}),
    "l7|screens[2]": (bp7(0.01, 1, 0.012), {"no-root": 0.012 * 0.01 * 1e4, "linear": bp7(1, 1, 0.012)}),
    "l7|screens[3]": (bp7(2e6, 2e6, 0.012), {"linear": 100 * bp7(2e4, 2e6, 0.012), "same": bp7(2e4, 2e6, 0.012)}),
    "l7|screens[4]": (300000 - 0.1 * 2e6, {"filled": 0.1 * 2e6, "none": 0}),
    "l7|screens[9]": (0.015 * math.sqrt(2 / 40) * 2e6, {"no-root": 0.015 * (2 / 40) * 2e6, "bp": bp7(2, 40, 0.015)}),
    "l7|quiz[0]": (bp7(50000, 1e6, 0.02), {"no-root": 0.02 * 0.05 * 1e4}),
    "l7|quiz[2]": (G7["capped_qty"](-250_000, 1_500_000), {"sign": 150000, "left": -(250000 - 150000)}),
    "l7|quiz[3]": (1200 * 4 ** 1.5, {"linear": 1200 * 4, "per-share": 1200 * 2}),
    "l9|screens[3]": (0.0139 / 0.652 * SQ, {"x252": 0.0139 / 0.652 * 252, "daily": 0.0139 / 0.652, "ruleA": 0.0166 / 0.978 * SQ}),
    "l9|screens[4]": (0.8 / 3.5 * math.sqrt(12), {"x252": 0.8 / 3.5 * SQ, "x12": 0.8 / 3.5 * 12}),
    "l9|screens[8]": (min(n for n in range(1, 11) if Phi(-1 / lo_se(1.0, n)) < 0.025), {"one": 1, "three": 3}),
    "l9|screens[11]": (lo_se(1.4, 1.5, 12), {"yearly": lo_se(1.4, 1.5, 1), "noroot": lo_se(1.4, 1.5, 12) / math.sqrt(12)}),
    "l9|quiz[0]": (0.03 / 0.9 * SQ, {"x252": 0.03 / 0.9 * 252, "daily": 0.03 / 0.9}),
    "l10|screens[1]": (float(dda.min()), {"positive": -float(dda.min()), "range": float(ea.min() / ea.max() - 1), "early": float(dda["2020-01-01":"2020-06-30"].min())}),
    "l10|screens[2]": (float(dda.iloc[-1]), {"zero": 0, "gain": float(ea.iloc[-1] / ea.iloc[0] - 1), "sign": -float(dda.iloc[-1])}),
    "l10|screens[3]": (0.98 ** 5 - 1, {"x": -0.02, "sum": -5 * 0.02, "sign": 1 - 0.98 ** 5}),
    "l10|quiz[0]": (G["max_drawdown"]([200, 250, 200, 300, 240]), {"range": 200 / 300 - 1, "pos": 0.2}),
    "l11|screens[1]": (g1bp / tau1, {"gross": g1bp}),
    "l11|screens[2]": (G["turnover"]([0, 1, 1, -1, -1, 0]), {"flip-one": 3 / 6, "n-1": 4 / 5}),
    "l11|screens[3]": (G["turnover"]([0.5, 0.6, 0.6, 0.4, 0.5]), {"no-entry": 0.4 / 5, "mean-pos": 2.6 / 5}),
    "l11|screens[4]": (G["cost_drag"](2.0, 2.5), {"one": G["cost_drag"](1.0, 2.5), "daily": 2 * 2.5e-4, "entry": G["cost_drag"](G["turnover"]([1, -1] * 4), 2.5)}),
    "l11|screens[6]": (G["cost_drag"](G["turnover"]([1.0] * 1260), 2.5) * 1e4, {"whole": 2.5, "daily-all": 252 * 2.5}),
    "l11|quiz[0]": (G["turnover"]([1, 1, 0, 0]), {"no-entry": 1 / 4, "n-1": 2 / 3}),
    "l11|quiz[2]": (2 / 0.25, {"mult": 2 * 0.25}),
    "l12|screens[1]": (ols12, {"one": 1, "zero": 0}),
    "l12|screens[3]": ((0.0166 - 0.0138 * 0.0035) / 100 * 252, {"daily": (0.0166 - 0.0138 * 0.0035) / 100, "excess": (0.0166 - 0.0035) / 100 * 252}),
    "l12|screens[4]": (3 / 6, {"all": 3 / 8, "bench": 5 / 8}),
    "l12|quiz[1]": ((0.05 - 1.2 * 0.04) / 100 * 252, {"excess": (0.05 - 0.04) / 100 * 252}),
    "r1|items[0]": (sum(range(1, 251)), {"n": 250, "sq": 250 * 250, "off": sum(range(0, 250))}),
    "r1|items[5]": (-0.25 * 8000 - 1000, {"target": -2000, "add": -2000 + 1000, "sign": 3000}),
    "r1|items[7]": (12000 + 150 * 40 - 1.5 - 150 * 39.2, {"cash": 17998.5, "long": 17998.5 + 150 * 39.2, "fill": 17998.5 - 150 * 40}),
    "r2|items[0]": (500 * 48.30, {"close": 500 * 48.90}),
    "r2|items[1]": (tc(800, 60.0, half_spread_bp=3.0), {"full": 4 + 48000 * 6e-4, "min": 1 + 48000 * 3e-4}),
    "r2|items[2]": (bp7(72000, 800000, 0.015), {"linear": 0.015 * 0.09 * 1e4, "pct": bp7(9, 1, 0.015)}),
    "r2|items[4]": (200 * tc(0, 100.0), {"min": 200}),
    "r2|items[5]": (180000 - 120000 - 40000, {"one": 60000, "none": 0}),
    "r2|items[6]": ((120000 - 20000) / 400e6 * 1e4, {"no-comm": 120000 / 400e6 * 1e4}),
    "r3|items[0]": (1.2 / 4 * math.sqrt(12), {"x12": 0.3 * 12, "x252": 0.3 * SQ}),
    "r3|items[1]": (G["max_drawdown"]([100, 130, 117, 140, 98]), {"first": 117 / 130 - 1, "range": 98 / 130 - 1, "pos": 0.3}),
    "r3|items[2]": (1.2 - 0.5 * 252 * 5e-4 / 0.12, {"flip": 1.2 - 0.25 * 252 * 5e-4 / 0.12, "daily": 1.2 - 0.5 * 5e-4 / 0.12}),
    "r3|items[3]": (0.012 / 100 * 252, {"daily": 0.012 / 100, "root": 0.012 / 100 * SQ}),
    "r3|items[5]": (lo_se(0.9, 3), {"yearly": lo_se(0.9, 3, 1), "days": lo_se(0.9, 3) / SQ}),
    "r3|items[6]": ((1.5 ** (252 / 1008) - 1) / 0.25, {"simple": 0.5 / 4 / 0.25, "total": 0.5 / 0.25}),
    "r3|items[8]": (4 / 7, {"all": 4 / 10, "flat-hits": 7 / 10}),
    "h1|items[3]": (float(G["orders_from_targets"](tp([np.nan, np.nan, 0.4, 0.4, -0.6, 1.3, 0], 5000)).abs().sum()),
                    {"noclip": 2000 + 5000 + 9500 + 6500, "signed": 0, "noflip": 2000 + 5000 + 5000 + 5000}),
    "h1|items[5]": (25000 - 300 * 40.20 - 2 + 500 * 41.0 - 2 - 200 * 40.60, {"cash": 33436, "fill": 33436 - 200 * 41.0, "long": 33436 + 200 * 40.60}),
    "h2|items[3]": (5000 * (80.0 - 79.2), {"per-share": 0.8, "sign": -4000}),
    "h2|items[4]": (20000 * 100 * 12e-4 + 100 + 20000 * 100.12 * 2e-4, {"no-impact": tc(20000, 100.0), "mid-spread": 2400 + 100 + 400}),
    "h2|items[5]": ((6 / 120) ** 2 * 2e6, {"linear": 6 / 120 * 2e6, "pct": 0.025 * 2e6}),
    "h3|items[1]": (1.8 * 252 * 3e-4, {"half": 0.9 * 252 * 3e-4}),
    "h3|items[2]": ((2 / 0.5) ** 2, {"four": 4, "eight": 8}),
    "h3|items[3]": (10 * ((10 / 0.5 - 2) / 6) ** 2, {"nospread": 10 * ((10 / 0.5) / 6) ** 2, "linear": 10 * (10 / 0.5 - 2) / 6}),
}
PATH = lambda k: k.split("|")
seen_numeric = set()
for f in DOC:
    for sect in ("screens", "quiz", "items"):
        for i, s in enumerate(DOC[f].get(sect, [])):
            w = s.get("widget") or {}
            if w.get("kind") != "numeric":
                continue
            k = f"{f}|{sect}[{i}]"; seen_numeric.add(k)
            if k not in EXP:
                check(f"A {k} has a recomputation", False, "no entry in EXP"); continue
            key, slips = EXP[k]; tol = (w.get("tol") or {}).get("abs", 0)
            check(f"A key {FILES[f]} {sect}[{i}]", abs(w["answer"] - key) <= tol + 1e-9, f"answer {w['answer']} recomputed {key:.6g} (tol {tol})")
            ids = {x["id"] for x in w.get("wrong", [])}
            check(f"A slips listed {FILES[f]} {sect}[{i}]", ids == set(slips), f"json {sorted(ids)} script {sorted(slips)}")
            for x in w.get("wrong", []):
                if x["id"] in slips:
                    t = (x.get("tol") or {}).get("abs", 0)
                    check(f"A slip {FILES[f]} {sect}[{i}].{x['id']}", abs(x["value"] - slips[x["id"]]) <= t + 1e-9, f"value {x['value']} recomputed {slips[x['id']]:.6g} (tol {t})")
check("A every EXP entry is a numeric widget", set(EXP) <= seen_numeric, str(sorted(set(EXP) - seen_numeric)))

def cells(f, path):
    return [c["answer"] for r in W(f, path)["rows"] for c in r if isinstance(c, dict)]
def table(f, path, want, tol=0.0051):
    got = cells(f, path)
    check(f"A table {FILES[f]} {path}", len(got) == len(want) and all(abs(a - b) <= tol for a, b in zip(got, want)), f"json {got} recomputed {[round(x, 4) for x in want]}")
P = G["Portfolio"]
def ledger(days, cash=10_000):
    p = P(cash); out = []
    for qty, price, cost, cl in days:
        p.fill(qty, price, cost); out.append((p.cash, p.shares, p.equity(cl)))
    return out
L4 = ledger([(100, 50.10, 1.0, 50.40), (0, 0, 0, 49.80), (50, 49.70, 1.0, 50.20), (-150, 50.60, 1.0, 50.90), (-80, 51.00, 1.0, 51.30), (0, 0, 0, 50.80)])
table("l3", "screens[4]", list(G["orders_from_targets"]([0, 4000, 4000, 10000, -10000, -10000, 0])))
table("l4", "screens[0]", [L4[0][0], L4[0][2], L4[1][0], L4[1][2]])
table("l4", "screens[3]", [L4[2][0], L4[2][2], L4[3][0], L4[3][1], L4[3][2]])
table("l4", "screens[4]", [L4[4][0], L4[4][1], L4[4][2]])
check("A l4 screens[5] equity after day 6", abs(L4[5][2] - 10107) < 0.005 and "£10,107" in at("l4", "screens[5].explain.text"), str(L4[5]))
table("l6", "screens[2]", [2.5, 10.0, tc(500, 100.0)])
table("l9", "screens[2]", [m10, s10, m10 / s10], tol=0.0031)
table("l10", "screens[4]", [cagr_a, cagr_a / abs(float(dda.min()))], tol=0.0031)

# choices: exactly the printed option is the recomputed one
def opt(f, path, oid):
    return next(o for o in W(f, path)["options"] if o["id"] == oid)
def right(f, path):
    c = [o for o in W(f, path)["options"] if o.get("correct")]
    return c
def choice_num(f, path, oid, value, fmt, correct=None):
    o = opt(f, path, oid)
    check(f"A option {FILES[f]} {path}.{oid}", fmt.format(value) in o["text"].replace("−", "-") and (correct is None or bool(o.get("correct")) == correct), f"text {o['text']!r} recomputed {fmt.format(value)}")
choice_num("l4", "screens[7]", "right", 4989 + 100 * 50.40, "{:,.0f}", True)
choice_num("l4", "screens[7]", "fillpx", 4989 + 100 * 50.10, "{:,.0f}", False)
choice_num("l4", "screens[7]", "twice", 4989 + 5040 - 1, "{:,.0f}", False)
choice_num("l4", "screens[7]", "nofee", 10000 - 5010 + 5040, "{:,.0f}", False)
choice_num("l6", "screens[5]", "right", 2 * tc(500, 100.0), "{:.2f}", True)
choice_num("l6", "screens[5]", "full", 2 * (2.5 + 50000 * 4e-4), "{:.2f}", False)
choice_num("l6", "screens[5]", "buys", tc(500, 100.0) + 2.5, "{:.2f}", False)
choice_num("l6", "screens[5]", "one", tc(500, 100.0), "{:.2f}", False)
choice_num("l7", "screens[5]", "right", round(bp7(4e5, 2e6, 0.012)), "{:.0f}p", True)
choice_num("l7", "screens[5]", "small", bp7(1e3, 2e6, 0.012), "{:.1f}p", False)
choice_num("l7", "screens[5]", "linear", 400 * bp7(1e3, 2e6, 0.012) / 100, "£{:.2f}", False)
choice_num("l9", "screens[5]", "all", 0.04 / 0.708 * SQ, "{:.2f}", True)
choice_num("l9", "screens[5]", "active", 0.08 / 1.00 * SQ, "{:.2f}", False)
choice_num("l9", "screens[5]", "half", math.floor(0.04 / 1.00 * SQ * 100) / 100, "{:.2f}", False)
choice_num("l9", "screens[5]", "double", 0.08 / 0.708 * SQ, "{:.2f}", False)
choice_num("l9", "screens[6]", "root", 0.05 * SQ, "{:.2f}", True)
choice_num("l9", "screens[6]", "lin", 0.05 * 252, "{:.1f}", False)
choice_num("l9", "screens[6]", "cal", 0.05 * math.sqrt(365), "{:.2f}", False)
choice_num("l9", "quiz[1]", "a", 0.1 * math.sqrt(52), "{:.2f}", True)
choice_num("l9", "quiz[1]", "c", 0.1 * SQ, "{:.2f}", False)
choice_num("l11", "screens[5]", "right", tau1, "{:.2f}", True)
choice_num("l11", "screens[5]", "shares", tau1 * 10000, "{:,.0f}", False)
choice_num("l11", "screens[5]", "yearly", tau1 * 252, "{:.0f}", False)
choice_num("l11", "screens[7]", "a", 3.54 / 0.61, "{:.1f}", True)
choice_num("l11", "screens[7]", "b", 3.54 * 0.61, "{:.1f}", False)
choice_num("l11", "screens[7]", "c", 0.61 / 3.54, "{:.2f}", False)
choice_num("l11", "quiz[1]", "a", 0.4 * 252 * 5e-4 * 100, "{:.2f}%", True)
choice_num("l11", "quiz[3]", "a", 4 * math.sqrt(4), "{:.0f} bp", True)
choice_num("l12", "screens[7]", "a", (0.04 - 0.5 * 0.03) * 252, "{:.1f}%", True)
choice_num("l12", "screens[7]", "b", (0.04 - 0.03) * 252, "{:.1f}%", False)
choice_num("l12", "screens[7]", "d", 0.04 * 252, "{:.1f}%", False)
choice_num("l12", "quiz[2]", "a", 110 / 200, "{:.2f}", True)
choice_num("l12", "quiz[2]", "b", 110 / 252, "{:.2f}", False)
choice_num("l12", "quiz[2]", "c", 162 / 252, "{:.2f}", False)
choice_num("l12", "quiz[2]", "d", 110 / 90, "{:.2f}", False)
choice_num("l10", "quiz[1]", "a", 0.08 / 0.20, "{:.1f}", True)
choice_num("l4", "quiz[2]", "right", 20000 + 4000 - 2, "{:,.0f}", True)
choice_num("l5", "screens[7]", "huge", float(sh(same_bar)), "{:.2f}", True)
for f in DOC:      # every choice has exactly one keyed option; every wrong option carries a why
    for sect in ("screens", "quiz", "items"):
        for i, s in enumerate(DOC[f].get(sect, [])):
            w = s.get("widget") or {}
            if w.get("kind") == "choice":
                check(f"A one keyed option {FILES[f]} {sect}[{i}]", sum(bool(o.get("correct")) for o in w["options"]) == 1)
            if w.get("kind") in ("choice", "multi"):
                check(f"A wrong options explained {FILES[f]} {sect}[{i}]", all(o.get("correct") or o.get("why") for o in w["options"]))

# ------------------------------------------------------------------ B. slip windows against key windows
for f in DOC:
    for sect in ("screens", "quiz", "items"):
        for i, s in enumerate(DOC[f].get(sect, [])):
            w = s.get("widget") or {}
            if w.get("kind") != "numeric":
                continue
            kt = (w.get("tol") or {}).get("abs", 0); wins = [("key", w["answer"] - kt, w["answer"] + kt)]
            for x in w.get("wrong", []):
                t = (x.get("tol") or {}).get("abs", 0); wins.append((x["id"], x["value"] - t, x["value"] + t))
            for a in range(len(wins)):
                for b in range(a + 1, len(wins)):
                    check(f"B windows {FILES[f]} {sect}[{i}] {wins[a][0]} / {wins[b][0]}", wins[a][2] < wins[b][1] or wins[b][2] < wins[a][1], f"{wins[a]} overlaps {wins[b]}")

# ------------------------------------------------------------------ C. quoted figures, recomputed with the course's engine
# l1
vt = np.sign(close.pct_change(3).shift(-1)).fillna(0); loop3 = np.sign(close.pct_change(3)).fillna(0)
says("l1", "quiz[3].prose", f"{int((vt != loop3).sum())} of 1,260")
def window_of(n, center, t=15, m=40):
    s = pd.Series(np.arange(m, dtype=float)); base = s.rolling(n, center=center).mean()[t]
    used = [j for j in range(m) if abs(pd.Series(np.where(np.arange(m) == j, 1e6, s)).rolling(n, center=center).mean()[t] - base) > 1]
    return used[0] - t, used[-1] - t
check("C l1 screens[7] centred 5-bar window is t-2..t+2", window_of(5, True) == (-2, 2) and at("l1", "screens[7].widget.answer") == ["c5", "c6", "c7", "c8", "c9"])
check("C l1 quiz[2] centred 10-bar window is t-5..t+4", window_of(10, True) == (-5, 4) and "$t - 5$ to $t + 4$" in at("l1", "quiz[2].explain.text") and "four bars ahead" in at("l1", "quiz[2].feedback.correct"))
check("C h1 items[4] centred 20-bar window reads nine ahead", window_of(20, True)[1] == 9 and "nine bars ahead" in at("h1", "items[4].explain.text"))
check("C l1 quiz[2] trailing 10 is t-9..t", window_of(10, False) == (-9, 0) and "$t - 9$ to $t$" in opt("l1", "quiz[2]", "trail")["why"])
import datetime as dt
check("C l1 screens[4] Tuesday 10 March with a 29 February is 2020", dt.date(2020, 3, 10).weekday() == 1 and "29th" in at("l1", "screens[4].explain.text"))
check("C r1 items[2] Thursday 14 May is 2020", dt.date(2020, 5, 14).weekday() == 3)
pc5 = pd.Series([1.0, 2, 3, 4, 5, 6, 7]).pct_change(-5)
check("C r1 items[1] pct_change(-5) is today's close over the close five ahead, minus 1 (fix-pass line)",
      abs(pc5[0] - (1 / 6 - 1)) < 1e-12 and "today's close over the close five bars ahead, minus 1" in opt("r1", "items[1]", "neg")["why"])
# l2
check("C l2 quiz[2] busday_count 6 to 20 March 2020 is 10, both Fridays", np.busday_count("2020-03-06", "2020-03-20") == 10 and dt.date(2020, 3, 6).weekday() == 4 and dt.date(2020, 3, 20).weekday() == 4 and "is 10" in at("l2", "quiz[2].explain.text"))
G2 = {}; exec(W("l2", "screens[5]")["prelude"], G2); exec(W("l2", "screens[5]")["solution"], G2)
gapdf = G2["planted"]("gap"); dd_ = gapdf.index.values.astype("datetime64[D]")
check("C l2 screens[5] test-9 line: busday_count across the planted gap is 8", int(np.busday_count(dd_[:-1], dd_[1:]).max()) == 8 and "is 8" in at("l2", "screens[5].feedback.byKey.test-9"))
rows4 = at("l2", "screens[4].canvas.params.rows")
def bad_rows(rows):
    out = []; dates = [r[0] for r in rows]
    for i, r in enumerate(rows):
        o, h, l = float(r[1]), float(r[2]), float(r[3]); c = float(r[4]) if r[4] else float("nan"); v = float(r[5].replace(",", "").replace("−", "-"))
        body = [x for x in (o, c) if x == x]
        if (i and dates[i] in dates[:i]) or c != c or h < max(body) or l > min(body) or v < 0:
            out.append(f"r{i}")
    return out
check("C l2 screens[4] planted rows", bad_rows(rows4) == at("l2", "screens[4].widget.answer"), str(bad_rows(rows4)))
check("C l2 full sample ends 2023-10-31 (1,260 bars)", str(bars.index[-1].date()) == "2023-10-31" and len(bars) == 1260)
# l5
says("l5", "screens[0].prose", f"{sh(same_bar):.2f}")
says("l5", "screens[0].canvas.state.caption", f"£{100 * math.exp(same_bar.sum()) / 1e6:.2f}m", f"£{100 * math.exp(honest.sum()):.0f}")
says("l5", "screens[0].widget.options[1].why", f"{sh(honest):.2f}")
says("l5", "screens[0].widget.options[3].why", f"{sh(same_bar) / sh(honest):.0f} times")
check("C l5 screens[1] canvas close-fill value", abs(at("l5", "screens[1].canvas.params.params.cc")[5] - sh(honest)) < 0.002, f"{sh(honest):.4f}")
check("C l5 screens[1] canvas next-open value at 0.5", abs(at("l5", "screens[1].canvas.params.params.nx")[5] - nx05) < 0.002, f"{nx05:.4f}")
nxj = at("l5", "screens[1].canvas.params.params.nx")
check("C l5 screens[1] next-open Sharpe falls as the overnight share rises; near nothing at 1.0", all(a > b for a, b in zip(nxj, nxj[1:])) and abs(nxj[-1]) < 0.1)
says("l5", "summary.ideas[1]", f"{sh(honest):.2f}", f"{sh(same_bar):.2f}"); says("l5", "summary.ideas[2]", f"{nx05:.2f}")
says("r2", "items[8].prose", f"{sh(honest):.2f}", f"{sh(same_bar):.2f}", f"{nx05:.2f}")
check("C l5 screens[4] 27 May 2019 is a Monday (bank holiday), 29 May a Wednesday", dt.date(2019, 5, 27).weekday() == 0 and dt.date(2019, 5, 29).weekday() == 2)
check("C l5 quiz[0] 26 August 2022 is a Friday, 30 August a Tuesday", dt.date(2022, 8, 26).weekday() == 4 and dt.date(2022, 8, 30).weekday() == 1)
G5 = ns_of("l5", "screens[6]"); hb6 = G5["hand_bars"]()
e5 = G5["backtest"](hb6, [0, 100, 100, -100, -100, 0], 10_000)
says("l5", "screens[6].explain.text", f"£{e5['equity'].iloc[-1]:,.0f}", "short 100")
# l6
says("l6", "screens[1].prose", f"£{gross_pnl1:,.0f}", f"£{traded1 / 1e9:.2f}bn", f"£{comm1:,.0f}", f"{sh(gross1.diff().dropna() / 1e6):.2f}")
fexp = at("l6", "screens[1].canvas.params.functions[0].expr")
check("C l6 screens[1] line", fexp == f"{(gross_pnl1 - comm1) / 1e3:.3f} - {traded1 / 1e7:.3f}*x", fexp)
says("l6", "screens[1].explain.text", f"£{gross_pnl1 - comm1:,.0f}", f"£{traded1 / 1e4:,.0f}", f"{(gross_pnl1 - comm1) / (traded1 / 1e4):.2f} bp")
says("l6", "screens[1].feedback.byKey.no-comm", f"{gross_pnl1 / (traded1 / 1e4):.2f}")
b250 = mb(250); t250 = tp(ms(b250["close"], 1), 10_000)
paid250 = float(bt(b250, t250)["equity"].iloc[-1] - bt(b250, t250, costs=tc)["equity"].iloc[-1])
o250 = G["orders_from_targets"](t250); f250 = G["fill_at_next_open"](o250, b250); q250 = o250.shift(1).reindex(f250.index)
spread250 = float((q250.abs() * f250).sum() * 2e-4)
says("l6", "screens[6].feedback.correct", f"£{paid250:,.2f}")
check("C l6 screens[6] explain: most of the 250-day bill is spread", spread250 > 0.5 * paid250 and "most of it spread" in at("l6", "screens[6].explain.text"), f"{spread250:.0f} of {paid250:.0f}")
vals = at("l6", "screens[9].canvas.state.values")
for lb, key in ((1, "lb1"), (2, "lb2")):
    want = {"g": sh(run(lb)["equity"].diff().dropna() / 1e6)}
    for h, k in ((1, "c1"), (2.5, "c25"), (5, "c5"), (10, "c10")):
        want[k] = sh(run(lb, costs=lambda a, p, h=h: tc(a, p, half_spread_bp=h))["equity"].diff().dropna() / 1e6)
    check(f"C l6 screens[9] bars {key}", all(abs(vals[key][k] - v) < 0.0011 for k, v in want.items()), str({k: round(v, 3) for k, v in want.items()}))
od2 = G["orders_from_targets"](tp(ms(close, 2), 10_000))
ratio12 = float(od1.iloc[:-1].abs().sum() / od2.iloc[:-1].abs().sum())
check("C l6 screens[9] lookback 1 trades about 1.6 times as many shares", abs(ratio12 - 1.6) < 0.06 and "about 1.6 times" in at("l6", "screens[9].explain.text"), f"{ratio12:.3f}")
says("l6", "summary.ideas[2]", f"£{gross_pnl1 - comm1:,.0f}", f"{(gross_pnl1 - comm1) / (traded1 / 1e4):.2f} bp")
# l7
check("C l7 screens[0] explain: £600,190 paid", abs(2000 * 100.02 + 2500 * 100.03 + 1500 * 100.05 - 600190) < 1e-6 and "£600,190" in at("l7", "screens[0].explain.text"))
check("C l7 screens[3] flips about every other day", abs(float((q1.abs() == 20000).mean() * len(q1) / 1259) - 0.5) < 0.05 and "about every other day" in at("l7", "screens[3].prose"))
check("C l7 screens[8] about half of days trade under 2m shares", abs(float((bars["volume"] < 2e6).mean()) - 0.5) < 0.05 and "about half of those flips" in at("l7", "screens[8].prose"))
check("C l7 screens[8] table 38 bp at 10%", round(bp7(0.1, 1, 0.012)) == 38 and at("l7", "screens[8].canvas.params.rows[1]")[3] == "38 bp")
bwi = G7["backtest_with_impact"]; t2 = tp(ms(close, 2), 10_000)
rows7 = at("l7", "screens[10].canvas.params.rows")
for row, book in zip(rows7, (1e4, 3e4, 1e5, 3e5, 1e6, 1e7)):
    sc = book / 1e6
    fee = sh(bwi(bars, t2, 1_000_000, sc, c=0.0)["equity"].diff().dropna() / book); imp = sh(bwi(bars, t2, 1_000_000, sc)["equity"].diff().dropna() / book)
    check(f"C l7 screens[10] row {row[0]}", row[1] == f"{fee:.2f}" and row[2].replace("−", "-") == f"{imp:.2f}", f"fees {fee:.3f} impact {imp:.3f} json {row}")
check("C l7 quiz[1] explain 1.5 bp on 300 shares", abs(bp7(300, 2e6, 0.012) - 1.5) < 0.05 and "about 1.5 bp" in at("l7", "quiz[1].explain.text"))
check("C l7 screens[8] explain: the £1m book ends far below the fee-only run on 250 bars",
      float(bwi(b250, t250, 1_000_000, 1)["equity"].iloc[-1]) < float(bt(b250, t250, costs=tc)["equity"].iloc[-1]) - 100_000)
# l8
he, se, pe = G8["honest_engine"], G8["scaled_engine"], G8["peek_engine"]
shA, shB, shC = (sh(e(bars)["equity"].diff().dropna() / 1e6) for e in (he, se, pe))
says("l8", "screens[0].prose", f"{shA:.2f}"); check("C l8 screens[0] engines A and B report the same Sharpe", abs(shA - shB) < 5e-4, f"{shA:.4f} {shB:.4f}")
says("l8", "screens[2].widget.options[1].why", f"{shC:.2f}"); says("l8", "screens[6].explain.text", f"{shC:.2f}", f"{shB:.2f}")
check("C l8 screens[1] row 600 is Tuesday 20 April 2021", str(bars.index[599].date()) == "2021-04-20" and bars.index[599].day_name() == "Tuesday")
fC, cC = pe(bars), pe(bars.iloc[:600]); fB, cB = se(bars), se(bars.iloc[:600])
fmt = lambda v: f"{int(v):,}".replace("-", "−")
rows81 = at("l8", "screens[1].canvas.params.rows")
check("C l8 screens[1] table", all(r[1] == fmt(fC["target"].iloc[595 + i]) and r[2] == fmt(cC["target"].iloc[595 + i]) for i, r in enumerate(rows81)), str(rows81))
check("C l8 screens[1] only the last target differs; shares agree", [i for i in range(600) if fC["target"].iloc[i] != cC["target"].iloc[i]] == [599] and (fC["shares"].iloc[:600].to_numpy() == cC["shares"].to_numpy()).all())
rows83 = at("l8", "screens[3].canvas.params.rows")
check("C l8 screens[3] table", all(r[1] == fmt(fB["target"].iloc[595 + i]) and r[2] == fmt(cB["target"].iloc[595 + i]) and r[3] == f"{fB['equity'].iloc[595 + i] / 1e3:,.1f}" and r[4] == f"{cB['equity'].iloc[595 + i] / 1e3:,.1f}" for i, r in enumerate(rows83)), str(rows83))
volA, vol6 = close.pct_change().std(), close.iloc[:600].pct_change().std()
says("l8", "screens[3].explain.text", f"{volA * 100:.3f}%", f"{vol6 * 100:.3f}%", f"{abs(int(fB['target'].iloc[599])):,}", f"{abs(int(cB['target'].iloc[599])):,}")
lc = G8["lookahead_check"]
def forms(engine, b, cut):
    same = lambda a, c: a.shape == c.shape and bool(np.allclose(a.to_numpy(float), c.to_numpy(float), rtol=0, atol=1e-9))
    full = engine(b).iloc[:cut]
    return same(engine(b.iloc[:cut]), full), same(engine(G8["noise_after"](b, cut)).iloc[:cut], full)
check("C l8 screens[3] engine B fails both forms at cut 600", forms(se, bars, 600) == (False, False), str(forms(se, bars, 600)))
try:
    he(bars.iloc[:0]); empty_err = False
except Exception:
    empty_err = True
check("C l8 quiz[2] engines stop with an error on an empty frame", empty_err and "stop with an error on an empty frame" in at("l8", "quiz[2].explain.text"))
b400 = mb(400); late = G8["late_engine"]
check("C r2 items[3] late leak passes cuts 100 and 200 on 400 bars", lc(late, b400, 100) and lc(late, b400, 200) and not lc(late, b400, 333))
# l9, l10, l12: rule A, rule B, buy and hold
runb = bt(bars, tp(ms(close, 2), 6_000), costs=tc); eb = runb["equity"]; rb = eb.pct_change(); ddb = G["drawdown"](eb)
check("C l9 screens[0] both end near £1.16m", abs(ea.iloc[-1] - 1.16e6) < 5e3 and abs(eb.iloc[-1] - 1.16e6) < 5e3)
says("l9", "screens[0].explain.text", f"{ra.std() * SQ * 100:.1f}%", f"{rb.std() * SQ * 100:.1f}%")
says("l9", "screens[0].widget.options[2].why", f"{-dda.min() * 100:.0f}%", f"{-ddb.min() * 100:.1f}%")
t93 = at("l9", "screens[3].canvas.params.rows")
check("C l9 screens[3] table", t93[0][1:] == [f"{ra.mean() * 100:.4f}%", f"{ra.std() * 100:.3f}%"] and t93[1][1:] == [f"{rb.mean() * 100:.4f}%", f"{rb.std() * 100:.3f}%"], str(t93))
says("l9", "screens[9].feedback.correct", f"{sh(ra):.2f}")
check("C l9 screens[9] constant series: pandas sd is tiny but not 0", 0 < pd.Series([0.0003] * 252).std(ddof=1) < 1e-12)
G9 = ns_of("l9", "screens[10]")
says("l9", "screens[10].explain.text", f"{lo_se(1.0, 1):.3f}", f"{lo_se(1.0, 1, 1):.2f}", f"{G9['rolling_sharpe'](ra, 252).iloc[-1]:.2f}".replace("-", "−"))
for yrs, pct in ((1, "16%"), (3, "4.2%"), (4, "2.3%")):
    p0 = Phi(-1 / lo_se(1.0, yrs))
    src = {1: "screens[8].feedback.byKey.one", 3: "screens[8].feedback.byKey.three", 4: "screens[8].explain.text"}[yrs]
    check(f"C l9 screens[8] P(measured < 0) at {yrs} years", (f"{p0 * 100:.0f}%" if yrs == 1 else f"{p0 * 100:.1f}%") == pct and pct in at("l9", src), f"{p0:.4f}")
says("l9", "screens[11].explain.text", f"{1.4 / lo_se(1.4, 1.5, 12):.2f}")
says("l9", "screens[2].explain.text", f"{np.std(ten):.3f}", f"{m10 / np.std(ten):.3f}")
says("l9", "screens[1].explain.text", f"{m10:.3f} / {s10:.3f}", f"{3 * m10:.3f} / {3 * s10:.3f}")
check("C l9 screens[5] all-days row", abs(math.sqrt(0.5 * (1.0 ** 2 + 0.08 ** 2) - 0.04 ** 2) - 0.708) < 5e-4 and at("l9", "screens[5].canvas.params.rows[2]")[3] == "0.708%")
ip, it = ea.loc[:dda.idxmin()].idxmax(), dda.idxmin()
says("l10", "screens[0].explain.text", f"£{ea[ip] / 1e3:,.0f}k", f"£{ea[it] / 1e3:,.0f}k", f"{-dda.min() * 100:.1f}%")
check("C l10 peak July 2022, trough 28 August 2023", (ip.year, ip.month) == (2022, 7) and str(it.date()) == "2023-08-28")
says("l10", "screens[0].feedback.byKey.range", f"{(ea.max() / ea.min() - 1) * 100:.0f}%"); check("C l10 the overall low came first", ea.idxmin() < ea.idxmax() and (ea.idxmin().year, ea.idxmin().month) == (2019, 11))
says("l10", "screens[0].feedback.byKey.second", f"{-dda['2020-01-01':'2020-06-30'].min() * 100:.0f}%")
says("l10", "screens[2].prose", f"£{ea.iloc[-1]:,.0f}", f"£{ea[ip]:,.0f}")
under = ns_of("l10", "screens[10]")["longest_underwater"](ea)
says("l10", "screens[2].explain.text", f"{under} bars"); says("l10", "screens[10].feedback.correct", f"{under} bars")
check("C l10 screens[10] 346 bars are about 16 months", abs(under / 21 - 16) < 1 and "about 16 months" in at("l10", "screens[10].explain.text"))
says("l10", "screens[5].prose", f"{(ea.min() / ea.max() - 1) * 100:.1f}%".replace("-", "−")); says("l10", "screens[5].widget.options[2].text", f"{(ea.max() / ea.min() - 1) * 100:.1f}%")
recover = 1 / (1 + dda.min()) - 1; yrs_back = math.log(1 + recover) / math.log(1 + cagr_a)
check("C l10 screens[4] explain (fix-pass line): 30% gain, nearly nine years", round(recover * 100) == 30 and 8.5 < yrs_back < 9 and "30% gain, nearly nine years" in at("l10", "screens[4].explain.text"), f"{recover:.4f} {yrs_back:.2f}")
check("C l10 screens[9] explain: nearly eight years of growth; 4.9% with n = values", 7.5 < abs(dda.min()) / cagr_a < 8 and abs((1.1 ** 0.5 - 1) * 100 - 4.9) < 0.05 and "4.9%" in at("l10", "screens[9].explain.text"))
says("l10", "screens[8].feedback.correct", f"{dda.min():.4f}".replace("-", "−"), f"{dda.iloc[-1]:.4f}".replace("-", "−"))
says("l10", "screens[9].feedback.correct", f"{cagr_a:.4f}", f"{cagr_a / abs(dda.min()):.4f}")
says("l12", "screens[0].prose", f"£{bh.iloc[-1] / 1e3:.0f}k"); says("l12", "screens[8].feedback.correct", f"£{bh.iloc[-1]:,.2f}", f"{beta_a}")
says("l12", "screens[0].widget.options[1].text", f"{(ea.iloc[-1] - bh.iloc[-1]) / 1e4:.0f} points")
says("l12", "screens[3].prose", f"{ra.mean() * 100:.4f}%", f"{rbh.mean() * 100:.4f}%", f"{beta_a}")
says("l12", "screens[3].explain.text", f"{alpha_a * 100:.1f}%", f"{sh(ra - rbh):.2f}")
check("C l12 screens[1] slope: OLS and through-origin agree with the key", abs(ols12 - origin12) < 0.01 and abs(origin12 - at("l12", "screens[1].widget.answer")) < at("l12", "screens[1].widget.tol.abs"))
posA = (G["run_a"]["shares"] * close / ea).shift(1).fillna(0); mA = G["metrics"](ea, posA, bh)
units0 = int(1e6 // open_.iloc[0]); mB = G["metrics"](bh, (units0 * close / bh).shift(1).fillna(0), bh)
says("l12", "screens[9].explain.text", f"{mA['sharpe']}", f"{mA['max_drawdown']}".replace("-", "−"), f"{mA['turnover']}", f"{mA['beta']}")
rows12 = at("l12", "screens[11].canvas.params.rows")
want12 = [(f"{mA['ann_return'] * 100:.1f}%", f"{mB['ann_return'] * 100:.1f}%"), (f"{mA['ann_vol'] * 100:.1f}%", f"{mB['ann_vol'] * 100:.1f}%"), (f"{mA['sharpe']:.2f}", f"{mB['sharpe']:.2f}"),
          (f"{mA['max_drawdown'] * 100:.2f}%", f"{mB['max_drawdown'] * 100:.2f}%"), (f"{mA['calmar']:.2f}", f"{mB['calmar']:.2f}"), (f"{mA['turnover']:.2f}", f"{mB['turnover']:.4f}"),
          (f"{mA['hit_rate']:.2f}", f"{mB['hit_rate']:.2f}"), (f"{mA['beta']:.2f}", f"{mB['beta']:.2f}")]
check("C l12 screens[11] tear sheet table", [tuple(r[1:]) for r in rows12] == want12, f"json {[r[1:] for r in rows12]} recomputed {want12}")
says("l12", "screens[11].widget.options[3].text", f"{sh(gross1.pct_change()):.2f}")
says("l12", "screens[11].explain.text", f"{mA['turnover']:.2f}", f"{tau1:.2f}")
h8 = pd.DataFrame({"open": [50.0, 51.0, 49.0], "close": [50.5, 50.0, 52.0]}); check("C l12 screens[8] explain: 200 shares, £3 cost", int(10_000 // 50) == 200 and abs(tc(200, 50.0) - 3) < 1e-9)
# l11
says("l11", "screens[1].explain.text", f"{g1bp:.2f}", f"{tau1:.2f}", f"= {round(g1bp, 2) / round(tau1, 2):.1f}$ bp")  # fix pass: the quotient of the printed inputs, to the 1 dp the question asks
fn11 = at("l11", "screens[1].canvas.params.functions")
for fnj, lb in zip(fn11, (1, 5, 20)):
    p_, dp_, r_ = vec(lb); s0 = sh((p_ * r_).iloc[:-1]); s1 = sh((p_ * r_ - dp_ * 1e-4).iloc[:-1])
    a_, b_ = (float(x) for x in re.match(r"(-?[\d.]+) - ([\d.]+)\*x", fnj["expr"]).groups())
    check(f"C l11 screens[1] line lookback {lb}", abs(a_ - s0) < 6e-4 and abs(b_ - (s0 - s1)) < 6e-4, f"{s0:.4f} - {s0 - s1:.5f}x vs {fnj['expr']}")
check("C l11 screens[1] lookbacks 5 and 20 lose before costs here", all(sh((vec(lb)[0] * vec(lb)[2]).iloc[:-1]) < 0 for lb in (5, 20)))
tr1 = float((dp1.iloc[:-1] > 0).mean())
says("l11", "screens[5].prose", f"{tr1 * 100:.1f}%"); says("l11", "screens[5].feedback.byKey.flips", f"{tau1 * 252 * 2.5e-4 * 100:.1f}%", f"{tau1 / 2 * 252 * 2.5e-4 * 100:.1f}%")
says("l11", "screens[7].question", f"{g2bp:.2f} bp", f"{tau2:.2f}")
check("C l11 screens[7] fin-ml pointer arithmetic", f"{7.31 / 0.927:.1f}" == "7.9" and "7.31/0.927 = 7.9" in at("l11", "screens[7].prose"))
rows119 = at("l11", "screens[9].canvas.params.rows"); books = [1e4, 1e5, 1e6, 1e7, 1e8]
c1, c25 = ct(bars, 2, books, 1.0), ct(bars, 2, books, 0.25)
check("C l11 screens[9] table", [r[1] for r in rows119] == [f"{v:.3f}" for v in c1] and [r[2] for r in rows119] == [f"{v:.3f}" for v in c25], f"{c1} {c25}")
says("l11", "screens[9].prose", f"{ct(bars, 2, [1e4], 0.0)[0]:.3f}")
drops = np.diff([ct(bars, 2, [1e4], 0.0)[0]] + c1) * -1
check("C l11 screens[9] explain: each tenfold rise costs roughly two to three times the Sharpe of the one before", all(1.8 <= drops[i + 1] / drops[i] <= 3.3 for i in range(len(drops) - 1)), str(np.round(drops[1:] / drops[:-1], 2)))
check("C l11 screens[9] key: only the £10,000 row keeps half", [f"r{i}" for i, v in enumerate(c1) if v >= ct(bars, 2, [1e4], 0.0)[0] / 2] == at("l11", "screens[9].widget.answer"))
check("C l11 screens[0] D and M net Sharpes", f"{1 - 1 * 252 * 5e-4 / 0.15:.2f}" == "0.16" and f"{1 - 0.05 * 252 * 5e-4 / 0.15:.2f}" == "0.96" and "M keeps 0.96; D falls to 0.16" in at("l11", "screens[0].feedback.correct"))
check("C l11 screens[4] entry line (fix-pass): 15 units in 8 days", sum(abs(x) for x in np.diff([0] + [1, -1] * 4)) == 15 and "15 units in 8 days" in at("l11", "screens[4].feedback.byKey.entry"))
# homework and review strings
G_h10 = ns_of("h1", "items[0]"); b60 = mb(60)
tg60 = G_h10["run_loop"](b60, lambda h: 100 * G_h10["decide_mom"](h, 3)); ntr = int((np.diff([0] + tg60) != 0).sum())
check("C h1 items[0] 14 trades on make_bars(60)", ntr == 14 and "14 trades" in at("h1", "items[0].feedback.correct") and "trades 14 times" in at("h1", "items[0].explain.text"), str(ntr))
rc = close.pct_change(); check("C h1 items[6] model: the honest long-or-flat sign rule has a Sharpe below 1 here", sh((rc > 0).astype(int).shift(1) * rc) < 1)
G_h20 = ns_of("h2", "items[0]"); rep = G_h20["execution_report"](b250, t250, 1_000_000, 0.005, 2.0, 1.0)
check("C h2 items[0] explain: impact is the largest part on 250 bars", rep["impact_cost"] > rep["spread_cost"] > rep["commission"])
check("C h2 items[5] explain: capacity about £250,000", abs(5000 * 100 / 2 - 250_000) < 1 and "£250,000" in at("h2", "items[5].explain.text"))
mm = at("h2", "items[7].widget.model")
check("C h2 items[7] model figures", all(x in mm for x in (f"{0.02 * math.sqrt(2.5) * 1e4:.0f} bp", "£1.58m", "25 days", f"{0.02 * math.sqrt(0.1) * 1e4:.0f} bp", "£316k")) and abs(0.02 * math.sqrt(2.5) * 50 - 1.58) < 0.005 and abs(0.02 * math.sqrt(0.1) * 50e3 - 316) < 0.5)
G_h29 = {}; exec(W("h2", "items[9]")["prelude"], G_h29); db = G_h29["daily_bars"](200); fullc = G_h29["_cost"](db); rr_ = np.random.default_rng(0); mx = 0.0
for cut in range(1, 200):
    alt = db.copy(); alt.iloc[cut:] = db.iloc[cut:].to_numpy() * np.exp(0.05 * rr_.standard_normal((200 - cut, db.shape[1])))
    alt.iloc[cut, db.columns.get_loc("open")] = db["open"].iloc[cut]
    mx = max(mx, abs(G_h29["_cost"](alt)["cash"].iloc[cut] - fullc["cash"].iloc[cut]))
check("C h2 items[9] test-9 line: cash on the fill row moves by up to about £1 on £1m", 0.3 < mx < 3, f"{mx:.3f}")
ts = G["tear_sheet"]
def costs_c1(q, p): return tc(q, p) + abs(q) * p * G["slippage_bp"](q, 2_000_000, 0.012, 1.0) / 1e4
e_c1 = bt(bars, tp(ms(close, 1), units0), 1_000_000, costs_c1)["equity"]
says("h3", "items[6].feedback.correct", f"{ts(bars, 1, c=0.25)['strategy']['sharpe']}".replace("-", "−")); check("C h3 items[6] at c = 1 equity goes below zero", e_c1.min() < 0)
mh = at("h3", "items[7].widget.model").replace("\\%", "%")
check("C h3 items[7] model figures", all(x in mh for x in ("0.41", "2.7 errors", "16% a year", "0.43", "11.3%", "22.7%")) and f"{1 / math.sqrt(6):.2f}" == "0.41" and f"{1.1 / 0.41:.1f}" == "2.7" and f"{1.8 * 252 * 2.5e-4 * 100:.1f}" == "11.3" and f"{1.8 * 252 * 5e-4 * 100:.1f}" == "22.7" and f"{1.1 * 15 / 38:.2f}" == "0.43")
says("r3", "items[7].explain.text", f"{1.2 * 252 * 2.5e-4 * 100:.1f}%"); says("r3", "items[5].widget.accept", f"{0.9 / lo_se(0.9, 3):.1f} errors")
says("l9", "quiz[3].explain.text", f"{0.8 / (1 / math.sqrt(2)):.1f} errors")
G_h35 = ns_of("h3", "items[5]"); dt3 = G_h35["drawdown_table"](ea, 3)
check("C h3 items[5] rule A's worst spell is July 2022 to August 2023, still open", dt3[0][0].startswith("2022-07") and dt3[0][1] == "2023-08-28" and dt3[0][2] is None)

# printed two-number arithmetic: every "a / b = c" and "a x b = c" in a learner-facing string must hold at the precision printed
NUM = r"(-?\d[\d,{}]*\.?\d*)"
ARI = re.compile(NUM + r"\s*(/|\\times|×)\s*" + NUM + r"\s*=\s*" + NUM + r"(?![\d.]*\s*(?:/|\\times|×|%|\\%))")
def _num(x): return float(x.replace("{,}", "").replace(",", "").replace("{", "").replace("}", ""))
def _dec(x): x = x.replace("{,}", "").replace(",", ""); return len(x.split(".")[1]) if "." in x else 0
def strings(v, p=""):
    if isinstance(v, dict):
        for k, x in v.items():
            if k not in ("prelude", "solution", "starter", "postlude", "source", "call", "setup", "expect", "mutants", "tests", "examples"):
                yield from strings(x, f"{p}.{k}" if p else k)
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from strings(x, f"{p}[{i}]")
    elif isinstance(v, str):
        yield p, v
n_ari = 0
for f in DOC:
    for p, s in strings(DOC[f]):
        t = s.replace("£", "").replace("\\,", "")
        for m in ARI.finditer(t):
            pre = t[max(0, m.start() - 12):m.start()]
            if re.search(r"[\d)}]\s*(/|\\times|×|\+|-|−|\^)\s*$", pre) or re.search(r"(sqrt|\^|\()\s*\{?$", pre):
                continue      # the tail of a longer expression
            a_, op, b_, c_ = m.groups(); val = _num(a_) / _num(b_) if op == "/" else _num(a_) * _num(b_); k = _dec(c_); n_ari += 1
            check(f"C printed arithmetic {FILES[f]} {p}: {m.group(0)}", abs(val - _num(c_)) <= 0.5001 * 10 ** (-k) + 1e-12, f"{a_} {op} {b_} = {val:.{k + 3}f}, printed {c_}")
check(f"C the arithmetic scan found equations to test ({n_ari})", n_ari > 40, str(n_ari))
N_ARI = n_ari
# l12 screens[4]: on a day with the same non-zero position as the day before (no trade), the strategy's return is position x buy and hold's
r124 = at("l12", "screens[4].canvas.params.rows"); pct = lambda x: float(x.replace("%", "").replace("−", "-").replace("+", ""))
bad124 = [r[0] for prev, r in zip(r124, r124[1:]) if pct(r[1]) != 0 and pct(r[1]) == pct(prev[1]) and abs(pct(r[2]) - pct(r[1]) * pct(r[3])) > 1e-9]
check("C l12 screens[4] table: held days earn position x the share's return", not bad124, f"days {bad124}: strategy return is not position x buy and hold on a day with no trade")
check("C l12 screens[4] hits and the 'bench' slip from the table", sum(pct(r[2]) > 0 for r in r124 if pct(r[1]) != 0) == 3 and sum(pct(r[1]) != 0 for r in r124) == 6 and sum(pct(r[3]) > 0 for r in r124) == 5)
# wording that a derivation or a named source contradicts (see the audit's findings)
x29 = at("l2", "screens[9].explain.text")
check("C l2 screens[9] explain: yfinance's unadjusted Close is still split-adjusted, so it is not called raw without saying so", "raw" not in x29.split("The alpha course")[0] or "split" in x29, x29)
x32 = at("l3", "screens[2].explain.text")
check("C l3 screens[2] explain: the order layer also reads the holding, so not every layer reads only the one before it", "reads only the one before it" not in x32 or "holding" in x32.split(".")[0], x32[:120])

# ------------------------------------------------------------------ D. Monte Carlo and fresh seeds (fixed seeds)
rng = np.random.default_rng(20261201)
# D1 Lo's standard error and the tail probabilities of l9 screens[8] (true annual Sharpe 1, iid normal daily returns)
for yrs, pj in ((1, 0.16), (3, 0.042), (4, 0.023)):
    x = rng.standard_normal((20000, 252 * yrs)) * 0.01 + 0.01 / SQ
    est = x.mean(axis=1) / x.std(axis=1, ddof=1) * SQ
    check(f"D1 Lo SE at {yrs} years of daily data", abs(est.std() / lo_se(1.0, yrs) - 1) < 0.03, f"simulated {est.std():.4f} formula {lo_se(1.0, yrs):.4f}")
    check(f"D1 P(measured Sharpe < 0) at {yrs} years", abs((est < 0).mean() - pj) < 0.006, f"{(est < 0).mean():.4f} vs {pj}")
check("D1 l9 screens[10] SE is about 1/sqrt(years) with daily data", all(abs(lo_se(s_, y) * math.sqrt(y) - 1) < 0.005 for s_ in (0, 1, 2) for y in (1, 4, 10)))
# D2 the same formula on 18 monthly returns (l9 screens[11]): large-sample formula against the simulated spread
x = rng.standard_normal((200000, 18)) + 1.4 / math.sqrt(12)
est18 = x.mean(axis=1) / x.std(axis=1, ddof=1) * math.sqrt(12)
said_large = any(w_ in at("l9", p_) for p_ in ("screens[8].prose", "screens[11].prose", "screens[11].explain.text", "screens[10].prose") for w_ in ("long sample", "large sample", "large-sample", "long run of returns", "wider"))
check("D2 l9 screens[11] Lo's large-sample SE describes 18 monthly returns to within 5%, or the lesson says it is a large-sample result", abs(est18.std() / lo_se(1.4, 1.5, 12) - 1) < 0.05 or said_large,
      f"simulated sd of the measured annual Sharpe {est18.std():.3f}, formula {lo_se(1.4, 1.5, 12):.3f} (ratio {est18.std() / lo_se(1.4, 1.5, 12):.3f})")
# D3 annualising by sqrt(periods): exact for independent returns, overstated under positive autocorrelation (l9 screens[7], h3 items[0].a6)
def ann_ratio(phi, n=120000):
    e = rng.standard_normal(n * 12); r = np.empty(n * 12); prev = 0.0
    for t in range(n * 12):
        prev = phi * prev + e[t]; r[t] = prev
    r = 0.3 + r; y = r.reshape(n, 12).sum(axis=1)
    return (r.mean() / r.std() * math.sqrt(12)) / (y.mean() / y.std())
r0, rp = ann_ratio(0.0, 20000), ann_ratio(0.3, 20000)
check("D3 sqrt(12) is right for independent months", abs(r0 - 1) < 0.03, f"{r0:.3f}")
check("D3 sqrt(12) overstates the annual Sharpe under positive autocorrelation", rp > 1.15, f"{rp:.3f}")
# D4 leverage leaves mean/sd unchanged (l9 screens[1])
check("D4 leverage invariance", all(abs(np.mean(np.array(ten) * k) / np.std(np.array(ten) * k, ddof=1) - m10 / s10) < 1e-12 for k in (0.5, 2, 3)))
# D5 order of returns: same Sharpe and final value, clustered losses give the deepest drawdown (l10 screens[3], r3 items[4])
worse = 0
for _ in range(2000):
    r = rng.standard_normal(60) * 0.01 + 0.0005
    clustered = np.r_[np.sort(r[r >= 0]), np.sort(r[r < 0])]
    mdd = lambda z: float((np.cumprod(1 + z) / np.maximum.accumulate(np.r_[1.0, np.cumprod(1 + z)])[1:] - 1).min())
    worse += mdd(clustered) <= mdd(rng.permutation(r)) + 1e-12
check("D5 a single run of losses is never shallower than a shuffle", worse == 2000, f"{worse}/2000")
# D6 maximum drawdown as one sample's extreme (l10 screens[11])
def mdd_paths(sr, vol, n=1260, m_=20000):
    r = rng.standard_normal((m_, n)) * vol / SQ + sr * vol / 252
    e = np.cumprod(1 + r, axis=1); pk = np.maximum.accumulate(np.maximum(e, 1.0), axis=1)
    return (e / pk - 1).min(axis=1)
p15 = []
for sr in (0.5, 1.0, 1.5):
    lo_, hi_ = 0.01, 0.6
    for _ in range(16):
        mid = (lo_ + hi_) / 2
        if np.median(mdd_paths(sr, mid, m_=3000)) < -0.12: hi_ = mid
        else: lo_ = mid
    xs = mdd_paths(sr, mid); p15.append(float((xs <= -0.15).mean()))
    check(f"D6 calibration: median five-year maximum drawdown is -12% (Sharpe {sr})", abs(np.median(xs) + 0.12) < 0.006, f"{np.median(xs):.4f}")
check("D6 l10 screens[11] explain: a cut 3 points below the typical worst triggers on roughly one in four", all(0.18 <= p <= 0.32 for p in p15) and "roughly one in four" in at("l10", "screens[11].explain.text"), str(np.round(p15, 3)))
med = [float(np.median(mdd_paths(1.0, 0.10, n=252 * y, m_=4000))) for y in (1, 5, 10)]
check("D6 l10 screens[11] maximum drawdown grows with the length of the sample", med[0] > med[1] > med[2], str(np.round(med, 3)))
# D7 beta of a rule long on a random half of the days (l12 quiz[0])
b_ = rng.standard_normal(200000) * 0.012; on = rng.random(200000) < 0.5; s_ = np.where(on, b_, 0.0)
check("D7 beta of random half exposure is about 0.5", abs(np.cov(s_, b_)[0, 1] / b_.var() - 0.5) < 0.01)
# D8 dropping flat days overstates the Sharpe by about sqrt(2) when half the days are flat (l9 screens[5])
act = rng.standard_normal(126000) * 0.01 + 0.0008; alld = np.r_[act, np.zeros(126000)]
check("D8 active-days Sharpe over all-days Sharpe is about sqrt(2)", abs((act.mean() / act.std()) / (alld.mean() / alld.std()) - math.sqrt(2)) < 0.02)
# D9 l5 on fresh seeds: the same-bar rule is a leak on every seed; the honest edge is small; the next open keeps less on average
def l5_seed(seed, f=0.5, n=1260, mu=0.0003, sigma=0.012, phi=0.06):
    g = np.random.default_rng(seed); eps = sigma * g.standard_normal(n); r = np.empty(n); prev = 0.0
    for t in range(n):
        r[t] = mu + phi * prev + eps[t]; prev = r[t] - mu
    c = 100 * np.exp(np.cumsum(r)); o = np.r_[100.0, c[:-1]] * np.exp(f * r + 0.002 * g.standard_normal(n))
    l = pd.Series(np.log(c)).diff(); sg = np.sign(l); lo = pd.Series(np.log(o))
    return sh((sg * l).fillna(0)), sh((sg.shift(1) * l).fillna(0)), sh((sg.shift(1) * (lo.shift(-1) - lo)).fillna(0))
check("D9 l5_seed reproduces make_bars()", abs(l5_seed(2301)[1] - sh(honest)) < 1e-9 and abs(l5_seed(2301)[2] - nx05) < 1e-9)
F5 = np.array([l5_seed(s) for s in range(1, 201)]); F51 = np.array([l5_seed(s, 1.0)[2] for s in range(1, 101)])
check("D9 same-bar Sharpe is far above 2 on 200 fresh seeds", F5[:, 0].min() > 15, f"min {F5[:, 0].min():.1f}")
check("D9 honest lookback-1 Sharpe is modest on fresh seeds (mean under 1.2, never above 2.5)", 0.3 < F5[:, 1].mean() < 1.2 and F5[:, 1].max() < 2.5, f"mean {F5[:, 1].mean():.2f} range {F5[:, 1].min():.2f}..{F5[:, 1].max():.2f}")
check("D9 the next-open fill keeps less than the close fill on average over fresh seeds", F5[:, 2].mean() < F5[:, 1].mean() - 0.1, f"{F5[:, 2].mean():.3f} vs {F5[:, 1].mean():.3f}")
check("D9 with all of the move overnight the next-open fill keeps about nothing on average", abs(F51.mean()) < 0.15, f"{F51.mean():.3f}")
# D10 l6, l7, l8, l11 on fresh seeds
fr = [mb(seed=s) for s in range(1, 13)]
def n_traded(b, lb): return float(G["orders_from_targets"](tp(ms(b["close"], lb), 10_000)).iloc[:-1].abs().sum())
rat = [n_traded(b, 1) / n_traded(b, 2) for b in fr]
check("D10 l6 lookback 1 trades about 1.6 times lookback 2's shares on fresh seeds", 1.45 < np.mean(rat) < 1.75, f"mean {np.mean(rat):.2f} range {min(rat):.2f}..{max(rat):.2f}")
mono = all(sh(run(1, costs=lambda a, p: tc(a, p, half_spread_bp=5.0), b=b)["equity"].diff().dropna() / 1e6) < sh(run(1, b=b)["equity"].diff().dropna() / 1e6) for b in fr)
check("D10 l6 a higher cost lowers the Sharpe on every fresh seed", mono)
check("D10 l8 a constant scale leaves the Sharpe unchanged on fresh seeds (engine B = engine A)", all(abs(sh(he(b)["equity"].diff().dropna()) - sh(se(b)["equity"].diff().dropna())) < 2e-3 for b in fr[:6]))
check("D10 l8 the check passes the honest engines and fails engines B and C on fresh seeds", all(lc(he, b.iloc[:400], c_) and lc(G8["honest_engine_with_costs"], b.iloc[:400], c_) and not lc(se, b.iloc[:400], c_) and not lc(pe, b.iloc[:400], c_) for b in fr[:4] for c_ in (100, 200, 300)))
cap = np.array([ct(mb(seed=s), 2, [1e4, 1e5, 1e6, 1e7], 1.0) for s in range(1, 41)])
check("D10 l11 net Sharpe never rises with book size on 40 fresh seeds", bool((np.diff(cap, axis=1) < 0).all()))
neg = int((cap[:, 2] < 0).sum())
says("l11", "screens[11].explain.text", f"{neg} of 40 fresh seeds", f"{cap[:, 0].min():.2f}".replace("-", "−"), f"{cap[:, 0].max():.2f}")
cap2 = np.array([ct(mb(seed=s), 2, [1e4, 1e6], 1.0) for s in range(3001, 3041)])
check("D10 l11 on another 40 seeds impact still turns the rule into a loss at £1m on nearly all", (cap2[:, 1] < 0).sum() >= 36, f"{int((cap2[:, 1] < 0).sum())} of 40")
imp7 = []
for b in fr[:6]:
    t2f = tp(ms(b["close"], 2), 10_000)
    imp7.append([sh(bwi(b, t2f, 1_000_000, sc)["equity"].diff().dropna() / (1e6 * sc)) for sc in (0.01, 0.1, 1, 10)] + [sh(bwi(b, t2f, 1_000_000, sc, c=0.0)["equity"].diff().dropna() / (1e6 * sc)) for sc in (0.01, 10)])
imp7 = np.array(imp7)
check("D10 l7 with impact the Sharpe falls with the book on fresh seeds; without it, it does not move", bool((np.diff(imp7[:, :4], axis=1) < 0).all()) and bool((abs(imp7[:, 4] - imp7[:, 5]) < 0.01).all()))

# ------------------------------------------------------------------ E. wrong programs
def sol(f, path): return W(f, path)["solution"]
def mut(f, path, name, expect, pairs=None, src=None):
    s = sol(f, path) if src is None else src
    for a, b in (pairs or []):
        assert a in s, f"mutant {name}: text not in the solution: {a!r}"
        s = s.replace(a, b)
    return {"file": FILES[f] + ".json", "f": f, "path": path, "name": name, "expect": expect, "src": s}
M = []
# l2 screens[2]: test-1 downloaded twice; test-4 index as text; test-6 empty frame written
M.append(mut("l2", "screens[2]", "no file check", "test-1", [("    if os.path.exists(path):                 # the file is already there\n        return pd.read_csv(path, index_col=0, parse_dates=True)\n", "")]))
M.append(mut("l2", "screens[2]", "index read back as text", "test-4", [("index_col=0, parse_dates=True", "index_col=0")]))
M.append(mut("l2", "screens[2]", "empty frame written", "test-6", [("    if df.empty:                             # an empty frame is never written\n        return df\n", "")]))
# l3 screens[6]: the plain t.diff() (day 0 left NaN) meets the test-1 line, which speaks of the flip
M.append(mut("l3", "screens[6]", "day 0 order left NaN", "test-1", [("    orders.iloc[0] = t.iloc[0]            # day 0 builds its target from nothing\n", "")]))
# l7 screens[7]
M.append(mut("l7", "screens[7]", "no abs: a sale raises", "test-3", [("math.sqrt(abs(qty) / adv_shares)", "math.sqrt(qty / adv_shares)")]))
M.append(mut("l7", "screens[7]", "a negative impact on a sale", "test-3", [("return c * sigma", "return np.sign(qty) * c * sigma")]))
M.append(mut("l7", "screens[7]", "a capped sale loses its sign", "test-8", [("return int(np.sign(qty)) * min(abs(int(qty)), cap)", "return min(abs(int(qty)), cap)")]))
M.append(mut("l7", "screens[7]", "share of volume: divides by a zero volume", "test-10", [("    cap = int(max_participation * volume)          # whole shares\n    return int(np.sign(qty)) * min(abs(int(qty)), cap)",
                                                                                         "    if abs(qty) / volume > max_participation:\n        return int(np.sign(qty)) * int(max_participation * volume)\n    return int(qty)")]))
# l8 screens[4]: the authored mutants, replayed (grade-all cannot reach this file: its pytest widget stops Pyodide in node)
for mm_ in W("l8", "screens[4]")["mutants"]:
    M.append(mut("l8", "screens[4]", "authored: " + mm_["symptom"], f"test-{mm_['test']}", src=mm_["source"]))
M.append(mut("l8", "screens[4]", "solution", "pass"))
# h1 items[1]
M.append(mut("h1", "items[1]", "keeps the first print", "test-4", [('duplicated(keep="last")', 'duplicated(keep="first")')]))
M.append(mut("h1", "items[1]", "fills the first of a run of two", "test-7", [("lone = c.isna() & c.shift(1).notna() & c.shift(-1).notna()", "lone = c.isna() & c.shift(1).notna()")]))
M.append(mut("h1", "items[1]", "works on the input frame", "test-9", [("out = df.copy()", "out = df")]))
# h1 items[8]: the test-14 line blames the relative tolerance; with rtol=0 and the default atol the lists still pass
M.append(mut("h1", "items[8]", "rtol=0 but the default atol", "test-14", [("np.allclose(a, b, rtol=0, atol=1e-9)", "np.allclose(a, b, rtol=0)")]))
# h2 items[1]
M.append(mut("h2", "items[1]", "tries cut 0", "test-1", [("range(1, 6)", "range(0, 6)")]))
M.append(mut("h2", "items[1]", "three early cuts only", "test-5", [("range(1, 6)", "range(1, 4)")]))
M.append(mut("h2", "items[1]", "cuts fixed for 400 bars", "test-7", [("[n * k // 6 for k in range(1, 6)]", "[66, 133, 200, 266, 333]")]))
# h2 items[9]
H9 = sol("h2", "items[9]")
M.append(mut("h2", "items[9]", "compares with clean_engine", "test-3", src="import numpy as np\nimport pandas as pd\n\n\ndef test_never_peeks(engine):\n    bars = daily_bars(200)\n    assert np.allclose(engine(bars).to_numpy(), clean_engine(bars).to_numpy(), rtol=0, atol=1e-9)\n"))
M.append(mut("h2", "items[9]", "a handful of cuts", "test-5", [("for cut in range(1, len(bars)):", "for cut in (50, 100, 150):")]))
i3 = H9.index("        assert np.allclose(run[settled].iloc[cut]")
M.append(mut("h2", "items[9]", "no check on bar t's own shares and cash", "test-8", src=H9[:i3]))
M.append(mut("h2", "items[9]", "default relative tolerance", "test-9", [("rtol=0, atol=1e-9", "rtol=1e-5, atol=1e-8")]))

results = {}
if "--no-mutants" in ARGV or not PKGS:
    print("NOTE part E (Pyodide) not run: give --pkgs <local cdn> or set ZQ_LOCAL_CDN")
    check("E Pyodide mutants were run", "--no-mutants" in ARGV, "no --pkgs: the page-grader checks did not run")
else:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        json.dump(M, tf)
    out = subprocess.run(["node", os.path.join(HERE, "backtest-L1-3-concepts-r3-mutants.mjs"), PKGS, tf.name], capture_output=True, text=True, timeout=3000)
    os.unlink(tf.name)
    try:
        got = json.loads(out.stdout.strip().splitlines()[-1])
    except Exception:
        got = []; check("E node helper ran", False, (out.stderr or out.stdout)[-300:])
    for m_, g_ in zip(M, got):
        results[(m_["f"], m_["path"], m_["name"])] = g_["key"]
        check(f"E {m_['file']} {m_['path']} '{m_['name']}' first fails {m_['expect']}", g_["key"] == m_["expect"], f"got {g_['key']} {g_.get('error') or ''}")
        if m_["expect"].startswith("test-"):
            check(f"E {m_['file']} {m_['path']} has a byKey line for {m_['expect']}", m_["expect"] in at(m_["f"], m_["path"] + ".feedback.byKey"))
    # the two lines whose text does not fit the program that reaches them
    l36 = at("l3", "screens[6].feedback.byKey.test-1")
    check("E l3 screens[6] test-1 line also speaks to the plain t.diff() (day 0 left NaN), which reaches it",
          results.get(("l3", "screens[6]", "day 0 order left NaN")) != "test-1" or ("day 0" in l36 or "NaN" in l36), f"line: {l36}")
    h814 = at("h1", "items[8].feedback.byKey.test-14")
    check("E h1 items[8] test-14 line names the absolute part of the default tolerance (rtol=0 alone still passes the lists)",
          results.get(("h1", "items[8]", "rtol=0 but the default atol")) != "test-14" or "absolute" in h814 or "atol" in h814, f"line: {h814}")

# l8 screens[7]: the pytest widget, natively (prelude, learner source, postlude, then each hidden test)
DRIVER = r'''
import json, sys, os
spec = json.load(open(sys.argv[1])); src = open(sys.argv[2]).read()
g = {"__name__": "__main__"}
exec(spec["prelude"], g); g["__learner_source__"] = src
try:
    exec(src, g)
except Exception as e:
    print(json.dumps({"key": "error", "error": repr(e)[:120]})); sys.exit(0)
exec(spec["postlude"], g)
first = None
for i, t in enumerate(spec["tests"]):
    try:
        ok = eval(t["call"], g) == (eval(t["expect"], g) if isinstance(t["expect"], str) else t["expect"])
    except Exception as e:
        ok = False
    if not ok:
        first = i + 1; break
print(json.dumps({"key": "pass" if first is None else f"test-{first}"}))
'''
S87 = sol("l8", "screens[7]")
N87 = [
    ("solution", "pass", S87),
    ("cuts outside the data (0 and 400)", "test-1", S87.replace("(100, 200, 300)", "(0, 400)")),
    ("a cut at the end of the data", "test-2", S87.replace("(100, 200, 300)", "(len(bars),)")),
    ("a Sharpe threshold instead of lookahead_check", "test-3",
     "from engine_lib import make_bars, lookahead_check, engine, engine_with_costs, sharpe\n\n\ndef test_engine_does_not_peek():\n    m = engine(make_bars(400))\n    assert sharpe(m['equity'].diff().dropna() / 1e6) < 2\n\n\ndef test_engine_with_costs_does_not_peek():\n    m = engine_with_costs(make_bars(400))\n    assert sharpe(m['equity'].diff().dropna() / 1e6) < 2\n"),
    ("no test of engine_with_costs", "test-5", S87[:S87.index("def test_engine_with_costs_does_not_peek")] + "def test_second():\n    assert True\n"),
    ("second check not named test_", "test-5", S87.replace("def test_engine_with_costs_does_not_peek", "def check_engine_with_costs")),
    ("both checks in one function", "test-7", S87[:S87.index("def test_engine_with_costs_does_not_peek")].rstrip() + "\n        assert lookahead_check(engine_with_costs, bars, cut)\n"),
    ("a NameError before the tests", "error", "from engine_lib import make_bars, lookahead_check, engine, engine_with_costs\nbars = make_bar(400)\n"),
]
check("E l8 screens[7] mutant texts differ from the solution", all(s != S87 for n_, e_, s in N87[1:]))
spec87 = {k: W("l8", "screens[7]")[k] for k in ("prelude", "postlude", "tests")}
for name, expect, src in N87:
    with tempfile.TemporaryDirectory() as td:
        json.dump(spec87, open(os.path.join(td, "spec.json"), "w")); open(os.path.join(td, "src.py"), "w").write(src); open(os.path.join(td, "driver.py"), "w").write(DRIVER)
        r = subprocess.run([sys.executable, "driver.py", "spec.json", "src.py"], cwd=td, capture_output=True, text=True, timeout=900)
        try:
            key = json.loads(r.stdout.strip().splitlines()[-1])["key"]
        except Exception:
            key = "harness-error: " + (r.stderr or r.stdout)[-200:]
    check(f"E l8 screens[7] (native pytest) '{name}' first fails {expect}", key == expect, f"got {key}")
    if expect != "pass":
        check(f"E l8 screens[7] has a byKey line for {expect}", expect in at("l8", "screens[7].feedback.byKey"))

print(f"backtest L1-3 concepts r3: {N['run']} checks, {N['fail']} failed ({N_ARI} printed equations scanned, {len(M)} Pyodide programs, {len(N87)} native pytest programs)")
sys.exit(1 if N["fail"] else 0)
