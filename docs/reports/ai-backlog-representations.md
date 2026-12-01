# AI backlog: representations feedback lines, and gpt l14 full value (session AO)

Worktree `ao-fb-repr`. Two jobs: stage B (feedback lines, ENGINE-BACKLOG 1269) on every representations file with code, and the `scale` route on `gpt/fluency-l14-counting-compute` now that engine 1319 has landed.

## Job 1: representations, `grade-all --code --strict-feedback --jobs 1`

Measured before: 18 failures in 10 files (7 unreachable, 11 missing), as the brief says. No timeouts. L5 had none. Every mutant below was run on its own against the widget's hidden tests (Pyodide, local CDN) before it went in. Hidden tests are unchanged and none was added.

| Level | File, widget | Was | Done |
|---|---|---|---|
| L1 | homework-1 items[0] | test-2, test-8 missing; test-3, test-5 unreachable | Lines added for test-2 (own cosine left in) and test-8 (no demeaning). test-3 line reworded and a new mutant added (sorts cosines smallest first). test-5 line now ends "leave a stock out by its index, not by a cosine of 1", with a new mutant that drops every cosine of 1 and so drops the exact twin. The twin's fitted cosine is exactly 1.0. The largest other off-diagonal cosine is 0.99992, so the mutant's 1e-9 threshold drops only the twin. |
| L1 | homework-1 items[1] | test-4 unreachable | New mutant: no guard on a zero row of `E`, so its NaN cosine sorts last, giving [0, 2, 1]. Line reworded: give the zero row cosine 0, not NaN. |
| L1 | l2 screens[9] | test-1 missing | Line for the raw dot product with no division. |
| L1 | l4 screens[9] | test-3 unreachable | New mutant returns `(X.T @ X).tolist()`. Tests 1 and 2 still pass and test 3 (`.shape`) fails. |
| L1 | l4 screens[10] | test-3 unreachable | New mutant stops once the loss is below 0.01 and passes the exact 5-step and 3-step tests. Line reworded: "Run all the steps you are given". |
| L2 | l6 screens[8] | test-2 missing | Line for no centring. |
| L2 | l6 screens[9] | test-3 missing | Line for scoring the model on uncentred days. |
| L2 | homework-2 items[1] | test-1, test-2 missing; test-3 unreachable | The old test-3 line named the smallest-eigenvalues mistake, but that mutant first fails test 1, so the line moved to test-1. New test-2 line for never trying k = 0. The old test-4 line held both mistakes and now keeps only the training-mean one. test-3 line first removed: four further mutants (`eig` unsorted, SVD columns, row reversal, training error) all first fail test 1 or test 4. Corrected in the fix pass: leaving out `np.asarray` first fails test 3 (the first test that passes plain lists), so the line is back with a mutant that drops the two `np.asarray` lines. |
| L3 | l9 screens[9] | test-1 missing | Line for drawing the noise before z. |
| L3 | l10 screens[9] | test-2 missing | Line for q's variance left out of its exponent (the gap at the posterior must be 0). |
| L3 | homework-3 items[0] | test-2 missing | Line for stepping up the gradient. |
| L4 | l14 screens[8] | test-4 missing | Line: pass the caller's `T`, since `eps_model` reads the step as t/T (checked in `representations_ops_l4.py`). |
| L4 | homework-4 items[0] | test-8 unreachable | New mutant loops over 0-based indices and passes T - 1 down to 0 to the predictor. Tests 1 to 7 pass. Line reworded to name the step number t = T, ..., 1. |

Totals: 11 lines added, 6 reworded, 1 removed, 6 mutants added.

There was also a voice fix. `voice-scan.py 35` found two sentences over 35 words, both from before this work: the l10 screens[8] `how` and the l20 screens[10] test-1 byKey line. Each was split, with no number or meaning changed.

Commits: "representations L1: feedback lines" to "L4", and "representations L3 and L5: feedback lines, two sentences over 35 words split".

## Job 2: `fluency-l14-counting-compute`, family `train-compute`

- `"scale": "{10^ce}"` added, and `accept` now ends ", or that full value typed out". No `full-value` slip, as the review's fix pass intended once 1319 landed.
- Prompt reworded. `same-course-reuse --file` (1321) listed 7 retold errors against l14 quiz[0]. The new prompt reads "Training runs $D$ tokens through a model with $N$ parameters. Find the compute it takes in units of $10^{ce}$ FLOPs, to 2 decimal places." It now gives 0 errors. Keys and slips are unchanged.
- Number script `docs/reports/fluency-ai-gpt-l14-counting-compute-numbers.py`: new `full_value_check()` over 60 draws.
  - It rebuilds $10^{ce}$ from $6ND$ alone, asserts it equals the drawn scale, and asserts the full value divided by the scale is inside the 0.005 band, both exactly and at 2 places.
  - It grades seven typed texts per draw on the widget `gen.playerItem` builds: the key, `m.mme21`, `m.mme+21`, `m.mmE21` and every digit, all right. Ten times the full count is wrong, and is routed to `power-of-ten` exactly when that slip is one place out. $2ND$ in full is routed to `forward-only`.
- Status line added to `review-fluency-ai-b.md` under "## Fix pass". The deferred paragraph in `fluency-ai-gpt-rl.md` now records the fix. gpt l13 `rule-billions` `"scale": 1e9` is still open.

## Gates (all from `app/`)

- `grade-all --code --strict-feedback --jobs 1`: 0 failures on all 20 representations files with code. The 10 edited files were rerun after the edits, l10 and l20 again after the voice split, and the other 10 were green in the first run.
- Number scripts through the runner, strict: representations L1 to L5 pass, and `fluency-ai-gpt-l14` passes.
- `test-fluency.mjs`: 1761 of 1761 passed. `grade-all --file <set> --fluency-seeds 60`: 0 failures.
- Validator 0 errors (warnings unchanged at 6452). Voice scan, representations and gpt: 0 and 0, and 0 sentences over 35 words.
- `same-course-reuse --all`: nothing for representations. Fluency set by `--file`: 0.
- Playthrough with and without `--mobile`, all passed: the 10 edited representations files plus l20 (`--local-cdn`), and `--fluency gpt/fluency-l14-counting-compute`.

Backlog: 4 bullets under "Raised later (representations feedback lines and gpt l14 scale, session AO)".
