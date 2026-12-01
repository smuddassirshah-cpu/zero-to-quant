#!/usr/bin/env python3
"""Concept audit, numpy-pandas levels 1 to 3, round 1 (audit session 14).

Every empirical claim, recomputed key, slip and printed figure of the audit, read from the content
JSON so that a fix turns its check green. Part A recomputes keys, slips and printed output. Part B
runs the auditor's own wrong programs and correct alternatives through a copy of the page's judge
(js/engine/widgets/code.js, __zq_judge) under the venv's pandas 2.2.3 and NumPy 2.0.2, the versions
Pyodide 0.27.7 ships. Part C is the Monte Carlo for the square-root-of-time claims.

Exit 0 on correct content. A check that fails because the content is wrong stays failing and is a
finding (its name carries the finding number, F<n>).

  python docs/reports/numpy-pandas-L1-3-concepts.py            run every check
  python docs/reports/numpy-pandas-L1-3-concepts.py --mutants  print the Part B programs as JSON
                                                              (input of the Pyodide harness)
"""
import contextlib
import io
import json
import math
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.simplefilter("ignore")
ROOT = Path(__file__).resolve().parents[2] / "app" / "content" / "courses" / "numpy-pandas"
_cache = {}
FAILS, PASSES = [], 0


def doc(f):
    if f not in _cache:
        _cache[f] = json.loads((ROOT / (f + ".json")).read_text())
    return _cache[f]


def item(f, sel):
    d = doc(f)
    if isinstance(sel, int):
        return d["screens"][sel]
    for k in ("quiz", "items"):
        for it in d.get(k, []):
            if it.get("id") == sel:
                return it
    raise KeyError((f, sel))


def W(f, sel):
    return item(f, sel)["widget"]


def chk(name, cond, detail=""):
    global PASSES
    if cond:
        PASSES += 1
    else:
        FAILS.append(f"{name}: {detail}")


def num(f, sel, true, slips=None):
    """The key lies within the widget's own tolerance of the recomputed value; each slip value follows from its mistake."""
    w = W(f, sel)
    tol = (w.get("tol") or {}).get("abs", 0) + 1e-12
    chk(f"{f} {sel} key", abs(w["answer"] - true) <= tol, f"key {w['answer']} recomputed {true}")
    by = {x["id"]: x for x in w.get("wrong", [])}
    for k, v in (slips or {}).items():
        x = by[k]
        t = (x.get("tol") or {}).get("abs", 0) + 1e-12
        chk(f"{f} {sel} slip {k}", abs(x["value"] - v) <= t, f"slip {x['value']} recomputed {v}")
    missing = set(by) - set(slips or {})
    chk(f"{f} {sel} slips all recomputed", not missing, f"not recomputed: {sorted(missing)}")


def correct(f, sel, oid):
    w = W(f, sel)
    got = [o["id"] for o in w["options"] if o.get("correct")]
    chk(f"{f} {sel} correct option", got == ([oid] if isinstance(oid, str) else sorted(got) and sorted(oid)), f"content marks {got}, recomputed {oid}")


def otext(f, sel, oid):
    return next(o["text"] for o in W(f, sel)["options"] if o["id"] == oid)


def out(code, **ns):
    """What a snippet prints, in a fresh namespace with np, pd and io."""
    g = {"np": np, "pd": pd, "io": io, **ns}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, g)
    return buf.getvalue().rstrip("\n")


def printed(f, sel, oid, text):
    """An option that quotes printed output matches what Python prints."""
    want = otext(f, sel, oid).strip("`")
    a, b = " ".join(text.split()), " ".join(want.split())
    exact = text == want or "\n" in text
    chk(f"{f} {sel} option {oid} print", a == b and (exact or text == want), f"option `{want}` printed `{text}`")


def raises(code, exc, **ns):
    try:
        out(code, **ns)
    except Exception as e:  # noqa: BLE001
        return any(k.__name__ == exc for k in type(e).__mro__)
    return False


def rnd(x, n):
    return round(float(x), n)


# ============================== Part A: keys, slips, printed output ==============================

# ---------- l1 ----------
F = "l1-not-lists"
num(F, 1, 4 * 40.0, {"total": 10 * 12.5 + 4 * 40 + 25 * 3.2, "first": 125, "third": 80})
correct(F, 2, "error"); chk("l1 s2 ValueError", raises("np.array([1.0,2.0,3.0]) + np.array([10.0,20.0])", "ValueError"))
correct(F, 3, "six"); chk("l1 s3 len", len([100.0, 102.5, 98.0] * 2) == 6); chk("l1 s3 list*float TypeError", raises("[1.0]*1.02", "TypeError"))
correct(F, 4, "cut")
with warnings.catch_warnings(record=True) as wl:
    warnings.simplefilter("always")
    q = np.array([100, 250, 40]); q[0] = 99.75
chk("l1 s4 cut to 99 without a warning", q[0] == 99 and not wl, f"{q[0]} {wl}")
p = np.array([100.00, 102.00, 100.98, 103.00]); r = p[1:] / p[:-1] - 1
num(F, 6, r[1], {"no-minus": p[2] / p[1], "first": r[0], "flipped": p[1] / p[2] - 1, "percent": r[1] * 100})
correct(F, 7, "diff"); chk("l1 s7 diff form equal", np.allclose(np.diff(p) / p[:-1], r)); chk("l1 s7 shape clash", raises("p=np.array([1.,2.,3.,4.]); np.diff(p)/p", "ValueError"))
correct(F, "q-times", "elem"); printed(F, "q-times", "elem", out("print(np.array([1,2,3])*np.array([4,5,6]))"))
printed(F, "q-times", "first", out("print(np.array([4,5,6]))")); chk("l1 q-times dot", otext(F, "q-times", "dot").strip("`") == "32")
correct(F, "q-list-plus", "join"); printed(F, "q-list-plus", "join", out("print([1, 2] + [3, 4])"))
num(F, "q-how-many", 249, {"same": 250, "extra": 251})
correct(F, "q-divide", "floats"); printed(F, "q-divide", "floats", out("print(np.array([10, 20, 30]) / 4)")); printed(F, "q-divide", "floor", out("print(np.array([10, 20, 30]) // 4)"))

# ---------- l2 ----------
F = "l2-shapes-and-axes"
pnl = np.array([[120, -40, 15], [-60, 80, 25], [30, 10, -45], [90, -20, 5]])
num(F, 0, pnl[3, 1], {"from-one": pnl[2, 0], "sign": -pnl[3, 1]})
correct(F, 1, "right"); chk("l2 s1 shape", pnl.shape == (4, 3) and pnl.size == 12)
chk("l2 s2 printed sum axis 0", f"`{pnl.sum(axis=0)}`" in item(F, 2)["prose"], str(pnl.sum(axis=0)))
correct(F, 3, "rows"); printed(F, 3, "rows", str(pnl.sum(axis=1))); printed(F, 3, "cols", str(pnl.sum(axis=0))); printed(F, 3, "all", str(pnl.sum()))
chk("l2 s4 reshape fills rows", np.arange(6).reshape(2, 3)[1, 0] == 3 and raises("np.arange(6).reshape(4,2)", "ValueError"))
rr = np.array([1.0, -0.5, 2.0, 0.5, -1.0])
correct(F, 5, "pop")
for oid, v in (("pop", np.std(rr)), ("sample", np.std(rr, ddof=1)), ("var", np.var(rr)), ("mean", rr.mean())):
    chk(f"l2 s5 option {oid}", otext(F, 5, oid).strip("`") == f"{v:.3f}", f"{v:.3f}")
chk("l2 s5 squared deviations 5.7", abs(((rr - rr.mean()) ** 2).sum() - 5.7) < 1e-12)
correct(F, 6, "right"); g = np.array([0.10, -0.10])
printed(F, 6, "right", str(np.cumprod(1 + g))); printed(F, 6, "sum", str(np.cumsum(g))); printed(F, 6, "last", str(rnd(np.prod(1 + g), 2)))
correct(F, 7, "right"); chk("l2 s7 AxisError", raises("np.zeros((252,5)).mean(axis=2)", "AxisError"))
correct(F, "q-shape-after", "right"); correct(F, "q-reshape", "error")
x8 = np.array([2, 4, 4, 4, 5, 5, 7, 9])
num(F, "q-sample-sd", np.std(x8, ddof=1), {"pop": np.std(x8), "var": np.var(x8, ddof=1)})
correct(F, "q-cumsum", "right"); printed(F, "q-cumsum", "right", str(np.cumsum(np.array([5, -2, 3])))); printed(F, "q-cumsum", "prod", str(np.cumprod(np.array([5, -2, 3]))))

# ---------- l3 ----------
F = "l3-masks"
ret = np.array([0.8, -1.2, 0.0, 2.1, -0.4, 0.3, -2.5])
correct(F, 1, "mask"); printed(F, 1, "mask", str(ret < 0)); printed(F, 1, "one", str(ret <= 0)); printed(F, 1, "values", str(ret[ret < 0]))
num(F, 2, ret[ret < 0].mean(), {"all-days": ret[ret < 0].sum() / 7, "sum": ret[ret < 0].sum(), "mean-all": ret.mean(), "sign": -ret[ret < 0].mean()})
num(F, 3, (ret < 0).mean(), {"count": 3, "loss-mean": ret[ret < 0].mean(), "winners": (ret >= 0).mean(), "of-six": 3 / 6})
correct(F, 4, "error"); chk("l3 s4 and raises ValueError", raises("r[r < 0 and r > -2]", "ValueError", r=ret))
chk("l3 s5 no brackets fails on floats", raises("r[r < 0 & r > -2]", "TypeError", r=ret))
num(F, 6, (np.where(ret > 0, 1, -1) == -1).sum(), {"flat": (ret < 0).sum()})
correct(F, 7, "right")
x5 = np.array([3, -1, 4, -1, 5])
correct(F, "q-filter", "right"); printed(F, "q-filter", "right", str(x5[x5 > 3])); printed(F, "q-filter", "mask", str(x5 > 3))
num(F, "q-count", (x5 < 0).sum(), {"values": x5[x5 < 0].sum(), "len": len(x5)})
correct(F, "q-where", "right"); printed(F, "q-where", "right", str(np.where(x5 > 0, x5, 0))); printed(F, "q-where", "swap", str(np.where(x5 > 0, 0, x5))); printed(F, "q-where", "mask", str(np.where(x5 > 0, 1, 0)))
correct(F, "q-brackets", "right")
for bad in ("x[x >= 0 & x <= 4]", "x[(x >= 0) and (x <= 4)]", "x[0 <= x <= 4]"):
    chk(f"l3 q-brackets {bad} ValueError", raises(bad, "ValueError", x=x5))

# ---------- l4 ----------
F = "l4-broadcasting"
R = np.array([[2.5, 2.5, 1.0], [2.0, -0.5, -1.5], [0.5, 2.0, 2.0], [1.0, 0.0, 0.5]])
m, c = R.mean(axis=0), R.mean(axis=1, keepdims=True)
chk("l4 means", np.allclose(m, [1.5, 1.0, 0.5]) and np.allclose(c.ravel(), [2.0, 0.0, 1.5, 0.5]))
chk("l4 s1 columns of R - m add to 0", np.allclose((R - m).sum(axis=0), 0)); correct(F, 1, "zero")
num(F, 2, (R - m)[1, 2], {"row-index": R[1, 2] - m[1], "sign": (m - R)[1, 2], "raw": R[1, 2]})
for o in W(F, 3)["options"]:
    shape = eval(o["text"].strip("`"))
    ok = True
    try:
        R + np.ones(shape)
    except ValueError:
        ok = False
    chk(f"l4 s3 option {o['id']}", ok == bool(o.get("correct")), f"{shape} broadcasts {ok}")
correct(F, 4, "error"); chk("l4 s4 ValueError", raises("R - R.mean(axis=1)", "ValueError", R=R))
num(F, 5, (R - c)[0, 2], {"stock-mean": R[0, 2] - m[2], "other-day": R[0, 2] - c[2, 0], "raw": R[0, 2]})
correct(F, 6, "true"); chk("l4 s6 same seed same draw", np.random.default_rng(7).normal() == np.random.default_rng(7).normal())
for sid, seed in (("s7", 7), ("s8", 8)):
    path = np.concatenate([[100.0], 100 * np.cumprod(1 + np.random.default_rng(seed).normal(0, 0.01, 60))])
    shown = next(s for s in item(F, 6)["canvas"]["params"]["series"] if s["id"] == sid)["values"]
    chk(f"l4 s6 chart seed {seed}", len(shown) == 61 and np.allclose(shown, np.round(path, 2), atol=0.006), "plotted path differs from the seeded walk")
correct(F, 7, "right"); chk("l4 s7 shape", (np.ones((5, 1)) + np.ones((1, 4))).shape == (5, 4))
correct(F, "q-shape", "right"); correct(F, "q-add-row", "right"); printed(F, "q-add-row", "right", str(np.array([[1, 2], [3, 4]]) + np.array([10, 20])))
correct(F, "q-which-fails", "s2"); correct(F, "q-stream", "false")
g1 = np.random.default_rng(1); a3, b3 = g1.integers(0, 10, 3), g1.integers(0, 10, 3)
chk("l4 q-stream quoted draws", f"`{a3}`" in item(F, "q-stream")["explain"]["text"] and f"`{b3}`" in item(F, "q-stream")["explain"]["text"], f"{a3} {b3}")

# ---------- review-1 ----------
F = "review-1"
pp = np.array([20.00, 25.00, 40.00])
correct(F, "r-rebase-print", "right"); printed(F, "r-rebase-print", "right", str(pp / pp[0])); printed(F, "r-rebase-print", "flip", str(pp[0] / pp))
p3 = np.array([50.00, 55.00, 44.00]); r3 = np.diff(p3) / p3[:-1]
num(F, "r-second-return", r3[1], {"today": np.diff(p3)[1] / p3[2], "change": np.diff(p3)[1], "first": r3[0], "sign": -r3[1]})
num(F, "r-axis-count", 252, {"axis0": 5, "size": 252 * 5, "one": 1})
num(F, "r-ddof", np.std(np.array([1.0, 3.0]), ddof=1), {"pop": np.std(np.array([1.0, 3.0])), "var": np.var(np.array([1.0, 3.0]), ddof=1)})
xg = np.array([0.5, -0.3, 0.0, 1.2])
correct(F, "r-ge-mask", "right"); printed(F, "r-ge-mask", "right", str(xg[xg >= 0])); printed(F, "r-ge-mask", "strict", str(xg[xg > 0])); printed(F, "r-ge-mask", "mask", str(xg >= 0))
num(F, "r-where-sum", np.where(xg < 0, 0.0, xg).sum(), {"plain": xg.sum(), "neg": -0.3})
correct(F, "r-shape-combine", "right"); chk("review-1 shape", (np.ones((6, 1)) - np.ones(4)).shape == (6, 4))
correct(F, "r-day-demean", "right"); chk("review-1 nokeep ValueError", raises("X=np.ones((100,3)); X - X.mean(axis=1)", "ValueError"))
rc = np.array([0.10, -0.05, 0.02])
num(F, "r-compound", np.cumprod(1 + rc)[-1] - 1, {"sum": rc.sum(), "noless": np.prod(1 + rc)})
Rq = np.array([[1.5, -0.5, 2.0], [-1.0, 1.0, -0.5], [2.5, 0.0, -1.0], [0.5, 1.5, 3.0]])
num(F, "r-positive-count", (Rq > 0).sum(axis=0)[1], {"flat": (Rq >= 0).sum(axis=0)[1], "row": (Rq > 0).sum(axis=1)[1], "total": (Rq > 0).sum()})

# ---------- homework-1 ----------
F = "homework-1"
R2 = np.array([[1.0, 2.0], [3.0, 5.0]])
correct(F, "h-square-trap", "right"); printed(F, "h-square-trap", "right", str(R2 - R2.mean(axis=1))); printed(F, "h-square-trap", "meant", str(R2 - R2.mean(axis=1, keepdims=True))); printed(F, "h-square-trap", "cols", str(R2 - R2.mean(axis=0)))
correct(F, "h-inplace", "error"); chk("homework-1 in-place raises UFuncTypeError", raises("p=np.array([100,101,99]); p *= 1.01", "UFuncTypeError"))
rb = np.array([0.012, -0.025, 0.004, 0.031, -0.008, -0.022, 0.001, 0.019])
num(F, "h-big-moves", (np.abs(rb) > 0.02).mean(), {"ups": (rb > 0.02).mean(), "count": 3, "downs": (rb < -0.02).mean()})
ww, rw = np.array([0.5, 0.3, 0.2]), np.array([0.02, -0.01, 0.05])
num(F, "h-weighted", (ww * rw).sum(), {"plain": rw.mean(), "sum": rw.sum()})
pv = np.array([250.00, 252.50, 247.45, 249.92, 254.92]); rv = pv[1:] / pv[:-1] - 1
model = item(F, "h-debug-vol")["model"]
for label, v in (("returns 0.009982", f"{rv[2]:.6f}"), ("returns 0.020006", f"{rv[3]:.6f}"), ("mean", f"{rv.mean():.6f}"), ("sample sd", f"{np.std(rv, ddof=1):.6f}"),
                 ("annual", f"{np.std(rv, ddof=1) * np.sqrt(252):.4f}"), ("script", f"{np.std(rv) * 252:.2f}"), ("ssq", f"{((rv - rv.mean()) ** 2).sum():.8f}")):
    chk(f"homework-1 debug-vol model {label}", v in model, v)
chk("homework-1 debug-vol list division TypeError", raises("p=[1.0,2.0,3.0]; p[1:]/p[:-1]", "TypeError"))

# ---------- l5 ----------
F = "l5-columns-with-labels"
D5 = pd.DataFrame({"open": [12.40, 12.55, 12.30, 12.50, 12.60], "close": [12.55, 12.31, 12.48, 12.62, 12.44], "volume": [18400, 22100, 15700, 19800, 24300]},
                  index=["2024-03-04", "2024-03-05", "2024-03-06", "2024-03-07", "2024-03-08"])
num(F, 3, D5.iloc[1]["close"], {"from-one": D5.iloc[0]["close"], "third": D5.iloc[2]["close"]})
correct(F, 4, "keyerror"); chk("l5 s4 KeyError", raises("df[0]", "KeyError", df=D5))
num(F, 5, len(D5.loc["2024-03-05":"2024-03-07", "close"]), {"list-slice": 2, "all": 5})
chk("l5 s6 up rows", list(D5[D5["close"] > D5["open"]].index) == ["2024-03-04", "2024-03-06", "2024-03-07"])
correct(F, 7, "right"); chk("l5 s7 loc -1 KeyError", raises('df.loc[-1, "volume"]', "KeyError", df=D5)); chk("l5 s7 iloc name error", raises('df.iloc[-1, "volume"]', "ValueError", df=D5))
chk("l5 s10 float noise on 7 x 1.05", 7 * 1.05 != 7.35 and round(7 * 1.05, 2) == 7.35)
correct(F, "q-shape", "right"); chk("l5 q-shape", D5[["close"]].shape == (5, 1))
num(F, "q-iloc-slice", len(D5.iloc[1:3]), {"inclusive": 3})
# F3: the slip 18400 is df.iloc[0, 2]; "counted the columns from 1" gives column 1 = open = 12.40
w = W(F, "q-position-pair"); line = item(F, "q-position-pair")["feedback"]["byKey"]["from-one"]
chk("l5 q-position-pair key", abs(w["answer"] - D5.iloc[0, 1]) < 1e-9)
chk("F3 l5 q-position-pair slip from-one follows from its line", not ("counted the columns from 1" in line and next(x for x in w["wrong"] if x["id"] == "from-one")["value"] == D5.iloc[0, 2]),
    "counting columns from 1 reads open, 12.40; 18400 is one column too far, df.iloc[0, 2]")
chk("l5 q-position-pair slip index-col", next(x for x in w["wrong"] if x["id"] == "index-col")["value"] == D5.iloc[0, 0])
row = out('print(df.loc["2024-03-07"])', df=D5)
correct(F, "q-row-type", "right"); chk("l5 q-row-type printed row is float", "19800.00" in row and D5.loc["2024-03-07", "volume"] == 19800 and D5["volume"].dtype.kind == "i", row)

# ---------- l6 ----------
F = "l6-loading-prices"
CSV6 = "date,close,volume\n2024-02-28,12.18,16900\n2024-02-29,12.25,15200\n2024-03-01,12.40,17300\n2024-03-04,12.55,18400\n2024-03-05,12.31,22100\n"
d6 = pd.read_csv(io.StringIO(CSV6), index_col="date"); d6p = pd.read_csv(io.StringIO(CSV6), index_col="date", parse_dates=True)
chk("l6 s0 default index", list(pd.read_csv(io.StringIO(CSV6)).index) == [0, 1, 2, 3, 4])
num(F, 1, d6.loc["2024-03-04", "close"], {"next": 12.31, "prev": 12.40})
chk("l6 s2 partial date", len(d6p.loc["2024-03"]) == 3 and raises('df.loc["2024-03"]', "KeyError", df=d6))
num(F, 3, d6["close"].describe()["50%"], {"mean": d6["close"].mean(), "file-middle": d6["close"].iloc[2]})
chk("l6 s4 busiest first", str(d6p.sort_values("volume", ascending=False).index[0].date()) == "2024-03-05")
correct(F, 5, "keyerror"); chk("l6 s5 KeyError", raises('df.loc["2024-03-04", "close"]', "KeyError", df=pd.read_csv(io.StringIO(CSV6))))
num(F, 6, d6p.iloc[::-1]["close"].iloc[0], {"earliest": d6p["close"].iloc[0]})
correct(F, 7, "right")
# F4: the hint and explanation say double brackets are what writes the header; a Series writes the same text
a = d6p.sort_index()[["close"]].to_csv(float_format="%.2f"); b = d6p.sort_index()["close"].to_csv(float_format="%.2f")
chk("l6 s9 frame text", a.startswith("date,close\n2024-02-28,12.18\n"))
chk("F4 l6 s9 the explanation does not credit the header to the frame", not (a == b and "so the index is written as `date`" in item(F, 9)["explain"]["text"]),
    "df['close'].to_csv(float_format='%.2f') gives the identical text in pandas 2.2.3")
# F5: nlargest leads with 11 March (230.75), not 4 March (120.50)
PNL = "date,pnl\n2024-03-04,120.50\n2024-03-05,-340.25\n2024-03-06,85.00\n2024-03-07,-512.80\n2024-03-08,-45.10\n2024-03-11,230.75\n2024-03-12,-198.40\n2024-03-13,-12.00\n"
lead = pd.read_csv(io.StringIO(PNL), index_col="date")["pnl"].nlargest(5).index[0]
t1 = item(F, 10)["feedback"]["byKey"]["test-1"]
chk("F5 l6 s10 test-1 line names the day the largest P&L leads with", not ("If 4 March leads, you took the largest" in t1 and lead == "2024-03-11"), f"nlargest leads with {lead}")
correct(F, "q-shape-read", "right"); correct(F, "q-describe-std", "right")
chk("l6 q-describe-std figures", f"{d6['close'].std():.4f}" == "0.1434" and f"{np.std(d6['close'].to_numpy()):.4f}" == "0.1283" and abs(math.sqrt(5 / 4) - 1.118) < 5e-4)
sq = pd.Series([12.40, 12.25, 12.55, 12.18, 12.31])
correct(F, "q-nsmallest", "right"); printed(F, "q-nsmallest", "right", str(sq.nsmallest(2).tolist())); printed(F, "q-nsmallest", "largest", str(sq.nlargest(2).tolist()))
correct(F, "q-partial-text", "right")

# ---------- l7 ----------
F = "l7-gaps"
CSV7 = "date,close,volume\n2024-03-04,12.55,18400\n2024-03-05,12.31,22100\n2024-03-06,,\n2024-03-07,12.62,19800\n2024-03-08,12.44,\n2024-03-11,,21000\n"
d7 = pd.read_csv(io.StringIO(CSV7), index_col="date", parse_dates=True)
correct(F, 1, "right"); chk("l7 s1 gaps per column", d7.isna().sum().tolist() == [2, 2])
num(F, 2, len(d7.dropna()), {"close-only": len(d7.dropna(subset=["close"])), "cells": 6 - 4})
r7 = pd.Series([0.8, None, -0.4, 1.1, None])
correct(F, 3, "right"); printed(F, 3, "right", str(r7.mean())); printed(F, 3, "zero", str(rnd(r7.fillna(0).mean(), 6))); printed(F, 3, "nan", str(np.mean(r7.to_numpy())))
# F6: np.mean on the Series r itself skips NaN (it calls Series.mean); only the bare array gives nan
chk("F6 l7 s3 explain names the array, not the Series", not (np.mean(r7) == 0.5 and "NumPy's `np.mean` would give `nan`" in item(F, 3)["explain"]["text"]),
    f"np.mean(r) on the Series is {np.mean(r7)}; np.mean(r.to_numpy()) is nan")
num(F, 4, r7.fillna(0).mean(), {"skip": r7.mean()})
correct(F, 5, "zero"); chk("l7 s5 == nan counts 0", (d7["close"] == np.nan).sum() == 0)
num(F, 6, d7["close"].ffill().loc["2024-03-06"], {"bfill": d7["close"].bfill().loc["2024-03-06"], "interp": d7["close"].interpolate().loc["2024-03-06"]})
z = d7["close"].fillna(0).pct_change()
correct(F, 7, "right"); chk("l7 s7 fake crash", z.loc["2024-03-06"] == -1.0 and np.isinf(z.loc["2024-03-07"]) and abs(d7["close"].pct_change().iloc[1] + 0.0191) < 5e-5)
correct(F, 8, "close"); chk("l7 s8 copied volume 41900", d7["volume"].ffill().sum() - d7["volume"].sum() == 41900)
num(F, "q-count", pd.Series([12.55, None, 12.62]).count(), {"len": 3})
num(F, "q-subset", len(d7.dropna(subset=["volume"])), {"any": len(d7.dropna()), "close": 6 - 4})
sf = pd.Series([12.55, None, None, 12.62])
correct(F, "q-ffill-run", "right"); printed(F, "q-ffill-run", "right", str(sf.ffill().tolist())); printed(F, "q-ffill-run", "interp", str(sf.interpolate().round(4).tolist())); printed(F, "q-ffill-run", "one", str(sf.ffill(limit=1).tolist()))
correct(F, "q-bfill", "right")

# ---------- l8 ----------
F = "l8-new-columns"
d8 = pd.DataFrame({"close": [12.55, 12.31, 12.48, 12.62, 12.44]}, index=["2024-03-04", "2024-03-05", "2024-03-06", "2024-03-07", "2024-03-08"])
d8["ret"] = d8["close"].pct_change()
num(F, 0, d8["ret"].iloc[1], {"change": (12.31 - 12.55) / 100, "new-base": (12.31 - 12.55) / 12.31, "sign": -d8["ret"].iloc[1]})
correct(F, 1, "nan")
shown = [item(F, 1)["explain"]["canvas"]["values"][f"r{i}c2"].replace("−", "-") for i in range(1, 5)]
chk("l8 s1 shown returns", shown == [f"{v:.6f}" for v in d8["ret"].iloc[1:]], str(shown))
num(F, 2, round(d8["ret"].iloc[2], 4), {"from-one": round(d8["ret"].iloc[1], 4), "next": round(d8["ret"].iloc[3], 4)})
chk("l8 s3 signal", np.where(d8["ret"] > 0, 1, -1).tolist() == [-1, -1, 1, 1, -1] and np.isnan(np.sign(d8["ret"]).iloc[0]))
# F8: "Any comparison with NaN is False" fails for !=
chk("F8 l8 s3 explain does not say every comparison with NaN is False", not ((np.nan != 0) and "Any comparison with NaN is False" in item(F, 3)["explain"]["text"]), "NaN != 0 is True")
e = d8.copy(); e["flag"] = 0
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    e[e["ret"] < 0]["flag"] = -1
correct(F, 4, "zero"); chk("l8 s4 chained write is lost", (e["flag"] == -1).sum() == 0)
e.loc[e["ret"] < 0, "flag"] = -1
num(F, 5, e["flag"].sum(), {"nan": -3, "copy": 0, "sign": 2})
book = pd.DataFrame({"price": [118.40, 2.15, 6.62, 0.71], "qty": [50, 2000, 800, 5000]}, index=["AZN", "BARC", "HSBA", "VOD"])
correct(F, 6, "keyerror"); chk("l8 s6 KeyError", raises('book.apply(lambda row: row["price"] * row["qty"])', "KeyError", book=book)); chk("l8 s6 total", round((book["price"] * book["qty"]).sum(), 2) == 19066.0)
e2 = d8.copy(); e2.loc[e2["ret"].isna(), "size"] = 0
correct(F, 7, "right"); chk("l8 s7 other rows NaN", e2["size"].tolist()[0] == 0 and e2["size"].isna().sum() == 4)
chk("l8 s9 spread figures", round(0.02 / 12.31 * 10000, 1) == 16.2 and round(0.02 / 12.30 * 10000, 1) == 16.3)
s3 = pd.Series([10.00, 11.00, 9.90])
correct(F, "q-pct-change", "right"); printed(F, "q-pct-change", "right", str(s3.pct_change().round(2).tolist())); printed(F, "q-pct-change", "diff", str(s3.diff().round(2).tolist()))
correct(F, "q-apply", "right"); chk("l8 q-apply same values", np.allclose(book.apply(lambda row: row["price"] * row["qty"], axis=1), book["price"] * book["qty"]))
correct(F, "q-where-nan", "right"); printed(F, "q-where-nan", "right", str(np.where(pd.Series([None, 0.5, -0.2]) > 0, 1, -1).tolist()))
num(F, "q-assign", 1, {"changed": 2})

# ---------- review-2 ----------
F = "review-2"
correct(F, "r-same-rows", "right"); chk("review-2 same rows", D5.iloc[1:4].equals(D5.loc["2024-03-05":"2024-03-07"]))
chk("review-2 loc[1:4] TypeError", raises("df.loc[1:4]", "TypeError", df=D5)); chk("review-2 iloc text TypeError", raises('df.iloc["2024-03-05":"2024-03-07"]', "TypeError", df=D5))
num(F, "r-backwards", round(98.00 / 101.50 - 1, 4), {"sorted": round(101.50 / 98.00 - 1, 4), "sign": 0.0345})
rs = pd.Series([0.012, None, -0.006, 0.009])
num(F, "r-share-missing", rs.isna().mean(), {"count": 1, "mean": rs.mean()})
cs = pd.Series([50.00, 50.50, 50.50, 49.80, 50.10, 50.10]).pct_change()
num(F, "r-signal-count", (np.where(cs > 0, 1, -1) == -1).sum(), {"loss-only": (cs < 0).sum(), "no-nan": (cs <= 0).sum(), "no-flat": (cs < 0).sum() + 1})
b2 = book.copy(); b2.loc["HSBA", "qty"] = 1200
num(F, "r-book-update", round((b2["price"] * b2["qty"]).sum(), 2), {"before": 19066, "hsba": 6.62 * 1200})
num(F, "r-describe-count", d7["close"].describe()["count"], {"len": 6, "gaps": 2})
correct(F, "r-ffill-returns", "right"); chk("review-2 ffill returns", abs(12.62 / 12.31 - 1 - 0.0252) < 5e-5 and abs(math.sqrt(12.62 / 12.31) - 1 - 0.0126) < 1e-4)

# ---------- homework-2 ----------
F = "homework-2"
correct(F, "h-loc-mask", "right"); printed(F, "h-loc-mask", "right", str(D5.loc[D5["volume"] > 20000, "close"].tolist())); printed(F, "h-loc-mask", "volume", str(D5.loc[D5["volume"] > 20000, "volume"].tolist()))
num(F, "h-ffill-mean", d7["close"].ffill().mean(), {"skip": d7["close"].mean(), "zero": d7["close"].fillna(0).mean()})
correct(F, "h-describe-count", "right"); printed(F, "h-describe-count", "right", str(d7.describe().loc["count"].tolist()))
num(F, "h-last-three", D5.iloc[-3:]["close"].mean(), {"one": D5.iloc[-3]["close"], "two": D5.iloc[-2:]["close"].mean(), "first": D5.iloc[:3]["close"].mean()})
model = item(F, "h-cleaning-review")["model"]
raw = pd.read_csv(io.StringIO(CSV7)); z0 = raw.fillna(0); z0["ret"] = z0["close"].pct_change()
good = d7.sort_index().copy(); good["close"] = good["close"].ffill(); good["ret"] = good["close"].pct_change()
chk("homework-2 review model figures", np.isinf(z0["ret"].mean()) and z0["volume"].mean() == 13550 and d7["volume"].mean() == 20325 and f"{good['ret'].mean():.6f}".replace("-", "−") in model and "13550" in model and "20325" in model,
    f"{z0['ret'].mean()} {z0['volume'].mean()} {good['ret'].mean():.6f}")
chk("homework-2 review KeyError", raises('df.loc["2024-03-06", "close"]', "KeyError", df=raw))
chk("homework-2 exposures figures", (5920 + 5296, -7311 - 4850) == (11216, -12161))

# ---------- l9 ----------
F = "l9-returns-with-shift"
c9 = pd.Series([12.55, 12.31, 12.48, 12.62, 12.44], index=pd.to_datetime(["2024-03-04", "2024-03-05", "2024-03-06", "2024-03-07", "2024-03-08"]))
num(F, 1, c9.shift(2).isna().sum(), {"none": 0, "three": 3})
r9 = c9 / c9.shift(1) - 1
num(F, 2, r9.loc["2024-03-06"], {"back": 12.31 / 12.48 - 1, "diff": 12.48 - 12.31, "next": r9.loc["2024-03-07"]})
lr = np.log(c9 / c9.shift(1))
correct(F, 3, "right"); printed(F, 3, "right", str(round(lr.sum(), 6))); printed(F, 3, "simple", str(round(12.44 / 12.55 - 1, 6))); printed(F, 3, "sumr", str(round(r9.sum(), 6)))
shown = [r[2].replace("−", "-") for r in item(F, 3)["canvas"]["params"]["rows"][1:]]
chk("l9 s3 shown log returns", shown == [f"{v:.6f}" for v in lr.iloc[1:]], str(shown))
correct(F, 4, "right"); chk("l9 s4 NaN counts", c9.pct_change().loc["2024-03-05":"2024-03-07"].isna().sum() == 0 and c9.loc["2024-03-05":"2024-03-07"].pct_change().isna().sum() == 1)
back = c9.iloc[::-1].pct_change()
correct(F, 5, "right"); printed(F, 5, "right", str(round(back.loc["2024-03-07"], 6))); printed(F, 5, "true", str(round(r9.loc["2024-03-07"], 6))); printed(F, 5, "eighth", str(round(r9.loc["2024-03-08"], 6)))
correct(F, 7, "right"); chk("l9 s7 log from simple", np.allclose(np.log(1 + r9.dropna()), lr.dropna()) and f"{lr.loc['2024-03-06']:.6f}" == "0.013715")
chk("l9 s8 text dates sort wrongly", sorted(["2024-3-11", "2024-3-8", "2024-3-7", "2024-3-6"])[0] == "2024-3-11")
chk("l9 s9 explain sum", rnd(math.log(54.45 / 50), 4) == 0.0853)
correct(F, "q-shift-list", "right"); printed(F, "q-shift-list", "right", str(pd.Series([10.00, 11.00, 12.10]).shift(1).tolist())); printed(F, "q-shift-list", "up", str(pd.Series([10.00, 11.00, 12.10]).shift(-1).tolist()))
num(F, "q-log-return", math.log(55 / 50), {"simple": 0.1, "diff": 5})
correct(F, "q-newest-fix", "right"); chk("l9 q-newest-fix figures", f"{-back.loc['2024-03-07']:.6f}" == "-0.014469" and f"{r9.loc['2024-03-08']:.6f}" == "-0.014263")
correct(F, "q-lookahead", "right")

# ---------- l10 ----------
F = "l10-rolling"
c10 = pd.Series([12.40, 12.55, 12.31, 12.48, 12.62, 12.44, 12.70, 12.85, 12.66, 12.90, 13.05, 12.98],
                index=pd.to_datetime(["2024-04-02", "2024-04-03", "2024-04-04", "2024-04-05", "2024-04-08", "2024-04-09", "2024-04-10", "2024-04-11", "2024-04-12", "2024-04-15", "2024-04-16", "2024-04-17"]))
ma3, ma5 = c10.rolling(3).mean(), c10.rolling(5).mean()
ser = {s["id"]: s["values"] for s in item(F, 0)["canvas"]["params"]["series"]}
chk("l10 s0 plotted 3-day mean", np.allclose(pd.Series(ser["ma"], dtype=float).dropna(), ma3.dropna().round(4)))
# F14: the option quotes a move of 0.07; the caption the learner reads shows the mean at 2 places, 12.51 then 12.59
shown_move = round(round(ma3.iloc[6], 2) - round(ma3.iloc[5], 2), 2)
chk("l10 s0 price jump 0.26", round(c10.iloc[6] - c10.iloc[5], 2) == 0.26)
chk("F14 l10 s0 option 'same' quotes the move the caption shows", not ("the mean moves only 0.07" in next(o["why"] for o in W(F, 0)["options"] if o["id"] == "same") and shown_move != 0.07), f"caption shows £12.51 then £12.59: {shown_move}")
num(F, 1, ma3.loc["2024-04-08"], {"before": c10.iloc[1:4].mean(), "centred": c10.iloc[3:6].mean(), "two": c10.iloc[3:5].mean()})
ser2 = {s["id"]: s["values"] for s in item(F, 2)["canvas"]["params"]["series"]}
chk("l10 s2 plotted 5-day mean", np.allclose(pd.Series(ser2["ma"], dtype=float).dropna(), ma5.dropna().round(4)))
num(F, 2, ma5.isna().sum(), {"five": 5, "zero": 0, "eight": ma5.notna().sum()})
correct(F, 3, "three"); chk("l10 s3 NaN rows", c10.pct_change().rolling(3).std().isna().sum() == 3)
vol5 = c10.pct_change().rolling(5).std()
chk("l10 s4 plotted vol5", np.allclose(pd.Series(item(F, 4)["canvas"]["params"]["series"][0]["values"], dtype=float).dropna(), vol5.dropna().round(6)))
v = round(vol5.iloc[-1], 6)
num(F, 4, v * math.sqrt(252), {"times252": v * 252, "month": v * math.sqrt(12), "cal": v * math.sqrt(365)})
pos = (c10 > ma3).astype(int); ret10 = c10.pct_change()
correct(F, 5, "right"); chk("l10 s5 totals", f"{(pos * ret10).sum():.4f}" == "0.0830" and f"{(pos.shift(1) * ret10).sum():.4f}" == "0.0002" and f"{(pos * ret10).sum():.5f}" in item(F, 9)["explain"]["text"],
                            f"{(pos * ret10).sum():.5f} {(pos.shift(1) * ret10).sum():.6f}")
rows = item(F, 5)["canvas"]["params"]["rows"]
chk("l10 s5 table", all(abs(float(rw[2]) - ma3.loc["2024-" + rw[0][5:]]) < 5e-5 and int(rw[3]) == pos.loc[rw[0]] and abs(float(rw[4].replace("−", "-")) - ret10.loc[rw[0]]) < 5e-7 for rw in rows))
correct(F, 6, "eleven")
correct(F, "q-rolling-list", "right"); printed(F, "q-rolling-list", "right", str(pd.Series([1.0, 2.0, 3.0, 4.0]).rolling(2).mean().tolist()))
num(F, "q-annualise", 0.015 * math.sqrt(252), {"times252": 0.015 * 252, "cal": 0.015 * math.sqrt(365)})
correct(F, "q-min-periods", "right"); printed(F, "q-min-periods", "right", str(pd.Series([1.0, 2.0, 3.0, 4.0]).rolling(3, min_periods=1).mean().tolist())); printed(F, "q-min-periods", "nan", str(pd.Series([1.0, 2.0, 3.0, 4.0]).rolling(3).mean().tolist()))
correct(F, "q-window-days", "right")

# ---------- l11 ----------
F = "l11-daily-to-monthly"
d11 = pd.DataFrame({"close": [12.22, 12.05, 12.18, 12.31, 12.40, 12.25, 12.40, 12.71, 12.66], "volume": [16100, 18300, 14900, 15600, 17300, 15200, 16900, 14200, 19800]},
                   index=pd.to_datetime(["2024-01-30", "2024-01-31", "2024-02-01", "2024-02-02", "2024-02-28", "2024-02-29", "2024-03-01", "2024-03-27", "2024-03-28"]))
me = d11["close"].resample("ME").last(); vm = d11["volume"].resample("ME").sum()
correct(F, 1, "right"); chk("l11 s1 labels and caption", [str(x.date()) for x in me.index] == ["2024-01-31", "2024-02-29", "2024-03-31"] and vm.tolist() == [34400, 63000, 50900] and me.tolist() == [12.05, 12.25, 12.66]
                            and pd.Timestamp("2024-03-31").day_name() == "Sunday" and pd.Timestamp("2024-03-29").day_name() == "Friday")
num(F, 2, vm.loc["2024-02"].iloc[0], {"last": 15200, "mean": d11["volume"].loc["2024-02"].mean(), "all": d11["volume"].sum()})
mm = d11["close"].resample("ME").mean()
num(F, 4, 12.25 / 12.05 - 1, {"mean": mm.pct_change().iloc[1], "first": 12.18 / 12.05 - 1, "back": 12.05 / 12.25 - 1})
s5 = pd.Series([10.00, 11.00], index=pd.to_datetime(["2024-01-31", "2024-03-28"])).resample("ME").last()
correct(F, 5, "right"); chk("l11 s5 empty bucket", len(s5) == 3 and np.isnan(s5.iloc[1]))
correct(F, 6, "five")
chk("l11 s7 resample sorts a newest-first frame", d11.iloc[::-1]["close"].resample("ME").last().tolist() == [12.05, 12.25, 12.66])
num(F, "q-rows", 6, {"five": 5, "days": len(pd.bdate_range("2024-01-02", "2024-06-28")) - 4})  # 129 weekdays less 4 London holidays (29 March, 1 April, 6 and 27 May)
correct(F, "q-volume-rule", "sum")
num(F, "q-monthly-ret", 52 / 50 - 1, {"avg": 51.5 / 50 - 1, "pct": 4})
correct(F, "q-first-nan", "right")

# ---------- l12 ----------
F = "l12-split-apply-combine"
d12 = pd.DataFrame({"ticker": ["BARC", "VOD", "AZN"] * 3, "ret": [-1.2, 0.5, 0.8, 1.5, 0.1, -0.4, 0.6, -0.9, 1.1]})
gm = d12.groupby("ticker")["ret"].mean()
num(F, 1, gm["BARC"] / 100, {"all": d12["ret"].mean() / 100, "sum": 0.9 / 100, "first": -1.2 / 100})
correct(F, 2, "right"); chk("l12 s2 group means sorted", list(gm.index) == ["AZN", "BARC", "VOD"] and np.allclose(gm, [0.5, 0.3, -0.1]) and f"{d12['ret'].mean():.4f}" == "0.2333")
dn = d12.copy(); dn.loc[4, "ret"] = None; ag = dn.groupby("ticker")["ret"].agg(["mean", "count", "size"]).loc["VOD"]
correct(F, 3, "right"); chk("l12 s3 VOD", np.allclose(ag.tolist(), [-0.2, 2, 3]) and abs(-0.4 / 3 + 0.1333) < 5e-5)
r12 = pd.Series([0.4, -0.2, 0.6, 0.1, -0.3, -0.8, 0.5, 0.2, 0.3, 0.7], index=pd.bdate_range("2024-03-04", periods=10))
wd = r12.groupby(r12.index.day_name()).mean()
num(F, 4, wd["Monday"], {"first": 0.4, "all": r12.mean(), "sum": -0.4, "sign": 0.2})
st = pd.DataFrame({"ticker": ["AZN"] * 3 + ["BARC"] * 3 + ["VOD"] * 3, "close": [118.40, 119.35, 118.87, 2.15, 2.18, 2.16, 0.72, 0.71, 0.73]})
correct(F, 5, "right"); printed(F, 5, "right", str(round(st["close"].pct_change().loc[3], 4))); printed(F, 5, "next", str(round(st.groupby("ticker")["close"].pct_change().loc[4], 4)))
num(F, 6, st.groupby("ticker")["close"].pct_change().isna().sum(), {"one": st["close"].pct_change().isna().sum(), "zero": 0})
correct(F, 7, "four")
tq = pd.DataFrame({"ticker": ["VOD", "BARC", "VOD"], "qty": [300, 150, -100]})
correct(F, "q-group-sum", "right"); printed(F, "q-group-sum", "right", str(tq.groupby("ticker")["qty"].sum().tolist()))
correct(F, "q-count-size", "right"); correct(F, "q-long-returns", "right")
correct(F, "q-day-order", "right"); printed(F, "q-day-order", "right", str(wd.index[0]))

# ---------- l13 ----------
F = "l13-joining-on-dates"
lon = pd.DataFrame({"date": pd.to_datetime(["2024-03-26", "2024-03-27", "2024-03-28", "2024-04-02", "2024-04-03"]), "close": [12.62, 12.70, 12.66, 12.80, 12.74]})
ny = pd.DataFrame({"date": pd.to_datetime(["2024-03-26", "2024-03-27", "2024-03-28", "2024-04-01", "2024-04-02", "2024-04-03"]), "close": [38.40, 38.95, 39.10, 38.70, 39.25, 39.60]})
num(F, 0, len(set(lon["date"]) & set(ny["date"])), {"ny": 6, "both": 11, "four": 4})
correct(F, 1, "right"); ml = pd.merge(ny, lon, on="date", how="left"); chk("l13 s1 left join", len(ml) == 6 and np.isnan(ml["close_y"].iloc[3]) and len(pd.merge(ny, lon, on="date")) == 5)
mi = pd.merge(ny, lon, on="date", suffixes=("_ny", "_lon"))
num(F, 2, mi["close_lon"].iloc[3], {"ny": mi["close_ny"].iloc[3], "prev": mi["close_lon"].iloc[2]})
ratio = ny.set_index("date")["close"] / lon.set_index("date")["close"]
correct(F, 3, "right"); printed(F, 3, "right", f"{len(ratio)} {ratio.isna().sum()}")
long13 = pd.concat([ny.assign(ticker="NY"), lon.assign(ticker="LON")], ignore_index=True)
wide = long13.pivot(index="date", columns="ticker", values="close")
correct(F, 4, "right"); chk("l13 s4 wide", wide.shape == (6, 2) and wide.isna().sum().sum() == 1)
# F19: the wide frame has a NaN; pandas 2.2.3 pct_change forward-fills it silently (deprecated), so it is not "ready" until the gap is dropped
with warnings.catch_warnings(record=True) as wl:
    warnings.simplefilter("always")
    wr = wide.pct_change()
padded = wr["LON"].loc["2024-04-01"] == 0.0 and any("fill_method" in str(x.message) for x in wl)
chk("F19 l13 s4 explain does not call the gapped wide frame ready for pct_change", not (padded and "ready for `pct_change` and `corr`" in item(F, 4)["explain"]["text"]),
    "wide.pct_change() pads LON on 1 April (return 0.0, FutureWarning on fill_method); the lesson's own s9 drops the gap first")
tr = pd.DataFrame({"date": pd.to_datetime(["2024-03-27", "2024-03-28", "2024-04-02"]), "qty": [500, -200, 300]})
px = lon[lon["date"] != "2024-03-28"]
num(F, 5, len(pd.merge(tr, px, on="date")), {"three": 3, "four": len(px)})
pts = np.array(item(F, 6)["canvas"]["params"]["points"])
correct(F, 6, "right"); printed(F, 6, "right", str(round(pd.Series(pts[:, 0]).corr(pd.Series(pts[:, 1])), 2)))
correct(F, 7, "left")
rb3 = [item(F, 10)["canvas"]["params"]["series"][0]["values"][1], round(120.11 / 118.40 * 100, 2)]
chk("l13 s10 rebased chart", rb3[0] == rb3[1])
correct(F, "q-row-counts", "right"); num(F, "q-outer", 5, {"inner": 3, "sum": 8, "four": 4}); correct(F, "q-corr-range", "right")
correct(F, "q-suffix", "right"); printed(F, "q-suffix", "right", str(list(pd.merge(ny, lon, on="date").columns)))

# ---------- review-3 ----------
F = "review-3"
correct(F, "r-shift-up", "right"); printed(F, "r-shift-up", "right", str(pd.Series([20.00, 21.00, 23.10]).shift(-1).tolist()))
num(F, "r-compound", round((1 + pd.Series([0.20, -0.20])).prod() - 1, 4), {"sum": 0, "prod": 0.96, "sign": 0.04})
s4 = pd.Series([10.0, 12.0, 11.0, 13.0, 14.0])
num(F, "r-roll4", s4.rolling(4).mean().iloc[-1], {"all": s4.mean(), "first": s4.rolling(4).mean().iloc[3], "three": s4.iloc[-3:].mean()})
correct(F, "r-vol-nan", "right"); chk("review-3 vol NaN", pd.Series(np.linspace(100, 120, 252)).pct_change().rolling(20).std().isna().sum() == 20)
num(F, "r-feb-return", 104.50 / 100 - 1, {"mean": (98 + 103 + 104.5) / 3 / 100 - 1, "first": 98 / 100 - 1})
alt = pd.DataFrame({"ticker": ["AZN", "BARC"] * 10, "close": np.arange(20.0) + 1})
num(F, "r-interleaved", ((alt["ticker"] == alt["ticker"].shift(1)) & alt["close"].pct_change().notna()).sum(), {"half": 9, "all": 19})
correct(F, "r-left-count", "right")
qa = pd.Series([1.0, 2, 3], index=pd.to_datetime(["2024-07-01", "2024-07-02", "2024-07-03"])) / pd.Series([1.0, 2, 3], index=pd.to_datetime(["2024-07-02", "2024-07-03", "2024-07-04"]))
correct(F, "r-align", "right"); printed(F, "r-align", "right", f"{len(qa)} {qa.isna().sum()}")
correct(F, "r-centred", "right"); cen = pd.Series(np.arange(10.0)).rolling(5, center=True).mean(); chk("review-3 centred window uses two later rows", cen.iloc[2] == np.arange(5.0).mean())
num(F, "r-empty-month", len(pd.Series([1.0, 2.0], index=pd.to_datetime(["2024-04-30", "2024-06-03"])).resample("ME").last()), {"two": 2})

# ---------- homework-3 ----------
F = "homework-3"
correct(F, "h-vol-target", "right")
wser = pd.Series([50.00, 50.50, 51.00, 50.80, 51.20, 51.50, 51.00, 52.00, 52.40, 52.53], index=pd.bdate_range("2024-07-01", periods=10))
wk = wser.resample("W-FRI").last()
num(F, "h-weekly", wk.pct_change().iloc[1], {"first": 52.53 / 50 - 1, "mean": wser.resample("W-FRI").mean().pct_change().iloc[1]})
d1 = pd.to_datetime(["2024-03-27", "2024-03-28", "2024-04-02"]); d2 = pd.to_datetime(["2024-03-27", "2024-03-28", "2024-03-28", "2024-04-02"])
trd = pd.DataFrame({"date": d1, "qty": [500, -200, 300]}); prc = pd.DataFrame({"date": d2, "close": [12.70, 12.66, 12.68, 12.80]})
val = pd.merge(trd, prc, on="date"); fix = pd.merge(trd, prc.drop_duplicates("date", keep="last"), on="date")
num(F, "h-dup-key", len(val), {"three": 3, "five": 5})
chk("homework-3 dup-key book values", round((val["qty"] * val["close"]).sum(), 2) == 5122.0 and round((fix["qty"] * fix["close"]).sum(), 2) == 7654.0)
dg = pd.DataFrame({"ticker": ["A", "B", "A", "B", "A", "B"], "ret": [0.02, 0.01, None, -0.03, -0.01, 0.05]})
num(F, "h-group-nan", dg.groupby("ticker")["ret"].mean()["A"], {"zero": 0.01 / 3})
model = item(F, "h-backtest-review")["model"]
chk("homework-3 backtest model figures", f"{(0.01 + 0.02 - 0.01) / 3:.6f}" in model and f"{1.01 * 1.02 * 0.99 - 1:.6f}" in model)
strat = pd.Series([np.nan, 0.01, 0.02, -0.01], index=pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"]))
chk("homework-3 backtest model: prod skips the first NaN", abs(((1 + strat).resample("ME").prod() - 1).iloc[0] - 0.019898) < 5e-7)

# ---------- figures quoted inside test-N feedback lines ----------
def bk(f, sel, k):
    return item(f, sel)["feedback"]["byKey"][k]


chk("l2 s8 test-1 quotes the axis=0 slip", ", ".join(str(v) for v in np.cumsum(pnl.sum(axis=0))) in bk("l2-shapes-and-axes", 8, "test-1"), str(np.cumsum(pnl.sum(axis=0))))
chk("l2 s9 test-1 factors", f"{math.sqrt(3 / 4):.2f}" in bk("l2-shapes-and-axes", 9, "test-1") and f"{math.sqrt(252):.1f}" in bk("l2-shapes-and-axes", 9, "test-1"))
chk("l4 s8 test-1 about 15%", "15%" in bk("l4-broadcasting", 8, "test-1") and round((math.sqrt(4 / 3) - 1) * 100) == 15)
chk("homework-1 annual-vol test-1 figures", f"{np.std(rv) * math.sqrt(252):.3f}" in bk("homework-1", "h-annual-vol", "test-1") and np.std(rv, ddof=1) * 252 > 4 and f"{np.std(rv, ddof=1) * math.sqrt(252):.4f}" in bk("homework-1", "h-annual-vol", "test-1"))
chk("l9 s10 test-1 same-day gain 138.10", "138.10" in bk("l9-returns-with-shift", 10, "test-1") and round(10000 * r9.loc["2024-03-06"], 2) == 138.10)
chk("l10 s8 test-1 figures", round(vol5.dropna().iloc[0], 3) == 0.016 and vol5.dropna().iloc[0] * 252 > 4)
chk("l11 s7 test-1 figures", all(x in bk("l11-daily-to-monthly", 7, "test-1") for x in (f"{mm.iloc[0]:.3f}", f"{mm.iloc[1]:.3f}", f"{d11['close'].resample('ME').first().iloc[0]:.2f}")))
barc = np.array([-0.012, 0.015, 0.006])
chk("l12 s9 test-1 figures", f"{barc.std(ddof=1):.6f}" in bk("l12-split-apply-combine", 9, "test-1") and f"{barc.std():.6f}" in bk("l12-split-apply-combine", 9, "test-1"))
d3 = pd.bdate_range("2024-05-01", periods=10)
w3 = pd.DataFrame({"AZN": [118.40, 120.11, 122.00, 121.53, 121.14, 121.45, 121.09, 120.80, 122.90, 122.51], "BARC": [2.15, 2.16, 2.18, 2.17, 2.16, 2.19, 2.22, 2.22, 2.27, 2.23]}, index=d3)
chk("l13 s10 test-1 figures", f"{w3.corr().iloc[0, 1]:.4f}" in bk("l13-joining-on-dates", 10, "test-1") and f"{w3.pct_change().corr().iloc[0, 1]:.4f}" in bk("l13-joining-on-dates", 10, "test-1"), f"{w3.corr().iloc[0, 1]:.4f} {w3.pct_change().corr().iloc[0, 1]:.4f}")
chk("homework-3 weekly mean line", "50.70" in bk("homework-3", "h-weekly", "mean") and "51.886" in bk("homework-3", "h-weekly", "mean") and np.allclose(wser.resample("W-FRI").mean(), [50.70, 51.886]))

# ---------- lesson pointers and conventions ----------
alltext = " ".join(json.dumps(doc(p.stem), ensure_ascii=False) for p in sorted(ROOT.glob("*.json")) if p.stem != "course")
for phrase in ("last lesson", "previous lesson", "next lesson", "earlier lesson", "lesson 1", "lesson 2", "lesson 3", "lesson 4", "lesson 5", "lesson 6", "lesson 7", "lesson 8", "lesson 9"):
    chk(f"no unchecked lesson pointer '{phrase}'", phrase not in alltext.lower(), "a pointer to check against the level map")
# F1: l2 s9 gives the square-root rule with no hypothesis; every later statement (homework-1, l10 s4, l10 q-annualise) says independent
t = item("l2-shapes-and-axes", 9)["explain"]["text"]
chk("F1 l2 s9 states the hypothesis of the square-root rule where it first appears", not ("Daily variance adds up over 252 days" in t and "independent" not in t and "uncorrelated" not in t),
    "first statement of the rule drops 'independent'; Part C shows it fails for autocorrelated returns")
# F2: "every run and every machine" needs the NumPy version (NEP 19: Generator streams may change between releases)
t = " ".join([item("l4-broadcasting", 9)["explain"]["text"], next(o["why"] for o in W("l4-broadcasting", 6)["options"] if o["id"] == "either")])
chk("F2 l4 seed claim names the NumPy version", not ("every machine" in t and "version" not in t), "NEP 19: Generator method streams are not frozen across NumPy releases")


# ============================== Part B: wrong programs and correct alternatives ==============================
def _judge(a, e, cmp):
    def flat(v):
        if hasattr(v, "to_numpy") and getattr(v, "ndim", 0) == 2:
            return v.to_numpy().tolist()
        return v.tolist() if hasattr(v, "tolist") and not isinstance(v, (int, float, complex, str)) else v

    def nan(v):
        try:
            return bool(v != v)
        except Exception:  # noqa: BLE001
            return False

    def same(x, y, close):
        x, y = flat(x), flat(y)
        if isinstance(x, dict) or isinstance(y, dict):
            return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(same(x[k], y[k], close) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(same(p, q, close) for p, q in zip(x, y))
        if close and isinstance(x, (str, bytes)) and not isinstance(y, (str, bytes)):
            return False
        if nan(x) and nan(y):
            return True
        if close:
            try:
                return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-12)
            except Exception:  # noqa: BLE001
                return x == y
        return bool(x == y)

    if hasattr(e, "columns") and hasattr(e, "index"):
        if not (hasattr(a, "columns") and hasattr(a, "index")):
            return False
    try:
        return same(a, e, cmp == "isclose")
    except Exception:  # noqa: BLE001
        return False


def grade(spec, src):
    """The page's key for a program: None (all pass), 'error' (does not load) or 'test-N' (first failing test)."""
    g = {"__name__": "__main__"}
    try:
        with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            exec((spec.get("prelude") or "") + "\n" + src, g)
    except BaseException:  # noqa: BLE001
        return "error"
    for i, t in enumerate(spec["tests"]):
        try:
            with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                if t.get("setup"):
                    exec(t["setup"], g)
                a = eval(t["call"], g)
                ok = _judge(a, eval(t["expect"], g), t.get("compare") or "equal")
        except BaseException:  # noqa: BLE001
            ok = False
        if not ok:
            return f"test-{i + 1}"
    return None


M = []  # (file, sel, name, expected key or None, source or [(old, new), ...] applied to the solution, finding tag, phrase)
# A finding-tagged record carries the phrase of the byKey line that names its mistake. Its check passes when the mistake first
# fails the test the line sits under, or once that line no longer names the mistake (moved or reworded by a fix).


def mut(f, sel, name, expect, edit, tag="", phrase=None):
    M.append((f, sel, name, expect, edit, tag, phrase))


def source(f, sel, edit):
    sol = W(f, sel)["solution"]
    if isinstance(edit, str):
        return edit
    for old, new in edit:
        assert old in sol, (f, sel, old)
        sol = sol.replace(old, new)
    return sol


S, ST = "SOLUTION", "STARTER"
# --- level 1 ---
mut("l1-not-lists", 8, "no times 100", "test-1", [(" * 100", "")])
mut("l1-not-lists", 8, "divide by the last price", "test-1", [("prices[0]", "prices[-1]")])
mut("l1-not-lists", 8, "starter (Ellipsis is a runtime failure, not key error)", "test-1", ST)
mut("l1-not-lists", 9, "divide by today's price", "test-1", [("prices[1:] / prices[:-1] - 1", "np.diff(prices) / prices[1:]")])
mut("l1-not-lists", 9, "slices of different lengths (shape error at run time)", "test-1", [("prices[1:] / prices[:-1] - 1", "prices[1:] / prices - 1")])
mut("l1-not-lists", 9, "alternative: np.diff form", None, [("prices[1:] / prices[:-1] - 1", "np.diff(prices) / prices[:-1]")])
mut("l2-shapes-and-axes", 8, "axis=0", "test-1", [("axis=1", "axis=0")])
mut("l2-shapes-and-axes", 8, "no running total", "test-1", [("np.cumsum(daily)", "daily")])
mut("l2-shapes-and-axes", 8, "alternative: cumsum first", None, [("running = np.cumsum(daily)", "running = pnl.cumsum(axis=0).sum(axis=1)")])
mut("l2-shapes-and-axes", 9, "ddof missing", "test-1", [(", ddof=1", "")])
mut("l2-shapes-and-axes", 9, "times 252", "test-1", [("np.sqrt(252)", "252")])
mut("l2-shapes-and-axes", 9, "axis=1", "test-1", [("axis=0", "axis=1")])
mut("l3-masks", 8, "<= keeps flat days", "test-1", [("returns < 0", "returns <= 0")])
mut("l3-masks", 9, "divide by every trade", "test-1", [("rate = wins / (wins + losses)", "rate = wins / len(pnl)")])
mut("l3-masks", 9, "no guard for zero trades", "test-5", [("    if wins + losses > 0:\n        rate = wins / (wins + losses)", "    rate = wins / (wins + losses)")])
mut("l4-broadcasting", 8, "ddof missing", "test-1", [(", ddof=1", "")])
mut("l4-broadcasting", 8, "one sd for the whole array", "test-1", [("R.std(axis=0, ddof=1)", "R.std(ddof=1)")])
mut("l4-broadcasting", 8, "axis=1 means (shape error at run time)", "test-1", [("R.mean(axis=0)", "R.mean(axis=1)")])
mut("l4-broadcasting", 9, "sum instead of compounding", "test-1", [("np.cumprod(1 + returns)", "(1 + np.cumsum(returns))")])
mut("l4-broadcasting", 9, "unseeded generator", "test-1", [("np.random.default_rng(seed)", "np.random.default_rng()")])
mut("l4-broadcasting", 9, "start price prepended", "test-1", [("start * np.cumprod(1 + returns)", "start * np.concatenate([[1.0], np.cumprod(1 + returns)])")])
mut("homework-1", "h-annual-vol", "ddof missing", "test-1", [(", ddof=1", "")])
mut("homework-1", "h-annual-vol", "times 252", "test-1", [("np.sqrt(252)", "252")])
mut("homework-1", "h-annual-vol", "log returns (a different convention)", "test-1", [("prices[1:] / prices[:-1] - 1", "np.log(prices[1:] / prices[:-1])")])
mut("homework-1", "h-max-drawdown", "overall maximum", "test-1", [("1 - prices / peak", "1 - prices / prices.max()")])
mut("homework-1", "h-max-drawdown", "from the first price", "test-1", [("1 - prices / peak", "1 - prices / prices[0]")])
mut("homework-1", "h-max-drawdown", "starter (worst undefined is a runtime NameError, not key error)", "test-1", ST)
mut("homework-1", "h-final-prices", "axis=0", "test-1", [("axis=1", "axis=0")])
mut("homework-1", "h-final-prices", "shape (n_days, n_paths)", "test-1", [("(n_paths, n_days))", "(n_days, n_paths)).T")])
# --- level 2 ---
mut("l5-columns-with-labels", 8, "end date dropped", "test-1", [('df.loc[start:end, "close"]', 'df.loc[start:end, "close"].iloc[:-1]')])
mut("l5-columns-with-labels", 8, "alternative: plain label slice", None, [('df.loc[start:end, "close"]', 'df[start:end]["close"]')])
mut("l5-columns-with-labels", 9, "columns swapped", "test-1", [('df["close"] > df["open"]', 'df["open"] > df["close"]')])
mut("l5-columns-with-labels", 9, ">= counts a flat day", "test-2", [('df["close"] > df["open"]', 'df["close"] >= df["open"]')])
mut("l5-columns-with-labels", 10, "add instead of multiply", "test-1", [('book["price"] * book["qty"]', 'book["price"] + book["qty"]')])
mut("l5-columns-with-labels", 10, "absolute quantity", "test-3", [('book["price"] * book["qty"]', 'book["price"] * book["qty"].abs()')])
mut("l6-loading-prices", 8, "no sort", "test-1", [("    df = df.sort_index()\n", "")])
mut("l6-loading-prices", 8, "reverse instead of sort", "test-2", [("df.sort_index()", "df.iloc[::-1]")])
mut("l6-loading-prices", 8, "close by position", "test-3", [('df["close"].tolist()', "df.iloc[:, 0].tolist()")])
mut("l6-loading-prices", 8, "no StringIO (runtime error, not key error)", "test-1", [("io.StringIO(text)", "text")])
mut("l6-loading-prices", 8, "alternative: text dates, sort_values", None, [('pd.read_csv(io.StringIO(text), index_col="date", parse_dates=True)', "pd.read_csv(io.StringIO(text))"), ("df.sort_index()", 'df.sort_values("date")')])
mut("l6-loading-prices", 9, "no float_format", "test-1", [('float_format="%.2f"', "")])
mut("l6-loading-prices", 9, "all columns kept", "test-1", [('df[["close"]]', "df")])
mut("l6-loading-prices", 9, "alternative: single brackets, a Series (F4)", None, [('df[["close"]]', 'df["close"]')])
mut("l6-loading-prices", 10, "largest P&L", "test-1", [("nsmallest", "nlargest")])
mut("l6-loading-prices", 10, "fixed 5", "test-2", [("nsmallest(n)", "nsmallest(5)")])
mut("l6-loading-prices", 10, "pnl by position", "test-5", [(')["pnl"]', ").iloc[:, 0]")])
mut("l6-loading-prices", 10, "parse_dates gives timestamps", "test-1", [('index_col="date")', 'index_col="date", parse_dates=True)')])
mut("l7-gaps", 9, "whole row checked", "test-1", [('df["close"].isna()', "df.isna().any(axis=1)")])
mut("l7-gaps", 9, "== np.nan finds nothing", "test-1", [("import pandas as pd", "import pandas as pd\nimport numpy as np"), ('df["close"].isna()', 'df["close"] == np.nan')])
mut("l7-gaps", 10, "swapped", "test-1", [("dropped = r.dropna().mean()\n    zeros = r.fillna(0).mean()", "zeros = r.dropna().mean()\n    dropped = r.fillna(0).mean()")])
mut("l7-gaps", 10, "alternative: plain mean", None, [("r.dropna().mean()", "r.mean()")])
mut("l7-gaps", 11, "fill every column", "test-2", [('out["close"] = out["close"].ffill()', "out = out.ffill()")])
mut("l7-gaps", 11, "no drop of leading gaps", "test-3", [('    out = out.dropna(subset=["close"])\n', "")])
mut("l7-gaps", 11, "copy volume into the gaps (the mistake the test-6 line names)", "test-6", [("    # volumes stay as they are\n", '    out["volume"] = out["volume"].ffill()\n')], "F7", 'you copied volume into the gaps')
mut("l7-gaps", 11, "volume gaps as 0 then summed", "test-2", [("    # volumes stay as they are\n", '    out["volume"] = out["volume"].fillna(0)\n')])
mut("l7-gaps", 11, "work on df itself", "test-7", [("out = df.copy()", "out = df"), ('out = out.dropna(subset=["close"])', 'out = out.dropna(subset=["close"]).copy()')])
mut("l7-gaps", 11, "bfill (look-ahead)", "test-1", [("ffill", "bfill")])
mut("l8-new-columns", 8, "starter: chained write", "test-1", ST)
mut("l8-new-columns", 8, "<= flags a flat day", "test-2", [("< 0", "<= 0")])
mut("l8-new-columns", 8, "no copy", "test-5", [("    df = df.copy()\n", "")])
mut("l8-new-columns", 8, "the other chained form, column first (lost under copy-on-write, kept in pandas 2.2.3)", "test-1", [('df.loc[df["ret"] < 0, "flag"] = -1', 'df["flag"][df["ret"] < 0] = -1')], "F9")
mut("l8-new-columns", 8, "alternative: np.where", None, [("import pandas as pd", "import pandas as pd\nimport numpy as np"), ('    df["flag"] = 0\n    df.loc[df["ret"] < 0, "flag"] = -1', '    df["flag"] = np.where(df["ret"] < 0, -1, 0)')])
mut("l8-new-columns", 9, "divide by the bid", "test-1", [("/ mid * 10000", '/ quotes["bid"] * 10000')])
mut("l8-new-columns", 9, "divide by the ask", "test-1", [("/ mid * 10000", '/ quotes["ask"] * 10000')])
mut("l8-new-columns", 10, "first return filled with 0", "test-2", [('df["close"].pct_change()', 'df["close"].pct_change().fillna(0)')])
mut("l8-new-columns", 10, "writes into the caller's frame", "test-5", [('    out = df.assign(ret=df["close"].pct_change())', '    df["ret"] = df["close"].pct_change()\n    out = df')])
mut("l8-new-columns", 10, "alternative: copy then assign", None, [('    out = df.assign(ret=df["close"].pct_change())', '    out = df.copy()\n    out["ret"] = out["close"] / out["close"].shift(1) - 1')])
mut("review-2", "r-weights", "divide by total quantity", "test-1", [("value / value.sum()", 'value / book["qty"].sum()')])
mut("homework-2", "h-worst-returns", "gap dropped before returns", "test-1", [('df["close"].ffill()', 'df["close"].dropna()')])
mut("homework-2", "h-worst-returns", "gap filled with 0", "test-1", [('df["close"].ffill()', 'df["close"].fillna(0)')])
mut("homework-2", "h-worst-returns", "leading gap back-filled", "test-5", [('df["close"].ffill()', 'df["close"].ffill().bfill()')])
mut("homework-2", "h-worst-returns", "no sort", "test-1", [(".sort_index()", "")])
mut("homework-2", "h-worst-returns", "no explicit fill: pct_change pads by itself in pandas 2.2.3 (deprecated)", None, [('df["close"].ffill()', 'df["close"]')], "note")
mut("homework-2", "h-risk-summary", "gaps counted after the fill", "test-2", [('int(df["close"].isna().sum())', "int(close.isna().sum())")])
mut("homework-2", "h-risk-summary", "gap became a price of 0 (the mistake the test-4 line names)", "test-4", [('df["close"].ffill()', 'df["close"].fillna(0)')], "F10", 'A −1.0 means a gap became')
mut("homework-2", "h-risk-summary", "worst as a percentage", "test-4", [("round(float(ret.min()), 4)", "round(float(ret.min()) * 100, 4)")])
mut("homework-2", "h-risk-summary", "population sd", "test-5", [("ret.std()", "ret.std(ddof=0)")])
mut("homework-2", "h-risk-summary", "times 252", "test-5", [("math.sqrt(252)", "252")])
mut("homework-2", "h-exposures", "absolute values too early", "test-1", [('value = book["price"] * book["qty"]', 'value = (book["price"] * book["qty"]).abs()')])
mut("homework-2", "h-exposures", "short as a positive size", "test-1", [('short = value[book["qty"] < 0].sum()', 'short = -value[book["qty"] < 0].sum()')])
FILLS = W("homework-2", "h-fills-report")["solution"]
mut("homework-2", "h-fills-report", "iloc[1:7] (the mistake the test-2 line names)", "test-2", [('fills.loc[a:b, "value"]', 'fills["value"].iloc[1:7]')], "F11", 'count positions instead')
mut("homework-2", "h-fills-report", "sorted index (the mistake the test-3 line names)", "test-3", [('fills["value"] = fills["qty"] * fills["price"]', 'fills["value"] = fills["qty"] * fills["price"]\n    fills = fills.sort_index()')], "F11", 'Do not sort it')
mut("homework-2", "h-fills-report", "chained write to a copy (the mistake the test-4 line names)", "test-4", [('fills.loc[fills["side"] == "sell", "qty"] *= -1', 'fills[fills["side"] == "sell"]["qty"] *= -1')], "F11", 'changes a copy and leaves the sells positive')
mut("homework-2", "h-fills-report", "price filled with 0 (the mistake the test-5 line names)", "test-5", [('"price": price}', '"price": [0 if p is None else p for p in price]}')], "F11", 'A price filled with 0')
mut("homework-2", "h-fills-report", "last fill, confirmed or not", "test-6", [("confirmed.index[-1]", "fills.index[-1]")])
mut("homework-2", "h-fills-report", "net with Python sum", "test-7", [("float(confirmed.sum())", 'float(sum(fills["value"]))')])
mut("homework-2", "h-fills-report", "slice between min and max id", "test-8", [("fills.loc[a:b,", "fills.loc[min(a, b):max(a, b),")])
mut("homework-2", "h-fills-report", "quantities signed in the caller's list", "test-10", [('    fills = pd.DataFrame', '    for i, s in enumerate(side):\n        if s == "sell":\n            qty[i] = -qty[i]\n    fills = pd.DataFrame'), ('    fills.loc[fills["side"] == "sell", "qty"] *= -1          # one .loc call writes into fills itself\n', "")])
# --- level 3 ---
mut("l9-returns-with-shift", 8, "no sort", "test-1", [(".sort_index()", "")])
mut("l9-returns-with-shift", 8, "text dates sorted", "test-3", [('    df["date"] = pd.to_datetime(df["date"])\n', "")])
mut("l9-returns-with-shift", 9, "ratio upside down", "test-1", [("close / close.shift(1)", "close.shift(1) / close")])
mut("l9-returns-with-shift", 9, "shift(-1): look-ahead", "test-3", [("close / close.shift(1)", "close.shift(-1) / close")])
mut("l9-returns-with-shift", 9, "first day dropped", "test-4", [("lr.round(6)", "lr.round(6).dropna()")])
mut("l9-returns-with-shift", 9, "first day filled with 0 (the first mistake the test-4 line names)", "test-4", [("lr.round(6)", "lr.round(6).fillna(0)")], "F12", 'Do not fill it')
mut("l9-returns-with-shift", 9, "simple returns", "test-1", [("np.log(close / close.shift(1))", "close / close.shift(1) - 1")])
mut("l9-returns-with-shift", 9, "no numpy import (runtime NameError, not key error)", "test-1", [("import numpy as np\n", "")])
mut("l9-returns-with-shift", 10, "same-day signal: look-ahead", "test-1", [('df["signal"].shift(1)', 'df["signal"]')])
mut("l9-returns-with-shift", 10, "shift(-1)", "test-1", [("shift(1)", "shift(-1)")])
mut("l10-rolling", 7, "min_periods=1", "test-1", [("rolling(n)", "rolling(n, min_periods=1)")])
mut("l10-rolling", 7, "centred window", "test-3", [("rolling(n)", "rolling(n, center=True)")])
mut("l10-rolling", 7, "rows dropped (the mistake the test-5 line names)", "test-5", [("ma.round(4)", "ma.round(4).dropna()")], "F15", 'rather than dropping rows')
mut("l10-rolling", 8, "no annualising", "test-1", [(" * np.sqrt(252)", "")])
mut("l10-rolling", 8, "times 252", "test-1", [("np.sqrt(252)", "252")])
mut("l10-rolling", 8, "window on prices", "test-1", [("r.rolling(n).std()", "close.rolling(n).std()")])
mut("l10-rolling", 8, "NaN rows dropped", "test-2", [("vol.round(4)", "vol.round(4).dropna()")])
mut("l10-rolling", 8, "population sd", "test-1", [(".std()", ".std(ddof=0)")])
mut("l10-rolling", 9, "same-day position: look-ahead", "test-1", [("pos.shift(1) * close.pct_change()", "pos * close.pct_change()")])
mut("l10-rolling", 9, "centred average: look-ahead", "test-1", [("rolling(n)", "rolling(n, center=True)")])
mut("l10-rolling", 9, "position shifted, then first day filled", "test-1", [("strat.round(6)", "strat.round(6).fillna(0)")], "note")
mut("l11-daily-to-monthly", 7, "mean", "test-1", [(".last()", ".mean()")])
mut("l11-daily-to-monthly", 7, "first", "test-1", [(".last()", ".first()")])
mut("l11-daily-to-monthly", 7, "month-start labels", "test-2", [('"ME"', '"MS"')])
mut("l11-daily-to-monthly", 7, "empty month dropped", "test-6", [("me.round(2)", "me.round(2).dropna()")])
mut("l11-daily-to-monthly", 8, "close by mean", "test-1", [('"close": "last"', '"close": "mean"')])
mut("l11-daily-to-monthly", 8, "keys in another order (the mistake the test-2 line names)", "test-2", [('"open": "first", "high": "max", "low": "min",\n             "close": "last", "volume": "sum"', '"volume": "sum", "open": "first", "high": "max", "low": "min",\n             "close": "last"')], "F17", 'Keep the keys of `rules` in that order')
mut("l11-daily-to-monthly", 9, "mean", "test-1", [(".last()", ".mean()")])
mut("l11-daily-to-monthly", 9, "daily returns summed by month (the mistake the test-3 line names)", "test-3", [('    me = close.resample("ME").last()\n    ret = me.pct_change()', '    me = close.sort_index().pct_change()\n    ret = me.resample("ME").sum()')], "F18", 'Daily returns resampled with `sum` or `mean`')
mut("l11-daily-to-monthly", 9, "daily returns averaged by month (the mistake the test-3 line names)", "test-3", [('    me = close.resample("ME").last()\n    ret = me.pct_change()', '    me = close.sort_index().pct_change()\n    ret = me.resample("ME").mean()')], "F18", 'Daily returns resampled with `sum` or `mean`')
mut("l12-split-apply-combine", 8, "returns cross tickers", "test-1", [('df.groupby("ticker")["close"].pct_change()', 'df["close"].pct_change()')])
mut("l12-split-apply-combine", 8, "no sort", "test-2", [('    df = df.sort_values("date")\n', "")])
mut("l12-split-apply-combine", 9, "population sd", "test-1", [('vol="std"', 'vol=lambda x: x.std(ddof=0)')])
mut("l12-split-apply-combine", 9, "size, not count", "test-3", [('days="count"', 'days="size"')])
mut("l12-split-apply-combine", 10, "no reindex", "test-2", [("means.reindex(DAYS)", "means")])
mut("l12-split-apply-combine", 10, "no sort", "test-4", [("close.sort_index().pct_change()", "close.pct_change()")])
mut("l13-joining-on-dates", 8, "date only", "test-1", [('on=["date", "ticker"]', 'on="date"')])
mut("l13-joining-on-dates", 8, "inner join", "test-2", [(', how="left"', "")])
mut("l13-joining-on-dates", 9, "no dropna keeps 1 April", "test-1", [(".dropna()", "")])
mut("l13-joining-on-dates", 9, "alternative: set_index and unstack", None, [('long.pivot(index="date", columns="ticker", values="close")', 'long.set_index(["date", "ticker"])["close"].unstack()')])
mut("l13-joining-on-dates", 10, "correlation of closes", "test-1", [("    rets = wide.pct_change()", "    rets = wide")])
mut("l13-joining-on-dates", 10, "alternative: log returns are not accepted", "test-1", [("import pandas as pd", "import pandas as pd\nimport numpy as np"), ("wide.pct_change()", "np.log(wide / wide.shift(1))")], "note")
mut("homework-3", "h-monthly-report", "mean", "test-1", [(".last()", ".mean()")])
mut("homework-3", "h-monthly-report", "no sort before daily returns", "test-3", [("    close = close.sort_index()\n", "")])
mut("homework-3", "h-book-pnl", "same-day holdings: look-ahead", "test-1", [("held.shift(1) * px.diff()", "held * px.diff()")])
mut("homework-3", "h-book-pnl", "no cumsum", "test-1", [(".fillna(0).cumsum()", ".fillna(0)")])
mut("homework-3", "h-best-month", "monthly means", "test-3", [(".last()", ".mean()")])
mut("homework-3", "h-trend-shares", "no sort and nothing grouped: LMN's first row follows KTX's last", "test-2", [('s = df.sort_values("date")', "s = df"), ("f = g.transform(lambda c: c.rolling(fast).mean())", 'f = s["close"].rolling(fast).mean()'), ("w = g.transform(lambda c: c.rolling(slow).mean())", 'w = s["close"].rolling(slow).mean()'), ('held = pos.groupby(s["ticker"]).shift(1)', "held = pos.shift(1)"), ("ret = g.pct_change()", 'ret = s["close"].pct_change()')])
mut("homework-3", "h-trend-shares", "no sort", "test-3", [('s = df.sort_values("date")', "s = df")])
mut("homework-3", "h-trend-shares", "nothing grouped (the mistake the test-4 line names)", "test-4", [("f = g.transform(lambda c: c.rolling(fast).mean())", 'f = s["close"].rolling(fast).mean()'), ("w = g.transform(lambda c: c.rolling(slow).mean())", 'w = s["close"].rolling(slow).mean()'), ('held = pos.groupby(s["ticker"]).shift(1)', "held = pos.shift(1)")], "F20", 'Without grouping by `ticker`')
mut("homework-3", "h-trend-shares", "same-day position: look-ahead", "test-1", [('held = pos.groupby(s["ticker"]).shift(1) ', "held = pos ")])
mut("homework-3", "h-trend-shares", ">= holds on equal averages (the mistake the test-6 line names)", "test-6", [("(f > w)", "(f >= w)")], "F20", 'Equal is not above')
mut("homework-3", "h-trend-shares", "fast and slow swapped", "test-1", [("rolling(fast)", "rolling(SLOW)"), ("rolling(slow)", "rolling(fast)"), ("rolling(SLOW)", "rolling(slow)")], "note")
mut("homework-3", "h-trend-shares", "sorts the caller's frame in place", "test-11", [('s = df.sort_values("date")', 'df.sort_values("date", inplace=True)\n    s = df')])

# every code widget: the solution passes, the starter fails
CODE = []
for p in sorted(ROOT.glob("*.json")):
    if p.stem == "course":
        continue
    d = doc(p.stem)
    for i, s in enumerate(d.get("screens", [])):
        if (s.get("widget") or {}).get("kind") == "code":
            CODE.append((p.stem, i))
    for k in ("quiz", "items"):
        for it in d.get(k, []):
            if (it.get("widget") or {}).get("kind") == "code":
                CODE.append((p.stem, it["id"]))

if "--mutants" in sys.argv:
    js = [{"file": f, "sel": sel, "name": name, "expect": exp, "tag": tag, "src": W(f, sel)["starter"] if edit == ST else source(f, sel, edit)} for f, sel, name, exp, edit, tag, _ in M]
    js += [{"file": f, "sel": sel, "name": "solution", "expect": None, "tag": "", "src": W(f, sel)["solution"]} for f, sel in CODE]
    print(json.dumps(js))
    sys.exit(0)

for f, sel in CODE:
    w = W(f, sel)
    chk(f"{f} {sel} solution passes", grade(w, w["solution"]) is None, str(grade(w, w["solution"])))
    chk(f"{f} {sel} starter fails", grade(w, w["starter"]) is not None)
    # the watch-list rule: key 'error' is reached only when the code does not load; a starter that loads never shows the error line
    chk(f"{f} {sel} starter key is a test, not error", grade(w, w["starter"]) != "error", "starter does not load")
for f, sel, name, exp, edit, tag, phrase in M:
    w = W(f, sel)
    got = grade(w, w["starter"] if edit == ST else source(f, sel, edit))
    label = f"{tag + ' ' if tag.startswith('F') else ''}{f} {sel} [{name}]"
    if tag == "F9":  # a chained write must not grade correct
        chk(label, got is not None, "passes every hidden test")
    elif phrase:
        line = (item(f, sel).get("feedback", {}).get("byKey") or {}).get(exp, "")
        chk(label, got == exp or phrase not in line, f"first fails {got}; the line that names this mistake sits under {exp}")
    else:
        chk(label, got == exp, f"first failing key {got}, the audit expects {exp}")

# F9: a hidden test that rejects the column-first chained form (the proposed fix): copy-on-write, as pandas 3 behaves
w8 = W("l8-new-columns", 8)
t_new = {"setup": w8["tests"][0]["setup"], "call": '(pd.set_option("mode.copy_on_write", True), loss_flags(df), pd.set_option("mode.copy_on_write", False))[1]', "expect": "[0, -1, 0, 0, -1]", "compare": "equal"}
spec8 = {"tests": [t_new]}
chk("F9 proposed copy-on-write test: solution passes", grade(spec8, w8["solution"]) is None)
chk("F9 proposed copy-on-write test: column-first chained form fails", grade(spec8, w8["solution"].replace('df.loc[df["ret"] < 0, "flag"] = -1', 'df["flag"][df["ret"] < 0] = -1')) == "test-1")
chk("F9 proposed copy-on-write test leaves the option off", pd.get_option("mode.copy_on_write") is False)
# F13: ln(1 + r) < r on a fall too, so "on a rise" is not the condition
t = item("l9-returns-with-shift", "q-log-return")["explain"]["text"]
chk("F13 l9 q-log-return explain does not limit the inequality to a rise", not ("always a little below the simple return on a rise" in t and math.log(0.9) < -0.1), "ln(0.9) = -0.10536 is below -0.1: the log return is below the simple return on a fall as well")
# F16: volatility items that say only "daily returns" reject log returns, the textbook estimator (Hull, section 15.4)
for f, sel, edit in (("l10-rolling", 8, [("import numpy as np", "import numpy as np"), ("close.pct_change()", "np.log(close / close.shift(1))")]),
                     ("homework-2", "h-risk-summary", [("close.pct_change().dropna()", "(close / close.shift(1)).apply(math.log).dropna()")])):
    got = grade(W(f, sel), source(f, sel, edit))
    prose = item(f, sel)["prose"]
    chk(f"F16 {f} {sel} states the return convention its key needs", not (got is not None and "simple" not in prose), f"log returns first fail {got}; the prose says only 'daily returns'")

# F21: byKey.error is shown only when the code does not load (player.js reads byKey[key]; code.js gives key 'error' on a load failure only).
# A line that advises on a run-time mistake (a leftover `...`, a shape clash, a missing import used inside a call) is never shown for it.
bad = [(f, sel) for f, sel in CODE if "error" in (item(f, sel).get("feedback", {}).get("byKey") or {}) and "did not load" not in item(f, sel)["feedback"]["byKey"]["error"]]
chk("F21 byKey.error lines describe a failure to load", not bad, f"{len(bad)} error lines give run-time advice; such programs load, fail a test and show the test-N or generic line")

# ============================== Part C: Monte Carlo, the square-root-of-time rule ==============================
rng = np.random.default_rng(20261201)
N, T, sd = 20000, 252, 0.01
iid = rng.normal(0, sd, (N, T))
ratio_iid = iid.sum(axis=1).std(ddof=1) / (sd * math.sqrt(T))
chk("MC independent returns: annual sd is daily sd times sqrt(252)", abs(ratio_iid - 1) < 0.02, f"ratio {ratio_iid:.4f}")
phi = 0.3
eps = rng.normal(0, sd * math.sqrt(1 - phi ** 2), (N, T)); ar = np.empty_like(eps); ar[:, 0] = rng.normal(0, sd, N)
for t in range(1, T):
    ar[:, t] = phi * ar[:, t - 1] + eps[:, t]
ratio_ar = ar.sum(axis=1).std(ddof=1) / (ar.std(ddof=1) * math.sqrt(T))
chk("MC autocorrelated returns (phi 0.3): the rule understates the annual sd by about sqrt(1.3/0.7)", abs(ratio_ar - math.sqrt((1 + phi) / (1 - phi))) < 0.05, f"ratio {ratio_ar:.4f}")
chk("MC the two cases are separated", ratio_ar - ratio_iid > 0.25)
x = rng.normal(0, 0.02, 100000)
chk("log return below simple return for every non-zero move", bool(np.all(np.log1p(x[x != 0]) < x[x != 0])))
lag = pd.Series(np.cumsum(rng.normal(0, 1, 5000)))
chk("a trailing mean lags: it correlates more with the price 1 row back than 1 row ahead", lag.rolling(3).mean().corr(lag.shift(1)) > lag.rolling(3).mean().corr(lag.shift(-1)))

print(f"{PASSES} checks passed, {len(FAILS)} failed")
for x in FAILS:
    print("FAIL", x)
sys.exit(1 if FAILS else 0)
