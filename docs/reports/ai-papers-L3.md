# ai-papers level 3: Write-up and critique (report)

Author: content agent, wave 10, branch `ai-w10-ai-papers` (from `4e0d7b30`). Brief: `docs/briefs/ai-papers.md` Level 3 with `docs/briefs/ai-wave-rules.md` and `docs/briefs/ai-strand-interfaces.md`, plus the coordinator's addition of `problems-3.json`. Skill `ap-critique` throughout; ids, names and objectives from `course.json`. The level ends the paper track: a learner audits seeds and error bars, lists threats, writes a replication note on the level 2 work, and writes a critique of an invented paper.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l9-seeds-and-spread.json` | 11 | 3 | `seed_report` + `detectable_gain` (5) |
| `l10-error-bars-that-mean-something.json` | 12 | 3 | `paired_interval` + `discordant_se` (5), `item_bootstrap` (4) |
| `l11-threats-to-validity.json` | 12 | 3 | `false_alarm_rate` + `expected_best_of` (5) |
| `l12-the-replication-note.json` | 10 | 3 | none (the brief asks for none) |
| `review-3.json` | 8 items, `pass` 0.8 | | difficulty 2 to 3; two items per lesson |
| `homework-3.json` | 6 items | | `h-gap-intervals` performance task (d5, 4 mutants), `h-holm` (d3, 4), order with a distractor, longform critique (d5, 10-point rubric), two numerics (d4) |
| `problems-3.json` | 4 problems, 20 parts | | d4, d5, d4, d3; each draws on two lessons; every lesson covered |
| `app/content/data/ai/ai_papers_ops_l3.py` | module v1.0 | | signatures below |
| `app/content/data/ai/ai-papers-l3-seed-items.json` | 5 seeds by 500 questions, two methods | | written by the number script with `--write`; provenance line inside |

Canvases: `table` (seed tables, tap rows on a methods paragraph and on two note endings, discordant counts), `scatter` (seeds against the diagonal, tap), `pair` of two `plane`s with `tap: "sides"` (two means with their own intervals against the gap's paired interval), `plane` with a correlation slider driving the gap's interval through `derive`, `plane` with a slider on $k$ drawing the density of the best of $k$ and its mean through a `derive` integral, `place`, `multi`, `order`, `table` widget. Performance report: `docs/reports/ai-papers-3-perf.md`.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. No `[source-ban]`, `[ai-mutants]` or `[key-length]` warning on these files; advisory only (O2 long sentences, three problem screens in l12 without a canvas).
2. Voice: `VOICE_BASE=app/content/courses/ai-papers/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L3`: passed, strict coverage (0 uncovered, 67 literals with reasons), about 2 s. It runs all 6 code widgets (solution, starter, 27 mutants) in CPython and checks every problem-set part.
4. Playthrough: see below.

Also: `grade-all.mjs --file <each> --code --strict-feedback --local-cdn <pkgs>`: 0 failures on all seven files (6 Python widgets in Pyodide 0.27.7; every mutant first fails its named test, every byKey test line reached; the exact bootstrap tests agree in Pyodide). `fresh-check.mjs --file` on `problems-3`, `review-3` and `homework-3`: 0 hits (advisories only: the shared constants 0.975, 80% and 2.802). `same-course-reuse.mjs --all`: nothing for the course after two rewordings (a problem part that retold an l11 question, and a rate 0.975 shared with the homework).

Playthrough (`--local-cdn <pkgs>`), all passed, browser relaunches 0:
- `--mobile` (desktop and 440 x 956), every file after the last edit to it: l9 14 checks, quiz 3/3; l10 15 checks, quiz 3/3; l11 15 checks, quiz 3/3; l12 13 checks, quiz 3/3; review-3 8 of 8 recorded; homework-3 6 of 6 right, 29 of 29 marks, the performance starter fails, the longform marked by the button; problems-3 4 problems, 20 parts.
- `--tablet` (1032 and 1376), all seven files: all passed.
- `--why --mobile`: l12, review-3 and problems-3 (18 typed slips routed to their own lines); l9 to l11 were played with `--why --mobile --shots` before their last small edits (prose, a hint highlight, an explain patch), and with `--mobile` and `--tablet` after them.
- Screenshots read: the seed table and scatter hook, the pair of interval charts, the correlation slider (the derive caption and segment follow the slider), the best-of-k density with its live mean, the methods paragraph, the discordant table, the trap table, the code screens, the results table on a phone (columns trimmed so the verdict cell shows), the place screens, the longform card at 440 and the problem parts. Fixed from them: l11's explore prose named the wrong curve as solid; l11's place screen dropped its context table, which pushed the task off a phone screen; l12's results table lost a column.

## Timing of graded cases

All pure-Python cases run in milliseconds. The heaviest: `item_bootstrap` tests 1 and 2 (2,000 resamples of 800 questions) and `h-gap-intervals` tests 6 and 7 (2,000 two-way resamples of 5 by 500), each about 0.1 s in CPython; `grade-all` ran each file's code, package loading included, in 2 to 8 s. Every case is under a third of its 5 s limit (the homework widget carries `budget` 10,000).

## Numbers and sources (two routes each, in the script)

- TwinNorm's seeds (invented; the brief's figures): means 71.9 and 72.6, seed sds 0.9354 and 1.1895, gaps 0.8, 1.1, 0.3, 0.9, 0.4 with sd 0.3391 (module and NumPy). Paired standard error 0.1517, $t = 4.62$, $p = 0.0099$ (`ttest_rel`); Welch 0.6768, $t = 1.03$, $p = 0.33$ (`ttest_ind`). Interval 0.279 to 1.121 with $t_{0.975,4} = 2.776$. Correlation across seeds 0.977 (formula and `corrcoef`).
- Seeds needed (normal formula, as `nn-train` L4 taught it): 10.03 so 11 for 0.3 points, 3.61 so 4 for 0.5 (closed form and a power search). New here: the reader's view, the smallest detectable gain $(z_{0.975} + z_{0.8})s_d/\sqrt n$: 0.55 with 3 seeds, 0.42 with 5, 0.30 with 10. Added honesty the brief did not have: under the $t$ distribution (noncentral $t$ power search) a 0.3-point claim needs 13 seeds and a 0.5-point one 6, and 4 seeds give power 0.52; l9 says so.
- Items: fresh numbers, because `post-train` L4 already used the brief's 1,000 questions with 40 and 60 discordant. Here 800 questions, 529 both right, 31 A only, 55 B only, 185 neither (70.0% against 73.0%): paired standard error 0.01154 (formula and sd of the per-item gaps over $\sqrt n$), unpaired 0.02256, $z$ 2.60 against 1.33. A 70% score on 200 questions has standard error 0.0324. Item bootstrap (2,000, seed 0): about 0.009 to 0.053, half-width within 10% of $1.96 \times 0.01154$ (two loops).
- Many benchmarks: fresh, because `post-train` L4 and `testing` L3 both used twenty. Sixteen tests: 0.5599 (closed form; a simulation within 0.005), Bonferroni 0.003125. One-sided false wins, as the `post-train` L4 fix pass set them: $1 - 0.975^{16} = 0.333$. Forty strategies: 0.8715.
- Best of $k$: expected maximum of five standard normals 1.16296 (Simpson and `quad`; a 400,000-draw simulation within 0.01); 0.846 for three, 1.029 for four, 1.54 for ten; set beside `post-train` L4's ceiling $\sqrt{2\ln k}$ (1.79 for five).
- Contamination check: 46 of 1,150 questions flagged, clean accuracy 774 of 1,104 = 0.7011 against 0.7104 overall.
- l12 reports level 2's own figures (from `docs/reports/ai-papers-L2.md`): $a$ = 0.4466 (Huber) and 0.4475 (least squares) against 0.4565, tolerance 0.02; $A$ 476.3 and 424.0 against 406.4 (17%); $B$ 381.5 (7.1% below 410.7); bootstrap 0.39 to 0.49; 60 of 72 starts reach the lowest objective; 11 of 20 cells superposed, 3 of 6 seeds at $r = 0.7$, $S = 0.8$.
- Homework data: gap 0.0312; seed interval 0.0070 to 0.0554; question interval 0.0079 to 0.0545; combined bootstrap about −0.004 to 0.063, the only one reaching below zero (conservative: resampling seeds and questions together counts each cell's noise twice, so the gap is borderline here, not clearly zero), more than 1.2 times either width for every bootstrap seed 0 to 9 (module, `scipy.stats.sem` and a second loop). Holm on twelve benchmarks: 4 survive, against 2 under Bonferroni and 7 uncorrected (module and a hand loop).
- Bootstrap figures are stated rounded ("about 0.009 to 0.053"); the exact tests compare means of 0/1 counts drawn from PCG64, which are machine-independent (confirmed in Pyodide).

## Papers and what to check in the original

All papers in the lessons are invented and labelled so (TwinNorm, FlexAttend, GateMix, SlimRoute, SpanQA, CurveFit-X). Real papers named, in our words only: Henderson et al. (2018) and Bouthillier et al. (2021) in l9's generalise screen (a learner should check their main figures on seed variance before quoting them). No constant from either is quoted.

## Brief deviations and notes

- Code names: `seed_summary` (brief) is an `nn-train` L4 function and `seeds_needed` is its `runs_needed` under another name, so l9's code is `seed_report` and `detectable_gain` (the reader's side); 11 and 4 seeds stay as a numeric ladder and a quiz item. `paired_ci` became `paired_interval`, `bootstrap_diff` `item_bootstrap`, `familywise_rate` `false_alarm_rate`, `expected_max_normal` `expected_best_of`; `compare_methods` (taken by `convex`) became `method_gap_intervals`.
- H3.1 takes two seeds-by-questions matrices instead of the brief's four arguments: the per-seed scores are the row means, so the extra lists were redundant. Its "seed interval" uses $t$ on 4 df and its "item interval" averages each question over the seeds first.
- Many-benchmark and item figures are fresh (16 benchmarks, 800 questions) for the reasons above; the brief's 20 and 1,000 already appear in `post-train` L4.
- l12 places sentences into sections (`place`); the homework orders the sections (`order`), so the two do not retell each other.
- A performance task was required by the verb rule ("Build", "Write"); it is `h-gap-intervals`.
- `problems-3.json` was added at the coordinator's request; it is checked by this level's number script (the `problems` ref).

## Proposed course.json change

None.

## Shared code: `app/content/data/ai/ai_papers_ops_l3.py` (v1.0; NumPy in the bootstraps and the data maker, SciPy only in the two t intervals)

Ships to no widget; the number script uses it as one route of every figure and to write the data file.
- `SEEDS_A`, `SEEDS_B`: TwinNorm's five paired seeds
- `seed_report(a, b)` → `{'mean_a', 'mean_b', 'sd_a', 'sd_b', 'gap', 'sd_diff'}`
- `detectable_gain(sd_diff, n, alpha=0.05, power=0.8)`; `seeds_needed(sd_diff, delta, alpha=0.05, power=0.8)`
- `welch_se(a, b)`; `paired_interval(a, b, level=0.95)` → `(gap, low, high)`; `seed_interval(ds, level=0.95)` → `(low, high)`
- `discordant_se(b_only, a_only, n)`; `items_from_counts(both, a_only, b_only, neither)` → `(a, b)`
- `item_bootstrap(a_items, b_items, n_boot, seed)` → `(q2.5, q97.5)`
- `false_alarm_rate(k, alpha)`; `expected_best_of(k, steps=4000, lim=10.0)`; `holm_adjust(pvalues)`
- `method_gap_intervals(items_a, items_b, n_boot, seed)` → `{'gap', 'seed_ci', 'item_ci', 'boot_ci'}`
- `make_seed_items(seed=11, S=5, n=500, lift=0.25, su=0.1, sv=0.08)` → `(A, B)` int arrays

## Backlog

Five bullets under "Raised later (ai-papers level 3)" in `docs/BACKLOG-INBOX.md`.
