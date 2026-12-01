# Concept audit: validation L1 to L3, round 2 (blind)

Blind commit: 9e29f82. Auditor: Fable, with no sight of the earlier reviews, audits, ledgers, author reports or the inbox until the ledger, script and findings below were written and saved (first commit on `audit-s15-validation-r2`).

## Files read

All 22 content files of levels 1 to 3 in `app/content/courses/validation/`: lessons `l1-holding-back` to `l12-too-many-models`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`. The course has no fluency files. Stage 2 (topic 2.1), so the full ledger applies.

## Sources

- Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, ch. 7.2 (training, validation and test sets), 7.10 (cross-validation, the one-standard-error rule), 7.10.2 (the wrong and right way to do cross-validation), 3.4.1 (effective degrees of freedom of ridge).
- James, Witten, Hastie and Tibshirani, *An Introduction to Statistical Learning*, ch. 5.1.
- Bengio and Grandvalet (2004), "No unbiased estimator of the variance of k-fold cross-validation"; Bates, Hastie and Tibshirani (2021), "Cross-validation: what does it estimate and how well does it do it?".
- Cawley and Talbot (2010), "On over-fitting in model selection and subsequent selection bias in performance evaluation"; Varma and Simon (2006).
- López de Prado, *Advances in Financial Machine Learning*, ch. 7 (purging and embargo), ch. 11 to 14 (backtest overfitting); Bailey and López de Prado (2014), "The deflated Sharpe ratio"; Lo (2002), "The statistics of Sharpe ratios".
- Kaufman, Rosset and Perlich (2012), "Leakage in data mining".
- Brown, Goetzmann, Ibbotson and Ross (1992); Elton, Gruber and Blake (1996); Shumway (1997) on survivorship and delisting returns.
- Chow (1960); Greene, *Econometric Analysis*, ch. 6.4 (structural break).
- Casella and Berger, *Statistical Inference*, ch. 3 (hypergeometric) and ch. 5 (variance of a squared normal); David and Nagaraja, *Order Statistics*, ch. 4 (expected largest of N normals); Sheppard's formula for the sign agreement of a bivariate normal.
- Gelman and Loken (2013), "The garden of forking paths".
- scikit-learn 1.6.1 (`KFold`, `StratifiedKFold`, `TimeSeriesSplit`, `GridSearchCV`, `Pipeline`, `check_cv`), run natively.

## Ledger and script

- Ledger: `docs/reports/audit-validation-1-3-r2-ledger.md`, 3,853 rows: correct 3843, imprecise 6, misleading 2, unverified 1, wrong 1 (finding 1 holds two of the rows marked misleading).
- Script: `docs/reports/validation-L1-3-concepts-r2.py`, 182 checks, 9 failing (the eight findings; finding 3 has two checks). Every check reads the JSON. Monte Carlo, fixed seeds: sd of a test MSE (40,000 draws); LOO against 5-fold (6,000 datasets); fold sd against the noise of a CV mean (5,000 datasets); selection gaps on 40 fresh noise datasets for three searches; shuffled against ordered error on 16 lesson seeds and 40 fresh seeds; empty stratum (400,000 draws); correlated best of 40 (200,000); sign agreement (400,000); target encoding (200,000 and 300,000). Expected maxima are by quadrature. Lesson data are rebuilt from each widget's own `prelude`.
- Code widgets: 44 Python widgets under `grade-all --code --strict-feedback` (0 failures: every solution passes, every starter fails, every file mutant first fails its stated test). The course has no strand, so that tool does not check `byKey.test-N` lines against mutants here. The script therefore runs 19 wrong programs of its own, and one correct variant, through a native copy of the page harness. Four `byKey.test-N` lines stay unreached by any wrong program (see What was checked).

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 1 | 1 |
| imprecise | 0 | 6 | 6 |
| misleading | 0 | 1 | 1 |
| total | 0 | 8 | 8 |

One further row is `unverified` and is not a pass: the 0.45 bar for target encoding in `l10-scaling-with-future` `screens[5]` (see What was checked).

No definition, method, convention or graded key is wrong. Every graded number and every slip value was recomputed and matches.

## What was checked

First checks set by the task.

1. `l11-dead-companies` `quiz[1]` (`q-last-day`). The premise is honest and the key follows. As now stated, the 46th firm matches the average of the other 45 in every month but the last, so it changes nothing until then. In the last month it pulls the average down by $(0.5 + m)/46$, with $m$ the survivors' return that month: 1.1% on the panel. Built exactly so from `make_panel()`, the omission lifts 12 times the mean monthly return by 0.110 points and the compound annual return by 0.125 points. A learner reaches "about 0.1 point a year" under either reading of "annualised", and no other option is defensible: the "1 point" option is the one-month effect, not the annual one. The `explain` line's follow-on figure is finding 8.
2. `l6-walking-forward` `screens[7]` hidden test 6. It catches the mistake it is meant to catch. Its setup rebinds `TimeSeriesSplit` to `short_last_block(TimeSeriesSplit, 40)`, which gives test blocks of 136 rows nine times and then 40. The model solution joins the predictions and returns 1.6775, the expected value, for the right reason. A mean of fold MSEs returns 1.6897 (the short last block scores 1.8497), passes tests 1 to 5, where all blocks are equal, and first fails test 6. The file's own mutant does the same under `grade-all --code`. One defect remains: the swap works only on the global name, so correct code that does not call that name fails too. That is finding 1.

Also checked, beyond the key recomputations.

- Level 1: the sd formula $\sigma^2\sqrt{2/n}$ by simulation and the 0.035 resplit figure by the finite-population factor; `KFold`'s shuffled order for 20 rows; the 3% and 16% empty-fold chances; the leave-one-out table and the "percent or two" claim (ratio 0.985); the one-standard-error limit; that $\text{sd}/\sqrt{k}$ runs too small; all six bars of the selection-gap chart, rebuilt, and the "1%, 4% and 6%" claim on fresh seeds (0.7%, 3.7%, 5.6%); tie-breaking in `GridSearchCV`; what `cv=5` means for a regressor.
- Level 2: every figure of the volatility example (3.3135, 7.2578, 69%, 272, 22.4, 15.2, 7.10, 3.21, 3.50, 58.1%, 52.5%, 51.0%); the "always the same way" claim on 40 fresh seeds (smallest ratio 1.23); `TimeSeriesSplit` boundaries with `test_size` and `gap`; the purge rule against a brute-force overlap count ($h - 1$ rows each side, the count of shared daily returns); the 59-row feature reach; purged and unpurged scores for $h = 1, 5, 20$; the regime example's fold scores, slopes and logistic coefficients; the chi-square tail behind "less than once in 100".
- Level 3: the overlap hit-rate curve against $\tfrac12 + \arcsin(\rho)/\pi$; the 55.3% target-encoding figure; exact equality of least squares under either scaler, and the ridge and lasso claims about a scaled target; the 0.74 selection bar (seeds 1 to 20); every figure of the 60-firm panel; expected maxima for $N = 3$ to 100; the correlated-tries figure 0.39; Bonferroni bars 2.24, 2.87, 2.94, 3.02.
- Cross-course pointers resolve: "the testing course" (Hypothesis Testing, `l11-is-sharpe-real`, *Twenty tests, one false alarm*), "the probability course" (Conditional Probability, `l25-survivorship`, in the Probability topic), "financial ML, Lesson 11" (`l11-deflated-sharpe`).
- Unverified: `l10-scaling-with-future` `screens[5]` prints an inflation of 0.45 for target encoding, "a mean over 20 seeded datasets". No widget on the page builds those datasets, so the value could not be rebuilt blind. In a design of my own (noise labels, groups of two rows) the encoder fitted on all rows inflates CV $R^2$ by far more than 0.2, and scaling and PCA by under 0.02, so the direction and ranking hold (`l10.s5.qualitative`). The printed 0.45 needs a number script that names its generator and seeds. The lines that quote it (`review-3` `items[1]`, `homework-3` `items[8]` model answer) inherit this.
- `byKey.test-N` lines that no wrong program I could write reaches first: `l11-dead-companies` `screens[2]` test-7, `l12-too-many-models` `screens[2]` test-9, `homework-3` `items[9]` test-5 and test-9. Each states a true fact and names no particular mistake, so none is a finding under the session 14 ruling.

## Fix-pass read (round 1 fix)

Read: the content strings changed by `3a2742d..66d86ff` and by the later `d74bdb1`, 68 changed claims (mutant sources, new `byKey.error` lines in the standard wording and code text are covered by the gates, not listed). Verdicts: correct 61, imprecise 4 (findings 3, 4, 5 and 8), misleading 2 (finding 1), wrong 0 standing. One line the fix pass wrote was false while it stood: `problems-3` `items[0].parts[3].feedback.byKey.leaky` said "no test week is beyond 2.30 sds", and the largest is 2.3048. Commit `d74bdb1` restored 2.31 before this round's base, so it does not count in this round.

| site | claim | verdict | basis |
|---|---|---|---|
| homework-1 `items[0].feedback.byKey.test-1` | If test 1 stopped with an error, fit the search on `X_tr, y_tr` before predicting. If its numbers are off, check that only the final score uses `X_... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| homework-1 `items[1].explain.text` | Pairing on identical folds cancels only the fold-to-fold noise the two models share. For close settings that is nearly all of it ($\alpha = 1$ agai... | correct | paired sd 0.002 for 1 against 3, raw fold sd 0.029, 1 against 30 keeps 0.027 (h1.h2.explain) |
| homework-2 `items[3].explain.text` | The standard error is about 0.032, so 47% is 1.3 below the base rate: not a loss you could prove. But it is 0.11 below the earlier 58%, about 3 sta... | correct | (0.47 - 0.58)/(0.0316 x sqrt(1.25)) = -3.1 (h2.z) |
| homework-2 `items[3].feedback.correct` | About 1.3 below the base rate, and about 3 below its own earlier level. | correct | same: about 3 once the noise of the four earlier folds is counted |
| homework-2 `items[7].model` | **What is wrong.** 1. **Shuffled folds on autocorrelated data.** The features are moving averages, so neighbouring days look almost identical to th... | correct | "most shuffled test days have their yesterday or tomorrow in training": 96% have one (l5.s1.shares) |
| homework-2 `items[7].rubric[2].text` | Says the inflation is large and upward: an honest $R^2$ near zero, hit rate near the base rate | correct | a 20-day label has no daily R squared; the wording now matches the label |
| homework-3 `items[2].prose` | When a feature and a label are bivariate normal with zero means and correlation $\rho$, the chance their signs agree is $\tfrac12 + \arcsin(\rho)/\... | correct | Sheppard: the arcsin formula needs zero means; MC at rho 0.2 (h3.arcsin) |
| homework-3 `items[7].feedback.byKey.test-1` | The clean case has a feature known on day 0. That is not a leak: use `>` for target leaks. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| homework-3 `items[7].feedback.byKey.test-3` | (line removed) | correct | the removed key was not reached by its mistake; a test-N line that is reached replaces it |
| l1-holding-back `screens[4].feedback.byKey.test-1` | If test 1 stopped with an error, replace each `...` with a slice of `order` and wrap it in `np.sort`. The tests call `.tolist()`, so a Python list ... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l1-holding-back `screens[4].question` | Complete `split_three` so it returns the training, validation and test row numbers, each as a sorted NumPy array. | correct | the tests call .tolist(), so arrays are required |
| l1-holding-back `screens[5].feedback.byKey.test-1` | If test 1 stopped with an error, check that every name inside the loop is defined. If its numbers are off, fit on the training rows and score the t... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l1-holding-back `screens[9].feedback.byKey.test-3` | A log that never uses the test rows is not touched. That includes the empty log. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l1-holding-back `screens[9].feedback.byKey.test-6` | (line removed) | correct | the removed key was not reached by its mistake; a test-N line that is reached replaces it |
| l10-scaling-with-future `quiz[2].widget.options[2].why` | Scaling back with full-sample numbers still uses test labels, even where the forecasts come out the same. Fit the target's scaler on training labels. | correct | forecasts agree for OLS and ridge, yet the scaler still read test labels (l10.q-target-scale) |
| l10-scaling-with-future `quiz[2].widget.options[3].why` | Its size depends on the model. Least squares and ridge give the same forecasts once scaled back, but a score in z units, a sign rule or a lasso cha... | correct | ridge is linear in y: forecasts identical to 1e-9; lasso differs (l10.q-target-scale) |
| l11-dead-companies `quiz[1].explain.text` | Leaving it out lifts the last month's average by about $0.5/46 = 1.1\%$. Annualised as 12 times the mean of 120 months, that is about 0.1 point. A ... | imprecise | finding 8: 0.49 points against today's 45 plus that firm, 0.37 against all 60; baseline unstated |
| l11-dead-companies `quiz[1].prose` | Edge case. Suppose a 46th firm matched the average of the other 45 every month, until a fraud came to light in the final month and it was delisted ... | correct | first check 1: built as stated, only the last month changes, by (0.5 + m)/46; 0.110 points by 12 x mean, 0.125 compound (l11.q-last-day.*) |
| l11-dead-companies `screens[1].explain.text` | The lines part from the first months: the firms that will die are already falling, and by month 29 today's 45 lead by 13%. The first firm is delist... | correct | lead 12.7% at month 29, deaths in months 30 to 114, 45 left (l11.s1.explain) |
| l12-too-many-models `screens[4].explain.text` | Each try is a shared part plus an independent part with spread $\sqrt{0.1} = 0.316$, so the mean best is $0.316 \times 1.2475 = 0.39$. With correla... | correct | sqrt(0.1) = 0.3162, E max of 40 / sqrt(3) = 1.2475, product 0.3945; MC 0.394 |
| l12-too-many-models `screens[4].hints[2].text` | Only the independent part, with spread $\sqrt{0.1} = 0.316$, can be chosen on: $0.316 \times 1.2475 \approx 0.39$. | correct | same |
| l12-too-many-models `screens[7].prose` | Take $N$ independent noise strategies over $T$ years. Their best Sharpe averages about a fifth under $$\frac{\sqrt{2 \ln N}}{\sqrt T}.$$ A reported... | imprecise | finding 4: about a fifth only near N = 40 |
| l12-too-many-models `summary.formula.note` | T in years; the simulated mean is about a fifth lower: 1.25 against 1.57 for 40 tries over 3 years. | correct | names its case: 1.25 against 1.57 for 40 tries over 3 years, 20% lower |
| l2-rotating-folds `screens[3].feedback.byKey.test-1` | If test 1 stopped with an error, fill in `sizes`, `test` and `train`. Each fold is a pair of sorted arrays: a slice of `idx` for test, the rest for... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l2-rotating-folds `screens[3].feedback.byKey.test-3` | For 11 rows in 3 folds the sizes are 4, 4, 3: the first $n \bmod k$ folds take the extra rows. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l2-rotating-folds `screens[3].feedback.byKey.test-6` | (line removed) | correct | the removed key was not reached by its mistake; a test-N line that is reached replaces it |
| l2-rotating-folds `screens[5].explain.text` | LOO trains on 199 loans each time, so it barely underestimates what a 200-loan fit can do. But it needs 200 fits, and on data like these its estima... | correct | sd(LOO)/sd(5-fold) = 0.985 over 6000 datasets (l2.s5.mc.loo-vs-5fold) |
| l2-rotating-folds `screens[5].feedback.correct` | Low bias, high cost, and almost no gain in steadiness. | correct | same MC |
| l2-rotating-folds `screens[5].feedback.generic` | Not quite right. Read the Fits column, then think about how many loans each model trains on. | correct | points at training size, the driver of the bias |
| l2-rotating-folds `screens[5].hints[2].text` | Training on $n - 1$ rows cuts the bias. The noise barely changes: on data like these LOO spreads only a percent or two less than 5-fold. | correct | same MC: 1.5% less |
| l2-rotating-folds `screens[5].widget.options[0].text` | Each model trains on 199 of 200 loans, so little bias. But it takes 200 fits, and its estimate is hardly steadier than 10-fold’s | correct | LOO against 10-fold is closer still; ESL 7.10.1 |
| l2-rotating-folds `screens[5].widget.options[1].why` | Every $k$ tests every loan once. LOO adds training rows, at the price of $n$ fits, and its average is hardly steadier. | correct | same MC |
| l2-rotating-folds `screens[8].feedback.byKey.test-1` | If test 1 stopped with an error, check the `scoring` name: `neg_mean_squared_error`. If its mean is negative, put a minus sign before `cross_val_sc... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l2-rotating-folds `screens[9].feedback.byKey.test-1` | If test 1 stopped with an error, fit with `np.linalg.lstsq(A[keep], y[keep], rcond=None)`, since `np.linalg.solve` needs a square matrix. If its nu... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l3-tuning `screens[0].explain.text` | Training error is 0 at $k = 1$ and tends to fall as $k$ shrinks, so it always points to $k = 1$. The CV curve falls, bottoms out at $k = 10$, then ... | correct | canvas training series is 0.0 at k = 1 and rises with k |
| l3-tuning `screens[3].explain.text` | Every mean below the line is within fold noise of the best, so we prefer the most shrunk, $\alpha = 30$. The textbook rule uses the standard error ... | imprecise | finding 5: 1.74 times, not nearly twice (l3.s3.mc.nearly-twice); that sd/sqrt(k) runs too small is confirmed |
| l3-tuning `screens[3].prose` | The dip at $\alpha = 10$ is smaller than the fold spread. The **one-standard-error rule**, in the form we use, takes the simplest model whose mean ... | correct | limit 0.2010 + 0.0214; "in the form we use" names the departure from ESL 7.10 |
| l3-tuning `screens[5].feedback.byKey.test-1` | If test 1 stopped with an error, check the `scoring` name: `neg_mean_squared_error`. If its numbers are off, score each $\alpha$ with `cross_val_sc... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l3-tuning `screens[8].feedback.byKey.test-1` | If test 1 stopped with an error, check that the grid key matches the step name, `ridge__alpha`, in both the search and `best_params_`. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l4-nested `screens[5].feedback.byKey.test-1` | If test 1 stopped with an error, check the grid: `{'alpha': alphas}`, since the search wraps a bare `Ridge`. If its number is low, pass the whole `... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l4-nested `screens[7].feedback.byKey.test-1` | If test 1 stopped with an error, fit the search before reading `best_score_`. If the nested number is off, cross-validate the whole `search`, not a... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l5-shuffling-lies `screens[1].explain.text` | You found 13 of 15 test days sandwiched between training days. With 1,000 days in five shuffled folds the share is about 64%, and 96% have a traini... | correct | (800/999)(799/998) = 0.641; 1 - (199/999)(198/998) = 0.960 |
| l5-shuffling-lies `screens[4].feedback.byKey.test-1` | If test 1 stopped with an error, check the slices have the same length: `d[:-lag]` and `d[lag:]` each hold all but `lag` values. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l5-shuffling-lies `screens[6].feedback.byKey.test-1` | If test 1 stopped with an error, check the `...` placeholders are all replaced. If the second number is off, fit on the rows before `cut` only and ... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l5-shuffling-lies `screens[9].hints[1].text` | A time series has an order even when its autocorrelation is near 0. Which option has no time order at all? | correct | exchangeability, not zero autocorrelation, is the condition (AFML ch. 7.3) |
| l5-shuffling-lies `summary.ideas[0]` | Shuffled folds put most test days next to training days, so a model can copy its neighbours. | correct | 96% of shuffled test days have a training neighbour |
| l6-walking-forward `screens[0].prose` | 1,000 days cut into six blocks. Each fold trains on blocks before its test block, never after. Slide the fold forward. Then switch the window from ... | correct | rolling window 332 = 2 x 166 rows |
| l6-walking-forward `screens[3].feedback.byKey.test-1` | If test 1 stopped with an error, make sure every fold is a pair `(train, test)` of lists. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l6-walking-forward `screens[7].feedback.byKey.test-1` | If test 1 stopped with an error, check that every `...` is replaced. If its number is off, refit on `X[train]` in every fold and predict `X[test]`. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l6-walking-forward `screens[7].feedback.byKey.test-6` | Test 6 cuts the last test block to 40 days, as a calendar fold can. A mean of fold MSEs then weights that short block like the others: join the pre... | misleading | finding 1: the named mistake does first fail test 6, but so does correct code that does not use the starter's global name |
| l6-walking-forward `screens[7].widget.how` | Check runs 6 hidden tests on `make_signals(seed)`, already defined, which returns `(X, y)`. Each MSE is compared with math.isclose against the solu... | correct | six tests |
| l6-walking-forward `screens[7].widget.tests[5]` | new hidden test 6: `TimeSeriesSplit = short_last_block(TimeSeriesSplit, 40)`, expect 1.6775 | misleading | first check 2 and finding 1: the solution passes for the right reason (blocks 136 x 9 and 40, joined 1.6775) and a mean of fold MSEs first fails test 6; correct code with a local import also fails it |
| l6-walking-forward `screens[8].feedback.byKey.test-1` | If test 1 stopped with an error, check the helper returns a list of arrays, one array of squared errors per fold, so `np.concatenate` can join them. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l7-purging `screens[3].feedback.byKey.test-1` | If test 1 stopped with an error, check the two slices have the same length: `p[h:]` and `p[:-h]` each hold all but $h$ prices. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l7-purging `screens[5].feedback.correct` | Purging raised the error by about 19%. | correct | 7.0351/5.8928 - 1 = 19.4%, a rise measured from the unpurged score |
| l7-purging `screens[7].explain.text` | With $h = 1$ the two scores are identical, 4.9685. An embargo is a choice about features: a full one covers their lookback, 59 rows for our 60-day ... | imprecise | finding 3: the lesson's own code counts the embargo after the purge |
| l7-purging `screens[7].widget.options[2].why` | It is legal; it just throws away training data. A full embargo covers how far the features look back, whatever the block length. | correct | a long embargo is legal; the lookback sets how many rows after the block are touched |
| l7-purging `screens[8].feedback.byKey.test-1` | If test 1 stopped with an error, call `purged_train_idx(n, s, e, h, embargo)` and index rows with the list it returns, as in `X[keep]`. If only the... | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l8-regime-shift `screens[8].feedback.byKey.test-7` | Test 7 passes an empty list, which has no run: return None. Code such as `min(scores)` or `scores[0]` stops on an empty list. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l9-knows-the-answer `screens[3].feedback.byKey.test-1` | Six of the eight features pass. Keep those known on day 0 itself (use `<=`), and return the names sorted. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l9-knows-the-answer `screens[3].feedback.byKey.test-2` | (line removed) | correct | the removed key was not reached by its mistake; a test-N line that is reached replaces it |
| l9-knows-the-answer `screens[3].feedback.byKey.test-7` | (line removed) | correct | the removed key was not reached by its mistake; a test-N line that is reached replaces it |
| l9-knows-the-answer `screens[4].feedback.byKey.test-2` | Your centred value on day 10 is not centred. Pass `center=True` so the window sits around day $t$. | correct | the named mistake first fails this test (file mutant under grade-all --code, or own mutant in the script) |
| l9-knows-the-answer `screens[4].feedback.byKey.test-5` | Your centred column has values in its last 10 rows. A centred window needs future days, so those rows stay empty: do not set `min_periods`. | correct | mutant "min_periods fills the last rows" first fails test 5 |
| problems-3 `items[0].parts[3].feedback.byKey.leaky` | With the nightly job's scaler no test week is beyond 2.30 sd... | wrong while it stood | largest leaky z is 2.3048, above 2.30: false at its printed precision; restored by d74bdb1 |
| review-2 `items[0].explain.text` | With autocorrelation of 0.9 most shuffled test days have their yesterday or tomorrow in training. Only the time-ordered split matches how the model... | correct | 96% have a neighbour in training |
| review-2 `items[0].widget.options[1].why` | Using all the data in shuffled folds is the problem: most test days have a neighbour in training. | correct | same |
| problems-3 `items[0].parts[3].feedback.byKey.leaky` | With the nightly job's scaler no test week is beyond 2.31 sd... | correct | largest leaky z is 2.3048, so no week is beyond 2.31 (p3.disputes) |

## Findings

Pattern: file | JSON path | severity, serious or minor | problem | evidence and basis | exact fix.

1. `l6-walking-forward.json` | `screens[7].widget.tests[5]`, `screens[7].feedback.byKey.test-6`, `screens[7].widget.how` | misleading, minor | Hidden test 6 swaps the splitter by rebinding the global name `TimeSeriesSplit` in its `setup`. Correct code that joins the predictions but imports `TimeSeriesSplit` inside the function, uses `sklearn.model_selection.TimeSeriesSplit`, or builds its own folds with the splitter from screen 4, never sees the swap. It returns 1.7351, fails test 6, and is told it averaged fold MSEs. | Script check `l6.s7.test6.correct-code-with-local-import`: a joined-score solution with the import moved inside the function first fails test 6. The page harness runs `exec(_setup, globals())` (`app/js/engine/widgets/code.js`), so only a lookup of the global name is affected. The starter gives the import and the `cv = TimeSeriesSplit(...)` line, so most learners are safe; hence minor. Existing tests are never changed (session 14 ruling), so the fix is wording. | Replace `widget.how` with: "Check runs 6 hidden tests on `make_signals(seed)`, already defined, which returns `(X, y)`. Test 6 swaps in a splitter whose last block is short, so build the folds with `TimeSeriesSplit` as the starter does, and keep its import at the top. Each MSE is compared with math.isclose against the solution run in this browser's scikit-learn 1.6.1. The first run loads scikit-learn, NumPy and SciPy, which takes 10 to 30 seconds; later runs are quick." Replace `feedback.byKey.test-6` with: "Test 6 swaps in a `TimeSeriesSplit` whose last test block is 40 days, as a calendar fold can be. A mean of fold MSEs then weights that short block like the others: join the predictions and score once. If you already join them, keep the starter's import and its `cv = TimeSeriesSplit(...)` line, because the test swaps that name." Basis: the swap acts on the name only. An engine item is raised in the inbox for a test field that patches and restores a module attribute.

2. `l10-scaling-with-future.json` | `screens[7].feedback.correct` | wrong, minor | "Leaky scores are positive on every seed; honest ones are at or below 0." Hidden test 8 of the same widget (`make_noise(7, 80, 1)`, one column) expects a leaky score of −0.06, and the screen's own `explain` says "both agree at −0.06". An "every" claim that one of the eight graded cases contradicts. | Script check `l10.s7.feedback-positive-every-seed`; `widget.tests[7].expect` is `(-0.06, -0.06)`. The other seven leaky scores run from 0.14 to 0.403. | Replace with: "Wherever there is a choice to make, the leaky score is positive and the honest one is at or below 0." Basis: tests 1 to 7 choose among 200 or 500 columns and have leaky scores of 0.14 to 0.403 and honest scores of −0.005 to −0.948; test 8 has nothing to choose.

3. `l7-purging.json` | `screens[7].explain.text` | imprecise, minor | "a full one covers their lookback, 59 rows for our 60-day average ... Our embargo of 5 covered only the 5-day average". Both hold only if the embargo is counted from the end of the block. The lesson's own rule and code add it after the purge: `hi = test_end + (h - 1) + embargo`, "then `embargo` more". With $h = 5$ the purge alone removes rows $e$ to $e + 3$, the four rows whose 5-day average holds a test day. The embargo of 5 removes rows $e + 4$ to $e + 8$, whose 5-day averages are clean. A full embargo is $59 - (h - 1) = 55$ rows, and 59 only when $h = 1$. `problems-2` `items[1].parts[2].explain` uses the code's convention ("15 rows after the purge would have been enough"), so the two sites disagree. | Script checks `l7.s7.embargo-5-covers-5day` and `l7.s7.full-embargo-59`; `screens[4].widget.solution` and `screens[9].prose` for the convention; López de Prado, AFML ch. 7.4.2. | Replace with: "With $h = 1$ the two scores are identical, 4.9685. An embargo is a choice about features: purge and embargo together should cover their lookback, 59 rows after the block for our 60-day average, even if that is longer than the block. Ours covered 9 rows, the 5-day average and part of the 20-day one, and the embargo moved the score by under 1%." Basis: rows $e$ to $e + 58$ hold a test day in a 60-day average (`quiz[1]`), and $4 + 5 = 9$ rows go after each block.

4. `l12-too-many-models.json` | `screens[7].prose` | imprecise, minor | "Their best Sharpe averages about a fifth under $\sqrt{2\ln N}/\sqrt T$" is stated for any $N$. The shortfall is a fifth only near $N = 40$. The same lesson uses $N = 3$ (0.49 against a rule value of 0.86, 43% under) and $N = 15$ (25% under). | Script check `l12.s7.fifth-for-every-N`, by quadrature: 52% at $N = 2$, 43% at 3, 35% at 5, 28% at 10, 25% at 15, 20% at 40, 17% at 100, 13% at 1,000. The summary note already names its case and is correct. | Replace the first two sentences with: "Take $N$ independent noise strategies over $T$ years. Their best Sharpe averages a little under $$\frac{\sqrt{2 \ln N}}{\sqrt T}.$$ For 40 tries it is about a fifth under; for 3 tries, over two fifths." Keep the rest. Basis: $E[\max_{40}] = 2.161$ against 2.716, and $E[\max_3] = 0.846$ against 1.482.

5. `l3-tuning.json` | `screens[3].explain.text` | imprecise, minor | "a wider, more cautious band, nearly twice the true noise of the mean". The ratio depends on the data. On the screen's own design (200 loans, 15 features, ridge, 5 shuffled folds) the fold sd, computed as the lesson computes it, averages 1.73 to 1.77 times the sd of the CV mean. On 400 loans with 8 features it is 1.85. | Script check `l3.s3.mc.nearly-twice`, 5,000 datasets, seed 303: 1.74 at $\alpha = 10$. Own runs of 4,000 datasets: 1.77 and 1.73 for 200 by 15 at $\alpha = 10$ and 1; 1.85 for 400 by 8. The round 1 fixer measured 1.88 on 400 by 8, which is where the phrase came from. The neighbouring claim, that $\text{sd}/\sqrt{k}$ runs too small, is confirmed (`l3.s3.mc.se-too-small`). | Replace the last sentence with: "We use the plain fold sd instead: a wider, more cautious band, about 1.7 to 1.9 times the true noise of the mean on data like these."

6. `l5-shuffling-lies.json` | `screens[10].explain.text` | imprecise, minor | "shuffled folds let your volatility model copy them". The screen is about a paper's model of 12-month stock returns. The learner's volatility model is the earlier example, not the model doing the copying here. | Read against `screens[10].prose`; script check `l5.s10.whose-model` flags the phrase. | Replace with: "Neighbouring months share most of their label, so the target is highly autocorrelated. Smooth features reveal those neighbours, and shuffled folds let a flexible model copy them, as your volatility model did. The desk asks for the walk-forward number, built in the next lesson."

7. `l6-walking-forward.json` | `screens[6].widget.options[1].why` | imprecise, minor | "Before the change expanding wins narrowly in folds 2 to 7". Fold 7's test block is days 956 to 1,091 and holds the rule change at day 1,000; the chart marks it "rule change". Only folds 2 to 6 come before it. | Script check `l6.s6.folds-before-the-change` (`TimeSeriesSplit(10)` on 1,500 rows). The fold values themselves are right: expanding is lower in folds 2 to 7. | Replace with: "Expanding wins narrowly in folds 2 to 7, up to and including the fold that holds the change: more data, steadier coefficients."

8. `l11-dead-companies.json` | `quiz[1].explain.text` | imprecise, minor | "on our panel, leaving out the firm delisted in month 114 lifts the mean by about 0.5 point a year" does not say what it is left out of. Added to today's 45, that firm lowers the mean by 0.49 points. Left out of all 60, it lifts the mean by 0.37 points. | Script checks `l11.q-last-day.month-114.value` (0.49) and `l11.q-last-day.month-114` (0.37), from `make_panel()`. The intended reading matches the 46-firm set-up of the question. | Replace the last sentence with: "A firm that slides for years before it is delisted costs far more: on our panel, adding the firm delisted in month 114 to today's 45 lowers the mean by about 0.5 point a year."

## Overlap with earlier reads

Read after the blind commit `a064629`: `docs/reviews/audit-validation-1-3.md` (round 1: 20 findings, four observations, its fix pass and the orchestrator correction), and through it the conceptual findings of `review-2.1.md` (5) and `review-problems-validation-1-3.md` (6). `review-holes-1.6-2.1.md` and `review-reuse-af-hits-reauthor-validation.md` hold no conceptual finding on these files.

| | count | which |
|---|---|---|
| By this audit only | 6 | findings 1, 2, 3, 5, 7, 8 |
| By both, same defect at the same site | 2 | finding 4 (round 1 finding 8), finding 6 (a round 1 observation with no verdict, never fixed) |
| By earlier reads only, fixed before this round | 29 | round 1 findings 1 to 7, 9 to 14 and 16 to 20 (18; finding 15 was withdrawn as mistaken), and the 11 of the two reviews |
| By earlier reads only, still standing | 3 | round 1 observations on `l5` screen 7, `l5` quiz `q-hit` and `l8` screen 7 |

Notes on the lineage.

- Findings 3, 5 and 8 are in text the round 1 fix pass wrote, at sites round 1 named for another defect (its findings 11, 9 and 4). They count as new here: the defect did not exist before the fix. Finding 5's phrase "nearly twice" was first written by the round 1 auditor.
- Finding 4 is the same defect as round 1 finding 8 in a new form. "A little under" became "about a fifth under", which still fits only one $N$. Round 1's own evidence (28%, 20%, 17%) already showed the spread.
- Finding 1 is in the hidden test the fix pass added. No earlier read tested it with correct code that reaches the splitter another way.
- Finding 2, the one `wrong`, is in original text. No earlier read names it.
- The unverified 0.45 was unverified in round 1 too, with the same result (direction holds, value not rebuilt). Its inbox request was not acted on. It is raised again.
- The three standing observations were not found blind in this round. All three are true and minor. Suggested wording, for the fixer to check: `l8-regime-shift` `screens[7].explain.text`, "the two halves" to "the two parts" (they hold 1,000 and 500 days); `l5-shuffling-lies` `quiz[1].widget.options[1].text`, "About 7 points better than a coin" to "About 7 points better than the base rate" (58.1% is 8.1 points over a coin and 7.1 over 51.0%); `l5` `screens[7]`, the key 6 is also the count of training days before the block, so a learner who counts the wrong side is marked right (a change of block, not of wording, would be needed; no text proposed).

New `wrong` in this round: 1 (finding 2), with none standing from the fix-pass read. That is at the convergence limit of one per three levels.

## Gates

- `node tools/validate.mjs`: exit 0, 0 errors (6,491 warnings in the repo). `content/manifest.json` unchanged.
- `node tools/run-number-scripts.mjs --python <venv> --only validation`: 4 of 514 scripts, 4 passed, 0 new failures, exit 0.
- `docs/reports/validation-L1-3-concepts-r2.py` (this round): exit 1. 182 checks, 9 failing, one or two per finding (finding 3 has two). Every other check passes.
- Proof that the fixes close the checks: with `ZQ_VALIDATION_DIR` set to a scratch copy carrying the paste-ready fixes of findings 1 to 8, the same script prints 182 checks, 0 failed, exit 0. `voice-scan.py 35 --summary` on that copy: 0 sentences over 35 words, 0 explanations over three sentences.
- `docs/reports/validation-L1-3-concepts.py` (round 1, run, not edited): exit 0, 375 checks, 0 failed.
- `node tools/grade-all.mjs --local-cdn <pkgs> --code --strict-feedback --file <each of the 22 files>`: 221 widgets checked, 44 Python code widgets run, 0 failures, exit 0.
- No playthrough: no content file was changed.
- Inbox: three bullets appended under "Raised later (audit validation r2)".

## Fix pass

Fixer: Opus, branch `fix-s15-validation-r2` from 51bcf7d, first fix commit 54bdbc0. Each basis is my own run or derivation (scratch script in the round folder, plus the new `fix.*` checks in `docs/reports/validation-L1-3-concepts-r2.py`).

1. fixed (wording; the limit of the test is recorded, no test added). True as stated. Basis: the page harness runs `exec(_setup, globals())`, so only the global name is swapped; my run of a correct joined-score solution that imports `TimeSeriesSplit` inside the function passes tests 1 to 5, and test 6's setup then stops with a NameError (it returns 1.7351 if a global import is also present). A new test cannot help. The real `TimeSeriesSplit` always gives equal test blocks (checked for 5 lengths, 5 split counts, 3 window sizes), so a mean of fold MSEs equals the joined MSE exactly unless the splitter is swapped. Any swap test would be numbered after test 6, which such code already fails, and a swap that patched the module would persist in the shared Pyodide session. So the test itself is the problem: `widget.how` and `feedback.byKey.test-6` now say that test 6 swaps the name and that the starter's import must stay (auditor's text). Limit: correct code that bypasses the global name still fails test 6, now with a line that says why; code that builds its own folds never meets the short block. The auditor's inbox item (a test field that patches and restores a module attribute) covers the engine side, so it is not repeated.
2. fixed differently. True as stated: my run of the solution gives (−0.06, −0.06) on test 8. New line: "In every test with columns to choose, the leaky score is positive and the honest one is below 0." Basis: same run, tests 1 to 7 give leaky 0.14 to 0.403 and honest −0.005 to −0.948; test 8 has one column and $k = 1$.
3. fixed differently. True as stated. Basis: the lesson's `purged_train_idx` at $h = 5$, embargo 5, drops rows $e$ to $e + 8$ (9 rows); rows after the block whose 5-, 20- and 60-day averages hold a test day number 4, 19 and 59, so a full embargo at $h = 5$ is 55 rows (López de Prado, AFML 7.4.2: the embargo follows the purge). Auditor's text with two additions: "and no embargo" in the first sentence (my run at $h = 1$: 4.9685 both ways with embargo 0, but 4.9685 against 5.14 with embargo 5) and "With $h = 5$" to name the run. The embargo moves the purged score from 7.0581 to 7.0351, 0.33%.
4. fixed differently. True as stated. Basis: my quadrature of the mean largest of $N$ standard normals: $N = 3$ 0.8463 against 1.4823 (42.9% under), $N = 40$ 2.1608 against 2.7162 (20.4%), $N = 2$ 52%, $N = 100$ 17%; and $E[\max] \le \sqrt{2 \ln N}$ for every $N$ (Jensen on $e^{t \max}$, then $t = \sqrt{2 \ln N}$). The auditor's "a little under" would fail the round 1 check of its finding 8 (17% to 28% is not a little), so the line reads "averages less than", and a new sentence follows: "The rule runs high: by over two fifths for 3 tries, and by about a fifth for 40."
5. fixed. True as stated. Basis: my own Monte Carlo with scikit-learn (`Ridge`, `KFold(5, shuffle=True)`, the `make_loans` design, 2,500 datasets per case, seed 4242, fold sd by `np.std` as Lesson 2 computes it): 1.70 at $\alpha = 10$, 1.66 at $\alpha = 1$, 1.88 at $\alpha = 30$ for 200 loans by 15 features; 1.84 for 400 by 8. "About 1.7 to 1.9" covers these. Auditor's text.
6. fixed. True as stated: `screens[10].prose` is a paper's 12-month return model, and the volatility model is the lesson's earlier example, where shuffled folds let it copy neighbours. Auditor's text.
7. fixed. True as stated. Basis: my `TimeSeriesSplit(10)` on 1,500 rows puts days 956 to 1,091, which hold day 1,000, in fold 7's test block; expanding is lower in folds 2 to 7 (fold 7: 3.361 against 3.396) and rolling in folds 8 to 10. Auditor's text.
8. fixed. True as stated. Basis: my run of `make_panel()`: adding the month-114 firm to today's 45 lowers 12 times the mean by 0.49 points; leaving it out of all 60 lifts it by 0.37. Auditor's text.

Fix-pass read follow-ups (round 1 fix): its 4 imprecise rows are findings 3, 4, 5 and 8, and its misleading rows are finding 1; all are closed above.

Standing round 1 observations.

- `l8-regime-shift` `screens[7].explain.text`: fixed, "the two halves give" to "the two parts give". Basis: the split is days 0 to 999 against 1,000 to 1,499 (`widget.options[0]`), 1,000 and 500 days.
- `l5-shuffling-lies` `quiz[1].widget.options[1].text`: fixed, "better than a coin" to "better than the base rate". Basis: 58.1 − 50 = 8.1 and 58.1 − 51.0 = 7.1 (each computed twice).
- `l5-shuffling-lies` `screens[7]`: fixed by a change of block. The shaded test block moves from fold 3 to fold 2 (days 4 to 6), so the later and earlier counts differ (9 against 3). Prose, `accept`, shade, hints and highlight, `feedback` updated; the explain is unchanged and still true. Screen 8 keeps its own fold-3 canvas.

Keys and slips changed, each computed twice: `l5-shuffling-lies` `screens[7]` key 6 to 9 (days 7 to 15: 15 − 6 = 9; three folds of three days = 9); slip `before` 7 to 10 (days 6 to 15, a test day counted: 15 − 5 = 10; 9 + 1 = 10); new slip `earlier` 3 (days 1 to 3: 4 − 1 = 3; one fold of three = 3) with its own `byKey` line. No other key or slip changed.

Tests added: none (finding 1 gives the reason).

Checks updated to read the JSON: r2 script `l5.s7.blocked` reads the key from the grid; new `l5.s7.later-differs-from-earlier` and ten `fix.*` checks of the new lines (182 checks became 193). Round 1 script: `l5.S7 key` reads the grid; its finding 11 check also accepts "covered N rows", with N the lesson's purge plus embargo.

Gates at the fix commit:

- `docs/reports/validation-L1-3-concepts-r2.py`: exit 0, 193 checks, 0 failed. `docs/reports/validation-L1-3-concepts.py`: exit 0, 375 checks, 0 failed.
- `run-number-scripts --changed 51bcf7d`: 18 scripts, 15 passed at once. Three (`cnn-L3-numbers`, `gpt-L3-numbers`, `ml-int-L3-numbers`) timed out at the 150 s default while the playthroughs ran beside them. Each then passed alone with `--timeout 600`, in 125 s, 125 s and 143 s, so there are 0 failures. `--only validation`: 4 of 4 passed.
- Validator: 0 errors. The validation files gain two `O2-long-sentence` targets (`l3` `screens[3]`, `l7` `screens[7]`), and `l5` `screens[7]`'s existing `O2-explain-answer` warning now names 9. `content/manifest.json` is not committed.
- Voice (`voice-scan.py 35 --summary`): 0 sentences over 35 words, 0 explanations over three sentences.
- `grade-all --code --strict-feedback --file`: 0 failures on each of the 8 edited files.
- Playthrough desktop and `--mobile` of the 8 edited lessons: 16 of 16 green.
- Inbox: nothing new (the auditor's module-patch item covers finding 1's limit).

## Fix-pass read

Range `51bcf7d..f380a62`, course folder plus the changed lines of `docs/reports/validation-L1-3-concepts.py` and `-r2.py`, read blind (audit text, reviews and ledgers unopened). Method: every changed string, key, slip and script line is a row; numbers recomputed with the venv Python by the reader's own script (not the fixer's); the l6 code lines replayed through `grade-all --code --file` with seven probe programs added as mutants on a temporary edit (restored), and per test in the venv. Runs: validator 0 errors; `validation-L1-3-concepts.py` 375 checks, 0 failed; `-r2.py` 193 checks, 0 failed; `grade-all --code` on l5, l6, l10 0 failures; voice 0 and 0. No content edited.

| # | Site | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | l5 `screens[7].prose`, `canvas.state.shade.test` | Fold 2 is the test block; cells r1c4 to r1c6 shaded | correct | The cell row gives days 4, 5, 6 the label 2. |
| 2 | l5 `screens[7].widget.answer` | Key 9 | correct | Recount: training days later than day 6 are days 7 to 15, nine. |
| 3 | l5 `screens[7].widget.accept` | Days 7 to 15 are folds 3, 4 and 5, all in training | correct | Cells 7 to 15 carry 3, 3, 3, 4, 4, 4, 5, 5, 5; none is fold 2. |
| 4 | l5 `widget.wrong.before` 10, `byKey.before` | Counting from day 6, the block's last day | correct | Days 6 to 15 are ten; the line names day 6 as the miscounted day. |
| 5 | l5 `widget.wrong.earlier` 3, `byKey.earlier` | The wrong side: training days 1 to 3 | correct | Three training days precede day 4. It now differs from the key (with fold 3 both sides were 6). |
| 6 | l5 `widget.wrong.none` 0, `.all` 12, `byKey.all` | 12 is every training day; only those after day 6 are future | correct | 15 − 3 = 12. Windows at tolerance 0 are 9, 0, 10, 12, 3: no two overlap. |
| 7 | l5 `screens[7].hints[0..2]` and highlight | Folds 3 to 5 are days 7 to 15; nine days | correct | Highlight ids are r1c7 to r1c15, nine cells, the keyed set. |
| 8 | l5 `feedback.correct`, `byKey.none` | Nine later days train the model; folds 3 to 5 train the fold-2 model | correct | As row 2. |
| 9 | l5 `screens[7].explain.canvas.shade` (left unchanged by the move) | On reveal: test block days 7 to 9, future days 10 to 15 | wrong | The reveal still paints fold 3 as the test block with six later days, on a screen whose prose says fold 2 and whose key is nine. See R1. |
| 10 | l5 `screens[10].explain.text` | Shuffled folds let a flexible model copy neighbours, as the learner's volatility model did | correct | Screen 6 has the learner score a 5-neighbour model on the volatility series both ways; k-nearest neighbours is a flexible fit. |
| 11 | l5 `quiz[1]` option `seven` | Shuffled CV says about 7 points over the base rate | correct | Recomputed: shuffled 58.1%, base rate of the last 200 days 51.0%, gap 7.1. It stays a wrong option (the honest gap is 1.5). |
| 12 | l6 `screens[6]` option `always`, `why` | Expanding wins narrowly in folds 2 to 7, including the change fold: more data, steadier coefficients | imprecise | True of the chart (seed 0: expanding lower in folds 2 to 7; day 1,000 is in fold 7's test block). The reason holds for folds 2 to 6 (30 to 38 of 40 fresh seeds) but fold 7's lead is 24 of 40, not separable from chance. See R2. |
| 13 | l6 `screens[7].widget.how` | Test 6 swaps in a splitter with a short last block; build folds with `TimeSeriesSplit` and keep its import at the top | correct | Replay: the setup rebinds the global name. A correct program importing inside the function fails only test 6 (NameError with no top import; 1.7351 against 1.6775 when the inner import shadows). The solution passes. |
| 14 | l6 `byKey.test-6`, sentences 1 and 2 | Last test block is 40 days; a mean of fold MSEs weights it like the others | correct | Replay: the fold-MSE program passes tests 1 to 5 (blocks of 136, 166 and 214 are equal, so the two scores agree) and first fails test 6 with 1.6897 against 1.6775. |
| 15 | l6 `byKey.test-6`, sentence 3 | A program that already joins should keep the starter's import and `cv` line, because the test swaps that name | correct | Replay: the three correct programs that drop or shadow the top import fail test 6 and nothing else, so this line is what they see and its advice makes them pass. Note: the swapped name is `TimeSeriesSplit`; a correct program that renames `cv` still passes. |
| 16 | l3 `screens[3].explain.text` | The fold sd is about 1.7 to 1.9 times the true noise of the CV mean on data like these | correct | Reader's Monte Carlo, 3,000 fresh `make_loans(200, 15)` sets, sklearn ridge, 5 folds: mean fold sd over sd of the CV mean is 1.67, 1.71, 1.90 at α = 0.01, 10, 30 (sd with divisor k; divisor k − 1 gives 1.87 to 2.13). |
| 17 | l7 `screens[7].explain.text`, sentence 1 | With h = 1 and no embargo both scores are 4.9685 | correct | `purged_cv_mse(X, y, 50, 1, 0)` on `make_vol(7, h=1)` returns (4.9685, 4.9685). |
| 18 | l7 same, sentence 2 | Purge and embargo together should cover the lookback: 59 rows after the block for the 60-day average | correct | Derivation: a row i after a block ending at e − 1 has a w-day average holding a block day when i − (w − 1) ≤ e − 1, so w − 1 rows; 59 for w = 60. The code drops (h − 1) + embargo rows after the block. |
| 19 | l7 same, sentence 3 | With h = 5 ours covered 9 rows: the 5-day average and part of the 20-day one; the embargo moved the score by under 1% | correct | 4 + 5 = 9; the 5-day average needs 4 rows, the 20-day one 19; 7.0581 to 7.0351 is 0.33%. |
| 20 | l8 `screens[7].explain.text` | "the two parts" for days 0 to 999 and 1,000 to 1,499 | correct | 1,000 and 500 days are not halves. |
| 21 | l10 `screens[7].feedback.correct` | In every test with columns to choose, leaky is positive and honest below 0 | correct | Tests 1 to 7 expect leaky 0.14 to 0.403 and honest −0.005 to −0.948; test 8 has one column and k = 1. The solution reproduces all eight under `grade-all --code`. |
| 22 | l11 `quiz[1].explain.text` | Adding the month-114 firm to today's 45 lowers the mean by about 0.5 point a year | correct | Recomputed on `make_panel()`: 45 survivors 13.17%, with F32 (delisted at row 114) 12.68%, a fall of 0.49 point. |
| 23 | l12 `screens[7].prose` | The best Sharpe of N noise strategies averages less than √(2 ln N)/√T | correct | Standard bound E[max] ≤ √(2 ln N) for N standard normals; quadrature gives 0.846 against 1.482 at N = 3 and 2.161 against 2.716 at N = 40. |
| 24 | l12 same | The rule runs high by over two fifths for 3 tries and about a fifth for 40 | imprecise | True only as a share of the rule (42.9% and 20.4%). Read as the rule's excess over the true value it is 75% and 26%; the screen's own 1.57 against 1.25 is 26% over. See R3. |
| 25 | `docs/reports/validation-L1-3-concepts-r2.py` changed lines | Key derived from the canvas; later count differs from earlier count; ten `fix.*` checks | correct | Run: exit 0, 193 checks. The chained comparison in `fix.l7.s7.nine-rows` evaluates as intended (4, 9, 19). Gap: no check reads `screens[7].explain.canvas`, which is how row 9 passed. |
| 26 | `docs/reports/validation-L1-3-concepts.py` changed lines | Key derived from the canvas; finding-11 check also accepts "covered 9 rows" | correct | Run: exit 0, 375 checks. The added clause passes on a string, with the count 5 − 1 + embargo computed in the pattern. |

Rows 26: correct 23, wrong 1, imprecise 2, misleading 0, unverified 0.

Task checks. l5 key and slips: recomputed from the mistake each line names, all four match, and no window overlaps (rows 2 to 6). l6 lines: both describe what happens truthfully (rows 13 to 15). Probe results per test: solution all pass; correct, import only inside: test 6 NameError; correct, top import kept and shadowed inside: test 6 gives 1.7351; correct, `import sklearn.model_selection as ms`: test 6 NameError; correct, `cv` renamed: all pass; fold-MSE: test 6 gives 1.6897; fold-MSE with inner import: test 6 fails. `grade-all` agrees: only the `cv`-renamed probe is reported (`mutant-passes`), every other probe first fails test 6.

### Follow-ups

R1. `l5-shuffling-lies.json` | `screens[7].explain.canvas.shade` | wrong, minor | The reveal picture was not moved with the test block. After the learner answers 9 it shades days 7 to 9 as the test block and six days as its future. | Row 9; the key, accept line, hints and feedback all say fold 2 and nine days. | Replace the object with:
```json
"shade": {
  "test": { "ids": ["r1c4", "r1c5", "r1c6"], "colour": 4 },
  "future": { "ids": ["r1c7", "r1c8", "r1c9", "r1c10", "r1c11", "r1c12", "r1c13", "r1c14", "r1c15"], "colour": 6 }
}
```
Add to `validation-L1-3-concepts-r2.py`, after `l5.s7.later-differs-from-earlier`:
```python
_ex = s[7]["explain"]["canvas"]["shade"]
check("l5.s7.explain-canvas", sorted(int(c[3:]) for c in _ex["test"]["ids"]) == _tc and len(_ex["future"]["ids"]) == s[7]["widget"]["answer"])
```

R2. `l6-walking-forward.json` | `screens[6].widget.options[id=always].why` | imprecise, minor | "More data, steadier coefficients" is given as the reason for fold 7 as well, where the lead is chance. | Row 12: fresh seeds 100 to 139, expanding beats rolling in 30, 32, 36, 38, 38 of 40 for folds 2 to 6 and 24 of 40 for fold 7. | Paste: `"Expanding wins narrowly in folds 2 to 7. Before the change that is more data and steadier coefficients; fold 7 holds the change, and its lead is within noise."`

R3. `l12-too-many-models.json` | `screens[7].prose` | imprecise, minor | "Runs high by a fifth" does not say a fifth of what; the plain reading (over the true value) gives a quarter for 40 tries and three quarters for 3. | Row 24. | Replace the sentence with: `The rule runs high: the true average is over two fifths below it for 3 tries, and about a fifth below it for 40.` The r2 script's `fix.l12.s7.rule-runs-high` strings need the same edit (`"over two fifths below it for 3 tries"`, `"about a fifth below it for 40"`).

Standing observation (no finding): l6 test 6 still fails correct programs that do not use the module-level `TimeSeriesSplit` name. The page now says so truthfully in `how` and `byKey.test-6`, and existing tests are not changed.

## Fix pass (fix-pass read follow-ups)

Fixer: Opus, branch `fix-s15-validation-r2b` from a8b6f97, fix commit 4d2a14d. Each basis is my own run (scratch script in the round folder `validation-r2b-fix`, plus the new checks in `docs/reports/validation-L1-3-concepts-r2.py`).

R1. fixed. True as stated: the reveal shaded days 7 to 9 as the test block and six days as its future. Basis: the cell row gives days 4 to 6 the label 2, and the training days after day 6 are 7 to 15 (15 − 6 = 9; three folds of three = 9). `explain.canvas.shade` now shades r1c4 to r1c6 as the test and r1c7 to r1c15 as the future (auditor's text). Every other element of `screens[7]` checked against the moved block: `canvas.state.shade.test` r1c4 to r1c6; `state.caption` ("blocks of three days") holds for any fold; the hint highlight is r1c7 to r1c15; the explain has no caption of its own, and its text ("every fold except the last still trains on later days") holds for fold 2. The reader's check `l5.s7.explain-canvas` is added after `l5.s7.later-differs-from-earlier`, with a second check `fix.l5.s7.reveal-matches-block` (the reveal's future cells equal the hint highlight and days 7 to 15, and the reveal has no caption).

R2. fixed differently. The suggested reason ("its lead is within noise") is false as stated. Basis: the reader's 24 of 40 on seeds 100 to 139 reproduces, but my seeds 200 to 259 give 42 of 60 (binomial p 0.003) and seeds 300 to 499 give 141 of 200 (p 6e−9), above fold 2's 129 of 200. The cause holds in fold 7: its training ends on day 955, so both the expanding and the rolling model (days 706 to 955) learn only from days before the change, and more data still gives steadier coefficients. The reader's point stands that the old line did not say why the reason reaches fold 7, so the second sentence now says it: "Expanding wins narrowly in folds 2 to 7, up to and including the fold that holds the change. All six train only on days before the change, so more data gives steadier coefficients." New check `fix.l6.s6.fold-7-reason` (every training window of folds 2 to 7 ends before day 1,000; expanding wins fold 7 on fresh seeds 200 to 259 above chance, one-sided p under 0.01).

R3. fixed. True as stated: as a share of the rule the true average is 42.9% and 20.4% below; read as the rule's excess it is 75.2% and 25.7%. Basis: quadrature E[max] 0.8463 against √(2 ln 3) = 1.4823 and 2.1608 against √(2 ln 40) = 2.7162, each confirmed by a 400,000-draw Monte Carlo (0.8469, 2.1602). Sentence replaced with the auditor's text; `fix.l12.s7.rule-runs-high` now looks for "over two fifths below it for 3 tries" and "about a fifth below it for 40". The summary note ("about a fifth lower: 1.25 against 1.57") already reads the same way.

Counts: fixed 2, fixed differently 1, disputed 0.

Keys and slips changed: none (R1 changes only the reveal picture; key 9 and slips 0, 10, 12, 3 unchanged).

Tests added: none.

Gates at 4d2a14d:

- `validation-L1-3-concepts-r2.py`: exit 0, 196 checks, 0 failed (193 plus three). `validation-L1-3-concepts.py`: exit 0, 375 checks, 0 failed.
- `run-number-scripts --changed a8b6f97 --timeout 600`: 18 of 18 passed, 0 failures.
- Validator: 0 errors. `content/manifest.json` not committed.
- Voice (`voice-scan.py 35 --summary`): 0 over 35 words, 0 explanations over three sentences.
- Playthrough desktop and `--mobile` of l5, l6, l12: 6 of 6 green.
- No code file edited, so no `grade-all` run. Inbox: nothing new.
