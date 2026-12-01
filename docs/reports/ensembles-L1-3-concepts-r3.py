#!/usr/bin/env python3
"""Concept audit, round 3 (blind): ensembles L1 to L3. Every check READS THE JSON (file, path) and tests the string or value there.
Run from anywhere with the venv Python and OMP_NUM_THREADS=1:
    OMP_NUM_THREADS=1 python docs/reports/ensembles-L1-3-concepts-r3.py [--no-code] [--only <tag>]
Exit 0 when every check passes. A check that fails because the content is wrong stays failing (it is a finding).
Code widgets: wrong programs are replayed through the page grader (app/tools/code-runner.mjs under the local Pyodide, the harness
grade-all --code uses); set ZQ_LOCAL_CDN or pass --local-cdn <pkgs>. --no-code skips that part (and says so)."""
import json, math, os, re, subprocess, sys, tempfile, warnings
import numpy as np

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CDIR = os.path.join(ROOT, "app", "content", "courses", "ensembles")
ARGV = sys.argv[1:]
ONLY = ARGV[ARGV.index("--only") + 1] if "--only" in ARGV else None
_cache, FAILS, N = {}, [], [0]


def J(f):
    if f not in _cache:
        name = [x for x in sorted(os.listdir(CDIR)) if x.startswith(f + "-") or x == f + ".json"]
        assert len(name) == 1, (f, name)
        _cache[f] = json.load(open(os.path.join(CDIR, name[0]), encoding="utf-8"))
    return _cache[f]


def G(f, path):
    """Value at a JSON path such as screens[7].widget.tests[0].expect or quiz[2].explain.text."""
    o = J(f)
    for tok in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        o = o[int(tok[1:-1])] if tok.startswith("[") else o[tok]
    return o


def norm(s):
    return str(s).replace("−", "-").replace("{,}", "").replace(",", "")


def check(tag, f, path, ok, why=""):
    if ONLY and not tag.startswith(ONLY):
        return
    N[0] += 1
    if not ok:
        FAILS.append(f"FAIL [{tag}] {f} | {path} | {why}")
        print(FAILS[-1], flush=True)


def says(f, path, value, places, tag, pct=False, why=""):
    """The text at path prints `value` to `places` decimals (as a number token)."""
    s = norm(G(f, path))
    v = value * 100 if pct else value
    tok = f"{v:.{places}f}"
    alts = {tok, tok.rstrip("0").rstrip(".") if "." in tok else tok}
    if tok.startswith("0."):
        alts.add(tok[1:])
    hit = any(re.search(r"(?<![\d.])" + re.escape(a) + r"(?![\d])", s) for a in alts)
    check(tag, f, path, hit, f"computed {tok}{'%' if pct else ''} is not printed there {why}")


def has(f, path, phrase):
    return phrase in G(f, path)


def section(t):
    if not ONLY or t.startswith(ONLY):
        print(f"-- {t}", flush=True)


# ---------------------------------------------------------------- shared data makers (copied from the widget preludes, and checked against them)
def prelude_ns(f, path):
    ns = {}
    exec(G(f, path), ns)
    return ns


X12 = [[1.2, 5.0], [3.8, 2.2], [2.4, 2.5], [4.1, 4.5], [2.2, 1.2], [1.6, 4.0], [5.0, 3.5], [2.8, 1.8], [3.2, 1.5], [2.0, 3.0], [4.4, 2.9], [2.6, 2.0]]
y12 = [0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0]


def gini(c):
    n = sum(c)
    return 0.0 if n == 0 else 1 - sum((x / n) ** 2 for x in c)


def ent(c):
    n = sum(c)
    return -sum(x / n * math.log2(x / n) for x in c if x > 0)


def wgini(*sides):
    n = sum(sum(s) for s in sides)
    return sum(sum(s) / n * gini(s) for s in sides)


def went(*sides):
    n = sum(sum(s) for s in sides)
    return sum(sum(s) / n * ent(s) for s in sides)


def sse(v):
    v = np.asarray(v, float)
    return float(((v - v.mean()) ** 2).sum()) if len(v) else 0.0


# ================================================================ LEVEL 1
def level1():
    from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, export_text
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import cross_val_score
    section("L1 l1")
    f = "l1"
    rows = G(f, "screens[0].canvas.params.rows")
    check("l1.data", f, "screens[0].canvas.params.rows", [[float(r[1]), float(r[2])] for r in rows] == X12 and [int(r[3] == "Default") for r in rows] == y12, "table and X12 differ")
    lev = [r[0] for r in X12]; cov = [r[1] for r in X12]
    wrong = [i for i in range(12) if (lev[i] > 3) != bool(y12[i])]
    check("l1.s0", f, "screens[0].widget.answer", G(f, "screens[0].widget.answer") == [f"r{i}" for i in wrong], f"rule mistakes are rows {wrong}")

    def sides(col, t, below):
        yes = [y12[i] for i in range(12) if (col[i] < t if below else col[i] > t)]
        no = [y12[i] for i in range(12) if not (col[i] < t if below else col[i] > t)]
        return (sum(yes), len(yes) - sum(yes)), (sum(no), len(no) - sum(no))
    cand = [(lev, 3, False), (cov, 2.7, True), (lev, 4.25, False), (cov, 1.65, True)]
    tab = G(f, "screens[1].canvas.params.rows"); mist = []
    for (col, t, b), r in zip(cand, tab):
        (d1, r1), (d0, r0) = sides(col, t, b)
        check("l1.s1", f, "screens[1].canvas.params.rows", r[1] == f"{d1} D, {r1} R" and r[2] == f"{d0} D, {r0} R", f"{r} vs {d1,r1,d0,r0}")
        mist.append(min(d1, r1) + min(d0, r0))
    check("l1.s1", f, "screens[1].hints[2].text", all(f"= {m}" in G(f, "screens[1].hints[2].text") for m in mist), f"mistakes {mist}")
    check("l1.s1", f, "screens[1].widget.answer", G(f, "screens[1].widget.answer") == [f"r{int(np.argmin(mist))}"], f"mistakes {mist}")
    m = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X12, y12)
    txt = export_text(m, feature_names=["leverage", "cover"]).rstrip("\n").split("\n")
    check("l1.s9", f, "screens[9].canvas.params.lines", G(f, "screens[9].canvas.params.lines")[4:] == txt, "export_text differs from the console")
    check("l1.s3", f, "screens[3].explain.text", m.score(X12, y12) == 1.0 and DecisionTreeClassifier(random_state=0).fit(X12, y12).get_depth() == 2, "depth-2 tree not pure / unlimited tree deeper")
    # greedy on XOR: no first split cuts a mistake, two questions classify all
    Xx = [[0, 0], [0, 1], [1, 0], [1, 1]] * 3; yx = [0, 1, 1, 0] * 3
    d1 = DecisionTreeClassifier(max_depth=1, random_state=0).fit(Xx, yx).score(Xx, yx)
    d2 = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xx, yx).score(Xx, yx)
    for p in ("screens[6].explain.text", "quiz[3].explain.text"):
        check("l1.xor", f, p, d1 == 0.5 and d2 == 1.0, f"XOR: depth 1 {d1}, depth 2 {d2}")
    # quiz copies: random_state=0 picks lev_copy; some other seeds pick lev; predictions equal
    Xc = [[a, a, b] for a, b in X12]; picks = []
    for s in range(30):
        t = DecisionTreeClassifier(max_depth=1, random_state=s).fit(Xc, y12)
        picks.append(int(t.tree_.feature[0]))
    check("l1.q0", f, "quiz[0].explain.text", picks[0] == 1 and 0 in picks and 2 not in picks and has(f, "quiz[0].explain.text", "picks `lev_copy` here"), f"root features by seed {picks}")
    # quiz scale
    Xp = [[a * 100, b] for a, b in X12]
    t = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xp, y12)
    check("l1.q1", f, "quiz[1].explain.text", abs(t.tree_.threshold[0] - 300) < 1e-9 and list(t.predict(Xp)) == list(m.predict(X12)), "scaled tree differs")
    check("l1.q2", f, "quiz[2].widget.options[0].correct", int(m.predict([[3.3, 4.4]])[0]) == 0, "3.3, 4.4 not repaid")
    # s4 new loan shares leaf with loan 5 only
    leaf = m.apply([[1.4, 0.9]])[0]
    check("l1.s4", f, "screens[4].widget.answer", [f"L{i+1}" for i in np.where(m.apply(X12) == leaf)[0]] == G(f, "screens[4].widget.answer"), "leaf mates differ")
    # how lines: "N hidden tests on A and one B" counts B inside N throughout the course (house pattern); check N is the number of tests
    for ff, pp in (("l1", "screens[7].widget"), ("l5", "screens[10].widget"), ("l6", "screens[7].widget"), ("l6", "screens[9].widget"), ("l9", "screens[5].widget"), ("l11", "screens[7].widget")):
        w = G(ff, pp); n = int(re.search(r"Check runs (\d+) hidden tests", w["how"]).group(1))
        check("how.count", ff, pp + ".how", n == len(w["tests"]), f"how says {n}, there are {len(w['tests'])} tests")
    # course pointers
    def lesson_title(course, n):
        d = os.path.join(ROOT, "app", "content", "courses", course)
        cj = json.load(open(os.path.join(d, "course.json"), encoding="utf-8"))
        ids = [l for lv in cj["levels"] for l in lv["lessons"]]
        return json.load(open(os.path.join(d, ids[n - 1] + ".json"), encoding="utf-8"))
    l9 = json.dumps(lesson_title("stat-learning", 9)).lower()
    check("l1.ptr", f, "screens[9].explain.text", "ridge" in l9 and ("standardis" in l9 or "scal" in l9), "stat-learning lesson 9 does not teach scaling for ridge and the lasso")
    l2 = json.dumps(lesson_title("stat-learning", 2)).lower()
    check("l3.ptr", "l3", "screens[0].explain.text", "u-shape" in l2 or "u shape" in l2 or ("test error" in l2 and "flexib" in l2), "stat-learning lesson 2 has no U-shape of test error")

    section("L1 l2")
    f = "l2"
    A = ((15, 5), (5, 15)); B = ((10, 20), (10, 0)); C = ((1, 0), (19, 20))
    says(f, "screens[1].widget.accept", gini((15, 5)), 3, "l2.s1")
    check("l2.s1", f, "screens[1].widget.answer", abs(G(f, "screens[1].widget.answer") - gini((15, 5))) < 1e-9)
    says(f, "screens[2].widget.accept", ent((2, 8)), 3, "l2.s2")
    check("l2.s3", f, "screens[3].widget.rows", abs(G(f, "screens[3].widget.rows[4][2].answer") - gini(B[0])) < 1e-4 and abs(G(f, "screens[3].widget.rows[6][2].answer") - wgini(*B)) < 1e-4 and abs(G(f, "screens[3].widget.rows[3][2].answer") - wgini(*A)) < 1e-9)
    says(f, "screens[3].explain.text", 0.5 - wgini(*A), 3, "l2.s3"); says(f, "screens[3].explain.text", 0.5 - wgini(*B), 3, "l2.s3")
    says(f, "screens[4].explain.text", wgini(*C), 3, "l2.s4"); says(f, "screens[4].explain.text", 0.5 - wgini(*C), 3, "l2.s4"); says(f, "screens[4].explain.text", gini(C[1]), 4, "l2.s4")
    g5 = gini((30, 10)) - wgini((18, 0), (12, 10))
    check("l2.s5", f, "screens[5].widget.answer", abs(G(f, "screens[5].widget.answer") - g5) < 1e-4, f"{g5}")
    check("l2.s5", f, "screens[5].widget.wrong[1].value", abs(G(f, "screens[5].widget.wrong[1].value") - (gini((30, 10)) - (0 + gini((12, 10))) / 2)) < 1e-3)
    says(f, "screens[6].explain.text", math.log2(3), 3, "l2.s6"); says(f, "screens[6].explain.text", gini((10, 6, 4)), 2, "l2.s6")
    says(f, "screens[7].explain.text", 1 - went(*A), 3, "l2.s7"); says(f, "screens[7].explain.text", 1 - went(*B), 3, "l2.s7")
    g11 = gini((80, 120)) - wgini((15, 105), (65, 15))
    check("l2.s11", f, "screens[11].widget.answer", abs(G(f, "screens[11].widget.answer") - g11) < 1e-4, f"{g11}")
    says(f, "screens[11].explain.text", g11 / 0.48 * 100, 0, "l2.s11")
    # best split of the 12 loans is leverage <= 3 with gain 0.209921, the largest of any split
    best = (None, None, 0.0)
    for j in range(2):
        col = [r[j] for r in X12]; vals = sorted(set(col))
        for a, b in zip(vals, vals[1:]):
            t = (a + b) / 2
            L = [y12[i] for i in range(12) if col[i] <= t]; R = [y12[i] for i in range(12) if col[i] > t]
            g = gini((sum(y12), 12 - sum(y12))) - wgini((sum(L), len(L) - sum(L)), (sum(R), len(R) - sum(R)))
            if g > best[2] + 1e-12:
                best = (j, t, g)
    check("l2.s9", f, "screens[9].explain.text", best[0] == 0 and abs(best[1] - 3.0) < 1e-9 and f"{best[2]:.6f}" in G(f, "screens[9].explain.text"), f"best split {best}")
    t = DecisionTreeClassifier(max_depth=1, random_state=0).fit(X12, y12).tree_
    drop = t.impurity[0] - (t.n_node_samples[1] * t.impurity[1] + t.n_node_samples[2] * t.impurity[2]) / 12
    check("l2.s9", f, "screens[9].widget.how", abs(drop - best[2]) < 1e-9, "scikit-learn's impurity drop differs")
    # Monte Carlo: Gini and entropy rank two candidate splits the same way about 97 in 100; different root splits about 1 in 5 (books of 150 to 300)
    ns = prelude_ns("l1", "screens[9].widget.prelude")
    rng = np.random.default_rng(20261201); agree = tot = 0; diff = books = 0
    for b in range(1500):
        n = int(rng.integers(150, 301)); X, y = ns["make_loans"](10_000 + b, n)
        cands = []
        for j in range(2):
            v = np.unique(X[:, j]); mids = (v[:-1] + v[1:]) / 2
            order = np.argsort(X[:, j], kind="stable"); ys = y[order]; xs = X[order, j]
            c1 = np.cumsum(ys); n1 = c1[-1]
            idx = np.searchsorted(xs, mids, side="right")
            l1 = c1[idx - 1]; ln = idx; r1 = n1 - l1; rn = n - ln
            def imp(k, m_, kind):
                p = k / m_
                if kind == "g":
                    return 2 * p * (1 - p)
                with np.errstate(divide="ignore", invalid="ignore"):
                    return -(np.where(p > 0, p * np.log2(p), 0) + np.where(p < 1, (1 - p) * np.log2(1 - p), 0))
            gg = imp(n1, n, "g") - (ln * imp(l1, ln, "g") + rn * imp(r1, rn, "g")) / n
            ge = imp(n1, n, "e") - (ln * imp(l1, ln, "e") + rn * imp(r1, rn, "e")) / n
            cands += [(j, m_, a_, b_) for m_, a_, b_ in zip(mids, gg, ge)]
        cg = np.array([c[2] for c in cands]); ce = np.array([c[3] for c in cands])
        books += 1; diff += int(np.argmax(cg) != np.argmax(ce))
        i = rng.integers(0, len(cands), 40); k = rng.integers(0, len(cands), 40); keep = i != k
        sg = np.sign(cg[i] - cg[k])[keep]; se_ = np.sign(ce[i] - ce[k])[keep]
        agree += int((sg == se_).sum()); tot += int(keep.sum())
    pa, pd = agree / tot, diff / books
    for p in ("screens[7].explain.text", "quiz[2].widget.options[1].why"):
        check("l2.mc97", f, p, 0.955 <= pa <= 0.985, f"pairs ranked the same way: {pa:.3f} (text: about 97 in 100)")
    check("l2.mc20", f, "screens[7].explain.text", 0.14 <= pd <= 0.27, f"different root split on {pd:.3f} of books (text: about one in five)")
    print(f"   l2 MC: same ranking {pa:.3f} over {tot} pairs; different root split {pd:.3f} over {books} books")

    section("L1 l3")
    f = "l3"
    ns = prelude_ns(f, "screens[4].widget.prelude")
    X, y = ns["make_loans"](3, 500); Xtr, ytr, Xte, yte = X[:300], y[:300], X[300:], y[300:]
    tr, te = [], []
    for d in list(range(1, 15)) + [None]:
        m = DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xtr, ytr)
        tr.append(round(1 - m.score(Xtr, ytr), 4)); te.append(round(1 - m.score(Xte, yte), 4))
    check("l3.s0", f, "screens[0].canvas.params.series", np.allclose(tr, G(f, "screens[0].canvas.params.series[0].values"), atol=1e-4) and np.allclose(te, G(f, "screens[0].canvas.params.series[1].values"), atol=1e-4), "depth curves differ")
    check("l3.s0", f, "screens[0].widget.answer", int(np.argmin(te)) + 1 == G(f, "screens[0].widget.answer"))
    X120, y120 = Xtr[:120], ytr[:120]
    full = DecisionTreeClassifier(random_state=0).fit(X120, y120)
    accs = [DecisionTreeClassifier(max_depth=d, random_state=0).fit(X120, y120).score(X120, y120) for d in (1, 3)]
    nl = [DecisionTreeClassifier(max_depth=d, random_state=0).fit(X120, y120).get_n_leaves() for d in (1, 3, None)]
    check("l3.s1", f, "screens[1].canvas.params.nl", nl == G(f, "screens[1].canvas.params.nl"), f"leaves {nl}")
    check("l3.s1", f, "screens[1].widget.wrong", abs(accs[0] - 0.725) < 1e-9 and abs(accs[1] - 0.8) < 1e-9, f"{accs}")
    says(f, "screens[1].explain.text", full.score(Xte, yte), 0, "l3.s1", pct=True, why="(unlimited tree on the 120 loans, test accuracy)")
    says(f, "screens[1].explain.text", 1 - yte.mean(), 0, "l3.s1", pct=True, why="(repaid share of the test loans)")
    m20 = DecisionTreeClassifier(min_samples_leaf=20, random_state=0).fit(Xtr, ytr)
    check("l3.s2", f, "screens[2].explain.text", m20.get_n_leaves() == 10, f"{m20.get_n_leaves()} leaves")
    says(f, "screens[2].explain.text", m20.score(Xte, yte), 0, "l3.s2", pct=True)
    says(f, "screens[2].explain.text", DecisionTreeClassifier(random_state=0).fit(Xtr, ytr).score(Xte, yte), 0, "l3.s2", pct=True)
    m151 = DecisionTreeClassifier(min_samples_leaf=151, random_state=0).fit(Xtr, ytr)
    check("l3.s3", f, "screens[3].widget.answer", m151.get_n_leaves() == 1)
    says(f, "screens[3].explain.text", m151.score(Xte, yte), 0, "l3.s3", pct=True)
    cvs = [cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xtr, ytr, cv=5).mean() for d in (1, 2, 3, 4, 6, 8)]
    check("l3.s6", f, "screens[6].canvas.params.rows", [f"{v:.4f}" for v in cvs] == G(f, "screens[6].canvas.params.rows")[0][1:], f"{cvs}")
    X1, y1 = ns["make_one_threshold"](2)
    c1 = [cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), X1, y1, cv=5).mean() for d in (1, 2, 3, 6)]
    for v in c1[:2]:
        says(f, "screens[6].explain.text", v, 1, "l3.s6", pct=True)
    for v in c1[:3]:
        says(f, "quiz[3].explain.text", v, 1, "l3.q3", pct=True)
    says(f, "quiz[3].widget.options[1].why", c1[3], 1, "l3.q3", pct=True)
    path = DecisionTreeClassifier(random_state=0).cost_complexity_pruning_path(Xtr, ytr)
    line = G(f, "screens[8].canvas.params.lines")[2]
    check("l3.s8", f, "screens[8].canvas.params.lines", line == f"({len(path.ccp_alphas)}, array([{', '.join(f'{a:.4f}' for a in path.ccp_alphas[-4:])}]))", f"{len(path.ccp_alphas)} {path.ccp_alphas[-4:].round(4)}")
    p01 = DecisionTreeClassifier(ccp_alpha=0.01, random_state=0).fit(Xtr, ytr)
    says(f, "screens[8].explain.text", p01.score(Xtr, ytr), 1, "l3.s8", pct=True); says(f, "screens[8].explain.text", p01.score(Xte, yte), 1, "l3.s8", pct=True)
    # ccp_alpha prunes branches whose break-even is AT MOST alpha (scikit-learn): at alpha equal to a path value the cut is made
    a = path.ccp_alphas[-3]
    n_at = DecisionTreeClassifier(ccp_alpha=a, random_state=0).fit(Xtr, ytr).get_n_leaves(); n_below = DecisionTreeClassifier(ccp_alpha=a * (1 - 1e-9), random_state=0).fit(Xtr, ytr).get_n_leaves()
    check("l3.s8", f, "screens[8].prose", n_at < n_below and has(f, "screens[8].prose", "at most"), f"leaves at the break-even {n_at}, just below {n_below}")
    # pruning example: branch R 0.040 with leaves 0.012, 0, 0 and inner node 0.016
    check("l3.s7", f, "screens[7].widget.answer", abs(G(f, "screens[7].widget.answer") - (0.040 - 0.012) / 2) < 1e-12 and (0.016 - 0) / 1 > 0.014, "weakest link is not the whole branch")
    says(f, "screens[10].widget.accept", 300 / 2 ** 14, 2, "l3.s10")
    check("l3.s10", f, "screens[10].widget.answer", abs(G(f, "screens[10].widget.answer") - 300 / 2 ** 14) < 5e-5)
    # high variance of one deep tree across bootstrap samples, against a stump (quiz 1)
    rng = np.random.default_rng(5); pd_, ps_ = [], []
    for b in range(200):
        i = rng.integers(0, 300, 300)
        st = DecisionTreeClassifier(max_depth=1, random_state=0).fit(Xtr[i], ytr[i])
        pd_.append(DecisionTreeClassifier(random_state=0).fit(Xtr[i], ytr[i]).predict_proba(Xte)[:, 1]); ps_.append(st.predict_proba(Xte)[:, 1]); pd_[-1] = pd_[-1]; ps_[-1] = ps_[-1]
        st_feat = locals().get("st_feat", []) + [int(st.tree_.feature[0])]
    vd, vs = np.var(pd_, axis=0).mean(), np.var(ps_, axis=0).mean()
    check("l3.q1", f, "quiz[1].explain.text", vd > 5 * vs and np.mean(np.array(st_feat) == 0) > 0.9, f"variance of P(default) across resamples: deep {vd:.3f}, stump {vs:.4f}; stump root on leverage {np.mean(np.array(st_feat) == 0):.2f}")

    section("L1 l4")
    f = "l4"
    ns = prelude_ns(f, "screens[7].widget.prelude")
    xs = [10, 13, 16, 19, 22, 26, 30, 34]; ys = [11, 13, 12, 16, 24, 27, 22, 23]
    check("l4.s1", f, "screens[1].prose", sse(ys) == 270 and np.mean(ys) == 18.5)
    for r in G(f, "screens[1].canvas.params.rows"):
        t = float(r[0].rstrip("%")); left = [b for a, b in zip(xs, ys) if a <= t]; right = [b for a, b in zip(xs, ys) if a > t]
        check("l4.s1", f, "screens[1].canvas.params.rows", abs(sse(left) + sse(right) - float(r[1])) < 0.051, f"{r} vs {sse(left) + sse(right):.2f}")
    t8 = DecisionTreeRegressor(max_depth=1, random_state=0).fit(np.array(xs).reshape(-1, 1), ys)
    check("l4.s1", f, "screens[1].explain.text", abs(t8.tree_.threshold[0] - 20.5) < 1e-9)
    X, y = ns["make_vol"](1, 300); Xtr, ytr, Xte, yte = X[:200, :1], y[:200], X[200:, :1], y[200:]
    mse = lambda m, A, b: float(np.mean((m.predict(A) - b) ** 2))
    ms = [DecisionTreeRegressor(max_depth=d, random_state=0).fit(Xtr, ytr) for d in (1, 2, 3, 4)]
    check("l4.s2", f, "screens[2].canvas.params.nl", [m.get_n_leaves() for m in ms] == G(f, "screens[2].canvas.params.nl"))
    for m in ms[1:]:
        says(f, "screens[2].explain.text", mse(m, Xte, yte), 2, "l4.s2")
    fl = [DecisionTreeRegressor(min_samples_leaf=k, random_state=0).fit(Xtr, ytr) for k in (1, 10, 40)]
    check("l4.s3", f, "screens[3].canvas.params.nl", [m.get_n_leaves() for m in fl] == G(f, "screens[3].canvas.params.nl"))
    says(f, "screens[3].explain.text", mse(fl[0], Xtr, ytr), 2, "l4.s3"); says(f, "screens[3].explain.text", mse(fl[0], Xte, yte), 1, "l4.s3"); says(f, "screens[3].explain.text", mse(fl[2], Xte, yte), 2, "l4.s3")
    d3 = ms[2]; line = LinearRegression().fit(Xtr, ytr)
    says(f, "screens[4].widget.options[0].text", float(d3.predict([[60]])[0]), 2, "l4.s4")
    check("l4.s4", f, "screens[4].widget.options[0].text", d3.predict([[60]])[0] == d3.predict([[40]])[0])
    says(f, "screens[4].widget.options[3].text", float(ytr.max()), 2, "l4.s4")
    says(f, "screens[4].prose", float(line.intercept_), 3, "l4.s4"); says(f, "screens[4].prose", float(line.coef_[0]), 4, "l4.s4")
    says(f, "screens[4].explain.text", float(line.predict([[60]])[0]), 2, "l4.s4")
    check("l4.s4", f, "screens[4].prose", Xtr.min() >= 8 and Xtr.max() <= 40)
    root_t = DecisionTreeRegressor(max_depth=1, random_state=0).fit(Xtr, ytr).tree_.threshold[0]
    between = int(((Xtr[:, 0] > min(root_t, 26.0)) & (Xtr[:, 0] <= max(root_t, 26.0))).sum())
    check("l4.s7how", f, "screens[7].widget.how", between == 0, f"scikit-learn's root threshold {root_t:.3f}: {between} training days lie between it and 26.0")
    # screen 11 (index 10): depth-2 tree on both features, 200 days
    m2 = DecisionTreeRegressor(max_depth=2, random_state=0).fit(X[:200], y[:200])
    txt = export_text(m2, feature_names=["vol", "volume"], decimals=1).rstrip("\n").split("\n")
    check("l4.s10", f, "screens[10].canvas.params.lines", [re.sub(r"(\d+\.\d)\d*", r"\1", l) for l in txt] == [re.sub(r"(\d+\.\d)\d*", r"\1", l) for l in G(f, "screens[10].canvas.params.lines")], "printed tree differs: " + " / ".join(txt))
    p80 = float(m2.predict([[80, 4]])[0])
    check("l4.s10", f, "screens[10].widget.answer", abs(G(f, "screens[10].widget.answer") * 100 - p80) < 0.006, f"forecast {p80:.3f}")
    pr = G(f, "screens[10].prose")
    check("l4.s10", f, "screens[10].prose", abs(y[:200].min() - 3) < 0.6 and abs(y[:200].max() - 39) < 0.6, f"training targets run {y[:200].min():.2f} to {y[:200].max():.2f}; prose: {re.findall(r'about [^.]*', pr)[:1]}")
    says(f, "screens[10].explain.text", float(y[:200].max()), 1, "l4.s10")
    # tree against line on fresh seeds (screen 6, index 5, and quiz 2)
    def tvl(maker, seed, depth=3, ntr=60, n=100):
        A, b = maker(seed, n)
        t = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(A[:ntr], b[:ntr]); l = LinearRegression().fit(A[:ntr], b[:ntr])
        return mse(t, A[ntr:], b[ntr:]), mse(l, A[ntr:], b[ntr:])
    t1, l1 = tvl(ns["make_linear"], 1); t2, l2 = tvl(ns["make_step"], 1)
    rows = G(f, "screens[5].canvas.params.rows")
    check("l4.s5", f, "screens[5].canvas.params.rows", [f"{t1:.2f}", f"{l1:.2f}"] == rows[0][1:] and [f"{t2:.2f}", f"{l2:.2f}"] == rows[1][1:], f"{t1, l1, t2, l2}")
    wl = np.mean([(lambda r: r[1] < r[0])(tvl(ns["make_linear"], s)) for s in range(100, 400)])
    wt = np.mean([(lambda r: r[0] < r[1])(tvl(ns["make_step"], s)) for s in range(100, 400)])
    check("l4.s5mc", f, "screens[5].explain.text", wl > 0.85 and wt > 0.85, f"fresh seeds: line wins on make_linear {wl:.2f}, tree wins on make_step {wt:.2f}")
    gl = np.median([(lambda r: r[0] - r[1])(tvl(ns["make_linear"], s)) for s in range(100, 400)]); gs = np.median([(lambda r: r[1] - r[0])(tvl(ns["make_step"], s)) for s in range(100, 400)])
    why = G(f, "screens[5].widget.options[3].why")
    check("l4.s5gap", f, "screens[5].widget.options[3].why", not ("about 7 and 10" in why and "these" not in why and (gl < 3.5 or gs < 5.0 or wt < 0.9)),
          f"'about 7 and 10 units' is the two printed panels only: on 300 fresh seeds the median gaps are {gl:.1f} and {gs:.1f}, and the tree wins on the step on {wt:.2f} of seeds; the line gives the size as the reason the gaps are not noise without saying so")
    w40 = np.mean([(lambda r: r[1] < r[0])(tvl(ns["make_linear"], s, depth=4, ntr=40, n=140)) for s in range(100, 400)])
    check("l4.q2mc", f, "quiz[2].widget.options[0].text", w40 > 0.9, f"line beats a depth-4 tree on 40 rows on {w40:.2f} of seeds")
    firsts = [DecisionTreeRegressor(max_depth=1, random_state=0).fit(*(lambda A, b: (A[:60], b[:60]))(*ns["make_step"](s))).tree_.threshold[0] for s in range(100, 300)]
    check("l4.s5mc", f, "screens[5].explain.text", np.mean(np.abs(np.array(firsts) - 25) < 2.5) > 0.9, f"first split within 2.5 of 25 on {np.mean(np.abs(np.array(firsts) - 25) < 2.5):.2f} of seeds")
    print(f"   l4 MC: line wins linear {wl:.3f}; tree wins step {wt:.3f}; line beats depth-4 on 40 rows {w40:.3f}")
    check("l4.q1", f, "quiz[1].widget.answer", abs(G(f, "quiz[1].widget.answer") * 100 - np.mean([18, 22, 19, 25])) < 1e-9)

    section("L1 review, homework, problems")
    f = "review-1"
    check("r1", f, "items[1].widget.answer", abs(G(f, "items[1].widget.answer") - gini((6, 2))) < 1e-9)
    says(f, "items[2].explain.text", 0.5 - wgini((9, 3), (1, 7)), 4, "r1")
    check("r1", f, "items[7].widget.answer", G(f, "items[7].widget.answer") == sse([2, 4, 10, 12]) - sse([2, 4]) - sse([10, 12]))
    check("r1", f, "items[8].widget.answer", abs(G(f, "items[8].widget.answer") - (0.05 - 0.02) / 3) < 1e-12)
    f = "homework-1"
    check("h1", f, "items[0].widget.answer", abs(G(f, "items[0].widget.answer") - (1 - went((6, 2), (2, 6)))) < 1e-4)
    t6 = [3, 5, 4, 12, 14, 13]
    check("h1", f, "items[2].widget.answer", G(f, "items[2].widget.answer") == max(sse(t6) - sse(t6[:k]) - sse(t6[k:]) for k in range(1, 6)))
    # h-monotone: log keeps partitions and predictions
    Xl = [[math.log(a), b] for a, b in X12]
    a_, b_ = DecisionTreeClassifier(random_state=0).fit(X12, y12), DecisionTreeClassifier(random_state=0).fit(Xl, y12)
    check("h1", f, "items[3].explain.text", list(a_.apply(X12)) == list(b_.apply(Xl)) and abs(b_.tree_.threshold[0] - (math.log(2.8) + math.log(3.2)) / 2) < 1e-6, "log transform changed the tree")
    # h-builder: expected values of tests 1 to 7 come from scikit-learn
    spec = G(f, "items[4].widget"); ns = {}; exec(spec["prelude"], ns)
    def sk_rules(Xa, ya):
        m = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xa, ya); t = m.tree_
        def rec(i):
            if t.children_left[i] == -1:
                return {"leaf": int(np.argmax(t.value[i][0]) if len(m.classes_) > 1 else m.classes_[0])}
            return {"feature": int(t.feature[i]), "threshold": round(float(t.threshold[i]), 6), "left": rec(t.children_left[i]), "right": rec(t.children_right[i])}
        return rec(0), m
    for k, (Xa, ya) in ((0, (X12, y12)), (2, (ns["X40"], ns["y40"]))):
        r, m = sk_rules(Xa, ya)
        check("h1.sk", f, f"items[4].widget.tests[{k}].expect", r == eval(spec["tests"][k]["expect"]), f"scikit-learn rules {r}")
    for k, s in ((4, 2), (5, 8)):
        Xa, ya = ns["make_loans"](s, 60); m = DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xa[:40], ya[:40])
        check("h1.sk", f, f"items[4].widget.tests[{k}].expect", [int(v) for v in m.predict(Xa[40:])] == eval(spec["tests"][k]["expect"]))
    # h-honest: on make_updays(7) the test rows prefer depth 8 and walk-forward CV picks 2; base rates quoted in explain
    from sklearn.model_selection import TimeSeriesSplit
    sp = G(f, "items[5].widget"); ns = {}; exec(sp["prelude"], ns)
    Xa, ya = ns["make_updays"](7); depths = [1, 2, 3, 5, 8]
    tes = [DecisionTreeClassifier(max_depth=d, random_state=0).fit(Xa[:300], ya[:300]).score(Xa[300:], ya[300:]) for d in depths]
    cvv = [cross_val_score(DecisionTreeClassifier(max_depth=d, random_state=0), Xa[:300], ya[:300], cv=TimeSeriesSplit(n_splits=5)).mean() for d in depths]
    check("h1.t4", f, "items[5].feedback.byKey.test-4", depths[int(np.argmax(tes))] == 8 and depths[int(np.argmax(cvv))] == 2, f"test accuracies {tes}, CV {cvv}")
    Xa, ya = ns["make_updays"](3)
    says(f, "items[5].explain.text", max(ya[300:].mean(), 1 - ya[300:].mean()), 0, "h1", pct=True, why="(best constant on the 100 test days)")
    check("h1", f, "items[5].explain.text", ya[300:].mean() < 0.5 or "always-down" not in G(f, "items[5].explain.text"), f"up share of the test days {ya[300:].mean():.2f}")
    f = "problems-1"
    check("p1", f, "items[0].parts[2].widget.answer", abs(G(f, "items[0].parts[2].widget.answer") - wgini((14, 8), (4, 34))) < 5e-4)
    check("p1", f, "items[0].parts[3].widget.answer", abs(G(f, "items[0].parts[3].widget.answer") - (gini((18, 42)) - wgini((14, 8), (4, 34)))) < 5e-4)
    c = [5, 7, 6, 13, 9, 20]; drops = [sse(c) - sse(c[:k]) - sse(c[k:]) for k in range(1, 6)]
    check("p1", f, "items[1].parts[1].explain.text", all(norm(f"{d:g}") in G(f, "items[1].parts[1].explain.text") for d in drops), f"{drops}")
    check("p1", f, "items[1].parts[3].widget.answer", G(f, "items[1].parts[3].widget.answer") == max(drops[1:4]))
    R27, R20, R5 = 27 / 400 * gini((18, 9)), 20 / 400 * gini((18, 2)), 5 / 400 * gini((3, 2))
    check("p1", f, "items[2].parts[2].widget.answer", abs(G(f, "items[2].parts[2].widget.answer") - (R20 - R5)) < 1e-9 and abs(G(f, "items[2].parts[3].widget.answer") - (R27 - R20)) < 1e-9 and (R27 - R5) / 2 > R20 - R5)
    # at alpha 0.016 the cheapest subtree of the branch is the one with the inner node cut
    costs = {3: R5 + 3 * 0.016, 2: R20 + 2 * 0.016, 1: R27 + 0.016}
    check("p1", f, "items[2].parts[4].widget.answer", min(costs, key=costs.get) == 2 and G(f, "items[2].parts[4].widget.answer") == 10, f"{costs}")
    gaps = [(-1.4, 0), (-0.9, 0), (-0.6, 0), (-0.2, 0), (0.5, 0), (2.4, 0), (0.3, 1), (0.9, 1), (1.2, 1), (1.7, 1)]
    gx = [[a] for a, _ in gaps]; gy = [b for _, b in gaps]
    def gsplit(t, fn):
        L = [b for a, b in gaps if a <= t]; R = [b for a, b in gaps if a > t]
        return fn((sum(gy), 10 - sum(gy))) - sum(len(S) / 10 * fn((sum(S), len(S) - sum(S))) for S in (L, R))
    check("p1", f, "items[3].parts[1].widget.answer", abs(G(f, "items[3].parts[1].widget.answer") - gsplit(0.05, gini)) < 5e-4 and abs(G(f, "items[3].parts[2].widget.answer") - gsplit(0.7, gini)) < 5e-4)
    check("p1", f, "items[3].parts[3].widget.answer", abs(G(f, "items[3].parts[3].widget.answer") - gsplit(0.05, ent)) < 5e-4)
    check("p1", f, "items[3].parts[4].widget.answer", DecisionTreeClassifier(random_state=0).fit(gx, gy).get_n_leaves() == G(f, "items[3].parts[4].widget.answer"))


# ================================================================ LEVEL 2
def level2():
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.ensemble import BaggingClassifier, RandomForestClassifier, RandomForestRegressor
    from sklearn.model_selection import cross_val_score
    from sklearn.inspection import permutation_importance
    section("L2 l5")
    f = "l5"
    mk = prelude_ns(f, "screens[6].widget.prelude")["make_loans"]
    X, y = mk(1, 400); Xn, yn = mk(2, 2000)
    ser = G(f, "screens[1].canvas.params.series[0].values")
    bag = BaggingClassifier(DecisionTreeClassifier(), n_estimators=100, random_state=0).fit(X, y)
    P = np.array([e.predict_proba(Xn)[:, 1] for e in bag.estimators_])
    cur = [1 - np.mean((P[:b].mean(0) > 0.5) == yn) for b in range(1, 101)]
    check("l5.s1", f, "screens[1].canvas.params.series[0].values", np.allclose(cur, ser, atol=1e-9), "bagging curve differs")
    one = 1 - DecisionTreeClassifier(random_state=0).fit(X, y).score(Xn, yn)
    check("l5.s1", f, "screens[1].canvas.params.series[1].values", abs(one - G(f, "screens[1].canvas.params.series[1].values")[0]) < 1e-9, f"{one}")
    for B, path in ((1, "screens[1].explain.text"), (20, "screens[1].explain.text"), (100, "screens[1].explain.text"), (50, "screens[1].widget.options[2].why"), (93, "screens[8].prose"), (20, "screens[8].widget.options[3].why")):
        says(f, path, cur[B - 1], 4, "l5.s1")
    check("l5.s1", f, "screens[1].widget.options[1].why", max(cur[40:]) - min(cur[40:]) < 0.015 and cur[99] <= cur[40], f"spread past 40 trees {max(cur[40:]) - min(cur[40:]):.4f}")
    check("l5.s8", f, "screens[8].widget.options[1].why", round((cur[99] - cur[92]) * 2000) == 6, f"{(cur[99] - cur[92]) * 2000:.1f} loans")
    # one bootstrap tree against the tree grown on all rows, over fresh books (screen 3 byKey.seed)
    dif = []
    for s in range(50, 170):
        A, b = mk(s, 400); T, t = mk(s + 1000, 2000); i = np.random.default_rng(s).integers(0, 400, 400)
        dif.append(DecisionTreeClassifier(random_state=0).fit(A, b).score(T, t) - DecisionTreeClassifier(random_state=0).fit(A[i], b[i]).score(T, t))
    z = np.mean(dif) / (np.std(dif) / math.sqrt(len(dif)))
    for p in ("screens[2].feedback.byKey.seed", "screens[2].widget.options[2].why"):
        check("l5.s2mc", f, p, z > 3, f"bootstrap tree worse by {np.mean(dif):.4f} on average, z = {z:.1f}")
    print(f"   l5 MC: one bootstrap tree is worse than the full tree by {np.mean(dif):.4f} (z {z:.1f}, 120 books)")
    check("l5.s3", f, "screens[3].widget.answer", sorted(G(f, "screens[3].widget.answer")) == sorted(f"k{i}" for i in set(range(10)) - set(G(f, "screens[5].canvas.params.cells"))))
    says(f, "screens[4].explain.text", 0.9 ** 10, 3, "l5.s4"); says(f, "screens[4].explain.text", (1 - 1 / 400) ** 400, 3, "l5.s4")
    check("l5.s2", f, "screens[2].explain.text", round(400 * (1 - (1 - 1 / 400) ** 400)) == 253)
    # stumps
    st = BaggingClassifier(DecisionTreeClassifier(max_depth=1), n_estimators=100, random_state=0).fit(X, y)
    Ps = np.array([e.predict_proba(Xn)[:, 1] for e in st.estimators_]); cs = [1 - np.mean((Ps[:b].mean(0) > 0.5) == yn) for b in range(1, 101)]
    s1 = 1 - DecisionTreeClassifier(max_depth=1, random_state=0).fit(X, y).score(Xn, yn)
    vals = G(f, "screens[7].canvas.state.values")
    check("l5.s7", f, "screens[7].canvas.state.values", abs(vals["one"]["stump"] - s1) < 1e-9 and abs(vals["bag"]["stump"] - cs[99]) < 1e-9 and abs(vals["one"]["deep"] - one) < 1e-9 and abs(vals["bag"]["deep"] - cur[99]) < 1e-9, f"{s1, cs[99], one, cur[99]}")
    check("l5.s7", f, "screens[7].widget.options[3].why", abs(cs[1] - cs[99]) < 1e-9 and 0.24 <= min(cs[9:]) and max(cs[9:]) <= 0.2606 and all(e.tree_.feature[0] == 0 for e in st.estimators_), f"stump curve {min(cs[9:]):.4f} to {max(cs[9:]):.4f}, B=2 {cs[1]:.4f}")
    th = np.array([e.tree_.threshold[0] for e in st.estimators_]); lo, hi = np.quantile(th, [0.05, 0.95])
    from statistics import NormalDist
    between = NormalDist().cdf(hi) - NormalDist().cdf(lo)
    for ff, p, phrase in ((f, "screens[7].explain.text", "near the same point"), (f, "screens[7].hints[1].text", "near the same value"), ("homework-2", "items[6].explain.text", "nearly the same single split")):
        check("l5.stumpthr", ff, p, not (phrase in G(ff, p) and hi - lo > 0.5),
              f"'{phrase}': all 100 bootstrap stumps split on leverage, but 90% of their thresholds run from {lo:.2f} to {hi:.2f} (z-scores), an interval holding {between:.0%} of loans")
    gd, gs = [], []
    for s in range(50, 62):
        A, b = mk(s, 400); T, t = mk(s + 1000, 2000)
        gd.append(BaggingClassifier(DecisionTreeClassifier(), n_estimators=100, random_state=0).fit(A, b).score(T, t) - DecisionTreeClassifier(random_state=0).fit(A, b).score(T, t))
        gs.append(BaggingClassifier(DecisionTreeClassifier(max_depth=1), n_estimators=100, random_state=0).fit(A, b).score(T, t) - DecisionTreeClassifier(max_depth=1, random_state=0).fit(A, b).score(T, t))
    for ff, p in ((f, "screens[7].widget.options[0].text"), (f, "quiz[3].explain.text"), ("homework-2", "items[6].widget.options[0].text")):
        check("l5.s7mc", ff, p, min(gd) > 0.02 and np.mean(gs) < 0.01 and all(a > b for a, b in zip(gd, gs)), f"bagging gain on fresh books: deep {np.mean(gd):.3f} (min {min(gd):.3f}), stumps {np.mean(gs):.3f}")
    print(f"   l5 MC: bagging gain deep {np.mean(gd):.3f}, stumps {np.mean(gs):.4f} (12 fresh books)")
    check("l5.s9", f, "screens[9].widget.answer", abs(G(f, "screens[9].widget.answer") - 0.30 / 3) < 1e-12)
    says(f, "screens[11].prose", 4.0 / math.sqrt(50), 2, "l5.s11")
    check("l5.q1", f, "quiz[1].widget.answer", abs(G(f, "quiz[1].widget.answer") - 1000 * (1 - (1 - 1 / 1000) ** 1000)) < 1)
    check("l5.q2", f, "quiz[2].explain.text", abs((0.95 + 4 * 0.45) / 5 - 0.55) < 1e-12)

    section("L2 l6")
    f = "l6"
    X9, y9 = mk(9, 400)
    names = ["leverage", "cover", "margin", "vol", "short", "drawdown", "size", "age"]
    rows = G(f, "screens[0].canvas.params.rows"); roots = {}
    for mf, col in ((None, 1), (2, 2)):
        rf = RandomForestClassifier(n_estimators=100, max_features=mf, random_state=0).fit(X9, y9)
        roots[mf] = [int(e.tree_.feature[0]) for e in rf.estimators_]
        got = [f"{names[e.tree_.feature[0]]} ≤ {e.tree_.threshold[0]:.2f}".replace("-", "−") for e in rf.estimators_[:6]]
        check("l6.s0", f, "screens[0].canvas.params.rows", got == [r[col] for r in rows], f"{got}")
    check("l6.s0", f, "screens[0].canvas.state.caption", all(r == 0 for r in roots[None]))
    check("l6.s5", f, "screens[5].canvas.state.caption", sum(r == 0 for r in roots[2]) == 25, f"{sum(r == 0 for r in roots[2])} roots on leverage")
    check("l6.s5", f, "screens[5].widget.answer", abs(G(f, "screens[5].widget.answer") - (1 - math.comb(7, 2) / math.comb(8, 2))) < 1e-12)
    check("l6.s3", f, "screens[3].widget.answer", abs(G(f, "screens[3].widget.answer") - 0.04 * 0.175) < 1e-12)
    # rho and sigma^2 of pairs of trees on fresh books (screen 4, index 3): the printed figures to sampling error
    Xq = Xn[:400]; est = {}
    for mf in (None, 2):
        A, B = [], []
        for s in range(400):
            Xa, ya = mk(5000 + s, 400); r = np.random.default_rng(90000 + s); i = r.integers(0, 400, 400); j = r.integers(0, 400, 400)
            A.append(DecisionTreeClassifier(max_features=mf, random_state=2 * s).fit(Xa[i], ya[i]).predict_proba(Xq)[:, 1])
            B.append(DecisionTreeClassifier(max_features=mf, random_state=2 * s + 1).fit(Xa[j], ya[j]).predict_proba(Xq)[:, 1])
        A, B = np.array(A), np.array(B); var = (A.var(0) + B.var(0)) / 2; cov = ((A - A.mean(0)) * (B - B.mean(0))).mean(0)
        est[mf] = (var.mean(), cov.mean() / var.mean())
    pr = "screens[3].prose"
    check("l6.s3mc", f, pr, abs(est[None][0] - 0.146) < 0.01 and abs(est[None][1] - 0.11) < 0.03 and abs(est[2][0] - 0.175) < 0.01 and abs(est[2][1] - 0.04) < 0.02,
          f"400 fresh books: bagged sigma2 {est[None][0]:.3f}, rho {est[None][1]:.3f}; m = 2 sigma2 {est[2][0]:.3f}, rho {est[2][1]:.3f}")
    check("l6.s3mc", f, "screens[3].explain.text", est[2][0] > est[None][0] and est[2][1] < est[None][1] and est[2][0] * est[2][1] < 0.75 * est[None][0] * est[None][1], "noisier trees, lower correlation, lower floor")
    print(f"   l6 MC: bagged sigma2 {est[None][0]:.3f} rho {est[None][1]:.3f}; m=2 sigma2 {est[2][0]:.3f} rho {est[2][1]:.3f}")
    errs = [round(1 - RandomForestClassifier(n_estimators=100, max_features=m, random_state=0).fit(X9, y9).score(Xn, yn), 4) for m in range(1, 9)]
    check("l6.s6", f, "screens[6].canvas.params.series[0].values", errs == G(f, "screens[6].canvas.params.series[0].values"), f"{errs}")
    gap = round((errs[7] - errs[1]) * 100, 2)   # 1.55 points: printed to one decimal as 1.6 (half up)
    check("l6.s6", f, "screens[6].explain.text", abs(gap - 1.55) < 1e-9 and "1.6 points" in G(f, "screens[6].explain.text"), f"gap {gap}")
    # the round-2 fix: m = 2 against m = 8 on 200 fresh books
    g = []
    for s in range(200):
        Xa, ya = mk(3000 + s, 400); Xt, yt = mk(13000 + s, 2000)
        g.append(RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(Xa, ya).score(Xt, yt) - RandomForestClassifier(n_estimators=100, max_features=8, random_state=0).fit(Xa, ya).score(Xt, yt))
    g = np.array(g); se = g.std() / math.sqrt(len(g))
    txt = G(f, "screens[6].explain.text")
    check("l6.s6mc", f, "screens[6].explain.text", "about 0.8 points" in txt and abs(100 * g.mean() - 0.8) < 0.2 and "five in six" in txt and abs(np.mean(g > 0) - 5 / 6) < 0.07,
          f"200 fresh books: mean gain {100 * g.mean():.2f} points (se {100 * se:.2f}), m = 2 wins {np.mean(g > 0):.2f}, ties {np.mean(g == 0):.2f}")
    print(f"   l6 MC: m=2 gain {100 * g.mean():.2f} pts (se {100 * se:.2f}); wins {np.mean(g > 0):.3f}, ties {np.mean(g == 0):.3f}, loses {np.mean(g < 0):.3f}")
    a = RandomForestClassifier(n_estimators=10, max_features=1, random_state=0).fit(X9, y9); b = RandomForestClassifier(n_estimators=10, max_features=8, random_state=0).fit(X9, y9)
    check("l6.s7", f, "screens[7].prose", all(np.array_equal(u, v) for u, v in zip(a.estimators_samples_, b.estimators_samples_)), "resamples differ between m values")
    rf2 = RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(X9, y9); v = rf2.predict_proba(Xn)[:, 1]
    tab = G(f, "screens[8].canvas.params.rows")
    for (lo_, hi_), r in zip(((0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, .9), (.9, 1.0001)), tab):
        k = (v >= lo_) & (v < hi_)
        check("l6.s8", f, "screens[8].canvas.params.rows", [str(int(k.sum())), f"{v[k].mean():.3f}", f"{yn[k].mean():.3f}"] == r[1:], f"{r}")
    lo_gap, hi_gap = [], []
    for s in range(12):
        Xa, ya = mk(3000 + s, 400); Xt, yt = mk(13000 + s, 2000); vv = RandomForestClassifier(n_estimators=100, max_features=2, random_state=0).fit(Xa, ya).predict_proba(Xt)[:, 1]
        k = (vv >= .1) & (vv < .3); lo_gap.append(vv[k].mean() - yt[k].mean()); k = (vv >= .7) & (vv < .9); hi_gap.append(vv[k].mean() - yt[k].mean())
    for p in ("screens[8].widget.options[0].text", "summary.trap"):
        check("l6.s8mc", f, p, np.mean(lo_gap) > 0.03 and np.mean(hi_gap) < -0.03, f"fresh books: low votes overstate by {np.mean(lo_gap):.3f}, high votes understate by {-np.mean(hi_gap):.3f}")
    why = G(f, "screens[8].widget.options[2].why")
    check("l6.s8row", f, "screens[8].widget.options[2].why", not ("top row" in why and "0.934" in why and tab[0][2] != "0.934"), f"the table's top row is '{tab[0][0]}' with mean vote {tab[0][2]}; 0.934 is in its last row")
    check("l6.s9", f, "screens[9].explain.text", np.allclose(np.mean([t.predict(Xn[:200]) for t in rf2.estimators_], axis=0), rf2.predict_proba(Xn[:200])[:, 1]), "vote share and predict_proba differ for deep trees")
    check("l6.s10", f, "screens[10].widget.answer", abs(G(f, "screens[10].widget.answer") - int(math.sqrt(30)) / 30) < 1e-4)
    d3 = [round(RandomForestClassifier(n_estimators=100, max_depth=3, max_features=m, random_state=0).fit(X9, y9).score(Xn, yn), 4) for m in (1, 2, 8)]
    check("l6.q2", f, "quiz[2].prose", all(norm(f"{v:g}") in G(f, "quiz[2].prose") for v in d3), f"{d3}")
    check("l6.q3", f, "quiz[3].widget.answer", abs(G(f, "quiz[3].widget.answer") - (0.3 * 0.04 + 0.7 * 0.04 / 50)) < 1e-12)
    A9 = np.random.default_rng(0).standard_normal((60, 9))
    check("r2.maxf", "review-2", "items[4].widget.options[1].why", RandomForestRegressor(n_estimators=2, max_features=1 / 3, random_state=0).fit(A9, A9[:, 0]).estimators_[0].max_features_ == 3 and RandomForestRegressor(n_estimators=2, random_state=0).fit(A9, A9[:, 0]).estimators_[0].max_features_ == 9)
    check("l6.sum", f, "summary.ideas", RandomForestClassifier(n_estimators=2, random_state=0).fit(X9, y9).estimators_[0].max_features_ == 2)

    section("L2 l7")
    f = "l7"
    tab = [[int(c) for c in r[1:]] for r in G(f, "screens[0].canvas.params.rows")]
    zeros = sorted(f"r{i}c{j + 1}" for i in range(6) for j in range(4) if tab[i][j] == 0)
    check("l7.s0", f, "screens[0].widget.answer", sorted(G(f, "screens[0].widget.answer")) == zeros and all(sum(r[j] for r in tab) == 6 for j in range(4)))
    says(f, "screens[0].feedback.correct", (5 / 6) ** 6, 1, "l7.s0", pct=True)
    o, t_, zz = G(f, "screens[2].canvas.params.series[0].values"), G(f, "screens[2].canvas.params.series[1].values"), G(f, "screens[2].canvas.params.params.z")
    import warnings as _w
    for B in (1, 5, 50, 150):
        with _w.catch_warnings(record=True) as rec:
            _w.simplefilter("always")
            rf = RandomForestClassifier(n_estimators=B, oob_score=True, random_state=0).fit(X9, y9)
        none = rf.oob_decision_function_.sum(1) == 0
        check("l7.s2", f, "screens[2].canvas.params", abs(1 - rf.oob_score_ - o[B - 1]) < 1e-9 and abs(1 - rf.score(Xn, yn) - t_[B - 1]) < 1e-9 and int(none.sum()) == zz[B - 1], f"B={B}")
        if B == 5:
            check("l7.s3", f, "screens[3].prose", any("Some inputs do not have OOB scores" in str(r.message) for r in rec) and not np.isnan(rf.oob_decision_function_).any() and none.sum() == 36, "warning text or zero rows differ")
            # counted as class 0: recompute the score with the uncovered rows called 0
            pred = np.where(none, 0, rf.oob_decision_function_.argmax(1))
            check("l7.s3", f, "screens[3].explain.text", abs(np.mean(pred == y9) - rf.oob_score_) < 1e-12, "uncovered rows are not scored as class 0")
    check("l7.s2", f, "screens[2].explain.text", abs(np.mean(o[74:]) - 0.23) < 0.006 and max(o[74:]) - min(o[74:]) < 0.025, f"OOB from 75 trees: mean {np.mean(o[74:]):.4f}")
    says(f, "screens[3].widget.accept", 0.632 ** 5, 3, "l7.s3")
    check("l7.s3", f, "screens[3].explain.text", abs(math.log10(0.632 ** 50) + 10) < 0.1)
    vals = G(f, "screens[6].canvas.state.values")
    for m in (1, 2, 4, 8):
        ob = RandomForestClassifier(n_estimators=100, max_features=m, oob_score=True, random_state=0).fit(X9, y9).oob_score_
        cv = cross_val_score(RandomForestClassifier(n_estimators=100, max_features=m, random_state=0), X9, y9, cv=5).mean()
        check("l7.s6", f, "screens[6].canvas.state.values", abs(ob - vals["oob"][f"m{m}"]) < 1e-9 and abs(cv - vals["cv"][f"m{m}"]) < 1e-9, f"m={m}: {ob}, {cv}")
    says(f, "screens[6].explain.text", math.sqrt(0.77 * 0.23 / 400), 2, "l7.s6")
    # how line of screen 8 (index 7): trees grown by each hidden test
    w = G(f, "screens[7].widget"); grown = [int(re.search(r", (\d+)\)\)$", t["call"]).group(1)) * 6 for t in w["tests"]]
    m_ = re.search(r"longest test grows (\d+) trees", w["how"])
    check("l7.s7how", f, "screens[7].widget.how", m_ is not None and int(m_.group(1)) == max(grown), f"trees per test {grown}: the largest grows {max(grown)}, the line says {m_.group(1) if m_ else '?'}")
    # OOB on overlapping labels of pure noise (screen 9, index 8): inflated; walk-forward at a coin
    def noise(seed, n=500, h=10):
        rng = np.random.default_rng(seed); r = 0.01 * rng.standard_normal(n + 60 + h); rows, ys = [], []
        for tt in range(40, 40 + n):
            rows.append([r[tt - 9:tt + 1].sum(), r[tt - 19:tt + 1].std(), r[tt - 4:tt + 1].sum()]); ys.append(int(r[tt + 1:tt + 1 + h].sum() > 0))
        return np.array(rows), np.array(ys)
    oo, wf, ac = [], [], []
    for s in range(20):
        Xa, ya = noise(s); oo.append(RandomForestClassifier(n_estimators=100, oob_score=True, random_state=0).fit(Xa[:300], ya[:300]).oob_score_)
        wf.append(np.mean([RandomForestClassifier(n_estimators=100, random_state=0).fit(Xa[:st], ya[:st]).score(Xa[st:st + 50], ya[st:st + 50]) for st in range(300, 500, 50)]))
        ac.append(np.corrcoef(ya[:-1], ya[1:])[0, 1])
    for p in ("screens[8].widget.options[0].text", "summary.ideas", "quiz[3].widget.options[0].text"):
        check("l7.s8mc", f, p, np.mean(oo) > 0.6 and min(oo) > 0.52 and abs(np.mean(wf) - 0.5) < 0.03, f"noise with 10-day labels: OOB {np.mean(oo):.3f} (min {min(oo):.3f}), walk-forward {np.mean(wf):.3f}")
    check("l7.s8mc", f, "screens[8].explain.text", abs(np.mean(ac) - 2 / math.pi * math.asin(0.9)) < 0.03 and min(ac) < 0.73 < max(ac), f"lag-1 label correlation {np.mean(ac):.3f}, theory {2 / math.pi * math.asin(0.9):.3f}")
    print(f"   l7 MC: OOB on noise {np.mean(oo):.3f} (min {min(oo):.3f}); walk-forward {np.mean(wf):.3f}; label lag-1 corr {np.mean(ac):.3f}")
    check("l7.q", f, "quiz[0].widget.answer", abs(G(f, "quiz[0].widget.answer") - 200 * 0.368) < 1e-9 and abs(G(f, "quiz[2].widget.answer") - 500 * 0.632 ** 3) < 0.5)

    section("L2 l8")
    f = "l8"
    mb = prelude_ns(f, "screens[3].widget.prelude")["make_book"]
    X, y = mb(1, 400); Xt, yt = mb(2, 2000)
    rf = RandomForestClassifier(n_estimators=100, random_state=0).fit(X, y)
    cols = ["leverage", "cover", "cover_ttm", "secured", "loan_id", "odd_day", "currency"]
    L, R = G(f, "screens[1].canvas.left.state.values"), G(f, "screens[1].canvas.right.state.values")
    pi = permutation_importance(rf, Xt, yt, n_repeats=10, random_state=0).importances_mean
    check("l8.s1", f, "screens[1].canvas.left.state.values", np.allclose([L[c] for c in cols], rf.feature_importances_, atol=5e-5))
    check("l8.s1", f, "screens[1].canvas.right.state.values", np.allclose([R[c] for c in cols], pi, atol=5e-5) and abs(rf.score(Xt, yt) - 0.76) < 1e-9, f"{pi.round(4)}")
    rk = lambda v: {c: int(np.where(np.argsort(-np.array([v[c] for c in cols]), kind="stable") == i)[0][0]) + 1 for i, c in enumerate(cols)}
    ra, rb = rk(L), rk(R); mv = {c: abs(ra[c] - rb[c]) for c in cols}
    check("l8.s1", f, "screens[1].widget.answer", G(f, "screens[1].widget.answer") == [max(mv, key=mv.get)] and mv["currency"] == 2 and mv["secured"] == 1 and mv["odd_day"] == 0)
    check("l8.s0", f, "screens[0].widget.answer", abs(G(f, "screens[0].widget.answer") - 0.12 / 0.18) < 1e-4)
    says(f, "screens[5].prose", float(np.corrcoef(X[:, 1], X[:, 2])[0, 1]), 2, "l8.s5")
    acc = lambda c_: RandomForestClassifier(n_estimators=100, random_state=0).fit(X[:, c_], y).score(Xt[:, c_], yt)
    v5 = G(f, "screens[5].canvas.state.values")
    check("l8.s5", f, "screens[5].canvas.state.values", abs(acc([0, 1, 3, 4, 5, 6]) - v5["ttm"]) < 1e-9 and abs(acc([0, 2, 3, 4, 5, 6]) - v5["cov"]) < 1e-9 and abs(acc([0, 3, 4, 5, 6]) - 0.6645) < 1e-9)
    r2 = RandomForestClassifier(n_estimators=100, random_state=0).fit(X[:, [0, 1, 3, 4, 5, 6]], y)
    says(f, "screens[5].explain.text", float(permutation_importance(r2, Xt[:, [0, 1, 3, 4, 5, 6]], yt, n_repeats=10, random_state=0).importances_mean[1]), 3, "l8.s5")
    pt = permutation_importance(rf, X, y, n_repeats=10, random_state=0)
    Lt = G(f, "screens[6].canvas.left.state.values")
    check("l8.s6", f, "screens[6].canvas.left.state.values", np.allclose([Lt[c] for c in cols], pt.importances_mean, atol=5e-5) and rf.score(X, y) == 1.0)
    check("l8.s6", f, "screens[6].widget.options[3].why", abs(pt.importances_std[4] / math.sqrt(10) - 0.003) < 0.0012, f"se {pt.importances_std[4] / math.sqrt(10):.4f}")
    check("l8.s7", f, "screens[7].explain.text", int((X[:, 0] > 1.5).sum()) == 17, f"{int((X[:, 0] > 1.5).sum())} training loans above 1.5")
    pd_ = {}
    for v_ in (-2.5, -1, 1, 2.5):
        Z = Xt.copy(); Z[:, 0] = v_; pd_[v_] = rf.predict_proba(Z)[:, 1].mean()
    check("l8.s7", f, "screens[7].widget.answer", abs(G(f, "screens[7].widget.answer") - (pd_[1] - pd_[-1])) < 5e-4 and abs(G(f, "screens[7].widget.wrong[1].value") - (pd_[2.5] - pd_[-2.5])) < 5e-4)
    res = []
    for s in range(10, 22):
        A, b = mb(s, 400); T, t = mb(s + 500, 2000); m = RandomForestClassifier(n_estimators=100, random_state=0).fit(A, b)
        ptr = permutation_importance(m, A, b, n_repeats=5, random_state=0).importances_mean; pte = permutation_importance(m, T, t, n_repeats=5, random_state=0).importances_mean
        base = m.score(T, t); c1 = [0, 1, 3, 4, 5, 6]; c0 = [0, 3, 4, 5, 6]
        a1 = RandomForestClassifier(n_estimators=100, random_state=0).fit(A[:, c1], b).score(T[:, c1], t); a0 = RandomForestClassifier(n_estimators=100, random_state=0).fit(A[:, c0], b).score(T[:, c0], t)
        res.append((m.feature_importances_[4], m.feature_importances_[5], ptr[4], pte[4], base - a1, base - a0))
    r = np.array(res)
    for p in ("screens[4].explain.text", "summary.ideas", "quiz[2].widget.options[0].text"):
        check("l8.mc", f, p, r[:, 0].min() > 0.08 and (r[:, 0] > 3 * r[:, 1]).all() and abs(r[:, 3].mean()) < 0.01, f"fresh books: loan_id impurity importance {r[:, 0].mean():.3f}, odd_day {r[:, 1].mean():.3f}, loan_id held-out permutation {r[:, 3].mean():.4f}")
    for ff, p in ((f, "screens[6].widget.options[0].text"), (f, "quiz[3].widget.options[1].why"), ("homework-2", "items[5].explain.text")):
        check("l8.mc", ff, p, r[:, 2].min() > 0.03, f"fresh books: loan_id permutation importance on the training rows at least {r[:, 2].min():.3f}")
    for ff, p in ((f, "screens[5].feedback.correct"), (f, "quiz[1].widget.options[0].text"), ("review-2", "items[6].widget.options[0].text")):
        check("l8.mc", ff, p, r[:, 4].mean() < 0.015 and r[:, 5].min() > 0.04, f"fresh books: dropping one twin costs {r[:, 4].mean():.3f}, both {r[:, 5].mean():.3f} (min {r[:, 5].min():.3f})")
    print(f"   l8 MC: loan_id imp {r[:, 0].mean():.3f} vs odd_day {r[:, 1].mean():.3f}; train-perm loan_id {r[:, 2].mean():.3f}; drop one {r[:, 4].mean():.3f}, both {r[:, 5].mean():.3f}")

    section("L2 review, homework, problems")
    f = "review-2"
    check("r2", f, "items[0].widget.answer", abs(G(f, "items[0].widget.answer") - (49 / 50) ** 50) < 5e-5)
    check("r2", f, "items[1].widget.answer", abs(G(f, "items[1].widget.answer") - (0.25 * 0.2 + 0.75 * 0.2 / 200)) < 1e-12)
    rho = (2.9 ** 2 - 16 / 50) / (16 - 16 / 50)
    check("r2", f, "items[7].widget.answer", abs(G(f, "items[7].widget.answer") - rho) < 5e-4); says(f, "items[7].explain.text", 4 * math.sqrt(rho), 2, "r2")
    f = "homework-2"
    check("h2", f, "items[0].widget.answer", abs(G(f, "items[0].widget.answer") - 1000 * 0.632 ** 10) < 0.05)
    check("h2", f, "items[1].widget.answer", G(f, "items[1].widget.answer") == math.ceil(0.89 / (0.05 * 0.11)))
    Xb, yb = mk(1, 400)
    says(f, "items[3].explain.text", RandomForestClassifier(n_estimators=100, oob_score=True, random_state=0).fit(Xb, yb).oob_score_, 2, "h2")
    v100, v1000 = 8 + 32 / 100, 8 + 32 / 1000
    model = norm(G(f, "items[8].widget.model"))
    check("h2", f, "items[8].widget.model", all(x in model for x in ("8.32", "8.032", "0.288", "4.046", "19.33", "18.67", "15.5", "3.986")) and abs((v100 - v1000) / v100 - 0.035) < 0.001 and abs(4 + 46 / 3 - 19.33) < 0.005 and abs(8 + 32 / 3 - 18.67) < 0.005 and abs(v1000 - 4.046 - 3.986) < 1e-9)
    # 5-day overlapping labels on pure noise with max_features=None: OOB can pass 0.75 (model answer of the longform)
    def noise12(seed, n=2500, h=5):
        rng = np.random.default_rng(seed); r = 0.01 * rng.standard_normal(n + 130 + h); rows, ys = [], []
        for tt in range(125, 125 + n):
            rows.append([r[tt - w_ + 1:tt + 1].sum() for w_ in (5, 10, 20, 40, 60, 120)] + [r[tt - w_ + 1:tt + 1].std() for w_ in (5, 10, 20, 60)] + [tt % 252, r[tt]]); ys.append(int(r[tt + 1:tt + 1 + h].sum() > 0))
        return np.array(rows), np.array(ys)
    Xa, ya = noise12(0); ob = RandomForestClassifier(n_estimators=100, max_features=None, oob_score=True, random_state=0).fit(Xa, ya).oob_score_
    check("h2.noise", f, "items[7].model", ob > 0.75, f"OOB on noise with 5-day labels {ob:.3f}")
    f = "problems-2"
    check("p2", f, "items[0].parts[0].widget.answer", abs(G(f, "items[0].parts[0].widget.answer") - 0.96 ** 25) < 5e-5 and abs(G(f, "items[0].parts[2].widget.answer") - 25 * (1 - 0.3604) ** 8) < 5e-3)
    check("p2", f, "items[1].parts[1].widget.answer", abs(G(f, "items[1].parts[1].widget.answer") - (0.15 * 0.12 + 0.85 * 0.12 / 50)) < 5e-5 and abs(G(f, "items[1].parts[2].widget.answer") - (0.06 * 0.15 + 0.94 * 0.15 / 50)) < 5e-5)
    check("p2", f, "items[1].parts[3].widget.answer", G(f, "items[1].parts[3].widget.answer") == min(B for B in range(1, 50) if 0.009 + 0.141 / B < 0.018 + 0.102 / B))
    from sklearn.tree import DecisionTreeRegressor
    xi = np.array([-0.6, -0.4, -0.3, 0.2, 0.6, 0.8]).reshape(-1, 1); mv_ = np.array([-4, -1, -2, 1, 4, 4.0])
    ta = DecisionTreeRegressor(max_depth=1, random_state=0).fit(xi[[0, 0, 1, 3, 4, 4]], mv_[[0, 0, 1, 3, 4, 4]]); tb = DecisionTreeRegressor(max_depth=1, random_state=0).fit(xi[[1, 2, 2, 3, 5, 5]], mv_[[1, 2, 2, 3, 5, 5]])
    oobmse = np.mean([(ta.predict(xi[[2]])[0] - mv_[2]) ** 2, (ta.predict(xi[[5]])[0] - mv_[5]) ** 2, (tb.predict(xi[[0]])[0] - mv_[0]) ** 2, (tb.predict(xi[[4]])[0] - mv_[4]) ** 2])
    check("p2", f, "items[3].parts[3].widget.answer", abs(G(f, "items[3].parts[3].widget.answer") - oobmse) < 1e-9 and abs(G(f, "items[3].parts[4].widget.answer") - (ta.predict([[0.3]])[0] + tb.predict([[0.3]])[0]) / 2) < 1e-9 and abs(G(f, "items[3].parts[1].widget.answer") - ta.predict(xi[[5]])[0]) < 1e-9 and abs(G(f, "items[3].parts[2].widget.answer") - tb.predict(xi[[0]])[0]) < 1e-9, f"{oobmse}")


# ================================================================ LEVEL 3
def level3():
    from sklearn.tree import DecisionTreeRegressor
    from sklearn.ensemble import GradientBoostingRegressor, GradientBoostingClassifier, HistGradientBoostingClassifier, RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.model_selection import TimeSeriesSplit, KFold
    from sklearn.metrics import log_loss, roc_auc_score
    section("L3 l9")
    f = "l9"
    y6 = np.array([3, 3, 6, 6, 7, 11.0]); x6 = np.arange(1, 7).reshape(-1, 1); p = np.zeros(6); sses = []
    for k in range(5):
        t = DecisionTreeRegressor(max_depth=1, random_state=0).fit(x6, y6 - p); p = p + t.predict(x6); sses.append(round(float(((y6 - p) ** 2).sum()), 4))
        if k == 0:
            check("l9.s0", f, "screens[0].widget.rows", [G(f, f"screens[0].widget.rows[{i}][3].answer") for i in range(6)] == list(y6 - p) and abs(t.tree_.threshold[0] - 5.5) < 1e-9)
        if k == 1:
            check("l9.s1", f, "screens[1].widget.rows", [G(f, f"screens[1].widget.rows[{i}][4].answer") for i in range(6)] == list(p) and abs(t.tree_.threshold[0] - 2.5) < 1e-9)
    check("l9.s4", f, "screens[4].canvas.state.values", sses == [G(f, f"screens[4].canvas.state.values.{k}") for k in range(1, 6)], f"{sses}")
    mt = prelude_ns(f, "screens[3].widget.prelude")["make_trades"]; x, y = mt(7); xv, yv = mt(107, n=400)
    def boost(depth, rounds):
        Xa, Xb = x.reshape(-1, 1), xv.reshape(-1, 1); pa, pb = np.zeros(len(y)), np.zeros(len(yv)); tr, te, last = [], [], None
        for _ in range(rounds):
            t = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(Xa, y - pa); last = t.predict(Xa); pa = pa + last; pb = pb + t.predict(Xb); tr.append(np.mean((y - pa) ** 2)); te.append(np.mean((yv - pb) ** 2))
        return tr, te, last
    tr, te, _ = boost(1, 100)
    check("l9.s2", f, "screens[2].canvas.params.params", [round(tr[k - 1], 2) for k in (1, 5, 20, 100)] == G(f, "screens[2].canvas.params.params.tr") and [round(te[k - 1], 2) for k in (1, 5, 20, 100)] == G(f, "screens[2].canvas.params.params.te"))
    check("l9.s6", f, "screens[6].canvas.params.series[0].values", np.allclose(np.round(te[:30], 2), G(f, "screens[6].canvas.params.series[0].values")))
    tr4, te4, _ = boost(4, 30)
    check("l9.s6", f, "screens[6].canvas.params.series[1].values", np.allclose(np.round(te4, 2), G(f, "screens[6].canvas.params.series[1].values")))
    says(f, "screens[6].prose", tr4[5], 2, "l9.s6")
    check("l9.s6", f, "screens[6].widget.options[0].text", te4[0] < te[0] and te4[1] < te[1] and all(a > b for a, b in zip(te4[2:], te[2:])), "depth 4 is not worse from round 3 on")
    check("l9.s6", f, "screens[6].explain.text", tr4[2] < 1.0, f"training MSE after 3 depth-4 rounds {tr4[2]:.2f}")
    _, _, last = boost(1, 50)
    check("l9.q2", f, "quiz[2].prose", abs(last.min() + 0.4) < 0.06 and abs(last.max() - 0.1) < 0.03 and abs(y.min() - 2) < 0.5 and abs(y.max() - 27) < 0.5, f"50th stump {last.min():.2f} to {last.max():.2f}; impact {y.min()} to {y.max()}")
    check("l9.s8", f, "screens[8].widget.answer", abs(G(f, "screens[8].widget.answer") - 1 / (1 + math.exp(-0.30))) < 5e-5)
    # training error cannot rise: fresh panels, 60 rounds (screen 5, index 4)
    ok = True
    for s in range(30, 45):
        xa, ya = mt(s); pa = np.zeros(len(ya)); prev = np.inf
        for _ in range(60):
            pa = pa + DecisionTreeRegressor(max_depth=1, random_state=0).fit(xa.reshape(-1, 1), ya - pa).predict(xa.reshape(-1, 1)); cur_ = ((ya - pa) ** 2).sum(); ok &= cur_ <= prev + 1e-9; prev = cur_
    check("l9.s4mc", f, "screens[4].feedback.correct", ok, "training SSE rose in some round")

    section("L3 l10")
    f = "l10"
    mv = prelude_ns(f, "screens[2].widget.prelude")["make_vol"]; X, y = mv(11); Xa, ya, Xb, yb = X[:300], y[:300], X[300:], y[300:]
    def curve(lr, n, depth=2, rs=0, **kw):
        m = GradientBoostingRegressor(learning_rate=lr, n_estimators=n, max_depth=depth, random_state=rs, **kw).fit(Xa, ya)
        return np.array([np.mean((yb - q) ** 2) for q in m.staged_predict(Xb)]), m
    cs = {}
    for lr, key in ((1.0, 0), (0.1, 1), (0.01, 2)):
        c, m = curve(lr, 200); cs[lr] = (c, m)
        check("l10.s0", f, f"screens[0].canvas.params.series[{key}].values", np.allclose(np.round(c, 3), G(f, f"screens[0].canvas.params.series[{key}].values")))
        check("l10.s1", f, f"screens[1].widget.rows[{key}]", G(f, f"screens[1].widget.rows[{key}][1].answer") == int(c.argmin()) + 1 and abs(G(f, f"screens[1].widget.rows[{key}][2].answer") - c.min()) < 0.006)
    says(f, "screens[7].widget.accept", cs[0.01][0][54], 2, "l10.s7")
    c1000, _ = curve(0.01, 1000)
    for p in ("screens[7].explain.text", "quiz[3].explain.text"):
        check("l10.s7", f, p, f"{int(c1000.argmin()) + 1} trees" in G(f, p) and f"{c1000.min():.2f}" in G(f, p), f"best {int(c1000.argmin()) + 1} trees, {c1000.min():.2f}")
    says(f, "quiz[0].prose", float(np.mean((ya - cs[1.0][1].predict(Xa)) ** 2)), 3, "l10.q0")
    says(f, "quiz[0].prose", float(np.mean((ya - curve(0.1, 55)[1].predict(Xa)) ** 2)), 2, "l10.q0")
    rows = G(f, "screens[4].canvas.params.rows"); full, half = [], []
    for rs in range(5):
        a_ = curve(0.1, 200, rs=rs)[0].min(); b_ = curve(0.1, 200, rs=rs, subsample=0.5)[0].min(); full.append(a_); half.append(b_)
        check("l10.s4", f, "screens[4].canvas.params.rows", rows[rs][1:] == [f"{a_:.2f}", f"{b_:.2f}"], f"{a_:.2f}, {b_:.2f}")
    pf = [float(r_[1]) for r_ in rows[:5]]; ph = [float(r_[2]) for r_ in rows[:5]]   # the mean row, judged against the printed runs
    check("l10.s4", f, "screens[4].canvas.params.rows", abs(float(rows[5][1]) - np.mean(pf)) < 0.0051 and abs(float(rows[5][2]) - np.mean(ph)) < 0.0051 and abs((max(ph) - min(ph)) - 1.15) < 1e-9 and max(full) - min(full) < 0.03, f"means {np.mean(pf):.3f}, {np.mean(ph):.3f}; unrounded {np.mean(full):.4f}, {np.mean(half):.4f}")
    cells = G(f, "screens[8].canvas.params.cells"); best = (9e9, None)
    for i, dp in enumerate((1, 2, 3, 4)):
        for j, lr in enumerate((1, 0.3, 0.1, 0.03)):
            c = curve(lr, 200, depth=dp)[0]
            check("l10.s8", f, "screens[8].canvas.params.cells", cells[i][j] == f"{c.min():.2f} ({int(c.argmin()) + 1})", f"{cells[i][j]} vs {c.min():.2f} ({int(c.argmin()) + 1})")
            best = min(best, (c.min(), f"r{i + 1}c{j + 1}"))
    check("l10.s8", f, "screens[8].widget.answer", G(f, "screens[8].widget.answer") == [best[1]])
    mr = prelude_ns(f, "screens[6].widget.prelude")["make_regime"]
    Xr, yr = mr(3)
    says(f, "screens[5].explain.text", float(np.mean((yr[300:] - yr[:300].mean()) ** 2)), 2, "l10.s5")
    rat, d2, d1 = [], [], []
    for s in range(100, 140):
        Xs, ys = mr(s); r_ = []
        for dp in (1, 2):
            r_.append(float(np.mean((ys[300:] - GradientBoostingRegressor(learning_rate=0.1, n_estimators=200, max_depth=dp, random_state=0).fit(Xs[:300], ys[:300]).predict(Xs[300:])) ** 2)))
        rat.append(r_[0] / ys[300:].var()); d1.append(r_[0]); d2.append(r_[1])
    check("l10.s6mc", f, "screens[6].explain.text", min(rat) > 0.85 and np.mean(rat) > 1.0 and has(f, "screens[6].explain.text", "On these three panels"), f"40 fresh seeds: stump MSE over var(y) from {min(rat):.2f} to {max(rat):.2f}")
    exp_ = [eval(t["expect"])[1] for t in G(f, "screens[6].widget.tests")]
    check("l10.s6", f, "screens[6].explain.text", f"{min(exp_):.2f}" in G(f, "screens[6].explain.text") and f"{max(exp_):.2f}" in G(f, "screens[6].explain.text"), f"{exp_}")
    check("l10.s6mc", f, "summary.ideas", all(b < a for a, b in zip(d1, d2)), f"depth 2 beats stumps on {np.mean([b < a for a, b in zip(d1, d2)]):.2f} of fresh seeds")
    print(f"   l10 MC: stump MSE / var(y) {min(rat):.2f} to {max(rat):.2f}; depth-2 MSE {min(d2):.2f} to {max(d2):.2f} (40 fresh seeds)")

    section("L3 l11")
    f = "l11"
    mc = prelude_ns(f, "screens[4].widget.prelude")["make_credit"]; X, y = mc(1)
    m = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, random_state=0).fit(X[:1500], y[:1500]); v = -m.validation_score_
    ex = G(f, "screens[4].explain.text")
    check("l11.s4", f, "screens[4].explain.text", len(v) == m.n_iter_ + 1 and f"{v.min():.4f}" in ex and f"after {int(v.argmin())} trees" in ex and f"{v[0]:.4f}" in ex and m.n_iter_ == 24, f"{m.n_iter_}, min {v.min():.4f} at {int(v.argmin())}, start {v[0]:.4f}")
    check("l11.s4", f, "screens[4].explain.text", abs(v[0] - log_loss(y[:1500], np.full(1500, y[:1500].mean()))) < 0.01, "start is not the base rate's loss")
    check("l11.s0", f, "screens[0].widget.answer", G(f, "screens[0].widget.answer") == -0.5)
    check("l11.q0", f, "quiz[0].prose", HistGradientBoostingClassifier(early_stopping=True, learning_rate=0.01, random_state=0).fit(X, y).n_iter_ == 100)
    def mono(seed, cst):
        Xs, ys = mc(seed); mm = HistGradientBoostingClassifier(monotonic_cst=cst, max_depth=2, max_iter=100, early_stopping=False, random_state=0).fit(Xs[:1000], ys[:1000]); return log_loss(ys[1000:], mm.predict_proba(Xs[1000:])[:, 1])
    says(f, "screens[8].explain.text", mono(1, [-1, 0, 0, 0, 0]), 4, "l11.s8"); says(f, "screens[8].explain.text", log_loss(y[1000:], np.full(1000, y[:1000].mean())), 4, "l11.s8")
    r = np.array([(mono(s, [1, 0, 0, 0, 0]), mono(s, None), mono(s, [-1, 0, 0, 0, 0])) for s in range(10, 30)])
    for ff, p in ((f, "summary.ideas"), (f, "screens[8].explain.text"), ("homework-3", "items[5].explain.text")):
        check("l11.s8mc", ff, p, (r[:, 0] - r[:, 1]).max() < 0.01 and abs((r[:, 0] - r[:, 1]).mean()) < 0.003 and (r[:, 2] - r[:, 1]).min() > 0.04, f"fresh seeds: right constraint costs {(r[:, 0] - r[:, 1]).mean():+.4f} (max {(r[:, 0] - r[:, 1]).max():+.4f}); wrong one at least {(r[:, 2] - r[:, 1]).min():.3f}")
    md = prelude_ns(f, "screens[7].widget.prelude")["make_daily"]
    def leak(seed):
        Xs, ys = md(seed); h = HistGradientBoostingClassifier(early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, random_state=0).fit(Xs[:1200], ys[:1200]); vv = -h.validation_score_
        return h.n_iter_, vv[0], vv[-1], log_loss(ys[1200:], h.predict_proba(Xs[1200:])[:, 1]), log_loss(ys[1200:], np.full(300, ys[:1200].mean()))
    l4 = leak(4); lines = G(f, "screens[6].canvas.params.lines")
    check("l11.s6", f, "screens[6].canvas.params.lines", lines[4] == str(l4[0]) and lines[6] == f"[{l4[1]:.4f}, {l4[2]:.4f}]" and lines[8] == f"{l4[3]:.4f}" and lines[10] == f"{l4[4]:.4f}", f"{l4}")
    Lk = np.array([leak(s) for s in range(20, 50)])
    for p in ("screens[6].explain.text", "summary.trap"):
        check("l11.s6mc", f, p, np.mean(Lk[:, 2] < Lk[:, 1]) >= 0.7 and np.mean(Lk[:, 3] > Lk[:, 4]) >= 0.8, f"30 fresh noise series: validation loss ends below its start on {np.mean(Lk[:, 2] < Lk[:, 1]):.2f}; test loss above the base rate's on {np.mean(Lk[:, 3] > Lk[:, 4]):.2f}")
    print(f"   l11 MC: random validation fraction flatters on {np.mean(Lk[:, 2] < Lk[:, 1]):.2f} of 30 noise series; test worse than base rate on {np.mean(Lk[:, 3] > Lk[:, 4]):.2f}")
    Xd, yd = md(4); g = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=2, random_state=0).fit(Xd[:960], yd[:960])
    ls = [log_loss(yd[960:1200], q[:, 1], labels=[0, 1]) for q in g.staged_predict_proba(Xd[960:1200])]
    g2 = GradientBoostingClassifier(n_estimators=2, learning_rate=0.1, max_depth=2, random_state=0).fit(Xd[:1200], yd[:1200])
    ex = G(f, "screens[7].explain.text")
    check("l11.s7", f, "screens[7].explain.text", int(np.argmin(ls)) + 1 == 2 and f"{min(ls):.4f}" in ex and f"{ls[-1]:.4f}" in ex and f"{log_loss(yd[1200:], g2.predict_proba(Xd[1200:])[:, 1]):.4f}" in ex, f"{min(ls):.4f}, {ls[-1]:.4f}")
    check("l11.s5", f, "screens[5].feedback.correct", round(999999 / 254, -3) == 4000)

    section("L3 l12")
    f = "l12"
    ns = prelude_ns(f, "screens[4].widget.prelude"); exec(G(f, "screens[4].widget.solution"), ns)
    X, y, nxt = ns["make_study"](4)
    vol, ret = X[:, 1], X[:, 0]; lo = vol <= 0.012; hb = (~lo) & (np.abs(ret) > 0.015); hs = (~lo) & (~hb)
    vals = G(f, "screens[2].canvas.state.values")
    check("l12.s2", f, "screens[2].canvas.state", [round(float(y[k].mean()), 3) for k in (lo, hs, hb)] == [vals["lo"], vals["hs"], vals["hb"]] and all(str(int(k.sum())) in G(f, "screens[2].canvas.state.caption") for k in (lo, hs, hb)))
    sp = list(TimeSeriesSplit(n_splits=5, test_size=50, gap=1).split(X))
    check("l12.s3", f, "screens[3].widget.answer", int(sp[0][0][-1]) == G(f, "screens[3].widget.answer") and int(sp[0][1][0]) == 730 and len(X) == 980)
    def study(splits):
        P = {k: np.full(len(y), np.nan) for k in "lfb"}
        for tr_, te_ in splits:
            P["l"][te_] = make_pipeline(StandardScaler(), LogisticRegression()).fit(X[tr_], y[tr_]).predict_proba(X[te_])[:, 1]
            P["f"][te_] = RandomForestClassifier(n_estimators=30, max_depth=3, min_samples_leaf=20, random_state=0).fit(X[tr_], y[tr_]).predict_proba(X[te_])[:, 1]
            P["b"][te_] = ns["boost_fit"](X[tr_], y[tr_]).predict_proba(X[te_])[:, 1]
        return P
    P = study(sp); k = ~np.isnan(P["l"]); yt, rt = y[k], nxt[k]; base = max(yt.mean(), 1 - yt.mean()); se = math.sqrt(base * (1 - base) / 250)
    t6 = G(f, "screens[6].canvas.params.rows"); t11 = G(f, "screens[11].canvas.params.rows"); t10 = G(f, "screens[10].canvas.params.rows"); fin = {}
    for i, key in enumerate("lfb"):
        p_ = P[key][k]; hit = float(np.mean((p_ > 0.5) == yt)); auc = roc_auc_score(yt, p_); pos = np.where(p_ > 0.5, 1.0, -1.0); prev = np.concatenate([[0], pos[:-1]])
        gross = (pos * rt).sum() * 1000; cost = (0.001 * np.abs(pos - prev)).sum() * 1000; fin[key] = (gross, cost)
        check("l12.s6", f, "screens[6].canvas.params.rows", t6[i][1:] == [f"{hit:.3f}", f"{auc:.3f}"], f"{hit}, {auc}")
        check("l12.s6", f, f"screens[6].widget.rows[{i}]", abs(G(f, f"screens[6].widget.rows[{i}][1].answer") - (hit - 0.516)) < 1e-9 and abs(G(f, f"screens[6].widget.rows[{i}][2].answer") - (hit - base) / se) < 0.006)
        cum = np.cumsum(pos * rt - 0.001 * np.abs(pos - prev)) * 1000
        ser_ = np.array(G(f, f"screens[7].canvas.params.series[{i}].values"))
        check("l12.s7", f, f"screens[7].canvas.params.series[{i}].values", len(ser_) == len(cum) and np.abs(np.round(cum, 1) - ser_).max() < 0.11, f"max gap {np.abs(np.round(cum, 1) - ser_).max() if len(ser_) == len(cum) else 'length ' + str(len(ser_))}; ends {cum[-1]:.1f} vs {ser_[-1]}")
        check("l12.s10", f, "screens[10].canvas.params.rows", [f"{np.mean((p_[j * 50:(j + 1) * 50] > 0.5) == yt[j * 50:(j + 1) * 50]):.2f}" for j in range(5)] == [r_[i + 1] for r_ in t10])
        check("l12.s11", f, "screens[11].canvas.params.rows", t11[i][4].replace("−", "-").replace("£", "").replace("k", "").replace("+", "") == f"{round(gross - cost):d}", f"{gross - cost:.1f}")
    for key, word in (("f", "forest"), ("b", "boosting")):
        says(f, "screens[7].explain.text", fin[key][0], 0, "l12.s7"); says(f, "screens[7].explain.text", fin[key][1], 0, "l12.s7")
    says(f, "screens[7].widget.options[2].why", fin["l"][1], 0, "l12.s7"); says(f, "screens[7].widget.options[2].why", fin["l"][0], 0, "l12.s7")
    check("l12.s5", f, "screens[5].prose", abs(base - 0.516) < 1e-9 and abs(se - 0.0316) < 5e-5)
    P2 = study(list(KFold(5, shuffle=True, random_state=0).split(X))); b2 = max(y.mean(), 1 - y.mean()); se2 = math.sqrt(b2 * (1 - b2) / len(y)); t9 = G(f, "screens[9].canvas.params.rows")
    hits2 = {q: float(np.mean((P2[q] > 0.5) == y)) for q in "lfb"}
    check("l12.s9", f, "screens[9].canvas.params.rows", t9[0][2] == f"{b2:.3f}" and t9[1][2] == f"{hits2['l']:.3f}" and t9[2][2] == f"{hits2['f']:.3f} ($t$ = {(hits2['f'] - b2) / se2:.2f})" and t9[3][2] == f"{hits2['b']:.3f} ($t$ = {(hits2['b'] - b2) / se2:.2f})", f"{b2:.3f}, {hits2}")
    check("l12.s9", f, "screens[9].explain.text", abs(se / se2 - 2) < 0.05)
    check("l12.s10", f, "screens[10].widget.options[0].text", abs(math.sqrt(0.25 / 50) - 0.07) < 0.001)
    # fresh seeds of the threshold signal: trees against logistic (summary idea 3, screen 3 explain)
    H = []
    for s in range(20, 44):
        Xs, ys, _ = ns["make_study"](s); h = ns["walk_forward_models"](Xs, ys, 5); b_ = max(ys[-250:].mean(), 1 - ys[-250:].mean()); H.append(h + (b_,))
    H = np.array(H); tbest = (H[:, :3].max(1) - H[:, 3]) / np.sqrt(H[:, 3] * (1 - H[:, 3]) / 250)
    for p in ("summary.ideas", "screens[2].explain.text"):
        check("l12.mc", f, p, H[:, 1].mean() - H[:, 0].mean() > 0.03 and H[:, 2].mean() - H[:, 0].mean() > 0.03 and abs(H[:, 0].mean() - 0.5) < 0.02, f"24 fresh seeds: mean hit rates logistic {H[:, 0].mean():.3f}, forest {H[:, 1].mean():.3f}, boosting {H[:, 2].mean():.3f}")
    check("l12.mc", f, "summary.ideas", np.mean(tbest < 2) > 0.5, f"best model within two standard errors on {np.mean(tbest < 2):.2f} of fresh seeds")
    print(f"   l12 MC: hit rates logistic {H[:, 0].mean():.3f}, forest {H[:, 1].mean():.3f}, boosting {H[:, 2].mean():.3f}; a tree beats logistic on {np.mean(np.maximum(H[:, 1], H[:, 2]) > H[:, 0]):.2f} of 24 seeds; best t < 2 on {np.mean(tbest < 2):.2f}")
    # how line of screen 5 (index 4): models fitted by each hidden test
    w = G(f, "screens[4].widget"); fits = [3 * int(re.search(r", (\d+)\)$", t["call"]).group(1)) for t in w["tests"]]
    check("l12.s4how", f, "screens[4].widget.how", not ("Each test fits 15" in w["how"] and any(v_ != 15 for v_ in fits)), f"models fitted per test {fits}; the line says each test fits 15")
    check("l12.q", f, "quiz[2].explain.text", abs(0.04 / math.sqrt(0.25 / 250) - 1.26) < 0.005 and 1 - NormalCdf(1.26) ** 4 > 0.3)

    section("L3 review, homework, problems")
    f = "review-3"
    check("r3", f, "items[6].widget.answer", abs(G(f, "items[6].widget.answer") - 0.03 / math.sqrt(0.52 * 0.48 / 400)) < 0.006)
    check("r3", f, "items[7].widget.answer", G(f, "items[7].widget.answer") == 10000 + 4000 - 1000 - 2000)
    f = "homework-3"
    check("h3", f, "items[3].widget.answer", abs(G(f, "items[3].widget.answer") - 0.08 / math.sqrt(0.25 / 120)) < 0.006)
    check("h3", f, "items[4].widget.answer", abs(G(f, "items[4].widget.answer") - math.log(0.25)) < 5e-5)
    mx = np.random.default_rng(1).standard_normal((200000, 5)).max(1)
    check("h3", f, "items[7].model", 1.0 < mx.mean() < 1.3 and np.mean(mx > 1.2) > 0.4 and 5 * (1 - NormalCdf(1.75)) > 0.05, f"best of five t: mean {mx.mean():.2f}, P(> 1.2) {np.mean(mx > 1.2):.2f}")
    f = "problems-3"
    t5 = np.array([4, 5, 9, 16, 21.0]); F = np.full(5, t5.mean()); r_ = t5 - F; F1 = F + 0.1 * np.array([r_[:3].mean()] * 3 + [r_[3:].mean()] * 2)
    check("p3", f, "items[0].parts[3].widget.answer", abs(G(f, "items[0].parts[3].widget.answer") - ((t5 - F1) ** 2).sum()) < 1e-9 and abs(G(f, "items[0].parts[4].widget.answer") - (F1[0] + 0.1 * (t5 - F1)[:3].mean())) < 1e-9)
    st2 = DecisionTreeRegressor(max_depth=1, random_state=0).fit(np.arange(1, 6).reshape(-1, 1), t5 - F1)
    check("p3", f, "items[0].parts[4].question", abs(st2.tree_.threshold[0] - 3.5) < 1e-9, "the second stump does not split in the same place")
    F0 = math.log(0.25 / 0.75); step = (0.75 + 0.75 - 0.25) / (3 * 0.1875); F1_ = F0 + 0.1 * step
    check("p3", f, "items[1].parts", abs(G(f, "items[1].parts[0].widget.answer") - F0) < 5e-5 and abs(G(f, "items[1].parts[2].widget.answer") - step) < 5e-5 and abs(G(f, "items[1].parts[3].widget.answer") - F1_) < 5e-5 and abs(G(f, "items[1].parts[4].widget.answer") - 1 / (1 + math.exp(-F1_))) < 5e-5)
    sp = list(TimeSeriesSplit(n_splits=4, test_size=60, gap=2).split(np.zeros((700, 1))))
    check("p3", f, "items[2].parts[0].widget.answer", int(sp[0][0][-1]) == G(f, "items[2].parts[0].widget.answer") and int(sp[0][1][0]) == 460)
    check("p3", f, "items[2].parts[1].widget.answer", abs(G(f, "items[2].parts[1].widget.answer") - (138 / 240 - 126 / 240) / math.sqrt(0.525 * 0.475 / 240)) < 0.006)
    check("p3", f, "items[2].parts[3].widget.answer", abs(G(f, "items[2].parts[3].widget.answer") - ((2 * 0.575 - 1) * 16000 - 0.25 * 2 * 1400)) < 1e-6 and abs((2 * 0.525 - 1) * 16000 - 700 - 100) < 1e-6)
    cells = np.array([14, -10, 2, 2.0]); c0 = cells.mean(); f1 = np.array([c0 + 6, c0 - 6, c0 + 6, c0 - 6])
    check("p3", f, "items[3].parts[3].widget.answer", G(f, "items[3].parts[3].widget.answer") == float(((cells - f1) ** 2).mean()) and ((cells - c0) ** 2).mean() == 72)


def NormalCdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


# ================================================================ CODE WIDGETS: wrong programs through the page grader
REPLAY_JS = r"""
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const [app, pkgs, jobsFile] = process.argv.slice(2);
const { makeRunner } = await import(pathToFileURL(path.join(app, 'tools', 'code-runner.mjs')).href);
const jobs = JSON.parse(fs.readFileSync(jobsFile, 'utf8'));
const runner = makeRunner({ pkgs, root: app, jobs: 3 });
const get = (o, p) => { for (const t of p.match(/[^.\[\]]+|\[\d+\]/g)) o = t.startsWith('[') ? o[+t.slice(1, -1)] : o[t]; return o; };
const cache = {}, out = new Array(jobs.length); let next = 0;
const lane = async () => { for (;;) { const i = next++; if (i >= jobs.length) return; const j = jobs[i];
  const doc = cache[j.file] || (cache[j.file] = JSON.parse(fs.readFileSync(path.join(app, 'content', 'courses', 'ensembles', j.file), 'utf8')));
  const spec = get(doc, j.path);
  try { const r = await runner.grade(spec, j.source, 'tests'); out[i] = { name: j.name, ok: r.ok, key: r.key }; } catch (e) { out[i] = { name: j.name, ok: false, key: 'crash' }; } } };
await Promise.all([lane(), lane(), lane()]); await runner.close();
console.log('REPLAY ' + JSON.stringify(out)); process.exit(0);
"""


def code_widgets():
    section("code widgets (page grader under Pyodide)")
    pkgs = ARGV[ARGV.index("--local-cdn") + 1] if "--local-cdn" in ARGV else os.environ.get("ZQ_LOCAL_CDN")
    if "--no-code" in ARGV or not pkgs:
        print("   SKIPPED: wrong-program replay needs --local-cdn <pkgs> or ZQ_LOCAL_CDN (not counted)")
        return
    jobs = []

    def fname(f):
        return [x for x in sorted(os.listdir(CDIR)) if x.startswith(f + "-") or x == f + ".json"][0]

    def mut(f, path, name, expect, *pairs, source=None):
        """expect: 'test-N' the byKey line this mistake must reach, 'pass' for a wrong program the tests let through, or any 'test-' prefix."""
        src = source if source is not None else G(f, path + ".solution")
        for a, b in pairs:
            assert a in src, (name, a)
            src = src.replace(a, b)
        jobs.append({"file": fname(f), "path": path, "name": name, "source": src, "expect": expect, "f": f})

    # every byKey.test-N line, with the mistake it names
    mut("l1", "screens[7].widget", "l1.s7 test-4: < in place of <=", "test-4", ("if row[feature] <= threshold:", "if row[feature] < threshold:"))
    mut("l1", "screens[8].widget", "l1.s8 test-1: sorts the values, not the labels", "test-1", ("    best = (None, wrong(y))", "    x = sorted(x)\n    best = (None, wrong(y))"))
    mut("l1", "screens[8].widget", "l1.s8 test-4: replaces on a tie", "test-4", ("if m < best[1]:", "if m <= best[1]:"))
    mut("l2", "screens[8].widget", "l2.s8 test-9: no filter on zero counts", "test-9", (" for c in counts if c > 0", " for c in counts"))
    old = "child = (len(y_left) * impurity(y_left, criterion)\n             + len(y_right) * impurity(y_right, criterion)) / n"
    mut("l2", "screens[9].widget", "l2.s9 test-1: unweighted average", "test-1", (old, "child = (impurity(y_left, criterion) + impurity(y_right, criterion)) / 2"))
    mut("l2", "screens[9].widget", "l2.s9 test-4: len(y_left) used as the weight of both sides", "test-4", ("+ len(y_right) * impurity(y_right, criterion)) / n", "+ len(y_left) * impurity(y_right, criterion)) / n"))
    # other weighting mistakes on the same widget: recorded to show which test each first fails (none is expected to reach test 4)
    for nm, new in (("swapped weights", "child = (len(y_right) * impurity(y_left, criterion) + len(y_left) * impurity(y_right, criterion)) / n"),
                    ("no division by n", "child = (len(y_left) * impurity(y_left, criterion) + len(y_right) * impurity(y_right, criterion))"),
                    ("sum of the sides", "child = impurity(y_left, criterion) + impurity(y_right, criterion)"),
                    ("larger impurity", "child = max(impurity(y_left, criterion), impurity(y_right, criterion))"),
                    ("left side only", "child = len(y_left) * impurity(y_left, criterion) / n"),
                    ("right side only", "child = len(y_right) * impurity(y_right, criterion) / n"),
                    ("bigger side only", "child = impurity(y_left, criterion) if len(y_left) >= len(y_right) else impurity(y_right, criterion)"),
                    ("criterion not passed", "child = (len(y_left) * impurity(y_left) + len(y_right) * impurity(y_right)) / n")):
        mut("l2", "screens[9].widget", "l2.s9 weighting: " + nm, "any-l2s9", (old, new))
    mut("l2", "screens[10].widget", "l2.s10 test-3: >= on a tie", "test-3", ("if g > best[2]:", "if g >= best[2]:"))
    mut("l2", "screens[10].widget", "l2.s10 test-5: best gain starts below 0", "test-5", ("best = (None, None, 0.0)", "best = (None, None, -1.0)"))
    mut("l4", "screens[7].widget", "l4.s7 test-2: both means divided by the left length", "test-2", ("mean_right = sum(right) / len(right)", "mean_right = sum(right) / len(left)"))
    w = G("homework-1", "items[4].widget")
    for i, m in enumerate(w["mutants"]):
        mut("homework-1", "items[4].widget", f"h1.i4 authored mutant {i}: {m['symptom']}", f"test-{m['test']}", source=m["source"])
    mut("homework-1", "items[4].widget", "h1.i4 test-7: no pure check and >=", "test-7", ("if depth == 0 or len(set(y)) == 1:", "if depth == 0:"), ("if g > best[2]:", "if g >= best[2]:"))
    w = G("homework-1", "items[5].widget")
    mut("homework-1", "items[5].widget", "h1.i5 test-4: depth chosen on the test rows", "test-4", source=w["mutants"][0]["source"])
    # boundary rules the prose or the feedback states: a program with the other rule must fail some test
    mut("l4", "screens[7].widget", "l4.s7 boundary: right leaf built with >= (a row at the threshold counted on both sides)", "fail", ("right = [y for x, y in pairs if x > threshold]", "right = [y for x, y in pairs if x >= threshold]"))
    mut("homework-1", "items[4].widget", "h1.i4 boundary: predict_one sends a row at the threshold right", "fail", ('go_left = row[node["feature"]] <= node["threshold"]', 'go_left = row[node["feature"]] < node["threshold"]'))
    # look-ahead and method mutants of the level 3 study must fail
    mut("l12", "screens[1].widget", "l12.s1: vol window shifted one day forward (look-ahead)", "fail", ("r[t - vol_window + 1:t + 1].std()", "r[t - vol_window + 2:t + 2].std()"))
    mut("l12", "screens[8].widget", "l12.s8: a flip charged as one unit", "fail", ("np.abs(pos - prev)", "(pos != prev)"))
    mut("l12", "screens[5].widget", "l12.s5: standard error from the hit rate", "fail", ("math.sqrt(base_rate * (1 - base_rate) / n)", "math.sqrt(hit_rate * (1 - hit_rate) / n)"))
    mut("homework-3", "items[0].widget", "h3.i0: validation rows used to fit the stumps", "fail", (".fit(Xt, yt - ft)", ".fit(Xv, yv - fv)"))
    for f_, p_ in (("l1", "screens[7].widget"), ("l2", "screens[9].widget"), ("l12", "screens[1].widget"), ("homework-1", "items[4].widget")):
        mut(f_, p_, f"{f_} {p_}: the authored solution", "pass", source=G(f_, p_ + ".solution"))
    with tempfile.TemporaryDirectory() as td:
        open(os.path.join(td, "replay.mjs"), "w").write(REPLAY_JS); json.dump(jobs, open(os.path.join(td, "jobs.json"), "w"))
        out = subprocess.run(["node", os.path.join(td, "replay.mjs"), os.path.join(ROOT, "app"), os.path.abspath(pkgs), os.path.join(td, "jobs.json")], capture_output=True, text=True, timeout=1500)
    line = [l for l in out.stdout.split("\n") if l.startswith("REPLAY ")]
    if not line:
        check("code.run", "-", "-", False, "the page grader did not run: " + (out.stderr or out.stdout)[-300:]); return
    res = json.loads(line[0][7:]); reach = {}
    for j, r in zip(jobs, res):
        got = "pass" if r["ok"] else r["key"]
        reach.setdefault((j["f"], j["path"]), set()).add(got)
        if j["expect"] == "any-l2s9":
            continue
        ok = (got == j["expect"]) if j["expect"].startswith("test-") or j["expect"] == "pass" else (got != "pass")
        check("code.replay", j["f"], j["path"], ok, f"{j['name']}: first fails {got}, expected {j['expect']}" if got != "pass" else f"{j['name']}: PASSES every hidden test")
    # each byKey.test-N line must be reached by some wrong program replayed above
    for f_, p_ in sorted(reach):
        par = p_[:-len(".widget")]
        bk = G(f_, par + ".feedback").get("byKey", {})
        for kname in bk:
            if re.fullmatch(r"test-\d+", kname):
                check("code.reach", f_, f"{par}.feedback.byKey.{kname}", kname in reach[(f_, p_)], f"no replayed mistake first fails {kname} (reached: {sorted(reach[(f_, p_)])}); the mistake the line names fails an earlier test")
    print("   replayed " + str(len(jobs)) + " programs: " + "; ".join(f"{j['name'].split(':')[0]} -> {'pass' if r['ok'] else r['key']}" for j, r in zip(jobs, res)))


def pointers():
    section("course pointers")
    names = {}
    croot = os.path.join(ROOT, "app", "content", "courses")
    for c in sorted(os.listdir(croot)):
        cj = os.path.join(croot, c, "course.json")
        if os.path.exists(cj):
            for k_, v_ in (json.load(open(cj, encoding="utf-8")).get("lessonNames") or {}).items():
                names[v_.replace("’", "'").lower()] = (c, k_)
    want = {("l5", "screens[3].prose", "Resampling your own data"): "estimation", ("l5", "screens[9].prose", "Averages settle down"): "limits-thm", ("l6", "screens[8].explain.text", "Probabilities you can trust"): "stat-learning",
            ("l7", "screens[6].prose", "Walking forward"): "validation", ("l7", "screens[8].explain.text", "Why shuffling a time series lies"): "validation", ("l7", "quiz[3].explain.text", "Purging and embargo"): "validation",
            ("l12", "screens[0].prose", "Predicting tomorrow’s direction"): "stat-learning", ("l12", "screens[0].explain.text", "Features that know the answer"): "validation", ("l12", "screens[3].prose", "Walking forward"): "validation",
            ("l12", "screens[6].explain.text", "Trying too many models"): "validation", ("homework-3", "items[6].explain.text", "Trying too many models"): "validation"}
    for (f, p, title), course in want.items():
        hit = names.get(title.replace("’", "'").lower())
        check("ptr", f, p, f"*{title}*" in G(f, p) and hit is not None and hit[0] == course, f"*{title}* -> {hit}")


if __name__ == "__main__":
    LV = ARGV[ARGV.index("--level") + 1] if "--level" in ARGV else "all"
    if LV in ("all", "1"): level1()
    if LV in ("all", "2"): level2()
    if LV in ("all", "3"): level3()
    if LV in ("all", "ptr"): pointers()
    if LV in ("all", "code"): code_widgets()
    print(f"{N[0]} checks, {len(FAILS)} failed")
    sys.exit(1 if FAILS else 0)
