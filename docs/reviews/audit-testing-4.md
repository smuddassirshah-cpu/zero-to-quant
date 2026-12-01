# Concept audit: testing L4 (session 15, round 1, blind)

Blind commit: 1fe0d93 (branch `audit-s15-testing-4`). Auditor: Fable, with no sight of any earlier review, audit, ledger or author report of this course until the ledger and findings below were committed.

## Files read

All of level 4, every line: `l13-matching-moments.json`, `l14-what-data-can-forget.json`, `l15-sharpness-of-the-peak.json`, `l16-best-possible-precision.json`, `l17-ratio-of-likelihoods.json`, `l18-counts-against-expectations.json`, `review-4.json`, `homework-4.json`, `problems-4.json`, and the four fluency files of the level (`fluency-l13`, `fluency-l15`, `fluency-l17`, `fluency-l18`). Stage 1 (curriculum 1.6, Statistics), so the full ledger applies.

## Sources

- Casella and Berger, *Statistical Inference*, 2nd edition: 6.2 (sufficiency: Def. 6.2.1, Thm 6.2.2, Factorisation Thm 6.2.6, Ex. 6.2.3, 6.2.8, 6.2.9, minimal sufficiency Def. 6.2.11 and Thm 6.2.13); 7.2.1 (method of moments, Ex. 7.2.2); 7.2.2 (maximum likelihood); 7.3.2 (Cramér-Rao: Thm 7.3.9, Cor. 7.3.10, Lemma 7.3.11, Ex. 7.3.13 the uniform, Cor. 7.3.15 attainment); 7.3.3 (Rao-Blackwell, Thm 7.3.17); 8.2.1 (likelihood-ratio tests, Def. 8.2.1, Ex. 8.2.2); 8.3.2 (Neyman-Pearson, Thm 8.3.12); 10.1.2 (asymptotic normality and efficiency of the MLE, Thm 10.1.12, conditions in 10.6.2); 10.2.1 (median, Ex. 10.2.3 and 10.2.4); 10.3.1 (Wilks, Thm 10.3.1 and 10.3.3, Ex. 10.3.4 multinomial); 10.3.2 (Wald and score tests).
- Lehmann and Casella, *Theory of Point Estimation*, 2.5 (information under reparametrisation).
- Agresti, *Categorical Data Analysis*, 1.5 and 3.2 (Pearson and likelihood-ratio statistics, independence, degrees of freedom).
- Chernoff and Lehmann (1954), degrees of freedom when parameters are fitted to the raw data; Chernoff (1954) and Self and Liang (1987), likelihood-ratio tests on a boundary.
- `docs/AUTHORING.md`, engine pass 7 package 1 item (2), for which key a code widget returns; DECISIONS, audit session 14 rulings.

## Ledger and script

- Ledger `docs/reports/audit-testing-4-ledger.md`: 1,974 rows. Verdicts: correct 1,960, wrong 1, imprecise 6, misleading 7.
- Script `docs/reports/testing-L4-concepts.py`: 452 checks, each reading the JSON at its path; fixed seed 20261201. It exits 1 with 11 failing checks, all of them the findings below (findings 1 to 6 and 8; finding 7 is wording with no script check). Run time about 20 seconds.
- Monte Carlo and exact results that support passes (ZQ_VERBOSE=1 prints them): size of the 5-cell Pearson test at n = 250, 0.0497; Poisson goodness of fit with the mean fitted to the raw counts, 0.0489 on 3 degrees of freedom and 0.0223 on 4; homework `gof_poisson` as taught, 0.046; the model answer's 10-cell normality test on 7 degrees of freedom, 0.055 (on 9 it is 0.020); two-variance likelihood-ratio test, 0.0505 under independent normal days and 0.40 under GARCH(1,1) clustering; two-rate exponential test with 40 and 60 fills, 0.0504; exact size of the Poisson test of l17 at n = 50, between 0.04 and 0.06; boundary null, 51% of statistics exactly 0 and a rejection rate of 0.024 at 3.841; normal against Student t, 59% of statistics under 0.01; overlapping 20-day windows, rejection rate 0.60; exact coverage of the review's 95% interval at n = 400, 0.95; Neyman-Pearson checked exhaustively over rejection regions of the binomial count.
- Code widgets: every solution passes, every starter fails, and seven mutants were run through the page's compare rules to see which hidden test each named mistake first fails.

## Verdict

| severity | serious | minor |
|---|---|---|
| wrong | 0 | 1 |
| imprecise | 0 | 3 |
| misleading | 0 | 4 |

Eight findings, none serious. The level states its hypotheses with care: the Cramér-Rao bound carries unbiasedness, regularity and the moving-support counterexample; Wilks' theorem carries the regular model, the interior null and nesting, with quiz items on each; the chi-squared lessons state the expected-count rule, raw counts, independence, and the degree of freedom lost per fitted parameter, including the Chernoff-Lehmann caveat. Every size and coverage claim held under simulation. One sentence is false as stated (finding 1). No graded key, slip value or hidden test is wrong.

## What was checked

- Hypotheses a learner drops. Cramér-Rao (l16 screens 2, 6, 7, quiz 0 and 3; C&B Thm 7.3.9): unbiasedness, support free of the parameter, differentiation under the integral, finite positive information, all stated; the biased n + 1 estimator and the uniform are both used as tests of the hypotheses. Asymptotic normality of the MLE (l15 screen 4; C&B Thm 10.1.12): independence, smoothness, fixed support, interior parameter stated. Wilks (l17 screen 4, quiz 1 and 2; C&B Thm 10.3.3): regular model, interior null, nested models stated; "when the null is true" is not (finding 5). Pearson (l18 screens 2, 6, 7, quiz 2 and 3): null true, expected counts not small, independent counts, raw counts, one degree of freedom per fitted parameter, all stated.
- Conventions. Divisor n for moment estimates, said at l13 screen 2 and repeated wherever a variance is given; upper-tail rejection for chi-squared, said at l18 screen 2; the likelihood ratio written both ways, with the change of orientation announced at l17 screen 4; information per parameterisation (l15 screen 7).
- Every graded key and slip was recomputed from the mistake its line names. Every printed p-value, cut-off and table entry was recomputed.
- Finite-sample against asymptotic statements: l16 screen 3 (median, "for large n"), l16 screen 5 (bound attained only in the limit), l17 screen 5 (three tests agree only in large samples), l18 screen 6 (rule exact when fitted to the cell counts).
- Course pointers: the quoted estimation sentence is in `estimation/l8-volatility-mle.json`; the correlation bound is in `random-vars/l11-moving-together.json`; the homework does contain the second information identity (`h-two-forms`).

## Fix-pass read (round N-1 fix)

Round 1: there is no previous fix. Skipped as the task directs.

## Findings

1. `l18-counts-against-expectations.json` | `screens[2].widget.options[1].why` | wrong, minor | "One of five days will look this extreme by chance" states a certainty. It is false: the most extreme of five weekdays reaches Monday's z only in a minority of years. | Monte Carlo, 200,000 multinomial years of 250 up days over 5 cells: some day has z of at least 1.897 in 0.182 of years, and |z| of at least 1.897 in 0.277. The direction of the point (choosing after looking inflates the evidence) is right; the stated frequency is not. | Replace the why with: "You picked the most unusual day after seeing the data. With five days to choose from, some day looks at least this extreme about one year in four; the overall test answers the question asked." Basis: 0.277 two-sided, script check `l18 s2 Monday why`.

2. `l17-ratio-of-likelihoods.json` | `screens[9].feedback.byKey.error` | misleading, minor | The line names a run-time mistake ("A log of 0 is the usual cause"). A log of 0 raises inside hidden test 8, which gives key `test-8`, and there is no `test-8` line. The learner who makes the named mistake never sees this advice. | AUTHORING engine pass 7 (2): `error` fires only when the code fails to load. Script: the solution with the zero guard removed first fails test 8. Session 14 ruling: such a line is `misleading`. | Set `feedback.byKey.error` to "Your code did not load, so no test ran. Look for a syntax error, such as a missing colon or bracket." Add `feedback.byKey["test-8"]`: "With every count 0 the answer is $2n\lambda_0 = 8$. A log of 0 stops the code: treat $0 \ln 0$ as 0." Add the mutant (the solution with `if total > 0 else 0.0` removed, `"test": 8`) so the validator holds the line to its test.

3. `homework-4.json` | `items[4].feedback.byKey.error` | misleading, minor | "Check that `...` is replaced and that merging never empties the list" names two things that do not give key `error`. An unreplaced `...` returns None and fails test 1. An emptied list would raise inside a test and give `test-N`; in fact the solution with the tail-merge guard `len(obs) > 2` removed passes all four tests. | Same rule and ruling as finding 2; script check `hw h-gof-code byKey.error`. | Replace with: "Your code did not load, so no test ran. Look for a syntax error, such as a missing colon or bracket."

4. `l13-matching-moments.json` `screens[8].feedback.byKey.error`, `l15-sharpness-of-the-peak.json` `screens[9].feedback.byKey.error`, `l18-counts-against-expectations.json` `screens[9].feedback.byKey.error` | misleading, minor | "Your code stopped with an error. Check that every `...` is replaced." An unreplaced `...` is valid Python and raises nothing: the function returns None and the first test fails, key `test-1`. So the line is shown only for a load failure, where its advice points at the wrong cause. | Script: each starter, with every `...` in place, loads and first fails test 1. The same line was already replaced in two L1 to L3 lessons of this course by the wording below. | Replace all three with: "Your code did not load, so no test ran. Look for a syntax error, such as a missing colon or bracket."

5. `l17-ratio-of-likelihoods.json` | `screens[4].prose` and `summary.ideas[1]` | imprecise, minor | Wilks' theorem is stated with its regularity and interior conditions but without "when the null is true". The chi-squared limit is the null distribution only. | C&B Thm 10.3.1 and 10.3.3 both say "under H0". Script: with the true mean 2.4 against the null 2, the same statistic has mean 4.7 and passes 3.841 in 0.48 of samples. Pearson's statistic in l18 screen 2 does say "When the null is true". | Prose, replace the Wilks sentence with two: "**Wilks' theorem**: take independent observations from a regular model, with the null value inside the parameter range. When the null is true, $-2\ln\Lambda$ is approximately $\chi^2$ for large $n$, with as many degrees of freedom as the null fixes parameters." Summary idea: "Wilks: take independent data from a regular model, with the null inside the range. When the null is true, $-2\ln\Lambda$ is approximately $\chi^2$ for large $n$, with degrees of freedom equal to the parameters the null fixes."

6. `l13-matching-moments.json` | `screens[9].prose` (and `screens[9].explain.text`, "as the cross-section says") | imprecise, minor | A Beta prior for a strategy's true hit rate is matched to the mean and variance of "the hit rates" of 200 strategies. That is right only if those are long-run hit rates. Observed hit rates carry sampling noise on top, so their variance overstates the prior's. | Law of total variance: Var(observed rate) = Var(p) + E[p(1 - p)]/n. Script: true rates drawn from Beta(80.6, 74.4), 250 trades each, give an observed variance of 0.0026 against 0.0016. Matching to observed rates would give a prior that is too wide. | Replace the first sentence of the prose with: "Across 200 long-running strategies on a desk, the long-run hit rates have mean 0.52 and variance 0.0016." The explain then holds as written.

7. `l15-sharpness-of-the-peak.json` `screens[5].explain.text` and `l16-best-possible-precision.json` `screens[9].explain.text` | imprecise, minor | "a year pins volatility to within 4.45% of itself" and "Volatility was known to 5% after 200 days" read a standard error as a bound. The estimate is within one standard error about 68% of the time. | Normal limit of the MLE (C&B Thm 10.1.12); l15 screen 10 words the same quantity correctly as a ratio of standard error to sigma. | l15: replace the last sentence with "That is the debt paid: after a year the standard error of volatility is 4.45% of its size." l16: replace the second sentence with "Volatility had a relative standard error of 5% after 200 days, and no unbiased estimator improves much on either figure."

8. `fluency-l13-matching-moments.json` | `families[1].where` and `families[2].where` | misleading, minor | When the mean cubed equals the variance squared, two different named slips have the same value, and the first line is shown for both. In `gamma-shape` the rate slip and the inverted slip coincide; in `gamma-rate` the inverted slip and the shape slip coincide. A learner who gave the shape is told "You divided the variance by the mean". | Script: the collision occurs at (mean, variance) = (4, 8), (9, 27) and (16, 64), all inside both families' ranges and `where` clauses. Three of about 2,300 draws. | Add `"m^3 != v^2"` to the `where` list of both families.

Engine limits raised: two bullets appended to `docs/BACKLOG-INBOX.md` (a validator rule for `byKey.error` lines that name a run-time cause; a fluency check for two slips with one value).

## Overlap with earlier reads

Read after the blind commit 164b965: `docs/reviews/review-testing-4.md` (the second read of this level, 22 findings, all but a deferred freshness point fixed before the base commit). The two L1 to L3 audits of this course cover other files.

| found by | count | which |
|---|---|---|
| this audit only | 8 | findings 1 to 8 |
| the earlier read only | 22 | its findings 1 to 22: five `wrong` (two on tolerances, a cell count, a "rises" option, a window count), six `unclear`, eleven `minor`; about 17 of the 22 are conceptual, the rest grading tolerances and freshness |
| both | 0 | none |

No earlier read named any of the eight defects at its site, so all eight are new, and the one `wrong` (finding 1) is a new `wrong`. Two of my sites were touched by the earlier fix pass for a different defect: l17 `screens[4].prose` (its finding 7 added the orientation of the ratio; the missing "when the null is true" is finding 5 here) and l16 `screens[9].explain.text` (its finding 9 rewrote the sentence, and the rewrite kept "known to 5%", finding 7 here). The earlier read's fixes all hold at the base commit: each fixed line is a `correct` row in the ledger, and each fixed number is rechecked in the script (20 cells under 1, 250 windows from 254 returns, the widened tolerances, the 0.6 efficiency).

## Gates

Run at the audit commit, content unchanged.

| gate | result |
|---|---|
| validator (`node tools/validate.mjs`) | 0 errors |
| number scripts (`run-number-scripts.mjs --only testing`) | 4 of 4 passed, exit 0 |
| `docs/reports/testing-L4-concepts.py` (this audit) | exit 1: 452 checks, 11 failed, all findings 1 to 6 and 8 |
| `docs/reports/testing-L1-3-concepts.py` | exit 0: 391 checks, 0 failed |
| `docs/reports/testing-L1-3-concepts-r2.py` | exit 0: 875 checks, 0 failed |
| `grade-all --code --file` l13, l15, l17, l18, homework-4 | 0 failures each, exit 0 |

No content was edited. Playthrough was not run: no content file changed.

## Fix pass

Opus fixer, branch `fix-s15-testing-4` from `33fe497`. Scratch work in the round folder `testing-4-fix`. Each basis below is my own run or derivation.

1. fixed differently | False as stated, `wrong` stands. 400,000 multinomial years (250 up days, five cells of 0.2): some day is 12 or more from 50 (that is, $|z| \ge 1.897$) in 0.276 of years; one-sided ($z \ge 1.897$) 0.182. The why now says: "With no weekday effect, some day lands this far from 50 in more than one year in four." "This far" is the distance, so the two-sided figure applies; 0.276 exceeds 0.25 by more than four Monte Carlo standard errors (concepts script, N = 200,000).
2. fixed | `code.js` gives key `error` only when the code fails to load or the run cannot finish; an exception inside test N gives `test-N` (AUTHORING, engine pass 7 package 1 (2)). The solution without the zero guard raises `ValueError: math domain error` on `lrt_poisson([0, 0, 0, 0], 1)`, test 8, and passes tests 1 to 7 (all have a positive total). `byKey.error` is now the course's load-only line; new `byKey["test-8"]`: "With every count 0 the statistic is $2n\lambda_0 = 8$. A log of 0 stops the code: treat $0 \ln 0$ as 0." ($2 \times 4 \times 1 = 8$, and the solution returns 8.0.) Mutant added: that program, `"test": 8`.
3. fixed | My run: the starter returns None and first fails test 1; a raise inside a test gives `test-N`. Replaced with the load-only line.
4. fixed | My run: each of the three starters loads (an `...` is a valid expression) and first fails test 1. All three lines replaced with the load-only line already used in two L1 to L3 lessons of this course, as session 14 made eigen's lines load-only rather than removing them.
5. fixed differently | Casella and Berger, Thm 10.3.1 and 10.3.3: the $\chi^2$ limit of $-2\ln\Lambda$ holds under $H_0$. Prose (kept within the 60-word prose limit): "**Wilks' theorem**: take independent data from a regular model, with the null inside the range. If the null holds, $-2\ln\Lambda$ is approximately $\chi^2$ for large $n$, with degrees of freedom equal to the parameters the null fixes." Summary: the auditor's text.
6. fixed differently | Law of total variance: Var(observed rate) = Var($p$) + E[$p(1 - p)$]/$n$ > Var($p$) for any finite record of $n$ trades. First sentence now "the long-run hit rates" (the auditor's word; "long-running strategies" dropped, since a long but finite record still adds noise), and a new second sentence: "Hit rates observed over a finite record would vary more, since each adds sampling noise." Key, slips and explain unchanged ($0.52 \times 0.48/156 = 0.0016$, sd 0.04).
7. fixed differently | Asymptotic normality of the MLE (Casella and Berger Thm 10.1.12): the estimate is within one standard error about 68% of the time, so the figure is a relative standard error. $1/\sqrt{504} = 0.04454$ and $1/\sqrt{400} = 0.05$. l15: "That is the debt paid: after a year, the standard error of $\hat\sigma$ is 4.45% of $\sigma$." l16: "After 200 days the standard error of $\hat\sigma$ was 5% of $\sigma$, and no unbiased estimator improves much on either figure."
8. fixed differently | True as stated, and wider than stated: `m^3 != v^2` removes only exact ties. Enumerating every $(m, v)$ the `where` lists admit, a learner who types one value to the places asked lands in another's tolerance window on 12 gamma-shape draws (for example $(18, 76)$: rate 0.2368, inverted 0.2346, both within 0.005 of 0.24) and 3 gamma-rate draws. Added `"abs(m/v - v/m^2) > 0.02"` to gamma-shape and `"abs(v/m - m^2/v) > 0.002"` to gamma-rate, the margins the families already use between key and slips. After the change, full enumeration finds 0 clashes (key or slip, typed exactly or rounded) in all four families, and 4,000 engine draws per family from `fluency-sample.mjs` (seeds 1 to 4,000) find 0.

Counts: fixed 3 (2, 3, 4), fixed differently 5 (1, 5, 6, 7, 8), disputed 0. Severities stand as the auditor gave them: 1 wrong, 3 imprecise, 4 misleading, all minor.

Keys or slips changed: none. Two fluency `where` clauses added (finding 8); no key, slip value or tolerance changed.

Tests added: no hidden test. One `mutants` entry (l17 screen 9, no zero guard, test 8), checked under Pyodide by `grade-all --code`: a scratch copy with `"test": 7` fails with `mutant-wrong-test`, so the check bites.

Checks updated in `docs/reports/testing-L4-concepts.py` (452 to 462 checks): the finding 8 check reads each family's `where` list from the JSON and tests every draw for shared grading windows; the Wilks check reads the text case-insensitively; new checks for the l18 frequency (two-sided, above 0.25), the l17 `test-8` line and its mutant, a load-only `byKey.error` in all five widgets that a syntax slip reaches, and the two volatility sentences. Run against the base content, the updated checks fail on findings 1, 2, 5, 6 and 8, and the run then stops at the missing `test-8` line.

Outside this level: `l6-power.json` and `l8-two-groups.json` (L2) still carry "Your code stopped with an error. Check that both `...` are replaced.", the same dead pattern as finding 4. Not edited here (other levels' files); left for a later L2 pass.

Gates: `testing-L4-concepts.py` 462 checks, exit 0; `testing-L1-3-concepts.py` and `-r2.py` exit 0; validator 0 errors (one warning on an edited path: l17 `screens[4].prose` 61 words against a 60-word guide); voice scan 35: 0 over 35 words, 0 explanations over three sentences; `run-number-scripts --only testing` 4 of 4 passed, and `--changed 33fe497` 10 of 10 passed on two runs (a first run, unlogged, reported 1 failure that did not recur); `grade-all --code --file` 0 failures on l13, l15, l17, l18 and homework-4; playthrough green desktop and `--mobile` for l13, l15, l16, l17, l18, homework-4 and fluency-l13.
