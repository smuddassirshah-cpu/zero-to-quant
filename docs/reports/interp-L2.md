# interp level 2: Induction heads (report)

Author: content agent, wave 8, branch `ai-w8-interp`. Brief: `docs/briefs/interp.md` Level 2, with "The induction model" section and `docs/briefs/ai-strand-interfaces.md`. Skill `ip-circuits` throughout. Ids, names and objectives come from `course.json`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l5-reading-attention-patterns.json` | 10 | 3 | `rule_scores` (3) |
| `l6-previous-token-heads.json` | 10 | 3 | `positional_qk` (3), `ov_matrix` (3) |
| `l7-induction-heads.json` | 10 | 3 | `position_losses` (3), `induction_score` (3) |
| `l8-how-heads-compose.json` | 10 | 3 | `composition_score` (3), `k_composition_table` (3) |
| `review-2.json` | 8 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least once |
| `homework-2.json` | 6 items | | `h-prev-head` performance task (4 mutants), `in_context_score` (2), order with a distractor, numeric (BOS sink), choice, longform (10-point rubric) |
| `app/content/data/ai/interp-induction-2l.json` | the two-layer model, 129,843 bytes, 11,900 numbers at 6 significant figures | | |
| `app/content/data/ai/interp_ops_l2.py` | module v1.0 | | |

Canvases: `matrix` with heat (17 by 17 patterns with frames, QK and OV circuits, composition tables), `bars` (grouped head scores, OV against the unembedding), `series` (loss by position), `table`. Performance report: `docs/reports/interp-2-perf.md`. There is no problem set: the brief asks for none.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. No `[source-ban]` or `[ai-mutants]` warning on these files.
2. Voice: `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only interp-L2`: passed, ALL AGREE. The script rebuilds the model and compares the file byte for byte. Strict coverage leaves 0 uncovered numbers; 18 literals carry reasons. The 9 code widgets and their 27 mutants are run in CPython.
4. Playthrough, `--local-cdn`, `--why --mobile` (desktop and 440 px): all six files passed. The lessons ran 13 checks each, the review recorded 8 of 8, and the homework marked 6 of 6, with the performance starter failing and the longform marked.

Also:
- `grade-all.mjs --code --strict-feedback` on the five files with code: 0 failures (9 widgets).
- `same-course-reuse.mjs --all`: nothing for the course.
- `fresh-check --file`: 0 hits on all six files. One review item repeated l7's quiz wording; it was reworded.
- The number script caught two wrong hand sums in l5 (a cell misread as 0.3 and 0.4). Both were fixed before commit.

## The model

The model is built after `build(seed=0, noise=0.02)` in `docs/briefs/ai-36-scripts/induction.py`, ported into the number script, which writes the file with `--write`. Every figure below is recomputed from the rounded file. Route A is `interp_ops_l2.run_model`; route B is a per-position loop forward. They agree to $10^{-9}$ on all 200 sequences. The composition scores are checked against `einsum`, and against a triple loop for L0H0 into L1H0.

The figures match the brief. Losses are 2.4448 and 0.0104. Head scores: L0H0 previous-token 0.9968; L1H0 induction 0.8605; decoys 0.1525, 0.0640, 0.0563, 0.0371, 0.0763, 0.0003. K-composition is 0.2678, 0.0200, 0.1246 and 0.2788; Q-composition L0H1 into L1H0 is 0.2836. The baseline $1/\sqrt{50}$ is 0.1414, and 200 random pairs give 0.1414.

New figures, all from the script:
- The in-context learning score is -2.434 nats, late minus early as in Olsson et al. (2022), so a model that learns in context scores below zero (-2.4343 exact; the brief's 2.4344 is the difference of the rounded halves, with the opposite sign). The fix pass of `docs/reviews/review-interp-23.md` changed l7, review and `homework-2` to this sign.
- The loss at position 8 is 2.4155.
- Seed 5 gives halves of 2.4523 and 0.0104.
- The positional QK band has mean 7.93, with entries from 7.64 to 8.25. The token QK stays under 0.0436.
- L0H0's OV on the previous-token slot has diagonal mean 1.0020.
- L1H0 at row 12 puts 0.944 on position 5.
- The L0H0 patterns of two sequences differ by at most 0.0035.
- L1H1's OV against the unembedding is 0.1329, and L1H0's is 0.3134.

## What a hand-built model shows and cannot

l8's generalise screen and the l5 trap say plainly that the weights were built to the circuit Olsson et al. (2022) found in trained models. A trained model shows the circuit less cleanly and spreads it over more heads; ARENA is named as the place to train one. The phase change and the in-context learning bump are named as reading only. Composition scores are taught as a screen ("could talk"), and level 4's interventions decide.

## Brief deviations

- `k_composition_table`: the brief's test "argmax is (0, 0)" is false for this model. The largest entry is the decoy pair L0H1 into L1H1 (0.2788 > 0.2678). The tests check the four values instead, and that L0H0 into L1H0 is above 0.25 while L0H0 into L1H1 is under 0.05. The l8 trap and table screen use the decoy's lead to teach "could, not does".
- `rule_scores(pattern, half)`: `same_token` looks at $i - \text{half}$, `induction` at $i - \text{half} + 1$, both over rows half + 1 to n − 1; previous and BOS are scored over rows 1 to n − 1.
- `ov_matrix(W_E, W_V, W_O, slot)` takes `slot` as a (start, stop) pair.
- `build_previous_token_head`: "position 0 still attends to itself" is forced by the mask, so it is not a test. The tests use beta 0 (uniform) and a smaller beta instead.
- The l5 hook uses a frames control over the four disguised patterns, with one question, rather than a `place`.

## interp_ops_l2.py as shipped (for interp L4, ai-safety L3, ai-papers)

v1.0, NumPy only. Frozen once merged.

- `BOS = 10`, `HALF = 8`, `T = 17`.
- `load_induction(path="interp-induction-2l.json")` returns a dict: `config`, `W_E` (11, 50), `W_pos` (17, 50), `W_U` (50, 10), and `layers[l][h]` = {`W_Q`, `W_K`, `W_V`, `W_O`}. Heads may have different widths, so ai-safety's width-1 trigger head loads too.
- `induction_seqs(seed, m, avoid=None)` draws from `default_rng(seed).choice` exactly as `induction.py` `seqs` does, including `avoid`.
- `run_model(model, seq, hook=None) -> (logits (n, 10), cache)`.
  - `cache["resid"]` holds 3 arrays, `cache["pattern"][(l, h)]` holds (n, n) and `cache["out"][(l, h)]` holds (n, 50).
  - `hook(l, h, out)` may return a replacement output, broadcast to (n, 50): zeros for zero ablation, a (50,) mean for mean ablation, a clean run's output for patching.
  - The causal mask adds −inf above the diagonal; no row is ever fully masked.
- `token_losses(logits, seq)` returns 16 losses.
- `half_losses(model, seqs, hook=None) -> (first, second)`.
- `qk_circuit(head)` and `ov_circuit(head)`.
- `composition_score(A, B)`.

## Proposed course.json change

None.

## Backlog

Two bullets under "Raised later (interp level 2)" in `docs/BACKLOG-INBOX.md`.

## Note for later users of `interp_ops_l2.py`

A replacement stored by `run_model` through `np.broadcast_to` leaves `cache["out"][(l, h)]` of a hooked head a read-only view: writing to it raises `ValueError`, while unhooked heads give writeable arrays. Reading it, and patching from it, are unaffected. A widget in `interp` L4 or `ai-safety` L3 that edits a cached output in place must copy it first (`.copy()`). The module is frozen and unchanged.

## Problem set

Added later (branch `ai-ps-interp`): `problems-2.json`, "Patterns, copies and compositions", 40 minutes, skill `ip-circuits`. Hand cases only; no model file is read.

| Item | Difficulty | Parts | Lessons drawn on |
|---|---|---|---|
| `p-one-back`: a previous-token head with one-back score 2, its pattern, its score with and without row 0, and the $c^2$ for a 0.95 weight | 4 | 4 numeric | l5, l6 |
| `p-repeat-five`: BOS, 5 tokens and the repeat over a vocabulary of 20; induction column, late loss, in-context learning score (late minus early) | 5 | 4 numeric | l5, l7 |
| `p-rank-one`: a rank-one OV circuit, its Frobenius norm and two K-composition scores, then "could, not does" | 4 | 4 numeric, 1 choice | l6, l8 |

12 of 13 parts are typed. Checks: validator 0 errors and no warning on the file; voice scan adds nothing over 35 words and no explanation over three sentences; `fresh-check --file` 0 hits; `same-course-reuse --all` no interp error; `grade-all --strict-feedback` 0 failures; playthrough with and without `--mobile` green, shots read at 440 px. Numbers: `interp-L2-numbers.py` gained a problems section (route A a masked softmax and NumPy matrices, route B closed forms and loops over entries; `shown_route` on the keys carried from 0.6960, 4.7362, 0.1063 and 2.9957; `check_slips` on the set); strict, 0 uncovered.
