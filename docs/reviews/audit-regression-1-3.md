# Concept audit: regression, levels 1 to 3 (audit session 14, round 1)

- **Commit read:** `253398a`, branch `audit14-regression-1-3`. Blind: no earlier review, audit, ledger, concepts script or author report for this course was opened before the ledger and the findings below were committed.
- **Scope:** topic 1.6 (Stage 1, full ledger). All 22 files: lessons `l1` to `l12`, `review-1` to `-3`, `homework-1` to `-3`, `problems-1` to `-3`, `fluency-l2-slope-formula`.
- **Outputs:** ledger `docs/reports/audit-regression-1-3-ledger.md` (3,120 rows); recomputation and Monte Carlo script `docs/reports/regression-L1-3-concepts.py`; code-widget programs `docs/reports/audit-regression-1-3-mutants.mjs`.
- **Sources:** Wooldridge, *Introductory Econometrics* (ch. 2 simple regression, 3.3 omitted variables and unbiasedness, 3.4 variances and VIF, 4 inference, 6.3 adjusted R squared, 8 heteroscedasticity, 12 serial correlation); Casella and Berger 11.3 (the t distribution of a slope) and 9.2.1 (test and interval duality); White (1980); Newey and West (1987); Durbin and Watson (1950); Hansen and Hodrick (1980) on overlapping returns; Belsley, Kuh and Welsch (1980) on leverage and condition numbers; Grinold and Kahn ch. 6; Hull ch. 3.4; statsmodels 0.15 as the reference for every printed summary.

## Verdict

The three levels teach correct statistics. Every graded key (149 numeric keys, the tables, the choices), every one of the 418 numeric slip values but two, every printed summary figure and every simulation figure was reproduced. All statements about bias, coverage, size and standard errors hold in simulation under the hypotheses the lessons state, with two exceptions where a hypothesis is dropped (findings 5 and 6). No definition, theorem, method or graded key is wrong.

The three `wrong` findings are all feedback lines: two slip lines that name a mistake which does not give the slip's value, and six `test-N` lines of one homework that can never show for the mistake they name. The one `serious` finding is the list of least squares assumptions in lesson 11, which drops the condition that makes the estimate unbiased.

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 3 | 3 |
| imprecise | 1 | 10 | 11 |
| misleading | 0 | 2 | 2 |
| **total** | **1** | **15** | **16** |

Ledger: 3,120 rows; correct 3,084, wrong 8, imprecise 24, misleading 4, unverified 0.

## Findings

Pattern: `N. file | JSON path | severity, tag | problem | evidence and basis | exact fix`.

**1. `l8-alpha-and-beta.json` | `screens[9].widget.wrong[2]` and `screens[9].feedback.byKey.annual-se` | wrong, minor**
Problem: the slip value 4.5 is not the value of the mistake its line names. The line says "You annualised the error with $\sqrt{12}$ but not with 12." That mistake is $12 \times 0.25$ over $\sqrt{12} \times 0.333$, which is 2.60. The value 4.5 is $0.25/(2/36)$: dividing $s$ by $n$.
Evidence: concepts check `FINDING 1` (content 4.5, named mistake 2.598).
Fix: make 4.5 its own slip and give the named mistake its own value. Replace the third `wrong` entry by these two, and the `byKey` line by these two lines:
`{"id": "by-n", "value": 4.5, "tol": {"abs": 0.05}}`, `{"id": "annual-se", "value": 2.598, "tol": {"abs": 0.01}}`
`"by-n": "You divided $s$ by $n = 36$: $0.25/0.0556 = 4.5$. The error of a mean divides by $\\sqrt n = 6$."`
`"annual-se": "You annualised the alpha with 12 and its error with $\\sqrt{12}$: $3/1.155 = 2.6$. Keep both monthly."`
Basis: $\mathrm{SE}(\hat\alpha) \approx s/\sqrt n = 0.333$; an annual alpha of $12\hat\alpha$ has error $12\,\mathrm{SE}$, so $t$ is 0.75 at any horizon.

**2. `homework-2.json` | `items[6].feedback.byKey.lin` | wrong, minor**
Problem: the line reads "You divided 5 by 0.02, not 0.1 squared. Solve $\sqrt n = 50$." No step of the problem gives 0.02, and "5 over 0.1 squared" is 500, not the key 2,500. The slip value 250 is $25/0.1$: the 5 squared and the 0.1 not.
Evidence: concepts check `FINDING 2`.
Fix: `"lin": "You squared the 5 but not the 0.1: $25/0.1 = 250$. Square the whole ratio: $(5/0.1)^2 = 2{,}500$."`
Basis: $5/\sqrt n = 0.1$ gives $n = (5/0.1)^2$.

**3. `l5-how-sure.json` | `quiz[3].widget.accept` | imprecise, minor**
Problem: the accept line says "within 0.003"; the widget's tolerance is 0.005.
Evidence: concepts check `FINDING 3` (a scan of every accept line in the 22 files; this is the only mismatch).
Fix: `"accept": "0.254, within 0.005: $6 / \\sqrt{560} = 6 / 23.66$."`

**4. `l8-alpha-and-beta.json` | `screens[10].feedback.correct` | imprecise, minor**
Problem: "With `rf = 0` it reproduces lesson 12". In this course lesson 12 is *Matching statsmodels by hand*, which has no such data. The figures are from least squares lesson 12, as the screen's prose says.
Evidence: concepts check `FINDING 4`; the data and 1.275483 are in `least-squares/l12-beta-by-hand.json`.
Fix: `"correct": "With `rf = 0` it reproduces least squares lesson 12: 0.128826 and 1.275483."`

**5. `l11-assumptions-fail.json` | `screens[7].prose` (and `screens[7].widget.options[2].why`, which rests on it) | imprecise, serious**
Problem: assumption 1 is given as "a linear model with errors averaging zero", and the screen says "1 and 2 make $\hat{\boldsymbol\beta}$ unbiased". Errors that average zero overall are not enough. They must average zero at every value of the predictors. The regression of lesson 9 with volatility left out has errors averaging zero and no collinearity, and its slope is biased. A learner who carries this list away cannot explain omitted-variable bias with it, and it is the list an interviewer asks for.
Evidence: concepts check `FINDING 5`: true slope 0.8, mean of 20,000 short-regression slopes 1.18, with an error term whose mean is zero. The screen's own derivation (`screens[8].explain`) states the condition correctly: "if the errors average zero given $\mathbf{X}$".
Fix (paste-ready prose):
`"Least squares assumes:\n1. a linear model whose errors average zero at every value of the predictors\n2. no perfect collinearity\n3. independent errors\n4. constant variance\n5. normal errors\n\n1 and 2 make $\\hat{\\boldsymbol\\beta}$ unbiased. A left-out predictor that moves with the others breaks 1, as lesson 9 showed. 3 and 4 make $\\sigma^2(\\mathbf{X}^T\\mathbf{X})^{-1}$ right; robust errors replace them. 5 matters only for exact $t$ and $F$ tests in small samples."`
Basis: Wooldridge 3.3, assumption MLR.4 (zero conditional mean) and theorem 3.1.

**6. `l4-reading-residuals.json` | `screens[3].explain.text`; `l11-assumptions-fail.json` | `screens[3].explain.text` and `quiz[1].explain.text` | imprecise, minor**
Problem: all three say, without condition, that autocorrelated residuals make the usual standard errors too small. That holds for the slope only when the predictor is persistent too. With a predictor that does not echo from day to day (a market return, for example) the usual slope error is right. `problems-3` item 4 part 5 states the condition correctly ("With residuals and predictors that both echo").
Evidence: concepts check `FINDING 6`: errors with $\rho = 0.7$, $n = 200$; usual SE over true sd of the slope is 0.99 with an independent predictor and 0.6 with a predictor of $\rho = 0.7$.
Fix:
- l4 `screens[3].explain.text`: `"The residuals stay positive for 5 days, negative for 6, positive for 5, then negative again. Independent residuals would switch sign about every other day. This is **autocorrelation**: when the predictor drifts from day to day too, the usual standard errors come out too small, and level 3 treats it."`
- l11 `screens[3].explain.text`: `"$d = 0.353$, so $\\hat\\rho \\approx 1 - d/2 = 0.82$. The residuals drift slowly: positive for four days, then negative for four. With $d$ this low and a predictor that also drifts, the usual standard errors are too small."`
- l11 `quiz[1].explain.text`: `"$d = 2.2/2.0 = 1.1$. Using $d \\approx 2(1 - \\hat\\rho)$ gives $\\hat\\rho \\approx 0.45$. If the predictor is persistent too, that is enough to make the usual standard errors too small."`
Basis: Wooldridge 12.1: under AR(1) errors $\operatorname{Var}(\hat\beta) = (\sigma^2/S_{xx})\,[1 + 2\sum_j \rho^j r_x(j)]$ approximately, where $r_x(j)$ is the predictor's autocorrelation; the bracket is 1 when $r_x(j) = 0$.

**7. `l6-is-slope-zero.json` | `quiz[0].explain.text`, `quiz[0].feedback.correct`, `screens[9].explain.text` | misleading, minor**
Problem: (a) "$t = 4.1$ says the slope is very unlikely to be zero" reads a test statistic as the chance the null is true, the misreading the same lesson corrects in `screens[6]` and in this quiz item's fourth option. (b) "One strategy in seven with no skill would look this good" uses the two-sided $p = 0.143$; a no-skill strategy looks this good one time in fourteen and this bad one time in fourteen.
Evidence: $P(T_{34} > 1.5) = 0.071$, $2P = 0.143$.
Fix:
- `quiz[0].explain.text`: `"$t = 4.1$ says a slope this far from zero would be very rare if the true slope were zero. It says nothing about why. A third factor, such as firm size, can drive both coverage and returns."`
- `quiz[0].feedback.correct`: `"Significant means hard to explain by luck alone, not causal."`
- `screens[9].explain.text`: `"The alpha is 1.5 errors from zero, and $p = 0.143$. One no-skill strategy in seven would land this far from zero, above or below, over 36 months. The same function tests a beta against 1 with `null=1.0`."`
Basis: definition of a $p$-value, Casella and Berger 8.3.4.

**8. `l9-several-predictors.json` | `summary.ideas[2]`; `review-3.json` | `items[4].widget.options[1].why` | imprecise, minor**
Problem: "Extra predictors always raise $R^2$". They never lower it; a predictor orthogonal to the residuals leaves it unchanged. Lesson 7 and `screens[6]` of lesson 9 say "never lowers" and "can never raise SSE".
Evidence: concepts check `FINDING 8` builds such a predictor for the lesson's six days.
Fix:
- l9 `summary.ideas[2]`: `"Extra predictors never lower $R^2$; adjusted $R^2$ charges for them, and with $n = k + 1$ the fit is exact and tells us nothing."`
- review-3 `items[4].widget.options[1].why`: `"You compared plain $R^2$. Extra predictors never lower it; adjusted $R^2$ falls from 0.356 to 0.311."`

**9. `l10-collinearity.json` | `screens[4].prose` | imprecise, minor**
Problem: the lesson defines the condition number as the largest eigenvalue of the correlation matrix over the smallest. Lesson 7 told the learner that the `Cond. No.` line of a statsmodels summary "warns of collinearity". statsmodels prints the square root of the eigenvalue ratio of $\mathbf{X}^T\mathbf{X}$ for the raw $\mathbf{X}$ with its constant. The two conventions are never reconciled, so the lesson's scale (39 at $r = 0.95$) does not carry to the printed number.
Evidence: concepts check `FINDING 9`: for the lesson 7 data the eigenvalue ratio of $\mathbf{X}^T\mathbf{X}$ is 1.68 and statsmodels prints 1.30.
Fix: append to `screens[4].prose`: `" statsmodels' `Cond. No.` is the square root of this ratio for the raw $\\mathbf{X}$, constant included, so its scale differs."`
Basis: `statsmodels.regression.linear_model.RegressionResults.condition_number`; Belsley, Kuh and Welsch (1980) ch. 3 use the singular-value ratio.

**10. `l11-assumptions-fail.json` | `screens[3].question` | imprecise, minor**
Problem: the eight values are called the residuals of a fit, yet they sum to 0.2. Lesson 4 proved that residuals of a fit with an intercept sum to 0.
Evidence: concepts check `FINDING 10`.
Fix (no figure changes): `"question": "Compute $d$ for this run of eight residuals, taken from a longer record. The squares of the changes add to 0.55."`

**11. `l11-assumptions-fail.json` | `quiz[3].explain.text`; `review-3.json` | `items[6].explain.text` | imprecise, minor**
Problem: both items say the residuals are independent from day to day, then explain the case as "Volatility clustering". Volatility clustering is dependence of the variance over time, the opposite of the stated independence. What the items describe is variance that depends on the size of the market's move.
Fix:
- l11 `quiz[3].explain.text`: `"The error variance moves with the size of the market's move: heteroscedasticity. With independent days, HC1 errors are the right fix. HAC errors would also be valid, just noisier."`
- review-3 `items[6].explain.text`: `"The error variance moves with the size of the market's move: heteroscedasticity. With no autocorrelation, White's HC1 is the right correction."`
Basis: Engle (1982) for clustering as conditional variance that depends on past shocks; White (1980) for the fix.

**12. `l9-several-predictors.json` | `screens[6].explain.text` | misleading, minor**
Problem: "Compare models by $\bar R^2$, never by $R^2$" teaches adjusted R squared as the way to choose a model. Lesson 7 shows it admits any predictor with $|t| > 1$, and its quiz says only a hold-out test settles a comparison.
Fix: `"$1 - R^2 = 0.0204$, and $\\tfrac{5}{2}$ inflates it to 0.051, so $\\bar R^2 = 0.949$. Plain $R^2$ rose with the noise; adjusted $R^2$ fell. Across different $k$ compare $\\bar R^2$, not $R^2$, though it still admits any predictor with $|t| > 1$."`
Basis: Wooldridge 6.3; checked on 2,000 random data sets in the concepts script (`l7 s3`).

**13. `l3-how-much-explained.json` | `screens[8].prose` | imprecise, minor**
Problem: "Typical $R^2$ values: ... a forecast of tomorrow's return, about 0.01." An $R^2$ of 0.01 is a correlation of 0.1, which the explanation of the same screen calls a strong signal. It is the top of the range, not the typical value.
Fix: replace "a forecast of tomorrow's return, about 0.01" by `"a strong forecast of tomorrow's return, about 0.01"`.
Basis: Grinold and Kahn ch. 6: an information coefficient of 0.05 is good and 0.10 is great.

**14. `byKey.error` lines of nine code widgets | imprecise, minor**
Problem: `byKey.error` shows only when the code fails to load. A run-time error inside a test keys as `test-N`. Nine `error` lines describe run-time causes, so they never show for the cause they name: `l4` s8 ("Replace both `...`"), `l9` s4 ("A shape error often means `*` where `@` was needed"), `l10` s10, `l11` s4 ("`cov_kwds` takes a dictionary"), `l12` s2 and s9, `homework-1` i5, `homework-2` i8 ("Check the traceback"), `homework-3` i3 ("`e[:, None]` turns the residuals into a column").
Evidence: mutants script: every starter (unfilled `...`) keys as `test-1` or `test-3`; `X.T * X` in l9 and `cov_kwds=5` in l11 key as `test-1`; only a syntax error keys as `error`.
Fix: in each of the nine widgets set `"error": "Your code did not load. Check for a missing bracket, colon or indent."` and append the present advice sentence to that widget's `feedback.generic` (for l9: `"A shape error often means `*` where `@` was needed."`; for l11: `"`cov_kwds` takes a dictionary: `{\"maxlags\": 5}`."`; for homework-3: `"`e[:, None]` turns the residuals into a column so they broadcast across `X`."`; for the others the "Replace the `...`" sentence as it stands). An engine change would be simpler; see the inbox bullet.

**15. `homework-2.json` | `items[8].feedback.byKey` lines `test-3`, `test-4`, `test-5`, `test-6`, `test-8`, `test-9` | wrong, minor**
Problem: hidden test 1 compares the whole returned dict, so every mistake these six lines name fails test 1 first and the learner sees the generic line. The six lines are never shown for their mistakes.
Evidence: mutants script, nine programs: no column of ones, $R^2$ about 0, SSE over $n$, uncentred $S_{xx}$, $t$ against 0, normal critical value, $n - 1$ degrees of freedom, fitted minus observed, quantile at `level`: all first fail test 1. Only the lines `test-2`, `test-11` and `test-12` are reached.
Fix: reorder `tests` to the present tests 3, 4, 5, 9, 8, 6, 7, 2, 10, 11, 12, 1 (single-key tests first, the whole-dict test last) and rename the lines: `test-3` to `test-1`, `test-4` to `test-2`, `test-5` to `test-3`, `test-9` to `test-4`, `test-8` to `test-5`, `test-6` stays, `test-2` to `test-8`, `test-11` to `test-10`, `test-12` to `test-11`. Verified under the page grader (last block of the mutants script): the solution passes and each of the eleven mistakes then first fails the test whose line names it.

**16. `l12-matching-statsmodels.json` | `screens[9].widget.tests` | imprecise, minor**
Problem: every coefficient in the 13 hidden tests is positive, so `p = 2 * stats.t.sf(t, df)`, without `np.abs`, passes them all. That program returns a $p$-value above 1 for any negative coefficient.
Evidence: mutants script, "no abs in the p-value": passes all 13.
Fix: add a fourteenth test, and change "13" to "14" in `how`:
`{"call": "[round(float(v), 4) for v in ols_summary([[1, 2, 3, 4, 5, 6, 7, 8]], [5.1, 5.9, 4.2, 4.8, 3.1, 3.9, 2.6, 2.4])['pvalues']]", "expect": "[0.0, 0.003]", "compare": "isclose"}`
and the line `"test-14": "A negative $t$ needs `np.abs(t)` before the tail. A $p$-value never exceeds 1."`
Verified under the page grader: the solution passes; the program without `abs` first fails test 14. The expected value is statsmodels' (slope $t = -4.79$).

## Watch list

- **Numeric `wrong[]` slips recomputed from the named mistake:** 418 slip values recomputed through `kw()` in the concepts script, with the three band-type slips of `l3` s1 and the fluency templates checked separately. Two do not match their line (findings 1 and 2). No slip value is correct under a valid alternative method.
- **Keys, accept figures, printed figures:** 149 numeric keys, every table, every figure of the six printed summaries (three reproduced digit for digit with statsmodels from the hidden-test data, three checked for internal consistency), every caption figure and every model-answer figure recomputed. One accept line disagrees with its tolerance (finding 3). Every `how` line states the right number of hidden tests.
- **Canvas hints quoting a label or position:** no drag-point widget in scope. Slider hints checked against step and range: `l1` s3 (0.06 and 0.11 on a 0.01 step), `l1` s4 and s7, `l4` s4 (£3.5m and £12m on a 0.5 step; the canvas prints the slope to 3 places, so 0.483 and $-0.008$ render), `l8` s1 ($-0.6$ and 1.1), `l9` s1, `l10` s1 (0.95). All reachable.
- **Code widgets:** 13 widgets, 95 programs of my own under the page grader (Pyodide 0.27.7). Every `test-1`, `test-5`, `test-7` and `test-9` line outside homework-2 is reached by the mistake it names. Findings 14 to 16 are the exceptions. One correct-looking alternative fails: `l10` s10 with $R_j^2$ as the squared correlation of target and fit fails test 3, where the fit is constant and that correlation is undefined; that is a fragile method, not a fault of the test. No correct alternative fails anywhere else (polyfit, lstsq, explicit inverse, closed forms, `get_robustcov_results`, NumPy scalars and tuples in homework-2 i8 all pass).
- **Lesson pointers:** all "last lesson", "lesson N", "level N" and cross-course pointers checked against the level map and the other courses' maps (least squares l7, l10, l11, l12; testing l6; random variables l11). One bare pointer names the wrong course's lesson (finding 4).
- **Hypotheses and conventions:** divisor $n - 1$ against $n$ said where it first matters (`l2` s5); SSR and SSE naming flagged in `l3` s1 and again against statsmodels' names in `l12` s5; two-sided tests stated in `l6`; fixed $x$ and normal errors stated before the $t$ result (`l5` s8, `l6` s7); excess against raw returns derived in `l8` s7; mean times 12, volatility times $\sqrt{12}$ in `l8` s2. Dropped hypotheses: findings 5 and 6. Unreconciled convention: finding 9.

## Overlap with earlier reads

Read after commit `106c39a` (ledger and findings): `docs/reviews/review-1.6.md` (regression section and its fix pass), `review-problems-1.6-a.md` section B, `review-perf-retrofit-11.md` (the two performance items) and the author reports `docs/reports/regression-*`, `problems-regression.md`, `fluency-regression.md`. There is no earlier concept audit of this course. `review-problems-1.6-b.md` and `review-holes-1.6-2.1.md` hold nothing on these files; the reuse and voice reviews that name them raise no conceptual point.

Conceptual findings of the earlier reads on these 22 files, 13 in all, every one fixed before `253398a`:
- `review-1.6.md`: five slip values that did not match the mistake their line named (`l7` s3 `k`, `l9` s6 `over-n`, `l12` quiz `n1`, `review-1` `median`, `homework-3` `n1`); the false claim about what NumPy's `solve` returns on a singular matrix (`l10` s5); the simulation figures of `l11` s2 that could not be reproduced.
- `review-problems-1.6-a.md` B: findings 12 to 17 (a slip line that misnamed the reverse slope, "no larger than the misses at the ends", the claim that HAC errors repair overlap, the overlap factor stated without the condition that the predictor overlaps too, ESS undefined, the rough $1 - d/2$ rule at $n = 8$).

| conceptual findings | count |
|---|---|
| found by this audit only | 16 |
| found by the earlier reads only | 13 |
| found by both | 0 |

Reading of the table: the 13 earlier findings were already fixed in the text this audit read, so a blind read could not find them again. Each fixed passage was checked here as a ledger row and holds: the five slip values are recomputed, the `solve` sentence matches NumPy's behaviour, the funnel simulation reproduces, HAC still rejects about one time in ten, the lag-1 correlation is 0.73. None of the 16 findings above appears in any earlier read. Three of them are in classes the earlier reads had met in other places: findings 1 and 2 (a slip line naming a mistake that gives another value) and finding 6 (the predictor must echo too, fixed in `problems-3` and left in `l4` and `l11`).

New `wrong` findings that no earlier read found: 3 (findings 1, 2 and 15), all minor and all feedback lines. Under the convergence rule (at most one new `wrong` per three levels) the course does not close on this round.

## Gates

- `node tools/validate.mjs`: 0 errors (6,442 warnings, repo-wide).
- `node tools/run-number-scripts.mjs --only regression`: 4 of 507 scripts, 4 passed, 0 new failures.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` on each of the 11 files with a code widget, and without `--code` on the other 11: 0 failures in all 22 (13 Python code widgets run; every solution passes its hidden tests and examples, every starter fails).
- `docs/reports/regression-L1-3-concepts.py` with the venv Python: 928 checks pass, 9 fail; exit 1. The 9 failing checks are findings 1 to 6 and 8 to 10 and stay failing until the content is fixed.
- `docs/reports/audit-regression-1-3-mutants.mjs`: 95 programs, exit 0; 14 lines marked DIFFERS, all accounted for in findings 14 to 16 and the watch list.
- No playthrough: content is unchanged.

## Fix pass

Opus fixer, branch `fix14-regression-1-3` from `1ee5f56`. Each basis below is my own derivation, source or run.

1. fixed | $2/\sqrt{36} = 0.333$; $0.25/(2/36) = 4.5$ is dividing $s$ by $n$, now slip `by-n`; annualising alpha by 12 and its error by $\sqrt{12}$ gives $3/1.1547 = 2.598$, now slip `annual-se` (tol 0.01, clear of the key 0.75 and of `annual` 9.0). Slip values changed: one added, one re-valued.
2. fixed | $5^2/0.1 = 250$ is the slip value and $(5/0.1)^2 = 2{,}500$ the key; the old line's correction (5 over 0.1 squared) gives 500.
3. fixed | widget tol is abs 0.005; $6/\sqrt{560} = 6/23.664 = 0.2536$.
4. fixed | the `rf = 0` test data and 0.128826, 1.275483 are those of `least-squares/l12-beta-by-hand.json`; this course's l12 is *Matching statsmodels by hand*.
5. fixed differently | Wooldridge 3.3, MLR.4 (zero conditional mean) and theorem 3.1. Assumption 1 now asks the errors to average zero at every value of the predictors; the added clause is shorter than the auditor's ("leaving out a correlated predictor breaks 1") and the last sentence is reworded, to keep the prose under the 60-word warning.
6. fixed differently | Wooldridge 12.1: under AR(1) errors the slope variance carries $1 + 2\sum\rho^j r_x(j)$, which is 1 when the predictor does not persist. But the intercept's column of ones always persists, so its usual SE is too small whatever the predictor (my added concepts check: ratio 0.42 with $\rho = 0.7$ and an independent predictor). The three texts therefore name the slope's usual standard error, tied to a drifting or persistent predictor, not "the usual standard errors".
7. fixed | $P(T_{34} > 1.5) = 0.0714$, $2P = 0.1428 = 1/7.0$: one in seven lands this far either side, one in fourteen above; a $t$ statistic is evidence against the null, not the chance it is true (Casella and Berger 8.3).
8. fixed | for nested least squares SSE cannot rise, so $R^2$ never falls; a new column orthogonal to the residuals leaves it unchanged (concepts script builds one).
9. fixed differently | statsmodels `condition_number` is $\sqrt{\lambda_{\max}/\lambda_{\min}}$ of $\mathbf{X}^T\mathbf{X}$ for the raw design with constant (checked: 27.606 printed, 27.606 recomputed, ratio 762 on a random design). Wording mine: "uses another scale: the square root of the eigenvalue ratio of $\mathbf{X}^T\mathbf{X}$, raw columns and constant included".
10. fixed | the eight canvas values sum to 0.20; a fit with an intercept forces its full residual vector to sum to 0, a run taken from a longer record need not. Figures unchanged.
11. fixed | the item states independent days, while volatility clustering is dependence of the variance over time (Engle 1982); variance that grows with the size of the market's move is heteroscedasticity tied to the regressor, which HC1 handles (White 1980).
12. fixed | Wooldridge 6.3; adding a predictor raises $\bar R^2$ iff its $|t| > 1$ (stated in l7). $1 - 0.9796 = 0.0204$, $\times 5/2 = 0.051$, $\bar R^2 = 0.949$.
13. fixed | $R^2 = 0.01$ is $r = 0.1$; Grinold and Kahn ch. 6 call an IC of 0.05 good and 0.10 great, so 0.01 is the top of the range.
14. fixed differently | `error` fires only on a load failure (code-runner.mjs line 137; AUTHORING engine pass 7 item 2). All nine `error` lines now read "Your code did not load, so no test ran. Check for a missing bracket, colon or indent, or a failing line outside the function." The run-time advice goes where its mistake lands under Pyodide (audit mutants run): onto `test-1` for l4 s8, l9 s4, l10 s10, l11 s4, l12 s2 and homework-3 i3 (their starters and named mistakes key `test-1`, which has its own line), and onto `generic` for l12 s9 (starter keys `test-3`, no line), homework-1 i5 and homework-2 i8. Starter advice is phrased "If a `...` is left". Mutants added: l9 s4 (`X @ X.T`, `*` for `@`), l11 s4 (`cov_kwds=5`, HC0), homework-3 i3 (no `[:, None]`, HC0), each first failing test 1.
15. fixed differently | per the orchestrator, tests are not reordered (existing tests never change). Under Pyodide every mistake of lines `test-3`, `-4`, `-5`, `-6`, `-8`, `-9` and the `(level)` quantile first fails test 1, the whole dict. Those six lines are removed and replaced by one `test-1` line naming each check. Lines kept: `test-2` (level ignored), `test-11`, `test-12`. Twelve `mutants` record where each mistake lands (nine on test 1, one each on 2, 11, 12); `grade-all --code` confirms all. The 12.71, 1.96 and 4.30 left with the `test-8` line, so `regression-2-perf-numbers.py` no longer requires them as stated text.
16. fixed | session AJ rule: statsmodels on $x = 1..8$ gives slope $t = -4.793$, $p$-values rounded $[0.0, 0.003]$; the solution passes test 14, the starter fails (test 3), and `2 * stats.t.sf(t, df)` without `abs` first fails test 14 (gives 1.997). `how` now says 14; line `test-14` added; mutants for test 14, the normal tail (test 5) and swapped $F$ degrees of freedom (test 9). No existing test changed.

Concepts script: six checks (findings 2, 5, 6, 8, 9, 10) were written as statements of fact that are false whatever the content says, so they could never pass; each now keeps its simulation or computation as a passing check of the fact and adds a check of the fixed wording. The `kw` call for l8 s9 now recomputes the new `by-n` slip. One check added for finding 6 (intercept SE). Result: 943 checks, 0 failed, exit 0.
For the orchestrator: in l12 s9 the mutant "F $p$-value with $n - k$" first fails test 13, which has no line, so it shows the generic line (outside this audit's findings).

Gates: validator 0 errors (6,442 warnings, no new regression warning); voice scan 35 clean; concepts script 943 passed, 0 failed, exit 0; `run-number-scripts --only regression` 4 of 4 passed; mutants script exit 0; `grade-all --code` on the 13 changed files 0 failures (12 code widgets, every new mutant first fails its named test); playthrough of the 9 lessons and 4 sets green on desktop and `--mobile`.

## Fix-pass read (round 1 fix)

Reader: the round 2 auditor, after its own blind findings were committed (`90b75b2`). Read: `git diff 1ee5f56..3a1fc50 -- app/content/courses/regression/`, 13 files, every new or changed content string as a ledger row with the verdicts and basis of the auditor brief. The new text had also been read blind, in place, as part of round 2.

Result: 69 rows, correct 69, wrong 0, imprecise 0, misleading 0, unverified 0. No `wrong` to count with round 2.

| Fix | New or changed strings | Verdict | Basis |
|---|---|---|---|
| 1 | `l8` s9 slips `by-n` 4.5 and `annual-se` 2.598 with their two lines | correct | $0.25/(2/36) = 4.5$; $3/(0.333\sqrt{12}) = 2.598$; bands clear of the key 0.75 and of 9.0, 0.333 (round 2 script "l8 s9 ...") |
| 2 | homework 2 `lin` | correct | $25/0.1 = 250$, $(5/0.1)^2 = 2{,}500$ |
| 3 | `l5` quiz accept "within 0.005" | correct | `tol.abs` 0.005; round 2 scan of all 27 accept lines with a stated tolerance finds no mismatch |
| 4 | `l8` s10 `feedback.correct` | correct | `least-squares/l12-beta-by-hand.json` holds 0.128826 and 1.275483; least squares lesson 12 is that lesson |
| 5 | `l11` s7 prose | correct | Wooldridge 3.3, MLR.4 and theorem 3.1; a left-out predictor with a non-zero effect that moves with the included ones breaks it (round 2 script MC6: short slope 1.4 against 0.8) |
| 6 | `l4` s3 explain, `l11` s3 explain, `l11` quiz explain | correct | usual slope error about right with an independent predictor (ratio 1.0), too small with a persistent one (round 2 script MC5) |
| 7 | `l6` quiz feedback and explain, `l6` s9 explain | correct | $2P(T_{34} > 1.5) = 0.143$, "this far from zero, above or below" |
| 8 | `l9` summary idea 3, `review-3` item 5 `why` | correct | nested least squares cannot raise SSE (round 2 script MC12: 3,000 of 3,000) |
| 9 | `l10` s4 prose, new last sentence | correct | statsmodels `condition_number` is `np.linalg.cond(exog)`; reproduced as 1.30 for the `l7` data |
| 10 | `l11` s3 question | correct | the eight values sum to 0.2, so they cannot be a whole residual vector; "taken from a longer record" removes the clash |
| 11 | `l11` quiz 4 explain, `review-3` item 7 explain | correct | variance tied to the size of the market's move with independent days is heteroscedasticity, White (1980); HAC valid and noisier (round 2 script MC11) |
| 12 | `l9` s6 explain | correct | $1 - 0.0204 \times 5/2 = 0.949$; adjusted $R^2$ rises exactly when $|t| > 1$ (MC12) |
| 13 | `l3` s8 prose | correct | $R^2 = 0.01$ is $r = 0.1$, Grinold and Kahn ch. 6 |
| 14 | nine `error` lines; `test-1` lines of `l4` s8, `l9` s4, `l10` s10, `l11` s4, `l12` s2, homework 3; `generic` of `l12` s9, homework 1, homework 2 item 9; six `mutants` | correct | under the page grader a run-time error keys as `test-N` and only a load failure keys as `error` (83 own programs); each quoted value recomputed (3.4312, 3.6762, the residuals $-0.5, 1, -0.5$, the VIFs, the three standard errors); every mutant first fails its named test (`grade-all --code`) |
| 15 | homework 2 item 9: `how`, `test-1` line, twelve `mutants` | correct | the nine mistakes the `test-1` line names each first fail test 1; `test-2`, `test-11`, `test-12` are reached by their mutants; a program with no equal-$x$ check first fails test 11 |
| 16 | `l12` s9 test 14, `how`, `test-14` line, three `mutants` | correct | statsmodels gives $p$-values 0.0000 and 0.0030 for the new data; no `abs` first fails test 14, the normal tail test 5, swapped $F$ degrees of freedom test 9 |

Two notes for the fixer of round 2, neither a fault of the fix text:
- Fix 7 corrected the one-sided reading of a two-sided $p$-value in `l6` s9. The same reading stands in `l8` s6 `feedback.byKey.skill` ("would look this good three times in four"), which the fix pass did not touch. It is round 2's finding 1.
- Fix 9 rewrote the end of `l10` s4 prose and kept the sentence before it, "The eigenvalues course used it to measure how close a matrix is to singular." That sentence was in the text round 1 read; no `eigen` file names the condition number. It is round 2's finding 6.
