# interp level 1: The residual stream and the logit lens (report)

Author: content agent, wave 8, branch `ai-w8-interp` (from `71ca01d0`). Brief: `docs/briefs/interp.md` Level 1 with `docs/briefs/ai-strand-interfaces.md`. Skill `ip-stream` throughout. Ids, names and objectives come from `course.json`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l1-the-stream-as-a-sum.json` | 11 | 4 | `split_head_writes` (3), `stream_parts` (3) |
| `l2-the-logit-lens.json` | 10 | 4 | `lens_logits` (4), `lens_curve` (3) |
| `l3-direct-logit-attribution.json` | 10 | 4 | `direct_attribution` (3), `top_writers` (3) |
| `l4-lens-on-the-tiny-gpt.json` | 11 | 3 | `first_layer_agreeing` (3), `mean_attribution_table` (3) |
| `review-1.json` | 8 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least once |
| `homework-1.json` | 6 items | | `h-layer-report` performance task (4 mutants), `attribute_pair` (3), order with a distractor, numeric, choice, longform (10-point rubric) |
| `app/content/data/ai/interp_ops_l1.py` | module v1.0 | | |

Canvases: `bars` (write norms; lens chances by stage with frames; grouped bars, with and without the final norm; contributions with negative bars; first-agreeing counts), `table`, `matrix` (W_O by head, W_U). Performance report: `docs/reports/interp-1-perf.md`. No problem set: the brief asks for none.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. No `[source-ban]` or `[ai-mutants]` warning on these files. The remaining warnings on them are canvas-kind changes between ladder screens and some sentences of 20 to 35 words.
2. Voice: `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only interp-L1`: passed in 9 s. Strict coverage leaves 0 uncovered numbers, with 13 literals that each carry a reason. The run makes 226 checks, including 10 code widgets and 32 mutants run in CPython.
4. Playthrough, `--local-cdn`, `--why --mobile` (desktop and 440 px): all six files passed. The lessons ran 14 or 15 checks each, the review recorded 8 of 8, and the homework marked 6 of 6 with the performance starter failing and the longform marked.

Also: `grade-all.mjs --code --strict-feedback` on the five files with code has 0 failures (10 Python widgets). `same-course-reuse.mjs --all` reports nothing for the course. `fresh-check --file` reports 0 hits on each of the six files. `rubric-passes` on the longform: rows 1, 3 and 4 cannot be left out.

## The model and the data

- The two-block tiny GPT of `gpt` L3 (`gpt-w2-*.json`): vocabulary 65, context 32, **width 32** (not the brief's possible 64), 4 heads of 8, MLP 128. Width 32 is enough for everything this level shows; nothing needs to change.
- Held-out text: the last 2,000 characters of `tiny-shakespeare.txt`, which `gpt` never trains on (its report confirms the last 25,000 are held out). They are cut into 62 windows of 32, so every "over 1,984 positions" figure covers the 1,984 predictions.
- The head is untied with a bias, and the attention output bias `proj_b` is a stream term of its own. So the stream has 14 terms: tok, pos, then 4 heads, a bias and an MLP per block.
- Code widgets read the weights through `gpt_ops_l2.read_weights` (shipped byte-identical through `data`). Later screens import `interp_ops_l1`. The screen that teaches a function gets its prerequisites in a hidden prelude and does not ship the module.

## Numbers (each two ways, in the script)

Route A is `gpt_ops_l2.forward_cache` plus `interp_ops_l1` (vectorised). Route B is a per-position, per-head loop forward with its own layer norm. They agree to $10^{-9}$ on every part, stage and contribution.

- Lens, mean chance of the true character after embedding / block 0 attention / block 0 / block 1 attention / block 1: 0.1027, 0.1095, 0.2815, 0.2896, 0.3550. Without the final norm: 0.0232, 0.1054, 0.1575. Stream length: 1.24, 3.68, 6.20. The embedding reading is 6.68 times uniform (1/65), and its top guess equals the input character at 3.3% of positions.
- Agreement with the final guess: 0.1457, 0.5232, 1. First agreeing reading: 289, 837 and 858 positions. The model is wrong at 1,040 positions; at 83 of them the lens after block 0 had the right letter.
- Direct attribution, true character against the runner-up: block 0's MLP has a mean of 0.1181 and block 1's MLP −0.0818 (sd 1.38, above 0 at 44.8% of positions). After `BUCKINGHA` (M against S) the difference is 2.8341 with a bias term of 0.0697; block 1's MLP contributes 2.58, block 0's head 3 1.75 and the token 1.43.
- Zeroing one head and rerunning (the l3 edge). Route A zeroes the head's slice of `z`; route B zeroes its rows of `proj_w`. For L0H2 the direct contribution is −0.21, yet zeroing cuts the difference by 2.05. For L1H0 the direct contribution is −0.82, yet zeroing moves it by only −0.06.
- Hand cases (matrix product and loop): logits (2, 0, −1), (2, 1, 0), (−1, 2, 1). The chance of B is 0.1142, 0.2447, 0.7054 (closed form $1/(1 + e^{-3} + e^{-1})$). Contributions are 0, 1, 1 to B and −2, 1, 4 to B − A.

## What a 32-wide tiny model shows and cannot

The lens and direct attribution work exactly as in the papers: nostalgebraist 2020; Belrose et al. 2023 is named as reading only; Elhage et al. 2021 for the paths view. But the model is small and its averages are small. Per-position contributions run to ±2.5, while the means stay within ±0.12. The lessons say so: the l4 trap and the review use "the average and its spread". The lessons also say that lens readings and attributions are not causes, and l3 shows this with a real ablation.

## Brief deviations

- `stream_parts(weights, idx, cache, n_head=4)`: the head writes and the token/position split need the weights and ids, which `forward_cache` does not keep.
- `lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0)` and `direct_attribution(parts, scale, gamma, w_diff)` treat `ln_gain=None` or `gamma=None` as "no final norm". The hand cases have no norm, and centring would change their figures (−2, 1, 4).
- `lens_curve(weights, cache, targets)` takes the weights for the final norm and head. `mean_attribution_table(weights, idx, targets)` runs its own forward pass. H1.2 is `attribute_pair(weights, ids, t, a, b)`, returning 15 values whose last is the bias term, so the values add to the difference exactly.
- l2's trap. The brief expected late layers to look overconfident without the norm. In this model the stream is short (1.24 to 6.20), so the head alone makes every stage look *less* sure, and the early stages most. The trap teaches what the model shows.
- Lens readings are drawn on `bars`, not `series`, so each stage carries its name.

## interp_ops_l1.py as shipped

v1.0, imports NumPy and `gpt_ops_l2`. Frozen once merged.
`WEIGHT_FILES`; `load_tiny_gpt(paths=WEIGHT_FILES)`; `held_out(text, n=2000, T=32) -> (X, Y)`; `split_head_writes(z, W_O, n_heads) -> list`; `stream_parts(weights, idx, cache, n_head=4) -> (names, vectors)` (names `tok`, `pos`, `L<i>H<h>`, `L<i>.bias`, `L<i>.mlp`); `final_scale(resid, eps=1e-5)` (shape `(..., 1)`); `lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0)`; `lens_curve(weights, cache, targets) -> list`; `direct_attribution(parts, scale, gamma, w_diff) -> array`.

## Proposed course.json change

None.

## Backlog

Two bullets under "Raised later (interp level 1)" in `docs/BACKLOG-INBOX.md`.

## Problem set

Added later (branch `ai-ps-interp`): `problems-1.json`, "Streams, lenses and attributions", 40 minutes, skill `ip-stream`. Hand cases only (no code parts in a set); no model file is read.

| Item | Difficulty | Parts | Lessons drawn on |
|---|---|---|---|
| `p-fx-lens`: a 2-wide FX stream, two heads and an MLP, read by the lens | 3 | 4 numeric | l1, l2, l4 |
| `p-frozen-divisor`: frozen-divisor attribution against zeroing a head and rerunning the norm | 5 | 4 numeric, 1 choice | l1, l3 |
| `p-six-blocks`: lens curve and first-agreeing counts of a six-block model | 4 | 4 numeric, 1 choice | l2, l4 |

12 of 14 parts are typed. Checks: validator 0 errors and no warning on the file; voice scan 0 over 35 words and 0 explanations over three sentences in this file (the course folder's 3 sentences over 35 words are in `homework-4.json` and `l14`, unchanged here); `fresh-check --file` 0 hits; `same-course-reuse --all` no interp error; `grade-all --strict-feedback` 0 failures (14 widgets); playthrough with and without `--mobile` green, shots read at 440 px. Numbers: `interp-L1-numbers.py` gained a problems section (route A NumPy, route B fractions and plain loops; `shown_route` on the three keys worked from 0.8165 and 1.6330; `slip` on the frozen-divisor part); strict, 0 uncovered.
