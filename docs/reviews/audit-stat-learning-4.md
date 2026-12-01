# Concept audit: stat-learning L4 (Other learners), round 1 (blind)

Blind commit: `1fe0d93`. Branch `audit-s15-stat-learning-4`. Auditor: Fable, with no sight of the earlier reviews, audits, ledgers, author reports or the inbox until the ledger, script and findings below were committed.

## Files read

All of `app/content/courses/stat-learning/`: `l15-widest-street.json`, `l16-groups-nobody-labelled.json`, `l17-a-small-network.json`, `l18-bending-the-line.json`, `l19-which-learner.json`, `review-4.json`, `homework-4.json`, `problems-4.json`, `fluency-l15-widest-street.json`, `fluency-l16-groups-nobody-labelled.json`, `fluency-l17-a-small-network.json`, `fluency-l18-bending-the-line.json` (l19 has no fluency file). Also `course.json` (level map), and `l4-nearest-neighbours.json` and `l7-shrinking.json` for one course pointer. Stage 2 (`app/content/curriculum.json`): full ledger.

## Sources

- ESL: Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, 2nd ed.: 2.5 (curse of dimensionality), 4.5.2 (optimal separating hyperplanes), 5.2 and 5.2.1 (splines, natural splines), 5.4 (smoothing splines), 7.2 and 7.3 (train, validation, test; bias and variance), 9.1 (additive models), 11.3 to 11.5 (neural networks, back-propagation, starting values, scaling), 12.2 and 12.3 (support vector classifier, kernels), 14.3.6 and 14.3.12 (K-means, hierarchical clustering).
- ISLR: James, Witten, Hastie and Tibshirani, *An Introduction to Statistical Learning*, 2nd ed.: 5.1, 7.4, 7.5, 7.7, 9.1 to 9.3, 10.1, 10.7, 12.4.1 to 12.4.3.
- scikit-learn 1.6.1 and SciPy, by running them: natively (session venv) and in the page runtime (Pyodide 0.27.7 through `tools/code-runner.mjs`).
- Engine rule for code feedback keys: `docs/AUTHORING.md` (engine pass 7 remainder, package 1, item 2) and `app/js/engine/widgets/code.js` line 695.

## Ledger and script

- Ledger `docs/reports/audit-stat-learning-4-ledger.md`: 1,715 rows. Verdicts: correct 1,686, wrong 5, imprecise 10, misleading 14, unverified 0.
- Script `docs/reports/stat-learning-L4-concepts.py`: 577 checks, 20 failing, 12 notes, exit 1. Every failing check is a finding below (1 course pointer, 2 on the seed claim of l17, 3 on "always" in l18, 14 `byKey.error` lines). Every check reads the JSON at its path. Fresh-seed Monte Carlo runs use fixed seeds: 40 street samples, 30 ring samples, 60 stock panels, 20 model seeds for the network, 15 noise samples, 30 impact samples, 30 additive samples, 40 wide pairs, 30 noise pairs, 20 quadrant pairs.
- Code widgets: 14 (12 in lessons, 2 in homework). 95 mutants and the 14 model solutions were run in a native copy of the page harness and again through the page grader in Pyodide; the keys agree for every program.
- Page-runtime check of the network numbers: every network value printed in l17 `screens[8]`, `screens[9]` and in the l19 table and `quiz[0]` reproduces exactly in Pyodide (17 values). Natively they differ by up to 8 rows in 300, as the lessons warn.

## Verdict

| severity | serious | minor | total |
|---|---:|---:|---:|
| wrong | 0 | 3 | 3 |
| imprecise | 0 | 6 | 6 |
| misleading | 0 | 1 | 1 |
| total | 0 | 10 | 10 |

Three findings are `wrong` (five ledger rows). None would leave a learner with a wrong definition, method or graded key: every graded number, slip, key and hidden-test expectation of the level recomputes. The level is sound on margins, the direction of `C`, k-means, linkage, back-propagation, spline counts and choosing on validation.

## What was checked

- Definitions and conventions against ESL and ISLR: margin as $1/\lVert w \rVert$ with edges at $\pm 1$ (ESL 4.5.2); scikit-learn's `C` as a cost per unit of slack and ISLR's `C` as a budget, in opposite directions (ESL 12.8, ISLR 9.15); support vectors on or inside the street; RBF reach and $\gamma$; inertia as the within-cluster sum of squares; single, complete and average linkage; $ab + b$ parameters per layer; the chain rule for one hidden unit; $K + 4$ and $K + 2$ basis counts and `n_knots + degree - 1` columns; natural and smoothing splines; additive models and interactions; the $t$ statistic of a hit rate against a base rate.
- Every graded number and every slip value, recomputed from the mistake its feedback line names (script section 1: 57 numeric widgets with their slips, and the table keys).
- Every table, bar chart and printed score of a fitted model, by running scikit-learn 1.6.1 (script sections 2 to 6).
- Every keyed claim about a model on a data panel, on fresh seeds as well as the lesson's: the effect of `C` on the street; memorising at $\gamma = 1000$; raw against scaled k-means; network width and seed; no edge on noise; knots under an interaction; training $R^2$ against knots; nearest neighbours on wide data over 40 other seed pairs; the linear and additive failures on quadrants.
- Every code widget: solution passes, starter fails, the count in `how` equals the number of tests, 95 wrong programs, the routing of every `byKey.test-N` line and the reachability of every `byKey.error` line.
- Course pointers: l4 (how $k$ was chosen), l7 (validation block), l9 (scaling in a pipeline), l3 (bias and variance), the `validation` course (exists in `curriculum.json`).

## Fix-pass read (round N-1 fix)

Round 1: there is no previous fix to read.

## Findings

1. `l17-a-small-network.json` | `screens[8].feedback.correct` | wrong, minor | "One or two units stay near 0.65; three jump to 0.82; eight reach 0.97" is a seed 0 result stated as a rule about width. | Page runtime, `random_state` 0 to 11: two units score 0.6467, then 0.7833, 0.83, 0.81, 0.7767, 0.8233, 0.7967, 0.8367, 0.8067, 0.79, 0.7867, 0.8267; three units reach 0.9733 on seeds 1 and 6 and 0.97 on seed 8. Natively over seeds 1 to 20 two units have median 0.797 and three units reach 0.93 or more on 10 (script section 4, two failing checks). The widget's own hidden test 6 relies on seed 1 reaching 0.93 with three units. Ruling: a keyed claim about a model must hold on fresh seeds or name its seed. | Replace with: "With seed 0, one or two units score near 0.65, three reach 0.82 and eight 0.97. Other seeds lift two units to about 0.80 and three to as much as 0.97, so the seed matters as well as the width." Basis: the runs above.

2. `l17-a-small-network.json` | `screens[8].prose`, `screens[8].explain.text` | imprecise, minor | The bars are one seed, which the prose does not say, and the explanation gives a geometric reason for 0.82 that does not hold: three units can close the triangle and do so on about half the seeds. | Same runs as finding 1. One or two half-plane units cannot bound a region (true on every seed tried: one unit never passes 0.75). | Prose: replace "The bars show test accuracy as this app's Python computes it." with "The bars show test accuracy at seed 0, as this app's Python computes it." Explain: "A ReLU unit draws one bend line: three can fence the centre in a triangle, and one or two cannot close a region. Three units find that triangle only on some seeds: seed 0 stops at 0.82 and seed 1 reaches 0.97. Eight units gave 0.97, 0.9667 and 0.96 on seeds 0, 1 and 2, so report the spread."

3. `l18-bending-the-line.json` | `screens[5].widget.options[1].why`, `summary.ideas[1]`, `screens[5].widget.options[0].text` | wrong, minor | "More knots always fit the training rows better" and "training $R^2$ only rises" are false as stated. `SplineTransformer` spaces its knots evenly, so the knot sets for different `n_knots` are not nested and training $R^2$ can fall. | On the lesson's own rows `n_knots` 6 gives training $R^2$ 0.96016 and 7 gives 0.96004; it falls 12 times between 2 and 40 knots, and on 30 of 30 fresh impact samples it falls somewhere (script section 5, three failing checks). The five bars shown (2, 3, 5, 10, 40) do rise. Least squares cannot lose fit only when the new columns contain the old ones (ESL 5.2: nested knot sets). | `options[0].text`: "On a validation split carved from the training rows, since training $R^2$ rises across all five bars". `options[1].why`: "You followed training fit. More knots fit the training rows better across these bars, while test fit falls after 3 knots." `summary.ideas[1]`: "Adding knots to those already there never lowers training $R^2$, so it cannot choose them; choose the knots, or a penalty, on a validation split, and distrust the curve beyond the data."

4. `l15-widest-street.json` | `screens[8].prose` | wrong, minor (course pointer) | "as we chose $k$ for nearest neighbours" points at the wrong lesson: l4 chose $k$ by the lowest test MSE and has no validation split. The validation block first appears in l7, for $\lambda$. | `l4-nearest-neighbours.json` never contains "validation"; its `screens[8]` returns "the $k$ with the lowest test MSE", its summary says "Choose $k$ by test error", and `course.json` gives the objective "choose $k$ by test error". `l7-shrinking.json` has "Picking $\lambda$ on a validation block" (script section 2). The mathematics on the screen is right. | Replace the first sentence with: "Choose $\gamma$ on a validation split carved from the training rows, as we chose $\lambda$ for ridge."

5. Fourteen code widgets | `feedback.byKey.error` | misleading, minor | Every `byKey.error` line names a run-time mistake, and the page never shows it for that mistake. The key `error` fires only when the code does not load; an exception inside test N gives `test-N`. A learner with a syntax error is told, for example, that "both functions need a `return`". | In the page grader each named mistake gives: l15 `screens[3]` (no `return`) `test-1`; l15 `screens[6]` (kernel name) `test-1`; l15 `screens[8]` (slices) `test-1`; l16 `screens[4]` (empty group, which is `nan` and no error) `test-6`; l16 `screens[8]` (no `squareform`, which runs without error) `test-6`; l17 `screens[4]` (shapes) `test-3`; l17 `screens[7]` (ReLU) `test-1`; l17 `screens[8]` (an int width is accepted by scikit-learn 1.6.1 and passes every test); l18 `screens[4]` (`lstsq` tuple) `test-4`; l18 `screens[7]` (flat array) `test-1`; l19 `screens[7]` (unpacking) `test-1`; l19 `screens[8]` (slices) `test-1`; homework-4 `items[6]` (two return values) `test-2`; homework-4 `items[7]` (lists) `test-1` (script section 8, 14 failing checks). Basis: AUTHORING, engine pass 7 remainder, item 2. | In all 14, replace `byKey.error` with: "Your code did not load, so no test ran. Check the brackets, colons and indentation, then check again." Keep each hint by adding it as a last sentence of that widget's `feedback.generic`: l15 `screens[3]` "Check that both functions end in a `return`."; l15 `screens[6]` "Check the kernel names and the `return`."; l15 `screens[8]` "Check the slices and the `return`."; l16 `screens[4]` "An empty group's mean is `nan`: guard it with `if (labels == j).any()`."; l16 `screens[8]` "`linkage` needs `squareform(D)`, not the square matrix."; l17 `screens[4]` "`X @ W1.T` needs `W1` with one row per hidden unit."; l17 `screens[7]` "Use `max(0.0, w1 * x)` for the ReLU."; l17 `screens[8]` none; l18 `screens[4]` "`lstsq` returns four things; take the first."; l18 `screens[7]` "A single feature must be a column: `x_tr[:, None]`."; l19 `screens[7]` "Each problem unpacks into four arrays."; l19 `screens[8]` "Check the slices `X[:-n_val]` and `X[-n_val:]`."; homework-4 `items[6]` "Return three things: labels, rounded centres and the rounded inertia."; homework-4 `items[7]` "Turn the inputs into arrays with `np.asarray` first."

6. `l19-which-learner.json` | `screens[6].question`, `screens[6].widget.rows[0][1].answer` | imprecise, minor | The question asks whether each learner's score changes with the units. Two unstated conditions make the keys right: the learner is taken without the scaler, and "changes" means the fitted model, not the score. | Every learner of the lesson sits after `StandardScaler` (`screens[0].prose` and `LEARNERS`), where no score changes. Bare, with one feature multiplied by 1,000, penalised logistic regression changes its fitted probabilities (by up to 0.09 on the street) but its test accuracy on none of street, rings and quadrants; nearest neighbours, the SVM and the network change both; the additive model changes nothing, to $10^{-14}$ (script section 6). | Question: "Without a scaler in front, does each learner's fit change if one feature is measured in different units? Type yes or no."

7. `l19-which-learner.json` | `summary.ideas[1]` | imprecise, minor | "hurt distance-based learners most" is plural, and `screens[6]` counts the SVM as distance-based. The evidence is for nearest neighbours only. | Over 40 fresh wide samples nearest neighbours averages 0.859 and the RBF SVM 0.907, level with logistic regression 0.918 and the network 0.909 (script section 6 note). `screens[3].explain` has it right in the singular. | "Few rows per feature and many noise columns hurt nearest neighbours most, on average over samples; on pure noise every learner sits at the base rate."

8. `l19-which-learner.json` | `screens[7].feedback.byKey.test-6` | imprecise, minor | The line says "one model served more than one cell". Test 6 counts builds, so it also fails a program that calls the factory twice per cell and reuses nothing. | Mutant "twice" first fails `test-6` in the page grader, as does the named mistake "reuse" (script section 8 note). | "Your table is right, but the models built do not number one per cell. Call `learners[name]()` exactly once for each cell."

9. `l16-groups-nobody-labelled.json` | `screens[9].feedback.byKey.x1` | imprecise, minor | The example meant to separate the mean from the median, "12 for 10, 12, 14", has mean 12 and median 12. | Arithmetic. | "You swapped in the median. It minimises the sum of absolute distances; squares give the mean, 34 for 30, 32, 40, whose median is 32."

10. `l15-widest-street.json` `screens[8].widget.tests`; `l16-groups-nobody-labelled.json` `screens[4].widget.tests`; `l17-a-small-network.json` `screens[7].widget.tests` | imprecise, minor (hidden tests pass a wrong program) | Three programs that break the stated contract pass every hidden test: `pick_gamma` that ignores `n_val`; `inertia` that ignores `labels` and takes the nearest centre; `gd_step` that tests `w1 > 0` in place of `w1 * x > 0`. | Page grader: key `null` for each (script section 8 notes). A fourth, `max_iter` left at 200 in l17 `screens[8]`, also passes, but the `how` text discloses that the bands cannot check everything. | Add one hidden test to each (existing tests unchanged; each passes the solution, fails the starter and fails the named program, natively and in the page grader). l15 `screens[8]`: `{"call": "list(pick_gamma(Xr_tr, yr_tr, 0.1, n_val=30))", "expect": "[0.1, 0.9667]", "compare": "isclose"}`, and in `how` "5 hidden tests" becomes "6 hidden tests" with "and one with 30 validation rows". l16 `screens[4]`: `{"call": "inertia(S, [1, 1, 1, 0, 0, 0], [[12], [34]])", "expect": "2968.0", "compare": "isclose"}`, appended last so `test-10` keeps its number, and in `how` "10 hidden tests" becomes "11 hidden tests" with "The very last scores labels that are not the nearest centres." l17 `screens[7]`: `{"call": "list(gd_step(-0.5, 2, -2, 3, 0.1))", "expect": "[-0.9, 2.1, 0.3042]", "compare": "isclose"}`, and in `how` "5 hidden tests" becomes "6 hidden tests" with "and a negative input".

## Overlap with earlier reads

Read after commit `7413a73`: `docs/reviews/review-stat-learning-4.md` (34 findings: 10 wrong, 7 unclear, 17 minor, with its fix pass) and `docs/reviews/review-delta-stat-learning-4.md` (13 findings: 0 wrong, 4 unclear, 9 minor, with its fix pass). The two L1 to L3 audits, `review-problems-stat-learning-1-3.md` and `review-reuse-af-hits-reauthor-stat-learning.md` name no conceptual defect in a level 4 file.

| found by | count |
|---|---:|
| this audit only | 10 |
| earlier reads only | 47 |
| both | 0 |

- All 47 earlier findings were fixed before the blind commit, and this read found none of them still standing: the slips `unsq`, `half` and `order`, the 842.15 sentence, the runtime sentence, the squared-error split, the refit sentence and the 300 spline columns all recompute.
- All 10 findings here are new: no earlier read named the same defect at the same site. New `wrong`: 3 (findings 1, 3 and 4).
- Three of the ten sit on text the fix passes wrote. Finding 7: the first fix pass wrote "hurt distance-based learners most" into l19 `summary.ideas[1]` (its finding 27). Finding 8: the delta fix pass wrote the `test-6` line of l19 `screens[7]` (its finding 8). Finding 1: the first reader measured seed 1 at 0.9733 with three units against 0.82 at seed 0 and used it for a hidden test (its finding 18), but the sentence that states the seed 0 scores as a rule was not questioned.
- Finding 4 contradicts the first reader's continuity note, "validation split from l4": l4 chooses $k$ on test rows and never splits off validation rows.
- Finding 5 (14 `byKey.error` lines) and finding 3 ("always") were in the content at both earlier reads and were passed.

## Gates

- Validator (`node tools/validate.mjs`): 0 errors, 6,495 warnings; `content/manifest.json` restored.
- Number scripts (`run-number-scripts.mjs --only stat-learning`): 8 of 514 scripts, 8 passed, 0 new failures; exit 0.
- Concepts script `docs/reports/stat-learning-L4-concepts.py`: 577 checks, 20 failed, 12 notes; exit 1. The 20 failures are findings 1, 3, 4 and 5. No earlier concepts script covers level 4.
- `grade-all.mjs --code --file` on l15 to l19, review-4, homework-4 and problems-4: 94 widgets and 14 Python code widgets, 0 failures; exit 0. On the four fluency files: 160 draws, 0 failures; exit 0.
- No content was edited, so no voice scan or playthrough was due.
- Inbox: 3 bullets appended blind to `docs/BACKLOG-INBOX.md` under "Raised later (audit stat-learning 4 r1)".
