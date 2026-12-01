#!/usr/bin/env python3
"""Concept audit, round 2 (blind): numpy-pandas levels 1 to 3.

Recomputes every graded key, slip value and printed figure, executes every code-behaviour claim
under pandas 2.2.3 / NumPy 2.0.2 (the versions Pyodide 0.27.7 ships), and runs the auditor's own
wrong programs and correct alternatives against each code widget's hidden tests with a copy of
the page judge (app/js/engine/widgets/code.js, __zq_judge: equal and isclose).

Exit 0 means every check passed. A check that fails because the content is wrong stays failing
and is a finding in docs/reviews/audit-numpy-pandas-1-3-r2.md.

Run: <venv>/bin/python docs/reports/numpy-pandas-L1-3-concepts-r2.py [-v]
"""
import io, json, math, os, sys, warnings
import numpy as np
import pandas as pd

warnings.simplefilter("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "app", "content", "courses", "numpy-pandas")
VERBOSE = "-v" in sys.argv
FAILS, N = [], [0]
PROGRAMS = []   # every program run by code_widget: {label, file, id, source, expect}; dumped with ZQ_DUMP_PROGRAMS=<path> for a Pyodide rerun


def check(label, cond, detail=""):
    N[0] += 1
    if not cond:
        FAILS.append(f"{label} {detail}")
        print(f"FAIL {label} {detail}")
    elif VERBOSE:
        print(f"ok   {label}")


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def load(name):
    return json.load(open(os.path.join(ROOT, name + ".json")))


FILES = {}


def F(name):
    if name not in FILES:
        FILES[name] = load(name)
    return FILES[name]


def screen(name, i):
    return F(name)["screens"][i]


def item(name, iid):
    d = F(name)
    for key in ("quiz", "items"):
        for it in d.get(key, []):
            if it.get("id") == iid:
                return it
    raise KeyError(iid)


def W(node):
    return node["widget"]


def wrongv(node, wid):
    for w in W(node)["wrong"]:
        if w["id"] == wid:
            return w["value"]
    raise KeyError(wid)


COVER = set()


def key_is(label, node, value, tol=None):
    w = W(node)
    COVER.add((id(w), "answer"))
    t = w["tol"].get("abs", 0) if tol is None else tol
    check(f"key {label}", abs(w["answer"] - value) <= max(t, 1e-12), f"key {w['answer']} recomputed {value}")


def slip_is(label, node, wid, value):
    w = [x for x in W(node)["wrong"] if x["id"] == wid][0]
    COVER.add((id(W(node)), wid))
    t = w["tol"].get("abs", 0)
    check(f"slip {label}.{wid}", abs(w["value"] - value) <= max(t, 1e-12), f"slip {w['value']} recomputed {value}")
    a = W(node)
    check(f"slip {label}.{wid} outside key band", abs(w["value"] - a["answer"]) > a["tol"].get("abs", 0) + t - 1e-15)


def correct_option(node):
    return [o for o in W(node)["options"] if o.get("correct")][0]


def opt_text(node, oid):
    return [o for o in W(node)["options"] if o["id"] == oid][0]["text"].strip("`")


def printed(x):
    buf = io.StringIO()
    print(x, file=buf)
    return buf.getvalue().strip()


def one_line(x):
    return " ".join(printed(x).split())


def raises(fn, exc):
    try:
        fn()
    except exc:
        return True
    except Exception as e:  # noqa
        return False
    return False


# ------------------------------------------------------------------ page judge (copy of __zq_judge)
def judge(a, e, cmp):
    def flat(v):
        if hasattr(v, "to_numpy") and getattr(v, "ndim", 0) == 2:
            return v.to_numpy().tolist()
        return v.tolist() if hasattr(v, "tolist") and not isinstance(v, (int, float, complex, str)) else v

    def nan(v):
        try:
            return bool(v != v)
        except Exception:
            return False

    def same(x, y):
        x, y = flat(x), flat(y)
        if isinstance(x, dict) or isinstance(y, dict):
            return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(same(x[k], y[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(same(p, q) for p, q in zip(x, y))
        if nan(x) and nan(y):
            return True
        return bool(x == y)

    def cl(x, y):
        x, y = flat(x), flat(y)
        if isinstance(x, dict) or isinstance(y, dict):
            return isinstance(x, dict) and isinstance(y, dict) and set(x) == set(y) and all(cl(x[k], y[k]) for k in x)
        if isinstance(x, (list, tuple)) or isinstance(y, (list, tuple)):
            return isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y) and all(cl(p, q) for p, q in zip(x, y))
        if isinstance(x, (str, bytes)) and not isinstance(y, (str, bytes)):
            return False
        if nan(x) and nan(y):
            return True
        try:
            return math.isclose(float(x), float(y), rel_tol=1e-9, abs_tol=1e-12)
        except Exception:
            return x == y

    try:
        return cl(a, e) if cmp == "isclose" else same(a, e)
    except Exception:
        return False


def first_fail(widget, source):
    """1-based index of the first hidden test the program fails; 0 if it passes all; -1 if it does not load."""
    ns = {"__name__": "__main__"}
    try:
        exec((widget.get("prelude") or "") + "\n" + source, ns)
    except Exception:
        return -1
    for i, t in enumerate(widget["tests"], 1):
        try:
            if t.get("setup"):
                exec(t["setup"], ns)
            a = eval(t["call"], ns)
            e = eval(str(t["expect"]), dict(ns))
            if not judge(a, e, t.get("compare", "equal")):
                return i
        except Exception:
            return i
    return 0


def code_widget(label, node, wrong=(), alts=(), probes=()):
    """wrong: (name, old, new, N) the edit of the solution must first fail test N and byKey test-N must exist
    (N negative: first fails test |N|, answered by the generic line only).
    alts: (name, old, new) must pass every test. probes: (name, old, new) wrong programs that must NOT pass all."""
    w = W(node)
    sol = w["solution"]
    by = node.get("feedback", {}).get("byKey", {})
    rec = lambda kind, name, src, exp: PROGRAMS.append({"label": f"{label} {kind}[{name}]", "widget": w, "source": src, "expect": exp})
    check(f"{label} solution passes", first_fail(w, sol) == 0, str(first_fail(w, sol)))
    check(f"{label} starter fails", first_fail(w, w["starter"]) != 0)
    for m in w.get("mutants", []):
        ff = first_fail(w, m["source"])
        check(f"{label} mutant first fails test {m['test']}", ff == m["test"], f"got {ff}")
        check(f"{label} mutant test-{m['test']} has a byKey line", f"test-{m['test']}" in by)

    def edit(old, new):
        if old is None:
            return new
        assert old in sol, (label, old)
        return sol.replace(old, new)

    for name, old, new, n in wrong:
        nokey = n < 0   # a negative N: the mistake first fails test |N| and only the generic line answers it
        n = abs(n)
        ff = first_fail(w, edit(old, new))
        rec("wrong", name, edit(old, new), n)
        check(f"{label} wrong[{name}] first fails test {n}", ff == n, f"got {ff}")
        if not nokey:
            check(f"{label} wrong[{name}] byKey test-{n} exists", f"test-{n}" in by)
    for name, old, new in alts:
        ff = first_fail(w, edit(old, new))
        rec("alternative", name, edit(old, new), 0)
        check(f"{label} alternative[{name}] passes all", ff == 0, f"first fails {ff}")
    for name, old, new in probes:
        ff = first_fail(w, edit(old, new))
        rec("probe", name, edit(old, new), ff)
        check(f"{label} probe[{name}] is rejected", ff != 0, "a wrong program passes every hidden test")


# =================================================================== LEVEL 1
def level1():
    # ---- l1
    s = screen("l1-not-lists", 0)
    check("l1.s0 98*1.02", close(98 * 1.02, 99.96, 1e-9))
    s = screen("l1-not-lists", 1)
    shares, prices = np.array([10, 4, 25]), np.array([12.50, 40.00, 3.20])
    v = shares * prices
    key_is("l1.s1", s, v[1]); slip_is("l1.s1", s, "total", v.sum()); slip_is("l1.s1", s, "first", v[0]); slip_is("l1.s1", s, "third", v[2])
    check("l1.s2 unequal lengths raise ValueError", raises(lambda: np.array([1.0, 2.0, 3.0]) + np.array([10.0, 20.0]), ValueError))
    try:
        np.array([1.0, 2.0, 3.0]) + np.array([10.0, 20.0])
    except ValueError as e:
        check("l1.s2 message", "operands could not be broadcast together with shapes (3,) (2,)" in str(e))
    # hypothesis check for the summary line "Different lengths raise a ValueError"
    # fix pass: the check now reads the line (it tested only the NumPy fact, so it could never pass)
    idea1 = F("l1-not-lists")["summary"]["ideas"][1]
    check("l1.summary.ideas[1] 'Different lengths raise a ValueError' states the single-element exception",
          not raises(lambda: np.array([1.0, 2.0, 3.0]) + np.array([10.0]), ValueError)
          and raises(lambda: np.array([1.0, 2.0, 3.0]) + np.array([10.0, 20.0]), ValueError)
          and "single element" in idea1,
          "np.array([1,2,3]) + np.array([10]) broadcasts: the claim needs 'unless one has length 1'")
    check("l1.s3 list*2 length 6", len([100.00, 102.50, 98.00] * 2) == 6)
    check("l1.s3 list*1.02 TypeError", raises(lambda: [1.0] * 1.02, TypeError))
    q = np.array([100, 250, 40]); q[0] = 99.75
    check("l1.s4 int array stores 99", printed(q[0]) == "99")
    with warnings.catch_warnings(record=True) as rec:
        warnings.simplefilter("always")
        q2 = np.array([100, 250, 40]); q2[0] = 99.75
    check("l1.s4 no warning", len(rec) == 0)
    p = np.array([100.00, 102.00, 100.98, 103.00])
    r = p[1:] / p[:-1] - 1
    s = screen("l1-not-lists", 6)
    key_is("l1.s6", s, r[1]); slip_is("l1.s6", s, "no-minus", p[2] / p[1]); slip_is("l1.s6", s, "first", r[0])
    slip_is("l1.s6", s, "flipped", p[1] / p[2] - 1); slip_is("l1.s6", s, "percent", r[1] * 100)
    check("l1.s6 r[2] shown 0.0200", f"{r[2]:.4f}" == "0.0200")
    check("l1.s7 diff form equal", np.allclose(np.diff(p) / p[:-1], r))
    check("l1.s7 diff/prices ValueError", raises(lambda: np.diff(p) / p, ValueError))
    code_widget("l1.s8 rebase", screen("l1-not-lists", 8),
                wrong=[("no x100", "prices / prices[0] * 100", "prices / prices[0]", 1),
                       ("divide by last", "prices / prices[0] * 100", "prices / prices[-1] * 100", 1)],
                alts=[("x100 first", "prices / prices[0] * 100", "100 * prices / prices[0]")])
    code_widget("l1.s9 daily_returns", screen("l1-not-lists", 9),
                wrong=[("today base", "prices[1:] / prices[:-1] - 1", "np.diff(prices) / prices[1:]", 1),
                       ("no minus", "prices[1:] / prices[:-1] - 1", "prices[1:] / prices[:-1]", 1),
                       ("upside down", "prices[1:] / prices[:-1] - 1", "prices[:-1] / prices[1:] - 1", 1)],
                alts=[("diff", "prices[1:] / prices[:-1] - 1", "np.diff(prices) / prices[:-1]")])
    check("l1.q-times", one_line(np.array([1, 2, 3]) * np.array([4, 5, 6])) == opt_text(item("l1-not-lists", "q-times"), "elem"))
    check("l1.q-list-plus", printed([1, 2] + [3, 4]) == opt_text(item("l1-not-lists", "q-list-plus"), "join"))
    key_is("l1.q-how-many", item("l1-not-lists", "q-how-many"), len(np.diff(np.arange(250.0))))
    check("l1.q-divide", printed(np.array([10, 20, 30]) / 4) == opt_text(item("l1-not-lists", "q-divide"), "floats"))

    # ---- l2
    pnl = np.array([[120, -40, 15], [-60, 80, 25], [30, 10, -45], [90, -20, 5]])
    s = screen("l2-shapes-and-axes", 0)
    key_is("l2.s0", s, pnl[3, 1]); slip_is("l2.s0", s, "from-one", pnl[2, 0]); slip_is("l2.s0", s, "sign", -pnl[3, 1])
    check("l2.s1 shape", pnl.shape == (4, 3) and pnl.size == 12)
    check("l2.s2 sum axis0", printed(pnl.sum(axis=0)) == "[180  30   0]")
    check("l2.s3 sum axis1", printed(pnl.sum(axis=1)) == opt_text(screen("l2-shapes-and-axes", 3), "rows") and pnl.sum() == 210)
    check("l2.s4 reshape", np.arange(6).reshape(2, 3)[1, 0] == 3 and raises(lambda: np.arange(6).reshape(4, 2), ValueError))
    r = np.array([1.0, -0.5, 2.0, 0.5, -1.0])
    check("l2.s5 mean and SS", close(r.mean(), 0.4) and close(((r - r.mean()) ** 2).sum(), 5.7))
    check("l2.s5 np.std 1.068", f"{np.std(r):.3f}" == "1.068" and f"{np.std(r, ddof=1):.3f}" == "1.194" and f"{np.var(r):.3f}" == "1.140")
    check("l2.s5 pandas std ddof=1", close(pd.Series(r).std(), np.std(r, ddof=1)))
    rr = np.array([0.10, -0.10])
    check("l2.s6 cumprod print", printed(np.cumprod(1 + rr)) == opt_text(screen("l2-shapes-and-axes", 6), "right"), printed(np.cumprod(1 + rr)))
    check("l2.s6 cumsum print", printed(np.cumsum(rr)) == opt_text(screen("l2-shapes-and-axes", 6), "sum"), printed(np.cumsum(rr)))
    check("l2.s7 AxisError", raises(lambda: np.zeros((252, 5)).mean(axis=2), np.exceptions.AxisError))
    check("l2.s8 axis0 symptom 180,210,210", np.cumsum(pnl.sum(axis=0)).tolist() == [180, 210, 210])
    code_widget("l2.s8 desk_pnl", screen("l2-shapes-and-axes", 8),
                wrong=[("axis0", "pnl.sum(axis=1)", "pnl.sum(axis=0)", 1), ("no cumsum", "np.cumsum(daily)", "daily", 1)],
                alts=[("cumsum first", "np.cumsum(daily)", "np.cumsum(pnl, axis=0).sum(axis=1)")])
    x4 = np.array([[0.01, 0.02], [-0.01, 0.00], [0.02, -0.02], [0.00, 0.01]])
    check("l2.s9 0.87 and 15.9 factors", abs(np.std(x4[:, 0]) / np.std(x4[:, 0], ddof=1) - 0.87) < 0.005 and abs(252 / math.sqrt(252) - 15.9) < 0.05 and f"{math.sqrt(252):.2f}" == "15.87")
    code_widget("l2.s9 annual_vols", screen("l2-shapes-and-axes", 9),
                wrong=[("no ddof", "ddof=1", "ddof=0", 1), ("x252", "np.sqrt(252)", "252", 1), ("axis1", "axis=0", "axis=1", 1)],
                alts=[("variance route", "np.std(returns, axis=0, ddof=1) * np.sqrt(252)", "np.sqrt(np.var(returns, axis=0, ddof=1) * 252)")])
    check("l2.q-shape-after", np.zeros((3, 5)).sum(axis=0).shape == (5,))
    x = np.array([2, 4, 4, 4, 5, 5, 7, 9])
    q = item("l2-shapes-and-axes", "q-sample-sd")
    key_is("l2.q-sample-sd", q, np.std(x, ddof=1)); slip_is("l2.q-sample-sd", q, "pop", np.std(x)); slip_is("l2.q-sample-sd", q, "var", np.var(x, ddof=1))
    check("l2.q-sample-sd SS 32", ((x - x.mean()) ** 2).sum() == 32 and np.std(x) == 2.0)
    q = item("l2-shapes-and-axes", "q-cumsum")
    check("l2.q-cumsum prints", printed(np.cumsum(np.array([5, -2, 3]))) == opt_text(q, "right") and printed(np.array([5, -2, 3])) == opt_text(q, "same") and printed(np.cumprod(np.array([5, -2, 3]))) == opt_text(q, "prod"))

    # ---- l3
    ret = np.array([0.8, -1.2, 0.0, 2.1, -0.4, 0.3, -2.5])
    check("l3.s1 mask print", printed(ret < 0) == opt_text(screen("l3-masks", 1), "mask") and printed(ret <= 0) == opt_text(screen("l3-masks", 1), "one") and printed(ret[ret < 0]) == opt_text(screen("l3-masks", 1), "values"))
    s = screen("l3-masks", 2)
    key_is("l3.s2", s, ret[ret < 0].mean()); slip_is("l3.s2", s, "all-days", ret[ret < 0].sum() / 7); slip_is("l3.s2", s, "sum", ret[ret < 0].sum())
    slip_is("l3.s2", s, "mean-all", ret.mean()); slip_is("l3.s2", s, "sign", -ret[ret < 0].mean())
    s = screen("l3-masks", 3)
    key_is("l3.s3", s, (ret < 0).mean()); slip_is("l3.s3", s, "count", (ret < 0).sum()); slip_is("l3.s3", s, "loss-mean", ret[ret < 0].mean())
    slip_is("l3.s3", s, "winners", (ret >= 0).mean()); slip_is("l3.s3", s, "of-six", 3 / 6)
    check("l3.s4 and raises ValueError", raises(lambda: ret[ret < 0 and ret > -2], ValueError))
    check("l3.s5 & result", ret[(ret < 0) & (ret > -2)].tolist() == [-1.2, -0.4] and ((ret < 0) | (ret > -2)).all())
    check("l3.s5 no brackets fails", raises(lambda: ret[ret < 0 & ret > -2], Exception))
    key_is("l3.s6", screen("l3-masks", 6), (np.where(ret > 0, 1, -1) == -1).sum()); slip_is("l3.s6", screen("l3-masks", 6), "flat", (ret < 0).sum())
    check("l3.s7", (ret > 1).sum() == 1 and len(ret > 1) == 7)
    code_widget("l3.s8 losing_days", screen("l3-masks", 8),
                wrong=[("<=", "returns < 0", "returns <= 0", 1), (">", "returns < 0", "returns > 0", 1)])
    code_widget("l3.s9 hit_rate", screen("l3-masks", 9),
                wrong=[("len", "rate = wins / (wins + losses)", "rate = wins / len(pnl)", 1),
                       ("nan", "    rate = 0.0\n    if wins + losses > 0:\n        rate = wins / (wins + losses)", "    rate = wins / (wins + losses)", 5)],
                alts=[("max guard", "    rate = 0.0\n    if wins + losses > 0:\n        rate = wins / (wins + losses)", "    rate = wins / max(wins + losses, 1)")])
    x = np.array([3, -1, 4, -1, 5])
    q = item("l3-masks", "q-filter")
    check("l3.q-filter", printed(x[x > 3]) == opt_text(q, "right") and printed(x > 3) == opt_text(q, "mask") and printed(np.flatnonzero(x > 3)) == opt_text(q, "index"))
    key_is("l3.q-count", item("l3-masks", "q-count"), (x < 0).sum()); slip_is("l3.q-count", item("l3-masks", "q-count"), "values", x[x < 0].sum())
    q = item("l3-masks", "q-where")
    check("l3.q-where", printed(np.where(x > 0, x, 0)) == opt_text(q, "right") and printed(np.where(x > 0, 0, x)) == opt_text(q, "swap") and printed(np.where(x > 0, 1, 0)) == opt_text(q, "mask"))
    check("l3.q-brackets", x[(x >= 0) & (x <= 4)].tolist() == [3, 4] and raises(lambda: x[x >= 0 & x <= 4], ValueError)
          and raises(lambda: x[(x >= 0) and (x <= 4)], ValueError) and raises(lambda: x[0 <= x <= 4], ValueError))

    # ---- l4
    R = np.array([[2.5, 2.5, 1.0], [2.0, -0.5, -1.5], [0.5, 2.0, 2.0], [1.0, 0.0, 0.5]])
    m = R.mean(axis=0)
    check("l4.s0 means", m.tolist() == [1.5, 1.0, 0.5] and R.mean(axis=1).tolist() == [2.0, 0.0, 1.5, 0.5])
    D = screen("l4-broadcasting", 1)["canvas"]["params"]["matrices"][2]["rows"]
    check("l4.s1 R-m canvas", np.allclose(np.array([[float(c.replace("−", "-")) for c in row] for row in D]), R - m) and np.allclose((R - m).sum(axis=0), 0))
    s = screen("l4-broadcasting", 2)
    key_is("l4.s2", s, (R - m)[1, 2]); slip_is("l4.s2", s, "row-index", R[1, 2] - m[1]); slip_is("l4.s2", s, "sign", (m - R)[1, 2]); slip_is("l4.s2", s, "raw", R[1, 2])
    ok = {"s3": (3,), "s13": (1, 3), "s41": (4, 1), "s4": (4,), "s31": (3, 1), "s34": (3, 4)}
    for o in W(screen("l4-broadcasting", 3))["options"]:
        works = not raises(lambda: R + np.ones(ok[o["id"]]), ValueError)
        check(f"l4.s3 {o['id']}", works == bool(o.get("correct")))
    check("l4.s4 ValueError", raises(lambda: R - R.mean(axis=1), ValueError))
    c = R.mean(axis=1, keepdims=True)
    s = screen("l4-broadcasting", 5)
    key_is("l4.s5", s, (R - c)[0, 2]); slip_is("l4.s5", s, "stock-mean", R[0, 2] - m[2]); slip_is("l4.s5", s, "other-day", R[0, 2] - c[2, 0]); slip_is("l4.s5", s, "raw", R[0, 2])
    check("l4.s6 same seed equal", np.random.default_rng(7).normal() == np.random.default_rng(7).normal())
    for sd, sid in ((7, 0), (8, 1)):
        vals = screen("l4-broadcasting", 6)["canvas"]["params"]["series"][sid]["values"]
        path = np.concatenate([[100.0], 100 * np.cumprod(1 + np.random.default_rng(sd).normal(0, 0.01, 60))])
        check(f"l4.s6 chart seed {sd}", len(vals) == 61 and np.allclose(vals, np.round(path, 2), atol=0.006), str(np.abs(np.array(vals) - path).max()))
    check("l4.s7 shape", (np.ones((5, 1)) + np.ones((1, 4))).shape == (5, 4))
    check("l4.s8 15% symptom", abs(np.std(R[:, 0], ddof=1) / np.std(R[:, 0]) - 1.15) < 0.01)
    code_widget("l4.s8 standardise", screen("l4-broadcasting", 8),
                wrong=[("no ddof", "R.std(axis=0, ddof=1)", "R.std(axis=0)", 1), ("global", "R.mean(axis=0)", "R.mean()", 1), ("sd no axis", "R.std(axis=0, ddof=1)", "R.std(ddof=1)", 1)],
                alts=[("keepdims", "R.mean(axis=0)", "R.mean(axis=0, keepdims=True)")])
    code_widget("l4.s9 random_walk", screen("l4-broadcasting", 9),
                wrong=[("cumsum", "start * np.cumprod(1 + returns)", "start * (1 + np.cumsum(returns))", 1),
                       ("legacy seed", "rng.normal(0.0, sigma, n)", "np.random.RandomState(seed).normal(0.0, sigma, n)", 1),
                       ("no cumprod", "start * np.cumprod(1 + returns)", "start * (1 + returns)", 1)],
                alts=[("exp-log", "start * np.cumprod(1 + returns)", "start * np.exp(np.cumsum(np.log1p(returns)))")])
    check("l4.q-shape", (np.ones((3, 1)) * np.ones(4)).shape == (3, 4))
    check("l4.q-add-row", one_line(np.array([[1, 2], [3, 4]]) + np.array([10, 20])) == opt_text(item("l4-broadcasting", "q-add-row"), "right"))
    A = np.zeros((2, 3))
    check("l4.q-which-fails", raises(lambda: A + np.ones(2), ValueError) and not raises(lambda: A + np.ones(3), ValueError) and not raises(lambda: A + np.ones((2, 1)), ValueError))
    rng = np.random.default_rng(1); a = rng.integers(0, 10, 3); b = rng.integers(0, 10, 3)
    check("l4.q-stream", printed(a) == "[4 5 7]" and printed(b) == "[9 0 1]" and not (a == b).all(), printed(a) + printed(b))

    # ---- review-1
    p = np.array([50.00, 55.00, 44.00]); r = np.diff(p) / p[:-1]
    q = item("review-1", "r-second-return")
    key_is("r1.second-return", q, r[1]); slip_is("r1", q, "today", (44 - 55) / 44); slip_is("r1", q, "change", 44 - 55); slip_is("r1", q, "first", r[0]); slip_is("r1", q, "sign", -r[1])
    check("r1.rebase-print", printed(np.array([20.00, 25.00, 40.00]) / 20.0) == opt_text(item("review-1", "r-rebase-print"), "right"))
    q = item("review-1", "r-axis-count")
    key_is("r1.axis-count", q, np.zeros((252, 5)).std(axis=1, ddof=1).size); slip_is("r1", q, "size", 252 * 5)
    q = item("review-1", "r-ddof")
    key_is("r1.ddof", q, np.std(np.array([1.0, 3.0]), ddof=1)); slip_is("r1", q, "pop", np.std(np.array([1.0, 3.0]))); slip_is("r1", q, "var", np.var(np.array([1.0, 3.0]), ddof=1))
    x = np.array([0.5, -0.3, 0.0, 1.2])
    q = item("review-1", "r-ge-mask")
    check("r1.ge-mask", printed(x[x >= 0]) == opt_text(q, "right") and printed(x >= 0) == opt_text(q, "mask") and printed(np.flatnonzero(x >= 0)) == opt_text(q, "index"))
    q = item("review-1", "r-where-sum")
    key_is("r1.where-sum", q, np.where(x < 0, 0.0, x).sum()); slip_is("r1", q, "plain", x.sum()); slip_is("r1", q, "neg", -0.3)
    check("r1.shape-combine", (np.ones((6, 1)) - np.ones(4)).shape == (6, 4))
    X = np.random.default_rng(0).normal(size=(100, 3))
    check("r1.day-demean", np.allclose((X - X.mean(axis=1, keepdims=True)).mean(axis=1), 0) and raises(lambda: X - X.mean(axis=1), ValueError))
    q = item("review-1", "r-compound"); r3 = np.array([0.10, -0.05, 0.02])
    key_is("r1.compound", q, np.cumprod(1 + r3)[-1] - 1); slip_is("r1", q, "sum", r3.sum()); slip_is("r1", q, "noless", np.prod(1 + r3))
    R2 = np.array([[1.5, -0.5, 2.0], [-1.0, 1.0, -0.5], [2.5, 0.0, -1.0], [0.5, 1.5, 3.0]])
    q = item("review-1", "r-positive-count")
    key_is("r1.positive-count", q, (R2 > 0).sum(axis=0)[1]); slip_is("r1", q, "flat", (R2 >= 0).sum(axis=0)[1]); slip_is("r1", q, "row", (R2 > 0).sum(axis=1)[1]); slip_is("r1", q, "total", (R2 > 0).sum())
    check("r1.positive-count vector", (R2 > 0).sum(axis=0).tolist() == [3, 2, 2])

    # ---- homework-1
    pr = np.array([250.00, 252.50, 247.45, 249.92, 254.92]); rets = pr[1:] / pr[:-1] - 1
    v1 = np.std(rets, ddof=1) * np.sqrt(252)
    check("h1.annual-vol symptoms", abs(v1 - 0.2750) < 5e-5 and abs(np.std(rets) * np.sqrt(252) - 0.238) < 5e-4 and np.std(rets, ddof=1) * 252 > 4)
    code_widget("h1 annualised_vol", item("homework-1", "h-annual-vol"),
                wrong=[("no ddof", "ddof=1", "ddof=0", 1), ("x252", "np.sqrt(252)", "252", 1), ("log returns", "prices[1:] / prices[:-1] - 1", "np.diff(np.log(prices))", 1)],
                alts=[("diff", "prices[1:] / prices[:-1] - 1", "np.diff(prices) / prices[:-1]")])
    check("h1.drawdown prose", np.maximum.accumulate(np.array([100, 120, 90])).tolist() == [100, 120, 120])
    code_widget("h1 max_drawdown", item("homework-1", "h-max-drawdown"),
                wrong=[("overall max", "peak = np.maximum.accumulate(prices)", "peak = prices.max()", 1), ("first price", "peak = np.maximum.accumulate(prices)", "peak = prices[0]", 1),
                       ("in pounds", "1 - prices / peak", "peak - prices", 1)],
                alts=[("(peak-p)/peak", "1 - prices / peak", "(peak - prices) / peak"),
                      ("fall to the later trough (the same maximum)", "drawdown = 1 - prices / peak", "drawdown = 1 - np.minimum.accumulate(prices[::-1])[::-1] / prices")])
    code_widget("h1 final_prices", item("homework-1", "h-final-prices"),
                wrong=[("axis0", "axis=1", "axis=0", 1), ("swapped shape", "(n_paths, n_days)", "(n_days, n_paths)", 1)],
                alts=[("cumprod last", "np.prod(1 + returns, axis=1)", "np.cumprod(1 + returns, axis=1)[:, -1]")])
    Rs = np.array([[1.0, 2.0], [3.0, 5.0]])
    q = item("homework-1", "h-square-trap")
    nrm = lambda t: " ".join(t.split())
    check("h1.square-trap", one_line(Rs - Rs.mean(axis=1)) == nrm(opt_text(q, "right")) and one_line(Rs - Rs.mean(axis=1, keepdims=True)) == nrm(opt_text(q, "meant")) and one_line(Rs - Rs.mean(axis=0)) == nrm(opt_text(q, "cols")),
          one_line(Rs - Rs.mean(axis=1)))

    def inplace():
        pp = np.array([100, 101, 99]); pp *= 1.01
    check("h1.inplace UFuncTypeError", raises(inplace, np.exceptions.DTypePromotionError) or raises(inplace, TypeError))
    try:
        inplace()
    except Exception as e:
        check("h1.inplace named UFuncTypeError", "UFuncTypeError" in type(e).__name__ or any("UFuncTypeError" in k.__name__ for k in type(e).__mro__), type(e).__name__)
    check("h1.inplace 'new' option", printed(np.array([100, 101, 99]) * 1.01) in opt_text(item("homework-1", "h-inplace"), "new"), printed(np.array([100, 101, 99]) * 1.01))
    rb = np.array([0.012, -0.025, 0.004, 0.031, -0.008, -0.022, 0.001, 0.019]); q = item("homework-1", "h-big-moves")
    key_is("h1.big-moves", q, (np.abs(rb) > 0.02).mean()); slip_is("h1", q, "ups", (rb > 0.02).mean()); slip_is("h1", q, "count", (np.abs(rb) > 0.02).sum()); slip_is("h1", q, "downs", (rb < -0.02).mean())
    w, r = np.array([0.5, 0.3, 0.2]), np.array([0.02, -0.01, 0.05]); q = item("homework-1", "h-weighted")
    key_is("h1.weighted", q, (w * r).sum()); slip_is("h1", q, "plain", r.mean()); slip_is("h1", q, "sum", r.sum())
    # longform model answer
    model = item("homework-1", "h-debug-vol")["model"]
    check("h1.debug (a) TypeError text", raises(lambda: [1.0, 2.0][1:] / [1.0, 2.0][:-1], TypeError))
    try:
        [1.0, 2.0][1:] / [1.0, 2.0][:-1]
    except TypeError as e:
        check("h1.debug (a) message", str(e) == "unsupported operand type(s) for /: 'list' and 'list'" and str(e) in model)
    check("h1.debug returns", [f"{x:.6f}" for x in rets] == ["0.010000", "-0.020000", "0.009982", "0.020006"])
    ss = ((rets - rets.mean()) ** 2).sum()
    check("h1.debug (c) figures", f"{rets.mean():.6f}" == "0.004997" and f"{ss:.8f}" == "0.00090001" and f"{ss / 3:.8f}" == "0.00030000" and f"{np.std(rets, ddof=1):.6f}" == "0.017321"
          and f"{v1:.4f}" == "0.2750" and f"{np.std(rets):.6f}" == "0.015000" and f"{np.std(rets) * 252:.2f}" == "3.78")
    check("h1.debug (b) factors", f"{math.sqrt(4 / 3):.3f}" == "1.155" and f"{math.sqrt(252):.2f}" == "15.87")


# =================================================================== LEVEL 2
def frame5():
    return pd.DataFrame({"open": [12.40, 12.55, 12.30, 12.50, 12.60], "close": [12.55, 12.31, 12.48, 12.62, 12.44], "volume": [18400, 22100, 15700, 19800, 24300]},
                        index=["2024-03-04", "2024-03-05", "2024-03-06", "2024-03-07", "2024-03-08"])


CSV5 = "date,close,volume\n2024-02-28,12.18,16900\n2024-02-29,12.25,15200\n2024-03-01,12.40,17300\n2024-03-04,12.55,18400\n2024-03-05,12.31,22100\n"
GAPS = "date,close,volume\n2024-03-04,12.55,18400\n2024-03-05,12.31,22100\n2024-03-06,,\n2024-03-07,12.62,19800\n2024-03-08,12.44,\n2024-03-11,,21000\n"


def level2():
    df = frame5()
    check("l5.s1 Series keeps index", isinstance(df["close"], pd.Series) and list(df["close"].index) == list(df.index))
    check("l5.s2 loc row", df.loc["2024-03-07"].tolist() == [12.50, 12.62, 19800.0] and df.loc["2024-03-07", "close"] == 12.62)
    s = screen("l5-columns-with-labels", 3)
    key_is("l5.s3", s, df.iloc[1]["close"]); slip_is("l5.s3", s, "from-one", df.iloc[0]["close"]); slip_is("l5.s3", s, "third", df.iloc[2]["close"])
    check("l5.s3 12.55 also open on 5 March", df.loc["2024-03-05", "open"] == 12.55)
    try:
        df[0]; check("l5.s4 KeyError", False)
    except KeyError as e:
        check("l5.s4 KeyError: 0", str(e) == "0")
    s = screen("l5-columns-with-labels", 5)
    key_is("l5.s5", s, len(df.loc["2024-03-05":"2024-03-07", "close"])); slip_is("l5.s5", s, "list-slice", len(df.iloc[1:3])); slip_is("l5.s5", s, "all", len(df))
    check("l5.s6 up days", df[df["close"] > df["open"]].index.tolist() == ["2024-03-04", "2024-03-06", "2024-03-07"])
    check("l5.s7", df["volume"].iloc[-1] == 24300 and raises(lambda: df.loc[-1, "volume"], KeyError) and raises(lambda: df.iloc[-1, "volume"], Exception))
    code_widget("l5.s8 closes_between", screen("l5-columns-with-labels", 8),
                wrong=[("end dropped", 'df.loc[start:end, "close"]', 'df.loc[start:end, "close"].iloc[:-1]', 1)],
                alts=[("col first", 'df.loc[start:end, "close"]', 'df["close"][start:end]')])
    code_widget("l5.s9 up_days", screen("l5-columns-with-labels", 9),
                wrong=[("reversed", 'df["close"] > df["open"]', 'df["open"] > df["close"]', 1), (">=", 'df["close"] > df["open"]', 'df["close"] >= df["open"]', 2)])
    check("l5.s10 float noise", repr(1.05 * 7) == "7.3500000000000005")
    code_widget("l5.s10 position_values", screen("l5-columns-with-labels", 10),
                wrong=[("abs", 'book["price"] * book["qty"]', 'book["price"] * book["qty"].abs()', 3), ("sum", 'book["price"] * book["qty"]', 'book["price"] + book["qty"]', 1)],
                alts=[("prod", 'book["price"] * book["qty"]', 'book[["price", "qty"]].prod(axis=1)')])
    check("l5.q-shape", df[["close"]].shape == (5, 1) and df["close"].shape == (5,))
    key_is("l5.q-iloc-slice", item("l5-columns-with-labels", "q-iloc-slice"), len(df.iloc[1:3]))
    q = item("l5-columns-with-labels", "q-position-pair")
    key_is("l5.q-position-pair", q, df.iloc[0, 1]); slip_is("l5", q, "index-col", df.iloc[0, 0]); slip_is("l5", q, "from-one", df.iloc[0, 2])
    row = printed(df.loc["2024-03-07"])
    check("l5.q-row-type", "volume    19800.00" in row and df.loc["2024-03-07"].dtype == float and printed(df.loc["2024-03-07", "volume"]) == "19800", row)

    # ---- l6
    d0 = pd.read_csv(io.StringIO(CSV5))
    check("l6.s0 RangeIndex, text dates", list(d0.index) == [0, 1, 2, 3, 4] and d0["date"].dtype == object)
    d1 = pd.read_csv(io.StringIO(CSV5), index_col="date")
    s = screen("l6-loading-prices", 1)
    key_is("l6.s1", s, d1.loc["2024-03-04", "close"]); slip_is("l6.s1", s, "next", d1["close"].iloc[4]); slip_is("l6.s1", s, "prev", d1["close"].iloc[2])
    d2 = pd.read_csv(io.StringIO(CSV5), index_col="date", parse_dates=True)
    check("l6.s2 partial string", len(d2.loc["2024-03"]) == 3 and raises(lambda: d1.loc["2024-03"], KeyError))
    s = screen("l6-loading-prices", 3)
    key_is("l6.s3", s, d2["close"].describe()["50%"]); slip_is("l6.s3", s, "mean", d2["close"].mean()); slip_is("l6.s3", s, "file-middle", d2["close"].iloc[2])
    check("l6.s3 describe std ddof=1", close(d2["close"].describe()["std"], np.std(d2["close"].to_numpy(), ddof=1)))
    check("l6.s4", d2.sort_values("volume", ascending=False).index[0] == pd.Timestamp("2024-03-05") and d2.sort_values("volume").index[0] == pd.Timestamp("2024-02-29"))
    check("l6.s5 KeyError", raises(lambda: d0.loc["2024-03-04", "close"], KeyError))
    rev = "date,close,volume\n" + "\n".join(CSV5.strip().split("\n")[1:][::-1]) + "\n"
    d3 = pd.read_csv(io.StringIO(rev), index_col="date", parse_dates=True)
    key_is("l6.s6", screen("l6-loading-prices", 6), d3["close"].iloc[0]); slip_is("l6.s6", screen("l6-loading-prices", 6), "earliest", d3.sort_index()["close"].iloc[0])
    code_widget("l6.s8 load_closes", screen("l6-loading-prices", 8),
                wrong=[("no sort", "    df = df.sort_index()\n", "", 1), ("sort by close", "df.sort_index()", 'df.sort_values("close")', 1), ("reverse", "df.sort_index()", "df.iloc[::-1]", -2)],
                alts=[("text dates", ', parse_dates=True', '')])
    code_widget("l6.s9 clean_csv", screen("l6-loading-prices", 9),
                wrong=[("no format", 'to_csv(float_format="%.2f")', "to_csv()", 1), ("all columns", 'df[["close"]]', "df", 1)],
                alts=[("columns=", 'df[["close"]].to_csv(float_format="%.2f")', 'df.to_csv(columns=["close"], float_format="%.2f")')])
    code_widget("l6.s10 worst_days", screen("l6-loading-prices", 10),
                wrong=[("fixed 5", "pnl.nsmallest(n)", "pnl.nsmallest(5)", 2), ("first column", '["pnl"]', ".iloc[:, 0]", 5), ("ascending dates", "pnl.nsmallest(n)", "pnl.nsmallest(n).sort_index()", 1)],
                alts=[("sort head", "pnl.nsmallest(n)", "pnl.sort_values().head(n)")],
                probes=[("parse_dates", 'index_col="date")', 'index_col="date", parse_dates=True)')])
    check("l6.q-shape-read", pd.read_csv(io.StringIO("date,close\n2024-03-04,12.55\n2024-03-05,12.31\n")).shape == (2, 2))
    c5 = d2["close"]
    check("l6.q-describe-std", f"{c5.std():.4f}" == "0.1434" and f"{np.std(c5.to_numpy()):.4f}" == "0.1283" and f"{math.sqrt(5 / 4):.3f}" == "1.118" and f"{0.1283 * 1.118:.4f}" == "0.1434")
    s5 = pd.Series([12.40, 12.25, 12.55, 12.18, 12.31]); q = item("l6-loading-prices", "q-nsmallest")
    check("l6.q-nsmallest", printed(s5.nsmallest(2).tolist()) == opt_text(q, "right") and printed(s5.nlargest(2).tolist()) == opt_text(q, "largest"))

    # ---- l7
    g = pd.read_csv(io.StringIO(GAPS), index_col="date", parse_dates=True)
    check("l7.s1 isna sum", g.isna().sum().to_dict() == {"close": 2, "volume": 2} and g.isna().sum().sum() == 4)
    s = screen("l7-gaps", 2)
    key_is("l7.s2", s, len(g.dropna())); slip_is("l7.s2", s, "close-only", len(g.dropna(subset=["close"]))); slip_is("l7.s2", s, "cells", len(g) - 4)
    r = pd.Series([0.8, None, -0.4, 1.1, None]); q = screen("l7-gaps", 3)
    check("l7.s3 prints", printed(r.mean()) == opt_text(q, "right") and printed(np.mean(r.to_numpy())) == opt_text(q, "nan") and printed(r.fillna(0).mean()) == opt_text(q, "zero"), printed(r.mean()))
    key_is("l7.s4", screen("l7-gaps", 4), r.fillna(0).mean()); slip_is("l7.s4", screen("l7-gaps", 4), "skip", r.mean())
    check("l7.s5 == nan counts 0", (g["close"] == np.nan).sum() == 0 and g["close"].isna().sum() == 2 and g["close"].notna().sum() == 4)
    s = screen("l7-gaps", 6); f = g["close"].ffill()
    key_is("l7.s6", s, f.loc["2024-03-06"]); slip_is("l7.s6", s, "bfill", g["close"].bfill().loc["2024-03-06"]); slip_is("l7.s6", s, "interp", (12.31 + 12.62) / 2)
    check("l7.s6 11 March", f.loc["2024-03-11"] == 12.44)
    z = g["close"].fillna(0).pct_change()
    check("l7.s7", z.loc["2024-03-06"] == -1.0 and np.isinf(z.loc["2024-03-07"]) and abs(z.loc["2024-03-05"] - (-0.0191)) < 5e-5)
    check("l7.s8 41900 phantom shares", g["volume"].ffill().sum() - g["volume"].sum() == 41900)
    code_widget("l7.s9 gap_days", screen("l7-gaps", 9),
                wrong=[("any column", 'df["close"].isna()', "df.isna().any(axis=1)", 1), ("== nan", 'df["close"].isna()', 'df["close"] == float("nan")', 1)],
                alts=[("!= self", 'df["close"].isna()', 'df["close"] != df["close"]')])
    code_widget("l7.s10 two_means", screen("l7-gaps", 10),
                wrong=[("swapped", "dropped = r.dropna().mean()\n    zeros = r.fillna(0).mean()", "zeros = r.dropna().mean()\n    dropped = r.fillna(0).mean()", 1)],
                alts=[("plain mean", "r.dropna().mean()", "r.mean()"), ("sum over len", "r.fillna(0).mean()", "r.sum() / len(r)")])
    code_widget("l7.s11 clean_prices", screen("l7-gaps", 11),
                wrong=[("no drop", 'out = out.dropna(subset=["close"])', "out = out", 3), ("ffill all", 'out["close"] = out["close"].ffill()', "out = out.ffill()", 2),
                       ("mutates df", "out = df.copy()", "out = df", 7), ("bfill (look-ahead)", 'out["close"].ffill()', 'out["close"].bfill()', -1),
                       ("interpolate (look-ahead)", 'out["close"].ffill()', 'out["close"].interpolate()', -1), ("dropna any", 'out.dropna(subset=["close"])', "out.dropna()", -1)],
                alts=[("assign", 'out["close"] = out["close"].ffill()', 'out = out.assign(close=out["close"].ffill())')])
    check("l7.s11 test-6 sum", 3100 + 2950 == 6050)
    node = screen("l7-gaps", 11)
    ffb = first_fail(W(node), W(node)["solution"].replace('out["close"].ffill()', 'out["close"].bfill()'))
    gen = node["feedback"]["generic"]
    check("l7.s11 a bfill (the look-ahead the lesson warns against) is answered by a line that names the fill direction",
          f"test-{ffb}" in node["feedback"]["byKey"] or "fill" in gen.lower(),
          f"bfill first fails test {ffb}; no test-{ffb} line, and the generic line says: {gen!r}")
    key_is("l7.q-count", item("l7-gaps", "q-count"), pd.Series([12.55, None, 12.62]).count())
    q = item("l7-gaps", "q-subset")
    key_is("l7.q-subset", q, len(g.dropna(subset=["volume"]))); slip_is("l7", q, "any", len(g.dropna())); slip_is("l7", q, "close", len(g) - 4)
    q = item("l7-gaps", "q-ffill-run"); s4 = pd.Series([12.55, None, None, 12.62])
    check("l7.q-ffill-run", printed(s4.ffill().tolist()) == opt_text(q, "right") and printed(s4.ffill(limit=1).tolist()) == opt_text(q, "one") and printed(s4.interpolate().round(4).tolist()) == opt_text(q, "interp") and printed(s4.dropna().tolist()) == opt_text(q, "drop"))

    # ---- l8
    c = frame5()[["close"]].copy(); ret = c["close"].pct_change()
    s = screen("l8-new-columns", 0)
    key_is("l8.s0", s, ret.iloc[1]); slip_is("l8.s0", s, "change", (12.31 - 12.55) / 100); slip_is("l8.s0", s, "new-base", (12.31 - 12.55) / 12.31); slip_is("l8.s0", s, "sign", -ret.iloc[1])
    shown = screen("l8-new-columns", 1)["explain"]["canvas"]["values"]
    check("l8.s1 ret column", [shown[f"r{i}c2"].replace("−", "-") for i in range(1, 5)] == [f"{x:.6f}" for x in ret.iloc[1:]])
    s = screen("l8-new-columns", 2)
    key_is("l8.s2", s, round(ret.iloc[2], 4)); slip_is("l8.s2", s, "from-one", round(ret.iloc[1], 4)); slip_is("l8.s2", s, "next", round(ret.iloc[3], 4))
    c["ret"] = ret
    check("l8.s3 signal", (np.where(c["ret"] > 0, 1, -1) == -1).tolist() == [True, True, False, False, True] and np.isnan(np.sign(c["ret"]).iloc[0]))
    d = c.copy(); d["flag"] = 0
    with warnings.catch_warnings(record=True) as rec:
        warnings.simplefilter("always")
        d[d["ret"] < 0]["flag"] = -1
    check("l8.s4 chained write lost, warns SettingWithCopyWarning", (d["flag"] == -1).sum() == 0 and any("SettingWithCopy" in type(x.message).__name__ for x in rec), str([type(x.message).__name__ for x in rec]))
    d.loc[d["ret"] < 0, "flag"] = -1
    s = screen("l8-new-columns", 5)
    key_is("l8.s5", s, d["flag"].sum()); slip_is("l8.s5", s, "nan", -3); slip_is("l8.s5", s, "copy", 0); slip_is("l8.s5", s, "sign", 2)
    book = pd.DataFrame({"price": [118.40, 2.15, 6.62, 0.71], "qty": [50, 2000, 800, 5000]}, index=["AZN", "BARC", "HSBA", "VOD"])
    try:
        book.apply(lambda row: row["price"] * row["qty"]); check("l8.s6 KeyError", False)
    except KeyError as e:
        check("l8.s6 KeyError: 'price'", str(e) == "'price'")
    check("l8.s6 total 19066 and axis=1", close((book["price"] * book["qty"]).sum(), 19066.0, 1e-6) and np.allclose(book.apply(lambda row: row["price"] * row["qty"], axis=1), book["price"] * book["qty"]))
    e = c.copy(); e.loc[e["ret"].isna(), "size"] = 0
    check("l8.s7 loc-isna writes one row, rest NaN", e["size"].tolist()[0] == 0 and e["size"].isna().sum() == 4)
    e2 = c.copy(); e2.loc[e2["ret"] == np.nan, "size"] = 0
    check("l8.s7 == nan selects none", e2["size"].isna().all())
    f2 = c.copy(); f2["flag"] = 0
    with warnings.catch_warnings(record=True) as rec:
        warnings.simplefilter("always")
        f2["flag"][f2["ret"] < 0] = -1
    check("l8.s8 'df[col][mask] = x warns today'", len(rec) > 0 and any("ChainedAssignment" in str(x.message) for x in rec), "no ChainedAssignmentError warning under pandas 2.2.3: " + str([str(x.message)[:60] for x in rec]))
    with pd.option_context("mode.copy_on_write", True):
        f3 = c.copy(); f3["flag"] = 0
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            f3["flag"][f3["ret"] < 0] = -1
    check("l8.s8 'writes nothing under copy-on-write'", (f3["flag"] == 0).all())
    code_widget("l8.s8 loss_flags", screen("l8-new-columns", 8),
                wrong=[("chained (the starter)", 'df.loc[df["ret"] < 0, "flag"] = -1', 'df[df["ret"] < 0]["flag"] = -1', 1), ("<=", 'df["ret"] < 0', 'df["ret"] <= 0', 2), ("no copy", "    df = df.copy()\n", "", 5)],
                alts=[("np.where", 'df.loc[df["ret"] < 0, "flag"] = -1', 'df["flag"] = __import__("numpy").where(df["ret"] < 0, -1, 0)'),
                      ("mask", 'df.loc[df["ret"] < 0, "flag"] = -1', 'df["flag"] = df["flag"].mask(df["ret"] < 0, -1)')])
    check("l8.s9 16.2 / 16.3 / 12.31", f"{0.02 / 12.31 * 1e4:.1f}" == "16.2" and f"{0.02 / 12.30 * 1e4:.1f}" == "16.3")
    code_widget("l8.s9 spread_bps", screen("l8-new-columns", 9),
                wrong=[("by bid", ") / mid * 10000", ') / quotes["bid"] * 10000', 1), ("by ask", ") / mid * 10000", ') / quotes["ask"] * 10000', 1), ("x100", "* 10000", "* 100", 1)],
                alts=[("2(a-b)/(a+b)", '(quotes["ask"] - quotes["bid"]) / mid * 10000', '2 * (quotes["ask"] - quotes["bid"]) / (quotes["ask"] + quotes["bid"]) * 10000')])
    code_widget("l8.s10 with_returns", screen("l8-new-columns", 10),
                wrong=[("fill 0", 'df["close"].pct_change())', 'df["close"].pct_change().fillna(0))', 2), ("mutates", 'out = df.assign(ret=df["close"].pct_change())', 'df["ret"] = df["close"].pct_change()\n    out = df', 5),
                       ("look-ahead", 'df["close"].pct_change()', 'df["close"].pct_change().shift(-1)', -1)],
                alts=[("copy", 'out = df.assign(ret=df["close"].pct_change())', 'out = df.copy()\n    out["ret"] = out["close"] / out["close"].shift(1) - 1')])
    q = item("l8-new-columns", "q-pct-change"); s3 = pd.Series([10.00, 11.00, 9.90])
    check("l8.q-pct-change", printed(s3.pct_change().round(2).tolist()) == opt_text(q, "right") and printed(s3.diff().round(2).tolist()) == opt_text(q, "diff"))
    check("l8.q-where-nan", printed(np.where(pd.Series([None, 0.5, -0.2]) > 0, 1, -1).tolist()) == opt_text(item("l8-new-columns", "q-where-nan"), "right"))

    # ---- review-2
    check("r2.same-rows", df.iloc[1:4].index.tolist() == df.loc["2024-03-05":"2024-03-07"].index.tolist() and raises(lambda: df.loc[1:4], TypeError) and raises(lambda: df.iloc["2024-03-05":"2024-03-07"], TypeError))
    q = item("review-2", "r-backwards")
    key_is("r2.backwards", q, round(98.00 / 101.50 - 1, 4)); slip_is("r2", q, "sorted", 101.50 / 98.00 - 1); slip_is("r2", q, "sign", -(98.00 / 101.50 - 1))
    check("r2.backwards explain 3.45% / 3.57%", f"{-(98 / 101.5 - 1):.2%}" == "3.45%" and f"{101.5 / 98 - 1:.2%}" == "3.57%")
    rr = pd.Series([0.012, None, -0.006, 0.009]); q = item("review-2", "r-share-missing")
    key_is("r2.share-missing", q, rr.isna().mean()); slip_is("r2", q, "count", rr.isna().sum()); slip_is("r2", q, "mean", rr.mean())
    d6 = pd.DataFrame({"close": [50.00, 50.50, 50.50, 49.80, 50.10, 50.10]}); d6["ret"] = d6["close"].pct_change(); q = item("review-2", "r-signal-count")
    key_is("r2.signal-count", q, (np.where(d6["ret"] > 0, 1, -1) == -1).sum()); slip_is("r2", q, "loss-only", (d6["ret"] < 0).sum()); slip_is("r2", q, "no-nan", (d6["ret"] <= 0).sum()); slip_is("r2", q, "no-flat", (d6["ret"] < 0).sum() + 1)
    check("r2.signal-count returns", [f"{x:.4f}" for x in d6["ret"].iloc[1:]] == ["0.0100", "0.0000", "-0.0139", "0.0060", "0.0000"])
    b2 = book.copy(); b2.loc["HSBA", "qty"] = 1200; q = item("review-2", "r-book-update")
    key_is("r2.book-update", q, round((b2["price"] * b2["qty"]).sum(), 2)); slip_is("r2", q, "before", round((book["price"] * book["qty"]).sum(), 2)); slip_is("r2", q, "hsba", 1200 * 6.62)
    q = item("review-2", "r-describe-count")
    key_is("r2.describe-count", q, g["close"].describe()["count"]); slip_is("r2", q, "len", len(g)); slip_is("r2", q, "gaps", g["close"].isna().sum())
    fr = pd.Series([12.31, None, 12.62]).ffill().pct_change()
    check("r2.ffill-returns", fr.iloc[1] == 0.0 and abs(fr.iloc[2] - 0.0252) < 5e-5 and abs(fr.iloc[2] / 2 - 0.0126) < 5e-5)
    code_widget("r2 weights", item("review-2", "r-weights"),
                wrong=[("by qty total", "value / value.sum()", 'value / book["qty"].sum()', 1), ("qty share", 'value = book["price"] * book["qty"]', 'value = book["qty"]', 1)])

    # ---- homework-2
    code_widget("h2 worst_returns", item("homework-2", "h-worst-returns"),
                wrong=[("drop gap rows first", 'df["close"].ffill()', 'df["close"].dropna()', 1), ("fillna 0", 'df["close"].ffill()', 'df["close"].fillna(0)', 1),
                       ("bfill (look-ahead)", 'df["close"].ffill()', 'df["close"].bfill()', 1), ("no sort", ".sort_index()", "", 1)],
                alts=[("text dates", ", parse_dates=True", "")])
    code_widget("h2 risk_summary", item("homework-2", "h-risk-summary"),
                wrong=[("gaps after fill", 'int(df["close"].isna().sum())', "int(close.isna().sum())", 2), ("ddof 0", "ret.std()", "ret.std(ddof=0)", 5), ("worst in %", "round(float(ret.min()), 4)", "round(float(ret.min()) * 100, 4)", 4)],
                probes=[("bfill (look-ahead)", 'df["close"].ffill()', 'df["close"].bfill()')])
    code_widget("h2 exposures", item("homework-2", "h-exposures"),
                wrong=[("abs short", 'value[book["qty"] < 0].sum()', 'value[book["qty"] < 0].abs().sum()', 1)],
                alts=[("clip", 'value[book["qty"] > 0].sum()', "value.clip(lower=0).sum()")])
    q = item("homework-2", "h-loc-mask")
    check("h2.loc-mask", printed(df.loc[df["volume"] > 20000, "close"].tolist()) == opt_text(q, "right"))
    q = item("homework-2", "h-ffill-mean")
    check("h2.ffill-mean printed value", printed(round(g["close"].ffill().mean(), 3)) == "12.445", printed(round(g["close"].ffill().mean(), 3)))
    key_is("h2.ffill-mean", q, round(g["close"].ffill().mean(), 3)); slip_is("h2", q, "skip", g["close"].mean()); slip_is("h2", q, "zero", g["close"].fillna(0).mean())
    check("h2.ffill-mean sum 74.67", close(g["close"].ffill().sum(), 74.67, 1e-9))
    check("h2.describe-count", printed(g.describe().loc["count"].tolist()) == opt_text(item("homework-2", "h-describe-count"), "right") and len(g.dropna()) == 3)
    q = item("homework-2", "h-last-three")
    key_is("h2.last-three", q, round(df.iloc[-3:]["close"].mean(), 4)); slip_is("h2", q, "one", df.iloc[-3]["close"]); slip_is("h2", q, "two", df.iloc[-2:]["close"].mean()); slip_is("h2", q, "first", df.iloc[:3]["close"].mean())
    # longform
    hd = pd.read_csv(io.StringIO(GAPS)); hz = hd.fillna(0); hz["ret"] = hz["close"].pct_change()
    try:
        hz.loc["2024-03-06", "close"]; check("h2.review (a)", False)
    except KeyError as e:
        check("h2.review (a) KeyError: '2024-03-06'", str(e) == "'2024-03-06'")
    check("h2.review (b)", hz["ret"].iloc[2] == -1.0 and np.isinf(hz["ret"].iloc[3]) and hz["ret"].iloc[5] == -1.0 and np.isinf(hz["ret"].mean()))
    check("h2.review (c)", hz["volume"].mean() == 13550 and hd["volume"].mean() == 20325 and hd["volume"].sum() == 81300)
    hf = g.copy(); hf["close"] = hf["close"].ffill(); hr = hf["close"].pct_change()
    check("h2.review (d)", [f"{x:.6f}" for x in hr.iloc[1:]] == ["-0.019124", "0.000000", "0.025183", "-0.014263", "0.000000"] and f"{hr.mean():.6f}" == "-0.001641")
    # performance task
    node = item("homework-2", "h-fills-report"); w = W(node); ns = {}
    exec(w["prelude"], ns)
    L = ns["book"](5, 40); ids = L[0]; a, b = ids[6], ids[29]
    span_ids = ids[6:30] if ids.index(a) < ids.index(b) else []
    check("h2.fills test-12 line: 12 unconfirmed, 6 inside the span", sum(p is None for p in L[4]) == 12 and sum(L[4][ids.index(i)] is None for i in span_ids) == 6)
    check("h2.fills day() figures", 2100 + 1750 - 860 + 1650 + 615 == 5255)
    si = pd.Series([10.0, 20.0, 30.0, 40.0], index=[4, 1, 6, 2])
    check("h2.fills explain: plain [] with ONE whole-number label is a label lookup, not a position", si[1] == 20.0 and si[1:3].tolist() == [20.0, 30.0] and si.loc[1:6].tolist() == [20.0, 30.0])
    si2 = pd.Series([10.0, 20.0, 30.0, 40.0], index=[4, 3, 6, 2])
    # fix pass: the check now reads the explanation (it tested only the pandas fact, so it could never pass)
    ex = node["explain"]["text"]
    check("h2.fills.explain 'plain square brackets on whole-number labels count positions' (true of a slice, false of one label)",
          raises(lambda: si2[1], KeyError) and si2[2] == 40.0 and si2[1:3].tolist() == [20.0, 30.0]
          and "on whole-number labels count positions" not in ex and "one whole number in plain brackets" in ex and "is a label" in ex,
          "s[2] on index [4, 3, 6, 2] gives 40.0 (the label 2), not the position-2 value 30.0; s[1] raises KeyError")
    code_widget("h2 fills_report", node,
                wrong=[("mutates qty list", '    fills = pd.DataFrame({"ticker": ticker, "side": side, "qty": qty, "price": price}, index=ids)\n    fills.loc[fills["side"] == "sell", "qty"] *= -1',
                        '    for i in range(len(qty)):\n        qty[i] = -qty[i] if side[i] == "sell" else qty[i]\n    fills = pd.DataFrame({"ticker": ticker, "side": side, "qty": qty, "price": price}, index=ids)', 10),
                       ("last row", "confirmed.index[-1]", "fills.index[-1]", 6), ("skipna off", "float(confirmed.sum())", 'float(fills["value"].sum(skipna=False))', 7),
                       ("min-max slice", "fills.loc[a:b, \"value\"]", 'fills.loc[min(a, b):max(a, b), "value"]', 8)],
                alts=[("np.where sign", 'fills.loc[fills["side"] == "sell", "qty"] *= -1', 'fills["qty"] = fills["qty"].where(fills["side"] == "buy", -fills["qty"])')])


# =================================================================== LEVEL 3
C5 = [12.55, 12.31, 12.48, 12.62, 12.44]
C12 = [12.40, 12.55, 12.31, 12.48, 12.62, 12.44, 12.70, 12.85, 12.66, 12.90, 13.05, 12.98]
D12 = pd.to_datetime(["2024-04-02", "2024-04-03", "2024-04-04", "2024-04-05", "2024-04-08", "2024-04-09", "2024-04-10", "2024-04-11", "2024-04-12", "2024-04-15", "2024-04-16", "2024-04-17"])
ME_D = pd.to_datetime(["2024-01-30", "2024-01-31", "2024-02-01", "2024-02-02", "2024-02-28", "2024-02-29", "2024-03-01", "2024-03-27", "2024-03-28"])
ME_C = [12.22, 12.05, 12.18, 12.31, 12.40, 12.25, 12.40, 12.71, 12.66]
ME_V = [16100, 18300, 14900, 15600, 17300, 15200, 16900, 14200, 19800]


def cellf(s):
    return float(str(s).replace("−", "-"))


def level3():
    c = pd.Series(C5, index=pd.to_datetime(["2024-03-04", "2024-03-05", "2024-03-06", "2024-03-07", "2024-03-08"]))
    r = c / c.shift(1) - 1
    check("l9.s0 shift(1)", c.shift(1).loc["2024-03-06"] == 12.31 and np.isnan(c.shift(1).iloc[0]))
    key_is("l9.s1", screen("l9-returns-with-shift", 1), c.shift(2).isna().sum())
    s = screen("l9-returns-with-shift", 2)
    key_is("l9.s2", s, r.loc["2024-03-06"]); slip_is("l9.s2", s, "back", 12.31 / 12.48 - 1); slip_is("l9.s2", s, "diff", 12.48 - 12.31); slip_is("l9.s2", s, "next", r.loc["2024-03-07"])
    check("l9.s2 pct_change identical", np.allclose(r.dropna(), c.pct_change().dropna()))
    lr = np.log(c / c.shift(1)); s = screen("l9-returns-with-shift", 3)
    check("l9.s3 lr column", [cellf(x[2]) for x in s["canvas"]["params"]["rows"][1:]] == [round(x, 6) for x in lr.iloc[1:]])
    check("l9.s3 prints", printed(round(lr.sum(), 6)) == opt_text(s, "right") and f"{12.44 / 12.55 - 1:.6f}" == opt_text(s, "simple") and f"{r.sum():.6f}" == opt_text(s, "sumr") and close(lr.sum(), math.log(12.44 / 12.55), 1e-12))
    a = c.pct_change().loc["2024-03-05":"2024-03-07"]; b = c.loc["2024-03-05":"2024-03-07"].pct_change()
    check("l9.s4", a.isna().sum() == 0 and b.isna().sum() == 1)
    nf = c.iloc[::-1].pct_change(); s = screen("l9-returns-with-shift", 5)
    check("l9.s5", printed(round(nf.loc["2024-03-07"], 6)) == opt_text(s, "right") and f"{r.loc['2024-03-07']:.6f}" == opt_text(s, "true") and f"{r.loc['2024-03-08']:.6f}" == opt_text(s, "eighth"))
    fw = c.shift(-1) / c - 1
    check("l9.s6 shift(-1) row uses next close", close(fw.loc["2024-03-05"], 12.48 / 12.31 - 1))
    check("l9.s7", np.allclose(np.log(1 + r.dropna()), lr.dropna()) and f"{r.iloc[2]:.6f}" == "0.013810" and f"{lr.iloc[2]:.6f}" == "0.013715")
    code_widget("l9.s8 vendor_returns", screen("l9-returns-with-shift", 8),
                wrong=[("no sort", ".sort_index()", "", 1), ("text sort", '    df["date"] = pd.to_datetime(df["date"])\n', "", 3)],
                alts=[("sort_values", '    df = df.set_index("date").sort_index()', '    df = df.sort_values("date").set_index("date")')])
    check("l9.s8 text order", sorted(["2024-3-11", "2024-3-8"])[0] == "2024-3-11")
    code_widget("l9.s9 log_returns", screen("l9-returns-with-shift", 9),
                wrong=[("upside down", "close / close.shift(1)", "close.shift(1) / close", 1), ("shift(-1) look-ahead", "close / close.shift(1)", "close.shift(-1) / close", 3), ("simple", "np.log(close / close.shift(1))", "close.pct_change()", 1)],
                alts=[("log diff", "np.log(close / close.shift(1))", "np.log(close).diff()"), ("log1p", "np.log(close / close.shift(1))", "np.log1p(close.pct_change())")])
    check("l9.s9 explain", f"{math.log(54.45 / 50):.4f}" == "0.0853")
    check("l9.s10 138.10 symptom", f"{10000 * r.loc['2024-03-06']:.2f}" == "138.10" and f"{10000 * r.loc['2024-03-05']:.2f}" == "-191.24")
    code_widget("l9.s10 daily_pnl", screen("l9-returns-with-shift", 10),
                wrong=[("unshifted (look-ahead)", 'df["signal"].shift(1)', 'df["signal"]', 1), ("shift(-1)", 'df["signal"].shift(1)', 'df["signal"].shift(-1)', 1)],
                alts=[("shift fill", 'df["signal"].shift(1)', 'df["signal"].shift(1, fill_value=0)')])
    q = item("l9-returns-with-shift", "q-shift-list"); s3 = pd.Series([10.00, 11.00, 12.10])
    check("l9.q-shift-list", printed(s3.shift(1).tolist()) == opt_text(q, "right") and printed(s3.shift(-1).tolist()) == opt_text(q, "up"))
    q = item("l9-returns-with-shift", "q-log-return")
    key_is("l9.q-log-return", q, round(math.log(55 / 50), 4)); slip_is("l9", q, "simple", 55 / 50 - 1); slip_is("l9", q, "diff", 5)
    xs = np.linspace(-0.9, 2.0, 2901); xs = xs[np.abs(xs) > 1e-12]
    check("l9.q-log-return 'log return always below the simple return, on a rise or a fall'", (np.log1p(xs) < xs).all())
    check("l9.q-newest-fix neg option", f"{-nf.loc['2024-03-07']:.6f}" == "-0.014469" and f"{12.44 / 12.62 - 1:.6f}" == "-0.014263")

    # ---- l10
    px = pd.Series(C12, index=D12); ma3 = px.rolling(3).mean(); ma5 = px.rolling(5).mean(); ret = px.pct_change()
    s0 = screen("l10-rolling", 0)["canvas"]["params"]["series"]
    check("l10.s0 3-day mean series", s0[1]["values"][:2] == [None, None] and np.allclose(s0[1]["values"][2:], ma3.round(4).iloc[2:]))
    check("l10.s0 option 'same'", close(px.iloc[6] - px.iloc[5], 0.26) and f"{ma3.iloc[5]:.2f}" == "12.51" and f"{ma3.iloc[6]:.2f}" == "12.59")
    s = screen("l10-rolling", 1)
    key_is("l10.s1", s, ma3.loc["2024-04-08"]); slip_is("l10.s1", s, "before", px.iloc[1:4].mean()); slip_is("l10.s1", s, "centred", px.iloc[3:6].mean()); slip_is("l10.s1", s, "two", px.iloc[3:5].mean())
    s = screen("l10-rolling", 2)
    key_is("l10.s2", s, ma5.isna().sum()); slip_is("l10.s2", s, "eight", ma5.notna().sum())
    check("l10.s2 5-day mean series", np.allclose(s["canvas"]["params"]["series"][1]["values"][4:], ma5.round(4).iloc[4:]) and ma5.index[4] == pd.Timestamp("2024-04-08"))
    check("l10.s3", ret.rolling(3).std().isna().sum() == 3)
    vol5 = ret.rolling(5).std(); s = screen("l10-rolling", 4)
    check("l10.s4 vol5 series", np.allclose(s["canvas"]["params"]["series"][0]["values"][5:], vol5.round(6).iloc[5:]))
    key_is("l10.s4", s, vol5.iloc[-1] * math.sqrt(252)); slip_is("l10.s4", s, "times252", 0.013987 * 252); slip_is("l10.s4", s, "month", 0.013987 * math.sqrt(12)); slip_is("l10.s4", s, "cal", 0.013987 * math.sqrt(365))
    check("l10.s4 hint 0.013987 x 15.875 = 0.2220", f"{0.013987 * 15.875:.4f}" == "0.2220")
    lr = np.log(px / px.shift(1))
    check("l10.s4 'log and simple returns give nearly the same volatility on daily data'", abs(lr.rolling(5).std().iloc[-1] / vol5.iloc[-1] - 1) < 0.02)
    rows = screen("l10-rolling", 5)["canvas"]["params"]["rows"]; pos = (px > ma3).astype(int)
    for row in rows:
        d = pd.Timestamp(row[0])
        check(f"l10.s5 table {row[0]}", close(cellf(row[2]), ma3.loc[d], 6e-5) and int(row[3]) == pos.loc[d] and close(cellf(row[4]), ret.loc[d], 6e-7))
    same, lag = (pos * ret).sum(), (pos.shift(1) * ret).sum()
    check("l10.s5 totals 0.0830 -> 0.0002", f"{same:.4f}" == "0.0830" and f"{lag:.4f}" == "0.0002", f"{same} {lag}")
    check("l10.s9 explain totals", f"{lag:.6f}" == "0.000244" and f"{same:.5f}" == "0.08296")
    check("l10.s6", pd.Series(range(30)).rolling(20).mean().notna().sum() == 11)
    code_widget("l10.s7 moving_average", screen("l10-rolling", 7),
                wrong=[("min_periods", "close.rolling(n).mean()", "close.rolling(n, min_periods=1).mean()", 1), ("centred (look-ahead)", "close.rolling(n).mean()", "close.rolling(n, center=True).mean()", 3)],
                alts=[("cumsum", "close.rolling(n).mean()", "(close.cumsum() - close.cumsum().shift(n).fillna(0)).where(close.expanding().count() >= n) / n")])
    check("l10.s8 symptom", abs(vol5.iloc[5] - 0.016) < 1e-3 and abs(vol5.iloc[5] * 252 - 4) < 0.1)
    code_widget("l10.s8 rolling_vol", screen("l10-rolling", 8),
                wrong=[("no annualise", " * np.sqrt(252)", "", 1), ("x252", "np.sqrt(252)", "252", 1), ("price vol", "close.pct_change()", "close", 1), ("ddof 0", "r.rolling(n).std()", "r.rolling(n).std(ddof=0)", 1)],
                probes=[("centred window (look-ahead)", "r.rolling(n).std()", "r.rolling(n, center=True).std()")])
    code_widget("l10.s9 ma_strategy", screen("l10-rolling", 9),
                wrong=[("same-day (look-ahead)", "pos.shift(1) * close.pct_change()", "pos * close.pct_change()", 1), ("labelled on the decision day", "pos.shift(1) * close.pct_change()", "pos * close.pct_change().shift(-1)", 3)],
                probes=[("centred average (look-ahead)", "close.rolling(n).mean()", "close.rolling(n, center=True).mean()"),
                        ("next-day average (look-ahead)", "close.rolling(n).mean()", "close.rolling(n).mean().shift(-1)")])
    q = item("l10-rolling", "q-rolling-list"); s4 = pd.Series([1.0, 2.0, 3.0, 4.0])
    check("l10.q-rolling-list", printed(s4.rolling(2).mean().tolist()) == opt_text(q, "right") and printed(s4.rolling(2, min_periods=1).mean().tolist()) == opt_text(q, "partial"))
    q = item("l10-rolling", "q-annualise")
    key_is("l10.q-annualise", q, 0.015 * math.sqrt(252)); slip_is("l10", q, "times252", 0.015 * 252); slip_is("l10", q, "cal", 0.015 * math.sqrt(365))
    q = item("l10-rolling", "q-min-periods")
    check("l10.q-min-periods", printed(s4.rolling(3, min_periods=1).mean().tolist()) == opt_text(q, "right") and printed(s4.rolling(3).mean().tolist()) == opt_text(q, "nan") and printed(s4.expanding().mean().tolist()) == opt_text(q, "cum"))
    # empirical: sqrt-of-time rule (variances of independent days add); Monte Carlo
    rng = np.random.default_rng(20261201); daily = rng.normal(0.0, 0.015, (20000, 252))
    annual_sd = daily.sum(axis=1).std(ddof=1)
    check("MC: sd of the sum of 252 independent daily returns is sqrt(252) x daily sd, not 252 x", abs(annual_sd / (0.015 * math.sqrt(252)) - 1) < 0.03 and annual_sd < 0.015 * 252 / 10, str(annual_sd))
    # empirical: a moving average lags (it cannot lead a turn): correlation of MA changes with lagged price changes
    w = rng.normal(0, 1, 20000).cumsum(); ws = pd.Series(w); dma = ws.rolling(3).mean().diff(); dp = ws.diff()
    check("MC: 3-day mean change is uncorrelated with tomorrow's price change, correlated with past ones", abs(dma.corr(dp.shift(-1))) < 0.03 and dma.corr(dp.shift(1)) > 0.4)
    # empirical: same-day signal flatters a backtest on a driftless random walk; lagged signal does not
    tot_same, tot_lag = [], []
    for k in range(300):
        p = pd.Series(100 * np.exp(rng.normal(0, 0.01, 250).cumsum())); rr = p.pct_change(); ps = (p > p.rolling(20).mean()).astype(int)
        tot_same.append((ps * rr).sum()); tot_lag.append((ps.shift(1) * rr).sum())
    check("MC: same-day MA signal earns a spurious positive total on a random walk; shifted signal earns about zero",
          np.mean(tot_same) > 0.2 and abs(np.mean(tot_lag)) < 4 * np.std(tot_lag) / math.sqrt(300), f"{np.mean(tot_same):.3f} {np.mean(tot_lag):.3f}")

    # ---- l11
    df = pd.DataFrame({"close": ME_C, "volume": ME_V}, index=ME_D)
    check("l11.s0", df["close"].resample("ME").last().tolist() == [12.05, 12.25, 12.66])
    lab = [d.strftime("%Y-%m-%d") for d in df.resample("ME").last().index]
    check("l11.s1 labels and day names", lab == ["2024-01-31", "2024-02-29", "2024-03-31"] and pd.Timestamp("2024-03-31").day_name() == "Sunday" and pd.Timestamp("2024-03-29").day_name() == "Friday")
    check("l11.s1 caption volumes", df["volume"].resample("ME").sum().tolist() == [34400, 63000, 50900])
    vol = df["volume"].resample("ME").sum(); s = screen("l11-daily-to-monthly", 2)
    check("l11.s2 code runs and prints 63000", printed(vol.loc["2024-02"].iloc[0]) == "63000")
    key_is("l11.s2", s, vol.loc["2024-02"].iloc[0]); slip_is("l11.s2", s, "last", 15200); slip_is("l11.s2", s, "mean", df["volume"].loc["2024-02"].mean()); slip_is("l11.s2", s, "all", df["volume"].sum())
    m = df["close"].resample("ME").mean(); s = screen("l11-daily-to-monthly", 4)
    check("l11.s4 colleague 0.0124, means 12.135 / 12.285", f"{m.pct_change().iloc[1]:.4f}" == "0.0124" and close(m.iloc[0], 12.135) and close(m.iloc[1], 12.285))
    key_is("l11.s4", s, 12.25 / 12.05 - 1); slip_is("l11.s4", s, "mean", m.pct_change().iloc[1]); slip_is("l11.s4", s, "first", 12.18 / 12.05 - 1); slip_is("l11.s4", s, "back", 12.05 / 12.25 - 1)
    e = pd.Series([10.00, 11.00], index=pd.to_datetime(["2024-01-31", "2024-03-28"])).resample("ME").last()
    check("l11.s5 empty month NaN", len(e) == 3 and np.isnan(e.iloc[1]) and e.iloc[0] == 10.0 and e.iloc[2] == 11.0)
    six = pd.Series(1.0, index=pd.bdate_range("2024-01-02", "2024-06-28")).resample("ME").last()
    check("l11.s6 / q-rows / q-first-nan", len(six) == 6 and six.pct_change().notna().sum() == 5 and six.index[0] == pd.Timestamp("2024-01-31") and six.index[-1] == pd.Timestamp("2024-06-30"))
    shuffled = df.sample(frac=1, random_state=11)
    check("l11.s7 explain 'resample sorts rows into time order'", shuffled["close"].resample("ME").last().tolist() == [12.05, 12.25, 12.66] and shuffled.resample("ME").first()["close"].tolist() == [12.22, 12.18, 12.40])
    # the test-1 feedback line quotes what a learner sees after the starter's own me.round(2)
    seen_mean = df["close"].resample("ME").mean().round(2).tolist(); seen_first = df["close"].resample("ME").first().round(2).tolist()
    fb1 = screen("l11-daily-to-monthly", 7)["feedback"]["byKey"]["test-1"]
    check("l11.s7 fb.test-1 quotes 12.22 for `first`", "12.22" in fb1 and seen_first[0] == 12.22)
    check("l11.s7 fb.test-1 '12.135 or 12.285 means mean': both figures are what the function returns", all(f"{v}" in fb1 for v in seen_mean[:2]),
          f"after the starter's round(2) the learner sees {seen_mean[:2]}, not 12.135 or 12.285")
    code_widget("l11.s7 month_end_closes", screen("l11-daily-to-monthly", 7),
                wrong=[("mean", '.resample("ME").last()', '.resample("ME").mean()', 1), ("first", '.resample("ME").last()', '.resample("ME").first()', 1), ("MS", '"ME"', '"MS"', 2),
                       ("groupby month, no empty bucket", 'df["close"].resample("ME").last()', 'df["close"].sort_index().groupby(pd.Grouper(freq="ME")).last().dropna()', 6)],
                alts=[("sort first", 'df["close"]', 'df.sort_index()["close"]')])
    code_widget("l11.s8 monthly_bars", screen("l11-daily-to-monthly", 8),
                wrong=[("mean close", '"close": "last"', '"close": "mean"', 1), ("high first", '"high": "max"', '"high": "first"', 1), ("volume last", '"volume": "sum"', '"volume": "last"', 1)])
    code_widget("l11.s9 monthly_returns", screen("l11-daily-to-monthly", 9),
                wrong=[("mean", '.resample("ME").last()', '.resample("ME").mean()', 1), ("first", '.resample("ME").last()', '.resample("ME").first()', 1)],
                alts=[("compound daily, drop first month", 'me = close.resample("ME").last()\n    ret = me.pct_change()', 'me = (1 + close.sort_index().pct_change()).resample("ME").prod() - 1\n    ret = me.iloc[1:]')])
    q = item("l11-daily-to-monthly", "q-rows")
    slip_is("l11.q-rows", q, "days", 125)
    q = item("l11-daily-to-monthly", "q-monthly-ret")
    key_is("l11.q-monthly-ret", q, 52 / 50 - 1); slip_is("l11", q, "avg", 51.5 / 50 - 1); slip_is("l11", q, "pct", 4)

    # ---- l12
    t = pd.DataFrame({"ticker": ["BARC", "VOD", "AZN"] * 3, "ret": [-1.2, 0.5, 0.8, 1.5, 0.1, -0.4, 0.6, -0.9, 1.1]})
    gm = t.groupby("ticker")["ret"].mean(); s = screen("l12-split-apply-combine", 1)
    key_is("l12.s1", s, gm["BARC"] / 100); slip_is("l12.s1", s, "all", t["ret"].mean() / 100); slip_is("l12.s1", s, "sum", 0.9 / 100); slip_is("l12.s1", s, "first", -1.2 / 100)
    check("l12.s2", [round(x, 10) for x in gm.tolist()] == [0.5, 0.3, -0.1] and list(gm.index) == ["AZN", "BARC", "VOD"] and f"{t['ret'].mean():.4f}" == "0.2333"
          and list(t.groupby("ticker", sort=False)["ret"].mean().index) == ["BARC", "VOD", "AZN"] and len(t.groupby("ticker")["ret"].transform("mean")) == 9)
    t2 = t.copy(); t2.loc[4, "ret"] = np.nan; ag = t2.groupby("ticker")["ret"].agg(["mean", "count", "size"]).loc["VOD"]
    check("l12.s3", close(ag["mean"], -0.2) and ag["count"] == 2 and ag["size"] == 3 and f"{-0.4 / 3:.4f}" == "-0.1333")
    wd = pd.Series([0.4, -0.2, 0.6, 0.1, -0.3, -0.8, 0.5, 0.2, 0.3, 0.7], index=pd.bdate_range("2024-03-04", periods=10)); s = screen("l12-split-apply-combine", 4)
    g = wd.groupby(wd.index.day_name()).mean()
    key_is("l12.s4", s, g["Monday"]); slip_is("l12.s4", s, "first", 0.4); slip_is("l12.s4", s, "all", wd.mean()); slip_is("l12.s4", s, "sum", -0.4); slip_is("l12.s4", s, "sign", 0.2)
    check("l12.q-day-order", list(g.index) == ["Friday", "Monday", "Thursday", "Tuesday", "Wednesday"] and list(wd.groupby(wd.index.dayofweek).mean().index) == [0, 1, 2, 3, 4])
    st = pd.DataFrame({"ticker": ["AZN"] * 3 + ["BARC"] * 3 + ["VOD"] * 3, "close": [118.40, 119.35, 118.87, 2.15, 2.18, 2.16, 0.72, 0.71, 0.73]}); s = screen("l12-split-apply-combine", 5)
    st["ret"] = st["close"].pct_change()
    check("l12.s5", printed(round(st.loc[3, "ret"], 4)) == opt_text(s, "right") and printed(round(2.18 / 2.15 - 1, 4)) == opt_text(s, "next"))
    gr = st.groupby("ticker")["close"].pct_change()
    key_is("l12.s6", screen("l12-split-apply-combine", 6), gr.isna().sum()); check("l12.s6 0.0140", f"{gr.iloc[4]:.4f}" == "0.0140")
    code_widget("l12.s8 mean_by_ticker", screen("l12-split-apply-combine", 8),
                wrong=[("ungrouped returns", 'df.groupby("ticker")["close"].pct_change()', 'df.sort_values(["ticker", "date"])["close"].pct_change()', 1), ("no date sort", '    df = df.sort_values("date")\n', "", 2)],
                alts=[("apply", '    ret = df.groupby("ticker")["close"].pct_change()\n    means = ret.groupby(df["ticker"]).mean()', '    means = df.groupby("ticker")["close"].apply(lambda s: s.pct_change().mean())')])
    b = np.array([-0.012, 0.015, 0.006])
    check("l12.s9 pop sd symptom 0.011225", f"{b.std():.6f}" == "0.011225" and f"{b.std(ddof=1):.6f}" == "0.013748")
    code_widget("l12.s9 ticker_summary", screen("l12-split-apply-combine", 9),
                wrong=[("size", 'days="count"', 'days="size"', 3), ("pop sd", 'vol="std"', "vol=lambda x: x.std(ddof=0)", 1), ("var", 'vol="std"', 'vol="var"', 1)])
    code_widget("l12.s10 weekday_means", screen("l12-split-apply-combine", 10),
                wrong=[("no sort", "close.sort_index().pct_change()", "close.pct_change()", 4), ("no reindex", "means.reindex(DAYS)", "means", 2)],
                alts=[("dayofweek", "    means = r.groupby(r.index.day_name()).mean()", "    means = r.groupby(r.index.dayofweek).mean()\n    means.index = [DAYS[i] for i in means.index]")],
                probes=[("previous day's weekday", "r.groupby(r.index.day_name()).mean()", "r.shift(-1).groupby(r.index.day_name()).mean()")])
    check("l12.s10 explain: 4 returns per weekday", pd.Series(1.0, index=pd.bdate_range("2024-04-05", periods=21)).iloc[1:].groupby(lambda d: d.day_name()).size().tolist() == [4] * 5)
    tq = pd.DataFrame({"ticker": ["VOD", "BARC", "VOD"], "qty": [300, 150, -100]})
    check("l12.q-group-sum", printed(tq.groupby("ticker")["qty"].sum().tolist()) == opt_text(item("l12-split-apply-combine", "q-group-sum"), "right"))

    # ---- l13
    ny = pd.DataFrame({"date": pd.to_datetime(["2024-03-26", "2024-03-27", "2024-03-28", "2024-04-01", "2024-04-02", "2024-04-03"]), "close": [38.40, 38.95, 39.10, 38.70, 39.25, 39.60]})
    lon = pd.DataFrame({"date": pd.to_datetime(["2024-03-26", "2024-03-27", "2024-03-28", "2024-04-02", "2024-04-03"]), "close": [12.62, 12.70, 12.66, 12.80, 12.74]})
    s = screen("l13-joining-on-dates", 0)
    key_is("l13.s0", s, len(set(ny["date"]) & set(lon["date"]))); slip_is("l13.s0", s, "ny", len(ny)); slip_is("l13.s0", s, "both", len(ny) + len(lon))
    left = pd.merge(ny, lon, on="date", how="left")
    check("l13.s1", len(pd.merge(ny, lon, on="date")) == 5 and len(left) == 6 and np.isnan(left["close_y"].iloc[3]))
    mm = pd.merge(ny, lon, on="date", suffixes=("_ny", "_lon")); s = screen("l13-joining-on-dates", 2)
    key_is("l13.s2", s, mm["close_lon"].iloc[3]); slip_is("l13.s2", s, "ny", mm["close_ny"].iloc[3]); slip_is("l13.s2", s, "prev", mm["close_lon"].iloc[2])
    ratio = ny.set_index("date")["close"] / lon.set_index("date")["close"]
    check("l13.s3", f"{len(ratio)} {ratio.isna().sum()}" == opt_text(screen("l13-joining-on-dates", 3), "right"))
    long = pd.concat([ny.assign(ticker="NY"), lon.assign(ticker="LON")], ignore_index=True)
    wide = long.pivot(index="date", columns="ticker", values="close")
    check("l13.s4", wide.shape == (6, 2) and wide.isna().sum().sum() == 1)
    tr = pd.DataFrame({"date": pd.to_datetime(["2024-03-27", "2024-03-28", "2024-04-02"]), "qty": [500, -200, 300]})
    prc = pd.DataFrame({"date": pd.to_datetime(["2024-03-26", "2024-03-27", "2024-04-02", "2024-04-03"]), "close": [12.62, 12.70, 12.80, 12.74]})
    s = screen("l13-joining-on-dates", 5)
    key_is("l13.s5", s, len(pd.merge(tr, prc, on="date"))); slip_is("l13.s5", s, "three", len(pd.merge(tr, prc, on="date", how="left"))); slip_is("l13.s5", s, "four", len(prc))
    check("l13.s5 '200 shares longer'", pd.merge(tr, prc, on="date")["qty"].sum() - tr["qty"].sum() == 200)
    pts = np.array(screen("l13-joining-on-dates", 6)["canvas"]["params"]["points"])
    check("l13.s6 corr 0.97", printed(round(pd.Series(pts[:, 0]).corr(pd.Series(pts[:, 1])), 2)) == opt_text(screen("l13-joining-on-dates", 6), "right"))
    code_widget("l13.s8 trade_values", screen("l13-joining-on-dates", 8),
                wrong=[("date only", 'on=["date", "ticker"]', 'on="date"', 1), ("inner", ', how="left"', "", 2), ("outer", 'how="left"', 'how="outer"', 1)],
                alts=[("method form", 'pd.merge(trades, prices, on=["date", "ticker"], how="left")', 'trades.merge(prices, how="left")')],
                probes=[("prices on the left, right join", 'pd.merge(trades, prices, on=["date", "ticker"], how="left")', 'pd.merge(prices, trades, on=["date", "ticker"], how="inner")')])
    code_widget("l13.s9 aligned_closes", screen("l13-joining-on-dates", 9),
                alts=[("unstack", 'long.pivot(index="date", columns="ticker", values="close")', 'long.set_index(["date", "ticker"])["close"].unstack()'),
                      ("pivot_table", 'long.pivot(index="date", columns="ticker", values="close")', 'long.pivot_table(index="date", columns="ticker", values="close")')])
    node = screen("l13-joining-on-dates", 10)
    ns = {"pd": pd}; exec(W(node)["tests"][0]["setup"], ns); lg = ns["long"]; wd3 = lg.pivot(index="date", columns="ticker", values="close")
    check("l13.s10 fb.test-1 0.6886 = correlation of closes", f"{wd3.corr().loc['AZN', 'BARC']:.4f}" == "0.6886", f"{wd3.corr().loc['AZN', 'BARC']:.4f}")
    reb = (wd3 / wd3.iloc[0] * 100).round(2)
    for sr, tk in zip(node["canvas"]["params"]["series"], ["AZN", "BARC", "XYZ"]):
        check(f"l13.s10 rebased chart {tk}", np.allclose(sr["values"], reb[tk]))
    code_widget("l13.s10 return_corr", node,
                wrong=[("closes", "rets = wide.pct_change()", "rets = wide", 1)],
                probes=[("price changes in pounds, not returns", "wide.pct_change()", "wide.diff()"), ("log returns", "wide.pct_change()", "__import__('numpy').log(wide).diff()")])
    # empirical: levels of two independent trending series look correlated; their returns do not (Granger and Newbold 1974)
    rng = np.random.default_rng(13); lev, rt = [], []
    for k in range(400):
        x = pd.Series(100 * np.exp((0.0005 + rng.normal(0, 0.01, 500)).cumsum())); y = pd.Series(100 * np.exp((0.0005 + rng.normal(0, 0.01, 500)).cumsum()))
        lev.append(abs(x.corr(y))); rt.append(abs(x.pct_change().corr(y.pct_change())))
    check("MC: independent random walks: |corr| of levels is large, |corr| of returns is near 0", np.mean(lev) > 0.35 and np.mean(rt) < 0.06, f"{np.mean(lev):.2f} {np.mean(rt):.3f}")
    check("l13.q-suffix", printed(list(pd.merge(ny, lon, on="date").columns)) == opt_text(item("l13-joining-on-dates", "q-suffix"), "right"))
    ja = pd.DataFrame({"date": pd.to_datetime(["2024-07-01", "2024-07-02", "2024-07-03", "2024-07-04"]), "a": 1}); jb = pd.DataFrame({"date": pd.to_datetime(["2024-07-02", "2024-07-03", "2024-07-04", "2024-07-05"]), "b": 1})
    q = item("l13-joining-on-dates", "q-outer")
    key_is("l13.q-outer", q, len(pd.merge(ja, jb, on="date", how="outer"))); slip_is("l13", q, "inner", len(pd.merge(ja, jb, on="date"))); slip_is("l13", q, "sum", len(ja) + len(jb))

    # ---- review-3
    q = item("review-3", "r-shift-up"); s3 = pd.Series([20.00, 21.00, 23.10])
    check("r3.shift-up", printed(s3.shift(-1).tolist()) == opt_text(q, "right") and printed(s3.shift(1).tolist()) == opt_text(q, "down"))
    q = item("review-3", "r-compound"); r2 = pd.Series([0.20, -0.20])
    check("r3.compound prints -0.04", printed(round((1 + r2).prod() - 1, 4)) == "-0.04")
    key_is("r3.compound", q, (1 + r2).prod() - 1); slip_is("r3", q, "sum", r2.sum()); slip_is("r3", q, "prod", (1 + r2).prod()); slip_is("r3", q, "sign", 1 - (1 + r2).prod())
    q = item("review-3", "r-roll4"); s5 = pd.Series([10.0, 12.0, 11.0, 13.0, 14.0])
    key_is("r3.roll4", q, s5.rolling(4).mean().iloc[-1]); slip_is("r3", q, "all", s5.mean()); slip_is("r3", q, "first", s5.rolling(4).mean().iloc[3]); slip_is("r3", q, "three", s5.iloc[-3:].mean())
    check("r3.vol-nan", pd.Series(np.linspace(100, 120, 252)).pct_change().rolling(20).std().isna().sum() == 20)
    feb = pd.Series([99.0, 100.00, 98.00, 103.00, 104.50], index=pd.to_datetime(["2024-01-30", "2024-01-31", "2024-02-01", "2024-02-15", "2024-02-29"])); q = item("review-3", "r-feb-return")
    key_is("r3.feb-return", q, round(feb.resample("ME").last().pct_change().loc["2024-02"].iloc[0], 3)); slip_is("r3", q, "mean", feb.loc["2024-02"].mean() / 100 - 1); slip_is("r3", q, "first", 98 / 100 - 1)
    check("r3.feb-return 101.83", f"{feb.loc['2024-02'].mean():.2f}" == "101.83")
    il = pd.DataFrame({"ticker": ["AZN", "BARC"] * 10, "close": np.arange(20.0) + 1}); il["ret"] = il["close"].pct_change()
    check("r3.interleaved", il["ret"].notna().sum() == 19 and (il["ticker"] == il["ticker"].shift(1)).sum() == 0)
    a = pd.Series(1.0, index=pd.to_datetime(["2024-07-01", "2024-07-02", "2024-07-03"])); b = pd.Series(1.0, index=pd.to_datetime(["2024-07-02", "2024-07-03", "2024-07-04"])); qq = a / b
    check("r3.align", f"{len(qq)} {qq.isna().sum()}" == opt_text(item("review-3", "r-align"), "right"))
    base = pd.Series(np.arange(10.0)); bumped = base.copy(); bumped.iloc[7] = 99.0
    check("r3.centred looks ahead by two rows; plain window does not", base.rolling(5, center=True).mean().iloc[5] != bumped.rolling(5, center=True).mean().iloc[5] and base.rolling(5).mean().iloc[5] == bumped.rolling(5).mean().iloc[5]
          and base.rolling(5, center=True).mean().iloc[4] == bumped.rolling(5, center=True).mean().iloc[4])
    em = pd.Series([1.0, 2.0], index=pd.to_datetime(["2024-04-30", "2024-06-03"])).resample("ME").last()
    key_is("r3.empty-month", item("review-3", "r-empty-month"), len(em))

    # ---- homework-3
    node = item("homework-3", "h-monthly-report")
    code_widget("h3 factsheet", node,
                wrong=[("mean", '.resample("ME").last()', '.resample("ME").mean()', 1)],
                probes=[("no sort before the daily returns", "    close = close.sort_index()\n", "")])
    by = node["feedback"]["byKey"]
    ff = first_fail(W(node), W(node)["solution"].replace("    close = close.sort_index()\n", ""))
    check("h3 factsheet fb.test-3 'newest first ... sort first' is reached by the missing sort", ff == 3, f"missing sort first fails test {ff}")
    code_widget("h3 book_pnl", item("homework-3", "h-book-pnl"),
                wrong=[("unshifted holdings (look-ahead)", "held.shift(1) * px.diff()", "held * px.diff()", 1), ("no cumsum", ".fillna(0).cumsum()", ".fillna(0)", 1), ("returns not changes", "px.diff()", "px.pct_change()", 1)],
                alts=[("groupby unstack", 'trades.pivot_table(index="date", columns="ticker", values="qty", aggfunc="sum")', 'trades.groupby(["date", "ticker"])["qty"].sum().unstack()')])
    check("h3 book_pnl figures", [round(v, 2) for v in (10 * 1.71 + 1000 * 0.01, 10 * 1.89 + 1000 * 0.02, 1000 * -0.01, 1500 * -0.01, 1500 * 0.03)] == [27.1, 38.9, -10.0, -15.0, 45.0])
    code_widget("h3 best_month", item("homework-3", "h-best-month"),
                wrong=[("mean", '.resample("ME").last()', '.resample("ME").mean()', 3), ("idxmin", None, W(item("homework-3", "h-best-month"))["solution"].replace("idxmax", "idxmin"), 1)])
    wk = pd.Series([50.00, 50.50, 51.00, 50.80, 51.20, 51.50, 51.00, 52.00, 52.40, 52.53], index=pd.bdate_range("2024-07-01", periods=10)); q = item("homework-3", "h-weekly")
    check("h3.weekly prints 0.026", printed(round(wk.resample("W-FRI").last().pct_change().iloc[1], 4)) == "0.026" and pd.Timestamp("2024-07-01").day_name() == "Monday")
    key_is("h3.weekly", q, wk.resample("W-FRI").last().pct_change().iloc[1]); slip_is("h3", q, "first", 52.53 / 50 - 1); slip_is("h3", q, "mean", wk.resample("W-FRI").mean().pct_change().iloc[1])
    check("h3.weekly means 50.70 / 51.886", [round(v, 3) for v in wk.resample("W-FRI").mean()] == [50.7, 51.886])
    t3 = pd.DataFrame({"date": pd.to_datetime(["2024-03-27", "2024-03-28", "2024-04-02"]), "qty": [500, -200, 300]})
    p4 = pd.DataFrame({"date": pd.to_datetime(["2024-03-27", "2024-03-28", "2024-03-28", "2024-04-02"]), "close": [12.70, 12.66, 12.68, 12.80]})
    v = pd.merge(t3, p4, on="date"); q = item("homework-3", "h-dup-key")
    key_is("h3.dup-key", q, len(v)); slip_is("h3", q, "three", len(t3))
    v2 = pd.merge(t3, p4.drop_duplicates("date", keep="last"), on="date")
    check("h3.dup-key £5,122 vs £7,654", close((v["qty"] * v["close"]).sum(), 5122.0, 1e-6) and close((v2["qty"] * v2["close"]).sum(), 7654.0, 1e-6))
    dg = pd.DataFrame({"ticker": ["A", "B", "A", "B", "A", "B"], "ret": [0.02, 0.01, None, -0.03, -0.01, 0.05]}); q = item("homework-3", "h-group-nan")
    check("h3.group-nan prints 0.005", printed(dg.groupby("ticker")["ret"].mean()["A"]) == "0.005", printed(dg.groupby("ticker")["ret"].mean()["A"]))
    key_is("h3.group-nan", q, dg.groupby("ticker")["ret"].mean()["A"]); slip_is("h3", q, "zero", 0.01 / 3)
    check("h3.backtest (c)", f"{(0.01 + 0.02 - 0.01) / 3:.6f}" == "0.006667" and f"{1.01 * 1.02 * 0.99 - 1:.6f}" == "0.019898")
    st = pd.Series([np.nan, 0.01, 0.02, -0.01], index=pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"]))
    check("h3.backtest (d) prod skips NaN", close(((1 + st).resample("ME").prod() - 1).iloc[0], 0.019898, 1e-6))
    nfirst = pd.Series(np.arange(30.0)[::-1]); bump = nfirst.copy(); bump.iloc[0] = 999.0   # row 0 is the newest day
    check("h3.backtest (a) rolling on a newest-first frame averages later days", nfirst.rolling(20).mean().iloc[25] == bump.rolling(20).mean().iloc[25] and nfirst.rolling(20).mean().iloc[19] != bump.rolling(20).mean().iloc[19])
    node = item("homework-3", "h-trend-shares")
    code_widget("h3 trend_returns", node,
                wrong=[("same-day position (look-ahead)", 'held = pos.groupby(s["ticker"]).shift(1)', "held = pos", 1), ("ungrouped shift", 'pos.groupby(s["ticker"]).shift(1)', "pos.shift(1)", 1),
                       ("no date sort", 's = df.sort_values("date")', "s = df", 3), ("swapped windows", "c.rolling(fast).mean())\n    w = g.transform(lambda c: c.rolling(slow).mean())", "c.rolling(slow).mean())\n    w = g.transform(lambda c: c.rolling(fast).mean())", 1),
                       ("centred slow window (look-ahead)", "c.rolling(slow).mean()", "c.rolling(slow, center=True).mean()", 1)],
                probes=[("forward return on the decision row", "return (held * ret).reindex(df.index)", 'return (pos * ret.groupby(s["ticker"]).shift(-1)).reindex(df.index)')],
                alts=[("returns from the wide table, gaps carried forward (same own-row returns)", 'ret = g.pct_change()', 'ret = s.pivot(index="date", columns="ticker", values="close").ffill().pct_change().stack().reindex(pd.MultiIndex.from_frame(s[["date", "ticker"]])).set_axis(s.index)')])
    k = pd.Series([40, 41, 44, 43, 42, 45, 41, 43, 46], dtype=float); f2, s4 = k.rolling(2).mean(), k.rolling(4).mean()
    check("h3 trend fb.test-1: first held after 5 Sept (row 3); averages equal on 6 Sept (row 4)", list((f2 > s4).astype(int)[:5]) == [0, 0, 0, 1, 0] and f2.iloc[4] == s4.iloc[4])


def error_types():
    # the exception a byKey line names is the one the mistake raises
    lg = pd.DataFrame({"date": pd.to_datetime(["2024-06-03", "2024-06-03"]), "ticker": ["A", "B"], "close": [1.0, 2.0]})
    check("pivot by position raises TypeError (l13.s9, l13.s10, h3 best_month test-1 lines)", raises(lambda: lg.pivot("date", "ticker", "close"), TypeError))
    check("normal(0.0, s, a, b) raises TypeError (h1 final_prices test-1 line)", raises(lambda: np.random.default_rng(1).normal(0.0, 0.01, 3, 5), TypeError))
    check("read_csv(text) raises FileNotFoundError (l6.s8 test-1 line)", raises(lambda: pd.read_csv("date,close\n2024-03-05,12.31\n", index_col="date"), FileNotFoundError))
    check("ret.groupby('ticker') on a Series raises KeyError (l12.s8 test-1 line)", raises(lambda: pd.Series([1.0, 2.0]).groupby("ticker").mean(), KeyError))
    def unquoted():
        return lg.groupby("ticker")["close"].agg(mean=mean)  # noqa: F821
    check("unquoted rule raises NameError (l11.s8, l12.s9 test-1 lines)", raises(unquoted, NameError))
    check("ret.min().strftime raises (h2 risk_summary test-1 line)", raises(lambda: pd.Series([0.1]).min().strftime("%Y"), AttributeError))


def remaining():
    # the short slips: each is the count its line names
    q = item("l1-not-lists", "q-how-many"); slip_is("l1.q-how-many", q, "same", 250); slip_is("l1.q-how-many", q, "extra", 250 + 1)
    q = item("l3-masks", "q-count"); slip_is("l3.q-count", q, "len", len(np.array([3, -1, 4, -1, 5])))
    q = item("review-1", "r-axis-count"); slip_is("r1.axis-count", q, "axis0", np.zeros((252, 5)).std(axis=0, ddof=1).size); slip_is("r1.axis-count", q, "one", np.zeros((252, 5)).std(ddof=1).size)
    df = frame5()
    q = item("l5-columns-with-labels", "q-iloc-slice"); slip_is("l5.q-iloc-slice", q, "inclusive", len(df.loc["2024-03-05":"2024-03-07"]))
    q = item("l7-gaps", "q-count"); slip_is("l7.q-count", q, "len", len(pd.Series([12.55, None, 12.62])))
    q = item("l8-new-columns", "q-assign"); d1 = df[["close"]]; out = d1.assign(ret=d1["close"].pct_change())
    key_is("l8.q-assign", q, len(d1.columns)); slip_is("l8.q-assign", q, "changed", len(out.columns))
    c = pd.Series(C5); s = screen("l9-returns-with-shift", 1)
    slip_is("l9.s1", s, "none", c.shift(2).dropna().isna().sum()); slip_is("l9.s1", s, "three", c.shift(2).notna().sum())
    px = pd.Series(C12); s = screen("l10-rolling", 2)
    slip_is("l10.s2", s, "five", 5); slip_is("l10.s2", s, "zero", px.rolling(5, min_periods=1).mean().isna().sum())
    six = pd.Series(1.0, index=pd.bdate_range("2024-01-02", "2024-06-28")).resample("ME").last(); q = item("l11-daily-to-monthly", "q-rows")
    key_is("l11.q-rows", q, len(six)); slip_is("l11.q-rows", q, "five", six.pct_change().notna().sum())
    st = pd.DataFrame({"ticker": ["AZN"] * 3 + ["BARC"] * 3 + ["VOD"] * 3, "close": [118.40, 119.35, 118.87, 2.15, 2.18, 2.16, 0.72, 0.71, 0.73]}); s = screen("l12-split-apply-combine", 6)
    slip_is("l12.s6", s, "one", st["close"].pct_change().isna().sum()); slip_is("l12.s6", s, "zero", 0)
    slip_is("l13.s0", screen("l13-joining-on-dates", 0), "four", 5 - 1)
    slip_is("l13.q-outer", item("l13-joining-on-dates", "q-outer"), "four", 4)
    il = pd.DataFrame({"ticker": ["AZN", "BARC"] * 10, "close": np.arange(20.0) + 1}); q = item("review-3", "r-interleaved")
    key_is("r3.interleaved", q, (il["ticker"] == il["ticker"].shift(1)).sum()); slip_is("r3.interleaved", q, "half", 19 // 2); slip_is("r3.interleaved", q, "all", il["close"].pct_change().notna().sum())
    slip_is("r3.empty-month", item("review-3", "r-empty-month"), "two", 2)
    slip_is("h3.dup-key", item("homework-3", "h-dup-key"), "five", 3 + 2)


def coverage():
    # every numeric key and every numeric slip in the 19 files has a recompute above
    missing = []
    for name in sorted(os.listdir(ROOT)):
        if name == "course.json" or not name.endswith(".json"):
            continue
        d = F(name[:-5])
        for key in ("screens", "quiz", "items"):
            for i, it in enumerate(d.get(key, [])):
                w = it.get("widget") or {}
                if w.get("kind") != "numeric":
                    continue
                for wid in ["answer"] + [x["id"] for x in w.get("wrong", [])]:
                    if (id(w), wid) not in COVER:
                        missing.append(f"{name}:{key}[{i}].{wid}")
    check("coverage: every numeric key and slip recomputed", not missing, " ".join(missing))


def pointers():
    # lesson pointers ("last lesson", "lesson 5") against the level map
    import re
    hits = []
    for name in sorted(os.listdir(ROOT)):
        if name == "course.json" or not name.endswith(".json"):
            continue
        txt = open(os.path.join(ROOT, name)).read()
        for mm in re.finditer(r"(last lesson|previous lesson|next lesson|earlier lesson|[Ll]esson \d+|[Ll]evel \d+|last level)", txt):
            hits.append((name, mm.group(0)))
    check("lesson pointers: none to verify in levels 1 to 3", len(hits) == 0, str(hits))


if __name__ == "__main__":
    for fn in (level1, level2, level3, remaining, error_types, coverage, pointers):
        try:
            fn()
        except Exception as e:  # a crash is a script bug, not a finding
            import traceback
            traceback.print_exc()
            FAILS.append(f"CRASH in {fn.__name__}: {e!r}")
    if os.environ.get("ZQ_DUMP_PROGRAMS"):
        json.dump(PROGRAMS, open(os.environ["ZQ_DUMP_PROGRAMS"], "w"))
    print(f"{N[0]} checks, {len(FAILS)} failing")
    sys.exit(1 if FAILS else 0)
