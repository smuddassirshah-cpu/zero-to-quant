# interp level 3: Superposition and sparse autoencoders (report)

Author: content agent, wave 8, branch `ai-w8-interp`. Brief: `docs/briefs/interp.md` Level 3 with `docs/briefs/ai-strand-interfaces.md`. Skill `ip-features` throughout. Ids, names and objectives come from `course.json`.

## Files

| File | Screens or items | Quiz | Code widgets (mutants) |
|---|---|---|---|
| `l9-more-features-than-dimensions.json` | 10 | 3 | `interference` (3) |
| `l10-the-toy-model.json` | 11 | 3 | trainer (1,000 live steps, ungraded), `toy_forward` (3), `toy_loss_grad` (3), `train_toy` (3) |
| `l11-the-pentagon.json` | 11 | 3 | `feature_dimensionality` (3), `count_represented` (3) |
| `l12-sparse-autoencoders.json` | 12 | 3 | `sae_encode` + `sae_loss` (4), `mean_max_cosine` (3), `train_sae` (3) |
| `review-3.json` | 8 items, `pass` 0.8 | | difficulty 2 to 4, every lesson at least once |
| `homework-3.json` | 6 items | | `h-sparsity-sweep` performance task (3 mutants), `dead_latents` + `l0_mean` (2), order with a distractor, numeric (do-nothing baseline), choice, longform (10-point rubric) |
| `app/content/data/ai/interp-toy-sparsity.json` | 5 toy models (S = 0, 0.7, 0.9, 0.97, 0.99), 1,135 bytes | | |
| `app/content/data/ai/interp-sae-pentagon.json` | the autoencoder, 468 bytes | | |
| `app/content/data/ai/interp_ops_l3.py` | module v1.0 | | |

Canvases: `vectors` (arrows in the plane, frames over 2, 3 and 5 features; true against learned directions), `bars` (column lengths and dimensionality by sparsity with frames and predict-first, counts), `matrix` with heat (WᵀW by sparsity, the cosine table), `scatter` with groups (the five spokes), `series` (trainer stream, recorded losses), `table`. Performance report: `docs/reports/interp-3-perf.md`. There is no problem set: the brief asks for none.

## Self-check (SESSION PROTOCOL 4)

1. Validator: 0 errors. No `[source-ban]` or `[ai-mutants]` warning on these files.
2. Voice: `VOICE_BASE=app/content/courses/interp/ python3 docs/reviews/voice-scan.py 35`: 0 over 35 words, 0 explanations over three sentences, 0 lesson ids in code spans, 0 doubled words.
3. Numbers: `node tools/run-number-scripts.mjs --python <venv> --only interp-L3`: passed in 24 s, ALL AGREE. Strict coverage leaves 0 uncovered numbers; 26 literals carry reasons. The 11 code widgets and their 33 mutants are run in CPython.
4. Playthrough, `--local-cdn`, `--why --mobile` (desktop and 440 px): all six files passed. The lessons ran 13 to 15 checks, the review recorded 8 of 8, and the homework marked 6 of 6, with the performance starter failing and the longform marked. l12 was replayed after its scatter range changed.

Also: `grade-all.mjs --code --strict-feedback` on the five files with code has 0 failures (11 widgets). `same-course-reuse.mjs --all` reports nothing for the course. `fresh-check --file` reports 0 hits on all six files.

## Training (number script only) and the files

- Toy models. The script trains `interp_ops_l3.train_toy` (the brief's `toy.py` with the same draw order) at 5 sparsities × seeds 0 to 3 × 4,000 steps of 1,024, in about 17 s. It keeps the lowest loss on 200,000 samples from `default_rng(99)`. Kept seeds are 0, 3, 2, 3 and 3, so S = 0.9 keeps seed 2, as the brief says.
- Autoencoder. 5 latents, λ = 0.3, Adam 0.003, batch 1,024, 3,000 steps, seeds 0 to 3, trained on the *rounded* S = 0.9 model from the file. The rule keeps the lowest held-out loss on 50,000 activations from `default_rng(42)`: seed 1, as the brief says.
- `--write` writes both files. A normal run retrains, checks that the kept seeds match and that the weights agree with the committed files to $10^{-4}$, then recomputes every figure from the rounded files. Trained weights are compared to a tolerance rather than byte for byte, since BLAS summation order can move the last digit; the CI environment (one BLAS thread) is the same as this run's.

## Numbers (two ways each, in the script)

Every figure matches the brief.
- Gradient checks: toy 1.2e-10 relative. The one-copy $d\mathbf W$ fails at 0.53 (the l10 trap). Autoencoder 3.5e-10.
- Toy models:
  - counts are 2, 4, 5, 5, 5;
  - S = 0 stores 2 features (dropped biases 0.508, 0.496, 0.493; loss 0.1833 against the closed form $(0.81 + 0.729 + 0.6561)/12 = 0.1829$);
  - S = 0.7 forms two antipodal pairs, with seeds giving 4, 3, 4, 4 features (losses 0.1109, 0.1371, 0.1112, 0.1063);
  - S = 0.9 forms a pentagon: gaps 71.0 to 73.3 degrees, $D_i$ 0.388 to 0.407 (by vector and per-pair loop), loss 0.0214;
  - the zero model at S = 0.9 costs 0.13644 by simulation and 0.13650 in closed form.
- Short graded runs:
  - toy, seed 4, 1,000 × 256: 0.02154 on 20,000 samples with 5 features; seed 5 also passes (second seed);
  - autoencoder, seed 1, 500 × 256 at 0.01: mean maximum cosine 0.9981; seed 2 passes and seed 0 sticks at 0.890;
  - the sweep (homework) gives counts 2, 4, 5 with seeds 0, 0, 0.
- Autoencoder:
  - reconstruction error 0.0179, 0.524 active latents per input (true 0.5), no dead latents, mean maximum cosine 0.9959 (matrix product and per-pair loop);
  - the four full seeds score 0.9056, 0.9959, 0.9949 and 0.9919;
  - at λ = 0.03 the error is 0.0002, the cosines 0.901 and 0.938, and 0.76 and 0.90 latents fire per input.
- Hand cases are checked by closed forms: cos 72° and cos 144° as $(\sqrt5 - 1)/4$ and $-(\sqrt5 + 1)/4$, the regular pentagon's $D = 2/5$, the hand forward pass and the loss 0.6775.

## What the toy shows and cannot

l11 states what matched the paper's figure: the counts, the pairs and the pentagon at n = 5. It also states what was not tried: larger n and other importance curves. l12's generalise screen and the homework longform separate the toy, where planted features let us score recovery, from Towards Monosemanticity and Scaling Monosemanticity, where there is no ground truth (read only). `ai-papers` L2 is named for the phase diagram, and nothing of it is taught here.

## Brief deviations

- `train_toy` returns `(W, b, losses)`, so the learning-loop rule's exact early-loss test is possible; the brief named only the threshold tests.
- `train_sae_short(h_batches_seed, ...)` became `train_sae(W_toy, S, k, lam, steps, batch, lr, seed)`, with the toy batches drawn from the run's own generator, as in `sae.py`.
- `sparsity_sweep` returns one record per sparsity, `{'S', 'seed', 'count', 'loss'}`, so the exact test has a loss to compare.
- In the l12 hook the learner counts spokes (a numeric), not taps on spokes.
- l9's hook asks for the three dot products in a table. The explore's drag was replaced by frames over 2, 3 and 5 arrows.

## interp_ops_l3.py as shipped (ai-papers L2 imports `train_toy`)

v1.0, NumPy only. Frozen once merged.

- `toy_batch(rng, B, n, S)`, `toy_forward(W, b, x)`.
- `toy_loss_grad(W, b, x, importance) -> (loss, dW, db)`.
- `adam_update(p, g, m, v, t, lr, b1=0.9, b2=0.999, eps=1e-8)`, which updates in place.
- `train_toy(n, m, S, importance, steps=4000, batch=1024, lr=0.01, seed=0) -> (W, b, losses)`.
  - Any n and m, and importance as a vector, so the phase diagram's n = 2, m = 1, importance (1, r) works.
  - `default_rng(seed)` draws W from N(0, 2/(n + m)) first, then one `toy_batch` per step.
- `toy_eval_loss(W, b, S, importance, seed=99, B=200000)`.
- `feature_norms(W)`, `feature_dimensionality(W)`, `count_represented(W, threshold=0.5)`.
- `load_toy(path="interp-toy-sparsity.json") -> {S: (W, b)}`.
- `sae_encode(h, W_enc, b_enc, b_dec)`, `sae_decode(f, W_dec, b_dec)`.
- `sae_loss_grad(params, h, lam) -> (loss, [dW_enc, db_enc, dW_dec, db_dec])`.
- `train_sae(W_toy, S, k, lam, steps, batch, lr, seed) -> (params, losses)`.
- `mean_max_cosine(true_dirs, W_dec)`.
- `load_sae(path="interp-sae-pentagon.json") -> [W_enc, b_enc, W_dec, b_dec]`.

## Proposed course.json change

None.

## Backlog

Two bullets under "Raised later (interp level 3)" in `docs/BACKLOG-INBOX.md`.

## Problem set

Added later (branch `ai-ps-interp`): `problems-3.json`, "Features in few dimensions", 40 minutes, skill `ip-features`. Hand cases only; no model file is read and nothing is trained.

| Item | Difficulty | Parts | Lessons drawn on |
|---|---|---|---|
| `p-four-signals`: four signals in two numbers; interference, a leak through the ReLU, the weighted loss, the bias that filters it | 4 | 4 numeric | l9, l10 |
| `p-hexagon`: six features as a hexagon and one dropped; $D_i = 1/3$, the sum 2, the best constant 0.05 and its cost | 4 | 5 numeric | l9, l11 (and l10's weighted loss) |
| `p-sae-three`: a 3-latent autoencoder on a three-feature toy; encode, error, loss, mean maximum cosine, a mis-aimed latent's error | 5 | 5 numeric | l10, l12 |

14 of 14 parts are typed. Checks: validator 0 errors and no warning on the file; voice scan adds nothing over 35 words and no explanation over three sentences; `fresh-check --file` 0 hits and one advisory (the definition of $D_i$ shared with l11, a formula, judged fine); `same-course-reuse --all` no interp error; `grade-all --strict-feedback` 0 failures; playthrough with and without `--mobile` green, shots read at 440 px. Numbers: `interp-L3-numbers.py` gained a problems section (route A `interp_ops_l3`'s `toy_forward`, `feature_dimensionality`, `sae_encode`, `sae_loss_grad` and `mean_max_cosine`; route B exact fractions, loops, a grid search for the best constant and a 2-million-draw simulation of its error; `shown_route` on the key worked from 0.03083; `check_slips` on the set); strict, 0 uncovered.
