# Concept audit: regression L1 to L3, round 5 (blind)

Blind commit: 51bcf7d. Branch `audit-s15-regression-r5`. Reader: a fresh Fable auditor who had not opened any earlier review, audit, ledger or author report of this course before the ledger and findings below were committed.

## Files read

All 22 content files of levels 1 to 3 (Stage 1, topic 1.6, full ledger): `l1-best-line`, `l2-slope-formula`, `l3-how-much-explained`, `l4-reading-residuals`, `fluency-l2-slope-formula`, `review-1`, `homework-1`, `problems-1`, `l5-how-sure`, `l6-is-slope-zero`, `l7-summary-table`, `l8-alpha-and-beta`, `review-2`, `homework-2`, `problems-2`, `l9-several-predictors`, `l10-collinearity`, `l11-assumptions-fail`, `l12-matching-statsmodels`, `review-3`, `homework-3`, `problems-3`. Every string, graded value, slip value, drawn data set and code test was read.

## Sources

- Wooldridge, *Introductory Econometrics*: s. 2.2 (deriving OLS), s. 2.3 (residual algebra, SST = SSE + SSR), s. 2.5 (variances of the estimators), ss. 3.2 to 3.3 (multiple regression, omitted-variable bias), ch. 4 (t and F tests), s. 6.3 (adjusted R squared), ch. 8 (heteroscedasticity), ch. 12 (serial correlation).
- Casella and Berger, *Statistical Inference*: ss. 11.3.1, 11.3.2 and 11.3.4 (simple linear regression, the t statistic on n - 2 degrees of freedom).
- Greene, *Econometric Analysis*: s. 3.5, chs 4 and 5, s. 4.7 (multicollinearity and the variance inflation factor).
- Weisberg, *Applied Linear Regression*, ch. 9 (residual plots, leverage). Belsley, Kuh and Welsch (1980), ch. 3 (condition number). Koenker, *Quantile Regression*, ch. 1 (least absolute deviations).
- White (1980), Newey and West (1987), Durbin and Watson (1950), Hansen and Hodrick (1980) (overlapping returns), Granger and Newbold (1974) (regressions in levels).
- Campbell, Lo and MacKinlay, *The Econometrics of Financial Markets*, ch. 5 (market model, alpha and beta).
- statsmodels 0.15 `OLSResults` documentation and a refit of every data set the lessons print; SciPy 1.18 for every t, F, normal and chi-squared figure.

## Ledger and script

- Ledger: `docs/reports/audit-regression-1-3-r5-ledger.md`, 3,758 rows: correct 3,756, wrong 0, imprecise 2, misleading 0, unverified 0.
- Concepts script: `docs/reports/regression-L1-3-concepts-r5.py`, 320 checks. Each check loads the JSON, pulls the string or value at its path and tests it. 318 pass and 2 fail; the two failures are findings 1 and 2, so the script exits 1 until they are fixed.
- Monte Carlo in the script (fixed seeds, fresh seeds as well as the lesson's):
  - Funnel, 10,000 samples of 100 days, seeds 11, 2026 and 77: mean slope 1.200, sd of the slope 0.109 to 0.110, usual SE 0.071, HC1 SE 0.105, coverage 0.80 and 0.93 to 0.94. `l11` screens[2] holds on all three.
  - Overlapping 20-day returns, 1,000 days, 2,000 runs, seeds 5 and 905: sd of the naive t 3.63 and 3.67, naive rejection 0.60 and 0.61, HAC with 40 lags 0.12. `l11` screens[9] holds; the closed form gives 3.65.
  - Overlap of 4 days in 5, 503 days, two signals, 2,000 runs: HAC with 4 or 8 lags rejects a true zero 0.10 and 0.09 of the time. `problems-3` items[2] holds.
  - Four unrelated points, 40,000 draws: P(R squared at least 0.81) = 0.099, exact value 0.10. `l3` quiz[2] holds.
  - Lag-2 autoregression, 2,000 runs: lag-2 correlation 0.59 with Durbin-Watson 2.00. `l11` screens[3] holds; it is the evidence for finding 2.
- Code widgets: `grade-all --code --file` on the 11 files with code, 13 widgets, 0 failures. The script reruns every solution, starter and declared mutant through a local copy of the page's test logic, and adds nine mutants of its own. Each `byKey.test-N` line is reached by a wrong program that first fails test N.

## Verdict

| severity | serious | minor |
|---|---|---|
| wrong | 0 | 0 |
| imprecise | 0 | 2 |
| misleading | 0 | 0 |

No `wrong` in the 22 files and none in the round 4 fix. Two minor `imprecise` findings, both in one demonstrate screen of `l7-summary-table`.

## What was checked

- Every printed figure was recomputed at its printed precision from the item's own printed inputs: answers, accept lines, slip values, hints, intervals, squares, sums in feedback, and the figures inside model answers and rubrics. Slip values were rebuilt from the mistake their feedback line names (427 of them).
- Every drawn data set was refitted: the eight days of `l1`, the five days of `l2` to `l3`, the 61 price levels and 60 returns, the 80 signal days, the slippage orders, the leverage slider, both panels of the same R squared trap, the ten points and 1,000 slopes of `l5`, the 40 points, the 60 months of beta, the 12 signal months, the 60 hours behind the statsmodels summary (with and without a constant), the 36 months of `l8`, the six market-making days, the 12 orders, the 41 residual days, the 120 days of `sig` and `ret`, the 60 monthly residuals and the 15 months of `l12`.
- Printed summary tables whose data are not in the content (the three-factor fund, the momentum pair, the implied volatility levels) were taken as the item's data and checked for internal consistency: t from coef and std err, p from t on the stated degrees of freedom, F and its p, adjusted R squared, AIC and BIC from the log-likelihood, alone-fit R squared from t, and the alone and joint slopes against the stated correlation.
- Definitions, derivations and conventions: residual as actual minus fitted, vertical misses, divisor n - 2 and n - k - 1, two-sided p-values, t against a null other than 0, F = t squared with one predictor, centred and uncentred R squared, excess against raw returns, the omitted-variable identity (exact in sample), VIF and its square root, statsmodels' `Cond. No.` scale, the sandwich and the HC1 factor n/(n - k - 1), d and 2(1 - rho), the overlap factor, what each assumption buys.
- Course pointers: *Fitting a line by least squares*, *The normal equations*, *The error is perpendicular* and lesson 12 of Orthogonality and Least Squares; *Moving together* (Random Variables); lesson 6 of Hypothesis Testing; *Zero determinant, squashed space* (Elimination and Rank). All exist under those names and hold what the regression lessons say they hold.
- One platform fact was probed and is not a finding. In the page's Pyodide 0.27.7, `np.linalg.solve` on an exactly singular matrix raises nothing; desktop NumPy raises `LinAlgError`, a subclass of `ValueError`. So `homework-2` items[8] test 11 separates the "no check for equal x" mutant on the page, as declared, but not in desktop Python. `l10` screens[5] says `solve` "may raise an error", which stays true. Raised in the inbox.

## Fix-pass read (round 4 fix)

`git diff d3b5b15..9c48ad1 -- app/content/courses/regression/`: six changed strings in four files.

| site | claim | verdict | basis |
|---|---|---|---|
| l12-matching-statsmodels, screens[3].hints[2].text | $\sqrt{4.2889 \times 0.03435} = \sqrt{0.14732} = 0.3838$ | correct | 4.2889 x 0.03435 = 0.147324, root 0.38383 |
| l12-matching-statsmodels, screens[6].widget.accept | 23.38 is $4.8357^2$ with t to four places; squaring 4.836 gives 23.39, also accepted | correct | statsmodels refit: t = 4.83570, F = 23.3840; 4.836 squared is 23.3869; the tolerance is 0.03 |
| l12-matching-statsmodels, screens[6].hints[2].text | $F = 4.8357^2$, using t to four places | correct | as above |
| l8-alpha-and-beta, screens[6].explain.text | with the error to four places, 0.8387, the interval is $0.25 \pm 2.032 \times 0.8387$, from $-1.45$ to $1.95$ | correct | refit: SE 0.838668, t quantile 2.03224; ends $-1.4542$ and 1.9542; p = 0.77 |
| l9-several-predictors, screens[3].explain.text | centred cross term $34 - 6 \times 3.5 \times 2 = -8$; centred squares 17.5 and 4; busy days were calm days | correct | $91 - 6 \times 3.5^2 = 17.5$, $28 - 6 \times 2^2 = 4$, $34 - 42 = -8$; correlation $-0.96$ |
| review-1, items[6].widget.options[0].text | costs sit above the line at both ends, below it in between | correct | plotted residuals 1.23 and 0.32 on the left, 0.38 and 1.07 on the right, negative from 3 to 7 |

No `wrong` in the fix.

## Findings

1. l7-summary-table | screens[2].steps[4].caption | imprecise, minor | The caption gives the Omnibus p-value as 0.64. The table prints 0.635, and the unrounded value is 0.6345, which is 0.63 at two places. The 0.64 comes from rounding the printed 0.635 a second time. By the table as printed it reads as true, so this is not `wrong`. | statsmodels refit of the lesson's 60 hours: `omni_normtest` p = 0.63451 and Jarque-Bera p = 0.61519. Script check `l7-summary-table | screens[2].steps[4].caption` fails. | Quote the table, so no second rounding is needed. Paste (whole caption):

   ```
   **Omnibus** and **Jarque-Bera** test whether the residuals look normal: $p$ of 0.635 and 0.615, no alarm. **Skew** and **Kurtosis** describe their shape: normal is 0 and 3.
   ```

2. l7-summary-table | screens[2].steps[5].caption | imprecise, minor | "Durbin-Watson near 2 means no autocorrelation in the residuals" drops the condition. The statistic compares neighbouring residuals only, so a value near 2 rules out lag-one autocorrelation and nothing more. Level 3 says so itself: `l11-assumptions-fail` screens[3] has "correlation at longer lags alone can leave $d$ near 2". | Durbin and Watson (1950): d is close to 2(1 - r1), with r1 the lag-one residual autocorrelation. Script Monte Carlo, 2,000 runs of a lag-2 autoregression with coefficient 0.6: lag-2 correlation 0.59 and mean d 2.00. | Paste (whole caption; only the first sentence changes):

   ```
   **Durbin-Watson** near 2 means neighbouring residuals are uncorrelated (level 3). **Cond. No.** warns of collinearity. The residual standard error is not printed: it is `np.sqrt(res.scale)`, 7.85 bp.
   ```

## Overlap with earlier reads

Read after the blind commit 57a897d: `audit-regression-1-3.md` (round 1, 16 findings), `audit-regression-1-3-r2.md` (13), `audit-regression-1-3-r3.md` (6), `audit-regression-1-3-r4.md` (5), and the reviews that touch this course (`review-1.6.md`, `review-problems-1.6-a.md`, `review-problems-1.6-b.md`, `review-holes-1.6-2.1.md`; 13 conceptual findings by round 4's count from the audit log).

| found by | count | which |
|---|---|---|
| this round only | 1 | finding 1 (Omnibus p-value rounded twice) |
| both | 1 | finding 2 (Durbin-Watson near 2, unqualified) |
| earlier reads only | 53 | 16 + 13 + 6 + 5 from the four audits and 13 from the reviews; all recorded as fixed, and none resurfaced in this read |

- Finding 1 is named by no earlier read. `review-1.6.md` mentions that `l7` explains the Omnibus and Jarque-Bera lines, without checking the two figures in the caption.
- Finding 2 is the one string an earlier read had seen. Round 3 lists it under "Observations (not findings)": l7 s2 says Durbin-Watson near 2 "means no autocorrelation", and "the pointer (level 3) is on the line, so the shorthand is left as is". This round raises it as `imprecise`, minor, because the fix is five words and removes a claim that level 3 itself corrects. It is not new.
- New `wrong` this round, strict count: 0. The fix-pass read of the round 4 fix adds none. By the convergence rule (at most one new `wrong` per three levels, fix-pass read done) the course meets the closing condition on this round.

## Inbox

One bullet appended blind to `docs/BACKLOG-INBOX.md` under "Raised later (audit regression r5)": `raises ValueError` tests also accept `numpy.linalg.LinAlgError`, which the page's Pyodide never raises for a singular `solve` but desktop NumPy does.

## Gates

At 51bcf7d plus this audit's three files (no content edited).

| gate | result |
|---|---|
| `node tools/validate.mjs` | 0 errors, 6,491 warnings |
| `run-number-scripts.mjs --only regression` | 4 of 514 scripts, 4 passed, 0 new failures |
| `regression-L1-3-concepts-r5.py` | exit 1: 320 checks, 2 failed (findings 1 and 2); exits 0 once both captions are fixed |
| `regression-L1-3-concepts.py`, `-r2.py`, `-r3.py`, `-r4.py` | exit 0, 0, 0, 0 |
| `grade-all.mjs --code --file` for l4, l6, l7, l8, l9, l10, l11, l12, homework-1, homework-2, homework-3 | 13 Python code widgets, 0 failures |
| voice scan 35 on the course | 0 sentences over 35 words, 0 explanations over three sentences |

No playthrough was run: this audit changed no content file.

## Fix pass

Fixer (Opus), branch `fix-s15-regression-r5` from d2b5caa. Two findings: 1 fixed, 1 fixed differently, 0 disputed.

1. fixed | True as stated: a statsmodels refit of the 60 hours (screens[8] tests[3] setup) gives Omnibus p 0.634506 (0.63 at two places, so the caption's 0.64 is the table's 0.635 rounded again) and Jarque-Bera p 0.615189. The caption now quotes the table: "$p$ of 0.635 and 0.615". The auditor's text, applied as given.
2. fixed differently | True as stated: $d = \sum(e_t - e_{t-1})^2 / \sum e_t^2 \approx 2(1 - \hat\rho_1)$, so only the lag-one correlation enters (Durbin and Watson 1950; refit: $d$ 2.343 against $2(1 - \hat\rho_1)$ 2.350). New first sentence: "**Durbin-Watson** near 2 means neighbouring residuals show little correlation; it checks lag one only (level 3)." Departs from the paste: "show little correlation" in place of "are uncorrelated", because a statistic near 2 shows a small sample correlation, not a zero one; "lag one only" matches `l11-assumptions-fail` screens[3].

Keys or slips changed: none (both edits are step captions). Tests added: none (no code finding).

Check updated: `regression-L1-3-concepts-r5.py` steps[4] check now reads the Omnibus and Jarque-Bera p-values at the table's three printed places (it hard-coded two, which the quoted caption no longer uses).

| gate | result |
|---|---|
| concepts scripts `regression-L1-3-concepts.py`, `-r2`, `-r3`, `-r4`, `-r5` | exit 0, 0, 0, 0, 0 (r5: 320 checks, 0 failed) |
| `run-number-scripts.mjs --only regression` | 4 of 514, 4 passed, 0 new failures |
| `node tools/validate.mjs` | 0 errors |
| voice scan 35 on the course | 0 over 35 words, 0 explanations over three sentences |
| `grade-all.mjs --code --file` l7-summary-table | 1 Python code widget, 7 widgets, 0 failures |
| playthrough `regression/l7-summary-table`, desktop and `--mobile` | ok, 13 checks, quiz 4/4, both |
