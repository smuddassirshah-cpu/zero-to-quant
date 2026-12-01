# AI drills, pack 2 (session AP, brief `docs/briefs/ai-drills-2.md`)

Eight self-contained `ml-int` drills (skill `mi-code`, pack `mi`, pattern `ml-from-scratch`), one set session, eight index rows, a strict number script.

## Files

| Drill | Function | Difficulty | Pace | Tests | Planted (near miss fails) | Taught in |
|---|---|---|---|---|---|---|
| `mi-adam-update` | `mi_adam_update` | 3 | 900 s | 9 | 4 (test 5, two steps in a row) | `nn-train` l3-adam |
| `mi-batchnorm-train` | `mi_batchnorm_train` | 3 | 900 s | 10 | 4 (test 4, running variance) | `nn-train` l7-batch-norm |
| `mi-inverted-dropout` | `mi_inverted_dropout` | 2 | 600 s | 9 | 4 (test 4, a mask that keeps 3 of 4) | `nn-train` l11-dropout |
| `mi-conv-valid` | `mi_conv_valid` | 4 | 1200 s | 10 | 3 (test 4, last window on the edge) | `cnn` l3-convolution-in-2d, l5-stride-and-padding |
| `mi-bpe-one-merge` | `mi_bpe_one_merge` | 4 | 1200 s | 10 | 4 (test 2, the tie) | `gpt` l2-merging-pairs |
| `mi-kl-rows` | `mi_kl_rows` | 2 | 600 s | 10 | 4 (test 4, q = 0 where p > 0) | `info` l6-the-extra-bits |
| `mi-top-k-sample-probs` | `mi_top_k_probs` | 3 | 900 s | 10 | 4 (test 7, a tie at the cut) | `gpt` l8-generating-text |
| `mi-td-zero` | `mi_td_zero` | 3 | 900 s | 10 | 4 (test 6, an update feeds the next target) | `rl` l10-one-step-ahead |

Each has two examples, constraint objects for every argument, a hint, two notes, a `how` with the real test count, and its lesson cited in the `brief`. No fallback was used: `gpt` l8-generating-text teaches temperature and top-k (screens 1 to 4), and `rl` l10-one-step-ahead teaches TD(0) with the terminal rule (screens 2 and 4).

Names: every function is prefixed `mi_` because `adam_update` (and close relatives such as `adam_step`, `batchnorm_forward`, `dropout_forward`, `conv2d_valid`, `kl_bits`, `td0_update`) already exist in strand lessons. `fresh-check.mjs --file` gives 0 hits on all eight.

Conventions kept from the lessons: Adam's epsilon outside the root (l3); batch-norm variances over N for the output and the running pair, momentum 0.1 (l7); inverted dropout scaled in training only (l11); cross-correlation, unflipped, output side floor((n - k)/s) + 1 (cnn l3, l5); BPE counts overlaps and merges left to right (gpt l2); KL sums over p > 0 (info l6); temperature 0 as argmax (gpt l8); a terminal TD step targets r alone (rl l10). Two deliberate differences, each stated in the brief: the BPE drill breaks ties by the smallest pair (brief's rule; l2 used first occurrence, which is the near miss), and the top-k drill keeps exactly k entries with the lower index on a tie (l8's threshold keeps every tie, which is the near miss).

Set session `drills/sessions/mi-sixty-2.json`: `mi-conv-valid` then `mi-bpe-one-merge`, 60 minutes (paces 20 and 20 leave 20 for checking). The brief asked for three drills; the validator (`checkDrillSession`) and the drill page take exactly two, so the session holds two (inbox bullet).

Index: eight rows appended to `app/content/drills/index.json` (`id`, `name`, `course`, `difficulty`).

## Checks

- Validator: 0 errors; no warning on any new file.
- Voice scan (`VOICE_BASE=app/content/drills/`, gate 35): 0 sentences over 35 words and 0 explanations over three sentences in the new files (the folder's other findings are older drills: `mi-cross-entropy-logits` how line and two doubled words in `ci-` slips).
- Number script `docs/reports/ai-drills-2-numbers.py`, through `run-number-scripts.mjs --only ai-drills-2` with the venv and `ZQ_NUMBERS_STRICT=1`: 340 of 340 checks, coverage strict, 0 uncovered, 5 literals (the tolerance 10^-9, the 5-second limit, the byte maximum 255, "doubles" for the scale 2 checked in two tests, and "set 2" in the session name).
- `grade-all.mjs --file <drill> --code --strict-feedback`: 0 failures on each (drills carry no `mutants` or `byKey`, so it checks nothing; inbox bullet).
- `planted-check.mjs --drill <id> --near-miss`: 0 failures on each of the eight; the number script also asserts the near miss fails exactly one test.
- `same-course-reuse.mjs --all`: 0 errors, none of these files listed.
- Playthrough: `--drill` for each of the eight green (dropout and convolution replayed after their NumPy prelude was added); `--session` (the sample session) green. `--drills --mobile`: all eight new drills and the sample session green; 291 of 292 drills pass, the one failure is the older `rq-online-ols-py` (a display equation 4 px past 440, not in this pack's edit list). `--session mi-sixty-2` is refused: the flag sits only the sample session (inbox bullet); the set session is checked by the validator and by the number script (two pack drills, paces 20 and 20 in 60 minutes).

## Numbers and their second routes

Route A is each model solution (NumPy), which wrote every `expect`. Route B is in the script: per-coordinate float loops (Adam, batch norm, dropout, top-k), `scipy.signal.correlate2d` then subsampling (convolution), `scipy.special.rel_entr` (KL), `collections.Counter` with a sort and a recursive merge (BPE), a dict reduce (TD(0)). Every stated figure in a `why`, `note`, notes and constraint line is recomputed or tied to its call, prelude or constraint object. Three figures were wrong in the first draft and fixed before commit: the KL one-row value (0.0574, now 0.0877), the four-category KL (0.4459, now 0.4458) and the flipped-kernel sum in the convolution test 2 (17, now 13).

## Proposed course.json change

None.
