# Concept audit: validation, levels 1 to 3 (session 14, round 1)

- Commit read: `760cac8`. Branch: `audit14-validation-1-3`. Auditor: Fable, blind (no earlier review, audit, ledger, concepts script or author report of this course was opened before the first commit of this file).
- Scope: `app/content/courses/validation/` lessons `l1` to `l12`, `review-1` to `-3`, `homework-1` to `-3`, `problems-1` to `-3`. No fluency set is attached to these lessons. Stage 2 (topic 2.1): full ledger.
- Ledger: `docs/reports/audit-validation-1-3-ledger.md` (3,171 rows). Script: `docs/reports/validation-L1-3-concepts.py` (375 checks; scikit-learn 1.6.1, NumPy 2.0.2, SciPy 1.18, pandas 2.2.3).
- Sources used for the basis column: Hastie, Tibshirani and Friedman, *Elements of Statistical Learning* (ESL) 7.2, 7.10, 7.10.2; James et al., *An Introduction to Statistical Learning* (ISLR) 5.1; Bengio and Grandvalet (2004, JMLR 5); Burman (1989, Biometrika 76); Cawley and Talbot (2010, JMLR 11); Varma and Simon (2006); Bergmeir and Benítez (2012); López de Prado, *Advances in Financial Machine Learning* (AFML) ch. 7; Kaufman et al. (2012); Brown et al. (1992); Shumway (1997); Elton, Gruber and Blake (1996); Lo (2002); Bailey and López de Prado (2014); Gelman and Loken (2013); Chow (1960); Casella and Berger 5.3 and 5.5; the scikit-learn 1.6.1 and pandas documentation, each behaviour run in the script.

## Verdict

The course teaches the right methods. Nested CV, walk-forward folds, the purge of `h - 1` rows a side, the pipeline rule, point-in-time universes and the best-of-N haircut are all stated correctly, and every figure tied to a simulation was reproduced. All 44 code solutions reject my leaking, look-ahead and in-sample programs at test 1.

Three findings are serious. The leave-one-out screen keys a statement about noise that a simulation of the lesson's own setting contradicts. The paired-folds homework explains pairing with a claim its own hidden tests contradict. One quiz key in lesson 11 is right only if a delisted firm matched the survivors until its last month, which the lesson's own delisting rule forbids.

| Severity | Serious | Minor | Total |
|---|---|---|---|
| wrong | 3 | 6 | 9 |
| imprecise | 0 | 9 | 9 |
| misleading | 0 | 2 | 2 |
| Total | 3 | 17 | 20 |

Findings 1 to 19 are from the blind read. Finding 20 was added after the overlap read and is marked so.

Ledger rows: 3,171. Verdicts: correct 3,111, wrong 19, imprecise 20, misleading 19, unverified 2 (one figure on two rows; see Unverified). Finding 16 covers six `test-N` lines and finding 17 covers eighteen `byKey.error` lines, so rows outnumber findings.

## Findings

Pattern: `N. file | JSON path | severity | problem | evidence and basis | exact fix`. Every fix is paste-ready text. Script check ids are in brackets.

1. `l2-rotating-folds.json` | `screens[5].widget.options[0].text` (keyed), `.options[1].why`, `.hints[2].text`, `.feedback.correct`, `.explain.text` | **wrong, serious** | The keyed option says the 200 nearly identical leave-one-out models "make the estimate noisy", and the feedback says "no less noise". For the lesson's own model (least squares, 200 loans, 3 features) leave-one-out is the least noisy of the choices in the table. | Simulation [l2.S5 FINDING 1], 2,500 datasets: sd of the CV estimate is 0.0208 for 5-fold, 0.0206 for 10-fold and 0.0205 for leave-one-out; the paired z of Var(LOO) minus Var(5-fold) is -3.5 (-5.9 in a second run of 3,000, and -3.0 against 10-fold). With 40 rows and 8 features the gap is wide: 0.41, 0.36, 0.34. Burman (1989) derives the same ordering for linear regression; Bengio and Grandvalet (2004) explain why the folk argument fails. ISLR 5.1.4 states the opposite as a general rule, so the content repeats a textbook claim that does not hold for a stable fit. The honest statement is that the noise barely changes. | `options[0].text`: "Each model trains on 199 of 200 loans, so little bias. But it takes 200 fits, and the estimate is hardly steadier than 10-fold’s". `options[1].why`: "Every $k$ tests every loan once. LOO adds training rows, at the price of $n$ fits, and its average is hardly steadier." `hints[2].text`: "Training on $n - 1$ rows cuts the bias. The noise barely changes: here LOO spreads only 1% to 2% less than 5-fold." `feedback.correct`: "Low bias, high cost, and almost no gain in steadiness." `explain.text`: "LOO trains on 199 loans each time, so it barely underestimates what a 200-loan fit can do. But it needs 200 fits, and on data like these its estimate spreads only 1% to 2% less than 5-fold’s. That is why $k = 5$ or $k = 10$ is the usual choice."

2. `l5-shuffling-lies.json` | `screens[1].explain.text`; also `summary.ideas[0]` and `review-2.json` `items[0].explain.text` (imprecise) | **wrong, minor** | "With 1,000 days the share is nearly all of them." In five shuffled folds a test day has each neighbour in its own fold with chance about 0.2, so both neighbours train the model about 64% of the time. The 13 of 15 on the strip comes from a hand-made layout with no two neighbours in one fold. | Simulation [l5.S1 FINDING 2], `KFold(5, shuffle=True)` on 1,000 days, 40 seeds: 64.5% of test days have a training day on both sides and 96.1% on at least one. Derivation: $0.8^2 = 0.64$ and $1 - 0.2^2 = 0.96$. The lesson's own screen 3 gives 69% for the nearest row in feature space. | `screens[1].explain.text`: "You found 13 of 15 test days sandwiched between training days. With 1,000 days in five shuffled folds the share is about 64%, and 96% have a training day on at least one side. A shuffled fold is mostly days whose yesterday or tomorrow was in training." `summary.ideas[0]`: "Shuffled folds put most test days next to training days, so a model can copy its neighbours." `review-2.json` `items[0].explain.text`: "With autocorrelation of 0.9 most shuffled test days have their yesterday or tomorrow in training. Only the time-ordered split matches how the model will be used."

3. `homework-1.json` | `items[1].explain.text` | **wrong, serious** | "Pairing on identical folds cancels the fold-to-fold noise both models share. The differences therefore vary far less than the raw scores." The item's own hidden tests contradict the second sentence, and a learner carries it away as a rule about paired comparisons. Pairing removes only shared noise, which is large for close settings and small or negative for distant ones. | Recomputed on the item's tests [homework-1 h2 FINDING 3]: for $\alpha$ 1 against 30 the differences have sd 0.027 while the raw fold scores have sd 0.029 and 0.015; for 100 against 10 the differences have sd 0.068 against 0.057 and 0.021 (the two sets of fold scores correlate at -0.38); for 0.1 against 1000, 0.152 against 0.052 and 0.183. On the same loans $\alpha$ 1 against 3 gives 0.002 against 0.029 and 0.027. Derivation: $\text{Var}(a - b) = \text{Var}(a) + \text{Var}(b) - 2\,\text{Cov}(a, b)$. | "Pairing on identical folds cancels the fold-to-fold noise two models share. For close settings that is nearly all of it: $\alpha = 1$ against 3 differ with sd 0.002, against 0.03 for each raw score, while 1 against 30 keeps 0.027. A model compared with itself gives exactly (0, 0), a useful sanity check."

4. `l11-dead-companies.json` | `quiz[1]`: `.prose`, keyed `.widget.options[0].text`, `.widget.options[2].why`, `.feedback.correct`, `.explain.text` | **wrong, serious** | The key "About 0.1 point a year" counts only the final month's −50% ("one firm of 46, in one month of 120"). A backtest of today's members leaves out the firm's whole history. Under the lesson's own rule a firm is delisted at −50% only after falling below 40% of its start, so that history is poor and its omission lifts every month. The last sentence, "A death on the last day costs little; deaths in the middle cost years of losses", is the wrong way round on this measure. | Simulation [l11.q-last-day FINDING 4], 300 panels from `make_panel`, 202 firms delisted in the last eight months: leaving one out of the survivors' average lifts 12 times the mean monthly return by 0.52 points a year (sd 0.05). Its final month alone accounts for 0.12. A firm that died by month 60 lifts it by 0.40. Derivation: lift = (survivors' mean − the firm's mean)/46 a year, and the firm's mean is about −9% a year. The key is right only if the firm matched the survivors until its last month, a case the panel cannot produce. | State that case. `prose`: "Edge case. Suppose a 46th firm matched the other 45 for ten years, then is delisted in the final month at −50% when a fraud comes to light. A backtest of today's members leaves it out." `explain.text`: "Leaving it out lifts the last month's average by about $0.5/46 = 1.1\%$. Annualised as 12 times the mean of 120 months, that is about 0.1 point. A firm that slides for years before it is delisted costs more: on our panel, leaving out one late death lifts the mean by about 0.5 point a year." The key, the other options and their lines then stand.

5. `l11-dead-companies.json` | `screens[1].explain.text` | **wrong, minor** | "The two lines part as firms die, from month 30 to month 114". The chart's lines part from the first month. Survivors are selected on their whole history, not from the date of each death. | Chart values [l11.S1 FINDING 5]: at month 29, before the first delisting in month 30, today's 45 already lead all 60 by 12.7% (5.8% at month 12). Screen 2 of the same lesson reports that the dead firms averaged −17.7% a year while listed. | "The lines part from the first months: the firms that will die are already falling, and by month 29 today's 45 lead by 13%. The first firm is delisted in month 30 and the last in month 114, leaving 45. All 60, rebalanced each month and including each delisting loss, turn £100 into £207.00, against £367.24 for today's 45."

6. `l5-shuffling-lies.json` | `screens[9].hints[1].text` | **misleading, minor** | "Look for a target whose autocorrelation is near 0 at every lag." That describes option `ret` ("Daily returns with $\hat\rho(k)$ near 0 at every lag"), which the item keys wrong. | The option's own `why` line and the key (a cross-section with no order) [l5.S9 FINDING 6]. | "A time series has an order even when its autocorrelation is near 0. Which option is not a time series?"

7. `l12-too-many-models.json` | `screens[4].explain.text`, `screens[4].hints[2].text` | **wrong, minor** | Printed arithmetic: "$\sqrt{0.1} = 0.32$, so the mean best is $0.32 \times 1.25 = 0.39$". The product shown is 0.40. The hint's $\sqrt{0.1} \times 1.25$ is 0.395, which also prints as 0.40. | Exact: $0.3162 \times 1.2475 = 0.3945$ [l12.S4 FINDING 7]. The keyed 0.39 is right; the working is not. | `explain.text`, first sentence: "Each try is a shared part plus an independent part with spread $\sqrt{0.1} = 0.316$, so the mean best is $0.316 \times 1.2475 = 0.39$." `hints[2].text`: "Only the independent part, with spread $\sqrt{0.1} = 0.316$, can be chosen on: $0.316 \times 1.2475 \approx 0.39$."

8. `l12-too-many-models.json` | `screens[7].prose`, `summary.formula.note` | **imprecise, minor** | "Their best Sharpe averages a little under" the rule of thumb. The mean best is 28% under at $N = 10$, 20% at $N = 40$ and 17% at $N = 100$. In this lesson's own note that is the difference between a haircut that leaves 0.05 and one that leaves −0.27. | $E[\max]/\sqrt{2\ln N}$ = 0.717, 0.796, 0.826 by numerical integration [l12.S7 FINDING 8]. The bound itself is correct (Boucheron, Lugosi and Massart 2.5). | `screens[7].prose`: replace "averages a little under" with "averages about a fifth under". `summary.formula.note`: "T in years; the simulated mean is about a fifth lower: 1.25 against 1.57 for 40 tries over 3 years."

9. `l3-tuning.json` | `screens[3].prose`, `screens[3].explain.text` (the convention is reused in `review-1` r5, `problems-1` van 3 and `l3` screen 6) | **imprecise, minor** | The lesson names a one-fold-sd rule "the one-standard-error rule" and says textbooks "often" use $\text{sd}/\sqrt{k}$. The rule of Breiman et al. (1984) and ESL 7.10 is defined with the standard error. The claim that $\text{sd}/\sqrt{k}$ understates the noise is true, but the fold sd is not the better estimate of it: it is nearly twice the true noise of the mean. A learner should know the course's band is a wider variant. | Simulation [l2.S10 and l3.S3 FINDING 9], 300 books of 400 loans: true sd of the 5-fold mean 0.0150; mean fold sd over $\sqrt 5$ 0.0124; mean fold sd 0.0277 (1.8 times the truth). | `screens[3].prose`, second sentence: "The **one-standard-error rule**, in the form we use, takes the simplest model whose mean is within one fold sd of the best." `screens[3].explain.text`: "Every mean below the line is within fold noise of the best, so we prefer the most shrunk, $\alpha = 30$. The textbook rule uses the standard error $\text{sd}/\sqrt{k}$, which Lesson 2 showed runs too small. We use the plain fold sd instead: a wider, more cautious band, nearly twice the true noise of the mean."

10. `l3-tuning.json` | `screens[0].explain.text` | **wrong, minor** | "Training error only falls as $k$ shrinks". The chart's own training series rises from $k = 8$ to $k = 7$ (0.2094 to 0.2130) and from 29 to 28. Training error of k-NN is 0 at $k = 1$ but is not monotone in $k$. | The series on the screen [l3.S0 FINDING 10]. | First sentence: "Training error is 0 at $k = 1$ and tends to fall as $k$ shrinks, so it always points to $k = 1$."

11. `l7-purging.json` | `screens[7].explain.text`, `screens[7].widget.options[2].why` | **imprecise, minor** | "An embargo is a choice about features: size it to their lookback". The lesson's own experiment uses an embargo of 5 with features that look back 60 days, and its own quiz counts 59 touched rows. The rule and the practice on the page disagree, with no word on why 5 was enough. | Counted [l7.S7 FINDING 11]; screen 5 reports that the embargo of 5 moved the score by under 1%. AFML 7.4.2 sizes the embargo as a small share of the sample for serial correlation, not by a lookback. | `screens[7].explain.text`: "With $h = 1$ the two scores are identical, 4.9685. An embargo is a choice about features: a full one covers their lookback, 59 rows for our 60-day average, even if that is longer than the block. Our embargo of 5 covered only the 5-day average, and moved the score by under 1%." `options[2].why`: "It is legal; it just throws away training data. A full embargo covers how far the features look back, whatever the block length."

12. `homework-3.json` | `items[2].prose` | **imprecise, minor** | The sign-agreement formula $\tfrac12 + \arcsin(\rho)/\pi$ is stated for any bivariate normal pair. It needs zero means. | Simulation [homework-3 h-encode-hit FINDING 12], $\rho = 0.2$: 56.4% agreement with zero means, 75.8% with both means at 1. Sheppard's orthant formula (Cramér, *Mathematical Methods of Statistics* 21.12). | First sentence: "When a feature and a label are bivariate normal with zero means and correlation $\rho$, the chance their signs agree is $\tfrac12 + \arcsin(\rho)/\pi$."

13. `homework-2.json` | `items[3].explain.text`, `items[3].feedback.correct` | **imprecise, minor** | "it is 3.5 below the earlier 58%" divides by one fold's standard error, as if the 58% were known. It is the mean of four folds with its own noise. | $(0.58 - 0.47)/(0.0316\sqrt{1 + 1/4}) = 3.1$ [homework-2 h-z FINDING 13]. The keyed −1.3 and the slip −3.5 stand. | `feedback.correct`: "About 1.3 below the base rate, and about 3 below its own earlier level." `explain.text`: "The standard error is about 0.032, so 47% is 1.3 below the base rate: not a loss you could prove. But it is 0.11 below the earlier 58%, about 3 standard errors once the noise in that 58% is counted. Watch the next fold before switching off."

14. `l10-scaling-with-future.json` | `quiz[2].widget.options[3].why`, `quiz[2].widget.options[2].why` | **imprecise, minor** | "for many linear models it is small". For least squares and ridge the forecasts, scaled back, are identical whichever rows set the label's mean and spread. The leak bites where the model or the score is not scale-equivariant. The sister item q-ols makes this distinction for features; this one does not. | Run [l10.q-target-scale FINDING 14]: the largest change in a back-scaled forecast is $10^{-15}$ for `LinearRegression` and `Ridge(alpha=10)`. Derivation: both estimators are linear in $y$ with an unpenalised intercept. | `options[3].why`: "Its size depends on the model. Least squares and ridge give the same forecasts once scaled back; a score in z units, a sign rule or a lasso does change. It is still a leak." `options[2].why`: "Scaling back with full-sample numbers still uses test labels, even where the forecasts come out the same. Fit the target's scaler on training labels."

15. `problems-3.json` | `items[0].parts[3].feedback.byKey.leaky` | **wrong, minor** | "no test week is beyond 2.31 sds". The largest leaky z-score is 2.30. | $(24 - 15.75)/3.5795 = 2.3048$ [problems-3 disputes 4 FINDING 15]; 2.31 comes from dividing by the rounded 3.579. | "With the nightly job's scaler no test week is beyond 2.30 sds, so it flags none. That scaler was fitted with the test weeks in."

16. Six `feedback.byKey.test-N` lines | paths below | **wrong, minor** (session 14 ruling: a `test-N` line whose named mistake first fails another test) | Each line names a mistake that, under the page grader, first fails an earlier test, so the learner who makes it sees the generic line. | Measured with `grade-all.mjs --code` on scratch copies carrying my programs as `mutants` (section Code widgets) [FINDING 16, six checks]. | (a) `l1-holding-back.json` `screens[9]`: delete `test-6`; add `"test-3": "A log that never uses the test rows is not touched. That includes the empty log."` (b) `l2-rotating-folds.json` `screens[3]`: delete `test-6`; add `"test-3": "For 11 rows in 3 folds the sizes are 4, 4, 3: the first $n \\bmod k$ folds take the extra rows."` (c) `l9-knows-the-answer.json` `screens[3]`: delete `test-2` and `test-7`; add ``"test-1": "Six of the eight features pass. Keep those known on day 0 itself (use `<=`), and return the names sorted."`` (d) `l9-knows-the-answer.json` `screens[4]`: add ``"test-2": "Your centred value on day 10 is not centred. Pass `center=True` so the window sits around day $t$."`` and set ``"test-5": "Your centred column has values in its last 10 rows. A centred window needs future days, so those rows stay empty: do not set `min_periods`."`` (e) `homework-3.json` `items[7]`: delete `test-3`; add ``"test-1": "The clean case has a feature known on day 0. That is not a leak: use `>` for target leaks."``

17. Eighteen `feedback.byKey.error` lines | `l1` screens 4, 5; `l2` screens 3, 8, 9; `l3` screens 5, 8; `l4` screens 5, 7; `homework-1` item 0; `l5` screens 4, 6; `l6` screens 3, 7, 8; `l7` screens 3, 8; `l8` screen 8 | **misleading, minor** (session 14 ruling) | Every line begins "Your code stopped with an error" and names a run-time mistake (an unfilled `...`, a wrong grid key, slices of unequal length, an empty list). The key `error` fires only when the code fails to load. A run-time stop inside test N shows `test-N` or the generic line, so these lines are never shown for what they describe. | `docs/AUTHORING.md`, engine pass 7 remainder, point 2. Confirmed for `l8` screen 8: a program that raises on the empty list first fails test 7 under the page grader, not `error`. [byKey.error FINDING 17] | In each of the 18 widgets rename the key `error` to `test-1`, text unchanged (none has a `test-1` line; a starter-style stop raises in the first test). For `l8-regime-shift.json` `screens[8]` use `test-7` instead, since its line is about the empty list, which is test 7.

18. `homework-2.json` | `items[7].model` ("How large" paragraph), `items[7].rubric[2].text` | **imprecise, minor** | "On daily returns any honest $R^2$ above 0.01 would be remarkable" and the rubric's "honest daily R²". The note's label is a 20-day forward return. The yardstick for that horizon is a few per cent, not the daily one, though 0.18 is far beyond either. | Campbell and Thompson (2008, RFS 21): out-of-sample monthly $R^2$ of about 0.5% to 1% is already economically large. No script check (wording). | Model: replace the sentence with "For a 20-day return an honest $R^2$ of a few per cent would already be remarkable." Rubric: "Says the inflation is large and upward: an honest $R^2$ near zero, hit rate near the base rate".

19. `l6-walking-forward.json` | `screens[0].prose` | **imprecise, minor** | "rolling (1), which keeps only the two latest blocks". In fold 2 the caption says 332 days while the shading shows blocks 1 and 2, which hold 336. With `max_train_size=332` fold 2 trains on days 4 to 335. | `TimeSeriesSplit(5, max_train_size=332)` on 1,000 rows; blocks are 170, 166, 166, ... No script check (picture against caption). | "…Then switch the window from expanding (0) to rolling (1), which keeps only the latest 332 days, about two blocks."

20. `l7-purging.json` | `screens[5].feedback.correct` | **imprecise, minor** (added after the overlap read; the class is finding 12 of `review-problems-validation-1-3.md`, fixed there for `problems-2` only) | "The unpurged score was about 19% too kind." The purge raises the error by 19.4%, measured from the unpurged score. The course measures flattery against the honest score (`l4` screen 11 keys it that way, and this screen's own slip `down` is that figure): 16.2%. | $1 - 5.8928/7.0351 = 0.162$ [l7.S5 FINDING 20]. | "Purging raised the error by about 19%."

### Unverified

`l10-scaling-with-future.json` `screens[5]` (caption and explain): "Target encoding: 0.45", the mean inflation of 5-fold CV $R^2$ over 20 seeded datasets. Scale 0.00, PCA 0.00 and selection 0.74 stand (ESL 7.10.2; selection reproduced at 0.739 over seeds 1 to 20). The 0.45 could not be reproduced: no content file or committed script holds the encoding's design, and the author report gives the figure only. My own designs (200 noise rows, 50 to 100 categories) give 0.6 to 1.0, so the order and the lesson's conclusion hold, but the printed value is not established. Not counted in the severity table. Action: commit the generator in a number script (inbox bullet).

## Watch list

- **Numeric slips recomputed from the named mistake.** Every `wrong[]` value in the 21 files was recomputed: 234 numeric slips on 106 numeric widgets, 119 of them in the script (with 124 key and figure checks), the rest by hand during the read (whole-number and reading slips). No slip names a mistake that gives another value. Slips that share a band with a key: none (grade-all: 0 `wrong-grades-right`, 0 `wrong-misrouted`).
- **Keys, accept figures and printed figures.** All keys recomputed. Two printed figures are false at their printed precision: findings 7 and 15. The validator prints no `[shown-arithmetic]` warning on these files.
- **Canvas hints that quote a label or position.** `l10` screen 1 asks for day 8 to be dragged from 41 to 60 on a number line with step 5 from 10: 60 is on the grid, and the caption is derived from the point, so the quoted 30.4 renders. `l1` screen 1 and `l11` screen 1 quote slider positions that exist (share 10 to 50, month 0 to 120). `l12` screen 1 quotes N = 15 and 14, both on the slider.
- **Code widgets.** See the next section. Six `test-N` lines are `wrong` (finding 16); eighteen `byKey.error` lines are `misleading` (finding 17).
- **Lesson pointers.** "Lesson 2" in `l1` (screens 5, 7) and `l3` (screen 3), "Lesson 4" in `l3` screen 7, "level 2" in `l1` to `l3`, "the next lesson" in `l5` to `l7`, "two lessons ago" in `l7` screen 10 (lesson 5), "the last lesson of this level" in `l6` screen 10 (lesson 8), "Lesson 9", "Lesson 10", "Lesson 11" and "Lesson 12" in level 3 all match the level map. *Twenty tests, one false alarm* is `testing/l9-twenty-tests`; the 1.12 for the best of 100 over 5 years is in `testing/l11-is-sharpe-real`; "the probability course" for survivorship is `conditional/l25-survivorship`.
- **Hypotheses a learner would drop.** Exchangeability is stated on the first screen of lesson 1 and again where shuffling fails (lesson 5). Normal errors are stated with $\text{Var}(e^2) = 2\sigma^4$. Independence of tries is stated with the best-of-N figures, and lesson 12 screen 4 treats the correlated case. One dropped hypothesis: zero means in finding 12.
- **Conventions.** `np.std` divides by $k$ (said in `l2` screen 8 and `problems-1`); Sharpe annualised with 252 days (said in `l12` screen 2); hit rates compared with the base rate, not 50% (said in `l5` quiz and `l8`); one-sided Bonferroni (said in `homework-3` and `problems-3`); the label of row $t$ covers days $t + 1$ to $t + h$ (said in `l7` screen 0). The one convention that departs from standard usage is the fold-sd band of finding 9.

## Code widgets

Method: 91 of my own programs were injected as `mutants` into scratch copies of the files and run with `node tools/grade-all.mjs --root <scratch> --file <path> --code --local-cdn <pkgs>` (Pyodide 0.27.7, the page's grader). The run reports a program only when it passes every test or first fails another test than the one I named. Baseline on the real files: 44 Python widgets, 0 failures.

Leakage, look-ahead and in-sample tuning, all rejected at hidden test 1:

| Widget | My wrong program | First failing test |
|---|---|---|
| `l1` S5 | scores the training rows; fits on all rows then scores the test rows | 1, 1 |
| `l2` S8, S9 | in-sample MSE of one fit; leave-one-out that fits on every row | 1, 1 |
| `l3` S5, S8 | training error as the curve; alpha tuned on training error; `cv=5` unshuffled | 1, 1, 1 |
| `l4` S5, S7 | returns the inner best; tunes on all rows then cross-validates the tuned model | 1, 1, 1 |
| `homework-1` h1 | search fitted on all rows; `best_score_` as test MSE; nested CV on all rows | 1, 1, 1 |
| `l5` S6 | ordered score on training rows; ordered model fitted on all rows | 1, 1 |
| `l6` S7 | one fit on all rows (look-ahead) | 1 |
| `l7` S8 | purged model fitted on unpurged rows; embargo ignored | 1, 1 |
| `l8` S3 | model fitted on all rows | 1 |
| `l9` S6 | scores on training rows; fits on all rows | 1, 1 |
| `l10` S2, S4, S7 | both scalers on all rows; scales all rows then cross-validates; pipeline given pre-selected columns | 1, 1, 1 |
| `homework-2` h-honest | `gap=0`; embargo dropped from the gap; shuffled `KFold` | 1, 1, 1 |
| `homework-3` h-pit | latest version of all, `as_of` ignored | 1 |

`test-N` lines, my program for each named mistake:

| Line | My program | First fails | Verdict |
|---|---|---|---|
| `l1` S9 `test-4` | two final scores allowed | 4 | correct |
| `l1` S9 `test-6` | no test use counted as touched | 3 | wrong (finding 16a); a program that mishandles only `[]` does reach 6 |
| `l2` S3 `test-6` | remainder dropped; extra rows on the last folds | 3, 3 | wrong (16b) |
| `l3` S6 `test-7` | last qualifying alpha in the list | 7 | correct; a limit built on `max(sds)` also first fails 7 and gets this line (observation) |
| `l4` S10 `test-1` | refits left out | 1 | correct |
| `l9` S3 `test-2`, `test-7` | strict `<`; unsorted | 1, 1 | wrong (16c) |
| `l9` S4 `test-5` | centred column without `center=True` | 2 | wrong (16d); `min_periods` set reaches 5 |
| `l11` S3 `test-2` | counts only firms missing at the end | 2 | correct |
| `l11` S4 `test-2`, `test-4` | `date <= end`; `start < date` | 2, 4 | correct |
| `l12` S3 `test-4` | clipped at 0 | 4 | correct |
| `l12` S6 `test-1`, `test-5` | counts events; a drop removes the trial | 1, 5 | correct |
| `homework-2` h-label-purge `test-3`, `-7`, `-10` | forward-filled gaps; no purge; last `h` rows dropped as unlabelled | 3, 7, 10 | correct (no label filter at all first fails 7, whose line also covers it) |
| `homework-3` h-pit `test-3`, `test-6` | strict `<`; later list position wins | 3, 6 | correct |
| `homework-3` h-audit `test-3` | `>=` | 1 | wrong (16e) |
| `homework-3` h-dead-firms `test-1`, `-2`, `-3` | holds every firm with a return; dead firm dropped in its last month; delisting return replaces the regular one | 1, 2, 3 | correct |
| `l8` S8 `error` | raises on `[]` | 7 | misleading (finding 17) |

Correct alternatives: `np.array_split` folds (`l2` S3), the hat-matrix shortcut for leave-one-out (`l2` S9), a purge without clipping (`l7` S4) and a trailing window shifted back `w // 2` (`l9` S4) pass every test. One reasonable alternative fails: `l1` S4 returning sorted Python lists stops at test 1, because the tests call `.tolist()` on the result.

One wrong program passes every test: `l6` S7 with the mean of fold MSEs in place of the joined score. `TimeSeriesSplit` makes equal blocks, so the two agree, as the lesson's screen 9 says; the tests cannot tell them apart.

## Observations (no verdict)

- `l5` screen 7: the key 6 (training days after the block) equals the count of training days before it, so a learner who counts the wrong side is marked right.
- `l5` quiz q-hit, option `seven`: 58.1% is 8.1 points over a coin and 7.1 over the base rate; the option says "about 7 points better than a coin".
- `l5` screen 10 explain: "let your volatility model copy them" should be "let the paper's model copy them".
- `l8` screen 7 explain: "the two halves" are 1,000 and 500 days.

## Overlap with earlier reads

Read after the blind commit `def6615`: `docs/reviews/review-2.1.md` (section Validation and Leakage, 11 findings and its fix pass), `review-problems-validation-1-3.md` (16 findings and its fix pass), `review-holes-1.6-2.1.md` (no finding on these files), `review-reuse-af-hits-reauthor-validation.md` (re-author note), and the author reports `docs/reports/validation-1.md` to `-3.md`. There is no earlier concept audit of this course.

Conceptual findings of the earlier reads (reuse, voice, layout and placeholder findings left out): `review-2.1` has 5 (the `l5` screen 9 key that let uncorrelated returns be shuffled, the `l5` screen 5 generalisation, "often 3 standard errors" in `l8` q-never, the embargo wording in `homework-2`, the `review-2` r-se band that took its own slip); `review-problems` has 6 (findings 1, 2, 3, 9, 10 and 12). All 11 are fixed at the commit read; I checked each site.

| | Count |
|---|---|
| Conceptual findings by this audit only | 19 |
| By the earlier reads only | 11 |
| By both, same site | 0 |
| By both, same class at another site | 1 (finding 20, prompted by `review-problems` finding 12) |

Of the 9 `wrong` findings, 9 are new to every earlier read. Two lineages are worth knowing. Finding 6 is a hint left stale when the fix pass of `review-2.1` re-keyed `l5` screen 9. Finding 4's sister claim, the independence of resplits in `problems-1`, was caught by `review-problems` finding 2; the lesson-11 quiz was not in its scope.

Convergence: 9 new `wrong` in three levels is above the limit of one, so the course needs a fix pass and another blind round.

## Gates

- `node tools/validate.mjs`: 0 errors (6,442 warnings in the repo; on these files only `key-length`, `prose over 60 words` and ladder-canvas warnings).
- `node tools/run-number-scripts.mjs --only validation` with the venv Python: 4 of 507 scripts run, 4 passed, 0 new failures.
- `node tools/grade-all.mjs --file <each of the 21 files> --code --local-cdn <pkgs>`: 221 widgets checked, 44 Python code widgets run, 0 failures.
- `python docs/reports/validation-L1-3-concepts.py`: exit 1. 375 checks, 24 failing: findings 1, 2, 3, 4 (two checks), 5 to 15, 16 (six checks), 17 and 20. Findings 18 and 19 are wording and have no check. Every other check passes.
- Proof that the fixes close the checks: the script reads `ZQ_VALIDATION_DIR`; on a scratch copy of the 21 files with the paste-ready fixes of findings 1 to 17 and 20 applied it prints 375 checks, 0 failed, exit 0, with no edit to the script.
- No playthrough (content unchanged).
