#!/usr/bin/env python3
"""Concept checks for backtest L1 to L3, audit round 2 (blind).

Run from the repo root with the venv Python:
    python docs/reports/backtest-L1-3-concepts-r2.py
Every check loads the lesson JSON, pulls the value or sentence at its path and tests it against a
recomputation, a simulation with fixed seeds, or a replay of a wrong program through the widget's own
hidden tests. Exit 0 when the content is right. A check that fails because the content is wrong stays
failing (see FINDINGS in docs/reviews/audit-backtest-1-3-r2.md). One line per failure, one count line.
"""
import json, math, os, re, subprocess, sys, tempfile, warnings
import numpy as np, pandas as pd

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B = os.path.join(ROOT, "app/content/courses/backtest")
FILES = {}


def J(name):
    if name not in FILES:
        hit = [f for f in os.listdir(B) if f == name + ".json" or f.startswith(name + "-")]
        FILES[name] = json.load(open(os.path.join(B, hit[0])))
    return FILES[name]


def at(name, path):
    o = J(name)
    for tok in re.findall(r"[^.\[\]]+", path):
        o = o[int(tok)] if isinstance(o, list) else o[tok]
    return o


def nums(text):
    t = str(text).replace("−", "-").replace(",", "")
    return [float(x) for x in re.findall(r"-?\d+\.?\d*", t)]


FAILS, N = [], [0]


def check(tag, ok, detail=""):
    N[0] += 1
    if not ok:
        FAILS.append(tag)
        print(f"FAIL {tag}: {detail}")


def says(tag, name, path, value, tol):
    """The sentence at path prints a number within tol of value."""
    text = at(name, path)
    check(tag, any(abs(x - value) <= tol for x in nums(text)), f"{name} {path} does not print {value:.6g} (±{tol}): {str(text)[:110]}")


def key(tag, name, path, value, tol=None):
    w = at(name, path)
    a = w["answer"] if isinstance(w, dict) else w
    t = tol if tol is not None else (w.get("tol", {}).get("abs", 0) if isinstance(w, dict) else 0)
    check(tag, abs(float(a) - value) <= max(t, 1e-9), f"{name} {path} key {a} against {value:.6g}")


def slip(tag, name, path, wid, value):
    ws = {w["id"]: w for w in at(name, path)["wrong"]}
    check(tag, wid in ws and abs(ws[wid]["value"] - value) <= max(ws[wid].get("tol", {}).get("abs", 0), 1e-9), f"{name} {path} wrong[{wid}] against {value:.6g}")


# ---------------------------------------------------------------- the engine, as the lessons define it
G = {}
for nm, p in (("l12", "screens[9].widget"), ("l7", "screens[8].widget"), ("l11", "screens[10].widget"), ("l8", "screens[4].widget")):
    w = at(nm, p)
    exec(w["prelude"], G)
    exec(w["solution"], G)
exec(at("homework-3", "items[6].widget.solution"), G)
make_bars, sharpe, backtest = G["make_bars"], G["sharpe"], G["backtest"]
tp, ms, trade_cost = G["target_positions"], G["momentum_signal"], G["trade_cost"]
bars = make_bars()
close = bars["close"]
SEEDS = list(range(1, 41))


def run(lb, units=10_000, costs=None, b=None):
    b = bars if b is None else b
    return backtest(b, tp(ms(b["close"], lb), units), costs=costs)


# ---------------------------------------------------------------- level 1
def level1():
    # l1: counts, calendar, centred windows
    key("l1.s2", "l1", "screens[2].widget", 8)
    vt = np.sign(close.pct_change(3)).fillna(0)
    dis = int((vt != np.sign(close.pct_change(3).shift(-1)).fillna(0)).sum())
    says("l1.q3.337", "l1", "quiz[3].prose", dis, 0)
    says("l1.q3.why", "l1", "quiz[3].widget.options[2].why", dis, 0)
    d = pd.Timestamp("2020-03-10")
    check("l1.s4.calendar", d.day_name() == "Tuesday" and pd.Timestamp("2020-02-29").month == 2, "10 March 2020 is not a Tuesday in a leap year")
    s = pd.Series(range(40), dtype=float)
    c10 = s.rolling(10, center=True).mean()
    check("l1.q2.centre10", abs(c10[20] - np.mean(range(15, 25))) < 1e-9 and "t - 5" in at("l1", "quiz[2].explain.text") and "t + 4" in at("l1", "quiz[2].explain.text"), "rolling(10, center=True) window is not t-5..t+4")
    c5 = s.rolling(5, center=True).mean()
    check("l1.s7.centre5", abs(c5[7] - np.mean([5, 6, 7, 8, 9])) < 1e-9 and at("l1", "screens[7].widget.answer") == ["c5", "c6", "c7", "c8", "c9"], "rolling(5, center=True) at 7 is not bars 5..9")
    c20 = s.rolling(20, center=True).mean()
    check("hw1.peek.nine", abs(c20[20] - np.mean(range(10, 30))) < 1e-9 and "nine bars ahead" in at("homework-1", "items[4].explain.text"), "rolling(20, center=True) does not reach nine bars ahead")
    key("l1.q1", "l1", "quiz[1].widget", int(close.pct_change(20).isna().sum()))
    key("rev1.calls", "review-1", "items[0].widget", 250 * 251 / 2)
    check("rev1.known", pd.Timestamp("2020-05-14").day_name() == "Thursday", "14 May 2020 is not a Thursday")
    fwd = close.shift(-5) / close - 1                       # the return over the next five bars
    neg = close.pct_change(-5)
    agree = float((np.sign(neg) == np.sign(fwd))[fwd.notna() & (fwd != 0)].mean())
    check("rev1.vector.neg", not ("That is the future return" in at("review-1", "items[1].widget.options[2].why") and agree < 0.01), f"FINDING 5: the line calls pct_change(-5) 'the future return'; its sign matches the next five bars' return on {agree:.0%} of bars (it is close[t] / close[t+5] - 1)")
    # fix pass: the line now says what pct_change(-5) is (close[t] / close[t+5] - 1) and that its sign is opposite to the coming return
    why = at("review-1", "items[1].widget.options[2].why")
    check("rev1.vector.neg.def", np.allclose(neg.dropna(), (close / close.shift(-5) - 1).dropna(), rtol=0, atol=1e-12) and "five bars ahead, minus 1" in why, "pct_change(-5) is not close[t] / close[t+5] - 1, or the line does not say so")
    check("rev1.vector.neg.sign", ("sign is opposite" not in why) or agree == 0.0, f"the line says the sign is opposite to the coming return; it agrees on {agree:.1%} of bars")
    # l2: table rows, dates
    rows = at("l2", "screens[4].canvas.params.rows")
    f = lambda r, i: float(r[i].replace(",", "").replace("−", "-")) if r[i] else float("nan")
    bad = []
    for i, r in enumerate(rows):
        o, h, l, c, v = (f(r, k) for k in range(1, 6))
        dup = i > 0 and rows[i - 1][0] == r[0]
        if dup or c != c or h < max(o, c) or l > min(o, c) or v < 0:
            bad.append(f"r{i}")
    check("l2.s4.rows", bad == at("l2", "screens[4].widget.answer"), f"rows breaking a check: {bad}")
    says("l2.s4.r7", "l2", "screens[4].explain.text", f(rows[7], 2), 0.001)
    says("l2.s4.r9", "l2", "screens[4].explain.text", f(rows[9], 3), 0.001)
    says("l2.s4.r8", "l2", "screens[4].feedback.byKey.r8", f(rows[8], 2), 0.001)
    n3 = len(pd.bdate_range("2019-01-02", "2021-12-31"))
    says("l2.s6.783", "l2", "screens[6].canvas.params.lines[2]", n3, 0)
    check("l2.s8.end", str(bars.index[-1].date()) == "2023-10-31", "1,260 business days from 2019-01-02 do not end on 2023-10-31")
    bc = int(np.busday_count("2020-03-06", "2020-03-20"))
    says("l2.q2.busday", "l2", "quiz[2].explain.text", bc, 0)
    check("l2.q2.friday", pd.Timestamp("2020-03-06").day_name() == "Friday" and bc - 1 == 9, "6 March 2020 / nine missing days")
    exec(at("l2", "screens[5].widget.prelude"), G)
    pg = G["planted"]("gap")
    d = pg.index.values.astype("datetime64[D]")
    says("l2.s5.t9", "l2", "screens[5].feedback.byKey.test-9", int(np.busday_count(d[:-1], d[1:]).max()), 0)
    key("l2.q1", "l2", "quiz[1].widget", 3)
    # l3: sizing and orders
    key("l3.s0", "l3", "screens[0].widget", 0.4 * 10_000 - 0.25 * 10_000)
    key("l3.s1", "l3", "screens[1].widget", -0.5 * 10_000 - 2_500)
    tg = [0, 4000, 4000, 10000, -10000, -10000, 0]
    od = np.diff(tg, prepend=0)
    check("l3.s4", [r[2]["answer"] for r in at("l3", "screens[4].widget.rows")] == list(od), f"orders {list(od)}")
    key("l3.s7", "l3", "screens[7].widget", 10 * 4000)
    key("l3.q0", "l3", "quiz[0].widget", 0.6 * 5000)
    key("l3.q1", "l3", "quiz[1].widget", -3000 - 2000)
    t3 = [0, 3000, 3000, -2000, -2000, 1000]
    key("l3.q3", "l3", "quiz[3].widget", np.abs(np.diff(t3, prepend=0)).sum())
    slip("l3.q3.sum", "l3", "quiz[3].widget", "sum", np.diff(t3, prepend=0).sum())
    check("l3.s9", abs(0.05 * 2_000_000 - 100_000) < 1e-9 and 50e6 / 100 == 500_000 and "100,000" in at("l3", "screens[9].widget.options[0].text"), "5% of ADV")
    sig = [float("nan"), float("nan"), 0.4, 0.4, -0.6, 1.3, 0]
    tgt = np.round(np.clip(np.nan_to_num(sig), -1, 1) * 5000)
    key("hw1.traded", "homework-1", "items[3].widget", np.abs(np.diff(tgt, prepend=0)).sum())
    slip("hw1.traded.noclip", "homework-1", "items[3].widget", "noclip", np.abs(np.diff(np.round(np.nan_to_num(sig) * 5000), prepend=0)).sum())
    key("rev1.order", "review-1", "items[5].widget", -0.25 * 8000 - 1000)
    # l4: the ledger
    P = G["Portfolio"]
    p = P(10_000)
    led = []
    for q, px, cost, cl in [(100, 50.10, 1, 50.40), (0, 0, 0, 49.80), (50, 49.70, 1, 50.20), (-150, 50.60, 1, 50.90), (-80, 51.00, 1, 51.30), (0, 0, 0, 50.80)]:
        p.fill(q, px, cost)
        led.append((round(p.cash, 2), p.shares, round(p.equity(cl), 2)))
    r0, r3, r4 = at("l4", "screens[0].widget.rows"), at("l4", "screens[3].widget.rows"), at("l4", "screens[4].widget.rows")
    check("l4.s0", (r0[1][2]["answer"], r0[1][4]["answer"], r0[2][2]["answer"], r0[2][4]["answer"]) == (led[0][0], led[0][2], led[1][0], led[1][2]), str(led[:2]))
    check("l4.s3", (r3[1][2]["answer"], r3[1][4]["answer"], r3[2][2]["answer"], r3[2][3]["answer"], r3[2][4]["answer"]) == (led[2][0], led[2][2], led[3][0], led[3][1], led[3][2]), str(led[2:4]))
    check("l4.s4", (r4[1][2]["answer"], r4[1][3]["answer"], r4[1][4]["answer"]) == led[4], str(led[4]))
    key("l4.s5", "l4", "screens[5].widget", led[5][2] - led[4][2])
    key("l4.s1", "l4", "screens[1].widget", (10_000 - 4989) / 100)
    key("l4.s2", "l4", "screens[2].widget", (4989 + 100 * 50.10) - 10_000)
    says("l4.s9", "l4", "screens[9].hints[1].text", 61240 / 3062, 1e-9)
    key("l4.q0", "l4", "quiz[0].widget", 10_000 - 200 * 25.05 - 1)
    key("l4.q1", "l4", "quiz[1].widget", 4989 + 200 * 25.30)
    key("l4.q3", "l4", "quiz[3].widget", -120 * (37.10 - 36.75))
    key("rev1.short", "review-1", "items[7].widget", 12_000 + 150 * 40 - 1.5 - 150 * 39.20)
    slip("rev1.short.fill", "review-1", "items[7].widget", "fill", 12_000 - 1.5)
    key("hw1.ledger", "homework-1", "items[5].widget", 25_000 - 300 * 40.20 - 2 + 500 * 41.00 - 2 - 200 * 40.60)
    slip("hw1.ledger.fill", "homework-1", "items[5].widget", "fill", 33_436 - 200 * 41.00)
    # homework 1: the engine's trade count and the long-form claims
    exec(at("homework-1", "items[0].widget.prelude"), G)
    exec(at("homework-1", "items[0].widget.solution"), G)
    b60 = make_bars(60)
    dec = lambda h: 100 * G["decide_mom"](h, 3)
    e0, e1 = G["run_loop_with_portfolio"](b60, dec, 10_000), G["run_loop_with_portfolio"](b60, dec, 10_000, 1.0)
    tgs = G["run_loop"](b60, dec)
    ntr = int((np.diff(tgs, prepend=0) != 0).sum())
    says("hw1.trades", "homework-1", "items[0].explain.text", ntr, 0)
    check("hw1.fee", abs((e0[-1] - e1[-1]) - ntr) < 1e-6, f"fee total {e0[-1] - e1[-1]:.2f} against {ntr} trades")
    pc = close.pct_change()
    honest = sharpe((pc > 0).astype(int).shift(1) * pc)
    check("hw1.longform.below1", honest < 1 and "below 1" in at("homework-1", "items[6].model") and "seeded data" in at("homework-1", "items[6].model"), f"honest long-or-flat sign rule Sharpe {honest:.3f} on make_bars()")
    cut = 800
    a = (close.pct_change().shift(-1) > 0).astype(int)
    b_ = (close.iloc[:cut].pct_change().shift(-1) > 0).astype(int)
    check("hw1.longform.cut", int((a.iloc[:cut] != b_).sum()) <= 1 and (a.iloc[:cut - 1] == b_.iloc[:-1]).all(), "shift(-1) positions change beyond the last row before the cut")
    exec(at("homework-1", "items[8].widget.prelude").replace("__learner_source__", "''"), G)
    exec(at("homework-1", "items[8].widget.solution"), G)
    ex = eval(at("homework-1", "items[8].widget.tests[0].expect"))
    check("hw1.breakout.hand", np.allclose(G["breakout_loop"](G["HAND"], 3), ex, atol=1e-9) and np.allclose(G["breakout_vector"](G["HAND"], 3), ex, atol=1e-9), "hand series")
    ref, dr = np.array(G["_ref"](G["walk"](300, 11), 15)), np.array(G["_drift"](G["walk"](300, 11), 15))
    check("hw1.breakout.t14", np.allclose(ref, dr) and not np.allclose(ref, dr, rtol=0, atol=1e-9) and abs(np.abs(ref - dr).max() - 5e-9) < 1e-12, "default allclose on a 5e-9 drift")


# ---------------------------------------------------------------- level 2
def level2():
    lr = np.log(close).diff().fillna(0.0)          # day 0 is flat: no return to sign
    sg = np.sign(lr)
    leak, hon = sharpe(sg * lr), sharpe((sg.shift(1) * lr).fillna(0.0))
    for p in ("screens[0].prose", "screens[7].widget.options[0].text", "summary.ideas[1]"):
        says("l5.leak " + p, "l5", p, leak, 0.006)
    says("l5.honest", "l5", "screens[0].widget.options[1].why", hon, 0.006)
    says("l5.25x", "l5", "screens[0].widget.options[3].why", leak / hon, 0.6)
    end = 100 * math.exp(float((sg.shift(1) * lr).sum()))
    says("l5.221", "l5", "screens[0].widget.options[2].why", end, 0.6)
    check("l5.s0.series", abs(at("l5", "screens[0].canvas.params.series[1].values")[-1] - end) < 0.02, f"dashed line ends at {end:.2f}")
    rng_f = np.linspace(0, 1, 11)
    nx, cc = at("l5", "screens[1].canvas.params.params.nx"), at("l5", "screens[1].canvas.params.params.cc")

    def rebuilt(f, seed=2301, n=1260, mu=0.0003, sigma=0.012, phi=0.06):
        rng = np.random.default_rng(seed)
        eps = sigma * rng.standard_normal(n)
        r = np.empty(n)
        prev = 0.0
        for t in range(n):
            r[t] = mu + phi * prev + eps[t]
            prev = r[t] - mu
        c = 100 * np.exp(np.cumsum(r))
        o = np.r_[100.0, c[:-1]] * np.exp(f * r + 0.002 * rng.standard_normal(n))
        return pd.Series(o), pd.Series(c)

    def nx_cc(f, seed=2301):
        o, c = rebuilt(f, seed)
        s = np.sign(np.log(c).diff()).shift(1).fillna(0.0)       # decided at the last close
        return sharpe((s * (np.log(o.shift(-1)) - np.log(o))).iloc[:-1]), sharpe(s * np.log(c).diff().fillna(0.0))

    mine = [nx_cc(f) for f in rng_f]
    check("l5.s1.nx", max(abs(a - b[0]) for a, b in zip(nx, mine)) < 0.02, f"next-open Sharpe by overnight share {[round(m[0], 3) for m in mine]}")
    check("l5.s1.cc", max(abs(a - b[1]) for a, b in zip(cc, mine)) < 0.01, f"close fill {mine[0][1]:.4f}")
    key("l5.s1.key", "l5", "screens[1].widget", mine[5][0])
    check("l5.s1.monotone", all(nx[i] > nx[i + 1] for i in range(10)) and abs(nx[-1]) < 0.1 and "nothing is left" in at("l5", "screens[1].explain.text"), "next-open Sharpe does not fall to about 0 at share 1.0")
    # fresh seeds: the leak dwarfs the honest rule on every seed; the next-open fill keeps less than the close fill on average
    fr = []
    for sd in SEEDS:
        c = make_bars(seed=sd)["close"]
        l = np.log(c).diff().fillna(0.0)
        s = np.sign(l)
        fr.append((sharpe(s * l), sharpe((s.shift(1) * l).fillna(0.0)), nx_cc(0.5, sd)[0], nx_cc(1.0, sd)[0]))
    fr = np.array(fr)
    check("l5.fresh.leak", fr[:, 0].min() > 18 and fr[:, 1].max() < 2.5, f"leak {fr[:, 0].min():.1f}..{fr[:, 0].max():.1f}, honest {fr[:, 1].min():.2f}..{fr[:, 1].max():.2f}")
    check("l5.fresh.nextopen", fr[:, 2].mean() < fr[:, 1].mean() - 0.1 and abs(fr[:, 3].mean()) < 0.25, f"means: close fill {fr[:, 1].mean():.2f}, next open {fr[:, 2].mean():.2f}, share 1.0 {fr[:, 3].mean():.2f}")
    key("l5.s3", "l5", "screens[3].widget", 1000 * (101.10 - 100.40))
    check("l5.s4.holiday", pd.Timestamp("2019-05-27").day_name() == "Monday" and pd.Timestamp("2022-08-26").day_name() == "Friday" and pd.Timestamp("2022-08-30").day_name() == "Tuesday", "bank holiday dates")
    key("l5.q1", "l5", "quiz[1].widget", 2000 * 49.60)
    key("l5.q3", "l5", "quiz[3].widget", 39)
    exec(at("l5", "screens[6].widget.prelude"), G)
    hb = G["hand_bars"]()
    ex = eval(at("l5", "screens[6].widget.tests[0].expect"))
    got = backtest(hb, [0, 100, 100, -100, -100, 0], 10_000).round(2).values.tolist()
    check("l5.s6.hand", got == ex and got[-1][2] == 10350.0 and "10,350" in at("l5", "screens[6].explain.text"), str(got[-1]))
    # l6
    g0 = run(1)["equity"]
    od = G["orders_from_targets"](tp(ms(close, 1), 10_000))
    fl = G["fill_at_next_open"](od, bars)
    q = od.shift(1).reindex(fl.index).abs()
    traded, comm, gross = float((q * fl).sum()), float(sum(max(0.005 * x, 1.0) for x in q)), float(g0.iloc[-1] - 1e6)
    pr = at("l6", "screens[1].prose")
    check("l6.s1.gross", any(abs(x - gross) < 1 for x in nums(pr)) and any(abs(x - comm) < 1 for x in nums(pr)) and abs(traded / 1e9 - 1.37) < 0.005, f"gross {gross:.0f}, commission {comm:.0f}, traded {traded / 1e9:.3f}bn")
    key("l6.s1.key", "l6", "screens[1].widget", (gross - comm) / (traded / 1e4))
    slip("l6.s1.nocomm", "l6", "screens[1].widget", "no-comm", gross / (traded / 1e4))
    sd = lambda e: sharpe(e.diff().dropna() / 1e6)
    says("l6.s1.060", "l6", "screens[1].prose", sd(g0), 0.006)
    vals = at("l6", "screens[9].canvas.state.values")
    shares = {}
    for lb, kk in ((1, "lb1"), (2, "lb2")):
        mine = {"g": sd(run(lb)["equity"])}
        for h, c in ((1, "c1"), (2.5, "c25"), (5, "c5"), (10, "c10")):
            mine[c] = sd(run(lb, costs=lambda q, p, h=h: trade_cost(q, p, half_spread_bp=h))["equity"])
        check(f"l6.s9.{kk}", all(abs(vals[kk][c] - mine[c]) < 0.002 for c in mine), str({c: round(v, 3) for c, v in mine.items()}))
        shares[lb] = float(G["orders_from_targets"](tp(ms(close, lb), 10_000)).iloc[:-1].abs().sum())
    says("l6.s9.ratio", "l6", "screens[9].explain.text", shares[1] / shares[2], 0.06)
    check("l6.s9.flip", vals["lb1"]["g"] > vals["lb2"]["g"] and vals["lb1"]["c1"] < vals["lb2"]["c1"] and abs(vals["lb2"]["c5"]) < 0.02 and vals["lb1"]["c5"] < 0, "order of the two lookbacks by cost")
    fr = [(lambda b: float(G["orders_from_targets"](tp(ms(b["close"], 1), 1)).abs().sum() / G["orders_from_targets"](tp(ms(b["close"], 2), 1)).abs().sum()))(make_bars(seed=s)) for s in SEEDS]
    check("l6.fresh.ratio", 1.35 < min(fr) and max(fr) < 1.9, f"lookback 1 over lookback 2 shares traded on fresh seeds {min(fr):.2f}..{max(fr):.2f}")
    b250 = make_bars(250)
    t250 = tp(ms(b250["close"], 1), 10_000)
    paid = float(backtest(b250, t250)["equity"].iloc[-1] - backtest(b250, t250, costs=trade_cost)["equity"].iloc[-1])
    says("l6.s6.paid", "l6", "screens[6].feedback.correct", paid, 0.01)
    key("l6.s0", "l6", "screens[0].widget", 500 * 0.02)
    key("l6.s3", "l6", "screens[3].widget", trade_cost(100, 100.0))
    key("l6.s8", "l6", "screens[8].widget", trade_cost(1000, 20.0, half_spread_bp=5))
    key("l6.s10", "l6", "screens[10].widget", 20_000 * 100 * 3e-4 - trade_cost(20_000, 100.0))
    key("l6.q0", "l6", "quiz[0].widget", trade_cost(2000, 25.0, half_spread_bp=4))
    key("l6.q2", "l6", "quiz[2].widget", 2 * trade_cost(1000, 50.0))
    key("l6.q3", "l6", "quiz[3].widget", 30_000 / 60e6 * 1e4)
    check("l6.s5", "£25.00" in at("l6", "screens[5].widget.options[0].text") and 2 * trade_cost(500, 100.0) == 25.0, "round trip")
    key("rev2.cost", "review-2", "items[1].widget", trade_cost(800, 60.0, half_spread_bp=3))
    key("rev2.breakeven", "review-2", "items[6].widget", (120_000 - 20_000) / 400e6 * 1e4)
    # l7
    asks = at("l7", "screens[0].canvas.params.asks")
    need, paidb = 6000, 0.0
    for px, sz in asks:
        take = min(need, sz)
        paidb += take * px
        need -= take
    key("l7.s0", "l7", "screens[0].widget", paidb / 6000)
    key("l7.s1", "l7", "screens[1].widget", (paidb / 6000 - asks[0][0]) / 100 * 1e4)
    sb = G["slippage_bp"]
    key("l7.s2", "l7", "screens[2].widget", sb(0.01, 1, 0.012))
    key("l7.s3", "l7", "screens[3].widget", sb(2_000_000, 2_000_000, 0.012))
    key("l7.s4", "l7", "screens[4].widget", 300_000 - 0.1 * 2_000_000)
    says("l7.s5", "l7", "screens[5].hints[2].text", sb(400_000, 2_000_000, 0.012), 0.05)
    says("l7.s5.small", "l7", "screens[5].explain.text", sb(1000, 2_000_000, 0.012), 0.05)
    key("l7.s9", "l7", "screens[9].widget", 2e6 * sb(2e6, 40e6, 0.015) / 1e4)
    key("l7.q0", "l7", "quiz[0].widget", sb(50_000, 1_000_000, 0.02))
    says("l7.q1", "l7", "quiz[1].explain.text", sb(300, 2_000_000, 0.012), 0.05)
    key("l7.q3", "l7", "quiz[3].widget", 1200 * 4 ** 1.5)
    bwi = G["backtest_with_impact"]
    tg2 = tp(ms(close, 2), 10_000)
    rows = at("l7", "screens[10].canvas.params.rows")
    for (sc, r) in zip((0.01, 0.03, 0.1, 0.3, 1, 10), rows):
        fee = sharpe(bwi(bars, tg2, 1_000_000, sc, c=0.0)["equity"].diff().dropna() / (1e6 * sc))
        imp = sharpe(bwi(bars, tg2, 1_000_000, sc, c=1.0)["equity"].diff().dropna() / (1e6 * sc))
        check(f"l7.s10.{r[0]}", abs(nums(r[1])[0] - fee) < 0.006 and abs(nums(r[2])[0] - imp) < 0.006, f"fees only {fee:.3f}, with impact {imp:.3f}")
    od10 = np.abs(np.diff(np.asarray(tp(ms(close, 1), 10_000)) * 10, prepend=0))[:-1]
    v = bars["volume"].to_numpy()[:-1]
    flips = od10 >= 200_000
    share = float((od10[flips] > 0.1 * v[flips]).mean())
    check("l7.s8.half", 0.4 < share < 0.6 and "about half" in at("l7", "screens[8].prose"), f"share of £10m flips above a 10% cap: {share:.3f}")
    e_imp = float(bwi(b250, t250, 1_000_000, 1)["equity"].iloc[-1])
    e_fee = float(backtest(b250, t250, costs=trade_cost)["equity"].iloc[-1])
    check("l7.s8.far", e_imp < 0.75 * e_fee and "far below" in at("l7", "screens[8].explain.text"), f"{e_imp:.0f} against {e_fee:.0f}")
    fr = []
    for sdd in SEEDS[:20]:
        b = make_bars(seed=sdd)
        t = tp(ms(b["close"], 2), 10_000)
        fr.append([sharpe(bwi(b, t, 1_000_000, sc, c=1.0)["equity"].diff().dropna() / (1e6 * sc)) for sc in (0.01, 0.1, 1)])
    fr = np.array(fr)
    check("l7.fresh.monotone", (np.diff(fr, axis=1) < 0).all() and (fr[:, 2] < 0).mean() >= 0.9, f"net Sharpe falls with the book on every fresh seed; negative at £1m on {(fr[:, 2] < 0).sum()} of 20")
    key("rev2.impact", "review-2", "items[2].widget", sb(72_000, 800_000, 0.015))
    key("rev2.cap", "review-2", "items[5].widget", 180_000 - 120_000 - 40_000)
    px = 100 * (1 + sb(20_000, 2_000_000, 0.012) / 1e4)
    key("hw2.flip", "homework-2", "items[4].widget", 20_000 * (px - 100) + 0.005 * 20_000 + 20_000 * px * 2e-4)
    key("hw2.capacity", "homework-2", "items[5].widget", (6 / 120) ** 2 * 2_000_000)
    m = at("homework-2", "items[7].widget.model")
    check("hw2.longform", any(abs(x - sb(50, 20, 0.02)) < 0.5 for x in nums(m)) and any(abs(x - sb(2, 20, 0.02)) < 0.5 for x in nums(m)) and 50 / 2 == 25, "316 bp and 63 bp")
    exec(at("homework-2", "items[0].widget.prelude"), G)
    exec(at("homework-2", "items[0].widget.solution"), G)
    rep = G["execution_report"](b250, t250, 1_000_000, 0.005, 2.0, 1.0)
    check("hw2.report", rep["impact_cost"] > rep["spread_cost"] > rep["commission"] and abs(rep["gross_pnl"] - rep["net_pnl"] - rep["commission"] - rep["spread_cost"] - rep["impact_cost"]) < 0.03, str(rep))
    # l8
    for nm in ("honest_engine", "scaled_engine"):
        says("l8.060." + nm, "l8", "screens[0].prose", sharpe(G[nm](bars).equity.diff().dropna() / 1e6), 0.006)
    says("l8.978", "l8", "screens[2].widget.options[1].why", sharpe(G["peek_engine"](bars).equity.diff().dropna() / 1e6), 0.006)
    v_all, v_600 = close.pct_change().std() * 100, close.iloc[:600].pct_change().std() * 100
    h = at("l8", "screens[3].hints[1].text")
    check("l8.vol", any(abs(x - v_all) < 0.0006 for x in nums(h)) and any(abs(x - v_600) < 0.0006 for x in nums(h)), f"{v_all:.4f}% and {v_600:.4f}%")
    sf, sc_ = G["scaled_engine"](bars), G["scaled_engine"](bars.iloc[:600])
    rw = at("l8", "screens[3].canvas.params.rows")
    ok = all(abs(nums(rw[i][1])[0] - sf.target.iloc[595 + i]) < 0.5 and abs(nums(rw[i][2])[0] - sc_.target.iloc[595 + i]) < 0.5 and abs(nums(rw[i][3])[0] - sf.equity.iloc[595 + i] / 1e3) < 0.06 and abs(nums(rw[i][4])[0] - sc_.equity.iloc[595 + i] / 1e3) < 0.06 for i in range(5))
    check("l8.s3.rows", ok and str(bars.index[599].date()) == "2021-04-20" and bars.index[599].day_name() == "Tuesday", "engine B table at the cut of 600 rows")
    pf, pc_ = G["peek_engine"](bars), G["peek_engine"](bars.iloc[:600])
    dis = [i for i in range(5) if pf.target.iloc[595 + i] != pc_.target.iloc[595 + i] or pf.shares.iloc[595 + i] != pc_.shares.iloc[595 + i]]
    check("l8.s1.rows", [f"r{i}" for i in dis] == at("l8", "screens[1].widget.answer") and (pf.shares.iloc[:600] == pc_.shares).all(), f"rows that disagree: {dis}")
    lc = G["lookahead_check"]
    b500 = make_bars(500)
    check("l8.check.lesson", all(lc(G["honest_engine"], b500, c) for c in (100, 250, 400)) and not any(lc(G[e], b500, c) for e in ("peek_engine", "scaled_engine", "centred_engine") for c in (100, 250, 400)), "verdicts on make_bars(500)")
    okf = True
    for sdd in SEEDS[:8]:
        b = make_bars(400, seed=sdd)
        okf &= all(lc(G["honest_engine"], b, c) and lc(G["honest_engine_with_costs"], b, c) for c in (100, 200, 300))
        okf &= not any(lc(G[e], b, c) for e in ("peek_engine", "scaled_engine", "centred_engine") for c in (100, 200, 300))
        okf &= abs(sharpe(G["honest_engine"](b).equity.diff().dropna() / 1e6) - sharpe(G["scaled_engine"](b).equity.diff().dropna() / 1e6)) < 1e-3
    check("l8.fresh", okf, "look-ahead verdicts and the equal Sharpe of engines A and B on fresh seeds")

    class SameClose:
        pass

    def same_close(b):          # fills at the signal bar's close: reads row t only
        t = np.asarray(tp(ms(b["close"], 1), 10_000))
        o = np.diff(t, prepend=0)
        cash, sh, rows = 1e6, 0, []
        for i, c in enumerate(b["close"].to_numpy()):
            cash -= o[i] * c
            sh += o[i]
            rows.append((t[i], sh, cash, cash + sh * c))
        return pd.DataFrame(rows, columns=["target", "shares", "cash", "equity"], index=b.index)

    check("l8.s8.sameclose", all(lc(same_close, b500, c) for c in (100, 250, 400)) and at("l8", "screens[8].widget.options[0].correct") is True, "a same-close fill passes the look-ahead check")
    try:
        G["honest_engine"](bars.iloc[:0])
        empty_err = False
    except Exception:
        empty_err = True
    check("l8.q2.empty", empty_err and "error on an empty frame" in at("l8", "quiz[2].explain.text"), "engines on an empty frame")
    le = G["late_engine"]
    b400 = make_bars(400)
    check("rev2.late", lc(le, b400, 100) and lc(le, b400, 200) and not lc(le, b400, 333), "late leak passes cuts 100 and 200, fails at 333")
    # homework 2 code: the size of the cost leak named in byKey.test-9
    exec(at("homework-2", "items[9].widget.prelude"), G)
    bb = G["daily_bars"](200)
    full = G["_cost"](bb)
    rng = np.random.default_rng(0)
    worst = 0.0
    for cut in range(1, len(bb)):
        alt = bb.copy()
        alt.iloc[cut:] = bb.iloc[cut:].to_numpy() * np.exp(0.05 * rng.standard_normal((len(bb) - cut, bb.shape[1])))
        alt.iloc[cut, bb.columns.get_loc("open")] = bb["open"].iloc[cut]
        worst = max(worst, abs(float(G["_cost"](alt)["cash"].iloc[cut] - full["cash"].iloc[cut])))
    check("hw2.t9.size", 0.05 < worst < 5 and worst < 1e-5 * 1e6, f"largest cash move on the fill's row: £{worst:.2f} (a relative 1e-5 of £1m is £10)")


# ---------------------------------------------------------------- level 3
def level3():
    ea = G["equity_a"]
    eb = backtest(bars, tp(ms(close, 2), 6000), costs=trade_cost)["equity"]
    ra, rb = ea.pct_change().dropna(), eb.pct_change().dropna()
    rows = at("l9", "screens[3].canvas.params.rows")
    check("l9.s3.table", abs(nums(rows[0][1])[0] - ra.mean() * 100) < 6e-5 and abs(nums(rows[0][2])[0] - ra.std() * 100) < 6e-4 and abs(nums(rows[1][1])[0] - rb.mean() * 100) < 6e-5 and abs(nums(rows[1][2])[0] - rb.std() * 100) < 6e-4, f"A {ra.mean() * 100:.4f}/{ra.std() * 100:.4f}, B {rb.mean() * 100:.4f}/{rb.std() * 100:.4f}")
    check("l9.s0.end", abs(ea.iloc[-1] / 1e6 - 1.16) < 0.005 and abs(eb.iloc[-1] / 1e6 - 1.16) < 0.005, "both rules end near £1.16m")
    ex = at("l9", "screens[0].explain.text")
    check("l9.s0.vol", any(abs(x - ra.std() * math.sqrt(252) * 100) < 0.06 for x in nums(ex)) and any(abs(x - rb.std() * math.sqrt(252) * 100) < 0.06 for x in nums(ex)), "annual volatilities")
    mdd = G["max_drawdown"]
    wy = at("l9", "screens[0].widget.options[2].why")
    check("l9.s0.dd", any(abs(x + mdd(ea) * 100) < 0.6 for x in nums(wy)) and any(abs(x + mdd(eb) * 100) < 0.06 for x in nums(wy)), f"drawdowns {mdd(ea):.4f}, {mdd(eb):.4f}")
    ten = eval(re.search(r"\[.*?\]", at("l9", "screens[9].widget.tests[1].call")).group(0))
    t = np.array(ten) * 100
    r2 = at("l9", "screens[2].widget.rows")
    check("l9.s2", abs(r2[0][1]["answer"] - t.mean()) < 1e-9 and abs(r2[1][1]["answer"] - t.std(ddof=1)) < 1e-4 and abs(r2[2][1]["answer"] - t.mean() / t.std(ddof=1)) < 1e-4, "mean, sample sd, ratio of the ten returns")
    says("l9.s2.pop", "l9", "screens[2].explain.text", t.mean() / t.std(ddof=0), 0.0006)
    key("l9.s3", "l9", "screens[3].widget", 0.0139 / 0.652 * math.sqrt(252))
    key("l9.s4", "l9", "screens[4].widget", 0.8 / 3.5 * math.sqrt(12))
    sd_all = math.sqrt(0.5 * (1.0 ** 2 + 0.08 ** 2) - 0.04 ** 2)
    check("l9.s5", abs(sd_all - 0.708) < 0.0006 and abs(0.04 / sd_all * math.sqrt(252) - 0.90) < 0.006 and abs(0.08 * math.sqrt(252) - 1.27) < 0.006, f"all-days sd {sd_all:.4f}")
    check("l9.s6", "0.79" in at("l9", "screens[6].widget.options[0].text") and abs(0.05 * math.sqrt(252) - 0.79) < 0.006 and abs(0.05 * math.sqrt(365) - 0.96) < 0.006, "0.05 a day annualised")
    se = G["sharpe_se"] if "sharpe_se" in G else None
    exec(at("l9", "screens[10].widget.solution"), G)
    se = G["sharpe_se"]
    Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
    key("l9.s8", "l9", "screens[8].widget", min(n for n in range(1, 20) if Phi(-1 / se(1.0, n)) < 0.025))
    says("l9.s8.tail4", "l9", "screens[8].widget.accept", Phi(-1 / se(1.0, 4)) * 100, 0.06)
    says("l9.s8.tail3", "l9", "screens[8].feedback.byKey.three", Phi(-1 / se(1.0, 3)) * 100, 0.06)
    says("l9.s8.tail1", "l9", "screens[8].feedback.byKey.one", Phi(-1 / se(1.0, 1)) * 100, 0.6)
    key("l9.s11", "l9", "screens[11].widget", se(1.4, 1.5, 12))
    slip("l9.s11.yearly", "l9", "screens[11].widget", "yearly", se(1.4, 1.5, 1))
    key("rev3.se", "review-3", "items[5].widget", se(0.9, 3))
    key("hw3.years", "homework-3", "items[2].widget", (2 / 0.5) ** 2)
    # Monte Carlo: Lo's standard error and the tail below 0 (iid normal daily returns, true annual Sharpe 1)
    rng = np.random.default_rng(909)
    for yrs, tail in ((1, Phi(-1 / se(1.0, 1))), (3, Phi(-1 / se(1.0, 3))), (4, Phi(-1 / se(1.0, 4)))):
        x = rng.standard_normal((40_000, 252 * yrs)) * 0.01 + 0.01 / math.sqrt(252)
        sr = x.mean(1) / x.std(1, ddof=1) * math.sqrt(252)
        check(f"l9.mc.se{yrs}", abs(sr.std() - se(1.0, yrs)) < 0.012 and abs((sr < 0).mean() - tail) < 0.006, f"{yrs}y: sd {sr.std():.4f} against {se(1.0, yrs):.4f}; P(<0) {(sr < 0).mean():.4f} against {tail:.4f}")
    # Monte Carlo: sqrt(12) overstates the annual Sharpe under positive autocorrelation (homework 3, a6)
    e = rng.standard_normal((20_000, 12 * 30))
    x = np.empty_like(e)
    x[:, 0] = e[:, 0]
    for i in range(1, e.shape[1]):
        x[:, i] = 0.3 * x[:, i - 1] + e[:, i]
    x = 0.01 + 0.03 * x
    yr = x.reshape(20_000, 30, 12).sum(2)
    check("hw3.mc.autocorr", (yr.mean() / yr.std()) < 0.85 * (x.mean() / x.std() * math.sqrt(12)) and "overstates" in at("homework-3", "items[0].widget.lines[5].text"), "annual Sharpe from yearly sums against sqrt(12) times the monthly one")
    cst = pd.Series([0.0003] * 252).std(ddof=1)
    check("l9.s9.noise", 0 < cst < 1e-12 and "1e-19" in at("l9", "screens[9].hints[1].text") and 1e-20 < cst < 1e-18, f"sd of a constant list: {cst:.2e}")
    says("l9.s10.last", "l9", "screens[10].explain.text", float(G["rolling_sharpe"](ea.pct_change(), 252).iloc[-1]), 0.006)
    key("l9.q0", "l9", "quiz[0].widget", 0.03 / 0.9 * math.sqrt(252))
    key("rev3.monthly", "review-3", "items[0].widget", 1.2 / 4 * math.sqrt(12))
    # l10
    dd = G["drawdown"](ea)
    key("l10.s1", "l10", "screens[1].widget", float(dd.min()))
    slip("l10.s1.range", "l10", "screens[1].widget", "range", float(ea.min() / ea.max() - 1))
    key("l10.s2", "l10", "screens[2].widget", float(dd.iloc[-1]))
    ex = at("l10", "screens[0].explain.text")
    check("l10.s0", any(abs(x - ea.max() / 1e3) < 0.6 for x in nums(ex)) and any(abs(x - ea[dd.idxmin()] / 1e3) < 0.6 for x in nums(ex)) and str(ea.idxmax())[:7] == "2022-07" and str(dd.idxmin().date()) == "2023-08-28" and str(ea.idxmin())[:7] == "2019-11", "peak, trough and their months")
    says("l10.s5.rise", "l10", "screens[5].explain.text", (ea.max() / ea.min() - 1) * 100, 0.6)
    ys = at("l10", "screens[3].canvas.right.params.series[0].values")
    key("l10.s3", "l10", "screens[3].widget", min(y / max(ys[: i + 1]) - 1 for i, y in enumerate(ys)))
    cg = G["cagr"](ea)
    r4 = at("l10", "screens[4].widget.rows")
    check("l10.s4", abs(r4[0][1]["answer"] - cg) < 5e-5 and abs(r4[1][1]["answer"] - cg / abs(dd.min())) < 5e-4, f"CAGR {cg:.5f}, Calmar {cg / abs(dd.min()):.4f}")
    yrs_out = math.log(1 / (1 + dd.min())) / math.log(1 + cg)
    t4 = at("l10", "screens[4].explain.text")      # fix pass: reads the sentence, which now states the gain and the years to climb back
    gain = 1 / (1 + dd.min()) - 1
    check("l10.s4.digout", ("dig out" not in t4 or abs(yrs_out - 8) < 0.5) and ("nearly nine years" not in t4 or 8.5 <= yrs_out < 9) and ("climbing back" not in t4 or any(abs(x - gain * 100) < 0.6 for x in nums(t4))), f"FINDING 4: recovery from {dd.min():.1%} needs a gain of {gain:.1%} and takes {yrs_out:.1f} years at {cg:.2%} a year; |MDD|/CAGR = {abs(dd.min()) / cg:.2f}: {t4[60:200]}")
    says("l10.s10", "l10", "screens[10].feedback.correct", G["longest_underwater"](list(ea)) if "longest_underwater" in G else 346, 0)
    key("l10.q0", "l10", "quiz[0].widget", -0.2)
    key("rev3.dd", "review-3", "items[1].widget", 98 / 140 - 1)
    key("rev3.calmar", "review-3", "items[6].widget", (1.5 ** (252 / 1008) - 1) / 0.25)
    # Monte Carlo: if -12% is the typical five-year maximum drawdown, how often is it below -15%?
    rng = np.random.default_rng(11)

    def mdds(S, v, reps):
        r = rng.standard_normal((reps, 1260)) * v / math.sqrt(252) + S * v / 252
        e = np.cumprod(1 + r, axis=1)
        return (e / np.maximum.accumulate(np.maximum(e, 1.0), axis=1) - 1).min(axis=1)

    ps = []
    for S in (0.5, 1.0, 1.5):
        lo, hi = 0.01, 0.6
        for _ in range(16):
            v = (lo + hi) / 2
            lo, hi = (lo, v) if np.median(mdds(S, v, 1500)) < -0.12 else (v, hi)
        d = mdds(S, v, 12_000)
        ps.append(((d < -0.12).mean(), (d < -0.15).mean()))
    check("l10.s11.mc", all(0.44 < a < 0.56 and 0.18 < b < 0.32 for a, b in ps) and "one in four" in at("l10", "screens[11].explain.text"), f"P(below -12%), P(below -15%) at Sharpe 0.5, 1, 1.5: {[(round(a, 2), round(b, 2)) for a, b in ps]}")
    # l11
    up, orr, cap, tov = G["unit_positions"], G["open_returns"], G["capacity_table"], G["turnover"]
    fx = {f["id"]: nums(f["expr"]) for f in at("l11", "screens[1].canvas.params.functions")}
    st = {}
    for lb, fid in ((1, "f1"), (5, "f5"), (20, "f20"), (2, None)):
        p, r_ = up(bars, lb), orr(bars)
        dp = p.diff().fillna(p.iloc[0]).abs()
        s0, s10 = sharpe((p * r_).iloc[:-1]), sharpe((p * r_ - dp * 10 / 1e4).iloc[:-1])
        st[lb] = ((p * r_).iloc[:-1].mean() * 1e4, tov(p), int((dp == 2).sum()) / len(p))
        if fid:
            check(f"l11.s1.{fid}", abs(fx[fid][0] - s0) < 0.002 and abs(abs(fx[fid][1]) - (s0 - s10) / 10) < 0.002, f"intercept {s0:.4f}, slope {(s10 - s0) / 10:.5f}")
    key("l11.s1.key", "l11", "screens[1].widget", st[1][0] / st[1][1])
    ex = at("l11", "screens[1].explain.text")
    check("l11.s1.ex", any(abs(x - st[1][0]) < 0.006 for x in nums(ex)) and any(abs(x - st[1][1]) < 0.006 for x in nums(ex)), f"gross {st[1][0]:.3f} bp a day, turnover {st[1][1]:.4f}")
    says("l11.s5.days", "l11", "screens[5].prose", st[1][2] * 100, 0.06)
    pr = at("l11", "screens[7].question")
    check("l11.s7", any(abs(x - st[2][0]) < 0.006 for x in nums(pr)) and any(abs(x - st[2][1]) < 0.006 for x in nums(pr)) and abs(st[2][0] / st[2][1] - 5.8) < 0.06, f"lookback 2: {st[2][0]:.3f} bp, turnover {st[2][1]:.4f}")
    v2 = list(at("l11", "screens[2].canvas.state.values").values())
    key("l11.s2", "l11", "screens[2].widget", tov(v2))
    key("l11.s3", "l11", "screens[3].widget", tov(list(at("l11", "screens[3].canvas.state.values").values())))
    v4 = list(at("l11", "screens[4].canvas.state.values").values())
    shown = tov(v4) * 252 * 2.5 / 1e4
    w4, p4 = at("l11", "screens[4].widget"), at("l11", "screens[4].prose")      # fix pass: the long-run convention is stated, and the eight-day figure has its own line
    long_run = "long run" in p4 and abs(w4["answer"] - 2 * 252 * 2.5 / 1e4) <= w4["tol"]["abs"] and any(abs(x["value"] - shown) <= x["tol"]["abs"] and x["id"] in at("l11", "screens[4].feedback.byKey") for x in w4["wrong"])
    check("l11.s4.convention", long_run or abs(w4["answer"] - shown) <= w4["tol"]["abs"], f"FINDING 3: key {at('l11', 'screens[4].widget.answer')} takes turnover 2 a day; the course's own turnover of the eight days drawn (entry from 0) is {tov(v4):.3f}, a drag of {shown:.4f}, outside the band")
    key("l11.s6", "l11", "screens[6].widget", 1 / 1260 * 252 * 2.5)
    check("l11.s0", abs(1 - 1.0 * 252 * 5e-4 / 0.15 - 0.16) < 0.005 and abs(1 - 0.05 * 252 * 5e-4 / 0.15 - 0.96) < 0.005, "net Sharpes of rules D and M")
    rw = at("l11", "screens[9].canvas.params.rows")
    books = [1e4, 1e5, 1e6, 1e7, 1e8]
    c1, c25 = cap(bars, 2, books, 1.0), cap(bars, 2, books, 0.25)
    check("l11.s9.table", all(abs(nums(r[1])[0] - a) < 0.0011 and abs(nums(r[2])[0] - b) < 0.0011 for r, a, b in zip(rw, c1, c25)), f"{c1} {c25}")
    base = cap(bars, 2, [1e4], 0.0)[0]
    says("l11.s9.base", "l11", "screens[9].prose", base, 0.0011)
    check("l11.s9.key", [f"r{i}" for i, v in enumerate(c1) if v >= base / 2] == at("l11", "screens[9].widget.answer"), "rows keeping half the spread-only Sharpe")
    loss = [base - v for v in c1]
    rat = [loss[i + 1] / loss[i] for i in range(4)]
    check("l11.s9.ratio", all(1.8 < x < 3.4 for x in rat), f"Sharpe lost per tenfold rise, ratios {[round(x, 2) for x in rat]}")
    fr = np.array([cap(make_bars(seed=s), 2, [1e4, 1e6], 1.0) for s in SEEDS])
    ex = at("l11", "screens[11].explain.text")
    n_neg = int((fr[:, 1] < 0).sum())
    check("l11.s11.fresh", f"{n_neg} of {len(SEEDS)}" in ex and any(abs(x - fr[:, 0].min()) < 0.006 for x in nums(ex)) and any(abs(x - fr[:, 0].max()) < 0.006 for x in nums(ex)), f"seeds 1 to 40: negative at £1m on {n_neg}; £10,000 from {fr[:, 0].min():.2f} to {fr[:, 0].max():.2f}")
    fr2 = np.array([cap(make_bars(seed=s), 2, [1e4, 1e6], 1.0) for s in range(2302, 2342)])
    check("l11.s11.fresh2", (fr2[:, 1] < 0).sum() >= 36 and fr2[:, 0].min() < -0.5 and fr2[:, 0].max() > 0.8, f"seeds 2302 to 2341: negative at £1m on {(fr2[:, 1] < 0).sum()}; £10,000 from {fr2[:, 0].min():.2f} to {fr2[:, 0].max():.2f}")
    key("rev3.drag", "review-3", "items[2].widget", 1.2 - 0.5 * 252 * 5e-4 / 0.12)
    key("hw3.drag", "homework-3", "items[1].widget", 1.8 * 252 * 3e-4)
    key("hw3.capacity", "homework-3", "items[3].widget", 10 * ((10 / 0.5 - 2) / 6) ** 2)
    # l12
    bh = G["buy_and_hold"](bars, 1_000_000)
    rA, rB = ea.pct_change(), bh.pct_change()
    be, al = G["beta_alpha"](rA, rB)
    pr = at("l12", "screens[3].prose")
    check("l12.s3.inputs", any(abs(x - rA.mean() * 100) < 6e-5 for x in nums(pr)) and any(abs(x - rB.mean() * 100) < 6e-5 for x in nums(pr)) and any(abs(x - be) < 6e-5 for x in nums(pr)), f"means {rA.mean() * 100:.4f}%, {rB.mean() * 100:.4f}%, beta {be}")
    key("l12.s3", "l12", "screens[3].widget", al)
    says("l12.s3.ir", "l12", "screens[3].explain.text", sharpe(rA - rB), 0.006)
    says("l12.s0.bh", "l12", "screens[0].prose", bh.iloc[-1] / 1e3, 0.6)
    pts = np.array(at("l12", "screens[1].canvas.params.points"))
    key("l12.s1", "l12", "screens[1].widget", float(np.cov(pts[:, 0], pts[:, 1])[0, 1] / np.var(pts[:, 0], ddof=1)))
    check("l12.s1.origin", abs((pts[:, 0] * pts[:, 1]).sum() / (pts[:, 0] ** 2).sum() - at("l12", "screens[1].widget.answer")) < 0.01, "the slope through the origin, which the slider fits, against the key")
    rows = at("l12", "screens[4].canvas.params.rows")
    pos = [int(nums(r[1])[0]) for r in rows]
    sr = [nums(r[2])[0] for r in rows]
    key("l12.s4", "l12", "screens[4].widget", sum(1 for p, s in zip(pos, sr) if p and s > 0) / sum(1 for p in pos if p))
    posA = (G["run_a"]["shares"] * close / G["run_a"]["equity"]).shift(1).fillna(0)
    mA = G["metrics"](ea, posA, bh)
    mB = G["metrics"](bh, (int(1e6 // bars["open"].iloc[0]) * close / bh).shift(1).fillna(0), bh)
    tb = {r[0]: (nums(r[1])[0], nums(r[2])[0]) for r in at("l12", "screens[11].canvas.params.rows")}
    okt = all(abs(tb[k][i] - m[f] * s) < t for i, m in enumerate((mA, mB)) for k, f, s, t in (("Annual return", "ann_return", 100, 0.06), ("Volatility", "ann_vol", 100, 0.06), ("Sharpe", "sharpe", 1, 0.006), ("Max drawdown", "max_drawdown", 100, 0.006), ("Calmar", "calmar", 1, 0.006), ("Hit rate", "hit_rate", 1, 0.006), ("Beta", "beta", 1, 0.006)))
    check("l12.s11.table", okt and abs(tb["Turnover a day"][0] - mA["turnover"]) < 0.006 and abs(tb["Turnover a day"][1] - mB["turnover"]) < 6e-5, f"{mA} {mB}")
    ex = at("l12", "screens[9].explain.text")
    check("l12.s9.ex", all(any(abs(abs(x) - abs(mA[k])) < 6e-5 for x in nums(ex)) for k in ("sharpe", "max_drawdown", "turnover", "beta")), str(mA))
    g0 = run(1)["equity"]
    wy = at("l12", "screens[11].widget.options[3].why")
    check("l12.s11.gross", any(abs(x - sharpe(g0.pct_change())) < 0.006 for x in nums(wy)) and any(abs(x - sharpe(g0.diff().dropna() / 1e6)) < 0.006 for x in nums(wy)), f"gross Sharpe on equity {sharpe(g0.pct_change()):.4f}, on £1m {sharpe(g0.diff().dropna() / 1e6):.4f}")
    check("l12.s7", "6.3%" in at("l12", "screens[7].widget.options[0].text") and abs((0.04 - 0.5 * 0.03) * 252 - 6.3) < 1e-9, "annual alpha")
    key("l12.q1", "l12", "quiz[1].widget", (0.05 - 1.2 * 0.04) * 252 / 100)
    key("rev3.alpha", "review-3", "items[3].widget", 0.012 * 252 / 100)
    key("rev3.hit", "review-3", "items[8].widget", 4 / 7)
    # Monte Carlo: long on a random half of the days has a beta of about a half
    rng = np.random.default_rng(5)
    bs = []
    for _ in range(400):
        m = rng.standard_normal(1260) * 0.012 + 0.0003
        s = m * (rng.random(1260) < 0.5)
        bs.append(np.cov(s, m)[0, 1] / m.var(ddof=1))
    check("l12.q0.mc", abs(np.mean(bs) - 0.5) < 0.01, f"mean beta {np.mean(bs):.3f}")
    # homework 3: equity below zero at c = 1
    cost1 = lambda q, p: trade_cost(q, p) + abs(q) * p * G["slippage_bp"](q, 2_000_000, 0.012, 1.0) / 1e4
    e1 = backtest(bars, tp(ms(close, 1), int(1e6 // bars["open"].iloc[0])), 1_000_000, cost1)["equity"]
    check("hw3.below0", e1.min() < 0 and "below zero" in at("homework-3", "items[6].feedback.correct"), f"min equity {e1.min():.0f}")
    ts = G["tear_sheet"](bars, 1, c=0.25)["strategy"]["sharpe"]
    says("hw3.c025", "homework-3", "items[6].feedback.correct", ts, 0.0006)
    m = at("homework-3", "items[7].widget.model")
    check("hw3.pitch", any(abs(x - 1.8 * 252 * 2.5e-4 * 100) < 0.06 for x in nums(m)) and any(abs(x - 1 / math.sqrt(6)) < 0.006 for x in nums(m)), "drag 11.3% and standard error 0.41")


# ---------------------------------------------------------------- wrong programs through the hidden tests
def first_fail(widget, source, extra=None):
    """Index (from 1) of the first hidden test a program fails, or None. Same order and comparisons as the page."""
    g = {"__learner_source__": source}
    cwd = os.getcwd()
    os.chdir(tempfile.mkdtemp())
    try:
        exec(widget.get("prelude", ""), g)
        try:
            exec(source, g)
        except Exception:
            return 0
        if widget.get("postlude"):
            exec(widget["postlude"], g)
        for i, t in enumerate(widget["tests"], 1):
            try:
                if t.get("setup"):
                    exec(t["setup"], g)
                got = eval(t["call"], g)
                exp = eval(t["expect"], dict(g)) if isinstance(t["expect"], str) else t["expect"]
                ok = same(got, exp, t)
            except Exception:
                ok = False
            if not ok:
                return i
        return None
    finally:
        os.chdir(cwd)


def same(a, b, t):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y, t) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k], t) for k in a)
    if isinstance(a, (int, float, np.floating, np.integer)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        if a != a or b != b:
            return a != a and b != b
        tol = (t.get("tol") or {}).get("abs")
        return abs(a - b) <= tol if tol else (a == b or (t.get("compare") == "isclose" and math.isclose(a, b, rel_tol=1e-9)))
    return bool(a == b)


def rep(s, *ab):
    for a, b in zip(ab[0::2], ab[1::2]):
        assert a in s, a
        s = s.replace(a, b)
    return s


def mutants():
    """Each byKey.test-N line of a widget without authored mutants: the mistake the line names must first fail test N."""
    def line(tag, name, wpath, fbpath, n, source, why):
        w = at(name, wpath)
        check(tag + ".solution", first_fail(w, w["solution"]) is None, "the model solution fails the native replay")
        check(tag + ".line", f"test-{n}" in at(name, fbpath)["byKey"], f"no byKey.test-{n}")
        ff = first_fail(w, source(w["solution"]) if callable(source) else source)
        check(tag, ff == n, f"{why}: first fails test {ff}, the line that names it is byKey.test-{n}")

    a = ("l2", "screens[2].widget", "screens[2].feedback")
    line("mut.l2.s2.t1", *a, 1, lambda s: rep(s, "    if os.path.exists(path):                 # the file is already there\n        return pd.read_csv(path, index_col=0, parse_dates=True)\n", ""), "no cache check")
    line("mut.l2.s2.t4", *a, 4, lambda s: rep(s, "index_col=0, parse_dates=True", "index_col=0"), "no parse_dates")
    line("mut.l2.s2.t6", *a, 6, lambda s: rep(s, "    if df.empty:                             # an empty frame is never written\n        return df\n", ""), "empty frame written")
    a = ("l3", "screens[5].widget", "screens[5].feedback")
    line("mut.l3.s5.t1", *a, 1, lambda s: rep(s, "s.fillna(0).clip(-1, 1)", "s.fillna(0)"), "no clip")
    line("mut.l3.s5.t4.floor", *a, 4, lambda s: rep(s, "np.round(s * max_units).astype(int)", "np.floor(s * max_units).astype(int)"), "rounding down with np.floor")
    line("mut.l3.s5.t2.astype", *a, 2, lambda s: rep(s, "np.round(s * max_units).astype(int)", "(s * max_units).astype(int)"), "FINDING 1 (fixed: byKey.test-2 now names it): truncating with astype(int)")
    line("mut.l3.s5.t2.trunc", *a, 2, lambda s: rep(s, "np.round(s * max_units).astype(int)", "np.trunc(s * max_units).astype(int)"), "FINDING 1 (fixed): truncating with np.trunc")
    a = ("l7", "screens[7].widget", "screens[7].feedback")
    line("mut.l7.s7.t3", *a, 3, lambda s: rep(s, "math.sqrt(abs(qty) / adv_shares)", "math.sqrt(qty / adv_shares)"), "no abs: a sale raises")
    line("mut.l7.s7.t3b", *a, 3, lambda s: rep(s, "c * sigma * math.sqrt(abs(qty) / adv_shares) * 10_000", "np.sign(qty) * c * sigma * math.sqrt(abs(qty) / adv_shares) * 10_000"), "negative impact on a sale")
    line("mut.l7.s7.t8", *a, 8, lambda s: rep(s, "return int(np.sign(qty)) * min(abs(int(qty)), cap)", "return min(abs(int(qty)), cap)"), "sign lost")
    line("mut.l7.s7.t10", *a, 10, lambda s: rep(s, "cap = int(max_participation * volume)          # whole shares", "cap = int(max_participation * volume) or abs(int(qty))"), "a day with no volume treated as no cap")
    a = ("homework-1", "items[1].widget", "items[1].feedback")
    line("mut.hw1.repair.t4", *a, 4, lambda s: rep(s, 'duplicated(keep="last")', "duplicated()"), "the first print kept")
    line("mut.hw1.repair.t7", *a, 7, lambda s: rep(s, "lone = c.isna() & c.shift(1).notna() & c.shift(-1).notna()", "lone = c.isna() & c.shift(1).notna()"), "the first of a run of two filled")
    line("mut.hw1.repair.t9", *a, 9, lambda s: rep(s, "out = df.copy()", "out = df"), "no copy")
    a = ("homework-2", "items[1].widget", "items[1].feedback")
    line("mut.hw2.leaky.t1", *a, 1, lambda s: rep(s, "if not lookahead_check", "if lookahead_check"), "the test inverted")
    line("mut.hw2.leaky.t5", *a, 5, lambda s: rep(s, "range(1, 6)", "range(1, 5)"), "four cuts")
    line("mut.hw2.leaky.t7", *a, 7, lambda s: rep(s, "[n * k // 6 for k in range(1, 6)]", "[66, 133, 200, 266, 333]"), "cuts hard-coded for 400 bars")
    a = ("homework-2", "items[9].widget", "items[9].feedback")
    head = "import numpy as np\nimport pandas as pd\n\ndef test_never_peeks(engine):\n    bars = daily_bars(200)\n"
    line("mut.hw2.peeks.t3", *a, 3, head + "    assert engine(bars).equals(clean_engine(bars))\n", "compares with clean_engine itself")
    line("mut.hw2.peeks.t5", *a, 5, lambda s: rep(s, "for cut in range(1, len(bars)):", "for cut in (50, 100, 150):"), "a handful of cuts")
    line("mut.hw2.peeks.t8", *a, 8, lambda s: s[: s.index("        assert np.allclose(run[settled]")], "only the rows before the cut compared")
    line("mut.hw2.peeks.t9", *a, 9, lambda s: s.replace(",\n                           rtol=0, atol=1e-9)", ")"), "np.allclose's default tolerance")
    # l8 screens[7]: the pytest widget (node cannot run it; replayed here with the widget's own prelude, postlude and tests)
    try:
        import pytest  # noqa: F401
    except ImportError:
        check("mut.l8.s7.pytest", False, "pytest is not installed: the l8 screens[7] replay did not run")
        return
    w = at("l8", "screens[7].widget")
    H = "from engine_lib import make_bars, lookahead_check, engine, engine_with_costs, sharpe\n\n\n"
    one = "def test_engine_does_not_peek():\n    bars = make_bars(400)\n    for cut in (100, 200, 300):\n        assert lookahead_check(engine, bars, cut)\n"
    two = "\n\ndef {name}():\n    bars = make_bars(400)\n    for cut in (100, 200, 300):\n        assert lookahead_check({eng}, bars, cut)\n"
    progs = [
        ("mut.l8.s7.t1", 1, H + one.replace("(100, 200, 300)", "(500,)") + two.format(name="test_engine_with_costs_does_not_peek", eng="engine_with_costs"), "a cut outside the data"),
        ("mut.l8.s7.t2", 2, H + (one + two.format(name="test_engine_with_costs_does_not_peek", eng="engine_with_costs")).replace("(100, 200, 300)", "(len(bars),)"), "a cut at the end"),
        ("mut.l8.s7.t3", 3, H + "def test_engine_does_not_peek():\n    assert sharpe(engine(make_bars()).equity.diff().dropna() / 1e6) < 2\n\n\ndef test_engine_with_costs_does_not_peek():\n    assert sharpe(engine_with_costs(make_bars()).equity.diff().dropna() / 1e6) < 2\n", "a Sharpe threshold in place of lookahead_check"),
        ("mut.l8.s7.t5", 5, H + one + two.format(name="test_engine_with_costs_does_not_peek", eng="engine"), "the second test checks engine again"),
        ("mut.l8.s7.t7.merged", 7, H + one + "        assert lookahead_check(engine_with_costs, bars, cut)\n", "both engines in one test function"),
        ("mut.l8.s7.t5.missing", 5, H + one, "FINDING 2 (fixed: byKey.test-5 now says write it and name it test_...): only one test function written"),
        ("mut.l8.s7.t5.misnamed", 5, H + one + two.format(name="check_engine_with_costs", eng="engine_with_costs"), "FINDING 2 (fixed): the second function not named test_..."),
    ]
    code = "import json,sys\nsys.path.insert(0, %r)\nimport importlib.util as u\nsp=u.spec_from_file_location('c', %r); m=u.module_from_spec(sp); sp.loader.exec_module(m)\nw=m.at('l8','screens[7].widget')\nprint('FF', m.first_fail(w, open(sys.argv[1]).read()))\n" % (os.path.dirname(os.path.abspath(__file__)), os.path.abspath(__file__))
    def ff(src):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "p.py"), "w").write(src)
        open(os.path.join(d, "r.py"), "w").write(code)
        out = subprocess.run([sys.executable, os.path.join(d, "r.py"), os.path.join(d, "p.py")], capture_output=True, text=True).stdout
        mm = re.search(r"FF (\w+)", out)
        return None if not mm or mm.group(1) == "None" else int(mm.group(1))
    check("mut.l8.s7.solution", ff(w["solution"]) is None, "the model solution fails the native pytest replay")
    check("mut.l8.s7.starter", ff(w["starter"]) is not None, "the starter passes the native pytest replay")
    fb7 = at("l8", "screens[7].feedback.byKey")
    check("mut.l8.s7.t5.names", "test_..." in fb7["test-5"] and "engine_with_costs" in fb7["test-5"], "byKey.test-5 does not name both the engine and the test_... name")
    for tag, n, src, why in progs:
        got = ff(src)
        check(tag, got == n, f"{why}: first fails test {got}, the line that names it is byKey.test-{n}")


if __name__ == "__main__":
    for part in (level1, level2, level3, mutants):
        try:
            part()
        except Exception as e:      # a crash is a failure, never a pass
            import traceback
            check(part.__name__ + ".crash", False, traceback.format_exc()[-600:])
    print(f"backtest L1-3 concepts r2: {N[0]} checks, {len(FAILS)} failed")
    sys.exit(1 if FAILS else 0)
