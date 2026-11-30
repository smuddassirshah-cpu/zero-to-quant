# interp levels 2 (Induction heads) and 3 (Superposition and sparse autoencoders): second-reader findings

Scope: `app/content/courses/interp/` l5 to l12, `review-2.json`, `review-3.json`, `homework-2.json`, `homework-3.json`; `app/content/data/ai/interp_ops_l2.py` (SHA-256 `28192d62d2fe`), `interp_ops_l3.py` (`46714ccddcf1`), `interp-induction-2l.json`, `interp-toy-sparsity.json`, `interp-sae-pentagon.json`; `docs/reports/interp-L2-numbers.py` and `interp-L3-numbers.py`; at `6b8e1f5e`. Level 1 is out of scope (a fix pass is editing it). Context read: `docs/briefs/interp.md` (shared facts, the induction model, Levels 2 and 3), `docs/reports/interp-L2.md` and `-L3.md`, `docs/reviews/review-interp-1.md`, `docs/briefs/ai-strand-interfaces.md`, `docs/briefs/ai-wave-rules.md`, `docs/AUTHORING.md` section 9.
Method, no browser: (1) modules: my own forward pass of the induction model straight from the JSON (einsum scores, explicit mask, no `interp_ops_l2`), against `run_model` with no hook, a do-nothing hook and a hook returning `None`; zero, mean and clean-output patch hooks on each of the four heads against the same edits made in my forward; K-, Q- and V-composition rebuilt in Elhage et al.'s (2021) column convention and compared; a rank-11 random baseline. For level 3: the toy loss written per sample from Elhage et al. (2022), $\sum_i I_i (x_i - \text{ReLU}(W^\top W x + b)_i)^2$, and the sparse autoencoder loss from Bricken et al. (2023), each against the module's loss and gradients by central differences; `train_toy` against my own loop written from the brief's text; `train_sae` with and without the decoder renormalisation; `train_toy` at $n = 2$, $m = 1$, importance $(1, 0.5)$ as `ai-papers` L2 will call it. (2) Paper claims checked from memory: transformer-circuits.pub is not reachable from this session (DNS refused), so two points below are marked for a check against the paper. (3) Both number scripts through `run-number-scripts.mjs --only interp-L` (3 of 3 passed, 26 s, with L1) and directly with CI's thread settings and `ZQ_NUMBERS_STRICT=1` (L2: 200 of 200, 0 uncovered, 18 literals; L3: 184 of 184, 0 uncovered, 26 literals; both exit 0; data files unchanged by the runs), then read line by line, every `covers=` list against the screen. (4) `grade-all.mjs --file <f> --code --strict-feedback --local-cdn <pkgs>` on each of the 12 files alone: 0 failures each (20 Python widgets). 69 wrong solutions of my own graded through `tools/code-runner.mjs` (the page's harness and limits, local Pyodide 0.27.7), with the solution's case times. `same-course-reuse.mjs --all`: no interp error line. Validator: 0 errors. Voice scan on the course folder: 0 over 35 words, 0 explanations over three sentences. (5) Every on-screen figure of the two levels recomputed by my own scripts (head scores per sequence and over 200, losses by position, positional and token QK, the OV slot, all twelve composition scores, unembedding scores; norms, dimensionalities, angles, biases, losses of the five toy models; the autoencoder's cosine table, reconstruction, L0 and the hand encoding; the four full and four short autoencoder seeds and both $\lambda = 0.03$ runs); every distractor against its `why`; American spellings, em-dashes and exclamation marks searched.
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak explanation, teaching issue, or a test gap that lets a taught bug pass; note = style, script or minor wording.

Counts: 4 errors, 15 warnings, 11 notes. No module error. Reviewer wrong solutions: 11 of 69 survive (7 real bugs in 5 test gaps, 4 harmless correct alternatives).

## Modules

### `interp_ops_l2.py` v1.0

Verdict: correct; nothing to change in the file. Safe for `interp` L4 and `ai-safety` L3.

- Forward: `run_model` against my forward from the raw JSON, 200 sequences of `induction_seqs(1, 200)`: largest logit difference $1.8 \times 10^{-13}$. A hook returning its input, and a hook returning `None`, reproduce the logits exactly (difference 0, inside the $10^{-12}$ asked).
- Ablation through `hook`, second-half loss over the 200 sequences, against the same edit in my forward (agreement to $4 \times 10^{-16}$): zero ablation L0H0 2.4034, L0H1 0.0046, L1H0 2.3530, L1H1 0.0101; mean ablation (the head's mean output over sequences and positions, a (50,) vector broadcast) L0H0 2.3936, L0H1 0.0056, L1H0 2.3646, L1H1 0.0103. These are the brief's figures; zero and mean differ for each head, so L4 can grade the one it teaches.
- Patching: 100 pairs from `default_rng(7)` (clean BOS a a, corrupted BOS b a, $b$ a permutation of $a$), the clean run's cached head output returned by the hook in the corrupted run, against my forward with the same replacement: hook and my forward agree to $2.1 \times 10^{-13}$ on every patched run. Shares recovered (my own pair draw: `choice` for $a$, then `permutation`): L1H0 1.000, L0H0 0.494, L0H1 0.004, L1H1 0.000; mean logit difference clean 6.13, corrupted −6.30. The brief's 6.8453, −7.0393 and 0.5083 come from a draw order I did not reproduce, so the mechanism is confirmed and the qualitative result (about half for L0H0) holds, but level 4's script must fix the pair draw and recompute those figures itself. A shorter sequence (length 10) runs; the mask never leaves a row empty.
- Composition: in Elhage et al.'s column convention ($W_{OV} = W_O W_V$, $W_{QK} = W_Q^\top W_K$), K-composition is $\|W_{QK}^{h_2\top} W_{OV}^{h_1}\|_F / (\ldots)$ and Q-composition $\|W_{QK}^{h_2} W_{OV}^{h_1}\|_F / (\ldots)$. Rebuilt that way they equal the module's `composition_score(ov_circuit(a), qk_circuit(b).T)` (K) and `composition_score(ov_circuit(a), qk_circuit(b))` (Q) to every printed digit. All twelve: K 0.2678, 0.0200, 0.1246, 0.2788; Q 0.0177, 0.0194, 0.2836, 0.2788; V 0.0291, 0.0267, 0.2794, 0.2791 (rows L0H0, L0H0, L0H1, L0H1; columns L1H0, L1H1). The brief's argmax test for `k_composition_table` is indeed false (0.2788 > 0.2678); the author's replacement tests are sound. A random baseline of rank-11 matrices (the heads' real rank) gives 0.1413, so $1/\sqrt{50}$ is the right baseline for these shapes too.
- No backward pass, so no gradient check. Byte identity of every shipped copy is asserted by the number script.

- app/content/data/ai/interp_ops_l2.py | `run_model`, hooked heads | note | A replacement is stored through `np.broadcast_to`, so `cache["out"][(l, h)]` of a hooked head is a read-only view (writing to it raises `ValueError`); unhooked heads give writeable arrays. Harmless for reading and for patching from it, but an L4 or `ai-safety` widget that edits a cached output in place will fail only on hooked heads. | No change to the frozen file. One line in the L4 and `ai-safety` L3 briefs: "copy a cached output (`.copy()`) before editing it."

### `interp_ops_l3.py` v1.0

Verdict: correct; nothing to change in the file. Safe for `ai-papers` L2.

- Toy model: `toy_forward` equals the paper's $\text{ReLU}(W^\top W x + b)$ per sample to $4 \times 10^{-16}$; `toy_loss_grad` loss equals the per-sample importance-weighted sum, averaged, to $10^{-16}$. Gradients by central differences ($h = 10^{-6}$) on a fresh batch of 50: $dW$ $2.2 \times 10^{-10}$, $db$ $1.7 \times 10^{-10}$ relative. Importance weights $0.9^i$ enter both loss and gradient. `train_toy` equals my loop from the brief's text (same draw order: $W$, then per step values then mask) to $7 \times 10^{-16}$ after 1,000 steps. At $n = 2$, $m = 1$, importance $(1, 0.5)$ it runs and gives dimensionalities 0.51 and 0.49 at $S = 0.9$.
- Sparse autoencoder: $f = \text{ReLU}((h - b_{dec}) W_{enc}^\top + b_{enc})$, $\hat h = f W_{dec}^\top + b_{dec}$, loss $= $ mean $\|h - \hat h\|^2 + \lambda$ mean $\sum f$: the L1 is on the latents (the right layer), matching Bricken et al. Loss equals my per-sample version exactly; the four gradients agree with central differences to $1.3$ to $2.9 \times 10^{-10}$. `train_sae` renormalises decoder columns to unit length after every Adam step (supplied decoder: column lengths $1 \pm 4 \times 10^{-7}$). It does not project out the gradient component parallel to each column, as Bricken et al. do; with renormalisation every step the effect is small, and the brief asks for this form.
- What the constraint buys, on the short run (500 steps of 256, $\lambda = 0.3$): mean maximum cosine with renormalisation 0.890, 0.998, 0.998, 0.995 (seeds 0 to 3); without it 0.906, 0.945, 0.973, 0.966, with decoder columns grown to lengths 0.8 to 4.0. So the lesson's claim that the constraint stops the penalty being dodged is borne out by the module.

## Number scripts

Both recompute from the rounded files, with no dead branches: L2 rebuilds the model and compares the file byte for byte; L3 retrains, checks the kept seeds exactly and the weights to $10^{-4}$, then works from the files. No claim is `claim(True, ...)`. The run lists no typed-operand claims, but that is a detector gap, below.

- docs/reports/interp-L2-numbers.py, interp-L3-numbers.py | several `claim(..., covers=...)` | warning | Coverage wider than the comparison. L2: "widths 11, 17, 50" checks two shapes and covers 25, 28, 38, 16, 30, 19.5, 13 (19.5 appears on no L2 screen); "pairs of 40 heads" covers 15, 1000, 40, 39; "hand composition scores" covers 5, 0.5, 1.0, 0.04, 1/9; "quiz and review arithmetic" covers 0.88, 2.72 and 2.51 without computing them. L3: "lambda 0.03 seed" covers 0.90, 0.94, 0.92, 0.996, 0.0001 inside a range test; "short runs" covers 0.89 with a test of $< 0.95$; "S = 0.7 seeds" covers 3.75; "autoencoder seed n held-out loss: two routes agree" calls the same function twice. `numbers_lib`'s typed-operand detector matches only `claim(<digits> == <digits>, ...)`, so the many `claim(close(3.4 / 4, 0.85) and ..., covers=[...])` claims escape it. I checked every such operand against the screen by hand: all agree (0.88 = 4.4/5, 2.72 = 2.31 + 0.41, 2.51 = 2.38/0.95, 0.89 is seed 0's 0.8901, 0.901 and 0.938 are 0.9008 and 0.9381). | Compute each covered number (`E(...)` against the computed value) or mark it `literal(..., why=...)`; for the seed losses use `sae_held` and a per-row loop. Engine item: widen the detector to `close(<number expr>, <number>)` operands (third review to hit typed operands, PROTOCOL 6).

## Level 2 lessons

- app/content/courses/interp/l7-induction-heads.json | screens[2] prose and widget (wrong `sign` -2.434, byKey.sign); screens[8] prose; summary.formula.note | error | The in-context learning score is attributed to Olsson et al. (2022) with the opposite sign. The paper defines it as the loss of the 500th token minus the average loss of the 50th (late minus early, so in-context learning makes it negative); the lesson defines early minus late, attributes that to the paper, and marks the paper's own sign, -2.434, as "subtracted the wrong way round". It also compares half means rather than two token positions. (From memory; the site is blocked here, so confirm the wording.) | screens[2] prose: "...the **in-context learning score**. Olsson et al. take the loss late in a context minus the loss early, so their scores are negative; we flip the sign so a gain reads positive: first-half loss minus second-half loss." byKey.sign: "That is late minus early, Olsson's sign. This lesson takes early minus late, so the gain is positive." summary.formula.note: "Olsson et al. use late minus early (the 500th token against the 50th); we flip the sign."
- app/content/courses/interp/l7-induction-heads.json | screens[8] prose | warning | "at the same time as a bump in the in-context learning score": the bump Olsson et al. describe is in the training loss curve; the in-context learning score changes sharply at the same point. | "They form in a sudden phase change early in training, seen as a bump in the training loss, at the same point as a sharp rise in in-context learning."
- app/content/courses/interp/l7-induction-heads.json | quiz[0] feedback.byKey.prev | warning | Sequence BOS 8 3 5 1 8 3: the wrong answer 8 is the token one back (the previous token), but the line says "That is two back". | "8 is the previous token. Induction copies the token after the earlier 3."
- app/content/courses/interp/l6-previous-token-heads.json | screens[1] options[1].why, hints[2], explain | error | "The token scores stay under 0.04 in size", "Tokens: under 0.04", "never exceeds 0.04": the largest token score is 0.0436 (script and my own computation; the author's report says 0.0436). | "under 0.05" in all three places.
- app/content/courses/interp/l6-previous-token-heads.json | screens[4] options[2].why | error | "Off the diagonal every entry is under 0.07 in size": the largest off-diagonal entry of L0H0's OV slot is 0.0732. | "Off the diagonal every entry is under 0.08 in size."
- app/content/courses/interp/l6-previous-token-heads.json | screens[2] wrong `root` 5.74, byKey.root | warning | "You used $c$, not $c^2$": applied once to $c^2/\sqrt{17}$ that slip gives $c/\sqrt{17} = 1.39$; 5.74 is $c$ itself, with the division also dropped (two slips). | Value 1.39 with the same line, or keep 5.74 with "That is $c$ alone: square it and divide by $\sqrt{17}$."
- app/content/courses/interp/l6-previous-token-heads.json | screens[5] widget (`ov_matrix`) tests | note | A solution that skips $\mathbf W_E$ and slices residual rows 0 to 10 of $\mathbf W_V \mathbf W_O$ passes all four tests (W11), because $\mathbf W_E$ is the identity plus noise in this model. The lesson says to start from $\mathbf W_E$. | Make test 4 compare every entry with the reference `(MODEL['W_E'] @ L0H0['W_V'] @ L0H0['W_O'])[:, 28:39]` to $10^{-9}$, as `positional_qk`'s test 4 does.
- app/content/courses/interp/l8-how-heads-compose.json | screens[9] prose, canvas row 0, options[2].why, options[3].why, explain | warning | "composition scores for all 780 pairs", "$40 \times 39 / 2 = 780$": composition runs only from an earlier layer to a later one, so same-layer pairs cannot compose. With 40 heads in 4 layers of 10 there are $\binom{4}{2} \times 100 = 600$ ordered earlier-to-later pairs (each with three scores). | Prose: "40 heads in 4 layers of 10"; replace 780 by 600 and the explain by "$6 \times 10 \times 10 = 600$ earlier-to-later pairs: scores rank them in seconds...". Update the script's claim.
- app/content/courses/interp/l8-how-heads-compose.json | screens[3] wrong `fifty` 0.02 | note | The slip value $1/50 = 0.02$ is also the L0H0 to L1H1 bar (0.0200) on the same chart, so a learner who reads the wrong bar is told "That is $1/50$". | Accept as is, or add to byKey.fifty: "(0.02 is also the L0H0 to L1H1 bar.)"
- app/content/courses/interp/l8-how-heads-compose.json | screens[3] explain or screens[5] explain | note | Scores of 0.27 and 0.28 are close to the ceiling this slot structure allows: a clean identity map within one 11-wide slot read by an 11-wide slot scores $1/\sqrt{11} = 0.302$. That is why the decoy and the real link look alike; one sentence would sharpen the trap. | screens[5] explain, add: "Any head that maps one 11-wide slot cleanly into another scores near $1/\sqrt{11} = 0.30$, whatever the map is for."

## Level 2 review and homework

- app/content/courses/interp/homework-2.json | items[0] (`build_previous_token_head`) tests | warning | The prose asks for weights that score the key at $i - 1$ "at `beta`", but the tests only check a score of at least 0.95, monotonicity in beta and uniformity at 0. Two wrong scales survive: $c^2 = \beta T$ (one-back score $\beta\sqrt T$, W25) and $c = \beta$ (score $\beta^2/\sqrt T$, W26). The performance task's central point, compensating for $\sqrt d$, is untested. | Add test 6: `float(((np.eye(17) @ build_previous_token_head(17, 2)[0]) @ (np.eye(17) @ build_previous_token_head(17, 2)[1]).T / np.sqrt(build_previous_token_head(17, 2)[0].shape[1]))[5, 4])` expect `2.0` (rel $10^{-9}$), with byKey "Test 6 wants the score one back to equal beta: choose $c$ so that $c^2/\sqrt d = \beta$." Add a mutant with $c^2 = \beta T$.
- app/content/courses/interp/homework-2.json | items[5].widget.model, first paragraph | note | "L0H1 writes into the token slot, which every layer-1 query and key reads": L1H0's key reads the previous-token slot (and only BOS's entry of the token slot). | "...which every layer-1 query reads (and L1H1's key)".

## Level 3 lessons

- app/content/courses/interp/l9-more-features-than-dimensions.json | screens[9] (transfer) | warning | The superposition reading is applied to a factor in a linear factor model. Elhage et al. show that without a nonlinearity a model does not use superposition: it keeps the top $m$ directions (l10's screen 9 says the same). A PCA-style factor loading on three groups is ordinary mixing, not superposition. | Make the model nonlinear: "A small neural network forecasting 500 stocks has 20 hidden units. One unit fires strongly for airlines, gold miners and bond proxies..." and keep the options.
- app/content/courses/interp/l9-more-features-than-dimensions.json | screens[2] explain, screens[6] explain, summary.ideas[0] | note | Minus signs mix "−0.809" (U+2212) and "-0.809" (hyphen) in one lesson. | One style, −.
- app/content/courses/interp/l9-more-features-than-dimensions.json | screens[6] | note | The illustrative bias $-0.35$ filters the neighbour leak 0.309 completely; the trained pentagon's biases are $-0.20$ to $-0.22$, and feature 1 at value 1 still leaks 0.14 and 0.18 into its neighbours. The screen is fine as an illustration but implies full filtering. | Add to explain: "The trained pentagon (l11) uses biases near −0.21: it filters most of the leak, not all."
- app/content/courses/interp/l10-the-toy-model.json | screens[8] title and explain | warning | "A bias that never moves": with Adam the bias still moves at a step with zero gradient, by its running mean $\hat m / (\sqrt{\hat v} + \epsilon)$; the explain's "Adam then has no gradient for its bias at that step" is right but the title says otherwise. | Title "A bias with no gradient"; explain: "...at that step; Adam's running mean still moves it a little, and the move decays."
- app/content/courses/interp/l10-the-toy-model.json | screens[9] options[0], hints[2] | warning | "It removes small negative leaks": the ReLU removes negative leaks of any size; small positive leaks need the negative bias as well (l9 screen 6). | options[0] "With a negative bias it zeroes small positive leaks and all negative ones, so more than $m$ sparse features can be stored"; hints[2] "The ReLU zeroes negatives; a negative bias pushes small positive leaks below zero."
- app/content/courses/interp/l10-the-toy-model.json | screens[4] widget (`toy_forward`) tests | warning | An extra ReLU on the hidden layer, `np.maximum(np.maximum(x @ W.T, 0) @ W + b, 0)`, passes all three tests (W35): no test input makes $\mathbf h$ negative. The screen's own example, $\mathbf x = (0, 0, 1)$, has $\mathbf h = (-1, 1)$ and would catch it, but examples are not graded. | Add test 4: `toy_forward(WH, BH, np.array([[0., 0., 1.]])).tolist()` expect `[[0.0, 1.0, 1.5]]`, byKey "Test 4 has a negative hidden value: the toy model has no ReLU on $\mathbf h$." Add the mutant.
- app/content/courses/interp/l11-the-pentagon.json | screens[1] explain | warning | "a ReLU with a negative bias hides a negative leak": at $S = 0.7$ the biases are $+0.016$, $+0.012$, $+0.023$, $+0.151$, $+0.023$. The ReLU alone zeroes the $-1$ leak of an antipodal partner. | "Opposite arrows interfere at −1, but the ReLU zeroes a negative leak, so a pair costs little; the biases here are near 0."
- app/content/courses/interp/l11-the-pentagon.json | screens[8] canvas rows and options[0] ("Counts, pairs and the pentagon matched") | warning | The comparison leaves out a mismatch. At $S = 0.7$ our kept model drops f4 (importance 0.729) and keeps f5 (0.656); the paper's five-feature figure keeps the four most important and drops the least important. As I recall the figure, its panels are at 0%, 80% and 90% sparsity, so our 0.7 stands in for 80% (not checkable here: the site is blocked). | Add a row "dropped feature: the least important | S = 0.7 drops f4 and keeps f5" and say in the explain "which feature is dropped did not match"; name the paper's sparsities if confirmed.
- app/content/courses/interp/l11-the-pentagon.json | screens[5] widget (`count_represented`) tests | warning | Counting by squared length against the threshold (`norm ** 2 > threshold`, or `np.diag(W.T @ W) > threshold`) passes all three tests (W47, W50): no tested length lies between 0.5 and 0.707. | Add test 4: `count_represented(0.6 * np.eye(2), 0.5)` expect `2`, byKey "Test 4: compare the length, not its square, with the threshold." Add a mutant.
- app/content/courses/interp/l11-the-pentagon.json | screens[6] options[2].why | note | "average losses, not counts of different solutions" suggests averaging losses is the rule; the rule is to keep the lowest. | "A count belongs to one solution; keep the lowest-loss run and list the rest."
- app/content/courses/interp/l12-sparse-autoencoders.json | quiz[0] wrong `neg` -0.2, byKey.neg | warning | "Check the dot product: 0.5 − 0.1 = 0.4" names no slip that gives -0.2 (the dot is 0.4, plus the bias gives 0.2; no single slip lands on -0.2). | Value 0.6 with "You added 0.2 instead of the bias −0.2.", or -0.6 with "You dotted with the signs swapped: −0.5 + 0.1 − 0.2."
- app/content/courses/interp/l12-sparse-autoencoders.json | screens[1] options[3].why | note | "All five sit within a few degrees of a true direction": the best matches are 1.7, 4.4, 4.8, 4.6 and 8.2 degrees off. | "All five sit within 9 degrees of a true direction."
- app/content/courses/interp/l12-sparse-autoencoders.json | screens[10] prose | note | Scaling Monosemanticity does not fix decoder columns at unit length: it weights each latent's L1 term by its decoder column's norm, which is the same safeguard in another form. Saying both papers "train this object" is close enough, but the summary's "unit-length decoder columns" is Towards Monosemanticity's choice. | Add: "(Scaling Monosemanticity weights each latent's penalty by its decoder column's length instead.)"

## Level 3 review and homework

- app/content/courses/interp/review-3.json | items[1] (answer 0.0073, tol $5 \times 10^{-5}$) | error | The exact answer is $3(0.05^2)(0.95) + 0.05^3 = 0.00725$, a tie at 4 decimal places. A learner who rounds half to even, or truncates, enters 0.0072 and is marked wrong; 0.00725 itself is accepted only because $|0.00725 - 0.0073|$ is $4.99999 \times 10^{-5}$ in floating point. | Ask for 5 decimal places: answer 0.00725, tol $5 \times 10^{-6}$; wrongs 0.0025 and 0.0075 unchanged; accept "0.00725: 3(0.05²)(0.95) + 0.05³"; feedback.correct "... = 0.00725".
- app/content/courses/interp/homework-3.json | items[0] (`sparsity_sweep`) prose, how and `budget` | warning | (a) The prose says "score each run on one fixed batch" but test 1 needs exactly 20,000 samples from `default_rng(99)`; `toy_eval_loss`'s own default (200,000 samples from seed 99, which the level used for the supplied models) is one fixed batch and fails test 1 (W62). The figure appears only in the failure line. (b) Test 2 takes 1.24 s in Pyodide here (4 to 6 s on a phone) with no `budget`; the brief asked for `budget` 10,000 and AUTHORING's limit without one is 1 s. | (a) Prose: "score each run on the same 20,000 samples, `toy_eval_loss(W, b, S, IMP, 99, 20000)`". (b) Add `"budget": 10000`.
- app/content/courses/interp/homework-3.json | items[0] | note | The prose names no threshold for the count; a sweep counting with 0.9 passes (W66), harmless on this data since stored columns are near 1. | "...its count (`count_represented` at 0.5)".

## Checked and correct

- Level 2 figures: losses 2.4448 and 0.0104, ICL 2.4343, position 8 at 2.4155, position 9 at 0.0049, positions 9 to 15 under 0.02 (largest 0.0196); seed 5 halves 2.4523 and 0.0104; scores over 200 sequences (L0H0 previous 0.9968, L1H0 induction 0.8605, BOS 0.5595, L0H1 0.1525 on both previous and BOS, L1H1 same-token 0.3042, induction 0.0371) and on sequence 1 (0.9972, 0.0642, 0.1524, 0.0559, 0.8693); L1H0 row 12: 0.944 on position 5, 0.054 on BOS; positional band mean 7.93, range 7.64 to 8.25, cell (5, 4) 8.04; OV diagonal mean 1.002; unembedding scores 0.3134 and 0.1329; the two L0H0 patterns differ by at most 0.0035; L0H0's weight from 1 to BOS 0.9995 or more on every sequence. Hand cases: planted scores 0.4167, 0.0667, 0.4667, 0.1833; 0.894; 0.1414; 0.3333; 0.9798 with distractors 0.9973 and 0.6667; $10!/2! = 1{,}814{,}400$.
- Level 3 figures: counts 2, 4, 5, 5, 5; S = 0 norms 1.000, 0.999, dropped biases 0.508, 0.496, 0.493, loss 0.1833 against 0.1829; S = 0.7 norms 1.006, 1.007, 1.022, 0.023, 1.001, pairs at −1.01 and −1.02, $D$ 0.50, 0.50, 0.51, 0.49; S = 0.9 $D$ 0.404, 0.407, 0.404, 0.397, 0.388, gaps 70.98 to 73.33 degrees; seed table at S = 0.7 (4, 3, 4, 4; 0.11086, 0.13712, 0.11122, 0.10628); zero model 0.1365 and the 84%; autoencoder reconstruction 0.0179, L0 0.524, no dead latent, mean maximum cosine 0.9959, hand latent 0.701; four full seeds (0.07453, 0.06952, 0.06971, 0.07014; 0.9056, 0.9959, 0.9949, 0.9919), and seed 0's latent 4 is the best match for both f2 (0.855) and f4 (0.752), so "one latent between two features" holds; $\lambda = 0.03$: errors 0.00018 and 0.00020, cosines 0.9008 and 0.9381, L0 0.759 and 0.897; short runs 0.890, 0.998, 0.998, 0.995; toy short runs seed 4 0.0215 (5 features), seeds 3 and 6 stop at 4 near 0.028. Hand cases 0.6775 (0.75, 1.355), 0.12 (0.2, 0.4), 0.4 (0.667), 0.01, 0.04.
- What tiny models show and cannot: l8 screen 8 and the l5 trap say the induction weights were built by hand and a trained model shows the circuit less cleanly; l11 states what matched and what was not tried (larger $n$); l12 separates planted-feature recovery from real studies with no ground truth. Both levels keep weight scores and patterns as "could", with interventions left to level 4. That framing is right.
- Timing: every solution case is under 0.3 s in Pyodide except the trained ones (`train_toy` test 2 264 ms, `train_sae` 186 ms, `sparsity_sweep` 1.24 s, `position_losses` 155 ms, `in_context_score` 117 ms); limits are 15 to 45 s.
- Voice: no em-dash, no exclamation mark, no American spelling, nothing over 35 words, no explanation over three sentences.

## Appendix: reviewer wrong solutions (69, graded by `tools/code-runner.mjs`)

Survivors: W6, W22, W33, W68 (correct alternatives, harmless); W11 (`ov_matrix` without $\mathbf W_E$), W25 and W26 (previous-token head at the wrong scale), W35 (extra ReLU on $\mathbf h$), W47 and W50 (count by squared length), W66 (sweep counted at 0.9). Not applicable at these levels: ablation by zero where mean is taught and patching from the wrong run; no level 2 or 3 widget teaches either (level 4 does). The module section shows zero and mean ablation give distinct losses for every head, so level 4 can tell them apart.

### l5-reading-attention-patterns.json `screens.4.widget` (rule_scores)

Solution: passes; case times 1, 0, 111, 62 ms against limits 35000, 35000, 35000, 35000 ms.

- W1, induction on the wrong offset, i - half + 2: **fails test 1**

```python
import numpy as np


def rule_scores(pattern, half):
    a = np.asarray(pattern)
    n = a.shape[0]
    rows = range(1, n)
    second = range(half + 1, n)
    return {'previous': float(np.mean([a[i, i - 1] for i in rows])),
            'bos': float(np.mean([a[i, 0] for i in rows])),
            'same_token': float(np.mean([a[i, i - half] for i in second])),
            'induction': float(np.mean([a[i, i - half + 2] for i in second]))}
```

- W2, prefix-matching score with the diagonal included: a[i, i - half + 1] + a[i, i]: **fails test 1**

```python
import numpy as np


def rule_scores(pattern, half):
    a = np.asarray(pattern)
    n = a.shape[0]
    rows = range(1, n)
    second = range(half + 1, n)
    return {'previous': float(np.mean([a[i, i - 1] for i in rows])),
            'bos': float(np.mean([a[i, 0] for i in rows])),
            'same_token': float(np.mean([a[i, i - half] for i in second])),
            'induction': float(np.mean([a[i, i - half + 1] + a[i, i] for i in second]))}
```

- W3, copy rules over rows half to n - 1 (one row early): **fails test 1**

```python
import numpy as np


def rule_scores(pattern, half):
    a = np.asarray(pattern)
    n = a.shape[0]
    rows = range(1, n)
    second = range(half, n)
    return {'previous': float(np.mean([a[i, i - 1] for i in rows])),
            'bos': float(np.mean([a[i, 0] for i in rows])),
            'same_token': float(np.mean([a[i, i - half] for i in second])),
            'induction': float(np.mean([a[i, i - half + 1] for i in second]))}
```

- W4, BOS score counts row 0: **fails test 1**

```python
import numpy as np


def rule_scores(pattern, half):
    a = np.asarray(pattern)
    n = a.shape[0]
    rows = range(1, n)
    second = range(half + 1, n)
    return {'previous': float(np.mean([a[i, i - 1] for i in rows])),
            'bos': float(np.mean([a[i, 0] for i in range(n)])),
            'same_token': float(np.mean([a[i, i - half] for i in second])),
            'induction': float(np.mean([a[i, i - half + 1] for i in second]))}
```

- W5, half hard-coded to 8: **fails test 1**

```python
import numpy as np


def rule_scores(pattern, half):
    a = np.asarray(pattern)
    n = a.shape[0]
    rows = range(1, n)
    second = range(8 + 1, n)
    return {'previous': float(np.mean([a[i, i - 1] for i in rows])),
            'bos': float(np.mean([a[i, 0] for i in rows])),
            'same_token': float(np.mean([a[i, i - 8] for i in second])),
            'induction': float(np.mean([a[i, i - 8 + 1] for i in second]))}
```

### l6-previous-token-heads.json `screens.3.widget` (positional_qk)

Solution: passes; case times 1, 0, 0, 1 ms against limits 35000, 35000, 35000, 35000 ms.

- W6, divides by sqrt of W_K width (equal widths: harmless): **SURVIVES (correct alternative, harmless)**

```python
import numpy as np


def positional_qk(W_pos, W_Q, W_K):
    return (W_pos @ W_Q) @ (W_pos @ W_K).T / np.sqrt(W_K.shape[1])
```

- W7, leaves out W_pos: the raw QK circuit: **fails test 2**

```python
import numpy as np


def positional_qk(W_pos, W_Q, W_K):
    return W_Q @ W_K.T / np.sqrt(W_Q.shape[1])
```

- W8, divides by sqrt of the context length: **fails test 1**

```python
import numpy as np


def positional_qk(W_pos, W_Q, W_K):
    return (W_pos @ W_Q) @ (W_pos @ W_K).T / np.sqrt(W_pos.shape[0])
```

### l6-previous-token-heads.json `screens.5.widget` (ov_matrix)

Solution: passes; case times 0, 0, 0, 0 ms against limits 35000, 35000, 35000, 35000 ms.

- W9, slot shifted by one column: **fails test 1**

```python
import numpy as np


def ov_matrix(W_E, W_V, W_O, slot):
    return (W_E @ W_V @ W_O)[:, slot[0] + 1:slot[1] + 1]
```

- W10, returns the transpose (slot entries by token): **fails test 1**

```python
import numpy as np


def ov_matrix(W_E, W_V, W_O, slot):
    return (W_E @ W_V @ W_O)[:, slot[0]:slot[1]].T
```

- W11, skips W_E and keeps residual rows 0 to 10 (assumes W_E is the identity): **SURVIVES**

```python
import numpy as np


def ov_matrix(W_E, W_V, W_O, slot):
    return (W_V @ W_O)[:W_E.shape[0], slot[0]:slot[1]]
```

### l7-induction-heads.json `screens.4.widget` (position_losses)

Solution: passes; case times 155, 0, 1 ms against limits 35000, 35000, 35000 ms.

- W12, scores the current token, not the next: **fails test 1 [IndexError: index 10 is out of bounds for axis 1 with size 10]**

```python
import numpy as np
from interp_ops_l2 import run_model


def position_losses(model, seqs):
    out = []
    for q in seqs:
        z, _ = run_model(model, q)
        z = z - z.max(-1, keepdims=True)
        lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
        out.append(-lp[np.arange(len(q) - 1), q[:-1]])
    return np.array(out)
```

- W13, returns 1 - p instead of -ln p: **fails test 2**

```python
import numpy as np
from interp_ops_l2 import run_model


def position_losses(model, seqs):
    out = []
    for q in seqs:
        z, _ = run_model(model, q)
        z = z - z.max(-1, keepdims=True)
        lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
        out.append(1 - np.exp(lp[np.arange(len(q) - 1), q[1:]]))
    return np.array(out)
```

- W14, drops position 0 and pads with the last: **fails test 2**

```python
import numpy as np
from interp_ops_l2 import run_model


def position_losses(model, seqs):
    out = []
    for q in seqs:
        z, _ = run_model(model, q)
        z = z - z.max(-1, keepdims=True)
        lp = z - np.log(np.exp(z).sum(-1, keepdims=True))
        out.append(np.r_[-lp[np.arange(1, len(q) - 1), q[2:]], 0.0])
    return np.array(out)
```

### l7-induction-heads.json `screens.7.widget` (induction_score)

Solution: passes; case times 0, 0, 3 ms against limits 35000, 35000, 35000 ms.

- W15, induction on the wrong offset, i - half + 2: **fails test 1**

```python
import numpy as np


def induction_score(pattern, half):
    a = np.asarray(pattern)
    return float(np.mean([a[i, i - half + 2] for i in range(half + 1, a.shape[0])]))
```

- W16, prefix-matching score with the diagonal included: **fails test 1**

```python
import numpy as np


def induction_score(pattern, half):
    a = np.asarray(pattern)
    return float(np.mean([a[i, i - half + 1] + a[i, i] for i in range(half + 1, a.shape[0])]))
```

- W17, sum, not mean: **fails test 1**

```python
import numpy as np


def induction_score(pattern, half):
    a = np.asarray(pattern)
    return float(np.sum([a[i, i - half + 1] for i in range(half + 1, a.shape[0])]))
```

- W18, all rows from 1, column clipped at 0 (first-half rows read BOS): **fails test 1**

```python
import numpy as np


def induction_score(pattern, half):
    a = np.asarray(pattern)
    return float(np.mean([a[i, max(i - half + 1, 0)] for i in range(1, a.shape[0])]))
```

### l8-how-heads-compose.json `screens.4.widget` (composition_score)

Solution: passes; case times 1, 0, 2, 1 ms against limits 35000, 35000, 35000, 35000 ms.

- W19, composes in the wrong order, B A: **fails test 3**

```python
import numpy as np


def composition_score(A, B):
    return float(np.linalg.norm(B @ A) / (np.linalg.norm(A) * np.linalg.norm(B)))
```

- W20, spectral norms in the denominator: **fails test 1**

```python
import numpy as np


def composition_score(A, B):
    return float(np.linalg.norm(A @ B) / (np.linalg.norm(A, 2) * np.linalg.norm(B, 2)))
```

- W21, squared Frobenius norms throughout: **fails test 1**

```python
import numpy as np


def composition_score(A, B):
    return float(np.linalg.norm(A @ B) ** 2 / (np.linalg.norm(A) ** 2 * np.linalg.norm(B) ** 2))
```

### l8-how-heads-compose.json `screens.6.widget` (k_composition_table)

Solution: passes; case times 1, 1, 1 ms against limits 35000, 35000, 35000 ms.

- W22, equivalent form ||QK OV^T|| (correct, harmless): **SURVIVES (correct alternative, harmless)**

```python
import numpy as np
from interp_ops_l2 import composition_score, ov_circuit, qk_circuit


def k_composition_table(model):
    L0, L1 = model['layers']
    return np.array([[composition_score(qk_circuit(b), ov_circuit(a).T) for b in L1] for a in L0])
```

- W23, V-composition: **fails test 2**

```python
import numpy as np
from interp_ops_l2 import composition_score, ov_circuit, qk_circuit


def k_composition_table(model):
    L0, L1 = model['layers']
    return np.array([[composition_score(ov_circuit(a), ov_circuit(b)) for b in L1] for a in L0])
```

- W24, reads W_K alone instead of the full QK circuit: **fails test 2**

```python
import numpy as np
from interp_ops_l2 import composition_score, ov_circuit, qk_circuit


def k_composition_table(model):
    L0, L1 = model['layers']
    return np.array([[composition_score(ov_circuit(a), b['W_K']) for b in L1] for a in L0])
```

### homework-2.json `items.0.widget` (build_previous_token_head)

Solution: passes; case times 1, 1, 0, 5, 1 ms against limits 35000, 35000, 35000, 35000, 35000 ms.

- W25, c^2 = beta * T: the score one back is beta * sqrt(T), not beta: **SURVIVES**

```python
import numpy as np


def build_previous_token_head(T, beta):
    c = np.sqrt(beta * T)
    return np.eye(T) * c, np.eye(T, k=1) * c
```

- W26, c = beta: the score one back is beta^2 / sqrt(T): **SURVIVES**

```python
import numpy as np


def build_previous_token_head(T, beta):
    c = beta
    return np.eye(T) * c, np.eye(T, k=1) * c
```

- W27, c = sqrt(beta): forgets the sqrt(T) scaling: **fails test 2**

```python
import numpy as np


def build_previous_token_head(T, beta):
    c = np.sqrt(beta)
    return np.eye(T) * c, np.eye(T, k=1) * c
```

### homework-2.json `items.1.widget` (in_context_score)

Solution: passes; case times 117, 12, 1 ms against limits 35000, 35000, 35000 ms.

- W28, first half includes position 8: **fails test 1**

```python
import numpy as np
from interp_ops_l2 import run_model, token_losses


def in_context_score(model, seqs):
    first, second = [], []
    for q in seqs:
        l = token_losses(run_model(model, q)[0], q)
        first.append(l[:9].mean())
        second.append(l[9:].mean())
    return float(np.mean(first) - np.mean(second))
```

- W29, second half drops position 15: **fails test 1**

```python
import numpy as np
from interp_ops_l2 import run_model, token_losses


def in_context_score(model, seqs):
    first, second = [], []
    for q in seqs:
        l = token_losses(run_model(model, q)[0], q)
        first.append(l[:8].mean())
        second.append(l[9:15].mean())
    return float(np.mean(first) - np.mean(second))
```

- W30, first half skips position 0: **fails test 1**

```python
import numpy as np
from interp_ops_l2 import run_model, token_losses


def in_context_score(model, seqs):
    first, second = [], []
    for q in seqs:
        l = token_losses(run_model(model, q)[0], q)
        first.append(l[1:8].mean())
        second.append(l[9:].mean())
    return float(np.mean(first) - np.mean(second))
```

### l9-more-features-than-dimensions.json `screens.3.widget` (interference)

Solution: passes; case times 0, 1, 0, 0 ms against limits 35000, 35000, 35000, 35000 ms.

- W31, normalises rows instead of columns: **fails test 2**

```python
import numpy as np


def interference(W):
    Wh = W / np.linalg.norm(W, axis=1, keepdims=True)
    G = Wh.T @ Wh
    np.fill_diagonal(G, 0.0)
    return G
```

- W32, absolute cosines: **fails test 2**

```python
import numpy as np


def interference(W):
    Wh = W / np.linalg.norm(W, axis=0)
    G = np.abs(Wh.T @ Wh)
    np.fill_diagonal(G, 0.0)
    return G
```

- W33, subtracts the identity instead of zeroing the diagonal (correct, harmless): **SURVIVES (correct alternative, harmless)**

```python
import numpy as np


def interference(W):
    Wh = W / np.linalg.norm(W, axis=0)
    return Wh.T @ Wh - np.eye(W.shape[1])
```

### l10-the-toy-model.json `screens.4.widget` (toy_forward)

Solution: passes; case times 0, 0, 0 ms against limits 35000, 35000, 35000 ms.

- W34, ReLU before the bias: **fails test 1**

```python
import numpy as np


def toy_forward(W, b, x):
    return np.maximum(x @ W.T @ W, 0.0) + b
```

- W35, an extra ReLU on the hidden layer h: **SURVIVES**

```python
import numpy as np


def toy_forward(W, b, x):
    return np.maximum(np.maximum(x @ W.T, 0.0) @ W + b, 0.0)
```

### l10-the-toy-model.json `screens.5.widget` (toy_loss_grad)

Solution: passes; case times 0, 0, 0 ms against limits 35000, 35000, 35000 ms.

- W36, the toy model without importance weights (loss and gradient): **fails test 1**

```python
import numpy as np


def toy_loss_grad(W, b, x, importance):
    M = W.T @ W
    z = x @ M + b
    e = np.maximum(z, 0.0) - x
    loss = float(np.mean(np.sum(e * e, 1)))
    dz = 2 * e * (z > 0) / len(x)
    dM = x.T @ dz
    return loss, W @ (dM + dM.T), dz.sum(0)
```

- W37, sums the loss over the batch: **fails test 1**

```python
import numpy as np


def toy_loss_grad(W, b, x, importance):
    M = W.T @ W
    z = x @ M + b
    e = np.maximum(z, 0.0) - x
    loss = float(np.sum(importance * e * e))
    dz = 2 * importance * e * (z > 0)
    dM = x.T @ dz
    return loss, W @ (dM + dM.T), dz.sum(0)
```

- W38, halves dW, averaging the two copies: **fails test 3**

```python
import numpy as np


def toy_loss_grad(W, b, x, importance):
    M = W.T @ W
    z = x @ M + b
    e = np.maximum(z, 0.0) - x
    loss = float(np.mean(np.sum(importance * e * e, 1)))
    dz = 2 * importance * e * (z > 0) / len(x)
    dM = x.T @ dz
    return loss, W @ (dM + dM.T) / 2, dz.sum(0)
```

- W39, drops the factor 2 in dz: **fails test 2**

```python
import numpy as np


def toy_loss_grad(W, b, x, importance):
    M = W.T @ W
    z = x @ M + b
    e = np.maximum(z, 0.0) - x
    loss = float(np.mean(np.sum(importance * e * e, 1)))
    dz = importance * e * (z > 0) / len(x)
    dM = x.T @ dz
    return loss, W @ (dM + dM.T), dz.sum(0)
```

### l10-the-toy-model.json `screens.7.widget` (train_toy)

Solution: passes; case times 4, 264, 1 ms against limits 45000, 15000, 45000 ms (budget 10000).

- W40, the toy model without importance weights: **fails test 1**

```python
import numpy as np


def train_toy(n, m, S, importance, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    W = rng.normal(0, np.sqrt(2 / (n + m)), (m, n))
    b = np.zeros(n)
    mW, vW, mb, vb = np.zeros_like(W), np.zeros_like(W), np.zeros_like(b), np.zeros_like(b)
    losses = []
    for t in range(1, steps + 1):
        loss, dW, db = toy_loss_grad(W, b, toy_batch(rng, batch, n, S), np.ones(n))
        adam_update(W, dW, mW, vW, t, lr)
        adam_update(b, db, mb, vb, t, lr)
        losses.append(loss)
    return W, b, losses
```

- W41, Adam step counter from 0: **fails test 1**

```python
import numpy as np


def train_toy(n, m, S, importance, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    W = rng.normal(0, np.sqrt(2 / (n + m)), (m, n))
    b = np.zeros(n)
    mW, vW, mb, vb = np.zeros_like(W), np.zeros_like(W), np.zeros_like(b), np.zeros_like(b)
    losses = []
    for t in range(0, steps + 0):
        loss, dW, db = toy_loss_grad(W, b, toy_batch(rng, batch, n, S), importance)
        adam_update(W, dW, mW, vW, t, lr)
        adam_update(b, db, mb, vb, t, lr)
        losses.append(loss)
    return W, b, losses
```

- W42, initial W with unit variance: **fails test 1**

```python
import numpy as np


def train_toy(n, m, S, importance, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    W = rng.normal(0, 1, (m, n))
    b = np.zeros(n)
    mW, vW, mb, vb = np.zeros_like(W), np.zeros_like(W), np.zeros_like(b), np.zeros_like(b)
    losses = []
    for t in range(1, steps + 1):
        loss, dW, db = toy_loss_grad(W, b, toy_batch(rng, batch, n, S), importance)
        adam_update(W, dW, mW, vW, t, lr)
        adam_update(b, db, mb, vb, t, lr)
        losses.append(loss)
    return W, b, losses
```

- W43, W initialised as n by m and transposed: **fails test 1**

```python
import numpy as np


def train_toy(n, m, S, importance, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    W = rng.normal(0, np.sqrt(2 / (n + m)), (n, m)).T.copy()
    b = np.zeros(n)
    mW, vW, mb, vb = np.zeros_like(W), np.zeros_like(W), np.zeros_like(b), np.zeros_like(b)
    losses = []
    for t in range(1, steps + 1):
        loss, dW, db = toy_loss_grad(W, b, toy_batch(rng, batch, n, S), importance)
        adam_update(W, dW, mW, vW, t, lr)
        adam_update(b, db, mb, vb, t, lr)
        losses.append(loss)
    return W, b, losses
```

### l11-the-pentagon.json `screens.4.widget` (feature_dimensionality)

Solution: passes; case times 0, 1, 2, 0 ms against limits 35000, 35000, 35000, 35000 ms.

- W44, normalises both sides (ignores lengths): **fails test 2**

```python
import numpy as np


def feature_dimensionality(W):
    norms = np.linalg.norm(W, axis=0)
    out = np.zeros(W.shape[1])
    for i in range(W.shape[1]):
        if norms[i] > 1e-12:
            w_hat = W[:, i] / norms[i]
            out[i] = 1 / np.sum((w_hat @ (W / np.maximum(norms, 1e-12))) ** 2)
    return out
```

- W45, does not normalise W_i in the denominator: **fails test 2**

```python
import numpy as np


def feature_dimensionality(W):
    norms = np.linalg.norm(W, axis=0)
    out = np.zeros(W.shape[1])
    for i in range(W.shape[1]):
        if norms[i] > 1e-12:
            w_hat = W[:, i] / norms[i]
            out[i] = norms[i] ** 2 / np.sum((W[:, i] @ W) ** 2)
    return out
```

- W46, denominator sums |dot| instead of dot squared: **fails test 1**

```python
import numpy as np


def feature_dimensionality(W):
    norms = np.linalg.norm(W, axis=0)
    out = np.zeros(W.shape[1])
    for i in range(W.shape[1]):
        if norms[i] > 1e-12:
            w_hat = W[:, i] / norms[i]
            out[i] = norms[i] ** 2 / np.sum(np.abs(w_hat @ W)) ** 2
    return out
```

### l11-the-pentagon.json `screens.5.widget` (count_represented)

Solution: passes; case times 0, 0, 0 ms against limits 35000, 35000, 35000 ms.

- W47, wrong threshold: squared length against the threshold: **SURVIVES**

```python
import numpy as np


def count_represented(W, threshold):
    return int(np.sum(np.linalg.norm(W, axis=0) ** 2 > threshold))
```

- W48, wrong threshold: ignores the argument, uses 0.1: **fails test 2**

```python
import numpy as np


def count_represented(W, threshold):
    return int(np.sum(np.linalg.norm(W, axis=0) > 0.1))
```

- W49, wrong threshold: counts lengths of at least 1: **fails test 1**

```python
import numpy as np


def count_represented(W, threshold):
    return int(np.sum(np.linalg.norm(W, axis=0) >= 1.0))
```

- W50, counts by the bias-free diagonal of W^T W above the threshold (squared length again): **SURVIVES**

```python
import numpy as np


def count_represented(W, threshold):
    return int(np.sum(np.diag(W.T @ W) > threshold))
```

### l12-sparse-autoencoders.json `screens.4.widget` (sae)

Solution: passes; case times 0, 0, 0, 0 ms against limits 35000, 35000, 35000, 35000 ms.

- W51, L1 on the wrong layer: the reconstruction: **fails test 3**

```python
import numpy as np


def sae_encode(h, W_enc, b_enc, b_dec):
    return np.maximum((h - b_dec) @ W_enc.T + b_enc, 0.0)


def sae_loss(h, params, lam):
    W_enc, b_enc, W_dec, b_dec = params
    f = sae_encode(h, W_enc, b_enc, b_dec)
    hh = f @ W_dec.T + b_dec
    e = hh - h
    return float(np.mean(np.sum(e * e, 1)) + lam * np.mean(np.sum(np.abs(hh), 1)))
```

- W52, L1 on the wrong layer: the pre-activations: **fails test 3**

```python
import numpy as np


def sae_encode(h, W_enc, b_enc, b_dec):
    return np.maximum((h - b_dec) @ W_enc.T + b_enc, 0.0)


def sae_loss(h, params, lam):
    W_enc, b_enc, W_dec, b_dec = params
    f = sae_encode(h, W_enc, b_enc, b_dec)
    hh = f @ W_dec.T + b_dec
    e = hh - h
    return float(np.mean(np.sum(e * e, 1)) + lam * np.mean(np.sum(np.abs((h - b_dec) @ W_enc.T + b_enc), 1)))
```

- W53, penalty averaged over latents too: **fails test 3**

```python
import numpy as np


def sae_encode(h, W_enc, b_enc, b_dec):
    return np.maximum((h - b_dec) @ W_enc.T + b_enc, 0.0)


def sae_loss(h, params, lam):
    W_enc, b_enc, W_dec, b_dec = params
    f = sae_encode(h, W_enc, b_enc, b_dec)
    hh = f @ W_dec.T + b_dec
    e = hh - h
    return float(np.mean(np.sum(e * e, 1)) + lam * np.mean(f))
```

- W54, L1 on the decoder weights: **fails test 3**

```python
import numpy as np


def sae_encode(h, W_enc, b_enc, b_dec):
    return np.maximum((h - b_dec) @ W_enc.T + b_enc, 0.0)


def sae_loss(h, params, lam):
    W_enc, b_enc, W_dec, b_dec = params
    f = sae_encode(h, W_enc, b_enc, b_dec)
    hh = f @ W_dec.T + b_dec
    e = hh - h
    return float(np.mean(np.sum(e * e, 1)) + lam * np.sum(np.abs(W_dec)))
```

### l12-sparse-autoencoders.json `screens.5.widget` (mean_max_cosine)

Solution: passes; case times 0, 0, 0, 0, 0 ms against limits 35000, 35000, 35000, 35000, 35000 ms.

- W55, mean of every cosine, not the best: **fails test 1**

```python
import numpy as np


def mean_max_cosine(true_dirs, W_dec):
    T = true_dirs / np.linalg.norm(true_dirs, axis=0)
    D = W_dec / np.linalg.norm(W_dec, axis=0)
    return float((T.T @ D).mean())
```

- W56, does not normalise the decoder columns: **fails test 1**

```python
import numpy as np


def mean_max_cosine(true_dirs, W_dec):
    T = true_dirs / np.linalg.norm(true_dirs, axis=0)
    return float((T.T @ W_dec).max(1).mean())
```

- W57, normalises rows instead of columns: **fails test 1**

```python
import numpy as np


def mean_max_cosine(true_dirs, W_dec):
    T = true_dirs / np.linalg.norm(true_dirs, axis=1, keepdims=True)
    D = W_dec / np.linalg.norm(W_dec, axis=1, keepdims=True)
    return float((T.T @ D).max(1).mean())
```

### l12-sparse-autoencoders.json `screens.8.widget` (train_sae)

Solution: passes; case times 2, 186, 0 ms against limits 45000, 15000, 45000 ms (budget 10000).

- W58, the SAE without the decoder-norm constraint during training, rescaled once at the end: **fails test 1**

```python
import numpy as np


def train_sae(W_toy, S, k, lam, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    m, n = W_toy.shape
    Wd = rng.normal(size=(m, k))
    Wd /= np.linalg.norm(Wd, axis=0)
    P = [Wd.T.copy(), np.zeros(k), Wd, np.zeros(m)]
    mo = [np.zeros_like(p) for p in P]
    vo = [np.zeros_like(p) for p in P]
    losses = []
    for t in range(1, steps + 1):
        loss, G = sae_loss_grad(P, toy_batch(rng, batch, n, S) @ W_toy.T, lam)
        for i in range(4):
            adam_update(P[i], G[i], mo[i], vo[i], t, lr)
        losses.append(loss)
    P[2] /= np.linalg.norm(P[2], axis=0)
    return P, losses
```

- W59, rescales the decoder before the Adam step instead of after: **fails test 3**

```python
import numpy as np


def train_sae(W_toy, S, k, lam, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    m, n = W_toy.shape
    Wd = rng.normal(size=(m, k))
    Wd /= np.linalg.norm(Wd, axis=0)
    P = [Wd.T.copy(), np.zeros(k), Wd, np.zeros(m)]
    mo = [np.zeros_like(p) for p in P]
    vo = [np.zeros_like(p) for p in P]
    losses = []
    for t in range(1, steps + 1):
        P[2] /= np.linalg.norm(P[2], axis=0)
        loss, G = sae_loss_grad(P, toy_batch(rng, batch, n, S) @ W_toy.T, lam)
        for i in range(4):
            adam_update(P[i], G[i], mo[i], vo[i], t, lr)
        losses.append(loss)
    return P, losses
```

- W60, no L1 penalty (lam ignored): **fails test 1**

```python
import numpy as np


def train_sae(W_toy, S, k, lam, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    m, n = W_toy.shape
    Wd = rng.normal(size=(m, k))
    Wd /= np.linalg.norm(Wd, axis=0)
    P = [Wd.T.copy(), np.zeros(k), Wd, np.zeros(m)]
    mo = [np.zeros_like(p) for p in P]
    vo = [np.zeros_like(p) for p in P]
    losses = []
    for t in range(1, steps + 1):
        loss, G = sae_loss_grad(P, toy_batch(rng, batch, n, S) @ W_toy.T, 0.0)
        for i in range(4):
            adam_update(P[i], G[i], mo[i], vo[i], t, lr)
        P[2] /= np.linalg.norm(P[2], axis=0)
        losses.append(loss)
    return P, losses
```

- W61, rescales only the decoder columns longer than 1 (a norm cap, Bricken-style ball): **fails test 1**

```python
import numpy as np


def train_sae(W_toy, S, k, lam, steps, batch, lr, seed):
    rng = np.random.default_rng(seed)
    m, n = W_toy.shape
    Wd = rng.normal(size=(m, k))
    Wd /= np.linalg.norm(Wd, axis=0)
    P = [Wd.T.copy(), np.zeros(k), Wd, np.zeros(m)]
    mo = [np.zeros_like(p) for p in P]
    vo = [np.zeros_like(p) for p in P]
    losses = []
    for t in range(1, steps + 1):
        loss, G = sae_loss_grad(P, toy_batch(rng, batch, n, S) @ W_toy.T, lam)
        for i in range(4):
            adam_update(P[i], G[i], mo[i], vo[i], t, lr)
        P[2] /= np.maximum(np.linalg.norm(P[2], axis=0), 1.0)
        losses.append(loss)
    return P, losses
```

### homework-3.json `items.0.widget` (sparsity_sweep)

Solution: passes; case times 33, 1240, 0, 0 ms against limits 35000, 15000, 35000, 35000 ms.

- W62, one fixed batch, but toy_eval_loss defaults (200,000 samples): **fails test 1**

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss, count_represented

IMP = 0.9 ** np.arange(5)


def sparsity_sweep(sparsities, seeds, steps, batch):
    out = []
    for S in sparsities:
        best = None
        for seed in seeds:
            W, b, losses = train_toy(5, 2, S, IMP, steps, batch, 0.01, seed)
            loss = toy_eval_loss(W, b, S, IMP)
            if best is None or loss < best['loss']:
                best = {'S': S, 'seed': seed, 'count': count_represented(W, 0.5), 'loss': loss}
        out.append(best)
    return out
```

- W63, keeps the lowest final training-batch loss: **fails test 1**

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss, count_represented

IMP = 0.9 ** np.arange(5)


def sparsity_sweep(sparsities, seeds, steps, batch):
    out = []
    for S in sparsities:
        best = None
        for seed in seeds:
            W, b, losses = train_toy(5, 2, S, IMP, steps, batch, 0.01, seed)
            loss = losses[-1]
            if best is None or loss < best['loss']:
                best = {'S': S, 'seed': seed, 'count': count_represented(W, 0.5), 'loss': loss}
        out.append(best)
    return out
```

- W64, the toy model without importance weights: **fails test 1**

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss, count_represented

IMP = 0.9 ** np.arange(5)


def sparsity_sweep(sparsities, seeds, steps, batch):
    out = []
    for S in sparsities:
        best = None
        for seed in seeds:
            W, b, losses = train_toy(5, 2, S, np.ones(5), steps, batch, 0.01, seed)
            loss = toy_eval_loss(W, b, S, np.ones(5), 99, 20000)
            if best is None or loss < best['loss']:
                best = {'S': S, 'seed': seed, 'count': count_represented(W, 0.5), 'loss': loss}
        out.append(best)
    return out
```

- W65, feature counting with the wrong threshold, 0.1: **fails test 2**

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss, count_represented

IMP = 0.9 ** np.arange(5)


def sparsity_sweep(sparsities, seeds, steps, batch):
    out = []
    for S in sparsities:
        best = None
        for seed in seeds:
            W, b, losses = train_toy(5, 2, S, IMP, steps, batch, 0.01, seed)
            loss = toy_eval_loss(W, b, S, IMP, 99, 20000)
            if best is None or loss < best['loss']:
                best = {'S': S, 'seed': seed, 'count': count_represented(W, 0.1), 'loss': loss}
        out.append(best)
    return out
```

- W66, feature counting with the wrong threshold, 0.9: **SURVIVES**

```python
import numpy as np
from interp_ops_l3 import train_toy, toy_eval_loss, count_represented

IMP = 0.9 ** np.arange(5)


def sparsity_sweep(sparsities, seeds, steps, batch):
    out = []
    for S in sparsities:
        best = None
        for seed in seeds:
            W, b, losses = train_toy(5, 2, S, IMP, steps, batch, 0.01, seed)
            loss = toy_eval_loss(W, b, S, IMP, 99, 20000)
            if best is None or loss < best['loss']:
                best = {'S': S, 'seed': seed, 'count': count_represented(W, 0.9), 'loss': loss}
        out.append(best)
    return out
```

### homework-3.json `items.1.widget` (dead_l0)

Solution: passes; case times 0, 0, 0, 0 ms against limits 35000, 35000, 35000, 35000 ms.

- W67, l0 counts entries >= 0 (zeros too): **fails test 2**

```python
import numpy as np


def dead_latents(f):
    return int(np.sum(np.asarray(f).max(0) <= 0))


def l0_mean(f):
    return float(np.mean(np.sum(np.asarray(f) >= 0, 1)))
```

- W68, dead by column sum (equivalent for ReLU outputs, harmless): **SURVIVES (correct alternative, harmless)**

```python
import numpy as np


def dead_latents(f):
    return int(np.sum(np.asarray(f).sum(0) == 0))


def l0_mean(f):
    return float(np.mean(np.sum(np.asarray(f) > 0, 1)))
```

- W69, l0 as the share of active latents, not the count: **fails test 2**

```python
import numpy as np


def dead_latents(f):
    return int(np.sum(np.asarray(f).max(0) <= 0))


def l0_mean(f):
    return float(np.mean(np.asarray(f) > 0))
```

## Fix pass

Edits only to the level 2 and 3 files of `app/content/courses/interp/`, `docs/reports/interp-L2-numbers.py`, `interp-L3-numbers.py` and `docs/reports/interp-L2.md`. `interp_ops_l2.py`, `interp_ops_l3.py`, `course.json` and levels 1 and 4 untouched. Every figure below recomputed in the two number scripts (205 of 205 and 193 of 193 checks, strict, exit 0, also through the CI runner). `numbers_lib` has no `shown_route`, so the review-3 tie is removed by asking for 5 places instead.

Errors
- l7 ICL sign: fixed, with a change of direction from the review. The lesson now follows Olsson et al. as the brief of this pass says: late minus early, negative means in-context learning. Screen 2 answer -2.434 with 2.434 as the `sign` slip; screen 8 formula, options, hints and explain, summary idea and formula note, quiz q2 (answer -1.9, slip 1.9), and `homework-2` `in_context_score` (second minus first; three expected values, the example, the mutants and the prose) all use it. The review's proposed wording (keep early minus late and call it a flip) is declined for that reason.
- l6 "under 0.04": fixed, "under 0.05" in all three places (largest token score 0.0436); the claim now checks 0.04 < max < 0.05.
- l6 "under 0.07": fixed, "under 0.08" (largest off-diagonal 0.0732); the claim checks 0.07 < max < 0.08.
- review-3 r2 tie: fixed with the review's route: 5 decimal places, answer 0.00725, tolerance 5e-6, wrongs unchanged, text and explain say 0.00725.

Warnings
- Number scripts, coverage wider than the comparison: fixed for the cases named. L2: widths claim now checks slot columns 28 and 38 and 16 predictions, and 19.5 is dropped; hand composition scores compute 0.04, 1/9, 25 and 0.4; quiz arithmetic computes 0.88 and 2.72; position 13 gets a claim. L3: lambda 0.03 runs compare error and cosine to their values and the 0.90, 0.94, 0.92 round-offs; short run seed 0 is compared to 0.8901; the S = 0.7 mean 3.75 is computed; the held-out loss second route is now a per-row loop. The detector widening (`close(<number expr>, <number>)` operands) is an engine item, deferred.
- l7 screens[8] "bump": fixed as proposed (bump in the training loss, sharp change in the score; the score now falls).
- l7 quiz[0] `prev`: fixed, "8 is the previous token. Induction copies the token after the earlier 3."
- l6 screens[2] `root`: fixed by changing the value to 1.39 (c over root 17), keeping the line; computed in the script.
- l8 780 pairs: fixed to 600 (6 x 10 x 10 earlier-to-later pairs, 4 layers of 10) in prose, options, canvas and explain; the claim uses `math.comb(4, 2) * 10 * 10`.
- homework-2 item 0 scale: fixed. Test 6 reads the raw score one back at beta 2 and expects 2 (relative 1e-9), with byKey `test-6`; two mutants added ($c^2 = \beta T$, $c = \beta$), each first failing test 6.
- l9 transfer: fixed as proposed: a small neural network with 20 hidden units, one unit, options and canvas header reworded.
- l10 screens[8] title: fixed, "A bias with no gradient", with the Adam running-mean sentence.
- l10 screens[9] options and hint: fixed as proposed.
- l10 `toy_forward` extra ReLU: fixed. Test 4 is the row (0, 0, 1) with expected (0, 1, 1.5); mutant added; byKey `test-4`.
- l11 screens[1]: fixed, "the ReLU zeroes a negative leak, so a pair costs little; the biases of the stored features are near 0."
- l11 screens[8] mismatch: fixed. A canvas row "the features kept are the most important ones | S = 0.7 drops f4 (importance 0.729) and keeps f5 (0.656)", the option and explain say the dropped feature did not match. The paper's sparsities are not named: they cannot be confirmed from this session.
- l11 `count_represented` squared length: fixed. Test 4 is `0.6 * np.eye(2)` at 0.5, expected 2; two mutants (`norm ** 2`, `np.diag(W.T @ W)`), first failing test 4; byKey `test-4`.
- l12 quiz[0] `neg`: fixed, now `plus`, value 0.6, "You added 0.2 instead of the bias −0.2."
- homework-3 `sparsity_sweep`: (a) fixed, the prose names `toy_eval_loss(W, b, S, IMP, 99, 20000)`. (b) declined: test 2 already carries `"budget": 10000` (the review's case-limit table shows 15000 ms for it). The 0.9 threshold (the review's note, and one of the seven survivors) is rejected by a new test 5, `sparsity_sweep([0.9], [1], 50, 256)[0]['count']` expecting 5 (threshold 0.5 gives 5, 0.9 gives 2; checked in the script), with a mutant first failing test 5 and byKey `test-5`; the prose also names the 0.5 threshold.

Notes
- `interp_ops_l2.py` read-only view: recorded in `docs/reports/interp-L2.md`; the module is unchanged.
- l6 `ov_matrix` without W_E: fixed. Test 4 compares every entry with `W_E W_V W_O` over columns 28 to 38 to 1e-9; mutant added, byKey `test-4`.
- l8 `fifty` 0.02: fixed, the byKey line says 0.02 is also the L0H0 to L1H1 bar.
- l8 0.30 ceiling: fixed, one sentence added to screens[5] explain; the claim builds the clean 11-wide map and checks 1/sqrt 11.
- homework-2 item 5: fixed, "which every layer-1 query reads (and L1H1's key)"; the rubric line follows.
- l9 minus signs: fixed in the three places named.
- l9 screens[6] bias: fixed, trained pentagon biases near −0.21 (mean −0.207, range −0.216 to −0.197, computed).
- l11 screens[6] `avg`: fixed as proposed.
- l12 screens[1] degrees: fixed, "within 9 degrees" (largest 8.2, computed).
- l12 screens[10]: fixed, the Scaling Monosemanticity parenthesis added.
- homework-3 threshold note: fixed with the sweep item above.

Mutants: the seven survivors (W11, W25, W26, W35, W47, W50, W66) are each a recorded mutant failing its named new test; the four harmless alternatives (W6, W22, W33, W68) are unchanged and still pass.
