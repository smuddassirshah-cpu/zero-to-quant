# ai-papers level 2 (Replicate one result): second-reader findings

Scope: `app/content/courses/ai-papers/` `l5-a-replication-target`, `l6-the-phase-diagram`, `l7-fitting-a-scaling-law`, `l8-when-it-does-not-match`, `review-2`, `homework-2`; `app/content/data/ai/ai_papers_ops_l2.py` (v1.0), `ai-papers-chinchilla-synthetic.csv`, `ai-papers-l2-runs.json`; the number script `docs/reports/ai-papers-L2-numbers.py`. All at `4e0d7b30`. Context read: `docs/briefs/ai-papers.md` Level 2, `docs/reports/ai-papers-L2.md`, `docs/reviews/review-ai-papers-1.md`, `docs/reviews/review-interp-23.md`, `KNOWN_ISSUES.md`, `docs/AUTHORING.md` section 9, `docs/briefs/ai-wave-rules.md`, the author's inbox bullets in `docs/BACKLOG-INBOX.md`.

Method, with no browser. Number script: through the CI runner (`node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L2`: passed, 59 s); directly with the default BLAS threads (4 cores, no `OPENBLAS_CORETYPE`): **exit 1, 215 of 220 checks** (5 BAD, finding 1 and 7); with `ZQ_NUMBERS_STRICT=1 --verbose` and the CI pins (`OPENBLAS_CORETYPE=Haswell`, one thread): see "Automated checks". Every claim read for fiat, dead branches and constant comparisons. Machine dependence probed: the 72-start fit, the outlier fits and all 200 bootstrap refits redone under the CI pins, under default threads and in the learner's own runtime (Pyodide 0.27.7 through `tools/code-runner.mjs`); the six split cells and the edge cell retrained under default threads and under Sandybridge kernels (one thread). Module: every function on edge cases in CPython. Grader: `grade-all.mjs --file <each> --code --strict-feedback --local-cdn <pkgs>` on each of the six files alone: 0 failures, 9 Python widgets, every recorded mutant first fails its named test. 30 wrong solutions of my own, each graded twice: in CPython with the number script's harness, and in Pyodide 0.27.7 with `makeRunner(...).grade(spec, source, 'tests')`; the two verdicts agree on all 30 (appendix). `same-course-reuse.mjs --all` with the error filter: nothing for ai-papers. Validator: 0 errors (L2 warnings are point-hint, canvas-kind and `O2-long-sentence` advisories only). Voice: `voice-scan.py 35` on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 doubled words; no em-dash, exclamation mark or American spelling in prose (`minimize` appears only as SciPy's function name). Every stated number recomputed in Python; every `wrong` value re-derived from its `why`. The two papers could not be fetched: claims about them are judged against the brief and named for a reader to check.

Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading (here also: a figure that changes between machines at the precision stated); warning = teaching issue, or a test that misses what it claims; note = style or small gap.

Counts: **3 errors, 7 warnings, 11 notes.** Machine-dependent figures found: the fitted $A$, $B$, $\alpha$, $\beta$ at the places printed (finding 1) and the bootstrap upper bound "0.49" (finding 2). Wrong solutions: 30 tried; 3 are defensible alternatives that fail on an exactness rule (marked); of the 27 wrong ones, 24 are caught and **3 survive** (l7 W2, homework W7, homework W21).

## Errors

1. `l5-a-replication-target.json` screens[6] table; `l7-fitting-a-scaling-law.json` screens[6] and screens[8] tables, screens[6] prose; `l8-when-it-does-not-match.json` screens[4] table; `homework-2.json` items[5] prose; `docs/reports/ai-papers-L2.md` | error | The Huber fit is printed as $A = 476.3$, $B = 381.5$, $\alpha = 0.34883$, $\beta = 0.28155$. These are what one BLAS setting gives. With the default threads on this container the same module gives 476.21, 381.39, 0.34882, 0.28153, and the number script then fails two claims ("Huber fit (module, 72 starts)" and "the fit tables ... print the two fits as computed here"). In Pyodide, where the learner runs the l7 fit, the solution from all 72 starts gives 476.23, 381.61, 0.34882, 0.28156. So $A$ moves by 0.08, $B$ by 0.2, $\beta$ in the fifth place; the author's own inbox bullet records $B$ from 381.4 to 381.7. The report says the screens "state them as computed in the CI environment and at the precision that survives"; no screen says so, and one decimal of $A$ and $B$ does not survive. Stable across all four settings: $E = 1.702$, $a = 0.4466$, objective $1.065 \times 10^{-4}$, $\alpha = 0.3488$ (4 places), $\beta = 0.282$ (3 places), our allocation 36.7 billion and about 71 tokens a parameter. | Print $A$ and $B$ to whole numbers (476, 381; least squares 424, 357, which is stable), $\alpha$ to 4 places and $\beta$ to 3, or add a caption on each table: "Fitted on the CI build; the last digit of $A$, $B$ and $\beta$ can differ on another machine." Where a figure is an input to a question (l7 screens[6] $0.28155/0.63038$; homework items[5]), keep the printed values and say they are the ones to use. In the script, check the fit against bands that survive (`abs(fA['A'] - 476.3) < 0.5`, and so on) and the tables against the rounding chosen. Fix the report's sentence.

2. `l8-when-it-does-not-match.json` screens[7] prose, canvas interval `to: 0.4945`, summary.ideas[1]; `homework-2.json` items[1] `explain`, items[4] prompt, model and rubric[1] | error | "The middle 95% runs from 0.39 to 0.49." The upper bound is stated to two places, which the report says survives, but the author's inbox bullet records the 97.5% quantile at 0.501 on a default desktop run, which prints 0.50. On this container it moves the same way: 0.4945 with the CI pins and in Pyodide, but 0.5007 under the default BLAS threads, where 173 of the 200 refits differ from the cache, by up to 0.054. The lower bound, 0.3885, is stable. The script recomputes only the first 30 of the 200 refits and reads the other 170 and both quantiles from `ai-papers-l2-runs.json`, so a normal run cannot see the move. | State the interval so that it cannot change: "from about 0.39 to about 0.5, roughly 0.1 wide", and in the rubric "about 0.1 wide, holding both 0.4466 and 0.4565". Draw the canvas interval to 0.39 and 0.50 with the label "about". In the script, claim `0.38 < q1 < 0.40`, `0.48 < q2 < 0.51`, `q1 < 0.4466 < 0.4565 < q2`, rather than reading two places.

3. `l6-the-phase-diagram.json` screens[8] (correct option `shape`, the why of `fail`, `explain`) and screens[9] `explain` | error | l5 fixes the figure's tolerance before any run as "The paper's class in every cell, at the paper's axis values" (l5 screens[4]) and rejects "the same class in most cells, judged once the grid is in" because it "can be stretched to fit any result"; review-2 items[1] marks widening a band after the result as wrong. l6 screens[8] then keys "A matching shape, naming that cell and its seed count" when the grid and figure disagree in one cell, and screens[9] keys "Report the shape as matching" with 2 of 12 cells off. Under the tolerance the level taught, both are misses. The keyed answers teach the post-hoc stretch the level warns against, at the point where a learner first reports a figure. | Either write the boundary rule into the target first, in l5 screens[4]: "The paper's class in every cell; a cell whose seeds split is reported as a boundary, not scored", and cite that rule in l6 screens[8] and [9]; or re-key l6 screens[8]: "The tolerance fails in one cell: report the miss, the cell and its 3 of 6 seeds", with the why of `fail` saying the miss is one boundary cell, not the whole figure, and screens[9] explain "Two cells miss the tolerance; name them and check them with more data before trading on them."

## Warnings

4. `l8-when-it-does-not-match.json` screens[3] and screens[2]; `docs/reports/ai-papers-L2-numbers.py` | warning | Keys reached from the rounded figures on screen sit at the edge of their bands, and the script uses no `lv.shown_route` (AUTHORING 9, item 1270). Screens[3]: the prose gives $4.031 \times 10^{10}$ and $2.382 \times 10^{12}$; $2.382/4.031 \times 100 = 59.092$, against a key of 59.08 with `abs` 0.01. A learner's 59.09 passes only through the engine's $10^{-9}$ slack; 59.092 fails. The feedback divides 2.3815 by 4.0310, figures not on the screen. Screens[2]: the hints give $1.3447 \times (9.6 \times 10^{22})^{0.45161} = 32.185$, and `feedback.correct` states this "$\approx 32.19$". 32.18 passes only through float rounding. Other rounded-input keys reach theirs comfortably: l7 screens[6] 0.44664, review-2 items[8] 5.1597, homework items[5] 36.746, l8 quiz[0] 61.994. | Screens[3]: print $D_{\text{opt}} = 2.3815 \times 10^{12}$ and $N_{\text{opt}} = 4.0310 \times 10^{10}$ in the prose, or set `abs` 0.02. Screens[2]: hint and feedback $a = 0.451613$ (gives 32.190), or `abs` 0.02. Add `lv.shown_route` for these six keys.

5. `l7-fitting-a-scaling-law.json` screens[6] prose ("The split depends on one number, $a$"), screens[9]; `l8-when-it-does-not-match.json` screens[4] `explain` ("A gap in a scale constant says little"), screens[3] `explain`; `homework-2.json` items[5] `explain` | warning | The level teaches that $a$ is the number that matters and the scales "say little", yet $N_{\text{opt}} = G (C/6)^a$, and $G$ depends on $A$ and $B$. Our fit's 9% lower $N_{\text{opt}}$ (36.7 against 40.3 billion) comes from the scales and exponents together. The fitted exponents with the paper's $A$, $B$ give 25.4 billion and 149 tokens a parameter. The fitted scales with the paper's exponents give 58.5 billion and 28. l8 screens[3] puts the shift on "an exponent within 0.01", and homework items[5] puts it on $G$: neither is the whole story, and both contradict l8 screens[4]. | l7 screens[6]: "How the split grows with $C$ depends on one number, $a$; the level of the split also needs $G$." l8 screens[4] explain: "A gap in a scale constant says little about $a$, but it still moves $N_{\text{opt}}$ through $G$." l8 screens[3]: "...gives about 71: the fitted constants move together, and the advice moves by a fifth." Add a claim to the script for the two split figures.

6. `l5-a-replication-target.json` screens[0] (table row 2, `explain`), screens[3], screens[6], summary.ideas[2]; `l8-when-it-does-not-match.json` screens[7] option `no` | warning | Replication honesty. The Chinchilla "match" is first set and judged in l5, but nothing there says the 25 losses are synthetic, generated from the very constants they are compared with (l7 screens[0] is the first to say so). l5 screens[0] calls the level a replication of "published results" and screens[3] declares "a match" against "the paper's" 0.4565. In l8 screens[7] the keyed reason "the paper's value lies well inside our own spread" holds by construction: the data were drawn around 0.4565. Only the why of `narrow` admits this. | l5 screens[0] row 2: "one fit to 25 synthetic losses made from the published law"; screens[3] prose: add "The losses were made from the paper's constants, so this tests our fitting method." l8 screens[7] option `no`: "No: 0.4565, the value that made our data, lies well inside our spread".

7. `docs/reports/ai-papers-L2-numbers.py` | warning | Three script faults. (a) The retrain check `drift < 1e-8` fails away from the pinned BLAS: the cell $S = 0.9$, $r = 0.1$ moves by $6.4 \times 10^{-4}$ in a weight under default threads and $4.7 \times 10^{-4}$ under Sandybridge kernels. Every class and every printed loss is unchanged (all 36 split-cell runs and the 6 edge runs checked). (b) The edge-cell claim reuses `drift` without resetting it, so it reports BAD whenever (a) does, although its own six runs agree to $3 \times 10^{-15}$. (c) 170 of the 200 bootstrap refits and both quantiles are read from the cache (finding 2). Together, on any machine but the CI pins, the script fails five claims, two of them false failures. | Reset `drift = 0.0` before the edge loop. Compare retrained runs on what the screens show: classes, losses to the places printed, weights to $10^{-3}$. Recompute all 200 refits, about 20 s, or check the quantiles by bands.

8. `homework-2.json` items[0] `replicate_phase_row` tests | warning | Success judged against the figure, not the runs: W21 trains every seed and keeps the lowest loss honestly, then returns the class the paper's regions predict (`'S' if S >= 0.8 else ('1' if r < 1 else '2')`). It passes all 4 tests in Pyodide and in CPython: every tested cell is one where the region rule and the trained class agree. | Add a test where training disagrees with a region rule: `replicate_phase_row(0.9, [1.0], [1], 1000, 256)[0]['cls'] == '2'` (seed 1 alone stores feature 2, l6 test 5), with a byKey line "Test 5 has one seed that stores only feature 2: classify the kept run's weights, not the cell's expected region." Record W21 as a mutant.

9. `l7-fitting-a-scaling-law.json` screens[5] `fit_law` tests; `homework-2.json` items[2] tests | warning | The stopping rule the screens insist on is not tested. l7 screens[5] says SciPy's default stop is too loose and gives `TIGHT`, and the H2.3 prose prescribes the options. Yet the fit with SciPy's defaults (W2, W7) passes every test: from the 8 starts it lands at $E = 1.7015$, $A = 476.08$, objective $1.06487 \times 10^{-4}$ (rel. $10^{-6}$ from the key, band $10^{-4}$). | Either test it: from a single start where the default stops early (the report finds 4 of 72 reach the best under the default), compare `fun` with the tight value at rel. $10^{-6}$. Or soften the prose: "From one start the default can stop early; from 8 starts it usually reaches the same fit." In the second case record W2 and W7 as accepted alternatives.

10. `homework-2.json` items[2] test 5; `l7-fitting-a-scaling-law.json` screens[5] test 5 | warning | Reporting the paper's constants instead of the fit (W8) is caught in H2.3 only by test 5: `isclose(1.69, 1.70, abs_tol=0.01)` is False because $|1.70 - 1.69| = 0.010000000000000009$ in floating point. Any slack added to that comparison, or a key written as 1.7 with `abs` 0.0101, would let it pass. In l7 the same W3 also fails test 6 ($A$), so only H2.3 is fragile. | Centre and tighten: `R['E']` against 1.702 with `abs` 0.003 (fit 1.7019 in every build; the paper's 1.69 then misses by 4 times the band), and add `abs(R['A'] - 476) / 476 < 0.01` to H2.3.

## Notes

11. `l7-fitting-a-scaling-law.json` screens[7] option `more` why | note | "the data term is about $10^{-7}$ of the loss". Computed for the trap start: at most $3.5 \times 10^{-8}$ absolute, at most $9 \times 10^{-9}$ of the loss ($\beta = 1.418$, CI pins). Under default threads the same start ends at $\beta = 1.300$, so the exact figure is machine-dependent too. The script checks only "below $10^{-6}$" and lists $10^{-7}$ under `covers`. | "below a millionth of the loss".

12. `homework-2.json` items[1] `bootstrap_exponent` | note | Test 1 compares the quantiles to $10^{-9}$, so only NumPy's default linear interpolation passes. The prose says "the 2.5% and 97.5% quantiles" without naming it. A nearest-rank interval (W15) or a normal interval (W16) fails test 1 with "Draw indices with replacement...", which names the wrong fault. W10, which resamples the losses and leaves $N$ and $D$ in place (the wrong unit), passes test 1 and fails only test 4, which has no byKey line. | Prose: "Return `np.quantile(a, 0.025)` and `np.quantile(a, 0.975)`." Add a byKey `test-4`: "Your interval has the wrong width: resample whole rows, $N$, $D$ and $L$ with the same indices." Record W10 as a mutant.

13. `l8-when-it-does-not-match.json` screens[4] table cell row 2, wrong `a-abs` 0.0009 | note | In a `%` cell the learner types per cents, so the plain difference 0.0009 typed as written is read as 0.000009 and gets the generic line. The byKey fires only for a typed 0.09. | Drop the wrong, or key it on 0.09% only if that slip is plausible.

14. `l6-the-phase-diagram.json` screens[0], slot C | note | The hook keys cell C ($r = 1.5$, $S = 0.9$) as a settled S. In our grid that cell is "S 3/6", a boundary cell. | Use $r = 0.3$, $S = 0.9$ (S, 6 of 6) for C, or say in `explain` that C is a cell where seeds split.

15. `l5-a-replication-target.json` screens[4]; `l6-the-phase-diagram.json` throughout | note | $S$ is the sparsity and "S" is the superposed class, often in one line ("$S = 0.9$" beside "S 5/6"). | Name the class once as "S (superposed)" and keep sparsity italic in every label, or call the class "both".

16. `l6-the-phase-diagram.json` screens[9] canvas | note | Matrix `O` has no `rowLabels`, so on a stacked phone layout the second grid's rows are unlabelled. | Copy `["weak", "medium", "strong"]`.

17. `app/content/data/ai/ai_papers_ops_l2.py` | note | `fit_law(..., starts=[])` raises `AttributeError: 'NoneType' object has no attribute 'x'`. `allocation_numeric` bounds $N$ to $[10^6, 10^{14}]$ and returns the bound silently when the optimum lies outside: it is right at $10^{15}$ and $10^{30}$ FLOPs, but beyond about $10^{31}$ it would be wrong with no warning. Everything else behaves on edge cases: weights exactly at the threshold ('0'), same-sign pairs ('?'), NumPy arrays, a three-row bootstrap, `huber` at $\pm\delta$ (pieces meet) and at 0. | Raise `ValueError("no starts")`; widen the bounds or assert the result is not at a bound.

18. `docs/reports/ai-papers-L2-numbers.py` | note | (a) The docstring says "seven cells whose seeds disagree"; the script asserts and the grid shows 6. (b) `near(0.4565 - 0.0565, 0.40)` with label "spread band of about 0.05 either side" covers 0.05 without computing the spread; the bootstrap half-width is $(0.4945 - 0.3885)/2 = 0.053$, which does support "about $\pm 0.05$" in the homework model. (c) The "B: 6.9%" and "A: 12%" claims use the typed rounded values (381.5, 356.8, 476.3, 424.0). That is correct as a shown route, but no claim ties them to the fit beyond the table check. | (a) "six". (b) `round((q2 - q1) / 2, 2) == 0.05`. (c) Keep, with a comment that they are the shown route.

19. `l8-when-it-does-not-match.json` screens[0] to [3], quiz[2]; `review-2.json` items[9]; KNOWN_ISSUES (session AK) | note | Unverified (no PDF here), the reviewer's memory: the Chinchilla paper's main-text fit prints $\alpha = 0.34$, $\beta = 0.28$, and the four-place exponents are not printed in the paper's main equation. If so, Team Two typed what the paper printed, and Team One's four-place values need a source. l7 screens[2] already says to check the constants against the appendix. The level is hedged, but the two-teams story presents four places as "the paper's". | When the PDF is checked (KNOWN_ISSUES AK), cite the table or appendix that prints 0.3392 and 0.2849, or reword l8 screens[0]: "Team One used exponents to four places, Team Two the two places printed in the main text."

20. Margins under 3x (hidden tests, Pyodide values; all stable to $10^{-4}$ across the builds probed, so none can flip between machines) | note | l7 `fit_law` test 2: $|\alpha - 0.3392| = 0.0096$ against 0.02 (2.1x); test 4: $|a - 0.4565| = 0.0099$ against 0.02 (2.0x). H2.3 tests 3 and 4 the same (2.1x, 2.0x); test 6 (outlier) $|0.3478 - 0.3392| = 0.0086$ (2.3x). H2.2 test 3: $0.4783 - 0.4565 = 0.022$ above the bound. These are the replication's own 0.02 tolerance applied as a test, which is the point; recorded for the protocol only. All other tolerance tests are 5x or more (E 5.3x, A 17x, objective about 500x, `train_cell` weights exact). | None needed; the 0.02 band is the target written in l5.

21. `l7-fitting-a-scaling-law.json` screens[5] `how` | note | "A within 1% of 476" is right, but the table on screens[6] says 476.3 and the learner's own 72-start run in Pyodide prints 476.23. A learner who compares the two may think the code is wrong. | Covered by the caption in finding 1.

## Automated checks (no finding)

- CI runner: passed, 59 s. Strict verbose run with the CI pins: exit 0, 220 of 220 checks, 0 uncovered, 62 literals with reasons, 57.5 s; no typed-operand claim was listed by the library. The 25 "check by hand" byKey lines were each read: every one states an input or a step (3,600; 24; $\sqrt{120}$; 406.4), not a rival value.
- `grade-all.mjs --code --strict-feedback`, each file alone: l5 0 failures (1 code widget, 4.9 s); l6 0 (2, 13.3 s); l7 0 (2, 31.7 s); l8 0 (1, 4.0 s); review-2 0 (0.6 s); homework-2 0 (3 code widgets, 51.2 s). Every recorded mutant first fails its named test and every byKey test line is reached.
- `same-course-reuse.mjs --all`: no line for ai-papers.
- Validator: 0 errors. Voice scan: 0, 0, 0.
- The phase grid: all 120 cached runs reclassified (module rule and a sign-product rule agree). All 36 runs of the six split cells and the 6 edge runs were retrained under default threads and under Sandybridge kernels. Every class and every seed count printed on screen is unchanged, and the 4- and 5-place losses printed in the l6 tables are unchanged. The phase diagram's figures are machine-stable.

## Recomputed and right (no finding)

- Budget figures: $5.76 \times 10^{23}/2.1 \times 10^9 = 2.743 \times 10^{14}$ s = 8.69 million years (both year lengths); one year needs $1.825 \times 10^{16}$ FLOPs a second ($10^{16.26}$); day slip 666.7; grids 90, 102 and 45 s; $10^{15}$ FLOPs = 476,190 s = 5.51 days (hours slip 132.3); 36,000 s = 10 hours.
- Tolerances: 0.0099 gap (relative slip 0.0217); broker band $2 \times 3.0/\sqrt{120} = 0.548\%$ (one se 0.274, slip 0.05), gap 0.18 inside; quiz gap 0.0565 within 0.06; review miss 0.0265.
- Law: 1.9174 (terms 0.0852, 0.1423; no-E 0.2274; swapped 2.0517), 1.9639, 3.3956 (0.7859, 0.9197; no-E 1.7056), 2.5271 (0.3599, 0.4773; no-E 0.8371). Huber 3.5e-6 (8e-6, 4e-6), 2e-6 (3.125e-6, -3e-6), test values 1.25e-7, 2.5e-6, 5e-7, 2e-8.
- Allocation: four places 40.31 billion, $2.382 \times 10^{12}$, 59.08; two places 32.19, 92.65 (no-six slip 72.30, $G = 1.3447$); $10^{22}$: 5.16 against 6.34 (18.5%, slip 11.59); $10^{24}$: 62.0 (slip 372.0); $10^{21}$: 33.98; closed form equals the bounded search to $1.4 \times 10^{-7}$. Homework: $G = 1.99767$, 36.75 billion (slip 81.80), 8.8% below 40.31.
- Fit gaps from the printed tables: $A$ 12.3% between fits, 17% and 4% above 406.4; $B$ 6.92% (7.1% against the truth); $a$ 0.0009, 0.20%. One run 30% high: Huber $\alpha$ 0.3478, $a$ 0.4462; squared error $\alpha$ 0.1984, $a$ 0.3942 (CI pins). Trap start: $E = 2.40$, $A = 118$, objective 24.9 times the best, in every build tried.
- l6: 11 of 20 superposed (rows 0, 2, 4, 5); trap cell losses 0.0110 to 0.0111 against 0.0395 (3.6 times); edge cell 0.08303 to 0.08352, seed 4 best by 0.00001 and seed 5 best on batch 97; transfer grids differ in 2 cells; invented seed tables (0.011, 3 of 5; 0.0069, 2 of 4, a third of 0.0203).
- Half-lives 13.51, 12.25, 11.14 days; rounding covers 52% of the gap. Review $a = 0.4545$ (alpha share 0.5455).
- Every `wrong[]` value re-derived from its `why`: all match and none overlaps its answer's band.

## Appendix: wrong solutions run through the grader

How: each source below was graded twice on the unedited files: in CPython by the number script's own harness (`run_tests`, CI BLAS pins), and in Pyodide 0.27.7 by `makeRunner(...).grade(spec, source, 'tests')` from `tools/code-runner.mjs`, the harness `grade-all.mjs --code` uses. The two verdicts agree on all 30. The classes asked for: a fit on raw loss where log loss is asked (W1, W4, W6), the bootstrap resampling the wrong unit (W10, W11, W12), a percentile interval at the wrong quantiles (W13, W14), a fixed seed reused across points (W17, W23), success judged against the paper's figure or constants rather than the tolerance (W3, W8, W21, W22). Results: 30 tried; 3 defensible alternatives (W12, W15, W16, marked) fail on the exactness of test 1; of the 27 wrong, 24 caught, **3 survive (W2, W7, W21)**.

### l7 screens[5] `fit_law` (7 hidden tests)

- W1 fit_law on raw loss (log N, log D, but L not logged): **fails T2** (CPython: fails test 2).

```python
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from ai_papers_ops_l2 import law_objective, TIGHT


def fit_law(df, starts):
    lN = np.log(df['params'].to_numpy(float))
    lD = np.log(df['tokens'].to_numpy(float))
    lL = df['loss'].to_numpy(float)          # raw loss, not log loss
    best = None
    for s in starts:
        res = minimize(law_objective, np.array(s, float), args=(lN, lD, lL), method='L-BFGS-B', options=TIGHT)
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {'E': float(np.exp(e)), 'A': float(np.exp(a)), 'B': float(np.exp(b)),
            'alpha': float(alpha), 'beta': float(beta),
            'a': float(beta / (alpha + beta)), 'fun': float(best.fun)}
```

- W2 fit_law with SciPy default stopping rule (no TIGHT): **SURVIVES** (CPython: SURVIVES).

```python
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from ai_papers_ops_l2 import law_objective, TIGHT


def fit_law(df, starts):
    lN = np.log(df['params'].to_numpy(float))
    lD = np.log(df['tokens'].to_numpy(float))
    lL = np.log(df['loss'].to_numpy(float))
    best = None
    for s in starts:
        res = minimize(law_objective, np.array(s, float), args=(lN, lD, lL), method='L-BFGS-B')
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {'E': float(np.exp(e)), 'A': float(np.exp(a)), 'B': float(np.exp(b)),
            'alpha': float(alpha), 'beta': float(beta),
            'a': float(beta / (alpha + beta)), 'fun': float(best.fun)}
```

- W3 fit_law reports the paper constants (success judged against the paper, not fitted): **fails T5** (CPython: fails test 5).

```python
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from ai_papers_ops_l2 import law_objective, TIGHT


def fit_law(df, starts):
    lN = np.log(df['params'].to_numpy(float))
    lD = np.log(df['tokens'].to_numpy(float))
    lL = np.log(df['loss'].to_numpy(float))
    best = min((minimize(law_objective, np.array(s, float), args=(lN, lD, lL), method='L-BFGS-B', options=TIGHT) for s in starts), key=lambda r: r.fun)
    return {'E': 1.69, 'A': 406.4, 'B': 410.7, 'alpha': 0.3392, 'beta': 0.2849,
            'a': 0.2849 / (0.3392 + 0.2849), 'fun': float(best.fun)}
```

- W4 fit_law by squared error on L itself: **fails T5** (CPython: fails test 5).

```python
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from ai_papers_ops_l2 import law_objective, TIGHT


def fit_law(df, starts):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)

    def obj(p):
        a, b, e, alpha, beta = p
        return float(np.sum((np.exp(e) + np.exp(a) / N ** alpha + np.exp(b) / D ** beta - L) ** 2))
    best = None
    for s in starts:
        res = minimize(obj, np.array(s, float), method='L-BFGS-B', options=TIGHT)
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {'E': float(np.exp(e)), 'A': float(np.exp(a)), 'B': float(np.exp(b)),
            'alpha': float(alpha), 'beta': float(beta),
            'a': float(beta / (alpha + beta)), 'fun': float(best.fun)}
```

- W5 fit_law with log10 of the columns: **fails T2** (CPython: fails test 2).

```python
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from ai_papers_ops_l2 import law_objective, TIGHT


def fit_law(df, starts):
    lN = np.log10(df['params'].to_numpy(float))
    lD = np.log10(df['tokens'].to_numpy(float))
    lL = np.log10(df['loss'].to_numpy(float))
    best = None
    for s in starts:
        res = minimize(law_objective, np.array(s, float), args=(lN, lD, lL), method='L-BFGS-B', options=TIGHT)
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {'E': float(np.exp(e)), 'A': float(np.exp(a)), 'B': float(np.exp(b)),
            'alpha': float(alpha), 'beta': float(beta),
            'a': float(beta / (alpha + beta)), 'fun': float(best.fun)}
```

### homework items[2] `fit_third_approach` (7 hidden tests)

- W6 fit_third_approach: Huber on L, not log L: **fails T2** (CPython: fails test 2).

```python
import numpy as np
from scipy.optimize import minimize


def fit_third_approach(N, D, L, starts):
    lN, lD = np.log(N), np.log(D)
    delta = 1e-3

    def objective(p):
        a, b, e, alpha, beta = p
        pred = np.exp(np.logaddexp(np.logaddexp(a - alpha * lN, b - beta * lD), e))
        r = np.abs(pred - L)
        return float(np.sum(np.where(r <= delta, 0.5 * r * r, delta * (r - 0.5 * delta))))

    best = None
    for s in starts:
        res = minimize(objective, np.array(s, float), method='L-BFGS-B', options={'ftol': 1e-15, 'gtol': 1e-12, 'maxiter': 20000})
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {'E': float(np.exp(e)), 'A': float(np.exp(a)), 'B': float(np.exp(b)),
            'alpha': float(alpha), 'beta': float(beta),
            'a': float(beta / (alpha + beta)), 'fun': float(best.fun)}
```

- W7 fit_third_approach: SciPy default stopping rule: **SURVIVES** (CPython: SURVIVES).

```python
import numpy as np
from scipy.optimize import minimize


def fit_third_approach(N, D, L, starts):
    lN, lD, lL = np.log(N), np.log(D), np.log(L)
    delta = 1e-3

    def objective(p):
        a, b, e, alpha, beta = p
        pred = np.logaddexp(np.logaddexp(a - alpha * lN, b - beta * lD), e)
        r = np.abs(pred - lL)
        return float(np.sum(np.where(r <= delta, 0.5 * r * r, delta * (r - 0.5 * delta))))

    best = None
    for s in starts:
        res = minimize(objective, np.array(s, float), method='L-BFGS-B')
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {'E': float(np.exp(e)), 'A': float(np.exp(a)), 'B': float(np.exp(b)),
            'alpha': float(alpha), 'beta': float(beta),
            'a': float(beta / (alpha + beta)), 'fun': float(best.fun)}
```

- W8 fit_third_approach reports the paper constants: **fails T5** (CPython: fails test 5).

```python
import numpy as np
from scipy.optimize import minimize


def fit_third_approach(N, D, L, starts):
    lN, lD, lL = np.log(N), np.log(D), np.log(L)
    delta = 1e-3

    def objective(p):
        a, b, e, alpha, beta = p
        pred = np.logaddexp(np.logaddexp(a - alpha * lN, b - beta * lD), e)
        r = np.abs(pred - lL)
        return float(np.sum(np.where(r <= delta, 0.5 * r * r, delta * (r - 0.5 * delta))))

    best = min((minimize(objective, np.array(s, float), method='L-BFGS-B',
                         options={'ftol': 1e-15, 'gtol': 1e-12, 'maxiter': 20000}) for s in starts), key=lambda r: r.fun)
    return {'E': 1.69, 'A': 406.4, 'B': 410.7, 'alpha': 0.3392, 'beta': 0.2849,
            'a': 0.2849 / 0.6241, 'fun': float(best.fun)}
```

- W9 fit_third_approach: squared error on log L, summed: **fails T2** (CPython: fails test 2).

```python
import numpy as np
from scipy.optimize import minimize


def fit_third_approach(N, D, L, starts):
    lN, lD, lL = np.log(N), np.log(D), np.log(L)

    def objective(p):
        a, b, e, alpha, beta = p
        pred = np.logaddexp(np.logaddexp(a - alpha * lN, b - beta * lD), e)
        return float(np.sum((pred - lL) ** 2))

    best = None
    for s in starts:
        res = minimize(objective, np.array(s, float), method='L-BFGS-B', options={'ftol': 1e-15, 'gtol': 1e-12, 'maxiter': 20000})
        if best is None or res.fun < best.fun:
            best = res
    a, b, e, alpha, beta = best.x
    return {'E': float(np.exp(e)), 'A': float(np.exp(a)), 'B': float(np.exp(b)),
            'alpha': float(alpha), 'beta': float(beta),
            'a': float(beta / (alpha + beta)), 'fun': float(best.fun)}
```

### homework items[1] `bootstrap_exponent` (5 hidden tests)

- W10 bootstrap resamples the losses only, N and D left in place (wrong unit): **fails T4** (CPython: fails test 4).

```python
import numpy as np
import pandas as pd
import scipy.optimize  # loads SciPy for fit_law
from ai_papers_ops_l2 import fit_law

S2 = [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]]


def bootstrap_exponent(df, n_boot, seed):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        a.append(fit_law(N, D, L[i], S2)['a'])
    return float(np.quantile(a, 0.025)), float(np.quantile(a, 0.975))
```

- W11 bootstrap draws N, D and L with separate indices (L first): **fails T1** (CPython: fails test 1).

```python
import numpy as np
import pandas as pd
import scipy.optimize  # loads SciPy for fit_law
from ai_papers_ops_l2 import fit_law

S2 = [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]]


def bootstrap_exponent(df, n_boot, seed):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        j = rng.integers(0, len(L), len(L))
        a.append(fit_law(N[j], D[j], L[i], S2)['a'])
    return float(np.quantile(a, 0.025)), float(np.quantile(a, 0.975))
```

- W12 bootstrap resamples residuals of the law in log space (a different unit) (defensible alternative, but the prose asks for rows): **fails T1** (CPython: fails test 1); it crashes on test 1's stand-in `fit_law`, which returns only `a`, and passes tests 2 to 5.

```python
import numpy as np
import pandas as pd
import scipy.optimize  # loads SciPy for fit_law
from ai_papers_ops_l2 import fit_law

S2 = [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]]


def bootstrap_exponent(df, n_boot, seed):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)
    f = fit_law(N, D, L, S2)
    pred = f['E'] + f['A'] / N ** f['alpha'] + f['B'] / D ** f['beta']
    res = np.log(L) - np.log(pred)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        a.append(fit_law(N, D, pred * np.exp(res[i]), S2)['a'])
    return float(np.quantile(a, 0.025)), float(np.quantile(a, 0.975))
```

- W13 bootstrap quantiles taken as percentiles 0.025 and 0.975 (wrong scale): **fails T1** (CPython: fails test 1).

```python
import numpy as np
import pandas as pd
import scipy.optimize  # loads SciPy for fit_law
from ai_papers_ops_l2 import fit_law

S2 = [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]]


def bootstrap_exponent(df, n_boot, seed):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        a.append(fit_law(N[i], D[i], L[i], S2)['a'])
    lo, hi = np.percentile(a, [0.025, 0.975])
    return float(lo), float(hi)
```

- W14 bootstrap interval at the 25% and 75% quantiles: **fails T1** (CPython: fails test 1).

```python
import numpy as np
import pandas as pd
import scipy.optimize  # loads SciPy for fit_law
from ai_papers_ops_l2 import fit_law

S2 = [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]]


def bootstrap_exponent(df, n_boot, seed):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        a.append(fit_law(N[i], D[i], L[i], S2)['a'])
    return float(np.quantile(a, 0.25)), float(np.quantile(a, 0.75))
```

- W15 bootstrap quantiles by sorted index (nearest rank) (defensible alternative): **fails T1** (CPython: fails test 1).

```python
import numpy as np
import pandas as pd
import scipy.optimize  # loads SciPy for fit_law
from ai_papers_ops_l2 import fit_law

S2 = [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]]


def bootstrap_exponent(df, n_boot, seed):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        a.append(fit_law(N[i], D[i], L[i], S2)['a'])
    a = sorted(a)
    return float(a[int(0.025 * len(a))]), float(a[min(len(a) - 1, int(0.975 * len(a)))])
```

- W16 bootstrap with the normal interval, mean +- 1.96 sd (defensible alternative): **fails T1** (CPython: fails test 1).

```python
import numpy as np
import pandas as pd
import scipy.optimize  # loads SciPy for fit_law
from ai_papers_ops_l2 import fit_law

S2 = [[0, 0, 0.5, 0.5, 0.2], [5, 5, 0.5, 0.2, 0.5]]


def bootstrap_exponent(df, n_boot, seed):
    N = df['params'].to_numpy(float)
    D = df['tokens'].to_numpy(float)
    L = df['loss'].to_numpy(float)
    rng = np.random.default_rng(seed)
    a = []
    for _ in range(n_boot):
        i = rng.integers(0, len(L), len(L))
        a.append(fit_law(N[i], D[i], L[i], S2)['a'])
    m, s = float(np.mean(a)), float(np.std(a, ddof=1))
    return m - 1.96 * s, m + 1.96 * s
```

### homework items[0] `replicate_phase_row` (4 hidden tests)

- W17 phase row trains seeds[0] for every seed (one seed reused across the sweep): **fails T1** (CPython: fails test 1).

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss
from ai_papers_ops_l2 import classify_cell


def replicate_phase_row(S, rs, seeds, steps, batch):
    row = []
    for r in rs:
        best = None
        for seed in seeds:
            W, b, _ = train_toy(2, 1, S, [1.0, r], steps, batch, 0.01, seeds[0])
            loss = toy_eval_loss(W, b, S, [1.0, r], 99, 20000)
            if best is None or loss < best['loss']:
                best = {'r': r, 'cls': classify_cell(W[0]), 'seed': seed, 'loss': loss}
        row.append(best)
    return row
```

- W18 phase row scores each run on a batch seeded by the training seed: **fails T1** (CPython: fails test 1).

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss
from ai_papers_ops_l2 import classify_cell


def replicate_phase_row(S, rs, seeds, steps, batch):
    row = []
    for r in rs:
        best = None
        for seed in seeds:
            W, b, _ = train_toy(2, 1, S, [1.0, r], steps, batch, 0.01, seed)
            loss = toy_eval_loss(W, b, S, [1.0, r], seed, 20000)
            if best is None or loss < best['loss']:
                best = {'r': r, 'cls': classify_cell(W[0]), 'seed': seed, 'loss': loss}
        row.append(best)
    return row
```

- W19 phase row keeps the majority class (vote), not the lowest loss: **fails T1** (CPython: fails test 1).

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss
from ai_papers_ops_l2 import classify_cell


def replicate_phase_row(S, rs, seeds, steps, batch):
    row = []
    for r in rs:
        runs = []
        for seed in seeds:
            W, b, _ = train_toy(2, 1, S, [1.0, r], steps, batch, 0.01, seed)
            runs.append((classify_cell(W[0]), seed, toy_eval_loss(W, b, S, [1.0, r], 99, 20000)))
        classes = [c for c, _, _ in runs]
        top = max(classes, key=classes.count)
        c, s, l = next(x for x in runs if x[0] == top)
        row.append({'r': r, 'cls': c, 'seed': s, 'loss': l})
    return row
```

- W20 phase row keeps the lowest final training loss, not the fixed evaluation batch: **fails T1** (CPython: fails test 1).

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss
from ai_papers_ops_l2 import classify_cell


def replicate_phase_row(S, rs, seeds, steps, batch):
    row = []
    for r in rs:
        best = None
        for seed in seeds:
            W, b, losses = train_toy(2, 1, S, [1.0, r], steps, batch, 0.01, seed)
            loss = float(losses[-1])
            if best is None or loss < best['loss']:
                best = {'r': r, 'cls': classify_cell(W[0]), 'seed': seed, 'loss': loss}
        row.append(best)
    return row
```

- W21 phase row returns the class the paper figure predicts (success judged against the figure): **SURVIVES** (CPython: SURVIVES).

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss
from ai_papers_ops_l2 import classify_cell


def replicate_phase_row(S, rs, seeds, steps, batch):
    row = []
    for r in rs:
        best = None
        for seed in seeds:
            W, b, _ = train_toy(2, 1, S, [1.0, r], steps, batch, 0.01, seed)
            loss = toy_eval_loss(W, b, S, [1.0, r], 99, 20000)
            if best is None or loss < best['loss']:
                best = {'r': r, 'seed': seed, 'loss': loss}
        best['cls'] = 'S' if S >= 0.8 else ('1' if r < 1 else '2')
        row.append(best)
    return row
```

### l6 screens[4] `train_cell` (5 hidden tests)

- W22 train_cell returns the class the paper figure predicts: **fails T5** (CPython: fails test 5).

```python
import numpy as np
from interp_ops_l3 import train_toy
from ai_papers_ops_l2 import classify_cell


def train_cell(r, S, steps, batch, seed):
    W, b, losses = train_toy(2, 1, S, [1.0, r], steps, batch, 0.01, seed)
    cls = 'S' if S >= 0.8 else ('1' if r < 1 else '2')
    return cls, W[0].tolist()
```

- W23 train_cell with seed fixed at 0 for every call (a fixed seed reused across points): **fails T5** (CPython: fails test 5).

```python
import numpy as np
from interp_ops_l3 import train_toy
from ai_papers_ops_l2 import classify_cell


def train_cell(r, S, steps, batch, seed=0):
    W, b, losses = train_toy(2, 1, S, [1.0, r], steps, batch, 0.01, 0)
    return classify_cell(W[0]), W[0].tolist()
```

### l6 screens[3] `classify_cell` (7 hidden tests)

- W24 classify_cell: S whenever the signs differ and one weight is large: **fails T3** (CPython: fails test 3).

```python
def classify_cell(w, threshold=0.5):
    big1, big2 = abs(w[0]) > threshold, abs(w[1]) > threshold
    if (big1 or big2) and w[0] * w[1] < 0:
        return 'S'
    if big1 and big2:
        return '?'
    if big1:
        return '1'
    if big2:
        return '2'
    return '0'
```

- W25 classify_cell: the larger weight decides when both are stored: **fails T1** (CPython: fails test 1).

```python
def classify_cell(w, threshold=0.5):
    big1, big2 = abs(w[0]) > threshold, abs(w[1]) > threshold
    if big1 and big2:
        return '1' if abs(w[0]) >= abs(w[1]) else '2'
    if big1:
        return '1'
    if big2:
        return '2'
    return '0'
```

### l8 screens[8] `allocation` (5 hidden tests)

- W26 allocation: G without alpha and beta inside: **fails T1** (CPython: fails test 1).

```python
def allocation(C, params):
    al, be = params['alpha'], params['beta']
    G = (params['A'] / params['B']) ** (1 / (al + be))
    N = G * (C / 6) ** (be / (al + be))
    D = C / (6 * N)
    return N, D, D / N
```

- W27 allocation: D = C/N, the 6 of C = 6ND left out: **fails T1** (CPython: fails test 1).

```python
def allocation(C, params):
    al, be = params['alpha'], params['beta']
    G = (al * params['A'] / (be * params['B'])) ** (1 / (al + be))
    N = G * (C / 6) ** (be / (al + be))
    D = C / N
    return N, D, D / N
```

### l5 screens[5] `runtime_estimate`, `grid_time` (5 hidden tests)

- W28 grid_time in minutes: **fails T2** (CPython: fails test 2).

```python
def runtime_estimate(flops, flops_per_second):
    return flops / flops_per_second


def grid_time(cells, seeds, seconds_per_run):
    return cells * seeds * seconds_per_run / 60
```

### l7 screens[4] `chinchilla_loss`, `huber` (6 hidden tests)

- W29 huber with the signed residual in the band test: **fails T5** (CPython: fails test 5).

```python
import numpy as np


def chinchilla_loss(N, D, params):
    return params['E'] + params['A'] / N ** params['alpha'] + params['B'] / D ** params['beta']


def huber(r, delta):
    return np.where(r <= delta, 0.5 * r * r, delta * (np.abs(r) - 0.5 * delta))
```

- W30 chinchilla_loss returns log L: **fails T1** (CPython: fails test 1).

```python
import numpy as np


def chinchilla_loss(N, D, params):
    return np.log(params['E'] + params['A'] / N ** params['alpha'] + params['B'] / D ** params['beta'])


def huber(r, delta):
    a = np.abs(r)
    return np.where(a <= delta, 0.5 * r * r, delta * (a - 0.5 * delta))
```

## Fix pass

Fixed 18, declined 2 (15, 17), 1 needing no change (20), 0 deferred. Graded answers changed: l7 screens[6] (band widened to 0.001 and the two slip bands to 0.001 and 0.002, key still 0.4466), l8 screens[4] (B key 0.07 with band 0.004; the `a` key unchanged; both slip keys dropped), l8 screens[2] and [3] (bands 0.02, keys unchanged). Stated figures changed: Huber fit now printed as A 476, B 381 to 382, alpha 0.3488, beta 0.282 (a 0.4466 unchanged); bootstrap interval "about 0.39 to about 0.5". Number script: CI runner exit 0; direct run with default threads and `ZQ_NUMBERS_STRICT=1` exit 0.

1. Fixed. Tables in l5 screens[6], l7 screens[6] and [8], l8 screens[4] print A 476, B "381 to 382" (the three builds give 381.39, 381.55 and 381.61, so no whole number holds), alpha 0.3488, beta 0.282; l7 screens[6] prose states the places "any machine reproduces", hints use 0.6308, the key stays 0.4466 with band 0.001 so the printed-figure route (0.4471) lands inside. Homework item 5 says "take these constants as given". The script checks bands under both thread settings and `shown_route` for l7 screens[6]. Report sentence replaced.
2. Fixed. l8 screens[7] prose, canvas interval (0.39 to 0.5, labelled "about"), summary, homework items[1] explain, items[4] prompt, model and rubric say "about 0.39 to about 0.5, about 0.1 wide, holding 0.4466 and 0.4565". The script recomputes all 200 refits and checks `0.38 < q1 < 0.40`, `0.48 < q2 < 0.51`, containment and width on both the recomputed and the cached values.
3. Fixed. l6 screens[8] now keys "The rule is missed there: report the cell and its 3 of 6 seeds"; "a matching shape" is a wrong option with a byKey line saying it loosens the rule after the result; "failed whole figure" stays wrong. screens[9] explain says the rule is missed twice and names the cells; prose, summary idea and l5 screens[4] explain state "the class in every cell, a cell that misses is reported as a miss".
4. Fixed. l8 screens[3] prose gives 2.3815 and 4.0310 (tolerance 0.02), screens[2] hint and feedback use a = 0.451613 (tolerance 0.02). Script: `shown_route` for both, on the printed and the four-figure inputs, and for l8 screens[4] cells.
5. Fixed. l7 screens[6] prose, l8 screens[3] explain and screens[4] explain, homework items[5] explain now say the level of the split also depends on A, B and the exponents. Script claims the two split figures (25.4 billion and 149 tokens; 58.5 billion and 28).
6. Fixed. l5 screens[0] row 2 "25 synthetic losses made from the published law"; screens[3] prose says the paper's constants made the losses; summary idea says so; l8 screens[7] option `no` names 0.4565 as the value that made our data.
7. Fixed (a), (b), (c). Retrained runs are compared on classes, losses to 2e-6 and weights to 2e-3; the edge check has its own variables; all 200 refits are recomputed; the "as given" constants of homework item 5 are checked as within the machine spread.
8. Fixed. Homework item 0 test 5 (`replicate_phase_row(0.9, [1.0], [1], 1000, 256)[0]['cls'] == '2'`), byKey `test-5`, W21 recorded as a mutant failing test 5.
9. Fixed by testing it. l7 screens[5] and homework items[2] test 8 fit from the single start (0, 0, -1, 0.5, 0.5) and compare the objective with 1.0649e-4 at 1e-5 (relative): TIGHT gives 1.06487e-4 on every build, SciPy's defaults 3.85e-3 (36 times higher). W2 and W7 are recorded as mutants with byKey `test-8`.
10. Fixed. Homework item 2 test 5 is now `[E, A / 476]` against `[1.702, 1.0]` at 0.003 (the paper's 1.69 misses by 4 times the band, its A by far); l7 test 5 uses 1.702 at 0.003 as well.
11. Fixed. "below a millionth of the loss".
12. Fixed. Prose names `np.quantile(a, 0.025)` and `np.quantile(a, 0.975)`; byKey `test-4` added; W10 recorded as a mutant failing test 4. W15 and W16 stay accepted-alternative failures on exactness, now with the call named in the prose.
13. Fixed by dropping both slip keys of l8 screens[4] (`a-abs`, and `b-truth`, whose 7.1% falls inside the new band of the B key).
14. Fixed. Cell C is $r = 0.3$, $S = 0.9$ (S, 6 of 6, checked in the script).
15. Declined. The class is named "S: both, superposed" once in l5 screens[4] and l6 screens[0], and the grid cells ("S 5/6") are compared with the script's runs; renaming the class would change graded labels for a style gain.
16. Fixed. Row labels copied to matrix `O`.
17. Declined. The module is frozen and `starts=[]` or a budget beyond 1e31 FLOPs is outside every call a screen makes; `ai_papers_ops_l2.py` changes only for a real error.
18. Fixed. (a) "six cells"; (b) the half-width claim computes the spread; (c) kept with a comment that they are the shown route.
19. Fixed by hedging. l8 screens[0] says the constants are "as we quote them"; the claim about which digits the paper prints is not made. The PDF check stays in KNOWN_ISSUES.
20. No change, as the review says.
21. Fixed by finding 1: the table figures are stated at the precision a learner's own run reproduces.
