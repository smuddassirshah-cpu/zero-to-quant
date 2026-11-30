# ai-papers level 2: performance task

`homework-2.json`, `h-fit-third-approach`, item 3 of 6. Kind `code` (Python, NumPy and SciPy).

Matched objective: l7-fitting-a-scaling-law "Implement the fit of Chinchilla's third approach with a Huber loss and many starts." (the verb rule matches "Implement").

Task: from a blank function, `fit_third_approach(N, D, L, starts)` writes the whole third-approach fit with no help from the level's module: the prediction $\log L = \operatorname{LSE}(a - \alpha\log N, b - \beta\log D, e)$, the Huber loss with $\delta = 10^{-3}$ summed over the runs, L-BFGS-B from every start (options `ftol` 1e-15, `gtol` 1e-12, `maxiter` 20,000) keeping the lowest objective, and the dict `E`, `A`, `B`, `alpha`, `beta`, `a`, `fun`.

Tests: 7 hidden, 1 example, on `ai-papers-chinchilla-synthetic.csv`. (1) Three starts, two of which stop in poor minima on both NumPy builds, give exactly the lowest of their three single-start objectives (the learning-loop rule's exact search test). (2) From 8 starts the objective is $1.065 \times 10^{-4}$ to $10^{-4}$ relative (pins the Huber loss, its $\delta$ and the sum). (3, 4) $\alpha$ and $a$ within 0.02 of 0.3392 and 0.4565. (5) $E$ within 0.01 of 1.70. (6) One run's loss 30% too high: $\alpha$ stays within 0.02 of 0.3392 (squared error gives 0.198). (7) The keys. Mutants: squared error (test 2), a mean instead of a sum (test 2), the last start kept (test 1), alpha's share as $a$ (test 4), $\log E$ returned (test 5); each test has a byKey line.

Timing: about 22 fits over the 7 tests, 79 ms a fit in Pyodide 0.27.7 (72 single fits took 5.7 s in node with the local Pyodide); no test above about 1 s, under a third of its 15 s limit (`budget` 10,000).

Gates:
1. `cd app && node tools/validate.mjs 2>&1 | tail -5`: 0 errors; no `[source-ban]` or `[ai-mutants]` warning on these files.
2. `VOICE_BASE=app/content/courses/ai-papers/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences.
3. Numbers script: `node tools/run-number-scripts.mjs --python <venv> --only ai-papers-L2`: passed, strict coverage; it runs this widget's solution, starter and five mutants in CPython.
4. Playthrough: `node tools/playthrough.mjs --set ai-papers/homework-2 --why --local-cdn <pkgs>`, with and without `--mobile`: passed, the performance starter fails; `grade-all.mjs --file content/courses/ai-papers/homework-2.json --code --strict-feedback`: 0 failures.

Overlapping screens: l7-fitting-a-scaling-law screens[4] (`chinchilla_loss`, `huber`) and screens[5] (`fit_law`, which imports `law_objective` and `TIGHT` from `ai_papers_ops_l2`). New here: the objective written from nothing (LSE prediction and Huber loss in one function), the stopping options, and robustness to a corrupted run tested directly.
