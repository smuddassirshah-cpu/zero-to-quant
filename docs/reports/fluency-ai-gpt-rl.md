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
billions to 1 decimal place. `rule-billions` takes `"scale": 1e9`, so the full count typed out is accepted too (session AP).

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

## Set 2: `gpt/fluency-l14-counting-compute`

Conventions kept from l14: a forward pass costs $2N$ FLOPs per token (a multiply and an add per weight), the backward
pass $4N$, training $C \approx 6ND$ with $N$ counting every parameter; $C$ in units of a power of ten to 2 decimal
places (the lesson's $3.15 \times 10^{23}$ style); days are $C$ over the achieved rate (GPUs times peak times
utilisation) over 86,400; the attention term $2LTd$ per token forward with $T$ once. Memory comes from l6: float32 is
4 bytes a number (the slip is float64, as l6 names it); the prompt states that a megabyte is $10^6$ bytes, the GB
convention of l19 scaled down. Nothing from l17 to l19 (bf16, optimiser state) is used.

| Family | Weight | Distinct prompts in 200 | Slips |
|---|---|---|---|
| pass-flops | 1 | 200 | one-op (forward draws), forward-only (backward and training draws), backward-only (training draws), training (forward and backward draws) |
| train-compute | 2 | 74 | forward-only, power-of-ten (when the mantissas' product reaches 10) |
| days-to-train | 1 | 118 | peak (100% utilisation), hours |
| attention-term | 1 | 119 | t-squared, no-two, one-block |
| weight-memory | 1 | 198 | float64, count, bits |

Checks: validator 0 errors, no warning on the file; voice scan (gpt, 35) 0 and 0; `test-fluency.mjs` 312/312;
`grade-all.mjs --fluency-seeds 60` 0 failures; number script through the runner passes (3,384 checks plus the
exhaustive pass); `same-course-reuse.mjs --all` 0 errors; playthrough `--fluency` green with and without `--mobile`;
screenshots at 440 px read, no layout fault.

`train-compute` asks for the mantissa in a stated unit of $10^k$ FLOPs with $k$ drawn. A fixed `scale` cannot follow
$k$ and a template `scale` (`"1e{ce}"`) makes the family undrawable, so a learner who types the full value, such as
`3.15e23`, is marked wrong; the placeholder says "a number such as 3.15". Raised in the inbox. Resolved in session AO:
engine 1405 allows a template `scale` on a Fluency numeric widget, the family now takes `"scale": "{10^ce}"` and the full
value is accepted (see the AO status line in `docs/reviews/review-fluency-ai-b.md`, Fix pass).

## Set 3: `rl/fluency-l7-value-iteration`

Conventions kept from l5 to l7: every move on the grid pays the step cost $-0.04$, a bump into a wall or edge included,
and the reward is paid now while only the landing value carries $\gamma$; the slippery grid goes ahead with 0.8 and
slips to each side with 0.1; a fixed policy's backup is $r + \gamma \sum p\,v$ (l6); the dice game's sweep is
$V \leftarrow E[\max(X, \gamma V)]$; an American put's node is $\max(\text{exercise}, \text{df} \times \text{average})$
with risk-neutral chance 0.5; the contraction bound counts the smallest $k$ with $c\gamma^k$ below the tolerance.
Values on the grid have 2 decimals so each key is exact to 4 places.

| Family | Weight | Distinct prompts in 200 | Slips |
|---|---|---|---|
| deterministic-backup | 1 | 200 | no-step, no-disc (when not equal to no-step), disc-step (when not equal to no-disc) |
| slippery-backup | 2 | 200 | no-slip, no-slip-cost, no-disc (draws where two would meet are rejected) |
| policy-backup | 1 | 200 | no-disc, no-reward, gamma-reward |
| dice-sweep | 1 | 74 | undiscounted (when a roll lies between $\gamma V$ and $V$), seven-numbers |
| american-put | 1 | 200 | hold (exercise wins), exercise (holding wins), undiscounted (when the average beats exercise), down |
| sweeps-bound | 1 | 92 | rounded-down, decimal-places (when it is neither the key nor one less) |

The American put draws keep the value after a fall above the exercise value now, as a real tree does; holding wins on
about two draws in three. Checks: validator 0 errors, no warning on the file; voice scan (`VOICE_BASE` rl, 35) 0
sentences over 35 words and nothing on the new file (it lists 14 doubled words, all inside the Python `mutants`
sources of l9, l10, l19 and homework-3, which this set does not touch); `test-fluency.mjs` 316/316; `grade-all.mjs
--fluency-seeds 60` 0 failures; number script through the runner passes in about 40 s (4,329 checks plus an exhaustive
band check over every finite or reducible var space); `same-course-reuse.mjs --all` 0 errors; playthrough `--fluency`
green with and without `--mobile`; screenshots at 440 px read, no layout fault.

## Engine limits

Three bullets in `docs/BACKLOG-INBOX.md` under "Raised later (fluency gpt and rl, wave AO agent B)": the
thousands-separator format (941 again), a per-draw `scale` on a Fluency numeric widget, and a bracketed decimal format.
No `course.json` proposal.
