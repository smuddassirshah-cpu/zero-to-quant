# Fluency sets, AI wave AO, agent B: `gpt` l13, `gpt` l14, `rl` l7

Brief: `docs/briefs/ai-wave-ao.md` ("Fluency families"), AUTHORING section 16. Each set read its host lesson and the
earlier lessons of its course first and keeps their conventions; no new teaching. Number scripts use the shared
`docs/reports/fluency_check.py` checker (pattern `fluency-conditional-numbers.py`) at 200 draws per family, plus an
exhaustive pass over every family whose var space is finite. They hold no `numbers_lib` Level, so `ZQ_NUMBERS_STRICT`
has nothing to cover; every key and slip is still recomputed independently of the templates.

Also committed first: `"pattern": "ml-from-scratch"` on the six `drills/mi-*.json` (ENGINE-BACKLOG 1275). Validator 0
errors; `playthrough.mjs --drill mi-row-softmax` green (9 of 9 tests, starter fails).

## Set 1: `gpt/fluency-l13-counting-parameters`

Conventions kept from l5 and l13: a block's weights are `qkv` $d \times 3d$, `proj` $d \times d$, `fc` $d \times m$,
`out` $m \times d$; every linear layer has a bias; two layer norms with gain and bias per block and a final one; a tied
head is `wte` with no bias (GPT-2); an untied head is stated with or without its bias in each prompt; $12Ld^2$ in
billions to 1 decimal place.

| Family | Weight | Distinct prompts in 200 | Slips (each with `when` where it could equal the key or another slip) |
|---|---|---|---|
| block-weights | 1 | 90 | attention-only, mlp-only (r not 2), ratio-four (r not 4) |
| exact-block | 1 | 93 | weights-only, no-norms, no-biases |
| whole-model | 2 | 179 | tied (untied draws), untied (tied draws), one-block (L > 1), pos-vocab (not when untied with T = 2V) |
| rule-billions | 1 | 76 | no-square, no-depth (when its band clears no-square's) |
| untie-head | 1 | 98 | bias (no-bias draws), no-bias (bias draws), two-tables |

Checks: validator 0 errors, no warning on the file; voice scan (`VOICE_BASE` gpt, 35) 0 and 0; `test-fluency.mjs`
312/312; `grade-all.mjs --fluency-seeds 60` 0 failures; number script through the runner passes (3,347 checks plus the
exhaustive pass); `same-course-reuse.mjs --all` 0 errors; playthrough `--fluency` green with and without `--mobile`;
screenshots at 440 px read, no layout fault.

Numbers of five digits or more are written with `{,}` by printing each digit group (no separator format exists,
ENGINE-BACKLOG 941), so each family keeps its keys inside one digit-group range, asserted in the script. Four-digit
widths are written without a separator, as the lesson's hints do.
