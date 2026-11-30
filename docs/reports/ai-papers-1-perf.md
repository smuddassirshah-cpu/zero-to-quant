# ai-papers level 1: performance task

`homework-1.json`, `h-fit-exponent`, item 3 of 6. Kind `code` (Python, standard library).

Matched objective: l4-plots-on-log-axes "Derive a slope and a fitted exponent from points read off a log-log plot." (the verb rule matches "Derive"; gpt level 4 set the precedent of a `code` task for a "Derive" objective that is computed, not proved).

Task: from a stub starter, `fit_exponent(points, floor=0.0)` takes `(N, L)` readings off a log-log plot in any order, fits $\log_{10}(L - \text{floor}) = c - \alpha \log_{10} N$ by least squares and returns `alpha` (positive for a falling loss), `a` $= 10^c$, and `n_min`, `n_max`, the range the exponent holds on; a reading at or below the floor raises `ValueError`.

Tests: 7 hidden, 1 example. The clean law $10N^{-0.1}$ (alpha 0.1 to $10^{-9}$, a 10 to relative $10^{-9}$); the floored curve $1.69 + 406.4N^{-0.34}$ at five sizes with the floor taken off (alpha 0.34, a 406.4); the range of unsorted readings; five readings rounded to three figures (alpha 0.3448, which is 0.34 to two places; numpy.polyfit agrees in the number script); a reading below the floor. Mutants: the slope returned as alpha (test 1), the intercept turned back with e (test 2), the floor never subtracted (test 3), the range taken from the first and last points (test 4); each test has a byKey line.

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors; no `[source-ban]` or `[ai-mutants]` warning on these files.
2. `VOICE_BASE=app/content/courses/ai-papers/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L1`: passed, strict coverage.
4. Playthrough: `node tools/playthrough.mjs --set ai-papers/homework-1 --why --local-cdn <pkgs>`, with and without `--mobile`: passed, the performance starter fails; `grade-all.mjs --file content/courses/ai-papers/homework-1.json --code --strict-feedback`: 0 failures.

Overlapping screens: l4-plots-on-log-axes screens[6] (`loglog_slope`, `slope_after_offset`). New here: the coefficient turned back from the intercept, the range kept beside the exponent, unsorted readings and the floor check, from a blank start.
