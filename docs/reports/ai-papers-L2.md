# ai-papers level 2: Replicate one result (report)

Author: content agent, wave 9, branch `ai-w9-ai-papers` (from `0891fd62`). Brief: `docs/briefs/ai-papers.md` Level 2 with `docs/briefs/ai-wave-rules.md` and `docs/briefs/ai-strand-interfaces.md`. Skill `ap-replicate` throughout; ids, names and objectives from `course.json`. Two published results are replicated: the two-feature phase diagram of Elhage et al. (2022), *Toy Models of Superposition* (a second figure of the paper whose sparsity sweep `interp` L3 replicated), and the third-approach fit of Hoffmann et al. (2022), on supplied synthetic losses.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l5-a-replication-target.json` | 10 | 4 | `runtime_estimate` + `grid_time` (3) |
| `l6-the-phase-diagram.json` | 10 | 3 | `classify_cell` (4), `train_cell` (4, ships `interp_ops_l3.py` and `ai_papers_ops_l2.py`) |
| `l7-fitting-a-scaling-law.json` | 11 | 3 | `chinchilla_loss` + `huber` (4), `fit_law` (4, SciPy, the CSV and both modules) |
| `l8-when-it-does-not-match.json` | 11 | 3 | `allocation` (4) |
| `review-2.json` | 10 items, `pass` 0.8 | | difficulty 2 to 4; l5 2, l6 3, l7 3, l8 2 |
| `homework-2.json` | 6 items | | `replicate_phase_row` (d5, 4 mutants), `bootstrap_exponent` (d4, 3), `h-fit-third-approach` performance task (d5, 5), order with a distractor, longform (10-point rubric), numeric |
| `app/content/data/ai/ai_papers_ops_l2.py` | module v1.0 | | signatures below |
| `app/content/data/ai/ai-papers-chinchilla-synthetic.csv` | 25 rows, 759 bytes | | written by the number script with `--write` |
| `app/content/data/ai/ai-papers-l2-runs.json` | 23,691 bytes | | the 120 grid runs, the 6 runs of r = 1, S = 0, 200 bootstrap refits; `--write` |

Canvases: `place` hooks, `plane` on log axes (the budget line with a log speed slider; the three cells on importance and density axes; the allocation against compute with stop sliders on the exponents; the Huber and squared losses with a delta slider), `number-line` (two draggable weights with a live class; tolerance bands), `matrix` (the 4 by 5 grid with the superposed cells washed in Why?; two regime grids side by side), `scatter` with groups (the 25 losses by $D$), `table`. Performance report: `docs/reports/ai-papers-2-perf.md`. `interp_ops_l3.py` ships byte-identical (SHA-256 `46714ccddcf1`, checked by the script).

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors; no `[source-ban]`, `[ai-mutants]` or `[key-length]` warning on these files (advisory `O2-long-sentence`, point-hint and canvas-kind warnings only).
2. Voice: `VOICE_BASE=app/content/courses/ai-papers/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L2`: passed, about 60 s, strict coverage (0 uncovered, 62 literals with reasons). It runs all 9 code widgets (solution, starter, 35 mutants) in CPython.
4. Playthrough, `--local-cdn`, `--why --mobile` (desktop and 440 x 956 in one run), and `--tablet`: see below.

Also: `grade-all.mjs --file <each> --code --strict-feedback --local-cdn <pkgs>`: 0 failures on all six files (9 Python widgets run in Pyodide 0.27.7, every mutant first failing its named test, every byKey test line reached). `same-course-reuse.mjs --all`: nothing for the course. `perf-reports.mjs`: no gap for ai-papers.

Playthrough (`--local-cdn <pkgs>`), all passed, browser relaunches 0:
- `--why --mobile --shots` (desktop and 440 x 956): l5 14 checks, quiz 4/4; l6 13 checks, quiz 3/3; l7 14 checks, quiz 3/3; l8 14 checks, quiz 3/3; review-2 10 of 10 recorded; homework-2 6 of 6 right, 31 of 31 marks, the performance starter fails, the longform marked by the button.
- `--mobile --tablet` (desktop, 440, 1032 and 1376), all six files after the last layout edits: all passed; l5 replayed alone with `--why --mobile --tablet` after its slider change.
- Screenshots read: the place hooks, the log-axis budget line (its caption ran over the axis label, so the live figure moved into the point's label and the slider now moves $k$ in $10^k$, since the raw readout ran off a phone), the l5 sketch (a matrix whose column labels overlapped, now a table), the two-weight number line with its live class, the 4 by 5 grid and its Why? wash, the regime grids, the 25-loss scatter, the Huber curves, the allocation lines (caption reworded), the fit tables (row labels shortened so a phone shows every column), the longform card at 440. No overlap or clipping left that I could see.

## Timing of graded cases (Pyodide 0.27.7 in node, local copy)

A toy run of 1,000 steps of 256 takes 0.17 s and 3,000 steps of 1,024 0.73 s; one Huber fit from one start, L-BFGS-B with the tight stopping rule, 79 ms on average (72 single starts in 5.7 s); `import scipy` 1.3 s (outside the case limit). Largest cases: `train_cell` 0.2 s a test; `fit_law` test 1 six fits, about 0.5 s; `replicate_phase_row` tests 2 and 3 about 0.6 s; `bootstrap_exponent` test 2 twenty fits, about 1.6 s; `h-fit-third-approach` tests 2 and 6 eight fits, about 0.7 s. Every code widget that trains or fits carries `budget` 10,000 (limit 15 s), so every case is under a third of its limit on a desktop; a phone 3 to 5 times slower stays inside the limit.

## Numbers and sources (two routes each, in the script)

- Published constants (Hoffmann et al. 2022, third approach, as the brief quotes them; not checked against the PDF from this container): $E = 1.69$, $A = 406.4$, $B = 410.7$, $\alpha = 0.3392$, $\beta = 0.2849$; the screens say to check them against the paper's appendix. $a = 0.4565$. At $C = 5.76 \times 10^{23}$: $N_{\text{opt}} = 4.031 \times 10^{10}$, $D_{\text{opt}} = 2.382 \times 10^{12}$, 59.08 tokens a parameter; rounded exponents 0.34 and 0.28 give $3.219 \times 10^{10}$ and 92.65 (closed form, module, bounded search). Law values 1.9174, 1.9639, 3.3956, 2.5271 (module and math). Runtime $2.743 \times 10^{14}$ s, 8.7 million years either year length; one year needs $1.825 \times 10^{16}$ FLOPs a second.
- The synthetic data: regenerated by the module and by the generator written out again (agree to 1e-12), compared with the CSV byte for byte.
- The Huber fit (72 starts, module, L-BFGS-B with `TIGHT`), CI build: $E = 1.702$, $A = 476.3$, $B = 381.5$, $\alpha = 0.34883$, $\beta = 0.28155$, $a = 0.4466$; the screens state it at the precision that holds on the CI build, default threads and Pyodide ($A$ 476, $B$ 381 to 382, $\alpha$ 0.3488, $\beta$ 0.282, $a$ 0.4466), and only homework item 5 uses the CI build's digits, as constants "as given", objective $1.065 \times 10^{-4}$. Route B: my own objective (`logaddexp.reduce`), L-BFGS-B then a Nelder-Mead polish: $a$ within 2e-4, $E$ within 0.2%, $A$ within 0.5%. Least squares from the truth: $E = 1.674$, $A = 424.0$, $B = 356.8$, $\alpha = 0.34208$, $\beta = 0.27712$, $a = 0.4475$ (`least_squares` and L-BFGS-B on the squares). Gaps: $A$ 12% (12.3%) between the fits, 17% and 4% above 406.4; $B$ 6.9%; $a$ 0.001 (0.2%). Our fit's allocation: 36.7 billion, about 71 tokens a parameter. The tables on screen are read back and compared with the computed fits.
- One start, $(0, 10, -1, 0.5, 0.2)$: $E = 2.40$, $A = 118$, $\beta > 1$, data term below $10^{-6}$, objective 24.9 times the best. One run 30% too high (row 12): Huber $\alpha = 0.3478$, $a = 0.4462$; squared error on $\log L$ $\alpha = 0.1984$, $a = 0.3942$ (72 starts each).
- Bootstrap (200 resamples, seed 0, starts `S2`): middle 95% about 0.39 to about 0.5 (0.3885 to 0.4945 on the CI build, 0.5007 under default threads; numpy and by hand); all 200 refits are recomputed on every run and the quantiles are checked by bands. Homework: 10 refits with seed 3 give 0.3928 to 0.4783, the same in Pyodide and the venv.
- The phase diagram (n = 2, m = 1, Adam 0.01, 3,000 steps of 1,024, 6 seeds, lowest `toy_eval_loss` on 200,000 samples from seed 99): rows $S = 0$: 1 1 1 2 2; $S = 0.5$: 1 1 S (4/6) S 2; $S = 0.8$: 1 S S (3/6) S (3/6) S; $S = 0.9$: S (5/6) S S (3/6) S (3/6) S. 11 of 20 superposed. Every class agrees between the module rule and a sign-product rule, and the grid on screen is read back and compared. The trap cell $r = 0.7$, $S = 0.8$: seeds 0, 2, 3 superposed at 0.0110 to 0.0111, seeds 1, 4, 5 keep feature 1 at 0.0395 (3.6 times). The edge cell $r = 1$, $S = 0$: losses 0.08303 to 0.08352, seed 4 lowest by 0.00001, and on a second evaluation batch (seed 97) seed 5 is lower. Short runs (1,000 of 256): cell B gives 2, cell A gives 1, $r = 1$, $S = 0.9$ gives S for seed 0 (loss 0.0037) and 2 for seed 1, exactly as the brief said.
- Every other figure (budgets, tolerance gaps, Huber values, half-lives, the broker band, review and quiz arithmetic) is checked twice in the script.

## The paper's figure and what was not checked

The paper could not be fetched here, so no screen claims that our grid matches the published figure. l5 and l6 describe the figure as the brief and `interp` do (axes: relative importance of the second feature and density $1 - S$; three regions), say the tolerance is the paper's class in each cell, and ask the learner to open the figure and place our 20 cells against its regions. Checks a reader should make in the original: the axis ranges and region boundaries of the phase-change figure (Elhage et al. 2022); the four-place exponents in the Chinchilla appendix (the L1 KNOWN_ISSUES entry still applies); what Besiroglu et al. (2024) report, described in l8 in our words only, and whether the original authors replied (l8 says to look for a reply rather than asserting one).

## Brief deviations and notes

- Grid time: the brief's 0.85 s a run gives 102 s (kept as a code test); the screens use our measured 0.75 s (0.73 s in Pyodide), 90 s.
- The fit uses L-BFGS-B with `ftol` 1e-15, `gtol` 1e-12: SciPy's default stops on an absolute change near 2e-9, and this objective is near 1e-4, so with the default only 4 of 72 starts reach the best minimum (60 of 72 with the tight rule). l7 says so in one sentence; the brief's figures (E 1.7016, A 476.0, B 381.3) came from the default rule and the unrounded losses.
- The fitted $A$ and $B$ and the bootstrap's upper quantile depend on the BLAS build (inbox bullet), so the screens state them only at the precision that holds on all three builds (the CI build, default threads, Pyodide); no screen says "as computed in CI".
- The trap start is $(0, 10, -1, 0.5, 0.2)$, which stops in a poor minimum on both NumPy builds; the brief's single-start example was generic.
- l6 classes are dragged with `place` rather than typed in a table (inbox bullet). The hook asks for three predictions, as the brief says.
- l8's ladder on the two methods asks for B and $a$ (6.9% and 0.2%); l7's edge already asks for $A$ (12%).
- H2.2 replaces `fit_law` by a stand-in in test 1 to compare the resampling exactly; tests 2 to 4 are thresholds from the script.
- The homework has a sixth item, a numeric on our fit's allocation (36.75 billion), beside the brief's five; the performance task is the third item (the verb rule matches "Implement").

## Proposed course.json change

None.

## Data README rows (for the main session; inbox bullet)

`ai-papers-chinchilla-synthetic.csv`: 25 synthetic losses, $N \in \{10^7, \ldots, 10^9\}$ by $D \in \{2 \times 10^8, \ldots, 2 \times 10^{10}\}$, from the published third-approach law times $e^{\varepsilon}$, $\varepsilon \sim N(0, 0.01^2)$ from `default_rng(2026)`, written by `docs/reports/ai-papers-L2-numbers.py --write`; 759 bytes; generated for this course. `ai-papers-l2-runs.json`: the phase-diagram runs and bootstrap refits, same script; 23,691 bytes. Credit line: "Synthetic losses and runs generated for this course."

## Shared code: `app/content/data/ai/ai_papers_ops_l2.py` (v1.0, NumPy; SciPy imported inside the fit functions)

Imports `train_toy` and `toy_eval_loss` from `interp_ops_l3` (ship both files).
- `PUBLISHED`: dict `E`, `A`, `B`, `alpha`, `beta` (1.69, 406.4, 410.7, 0.3392, 0.2849)
- `START_GRID`: the 72 starts; `TIGHT`: `{'ftol': 1e-15, 'gtol': 1e-12, 'maxiter': 20000}`
- `runtime_estimate(flops, flops_per_second)` → seconds; `grid_time(cells, seeds, seconds_per_run)` → seconds
- `classify_cell(w, threshold=0.5)` → `'1'`, `'2'`, `'S'` (opposite signs), `'0'` or `'?'` (same sign)
- `train_cell(r, S, steps=3000, batch=1024, seed=0, lr=0.01)` → `(cls, W, b)`
- `best_of_seeds(r, S, seeds, steps=3000, batch=1024, eval_B=200000)` → `{'cls', 'seed', 'loss', 'w', 'agree'}`
- `chinchilla_loss(N, D, params)`; `huber(r, delta=1e-3)`; `law_objective(p, logN, logD, logL, delta=1e-3)`, `p = [a, b, e, alpha, beta]`
- `fit_law(N, D, L, starts, delta=1e-3, options=None)` → `{'E', 'A', 'B', 'alpha', 'beta', 'a', 'fun', 'x'}` (options default `TIGHT`)
- `allocation(C, params)` → `(N_opt, D_opt, D_opt / N_opt)`; `allocation_numeric(C, params)` → the same by a bounded search
- `bootstrap_exponent(N, D, L, n_boot, seed, starts)` → `(q2.5, q97.5)` of $a$
- `make_synthetic(seed=2026)` → `(N, D, L)` unrounded

## Backlog

Six bullets under "Raised later (ai-papers level 2)" in `docs/BACKLOG-INBOX.md`.

## Problem set (`problems-2.json`, added later)

Branch `ai-ps-ai-papers`. Four chained problems, 17 parts (13 numeric, 4 choice), skill `ap-replicate`. Every paper, law, grid and run is invented and labelled so; no figure from Elhage et al. or Hoffmann et al. is used, and nothing in the set comes from a search or a stochastic run (every key is a closed form, so no figure can move between machines).

| Item | Parts | Lessons drawn on | Difficulty |
|---|---|---|---|
| `p2-phase-rerun`: classify six seeds by the rule (2 S), the lowest-loss record (S, 2 of 6), the grid time under a rerun rule fixed in advance (118.4 s), the verdict applied as written (one miss) | 4 | l5, l6 | 4 |
| `p2-check-run`: an invented law's prediction 2.8237, log residual 0.0156, its Huber loss $15.1 \times 10^{-6}$, the 1% target applied as written (a miss) | 4 | l5, l7 | 3 |
| `p2-allocation-claim`: $a = 31/68$, $G = 1.7758$, $N_{\text{opt}} = 31.36$ billion, 30.5 tokens a parameter, 45.8 at 100 times the budget (the abstract's fixed ratio fails) | 5 | l7, l8 | 5 |
| `p2-printed-exponent`: band half-width 0.0212, the smallest gap the printed 0.55 allows (0.033), 1.56 half-widths, the next cause to check | 4 | l5, l8 | 4 |

Checks: validator 0 errors (advisory `O2-long-sentence` only); voice scan 0 and 0; `ai-papers-L2-numbers.py` extended (classes by the module and a sign-product rule read from the item's table; the law, residual and Huber by the module and by hand; the allocation by the module's closed form and its bounded search; every `wrong` value from its named slip; `shown_route` on every key worked from printed figures), exit 0 through the CI runner and with `ZQ_NUMBERS_STRICT=1` under the CI pins (333 checks, 0 uncovered); `fresh-check.mjs --file` 0 hits (one advisory: the shared formula $D_{\text{opt}} = C/(6N_{\text{opt}})$, the course's definition); `same-course-reuse.mjs` no error for the course; `grade-all.mjs --strict-feedback` 0 failures (17 widgets); playthrough green desktop and `--mobile`, screenshots read at 440 px (the seed table fits).

## Fix pass (second read, ps-papers-safety)

Problem-set findings applied; see docs/reviews/review-ps-papers-safety.md "Fix pass". Number script updated where keys, tolerances or slips changed; it passes strict.
