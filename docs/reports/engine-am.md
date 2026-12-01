# Engine pass AM report

Branch `engine-am`, merged with `claude/inspiring-dirac-ckxdoa` (engine pass AN took 1305 to 1307, so these items are 1308 to 1314; the inbox AI-strand exam kind is pass AN's 1305, not built here). Hits below are from the merged content (content fix passes included). Items 1308 to 1314 (`docs/ENGINE-BACKLOG.md`, status block "engine pass AM"). Content was not edited. Hits below come from one run over every exam and bank file on this branch (`node tools/fresh-check.mjs --files <all exams and banks> --cross-numbers 3 --json`) and from `node tools/validate.mjs`.

## What landed

- 1308 `tools/fresh-check.mjs`: `option-set` hard hit (3 or more options, 3 non-trivial; order, case, punctuation and `$` ignored; yes/no style words and sets of bare numbers or fractions excluded; a set held by more than 5 units is boilerplate). `stem-match`: a `question` of 7 or more words, or prose plus question of 3 or more, equal after normalisation with the standard instruction sentences cut. Lesson files are not targets. Choice options may be strings or `{id, text}` objects. Test `tools/test-fresh-check-am.mjs`.
- Stem matches are **advisory** (exit 0); `--strict-stem` makes them errors. There are 73 current hits in 31 files (below), mostly a generic ask over a different setup, so under the brief's rule they land advisory until a content pass clears them. Option-set is a hard hit: 4 current hits in 3 files. CI does not run fresh-check on `app/content` (only the `test-fresh-check*` fixtures), so nothing in CI breaks.
- 1309: `--exam` and `--bank` run `--cross-numbers` by default (`--no-cross-numbers` turns it off), most shared numbers first. At the default of 3 shared numbers it lists 2090 pairs over 81 files: a triage list, read the top.
- 1310 `[band-margin]` is a validator warning (it needs the stored key, the asked places and the band, all in `pass8Rules`; `numbers_lib` has no asked-places reader). Fires when the key rounded to the asked places (4 significant figures when none, for keys stored at 7 or more) is outside the band or within 10% of its edge. Test `tools/test-validate-band-margin.mjs`. Current content: 7 warnings.
- 1311 `numbers_lib.normalise` leaves a number after `\sqrt{` readable (`tools/test-numbers-lib.py`). This can add strong numbers to coverage lists of existing number scripts; see the number-scripts note at the end.
- 1312 `playthrough.mjs` `drawChecks` opens each paper in turn (submit, continue). The draw checks of `mock-superday-research`, `mock-ml-research`, `mock-ml-research-2`, `mock-oa-code` and `mock-sample-draw-prefix` pass. 1310 numbered only.
- 1313 (coordinator addition) `[longest-key]` validator advisory per exam, mock or bank file (over 70% of at least 5 choice items), test `tools/test-validate-longest-key.mjs`. 1314 code-similarity advisory (identifiers renamed, token 4-shingle Jaccard, threshold 0.4): lexical, not a real AST.
- `tools/test-fresh-check.mjs` changed: its "mode is off without a flag" bank case now expects the default on and checks `--no-cross-numbers`.

## Hits on current content (not fixed)

### Option set (hard)
- `bank/coding-1.json` items[8] and `courses/algo-think/l11-sorting-by-hand` quiz[3]: O(log n), O(n), O(n log n), O(n^2).
- `exams/mock-sample-parts.json` items[0] and the two `py-found` sample homeworks (`sum(xs)/2`, `/len(xs)`, `//len(xs)`): a sample fixture built to match its homework.
- `exams/topic-1.4.json` items[4] and `courses/vectors/l10-undoing` screens[1]: the same set of 2 by 2 matrices.
- `exams/topic-3.6.json` `e-mean-ablation-stream` part 3: gone after the content fix. Before the merge it was an option-set hit on no run (the wording differed) but a stem hit ("Why do many studies prefer mean ablation?" against `interp/l13-knocking-out-a-head`), and it no longer appears in either list.

### Stem match (advisory), by file
- `bank/brainteasers-1.json`: items[0] <- brainteasers/l16-mixed-set; items[2] <- exams/topic-3.3; items[4] <- bank/brainteasers-4
- `bank/brainteasers-3.json`: items[6] <- brainteasers/l14-sums-in-one-line, review-3; items[8] <- puzzles/l12-ants
- `bank/brainteasers-4.json`: items[2] <- bank/brainteasers-1
- `bank/mental-4.json`: items[7] <- brainteasers/l12-clocks-and-trains
- `bank/probability-1.json`: items[0] <- bank/probability-2, -4; items[8] <- conditional/l6-adding-branches
- `bank/probability-2.json`: items[3] <- bank/probability-1, -4
- `bank/probability-3.json`: items[13] <- puzzles/l17-buffon
- `bank/probability-4.json`: items[0] <- bank/probability-1, -2; items[2] <- puzzles/l4-indicator-tricks
- `exams/mock-sample-parts.json`: items[1] <- py-found/homework-sample-parts
- `exams/mock-superday-trader.json`: parts[0] item 3 <- exams/topic-1.5, random-vars/homework-4; parts[2] item 0 <- exams/mock-trade-sample
- `exams/mock-trade-sample.json`: parts[0] item 0 <- exams/mock-superday-trader
- `exams/stage-0.json`: parts[0] item 14 <- trig/review-3
- `exams/stage-1.json`: parts[2] item 4 <- sql/l1-choosing-columns
- `exams/topic-0.1.json`: items[16] <- ratio/l3-what-percentage; items[27] <- exams/topic-2.3
- `exams/topic-0.4.json`: items[7], items[15] <- terminal/review-2
- `exams/topic-0.6.json`: items[8] <- proof/l9-one-to-one-onto
- `exams/topic-0.8.json`: items[17] <- ai-use/l5-asking-well; items[4] <- ai-use/l1-reading-the-internet
- `exams/topic-1.3.json`: items[21] <- integrals/l7-evaluating
- `exams/topic-1.4.json`: items[18] <- eigen/review-3; items[9] <- multivar/l17-stretching-the-grid, number-sense/l17-around-and-inside
- `exams/topic-1.5.json`: items[28] <- exams/mock-superday-trader, random-vars/homework-4
- `exams/topic-1.6.json`: items[16] <- estimation/l12-updating-a-belief, review-3; items[21] <- arma/l3-unit-root
- `exams/topic-1.7.json`: items[0] <- micro/l2-walking-the-book; items[1] <- markets/l10-cost-of-carry, review-3; items[24] <- markets/homework-3, review-3
- `exams/topic-2.1.json`: items[18] <- stat-learning/l16-groups-nobody-labelled
- `exams/topic-2.3.json`: items[6] <- exams/topic-0.1
- `exams/topic-2.6.json`: items[0] <- stat-models/l1-beyond-normal-errors; items[3] <- l10-rank-tests; items[15] <- l14-conjugate-priors; items[16] <- l16-fitting-by-mcmc, review-4
- `exams/topic-2.7.json`: items[3] <- nn-train/review-2; items[4] <- representations/review-3; items[14] <- sequence/l10-causal-mask, review-3; items[16] <- sequence/l15-counting-a-block, problems-4, review-4
- `exams/topic-2.9.json`: items[2] <- llm-apps/review-2; items[13] <- post-train/l2-the-chat-format
- `exams/topic-3.1.json`: items[19] <- pairs-rep/l12-cointegration-selection, review-3
- `exams/topic-3.2.json`: items[13] <- algebra/l14-rings
- `exams/topic-3.3.json`: items[2] <- bank/brainteasers-1; items[4] <- brainteasers/l4-weighing-coins; items[11] <- puzzles/l9-bayes-in-a-minute
- `exams/topic-3.4.json`: items[10], items[27] <- algebra/homework-3, l10-homomorphisms, review-3

### Code reference solutions (advisory, 20 hits in 10 files)
From 0.6: `bank/coding-3` items[3] against `algo-think/review-3` (0.69); `exams/topic-1.8` items[21] against `coding-int/l17-two-in-sixty` (0.88) and `drills/ci-balanced-run` (0.71); `exams/stage-1` against `drills/max-drawdown` (0.62); `mock-sample-data` against its drill and `systems/l15-no-allocation` (1.0, a fixture). From 0.4: `bank/coding-2` (0.40); `topic-1.2` items[20] against three `sql` screens (0.52); `topic-1.4` items[24] and [28] (0.41 to 0.59); `topic-1.7` items[27] against `trees/homework-2` (0.57); `topic-2.4` items[19] (0.46); `mock-sample-parts` (0.55).
The review's ML cases `v2-rank-auc` (0.74) and `ml3-calibration-error` (0.44) were caught before the content fix and are gone with it; `ml4-returns-to-go` and `ml2-count-params` were never caught (a different loop shape, below 0.4 or outside the length gate). A real AST comparison (`ast.dump` with names stripped) needs a Python helper in the tool.

### Band margin (7 warnings)
`number-sense/problems-1` items[2].parts[3]; `exp-log/problems-1` items[2].parts[0]; `random-vars/problems-2` items[1].parts[4]; `markov/problems-4` items[1].parts[3]; `markov/problems-5` items[1].parts[4]; `garch/problems-3` items[0].parts[3]; `topology/problems-3` items[0].parts[3]. The review's own ai-papers cases are not flagged: their keys are stored at the asked places, so a stored-key check cannot see that the true value sits elsewhere; that needs the number script (compare the key with the unrounded computation).

### Longest key (7 exam files, no bank file)
(`mock-ai-final` and `topic-3.6` no longer fire after their fix passes.) `mock-oa-sig-3` (9 of 11), `mock-oa-sig` (8 of 11), `mock-oa-strats` (6 of 8), `mock-oa-trader-2` (28 of 34),, `stage-0` (9 of 12), `topic-0.7` (12 of 14), `topic-3.4` (6 of 8). The ML mocks hold fewer than 5 choice items each, so they sit under the floor.

## Checks run
`node tools/validate.mjs`: 0 errors. `test-fresh-check`, `-pass8`, `-pkg3`, `-same-course-ae`, `-retold-af`, `-am`, `test-validate-band-margin`, `test-validate-longest-key`, `test-numbers-lib.py`, `ci-coverage`: pass. Playthrough draw checks as above. The `--changed --shard 1/16` smoke run and the number-scripts run are recorded at the foot of this file when they finish.
Smoke run `playthrough.mjs --all --changed --shard 1/16` was started twice and stopped by a container restart before it printed a result; the draw checks of five multi-paper mocks were run on their own and pass. Number scripts: the full run had 236 failures, all from a missing `sympy` or similar module in this sandbox except two caused by the `\sqrt{` change (1311: interp-L1 and sequence-L1 listed a root's radicand as uncovered); both scripts (`docs/reports/interp-L1-numbers.py`, `docs/reports/sequence-L1-numbers.py`) gained one `lv.claim(..., covers=[...])` and pass. The other 8 scripts that import `numbers_lib` and run here give the same result with and without the change.
