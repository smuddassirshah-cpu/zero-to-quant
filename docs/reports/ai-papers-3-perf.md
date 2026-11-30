# ai-papers level 3: performance task

`homework-3.json`, `h-gap-intervals`, item 1 of 6. Kind `code` (Python, NumPy and SciPy).

Matched objective: l10-error-bars-that-mean-something "Build a paired confidence interval for a difference, over seeds and over evaluation items." (the verb rule matches "Build"; l12's "Write a replication note" also matches and is served by the self-marked critique `h-critique`, which cannot be the performance task of a `code` level: the one-task rule allows one).

Task: from a blank function, `method_gap_intervals(items_a, items_b, n_boot, seed)` takes two seeds-by-questions 0/1 matrices (row s of A paired with row s of B; `ai-papers-l3-seed-items.json`, 5 seeds by 500 questions) and returns the gap, a $t$ interval over the per-seed gaps, a normal interval over the per-question gaps averaged across seeds, and a two-way bootstrap that resamples seeds then questions from one generator.

Tests: 8 hidden, 1 example. (1) keys; (2) the gap 0.0312; (3) the seed interval (t on 4 df) within 1e-9; (4) the question interval within 1e-9; (5) a 300-resample bootstrap from seed 2, exact within 1e-9 (the means are counts over 2,500, so the PCG64 stream and the quantile rule fix it on any machine; confirmed equal in Pyodide 0.27.7 by `grade-all.mjs --code`); (6) the combined interval is wider than either one-source interval (the number script checks the ratio stays above 1.2 for bootstrap seeds 0 to 9); (7) only the combined interval reaches below zero; (8) a 2 by 3 planted case with hand-checkable intervals. Mutants: 1.96 for five seeds (test 3), the 2,500 cells treated as independent (test 4), questions resampled with the seeds fixed (test 5), questions drawn before seeds (test 5); each test they first fail has a byKey line.

Timing: test 6 and 7 run 2,000 resamples of a 5 by 500 matrix each, about 0.1 s in CPython and well under 1 s in Pyodide (the whole homework's code ran in 8.2 s under `grade-all.mjs`, SciPy and NumPy loading included); `budget` 10,000, so every case is far under a third of its limit.

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors; no `[source-ban]`, `[ai-mutants]` or `[key-length]` warning on these files.
2. `VOICE_BASE=app/content/courses/ai-papers/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L3`: passed, strict coverage; it runs this widget's solution, starter and four mutants in CPython and recomputes every interval by a second route (scipy.stats.sem and a second bootstrap loop).
4. Playthrough: `node tools/playthrough.mjs --set ai-papers/homework-3 --why --mobile --local-cdn <pkgs>` and `--tablet`: passed, the performance starter fails; `grade-all.mjs --file content/courses/ai-papers/homework-3.json --code --strict-feedback`: 0 failures.

Overlapping screens: l10-error-bars-that-mean-something screens[7] (`paired_interval`, a t interval over seeds) and screens[8] (`item_bootstrap`, a paired bootstrap over questions). New here: both sources of noise in one matrix, the per-question gap averaged over seeds, and the two-way bootstrap.
