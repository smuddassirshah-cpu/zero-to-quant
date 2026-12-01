# Concept audit: ensembles (Trees and Ensembles, topic 2.1), levels 1 to 3, round 1

- Commit read: `e38c306`. Branch `audit14-ensembles-1-3`. Auditor: Fable, blind (no review, earlier audit or author report for this course was opened before the first commit of this file).
- Scope: `l1` to `l12`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3` (21 files; the course has no fluency set). Stage 2, full ledger.
- Ledger: `docs/reports/audit-ensembles-1-3-ledger.md`, 3,686 rows: correct 3,654, wrong 13, imprecise 12, misleading 7, unverified 0. The 32 rows that are not `correct` group into the 20 findings below.
- Script: `docs/reports/ensembles-L1-3-concepts.py` (scikit-learn 1.6.1, NumPy 2.0.2), 248 checks, 21 failing by design (one or more per finding), exit 1, about 5 minutes. It recomputes every numeric key and slip, runs every Python code widget's solution against its hidden tests outside Pyodide, replays 17 wrong or alternative programs, refits every chart and table that states a model result, and holds the Monte Carlo checks.
- Sources: Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning* (ESL) ch. 7, 8.7, 9.2, 10, 15; James et al., *An Introduction to Statistical Learning* ch. 8; Breiman et al. (1984) *CART* ch. 3; Breiman (1996, 2001); Friedman (2001, 2002); Strobl et al. (2007); Niculescu-Mizil and Caruana (2005); Lopez de Prado (2018) ch. 7 and 8; Bergmeir, Hyndman and Koo (2018); scikit-learn 1.6.1 documentation and source.

## Verdict

The course is sound on its main lines. Every definition (Gini, entropy, gain, cost-complexity pruning, the bootstrap share, the variance of a correlated average, out-of-bag error, impurity and permutation importance, shrinkage, the negative gradient, the Newton leaf step) matches its source. All 112 numeric keys recompute, 284 of the 285 slips match the mistake they name (finding 6 is the other), and all 44 Python code solutions pass natively and under the page grader. Every empirical ML claim asked for in the assignment reproduces: bagging cuts variance for deep trees and not for stumps; more trees do not overfit; OOB agrees with CV on exchangeable rows and is inflated on overlapping labels; boosting overfits in the number of trees; impurity importance favours a many-valued noise column.

One explanation is false as stated and is the only serious `wrong`: lesson 12's shuffled-folds screen says the larger $t$ "measures a leak", yet on that generator no leak can be measured. One code item accepts the dishonest method it warns against.

| Severity | Serious | Minor | Total |
|---|---|---|---|
| wrong | 1 | 5 | 6 |
| misleading | 1 | 4 | 5 |
| imprecise | 0 | 9 | 9 |
| Total | 2 | 18 | 20 |

## Findings

Pattern: file | JSON path | severity, tag | problem | evidence and basis | exact fix.

1. `l12-trees-on-returns.json` | `screens[9].explain.text`, `.widget.options[0].text`, `.feedback.byKey.fine`, `.hints[2].text`, `summary.trap` | **wrong, serious** | The screen says shuffled folds raise boosting's $t$ from 0.51 to 4.09 because "the returns' mean drifts slowly, and shuffled folds let the trees learn each period from its neighbours", that "the $t$ of 4.09 measures a leak, not an edge", and that "random folds only ever flatter". On this generator none of that is measurable. | Script `l12.shuffle_leak`: over 12 fresh series, boosting's shuffled 5-fold accuracy minus its true accuracy on the next 500 days is +0.008 (se 0.010) with the planted signal and −0.005 (se 0.009) with none; a 20-seed run gave +0.004 (se 0.009) and 0.000 (se 0.006). Script `l12.drift_size`: the drifting mean has sd 0.0002 against a daily vol of 0.012, so it moves P(up) by about one point. Labels are one-day and do not overlap. The table itself is right (`l12.shuffled_table`); the $t$ grows because 980 days are scored instead of 250, which halves the standard error, and because the planted signal is real. Bergmeir, Hyndman and Koo (2018) show K-fold is valid when errors are uncorrelated. The rule (never quote shuffled folds for a trading claim) stands on the first half of the correct option alone. A learner would carry away that a larger shuffled score is by itself proof of leakage. | Text route (recommended, no numbers change). `screens[9].widget.options[0].text`: "Shuffled folds train on days after the ones they score, which no desk can do. Only the walk-forward numbers describe trading". `screens[9].hints[2].text`: "A model that has seen day 401 onwards is not the model you would have had on day 400." `screens[9].feedback.byKey.fine`: "You read the bigger $n$ as better evidence. Those forecasts came from models trained on later days, so 4.09 is not the $t$ of anything a desk could have traded." `screens[9].explain.text`: "Boosting's $t$ rises from 0.51 to 4.09, partly because 980 scored days halve the standard error of 250 and the planted signal is real. But every forecast came from a model trained on later days, which no desk has. With drifting regimes or overlapping labels such folds also flatter, as OOB did in lesson 7, so use time-ordered validation from the start." `summary.trap`: "Shuffled folds on daily data train on the future, so their hit rates and $t$ statistics describe no strategy a desk could have run." Data route (more than a sentence): raise the drift in `make_returns` until shuffling measurably flatters, then regenerate every figure of lesson 12 screens 3 to 12, its quiz, `homework-3` item 2 and `review-3`; the screens to rewrite would be 10 and the summary.

2. `l12-trees-on-returns.json` | `screens[7].widget.options[2].why` | **wrong, minor** | "Logistic loses £204k after costs. Fewer turns do not help a forecast that is wrong more often than not." Logistic does not turn less: it turns most. | Script `l12.logit_turns`: costs are £217k for logistic against £121k (forest) and £69k (boosting); before costs logistic is £13k up. The whole loss is costs. | "Logistic turns its position most, not least. Costs of £217k turn a £13k gain before costs into a £204k loss."

3. `homework-1.json` | `items[5].widget.tests` | **misleading, serious** | The item is "the whole honest procedure", yet a program that picks the depth by test-row accuracy passes all three hidden tests and receives "The honest number ...". | Page grader: `grade-all.mjs --file <copy with mutants> --code` reports `mutant-passes` for `score = model.fit(X_train, y_train).score(X_test, y_test)`; natively script `mut.hw1.i5`. On the three books the test rows and walk-forward CV happen to prefer the same depth. Brief item 5: code that passes while teaching in-sample tuning. The solution itself is right. | Add a fourth hidden test, checked under the page grader (solution passes; the test-tuned program first fails it): `{"setup": "X, y = make_updays(7)", "call": "honest_tree_accuracy(X, y, 300, [1, 2, 3, 5, 8], 5)", "expect": "(2, 0.53)", "compare": "isclose"}`. On that book the test rows prefer depth 8 (0.61). `widget.how`, first sentence: "Check runs 4 hidden tests: three books of up-days from `make_updays(seed)` and the loan book of lesson 3." Add `feedback.byKey.test-4`: "On this book the test rows prefer depth 8, and walk-forward CV picks depth 2. Choose the depth on the training rows only."

4. `l11-gradient-boosting.json` | `screens[7].prose`, `screens[7].widget.solution` (and the table `canvas.params.rows`) | **misleading, minor** | Screen 7 ends "validate on a later block, with a gap", and lesson 7's quiz asks for a gap at least as long as the label window. Screen 8 then trains on days 1 to 960 and validates from day 961, with 10-day labels. | The last 10 training labels use returns of days 961 to 970. Lopez de Prado (2018) ch. 7 (purging). Script `l11.gap`: over 12 series the best validation loss is 0.6930 without a gap and 0.6933 with 10 rows purged, so nothing printed changes; the method shown is still the one the course warns against. | Append to `screens[7].prose`: "With 10-day labels a real run would also drop the last 10 training days, whose labels reach into the block; here we keep the split simple." A code change (fit on `X[:n_train - 10]`) would need new expected values for the four tests.

5. `l4-predicting-numbers.json` | `screens[1].feedback.byKey.r4` | **wrong, minor** | "24% puts the day at 22% with the high days." A split at 24% sends $x \le 24$ left, so that day joins the four calm days. | Script `l4.s1_r4`: left targets 11, 13, 12, 16, 24 (squared error 110.8), right 27, 22, 23 (14); total 124.8, the printed figure. | "24% puts the day at 22% with the calm days, though 24% vol followed it. 124.8 is left, far more than at 20.5%."

6. `l9-fixing-mistakes.json` | `screens[8].feedback.byKey.add-p` (slip value 0.8) | **wrong, minor** | "You treated each number as a probability and added." Adding the three numbers gives 0.30, which is the other slip (`raw`). | Script `l9.s8_slip`: 0.10 + 0.35 − 0.15 = 0.30; the stored 0.8 is 0.5 + 0.30. Watch list: a line naming a mistake that gives another value. | "You added the three numbers to a coin flip's 0.5, as if they were probabilities: $0.5 + 0.30 = 0.8$. The trees add on the log-odds scale; turn the total into a probability at the end."

7. `l8-which-features.json` | `screens[7].explain.text` | **misleading, minor** | "The curve rises from 0.19 to 0.66 between −1 and +1, then flattens. Trees cannot extrapolate past the leverage they saw." The flat part is inside the range the trees saw. | Script `l8.pdp_flat`: the curve is 0.73 at 1.5 and 0.76 at 2.5; training leverage runs to 3.10, with 17 loans above 1.5. The true average risk still rises from 0.85 to 0.96 over that stretch. Sparse tails flatten it, not extrapolation. | "The curve rises from 0.19 to 0.66 between −1 and +1, then flattens. Only 17 of the 400 training loans have leverage above 1.5, so the trees have few splits out there, and past the last one they cannot extrapolate. It is an average over the other features, so it hides effects that depend on them."

8. `l8-which-features.json` | `screens[6].widget.options[3].why` | **wrong, minor** | "Ten shuffles of 400 rows give a standard error near 0.007." | Script `l8.se_shuffle`: the standard error of loan_id's mean drop over ten shuffles is 0.0031. The conclusion stands a fortiori. | "Ten shuffles of 400 rows give a standard error near 0.003. That cannot make 0.08 out of 0."

9. `l5-bagging.json` | `screens[7].widget.options[3].why`; `homework-2.json` | `items[6].widget.options[1].why` | **imprecise, minor** | "The bagged stumps were already flat by 10 trees"; "Bagged stumps are flat after about 10 trees." | Script `l5.stumps_flat`: bagged-stump test error is 0.2425 at 10 and 20 trees and 0.2585 at 50 and 100, ranging 0.2425 to 0.2605 after 10. That swing is wider than the 0.0075 gain the bars show. No trend, but not flat. The lesson's point holds on variance: a stump's prediction variance is 0.010 against 0.129 for a deep tree (`l5.var_average`). | Lesson 5: "You blamed the count. From 10 to 100 trees the bagged stumps only wobble between 0.24 and 0.26, with no trend: every resample splits on leverage." Homework 2: "Bagged stumps show no trend after about 10 trees, only a wobble. More of them change nothing."

10. `l12-trees-on-returns.json` | `screens[11].widget.options[0].text` | **imprecise, minor** | "It wins in two of five folds." | Script `l12.s11_two_of_five`: the forest beats the best constant in three folds (+4, +12, +8 points), ties one and loses one; it is the best of the three models in folds 1, 2 and 5. Screen 11 says "mostly in folds 2 and 3". | Replace the sentence with "Its edge comes mostly from two of five folds."

11. `homework-1.json` | `items[3].explain.text` | **imprecise, minor** | "Thresholds move to the midpoint of the logged values, but every prediction is unchanged." True on the training rows only. | Script `hw1.i3_every_prediction`: the threshold 3.0 becomes exp((ln 2.8 + ln 3.2)/2) = 2.993, so a new loan with leverage 2.995 switches sides. | "The log is increasing, so it keeps the loans' order. The same partitions are available with the same gains. Thresholds move to the midpoint of the logged values, so every training loan keeps its prediction; only a new loan between the two loans beside a threshold could switch sides."

12. `l7-out-of-bag.json` | `screens[5].explain.text` | **imprecise, minor** | "This is what `oob_score=True` does inside the forest", said of a function that skips rows with no OOB tree. scikit-learn does not skip them (screen 4 of the same lesson says so). | Script `l7.s5_skip`: at $B = 5$ sklearn reports 0.6375 with 36 uncovered rows scored as class 0; skipping them gives 0.6566. | Last sentence: "Apart from the skipped rows, which scikit-learn scores as class 0, this is what `oob_score=True` does inside the forest."

13. `homework-1.json` | `items[6].model` | **imprecise, minor** | "It was grown greedily, so it is not the best depth-3 tree, only a good one." Greedy need not be best; it can be. | Script `hw1.i6_greedy`: the greedy depth-2 tree on the 12 loans has no training error, so no tree beats it. Lesson 1 says "need not". | "- It was grown greedily, so it need not be the best depth-3 tree, only a good one."

14. `l1-yes-no-questions.json` | `screens[8].feedback.byKey.test-6`; `l2-good-split.json` | `screens[9].feedback.byKey.test-4` | **misleading, minor** | Each line names a mistake that first fails an earlier test, so the line never shows for it. | Page grader and script `mut.l1.s8.test-6`, `mut.l2.s9.test-4`: sorting `x` alone first fails test 1 (the 12 loans are unsorted); unweighted averaging first fails test 1 (split B gives 0.2778, not 0.1667). The other six `test-N` lines of levels 1 to 3 are reached by their named mistake. | Lesson 1: move the text to a new key `test-1`: "The 12 loans are not sorted by leverage. Pair values and labels with `zip(x, y)` rather than sorting one list alone." Lesson 2: new key `test-1`: "Split B should gain 0.166667. If you got about 0.2778, the sides were averaged without weights." and `test-4`: "Split C should gain only 0.012821: its one pure loan carries a weight of 1 in 40."

15. `l4-predicting-numbers.json` | `screens[3].hints[2].text`, `screens[3].widget.options[0].text` | **imprecise, minor** | "With no limit each training day ends alone in a leaf." The same screen reports 197 leaves for 200 days and a training MSE of 0.16. | Script `l4.s3_alone`: three pairs of days share a vol and cannot be separated. | Hint: "With no limit each training day ends alone in a leaf, unless another day shares its vol, so the forecast equals its own value." Option: "That day's own value, when no other day shares its vol: its leaf then holds that day alone".

16. `l10-small-steps.json` | `screens[2].explain.text` | **misleading, minor** | "Bagging has no such curve worth reading: its trees are not in any order." Lesson 5 reads exactly that curve ("choose $B$ large enough that the curve is flat") and lesson 7 reads OOB error against $B$. | Internal consistency; ESL 15.3.4. | Last sentence: "Bagging's trees are in no order, so its curve only shows when the average has settled; it has no best stage to pick."

17. `l6-random-forest.json` | `quiz[1].widget.options[0].text` | **imprecise, minor** | "The tree must split on one feature picked at random, best threshold or not" reads as if the threshold may be poor. The tree still takes the best threshold on the drawn feature, as the distractor `none` says. | scikit-learn `BestSplitter` with `max_features=1`. | "The tree must split on one feature picked at random, whether or not it is the better one".

18. `l2-good-split.json` | `screens[1].explain.text` | **imprecise, minor** | "$G$ is the chance that two loans drawn from the node at random have different outcomes." That needs draws with replacement. | Script `l2.s1_two_loans`: two distinct loans of the 20 differ with chance 150/380 = 0.395, not 0.375. | "$G$ is the chance that two loans drawn from the node at random, with replacement, have different outcomes."

19. `l1-yes-no-questions.json` | `quiz[0].explain.text` | **imprecise, minor** | "With `random_state=0` scikit-learn picks `lev_copy` here; other seeds pick `lev`." | Script `l1.copies_other_seeds`: of seeds 0 to 19, eleven pick `lev_copy`. | "...; some other seeds pick `lev`."

20. `review-1.json` | `items[2].explain.text`; `l7-out-of-bag.json` | `quiz[2].explain.text`, `quiz[2].widget.accept`; `l12-trees-on-returns.json` | `quiz[2].explain.text` | **wrong, minor** | Three printed chains are false at their printed precision (validator `[shown-arithmetic]` leads). | Script `print.*`: 0.6 × 0.375 + 0.4 × 0.219 = 0.3126; 0.632³ = 0.2524; 0.04 / 0.0316 = 1.266. Keys are unaffected. | Review 1: "right $1 - \tfrac{1}{64} - \tfrac{49}{64} = 0.21875$ on 8. Weighted $0.6 \times 0.375 + 0.4 \times 0.21875 = 0.3125$". Lesson 7 accept: "About 126: $500 \times 0.632^3 = 500 \times 0.252$." and explain: "$0.632^3 = 0.252$, so about 126 of 500 rows." Lesson 12: "$0.04 / \sqrt{0.25/250} = 1.26$."

## Watch list

- Slips: all 285 numeric `wrong[]` values recomputed from the mistake their line names (278 by the script's `key` routine, the rest by named checks). One mismatch: finding 6. `homework-3` item 4 slip 2.53 (the 250-day standard error) has no feedback line, as the validator already warns. `problems-3` `i2p1` slip `fifty` (2.325) holds both routes (2.324 with the coin's standard error, 2.327 with the base rate's) inside its band.
- Keys, accept lines, printed figures: all 112 numeric keys and every table-cell key inside their own band; three printed chains off at printed precision (finding 20); one printed standard error off by a factor of two (finding 8).
- Canvas hints that quote a position: the two drag points (`l4` screen 1, `l11` screen 1) have no `snap` in `app/js/engine/canvas/plane.js`, so 13.0, 12.5 and $F = 0$ are reachable and the captions print them to the precision quoted.
- Code widgets: 44 Python widgets, all solutions pass natively and under the page grader. Nine `test-N` lines: six reached by a program with the named mistake, two not (finding 14), and `homework-1` item 5 `test-7` not reached by either of my programs (no purity check; two hard-coded features), which both pass every test. Wrong-method programs: a look-ahead window and a same-day label fail `l12` screen 2; stopping on training loss fails `l11` screen 8; depth by training accuracy fails `l3` screen 7; tuning on test rows fails `homework-2` item 5 and passes `homework-1` item 6 (finding 3); a stratified K-fold in place of `TimeSeriesSplit` fails `homework-1` item 6. Correct alternative `rng.choice(n, size=n)` passes `l5` screen 6. Two test gaps go to the inbox.
- Lesson pointers: "lesson 1", "lesson 2", "lesson 5", "lesson 6", "lesson 7", "lesson 8", "lesson 9", "lesson 11", "level 2", "screen 1", "screen 2", "screen 3" all match the level map; stat-learning lesson 2 (Training error lies) and lesson 9 (Scaling before you penalise) match; the nine titled pointers (*Resampling your own data*, *Averages settle down*, *Probabilities you can trust*, *Walking forward*, *Why shuffling a time series lies*, *Purging and embargo*, *Predicting tomorrow's direction*, *Features that know the answer*, *Trying too many models*) exist in estimation, limits-thm, stat-learning and validation.
- Hypotheses and conventions: population standard deviation (`np.std`, divide by $n$) is stated where it first matters (`l12` screen 2); rows at a threshold go left, stated (`l1` screen 8); probabilities are averaged, not votes counted, stated (`l5` screen 7); the correlated-average formula states equal variances and equal pairwise correlation (`l6` screen 3, `homework-2` item 9); the base rate for hit rates is the better constant, stated (`l12` screen 6, `homework-3`). Dropped hypotheses: findings 11, 15, 18.

## Empirical claims simulated (all pass unless a finding is named)

| Claim | Check | Result |
|---|---|---|
| Choosing depth on the test set flatters the score | `l3.testset_selection` | optimism 0.006 (se 0.002), 200 books |
| A deep tree's root changes across resamples | `l3.bootstrap_roots` | leverage at the root in 63% of 300 resamples |
| Line beats tree on a slope, tree beats line on a jump | `l4.tree_vs_line_seeds` | 94% and 92% of 200 seeds |
| Gini and entropy nearly always choose the same split | `l2.agree` | same root split in more than 75% of 2,000 random nodes |
| One bootstrap tree is worse than the full-sample tree | `l5.one_bootstrap_tree` | −0.008 accuracy (se 0.001) |
| Bagging cuts variance for deep trees, hardly for stumps | `l5.var_average`, `l5.stump_vs_deep` | variance 0.129 to 0.009 (15 trees); stump 0.010 |
| More trees do not overfit | `l5.curve` | no trend from 40 to 100 trees |
| Pairwise correlation and variance of bagged and $m = 2$ trees | `l6.rho_sigma` | 0.10, 0.147 and 0.04, 0.179 (content 0.11, 0.146 and 0.04, 0.175) |
| $m = 2$ beats $m = 8$ by about 0.7 points | `l6.m_gain` | 0.7 points over 12 books |
| Forest votes are pulled towards 0.5 | `l6.calibration` | table reproduced |
| OOB agrees with 5-fold CV on exchangeable rows | `l7.oob_vs_cv` | all eight figures reproduced |
| Uncovered rows are scored as class 0 with a warning | `l7.no_oob_rows` | confirmed in 1.6.1 |
| OOB is inflated on overlapping labels | `l7.ts_oob` | 0.71 against 0.48 walk-forward, pure noise |
| Impurity importance favours many-valued noise | `l8.noise_bias` | 0.15 against 0.02, all 40 books |
| Training-set permutation importance shows memorisation | `l8.train_perm` | reproduced |
| Correlated twins hide each other's importance | `l8.ablation` | reproduced |
| An XOR interaction gives a flat partial dependence | `l8.xor_pdp` | confirmed |
| Boosting overfits in the number of trees; deep trees sooner | `l9.stages`, `l9.depth4` | reproduced |
| Training error never rises in boosting | `l9.monotone` | 100 rounds |
| Smaller learning rate needs more trees and goes lower | `l10.curves`, `l10.grid` | reproduced |
| Stumps cannot fit an interaction | `l10.regime` and native tests | reproduced |
| Random validation fraction leaks on overlapping daily labels | `l11.daily_leak_mc` | validation gain 0.02, test loss 0.10 above base |
| Shuffled folds flatter on the lesson 12 generator | `l12.shuffle_leak` | **not detected: finding 1** |

## Overlap with earlier reads

Read after commit `8d0f2c7` (findings, ledger and script committed blind): `review-2.1.md` (Trees and Ensembles section and its fix pass), `review-problems-ensembles-1-3.md`, and the ensembles lines of `review-holes-1.6-2.1.md`, `review-delta-ae-2.md`, `review-delta-ae-4.md`, `review-perf-retrofit-6.md`, `review-pass8-hits.md`, `answers-2026-11-03.md` and `fix-pct-keys.md`. No earlier `audit-ensembles*` file exists.

Earlier conceptual findings on these 21 files, all fixed before `e38c306`:

| Earlier read | Finding | State at `e38c306` |
|---|---|---|
| review-2.1 | `l12` screen 4: `gap=1` justified as purging an overlap that a one-day label does not have | fixed; the new sentence is in my ledger as correct |
| review-2.1 | `l3` screen 2: 71% given for the unlimited tree without saying it is the 120-loan tree | fixed; refit in `l3.first120` |
| review-2.1 | `l6` summary: "$p/3$ for regression" against sklearn's regressor default | fixed; correct |
| review-2.1 | `l11` screen 7: "default" validation fraction against 0.2 in the console | fixed; correct |
| review-problems | `problems-2` importance part: sign of a permutation importance flipped | part re-authored |
| review-problems | `problems-3` futures study: "labels overlap" said of a one-day label | fixed |
| review-problems | `problems-3` surprise drift: explanation described a tree that leaves half the residuals | fixed; correct |
| review-problems | `problems-3` surprise drift: MSE "per week" without the hypothesis that weeks earn the cell mean | fixed; the hypothesis is stated |

The other earlier findings on this course are reuse, continuity, tolerance bands, per cent keys, layout and voice, which are not conceptual.

| Conceptual findings | Count |
|---|---|
| Found by this audit only | 20 |
| Found by an earlier read only (all already fixed, so not findable at `e38c306`) | 8 |
| Found by both | 0 |

All six `wrong` findings (1, 2, 5, 6, 8, 20) are new to every earlier read. Two of them sit in text an earlier pass touched without catching: finding 20's `review-1` chain, and finding 1, on a screen whose neighbour (screen 4) the second reader corrected for the opposite fault (claiming an overlap that is not there). None of my findings contradicts an earlier fix.

## Gates

- `node tools/validate.mjs`: 0 errors, 6,441 warnings (100 on this course's files, three `[shown-arithmetic]`, taken into finding 20).
- `node tools/run-number-scripts.mjs --only ensembles`: 3 of 507 scripts, 3 passed.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>` on all 21 files: 0 failures; 44 Python code widgets run.
- `docs/reports/ensembles-L1-3-concepts.py`: exit 1, 248 checks, 21 failing, each tied to a finding above.
- No playthrough (content unchanged).

## Fix pass

Fixer: Opus, branch `fix14-ensembles-1-3` from `ca38f4d`. Every number below was recomputed by the fixer's own scripts (scratch `ensembles-1-3-fix/`), on the course's own generators. No key, slip value or tolerance changed. One hidden test was added (finding 3). No existing test was changed.

1. fixed | I re-ran the simulation with the lesson's own `make_returns`, `boost_fit` and forest. Over 40 fresh threshold series (seeds 200 to 239), shuffled 5-fold accuracy minus true accuracy on the next 500 days: forest +0.006 (se 0.006), boosting +0.004 (se 0.006). Against contiguous unshuffled folds on the same 980 days, which isolates learning from neighbours: forest +0.003 (se 0.003), boosting −0.001 (se 0.004). Over 30 no-signal series (300 to 329), all six gaps (three comparisons, two models) are within 1.5 se of 0. So no leak can be shown on this generator, and I took the text route. Screen 10's correct option, step hint, `fine` and `seed` lines, explanation and `summary.trap` now say that shuffled folds train on later days, which no desk can do. The explanation puts the larger $t$ partly down to 980 scored days ($\sqrt{250/980} = 0.505$ halves the standard error) and to the real planted signal. It names drift and overlapping labels only as the general cases that do flatter (lesson 7). Table and $t$ values are unchanged ($0.0653/0.01597 = 4.09$, $0.0541/0.01597 = 3.39$).
2. fixed | Recomputed with the lesson's own `make_study(4)`, models and costs. Logistic makes £13k before costs and pays £217k in costs over 108 turns (forest 60 turns, boosting 34), for a £204k loss. The option now says it turns most.
3. fixed | Added hidden test 4 (`make_updays(7)`, expect `(2, 0.53)`), under the session AJ rule. Natively and under Pyodide the solution passes and the starter fails. The test-rows program returns `(8, 0.61)` and first fails test 4; walk-forward CV scores depth 2 at 0.568. Added a `mutants` entry with `test: 4`; grade-all passes it, and reports `mutant-wrong-test` on a copy that names test 3. `how` now says 4 tests, and there is a new `byKey.test-4`. The three existing tests are unchanged.
4. fixed | Lesson 7's quiz rule and the label arithmetic agree with the audit. Training day 951's 10-day label covers days 952 to 961, so each of the last 10 training days has a label that reaches into the block. The prose now says a real run would drop them, in two short sentences. Code and expected values are unchanged.
5. fixed | $x = 22 \le 24$ goes left. Left targets are 11, 13, 12, 16, 24 (110.8) and right targets 27, 22, 23 (14), total 124.8. The line now says the day joins the four calm days, though it went on to 24%.
6. fixed | $0.10 + 0.35 - 0.15 = 0.30$ is the `raw` slip, and the stored 0.8 is $0.5 + 0.30$. The line now names that route. The slip value is unchanged.
7. fixed differently | Refit: the curve is 0.732 at 1.5, 0.765 at 2 and 0.762 at 2.5. Training leverage runs to 3.10, with 17 of 400 loans above 1.5, and the largest leverage split in the forest is at 2.71. The generator's average risk rises from 0.842 to 0.963 over that stretch. The second sentence now reads "Only 17 of 400 training loans have leverage above 1.5, too few for the trees to track the risk." That is shorter than the auditor's text and has no extrapolation clause.
8. fixed | `permutation_importance` on the training loans: loan_id's ten drops have sd 0.0099 (ddof 0), so their mean has a standard error of 0.0031 (0.0033 with ddof 1). The text now says 0.003.
9. fixed | Rebuilt the bagged-stump curve: 0.2425 at 10 and 20 trees, 0.2455 at 30 and 40, 0.2585 at 50 and 100. From 10 trees on it ranges from 0.2425 to 0.2605. Both lines now say it wobbles with no trend, and lesson 5 quotes 0.24 to 0.26.
10. fixed | Forest minus best constant by fold, recomputed from the walk-forward run: +4, +12, +8, −6 and 0 points. The sentence now says the edge comes mostly from two of five folds, as screen 11 says.
11. fixed | The midpoint of the logs is the geometric mean, which lies below the arithmetic mean (3.0 becomes 2.993). So only a new loan between the two training loans beside a threshold can switch sides. The last sentence now says so.
12. fixed | In scikit-learn 1.6.1, an uncovered row gets a zero row in `oob_decision_function_`, and argmax scores it as class 0; lesson 7's other screens say so. The sentence now names that exception.
13. fixed | Greedy splitting is not guaranteed to be optimal, but it can be: the greedy depth-2 tree on the 12 loans has no training error. "is not" becomes "need not be".
14. fixed | Natively and under Pyodide, sorting `x` alone and averaging the sides without weights both first fail test 1. In lesson 1 the sorting line moves to `test-1`, worded so that it also reads sensibly for other test-1 failures, and `test-6` goes. In lesson 2 there is a new `test-1` (unweighted split B gives 0.27778) and a neutral `test-4` (0.012821; one loan in 40). Each widget has a `mutants` entry with `test: 1`.
15. fixed differently | 197 leaves for 200 days and a training MSE of 0.16 mean that three leaves hold tied vols. The hint gains its own sentence, "Days that share a vol share a leaf." The option is now "That day's own value, unless another day shares its vol". The auditor's option wording tripped the validator's `[key-length]` giveaway check, and its hint ran over 20 words.
16. fixed | Lesson 5 tells the learner to read the bagging curve until it is flat. Bagging has no best stage, because each prefix is just a smaller average. The last sentence now says so.
17. fixed differently | With `max_features=1`, scikit-learn's `BestSplitter` draws one feature and still takes its best threshold. The option now reads "It splits on one feature drawn at random, even the weaker one", because the auditor's wording tripped `[key-length]`.
18. fixed | Two distinct loans of the 20 differ with chance $2 \cdot 15 \cdot 5/380 = 0.3947$; $G = 0.375$ is the chance with replacement. Added "with replacement".
19. fixed | Refit with seeds 0 to 19: ten pick `lev_copy` (seeds 0, 3, 4, 6, 10, 11, 13, 15, 16, 18), not eleven as the finding says. The text now says "some other seeds".
20. fixed | Review 1 now prints exact decimals: $1 - 0.015625 - 0.765625 = 0.21875$ and $0.6 \times 0.375 + 0.4 \times 0.21875 = 0.3125$. Lesson 7: $0.632^3 = 0.252436$, so the text now prints 0.252, and $500 \times 0.252 = 126$. Lesson 12 now prints $0.04/\sqrt{0.25/250}$, which is 1.2649. Keys are unchanged.

Concepts script: the 21 checks that tested the old wording now test the corrected wording against the same computation. l4.s1_r4 and mut.hw1.i5 pass unchanged, and the other 19 were rewritten. Two of the rewrites corrected the check's own logic as well as its wording. `mut.l1.s8` and `mut.l2.s9` now ask that the line naming the mistake sits at the test that program first fails. `l12.shuffle_leak` passes only if screen 10 claims no leak that the simulation cannot show. No other check changed. With `OMP_NUM_THREADS=1` (HistGradientBoosting threads oversubscribe a loaded machine) the run takes 81 s.

Gates (from `app/`): validator 0 errors, 6,438 warnings. This course's three `[shown-arithmetic]` warnings are gone, and the edits add no warnings of a new kind (two new `[key-length]` were avoided by rewording). Voice scan 35: 0 over 35 words, 0 explanations over three sentences. Concepts script: exit 0, 248 checks. `run-number-scripts --only ensembles`: 3 of 3 passed. `grade-all --file --code --local-cdn` on all 14 changed files: 0 failures, mutants included. Playthrough of all 14 changed files, desktop and `--mobile`: all passed.
