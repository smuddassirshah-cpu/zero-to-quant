#!/usr/bin/env python3
"""Concept audit, round 2 (blind): least-squares levels 1 to 3.

Recomputes every key, slip and printed figure the ledger cites, and runs the Monte Carlo
check for the one empirical claim (l11 quiz: trend R^2 of a random walk). Reads the content
files, so a changed key is re-tested. Exits 0 when every check passes. A check that fails
because the content is wrong stays failing and is a finding (see the audit file).

Run from the repository root with the venv Python:
    python docs/reports/least-squares-L1-3-concepts-r2.py
"""
import ast
import itertools
import json
import math
import os
import sys

import numpy as np
import sympy as sp

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CDIR = os.path.join(ROOT, "app", "content", "courses", "least-squares")
FAILS = []
N = 0


def load(name):
    with open(os.path.join(CDIR, name + ".json"), encoding="utf8") as f:
        return json.load(f)


def chk(label, cond, note=""):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print(f"FAIL {label} {note}")


def close(a, b, tol=1e-9):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    return a.shape == b.shape and bool(np.all(np.abs(a - b) <= tol))


def wrongs(w):
    return {x["id"]: x.get("value", x.get("tex")) for x in w.get("wrong", [])}


def cells(w):
    """Editable answers of a table widget, row by row."""
    return [[c["answer"] for c in r if isinstance(c, dict) and c.get("edit")] for r in w["rows"]]


def ls(A, b):
    return np.linalg.lstsq(np.asarray(A, float), np.asarray(b, float), rcond=None)[0]


def line_fit(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    A = np.column_stack([np.ones(len(x)), x])
    c = ls(A, y)
    e = y - A @ c
    d = y - y.mean()
    return c, e, 1 - e @ e / (d @ d)


L = {k: load(k) for k in [
    "l1-perpendicular", "l2-four-subspaces", "l3-orthonormal", "l4-straightening",
    "l5-dropping-a-perpendicular", "l6-projection-matrix", "l7-error-perpendicular", "l8-qr",
    "l9-line-misses", "l10-normal-equations", "l11-fitting-a-line", "l12-beta-by-hand",
    "review-1", "review-2", "review-3", "homework-1", "homework-2", "homework-3",
    "problems-1", "problems-2", "problems-3", "fluency-l11-fitting-a-line"]}

# ---------------------------------------------------------------- l1
S = L["l1-perpendicular"]["screens"]
u = np.array([2.0, 1.0])
# C1.1 caption expression: dot and angle
v = np.array([-1.0, 2.0])
chk("C1.1", u @ v == 0 and abs(math.degrees(math.acos(u @ v / (np.linalg.norm(u) * np.linalg.norm(v)))) - 90) < 1e-9)
# C1.2 every snapped zero of u.v in the canvas domain is a multiple of (-1, 2)
p = S[1]["canvas"]["params"]
zs = [(x, y) for x in np.arange(p["x"][0], p["x"][1] + 0.01, p["snap"]) for y in np.arange(p["y"][0], p["y"][1] + 0.01, p["snap"])
      if 2 * x + y == 0 and (x, y) != (0, 0)]
chk("C1.2", len(zs) >= 2 and all(abs(x * 2 - y * -1) < 1e-12 for x, y in zs))
chk("C1 s2 target", S[2]["widget"]["points"][0]["target"] == [-2, 4] and u @ [-2, 4] == 0)
chk("C1 s2 slips", u @ [-2, -1] == -5 and u @ [-2, 1] == -3)
w = S[3]["widget"]
chk("C1 s3", w["answer"] == 25 and wrongs(w) == {"length": 5, "add-lengths": 45} and abs((5 ** 0.5 + 20 ** 0.5) ** 2 - 45) < 1e-9)
w = S[4]["widget"]
uw = u + [1, 3]
chk("C1 s4", w["answer"] == uw @ uw - 15 == 10 and wrongs(w) == {"pythag": 0, "once": u @ [1, 3]})
a, b1, b2 = np.array([1, 2, -1]), np.array([2, -1, 0]), np.array([1, 0, 1])
chk("C1 s5", cells(S[5]["widget"]) == [[a @ b1], [a @ b2], [a @ (3 * b1 - 2 * b2)]] and list(3 * b1 - 2 * b2) == [4, -3, -2])
w = S[9]["widget"]
x = -(100000 * 1.2 - 60000 * 0.5) / 1.5
chk("C1 s9", w["answer"] == x == -60000 and wrongs(w) == {"sign": 60000, "no-beta": -90000, "ignored-b": -120000 / 1.5})
Q = L["l1-perpendicular"]["quiz"]
chk("C1 quiz0", [np.dot([1, 2, 2], t) for t in ([2, -1, 0], [-1, -2, -2], [2, 2, -1], [2, 0, 1])] == [0, -9, 4, 4])
chk("C1 quiz2", Q[2]["widget"]["answer"] == 13 and wrongs(Q[2]["widget"]) == {"subtract": 7, "add": 17, "square": 169})
m, g = np.array([1.2, 0.8, 1.0]), np.array([1, -1, 0])
chk("C1 quiz3", abs(m @ [1, 1, -2]) < 1e-12 and g @ [1, 1, -2] == 0 and abs(m @ [2, -3, 0]) < 1e-12 and g @ [2, -3, 0] == 5
    and abs(m @ [1, -1, 0] - 0.4) < 1e-12 and g @ [1, -1, 0] == 2 and g @ [1, 1, 2] == 0 and abs(m @ [1, 1, 2] - 4) < 1e-12)

# ---------------------------------------------------------------- l2
S = L["l2-four-subspaces"]["screens"]
pts = {q["id"]: (q["x"], q["y"]) for q in S[1]["canvas"]["params"]["points"]}
# C2.1
chk("C2.1", sorted(k for k, (x, y) in pts.items() if x + 2 * y == 0) == sorted(S[1]["widget"]["answer"]) and pts["R"][0] + 2 * pts["R"][1] == 10 and pts["T"][0] + 2 * pts["T"][1] == -3)
A = np.array([[1, 1, 2], [0, 1, 3]])
xn = np.array([cells(S[2]["widget"])[0][0], cells(S[2]["widget"])[1][0], 1])
chk("C2.2", list(A @ xn) == [0, 0] and list(xn) == [1, -3, 1])
y = 3 * A[0] + 5 * A[1]
chk("C2.3", list(y) == [3, 8, 21] and y @ xn == 0)
w = S[4]["widget"]
chk("C2 s4", w["answer"] == 5 - 2 and wrongs(w) == {"used-m": 1, "rank": 2, "n": 5})
t5 = np.array(S[5]["widget"]["points"][0]["target"])
A2 = np.array([[1, 3], [2, 6]])
chk("C2 s5", list(A2.T @ t5) == [0, 0] and list(A2.T @ [-2, -4]) == [-10, -30])
E = np.array([[1.2, 0.8, 1.0], [1, -1, 0]])
w = S[9]["widget"]
chk("C2.4", close(E @ [2, 2, w["answer"]], [0, 0]) and w["answer"] == -4 and wrongs(w) == {"sign": 4, "one-stock": -2.4} and np.linalg.matrix_rank(E) == 2)
Q = L["l2-four-subspaces"]["quiz"]
chk("C2 quiz", [np.dot([1, 2, 3], t) for t in ([3, 0, -1], [1, 2, 3], [2, -1, 1], [-1, -2, -3])] == [0, 14, 3, -14] and Q[2]["widget"]["answer"] == 5)

# ---------------------------------------------------------------- l3
S = L["l3-orthonormal"]["screens"]
Qm = np.array([[0.6, -0.8], [0.8, 0.6]])
# C3.1
chk("C3.1", close(Qm.T @ Qm, np.eye(2)) and close(Qm @ Qm.T, np.eye(2)) and abs(np.linalg.det(Qm) - 1) < 1e-12)
chk("C3 s2", close(Qm.T @ [5, 5], [c[0] for c in cells(S[2]["widget"])]))
chk("C3 s3", close(Qm @ [3, 4], [-1.4, 4.8]) and S[3]["widget"]["answer"] == 5 and wrongs(S[3]["widget"]) == {"add": 7, "no-root": 25})
# C3.2
mats = {mm["id"]: np.array(mm["rows"], float) for mm in S[4]["canvas"]["params"]["matrices"]}
orth = sorted(k for k, M in mats.items() if close(M.T @ M, np.eye(len(M))))
chk("C3.2", orth == sorted(o["id"] for o in S[4]["widget"]["options"] if o.get("correct")) and abs(np.linalg.det(mats["S"]) - 1) < 1e-12 and abs(np.linalg.det(mats["T"]) - 1) < 1e-12)
# C3.3
Qt = np.array([[1, 2], [2, 1], [2, -2]]) / 3
chk("C3.3", close(Qt.T @ Qt, np.eye(2)) and close(Qt @ Qt.T * 9, [[5, 4, -2], [4, 5, 2], [-2, 2, 8]]) and abs(S[5]["widget"]["answer"] - 5 / 9) < 1e-3
    and abs(wrongs(S[5]["widget"])["one-column"] - 1 / 9) < 1e-3)
# finding 1 support: a symmetric orthogonal matrix has Q Q = I, so x = Q b solves Q x = b
Ref = np.eye(3) - 2 * np.outer([1, 2, 2], [1, 2, 2]) / 9
chk("F1 reflection", close(Ref.T @ Ref, np.eye(3)) and close(Ref @ Ref, np.eye(3)))
# C3.4
R = np.array([[2.2, 4.6], [-3.8, -3.4], [3.8, 3.4], [-2.2, -4.6]])
Fm = R @ Qm
tab = S[9]["widget"]["rows"]
chk("C3.4 day1", close(Fm[0], cells(S[9]["widget"])[0]) and close(Fm[1:], [[float(r[3]), float(r[4])] for r in tab[1:]]))
chk("C3.4 sums", close(R.sum(0), [0, 0]) and abs(Fm[:, 0] @ Fm[:, 1]) < 1e-9 and close((R ** 2).sum(0), [38.56, 65.44]) and close((Fm ** 2).sum(0), [100, 4]))
ev, evec = np.linalg.eigh(R.T @ R)
chk("C3.4 principal", abs(abs(evec[:, 1] @ [0.6, 0.8]) - 1) < 1e-9)
Q = L["l3-orthonormal"]["quiz"]
chk("C3 quiz0", close(Qm.T @ [2, -1], [0.4, -2.2]) and Q[0]["widget"]["answer"] == -2.2)

# ---------------------------------------------------------------- l4
S = L["l4-straightening"]["screens"]
a1, a2 = np.array([3.0, 4.0]), np.array([2.0, 6.0])
t = a2 @ a1 / (a1 @ a1)
chk("C4 s0-1", S[0]["widget"]["answer"] == t == 1.2 == S[1]["widget"]["answer"] and wrongs(S[1]["widget"]) == {"one-length": 6, "no-divide": 30, "reversed": 0.75})
chk("C4 s2-3", close(a2 - t * a1, S[2]["widget"]["points"][0]["target"]) and close([c[0] for c in cells(S[3]["widget"])], [2, -0.8, 0.6]))
# C4.1
b1, b2, b3 = np.array([1.0, 2, 2]), np.array([3.0, 3, 0]), np.array([5.0, 1, 1])
q1 = b1 / 3
e2 = b2 - (b2 @ q1) * q1
q2 = e2 / np.linalg.norm(e2)
e3 = b3 - (b3 @ q1) * q1 - (b3 @ q2) * q2
chk("C4.1", close(q2 * 3, [2, 1, -2]) and close([c[0] for c in cells(S[4]["widget"])], [b3 @ q1, b3 @ q2, *e3]) and close(e3, [2, -2, 1]))
cls = b3 - (b3 @ b1) / (b1 @ b1) * b1 - (b3 @ b2) / (b2 @ b2) * b2
chk("C4 s5", close(cls, [1, -4, -1]) and cls @ b1 == -9 and (b3 - b1) @ b2 == 9)
c3 = np.array([4.0, 5, 2])
chk("C4 s6", close(c3 - (c3 @ q1) * q1 - (c3 @ q2) * q2, [0, 0, 0]) and abs(c3 @ q1 - 6) < 1e-12 and abs(c3 @ q2 - 3) < 1e-12)
chk("C4 s7", abs(np.linalg.norm(a2 / np.linalg.norm(a2) - (a2 / np.linalg.norm(a2)) @ (a1 / 5) * a1 / 5) - 2 / 40 ** 0.5) < 1e-12)
# C4.2
mk, vl = np.array([2.0, -2, 1, -1]), np.array([2.0, 0, 1, -3])
w = S[9]["widget"]
chk("C4.2", w["answer"] == vl @ mk / (mk @ mk) == 0.8 and abs(wrongs(w)["reversed"] - 8 / 14) < 1e-4 and wrongs(w)["no-divide"] == 8
    and close(vl - 0.8 * mk, [0.4, 1.6, 0.2, -2.2]) and abs((vl - 0.8 * mk) @ mk) < 1e-12)
Q = L["l4-straightening"]["quiz"]
aa = np.array([1.0, 7])
ee = aa - (aa @ [0.6, 0.8]) * np.array([0.6, 0.8])
chk("C4 quiz1", abs(np.linalg.norm(ee) - Q[1]["widget"]["answer"]) < 1e-9 and abs(wrongs(Q[1]["widget"])["no-subtract"] - 50 ** 0.5) < 1e-4)

# ---------------------------------------------------------------- l5
S = L["l5-dropping-a-perpendicular"]["screens"]
a, b = np.array([3.0, 4.0]), np.array([5.0, 10.0])
x = a @ b / (a @ a)
chk("C5 s0", abs(S[0]["widget"]["points"][0]["target"]["x"] - x * 3) < 1e-12 and abs(np.linalg.norm(b - x * a) - 2) < 1e-12
    and abs(np.linalg.norm(b - a) - 6.32) < 0.005 and abs(10 - 20 / 3 - 3.33) < 0.005)
w = S[2]["widget"]
chk("C5 s2", w["answer"] == x and close(list(wrongs(w).values()), [55, 11, 25 / 55, 55 / 125], 2e-3))
chk("C5 s3", close(cells(S[3]["widget"]), [x * a, b - x * a]))
w = S[4]["widget"]
chk("C5 s4", w["answer"] == -1 and close(list(wrongs(w).values()), [1, -5, -5 / 5 ** 0.5, -0.2], 2e-3))
# C5.1
mk, st = np.array([1.0, -2, 2, 0, -1]), np.array([1.4, -2.1, 2.5, -0.4, -1.4])
w = S[8]["widget"]
beta = mk @ st / (mk @ mk)
chk("C5.1 beta", abs(w["answer"] - beta) < 1e-12 and close(list(wrongs(w).values()), [12, 12 / 10 ** 0.5, 12 / (st @ st)], 1e-3) and abs(st @ st - 14.74) < 1e-9
    and abs(mk.sum()) < 1e-12 and abs(st.sum()) < 1e-12)
idio = st - beta * mk
chk("C5.1 idio", close([c[0] for c in cells(S[9]["widget"])], [*idio, 0], 1e-9) and abs(idio @ mk) < 1e-12)
Q = L["l5-dropping-a-perpendicular"]["quiz"]
chk("C5 quiz", abs(Q[2]["widget"]["answer"] - 20 ** 0.5) < 1e-4 and abs(wrongs(Q[2]["widget"])["plen"] - 45 ** 0.5) < 1e-4 and Q[3]["widget"]["answer"] == 1.5
    and close(list(wrongs(Q[3]["widget"]).values()), [9, 9 / 14, 9 / 6 ** 0.5], 1e-4))

# ---------------------------------------------------------------- l6
S = L["l6-projection-matrix"]["screens"]
P = np.outer(a, a) / (a @ a)
chk("C6 line", close(cells(S[1]["widget"]), P.T) and close(P @ b, [c[0] for c in cells(S[2]["widget"])]) and close(cells(S[3]["widget"]), 25 * P)
    and close(cells(S[5]["widget"]), np.eye(2) - P) and close((np.eye(2) - P) @ b, [-1.6, 1.2]) and close(P @ [6.6, 8.8], [6.6, 8.8]))
# C6.1
A = np.array([[1.0, 0], [1, 1], [1, 2]])
G = A.T @ A
PA = A @ np.linalg.inv(G) @ A.T
chk("C6.1", close(cells(S[6]["widget"]), G) and close(np.linalg.inv(G) * 6, [[5, -3], [-3, 3]]) and close(PA * 6, [[5, 2, -1], [2, 2, 2], [-1, 2, 5]])
    and close(PA @ [6, 0, 0], [c[0] for c in cells(S[7]["widget"])]) and close(A.T @ (np.array([6, 0, 0]) - PA @ [6, 0, 0]), [0, 0]))
# C6.2
A3 = np.array([[1.0, -1], [1, 0], [1, 1]])
H = A3 @ np.linalg.inv(A3.T @ A3) @ A3.T
yv = np.array([-1, 1.5, 2.5])
chk("C6.2", close(H, PA) and close(H @ yv, [c[0] for c in cells(S[10]["widget"])]) and close(ls(A3, yv), [1, 1.75]))
# finding 3 support: with dependent columns A^T A has no inverse
chk("F3 dependent", abs(np.linalg.det(np.array([[1.0, 2], [1, 2], [1, 2]]).T @ np.array([[1.0, 2], [1, 2], [1, 2]]))) < 1e-12)

# ---------------------------------------------------------------- l7
S = L["l7-error-perpendicular"]["screens"]
bb, pp = np.array([1.0, 3]), np.array([2.0, 1])
# C7.1 gap is 5 at every snapped P on the line y = x/2
gaps = [((bb - [x, x / 2]) ** 2).sum() - ((np.array([x, x / 2]) - pp) ** 2).sum() for x in np.arange(-2, 7.01, 0.5)]
chk("C7.1", close(gaps, [5] * len(gaps)))
tens = [x for x in np.arange(-2, 7.01, 0.5) if abs(((bb - [x, x / 2]) ** 2).sum() - 10) < 1e-12]
chk("F4 ten at two places", tens == [0.0, 4.0])
e = np.array([6.0, 0, 0]) - PA @ [6, 0, 0]
chk("C7 s2-3", close([c[0] for c in cells(S[2]["widget"])], [*e, 0, 0]) and S[3]["widget"]["answer"] == 38 and close(list(wrongs(S[3]["widget"]).values()), [6, 32, 38 ** 0.5], 1e-3))
# C7.2
mk, yv = np.array([1.0, -0.5, 0, 1.5]), np.array([1.5, -0.4, -0.1, 1.8])
c, e, r2 = line_fit(mk, yv)
chk("C7.2", close(c, [0.1, 1.2]) and close([x[0] for x in cells(S[7]["widget"])], [*e, 0, 0], 1e-9))

# ---------------------------------------------------------------- l8
S = L["l8-qr"]["screens"]
A = np.array([[1.0, 3], [2, 3], [2, 0]])
Qg = np.array([[1, 2], [2, 1], [2, -2]]) / 3
Rg = Qg.T @ A
bq = np.array([2.0, 1, 7])
# C8.1
chk("C8.1", close(Rg, [[3, 3], [0, 3]]) and close(cells(S[2]["widget"]), Rg) and close(Qg @ Rg, A) and close(Qg.T @ bq, [c[0] for c in cells(S[4]["widget"])])
    and close(np.linalg.solve(Rg, Qg.T @ bq), [c[0] for c in cells(S[5]["widget"])]) and close(A @ [3, -1], [0, 3, 6]) and close(A.T @ A @ [3, -1], A.T @ bq)
    and close(A.T @ bq, [18, 9]) and close(A @ Qg.T * 3, [[7, 5, -4], [8, 7, -2], [2, 4, 4]]))
# finding 5 support: orthogonal columns give a zero above the diagonal of R
chk("F5 zero above diagonal", abs(np.linalg.qr(np.array([[1.0, -1], [1, 0], [1, 1]]))[1][0, 1]) < 1e-12)
# C8.2
An = np.array([[1, 1], [1, 1.01], [1, 0.99]])
Gn = An.T @ An
kA, kG = np.linalg.cond(An), np.linalg.cond(Gn)
Rn = np.abs(np.linalg.qr(An)[1])
chk("C8.2", abs(Gn[1, 1] - 3.0002) < 1e-12 and abs(np.linalg.det(Gn) - 0.0006) < 1e-9 and abs(kA - 245) < 1 and abs(kG - 60000) < 100 and abs(kG - kA ** 2) / kG < 1e-6
    and close(Rn, [[1.732, 1.732], [0, 0.0141]], 5e-4) and S[8]["widget"]["answer"] == 0 and wrongs(S[8]["widget"]) == {"exact": 0.0006, "nine": 9})


def same(got, want):
    """Nested lists compared entry by entry within 1e-6; other values by equality."""
    if isinstance(got, np.ndarray):
        got = got.tolist()
    if isinstance(want, (list, tuple)):
        return isinstance(got, (list, tuple)) and len(got) == len(want) and all(same(g_, w_) for g_, w_ in zip(got, want))
    if isinstance(want, bool) or isinstance(got, bool):
        return got == want
    if isinstance(want, (int, float)):
        return isinstance(got, (int, float)) and abs(got - want) <= 1e-6
    return got == want


def run_tests(spec, env, label):
    """Evaluate a code widget's hidden tests against an independent implementation."""
    for i, tcase in enumerate(spec["tests"]):
        g = dict(env)
        g["np"] = np
        if tcase.get("setup"):
            exec(tcase["setup"], g)
        if tcase.get("compare") == "raises":
            try:
                eval(tcase["call"], g)
                ok = False
            except Exception as ex:  # noqa: BLE001
                ok = type(ex).__name__ == tcase["expect"] or isinstance(ex, eval(tcase["expect"]))
        else:
            got = eval(tcase["call"], g)
            want = ast.literal_eval(tcase["expect"])
            got = got.tolist() if isinstance(got, np.ndarray) else got
            if isinstance(got, tuple):
                got = list(got)
            ok = same(got, want)
        chk(f"{label} test {i + 1}", ok)


# C8.3
run_tests(S[9]["widget"], {"ls_qr": lambda A_, b_: ls(A_, b_)}, "C8.3")
Q = L["l8-qr"]["quiz"]
chk("C8 quiz", abs(Q[1]["widget"]["answer"] - np.dot([0.6, 0.8], [1, 2])) < 1e-12 and Q[2]["widget"]["answer"] == 1.5)

# ---------------------------------------------------------------- l9
S = L["l9-line-misses"]["screens"]
c, e, r2 = line_fit([0, 1, 2], [1, 3, 2])
A = np.array([[1.0, 0], [1, 1], [1, 2]])
# C9.1
chk("C9.1", close(c, [1.5, 0.5]) and abs(e @ e - 1.5) < 1e-12 and S[1]["widget"]["answer"] == 1.5 and close(A @ c, [1.5, 2, 2.5]) and close(e, [-0.5, 1, -0.5])
    and close(A.T @ e, [0, 0]) and close([x[0] for x in cells(S[4]["widget"])], c) and S[6]["widget"]["answer"] == 9 and abs(r2 - 0.25) < 1e-12)
Cs = sp.symbols("C")
chk("C9.1 slider", sp.solve(sp.diff(2 * (1 - Cs) ** 2 + (sp.Rational(5, 2) - Cs) ** 2, Cs), Cs) == [sp.Rational(3, 2)])
# C9.2
c, e, _ = line_fit([0, 1, 2], [100, 102, 101])
chk("C9.2", close(c, [100.5, 0.5]) and S[9]["widget"]["answer"] == c[0] + 2 * c[1] and wrongs(S[9]["widget"]) == {"two": 104, "close": 101})
Q = L["l9-line-misses"]["quiz"]
chk("C9 quiz", Q[2]["widget"]["answer"] == 1.5 and abs(wrongs(Q[2]["widget"])["length"] - 1.5 ** 0.5) < 1e-4 and close(line_fit([0, 1, 2], [4, 3, 2])[0], [4, -1]))

# ---------------------------------------------------------------- l10
S = L["l10-normal-equations"]["screens"]
bvec = np.array([1.0, 3, 2])
# C10.1 caption formula
for m_, b_ in [(1, 1), (0, 2), (2, 1), (0.5, 1.5), (-0.3, 2.7)]:
    e = bvec - A @ [b_, m_]
    chk(f"C10.1 ({m_},{b_})", close(A.T @ e, [6 - 3 * b_ - 3 * m_, 7 - 3 * b_ - 5 * m_]))
chk("C10 s0", close([x[0] for x in cells(S[0]["widget"])], A.T @ (bvec - A @ [1, 1])))
chk("C10 s3-4", close(cells(S[3]["widget"]), np.column_stack([A.T @ A, A.T @ bvec])) and close([x[0] for x in cells(S[4]["widget"])], [1.5, 0.5]))
# C10.2
AAT = A @ A.T
chk("C10.2", close(AAT, [[1, 1, 1], [1, 2, 3], [1, 3, 5]]) and abs(np.linalg.det(AAT)) < 1e-9 and close(AAT[2], 2 * AAT[1] - AAT[0]) and np.linalg.matrix_rank(AAT) == 2)
Ad = np.array([[1.0, 2]] * 3)
w = S[6]["widget"]
chk("C10 s6", close(Ad.T @ Ad, [[3, 6], [6, 12]]) and w["answer"] == 0 and wrongs(w) == {"diag": 36, "added": 72})
# C10.3
Cs, Ds = sp.symbols("C D")
Es = (1 - Cs) ** 2 + (3 - Cs - Ds) ** 2 + (2 - Cs - 2 * Ds) ** 2
chk("C10.3", sp.expand(sp.diff(Es, Ds) + 2 * (7 - 3 * Cs - 5 * Ds)) == 0 and sp.expand(sp.diff(Es, Cs) + 2 * (6 - 3 * Cs - 3 * Ds)) == 0)
# C10.4
tt, cl = np.array([0.0, 1, 2, 3]), np.array([50.0, 52, 51, 55])
c, e, _ = line_fit(tt, cl)
At = np.column_stack([np.ones(4), tt])
w = S[9]["widget"]
chk("C10.4", close(c, [49.9, 1.4]) and abs(w["answer"] - c[1]) < 1e-9 and close(At.T @ At, [[4, 6], [6, 14]]) and close(At.T @ cl, [208, 319]) and close(e, [0.1, 0.7, -1.7, 0.9])
    and abs(wrongs(w)["ends"] - 5 / 3) < 1e-4)
Q = L["l10-normal-equations"]["quiz"]
chk("C10 quiz", Q[0]["widget"]["answer"] == 14 and Q[2]["widget"]["answer"] == 0.5 and 4 * 64 - 16 ** 2 == 0)

# ---------------------------------------------------------------- l11
S = L["l11-fitting-a-line"]["screens"]
pts = np.array(S[0]["canvas"]["params"]["points"], float)
xs, ys = pts[:, 0], pts[:, 1]
c, e, r2 = line_fit(xs, ys)
Ax = np.column_stack([np.ones(7), xs])
# C11.1
chk("C11.1", close(c, [2, 1]) and abs(e @ e - 4) < 1e-9 and close(cells(S[1]["widget"]), Ax.T @ Ax) and close([x[0] for x in cells(S[2]["widget"])], Ax.T @ ys)
    and close([x[0] for x in cells(S[3]["widget"])], c) and S[5]["widget"]["answer"] == (xs - 4) @ (ys - 6) == 28 and abs(e.sum()) < 1e-9
    and abs(np.abs(e).sum() - 5) < 1e-9 and abs(r2 - S[7]["widget"]["answer"]) < 1e-9 and abs(((ys - 6) ** 2).sum() - 32) < 1e-9
    and close(e, [0.5, -1, -0.5, 0.5, 1, 0.5, -1]))
# C11.2 reverse regression drawn on the same axes
rev = 32 / 28
ln = S[8]["widget"]["options"][2]["canvas"]["line"]
chk("C11.2", abs(ln["m"] - rev) < 1e-5 and abs(ln["b"] - (6 - 4 * rev)) < 1e-5 and rev > c[1])
# C11.3
pts = np.array(S[9]["canvas"]["params"]["points"], float)
c, e, _ = line_fit(pts[:, 0], pts[:, 1])
w = S[9]["widget"]
dx, dy = pts[:, 0] - 7, pts[:, 1] - 5.5
chk("C11.3", close(c, [9, -0.5]) and w["answer"] == -0.5 and dx @ dx == 70 and dx @ dy == -35 and dy @ dy == 21
    and close(list(wrongs(w).values()), [0.5, -35 / 21, -0.4], 1e-4))
Q = L["l11-fitting-a-line"]["quiz"]
chk("C11 quiz", Q[0]["widget"]["answer"] == 12 - 1.6 * 5 and Q[2]["widget"]["answer"] == 1 - 12 / 48)
# C11.4 Monte Carlo: trend R^2 of a driftless random walk over a year of daily closes
rng = np.random.default_rng(20261201)
n, reps = 252, 200000
tc = np.arange(n) - (n - 1) / 2
W = np.cumsum(rng.standard_normal((reps, n)), axis=1)
W -= W.mean(1, keepdims=True)
R2 = (W @ tc) ** 2 / ((tc @ tc) * (W ** 2).sum(1))
mean_r2, p08 = R2.mean(), (R2 > 0.8).mean()
se_mean, se_p = R2.std() / reps ** 0.5, (p08 * (1 - p08) / reps) ** 0.5
print(f"C11.4 trend R^2 of a random walk: mean {mean_r2:.4f} (se {se_mean:.4f}), P(R^2 > 0.8) = {p08:.4f} (se {se_p:.4f})")
chk("C11.4 mean near 0.44", abs(mean_r2 - 0.44) < 0.01)
chk("C11.4 one in seven", 1 / 8 < p08 < 1 / 6)
# C11.5 fluency family 1, every draw
F = L["fluency-l11-fitting-a-line"]["families"]
bad = 0
kept = 0
for xset in F[0]["vars"]["xs"]["pick"]:
    xv = np.array(xset, float)
    dxv = xv - xv.mean()
    sxx = dxv @ dxv
    for yt in itertools.product(range(10), repeat=4):
        yv = np.array(yt, float)
        sxy = dxv @ yv
        if sxy == 0 or abs(sxy) == sxx:
            continue
        key, raw = sxy / sxx, (xv @ yv) / (xv @ xv)
        if not (abs(raw - key) > 0.01 and abs(raw - sxx / sxy) > 0.01):
            continue
        kept += 1
        if abs(key - dxv @ (yv - yv.mean()) / sxx) > 1e-12 or abs(key - sxx / sxy) <= 0.001:
            bad += 1
chk("C11.5", bad == 0 and kept > 10000, f"bad {bad} kept {kept}")
chk("C11.5 polyfit spot", abs(np.polyfit([1, 3, 5, 7], [2, 9, 4, 8], 1)[0] - (np.array([-3, -1, 1, 3]) @ [2, 9, 4, 8]) / 20) < 1e-12)
# C11.6 fluency family 2 triples are real data sets with a unique solution
sets = [[1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5], [0, 1, 2, 3], [0, 1, 2], [0, 1, 2, 3, 4], [2, 3, 4, 5], [1, 3, 5, 7], [0, 2, 4, 6]]
chk("C11.6", [[len(s), sum(s), sum(v * v for v in s)] for s in sets] == F[1]["vars"]["nt"]["pick"] and all(n_ * q - s_ * s_ > 0 for n_, s_, q in F[1]["vars"]["nt"]["pick"]))

# ---------------------------------------------------------------- l12
S = L["l12-beta-by-hand"]["screens"]
pts = np.array(S[0]["canvas"]["params"]["points"], float)
rm, rs1 = pts[:, 0], pts[:, 1]
rs2 = np.array([0.57, -0.13, 0.69, 0.11, 0.07, 1.15, 0.19, 0.05, 0.13, 0.03])
c1, e1, r21 = line_fit(rm, rs1)
c2, e2_, r22 = line_fit(rm, rs2)
# C12.1
sse = lambda m_, b_: ((rs1 - b_ - m_ * rm) ** 2).sum()
chk("C12.1", close(c1, [0.12882615, 1.27548291], 1e-8) and abs(r21 - 0.805295) < 1e-6 and abs(rm @ rs1 / (rm @ rm) - 1.34491018) < 1e-8 and abs(rs1.mean() - 0.588) < 1e-12
    and abs(rm.mean() - 0.36) < 1e-12 and close(c2, [0.132318, 0.426895], 1e-6) and abs(r22 - 0.702928) < 1e-6
    and min(sse(0.5, 0.1), sse(1, 0.2), sse(2, -0.1)) > sse(1.28, 0.13) and abs(1.34491018 - 1.27548291 - 0.07) < 0.001)
# finding 7 support: the two betas agree when rounded to one decimal and differ in the first decimal digit
chk("F7 rounding", round(1.34491018, 1) == round(1.27548291, 1) and int(1.34491018 * 10) != int(1.27548291 * 10))


def my_fit(rm_, rs_):
    return line_fit(rm_, rs_)[0]


# C12.2 hidden tests against independent implementations
run_tests(S[1]["widget"], {"design": lambda r: np.array([[1.0, float(v)] for v in r])}, "C12.2 design")
run_tests(S[2]["widget"], {"fit": my_fit}, "C12.2 fit")
run_tests(S[3]["widget"], {"beta_cov": lambda a_, b_: np.polyfit(np.array(a_, float), np.array(b_, float), 1)[0]}, "C12.2 beta_cov")
run_tests(S[5]["widget"], {"r_squared": lambda a_, b_: np.corrcoef(np.array(a_, float), np.array(b_, float))[0, 1] ** 2}, "C12.2 r_squared")
run_tests(S[9]["widget"], {"two_betas": lambda a_, b_, c_: [my_fit(a_, b_)[1], my_fit(a_, c_)[1]]}, "C12.2 two_betas")
# C12.3 NumPy behaviour claims
chk("C12.3 ddof", abs(np.cov(rs1, rm)[0, 1] / np.var(rm) - c1[1] * 10 / 9) < 1e-12 and abs(np.cov(rs1, rm)[0, 1] / np.var(rm, ddof=1) - c1[1]) < 1e-12)
A0 = rm.reshape(-1, 1)
chk("C12.3 star shape", (A0.T * A0).shape == (10, 10))
try:
    np.ones((2, 250)) * np.ones((250, 2))
    star = False
except ValueError:
    star = True
chk("C12.3 star raises", star)
w = S[8]["widget"]
chk("C12 s8", abs(w["answer"] - (0.13 + 1.28 * -2)) < 1e-12 and close(list(wrongs(w).values()), [1.28 * -2, 0.13 + 2.56, 1.28 - 2, -0.0243, 2.43], 1e-9))
Q = L["l12-beta-by-hand"]["quiz"]
chk("C12 quiz", Q[2]["widget"]["answer"] == 0.6 / 0.5 and abs(wrongs(Q[2]["widget"])["flip"] - 0.5 / 0.6) < 1e-4)

# ---------------------------------------------------------------- review-1, homework-1
I = L["review-1"]["items"]
chk("C13 r1", I[0]["widget"]["answer"] == 10 and wrongs(I[0]["widget"]) == {"sign": -10, "drop": 6} and I[1]["widget"]["answer"] == 3 - 2)
Qr = np.array([[0.6, 0.8], [0.8, -0.6]])
chk("C13 r1 items 2-3", close(Qr.T @ [5, 0], [c[0] for c in cells(I[2]["widget"])]) and close(np.array([1, 2]) - 0.4 * np.array([4, 3]), [c[0] for c in cells(I[3]["widget"])]))
An = np.array([[1, 2, 1], [2, 4, 3]])
chk("C13 r1 item 5", list(An @ [-2, 1, 0]) == [0, 0] and list(An @ [-1, 0, 1]) == [0, 1] and (An @ [1, -2, 0])[0] == -3 and np.linalg.matrix_rank(An) == 2)
mk, vl = np.array([1.0, -1, 2, -2]), np.array([3.0, 1, 0, -4])
chk("C13 r1 item 7", close([c[0] for c in cells(I[7]["widget"])], [vl @ mk / (mk @ mk), *(vl - mk)]) and (vl - mk) @ mk == 0)
I = L["homework-1"]["items"]
tS = sp.symbols("t")
chk("C13 h1 items 0-1", sp.expand(tS * tS + 1 * -3 + 2 * tS - sp.sympify("t**2+2*t-3")) == 0 and sorted(sp.solve(tS ** 2 + 2 * tS - 3, tS)) == [-3, 1])
chk("C13 h1 item 2", np.dot([1, -2, 1], [1, 0, -1]) == 0 and np.dot([1, -2, 1], [0, 1, 2]) == 0 and [c[0] for c in cells(I[2]["widget"])] == [-2, 1])
Em = np.array([[1.0, 1.5, 0.5, 1.0], [0.5, -0.5, 1.0, 0]])
cd = [c[0] for c in cells(I[4]["widget"])]
chk("C13 h1 item 4", close(Em @ [2, -2, *cd], [0, 0]) and np.linalg.matrix_rank(Em) == 2)
# C13.1
Q3 = np.array([[1, 2, 2], [2, 1, -2], [2, -2, 1]]) / 3
chk("C13.1", close(Q3.T @ Q3, np.eye(3)) and close(Q3.T @ [0, 3, 3], [c[0] for c in cells(I[5]["widget"])]) and close(Q3 @ [4, -1, -1], [0, 3, 3]))
chk("C13 h1 item 6", close(np.linalg.solve(np.array([[1.0, -2], [2, 1]]), [4, 3]), [c[0] for c in cells(I[6]["widget"])]))
# C13.2
G3 = np.array([[2.0, 2, 1], [4, -2, 5], [5, -1, 1]]).T
qq = []
for col in G3.T:
    ev_ = col - sum((col @ q_) * q_ for q_ in qq) if qq else col
    qq.append(ev_ / np.linalg.norm(ev_))
chk("C13.2", close(np.array(cells(I[7]["widget"])), np.column_stack([qq[1], qq[2]]), 2e-3) and close(qq[1] * 3, [1, -2, 2]) and close(qq[2] * 3, [2, -1, -2]))
# C13.3
mk, vl = np.array([2.0, -2, 1, -1]), np.array([1.0, 1, 1, -3])
rr = vl - 0.4 * mk
chk("C13.3", vl @ mk == 4 and mk @ mk == 10 and close(rr, [0.2, 1.8, 0.6, -2.6]) and abs(rr @ mk) < 1e-12 and abs(rr @ rr - 10.4) < 1e-12 and vl @ vl == 12
    and close(mk - vl / 3, [5 / 3, -7 / 3, 2 / 3, 0]) and abs((mk - vl / 3) @ vl) < 1e-12 and abs(1.6 / 12 - 0.13) < 0.005)

# ---------------------------------------------------------------- problems-1
I = L["problems-1"]["items"]
# C14.1
Ad = np.array([[1.0, 1, 1], [2, 0, -1], [1, -1, 1]])
chk("C14.1", close(Ad.T @ Ad, np.diag([6, 2, 3])) and close(np.linalg.solve(Ad, [4, 6, 5]), [3.5, -0.5, 1]) and close(np.linalg.solve(Ad, [4, 6, 2]), [3, 1, 0])
    and close(np.linalg.solve(Ad, [0, 0, 3]), [0.5, -1.5, 1]) and I[0]["parts"][1]["widget"]["answer"] == 2)
# C14.2
Cc = np.array([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]], float).T
rv = np.array([5.0, -1, 3, 5])
xs_ = Cc.T @ rv / 4
chk("C14.2", close(Cc.T @ Cc, 4 * np.eye(4)) and close(xs_, [3, 1, -1, 2]) and I[1]["parts"][1]["widget"]["answer"] == xs_[3]
    and I[1]["parts"][3]["widget"]["answer"] == ((rv + 3 * Cc[:, 1]) ** 2).sum() - rv @ rv == 60 and wrongs(I[1]["parts"][3]["widget"]) == {"cross-term": 36, "no-four": 15})
# C14.3
ca1, ca2, ca3 = np.array([2.0, 1, 2]), np.array([6.0, 0, 3]), np.array([5.0, 1, -1])
ce2 = ca2 - ca2 @ ca1 / 9 * ca1
ce3 = ca3 - ca3 @ ca1 / 9 * ca1 - ca3 @ ce2 / (ce2 @ ce2) * ce2
orig = ca3 - ca3 @ ca1 / 9 * ca1 - ca3 @ ca2 / (ca2 @ ca2) * ca2
P3 = I[2]["parts"]
chk("C14.3", close(ce2, [2, -2, -1]) and close(ce3, [1, 2, -2]) and abs(abs(np.linalg.det(np.column_stack([ca1, ca2, ca3]))) - P3[3]["widget"]["answer"]) < 1e-9
    and abs(np.linalg.norm(np.cross(ca1, ca2)) - P3[1]["widget"]["answer"]) < 1e-9 and close(orig, [-0.6, 0, -4.8])
    and close(list(wrongs(P3[1]["widget"]).values()), [3 * 45 ** 0.5, 4.5], 0.01) and close(list(wrongs(P3[3]["widget"]).values()), [3 * 45 ** 0.5 * 27 ** 0.5, 81, 9 * np.linalg.norm(orig)], 0.01)
    and close(ca2 - 6 * ca1, [-6, -6, -9]) and close(ca3 - ca1 - 9 * ce2, [-15, 18, 6]))
# C14.4
r1_, r2_, s1_, s2_ = np.array([1.0, 1, 1, 1]), np.array([0.0, 1, 0, -1]), np.array([-1.0, 0, 1, 0]), np.array([-2.0, 1, 0, 1])
ee2 = s2_ - s2_ @ s1_ / 2 * s1_
dd = np.array([4.0, 0, 2, -2])
B4 = np.column_stack([r1_, r2_, s1_, ee2])
safe = dd @ s1_ / 2 * s1_ + dd @ ee2 / 4 * ee2
chk("C14.4", close(B4.T @ B4, np.diag([4, 2, 2, 4])) and close(ee2, [-1, 1, -1, 1]) and I[3]["parts"][2]["widget"]["answer"] == dd @ ee2 / 4 and close(safe, [3, -2, 1, -2])
    and close(dd - safe, [1, 2, 1, 0]) and close(dd @ s1_ / 2 * s1_ + dd @ s2_ / 6 * s2_, [13 / 3, -5 / 3, -1, -5 / 3]))

# ---------------------------------------------------------------- review-2, homework-2
I = L["review-2"]["items"]
# C15.1
mk, st = np.array([2.0, -1, 1, 0]), np.array([1.5, -0.5, 1, 0.5])
w = I[1]["widget"]
chk("C15.1", w["answer"] == mk @ st / (mk @ mk) and close(list(wrongs(w).values()), [4.5, 4.5 / (st @ st), 4.5 / 6 ** 0.5], 1e-4) and close(st - 0.75 * mk, [0, 0.25, 0.25, 0.5]))
chk("C15 r2 items 0,2", close(cells(I[0]["widget"]), [[1, 2, 2], [2, 1, -2]]) and close(cells(I[2]["widget"]), np.outer([1, 2], [1, 2]) / 5))
Ar = np.array([[1.0, 0], [0, 1], [1, 1]])
pr = Ar @ ls(Ar, [3, 0, 0])
chk("C15 r2 items 4-5", close(pr, [2, -1, 1]) and abs(I[5]["widget"]["answer"] - (np.array([3, 0, 0]) - pr) @ [3, 0, 0]) < 1e-9)
# C15.2
A2 = np.array([[3.0, 1], [4, 7]])
Rr = np.linalg.qr(A2)[1]
Rr = Rr * np.sign(np.diag(Rr))[:, None]
chk("C15.2", close(Rr, cells(I[6]["widget"])) and close(np.linalg.solve(np.array([[2.0, 4], [0, 5]]), [10, -5]), [c[0] for c in cells(I[7]["widget"])]))
I = L["homework-2"]["items"]
ha, hb = np.array([2.0, -1, 2]), np.array([3.0, 0, 6])
hp = ha @ hb / 9 * ha
tabv = cells(I[0]["widget"])
chk("C15 h2 item 0 values", close(tabv[0], hp) and close(tabv[1], hb - hp) and abs(tabv[2][0] - np.linalg.norm(hb - hp)) < 1e-9)
kS = sp.symbols("k")
chk("C15 h2 item 1", sp.simplify((sp.Matrix([1, kS]) * sp.Matrix([[1, kS]]) / (1 + kS ** 2))[0, 1] - kS / (1 + kS ** 2)) == 0)
# C15.3
xh = ls(Ar, [0, 0, 3])
tabv = cells(I[2]["widget"])
chk("C15.3", close(tabv[0], xh) and close(tabv[1], Ar @ xh) and close(np.linalg.inv(Ar.T @ Ar) * 3, [[2, -1], [-1, 2]]))
mk, st = np.array([2.0, -1, 0, 1]), np.array([2.5, -1.5, 0.5, 1])
be = mk @ st / (mk @ mk)
chk("C15 h2 item 4", close([c[0] for c in cells(I[4]["widget"])], [be, (st - be * mk)[1], (st - be * mk)[2]]))
# C15.4
Aq = np.array([[2.0, 3], [2, 6], [1, 0]])
Qq, Rq = np.linalg.qr(Aq)
sg = np.sign(np.diag(Rq))
Qq, Rq = Qq * sg, Rq * sg[:, None]
tabv = cells(I[5]["widget"])
chk("C15.4", close(tabv[:2], Rq) and close(tabv[2], Qq.T @ [0, 9, 0]) and close(tabv[3], ls(Aq, [0, 9, 0])) and close(Aq @ [-2, 2], [2, 8, -2]))
# C15.5
kc = np.linalg.cond(np.array([[1, 1], [1, 1.001], [1, 0.999]]))
w = I[6]["widget"]
chk("C15.5", abs(kc - 2449) < 1 and abs(kc ** 2 - w["answer"]) / w["answer"] < 0.05 and abs(math.log10(kc ** 2) - 7) < 0.3 and abs(math.log10(kc) - 3.4) < 0.05)
# C15.6
mk, yv = np.array([-1.0, 0, 1, 2]), np.array([-1.0, 1, 1, 3])
c, e, _ = line_fit(mk, yv)
qv = 1.5 * mk
chk("C15.6", close(c, [0.4, 1.2]) and close(e, [-0.2, 0.6, -0.6, 0.2]) and abs(e @ e - 0.8) < 1e-12 and abs(((yv - qv) ** 2).sum() - 1.5) < 1e-12
    and abs((((0.4 + 1.2 * mk) - qv) ** 2).sum() - 0.7) < 1e-12)


# C15.7 project_out: hidden tests against an independent implementation (pinv, rank from SVD)
def my_project_out(F_, s_):
    F_, s_ = np.array(F_, float), np.array(s_, float)
    sv = np.linalg.svd(F_, compute_uv=False)
    if F_.shape[1] > F_.shape[0] or sv.min() <= 1e-10 * sv.max():
        raise ValueError("dependent")
    P_ = F_ @ np.linalg.pinv(F_)
    return P_, P_ @ s_, s_ - P_ @ s_


run_tests(I[9]["widget"], {"project_out": my_project_out}, "C15.7")
c14a, c14b = np.array([1.0, 2, 3, 4]), np.array([1.0, 2.01, 2.99, 4.0])
chk("C15.7 correlation", np.corrcoef(c14a, c14b)[0, 1] > 0.9999)
# finding 8: byKey.test-7 names "P built from the first two columns" as the cause of a test 7 failure.
# Test 7 asks only for a 6 by 6, idempotent, symmetric P. A P built from two of the three columns has all three properties.
F6 = np.array([[1, 1, 2], [1, 1, 0], [1, 1, 1], [1, 0, 1], [1, 0, -1], [1, 0, 3]], float)
P2 = F6[:, :2] @ np.linalg.pinv(F6[:, :2])
t7 = [list(P2.shape), bool(np.allclose(P2 @ P2, P2)), bool(np.allclose(P2, P2.T))]
# Fix pass (round 2): the original check asserted t7 != [[6, 6], True, True], a fact that is false whatever the
# content says, so it could never pass. It now reads the content: that P passes test 7 and first fails test 8
# (P is not I on the square F of test 8), so the two-column cause belongs to the test-8 line, not the test-7 line.
F3sq = np.array([[1, 1, 2], [1, 1, 0], [1, 0, 1]], float)
P2sq = F3sq[:, :2] @ np.linalg.pinv(F3sq[:, :2])
bk8 = I[9]["feedback"]["byKey"]
chk("F8 homework-2 items[9]: a P from the first two columns passes test 7 and fails test 8; only the test-8 line names it",
    t7 == [[6, 6], True, True] and not np.allclose(P2sq, np.eye(3))
    and "first two" not in bk8["test-7"] and "first two" in bk8["test-8"])

# ---------------------------------------------------------------- problems-2
I = L["problems-2"]["items"]
# C16.1
g3 = np.ones(3)
Pg = np.outer(g3, g3) / 3
Ff = Pg + 0.5 * (np.eye(3) - Pg)
px = np.array([200.0, 140, 80])
chk("C16.1", close(Pg @ px, [140] * 3) and close(px - Pg @ px, [60, 0, -60]) and close(Ff @ px, [170, 140, 110]) and close(Ff @ Ff @ px, [155, 140, 125])
    and close(Ff @ Ff, Pg + 0.25 * (np.eye(3) - Pg)))
pa, pb = np.array([4.0, 3]), np.array([2.0, 9])
xh = pa @ pb / 25
P2_ = I[1]["parts"]
chk("C16 power line", abs(P2_[0]["widget"]["answer"] - xh) < 1e-12 and close(pb - xh * pa, [-3.6, 4.8]) and abs(P2_[2]["widget"]["answer"] - np.linalg.norm(pb - xh * pa)) < 1e-9
    and abs(P2_[3]["widget"]["answer"] - (np.linalg.norm(pb - [8, 6]) - 6)) < 1e-4 and close(list(wrongs(P2_[2]["widget"]).values()), [7, 85 ** 0.5, 36], 0.01)
    and close(pb - 7 * pa, [-26, -12]))
# C16.2
As = np.array([[1.0, 0], [0, 1], [2, 1]])
bs = np.array([-2.0, 1, 9])
nn = np.array([-2.0, -1, 1])
es = nn @ bs / (nn @ nn) * nn
chk("C16.2", close(As.T @ nn, [0, 0]) and close(es, [-4, -2, 2]) and close(bs - es, [2, 3, 7]) and close(ls(As, bs), [2, 3]) and close(As.T @ As, [[5, 2], [2, 2]])
    and close(As.T @ bs, [16, 10]) and close(np.array([-2.0, 1, 1]) @ bs / 6 * np.array([-2.0, 1, 1]), [-14 / 3, 7 / 3, 7 / 3]) and close(bs - 12 * nn, [22, 13, -3]))
# C16.3
Ady = np.array([[2.0, 8], [3, 5], [6, 3]])
bd = np.array([9.0, 17, 13])
Qd, Rd = np.linalg.qr(Ady)
sg = np.sign(np.diag(Rd))
Qd, Rd = Qd * sg, Rd * sg[:, None]
ed = bd - Ady @ ls(Ady, bd)
chk("C16.3", close(Rd, [[7, 7], [0, 7]]) and close(Qd[:, 1] * 7, [6, 2, -3]) and close(Qd.T @ bd, [21, 7]) and close(ls(Ady, bd), [2, 1]) and abs(np.linalg.norm(ed) - 7) < 1e-9
    and close(ed, [-3, 6, -2]) and abs(bd @ bd - 539) < 1e-9 and close(Ady.T @ bd, [147, 196]) and close(np.linalg.solve(Rd.T, [21, 7]), [3, -2])
    and abs(np.linalg.norm(bd - Ady @ [3, 1]) - 9.9) < 0.01 and abs(539 ** 0.5 - 490 ** 0.5 - 1.08) < 0.005)

# ---------------------------------------------------------------- review-3, homework-3
I = L["review-3"]["items"]
# C17.1
c, e, _ = line_fit([0, 1, 2], [2, 1, 4])
A3_ = np.column_stack([np.ones(3), [1, 2, 4]])
chk("C17.1", close(c, [4 / 3, 1]) and abs(e @ e - 8 / 3) < 1e-12 and I[1]["widget"]["answer"] == 16 and close(cells(I[2]["widget"]), np.column_stack([A3_.T @ A3_, A3_.T @ [2, 3, 7]]))
    and close(np.linalg.solve(np.array([[4.0, 8], [8, 20]]), [10, 24]), [I[3]["widget"]["answer"], 1]))
# C17.2
c, e, r2 = line_fit([1, 2, 3, 4, 5], [2, 4, 5, 4, 5])
chk("C17.2", close(c, [2.2, 0.6]) and abs(I[5]["widget"]["answer"] - c[1]) < 1e-12 and abs(I[6]["widget"]["answer"] - r2) < 1e-12 and close(e, [-0.8, 0.6, 1, -0.6, -0.2])
    and abs(e @ e - 2.4) < 1e-12)
w = I[7]["widget"]
chk("C17 r3 ddof", abs(w["answer"] - 0.54 / (0.45 * 10 / 9)) < 1e-12 and abs(wrongs(w)["mixed"] - 0.54 / 0.45) < 1e-12 and abs(wrongs(w)["both-n"] - 0.54 * 0.9 / 0.5) < 1e-12)
I = L["homework-3"]["items"]
# C17.3
hx, hy = np.array([-1.0, 0, 1, 2]), np.array([1.0, 2, 2, 5])
Ah = np.column_stack([np.ones(4), hx])
c, e, r2 = line_fit(hx, hy)
chk("C17.3", close(cells(I[0]["widget"]), np.column_stack([Ah.T @ Ah, Ah.T @ hy])) and close(c, [1.9, 1.2]) and abs(I[1]["widget"]["answer"] - (c[0] + 3 * c[1])) < 1e-12
    and abs(I[5]["widget"]["answer"] - r2) < 1e-12 and close(e, [0.3, 0.1, -1.1, 0.7]) and abs(((hy - 2.5) ** 2).sum() - 9) < 1e-12)


# C17.4 ols hidden tests against lstsq
def my_ols(factors, y_):
    y_ = np.array(y_, float)
    return ls(np.column_stack([np.ones(len(y_))] + [np.array(f_, float) for f_ in factors]), y_)


run_tests(I[3]["widget"], {"ols": my_ols}, "C17.4")
smb = np.array([0.3, -0.2, 0.1, 0.4, -0.1, 0.2, -0.3, 0.0, 0.5, -0.4])
chk("C17.4 beta moves", abs(my_ols([rm, smb], rs1)[1] - 1.408) < 5e-4 and abs(np.corrcoef(rm, smb)[0, 1]) > 0.1)
# C17.5
dm, ds = np.array([-1.0, 0, 1, 2, 3]), np.array([-0.8, -0.5, 1.3, 3.1, 3.4])
c, e, r2 = line_fit(dm, ds)
Adm = np.column_stack([np.ones(5), dm])
chk("C17.5", close(Adm.T @ Adm, [[5, 5], [5, 15]]) and close(Adm.T @ ds, [6.5, 18.5]) and close(c, [0.1, 1.2]) and close(e, [0.3, -0.6, 0, 0.6, -0.3]) and abs(r2 - 0.941) < 5e-4
    and abs(dm @ ds / (dm @ dm) - 1.233) < 5e-4 and abs(e @ e - 0.9) < 1e-12 and abs(((ds - 1.3) ** 2).sum() - 15.3) < 1e-12)
# C17.6
ha1, ha2, hb = np.array([-1.0, 1, 1, -1]), np.array([-4.0, 4, -3, 3]), np.array([-13.0, 15, -7, 7])
Ahd = np.column_stack([ha1, ha2])
xh = ls(Ahd, hb)
A3h = np.column_stack([ha1, ha2, ha1 + ha2])
chk("C17.6", close(Ahd.T @ Ahd, [[4, 2], [2, 50]]) and close(Ahd.T @ hb, [14, 154]) and close(xh, [2, 3]) and close(hb - Ahd @ xh, [1, 1, 0, 0]) and hb @ hb == 492
    and close(A3h.T @ A3h @ [1, 1, -1], [0, 0, 0]) and all(close(hb - A3h @ [2 - t_, 3 - t_, t_], [1, 1, 0, 0]) for t_ in (-1.0, 0.5, 4.0)))

# ---------------------------------------------------------------- problems-3
I = L["problems-3"]["items"]
# C18.1
rx, ry = np.array([8.0, 9, 10, 11, 12]), np.array([128.0, 135, 139, 146, 152])
c, e, _ = line_fit(rx, ry)
c6, _, _ = line_fit(np.append(rx, 10), np.append(ry, 146))
P1 = I[0]["parts"]
chk("C18.1", P1[0]["widget"]["answer"] == (rx - 10) @ (ry - 140) and wrongs(P1[0]["widget"]) == {"uncentred": rx @ ry, "sxx": 10} and close(c, [81, 5.9]) and close(c6, [82, 5.9])
    and P1[1]["widget"]["answer"] == 5.9 and P1[2]["widget"]["answer"] == 81 and P1[4]["widget"]["answer"] == 82 and abs(wrongs(P1[1]["widget"])["upside-down"] - 10 / 59) < 5e-4)
# C18.2
Ar_ = np.array([[1.0, 1], [1, 4], [1, 9]])
br = np.array([6.5, 20.2, 46.3])
yv = np.array([5.0, -8, 3])
xh = ls(Ar_, br)
chk("C18.2", close(Ar_.T @ yv, [0, 0]) and abs(br @ yv - 9.8) < 1e-9 and yv @ yv == 98 and close(br - Ar_ @ xh, [0.5, -0.8, 0.3]) and close(xh, [1, 5]) and close(Ar_.T @ Ar_, [[3, 14], [14, 98]])
    and close(Ar_.T @ br, [73, 504]) and I[1]["parts"][3]["widget"]["answer"] == 1 + 5 * 25)
# C18.3
tg, yN, yS = np.arange(5.0), np.array([3.5, 0, -0.5, -3, -5]), np.array([2.0, 1, -2, -2, -4])
Ag = np.column_stack([np.ones(5), tg])
cN, eN, rN = line_fit(tg, yN)
cS, eS, rS = line_fit(tg, yS)
cD, eD, rD = line_fit(tg, yN - yS)
P3 = I[2]["parts"]
chk("C18.3", close(Ag.T @ Ag, [[5, 10], [10, 30]]) and close(Ag.T @ yN, [-5, -30]) and close(Ag.T @ yS, [-5, -25]) and close(cN, [3, -2]) and close(cS, [2, -1.5]) and close(cD, [1, -0.5])
    and abs(P3[4]["widget"]["answer"] - rD) < 5e-4 and close(list(wrongs(P3[4]["widget"]).values()), [1 - rD, 1 - (eN @ eN + eS @ eS) / 7.5, rN], 5e-4) and abs(eD @ eD - 5) < 1e-9
    and abs(rS - 0.9375) < 1e-9 and P3[0]["widget"]["answer"] == 30)

print(f"{N} checks, {len(FAILS)} failing")
for f in FAILS:
    print("  failing:", f)
sys.exit(1 if FAILS else 0)
