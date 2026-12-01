# Concept audit, round 2: regression levels 1 to 3 (`regression-1-3-r2`)

Blind read at commit `3a1fc50` (after the round 1 fix pass). Stage 1 (topic 1.6), full ledger.
Files read: `l1` to `l12`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`, `fluency-l2-slope-formula`, and the level map in `course.json`.
Sources: Wooldridge, *Introductory Econometrics* (ch. 2 to 4, 6, 8, 12); Greene, *Econometric Analysis* (ch. 3, 4); Casella and Berger, *Statistical Inference* (11.3); Bodie, Kane and Marcus, *Investments* (ch. 8, 9); Hull, *Options, Futures and Other Derivatives* (3.4); Koenker, *Quantile Regression* (ch. 1); Belsley, Kuh and Welsch, *Regression Diagnostics*; White (1980); Newey and West (1987); Hansen and Hodrick (1980); Granger and Newbold (1974); the statsmodels documentation.

- Ledger: `docs/reports/audit-regression-1-3-r2-ledger.md`, 3,351 rows: correct 3,335, wrong 6, imprecise 10, misleading 0, unverified 0. (Finding 12 covers four rows.)
- Concepts script: `docs/reports/regression-L1-3-concepts-r2.py`, 499 checks, 15 Monte Carlo blocks. Exit 1: 0 unexpected failures, 11 checks that fail because the content is as the findings say (findings 10 and 11 are wording and have no check). Each of the 11 reads the content string, so it passes once its fix is in.
- Own wrong programs and correct alternatives: `docs/reports/audit-regression-1-3-r2-mutants.mjs`, 83 programs over the 13 code widgets, run under the page grader (Pyodide 0.27.7). All 83 behaved as predicted.
- Fix-pass read of round 1's fix (`git diff 1ee5f56..3a1fc50`, course folder): appended to `docs/reviews/audit-regression-1-3.md` as `## Fix-pass read (round 1 fix)`. 69 rows, all correct; no `wrong` to add to this round.

## Verdict

13 findings. No graded key, slip value, definition, theorem or method is wrong. Every `wrong` is a printed figure or a pointer, each minor.

| severity | serious | minor |
|---|---|---|
| wrong | 0 | 6 |
| imprecise | 0 | 7 |
| misleading | 0 | 0 |

The statistics of the three levels hold up under simulation: the funnel figures of `l11` (0.109, 0.071, 0.105, 80% and 94%), the overlap figures (3.63, 60%, 12%), the inflation factor $\sqrt{1 + 2\sum(1 - j/h)^2}$ at $h = 5, 10, 20$, the VIF factor 3.2 at $r = 0.95$, the power of a quarter in `l6`, and the omitted-variable slope all reproduce.

## What was checked

| Topic | Result |
|---|---|
| Least squares, the flat line, absolute deviations | Slope, intercept, SSE and the slider polynomials recomputed for every data set. The absolute-deviation minimum 3.18 at $(-0.228, 1.32)$ found by exhausting point pairs; the slider-grid minimum 3.22 at $(-0.2, 1.3)$ by exhausting the grid. Non-uniqueness of absolute deviations shown on four points. |
| $R^2$ | SST = SSR + SSE with the name swap flagged in `l3` and the statsmodels names in `l12`. The plotted levels and returns of `l3` s6 give 0.920 and 0.300, and the returns are the changes of the levels. Unrelated drifting levels: median $R^2$ over ten times that of their returns (MC3). One over-general sentence (finding 7). |
| Divisors | $n - 2$ and $n - k - 1$ throughout; $E[\mathrm{SSE}/(n-2)] = \sigma^2$ and SSE over $n$ biased low (MC1). The covariance in `l2` says once that the divisor cancels. |
| Standard errors, $t$ and intervals | $\sigma/\sqrt{S_{xx}}$ simulated at 0.110; four times the data and twice the spread each halve it. The $t_8$ cut-off gives 5% rejections and 95% coverage; 1.96 over-rejects at $n = 10$. Tests are two-sided everywhere and say so. One feedback line reads a two-sided tail as one-sided (finding 1). |
| Alpha and beta | Excess returns on both sides; raw intercept $\alpha + (1 - \beta)r_f$ stated for a constant cash rate and confirmed on the lesson's 36 months (0.17). Means times 12, volatility times $\sqrt{12}$, said once in `l8` s2. |
| Omitted variables, collinearity | Short-regression slope averages $\beta_1 + \beta_2\delta$ (MC6). At $r = 0.95$: unbiased, standard error 3.2 times larger, the sum pinned, the two estimates correlated below $-0.9$, the plotted ellipse holding 95% of fitted pairs (MC7). |
| Changing variance, autocorrelation, overlap | Figures of `l11` s2 and s9 reproduced (MC4, MC8). "Usual standard error too small" carries its condition, a persistent predictor, in `l4` s3, `l11` s3, `l11` quiz and problems 3; without one the usual error is about right (MC5). One model answer applies the two-sided overlap factor to a 12-month signal (finding 8). |
| statsmodels tables | The two summaries of `l7` refitted from the 60 hours with statsmodels 0.15: every printed figure matches. The other four tables pass internal checks ($t$ = coef/se, $p$, $F$, AIC, BIC, adjusted $R^2$). |
| Accept lines against tolerances | 27 accept lines state a tolerance; all 27 match `tol.abs` (times 100 for a `%` unit). |
| Slip values | All 435 numeric `wrong[]` values recomputed from the mistake their line names; none gives another value and none is right under a valid alternative method. One choice `why` names a mistake that does not give its option (finding 2). |
| Canvas quotes | Slider steps reach every quoted position (`l1` s3 0.06 and 0.11, `l4` s4 £3.5m and £12m, `l8` s1 $-0.6$ and 1.1, `l10` s1 0.95). The scatter label prints 3 decimals (0.483, $-0.008$) and the shaded tail 4 (0.0823, 0.0304), as the hints quote. Tap ids: lines are 1-based, points 0-based, and every `byKey` id names the row or point its line describes. |
| Lesson pointers | Six cross-course pointers resolve (least squares l7, l10, l11, l12; Random Variables l11; Hypothesis Testing l6). Two do not (findings 6 and 9). Part numbers in the 40 feedback lines of the problem sets that cite an earlier part all match. |
| Shown arithmetic | The three validator `[shown-arithmetic]` warnings on these files are real (findings 3 to 5). `l8` s6 "$0.25 \pm 2.03 \times 0.84$, from $-1.45$ to 1.95" works out to $-1.4552$ and 1.9552 as printed, and $-1.4544$, 1.9544 from the data: on the rounding edge, not raised. |

### Code widgets

| Widget | Own wrong programs (first failing test) | Correct alternatives |
|---|---|---|
| `l4` s8 `residuals` | through-origin slope, intercept at $\bar y$, fitted minus actual: all test 1 | `polyfit`, `lstsq` pass. A list with the right values fails test 5 (`>` on a list); the question asks for the array. |
| `l6` s9 `t_test` | one tail, $n - 1$, normal tail: test 1; null ignored: test 2; no `abs`: test 4 | `1 - cdf`, `cdf(-abs(t))` pass |
| `l7` s8 `fit_line` | no constant, `y` and `X` swapped, constant last: test 1 | `column_stack`, plain lists pass |
| `l8` s10 `alpha_beta` | raw returns, cash rate taken from one side only: test 2 (test 1 has `rf = 0`); swapped outputs: test 1 | `lstsq`, `polyfit`, covariance over variance pass |
| `l9` s4 `fit` | $X^Ty$ alone, reversed, swapped arguments: test 1; both `mutants` first fail test 1 as `byKey.test-1` says | inverse, `lstsq`, `pinv` pass |
| `l10` s10 `vifs` | SST about 0, $R^2$ returned, root, $1/R^2$, no intercept: test 1 | fitted minus target, SST over SSE pass |
| `l11` s4 `slope_ses` | HC3, 4 lags, small-sample correction, swapped: test 1; both `mutants` test 1 | `get_robustcov_results`, `HC1_se` pass |
| `l12` s2 `beta_and_s2` | $n$, $n - 1$, $n - k$: test 1 | `X.shape[1]` passes |
| `l12` s9 `ols_summary` | no root: test 3; one-sided or $n - 1$ $p$: test 5; SSE over SST: test 6; $n$ on top: test 7; SST in $F$: test 8; wrong $F$ tail: test 9. The three `mutants` first fail 14, 5, 9, matching `byKey.test-14`, `test-5`, `test-9` | `cdf` forms, $F$ from $R^2$ pass |
| homework 1 `fit_line` | no check: test 7 (`ZeroDivisionError`), as `byKey.test-7` says; through origin, $r$ for $R^2$, wrong order: test 1 | $r^2$ from the sums, set check with a list, NumPy pass |
| homework 2 `alpha_beta_se` | $n - 1$, no root, $s$ for $s^2$: test 1 | closed forms pass |
| homework 2 `slope_check` | one-sided reject, interval about `beta0`: test 1; no equal-$x$ check: test 11. The 12 `mutants` first fail 1 (nine), 2, 11, 12, each with a `byKey` line naming its fault | $p$-value reject, NumPy return types, set check with `lstsq`, pure Python pass |
| homework 3 `hc1_se` | $n/(n - k)$, absolute residuals, usual errors: test 1; both `mutants` test 1 | `np.diag` form, loop of outer products pass |

No wrong program passed every hidden test, and no correct alternative failed one against the question as worded.

## Findings

Pattern: `N. file | JSON path | severity | problem | evidence and basis | exact fix`.

1. `l8-alpha-and-beta.json` | `screens[6].feedback.byKey.skill` | wrong, minor | "At $t = 0.30$, a stock with no alpha would look this good three times in four." The chance that a stock with no alpha shows $t \ge 0.30$ is 38%, not 75%. Three in four is the two-sided tail: at least this far from zero in either direction. | $P(T_{34} \ge 0.30) = 0.383$ and $2P(T_{34} \ge 0.30) = 0.766$. Simulated on 10,000 no-alpha records of 36 months: $|t| \ge 0.30$ in 77%, $t \ge 0.30$ in 38% (script MC13). `l6` s9 words the same fact correctly: "this far from zero, above or below". | Replace the line with: "You called a positive alpha skill without its error. At $t = 0.30$, a stock with no alpha would land this far from zero, above or below, three times in four."

2. `l5-how-sure.json` | `screens[2].widget.options[0].why` | wrong, minor | The option 0.011 is explained by "You read the width of one bar." The bars are 0.05 wide (`canvas.params.bins.width`), so that mistake gives 0.05. No reading of the plot gives 0.011; it is the answer divided by ten. | Bin width 0.05 against 0.011. The second sentence of the line is right: three standard deviations of 0.011 either side of 0.5 is 0.467 to 0.533. | Replace the line with: "0.011 is ten times too small. Almost all slopes would then sit between 0.47 and 0.53, but the bars run much wider."

3. `l7-summary-table.json` | `screens[1].explain.text` | wrong, minor | "$t = 3.849 / 1.301 = 2.959$" and "The interval is $3.849 \pm 2.002 \times 1.301$, from 1.246 to 6.453." As printed, the first is 2.958 and the second runs from 1.244 to 6.454. The quoted results are the table's, from unrounded inputs. | $3.849/1.301 = 2.9585$; $2.002 \times 1.301 = 2.6046$. With the inputs the page already prints elsewhere (coef 3.8492, `bse` 1.3007 in screen 8, $t_{0.975,58} = 2.0017$): $3.8492/1.301 = 2.9587$ and $3.8492 \pm 2.0017 \times 1.3007$ gives 1.2456 and 6.4528. Validator `[shown-arithmetic]` flags the first. | Replace the first two sentences with: "$t = 3.8492 / 1.301 = 2.959$, and `P>|t|` is its two-sided $p$-value on 58 degrees of freedom. The interval is $3.8492 \pm 2.0017 \times 1.3007$, from 1.246 to 6.453."

4. `homework-2.json` | `items[3].explain.text` | wrong, minor | "$F = (0.9314/3)/(0.0686/56) = 0.3105/0.001225 = 253.4$". As printed, $0.3105/0.001225 = 253.47$, which rounds to 253.5 and blurs the next clause ("against 253.5 printed from unrounded $R^2$"). | $0.9314/3 = 0.310467$; $0.310467/0.001225 = 253.44$. Validator `[shown-arithmetic]`. | Replace "$0.3105/0.001225 = 253.4$" with "$0.31047/0.001225 = 253.4$".

5. `l12-matching-statsmodels.json` | `quiz[1].explain.text` | wrong, minor | "$\frac{0.0833}{0.01875} = 4.444$". As printed it is 4.443. | $0.0833/0.01875 = 4.4427$; $0.08333/0.01875 = 4.4443$. Validator `[shown-arithmetic]`. | Replace "\frac{0.0833}{0.01875}" with "\frac{0.08333}{0.01875}".

6. `l10-collinearity.json` | `screens[4].prose` | wrong, minor | "The eigenvalues course used it to measure how close a matrix is to singular." No file of the eigenvalues course (`eigen`, Eigenvalues and the SVD) uses the condition number. A learner who looks it up there finds nothing. | Search of `app/content/courses`: `eigen` 0 files; `elimination` 2 (`l11-squashed`: "The condition number measures closeness to singular"); `least-squares` 3 (`l8-qr`, homework 2, review 2). The level requires least squares L3, which sits after Elimination and Rank. | Replace the sentence with: "*Zero determinant, squashed space* (Elimination and Rank) used it to measure how close a matrix is to singular."

7. `l3-how-much-explained.json` | `screens[2].explain.text` | imprecise, minor | "A line not fitted by least squares has no such split." Some do. The flat line at $\bar y$ is not the least squares line here, yet $\mathrm{SSR} = 0$ and $\mathrm{SSE} = \mathrm{SST}$, so the parts add up exactly. Screen 0 of the same lesson uses that line. | The split needs only $\sum(\hat y_i - \bar y)e_i = 0$, one condition on two numbers, so a curve of lines $(a, b)$ meets it. For the five days: flat line at 1 gives $0 + 20 = 20$; the line $0.2 + 1.0x$ gives 28.2 (script MC14). | Replace the last sentence with: "For most other lines the cross term is not 0, so the parts do not add up."

8. `homework-3.json` | `items[7].model`, part (c), and `items[7].rubric[3].text` | imprecise, minor | "with 21-day overlap on both sides the naive $t$ (and $\sqrt F$) is inflated by roughly $\sqrt{1 + 2\sum_{j=1}^{20}(1 - j/21)^2} \approx 3.7$." The return side overlaps by 20 days in 21, but the other side is 12-month and 11-month momentum, not a 21-day window. Homework 3 item 5 and problems 3 state the formula for overlapping $h$-day returns on both sides; here it is applied outside that case and understates the inflation. | The variance factor is $1 + 2\sum_j \rho_x(j)\rho_e(j)$ with $\rho_e(j) = 1 - j/21$. A 21-day signal has $\rho_x(j) = 1 - j/21$ (factor 3.74 on $t$); a 252-day signal has $\rho_x(j) = 1 - j/252$, close to 1 (factor near $\sqrt{21} = 4.58$). Simulated, 1,000 days, next-21-day return on 252-day momentum, no true effect: naive $t$ has standard deviation 4.2 (1,200 runs; 4.5 in a second run of 300), against 3.71 for 20-day windows on both sides (script MC9, MC8). The conclusion of part (c) stands. | In part (c) replace from "The signals are persistent too." to the end of the paragraph with: "The signals are persistent too: 12-month momentum barely changes from one day to the next. The usual standard errors treat 1,000 days as independent. Were the signals 21-day windows as well, the naive $t$ (and $\sqrt F$) would be inflated by $\sqrt{1 + 2\sum_{j=1}^{20}(1 - j/21)^2} \approx 3.7$. For signals this slow the factor is nearer $\sqrt{1 + 2\sum_{j=1}^{20}(1 - j/21)} = \sqrt{21} \approx 4.6$. An $F$ of 41 corresponds to roughly $41/3.7^2 \approx 3$ at most, and nearer $41/21 \approx 2$: perhaps significant, perhaps not, and nowhere near $p < 0.0001$." Rubric item 4: "Quantifies the inflation of the naive statistic: about 3 to 5 times on $t$, or an equivalent HAC argument".

9. `l3-how-much-explained.json` | `quiz[2].explain.text` | imprecise, minor | "Testing whether the slope is 0 needs its standard error, which comes next." The next lesson is `l4`, on residual plots. The standard error is lesson 5, the first of level 2. | `course.json` level map: `l3`, `l4` close level 1; `l5-how-sure` opens level 2. | Replace "which comes next" with "which comes in level 2".

10. `l11-assumptions-fail.json` | `screens[3].prose` | imprecise, minor | The formula ends "$\approx 2(1 - \hat\rho)$" and $\hat\rho$ is never defined, here or earlier in the course; screen 1 calls the same quantity "the slope of today on yesterday". The prose also reads $d$ near 2 as independence, where $d$ sees only neighbouring residuals. `l7` s2 ("near 2 means no autocorrelation") and the `l11` summary lean on this screen for the meaning. | $d = 2(1 - \hat\rho_1) - (e_1^2 + e_n^2)/\sum e_t^2$ with $\hat\rho_1$ the lag-1 sample autocorrelation (Wooldridge 12.2). A series with zero lag-1 and non-zero lag-2 correlation has $d$ near 2. Problems 3 has to add "the lag-1 correlation worked directly is 0.73" to explain the symbol. | After the display formula, replace "Independent residuals give $d$ near 2. Persistent ones give $d$ near 0." with: "Here $\hat\rho$ is the correlation between each residual and the one before. Independent residuals give $d$ near 2. Persistent ones give $d$ near 0. It compares neighbours only, so it says nothing about longer lags."

11. `l11-assumptions-fail.json` | `summary.formula.note` | imprecise, minor | The card shows the estimator $\left(\mathbf{X}^T\mathbf{X}\right)^{-1}\left(\sum e_i^2\mathbf{x}_i\mathbf{x}_i^T\right)\left(\mathbf{X}^T\mathbf{X}\right)^{-1}$ and says "With constant variance it reduces to $s^2(\mathbf{X}^T\mathbf{X})^{-1}$." The estimator does not reduce: on the lesson's own data the two differ whatever the errors (0.1047 against 0.1115 for `sig`). What reduces is the population formula of screen 8, line 3. | White (1980): under constant variance both estimate $\sigma^2(\mathbf{X}^T\mathbf{X})^{-1}$; they are not algebraically equal. Screen 8 has the correct statement, with $\operatorname{Var}(\boldsymbol\varepsilon) = \sigma^2\mathbf{I}$. | Replace the note with: "With constant variance it estimates the same matrix as $s^2(\mathbf{X}^T\mathbf{X})^{-1}$."

12. `problems-1.json` | `items[3].parts[4]`: `feedback.correct`, `explain.text`, `widget.options[1].why`, `widget.options[2].why` | imprecise, minor | The residuals $+3.0, -1.2, -3.4, -1.6, +3.2$ are called an "arch" four times. `l4` s0 defines the arch as "Negative at both ends, positive in the middle" and tells a learner who picks plus, minus, plus "You have the arch upside down". `review-1` item 7 calls this pattern a U. The reading (a missing curve, under-prediction at 70 mph) is correct; only the name is turned over. | `l4-reading-residuals.json` `screens[0].widget.options[0].text` and `options[2].why`; `review-1.json` `items[6].explain.text`. | `feedback.correct`: "Positive at both ends and negative in the middle is the U of a missing curve." `explain.text`, second sentence: "A straight line then leaves a plus, minus, plus U." `options[1].why`, second sentence: "The U in the residuals says the shape is wrong." `options[2].why`, second sentence: "All five residuals follow one smooth U."

13. `l9-several-predictors.json` | `summary.formula.note` | imprecise, minor | "Solve with `np.linalg.solve`; never form the inverse." Three levels later the course forms it three times, and has to: the standard errors are the diagonal of $s^2(\mathbf{X}^T\mathbf{X})^{-1}$. A "never" rule that the course's own solutions break. | `np.linalg.inv` in the starter and solution of `l12` s9 and in the solutions of homework 2 item 5 and homework 3 item 4. The rule that holds is narrower: do not form the inverse to solve a system (Higham, *Accuracy and Stability of Numerical Algorithms*, 14.1), which is what `l9` s4 says. | Replace the note with: "Solve with `np.linalg.solve`. Form the inverse only when you need its entries, as for standard errors."

## Notes that are not findings

- `l4` s8: a function that returns the right residuals as a list fails test 5, where the test compares the result with 0. The question says "returns the array", and the starter ends with an array expression, so the test matches the task.
- `l12` s9: the starter as given first fails test 3 (`bse` is still `...`). There is no `byKey.test-3`; the generic line names the unfilled `...` lines, which is the right advice.
- `l11` s6 and `l10` s0, s9: the HAC error 0.116 and the "alone" fits come from data that are not on the page. They pass every internal check ($t$, $p$, $R^2$ from $t$, the partial-$F$ identity), and 0.116 sits below the full AR(1) correction (a factor up to 4.6 at $\hat\rho = 0.95$), as ten lags should.
- `l2` s9 ("A beta of 1.2 is typical for a large technology stock") and `l3` s8 (typical $R^2$ ranges) are practitioner descriptions, consistent with Bodie, Kane and Marcus ch. 8 and Grinold and Kahn ch. 6.
- `l8` s6 option text "from about $-1.4$ to $1.9$% a month" truncates $-1.45$ and 1.95; "about" carries it.
- problems 3, overlap item: "HAC ... still reject a true zero about one time in ten" simulates at 8.5% to 9% for 4 to 12 lags.

## Overlap with earlier reads

Filled in after commit `90b75b2` (ledger, script and the 13 findings above). Opened then: `docs/reviews/audit-regression-1-3.md` (round 1: its sixteen findings, watch list, overlap section and fix pass), and, by search for the thirteen topics and their quoted strings, `review-1.6.md`, `review-problems-1.6-a.md`, `review-problems-1.6-b.md`, `review-holes-1.6-2.1.md`, `review-exam-second-item-1.6-1.11.md` and every other file of `docs/reviews` that names the course. Disclosure: while looking up the inbox format before that commit, the last five lines of `docs/BACKLOG-INBOX.md` were printed. Four are round 1 bullets for this course (they name its findings 3, 14, 15 and 16 by topic). The 13 findings were final before that, and none was added or changed afterwards.

| | count |
|---|---|
| conceptual findings by this audit only | 13 |
| conceptual findings by the earlier reads only | 29 (round 1 audit 16, earlier reviews 13; all fixed before this round) |
| conceptual findings by both | 0 |

New `wrong` findings that no earlier read found: 6 (findings 1 to 6), all minor. The fix-pass read of round 1's fix (appended to `audit-regression-1-3.md`) adds none: 69 rows, all correct. Under the convergence rule (at most one new `wrong` per three levels) the course does not close on this round.

What the six are, so the count can be weighed: three printed quotients false at their printed precision, each already a validator `[shown-arithmetic]` warning (findings 3 to 5); one `why` naming a mistake that gives another value (finding 2); one pointer to a course that never uses the term (finding 6); one two-sided tail read as one-sided (finding 1). No graded key, slip value, definition or method is among them.

- Finding 1 is in a class round 1 met elsewhere: its finding 7(b) corrected "would look this good" for a two-sided $p$ in `l6` s9. The `l8` s6 line has the same reading and was not raised or touched.
- Finding 6 sits in the sentence before the one round 1's finding 9 added to (`l10` s4 prose). Round 1 checked the cross-course pointers of the form `*Title* (Course)` and one bare "lesson 12"; this one names a course without a lesson.
- Finding 8 is in a class `review-problems-1.6-a.md` met in problems 3 (its finding 15: the overlap factor needs the predictor to overlap too). The fix there states the condition; the homework 3 model answer applies the factor to a 12-month signal.
- Findings 3 to 5 were on the validator's warning list at round 1 and were not raised. Round 1 recomputed keys, slips and summary figures; these are intermediate quotients inside an `explain`.
- Round 1's sixteen fixes hold: each changed string was read blind here as a ledger row and again in the fix-pass read. Its finding 6 (the usual error is too small only with a persistent predictor) reproduces in script MC5.

## Inbox

Appended to `docs/BACKLOG-INBOX.md`, tagged `(audit regression-1-3 r2)`: the three `[shown-arithmetic]` warnings as a class that survives fix passes; a resolvable form for cross-course pointers.

## Gates

| Run | Result |
|---|---|
| `node tools/validate.mjs` | 0 errors, 6,442 warnings (whole content; 3 `[shown-arithmetic]` on these files, findings 3 to 5) |
| `node tools/run-number-scripts.mjs --only regression` | 4 of 507 scripts, 4 passed |
| `node tools/grade-all.mjs --file <each of the 22 files>` | 272 widgets and 3 Fluency families, 0 failures |
| `node tools/grade-all.mjs --file <11 files with code> --code` | 13 Python widgets (solution, examples, starter, 21 `mutants`), 0 failures |
| `docs/reports/audit-regression-1-3-r2-mutants.mjs` | 83 programs, 0 differ from the prediction |
| `docs/reports/regression-L1-3-concepts-r2.py` | 499 checks, 0 unexpected failures, 11 content findings, exit 1 (a few minutes; `--fast` for a quicker pass) |

No playthrough: content is unchanged.

## Fix pass

Opus fixer, branch `fix14-regression-1-3-r2` from `35305c0`. No key, slip value, tolerance or hidden test changed; no code widget touched, so no `mutants` entry added.

1. fixed | SciPy: $P(T_{34} \ge 0.30) = 0.383$, $2P(T_{34} \ge 0.30) = 0.766$; three in four is the two-sided tail, now worded "this far from zero, above or below" as in `l6` s9.
2. fixed differently | `bins.width` is 0.05, so "width of one bar" gives 0.05; 0.011 is the key 0.11 over ten, so the `why` now names a slipped decimal place; $0.5 \pm 3 \times 0.011$ = 0.467 to 0.533 keeps the second sentence.
3. fixed differently | The table and the hints print coef 3.8492 and `std err` 1.301: $3.8492/1.301 = 2.9586$ gives 2.959, so $t$ keeps 1.301 (matching the accept line); the interval needs the unrounded 1.3007 (screen 8) and $t_{0.975,58} = 2.0017$: $3.8492 \pm 2.6036$ = 1.2456 to 6.4528, now said to use the unrounded error.
4. fixed | $0.9314/3 = 0.310467$, $0.0686/56 = 0.001225$, $0.31047/0.001225 = 253.44$.
5. fixed | $0.25/3 = 0.083333$; $0.08333/0.01875 = 4.4443$, printed 4.444.
6. fixed | `elimination/l11-squashed` ("Zero determinant, squashed space", course name "Elimination and Rank") says "The condition number measures closeness to singular"; no `eigen` file names the condition number.
7. fixed | The split needs only $\sum(\hat y_i - \bar y)e_i = 0$; the flat line at $\bar y$ has $\hat y_i - \bar y = 0$ for every $i$, so SSR = 0 and SSE = SST exactly; "for most other lines" is true.
8. fixed | Slope variance factor $1 + 2\sum_j \rho_x(j)\rho_e(j)$ with $\rho_e(j) = 1 - j/21$: 21-day signal 14.02 (3.74 on $t$), $\rho_x = 1$ gives 21 (4.58), 252-day signal $\rho_x = 1 - j/252$ gives 20.42 (4.52); $41/3.7^2 = 2.99$, $41/21 = 1.95$; script MC9 simulates 4.22. Rubric now "3 to 5 times".
9. fixed | `course.json`: level 1 ends at `l4-reading-residuals`, `l5-how-sure` (standard error) opens level 2.
10. fixed differently | Defines $\hat\rho$ as the correlation of each residual with the one before; the closing caveat reads "correlation at longer lags alone can leave $d$ near 2" rather than "says nothing about longer lags", since $d = 2(1 - \hat\rho_1) - (e_1^2 + e_n^2)/\sum e_t^2$ uses lag 1 only, yet persistent series show at lag 1 too (Wooldridge 12.2).
11. fixed | White (1980): the HC0 estimator and $s^2(\mathbf{X}^T\mathbf{X})^{-1}$ are different functions of the data that both estimate $\sigma^2(\mathbf{X}^T\mathbf{X})^{-1}$ under constant variance; only the population sandwich reduces.
12. fixed | `l4` s0 key "Negative at both ends, positive in the middle" is the arch and its `why` calls plus, minus, plus the arch upside down; `review-1` item 7 calls it a U. All four strings now say U.
13. fixed | `np.linalg.inv(X.T @ X)` in the solutions of `l12` s9, homework 2 item 5 and homework 3 item 4, for the standard-error diagonal; the narrower rule (do not invert to solve a system) is what `l9` s4 teaches.

Validator `[shown-arithmetic]` on regression files after the fix: none (whole content 6,439 warnings, 3 fewer than the audit's 6,442).

Gates: validator 0 errors; voice scan 35 on the 11 changed files 0 over, 0 over three sentences; concepts script 499 checks, 0 unexpected failures, 0 content findings, exit 0; mutants script 83 programs, 0 differ; `run-number-scripts --only regression` 4 of 4 passed; playthrough desktop and `--mobile` green for the 11 changed files (`problems-1` via `--problems`); `grade-all --file` and `--code` 0 failures on all 11.

## Fix-pass read (round 2 fix)

Reader: the round 3 auditor, after its own blind findings were committed (`e083980`). Read: `git diff 35305c0..e7ebe63 -- app/content/courses/regression/`, 11 files, 17 changed lines, every new or changed content string as a ledger row with the verdicts and basis of the auditor brief. The new text had also been read blind, in place, as part of round 3.

Result: 23 rows, correct 23, wrong 0, imprecise 0, misleading 0, unverified 0. No `wrong` to count with round 3.

| Fix | New or changed strings | Verdict | Basis |
|---|---|---|---|
| 1 | `l8` s6 `feedback.byKey.skill`: "would land this far from zero, above or below, three times in four" | correct | $2P(T_{34} \ge 0.30) = 0.766$; the two-sided tail is now read as two-sided |
| 2 | `l5` s2 option 0.011 `why`: "You slipped a decimal place: 0.011 is ten times too small." | correct | key 0.11 over ten; $0.5 \pm 3 \times 0.011$ is 0.467 to 0.533, the kept second sentence |
| 3 | `l7` s1 explain: "$t = 3.8492 / 1.301 = 2.959$"; "With the unrounded standard error, the interval is $3.8492 \pm 2.0017 \times 1.3007$, from 1.246 to 6.453" (2 rows) | correct | $3.8492/1.301 = 2.9586$; $2.0017 \times 1.3007 = 2.6036$, ends 1.2456 and 6.4528; statsmodels on the lesson data gives `bse` 1.3007 and $t_{0.975,58} = 2.0017$ |
| 4 | homework 2 item 4 explain: "$0.31047/0.001225 = 253.4$" | correct | $0.9314/3 = 0.310467$; $0.31047/0.001225 = 253.44$ |
| 5 | `l12` quiz 2 explain: "$\frac{0.08333}{0.01875} = 4.444$" | correct | $0.08333/0.01875 = 4.4443$ |
| 6 | `l10` s4 prose: "*Zero determinant, squashed space* (Elimination and Rank) used it to measure how close a matrix is to singular." | correct | `elimination/course.json` names the course and `l11-squashed` by that title; the lesson says the condition number measures closeness to singular |
| 7 | `l3` s2 explain: "For most other lines the cross term is not 0, so the parts do not add up." | correct | the split needs $\sum(\hat y_i - \bar y)e_i = 0$, one condition on $(a, b)$: it holds on a curve through the least squares line and the flat line at $\bar y$, and fails elsewhere (round 3 script: $0.2 + 1.0x$ has cross term 0.3) |
| 8 | homework 3 item 8 model, part (c): the signals are persistent, "12-month momentum barely changes from one day to the next"; "Were the signals 21-day windows as well ... $\approx 3.7$"; "For signals this slow the factor is nearer $\sqrt{21} \approx 4.6$"; "$41/3.7^2 \approx 3$ at most, and nearer $41/21 \approx 2$" (4 rows); rubric band "about 3 to 5 times" (1 row) | correct | inflation $1 + 2\sum_j \rho_x(j)\rho_e(j)$ with $\rho_e(j) = 1 - j/21$ (Hansen and Hodrick 1980): 14.02 for a 21-day signal (3.74 on $t$), 21 for $\rho_x = 1$ (4.58); round 3 Monte Carlo with an AR(0.995) signal: 4.59; $41/13.69 = 2.99$, $41/21 = 1.95$, and the 5% point of $F_{2,\infty}$ is 3.0, so "perhaps significant, perhaps not" is fair |
| 9 | `l3` quiz 3 explain: "which comes in level 2" | correct | `course.json`: `l5-how-sure` opens level 2 |
| 10 | `l11` s3 prose: "Here $\hat\rho$ is the correlation of each residual with the one before."; "Independent residuals give $d$ near 2 and persistent ones give $d$ near 0."; "It sees neighbours only: correlation at longer lags alone can leave $d$ near 2." (3 rows) | correct | Wooldridge eq. 12.38; round 3 Monte Carlo: AR(1) with $\rho = 0.6$ gives $d = 0.80$; a series correlated 0.6 at lag 2 and 0 at lag 1 gives $d = 2.01$ |
| 11 | `l11` summary formula note: "With constant variance it estimates the same matrix as $s^2(\mathbf{X}^T\mathbf{X})^{-1}$." | correct | White (1980); round 3 Monte Carlo at $n = 100$: mean slope variance 0.0099 (sandwich) and 0.0103 (usual) against the true 0.0102, while the two differ by more than 5% in a typical sample |
| 12 | problems 1 item 4 part 5: "U" in `feedback.correct`, `explain.text` and two `why` lines (4 rows) | correct | residuals $+3.0, -1.2, -3.4, -1.6, +3.2$: positive ends, negative middle; `l4` s0 keeps "arch" for negative ends and `review-1` item 7 calls this shape a U |
| 13 | `l9` summary formula note: "Solve with `np.linalg.solve`. Form the inverse only when you need its entries, as for standard errors." | correct | `l9` s4 teaches solve for the system; `l12` s9 and homework 2 and 3 take the diagonal of $s^2(\mathbf{X}^T\mathbf{X})^{-1}$ |

Each row has a check in `docs/reports/regression-L1-3-concepts-r3.py` (the eleven "fix read" checks, plus the round 3 checks of the same screens); all pass. No key, slip value, tolerance or hidden test changed in this fix, which `git diff` confirms.

One note for the fixer of round 3, not a fault of the fix text: fix 1 made `l8` s6 consistent on the two-sided reading. The same screen's correct option prints the interval as "about $-1.4$ to $1.9$", which round 2 noted and left; round 3 raises it as its finding 3, with two other printed figures of lesson 8 (s1 and s4).

