#!/usr/bin/env python3
"""Concept audit checks for arma L1 to L3 (round 1, blind audit of 8585b9b).

Run from the repo root with the venv Python (NumPy, SciPy, statsmodels 0.15):
    python docs/reports/arma-L1-3-concepts.py [--full] [--pyodide <pkgs>]

Every check loads the content JSON, pulls the string or value at its path and tests it. Empirical claims are
checked by Monte Carlo with fixed seeds. A check fails when the content is wrong; those lines carry the finding
number of docs/reviews/audit-arma-1-3.md as [F<n>]. Exit 0 only when every check passes.
  default      deterministic checks, Monte Carlo, and the mutants of the NumPy and adfuller code widgets (native harness)
  --full       also the ARIMA-heavy Monte Carlo (fresh-seed out-of-sample and coverage runs) and ARIMA mutants natively
  --pyodide P  run every mutant through the page grader (tools/code-runner.mjs) under the local Pyodide in P
"""
import json, math, os, re, subprocess, sys, tempfile, warnings
import numpy as np
from scipy.stats import chi2, norm

warnings.filterwarnings("ignore")
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CDIR = os.environ.get("ZQ_ARMA_DIR") or os.path.join(ROOT, "app", "content", "courses", "arma")   # ZQ_ARMA_DIR: a scratch copy, to try a fix
FULL = "--full" in sys.argv
PYO = sys.argv[sys.argv.index("--pyodide") + 1] if "--pyodide" in sys.argv else None
_docs = {}


def doc(f):
    if f not in _docs:
        _docs[f] = json.load(open(os.path.join(CDIR, f + ".json"), encoding="utf-8"))
    return _docs[f]


def P(f, path):
    """Value at a JSON path such as screens[3].widget.options[1].why"""
    v = doc(f)
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        v = v[int(part[1:-1])] if part.startswith("[") else v[part]
    return v


def num(s):
    return float(str(s).replace("−", "-").replace(",", "").replace("{", "").replace("}", ""))


def find(pattern, text, k=1):
    m = re.search(pattern, text)
    if not m:
        raise AssertionError("pattern %r not found in %r" % (pattern, text[:80]))
    return num(m.group(k))


N = r"([-−]?\d[\d,]*\.?\d*)"
fails, count = [], 0


def ck(cid, ok, detail=""):
    global count
    count += 1
    if not ok:
        fails.append(cid)
        print("FAIL %s: %s" % (cid, detail))


def near(a, b, tol):
    return abs(a - b) <= tol


def rnd_ok(printed, exact, dp):
    """printed equals exact at dp decimal places (half-up or half-even)"""
    return abs(printed - exact) <= 0.5 * 10 ** (-dp) + 1e-12


def raw(pattern, text):
    """the number as printed (a string), or None when the pattern is absent"""
    m = re.search(pattern, text)
    return m.group(1) if m else None


def agrees(printed, exact):
    """a printed number equals exact at the precision it is printed to; None (not printed) agrees"""
    if printed is None:
        return True
    s_ = printed.replace("−", "-").replace(",", "")
    return rnd_ok(float(s_), exact, len(s_.split(".")[1]) if "." in s_ else 0)


# ---------------------------------------------------------------- generators, read from the content preludes
G = {}
for f, path in [("l3-unit-root", "screens[6].widget.prelude"), ("l5-own-past", "screens[6].widget.prelude"),
                ("l6-pure-noise", "screens[9].widget.prelude"), ("l10-combining", "screens[5].widget.prelude"),
                ("l12-half-life", "screens[6].widget.prelude"), ("l4-differencing", "screens[8].widget.prelude")]:
    exec(P(f, path), G)
make_price, make_ar1, make_walk, make_wn, make_arma = G["make_price"], G["make_ar1"], G["make_walk"], G["make_wn"], G["make_arma"]
sample_acf, simulate_garch, make_pair = G["sample_acf"], G["simulate_garch"], G["make_pair"]


def df_t_many(W, const=True):
    dx = np.diff(W, axis=1); xl = W[:, :-1]; m = dx.shape[1]
    if not const:
        sxx = (xl ** 2).sum(1); b = (xl * dx).sum(1) / sxx
        return b / np.sqrt(((dx - b[:, None] * xl) ** 2).sum(1) / (m - 1) / sxx)
    xm = xl.mean(1, keepdims=True); ym = dx.mean(1, keepdims=True); sxx = ((xl - xm) ** 2).sum(1)
    b = ((xl - xm) * (dx - ym)).sum(1) / sxx; a = ym[:, 0] - b * xm[:, 0]
    return b / np.sqrt(((dx - a[:, None] - b[:, None] * xl) ** 2).sum(1) / (m - 2) / sxx)


def ar_paths(phi, n, sims, rng, stationary=False):
    e = rng.standard_normal((sims, n)); X = np.empty_like(e)
    X[:, 0] = e[:, 0] / math.sqrt(1 - phi * phi) if (stationary and abs(phi) < 1) else e[:, 0]
    for t in range(1, n):
        X[:, t] = phi * X[:, t - 1] + e[:, t]
    return X


def acf_many(X, K):
    d = X - X.mean(1, keepdims=True); den = (d * d).sum(1)
    return np.stack([(d[:, k:] * d[:, :-k]).sum(1) / den for k in range(1, K + 1)], 1)


def lb_p(X, m, df=None):
    n = X.shape[1]; A = acf_many(X, m)
    return chi2.sf(n * (n + 2) * (A ** 2 / (n - np.arange(1, m + 1))).sum(1), m if df is None else df)


def ls_phi(X):
    z = X[:, :-1]; y = X[:, 1:]; zm = z.mean(1, keepdims=True); ym = y.mean(1, keepdims=True)
    return ((z - zm) * (y - ym)).sum(1) / ((z - zm) ** 2).sum(1)


def all_strings(files):
    out = []

    def go(v, p):
        if isinstance(v, dict):
            for k, x in v.items():
                if k not in ("prelude", "starter", "solution"):
                    go(x, p + "." + k if p else k)
        elif isinstance(v, list):
            for i, x in enumerate(v):
                go(x, "%s[%d]" % (p, i))
        elif isinstance(v, str):
            out.append((p, v))
    for f in files:
        go(doc(f), f + ":")
    return out


LEVEL = ["l1-returns-not-prices", "l2-what-stays-the-same", "l3-unit-root", "l4-differencing", "l5-own-past", "l6-pure-noise",
         "l7-today-depends-on-yesterday", "l8-partial", "l9-shocks-that-linger", "l10-combining", "l11-forecast-intervals", "l12-half-life",
         "review-1", "review-2", "review-3", "homework-1", "homework-2", "homework-3", "problems-1", "problems-2", "problems-3"]

# ================================================================ Level 1
f = "l1-returns-not-prices"
x = np.array(P(f, "screens[4].canvas.params.series[0].values"), float)
slope = np.polyfit(x[:-1], x[1:], 1)[0]
ck("l1.s4.slope", near(P(f, "screens[4].widget.rows[6][2].answer"), slope, 0.005) and near(find(r"\+ " + N + r"\\,x", P(f, "screens[4].explain.text")), slope, 5e-5), slope)
ck("l1.s4.lagcol", [r[2]["answer"] for r in P(f, "screens[4].widget.rows")[1:6]] == list(x[:-1]))
ck("l1.q0.key", near(P(f, "quiz[0].widget.answer"), math.log(245 / 250), 5e-5) and near(P(f, "quiz[0].widget.wrong[0].value"), 245 / 250 - 1, 1e-9) and near(P(f, "quiz[0].widget.wrong[1].value"), math.log(250 / 245), 5e-5))
p12 = make_price(12); b12, a12 = np.polyfit(p12[:749], p12[1:750], 1)
ck("l1.s9.mean", near(P(f, "screens[9].canvas.params.hlines[0].y"), a12 / (1 - b12), 0.005) and near(find(r"£" + N, P(f, "screens[9].widget.options[1].why")), p12[749], 0.005) and near(find(r"£" + N, P(f, "screens[9].widget.options[2].why")), p12.mean(), 0.005))
ck("l1.s0.range", near(find(r"above £" + N, P(f, "screens[0].explain.text")), p12[-250:].min(), 60) and p12[-250:].min() > p12[:750].max() and near(find(r"and £" + N, P(f, "screens[0].explain.text")), p12[:750].max(), 0.005))
pred = a12 + b12 * p12[749:-1]; act = p12[750:]
ck("l1.s6.oos-r2", 1 - ((act - pred) ** 2).sum() / ((act - act.mean()) ** 2).sum() > 0.985, "out-of-sample R2 of the level regression")
t10 = [eval(t["expect"]) for t in P(f, "screens[10].widget.tests")]
ck("l1.s10.71pc", near(find(N + r"% larger", P(f, "screens[10].explain.text")), (t10[2][0] / t10[2][1] - 1) * 100, 0.6) and near(np.polyfit(make_price(6)[:749], make_price(6)[1:750], 1)[0], 0.98, 0.005))
ck("l1.s1.band", near(find(r"\\pm " + N + r"\\%", P(f, "screens[1].hints[2].text")), 2 * 1.2 * math.sqrt(1000), 0.5) and near(find(N + r"% after 1,000", P(f, "screens[1].explain.text")), 1.2 * math.sqrt(1000), 0.5))
rng = np.random.default_rng(101)
W = np.cumsum(rng.choice([-1.0, 1.0], size=(3000, 1000)), 1)
r2 = np.array([np.corrcoef(w[:-1], w[1:])[0, 1] ** 2 for w in W])
ck("l1.q1.walk-r2", P(f, "quiz[1].widget.options[0].correct") and (r2 > 0.95).mean() > 0.97, "share of coin-flip walks with R2 > 0.95: %.3f" % (r2 > 0.95).mean())

f = "l2-what-stays-the-same"
ck("l2.q1.key", near(P(f, "quiz[1].widget.answer"), 1 / (1 - 0.64), 0.002) and near(P(f, "quiz[1].widget.wrong[0].value"), 1 / (1 - 0.8), 1e-9))
ck("l2.s7.var", near(find(r"it gives " + N, P(f, "screens[7].explain.text")), 1 / (1 - 0.95 ** 2), 0.005))
ck("l2.s8.table", all(near(num(r[2]), num(r[1]) ** 2 / (1 - num(r[0]) ** 2), 6e-4) for r in P(f, "screens[8].canvas.params.rows")))
ck("l2.s8.sim", near(find(r"variance of " + N, P(f, "screens[8].feedback.correct")), make_ar1(0.5, 20000, 11)[100:].var(), 6e-4))
top = np.array(P(f, "screens[5].canvas.left.params.series[0].values")); bot = np.array(P(f, "screens[5].canvas.right.params.series[0].values"))
ck("l2.s5.range", near(find(r"range is " + N, P(f, "screens[5].explain.text")), np.ptp(top), 0.06) and near(find(r"walk's " + N, P(f, "screens[5].explain.text")), np.ptp(bot), 0.06))
ck("l2.s5.decay", near(find(r"keeps " + N + "%", P(f, "screens[5].widget.options[1].why")), 100 * 0.95 ** 10, 0.6) and near(find(r"\\approx " + N, P(f, "screens[5].explain.text")), math.log(.5) / math.log(.95), 0.6))
r = np.array(P(f, "screens[10].canvas.left.params.series[0].values")); calm, storm = r[:250].std(ddof=1), r[250:].std(ddof=1)
t = P(f, "screens[10].feedback.correct"); lo, hi, fac = find(r"from " + N + "%", t), find(r"to " + N + "%", t), raw(r"factor of " + N, t)
ck("l2.s10.sds", rnd_ok(lo, calm, 2) and rnd_ok(hi, storm, 2))
ck("l2.s10.factor [F12]", agrees(fac, hi / lo) and hi / lo > 3, "printed %.2f%% to %.2f%% give a factor of %.2f, printed %s (unrounded sds give %.2f)" % (lo, hi, hi / lo, fac, storm / calm))
# weak v strict: a strictly stationary series with finite variance is weakly stationary (true); white noise needs identical draws to be strict
t = P(f, "quiz[0].prose") + " " + P(f, "quiz[0].widget.options[3].why")
ck("l2.q0.strict [F14]", not ("White noise is both" in t and not re.search(r"identical|same distribution|one distribution", t)), "the draws are not said to share one distribution, yet the option calls the series strictly stationary")
ck("l2.s9.wn-mean [F14]", not ("white noise with mean 2" in P(f, "screens[9].widget.options[0].text") and "mean zero" in P("l6-pure-noise", "screens[2].prose")), "l2 calls a mean-2 series white noise; l6 defines white noise with mean zero")

f = "l3-unit-root"
from statsmodels.tsa.adfvalues import mackinnoncrit, mackinnonp
from statsmodels.tsa.stattools import adfuller, kpss, acf as sm_acf, pacf as sm_pacf
from statsmodels.stats.diagnostic import acorr_ljungbox
rows = P(f, "screens[1].canvas.params.rows"); g_, se_ = num(rows[1][1]), num(rows[1][2])
xs = make_ar1(0.9, 500, 72); t_exact = adfuller(xs, maxlag=0, regression="c", autolag=None)[0]
ck("l3.s1.key", near(P(f, "screens[1].widget.answer"), t_exact, 0.005) and near(P(f, "screens[1].widget.wrong[0].value"), se_ / g_, 0.001) and near(P(f, "screens[1].widget.wrong[2].value"), 1 + g_, 0.0005))
ck("l3.s1.printed [F6]", agrees(raw(r"= " + N + r"\$", P(f, "screens[1].widget.accept")), g_ / se_), "printed %.4f / %.4f = %.4f, which rounds to %.2f; the accept line prints %s" % (g_, se_, g_ / se_, round(g_ / se_, 2), P(f, "screens[1].widget.accept")))
big = mackinnoncrit(1, "c"); bigt = mackinnoncrit(1, "ct")
t = P(f, "screens[4].prose")
ck("l3.s4.mackinnon-values", all(near(find(p_, t), v, 0.006) for p_, v in [(N + r" at 1%", big[0]), (N + r" at 5%", big[1]), (N + r" at 10%", big[2])]) and near(find(N + r" at 5%", P(f, "screens[4].explain.text").split("trend term")[1]), bigt[1], 0.006))
ck("l3.s4.source-year [F9]", bool(re.search(r"MacKinnon \((1994|2010)", t)), "statsmodels' adfuller takes its p-values from MacKinnon (1994) and its critical values from MacKinnon (2010); the prose cites " + str(re.findall(r"MacKinnon \([\d, ]+\)", t)))
ck("l3.s4.table", [num(r[2]) for r in P(f, "screens[4].canvas.params.rows")] == [round(v, 2) for v in big] and near(norm.ppf(0.05), -1.645, 1e-3))
x97 = make_ar1(0.97, 500, 114); ra = adfuller(x97, autolag="AIC"); t = P(f, "screens[5].prose")
ck("l3.s5.adf", near(find(r"statistic " + N, t), ra[0], 0.006) and near(find(r"p-value of " + N, t), ra[1], 6e-4) and ra[2] == 0 and all(("%.2f" % v).replace("-", "−") in t for v in ra[4].values()))
ck("l3.s7.halflives", all(near(num(r[1]), math.log(.5) / math.log(num(r[0])), 0.06) for r in P(f, "screens[7].canvas.params.rows")))
kw = kpss(make_walk(71), regression="c", nlags="auto"); ka = kpss(make_ar1(0.8, 500, 73), regression="c", nlags="auto")
ck("l3.s9.kpss", kw[1] <= 0.01 and ka[1] >= 0.10 and near(num(P(f, "screens[9].canvas.params.rows[0][1]")), adfuller(make_walk(71), autolag="AIC")[1], 6e-5))
ck("l3.s8.p045", near(find(r"gives p = " + N, P(f, "screens[8].explain.text")), adfuller(top, autolag="AIC")[1], 0.006), "ADF p of lesson 2's AR(0.95) chart series")
ck("l3.q0.key", P(f, "quiz[0].widget.options[0].correct") and -2.40 > big[1] and -2.40 > big[2])
# Monte Carlo: the Dickey-Fuller null distribution and power (x_0 = e_0, as the lesson simulates)
rng = np.random.default_rng(2026)
tn = df_t_many(np.cumsum(rng.standard_normal((40000, 250)), 1))
t = P(f, "screens[3].explain.text")
ck("l3.s3.null-share", near(find(N + r"% of true walks", t) / 100, (tn < -1.645).mean(), 0.02), "MC share below -1.645: %.3f" % (tn < -1.645).mean())
ck("l3.s3.null-mean", near(find(r"mean " + N, t), tn.mean(), 0.03) and near(find(r"2,000 is " + N, t), np.quantile(tn, 0.05), 0.04))
ck("l3.s7.size", near((tn < -2.86).mean(), 0.05, 0.006) and (tn < -2.86).mean() > (tn < mackinnoncrit(1, "c", 249)[1]).mean())
for tst in P(f, "screens[7].widget.tests"):
    m_ = re.match(r"adf_power\(([\d.]+), (\d+), (\d+), (\d+)\)", tst["call"]); phi, n_ = float(m_.group(1)), int(m_.group(2))
    pw = (df_t_many(ar_paths(phi, n_, 20000, rng)) < -2.86).mean()
    ck("l3.s7.power(%s,%d)" % (m_.group(1), n_), near(float(tst["expect"]), pw, 0.03), "seeded %s, fresh-seed MC %.3f" % (tst["expect"], pw))
for pt in P(f, "screens[8].canvas.state.points"):
    pw = (df_t_many(ar_paths(pt["x"], 250, 20000, rng)) < -2.86).mean()
    ck("l3.s8.curve(%.2f)" % pt["x"], near(pt["y"], pw, 0.03), "curve %.2f, MC %.3f" % (pt["y"], pw))
ck("l3.s8.key", near(P(f, "screens[8].widget.answer"), (df_t_many(ar_paths(0.98, 250, 40000, rng)) < -2.86).mean(), 0.02))
# no constant on a series around 5: the statistic shrinks towards 0 and rejects less often than with a constant
X5 = ar_paths(0.9, 250, 4000, rng, True) * math.sqrt(1 - 0.81) + 5
tnc, tc = df_t_many(X5, const=False), df_t_many(X5)
ck("l3.q1.noconst", P(f, "quiz[1].widget.options[0].correct") and np.median(np.abs(tnc)) < 0.5 * np.median(np.abs(tc)) and (tnc < -1.94).mean() < (tc < -2.87).mean(), "no-constant rejection %.3f, with constant %.3f" % ((tnc < -1.94).mean(), (tc < -2.87).mean()))


def df_t_reg(x, trend):
    dx = np.diff(x); n = len(dx); X = np.column_stack([np.ones(n), x[:-1]] + ([np.arange(n, dtype=float)] if trend else []))
    beta = np.linalg.lstsq(X, dx, rcond=None)[0]; r_ = dx - X @ beta
    return beta[1] / math.sqrt(r_ @ r_ / (n - X.shape[1]) * np.linalg.inv(X.T @ X)[1, 1])


Pth = ar_paths(0.95, 250, 1500, rng, True)
pc, pct = np.mean([df_t_reg(x, False) < -2.87 for x in Pth]), np.mean([df_t_reg(x, True) < -3.43 for x in Pth])
Tth = ar_paths(0.5, 250, 1500, rng, True) + 0.05 * np.arange(250)
qc, qct = np.mean([df_t_reg(x, False) < -2.87 for x in Tth]), np.mean([df_t_reg(x, True) < -3.43 for x in Tth])
ck("l3.s10.trend-costs-power", "costs power" in P(f, "screens[10].explain.text") and pct < pc - 0.05, "power with c %.3f, with ct %.3f" % (pc, pct))
ck("l3.s10.omitted-trend", "towards a unit root" in P(f, "screens[10].explain.text") and qc < 0.2 and qct > 0.9, "trend-stationary series: rejection with c %.3f, with ct %.3f" % (qc, qct))

f = "l4-differencing"
Padf = lambda y, reg="c": adfuller(y, regression=reg, autolag="AIC")[1]
e81 = np.random.default_rng(81).standard_normal(500); w81 = make_walk(81); sw = np.cumsum(w81); tr = 0.05 * np.arange(500) + e81
rows = P(f, "screens[3].canvas.params.rows")
ck("l4.s3.table", near(num(rows[0][1]), Padf(e81), 6e-5) and near(num(rows[1][1]), Padf(w81), 6e-5) and near(num(rows[1][2]), Padf(np.diff(w81)), 6e-5) and near(num(rows[2][1]), Padf(sw), 6e-5) and near(num(rows[2][2]), Padf(np.diff(sw)), 6e-5))
rows = P(f, "screens[7].canvas.params.rows")
ck("l4.s7.table", near(num(rows[0][2]), Padf(w81, "ct"), 6e-5) and near(num(rows[1][1]), Padf(tr), 6e-5) and near(num(rows[1][2]), Padf(tr, "ct"), 6e-5))
dtr = np.diff(tr); t = P(f, "screens[4].feedback.correct")
ck("l4.s4.overdiff", near(find(r"variance is " + N, t), dtr.var(ddof=1), 0.006) and near(find(r"correlation is " + N, t), sm_acf(dtr, nlags=1)[1], 0.006))
tt = np.arange(500); bb, aa = np.polyfit(tt, w81, 1); res = w81 - (aa + bb * tt)
ck("l4.s6.resid", near(find(r"starts at " + N, P(f, "screens[6].explain.text")), res[0], 0.06) and near(find(r"p = " + N, P(f, "screens[6].prose")), Padf(res), 0.006))
Wm = np.cumsum(rng.standard_normal((4000, 500)), 1); tcn = np.arange(500.) - 249.5
bsl = (Wm * tcn).sum(1) / (tcn ** 2).sum(); rs = Wm - Wm.mean(1, keepdims=True) - bsl[:, None] * tcn
share = (np.abs(bsl / np.sqrt((rs ** 2).sum(1) / 498 / (tcn ** 2).sum())) > 1.96).mean()
ck("l4.s6.spurious-trend", "usually looks significant" in P(f, "screens[6].explain.text") and share > 0.6, "share of walks with |t| > 1.96 on time: %.3f" % share)
d5 = np.diff(make_ar1(0.5, 500, 82)); brk = np.array(P("l2-what-stays-the-same", "screens[6].canvas.params.series[0].values")); db = np.diff(brk)
ck("l4.s9.numbers", near(find(r"correlate at " + N, P(f, "screens[9].prose")), sm_acf(d5, nlags=1)[1], 0.006) and near(find(r"change is " + N, P(f, "screens[9].widget.options[3].why")), db[249], 0.006) and (np.abs(db) > abs(db[249])).mean() > 0.1)
# non-rejection with the trend term is not evidence of a stochastic trend: the ct test has low power against slow reversion around a line
t = P(f, "screens[7].hints[2].text")
ck("l4.s7.nonrejection [F10]", not ("Not rejecting means a stochastic trend" in t and pct < 0.5), "hint reads a non-rejection as a stochastic trend; the ct test rejects a phi = 0.95 series only %.0f%% of the time on 250 days" % (100 * pct))
t = P(f, "screens[10].prose")
ck("l4.s10.smallest-d [F11]", bool(re.search(r"smallest|fewest|first \$d\$|and not before", t)), "the displayed rule lacks 'smallest': differenced white noise is stationary for every d, yet white noise is I(0)")
ck("l4.q1.key", P(f, "quiz[1].widget.options[0].correct") and near(-1 / 2, -0.5, 0))

f = "problems-1"
it = P(f, "items[0]"); g0 = -662.4 / 2880; se0 = math.sqrt(3.2 / 2880); v0 = 3.2 / (1 - 0.77 ** 2)
ck("p1.airport", near(it["parts"][0]["widget"]["answer"], g0, 1e-9) and near(it["parts"][1]["widget"]["answer"], g0 / se0, 1e-9) and near(it["parts"][3]["widget"]["answer"], v0, 6e-5)
   and near(it["parts"][4]["widget"]["answer"], norm.sf(5 / math.sqrt(v0)), 1e-5) and near(it["parts"][1]["widget"]["wrong"][1]["value"], g0 / math.sqrt(math.sqrt(3.2) / 2880), 1e-3)
   and near(it["parts"][4]["widget"]["wrong"][0]["value"], norm.sf(5 / math.sqrt(3.2)), 1e-5) and near(mackinnoncrit(1, "c", 364)[0], -3.45, 0.006))
it = P(f, "items[1]")
ck("p1.ppp.keys", near(it["parts"][0]["widget"]["answer"], 36 * .05, 1e-9) and near(it["parts"][1]["widget"]["answer"], 2.4 / 4.2, 1e-6) and near(it["parts"][2]["widget"]["answer"], 10.68 / 26.88, 1e-6) and near(it["parts"][3]["widget"]["answer"], 9.6 / 43.8, 1e-6))
tw = df_t_many(np.cumsum(rng.standard_normal((20000, 360)), 1)); ta = df_t_many(ar_paths(0.98, 360, 20000, rng, True)); t = it["prose"]
shares = [find(r"takes " + N + r"% of walks", t), find(r"and " + N + r"% of the AR\(1\)s\. The normal", t), find(r"takes " + N + r"% of walks and", t.split("normal point")[1]), find(N + r"% of the AR\(1\)s\.$", t)]
mc = [(tw < -2.87).mean(), (ta < -2.87).mean(), (tw < -1.645).mean(), (ta < -1.645).mean()]
ck("p1.ppp.shares", all(near(s / 100, m_, 0.025) for s, m_ in zip(shares, mc)), "printed %s, fresh-seed MC %s" % (shares, np.round(mc, 3)))
it = P(f, "items[2]")
ck("p1.gdp", near(it["parts"][0]["widget"]["answer"], 0.035 * math.sqrt(2), 1e-6) and near(it["parts"][2]["widget"]["answer"], 0.009 * math.sqrt(12), 1e-6) and it["parts"][3]["widget"]["answer"] == math.floor((3.5 / 0.9) ** 2) + 1)
it = P(f, "items[3]"); mu = math.log(1820 / 1450) / 500 * 1e4
ck("p1.gold", near(it["parts"][0]["widget"]["answer"], mu, 1e-3) and near(it["parts"][1]["widget"]["answer"], 4.55 / (110 / math.sqrt(500)), 0.005) and near(it["parts"][3]["widget"]["answer"], (2 * 110 / 4.55) ** 2, 1))

f = "review-1"
ck("r1.keys", near(P(f, "items[0].widget.answer"), math.log(1.08), 2e-4) and near(P(f, "items[3].widget.answer"), 1.2 / 0.01, 1e-6) and near(P(f, "items[4].widget.answer"), 0.25 / 0.19, 1e-3) and near(P(f, "items[4].widget.wrong[0].value"), 0.5 / 0.19, 2e-3))
t = P(f, "items[6].prose"); p250 = (df_t_many(ar_paths(0.96, 250, 20000, rng)) < -2.87).mean(); p500 = (df_t_many(ar_paths(0.96, 500, 20000, rng)) < -2.87).mean()
ck("r1.power", near(find(r"rejected " + N + "%", t) / 100, p250, 0.03) and near(find(r"and " + N + "% of 2,000 paths of 500", t) / 100, p500, 0.03), "MC %.3f and %.3f" % (p250, p500))
A_ = make_walk(31, 500, drift=0.1); B_ = 5 + 0.03 * np.arange(500) + make_ar1(0.5, 500, 32); rows = P(f, "items[7].canvas.params.rows")
ck("r1.ct", near(num(rows[0][1]), Padf(A_), 6e-4) and near(num(rows[0][2]), Padf(A_, "ct"), 6e-3) and near(num(rows[1][1]), Padf(B_), 6e-3) and Padf(B_, "ct") < 1e-4)

f = "homework-1"
ck("h1.tstat", near(P(f, "items[2].widget.answer"), -0.045 / 0.012, 1e-9) and near(find(r"about " + N + " days", P(f, "items[2].explain.text")), math.log(.5) / math.log(.955), 0.6))
t = P(f, "items[8].model"); t120 = df_t_many(np.cumsum(rng.standard_normal((40000, 120)), 1))
phi10 = 0.5 ** 0.1; pw120 = (df_t_many(ar_paths(phi10, 120, 20000, rng, True)) < -2.89).mean(); pwh = (df_t_many(ar_paths(0.5 ** (1 / 70), 840, 20000, rng, True)) < -2.87).mean()
pw270 = (df_t_many(ar_paths(phi10, 270, 20000, rng, True)) < -2.87).mean()
ck("h1.aloud.null", near(find(r"averages about " + N, t), t120.mean(), 0.03) and near(find(r"about " + N + "% of true walks", t) / 100, (t120 < -1.645).mean(), 0.02) and near(find(r"about " + N + " on 120 days", t), mackinnoncrit(1, "c", 119)[1], 0.006))
ck("h1.aloud.p", near(find(r"p \\approx " + N, t), mackinnonp(-2.10, "c", 1), 0.006) and near(find(r"= " + N + r"\$\. On 120", t), phi10, 6e-4))
ck("h1.aloud.power", near(find(r"only about " + N + "% of the time", t) / 100, pw120, 0.03) and near(find(r"\(about " + N + r"%\)", t) / 100, pwh, 0.03) and near(pw270, 0.80, 0.04), "MC power: 120 days %.3f, hourly %.3f, 270 days %.3f" % (pw120, pwh, pw270))
t = P(f, "items[7].model"); ck("h1.ftse", near(find(r"\\approx 6\{,\}" + N, t) + 6000, 6.1 / 0.0009, 5))
bad = 0
for s in range(1000, 1120):
    y = np.cumsum(np.random.default_rng(s).standard_normal(500))
    bad += (Padf(y) < .05) or (Padf(y, "ct") < .05) or not (Padf(np.diff(y)) < .05)
ck("h1.classifier.rate", "3 of 40" in P(f, "items[6].explain.text") and 0.02 <= bad / 120 <= 0.16, "fresh-seed misclassification of walks: %d of 120" % bad)

# ================================================================ Level 2
f = "l5-own-past"
xs8 = np.array([num(v) for v in P(f, "screens[2].canvas.params.rows[0]")[1:]]); d8 = xs8 - xs8.mean(); rws = P(f, "screens[2].widget.rows")
ck("l5.s2.table", rws[0][1]["answer"] == xs8.mean() and rws[1][1]["answer"] == (d8 ** 2).sum() and rws[2][1]["answer"] == (d8[1:] * d8[:-1]).sum() and near(rws[3][1]["answer"], (d8[1:] * d8[:-1]).sum() / (d8 ** 2).sum(), 1e-4))
x65 = make_ar1(0.6, 500, 5); a65 = sm_acf(x65, nlags=20)
ck("l5.s3.acf", np.allclose(sample_acf(x65, 20), a65) and all(near(P(f, "screens[4].canvas.state.values")[str(k)], a65[k], 6e-5) for k in range(1, 21)))
ck("l5.s5.key", near(P(f, "screens[5].widget.answer"), 1.96 / math.sqrt(500), 5e-5) and near(P(f, "screens[5].widget.wrong[1].value"), 1.96 / 500, 5e-5) and near(P(f, "screens[5].widget.wrong[2].value"), 1.645 / math.sqrt(500), 5e-5))
A = acf_many(rng.standard_normal((20000, 500)), 20); band = 1.96 / math.sqrt(500)
ck("l5.s5.bartlett", near(A[:, 0].std(), 1 / math.sqrt(500), 0.002) and near((np.abs(A) > band).mean(), 0.05, 0.006), "sd %.4f, share outside %.4f" % (A[:, 0].std(), (np.abs(A) > band).mean()))
A6 = acf_many(ar_paths(0.6, 500, 20000, rng, True), 16); t = P(f, "screens[4].explain.text")
ck("l5.s4.bartlett-ar", near(find(r"= " + N + r"\$ either way", t), math.sqrt((1 + .36) / (1 - .36) / 500), 6e-4) and near(A6[:, 14].std(), math.sqrt(2.125 / 500), 0.006), "MC sd at lag 15: %.4f" % A6[:, 14].std())
ck("l5.s7.walk-acf", near(find(r"give " + N, P(f, "screens[7].explain.text")), sm_acf(make_walk(5, 500), nlags=10)[10], 0.006) and near(find(r"and " + N + r"\. Slow", P(f, "screens[7].explain.text")), sm_acf(make_walk(6, 500), nlags=10)[10], 0.006))
Ww = np.cumsum(rng.standard_normal((20000, 400)), 1)
walk_mean_fixed = abs(Ww[:, 99].mean()) < 0.3 and abs(Ww[:, 399].mean()) < 0.5 and Ww[:, 399].var() > 3 * Ww[:, 99].var()
for pth in ("screens[7].hints[2].text", "screens[7].explain.text"):
    ck("l5.s7.walk-mean [F3] " + pth, not ("no fixed mean" in P(f, pth) and walk_mean_fixed), "a driftless walk from 0 has mean 0 on every day (MC means %.2f, %.2f at days 100, 400); only its variance grows (%.0f, %.0f)" % (Ww[:, 99].mean(), Ww[:, 399].mean(), Ww[:, 99].var(), Ww[:, 399].var()))
ck("l5.s9.keys", near(1.96 / math.sqrt(1000), 0.062, 5e-4) and P(f, "screens[9].widget.options[0].correct") and near(P(f, "quiz[0].widget.answer"), 1.96 / math.sqrt(20), 0.005))
s_, sm_ = 1.0, 0.3; t = P(f, "screens[11].explain.text")
ck("l5.s11.roll", near(find(r"= " + N + r"\$; the", t), -s_ ** 2 / (sm_ ** 2 + 2 * s_ ** 2), 6e-4))
ck("l5.q2.key", near(1.96 / math.sqrt(2500), find(r"\\pm " + N, P(f, "quiz[2].prose")), 6e-4) and P(f, "quiz[2].widget.options[0].correct"))

f = "l6-pure-noise"
v = P(f, "screens[3].canvas.state.values"); S = sum(v[str(k)] ** 2 / (100 - k) for k in range(1, 6)); Q = 100 * 102 * S; rws = P(f, "screens[3].widget.rows")
ck("l6.s3.Q", near(rws[0][1]["answer"], S, 1e-6) and near(rws[1][1]["answer"], Q, 0.01) and near(num(rws[2][1]), chi2.ppf(.95, 5), 0.006) and Q > chi2.ppf(.95, 5) and near(find(r"p = " + N, P(f, "screens[3].feedback.correct")), chi2.sf(Q, 5), 6e-4))
ck("l6.s1.binomial", P(f, "screens[1].widget.options[0].correct") and near(1 - .95 ** 20, 0.64, 0.005))
pany = (np.abs(A) > band).any(1).mean()
ck("l6.s1.near-independent", near(pany, 1 - .95 ** 20, 0.05), "MC P(at least one of 20 bars outside) = %.3f" % pany)
lb = acorr_ljungbox(make_wn(3), lags=[10]); t = P(f, "screens[4].prose")
ck("l6.s4.lb", near(find(r"Q = " + N, t), lb["lb_stat"].iloc[0], 0.006) and near(find(r"p = " + N, t), lb["lb_pvalue"].iloc[0], 6e-5) and near(find(r"beyond " + N, t), chi2.ppf(.95, 10), 0.006))
for n_, m_ in [(250, 10), (100, 10), (250, 20)]:
    sz = (lb_p(rng.standard_normal((20000, n_)), m_) < 0.05).mean()
    ck("l6.s7.size(%d,%d)" % (n_, m_), 0.035 <= sz <= 0.075, "MC size %.4f" % sz)
pw = [(lb_p(ar_paths(0.15, 500, 10000, rng, True), m_) < .05).mean() for m_ in (1, 10, 20)]
ck("l6.q3.dilution", P(f, "quiz[3].widget.options[0].correct") and pw[0] > pw[1] > pw[2], "LB power at m = 1, 10, 20: %s" % np.round(pw, 3))
ck("l6.q2.power", (lb_p(ar_paths(0.3, 30, 20000, rng, True), 10) < .05).mean() < 0.3 and near(find(r"\\pm " + N, P(f, "quiz[2].widget.options[2].why")), 1.96 / math.sqrt(30), 0.006))
r_, s2_ = simulate_garch(2e-6, 0.08, 0.90, 2000, 7); t = P(f, "screens[8].prose")
ck("l6.s8.garch", near(find(r"returns \$Q = " + N, t), acorr_ljungbox(r_, lags=[10])["lb_stat"].iloc[0], 0.006) and near(find(r"squared returns \$Q = " + N, t), acorr_ljungbox(r_ ** 2, lags=[10])["lb_stat"].iloc[0], 1))
# Ljung-Box on residuals: Q is compared with chi-squared on m - p - q degrees of freedom (Box, Jenkins and Reinsel, ch. 8; Tsay 2.2)
Xr = ar_paths(0.6, 500, 20000, rng, True); zz = Xr[:, :-1]; yy = Xr[:, 1:]; zm = zz.mean(1, keepdims=True); ym = yy.mean(1, keepdims=True)
E = (yy - ym) - (((zz - zm) * (yy - ym)).sum(1) / ((zz - zm) ** 2).sum(1))[:, None] * (zz - zm)
s10, s9 = (lb_p(E, 10) < .05).mean(), (lb_p(E, 10, df=9) < .05).mean()
ck("l6.lb-resid-df.mc", abs(s9 - 0.05) < abs(s10 - 0.05) and s10 < 0.04, "AR(1) residuals, m = 10: size with chi2_10 %.4f, with chi2_9 %.4f" % (s10, s9))
rows = P(f, "screens[11].canvas.params.rows"); q2, p2 = num(rows[1][1]), num(rows[1][2])
uses9 = near(p2, chi2.sf(q2, 9), 0.006) and not near(p2, chi2.sf(q2, 10), 0.006)
taught = " ".join(P(f, "screens[%d].%s" % (i, k)) for i in (10, 11) for k in ("prose", "explain.text"))
ck("l6.s11.df-rule [F2]", not uses9 or bool(re.search(r"m - p|m − p|minus the|fewer degrees|degrees? of freedom|\\chi\^2_\{?9", taught)),
   "the printed p = %.2f is chi2.sf(%.2f, 9); the lesson has taught Q ~ chi2_m, which gives %.2f, and never states the m - p - q rule" % (p2, q2, chi2.sf(q2, 10)))
ck("l6.q1.key", P(f, "quiz[1].widget.answer") == 40 * 0.05)

f = "l7-today-depends-on-yesterday"
ck("l7.s0.key", P(f, "screens[0].widget.answer") == min(h for h in range(1, 99) if 0.9 ** h < 0.1) and P(f, "screens[0].widget.wrong[0].value") == min(h for h in range(1, 99) if 0.6 ** h < 0.1))
rws = P(f, "screens[2].widget.rows"); c_, ph_, s2v = [num(v) for v in P(f, "screens[2].canvas.params.rows[0]")]
ck("l7.s2.moments", near(rws[0][1]["answer"], c_ / (1 - ph_), 1e-9) and near(rws[1][1]["answer"], s2v / (1 - ph_ ** 2), 1e-9) and near(rws[3][1]["answer"], ph_ ** 2, 1e-9))
rows = P(f, "screens[4].canvas.params.rows"); const_, ar_ = num(rows[0][1]), num(rows[1][1])
ck("l7.s4.key", near(P(f, "screens[4].widget.answer"), const_ * (1 - ar_), 0.005) and near(P(f, "screens[4].widget.wrong[1].value"), const_ / (1 - ar_), 0.01))
from statsmodels.tsa.arima.model import ARIMA
x61 = make_ar1(0.6, 500, 5, c=1.0)[20:]; r61 = ARIMA(x61, order=(1, 0, 0)).fit(); sl61, ic61 = np.polyfit(x61[:-1], x61[1:], 1); c61 = r61.params[0] * (1 - r61.params[1])
t = P(f, "screens[4].explain.text")
ck("l7.s4.drop20 [F21]", round(r61.params[1], 2) == round(sl61, 2) and not ("they agree to 2 places" in t and round(c61, 2) != round(ic61, 2)),
   "after dropping 20 days the slopes agree (%.3f and %.3f) but the intercepts c do not (%.3f and %.3f), and c is what the sentence before compares" % (r61.params[1], sl61, c61, ic61))
ph100 = ls_phi(ar_paths(0.6, 100, 40000, rng)); ph500 = ls_phi(ar_paths(0.6, 500, 40000, rng)); t = P(f, "screens[6].explain.text")
ck("l7.s6.bias", near(find(r"average " + N, t), ph100.mean(), 0.01) and near(ph100.std(), math.sqrt(.64 / 100), 0.012) and near(find(r"they average " + N, t), ph500.mean(), 0.003) and near(0.6 - ph100.mean(), (1 + 1.8) / 100, 0.006),
   "MC mean at n = 100: %.4f (sd %.4f); at n = 500: %.4f" % (ph100.mean(), ph100.std(), ph500.mean()))
ck("l7.s5.se", near(ph500.std(), math.sqrt(.64 / 500), 0.003) and near(find(r"= " + N + r"\$\.$", P(f, "screens[5].prose")), math.sqrt(.64 / 500), 6e-4))
ck("l7.q.keys", near(P(f, "quiz[0].widget.answer"), 0.3 / 0.3, 1e-9) and near(P(f, "quiz[2].widget.answer"), 4 * .25, 1e-9) and near(math.sqrt(.75 / 400), 0.043, 5e-4) and near(P(f, "screens[11].widget.answer"), 2 * 0.915 ** 5, 0.005))
ck("l7.q1.slope", near(find(r"= " + N + r"\$\.$", P(f, "quiz[1].prose")), np.polyfit(make_walk(12, 60, 0.3)[:-1], make_walk(12, 60, 0.3)[1:], 1)[0], 6e-5))
Wk = np.cumsum(rng.standard_normal((20000, 500)), 1)
ck("l7.s7.walk-phi-below-1", (ls_phi(Wk) < 1).mean() > 0.9)
# the bid-ask bounce is an MA(1): one negative spike, then nothing; an AR(1) with phi < 0 zigzags
q_ = rng.choice([-1.0, 1.0], size=200000); pr = np.cumsum(0.3 * rng.standard_normal(200000)) + q_; dd = np.diff(pr); dd = dd - dd.mean()
b1, b2 = (dd[1:] * dd[:-1]).sum() / (dd * dd).sum(), (dd[2:] * dd[:-2]).sum() / (dd * dd).sum()
t = P(f, "screens[1].explain.text")
ck("l7.s1.bounce [F1]", not (re.search(r"bid and ask[^.]*look like this", t) and abs(b2) < 0.05 and b1 ** 2 > 0.15),
   "trade-price changes with a bounce have rho1 = %.3f and rho2 = %.3f; the AR(1) zigzag would need rho2 = %.3f" % (b1, b2, b1 ** 2))
ck("l7.s8.walk-mean [F3]", not ("a walk has no mean" in P(f, "screens[8].explain.text") and walk_mean_fixed), "with c = 0 a walk from 0 has mean 0 on every day; what fails at phi = 1 is the pull back, and the variance")
t = P(f, "screens[10].prose")
ck("l7.s10.momentum [F13]", not ("Jegadeesh" in t and re.search(r"a small positive autocorrelation in returns", t) and not re.search(r"relative|losers|cross-section", t)),
   "Jegadeesh and Titman (1993) rank stocks against each other; own-return autocorrelation is one possible source, not the finding")
ck("l7.s10.band", near(find(r"\\pm " + N, t), 1.96 / math.sqrt(600), 6e-4) and near(find(r"about " + N + " months", P(f, "screens[10].explain.text").replace(",", "")), (1.96 / .05) ** 2, 40))

f = "l8-partial"
ck("l8.s5.pacf-ols", np.allclose([num(v) for v in P(f, "screens[5].canvas.params.rows[0]")[1:]], sm_pacf(x65, nlags=5, method="ols")[1:], atol=6e-5) and near(find(r"\(" + N + r" at lag 1\)", P(f, "screens[5].explain.text")), sm_pacf(x65, nlags=1)[1], 6e-5))
rows = P(f, "screens[6].canvas.params.rows")
ck("l8.s6.aic-bic", all(near(num(r[2]) - num(r[1]), (int(r[0]) + 2) * (math.log(500) - 2), 0.02) for r in rows) and near(find(r"by " + N + r"\.$", P(f, "screens[6].explain.text")), num(rows[3][2]) - num(rows[2][2]), 0.06))
rows = P(f, "screens[7].canvas.params.rows")
ck("l8.s7.gaps", near(num(rows[0][1]) - num(rows[0][2]), 1.65, 0.006) and near(num(rows[1][2]) - num(rows[1][1]), 6.8, 0.06))
t = P(f, "screens[7].prose"); q7, p7 = find(r"Q\(10\) = " + N, t), find(r"Q\(10\) = [\d.]+\$, p = " + N, t)
ck("l8.s7.df-rule [F2]", not (near(p7, chi2.sf(q7, 9), 0.006) and not near(p7, chi2.sf(q7, 10), 0.006)) or bool(re.search(r"degrees of freedom|model_df", t + P(f, "screens[7].explain.text"))),
   "p = %.2f is chi2.sf(%.2f, 9); with the taught chi2_10 it is %.2f, and the screen does not say which is used" % (p7, q7, chi2.sf(q7, 10)))
ck("l8.q3.key", near(find(r"\\approx " + N, P(f, "quiz[3].widget.options[0].text")), math.log(500), 0.06))

f = "problems-2"
it = P(f, "items[0]")
ck("p2.etf", near(it["parts"][0]["widget"]["answer"], 79200 / 180000, 1e-9) and near(it["parts"][1]["widget"]["answer"], 200 * 202 * (.44 ** 2 / 199 + .24 ** 2 / 198), 1e-3) and near(it["parts"][3]["widget"]["answer"], math.sqrt(900 * (1 - .44 ** 2)), 1e-3))
it = P(f, "items[1]")
ck("p2.trust", near(it["parts"][1]["widget"]["answer"], 1.38 / (1 - .61 - .24), 1e-6) and near(it["parts"][2]["widget"]["answer"], 9.2 + .61 * 2.8 + .24 * 4.3, 1e-6) and near(it["parts"][3]["widget"]["answer"], 11.94 - (1.84 + .8 * 12), 1e-6) and near(1.96 / math.sqrt(520), 0.086, 5e-4))
it = P(f, "items[2]"); g0 = 4 / (1 - .88 ** 2)
ck("p2.peg", near(it["parts"][0]["widget"]["answer"], g0, 1e-3) and near(it["parts"][1]["widget"]["answer"], .88 ** 5, 1e-5) and near(it["parts"][2]["widget"]["answer"], g0 * (1 - .88 ** 10), 1e-3)
   and it["parts"][3]["widget"]["answer"] == max(k for k in range(1, 9) if (.88 ** 5) ** k > 1.96 / math.sqrt(104)))
it = P(f, "items[3]")
ck("p2.satellite", near(it["parts"][0]["widget"]["answer"], 36 + 3.5 ** 2, 1e-9) and near(it["parts"][1]["widget"]["answer"], .85 * 36 / 48.25, 1e-5) and near(it["parts"][2]["widget"]["answer"], .85 ** 4 * 36 / 48.25, 1e-5) and near(it["parts"][3]["widget"]["answer"], (0.40 / 0.61) ** (1 / 3), 1e-4))

f = "review-2"
ck("r2.keys", near(P(f, "items[0].widget.answer"), 1.96 / math.sqrt(250), 1e-3) and near(P(f, "items[2].widget.rows[0][1].answer"), 50 * 52 * (.09 / 49 + .04 / 48), 0.005) and near(P(f, "items[4].widget.answer"), .4 / .2, 1e-9) and near(P(f, "items[5].widget.answer"), 12 + .75 * 8, 1e-9)
   and near(find(r"p = " + N, P(f, "items[2].explain.text")), chi2.sf(50 * 52 * (.09 / 49 + .04 / 48), 2), 6e-4))
f = "homework-2"
ck("h2.keys", near(P(f, "items[0].widget.answer"), 1 - .95 ** 10, 1e-3) and P(f, "items[5].widget.answer") == math.ceil((1.96 / .05) ** 2) and near(math.sqrt((1 - .12 ** 2) / 250), 0.063, 5e-4))
t = P(f, "items[1].explain.text")
ck("h2.moments.denominators [F5]", not ("both denominators reach zero or flip sign" in t and (1 - (-1.2)) > 0), "at phi = -1.2, a case the item's own tests use, 1 - phi = 2.2: only 1 - phi^2 reaches zero or turns negative")
ck("h2.cycle.p", near(find(r"p = " + N, P(f, "items[7].prompt")), chi2.sf(25.06, 20), 6e-4))

# ================================================================ Level 3
f = "l9-shocks-that-linger"
ck("l9.keys", near(P(f, "screens[2].widget.answer"), 1 + .6 ** 2, 1e-9) and near(P(f, "screens[10].widget.answer"), 1 / 2, 1e-9) and near(P(f, "quiz[0].widget.answer"), -1 / 2, 1e-9) and near(P(f, "quiz[1].widget.answer"), -.4 / 1.16, 5e-5)
   and near(max(th / (1 + th * th) for th in np.linspace(-5, 5, 100001)), 0.5, 1e-6) and near(find(r"gives \$\\hat\\theta = " + N, P(f, "screens[7].explain.text")), (1 - math.sqrt(1 - 4 * .4631 ** 2)) / (2 * .4631), 6e-5))
ck("l9.q3.key", P(f, "quiz[3].widget.options[0].correct") and near(-0.25 / 1.5, find(r"= " + N + r"\$\. A negative", P(f, "quiz[3].explain.text")), 6e-5))
f = "l10-combining"
ph_, th_ = 0.7, 0.4; r1 = (1 + ph_ * th_) * (ph_ + th_) / (1 + 2 * ph_ * th_ + th_ ** 2)
ck("l10.s1.rho1", near(find(r"gives " + N + " at lag 1", P(f, "screens[1].explain.text")), r1, 6e-4) and near(P(f, "screens[2].widget.answer"), ph_, 1e-9))
rows = P(f, "screens[3].canvas.params.rows"); rws = P(f, "screens[3].widget.rows")
ck("l10.s3.aic", near(rws[1][2]["answer"], 2 * int(rows[0][1]) - 2 * num(rows[0][2]), 0.006) and near(rws[2][3]["answer"], 2 * int(rows[1][1]) - 2 * num(rows[1][2]), 0.006))
grid = {(i, j): num(v["answer"] if isinstance(v, dict) else v) for i, r in enumerate(rws) for j, v in enumerate(r[1:])}
best = min(grid.values()); tie = sorted("r%dc%d" % (i, j + 1) for (i, j), v in grid.items() if v <= best + 2)
ck("l10.s4.tie", sorted(P(f, "screens[4].widget.answer")) == tie, tie)
ll = num(P(f, "screens[6].canvas.params.rows[4][1]"))
ck("l10.s6.bic", near(P(f, "screens[6].widget.answer"), 4 * math.log(500) - 2 * ll, 0.006) and near(P(f, "screens[6].widget.wrong[1].value"), 3 * math.log(500) - 2 * ll, 0.006) and near(P(f, "screens[6].widget.wrong[2].value"), 4 * math.log10(500) - 2 * ll, 0.006))
t = P(f, "screens[6].explain.text"); q6, p6 = find(r"Q = " + N, t), find(r"Q = [\d.]+, p = " + N, t)
ck("l10.s6.lb-df", near(p6, chi2.sf(q6, 8), 6e-5), "model_df = 2: chi2.sf(Q, 8)")
ck("l10.s6.df-rule [F2]", bool(re.search(r"degrees of freedom|m - p|m − p|8 degrees", t)), "`model_df=2` is shown with no sentence saying that Q is then read against chi-squared on 10 - 2 = 8 degrees of freedom")
ck("l10.q.keys", near(P(f, "quiz[2].widget.answer"), math.log(500), 1e-3) and P(f, "screens[10].widget.options[0].text") == str(2 + 1 + 2))
rows = P(f, "screens[7].canvas.params.rows")
ck("l10.s7.gaps", near(num(rows[0][1]) - num(rows[1][1]), find(r"by " + N + " points", P(f, "screens[7].prose")), 0.006) and num(rows[0][2]) < num(rows[1][2]))

f = "l11-forecast-intervals"
mu_, ph_, s2_, xn = -0.0931, 0.7764, 0.9683, 0.0384
ck("l11.s2.key", near(P(f, "screens[2].widget.answer"), mu_ + ph_ ** 5 * (xn - mu_), 6e-4) and near(P(f, "screens[2].widget.wrong[0].value"), ph_ ** 5 * xn, 6e-4))
ck("l11.s4.key", near(P(f, "screens[4].widget.answer"), 1.96 * math.sqrt(s2_ * (1 + ph_ ** 2)), 6e-4) and near(P(f, "screens[4].widget.wrong[0].value"), 1.96 * math.sqrt(2 * s2_), 6e-4) and near(P(f, "screens[4].widget.wrong[1].value"), 1.96 * math.sqrt(s2_) * (1 + ph_), 6e-4))
unc = s2_ / (1 - ph_ ** 2); hw = 1.96 * math.sqrt(unc)
ck("l11.s6.key", near(P(f, "screens[6].widget.answer"), hw, 0.003))
ck("l11.s6.hint [F7]", agrees(raw(r"= " + N + r"\$; square", P(f, "screens[6].hints[2].text")), 0.9683 / (1 - 0.6028)), "0.9683/(1 - 0.6028) = %.4f, printed %s" % (0.9683 / (1 - 0.6028), raw(r"= " + N + r"\$; square", P(f, "screens[6].hints[2].text"))))
ck("l11.s6.accept [F7]", agrees(raw(r"= " + N + r"\$", P(f, "screens[6].widget.accept")), hw) and agrees(raw(r"Correct\. " + N + ":", P(f, "screens[6].feedback.correct")), hw) and agrees(raw(r"^" + N + " against", P(f, "screens[6].explain.text")), hw),
   "1.96 sqrt(0.9683/(1 - 0.7764^2)) = %.4f from the printed inputs; accept, feedback and explain print %s" % (hw, raw(r"= " + N + r"\$", P(f, "screens[6].widget.accept"))))
th_, s2m = 0.6186, 0.9611; hw7 = 1.96 * math.sqrt(s2m * (1 + th_ ** 2))
ck("l11.s7.key", near(P(f, "screens[7].widget.answer"), hw7, 0.003) and near(P(f, "screens[7].widget.wrong[0].value"), 1.96 * math.sqrt(s2m * (1 + 2 * th_ ** 2)), 6e-4))
ck("l11.s7.accept [F8]", agrees(raw(r"= " + N + r"\$", P(f, "screens[7].widget.accept")), hw7), "1.96 sqrt(0.9611(1 + 0.6186^2)) = %.4f from the printed inputs; the accept line prints %s" % (hw7, raw(r"= " + N + r"\$", P(f, "screens[7].widget.accept"))))
pp = P(f, "screens[8].canvas.params.params"); arhw = lambda h: 1.96 * math.sqrt(pp["s"] * (1 - pp["p"] ** (2 * h)) / (1 - pp["p"] ** 2)); t = P(f, "screens[8].explain.text")
ck("l11.s8.numbers", near(find(r"off at ±" + N, t), 1.96 * math.sqrt(pp["s"] / (1 - pp["p"] ** 2)), 0.06) and near(find(r"±" + N + " at 250", t), 1.96 * math.sqrt(pp["d"] * 250), 0.06) and near(find(r"and ±" + N + " at 500", t), 1.96 * math.sqrt(pp["d"] * 500), 0.06) and near(arhw(250), 19.9, 0.06))
ck("l11.s11.key", near(P(f, "screens[11].widget.answer"), 1.96 * math.sqrt(8.8105 * (1 - .8781 ** 20) / (1 - .8781 ** 2)), 0.006) and near(P(f, "screens[11].widget.wrong[2].value"), 1.96 * math.sqrt(8.8105 / (1 - .8781 ** 2)), 0.006))

f = "l12-half-life"
hl = lambda p_: math.log(.5) / math.log(p_)
ck("l12.keys", near(P(f, "screens[2].widget.answer"), hl(.8), 5e-4) and near(P(f, "screens[3].widget.points[0].target"), hl(.98), 0.006) and near(P(f, "quiz[0].widget.answer"), hl(.6), 5e-4) and near(P(f, "quiz[2].widget.answer"), math.log(.1) / math.log(.9), 0.006))
rows = P(f, "screens[5].canvas.params.rows"); b_, seb = num(rows[1][1]), num(rows[1][2])
px, py = make_pair(3, 1000); Xp = np.column_stack([np.ones(1000), px]); u = py - Xp @ np.linalg.lstsq(Xp, py, rcond=None)[0]
du = np.diff(u); bx = np.polyfit(u[:-1], du, 1)[0]
# fix pass: the key is the half-life from the printed b at the asked 2 places (13.30), and the tolerance still covers the unrounded fit
ck("l12.s5.key", near(P(f, "screens[5].widget.answer"), round(hl(1 + b_), 2), 1e-9) and abs(hl(1 + bx) - P(f, "screens[5].widget.answer")) <= P(f, "screens[5].widget.tol.abs") and near(b_, bx, 6e-5))
t = P(f, "screens[5].widget.accept"); phi_p = find(r"\\ln " + N + r" = ", t)
te = P(f, "screens[5].explain.text"); phi_e = find(r"\\ln " + N + r" = ", te)
ck("l12.s5.accept [F15]", agrees(raw(r"= " + N + r"\$", t.split("=", 1)[1]), hl(phi_p)) and agrees(raw(r"\\ln [\d.]+ = " + N + r"\$ days", te), hl(phi_e)),
   "ln 0.5 / ln %s = %.4f, which rounds to %.2f; the accept line prints %s and the explain line %s (the unrounded b gives %.3f)" % (phi_p, hl(phi_p), round(hl(phi_p), 2), raw(r"= " + N + r"\$", t.split("=", 1)[1]), raw(r"\\ln [\d.]+ = " + N + r"\$ days", te), hl(1 + bx)))
t = P(f, "screens[7].prose"); lo_p, hi_p = find(r"runs from " + N, t), find(r" to " + N + r"\.", t)
ck("l12.s7.key", near(P(f, "screens[7].widget.answer"), hl(hi_p), 0.06))
ck("l12.s7.interval [F16]", rnd_ok(lo_p, 1 + b_ - 1.96 * seb, 4) and agrees(raw(r"= " + N + r"\$", P(f, "screens[7].widget.accept")), hl(hi_p)) and agrees(raw(r"maps to (?:about )?" + N, P(f, "screens[7].explain.text")), hl(lo_p)) and agrees(raw(r"maps to (?:about )?[\d.]+ to " + N, P(f, "screens[7].explain.text")), hl(hi_p)),
   "from the printed b and se the lower phi is %.4f (printed %.4f); ln 0.5/ln %.4f = %.2f (printed 21.72); ln 0.5/ln %.4f = %.2f (printed 9.52)" % (1 + b_ - 1.96 * seb, lo_p, hi_p, hl(hi_p), lo_p, hl(lo_p)))
t = P(f, "screens[8].prose"); phw, hlw = find(r"\\hat\\phi = " + N, t), find(r"half-life of " + N + " days", t)
w26 = make_walk(26, 1000); bw = np.polyfit(w26[:-1], np.diff(w26), 1)[0]
ck("l12.s8.adf", near(find(r"p = " + N, P(f, "screens[8].widget.options[0].text")), adfuller(w26)[1], 0.006) and near(hlw, hl(1 + bw), 0.5))
ck("l12.s8.printed [F17]", near(hlw, hl(phw), 0.5), "ln 0.5 / ln %.4f = %.1f days from the printed phi; the screen prints %g (the unrounded b = %.6f gives %.1f)" % (phw, hl(phw), hlw, bw, hl(1 + bw)))
phs = ls_phi(ar_paths(0.95, 1000, 20000, rng))
ck("l12.s7.se", near(phs.std(), math.sqrt((1 - .9025) / 1000), 0.0015) and near(find(r"= " + N + r"\$\. With fewer", P(f, "screens[7].explain.text")), math.sqrt((1 - .9025) / 1000), 6e-5), "MC sd of phi-hat %.4f" % phs.std())

f = "review-3"
ck("r3.keys", near(P(f, "items[1].widget.answer"), (1 - math.sqrt(1 - .64)) / .8, 1e-9) and near(P(f, "items[2].widget.answer"), 2 * 5 + 2401, 1e-9) and near(P(f, "items[4].widget.answer"), 1.96 * math.sqrt(1.25), 6e-4) and near(P(f, "items[5].widget.answer"), 2 + .6 ** 3 * 3, 1e-9)
   and near(P(f, "items[6].widget.answer"), hl(.7), 6e-4) and near(P(f, "items[7].widget.answer"), hl(1 - .02 + 1.96 * .006), 0.06) and near(find(r"\\approx " + N, P(f, "items[0].explain.text")), (1 - math.sqrt(1 - 4 * .38 ** 2)) / (2 * -.38), 0.006))
f = "homework-3"
r1 = 1.25 * 1 / 1.75
ck("h3.keys", near(P(f, "items[1].widget.answer"), .5 * r1, 5e-5) and near(P(f, "items[2].widget.answer"), 2 * math.log(1000) - 12, 0.006) and near(P(f, "items[3].widget.answer"), 3 / 5, 1e-9))
t = P(f, "items[8].model"); ph_, th_, s2_ = 0.8, -0.4, 4.0; ve = lambda h: s2_ * (1 + (ph_ + th_) ** 2 * (1 - ph_ ** (2 * (h - 1))) / (1 - ph_ ** 2))
# check the closed form against a direct sum of psi weights
psi = [1.0] + [(ph_ + th_) * ph_ ** (j - 1) for j in range(1, 60)]
ck("h3.arma-fan", near(ve(5), s2_ * sum(p_ * p_ for p_ in psi[:5]), 1e-9) and near(find(r"= " + N + r"\$ bp\.\n- The limit", t), 1.96 * math.sqrt(ve(5)), 0.006) and near(find(r"= " + N + r"\$ bp\.\n+The negative", t), 1.96 * math.sqrt(s2_ * (1 + 2 * ph_ * th_ + th_ ** 2) / (1 - ph_ ** 2)), 0.006))
t = P(f, "items[7].model")
ck("h3.spread", near(find(r"= " + N + r"\$ days\. In 10", t), hl(.97), 0.06) and near(find(r"= " + N + r"\$, so a 95%", t), math.sqrt((1 - .97 ** 2) / 250), 6e-5) and near(find(r"\\approx " + N + r"\$ here", t), (1 + 3 * .97) / 250, 6e-4) and near(hl(.985), 46, 0.5))
f = "problems-3"
it = P(f, "items[0]")
ck("p3.fund", near(it["parts"][0]["widget"]["answer"], math.sqrt(.52) * .04, 1e-6) and near(it["parts"][1]["widget"]["answer"], .24 / .52, 1e-5) and near(it["parts"][2]["widget"]["answer"], 1.96 * .6 * .04, 1e-6) and near(it["parts"][3]["widget"]["answer"], math.sqrt(12 * .52 + 22 * .24) * .04, 1e-6))
it = P(f, "items[1]"); f1 = .25 + .82 * .30 - .2 * .12
ck("p3.inflation", near(it["parts"][1]["widget"]["answer"], f1, 1e-9) and near(it["parts"][2]["widget"]["answer"], .25 + .82 * (f1 - .25), 1e-9) and it["parts"][3]["widget"]["answer"] == min(h for h in range(1, 40) if (f1 - .25) * .82 ** (h - 1) < .05))
it = P(f, "items[2]"); k20 = .5 ** (20 / 12); sd20 = 6 * math.sqrt(1 - k20 ** 2)
ck("p3.swap", near(it["parts"][0]["widget"]["answer"], 9 * k20, 1e-5) and near(it["parts"][1]["widget"]["answer"], sd20, 1e-3) and near(it["parts"][2]["widget"]["answer"], norm.sf((9 - 9 * k20) / sd20), 1e-4) and near(it["parts"][3]["widget"]["answer"], norm.sf(1.5), 1e-6))
it = P(f, "items[3]")
ck("p3.dual", near(it["parts"][0]["widget"]["answer"], 21 - math.log(750), 1e-3) and near(it["parts"][2]["widget"]["answer"], 1.13 * .88 ** 6, 1e-5) and near(it["parts"][3]["widget"]["answer"], 1 + math.log(.5 / 1.13) / math.log(.88), 1e-3))

# ---------------------------------------------------------------- fix pass: shown arithmetic found by the fixer (counted with round 1)
# Each line's printed operation is redone from its own printed operands, at the precision of its printed result.
t = P("review-1", "items[0].explain.text"); a_, b_, c_ = (raw(r"= " + N + r" - [\d.]+ = ", t), raw(r"= [\d.]+ - " + N + r" = ", t), raw(r"= [\d.]+ - [\d.]+ = " + N, t))
ck("r1.i0.shown [fixer 1]", None not in (a_, b_, c_) and agrees(c_, num(a_) - num(b_)) and agrees(a_, math.log(1.2)) and agrees(b_, -math.log(0.9)) and near(P("review-1", "items[0].widget.answer"), round(math.log(1.08), 4), 1e-9),
   "review-1 explain: %s - %s printed as %s" % (a_, b_, c_))
t = P("l5-own-past", "screens[5].hints[2].text"); a_, c_ = raw(r"1\.96 \\times " + N + r" = ", t), raw(r"1\.96 \\times [\d.]+ = " + N, t)
ck("l5.s5.shown [fixer 2]", None not in (a_, c_) and agrees(c_, 1.96 * num(a_)) and agrees(a_, 1 / math.sqrt(500)) and agrees(c_, P("l5-own-past", "screens[5].widget.answer")),
   "l5 hint: 1.96 x %s printed as %s" % (a_, c_))
t = P("l8-partial", "screens[2].hints[2].text"); a_, c_ = raw(r"\$" + N + r"\^2 = ", t), raw(r"\^2 = " + N, t)
r1A = acf_many(make_ar1(0.6, 500, 5)[None, :], 1)[0, 0]   # series A, lag 1, as statsmodels computes it
ck("l8.s2.shown [fixer 3]", None not in (a_, c_) and agrees(c_, num(a_) ** 2) and agrees(c_, num(P("l8-partial", "screens[2].canvas.params.rows")[2][1])) and agrees(a_, r1A),
   "l8 hint: %s^2 printed as %s" % (a_, c_))
t = P("l12-half-life", "screens[2].explain.text"); a_, b_, c_ = raw(r"\$" + N + r" / ", t), raw(r" / " + N + r" = ", t), raw(r" / [-−\d.]+ = " + N, t)
th = P("l12-half-life", "screens[2].hints[2].text")
ck("l12.s2.shown [fixer 4]", None not in (a_, b_, c_) and agrees(c_, num(a_) / num(b_)) and agrees(a_, math.log(0.5)) and agrees(b_, math.log(0.8)) and a_ in th and b_ in th and agrees(c_, P("l12-half-life", "screens[2].widget.answer")),
   "l12 explain: %s / %s printed as %s" % (a_, b_, c_))

# ---------------------------------------------------------------- facts the level leaves unsaid
om, al, be = 2e-6, 0.08, 0.90; zg = rng.standard_normal((20000, 1200)); s2g = np.full(20000, om / (1 - al - be)); vg = {}
for t_ in range(1200):
    rg = np.sqrt(s2g) * zg[:, t_]
    if t_ in (399, 1199):
        vg[t_] = rg.var()
    s2g = om + al * rg * rg + be * s2g
garch_stationary = near(vg[399] / vg[1199], 1, 0.08) and near(vg[1199], om / (1 - al - be), 1e-5)
said = [p_ for p_, s in all_strings(LEVEL[:6] + ["review-1", "review-2", "homework-1", "homework-2"]) for snt in re.split(r"(?<=[.?])\s+", s)
        if re.search(r"GARCH", snt) and re.search(r"(still|remains?|is) (weakly )?stationary|long-run variance (is|stays) (fixed|constant)|unconditional variance", snt)]
ck("garch-weakly-stationary [F4]", not garch_stationary or bool(said), "the course's own GARCH(1,1) has the same variance on day 400 and day 1,200 (ratio %.3f); levels 1 and 2 present changing volatility only as a failure of stationarity" % (vg[399] / vg[1199]))

# ================================================================ ARIMA-heavy Monte Carlo (--full)
if FULL:
    from statsmodels.tsa.arima.model import ARIMA
    f = "l10-combining"; win = n_ok = 0
    for s in range(100, 220):
        xa = make_arma([0.7], [0.4], 500, s)
        try:
            ra1 = ARIMA(xa[:400], order=(1, 0, 1)).fit(); ra2 = ARIMA(xa[:400], order=(2, 0, 2)).fit()
            m1 = np.mean((xa[400:] - ra1.apply(xa).fittedvalues[400:]) ** 2); m2 = np.mean((xa[400:] - ra2.apply(xa).fittedvalues[400:]) ** 2)
        except Exception:
            continue
        n_ok += 1; win += m1 < m2
    ck("l10.s8.fresh-seeds", P(f, "screens[8].widget.options[1].correct") and win / n_ok > 0.5, "ARMA(1,1) has the lower out-of-sample MSE on %d of %d fresh seeds" % (win, n_ok))

    def cover(phi, n, h, seeds):
        hits = k = 0
        for s in seeds:
            xc = make_ar1(phi, n + h, s)
            try:
                lo_, up_ = ARIMA(xc[:n], order=(1, 0, 0)).fit().get_forecast(h).conf_int(alpha=0.05)[h - 1]
            except Exception:
                continue
            k += 1; hits += lo_ <= xc[n + h - 1] <= up_
        return hits / k
    c500 = cover(0.8, 500, 10, range(9000, 9500))
    ck("l11.s9.coverage", "a little below 95%" in P("l11-forecast-intervals", "screens[9].explain.text") and 0.92 <= c500 <= 0.955, "coverage with n = 500, h = 10: %.3f" % c500)
    c60s = cover(0.95, 60, 10, range(201, 241)); c60 = cover(0.95, 60, 10, range(5000, 5400)); t = P("homework-3", "items[4].explain.text")
    seeded, fresh = find(r"(?:falls to|it is) " + N, t), raw(r"about " + N + " over", t)
    ck("h3.coverage.seeded", near(seeded, c60s, 0.006))
    ck("h3.coverage.fresh [F18]", near(float(fresh), c60, 0.05) if fresh else near(seeded, c60, 0.07), "the explain line prints %.2f from 40 seeded runs and says each share is good to about ±0.07; 400 fresh seeds give %.3f (800 gave 0.844 in the audit run)" % (c60s, c60))

# ================================================================ mutants: wrong programs through the hidden tests
MUT = [  # (file, widget path, mistake, find, replace, expectation, needs ARIMA)
 ("l1-returns-not-prices", "screens[2]", "population sd", "b.std(ddof=1)", "b.std()", "fail", 0),
 ("l1-returns-not-prices", "screens[3]", "simple returns", "np.log(p[1:] / p[:-1])", "p[1:] / p[:-1] - 1", "fail", 0),
 ("l1-returns-not-prices", "screens[3]", "flipped ratio", "np.log(p[1:] / p[:-1])", "np.log(p[:-1] / p[1:])", "fail", 0),
 ("l1-returns-not-prices", "screens[5]", "regress yesterday on today", "prev, today = x[:-1], x[1:]", "prev, today = x[1:], x[:-1]", "fail", 0),
 ("l1-returns-not-prices", "screens[10]", "look-ahead: today's return", "r[n_train - 2:-1]", "r[n_train - 1:]", "fail", 0),
 ("l1-returns-not-prices", "screens[10]", "desk B ignores the lagged return", "np.exp(c + d * r[n_train - 2:-1])", "np.exp(c)", "fail", 0),
 ("l2-what-stays-the-same", "screens[2]", "NaNs at the end (window looks ahead)", "np.concatenate([pad, win.mean(axis=1)])", "np.concatenate([win.mean(axis=1), pad])", "fail", 0),
 ("l2-what-stays-the-same", "screens[2]", "population sd", "win.std(axis=1, ddof=1)", "win.std(axis=1)", "fail", 0),
 ("l2-what-stays-the-same", "screens[4]", "means only", " and sds.max() - sds.min() <= tol * scale", "", "fail", 0),
 ("l2-what-stays-the-same", "screens[4]", "sds only", "means.max() - means.min() <= tol * scale and ", "", "fail", 0),
 ("l2-what-stays-the-same", "screens[8]", "1 - phi", "sigma ** 2 / (1 - phi ** 2)", "sigma ** 2 / (1 - phi)", "fail", 0),
 ("l2-what-stays-the-same", "screens[8]", "sigma not squared", "sigma ** 2 / (1 - phi ** 2)", "sigma / (1 - phi ** 2)", "fail", 0),
 ("l3-unit-root", "screens[2]", "regressor is today", "x[:-1]])     # constant", "x[1:]])     # constant", "fail", 0),
 ("l3-unit-root", "screens[2]", "returns gamma, not t", "return beta[1] / se", "return beta[1]", "fail", 0),
 ("l3-unit-root", "screens[4]", "noise, not walks", "np.cumsum(rng.standard_normal((sims, n)), axis=1)", "rng.standard_normal((sims, n))", "fail", 0),
 ("l3-unit-root", "screens[6]", "normal critical value", "bool(p < alpha)", "bool(stat < -1.645)", "fail", 0),
 ("l3-unit-root", "screens[6]", "reject when p is large", "bool(p < alpha)", "bool(p > alpha)", "fail", 0),
 ("l3-unit-root", "screens[7]", "normal critical value", "t_stats < -2.86", "t_stats < -1.645", "fail", 0),
 ("l4-differencing", "screens[1]", "yesterday minus today", "y[1:] - y[:-1]", "y[:-1] - y[1:]", "fail", 0),
 ("l4-differencing", "screens[3]", "p above alpha", "[1] < alpha", "[1] > alpha", "fail", 0),
 ("l4-differencing", "screens[5]", "keeps the intercept", "x - (a + b * t)", "x - b * t", "fail", 0),
 ("l4-differencing", "screens[8]", "lag 1, not the period", "x[period:] - x[:-period]", "x[1:] - x[:-1]", "fail", 0),
 ("l5-own-past", "screens[3]", "Pearson correlation of the pairs", "np.sum(d[k:] * d[:-k]) / denom", "np.corrcoef(x[k:], x[:-k])[0, 1]", "fail", 0),
 ("l5-own-past", "screens[3]", "adjusted denominator n - k", "np.sum(d[k:] * d[:-k]) / denom", "np.sum(d[k:] * d[:-k]) / denom * len(x) / (len(x) - k)", "fail", 0),
 ("l5-own-past", "screens[6]", "no absolute value: negative bars never count [F19]", "abs(r[k]) > b", "r[k] > b", "fail", 0),
 ("l5-own-past", "screens[6]", "band z / n", "z / np.sqrt(n)", "z / n", "fail", 0),
 ("l6-pure-noise", "screens[5]", "Box-Pierce", "n * (n + 2) * np.sum(r[1:] ** 2 / (n - k))", "n * np.sum(r[1:] ** 2)", "fail", 0),
 ("l6-pure-noise", "screens[5]", "m - 1 degrees of freedom", "chi2.sf(Q, m)", "chi2.sf(Q, m - 1)", "fail", 0),
 ("l6-pure-noise", "screens[7]", "one sample reused", "e = rng.standard_normal(n)", "e = np.random.default_rng(seed).standard_normal(n)", "fail", 0),
 ("l6-pure-noise", "screens[9]", "True when it rejects", "bool(p >= alpha)", "bool(p < alpha)", "fail", 0),
 ("l7-today-depends-on-yesterday", "screens[3]", "divide by the pairs, not pairs - 2", "/ (len(y) - 2)", "/ len(y)", "fail", 0),
 ("l7-today-depends-on-yesterday", "screens[5]", "phi and mu swapped", "mu, phi, sigma2 = res.params", "phi, mu, sigma2 = res.params", "fail", 1),
 ("l8-partial", "screens[5]", "first coefficient", "out.append(b[-1])", "out.append(b[1])", "fail", 0),
 ("l8-partial", "screens[8]", "smallest lag outside", "max(outside) if outside else 0", "min(outside) if outside else 0", "fail", 0),
 ("l8-partial", "screens[9]", "ignores tol", "aics[p] <= best + tol", "aics[p] <= best", "fail", 1),
 ("l9-shocks-that-linger", "screens[3]", "shocks reversed in time", "mu + e[1:] + theta * e[:-1]", "mu + e[:-1] + theta * e[1:]", "fail", 0),
 ("l9-shocks-that-linger", "screens[5]", "rho1 = theta", "theta / (1 + theta ** 2)       #", "theta       #", "fail", 0),
 ("l9-shocks-that-linger", "screens[7]", "non-invertible root", "(1 - math.sqrt(", "(1 + math.sqrt(", "fail", 0),
 ("l10-combining", "screens[5]", "stores BIC", "round(res.aic, 2)", "round(res.bic, 2)", "fail", 1),
 ("l10-combining", "screens[7]", "always AIC", "res.aic if criterion == \"aic\" else res.bic", "res.aic", "fail", 1),
 ("l10-combining", "screens[9]", "look-ahead: refit on all days", "res.apply(x).fittedvalues[n_train:]", "ARIMA(x, order=order).fit().fittedvalues[n_train:]", "fail", 1),
 ("l10-combining", "screens[9]", "multi-step forecast, not one-step", "res.apply(x).fittedvalues[n_train:]", "res.forecast(len(x) - n_train)", "fail", 1),
 ("l11-forecast-intervals", "screens[3]", "shrinks towards 0", "mu + phi ** k * (x_last - mu)", "phi ** k * x_last", "fail", 0),
 ("l11-forecast-intervals", "screens[5]", "phi^h, not phi^2h", "(1 - phi ** (2 * h)) / (1 - phi ** 2)", "(1 - phi ** h) / (1 - phi)", "fail", 0),
 ("l11-forecast-intervals", "screens[5]", "walk formula always", "    var = sigma2 * (1 - phi ** (2 * h)) / (1 - phi ** 2)", "    var = sigma2 * h", "fail", 0),
 ("l11-forecast-intervals", "screens[10]", "first row", "f.conf_int(alpha=0.05)[h - 1]", "f.conf_int(alpha=0.05)[0]", "fail", 1),
 ("l12-half-life", "screens[4]", "linear decay", "math.log(frac) / math.log(abs(phi))", "(1 - frac) / (1 - abs(phi))", "fail", 0),
 ("l12-half-life", "screens[6]", "approximation ln 2 / |b|", "math.log(0.5) / math.log(1 + b)", "math.log(2) / -b", "fail", 0),
 ("l12-half-life", "screens[10]", "ends swapped", "(round(hl(b - z * se), 2), round(hl(b + z * se), 2))", "(round(hl(b + z * se), 2), round(hl(b - z * se), 2))", "fail", 0),
 ("l12-half-life", "screens[10]", "symmetric interval in days", "return (round(hl(b - z * se), 2), round(hl(b + z * se), 2))", "w = hl(b) - hl(b - z * se)\n    return (round(hl(b) - w, 2), round(hl(b) + w, 2))", "fail", 0),
 ("homework-1", "items[5]", "no constant in the regression", "b = ((xl - xm) * (dx - ym)).sum(axis=1) / sxx              # slope on x_{t-1}", "xm = xm * 0; ym = ym * 0; sxx = (xl ** 2).sum(axis=1)\n    b = (xl * dx).sum(axis=1) / sxx", "fail", 0),
 ("homework-1", "items[6]", "no trend test: a straight trend is differenced", "        elif p_adf(y, \"ct\") < alpha:\n            out.append((0, \"deterministic\"))      # stationary around a line: detrend\n", "", "fail", 0),
 ("homework-2", "items[1]", "allows phi = 1", "abs(phi) >= 1", "abs(phi) > 1", "fail", 0),
 ("homework-2", "items[2]", "Box-Pierce", "Q += r * r / (n - k)\n    Q *= n * (n + 2)", "Q += r * r\n    Q *= n", "fail", 0),
 ("homework-2", "items[3]", "no model_df: residual Q read against chi2_10", ", model_df=order)", ")", "pass", 1),
 ("homework-3", "items[4]", "look-ahead: fit on all days", "ARIMA(x[:n], order=(1, 0, 0)).fit()", "ARIMA(x, order=(1, 0, 0)).fit()", "fail", 1),
 ("homework-3", "items[5]", "no ADF refusal", "    if adfuller(x)[1] > alpha:\n        raise ValueError(\"cannot reject a unit root: no half-life\")\n", "", "fail", 0),
 ("homework-3", "items[6]", "look-ahead: refit on all days", "full = best_res.apply(x) ", "full = ARIMA(x, order=(best[0], 0, best[1])).fit() ", "fail", 1),
 ("homework-3", "items[6]", "ADF on the whole series, test days included (the solution before the F20 fix; round 2 fix pass added hidden test 9, which it fails)", "adfuller(x[:n_train])[1] > 0.05", "adfuller(x)[1] > 0.05", "fail", 1),
]


def widget(f, path):
    return P(f, path + ".widget")


def close(a, b):
    if isinstance(a, (list, tuple, np.ndarray)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(close(x_, y_) for x_, y_ in zip(a, b))
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None or isinstance(a, str):
        return a == b
    try:
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-12)
    except Exception:
        return a == b


def first_fail(w, src):
    """1-based index of the first failing hidden test, 0 when all pass, -1 when the code does not load"""
    g = {"__name__": "learner"}
    try:
        exec(w.get("prelude", ""), g); exec(src, g)
    except Exception:
        return -1
    for i, t_ in enumerate(w["tests"], 1):
        try:
            if t_.get("setup"):
                exec(t_["setup"], g)
            if t_.get("compare") == "raises":
                try:
                    eval(t_["call"], g); return i
                except Exception as ex:
                    if type(ex).__name__ != t_["expect"] and t_["expect"] not in [c.__name__ for c in type(ex).__mro__]:
                        return i
                    continue
            got = eval(t_["call"], g); exp = eval(t_["expect"], dict(g))
            ok = close(got, exp) if t_.get("compare") == "isclose" else (got == exp)
            if not (ok if isinstance(ok, bool) else bool(np.all(ok))):
                return i
        except Exception:
            return i
    return 0


def build(mut):
    f_, path, name, fnd, rep, exp, heavy = mut
    w = widget(f_, path)
    if w["solution"].count(fnd) != 1:
        print("NOTE mutant not built (the solution text changed): %s %s: %s" % (f_, path, name))
        return w, None
    return w, w["solution"].replace(fnd, rep)


if PYO:
    drv = """import fs from 'node:fs'; import path from 'node:path';
const [app, pkgs, mfile] = process.argv.slice(2);
const { makeRunner } = await import(path.join(app, 'tools/code-runner.mjs'));
const runner = makeRunner({ pkgs, root: app, jobs: 4 });
const res = await Promise.all(JSON.parse(fs.readFileSync(mfile, 'utf8')).map(async (m) => { try { const r = await runner.grade(m.spec, m.source, 'tests'); return r.ok ? 0 : (r.error ? -1 : r.rows.findIndex((x) => !x.ok) + 1); } catch (e) { return -2; } }));
console.log(JSON.stringify(res)); await runner.close();"""
    jobs = []
    for mut in MUT:
        w, src = build(mut); jobs.append({"spec": w, "source": src if src is not None else "raise SystemExit"})
    sols = [{"spec": widget(f_, p_), "source": widget(f_, p_)["solution"]} for f_, p_ in sorted({(m[0], m[1]) for m in MUT})]
    with tempfile.TemporaryDirectory() as td:
        open(os.path.join(td, "d.mjs"), "w").write(drv); json.dump(jobs + sols, open(os.path.join(td, "m.json"), "w"))
        out = json.loads(subprocess.run(["node", os.path.join(td, "d.mjs"), os.path.join(ROOT, "app"), os.path.abspath(PYO), os.path.join(td, "m.json")], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1])
    results = [None if build(m)[1] is None else r_ for m, r_ in zip(MUT, out[:len(MUT)])]
    ck("mutants.solutions-pass (pyodide)", all(v == 0 for v in out[len(MUT):]), out[len(MUT):])
else:
    done = {}
    results = []
    for mut in MUT:
        if mut[6] and not FULL:
            results.append(None); continue
        w, src = build(mut); key = (mut[0], mut[1])
        if src is None:
            results.append(None); continue
        if key not in done:
            done[key] = first_fail(w, w["solution"])
            ck("mutants.solution-passes %s %s" % key, done[key] == 0, "the model solution fails hidden test %s in the native harness" % done[key])
        results.append(first_fail(w, src))
for mut, res in zip(MUT, results):
    if res is None:
        continue
    cid = "mutant %s %s: %s" % (mut[0], mut[1], mut[2])
    if mut[5] == "fail":
        ck(cid, res != 0, "this wrong program passes every hidden test")
    else:
        ck(cid, res == 0, "expected to pass, first fails test %s" % res)
skipped = sum(1 for m, r in zip(MUT, results) if r is None and m[6])

print("%d checks, %d failed%s" % (count, len(fails), "; %d ARIMA mutants and 3 ARIMA Monte Carlo checks skipped (run with --full or --pyodide <pkgs>)" % skipped if skipped else ""))
sys.exit(1 if fails else 0)
