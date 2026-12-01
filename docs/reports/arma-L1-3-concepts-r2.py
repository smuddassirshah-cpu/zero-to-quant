#!/usr/bin/env python3
"""Concept checks for arma L1 to L3, audit round 2 (blind auditor, session 15).

Every check loads the content JSON, pulls the string or value at a JSON path and tests it:
no sentence is hard-coded. Printed figures are recomputed at their printed precision from the
item's own inputs (the seeded generators are exec'd from the widgets' own preludes; embedded
canvas data are read from the canvas). Empirical claims (size, power, coverage, "usually",
"almost every time") get a Monte Carlo on fresh fixed seeds, sized to separate the claim from
its negation. Code widgets: named wrong programs (mutants) are run through the widgets' own
hidden tests with the page's compare rules (isclose rel 1e-9 abs 1e-12, equal, raises).

Run from the repo root with the audit venv (NumPy 2.0.2, SciPy, statsmodels 0.15.0):
    <venv>/bin/python docs/reports/arma-L1-3-concepts-r2.py
Prints one line per failure and one count line. Exit 0 only if every check passes; a check that
fails because the content is wrong stays failing (it is a finding of docs/reviews/audit-arma-1-3-r2.md).
Fix pass: checks added for finding 7 (source named), finding 11 (stated fresh-seed rate) and the three printed
figures the fixer found (l1 s0 hint 3 training range, l10 s1 option why, problems-3 p-inflation part 4 explain).
"""
import json, math, os, re, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
from scipy.stats import chi2, norm
from statsmodels.tsa.stattools import adfuller, kpss, acf, pacf
from statsmodels.tsa.adfvalues import mackinnonp, mackinnoncrit
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.arima.model import ARIMA

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
C = os.path.join(ROOT, "app", "content", "courses", "arma")
_cache, FAILS, COUNT = {}, [], [0]

def J(name):
    if name not in _cache:
        _cache[name] = json.load(open(os.path.join(C, name + ".json"), encoding="utf-8"))
    return _cache[name]

def g(name, path):
    o = J(name)
    for tok in re.findall(r"[^.\[\]]+", path):
        o = o[int(tok)] if isinstance(o, list) else o[tok]
    return o

def norm_s(s):
    s = s.replace("−", "-").replace("{,}", "").replace("\\,", " ")
    return re.sub(r"(?<=\d),(?=\d{3})", "", s)

def S(name, path):
    return norm_s(g(name, path))

def check(label, ok, detail=""):
    COUNT[0] += 1
    if not ok:
        FAILS.append(label)
        print(f"FAIL {label}: {detail}")

NUM = r"(-?\d+(?:\.\d+)?)"

def P(name, path, pattern, value, dp, label=None):
    """The number printed at `path` (first group of `pattern`) equals `value` at `dp` places."""
    s = S(name, path)
    m = re.search(pattern.replace("NUM", NUM), s)
    lab = label or f"{name}#{path} /{pattern}/"
    if not m:
        check(lab, False, "printed figure not found (content changed?)")
        return
    printed = float(m.group(1))
    check(lab, abs(printed - value) <= 0.5 * 10 ** (-dp) + 1e-9, f"printed {printed}, recomputed {value:.6g}")

def HAS(name, path, pattern, label=None):
    check(label or f"{name}#{path} has /{pattern}/", re.search(pattern, S(name, path)) is not None, "text not found")

def K(name, path, value, tol, label=None):
    v = g(name, path)
    check(label or f"{name}#{path} key", abs(float(v) - value) <= tol, f"key {v}, recomputed {value:.6g}")

# ---------- the lesson's own seeded generators, from the widgets' preludes ----------
NS = {}
for nm, p in [("l1-returns-not-prices", "screens[2].widget.prelude"), ("l2-what-stays-the-same", "screens[2].widget.prelude"),
              ("l5-own-past", "screens[6].widget.prelude"), ("l6-pure-noise", "screens[9].widget.prelude"),
              ("l4-differencing", "screens[8].widget.prelude"), ("l10-combining", "screens[5].widget.prelude"),
              ("l12-half-life", "screens[6].widget.prelude")]:
    exec(g(nm, p), NS)
make_price, make_ar1, make_walk, make_wn = NS["make_price"], NS["make_ar1"], NS["make_walk"], NS["make_wn"]
make_arma, make_volume, make_pair, simulate_garch = NS["make_arma"], NS["make_volume"], NS["make_pair"], NS["simulate_garch"]
exec(g("l3-unit-root", "screens[4].widget.solution"), NS)
df_t_many = NS["df_t_many"]

def vals(name, path):
    return np.array([np.nan if v is None else v for v in g(name, path)], dtype=float)

def r2(u, v):
    return np.corrcoef(u, v)[0, 1] ** 2

def LBq(x, m, df=0):
    o = acorr_ljungbox(x, lags=[m], model_df=df)
    return float(o["lb_stat"].iloc[0]), float(o["lb_pvalue"].iloc[0])

def dfreg(z):
    z = np.asarray(z, float); dz = np.diff(z)
    X = np.column_stack([np.ones(len(dz)), z[:-1]])
    be = np.linalg.lstsq(X, dz, rcond=None)[0]; r = dz - X @ be
    s2 = r @ r / (len(dz) - 2)
    return be, np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))

def sim_df(phi, n, N, seed, stationary_start=False):
    e = np.random.default_rng(seed).standard_normal((N, n)); X = np.empty_like(e)
    X[:, 0] = e[:, 0] / math.sqrt(1 - phi ** 2) if (stationary_start and phi < 1) else e[:, 0]
    for t in range(1, n):
        X[:, t] = phi * X[:, t - 1] + e[:, t]
    return df_t_many(X)

FAST = os.environ.get("ARMA_FAST") == "1"   # smaller Monte Carlo for a smoke run only

# =====================================================================================
# LEVEL 1
# =====================================================================================
L = "l1-returns-not-prices"
p = make_price(12)
px = vals(L, "screens[0].canvas.left.params.series[0].values")
dates = g(L, "screens[0].canvas.left.params.dates")
check("l1 s0 canvas is make_price(12)", np.abs(px - np.round(p, 2)).max() < 1e-9)
tr = p[:750]; i23 = [i for i, d in enumerate(dates) if d.startswith("2023")]
r = np.diff(np.log(p)) * 100
P(L, "screens[0].explain.text", r"between £NUM and", tr.min(), 2)
P(L, "screens[0].explain.text", r"and £NUM; every", tr.max(), 2)
P(L, "screens[0].explain.text", r"above £NUM\.", p[i23].min(), 2)
check("l1 s0 explain: every 2023 close above the printed bound", (p[i23] > 217.58 - 0.005).all())
P(L, "screens[0].explain.text", r"sd was NUM% in training", r[:749].std(ddof=1), 2)
# the lesson's own sd convention is the sample sd, ddof=1 (screens[2] prose and starter)
HAS(L, "screens[2].widget.starter", r"ddof=1")
P(L, "screens[0].explain.text", r"and NUM% in 2023", r[[i - 1 for i in i23]].std(ddof=1), 2,
  label="l1 s0 explain: 2023 return sd at the lesson's ddof=1")
P(L, "screens[0].widget.options[1].why", r"run from £NUM to", p[i23].min(), 0)
P(L, "screens[0].widget.options[1].why", r"to £NUM;", p[i23].max(), 0)
P(L, "screens[0].widget.options[2].why", r"close, £NUM", tr.max(), 2)
m = re.search(r"all above £(\d+)", S(L, "screens[0].hints[2].text"))
check("l1 s0 hint 3: 'all above £N' holds for every 2023 close", m is not None and (p[i23] > float(m.group(1))).all(),
      f"{(p[i23] <= float(m.group(1))).sum() if m else '?'} of the 2023 closes are not above £{m.group(1) if m else '?'} (min {p[i23].min():.2f})")
# fix pass (found by the fixer, counted with round 2): the same hint's training range is a bound too; closes run 98.82 to 161.42
m = re.search(r"between £(\d+) and £(\d+)", S(L, "screens[0].hints[2].text"))
check("l1 s0 hint 3 (fix pass): 'Training prices stay between £A and £B' holds for every training close",
      m is not None and float(m.group(1)) <= tr.min() and tr.max() <= float(m.group(2)), f"training closes run {tr.min():.2f} to {tr.max():.2f}")
P(L, "screens[1].hints[2].text", r"pm NUM\\%", 2 * 1.2 * math.sqrt(1000), 0)
P(L, "screens[1].explain.text", r": NUM% after 1000", 1.2 * math.sqrt(1000), 0)
P(L, "screens[1].explain.text", r"and NUM% after 2000", 1.2 * math.sqrt(2000), 0)
rows = g(L, "screens[2].canvas.params.rows")
bp = np.array_split(p, 4); br = np.array_split(np.diff(np.log(p)), 4)
for i in range(4):
    check(f"l1 s2 table row {i}", abs(float(rows[i][1]) - bp[i].mean()) < 0.05 and abs(float(rows[i][2]) - bp[i].std(ddof=1)) < 0.05
          and abs(float(rows[i][3]) - br[i].mean() * 100) < 0.0005 and abs(float(rows[i][4]) - br[i].std(ddof=1) * 100) < 0.005)
x6 = np.array([float(v) for v in g(L, "screens[4].canvas.params.series[0].values")])
sl, ic = np.polyfit(x6[:-1], x6[1:], 1)
K(L, "screens[4].widget.rows[6][2].answer", sl, 0.005)
P(L, "screens[4].explain.text", r"= NUM \+ ", ic, 2); P(L, "screens[4].explain.text", r"\+ NUM x_", sl, 4)
lp = np.log(p); rr = np.diff(lp)
P(L, "screens[6].prose", r"R\^2 = NUM", r2(p[:-1], p[1:]), 4)
P(L, "screens[6].widget.options[2].why", r"slope is NUM", np.polyfit(lp[:-1], lp[1:], 1)[0], 4)
P(L, "screens[6].widget.options[2].why", r"R\^2\$ is NUM", r2(lp[:-1], lp[1:]), 4)
P(L, "screens[6].explain.text", r"R\^2 = NUM", r2(rr[:-1], rr[1:]), 4)
b, a = np.polyfit(p[:749], p[1:750], 1)
pred = a + b * p[749:-1]; act = p[750:]
P(L, "screens[6].widget.options[3].why", r"still about NUM", 1 - ((act - pred) ** 2).sum() / ((act - act.mean()) ** 2).sum(), 2)
st = vals(L, "screens[7].canvas.right.params.series[0].values")
P(L, "screens[7].hints[2].text", r"from about NUM%", st[:250].std(ddof=1), 1)
P(L, "screens[7].hints[2].text", r"to NUM%", st[250:].std(ddof=1), 1, label="l1 s7 hint 3: second-half sd of the plotted returns")
P(L, "screens[8].widget.options[1].why", r"about £NUM", tr.mean(), 0)
P(L, "screens[9].prose", r"= NUM \+", a, 3); P(L, "screens[9].prose", r"\+ NUM p_", b, 4)
P(L, "screens[9].prose", r"settles at £NUM", a / (1 - b), 2); P(L, "screens[9].prose", r"ends at £NUM", p[-1], 2)
P(L, "screens[9].widget.options[1].why", r"was £NUM", p[749], 2); P(L, "screens[9].widget.options[2].why", r"is £NUM", p.mean(), 2)
P(L, "screens[9].hints[2].text", r"approx NUM", 0.563 / (1 - 0.9961), 1)
p6 = make_price(6); b6 = np.polyfit(p6[:749], p6[1:750], 1)[0]
P(L, "screens[10].explain.text", r"near NUM", b6, 2); P(L, "screens[10].explain.text", r"error NUM% larger", (10.8531 / 6.3305 - 1) * 100, 0)
K(L, "quiz[0].widget.answer", math.log(245 / 250), 5e-5)
K(L, "quiz[0].widget.wrong[0].value", 245 / 250 - 1, 1e-9); K(L, "quiz[0].widget.wrong[1].value", math.log(250 / 245), 5e-5)
rng = np.random.default_rng(1001)
v = [r2(w[:-1], w[1:]) for w in (np.cumsum(rng.choice([-1, 1], 1000)) for _ in range(400 if FAST else 2000))]
check("l1 quiz q-walk-r2: a 1,000-step coin-flip walk has R2 close to 1 (5% quantile above 0.95)", np.quantile(v, 0.05) > 0.95, str(np.quantile(v, 0.05)))
# the "every model on a desk is fitted to returns" sentence against the lesson's own exception
check("l1 s11 prose: no unqualified 'Every model on a desk' beside the lesson's own stationary-level exception",
      not ("Every model on a desk" in S(L, "screens[11].prose") and "spread" in S(L, "screens[11].explain.text")),
      "the prose says every model is fitted to returns; the same screen's explain and l4 s11 keep a spread in levels")

L = "l2-what-stays-the-same"
A, B, Cc = [vals(L, f"screens[0].canvas.params.series[{k}].values") for k in range(3)]
ac1 = lambda x: np.corrcoef(x[:-1], x[1:])[0, 1]
check("l2 s0: A climbs about 22 to 32", abs(A[:20].mean() - 22) < 1 and abs(A[-20:].mean() - 32) < 1)
check("l2 s0: B's swings triple, centre 0", 2.5 < B[250:].std() / B[:250].std() < 3.5 and abs(B.mean()) < 0.3)
check("l2 s0: C's first half predicts tomorrow, second half does not", ac1(Cc[:250]) > 0.8 and abs(ac1(Cc[250:])) < 0.13)
top = vals(L, "screens[1].canvas.left.params.series[0].values")
P(L, "screens[1].explain.text", r"sd near NUM", math.sqrt(1 / (1 - 0.25)), 2, label="l2 s1 explain: 1.15 is the AR(1) phi=0.5 population sd")
check("l2 s1: plotted top series sd within 0.05 of it", abs(top.std(ddof=1) - 1.1547) < 0.05, str(top.std(ddof=1)))
wm = vals(L, "screens[1].canvas.right.params.series[1].values")
check("l2 s1 option both: walk's rolling mean goes well below -10", np.nanmin(wm) < -12)
def rng_stats(x):
    bl = np.array_split(x, 4); mm = np.array([q.mean() for q in bl]); ss = np.array([q.std(ddof=1) for q in bl]); sc = x.std(ddof=1)
    return (mm.max() - mm.min()) / sc, (ss.max() - ss.min()) / sc
rows = g(L, "screens[4].canvas.params.rows")
for i, x in enumerate([np.random.default_rng(4).standard_normal(1000), make_walk(4, 1000), make_ar1(0.95, 1000, 4)]):
    a_, b_ = rng_stats(x)
    check(f"l2 s4 table row {i}", abs(float(rows[i][1]) - a_) < 0.005 and abs(float(rows[i][2]) - b_) < 0.005, f"{a_:.3f} {b_:.3f}")
t5 = vals(L, "screens[5].canvas.left.params.series[0].values"); b5 = vals(L, "screens[5].canvas.right.params.series[0].values")
P(L, "screens[5].explain.text", r"range is NUM", t5.max() - t5.min(), 1); P(L, "screens[5].explain.text", r"walk's NUM", b5.max() - b5.min(), 1)
P(L, "screens[5].hints[1].text", r"0\.95\^\{10\} = NUM", 0.95 ** 10, 2); P(L, "screens[5].hints[1].text", r"0\.95\^\{20\} = NUM", 0.95 ** 20, 2)
P(L, "screens[5].explain.text", r"approx NUM", math.log(0.5) / math.log(0.95), 0)
P(L, "screens[7].explain.text", r"= NUM\$; for", 1 / 0.75, 2); P(L, "screens[7].explain.text", r"gives NUM\. At", 1 / (1 - 0.95 ** 2), 2)
rows = g(L, "screens[8].canvas.params.rows")
for row in rows:
    check(f"l2 s8 table phi={row[0]}", abs(float(row[2]) - float(row[1]) ** 2 / (1 - float(row[0]) ** 2)) < 0.0006)
exec(g(L, "screens[8].widget.solution"), NS)
P(L, "screens[8].explain.text", r"variance, NUM,", NS["simulate_ar1"](0.5, 20000, 11)[100:].var(), 3)
ret = vals(L, "screens[10].canvas.left.params.series[0].values")
P(L, "screens[10].feedback.correct", r"from NUM%", ret[:250].std(ddof=1), 2); P(L, "screens[10].feedback.correct", r"to NUM%", ret[250:].std(ddof=1), 2)
check("l2 s10 feedback: more than 3", ret[250:].std(ddof=1) / ret[:250].std(ddof=1) > 3)
check("l2 s10 byKey.fit names no year the item does not give",
      not (re.search(r"\b20\d\d\b", S(L, "screens[10].feedback.byKey.fit")) and not re.search(r"\b20\d\d\b", S(L, "screens[10].prose"))),
      "byKey.fit says the model 'reached 2020'; the item's prose names no year")
K(L, "quiz[1].widget.answer", 1 / 0.36, 0.0005); K(L, "quiz[1].widget.wrong[0].value", 1 / 0.2, 1e-9)

L = "l3-unit-root"
top = vals(L, "screens[0].canvas.left.params.series[0].values"); bot = vals(L, "screens[0].canvas.right.params.series[0].values")
check("l3 s0 canvases are make_walk(71) and make_ar1(0.9, 500, 72)", np.abs(top - np.round(make_walk(71), 3)).max() < 1e-9 and np.abs(bot - np.round(make_ar1(0.9, 500, 72), 3)).max() < 1e-9)
check("l3 s0: bottom crosses 0 dozens of times, top stays away for hundreds of days", (np.sign(bot[1:]) != np.sign(bot[:-1])).sum() >= 24 and (top < -10).sum() > 200)
P(L, "screens[0].explain.text", r"approx NUM\$ days", math.log(0.5) / math.log(0.9), 1)
be, se = dfreg(make_ar1(0.9, 500, 72))
rows = g(L, "screens[1].canvas.params.rows")
check("l3 s1 table", abs(float(norm_s(rows[0][1])) - be[0]) < 5e-5 and abs(float(norm_s(rows[1][1])) - be[1]) < 5e-5 and abs(float(rows[1][2]) - se[1]) < 5e-6)
K(L, "screens[1].widget.answer", -0.0976 / 0.01932, 0.005); K(L, "screens[1].widget.wrong[0].value", 0.01932 / -0.0976, 0.0005); K(L, "screens[1].widget.wrong[2].value", 1 - 0.0976, 0.0005)
P(L, "screens[2].explain.text", r"returns NUM for", adfuller(make_ar1(0.9, 500, 72), maxlag=0, regression="c", autolag=None)[0], 4)
d = np.array(g(L, "screens[3].canvas.params.data"), float)
share = (d <= -1.645).mean()   # the plotted data are rounded to 3 places; 905 of 2,000 are at or below -1.645
P(L, "screens[3].feedback.correct", r"NUM% of the walks", share * 100, 2); P(L, "screens[3].explain.text", r"mean NUM here", d.mean(), 2)
P(L, "screens[3].explain.text", r"2000 is NUM", np.quantile(d, 0.05), 2)
check("l3 s3: nine times 5%", 8.5 < share / 0.05 < 9.5)
mk = mackinnoncrit(N=1, regression="c", nobs=100000); mkt = mackinnoncrit(N=1, regression="ct", nobs=100000)
for i, lab in enumerate(["1%", "5%", "10%"]):
    P(L, "screens[4].prose", rf"NUM at {lab}", mk[i], 2)
P(L, "screens[4].explain.text", r"about NUM at 5%", mkt[1], 2); P(L, "screens[10].prose", r"NUM with a constant and a trend", mkt[1], 2)
sp = make_ar1(0.97, 500, 114); ad = adfuller(sp)
P(L, "screens[5].prose", r"statistic NUM,", ad[0], 2); P(L, "screens[5].prose", r"p-value of NUM", ad[1], 3); P(L, "screens[5].prose", r"and NUM lagged", ad[2], 0)
P(L, "screens[5].prose", r"are NUM,", ad[4]["1%"], 2); P(L, "screens[5].prose", r", NUM and", ad[4]["5%"], 2); P(L, "screens[5].prose", r"and NUM\. We", ad[4]["10%"], 2)
rows = g(L, "screens[7].canvas.params.rows")
for row in rows:
    check(f"l3 s7 half-life phi={row[0]}", abs(float(row[1]) - math.log(0.5) / math.log(float(row[0]))) < 0.05)
t7 = sim_df(1.0, 250, 2000, 7)
check("l3 s7 explain: seed-7 size is 0.05 to 2 places and slightly above", round((t7 < -2.86).mean(), 2) == 0.05 and (t7 < -2.86).mean() > 0.05)
exec(g(L, "screens[7].widget.solution"), NS)
pts = g(L, "screens[8].canvas.state.points")
for pt in pts:
    if pt["x"] < 1.0:
        check(f"l3 s8 curve point phi={pt['x']}", abs(NS["adf_power"](pt["x"], 250, 2000, 7) - pt["y"]) < 0.0051)
N = 4000 if FAST else 40000
sz = (sim_df(1.0, 250, N, 9001) < -2.86).mean(); p98 = (sim_df(0.98, 250, N // 2, 9002) < -2.86).mean(); p98l = (sim_df(0.98, 1000, N // 4, 9003) < -2.86).mean()
check("l3 MC: size at -2.86, n=250 is near 5% and slightly above", 0.045 < sz < 0.062, str(sz))
check("l3 MC: power at phi=0.98, 250 days about 12% (fresh seeds)", 0.10 < p98 < 0.14, str(p98))
check("l3 MC: 1,000 days raise it to about 85%", 0.82 < p98l < 0.88, str(p98l))
nrm = (sim_df(1.0, 250, N, 9006) < -1.645).mean()
check("l3 MC: normal cut-off rejects true walks almost half the time", 0.43 < nrm < 0.48, str(nrm))
P(L, "screens[8].explain.text", r"gives p = NUM too", adfuller(vals("l2-what-stays-the-same", "screens[5].canvas.left.params.series[0].values"), autolag="AIC")[1], 2)
w71 = make_walk(71); a8 = make_ar1(0.8, 500, 73)
check("l3 s9 table: KPSS bounds and ADF p", kpss(w71, regression="c", nlags="auto")[1] <= 0.01 and kpss(a8, regression="c", nlags="auto")[1] >= 0.10
      and abs(adfuller(w71)[1] - 0.2865) < 5e-5 and adfuller(a8)[1] < 5e-5)
P(L, "screens[11].prose", r"statistic of NUM", adfuller(w71)[0], 2); P(L, "screens[11].prose", r"p = NUM", adfuller(w71)[1], 2)
check("l3 s11 canvas is the lesson's walk", np.abs(vals(L, "screens[11].canvas.params.series[0].values") - np.round(w71, 3)).max() < 1e-9)
# quiz q-noconst: without a constant the statistic of a series around 5 shrinks towards 0 and the test rejects less often
rng = np.random.default_rng(9010); tn, tc = [], []
for i in range(60 if FAST else 300):
    e = rng.standard_normal(250) * math.sqrt(0.19); u = np.empty(250); u[0] = rng.standard_normal()
    for t_ in range(1, 250): u[t_] = 0.9 * u[t_ - 1] + e[t_]
    tn.append(adfuller(5 + u, maxlag=0, regression="n", autolag=None)[0]); tc.append(adfuller(5 + u, maxlag=0, regression="c", autolag=None)[0])
check("l3 quiz q-noconst MC: no-constant statistic nearer 0 and rejects more rarely", abs(np.mean(tn)) < abs(np.mean(tc)) / 2 and np.mean(np.array(tn) < -1.95) < np.mean(np.array(tc) < -2.87) - 0.5,
      f"{np.mean(tn):.2f} {np.mean(tc):.2f}")

L = "l4-differencing"
e81 = np.random.default_rng(81).standard_normal(500); w = make_walk(81); sw = np.cumsum(w)
PA = lambda y, reg="c": adfuller(y, regression=reg, autolag="AIC")[1]
rows = g(L, "screens[3].canvas.params.rows")
check("l4 s3 table", abs(float(rows[0][1]) - PA(e81)) < 5e-5 and abs(float(rows[1][1]) - PA(w)) < 5e-5 and abs(float(rows[1][2]) - PA(np.diff(w))) < 5e-5
      and abs(float(rows[2][1]) - PA(sw)) < 5e-5 and abs(float(rows[2][2]) - PA(np.diff(sw))) < 5e-5)
trn = 0.05 * np.arange(500) + e81; dtr = np.diff(trn)
P(L, "screens[4].feedback.correct", r"variance is NUM", dtr.var(ddof=1), 2); P(L, "screens[4].feedback.correct", r"correlation is NUM", acf(dtr, nlags=1)[1], 2)
tt = np.arange(500); bb, aa = np.polyfit(tt, w, 1); res = w - (aa + bb * tt)
P(L, "screens[6].prose", r"p = NUM", PA(res), 2); P(L, "screens[6].explain.text", r"starts at NUM", res[0], 1)
rows = g(L, "screens[7].canvas.params.rows")
check("l4 s7 table", abs(float(rows[0][1]) - PA(w)) < 5e-5 and abs(float(rows[0][2]) - PA(w, "ct")) < 5e-5 and abs(float(rows[1][1]) - PA(trn)) < 5e-5 and abs(float(rows[1][2]) - PA(trn, "ct")) < 5e-5)
ar82 = make_ar1(0.5, 500, 82)
P(L, "screens[9].prose", r"correlate at NUM", acf(np.diff(ar82), nlags=1)[1], 2)
check("l4 s9 canvas is the differenced make_ar1(0.5, 500, 82), the stationary series Q of screen 3", np.abs(vals(L, "screens[9].canvas.left.params.series[0].values")[1:] - np.round(np.diff(ar82), 3)).max() < 1e-9
      and np.corrcoef(vals(L, "screens[2].canvas.params.series[1].values"), ar82)[0, 1] > 0.9999)
brd = vals(L, "screens[9].canvas.right.params.series[0].values")[1:]
P(L, "screens[9].widget.options[3].why", r"change is NUM", brd[249], 2)
check("l4 s9: the break's change is smaller than many ordinary days", (np.abs(brd) > abs(brd[249])).mean() > 0.15)
# "Differencing a stationary series adds a negative lag-1 correlation": true for an AR(1), white noise or MA(1), not in general.
def ar2_acf(p1, p2, n=3):
    rho = [1.0, p1 / (1 - p2)]
    for k in range(2, n + 1): rho.append(p1 * rho[-1] + p2 * rho[-2])
    return rho
rho = ar2_acf(1.5, -0.6); rho1_diff = (2 * rho[1] - 1 - rho[2]) / (2 * (1 - rho[1]))
y = make_arma([1.5, -0.6], [], 20000, 9022)
check("l4 s9 option 'noise' and explain: differencing a stationary series always gives a negative lag-1 correlation",
      not (rho1_diff > 0 and acf(np.diff(y), nlags=1)[1] > 0.3 and re.search(r"Differencing a stationary series adds a negative lag-1 correlation", S(L, "screens[9].widget.options[0].text"))),
      f"counterexample: the stationary AR(2) x = 1.5x(-1) - 0.6x(-2) + e has differences with lag-1 autocorrelation {rho1_diff:+.3f} (simulated {acf(np.diff(y), nlags=1)[1]:+.3f})")
rng = np.random.default_rng(9020); sig = 0; Nn = 400 if FAST else 4000; Xt = np.column_stack([np.ones(500), tt]); XtXi = np.linalg.inv(Xt.T @ Xt)
for i in range(Nn):
    yy = np.cumsum(rng.standard_normal(500)); be = np.linalg.lstsq(Xt, yy, rcond=None)[0]; rs = yy - Xt @ be
    sig += abs(be[1] / math.sqrt(rs @ rs / 498 * XtXi[1, 1])) > 1.96
check("l4 s6 MC: a regression on time usually looks significant for a walk", sig / Nn > 0.8, str(sig / Nn))
v = make_volume(91); sdv = v[5:] - v[:-5]
check("l4 s8: seasonal difference has the same mean on every weekday", max(abs(sdv[k::5].mean()) for k in range(5)) < 0.01)
check("l4 s11: plotted spread rejects a unit root at 1%", adfuller(vals(L, "screens[11].canvas.params.series[0].values"))[1] < 0.01)
P(L, "screens[10].explain.text", r"statistic of NUM", adfuller(np.diff(np.log(p)))[0], 0)

# =====================================================================================
# LEVEL 2
# =====================================================================================
L = "l5-own-past"
x = make_ar1(0.6, 500, 5); ax = acf(x, nlags=20)
R = g(L, "screens[0].canvas.params.params.R")
check("l5 s0 caption correlations", all(abs(R[k] - np.corrcoef(x[k:], x[:-k])[0, 1]) < 5e-5 for k in range(1, 11)))
SL = g(L, "screens[1].canvas.params.params.SL")
check("l5 s1 caption slopes (the 495 plotted days)", all(abs(SL[k] - np.polyfit(x[5 - k:500 - k], x[5:], 1)[0]) < 5e-4 for k in range(1, 6)))
xs = np.array([float(c) for c in g(L, "screens[2].canvas.params.rows")[0][1:]]); dv = xs - xs.mean()
K(L, "screens[2].widget.rows[1][1].answer", (dv ** 2).sum(), 1e-9); K(L, "screens[2].widget.rows[2][1].answer", (dv[1:] * dv[:-1]).sum(), 1e-9)
K(L, "screens[2].widget.rows[3][1].answer", acf(xs, nlags=1)[1], 5e-5)
row = g(L, "screens[3].canvas.params.rows")[0]
check("l5 s3 table = statsmodels acf", all(abs(float(row[k + 1]) - ax[k]) < 5e-5 for k in range(6)))
bars = g(L, "screens[4].canvas.state.values")
check("l5 s4 bars = statsmodels acf", all(abs(bars[str(k)] - ax[k]) < 5e-5 for k in range(1, 21)))
P(L, "screens[4].question", r"is NUM\.", 0.6 ** 15, 4)
P(L, "screens[4].explain.text", r"\} = NUM\$ either", math.sqrt((1 + 0.36) / (1 - 0.36) / 500), 3); P(L, "screens[4].explain.text", r"\} = NUM\$, and", 1 / math.sqrt(500), 3)
# Bartlett for an AR(1) at a long lag: sd of rho-hat about sqrt(2.125/n), more than white noise's 1/sqrt(n)
Nn = 500 if FAST else 4000; e = np.random.default_rng(9031).standard_normal((Nn, 500)); X = np.empty_like(e); X[:, 0] = e[:, 0] / 0.8
for t in range(1, 500): X[:, t] = 0.6 * X[:, t - 1] + e[:, t]
D = X - X.mean(1, keepdims=True); r15 = (D[:, 15:] * D[:, :-15]).sum(1) / (D * D).sum(1)
check("l5 s4 MC: sd of rho-hat(15) for this AR(1) about 0.065", 0.057 < r15.std() < 0.070, str(r15.std()))
K(L, "screens[5].widget.answer", 1.96 / math.sqrt(500), 5e-5); K(L, "screens[5].widget.wrong[1].value", 1.96 / 500, 5e-5); K(L, "screens[5].widget.wrong[2].value", 1.645 / math.sqrt(500), 5e-5)
wk = make_walk(4, 500); aw = acf(wk, nlags=20)
P(L, "screens[7].prose", r": NUM at lag 1", aw[1], 3); P(L, "screens[7].prose", r", NUM at lag 10", aw[10], 3)
P(L, "screens[7].explain.text", r"give NUM and", acf(make_walk(5, 500), nlags=10)[10], 2); P(L, "screens[7].explain.text", r"and NUM\. Slow", acf(make_walk(6, 500), nlags=10)[10], 2)
check("l5 s7: the walk's changes have no bar outside the band", np.abs(acf(np.diff(wk), nlags=20)[1:]).max() < 1.96 / math.sqrt(500))
av = acf(v, nlags=20); bars = g(L, "screens[8].canvas.state.values")
check("l5 s8 bars = acf of make_volume(91)", all(abs(bars[str(k)] - av[k]) < 5e-5 for k in range(1, 21)))
P(L, "screens[8].prose", r"pm NUM\$", 1.96 / math.sqrt(300), 3)
P(L, "screens[9].widget.options[0].text", r"pm NUM", 1.96 / math.sqrt(1000), 3)
rt = np.diff(np.log(p)); art = acf(rt, nlags=20)[1:]
P(L, "screens[10].prose", r"pm NUM\$", 1.96 / math.sqrt(len(rt)), 3); P(L, "screens[10].prose", r"largest is NUM at", art[np.argmax(np.abs(art))], 3)
P(L, "screens[10].prose", r"at lag NUM", np.argmax(np.abs(art)) + 1, 0)
# finding 7 (fix pass): the stylised fact cites Cont (2001), fact 1 "absence of autocorrelations", not Tsay chapter 2
check("l5 s10 prose: the no-autocorrelation stylised fact cites Cont (2001), not Tsay",
      "Cont, 2001" in S(L, "screens[10].prose") and "Tsay" not in S(L, "screens[10].prose"), "source named for the stylised fact")
check("l5 s10: every bar inside the band", np.abs(art).max() < 1.96 / math.sqrt(len(rt)))
P(L, "screens[11].explain.text", r"= NUM\$; the", -1 / (0.09 + 2), 3)
rng = np.random.default_rng(9030); rv = []
for i in range(200 if FAST else 2000):
    mid = np.cumsum(0.3 * rng.standard_normal(1000)); dd = np.diff(mid + rng.choice([-1, 1], 1000)); rv.append(np.corrcoef(dd[:-1], dd[1:])[0, 1])
m_ = re.search(r"trades give " + NUM, S(L, "screens[11].explain.text"))
check("l5 s11 MC: Roll's -0.478 is the mean, and the lesson's 1,000-trade figure is inside the central 99% of samples",
      abs(np.mean(rv) + 0.478) < 0.005 and m_ is not None and np.quantile(rv, 0.005) < float(m_.group(1)) < np.quantile(rv, 0.995), f"{np.mean(rv):.4f}")
K(L, "quiz[0].widget.answer", 1.96 / math.sqrt(20), 0.005); P(L, "quiz[2].prose", r"pm NUM\$", 1.96 / math.sqrt(2500), 3)

L = "l6-pure-noise"
lv = g(L, "screens[0].canvas.left.state.values"); rv_ = g(L, "screens[0].canvas.right.state.values")
a24 = acf(make_wn(24), nlags=20); a3 = acf(make_wn(3), nlags=20)
check("l6 s0: A is make_wn(24), C is make_wn(3), D is the AR(1)", all(abs(lv[f"a{k}"] - a24[k]) < 5e-5 for k in range(1, 13)) and all(abs(rv_[f"c{k}"] - a3[k]) < 5e-5 for k in range(1, 13))
      and all(abs(rv_[f"d{k}"] - ax[k]) < 5e-5 for k in range(1, 13)))
P(L, "screens[1].hints[2].text", r"= NUM\$\.", 1 - 0.95 ** 20, 3)
rb = [g(L, "screens[3].canvas.state.values")[str(k)] for k in range(1, 6)]
ssum = sum(rb[k - 1] ** 2 / (100 - k) for k in range(1, 6))
K(L, "screens[3].widget.rows[0][1].answer", ssum, 5e-7); K(L, "screens[3].widget.rows[1][1].answer", 100 * 102 * ssum, 0.005)
check("l6 s3 printed 5% point of chi2(5)", abs(float(g(L, "screens[3].widget.rows[2][1]")) - chi2.ppf(0.95, 5)) < 0.005)
P(L, "screens[3].explain.text", r"p = NUM", chi2.sf(100 * 102 * ssum, 5), 3)
q3 = LBq(make_wn(3), 10); q6 = LBq(x, 10)
P(L, "screens[4].prose", r"\$Q = NUM\$, p = 0\.88", q3[0], 2); P(L, "screens[4].prose", r"p = NUM\. For", q3[1], 4); P(L, "screens[4].prose", r"\$Q = NUM\$, p below", q6[0], 1)
P(L, "screens[4].prose", r"beyond NUM", chi2.ppf(0.95, 10), 2)
check("l6 s4: p below 1e-60; the plotted density is chi2(10)", q6[1] < 1e-60 and abs(7.0 ** 4 * math.exp(-3.5) / 768 - chi2.pdf(7.0, 10)) < 1e-12 and "x^4*exp(-x/2)/768" in g(L, "screens[4].canvas.params.functions[0].expr"))
rows = g(L, "screens[5].canvas.params.rows"); q320 = LBq(make_wn(3), 20)
check("l6 s5 table", abs(float(rows[0][2]) - q3[0]) < 5e-5 and abs(float(rows[0][3]) - q3[1]) < 5e-5 and abs(float(rows[1][2]) - q320[0]) < 5e-3 and abs(float(rows[1][3]) - q320[1]) < 5e-5 and abs(float(rows[2][2]) - q6[0]) < 5e-3
      and 1.5e-68 < q6[1] < 2.5e-68)
P(L, "screens[5].explain.text", r"p = NUM", LBq(make_ar1(0.3, 30, 7), 10)[1], 2)
q24 = LBq(make_wn(24), 20)
P(L, "screens[6].prose", r"\$Q = NUM\$", q24[0], 2); P(L, "screens[6].prose", r"p = NUM\.", q24[1], 3)
P(L, "screens[6].prose", r"are NUM and", a24[6], 3); P(L, "screens[6].prose", r"and NUM, just", a24[12], 3)
# size of Ljung-Box and the bar-by-bar alarm rate, 20 lags of 500 days of white noise
Nn = 3000 if FAST else 40000; rng = np.random.default_rng(9040)
E = rng.standard_normal((Nn, 250)); D = E - E.mean(1, keepdims=True); den = (D * D).sum(1); Q = np.zeros(Nn)
for k in range(1, 11): Q += ((D[:, k:] * D[:, :-k]).sum(1) / den) ** 2 / (250 - k)
lbsize = (chi2.sf(Q * 250 * 252, 10) < 0.05).mean()
check("l6 s7 MC: Ljung-Box keeps about 5% (n=250, m=10)", 0.04 < lbsize < 0.065, str(lbsize))
E = rng.standard_normal((Nn, 500)); D = E - E.mean(1, keepdims=True); den = (D * D).sum(1); cnt = np.zeros(Nn)
for k in range(1, 21): cnt += np.abs((D[:, k:] * D[:, :-k]).sum(1) / den) > 1.96 / math.sqrt(500)
alarm = (cnt > 0).mean(); se_al = math.sqrt(alarm * (1 - alarm) / Nn)
m_ = re.search(r"alarm on (?:about )?" + NUM + r"% of noise samples at 20 lags", S(L, "screens[7].prose"))
check("l6 s7 prose MC: bar-by-bar reading alarms on the printed share of 500-day noise samples at 20 lags",
      m_ is not None and abs(alarm - float(m_.group(1)) / 100) < 3 * se_al + 0.005,
      f"printed {m_.group(1) if m_ else '?'}%, simulated {alarm * 100:.1f}% (se {se_al * 100:.2f}); 1 - 0.95^20 = 64% is the independent-5% model, mean count {cnt.mean():.3f}")
P(L, "screens[7].explain.text", r"sd is NUM", math.sqrt(0.05 * 0.95 / 200), 3)
gr, gs2 = simulate_garch(2e-6, 0.08, 0.90, 2000, 7); qg = LBq(gr, 10); qg2 = LBq(gr ** 2, 10)
P(L, "screens[8].prose", r"returns \$Q = NUM\$", qg[0], 2); P(L, "screens[8].prose", r"p = NUM;", qg[1], 2); P(L, "screens[8].prose", r"squared returns \$Q = NUM\$", qg2[0], 0)
check("l6 s8: squares' p below 1e-300; canvas is the seeded GARCH", qg2[1] < 1e-300 and np.abs(vals(L, "screens[8].canvas.left.params.series[0].values") - np.round(gr[:750] * 100, 2)).max() < 1e-9)
s7 = make_ar1(0.3, 500, 7); q1 = LBq(s7 - s7.mean(), 10); f7 = ARIMA(s7, order=(1, 0, 0)).fit(); q2_ = LBq(f7.resid, 10, 1)
P(L, "screens[11].prose", r"Q\(10\) = NUM\$, p = 0\.000001", q1[0], 1); P(L, "screens[11].prose", r"p = NUM\. Model 2", q1[1], 6)
P(L, "screens[11].prose", r"hat\\phi = NUM", f7.params[1], 3); P(L, "screens[11].prose", r"residual \$Q\(10\) = NUM", q2_[0], 2); P(L, "screens[11].prose", r"p = NUM\. On", q2_[1], 2)
check("l6 s11 (fix): Q(10) on AR(1) residuals read on 9 degrees of freedom, constant-only on 10", abs(q2_[1] - chi2.sf(q2_[0], 9)) < 1e-12 and abs(q1[1] - chi2.sf(q1[0], 10)) < 1e-12
      and re.search(r"m - p - q\$ degrees of freedom: 10 for model 1, 9 for model 2", S(L, "screens[11].prose")) is not None)
# the m - p - q rule itself: size of Q(10) on AR(1) residuals with 9 and with 10 degrees of freedom
Nn = 400 if FAST else 6000; e = np.random.default_rng(9042).standard_normal((Nn, 500)); X = np.empty_like(e); X[:, 0] = e[:, 0] / 0.8
for t in range(1, 500): X[:, t] = 0.6 * X[:, t - 1] + e[:, t]
a_ = X[:, :-1]; b_ = X[:, 1:]; am = a_.mean(1, keepdims=True); bm = b_.mean(1, keepdims=True); ph = ((a_ - am) * (b_ - bm)).sum(1) / ((a_ - am) ** 2).sum(1)
RS = (b_ - bm) - ph[:, None] * (a_ - am); D = RS - RS.mean(1, keepdims=True); den = (D * D).sum(1); Q = np.zeros(Nn); nn = RS.shape[1]
for k in range(1, 11): Q += ((D[:, k:] * D[:, :-k]).sum(1) / den) ** 2 / (nn - k)
Q *= nn * (nn + 2)
check("l6 s11 MC: Q(10) of AR(1) residuals has size nearer 5% on 9 df than on 10", abs((chi2.sf(Q, 9) < 0.05).mean() - 0.05) < abs((chi2.sf(Q, 10) < 0.05).mean() - 0.05) + 0.004,
      f"{(chi2.sf(Q, 9) < 0.05).mean():.3f} {(chi2.sf(Q, 10) < 0.05).mean():.3f}")
s30 = make_ar1(0.3, 30, 7); q30 = LBq(s30, 10)
P(L, "quiz[2].prose", r"rho_1 = NUM", acf(s30, nlags=1)[1], 2); P(L, "quiz[2].prose", r"Q\(10\) = NUM", q30[0], 2); P(L, "quiz[2].prose", r"p = NUM", q30[1], 2)
P(L, "quiz[2].widget.options[2].why", r"pm NUM\$", 1.96 / math.sqrt(30), 2)

L = "l7-today-depends-on-yesterday"
P(L, "screens[0].hints[2].text", r"0\.9\^\{21\} = NUM", 0.9 ** 21, 3); P(L, "screens[0].hints[2].text", r"0\.9\^\{22\} = NUM", 0.9 ** 22, 3)
P(L, "screens[0].feedback.byKey.six", r"0\.6\^5 = NUM", 0.6 ** 5, 3)
K(L, "screens[2].widget.rows[0][1].answer", 0.2 / 0.4, 1e-9); K(L, "screens[2].widget.rows[1][1].answer", 1 / 0.64, 1e-9)
phh, cc = np.polyfit(x[:-1], x[1:], 1)
P(L, "screens[3].prose", r"x_t = NUM \+", cc, 4); P(L, "screens[3].prose", r"\+ NUM x_", phh, 4)
y1 = make_ar1(0.6, 500, 5, c=1.0); fy = ARIMA(y1, order=(1, 0, 0)).fit(); oy = np.polyfit(y1[:-1], y1[1:], 1)
P(L, "screens[4].prose", r"`const` NUM", fy.params[0], 4); P(L, "screens[4].prose", r"`ar\.L1` NUM", fy.params[1], 4); P(L, "screens[4].prose", r"`sigma2` NUM", fy.params[2], 4)
P(L, "screens[4].prose", r"intercept NUM", oy[1], 4)
K(L, "screens[4].widget.answer", 2.4789 * (1 - 0.6418), 0.005); K(L, "screens[4].widget.wrong[1].value", 2.4789 / (1 - 0.6418), 0.005)
P(L, "screens[4].explain.text", r"x_0 = NUM", y1[0], 2)
P(L, "screens[4].explain.text", r"places, NUM and", ARIMA(y1[20:], order=(1, 0, 0)).fit().params[1], 3); P(L, "screens[4].explain.text", r"and NUM\.$", np.polyfit(y1[20:-1], y1[21:], 1)[0], 3)
fx = ARIMA(x, order=(1, 0, 0)).fit(); rows = g(L, "screens[5].canvas.params.rows")
check("l7 s5 table: params and bse (statsmodels 0.15)", all(abs(float(rows[0][k + 1]) - fx.params[k]) < 5e-5 for k in range(3)) and all(abs(float(rows[1][k + 1]) - fx.bse[k]) < 5.1e-4 for k in range(3)),
      f"{fx.params} {fx.bse}")
P(L, "screens[5].prose", r"\} = NUM\$\.", math.sqrt(0.64 / 500), 3)
d6 = np.array(g(L, "screens[6].canvas.params.data"), float)
P(L, "screens[6].explain.text", r"average NUM", d6.mean(), 3); P(L, "screens[6].explain.text", r"with sd NUM", d6.std(ddof=1), 2)
check("l7 s6 options: range 0.3 to 0.78, fewer than half above 0.6", abs(d6.min() - 0.30) < 0.006 and abs(d6.max() - 0.78) < 0.006 and (d6 > 0.6).mean() < 0.5)
def ols_many(phi, n, N, seed):
    e = np.random.default_rng(seed).standard_normal((N, n)); X = np.empty_like(e); X[:, 0] = e[:, 0]
    for t in range(1, n): X[:, t] = phi * X[:, t - 1] + e[:, t]
    a_ = X[:, :-1]; b_ = X[:, 1:]; am = a_.mean(1, keepdims=True); bm = b_.mean(1, keepdims=True)
    return ((a_ - am) * (b_ - bm)).sum(1) / ((a_ - am) ** 2).sum(1)
h1 = ols_many(0.6, 100, 2000 if FAST else 20000, 9050); h5 = ols_many(0.6, 500, 2000 if FAST else 20000, 9051)
check("l7 s6 MC: 100-day estimates centre a little below 0.6 (bias about (1+3phi)/n), sd near 0.08", abs((0.6 - h1.mean()) - 2.8 / 100) < 0.004 and abs(h1.std() - 0.08) < 0.008, f"{h1.mean():.4f} {h1.std():.4f}")
m_ = re.search(r"at 500 days they average " + NUM, S(L, "screens[6].explain.text"))
check("l7 s6 MC: the 500-day average is within the 200-seed sampling range of the fresh-seed mean", m_ is not None and abs(float(m_.group(1)) - h5.mean()) < 3 * h5.std() / math.sqrt(200), f"{h5.mean():.4f}")
fp = ARIMA(p, order=(1, 0, 0)).fit()
P(L, "screens[7].prose", r"hat\\phi = NUM", fp.params[1], 4); P(L, "screens[7].prose", r"standard error NUM", fp.bse[1], 3); P(L, "screens[7].prose", r"mean of £NUM", fp.params[0], 2)
P(L, "screens[7].explain.text", r"hat\\phi = NUM", ARIMA(rt, order=(1, 0, 0)).fit().params[1], 3)
P(L, "screens[10].prose", r"pm NUM\$", 1.96 / math.sqrt(600), 3)
check("l7 s10: about 1,500 months for a band below 0.05", abs((1.96 / 0.05) ** 2 - 1500) < 60 and "1500 months" in S(L, "screens[10].hints[2].text"))
f9 = ARIMA(make_ar1(0.9, 500, 5), order=(1, 0, 0)).fit()
P(L, "screens[11].prose", r"hat\\mu = NUM", f9.params[0], 3); P(L, "screens[11].prose", r"hat\\phi = NUM", f9.params[1], 3)
K(L, "screens[11].widget.answer", 2 * 0.915 ** 5, 0.005); K(L, "screens[11].widget.wrong[0].value", 2 * 0.915, 0.005)
wq = make_walk(12, 60, drift=0.3); P(L, "quiz[1].prose", r"hat\\phi = NUM", np.polyfit(wq[:-1], wq[1:], 1)[0], 4)
check("l7 quiz q-se key", abs(math.sqrt(0.75 / 400) - 0.043) < 0.0005 and g(L, "quiz[3].widget.options[0].text") == "0.043" and g(L, "quiz[3].widget.options[0].correct") is True)

L = "l8-partial"
Bs = make_arma([0.5, 0.3], [], 500, 11); aB = acf(Bs, nlags=20); pA = pacf(x, nlags=20); pB = pacf(Bs, nlags=20)
def reg(xx, k):
    n = len(xx); X = np.column_stack([np.ones(n - k)] + [xx[k - j:n - j] for j in range(1, k + 1)])
    return np.linalg.lstsq(X, xx[k:], rcond=None)[0][1:]
C1 = g(L, "screens[1].canvas.params.params.C1"); C2 = g(L, "screens[1].canvas.params.params.C2")
check("l8 s1 explore table", all(np.abs(np.array(C1[k - 1]) - reg(x, k)).max() < 5e-4 and np.abs(np.array(C2[k - 1]) - reg(Bs, k)).max() < 5e-4 for k in range(1, 5)))
K(L, "screens[1].widget.rows[0][1].answer", reg(x, 2)[1], 5e-4); K(L, "screens[1].widget.rows[1][1].answer", reg(Bs, 2)[1], 5e-4)
bars = g(L, "screens[3].canvas.state.values")
check("l8 s3 bars = statsmodels pacf (default, Yule-Walker)", all(abs(bars[str(k)] - pA[k]) < 5e-5 for k in range(1, 21)))
check("l8 s3 key: lags 1 and 3 outside the band", [k for k in range(1, 21) if abs(pA[k]) > 0.0877] == [1, 3] and g(L, "screens[3].widget.answer") == ["x1", "x3"])
bars = g(L, "screens[4].canvas.state.values")
check("l8 s4 bars", all(abs(bars["acf"][str(k)] - aB[k]) < 5e-5 and abs(bars["pacf"][str(k)] - pB[k]) < 5e-5 for k in range(1, 21)))
inside = 0
for k in range(3, 21):
    if abs(pB[k]) > 0.0877: break
    inside += 1
words = {"seven": 7, "eight": 8, "nine": 9, "ten": 10}
m_ = re.search(r"one stray bar after (\w+) inside the band", S(L, "screens[4].widget.options[2].why"))
check("l8 s4 option 11: the count of PACF bars inside the band before the stray lag-11 bar", m_ is not None and words.get(m_.group(1)) == inside,
      f"printed '{m_.group(1) if m_ else '?'}', counted {inside} (lags 3 to 10)")
rows = g(L, "screens[5].canvas.params.rows"); oA = pacf(x, nlags=5, method="ols"); oB = pacf(Bs, nlags=5, method="ols")
check("l8 s5 table = pacf(method='ols')", all(abs(float(norm_s(rows[0][k])) - oA[k]) < 5e-5 and abs(float(norm_s(rows[1][k])) - oB[k]) < 5e-5 for k in range(1, 6)))
fa = [ARIMA(x, order=(q_, 0, 0)).fit() for q_ in range(5)]; fb = [ARIMA(Bs, order=(q_, 0, 0)).fit() for q_ in range(5)]
rows = g(L, "screens[6].canvas.params.rows")
check("l8 s6 AIC and BIC table (series B)", all(abs(float(rows[k][1]) - fb[k].aic) < 0.0051 and abs(float(rows[k][2]) - fb[k].bic) < 0.0051 for k in range(5)), str([round(f.aic, 2) for f in fb]))
P(L, "screens[6].explain.text", r"by NUM\.", sorted(f.bic for f in fb)[1] - fb[2].bic, 1); P(L, "screens[6].explain.text", r"only NUM behind", fb[4].aic - fb[2].aic, 2)
P(L, "screens[7].prose", r"AIC NUM for", fa[1].aic, 2); P(L, "screens[7].prose", r"and NUM for \$p = 3", fa[3].aic, 2); P(L, "screens[7].prose", r"BIC NUM and", fa[1].bic, 2); P(L, "screens[7].prose", r"and NUM; the", fa[3].bic, 2)
qa = LBq(fa[1].resid, 10, 1)
P(L, "screens[7].prose", r"Q\(10\) = NUM", qa[0], 2); P(L, "screens[7].prose", r"p = NUM on", qa[1], 2)
check("l8 s7 (fix): 9 degrees of freedom", abs(qa[1] - chi2.sf(qa[0], 9)) < 1e-12 and "10 - 1 = 9" in S(L, "screens[7].prose"))
rows = g(L, "screens[9].canvas.params.rows")
check("l8 s9 AIC table", all(abs(float(rows[k][1]) - fa[k].aic) < 0.0051 and abs(float(rows[k][2]) - fb[k].aic) < 0.0051 for k in range(5)))
check("l8 quiz q-neg: AR(2) 0.5, -0.6 has PACF about 0.31 and -0.6, ACF swinging", abs(ar2_acf(0.5, -0.6)[1] - 0.3125) < 1e-9 and ar2_acf(0.5, -0.6)[2] < 0 and "0.57" in S(L, "quiz[2].widget.options[0].text"))
P(L, "quiz[3].widget.options[0].text", r"approx NUM", math.log(500), 1)

# =====================================================================================
# LEVEL 3
# =====================================================================================
L = "l9-shocks-that-linger"
ma = make_arma([], [0.6], 500, 21); am_ = acf(ma, nlags=10); pm_ = pacf(ma, nlags=10)
bars = g(L, "screens[1].canvas.state.values.sample")
check("l9 s1 bars; s4 PACF bars", all(abs(bars[str(k)] - am_[k]) < 5e-5 for k in range(1, 11)) and all(abs(g(L, "screens[4].canvas.state.values")[str(k)] - pm_[k]) < 5e-5 for k in range(1, 11)))
P(L, "screens[1].explain.text", r"= NUM\$, close", 0.6 / 1.36, 4)
K(L, "screens[2].widget.answer", 1.36, 1e-9)
P(L, "screens[2].explain.text", r"sample gives NUM", ma.mean(), 4)
HAS("l1-returns-not-prices", "screens[2].question", r"sample sd")   # the course's "sample sd" is ddof=1
P(L, "screens[2].explain.text", r"sample variance of the 500 days is NUM", ma.var(ddof=1), 4, label="l9 s2 explain: 'sample variance' at the course's ddof=1")
th = lambda r_: (1 - math.sqrt(1 - 4 * r_ * r_)) / (2 * r_)
pts = g(L, "screens[7].canvas.state.points")
check("l9 s7 roots of the quadratic", abs(pts[0]["x"] - th(0.4631)) < 5e-5 and abs(pts[1]["x"] - 1 / th(0.4631)) < 5e-5)
fm = ARIMA(ma, order=(0, 0, 1)).fit(); far = ARIMA(ma, order=(1, 0, 0)).fit()
P(L, "screens[7].explain.text", r"= NUM, with", fm.params[1], 4); P(L, "screens[7].explain.text", r"`const` NUM", fm.params[0], 4); P(L, "screens[7].explain.text", r"`sigma2` NUM", fm.params[2], 4)
qar = LBq(far.resid, 10, 1); qma = LBq(fm.resid, 10, 1)
P(L, "screens[8].widget.options[2].why", r"Q = NUM", qar[0], 2); P(L, "screens[8].widget.options[2].why", r"AIC is NUM", far.aic, 2); P(L, "screens[8].widget.options[2].why", r"against NUM", fm.aic, 2)
P(L, "screens[8].explain.text", r"p = NUM on", qma[1], 2)
check("l9 s8 (fix): MA(1) residual p read on 9 df", abs(qma[1] - chi2.sf(qma[0], 9)) < 1e-12 and "10 - 1 = 9" in S(L, "screens[8].explain.text") and qar[1] < 1e-5)
e1, e2 = [], []
for s in range(8000, 8000 + (30 if FAST else 200)):
    mm = make_arma([], [0.6], 500, s); e1.append(ARIMA(mm, order=(0, 0, 1)).fit().params[1] - 0.6); r_ = max(min(acf(mm, nlags=1)[1], 0.4999), -0.4999); e2.append(th(r_) - 0.6)
check("l9 s7 MC: likelihood lands closer to the true theta than the lag-1 moment estimate (RMSE, fresh seeds)", np.sqrt(np.mean(np.square(e1))) < 0.6 * np.sqrt(np.mean(np.square(e2))),
      f"{np.sqrt(np.mean(np.square(e1))):.3f} {np.sqrt(np.mean(np.square(e2))):.3f}")
r3 = np.random.default_rng(3).standard_normal(1001)
P(L, "screens[10].explain.text", r"give NUM", acf(r3[1:] + r3[:-1], nlags=1)[1], 4)
P(L, "quiz[0].explain.text", r"sample value is NUM", acf(np.diff(make_wn(3)), nlags=1)[1], 3)
K(L, "quiz[1].widget.answer", -0.4 / 1.16, 5e-5)
check("l9 quiz q-pnl key", abs(-0.25 / 1.5 + 1 / 6) < 1e-12 and "0.17" in S(L, "quiz[3].widget.options[0].text"))

L = "l10-combining"
xa = make_arma([0.7], [0.4], 500, 33); aa_ = acf(xa, nlags=10); pa_ = pacf(xa, nlags=10)
check("l10 s0 bars", all(abs(g(L, "screens[0].canvas.left.state.values")[str(k)] - aa_[k]) < 5e-5 and abs(g(L, "screens[0].canvas.right.state.values")[str(k)] - pa_[k]) < 5e-5 for k in range(1, 11)))
rho1 = (1 + 0.28) * 1.1 / (1 + 0.56 + 0.16)
P(L, "screens[1].explain.text", r"gives NUM at lag 1", rho1, 3); P(L, "screens[2].hints[2].text", r"\$NUM /", 0.7 * rho1, 3)
# fix pass (found by the fixer, counted with round 2): the AR(1) option squares the printed 0.84; 0.84^2 = 0.7056
m_ = re.search(r"\$" + NUM + r"\^2 \\approx " + NUM + r"\$", S(L, "screens[1].widget.options[1].why"))
check("l10 s1 option ar1 why: the printed square equals the printed lag-1 value squared at its printed precision",
      m_ is not None and abs(float(m_.group(1)) ** 2 - float(m_.group(2))) <= 0.005 + 1e-9, f"printed {m_.group(0) if m_ else '?'}")
grid = {(i, j): ARIMA(xa, order=(i, 0, j)).fit() for i in range(3) for j in range(3)}
rows = g(L, "screens[4].canvas.params.rows")
check("l10 s4 AIC grid (statsmodels 0.15)", all(abs(float(rows[i][j + 1]) - grid[(i, j)].aic) < 0.0051 for i in range(3) for j in range(3)), str({k: round(f.aic, 2) for k, f in grid.items()}))
rows = g(L, "screens[3].canvas.params.rows")
check("l10 s3 log-likelihoods", abs(float(norm_s(rows[0][2])) - grid[(1, 1)].llf) < 5e-4 and abs(float(norm_s(rows[1][2])) - grid[(2, 2)].llf) < 5e-4)
K(L, "screens[3].widget.rows[1][2].answer", 8 + 2 * 710.224, 0.005); K(L, "screens[3].widget.rows[2][3].answer", 12 + 2 * 709.303, 0.005)
best = min(f.aic for f in grid.values())
check("l10 s4 key: models within 2 of the best AIC", sorted(f"r{i}c{j + 1}" for (i, j), f in grid.items() if f.aic <= best + 2) == sorted(g(L, "screens[4].widget.answer")))
f11 = grid[(1, 1)]; rows = g(L, "screens[6].canvas.params.rows")
check("l10 s6 parameter table", all(abs(float(norm_s(rows[k][1])) - f11.params[k]) < 5e-5 for k in range(4)))
K(L, "screens[6].widget.answer", 4 * math.log(500) + 2 * 710.224, 0.005); K(L, "screens[6].widget.wrong[1].value", 3 * math.log(500) + 2 * 710.224, 0.005); K(L, "screens[6].widget.wrong[2].value", 4 * math.log10(500) + 2 * 710.224, 0.005)
check("l10 s6 explain: BIC of ARMA(1,1) is the lowest in the grid", min(grid, key=lambda k: grid[k].bic) == (1, 1))
ql = LBq(f11.resid, 10, 2)
P(L, "screens[6].explain.text", r"Q = NUM", ql[0], 4); P(L, "screens[6].explain.text", r"p = NUM, read", ql[1], 4)
check("l10 s6 (fix): read on 8 df", abs(ql[1] - chi2.sf(ql[0], 8)) < 1e-12 and "10 - 2 = 8" in S(L, "screens[6].explain.text"))
x32 = make_arma([0.7], [0.4], 500, 32); F = {}
for o in [(1, 0, 1), (2, 0, 2)]:
    F[o] = (ARIMA(x32, order=o).fit(), ARIMA(x32[:400], order=o).fit())
rows = g(L, "screens[7].canvas.params.rows")
check("l10 s7 table (seed 32)", all(abs(float(rows[k][1]) - F[o][0].aic) < 0.0051 and abs(float(rows[k][2]) - F[o][0].bic) < 0.0051 for k, o in enumerate(F)))
P(L, "screens[7].prose", r"by NUM points", F[(1, 0, 1)][0].aic - F[(2, 0, 2)][0].aic, 2)
oos = {o: float(np.mean((x32[400:] - F[o][1].apply(x32).fittedvalues[400:]) ** 2)) for o in F}
rows = g(L, "screens[8].canvas.params.rows")
check("l10 s8 table: training AIC and in-sample MSE", all(abs(float(rows[k][1]) - F[o][1].aic) < 0.0051 and abs(float(rows[k][2]) - float(np.mean(F[o][1].resid[1:] ** 2))) < 5e-5 for k, o in enumerate(F)))
P(L, "screens[8].feedback.correct", r"scores NUM against", oos[(1, 0, 1)], 4); P(L, "screens[8].feedback.correct", r"against NUM", oos[(2, 0, 2)], 4)
# the keyed claim on fresh seeds: does the true ARMA(1,1) beat ARMA(2,2) out of sample, and does the item say how often?
win, gaps = 0, []
for s in range(7000, 7000 + (16 if FAST else 160)):
    xs_ = make_arma([0.7], [0.4], 500, s); m1 = ARIMA(xs_[:400], order=(1, 0, 1)).fit(); m2 = ARIMA(xs_[:400], order=(2, 0, 2)).fit()
    g1 = np.mean((xs_[400:] - m1.apply(xs_).fittedvalues[400:]) ** 2); g2 = np.mean((xs_[400:] - m2.apply(xs_).fittedvalues[400:]) ** 2); win += g1 < g2; gaps.append(g2 - g1)
share = win / len(gaps)
check("l10 s8 MC: on fresh seeds the smaller model wins on average (the direction of the trap holds)", np.mean(gaps) > 0 and share > 0.5, f"{share:.2f} {np.mean(gaps):.4f}")
txt = S(L, "screens[8].explain.text") + S(L, "screens[8].feedback.correct") + S(L, "screens[8].hints[2].text")
check("l10 s8 keyed claim: the item states its seed dependence (fresh-seed share or 'on average'), since the reversal is not reliable",
      share > 0.9 or re.search(r"fresh seeds|on average|two times in three|not every|most seeds|usually", txt) is not None,
      f"ARMA(1,1) beats ARMA(2,2) on the last 100 days in {share * 100:.0f}% of {len(gaps)} fresh seeds (mean gap {np.mean(gaps):.4f}, sd {np.std(gaps):.3f}); the item presents the 0.0122 reversal as what happens")
if "two times in three" in txt:   # finding 11 (fix pass): the stated rate must match the fresh-seed share
    check("l10 s8 explain: 'about two times in three' matches the fresh-seed share", 0.55 < share < 0.78 or FAST, f"{share:.2f}")
f55 = ARIMA(x32[:400], order=(5, 0, 5)).fit()
P("l10-combining", "quiz[0].prose", r"ell = NUM\$, above", f55.llf, 2); P(L, "quiz[0].prose", r"ARMA\(1, 1\)'s \$NUM", F[(1, 0, 1)][1].llf, 2)
P(L, "quiz[0].widget.options[1].why", r"scores NUM against", float(np.mean((x32[400:] - f55.apply(x32).fittedvalues[400:]) ** 2)), 3)
P(L, "quiz[0].widget.options[2].why", r"only NUM lower", F[(1, 0, 1)][1].aic - f55.aic, 1)
cz = make_arma([0.5], [-0.5], 500, 7); c0 = ARIMA(cz, order=(0, 0, 0)).fit(); c1 = ARIMA(cz, order=(1, 0, 1)).fit()
P(L, "quiz[1].widget.options[1].why", r"returns NUM and", c1.params[1], 4); P(L, "quiz[1].widget.options[1].why", r"and NUM\.", c1.params[2], 4)
P(L, "quiz[1].explain.text", r"at NUM against", c0.aic, 2); P(L, "quiz[1].explain.text", r"against NUM for", c1.aic, 2)
K(L, "quiz[2].widget.answer", math.log(500), 0.0005)

L = "l11-forecast-intervals"
x41 = make_ar1(0.8, 500, 41); f41 = ARIMA(x41, order=(1, 0, 0)).fit(); mu, ph, s2 = f41.params; fc = f41.get_forecast(30); ci = fc.conf_int(alpha=0.05); pm = fc.predicted_mean
P(L, "screens[0].prose", r"reads NUM", x41[-1], 4); P(L, "screens[2].prose", r"hat\\mu = NUM", mu, 4); P(L, "screens[2].prose", r"hat\\phi = NUM", ph, 4); P(L, "screens[4].question", r"sigma\^2 = NUM", s2, 4)
hl = g(L, "screens[0].canvas.params.hlines")
check("l11 s0 dashed lines: mean and mean +/- 1.96 sd", abs(hl[0]["y"] - mu) < 5e-4 and abs(hl[1]["y"] - (mu + 1.96 * math.sqrt(s2 / (1 - ph ** 2)))) < 6e-4 and abs(hl[2]["y"] - (mu - 1.96 * math.sqrt(s2 / (1 - ph ** 2)))) < 6e-4)
hw = lambda h_: (ci[h_ - 1][1] - ci[h_ - 1][0]) / 2
P(L, "screens[1].explain.text", r"is NUM at \$h = 1", hw(1), 4); P(L, "screens[1].explain.text", r", NUM at \$h = 5", hw(5), 4); P(L, "screens[1].explain.text", r"and NUM at \$h = 30", hw(30), 4)
K(L, "screens[2].widget.answer", -0.0931 + 0.7764 ** 5 * (0.0384 + 0.0931), 5e-5); K(L, "screens[2].widget.wrong[0].value", 0.7764 ** 5 * 0.0384, 5e-5)
P(L, "screens[2].explain.text", r"to \$NUM\$ of itself", 0.7764 ** 5, 4)
K(L, "screens[4].widget.answer", 1.96 * math.sqrt(0.9683 * (1 + 0.7764 ** 2)), 5e-4); K(L, "screens[4].widget.wrong[0].value", 1.96 * math.sqrt(2 * 0.9683), 5e-4); K(L, "screens[4].widget.wrong[1].value", 1.96 * math.sqrt(0.9683) * 1.7764, 5e-4)
P(L, "screens[4].explain.text", r"= NUM\$, so", 0.9683 * (1 + 0.7764 ** 2), 4)
rows = g(L, "screens[6].canvas.params.rows")
for row in rows:
    h_ = int(row[0]); check(f"l11 s6 table h={h_}", abs(float(norm_s(row[1])) - pm[h_ - 1]) < 5.1e-5 and abs(float(norm_s(row[2])) - ci[h_ - 1][0]) < 5.1e-5 and abs(float(norm_s(row[3])) - ci[h_ - 1][1]) < 5.1e-5)
K(L, "screens[6].widget.answer", 1.96 * math.sqrt(0.9683 / (1 - 0.7764 ** 2)), 5e-4)
P(L, "screens[6].widget.accept", r"= NUM\$", 1.96 * math.sqrt(0.9683 / (1 - 0.7764 ** 2)), 3); P(L, "screens[6].hints[2].text", r"= NUM\$;", 0.9683 / (1 - 0.6028), 4)
K(L, "screens[6].widget.wrong[0].value", 1.96 * math.sqrt(0.9683 / (1 - 0.7764)), 5e-4); K(L, "screens[6].widget.wrong[1].value", 1.96 * 0.9683 / (1 - 0.7764 ** 2), 1.5e-3)
fmc = fm.get_forecast(4); cim = fmc.conf_int(alpha=0.05); rows = g(L, "screens[7].canvas.params.rows")
P(L, "screens[7].prose", r"varepsilon_n = NUM", fm.resid[-1], 4)
check("l11 s7 table (MA(1) forecasts and half-widths)", abs(float(rows[0][1]) - fmc.predicted_mean[0]) < 5.1e-5 and abs(float(rows[0][2]) - (cim[0][1] - cim[0][0]) / 2) < 5.1e-5 and abs(float(rows[1][2]) - (cim[1][1] - cim[1][0]) / 2) < 5.1e-5
      and abs(float(rows[1][1]) - fmc.predicted_mean[1]) < 5.1e-5)
K(L, "screens[7].widget.answer", 1.96 * math.sqrt(0.9611 * (1 + 0.6186 ** 2)), 5e-4); P(L, "screens[7].widget.accept", r"= NUM\$", 1.96 * math.sqrt(0.9611 * (1 + 0.6186 ** 2)), 3)
w4 = make_walk(4, 500); fw = ARIMA(w4, order=(1, 0, 0)).fit(); fd = ARIMA(w4, order=(0, 1, 0)).fit(); pw, sw_, dw = fw.params[1], fw.params[2], fd.params[0]
P(L, "screens[8].prose", r"hat\\phi = NUM", pw, 4); P(L, "screens[8].prose", r"mean of NUM", fw.params[0], 2)
P(L, "screens[8].widget.options[0].text", r"±NUM", 1.96 * math.sqrt(dw * 250), 1); P(L, "screens[8].widget.options[1].text", r"±NUM", 1.96 * math.sqrt(sw_ * (1 - pw ** 500) / (1 - pw ** 2)), 1)
P(L, "screens[8].explain.text", r"off at ±NUM", 1.96 * math.sqrt(sw_ / (1 - pw ** 2)), 1); P(L, "screens[8].explain.text", r"and ±NUM at 500", 1.96 * math.sqrt(dw * 500), 1)
check("l11 s8: the walk fails the ADF test", adfuller(w4)[1] > 0.05)
# coverage with estimated parameters is a little below 95% (screens[9].explain)
def cover(phi, n, h_, N, seed):
    e = np.random.default_rng(seed).standard_normal((N, n + h_)); X = np.empty_like(e); X[:, 0] = e[:, 0]
    for t in range(1, n + h_): X[:, t] = phi * X[:, t - 1] + e[:, t]
    T = X[:, :n]; a_ = T[:, :-1]; b_ = T[:, 1:]; am = a_.mean(1); bm = b_.mean(1)
    ph_ = ((a_ - am[:, None]) * (b_ - bm[:, None])).sum(1) / ((a_ - am[:, None]) ** 2).sum(1); c_ = bm - ph_ * am
    s2_ = ((b_ - c_[:, None] - ph_[:, None] * a_) ** 2).sum(1) / (n - 3); mu_ = c_ / (1 - ph_)
    return (np.abs(X[:, n + h_ - 1] - (mu_ + ph_ ** h_ * (T[:, -1] - mu_))) <= 1.96 * np.sqrt(s2_ * (1 - ph_ ** (2 * h_)) / (1 - ph_ ** 2))).mean()
Nn = 20000 if FAST else 200000; c5 = cover(0.8, 500, 5, Nn, 9071); c30 = cover(0.8, 500, 30, Nn, 9072)
check("l11 s9 MC: with estimated values the coverage is a little below 95%", 0.93 < c5 < 0.95 and 0.93 < c30 < 0.95, f"{c5:.4f} {c30:.4f}")
exec(g(L, "screens[10].widget.prelude"), NS)
P(L, "screens[10].explain.text", r"about ±NUM", (21.629 + 17.933) / 2, 1)
check("l11 s10 explain: seed-33 ARMA ends far below its mean", xa[-1] < f11.params[0] - 1.5)
spd = 25 + 3 * make_ar1(0.9, 750, 12); fsp = ARIMA(spd, order=(1, 0, 0)).fit(); fcs = fsp.get_forecast(10)
P(L, "screens[11].prose", r"mean of NUM", fsp.params[0], 2); P(L, "screens[11].prose", r"hat\\phi = NUM", fsp.params[1], 4); P(L, "screens[11].prose", r"sigma\^2 = NUM", fsp.params[2], 4); P(L, "screens[11].prose", r"is NUM bp\.", spd[-1], 2)
hw10 = 1.96 * math.sqrt(8.8105 * (1 - 0.8781 ** 20) / (1 - 0.8781 ** 2))
K(L, "screens[11].widget.answer", hw10, 0.005); K(L, "screens[11].widget.wrong[0].value", 1.96 * math.sqrt(8.8105 * 10), 0.05); K(L, "screens[11].widget.wrong[2].value", 1.96 * math.sqrt(8.8105 / (1 - 0.8781 ** 2)), 0.005)
P(L, "screens[11].explain.text", r"forecast is NUM bp", fcs.predicted_mean[-1], 2); P(L, "screens[11].explain.text", r"between NUM and", fcs.conf_int(alpha=0.05)[-1][0], 2); P(L, "screens[11].explain.text", r"and NUM bp", fcs.conf_int(alpha=0.05)[-1][1], 2)
P(L, "screens[11].feedback.byKey.unc", r"= NUM\\%", (1 - 0.8781 ** 20) * 100, 0)

L = "l12-half-life"
sa = vals(L, "screens[0].canvas.params.series[0].values"); sb = vals(L, "screens[0].canvas.params.series[1].values")
P(L, "screens[0].explain.text", r"on days NUM and", int(np.argmax(sa <= 1.5)), 0); P(L, "screens[0].explain.text", r"and NUM here", int(np.argmax(sb <= 1.5)), 0)
HLf = lambda ph_: math.log(0.5) / math.log(ph_)
P(L, "screens[0].feedback.correct", r"About NUM days", HLf(0.9), 1); K(L, "screens[2].widget.answer", HLf(0.8), 5e-4); K(L, "screens[2].widget.wrong[1].value", 1 / HLf(0.8), 5e-4)
P(L, "screens[2].explain.text", r"and NUM for \$\\phi = 0\.99", HLf(0.99), 3)
for pt in g(L, "screens[3].canvas.state.points"):
    if pt["id"].startswith("k"):
        check(f"l12 s3 point phi={pt['label']}", abs(pt["x"] - HLf(float(pt["label"]))) < 5e-4)
K(L, "screens[3].widget.points[0].target", HLf(0.98), 0.005)
px_, py_ = make_pair(3, 1000); Xp = np.column_stack([np.ones(1000), px_]); u = py_ - Xp @ np.linalg.lstsq(Xp, py_, rcond=None)[0]; be, se = dfreg(u)
rows = g(L, "screens[5].canvas.params.rows")
check("l12 s5 regression table", abs(float(rows[0][1]) - be[0]) < 5e-5 and abs(float(rows[0][2]) - se[0]) < 5e-5 and abs(float(norm_s(rows[1][1])) - be[1]) < 5e-5 and abs(float(rows[1][2]) - se[1]) < 5e-5)
b_pr = float(norm_s(rows[1][1])); se_pr = float(rows[1][2])
K(L, "screens[5].widget.answer", HLf(1 + b_pr), 0.005, label="l12 s5 key (fix): 13.30 from the printed b")
check("l12 s5: the key's band also takes the unrounded 13.2877", abs(HLf(1 + be[1]) - g(L, "screens[5].widget.answer")) <= g(L, "screens[5].widget.tol.abs"))
P(L, "screens[5].explain.text", r"= NUM\$ days", HLf(round(1 + b_pr, 4)), 2); K(L, "screens[5].widget.wrong[1].value", math.log(2) / abs(b_pr), 0.006)
P(L, "screens[7].prose", r"runs from NUM to", 1 + b_pr - 1.96 * se_pr, 4); P(L, "screens[7].prose", r"to NUM\. The", 1 + b_pr + 1.96 * se_pr, 4)
K(L, "screens[7].widget.answer", HLf(0.9686), 0.05); P(L, "screens[7].widget.accept", r"= NUM\$", HLf(0.9686), 2)
P(L, "screens[7].explain.text", r"maps to NUM to", HLf(0.9298), 2); P(L, "screens[7].explain.text", r"to NUM days", HLf(0.9686), 2); P(L, "screens[7].explain.text", r"\} = NUM\$\.", math.sqrt((1 - 0.95 ** 2) / 1000), 4)
w26 = make_walk(26, 1000); bw, _ = dfreg(w26)
P(L, "screens[8].prose", r"b = NUM", bw[1], 5); P(L, "screens[8].prose", r"half-life of NUM days", HLf(1 + bw[1]), 0); P(L, "screens[8].widget.options[0].text", r"p = NUM", adfuller(w26)[1], 2)
Nn = 2000 if FAST else 20000; W = np.cumsum(np.random.default_rng(9060).standard_normal((Nn, 1000)), axis=1); a_ = W[:, :-1]; b_ = np.diff(W, axis=1)
bb_ = ((a_ - a_.mean(1, keepdims=True)) * (b_ - b_.mean(1, keepdims=True))).sum(1) / ((a_ - a_.mean(1, keepdims=True)) ** 2).sum(1)
check("l12 s8 MC: on a walk phi-hat lands below 1 almost every time", (bb_ < 0).mean() > 0.93, str((bb_ < 0).mean()))
z95 = make_ar1(0.95, 100, 1); P(L, "screens[10].explain.text", r"around NUM", HLf(1 + dfreg(z95)[0][1]), 1)
K(L, "quiz[2].widget.answer", math.log(0.1) / math.log(0.9), 0.005)
# quiz q-neg explain: "|x_t| is about 0.6|x_{t-1}| on average" - for a stationary series the average size does not shrink at all
Nn = 20000 if FAST else 200000; e = np.random.default_rng(9061).standard_normal((Nn, 2)); x0 = e[:, 0] / math.sqrt(1 - 0.36); x1 = -0.6 * x0 + e[:, 1]
ratio = np.abs(x1).mean() / np.abs(x0).mean()
check("l12 quiz q-neg explain: 'the size |x_t| is about 0.6 of |x_{t-1}| on average' holds in simulation",
      not ("|x_t| \\approx 0.6|x_{t-1}|" in g(L, "quiz[0].explain.text") and ratio > 0.95),
      f"E|x_t| / E|x_(t-1)| = {ratio:.3f} for the stationary AR(1) with phi = -0.6; only the expected value given today shrinks by 0.6")

# =====================================================================================
# REVIEWS, HOMEWORK, PROBLEM SETS
# =====================================================================================
L = "review-1"
K(L, "items[0].widget.answer", math.log(1.08), 5e-5); K(L, "items[3].widget.answer", 1.2 / 0.01, 1e-6); K(L, "items[4].widget.answer", 0.25 / 0.19, 5e-5)
N = 4000 if FAST else 40000; pw250 = (sim_df(0.96, 250, N, 9101) < -2.86).mean(); pw500 = (sim_df(0.96, 500, N, 9102) < -2.86).mean()
check("review-1 r-power MC: 32% and 86% are within a 2,000-path sample's range of the fresh-seed rates",
      abs(pw250 - 0.32) < 0.035 and abs(pw500 - 0.86) < 0.03 and "32% of 2000 paths of 250 days and 86%" in S(L, "items[6].prose"), f"{pw250:.3f} {pw500:.3f}")
Ar = make_walk(31, 500, drift=0.1); Br = 5 + 0.03 * np.arange(500) + make_ar1(0.5, 500, 32); rows = g(L, "items[7].canvas.params.rows")
check("review-1 r-ct table", abs(float(rows[0][1]) - PA(Ar)) < 5e-4 and abs(float(rows[0][2]) - PA(Ar, "ct")) < 5e-3 and abs(float(rows[1][1]) - PA(Br)) < 5e-3 and PA(Br, "ct") < 1e-4)
L = "review-2"
K(L, "items[0].widget.answer", 1.96 / math.sqrt(250), 5e-4)
bars = g(L, "items[1].canvas.state.values"); a68 = acf(make_ar1(0.3, 500, 68), nlags=12)
check("review-2 r-ar03 bars", all(abs(bars[str(k)] - a68[k]) < 5e-5 for k in range(1, 13)))
K(L, "items[2].widget.rows[0][1].answer", 50 * 52 * (0.09 / 49 + 0.04 / 48), 0.005); P(L, "items[2].explain.text", r"p = NUM", chi2.sf(50 * 52 * (0.09 / 49 + 0.04 / 48), 2), 3)
bars = g(L, "items[6].canvas.state.values"); s7_ = make_arma([0.6, -0.3], [], 500, 7); aa7 = acf(s7_, nlags=12); pp7 = pacf(s7_, nlags=12)
check("review-2 r-pacf bars", all(abs(bars["acf"][str(k)] - aa7[k]) < 5e-5 and abs(bars["pacf"][str(k)] - pp7[k]) < 5e-5 for k in range(1, 13)))
K(L, "items[5].widget.answer", 12 + 0.75 * 8, 1e-9)
L = "review-3"
P(L, "items[0].explain.text", r"approx NUM", th(-0.38), 2); K(L, "items[1].widget.answer", th(0.4), 1e-6); K(L, "items[2].widget.answer", 10 + 2401, 1e-6)
K(L, "items[4].widget.answer", 1.96 * math.sqrt(1.25), 5e-4); K(L, "items[5].widget.answer", 2 + 0.6 ** 3 * 3, 1e-6); K(L, "items[6].widget.answer", HLf(0.7), 5e-4)
K(L, "items[7].widget.answer", HLf(1 - 0.02 + 1.96 * 0.006), 0.05); K(L, "items[7].widget.wrong[1].value", HLf(1 - 0.02 - 1.96 * 0.006), 0.05)

L = "homework-1"
K(L, "items[2].widget.answer", -0.045 / 0.012, 1e-6); P(L, "items[2].explain.text", r"about NUM days", HLf(0.955), 0)
mdl = S(L, "items[8].model"); N = 10000 if FAST else 100000
t120 = sim_df(1.0, 120, N, 9103)
check("homework-1 aloud MC: walk statistic on 120 days averages about -1.53, 5% point about -2.89, 46% below -1.645",
      abs(t120.mean() + 1.53) < 0.02 and abs(np.quantile(t120, 0.05) + 2.89) < 0.03 and abs((t120 < -1.645).mean() - 0.46) < 0.012 and "-1.53" in mdl and "46%" in mdl,
      f"{t120.mean():.3f} {np.quantile(t120, 0.05):.3f} {(t120 < -1.645).mean():.3f}")
m_ = re.search(r"-2\.10 has \$p \\approx " + NUM, mdl)
check("homework-1 aloud: p of -2.10 on the Dickey-Fuller table", m_ is not None and abs(float(m_.group(1)) - mackinnonp(-2.10, regression="c", N=1)) < 0.006)
phi10 = 0.5 ** 0.1; pw120 = (sim_df(phi10, 120, N, 9104, True) < -2.89).mean(); ph70 = 0.5 ** (1 / 70); pwh = (sim_df(ph70, 840, N // 5, 9105, True) < -2.87).mean()
p270 = (sim_df(phi10, 270, N // 2, 9106, True) < -2.87).mean()
check("homework-1 aloud MC: about 23% power on 120 days, about 24% on hourly data, 80% at about 270 days",
      abs(pw120 - 0.23) < 0.025 and abs(pwh - 0.24) < 0.03 and abs(p270 - 0.80) < 0.03 and "0.933" in mdl and "0.990" in mdl, f"{pw120:.3f} {pwh:.3f} {p270:.3f}")
P(L, "items[7].model", r"approx NUM\$, a level", 6.1 / 0.0009, -1)
L = "homework-2"
K(L, "items[0].widget.answer", 1 - 0.95 ** 10, 5e-4); K(L, "items[5].widget.answer", math.ceil((1.96 / 0.05) ** 2), 0.5)
P(L, "items[6].widget.options[0].text", r"= NUM\$", math.sqrt((1 - 0.0144) / 250), 3)
rc = make_wn(14395); ac_ = acf(rc, nlags=20); qc = LBq(rc, 20); pr = S(L, "items[7].prompt"); md = S(L, "items[7].model")
check("homework-2 h-cycle: make_wn(14395) reproduces the note", [k for k in range(1, 21) if abs(ac_[k]) > 1.96 / math.sqrt(500)] == [5, 10] and f"{ac_[5]:.3f}" in pr and f"{ac_[10]:.3f}" in pr
      and f"{qc[0]:.2f}" in pr and f"{qc[1]:.3f}" in pr and f"{ac_[15]:.3f}" in md and f"{ac_[20]:.3f}" in md, f"{ac_[[5, 10, 15, 20]]} {qc}")
L = "homework-3"
r1_ = 1.25 * 1.0 / 1.75; K(L, "items[1].widget.answer", 0.5 * r1_, 5e-5); K(L, "items[2].widget.answer", 2 * math.log(1000) - 12, 0.005); K(L, "items[3].widget.answer", 3 / 5, 1e-9)
exec(g(L, "items[4].widget.prelude"), NS); exec(g(L, "items[4].widget.solution"), NS)
hits = [NS["coverage"](0.95, 60, 10, 40, s0) for s0 in range(50000, 50000 + (80 if FAST else 480), 40)]
m_ = re.search(r"It is about " + NUM + r" over", S(L, "items[4].explain.text"))
check("homework-3 h-coverage MC: coverage at phi=0.95, 60 days, h=10 is about 0.8 on fresh seeds", m_ is not None and abs(np.mean(hits) - float(m_.group(1))) < 0.06, f"{np.mean(hits):.3f}")
# h-hl-report runs adfuller's ordinary p-value on a regression residual (its first test): size of that step on two unrelated walks
Nn = 2000 if FAST else 20000; rng = np.random.default_rng(9085)
Wx = np.cumsum(rng.standard_normal((Nn, 1000)), axis=1); Wy = np.cumsum(rng.standard_normal((Nn, 1000)), axis=1)
xm_ = Wx - Wx.mean(1, keepdims=True); ym_ = Wy - Wy.mean(1, keepdims=True); bh = (xm_ * ym_).sum(1) / (xm_ * xm_).sum(1)
eg_size = (df_t_many(ym_ - bh[:, None] * xm_) < -2.86).mean()
item = S(L, "items[5].prose") + S(L, "items[5].explain.text") + S(L, "items[5].widget.how") + S(L, "items[5].widget.starter")
check("homework-3 h-hl-report: the ADF p-value step is sound for the regression residual its first test feeds it, or the item names the Engle-Granger values",
      eg_size < 0.07 or re.search(r"Engle-Granger|cointegrat", item) is not None,
      f"on the residual of one unrelated walk regressed on another, the ordinary 5% Dickey-Fuller point rejects {eg_size * 100:.1f}% of the time, not 5%; the item does not say the residual needs the Engle-Granger values")
P(L, "items[6].explain.text", r"by NUM points", F[(1, 0, 1)][1].bic - F[(2, 0, 2)][1].bic, 2)
P(L, "items[6].explain.text", r"p = NUM against", LBq(F[(2, 0, 2)][1].resid, 10, 4)[1], 3); P(L, "items[6].explain.text", r"against NUM\)", LBq(F[(1, 0, 1)][1].resid, 10, 2)[1], 3)
md = S(L, "items[7].model")
check("homework-3 longform numbers", abs(HLf(0.97) - 22.8) < 0.05 and abs(0.97 ** 10 - 0.737) < 5e-4 and abs(math.sqrt((1 - 0.97 ** 2) / 250) - 0.0154) < 5e-5 and abs(HLf(0.94) - 11.2) < 0.05
      and abs(HLf(0.985) - 46) < 0.5 and all(t_ in md for t_ in ["22.8", "0.737", "0.0154", "11.2", "46 days"]))
md = S(L, "items[8].model"); v5 = 4 * (1 + 0.16 * (1 - 0.8 ** 8) / 0.36); vl = 4 * 0.52 / 0.36
check("homework-3 derivation numbers", all(t_ in md for t_ in [f"{v5:.4f}", f"{1.96 * math.sqrt(v5):.2f}", f"{vl:.4f}", f"{1.96 * math.sqrt(vl):.2f}", f"{1.96 * 2 / 0.6:.2f}"]))
# psi weights of the ARMA(1,1) in the derivation, by simulation of the forecast error variance
Nn = 20000 if FAST else 200000; e = 2 * np.random.default_rng(9080).standard_normal((Nn, 6)); yv = np.zeros(Nn); pe = np.zeros(Nn)
for j in range(1, 6): yv, pe = 0.8 * yv + e[:, j] - 0.4 * pe, e[:, j]
check("homework-3 derivation MC: Var(e_5) of the ARMA(1,1)", abs(yv.var() - v5) < 0.06, f"{yv.var():.3f} {v5:.3f}")

L = "problems-1"
K(L, "items[0].parts[0].widget.answer", -662.4 / 2880, 1e-9); K(L, "items[0].parts[1].widget.answer", -0.23 / math.sqrt(3.2 / 2880), 1e-6); K(L, "items[0].parts[3].widget.answer", 3.2 / (1 - 0.77 ** 2), 5e-5)
K(L, "items[0].parts[4].widget.answer", norm.sf(5 / math.sqrt(3.2 / (1 - 0.77 ** 2))), 5e-6)
check("problems-1 p-airport part 3: 1% point near -3.45 at 364 pairs", abs(mackinnoncrit(N=1, regression="c", nobs=364)[0] + 3.45) < 0.005)
N = 10000 if FAST else 100000; tw = sim_df(1.0, 360, N, 9110); ta = sim_df(0.98, 360, N, 9111, True)
pr = S(L, "items[1].prose")
check("problems-1 p-ppp MC: 5% / 20% at -2.87 and 45% / 89% at -1.645 are within a 2,000-path sample's range of the fresh-seed shares",
      abs((tw < -2.87).mean() - 0.05) < 0.01 and abs((ta < -2.87).mean() - 0.20) < 0.03 and abs((tw < -1.645).mean() - 0.45) < 0.03 and abs((ta < -1.645).mean() - 0.89) < 0.025
      and "5% of walks and 20%" in pr and "45% of walks and 89%" in pr, f"{(tw < -2.87).mean():.3f} {(ta < -2.87).mean():.3f} {(tw < -1.645).mean():.3f} {(ta < -1.645).mean():.3f}")
K(L, "items[1].parts[1].widget.answer", 2.4 / 4.2, 1e-6); K(L, "items[1].parts[2].widget.answer", 10.68 / 26.88, 1e-6); K(L, "items[1].parts[3].widget.answer", 9.6 / 43.8, 1e-6)
K(L, "items[2].parts[0].widget.answer", 0.035 * math.sqrt(2), 1e-7); K(L, "items[2].parts[2].widget.answer", 0.009 * math.sqrt(12), 1e-7); K(L, "items[2].parts[3].widget.answer", math.floor((3.5 / 0.9) ** 2) + 1, 0)
K(L, "items[3].parts[0].widget.answer", math.log(1820 / 1450) / 500 * 1e4, 5e-5); K(L, "items[3].parts[1].widget.answer", 4.55 / (110 / math.sqrt(500)), 0.005); K(L, "items[3].parts[3].widget.answer", (2 * 110 / 4.55) ** 2, 0.5)
L = "problems-2"
q2v = 200 * 202 * (0.44 ** 2 / 199 + 0.24 ** 2 / 198)
K(L, "items[0].parts[1].widget.answer", q2v, 5e-5); K(L, "items[0].parts[3].widget.answer", math.sqrt(900 * (1 - 0.44 ** 2)), 5e-5)
K(L, "items[1].parts[1].widget.answer", 1.38 / 0.15, 1e-9); K(L, "items[1].parts[2].widget.answer", 1.38 + 0.61 * 12 + 0.24 * 13.5, 1e-9); K(L, "items[1].parts[3].widget.answer", 11.94 - (1.84 + 0.8 * 12), 1e-9)
check("problems-2 p-trust: the one-lag slope matches the two-lag fit (rho1 = phi1/(1 - phi2))", abs(0.61 / (1 - 0.24) - 0.80) < 0.005)
K(L, "items[2].parts[0].widget.answer", 4 / (1 - 0.88 ** 2), 5e-5); K(L, "items[2].parts[1].widget.answer", 0.88 ** 5, 5e-7); K(L, "items[2].parts[2].widget.answer", 4 * (1 - 0.88 ** 10) / (1 - 0.88 ** 2), 5e-5)
K(L, "items[2].parts[3].widget.answer", max(k for k in range(1, 10) if 0.5277 ** k > 1.96 / math.sqrt(104)), 0)
K(L, "items[3].parts[1].widget.answer", 0.85 * 36 / 48.25, 5e-7); K(L, "items[3].parts[2].widget.answer", 0.85 ** 4 * 36 / 48.25, 5e-7); K(L, "items[3].parts[3].widget.answer", (0.40 / 0.61) ** (1 / 3), 5e-6)
Nn = 20000 if FAST else 300000; rng = np.random.default_rng(9090); z = rng.standard_normal(Nn + 300); xx = np.empty(Nn + 300); xx[0] = 6 * z[0]
for t in range(1, Nn + 300): xx[t] = 0.85 * xx[t - 1] + 6 * math.sqrt(1 - 0.85 ** 2) * z[t]
est = xx[300:] + 3.5 * rng.standard_normal(Nn); ae = acf(est, nlags=4)
check("problems-2 p-satellite MC: AR(1) plus white error has rho1 0.634 and rho4 0.389", abs(ae[1] - 0.634) < 0.012 and abs(ae[4] - 0.389) < 0.02, f"{ae[1]:.3f} {ae[4]:.3f}")
L = "problems-3"
K(L, "items[0].parts[0].widget.answer", math.sqrt(0.52) * 0.04, 1e-7); K(L, "items[0].parts[1].widget.answer", 0.24 / 0.52, 1e-6); K(L, "items[0].parts[2].widget.answer", 1.96 * 0.6 * 0.04, 1e-7)
K(L, "items[0].parts[3].widget.answer", math.sqrt(12 * 0.52 + 22 * 0.24) * 0.04, 1e-6)
K(L, "items[1].parts[1].widget.answer", 0.25 + 0.82 * 0.30 - 0.20 * 0.12, 1e-9); K(L, "items[1].parts[2].widget.answer", 0.25 + 0.82 * 0.222, 1e-9)
K(L, "items[1].parts[3].widget.answer", min(h_ for h_ in range(1, 40) if 0.222 * 0.82 ** (h_ - 1) < 0.05), 0)
# fix pass (found by the fixer, counted with round 2): the printed log ratio must hold from its printed inputs
# (the old "\ln 0.225/\ln 0.82 = 7.51" gives 7.5165 from the printed 0.225; 7.51 is right only from 0.05/0.222)
m_ = re.search(r"\\ln\(" + NUM + "/" + NUM + r"\)/\\ln " + NUM + " = " + NUM, S(L, "items[1].parts[3].explain.text"))
check("problems-3 p-inflation part 4 explain: ln ratio equals its printed inputs at printed precision",
      m_ is not None and abs(math.log(float(m_.group(1)) / float(m_.group(2))) / math.log(float(m_.group(3))) - float(m_.group(4))) <= 0.005 + 1e-9,
      f"printed {m_.group(0) if m_ else '(no ln(a/b)/ln c form found)'}")
g20 = 9 * 0.5 ** (20 / 12); s20 = math.sqrt(36 * (1 - (0.5 ** (20 / 12)) ** 2))
K(L, "items[2].parts[0].widget.answer", g20, 5e-6); K(L, "items[2].parts[1].widget.answer", s20, 5e-6); K(L, "items[2].parts[2].widget.answer", norm.sf((9 - g20) / s20), 5e-6); K(L, "items[2].parts[3].widget.answer", norm.sf(1.5), 5e-6)
check("problems-3 p-swap part 4: the loss chance falls with the hold and never below P(Z > 1.5)", all(norm.sf(1.5 * math.sqrt((1 - a_) / (1 + a_))) > norm.sf(1.5) for a_ in np.linspace(0.01, 0.99, 50))
      and np.all(np.diff([norm.sf(1.5 * math.sqrt((1 - 0.5 ** (h_ / 12)) / (1 + 0.5 ** (h_ / 12)))) for h_ in range(1, 200)]) < 0))
K(L, "items[3].parts[0].widget.answer", 21.0 - math.log(750), 5e-5); K(L, "items[3].parts[2].widget.answer", 1.13 * 0.88 ** 6, 5e-7); K(L, "items[3].parts[3].widget.answer", 1 + math.log(0.5 / 1.13) / math.log(0.88), 5e-5)

# =====================================================================================
# COURSE POINTERS (lesson named must exist and cover the idea)
# =====================================================================================
CR = os.path.join(ROOT, "app", "content", "courses")
def lesson_text(course, n):
    cj = json.load(open(os.path.join(CR, course, "course.json"), encoding="utf-8"))
    ids = [k for k in cj["lessonNames"] if re.match(rf"l{n}-", k)]
    return (cj["name"], open(os.path.join(CR, course, ids[0] + ".json"), encoding="utf-8").read()) if ids else (cj["name"], "")
for (file, path, said, course, n, needle) in [
    ("l1-returns-not-prices", "screens[1].explain.text", "Markov Chains, lesson 12", "markov", 12, r"sqrt|random walk"),
    ("l2-what-stays-the-same", "screens[7].explain.text", "Markov Chains, lesson 9", "markov", 9, r"[Vv]ariance"),
    ("l4-differencing", "screens[6].explain.text", "Markov Chains, lesson 12", "markov", 12, r"[Tt]rend"),
    ("l1-returns-not-prices", "screens[2].prose", "Financial ML, lesson 5", "fin-ml", 5, r"[Ss]tationary"),
    ("l4-differencing", "screens[10].prose", "Financial ML, lesson 6", "fin-ml", 6, r"[Ff]ractional"),
    ("l9-shocks-that-linger", "screens[10].explain.text", "`fin-ml` lesson 4", "fin-ml", 4, r"[Oo]verlap"),
    ("l1-returns-not-prices", "screens[9].explain.text", "Trees and Ensembles, lesson 4", "ensembles", 4, r"extrapolate"),
    ("l3-unit-root", "screens[7].prose", "Hypothesis Testing, lesson 6", "testing", 6, r"[Pp]ower"),
    ("l3-unit-root", "screens[11].widget.options[1].why", "Hypothesis Testing, lesson 7", "testing", 7, r"p-value"),
    ("l3-unit-root", "quiz[2].widget.options[3].why", "Hypothesis Testing, lesson 9", "testing", 9, r"false"),
    ("l6-pure-noise", "screens[4].feedback.byKey.prob", "Testing, lesson 3", "testing", 3, r"p-value"),
    ("l5-own-past", "screens[1].explain.text", "Regression, lesson 2", "regression", 2, r"covariance"),
    ("l6-pure-noise", "screens[11].explain.text", "Regression, lesson 11", "regression", 11, r"HAC|Newey|robust"),
    ("l5-own-past", "screens[11].prose", "Microstructure, lesson 1", "micro", 1, r"bid"),
    ("l12-half-life", "screens[5].explain.text", "`coint` lesson 7", "coint", 7, r"half-life"),
    ("l12-half-life", "screens[11].explain.text", "`coint` lesson 11", "coint", 11, r"rolling|break"),
    ("l11-forecast-intervals", "screens[0].widget.options[1].why", "`markov` lesson 12", "markov", 12, r"sqrt"),
]:
    name, text = lesson_text(course, n)
    check(f"pointer {file}#{path}: {said}", said in S(file, path) and re.search(needle, text) is not None, f"lesson {n} of {course} ({name}) does not cover /{needle}/ or the pointer text changed")

# =====================================================================================
# CODE WIDGETS: named wrong programs against the hidden tests (the page's compare rules)
# =====================================================================================
def close(a, b):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(close(u_, v_) for u_, v_ in zip(a, b))
    if isinstance(a, (list, tuple)) or isinstance(b, (list, tuple)):
        return False
    try:
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-12) or (math.isnan(float(a)) and math.isnan(float(b)))
    except (TypeError, ValueError):
        return a == b

def first_fail(file, wpath, code):
    w = g(file, wpath); ns = {}
    try:
        exec(w.get("prelude", ""), ns); exec(code, ns)
    except Exception as ex:
        return 0
    for i, t in enumerate(w["tests"]):
        try:
            if t.get("setup"): exec(t["setup"], ns)
            if t.get("compare") == "raises":
                try:
                    eval(t["call"], ns); ok = False
                except Exception as ex:
                    ok = type(ex).__name__ == t["expect"]
            else:
                got = eval(t["call"], ns); want = eval(t["expect"], {"math": math, "inf": math.inf, "nan": math.nan})
                if hasattr(got, "tolist"): got = got.tolist()
                ok = close(got, want) if t.get("compare") == "isclose" else (got == want or (isinstance(want, (list, tuple)) and list(got) == list(want)))
        except Exception:
            ok = False
        if not ok:
            return i + 1
    return None

# (l9 screens[7]: dropping the explicit refusal beyond 0.5 is not a wrong program: math.sqrt of a negative raises ValueError itself.)
MUT = [  # (file, widget path, name of the mistake, text in the solution, replacement)
    ("l1-returns-not-prices", "screens[2].widget", "population sd (ddof=0)", "b.std(ddof=1)", "b.std()"),
    ("l1-returns-not-prices", "screens[3].widget", "simple returns", "np.log(p[1:] / p[:-1])", "p[1:] / p[:-1] - 1"),
    ("l1-returns-not-prices", "screens[3].widget", "yesterday over today", "np.log(p[1:] / p[:-1])", "np.log(p[:-1] / p[1:])"),
    ("l1-returns-not-prices", "screens[5].widget", "regress yesterday on today", "prev, today = x[:-1], x[1:]", "today, prev = x[:-1], x[1:]"),
    ("l1-returns-not-prices", "screens[10].widget", "Desk B without the lag term", "np.exp(c + d * r[n_train - 2:-1])", "np.exp(c)"),
    ("l2-what-stays-the-same", "screens[2].widget", "population sd", "win.std(axis=1, ddof=1)", "win.std(axis=1)"),
    ("l2-what-stays-the-same", "screens[2].widget", "NaNs at the end (window looks ahead)", "np.concatenate([pad, win.mean(axis=1)])", "np.concatenate([win.mean(axis=1), pad])"),
    ("l2-what-stays-the-same", "screens[4].widget", "block means only", " and sds.max() - sds.min() <= tol * scale", ""),
    ("l2-what-stays-the-same", "screens[8].widget", "1 - phi in the variance", "(1 - phi ** 2)", "(1 - phi)"),
    ("l2-what-stays-the-same", "screens[8].widget", "sigma, not sigma squared", "sigma ** 2 /", "sigma /"),
    ("l3-unit-root", "screens[2].widget", "today's value as the regressor", "np.ones(len(dx)), x[:-1]]", "np.ones(len(dx)), x[1:]]"),
    ("l3-unit-root", "screens[4].widget", "noise, not walks", "np.cumsum(rng.standard_normal((sims, n)), axis=1)", "rng.standard_normal((sims, n))"),
    ("l3-unit-root", "screens[6].widget", "reject when p is large", "bool(p < alpha)", "bool(p > alpha)"),
    ("l3-unit-root", "screens[7].widget", "the normal cut-off", "t_stats < -2.86", "t_stats < -1.645"),
    ("l4-differencing", "screens[1].widget", "yesterday minus today", "y[1:] - y[:-1]", "y[:-1] - y[1:]"),
    ("l4-differencing", "screens[3].widget", "difference before the first test", "        if adfuller(y, autolag=\"AIC\")[1] < alpha:\n            return d             # the first d whose difference rejects a unit root\n        y = np.diff(y)", "        y = np.diff(y)\n        if adfuller(y, autolag=\"AIC\")[1] < alpha:\n            return d"),
    ("l4-differencing", "screens[5].widget", "slope only, no intercept", "x - (a + b * t)", "x - b * t"),
    ("l4-differencing", "screens[8].widget", "lag-1 difference", "x[period:] - x[:-period]", "x[1:] - x[:-1]"),
    ("l5-own-past", "screens[3].widget", "no mean removed", "d = x - x.mean()", "d = x - 0.0"),
    ("l5-own-past", "screens[3].widget", "the pairs' own spread (Pearson)", "np.sum(d[k:] * d[:-k]) / denom", "np.corrcoef(x[k:], x[:-k])[0, 1]"),
    ("l5-own-past", "screens[6].widget", "positive bars only", "abs(r[k]) > b", "r[k] > b"),
    ("l5-own-past", "screens[6].widget", "lag 0 counted", "range(1, nlags + 1) if abs", "range(0, nlags + 1) if abs"),
    ("l5-own-past", "screens[6].widget", "band without the root", "z / np.sqrt(n)", "z / n"),
    ("l6-pure-noise", "screens[5].widget", "Box-Pierce (no n - k weights)", "n * (n + 2) * np.sum(r[1:] ** 2 / (n - k))", "n * np.sum(r[1:] ** 2)"),
    ("l6-pure-noise", "screens[5].widget", "lower tail", "chi2.sf(Q, m)", "chi2.cdf(Q, m)"),
    ("l6-pure-noise", "screens[7].widget", "one sample reused", "e = rng.standard_normal(n)", "e = np.random.default_rng(seed).standard_normal(n)"),
    ("l6-pure-noise", "screens[9].widget", "True when it rejects", "bool(p >= alpha)", "bool(p < alpha)"),
    ("l7-today-depends-on-yesterday", "screens[3].widget", "divide by the pairs, not pairs - 2", "/ (len(y) - 2)", "/ len(y)"),
    ("l7-today-depends-on-yesterday", "screens[5].widget", "params unpacked in the wrong order", "mu, phi, sigma2 = res.params", "phi, mu, sigma2 = res.params"),
    ("l8-partial", "screens[5].widget", "the first coefficient, not the newest", "b[-1]", "b[1]"),
    ("l8-partial", "screens[8].widget", "the smallest lag outside", "max(outside) if", "min(outside) if"),
    ("l8-partial", "screens[9].widget", "plain minimum, tolerance ignored", "min(p for p in range(max_p + 1) if aics[p] <= best + tol)", "aics.index(best)"),
    ("l9-shocks-that-linger", "screens[3].widget", "shocks swapped", "mu + e[1:] + theta * e[:-1]", "mu + e[:-1] + theta * e[1:]"),
    ("l9-shocks-that-linger", "screens[5].widget", "theta itself", "theta / (1 + theta ** 2)", "theta"),
    ("l9-shocks-that-linger", "screens[7].widget", "the other root", "(1 - math.sqrt(", "(1 + math.sqrt("),
    ("l10-combining", "screens[7].widget", "AIC whatever the criterion", "res.aic if criterion == \"aic\" else res.bic", "res.aic"),
    ("l10-combining", "screens[9].widget", "refit on all the days (look-ahead)", "res.apply(x).fittedvalues[n_train:]", "ARIMA(x, order=order).fit().fittedvalues[n_train:]"),
    ("l11-forecast-intervals", "screens[3].widget", "starts at h = 0", "range(1, h + 1)", "range(0, h)"),
    ("l11-forecast-intervals", "screens[3].widget", "shrinks towards 0, not the mean", "mu + phi ** k * (x_last - mu)", "phi ** k * x_last"),
    ("l11-forecast-intervals", "screens[5].widget", "phi^h, not phi^(2h)", "phi ** (2 * h)", "phi ** h"),
    ("l11-forecast-intervals", "screens[5].widget", "no walk case", "    if phi == 1:\n        return z * math.sqrt(sigma2 * h)                      # random walk: no shock fades\n", ""),
    ("l12-half-life", "screens[4].widget", "log of a negative phi", "math.log(abs(phi))", "math.log(phi)"),
    ("l12-half-life", "screens[4].widget", "no guard at phi >= 1", "    if abs(phi) >= 1:\n        return math.inf                      # no decay: never gets there\n", ""),
    ("l12-half-life", "screens[6].widget", "the slope b in the log", "math.log(1 + b)", "math.log(abs(b))"),
    ("l12-half-life", "screens[10].widget", "ends swapped", "(round(hl(b - z * se), 2), round(hl(b + z * se), 2))", "(round(hl(b + z * se), 2), round(hl(b - z * se), 2))"),
    ("homework-1", "items[5].widget", "s2 over m, not m - 2", "/ (m - 2)", "/ m"),
    ("homework-2", "items[1].widget", "refuses phi >= 1 only", "abs(phi) >= 1", "phi >= 1"),
    ("homework-2", "items[2].widget", "no n - k weights", "Q += r * r / (n - k)", "Q += r * r / n"),
    ("homework-3", "items[5].widget", "no unit-root test", "    if adfuller(x)[1] > alpha:\n        raise ValueError(\"cannot reject a unit root: no half-life\")\n", ""),
    ("homework-3", "items[6].widget", "ADF on the whole series (look-ahead, the round 1 fix undone)", "adfuller(x[:n_train])[1]", "adfuller(x)[1]"),
    ("homework-3", "items[6].widget", "order chosen by AIC", "res.bic < best_bic", "res.aic < best_bic"),
    ("homework-3", "items[6].widget", "refit on all the days", "full = best_res.apply(x)", "full = ARIMA(x, order=(best[0], 0, best[1])).fit()"),
]
if FAST:
    MUT = [m_ for m_ in MUT if m_[0] not in ("homework-3", "l10-combining") and "ARIMA" not in m_[4]]
for file, wpath, name, old, new in MUT:
    sol = g(file, wpath + ".solution")
    if old not in sol:
        check(f"mutant {file}#{wpath} [{name}]", False, "the solution text changed; update the mutant")
        continue
    if first_fail(file, wpath, sol) is not None:
        check(f"mutant {file}#{wpath}: the solution passes this harness", False, f"solution fails test {first_fail(file, wpath, sol)} here")
        continue
    ff = first_fail(file, wpath, sol.replace(old, new))
    check(f"mutant {file}#{wpath} [{name}] fails a hidden test", ff is not None, "the wrong program passes every hidden test")
    if file == "l5-own-past" and name == "positive bars only":
        check("l5 s6 (round 1 fix): the positive-bars-only program first fails the added test 8", ff == 8, f"first fails test {ff}")
# no byKey.test-N line exists in the course, so there is none to replay
nkeys = sum(len(re.findall(r'"test-\d+"\s*:', open(os.path.join(C, f), encoding="utf-8").read())) for f in os.listdir(C) if f.endswith(".json"))
check("code feedback: byKey.test-N lines in the course (0 expected; any that appear need a mutant here)", nkeys == 0, f"{nkeys} lines")

print(f"{COUNT[0]} checks, {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
