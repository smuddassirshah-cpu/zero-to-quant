# interp level 4: Ablation and activation patching (report)

Author: content agent, wave 9, branch `ai-w9-interp` (from `0891fd62`). Brief: `docs/briefs/interp.md` Level 4, with `docs/briefs/ai-wave-rules.md` and `docs/briefs/ai-strand-interfaces.md`. Skill `ip-causal` throughout; ids, names and objectives from `course.json` (level name "Ablation and activation patching", as `course.json` has it).

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l13-knocking-out-a-head.json` | 10 | 4 | `run_with_ablation` (4), `rank_by_protection` (3) |
| `l14-activation-patching.json` | 10 | 3 | `share_recovered` (3), `patch_head` (3) |
| `l15-patching-the-tiny-gpt.json` | 10 | 3 | `residual_patch_grid` (3) |
| `l16-reading-attribution-graphs.json` | 11 | 3 | none (reading only, F15) |
| `review-4.json` | 10 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least twice |
| `homework-4.json` | 6 items | | `h-find-circuit` performance task (4 mutants), `patch_into_clean` (3), order with a distractor, numeric, choice, longform (10-point rubric, two required rows) |
| `app/content/data/ai/interp_ops_l4.py` | module v1.0 | | |
| `docs/reports/interp-L4-numbers.py` | number script | | |
| `docs/reports/interp-4-perf.md` | performance report | | |

Canvases: `bars` (ablation losses with zero and mean frames, protected loss, shares per head with pair frames), `series` (loss by position, full and L0H0 zeroed), `table`, `matrix` (residual patching grid with heat, stages revealed by frames), `graph` (the attribution graph with `edgeWidth`, lanes, a dashed error node, `tap-regions`).

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. No `[source-ban]` or `[ai-mutants]` warning on these files; the remaining warnings on them are canvas-kind changes between ladder screens and some sentences of 20 to 35 words.
2. Voice: `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only interp-L4`: passed in 16 s, ALL AGREE, strict coverage 0 uncovered (literals each carry a reason). It runs 7 code widgets and 23 mutants in CPython.
4. Playthrough with `--local-cdn`, `--mobile --tablet` (desktop, 440, 1032, 1376): all six files passed, each lesson with its quiz full (l13: 14 checks, quiz 4 of 4); review recorded 10 of 10; homework marked 6 of 6, the performance starter fails and the longform is marked. Screens read at 440 px; the l16 graph was re-laid out once (nodes overlapped) and the l15 table header corrected.

Also: `grade-all.mjs --code --strict-feedback` on the six files: 0 failures (59 widgets, 7 Python). `fresh-check --file` on each file: 0 hits. `same-course-reuse.mjs --all`: no interp error. `perf-reports.mjs`: no missing part. Solution case times under the app's runner in node: at most 0.60 s (`find_circuit`, with `budget` 10,000 ms) and 0.58 s (`rank_by_protection`); every other case under 0.2 s, against limits of 35 s or 45 s.

## The patching draw (the L2/L3 review's point)

The pairs are drawn exactly as `docs/briefs/ai-36-scripts/induction.py` does: `default_rng(7)`, `a = rng.choice(10, 8, replace=False)`, then `b = rng.permutation(a)` from the same generator; a draw is skipped when the corrupted context points to the clean answer or when a[6] sits last in b. With that draw the brief's figures reproduce from the rounded file: clean 6.8453, corrupted −7.0393, shares L1H0 1.0000, L0H0 0.5083, L0H1 0.0035, L1H1 0.0000. The reviewer's 0.494 came from another draw order, not another model. `interp_ops_l4.patching_pairs()` ships this draw and the script checks it against its own draw code. 100 pairs take 131 draws (14 same answer, 17 copy last).

## Numbers (each two ways, in the script)

Route A is `interp_ops_l4` on `interp_ops_l2.run_model`; route C is a vectorised forward written in the script; route B is a per-position loop forward (first 20 sequences, first 5 pairs, and every grid cell that can differ from 0).

- Second-half loss 0.0104 (first half 2.4448). Zero ablation: L0H0 2.4034, L0H1 0.0046, L1H0 2.3530, L1H1 0.0101. Mean ablation: 2.3936, 0.0056, 2.3646, 0.0103. Protected loss (zero): 2.3930, 2.3426, −0.0059 (−0.0058 from the printed figures, as the quiz asks), −0.0003. Zero minus mean for L0H0: 0.0098. Loss by position for the full model and with L0H0 zeroed (second half near 2.4; first-half mean 2.4448 against 2.4213).
- Patching over 100 pairs: as above. L0H0's shares: 67 pairs between 0.25 and 0.75 (mean 0.5197; the token at position 8 is neither answer), 16 near 1 (it is the clean answer), 17 near 0 (it is the corrupted answer). Pair A (pair 2): clean 6.2260, corrupted −5.6919, L0H0 patched −0.0974 (share 0.4694, top prediction 9). Pair 3: 7.6059, −6.6478, 1.0884 (0.5428 from the printed figures). First 10 pairs: L1H0 0.9997, L0H0 0.3205. Reverse direction over 100 pairs: L1H0 −7.0397.
- Tiny GPT (`gpt-w2-*`), pair "How now, my lor" against "my for" (held-out, one letter at position 29): 'd' 0.9725 clean, space 0.6918 corrupted; logit difference 9.6188 and −7.0698. Stream patch grid: exactly 1 at (before block 0, 29) and (after block 1, 31), exactly 0 at positions before 29; after block 0: 0.0036, 0.0044, 0.9985 at 29 to 31 (patched difference 9.5939). Block 0 heads alone: 0.0658, 0.7294, 0.0455, 0.0014 (sum 0.8421), all four together 0.9982; L0H1 puts 0.5419 of the last position's attention on 29. Pair "The citizens are" against "gre": heads 0.4428, 0.1642, 0.4466, 0.2154 (sum 1.2691), together 1.0004.
- No induction in the tiny GPT: after "Kate, sweet Kate, my Ka" the chance of 't' is 0.029, and changing the first Kate to Kale leaves 0.028 ('r' is on top in both). So the brief's repeated-name pair would show nothing; l15 says so and uses the one-letter pair.
- l16's graph weights are our own and stated on screen as illustrative; the script recomputes every product and share from the canvas's own edge list (0.3024, 0.072, 0.5217, 0.1304).

## What the papers say and what a tiny model shows

l16 is reading only (F15). It states in outline, with the source named and the place to check: Ameisen et al. (2025) build attribution graphs from a replacement model (transcoders) on one prompt, freezing attention patterns and norm scales so edges are linear direct effects, with error nodes for what the replacement misses; Lindsey et al. (2025) report the "Dallas, Texas, Austin" two-hop path and test it by inhibiting the Texas features and swapping in California features (the model then says Sacramento). The lessons tell the learner to read the multi-step reasoning section on transformer-circuits.pub for the figures; no figure of the paper is quoted. l14's transfer explain names Wang et al. (2022, logit difference on GPT-2 small) and Meng et al. (2022, restoring states into a run with a noised subject), read only. The induction weights were built by hand (l13's generalise screen and the homework model answer say so, and that trained models are messier, with backup heads); the tiny GPT is 32 wide and shows a local behaviour moved by block 0's attention, not a circuit of the kind the papers find. Graphs need transcoders on a large model; ARENA and transformer-circuits.pub are named as the next steps (l16).

## Brief deviations

- H4.1's brief tests ("[(1, 0)] for recovery alone and [(0, 0), (1, 0)] with the ablation rule") cannot both hold with the AND rule and a 0.4 share bar: over 100 pairs L0H0 recovers 0.5083. The tests turn each rule on with its own threshold (0.9 share gives [(1, 0)], a 2.35-nat rise gives [(0, 0)]) and test signed thresholds; the decoys are excluded at the defaults.
- `patch_head`'s brief test "patching every head together reproduces the clean logits to 1e-9" holds from position 9 on (the first-half embeddings differ); the script checks that, and the widget tests self-patching instead.
- l15 uses three stages (before block 0, after each block) and a one-letter pair; the brief's repeated-name pair shows no effect in this model (above).
- H4.2 is `patch_into_clean` (a name not used elsewhere); the module's own `reverse_patch` is not shipped to that item.
- l16 has 11 screens and `minutes` 13.
- l13's transfer screen uses an order-book model, not the brief's homework-1 question (does block 1's MLP "know the answer"?); the experiment question stays with the L1 longform.

## interp_ops_l4.py as shipped

v1.0, imports NumPy and `interp_ops_l2` (ship `interp_ops_l2.py` and `interp-induction-2l.json` with it; the GPT helpers also need `gpt_ops_l2.py`, `interp_ops_l1.py` and `gpt-w2-*.json` to load weights). Frozen once merged. Heads are `(layer, head)`; any head width loads, so the ai-safety backdoor model works.

- `HEADS = ((0, 0), (0, 1), (1, 0), (1, 1))`
- `second_half_loss(model, seqs, hook=None) -> float`: mean loss of the predictions at positions 9 to 15.
- `head_means(model, seqs) -> {(l, h): (50,)}`: each head's mean output over every sequence and position.
- `ablation_hook(layer, head, mode="zero", means=None)`: a `run_model` hook; `mode` "zero" or "mean" (then `means[(l, h)]`); ValueError otherwise; mean mode needs `means` (from `head_means`), and without it fails only when the run reaches the head (TypeError). No resample mode.
- `run_with_ablation(model, seqs, layer, head, mode="zero") -> float`: second-half loss with one head ablated (mean over these seqs).
- `ablation_table(model, seqs, mode="zero") -> {(l, h): float}`: every head in turn.
- `patching_pairs(seed=7, m=100) -> [(clean, corrupt, target, other)]`: the draw above.
- `logit_diff(logits, target, other, pos=15) -> float`.
- `share_recovered(ld_clean, ld_corrupt, ld_patch) -> float`: ValueError when the two differences are equal.
- `patch_heads(model, source, dest, heads) -> logits`: dest run with the listed heads' outputs from the source run.
- `patch_head(model, clean, corrupt, layer, head) -> logits` (clean into corrupted) and `reverse_patch(model, clean, corrupt, layer, head) -> logits` (corrupted into clean).
- `patching_table(model, pairs, pos=15) -> ({(l, h): mean share}, mean clean difference, mean corrupted difference)`. It loops over the fixed `HEADS` (2 by 2, unlike `ablation_table`, which loops over the model's layers) and raises ValueError on a pair whose two differences are equal: skip same-answer pairs first.
- `gpt_stages(weights, ids) -> [stream before block 0, after block 0, after block 1]`, `gpt_finish(weights, x, stage) -> logits`, `gpt_patch_head(weights, clean_ids, corrupt_ids, layer, head) -> logits`.

For ai-safety L3: a trigger scan is `second_half_loss` on planted sequences; `ablation_table(model, seqs)` ranks heads; `patching_table(model, pairs)` takes any (clean, corrupt, target, other) pairs, for example untriggered against triggered. Cached head outputs of a hooked run are read-only views: copy before editing.

## Proposed course.json change

None. (The wave prompt called the level "Circuits and attribution"; `course.json` names it "Ablation and activation patching", which the files and the commit use.)

## Backlog

Two bullets under "Raised later (interp level 4)" in `docs/BACKLOG-INBOX.md`.

## Problem set

Added later (branch `ai-ps-interp`): `problems-4.json`, "Testing what a part does", 40 minutes, skill `ip-causal`. Hand cases only; no model file is read.

| Item | Difficulty | Parts | Lessons drawn on |
|---|---|---|---|
| `p-card-heads`: three heads under zero and mean ablation (protected loss, the share due to the average write, H1's share of the summed protected loss with H2's negative one inside it), then the patch share set against that ablation share (a chain after the fix pass) | 4 | 5 numeric | l13, l14 |
| `p-trade-sweep`: a residual sweep on 24-character messages; runs needed, a share, heads that overlap, a patched difference from its share | 5 | 4 numeric | l14, l15 |
| `p-yen-graph`: an illustrative graph (error share, edge share, path product), then the suppression measured against two baselines (0.45 against 0, 0.32 against a corrupted prompt) | 4 | 5 numeric | l16, l13, l14 |

14 of 14 parts are typed. The review's points are built in: protected loss and shares are signed, and the last part shows that a share depends on its baseline. Checks: validator 0 errors and no warning on the file; voice scan adds nothing over 35 words and no explanation over three sentences; `fresh-check --file` 0 hits; `same-course-reuse --all` no interp error (one part was reworded after it matched a review-4 sentence); `grade-all --strict-feedback` 0 failures; playthrough with and without `--mobile` green, shots read at 440 px. Numbers: `interp-L4-numbers.py` gained a problems section (route A `interp_ops_l4.share_recovered` and floats, route B exact fractions; `shown_route` on the path product worked from 0.4444; `check_slips` on the set; the stem's givens are literals with a reason); strict, 0 uncovered.
