# Concept audit, round 2 (blind): Stationarity and ARMA, levels 1 to 3

Auditor: Fable, blind (no earlier review, audit, ledger, author report or inbox of this course opened before the ledger and findings below were written and committed). Audit session 15, 1 December 2026.

Blind commit: `997c7b9` (`claude/concept-audit-session-15-bo9h7d`), branch `audit-s15-arma-r2`.

## Files read

All 21 content files of `app/content/courses/arma/` (Stage 2, full ledger): lessons `l1` to `l12`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`; `course.json` for the level map. The course has no fluency files. Every prose, question, option, why, hint, feedback line, explain, accept line, key, slip value, hidden test, model answer and rubric line was read. Embedded canvas data were loaded and recomputed, not read by eye.

## Sources

- Hamilton, *Time Series Analysis* (1994): ch. 3 (stationary ARMA processes, sections 3.2 to 3.5, invertibility 3.7), ch. 4 (forecasting, section 4.2; partial autocorrelation 4.8), ch. 5 (estimation, section 5.2), ch. 15 (trends, sections 15.1 to 15.3), ch. 17 (Dickey-Fuller, sections 17.4 and 17.7, Table B.6), ch. 19 (cointegration, section 19.2).
- Brockwell and Davis, *Introduction to Time Series and Forecasting*: sections 1.4 to 1.6 (stationarity, sample ACF), 2.4 (Bartlett's formula), 3.2 (ACF and PACF of ARMA), 5.1 and 5.5 (estimation, order selection).
- Box, Jenkins and Reinsel, *Time Series Analysis*: ch. 3, ch. 6 to 8 (identification, Table 6.1; diagnostic checking), section 9.1.
- Tsay, *Analysis of Financial Time Series*: ch. 2 (sections 2.2 to 2.6), ch. 3 (section 3.1).
- Casella and Berger, *Statistical Inference*: section 5.2 (sample variance), section 8.3 (tests, p-values).
- Papers: Dickey and Fuller (1979); Said and Dickey (1984); MacKinnon (1994, 2010); Kwiatkowski, Phillips, Schmidt and Shin (1992); Box and Pierce (1970); Ljung and Box (1978); Kendall (1954); Roll (1984); Nelson and Kang (1981); Engle and Granger (1987); Bollerslev (1986); Hansen and Hodrick (1980); Jegadeesh and Titman (1993); Cont (2001); Akaike (1974); Schwarz (1978); Burnham and Anderson, *Model Selection and Multimodel Inference*, section 2.6.
- statsmodels 0.15.0 (`adfuller`, `kpss`, `acf`, `pacf`, `acorr_ljungbox`, `ARIMA`, `mackinnonp`, `mackinnoncrit`) as the reference for printed output; Pyodide 0.27.7 through `grade-all --code` for the hidden tests.

## Ledger and script

- Ledger: `docs/reports/audit-arma-1-3-r2-ledger.md`, 1,293 rows: 1,277 correct, 4 wrong, 11 imprecise (finding 6 spans two rows), 1 misleading, 0 unverified. One row per claim group of every screen, quiz item, review item, homework item and problem part (prose and question; widget with key, accept, every wrong option, slip and hidden test; hints; feedback lines; explain; model and rubric).
- Script: `docs/reports/arma-L1-3-concepts-r2.py`, 538 checks, 14 failing (each a finding below; finding 7 is a source claim with no script check). Every check reads the JSON. It recomputes printed figures at their printed precision from the items' own inputs (seeded generators exec'd from the widgets' preludes; embedded canvas data), runs 24 Monte Carlo checks on fresh fixed seeds, checks 17 course pointers against the named lessons, and runs 52 named wrong programs through the hidden tests with the page's compare rules.

## Verdict

| Severity | Serious | Minor | Total |
|---|---|---|---|
| wrong | 0 | 4 | 4 |
| imprecise | 0 | 10 | 10 |
| misleading | 0 | 1 | 1 |
| Total | 0 | 15 | 15 |

No definition, theorem, method or graded key is wrong. All four `wrong` are printed figures false at their printed precision (three numbers and one count). None comes from the round 1 fix text. The fix-pass read below finds 0 `wrong`; one `misleading` (finding 14) sits on code the round 1 fix changed. The course does not meet the convergence rule on this round (4 new `wrong` on the strict count, against at most 1).

## What was checked

- Every graded number and slip value, recomputed from the mistake its feedback line names (numeric keys, table cells, drag targets, all `wrong[]` values of lessons, reviews, homework and problem sets).
- Every printed figure, at its printed precision, from the item's own printed inputs or its seeded data: 12 lessons' tables, captions and bars against `make_price`, `make_ar1`, `make_walk`, `make_wn`, `make_arma`, `make_volume`, `make_pair` and `simulate_garch`; statsmodels 0.15 output for every ADF, KPSS, ACF, PACF, Ljung-Box and ARIMA figure.
- Monte Carlo on fresh seeds: Dickey-Fuller size at −2.86 and at −1.645 (250, 120 and 360 days); power at φ = 0.98, 0.96, 0.933 and the hourly 0.990; "1,000 days raise that to 85%"; "80% at about 270 days"; the no-constant test; significance of a time trend on a walk; Bartlett's sd for an AR(1); size of Ljung-Box and the bar-by-bar alarm rate; the m − p − q rule (size on 9 against 10 degrees of freedom); bias and sd of the least-squares φ at 100 and 500 days; likelihood against moments for an MA(1); out-of-sample ARMA(1, 1) against ARMA(2, 2) on 160 fresh seeds; coverage of the forecast interval with estimated parameters; coverage at φ = 0.95, 60 days, h = 10; φ-hat below 1 on a walk; the Roll model; the ARMA(1, 1) forecast error variance; the satellite signal-plus-noise ACF; the problem set's screen shares.
- Definitions and conditions: weak and strict stationarity, white noise (weak and strict), I(d), the three Dickey-Fuller cases and their critical values, the KPSS null, Ljung-Box degrees of freedom on raw data and on residuals, AR(1) and MA(1) moments, invertibility, the ARMA(1, 1) ACF, AIC and BIC parameter counts as statsmodels counts them, forecast error variances and their limits, the half-life and its Ornstein-Uhlenbeck reading.
- Conventions: log returns, sample sd with ddof = 1, one denominator in the ACF, `const` as the mean in `ARIMA`, 1.96 against statsmodels' 1.959964, one-sided Dickey-Fuller rejection.
- Code widgets: 45 Python widgets pass under Pyodide (`grade-all --code`, 0 failures). The course has no `byKey["test-N"]` line, so there is none to replay; 52 named wrong programs were run instead, and 51 fail a hidden test. The round 1 test 8 of `l5` screen 7 is first failed by the positive-bars-only program, as intended.

## Fix-pass read (round 1 fix)

Range `cf02e50..4771ae7`, content strings of `app/content/courses/arma/` only. Every new or changed sentence is a row. Sites count screens from 1 as the learner sees them: `s8` is `screens[7]`.

| Site | Claim | Verdict | Basis |
|---|---|---|---|
| l1 s8 explain | A spread that jumps and stays high is not stationary; clustering around one fixed long-run variance (GARCH) is still weakly stationary | correct | Bollerslev (1986), Theorem 1: finite constant unconditional variance when α + β < 1 |
| l1 quiz q-regime explain | A lasting tripled spread breaks stationarity; a GARCH process is weakly stationary though its conditional variance changes daily | correct | same |
| l2 s10 option and explain | "Daily independent noise with mean 2 and sd 1"; "This noise keeps all three promises" | correct | Brockwell and Davis, section 1.4 |
| l2 s11 feedback | sd jumps from 0.60% to 1.96%, "a factor of more than 3" | correct | plotted halves 0.603 and 1.955, ratio 3.24 (script) |
| l2 s11 explain | Rolling sd triples "and stays there"; GARCH long-run variance fixed, so weakly stationary | correct | Bollerslev (1986) |
| l2 quiz q-white-noise prose | "independent draws from one distribution" | correct | makes the series iid, so strictly and weakly stationary |
| l3 s2 table, accept, hint | standard error 0.01932; −0.0976/0.01932 = −5.05 | correct | recomputed 0.019324 and −5.0522 (script) |
| l3 s5 prose | "MacKinnon (1994, 2010) refined them, and statsmodels uses his values" | correct | statsmodels `adfuller`: p-values MacKinnon (1994), critical values MacKinnon (2010) |
| l4 s8 hint, explain | Not rejecting "leaves a stochastic trend in play"; "cannot be ruled out, and differencing is the safe fix" | correct | non-rejection is not proof; Hamilton section 17.7 |
| l4 s11 prose | The smallest d whose difference is stationary is the order | correct | Hamilton section 15.1 |
| l5 s6 hint | 1.96 × 0.04472 = 0.0877 | correct | 0.08765 |
| l5 s7 test 8, `how` | `lags_outside_band(make_ar1(-0.6, 500, 7), 4)` is `[1, 2, 3, 4]`; "one series has negative bars" | correct | solution passes under Pyodide; the positive-bars-only program first fails test 8 (script) |
| l5 s8 hint, explain | "A walk has no fixed variance and no level it returns to" | correct | Var = tσ²; a driftless walk has constant mean, so the old "no fixed mean" was the error |
| l6 s12 prose | On ARMA(p, q) residuals Q(m) has m − p − q degrees of freedom: 10 for model 1, 9 for model 2 | correct | Box and Pierce (1970), Ljung and Box (1978); p = 0.32 is χ²₉; Monte Carlo size 5.1% on 9 df against 3.3% on 10 (script) |
| l6 s12 option none | "`model_df` = p + q to allow for the fitted coefficients" | correct | statsmodels `acorr_ljungbox` docs |
| l7 s2 explain | Bid-ask bounce differs from a negative-φ AR(1): one negative bar at lag 1, then nothing | correct | Roll (1984): the changes are an MA(1) |
| l7 s5 explain | Drop 20 days and the slopes agree to 2 places, 0.633 and 0.632 | correct | recomputed 0.6330 and 0.6320 (script) |
| l7 s9 explain | At φ = 1 the solve divides by 0; with drift the mean moves, without it the variance tσ² never settles | correct | Hamilton section 15.1 |
| l7 s11 prose | Jegadeesh and Titman: past winners keep beating past losers; own-return autocorrelation "would be" one simple source | correct | Jegadeesh and Titman (1993); hedged as a supposition |
| l8 s3 hint | 0.6314² = 0.399 | correct | 0.39867 |
| l8 s8 prose | Q(10) = 12.80, p = 0.17 on 10 − 1 = 9 degrees of freedom | correct | recomputed 12.796 and 0.172 (script) |
| l9 s9 explain | MA(1) residuals pass, p = 0.78 on 9 degrees of freedom | correct | recomputed 0.775 (script) |
| l10 s7 explain | Q = 3.6617, p = 0.8863 on 10 − 2 = 8 degrees of freedom | correct | recomputed (script) |
| l11 s7 accept, hint, feedback, explain | 1.96√(0.9683/(1 − 0.7764²)) = 3.060; 0.9683/(1 − 0.6028) = 2.4378 | correct | 3.06023 and 2.43781 |
| l11 s8 accept | 1.96√(0.9611(1 + 0.6186²)) = 2.259 | correct | 2.25943 |
| l12 s3 hint, explain | ln 0.5 = −0.69315, ln 0.8 = −0.22314, ratio 3.106 | correct | 3.10628 |
| l12 s6 key, accept, feedback, explain | 13.30 days from the printed b = −0.0508 | correct | ln 0.5/ln 0.9492 = 13.295; the band ±0.02 also takes the unrounded 13.288 |
| l12 s8 prose, canvas, feedback, explain | φ runs from 0.9298 to 0.9686; upper end 21.73 days; 9.52 to 21.73 | correct | 0.929796, 0.968604; 9.523 and 21.727 from the printed ends. The explain canvas point `l` still sits at x = 0.9297 (a coordinate, not a printed claim) |
| l12 s9 prose, explain | b = −0.00506, φ-hat = 0.99494, 137 days | correct | recomputed −0.0050576 and 136.7 (script) |
| review-1 r-telescope explain | 0.18232 − 0.10536 = 0.07696, or 0.0770 to 4 places | correct | ln 1.08 = 0.076961 |
| review-1 r-ct option A | Failing both "leaves a stochastic trend in play" | correct | as l4 s8 |
| homework-2 h-moments explain | At \|φ\| ≥ 1 the variance denominator is zero or negative; at φ = 1 the mean's is zero as well | correct | with shocks independent of the past, as lesson 7 assumes, no stationary solution exists (Brockwell and Davis, section 3.1) |
| homework-3 h-coverage explain | Test seeds give 0.95 and 0.62; about 0.8 over 1,600 fresh seeds; 40-run shares scatter by about ±0.07 | correct | 0.82 on 480 fresh seeds with the model solution; binomial sd 0.06 (script) |
| homework-3 h-fit-forecast starter, solution, generic | ADF on `x[:n_train]`, not on the whole series | correct as text; **misleading** as graded | the solution is right, but no hidden test tells it from the old `adfuller(x)`: finding 14 |

Fix-pass count for this round: 0 wrong, 0 imprecise, 1 misleading (finding 14).

## Findings

1. `l1-returns-not-prices.json` | `screens[0].explain.text` | imprecise, minor | "The daily return's sd was 1.19% in training and 1.29% in 2023." The 1.29 is the divide-by-n sd. The lesson's own sd, two screens later, is the sample sd with ddof = 1. | The 175 returns of 2023 from `make_price(12)` have sd 1.2978% with ddof = 1 and 1.2941% with ddof = 0; training is 1.1897% either way at 2 places (script). Casella and Berger, section 5.2. | Replace the sentence with: "The daily return's sample sd was 1.19% in training and 1.30% in 2023."

2. `l1-returns-not-prices.json` | `screens[0].hints[2].text` | wrong, minor | "The 2023 prices are all above £218." Two 2023 closes are not. | Minimum 2023 close £217.58; 2 of 175 closes are at or below £218 (script). The explain's "above £217.58" is right. | "Training prices stay between £99 and £161. The 2023 prices are all above £217. The returns stay in about ±3% throughout."

3. `l1-returns-not-prices.json` | `screens[7].hints[2].text` | wrong, minor | "their spread jumps from about 0.7% to 2.2%." The plotted second half has sd 2.1%. | Sample sd of the plotted returns: 0.747% for days 1 to 250 and 2.114% for days 251 to 500 (script). Exact value to 1 place: 2.1%. | "The bond has a fixed centre, par. The returns keep a mean near 0, but their spread jumps from about 0.7% to 2.1%."

4. `l1-returns-not-prices.json` | `screens[11].prose` | imprecise, minor | "Every model on a desk, from a factor regression to a GARCH, is fitted to returns." The same screen's explain, lesson 4's spread and lesson 8's order flow are models of levels. | An "every" claim that the course itself contradicts: `l4` screen 12 keeps a cointegrating spread in levels; `l10` screen 12 models log volume. | "Most models on a desk, from a factor regression to a GARCH, are fitted to returns." The rest of the prose is unchanged.

5. `l2-what-stays-the-same.json` | `screens[10].feedback.byKey.fit` | imprecise, minor | "That is how the calm-year model reached 2020 unchanged." The item names no year; 2020 belongs to lesson 1's quiz. | The prose says only "a calm year" and "a stormy one" (script check on the two strings). | "You fitted before checking. That is how the calm-year model reached the stormy year unchanged."

6. `l4-differencing.json` | `screens[9].widget.options[0].text` and `screens[9].explain.text` | imprecise, minor | "Differencing a stationary series adds a negative lag-1 correlation" is stated as a rule. It holds for an AR(1), white noise or an MA(1), not for every stationary series. | For stationary x the differences have ρ₁ = (2ρ₁ˣ − 1 − ρ₂ˣ)/(2(1 − ρ₁ˣ)). The stationary AR(2) x = 1.5x₋₁ − 0.6x₋₂ + ε gives +0.550 (simulated +0.556, script). What is general is that the autocorrelations of the differences sum to −½, because their long-run variance is zero (Hamilton, section 15.3, on over-differencing). | Option text: "Differencing this stationary AR(1) adds a negative lag-1 correlation and throws away its level, which was already modellable". Explain, first sentence: "For a series that is already I(0), the right $d$ is 0: differencing this AR(1) adds a spurious negative correlation, and any stationary series loses its level."

7. `l5-own-past.json` | `screens[10].prose` | imprecise, minor | "A stylised fact (Tsay, chapter 2): the daily returns of a broad index have lag-1 autocorrelation close to 0." The source named does not say this. | Tsay, chapter 2, Example 2.1 reports significant serial correlation in a value-weighted index's returns and discusses why index returns show it (section 2.2). The stylised fact of no linear autocorrelation is Cont (2001), fact 1. Basis is my recollection of both texts; the fixer must confirm against the books. No script check. | "A stylised fact (Cont, 2001): the daily returns of a liquid index show almost no linear autocorrelation." The rest of the prose is unchanged.

8. `l6-pure-noise.json` | `screens[7].prose` | imprecise, minor | "The colleague's bar-by-bar reading raises an alarm on 64% of noise samples at 20 lags." The 64% is the model of independent bars at exactly 5% each; the rate on 500-day noise is lower. | Simulation, 40,000 samples of 500 days: at least one of 20 bars outside ±1.96/√n in 61.6% (se 0.24), mean count 0.959. Under white noise Var(ρ̂ₖ) = (n − k)/(n(n + 2)) < 1/n, so each bar strays a little under 5% of the time. | "The colleague's bar-by-bar reading raises an alarm on about 60% of noise samples at 20 lags. Ljung-Box promises 5%." Screen 2's 64%, computed under its stated assumptions, can stay.

9. `l8-partial.json` | `screens[4].widget.options[2].why` | wrong, minor | "Lag 11 at −0.107 is one stray bar after nine inside the band." Eight bars are inside. | PACF of `make_arma([0.5, 0.3], [], 500, 11)`: lags 1 and 2 outside, lags 3 to 10 inside (8 bars), lag 11 outside (script). The same line's "lags 3 to 10" is right. | "Lag 11 at −0.107 is one stray bar after eight inside the band. A real AR(11) would not leave lags 3 to 10 empty."

10. `l9-shocks-that-linger.json` | `screens[2].explain.text` | imprecise, minor | "The sample variance of the 500 days is 1.3513." That is the divide-by-n variance; the course's sample sd is ddof = 1. | `make_arma([], [0.6], 500, 21)`: 1.3540 with ddof = 1, 1.3513 with ddof = 0 (script). Casella and Berger, section 5.2. | "The sample variance of the 500 days is 1.3540."

11. `l10-combining.json` | `screens[8].explain.text` | imprecise, minor | The trap presents the out-of-sample reversal as what happens when a model is chosen in sample. It is likely, not reliable, and the item gives no fresh-seed rate. | On 160 fresh seeds of the same ARMA(1, 1), fitted on 400 days and scored on the last 100, ARMA(1, 1) beats ARMA(2, 2) on 64% of seeds; mean gap 0.0057, sd of the gap 0.021 (script). Seed 32's gap of 0.0122 is inside that noise. Ruling of session 14: a keyed claim about a model's effect on a data panel states its fresh-seed range. | First sentence of the explain: "In sample ARMA(2, 2) led by 0.0281; out of sample it trails by 0.0122, and on 160 fresh seeds the smaller model wins about two times in three."

12. `l11-forecast-intervals.json` | `screens[2].explain.text` | wrong, minor | "The gap … 0.1315 shrinks to $0.2822$ of itself in 5 days." From the printed φ-hat it is 0.2821. | 0.7764⁵ = 0.282116 (script). 0.2822 comes from the unrounded 0.776423. The same screen's feedback gives 0.28 and its key −0.0560; both stand. | "The gap $x_n - \hat\mu = 0.1315$ shrinks to $0.2821$ of itself in 5 days, so the forecast is −0.0560."

13. `l12-half-life.json` | `quiz[0].explain.text` | imprecise, minor | "$|x_t| \approx 0.6|x_{t-1}|$ on average." For a stationary series the average size does not shrink at all; only the expected value given today does. | Simulation of the stationary AR(1) with φ = −0.6: E|x_t|/E|x_{t−1}| = 1.00 (script). The half-life times E[x_{t+h} | x_t] = φʰxₜ (Hamilton, section 4.2). | "The expected value a day later is $-0.6$ times today's gap, so its size halves in $\ln 0.5/\ln 0.6 = 1.357$ days, while the sign alternates."

14. `homework-3.json` | `items[6].widget.tests` | misleading, minor | The round 1 fix made the solution test for a unit root on the training days only, but no hidden test tells that from the old whole-series test. A learner who writes `adfuller(x)`, a look-ahead, passes all 8 tests and is told the pipeline is right. | Script mutant "ADF on the whole series": passes every hidden test. With statsmodels 0.15, `make_ar1(0.95, 500, 14)` has ADF p = 0.166 on its first 300 days and 0.001 on all 500: the model solution raises `ValueError`, the look-ahead program returns order (1, 0), the starter returns a dict and fails. | Add the hidden test `{"call": "fit_and_forecast(make_ar1(0.95, 500, 14), 1, 1, 10, 300)", "expect": "ValueError", "compare": "raises"}` and, in `how`, change "8 hidden tests" to "9 hidden tests" and add: "One slow AR(1) rejects a unit root on all 500 days but not on its first 300, so it must raise `ValueError`." The fixer confirms the test under Pyodide (model passes, starter fails, look-ahead program fails) and inside the 60 s budget.

15. `homework-3.json` | `items[5].explain.text` | imprecise, minor | `half_life_report` reads `adfuller`'s ordinary p-value, and its first test feeds it the residual of a fitted regression. On such a residual that p-value is too small. The item does not say so; item 8's model answer does, in a bracket. | On the residual of one unrelated walk regressed on another (1,000 days, 20,000 pairs), the ordinary 5% Dickey-Fuller point rejects 14.9% of the time (script). Engle and Granger (1987); Hamilton, section 19.2; MacKinnon (2010), N = 2. The verdict on the lesson's pair is unaffected (t = −5.13, beyond the Engle-Granger 1% point). | Add a third sentence to the explain: "For a spread built with an estimated hedge ratio, as here, the ordinary ADF p-value is too small: use the Engle-Granger test of the Cointegration course."

## Overlap with earlier reads

Read after the blind commit `d7dcd54`: `docs/reviews/review-arma.md` (35 findings), `docs/reviews/review-problems-arma-1-3.md` (16), `docs/reviews/review-delta-af-arma.md` (3) and the round 1 audit `docs/reviews/audit-arma-1-3.md` (21 findings, 9 wrong, with its fix pass). Every earlier finding is marked fixed before `997c7b9`, so none could recur as such.

| | Count |
|---|---|
| Conceptual findings by this audit only | 15 (4 wrong, 10 imprecise, 1 misleading) |
| Conceptual findings by earlier reads only | 45 (review-arma 1 to 20 and 35; review-problems 1 and 2; delta 3; round 1 audit 1 to 21) |
| By both (same defect at the same site) | 0 |

All 15 findings are new on the strict count, so all 4 `wrong` are new. Three of them touch ground an earlier read covered:

- Finding 6 (`l4` `screens[9]`) is in the sentence that review-arma's finding 1 supplied as its fix ("Differencing a stationary series adds a negative lag-1 correlation"). That fix removed a false variance claim and put a rule in its place that holds for the screen's AR(1) only. A defect written by an earlier fix.
- Finding 14 (`homework-3` `items[6]`) is at the site of the round 1 audit's finding 20. Round 1 found the look-ahead in the solution; its fix corrected the solution and added no test. The fix pass's own script records the old program "as passing the tests", but no read raised that as a defect.
- Findings 2, 3, 9 and 12 are the class of the round 1 audit's findings 6, 7, 8, 12 and 15 to 17 (a printed figure false at its printed precision) at four other sites. Round 1 did not flag these four: two hints, one option `why` and one explain line.

Miss rate of the earlier reads on what this round found: 15 of 15. The four `wrong` are all small printed figures, which supports the inbox ask for a report of figures that no number script asserts.

## Gates

No content was edited. All commands ran at `d7dcd54` (content identical to `997c7b9`).

| Gate | Result |
|---|---|
| `node tools/validate.mjs` | 0 errors, 6,501 warnings (`content/manifest.json` restored, not committed) |
| `node tools/run-number-scripts.mjs --only arma` | 8 of 516 scripts, 8 passed, 0 new failures |
| `docs/reports/arma-L1-3-concepts-r2.py` (this round) | exit 1: 538 checks, 14 failed, one per scripted finding (1 to 6, 8 to 15); about 2 minutes |
| `docs/reports/arma-L1-3-concepts.py` (round 1), default | exit 0: 248 checks, 0 failed |
| `docs/reports/arma-L1-3-concepts.py` (round 1), `--full` | exit 0: 272 checks, 0 failed |
| `node tools/grade-all.mjs --code --file …` on the 15 files with code widgets (l1 to l12, homework-1 to homework-3), Pyodide 0.27.7 | exit 0: 45 Python code widgets run, 0 failures; 140 other widgets checked, 0 failures |
| voice scan, 35 words, course folder | 0 over 35 words, 0 explanations over three sentences |
| playthrough | not run: no content file changed |

Inbox: 2 bullets appended blind under "Raised later (audit arma r2):".

## Fix pass

Opus fixer, branch `fix-s15-arma-r2` from `6a52843`. Each basis below is my own: figures recomputed in the venv (statsmodels 0.15.0) on my own seeds where a simulation was needed, and code under Pyodide 0.27.7 (statsmodels 0.14.4) through the page grader.

1. fixed | True as stated (imprecise): the 175 returns of 2023 from `make_price(12)` have sd 1.2978% with ddof = 1 and 1.2941% with ddof = 0; the lesson's own convention (screen 3 starter) is ddof = 1. Auditor's text.
2. fixed | False as stated: the minimum 2023 close is £217.58; 2 of 175 closes are at or below £218. Now "all above £217".
3. fixed | False as stated: sample sd of the plotted returns is 0.7473% for days 1 to 250 and 2.1135% for days 251 to 500, so 2.1% at 1 place. Auditor's text.
4. fixed | The course itself keeps a stationary spread in levels (l1 screen 12 explain, l4 screen 12), so "every" is false. Auditor's text.
5. fixed | The item's prose names only "a calm year" and "a stormy one"; 2020 belongs to the quiz. Auditor's text.
6. fixed | Derivation: for stationary $x$, $\text{Cov}(\Delta x_t, \Delta x_{t-1}) = \gamma_0(2\rho_1 - 1 - \rho_2)$ and $\text{Var}(\Delta x_t) = 2\gamma_0(1 - \rho_1)$. An AR(1) gives $-(1 - \phi)/2 < 0$ (−0.25 here); the stationary AR(2) (1.5, −0.6), roots of modulus 1.29, gives $\rho_1 = 0.9375$, $\rho_2 = 0.80625$ and +0.550. Auditor's text for the option and the explain.
7. fixed differently | I could not check Tsay, chapter 2: no copy of the book here, and the hosts that might quote it are blocked from this session. Like the auditor's claim about Tsay, my own view of that chapter is from memory, so I do not rely on it. The new citation is a source I could check: Cont (2001), *Quantitative Finance* 1(2), 223 to 236, stylised fact 1, "absence of autocorrelations". I confirmed the bibliographic record on RePEc, and later papers quote the fact as "linear autocorrelations of asset returns are often insignificant, except for very small intraday time scales" (web search, 1 Dec 2026). Hamilton and Box, Jenkins and Reinsel do not state this stylised fact, so neither is cited. The wording follows Cont's statement about liquid assets rather than the auditor's "a liquid index": "A stylised fact (Cont, 2001): the linear autocorrelations of liquid assets' daily returns are usually insignificant."
8. fixed differently | True as stated (imprecise): 20,000 fresh 500-day noise samples (seed 424242) put at least one of 20 bars outside $\pm 1.96/\sqrt{n}$ in 62.1% (se 0.34); the r2 script's 40,000 give 61.6%. I printed "about 62%". The auditor's "about 60%" is 1.6 points from the simulated rate, outside the r2 script's own tolerance (3 se + 0.5 points). Screen 2's 64% under its stated binomial model stays.
9. fixed | False as stated: PACF of `make_arma([0.5, 0.3], [], 500, 11)` is outside the band at lags 1, 2 and 11 only (lag 11 −0.1073), so lags 3 to 10 are eight bars. Auditor's text.
10. fixed | True as stated (imprecise): `make_arma([], [0.6], 500, 21)` has variance 1.3540 with ddof = 1 and 1.3513 with ddof = 0; mean 0.0617 unchanged. Auditor's text.
11. fixed differently | Session 14 ruling on keyed panel claims. On 200 seeds of my own (8000 to 8199; fit on 400, score the last 100), ARMA(1, 1) beats ARMA(2, 2) out of sample on 63.0% of seeds, mean gap 0.0069 (sd 0.028). The r2 script's 160 seeds give 64%. Seed 32 itself has 1.1122 against 1.1244. The text drops the auditor's "160": "...trails by 0.0122, and on fresh seeds the smaller model wins about two times in three."
12. fixed | False as stated: $0.7764^5 = 0.282116$, so 0.2821; $-0.0931 + 0.1315 \times 0.2821 = -0.0560$ (key unchanged).
13. fixed differently (wording) | Hamilton, section 4.2: $E[x_{t+h} \mid x_t] = \phi^h x_t$, so the expected gap's size is $0.6^h|x_t|$ and halves at $\ln 0.5/\ln 0.6 = 1.3569$ days. A stationary simulation (400,000 days, φ = −0.6) gives $E|x_t|/E|x_{t-1}| = 1.0000$. Text: "The expected gap a day later is $-0.6$ times today's, so its size halves in ... days, while the sign alternates."
14. fixed differently (`how` wording) | Confirmed under Pyodide 0.27.7 (statsmodels 0.14.4) through `tools/code-runner.mjs`. The ADF p-value of `make_ar1(0.95, 500, 14)` is 0.1658 on its first 300 days and 0.0010 on all 500 (0.166 and 0.001 under 0.15). With hidden test 9 added (`fit_and_forecast(make_ar1(0.95, 500, 14), 1, 1, 10, 300)` raises `ValueError`): the model passes 9 of 9 (test 9 takes 13 ms); the starter fails, test 1 first and test 9 too; the look-ahead `adfuller(x)` program passes tests 1 to 8 and first fails test 9 (0.33 s, inside the 60 s budget). `how` now says 9 tests and adds "A slow AR(1) whose first 300 days do not reject a unit root must raise `ValueError` too, though all 500 days would." The file uses no `mutants`, so none was added. The round 1 script's mutant for this program now expects "fail" (it recorded "pass").
15. fixed | Engle and Granger (1987); MacKinnon (2010), N = 2 (5% point about −3.34 against −2.86). On 2,000 pairs of unrelated 1,000-day walks (my seed 31337), `adfuller`'s ordinary p-value on the regression residual is below 0.05 in 15.2% (se 0.8). Test 1 of the item feeds such a residual. Auditor's sentence, kept as the third sentence of the explain.

Printed figures found by the fixer, counted with round 2 (whole-course scan). I listed every printed number in a string that no concepts or number script names, and recomputed those by hand (about 70). I also evaluated every `expression = number` in every string from its printed inputs:

16. `l1-returns-not-prices` | `screens[0].hints[2].text` | wrong, minor (found by the fixer, counted with round 2) | "Training prices stay between £99 and £161" is a bound, and the training closes run from £98.82 to £161.42. Fixed: "between £98 and £162".
17. `l10-combining` | `screens[1].widget.options[1].why` | wrong, minor (found by the fixer, counted with round 2) | "$0.84^2 \approx 0.70$": from the printed 0.84 the square is 0.7056, which is 0.71 (0.70 holds only from the unrounded bar 0.8367). Fixed: "$0.84^2 \approx 0.71$"; it is still above the sample 0.605.
18. `problems-3` | `items[1].parts[3].explain.text` | wrong, minor (found by the fixer, counted with round 2) | "$\ln 0.225/\ln 0.82 = 7.51$": from the printed 0.225 the ratio is 7.5165, which is 7.52 (7.51 holds only from 0.05/0.222 = 0.225225). Fixed: "$\ln(0.05/0.222)/\ln 0.82 = 7.51$" (7.5114). The key, 9 months, is unchanged: $h - 1 > 7.51$ gives $h = 9$.

Fix-pass count: 18 findings, 13 fixed (10 of the audit's 15 and the fixer's 3), 5 fixed differently (7, 8, 11, 13, 14), 0 disputed. The strict count for round 2 is now 7 `wrong` (4 + 3), 10 imprecise and 1 misleading.

Keys and slips: none changed; the problems-3 key of 9 was recomputed twice (as the least $h$ with $0.222 \times 0.82^{h-1} < 0.05$, and from $\ln(0.05/0.222)/\ln 0.82 = 7.5114$). Tests added: `homework-3` `items[6]` hidden test 9, as above.

Checks. `arma-L1-3-concepts-r2.py` has five new checks. They cover the source of finding 7, the stated rate of finding 11 against the fresh-seed share, and findings 16 to 18; each reads the operands from the JSON. The finding 8 regex now accepts "about". `arma-L1-3-concepts.py`: the homework-3 look-ahead mutant now expects "fail". The number scripts asserted four old figures, which now read the new ones: `arma-L1-numbers.py` (hint bounds 98, 162 and 217; 2023 sd with ddof = 1) and `arma-L3-numbers.py` (l9 variance with ddof = 1; l11 $0.7764^5$ from the printed φ).

Gates:

| Gate | Result |
|---|---|
| `arma-L1-3-concepts-r2.py` | exit 0, 543 checks, 0 failed |
| `arma-L1-3-concepts.py` default | exit 0, 248 checks, 0 failed |
| `arma-L1-3-concepts.py --pyodide` | exit 0, 224 checks, 0 failed |
| `run-number-scripts --only arma` | 8 of 8 passed |
| validator | 0 errors |
| voice scan, 35 words | 0 over 35, 0 explanations over three sentences |
| `grade-all --code --file`, the 12 edited files | 0 failures (homework-3: 3 Python widgets) |
| playthrough of the 12 edited files, desktop and `--mobile` | all passed |

Inbox: one bullet, "Raised later (audit arma r2-fix)": extend the validator's `shown-arithmetic` rule to `\ln a/\ln b` and `\approx`, the two forms of findings 17 and 18.
