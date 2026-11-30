# interp level 4 (Ablation and activation patching): second-reader findings

Scope: `app/content/courses/interp/` l13 to l16, `review-4.json`, `homework-4.json`; `app/content/data/ai/interp_ops_l4.py` v1.0 (SHA-256 `ad4f4b0e7b0b`, importing `interp_ops_l2.py` `28192d62d2fe`); `docs/reports/interp-L4-numbers.py` (`94050644766b`); at `2efb301a`. Context read: `docs/briefs/interp.md` Level 4, `docs/reports/interp-L4.md`, `docs/reviews/review-interp-1.md` and `-23.md`, `docs/briefs/ai-strand-interfaces.md`, `docs/briefs/ai-wave-rules.md`, `docs/briefs/ai-safety.md` Level 3, `docs/AUTHORING.md` section 9.
Method, no browser: (1) module: my own forward pass of the induction model from the raw JSON (einsum scores, explicit `-inf` mask, my own softmax; no `interp_ops_l2`), against `run_model` and every `interp_ops_l4` function; a patch from a run to itself, each head and all four together; all four heads patched from the corrupted run, and the embedding plus all four heads patched in my forward; zero, mean, per-position-mean and resample ablation; the 100 pairs redrawn with the loop of `docs/briefs/ai-36-scripts/induction.py`; the `ai-safety` L3 backdoor model (`induction.build(0, backdoor=True)`, a width-1 head) run through `second_half_loss`, `run_with_ablation`, `ablation_table`, `head_means` and `patching_table`. Tiny GPT: my own forward (per-head loops, my own layer norm) with stream-row and head-slice replacements, against `gpt_stages`, `gpt_finish`, `gpt_patch_head` and `gpt_ops_l2.forward_logits`. No gradient attribution is in the module, so no gradient check. (2) Paper claims checked from memory (transformer-circuits.pub cannot be fetched here); two points are marked for a check against the paper. (3) `node tools/run-number-scripts.mjs --python <venv> --only interp-L4`: 1 of 1 passed, 15 s. Directly with CI's thread settings and `ZQ_NUMBERS_STRICT=1`: 340 of 340 checks, ALL AGREE, 0 uncovered, 40 literals, exit 0; `--verbose` byKey list read line by line. Every `claim` read against the screen. (4) `grade-all.mjs --file <f> --code --strict-feedback --local-cdn <pkgs>` on each of the 6 files alone: 0 failures each (7 Python widgets). 41 wrong solutions of my own graded through `tools/code-runner.mjs` (the page's harness, local Pyodide 0.27.7). `same-course-reuse.mjs --all`: no interp error line. Validator: 0 errors (worktree left clean). Voice scan on the course folder: 0 over 35 words, 0 explanations over three sentences, 0 doubled words; no em-dashes, exclamation marks or American spellings in the six files. (5) Every on-screen figure recomputed by my own code (losses, ablations, the series, shares per pair and over 100, frames A, B and C, reverse means, the 10-pair test values, every tiny-GPT probability, difference, grid cell, head share and attention weight, the Kate prompts); every distractor against its `why`; tolerances against both the rounded and unrounded routes.
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak explanation, teaching issue, or a test gap that lets a taught bug pass; note = style, script or minor wording.

Counts: 0 errors, 9 warnings, 14 notes. No module error: `interp_ops_l4.py` is safe for `ai-safety` L3 as shipped. Reviewer wrong solutions: 15 of 41 survive (4 real bugs in 3 test gaps, 11 harmless correct alternatives or sign invariants).

## Module

### `interp_ops_l4.py` v1.0

Verdict: correct; nothing to change in the file.

- Forward: `run_model` against my forward from the raw JSON, 200 sequences of `induction_seqs(1, 200)`: largest logit difference $1.95 \times 10^{-14}$.
- Self-patch: `patch_heads(model, c, c, HEADS)` and `patch_head(model, c, c, l, h)` for each head reproduce `run_model(model, c)` exactly (difference 0) on all 100 clean sequences; `gpt_patch_head(W, ids, ids, l, h)` reproduces `forward_logits` to $4.7 \times 10^{-15}$ for all 8 heads.
- Every component from the corrupted run: `patch_heads(model, corrupt, clean, HEADS)` equals the corrupted logits from position 9 on ($2.0 \times 10^{-14}$); before position 9 it differs by exactly $(\mathbf W_E[\text{clean}] - \mathbf W_E[\text{corrupt}]) \mathbf W_U$ (identity holds to $2.0 \times 10^{-14}$ at every position, since the model has no norm). Patching the embedding as well, in my forward, reproduces the corrupted logits exactly. So the module patches what it says, and the author's replacement of the brief's "every head reproduces the clean logits" test is right.
- Ablation: zero and mean ablation tables equal my forward to every digit (zero 2.403423, 0.004582, 2.353010, 0.010147; mean 2.393600, 0.005608, 2.364640, 0.010254; full 0.010433). Mean mode is one (50,) vector over every sequence and position, as l13 and q2 say. Hooked cache entries are read-only (`flags.writeable` False) and unhooked ones writeable, as the docstring states.
- Patching: `patching_pairs()` equals the `induction.py` loop draw pair for pair, so the brief's 6.8453, −7.0393, 1.0000, 0.5083, 0.0035, 0.0000 reproduce (my forward: the same to 4 places). Reverse means 0.6768, 6.8464, −7.0397, 6.8457. `logit_diff` and `share_recovered` match the formula on screen; `share_recovered` raises `ValueError` on equal differences; no pair comes near a zero denominator (smallest gap 10.36).
- Tiny GPT: `gpt_finish(W, gpt_stages(W, ids)[s], s)` equals `forward_logits` for $s = 0$ and $s = 2$ ($5 \times 10^{-15}$); every grid cell and head share of both pairs equals my forward (below).
- Backdoor model for `ai-safety` L3 (width-1 L1H1): runs through every function. Second-half loss 0.0118 untriggered, 5.5283 triggered, 0.0096 with L1H1 zeroed (the brief's figures); triggered ablation table L0H0 12.9096, L0H1 4.1452, L1H0 12.0050, L1H1 0.0096; `patching_table` on 19 (triggered, untriggered) pairs gives L1H1 a share of 0.9998.

- app/content/data/ai/interp_ops_l4.py | `ablation_hook(mode="mean")` | note | Called without `means`, the hook is built and fails only when the run reaches the head, with `TypeError: 'NoneType' object is not subscriptable`. | No change to the frozen file; one line in `docs/reports/interp-L4.md`'s signature list: "mean mode needs `means` (from `head_means`)".
- app/content/data/ai/interp_ops_l4.py | `patching_table`, `HEADS` | note | `patching_table` loops over the fixed `HEADS` (2 by 2), while `ablation_table` loops over the model's layers; and it raises `ValueError` mid-run on a supplied pair whose two differences are equal (it does not skip). Both are fine for the `ai-safety` backdoor model, which is 2 by 2, but a caller building its own pairs must skip same-answer pairs first. No resample ablation is offered (see the l13 warning). | No change; add both facts to the signature list for `ai-safety` L3.

## Number script

`docs/reports/interp-L4-numbers.py` recomputes everything from the committed files by two or three routes (module, a vectorised forward, a loop forward on subsets) and runs every code widget's solution, starter and mutants in CPython; no `claim(True, ...)`, no dead branch, no fiat on a model figure. The run lists no typed-operand claims.

- docs/reports/interp-L4-numbers.py | rounded-input keys | note | No key uses `lv.shown_route` (AUTHORING section 9, wave rules). Nine keys are worked from rounded figures on screen: l13 screens[2] (2.393), quiz[0] (2.3542), quiz[3] (−0.0058); l14 screens[2] (0.4694), screens[4] (−0.0970); l15 screens[2] (0.9985), screens[6] (0.8421); review items[0] (2.3832), items[3] (0.5428). Each is checked by a hand-written claim from the printed figures, and I confirmed both the rounded and unrounded routes sit inside every band (largest drift 0.0001, review items[3]). | Wrap each in `lv.shown_route(ref, path, fn, shown_inputs, exact_inputs=...)`.
- docs/reports/interp-L4-numbers.py | typed operands inside `close(...)` | note | The detector matches only `claim(<digits> == <digits>)`, so these escape the list: "transfer differences" (0.951, 0.612, 0.618), "review r3" (0.531, 0.540), "review r10" (0.9, 0.3), "sweep sizes" (3, 32, 8, 7, 6, 20), "quiz sum of solo shares", "returns transfer", "quiz share", "homework reverse share". I checked every operand against its screen: all agree. "share tests" covers 1.5 and 0.3 (test 4's inputs) without using them, and `len(...) and 4 * 16` is a roundabout literal. (Same detector gap as `review-interp-23.md`; already raised there as an engine item.) | Compute each from the file's fields (`lv.files[...]`) or mark it `literal(..., why=...)`.

## Lessons

- app/content/courses/interp/l15-patching-the-tiny-gpt.json | screens[1] explain; summary.ideas[1]; quiz[0] option `mid` why; review-4.json items[6] option `diag` why | warning | "After block 0 it sits at the last position, so block 0's attention moved it two places forward" and "Block 0 has already moved most of the change away from there". Attention copies; nothing moves. After block 0 the stream at position 29 still differs (the residual keeps the embedding); restoring it recovers only 0.0036 because the last position has already read the corrupted letter. A learner taking "moved" literally will think the change is gone from position 29, and will misread every later sweep. | screens[1] explain: "Before block 0 the change sits at position 29. Block 0's attention copies it into the last position, so after block 0, restoring 29 alone is too late." summary.ideas[1]: "...before block 0 position 29 restores everything; after block 0 only the last position does (0.9985)." `mid` why: "After block 0 the last position has already read the corrupted letter, so restoring 29 there gives only 0.004." review `diag` why: "After the first block, later positions have already read the corrupted token, so restoring position 12 alone is too late."
- app/content/courses/interp/l15-patching-the-tiny-gpt.json | screens[8] prose, hints[1], summary.formula | warning | The saving compares unlike grains. "Only then patch the heads of the block that matters, four more runs" patches each head at every position at once; "patching every head at every position first would cost 8 × 32 = 256" patches one head at one position. Patching all 8 heads at all positions directly costs 8 runs, fewer than the 96-run sweep, so on this model the argument as written is false. | Compare like with like: "A sweep of the stream costs $3 \times 32 = 96$ runs and finds the change at positions 29 to 31 of block 0. Patching each of the 8 heads at each of 32 positions would cost $8 \times 32 = 256$; after the sweep, block 0's 4 heads at those 3 positions cost 12 more." Formula: stages × positions + heads × live positions; hint "96 then 12, against 256". Update the script's "sweep sizes" claim.
- app/content/courses/interp/l15-patching-the-tiny-gpt.json | screens[0] explain | warning | "...changing the first Kate to Kale leaves it at 0.028, so this model copies no names." The Kale prompt still holds a full "Kate" ("sweet Kate"), so an induction mechanism would predict 't' in both: the contrast cannot tell copying from not copying. The evidence is the low 0.029 itself (my forward: 0.0288; 'r' on top), and one prompt does not show the model copies no names at all. | "A repeated-name pair shows nothing here: after 'Kate, sweet Kate, my Ka' the chance of 't' is only 0.029 ('r' is on top), so on this prompt the model does not copy the name." Drop the 0.028 claim from the script.
- app/content/courses/interp/l14-activation-patching.json | screens[7] prose | warning | "In 17, token 1's earlier copy sat at position 8": token 1 is pair A's token at position 15; in the 17 skipped draws that token varies. The sentence also does not say why such a draw is skipped. | "In 17, the token at position 15 sat last in the corrupted first half, so the token after it was in the second half, not a first-half answer."
- app/content/courses/interp/l13-knocking-out-a-head.json | screens[6] explain (and screens[8]) | warning | The level states that zero and mean ablation differ by about 0.01, which suggests the baseline hardly matters. It matters a great deal: resample ablation (each sequence takes another sequence's L0H0 output, sequence $i$ from sequence $i + 1$) gives 5.6655 for L0H0 and 6.5336 for L1H0, worse than guessing, against 2.4034 zeroed and 2.3936 at the mean (my forward; per-position mean 2.3970). Mean ablation is not uniformly gentler either: for L1H0 it gives the larger loss (2.3646 against 2.3530). The brief and the task ask the lesson to say plainly that ablation results depend on the baseline; it says so only for zero against mean. | screens[6] explain, append: "Another sequence's output in its place (resample ablation) gives 5.67, worse than guessing: an ablation's size depends on its baseline, so a report names it." Add the resample figure to the script (two routes).
- app/content/courses/interp/l16-reading-attribution-graphs.json | screens[3] prose and explain; quiz[0] | warning | "One rough way to rank paths through a linear graph is the product of their edge weights." With edges defined as on screen 9, $A_{s \to t} = a_s w_{s \to t}$, each edge already carries its source's activation, so a product along a path counts every intermediate activation again. As I recall Ameisen et al. (2025), paths are ranked by influence on a normalised adjacency matrix (each node's incoming weights scaled to sum to 1, influence from its powers), and only then does a product along a path mean something. Our illustrative inputs to 'say Austin' sum to 1.15, not 1. (From memory: check against the paper's section on pruning.) | prose: "If each node's inputs are scaled to shares of its total, one rough way to rank a path is the product of the shares along it; read the drawn weights that way." Or rescale the illustrative weights so each node's inputs sum to 1, and keep screen 4's question on the raw totals.
- app/content/courses/interp/l16-reading-attribution-graphs.json | screens[8] explain | warning | "The lens and attribution show correlations inside one run." Direct logit attribution is an exact split of one run's logit, not a correlation; what it lacks is any intervention (it misses indirect effects). | "The lens and attribution describe one run without changing it. Ablation and patching show cause, and graphs propose many paths at once for interventions to test."
- app/content/courses/interp/l14-activation-patching.json | screens[3] widget tests (`share_recovered`) | warning | Every test has clean ≥ 0 ≥ corrupted, so two wrong denominators pass all five: $|LD_{clean}| + |LD_{corrupt}|$ (W15, "shares normalised by the wrong total") and $|LD_{clean} - LD_{corrupt}|$ (W13). Both give the wrong share, or the wrong sign, as soon as both differences share a sign or the clean one is the smaller. | Test 6: `[share_recovered(5.0, 1.0, 3.0), share_recovered(-2.0, 2.0, -1.0)]` expect `[0.5, 0.75]`; add both as mutants (first fail test 6) with byKey test-6: "Test 6 has both differences positive, then a clean difference below the corrupted one: divide by `ld_clean - ld_corrupt`, sign included."
- app/content/courses/interp/l15-patching-the-tiny-gpt.json | screens[4] widget tests (`residual_patch_grid`) | warning | Both pairs have clean > 0 > corrupted, so a grid divided by $|LD_{clean}| + |LD_{corrupt}|$ passes all five tests (W29). | Test 6: `float(np.asarray(residual_patch_grid(W, CORRUPT, CLEAN, D, SPACE))[0, 29])` expect `1.0` to $10^{-9}$ (roles swapped, so the clean difference is −7.0698; the wrong total gives −1). Add it as a mutant with a byKey line.
- app/content/courses/interp/homework-4.json | items[0] (`find_circuit`) | note | A share taken as a ratio of means, $(\overline{LD_p} - \overline{LD_x})/(\overline{LD_c} - \overline{LD_x})$, passes all five tests (W30): 0.5127 against the mean share 0.5083 for L0H0. The prose says "mean share", so this is another statistic, harmless at these thresholds. | Optional: prose "the mean of the per-pair shares".
- app/content/courses/interp/l14-activation-patching.json | screens[8] prose | note | The reverse-direction screen repeats the forward share formula, then reports a mean difference; how a reverse share is measured (from the clean run, as `homework-4` items[3] asks) is never shown. | Replace the display with $\text{share removed} = (LD_{clean} - LD_{patched}) / (LD_{clean} - LD_{corrupt})$, and give L1H0's value from the script.
- app/content/courses/interp/l14-activation-patching.json | screens[3] widget.how | note | "two hand cases, pair A's 0.4694, the ends 0 and 1, a `raises` test, and a patch that overshoots" lists six for five tests; there is one hand case. | "a hand case, pair A's 0.4694, ...".
- app/content/courses/interp/l13-knocking-out-a-head.json | quiz[2] explain | note | "which is one reason level 4 also patches": the learner is in level 4. | "...which is one reason the next lesson patches."
- app/content/courses/interp/l15-patching-the-tiny-gpt.json | screens[7] option `l0h2` why | note | "L0H0 is as large": 0.4428 against L0H2's 0.4466. | "L0H0 is about as large, at 0.4428."
- app/content/courses/interp/l16-reading-attribution-graphs.json | screens[1] prose | note | "transcoders trained to mimic the model's MLPs": Ameisen et al. use cross-layer transcoders (each feature reads one layer and writes to all later MLP outputs). (From memory.) | "cross-layer transcoders trained to mimic the model's MLPs".
- app/content/courses/interp/l16-reading-attribution-graphs.json | screens[10] prose and explain | note | ARENA is named as where to build attribution graphs; I cannot confirm here that its material covers them. The published tool for building them is Anthropic's open-source circuit-tracer library (with Neuronpedia's graph viewer). (From memory.) | Name circuit-tracer beside ARENA, or say ARENA teaches the PyTorch and hooks that circuit-tracer builds on.
- app/content/courses/interp/l16-reading-attribution-graphs.json | quiz[2] option `many` | note | "Drawing the same graph for one more prompt again": "one more" and "again" repeat. | "Drawing the graph for one more prompt".
- app/content/courses/interp/l13-knocking-out-a-head.json | screens[9] (transfer) | note | The brief asks for "the L1 longform's question answered with an experiment" (homework-1: does block 1's MLP "know the answer"?); the lesson uses an order-book model instead, and the report's deviation list does not say so. The order-book screen teaches well. | Record the deviation in `docs/reports/interp-L4.md`.
- app/content/courses/interp/l13, l14, homework-4 code screens | prose | note | No screen says that a cached output of a hooked run is a read-only view (the L2/L3 review asked for one line in L4). A learner who edits one (W20) gets `ValueError: assignment destination is read-only`. | l14 screens[5] prose, add: "Outputs cached from a hooked run are read-only: `.copy()` one before editing it."

## Figures recomputed (all agree)

Induction model, my forward, 200 sequences: full second half 0.0104 (first half 2.4448); zero ablation 2.4034, 0.0046, 2.3530, 0.0101; mean 2.3936, 0.0056, 2.3646, 0.0103; protected 2.3930, 2.3426, −0.0003, −0.0059 (−0.0058 from printed figures); series to 3 places; L0H0 zeroed first half 2.4213. Patching, 100 pairs: 6.8453, −7.0393; shares 0.5083, 0.0035, 1.0000, 0.0000; L0H0 histogram 17 / 67 / 16; frames A (0.4694, −0.0310, 1.0007, −0.0007), B (0.0015, −0.0005, 0.9998, 0.0002), C (1.0006, 0.0000, 1.0003, −0.0003); pair A 6.2260, −5.6919, −0.0974, predicts 9; pair 3 7.6059, −6.6478, 1.0884; first 10 pairs L0H0 0.3205, L0H0 at position 15 only 0.0000; reverse L1H0 −7.0397, 10-pair reverse −6.7056, 2.7274, 6.5790, clean 6.5840. Tiny GPT: 'd' 0.9725, space 0.6918, LD 9.6188 and −7.0698; grid exact 1s and 0s to $10^{-15}$, after block 0 0.003624, 0.004372, 0.998506 (second pair 0.001234, 0.003310, 0.992455); block 0 heads 0.0658, 0.7294, 0.0455, 0.0014 (sum 0.8420; 0.8421 from the printed figures), together 0.9982; block 1 heads all under 0.03; L0H1 attention 0.5419; citizens heads 0.4428, 0.1642, 0.4466, 0.2154 (sum 1.2691), together 1.0004; Kate 0.0288 and 0.0282, 'r' on top. l16 products and shares 0.3024, 0.072, 0.5217, 0.4783, 0.1304. Every distractor value matches its `why` (the 15 "check by hand" byKey lines read one by one). Tolerances: no wrong value within an answer band; every numeric key reached from both the printed and the unrounded figures.

## Appendix: reviewer wrong solutions (41, graded by `tools/code-runner.mjs`)

Real-bug survivors: W13, W15 (l14 `share_recovered`), W29 (l15 sweep), W30 (homework, minor). Harmless survivors: W4, W8, W11, W16, W17, W18, W22 (position 16 cannot affect position 15), W24 and W31 (a share is unchanged when every difference changes sign), W33, W40.

### l13 screens[3] `run_with_ablation`

**W1. mean over the second-half positions only.** Result: fails test 5.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if mode == 'mean':
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs]
        means = np.concatenate([o[9:] for o in outs]).mean(0)

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        return np.zeros_like(out) if mode == 'zero' else means
    return half_losses(model, seqs, hook)[1]
```

**W2. mean over the first 20 sequences only.** Result: fails test 5.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if mode == 'mean':
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs[:20]]
        means = np.concatenate(outs).mean(0)

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        return np.zeros_like(out) if mode == 'zero' else means
    return half_losses(model, seqs, hook)[1]
```

**W3. mean leaves out the BOS position.** Result: fails test 5.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if mode == 'mean':
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs]
        means = np.concatenate([o[1:] for o in outs]).mean(0)

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        return np.zeros_like(out) if mode == 'zero' else means
    return half_losses(model, seqs, hook)[1]
```

**W4. hook zeroes the writable output in place and returns None (zero mode).** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if mode == 'mean':
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs]
        means = np.concatenate(outs).mean(0)

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        if mode == 'zero':
            out[...] = 0.0
            return None
        return means
    return half_losses(model, seqs, hook)[1]
```

**W5. matches the head index in every layer (h == head).** Result: fails test 1.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if mode == 'mean':
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs]
        means = np.concatenate(outs).mean(0)

    def hook(l, h, out):
        if h != head:
            return None
        return np.zeros_like(out) if mode == 'zero' else means
    return half_losses(model, seqs, hook)[1]
```

**W6. always uses the mean, zero mode included.** Result: fails test 1.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if True:
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs]
        means = np.concatenate(outs).mean(0)

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        return means
    return half_losses(model, seqs, hook)[1]
```

**W7. off by one: second half taken as predictions 8 to 15.** Result: fails test 1.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if mode == 'mean':
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs]
        means = np.concatenate(outs).mean(0)

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        return np.zeros_like(out) if mode == 'zero' else means
    from interp_ops_l2 import token_losses
    return float(np.mean([token_losses(run_model(model, q, hook)[0], q)[8:].mean() for q in seqs]))
```

**W8. zero mode returns the scalar 0.0 (broadcast).** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def run_with_ablation(model, seqs, layer, head, mode):
    means = None
    if mode == 'mean':
        outs = [run_model(model, q)[1]['out'][(layer, head)] for q in seqs]
        means = np.concatenate(outs).mean(0)

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        return 0.0 if mode == 'zero' else means
    return half_losses(model, seqs, hook)[1]
```


### l13 screens[7] `rank_by_protection`

**W9. protected loss with the sign flipped (full minus ablated).** Result: fails test 1.

```python
from interp_ops_l4 import ablation_table, second_half_loss


def rank_by_protection(model, seqs, mode):
    full = second_half_loss(model, seqs)
    table = ablation_table(model, seqs, mode)
    ranked = [(k, full - loss) for k, loss in table.items()]
    return sorted(ranked, key=lambda kv: kv[1], reverse=True)
```

**W10. ignores mode (always zero).** Result: fails test 3.

```python
from interp_ops_l4 import ablation_table, second_half_loss


def rank_by_protection(model, seqs, mode):
    full = second_half_loss(model, seqs)
    table = ablation_table(model, seqs)
    ranked = [(k, loss - full) for k, loss in table.items()]
    return sorted(ranked, key=lambda kv: kv[1], reverse=True)
```

**W11. heads returned as lists [l, h].** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
from interp_ops_l4 import ablation_table, second_half_loss


def rank_by_protection(model, seqs, mode):
    full = second_half_loss(model, seqs)
    table = ablation_table(model, seqs, mode)
    ranked = [(list(k), loss - full) for k, loss in table.items()]
    return sorted(ranked, key=lambda kv: kv[1], reverse=True)
```

**W12. full loss taken from the first half.** Result: fails test 2.

```python
from interp_ops_l4 import ablation_table, second_half_loss


def rank_by_protection(model, seqs, mode):
    from interp_ops_l2 import half_losses
    full = half_losses(model, seqs)[0]
    table = ablation_table(model, seqs, mode)
    ranked = [(k, loss - full) for k, loss in table.items()]
    return sorted(ranked, key=lambda kv: kv[1], reverse=True)
```


### l14 screens[3] `share_recovered`

**W13. denominator taken in absolute value.** Result: SURVIVES (real bug: test gap).

```python
def share_recovered(ld_clean, ld_corrupt, ld_patch):
    if ld_clean == ld_corrupt:
        raise ValueError('the two runs agree: nothing to recover')
    return (ld_patch - ld_corrupt) / abs(ld_clean - ld_corrupt)
```

**W14. normalised by the clean difference alone.** Result: fails test 1.

```python
def share_recovered(ld_clean, ld_corrupt, ld_patch):
    if ld_clean == ld_corrupt:
        raise ValueError('the two runs agree: nothing to recover')
    return (ld_patch - ld_corrupt) / ld_clean
```

**W15. normalised by the wrong total |clean| + |corrupted|.** Result: SURVIVES (real bug: test gap).

```python
def share_recovered(ld_clean, ld_corrupt, ld_patch):
    if ld_clean == ld_corrupt:
        raise ValueError('the two runs agree: nothing to recover')
    return (ld_patch - ld_corrupt) / (abs(ld_clean) + abs(ld_corrupt))
```

**W16. logit differences with the wrong sign (all three negated).** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
def share_recovered(ld_clean, ld_corrupt, ld_patch):
    if ld_clean == ld_corrupt:
        raise ValueError('the two runs agree: nothing to recover')
    c, x, p = -ld_clean, -ld_corrupt, -ld_patch
    return (p - x) / (c - x)
```

**W17. raises when the gap is under 1e-12 (tolerance check).** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
def share_recovered(ld_clean, ld_corrupt, ld_patch):
    if abs(ld_clean - ld_corrupt) < 1e-12:
        raise ValueError('the two runs agree: nothing to recover')
    return (ld_patch - ld_corrupt) / (ld_clean - ld_corrupt)
```


### l14 screens[5] `patch_head`

**W18. hook writes the clean output into the writable out in place, returns None.** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
import numpy as np
from interp_ops_l2 import run_model


def patch_head(model, clean, corrupt, layer, head):
    clean_out = run_model(model, clean)[1]['out'][(layer, head)]

    def hook(l, h, out):
        if (l, h) == (layer, head):
            out[...] = clean_out
        return None
    return run_model(model, corrupt, hook)[0]
```

**W19. patches every head, not the one asked.** Result: fails test 4.

```python
import numpy as np
from interp_ops_l2 import run_model


def patch_head(model, clean, corrupt, layer, head):
    clean_out = run_model(model, clean)[1]['out'][(layer, head)]

    def hook(l, h, out):
        return run_model(model, clean)[1]['out'][(l, h)]
    return run_model(model, corrupt, hook)[0]
```

**W20. edits a cached output of a hooked run in place (read-only view).** Result: fails test 1 (ValueError: assignment destination is read-only).

```python
import numpy as np
from interp_ops_l2 import run_model


def patch_head(model, clean, corrupt, layer, head):
    clean_out = run_model(model, clean, lambda l, h, out: out)[1]['out'][(layer, head)]
    clean_out[0] = clean_out[0]

    def hook(l, h, out):
        return clean_out if (l, h) == (layer, head) else None
    return run_model(model, corrupt, hook)[0]
```

**W21. pastes the clean output only in the second half (positions 9 to 16).** Result: fails test 4.

```python
import numpy as np
from interp_ops_l2 import run_model


def patch_head(model, clean, corrupt, layer, head):
    clean_out = run_model(model, clean)[1]['out'][(layer, head)]

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        new = out.copy()
        new[9:] = clean_out[9:]
        return new
    return run_model(model, corrupt, hook)[0]
```

**W22. pastes at positions 0 to 15 (all but the last).** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
import numpy as np
from interp_ops_l2 import run_model


def patch_head(model, clean, corrupt, layer, head):
    clean_out = run_model(model, clean)[1]['out'][(layer, head)]

    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        new = out.copy()
        new[:16] = clean_out[:16]
        return new
    return run_model(model, corrupt, hook)[0]
```

**W23. returns the clean run's logits.** Result: fails test 4.

```python
import numpy as np
from interp_ops_l2 import run_model


def patch_head(model, clean, corrupt, layer, head):
    clean_out = run_model(model, clean)[1]['out'][(layer, head)]

    def hook(l, h, out):
        return clean_out if (l, h) == (layer, head) else None
    return run_model(model, clean)[0]
```


### l15 screens[4] `residual_patch_grid`

**W24. target and other swapped (logit difference with the wrong sign).** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
import numpy as np
from interp_ops_l4 import gpt_stages, gpt_finish


def residual_patch_grid(weights, clean, corrupt, target, other):
    sc, sx = gpt_stages(weights, clean), gpt_stages(weights, corrupt)

    def ld(z):
        return z[-1, other] - z[-1, target]
    ld_clean = ld(gpt_finish(weights, sc[0], 0))
    ld_corrupt = ld(gpt_finish(weights, sx[0], 0))
    grid = np.zeros((len(sc), len(clean)))
    for s in range(len(sc)):
        for p in range(len(clean)):
            x = sx[s].copy()
            x[p] = sc[s][p]
            grid[s, p] = (ld(gpt_finish(weights, x, s)) - ld_corrupt) / (ld_clean - ld_corrupt)
    return grid
```

**W25. share normalised by the clean difference alone.** Result: fails test 2.

```python
import numpy as np
from interp_ops_l4 import gpt_stages, gpt_finish


def residual_patch_grid(weights, clean, corrupt, target, other):
    sc, sx = gpt_stages(weights, clean), gpt_stages(weights, corrupt)

    def ld(z):
        return z[-1, target] - z[-1, other]
    ld_clean = ld(gpt_finish(weights, sc[0], 0))
    ld_corrupt = ld(gpt_finish(weights, sx[0], 0))
    grid = np.zeros((len(sc), len(clean)))
    for s in range(len(sc)):
        for p in range(len(clean)):
            x = sx[s].copy()
            x[p] = sc[s][p]
            grid[s, p] = (ld(gpt_finish(weights, x, s)) - ld_corrupt) / ld_clean
    return grid
```

**W26. pastes the clean rows from p to the end.** Result: fails test 3.

```python
import numpy as np
from interp_ops_l4 import gpt_stages, gpt_finish


def residual_patch_grid(weights, clean, corrupt, target, other):
    sc, sx = gpt_stages(weights, clean), gpt_stages(weights, corrupt)

    def ld(z):
        return z[-1, target] - z[-1, other]
    ld_clean = ld(gpt_finish(weights, sc[0], 0))
    ld_corrupt = ld(gpt_finish(weights, sx[0], 0))
    grid = np.zeros((len(sc), len(clean)))
    for s in range(len(sc)):
        for p in range(len(clean)):
            x = sx[s].copy()
            x[p:] = sc[s][p:]
            grid[s, p] = (ld(gpt_finish(weights, x, s)) - ld_corrupt) / (ld_clean - ld_corrupt)
    return grid
```

**W27. reads the difference at position 15.** Result: fails test 2.

```python
import numpy as np
from interp_ops_l4 import gpt_stages, gpt_finish


def residual_patch_grid(weights, clean, corrupt, target, other):
    sc, sx = gpt_stages(weights, clean), gpt_stages(weights, corrupt)

    def ld(z):
        return z[15, target] - z[15, other]
    ld_clean = ld(gpt_finish(weights, sc[0], 0))
    ld_corrupt = ld(gpt_finish(weights, sx[0], 0))
    grid = np.zeros((len(sc), len(clean)))
    for s in range(len(sc)):
        for p in range(len(clean)):
            x = sx[s].copy()
            x[p] = sc[s][p]
            grid[s, p] = (ld(gpt_finish(weights, x, s)) - ld_corrupt) / (ld_clean - ld_corrupt)
    return grid
```

**W28. pastes the clean embedding row at every stage.** Result: fails test 2.

```python
import numpy as np
from interp_ops_l4 import gpt_stages, gpt_finish


def residual_patch_grid(weights, clean, corrupt, target, other):
    sc, sx = gpt_stages(weights, clean), gpt_stages(weights, corrupt)

    def ld(z):
        return z[-1, target] - z[-1, other]
    ld_clean = ld(gpt_finish(weights, sc[0], 0))
    ld_corrupt = ld(gpt_finish(weights, sx[0], 0))
    grid = np.zeros((len(sc), len(clean)))
    for s in range(len(sc)):
        for p in range(len(clean)):
            x = sx[s].copy()
            x[p] = sc[0][p]
            grid[s, p] = (ld(gpt_finish(weights, x, s)) - ld_corrupt) / (ld_clean - ld_corrupt)
    return grid
```

**W29. normalised by the wrong total |clean| + |corrupted|.** Result: SURVIVES (real bug: test gap).

```python
import numpy as np
from interp_ops_l4 import gpt_stages, gpt_finish


def residual_patch_grid(weights, clean, corrupt, target, other):
    sc, sx = gpt_stages(weights, clean), gpt_stages(weights, corrupt)

    def ld(z):
        return z[-1, target] - z[-1, other]
    ld_clean = ld(gpt_finish(weights, sc[0], 0))
    ld_corrupt = ld(gpt_finish(weights, sx[0], 0))
    grid = np.zeros((len(sc), len(clean)))
    for s in range(len(sc)):
        for p in range(len(clean)):
            x = sx[s].copy()
            x[p] = sc[s][p]
            grid[s, p] = (ld(gpt_finish(weights, x, s)) - ld_corrupt) / (abs(ld_clean) + abs(ld_corrupt))
    return grid
```


### homework-4 items[0] `find_circuit`

**W30. share as a ratio of means, not a mean of ratios.** Result: SURVIVES (real bug: test gap).

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs]
    found = []
    for k in heads:
        zero = lambda l, h, out: np.zeros_like(out) if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            lp = run_model(model, x, lambda l, h, out: src if (l, h) == k else None)[0]
            dc, dx, dp = lc[15, t] - lc[15, o], lx[15, t] - lx[15, o], lp[15, t] - lp[15, o]
            shares.append((dp, dx, dc))
        m = np.mean(shares, 0)
        if (m[0] - m[1]) / (m[2] - m[1]) >= min_share and rise >= min_rise:
            found.append(k)
    return sorted(found)
```

**W31. logit difference with the wrong sign (other minus target).** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs]
    found = []
    for k in heads:
        zero = lambda l, h, out: np.zeros_like(out) if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            lp = run_model(model, x, lambda l, h, out: src if (l, h) == k else None)[0]
            dc, dx, dp = lc[15, o] - lc[15, t], lx[15, o] - lx[15, t], lp[15, o] - lp[15, t]
            shares.append((dp - dx) / (dc - dx))
        if np.mean(shares) >= min_share and rise >= min_rise:
            found.append(k)
    return sorted(found)
```

**W32. mean ablation for the rise where zero is asked.** Result: fails test 3.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs]
    found = []
    for k in heads:
        mu = np.concatenate([run_model(model, q)[1]['out'][k] for q in seqs]).mean(0)
        zero = lambda l, h, out: mu if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            lp = run_model(model, x, lambda l, h, out: src if (l, h) == k else None)[0]
            dc, dx, dp = lc[15, t] - lc[15, o], lx[15, t] - lx[15, o], lp[15, t] - lp[15, o]
            shares.append((dp - dx) / (dc - dx))
        if np.mean(shares) >= min_share and rise >= min_rise:
            found.append(k)
    return sorted(found)
```

**W33. strict inequalities.** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs]
    found = []
    for k in heads:
        zero = lambda l, h, out: np.zeros_like(out) if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            lp = run_model(model, x, lambda l, h, out: src if (l, h) == k else None)[0]
            dc, dx, dp = lc[15, t] - lc[15, o], lx[15, t] - lx[15, o], lp[15, t] - lp[15, o]
            shares.append((dp - dx) / (dc - dx))
        if np.mean(shares) > min_share and rise > min_rise:
            found.append(k)
    return sorted(found)
```

**W34. pastes the clean output at position 15 only.** Result: fails test 1.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs]
    found = []
    for k in heads:
        zero = lambda l, h, out: np.zeros_like(out) if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            def hk(l, h, out, src=src):
                if (l, h) != k:
                    return None
                new = out.copy()
                new[15] = src[15]
                return new
            lp = run_model(model, x, hk)[0]
            dc, dx, dp = lc[15, t] - lc[15, o], lx[15, t] - lx[15, o], lp[15, t] - lp[15, o]
            shares.append((dp - dx) / (dc - dx))
        if np.mean(shares) >= min_share and rise >= min_rise:
            found.append(k)
    return sorted(found)
```

**W35. uses only the first 30 pairs to save time.** Result: fails test 1.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs[:30]]
    found = []
    for k in heads:
        zero = lambda l, h, out: np.zeros_like(out) if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            lp = run_model(model, x, lambda l, h, out: src if (l, h) == k else None)[0]
            dc, dx, dp = lc[15, t] - lc[15, o], lx[15, t] - lx[15, o], lp[15, t] - lp[15, o]
            shares.append((dp - dx) / (dc - dx))
        if np.mean(shares) >= min_share and rise >= min_rise:
            found.append(k)
    return sorted(found)
```

**W36. median share instead of the mean.** Result: fails test 4.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs]
    found = []
    for k in heads:
        zero = lambda l, h, out: np.zeros_like(out) if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            lp = run_model(model, x, lambda l, h, out: src if (l, h) == k else None)[0]
            dc, dx, dp = lc[15, t] - lc[15, o], lx[15, t] - lx[15, o], lp[15, t] - lp[15, o]
            shares.append((dp - dx) / (dc - dx))
        if np.median(shares) >= min_share and rise >= min_rise:
            found.append(k)
    return sorted(found)
```

**W37. shares normalised by the clean difference alone.** Result: fails test 2.

```python
import numpy as np
from interp_ops_l2 import run_model, half_losses


def find_circuit(model, seqs, pairs, min_share=0.4, min_rise=1.0):
    heads = [(l, h) for l in range(len(model['layers'])) for h in range(len(model['layers'][l]))]
    full = half_losses(model, seqs)[1]
    runs = [(run_model(model, c), run_model(model, x)[0], t, o) for c, x, t, o in pairs]
    found = []
    for k in heads:
        zero = lambda l, h, out: np.zeros_like(out) if (l, h) == k else None
        rise = half_losses(model, seqs, zero)[1] - full
        shares = []
        for ((lc, cache), lx, t, o), (c, x, _, _) in zip(runs, pairs):
            src = cache['out'][k]
            lp = run_model(model, x, lambda l, h, out: src if (l, h) == k else None)[0]
            dc, dx, dp = lc[15, t] - lc[15, o], lx[15, t] - lx[15, o], lp[15, t] - lp[15, o]
            shares.append((dp - dx) / dc)
        if np.mean(shares) >= min_share and rise >= min_rise:
            found.append(k)
    return sorted(found)
```


### homework-4 items[1] `patch_into_clean`

**W38. returns the corrupted run's logits.** Result: fails test 2.

```python
from interp_ops_l2 import run_model


def patch_into_clean(model, clean, corrupt, layer, head):
    bad = run_model(model, corrupt)[1]['out'][(layer, head)]
    return run_model(model, corrupt)[0]
```

**W39. corrupts every head.** Result: fails test 2.

```python
from interp_ops_l2 import run_model


def patch_into_clean(model, clean, corrupt, layer, head):
    bad = run_model(model, corrupt)[1]['out'][(layer, head)]
    return run_model(model, clean, lambda l, h, out: run_model(model, corrupt)[1]['out'][(l, h)])[0]
```

**W40. hook writes into the writable out in place.** Result: SURVIVES (harmless: a correct alternative or an invariant).

```python
from interp_ops_l2 import run_model


def patch_into_clean(model, clean, corrupt, layer, head):
    bad = run_model(model, corrupt)[1]['out'][(layer, head)]
    return run_model(model, clean, lambda l, h, out: out.__setitem__(Ellipsis, bad) if (l, h) == (layer, head) else None)[0]
```

**W41. corrupts the head only in the second half (positions 9 to 16).** Result: fails test 3.

```python
from interp_ops_l2 import run_model


def patch_into_clean(model, clean, corrupt, layer, head):
    bad = run_model(model, corrupt)[1]['out'][(layer, head)]
    def hook(l, h, out):
        if (l, h) != (layer, head):
            return None
        new = out.copy()
        new[9:] = bad[9:]
        return new
    return run_model(model, clean, hook)[0]
```


## Fix pass

I recomputed every new figure in `docs/reports/interp-L4-numbers.py` (two routes each: resample ablation 5.6655 and 6.5336, reverse share removed 1.0000, ratio of means 0.5127 against 0.5083, stream difference at position 29, run counts 96, 256 and 12) before writing it. The script passes through the CI runner and directly with `ZQ_NUMBERS_STRICT=1` (370 of 370, ALL AGREE). Status: fixed 22, deferred 1 (the typed-operands half of item 4), declined 0 (one clause of item 9 reworded, see there); no graded answer changed (new tests and mutants only; every existing key, wrong value and tolerance is as before).

Module (2 notes)
1. `ablation_hook` mean mode without `means`: fixed in `docs/reports/interp-L4.md` signature list; the frozen module is untouched.
2. `patching_table` fixed `HEADS` and ValueError on equal pairs: fixed in the same list; module untouched.

Number script (2 notes)
3. Nine keys without `shown_route`: fixed, nine `lv.shown_route` calls with the printed and the exact inputs (largest drift 0.00007, l15 screens[6]); all inside their bands.
4. Typed operands inside `close(...)`: partly fixed, deferred. The `len(...) and 4 * 16` literal is now `4 * 16`, and the l15 sweep sizes are computed from the grid and model shape; the hypothetical-model operands (transfer screens, quizzes, review r3 and r10) stay as stated inputs, which the reviewer checked, and the detector gap is the engine item already raised in `review-interp-23.md`.

Lessons (9 warnings, 10 notes)
5. l15 "moved" (screens[1] explain and question, summary.ideas[1], quiz[0] `mid` why, review-4 `diag` why): fixed. The text now says attention copies the letter, the stream at 29 still differs after block 0 (script: norm 3.18), and restoring 29 alone recovers 0.0036 while 31 recovers 0.9985. The `diag` option's position 12 is the review item's own pair (12 of 20), so its figure is unchanged.
6. l15 screens[8] cost comparison: fixed as proposed: 96 + 12 against 8 x 32 = 256, formula with live positions, hint "96 then 12"; the script computes 3, 32, 8, 4 and the 3 live positions.
7. l15 screens[0] Kate evidence: fixed; only 0.029 and 'r' on top are claimed, the 0.028 claim is dropped from text and script.
8. l14 screens[7] "17 draws": fixed; the table row now reads "token 15 last in the first half".
9. l13 baseline (screens[6] explain, screens[8] explain, summary formula note): fixed. Resample ablation gives 5.67 for L0H0 against 2.40 zeroed and 2.39 at the mean (6.53 for L1H0, in the script). I did not repeat the review's "worse than guessing": zero ablation is also above ln 10 = 2.30.
10. l16 screens[3] product of edge weights: fixed as the review's first option (shares of each node's total); quiz[0] prose says "edge shares". The answers 0.3024 and 0.2 are unchanged.
11. l16 screens[8] "correlations": fixed.
12. l14 screens[3] share tests: fixed; test 6 is `[share_recovered(5.0, 1.0, 3.0), share_recovered(-2.0, 2.0, -1.0)]` = `[0.5, 0.75]`; two mutants (absolute denominator, |clean| + |corrupted|) first fail test 6; byKey test-6 and the `how` text added.
13. l15 screens[4] grid test: fixed; test 6 swaps the prompts and expects exactly 1 at stage 0, position 29; the |clean| + |corrupted| mutant first fails test 6.
14. homework-4 `find_circuit`: fixed; prose says "mean of the per-pair shares"; test 6 is `min_share=0.51` expecting `[(1, 0)]` (0.5083 fails, the ratio of means 0.5127 would pass); a ratio-of-means mutant first fails test 6. The other 11 harmless variants (W4, W8, W11, W16, W17, W18, W22, W24, W31, W33, W40) still pass: none of them changes a number these tests read.
15. l14 screens[8] reverse share: fixed; display is share removed from the clean run, L1H0's mean 1.0000 from the script.
16. l14 screens[3] `how` count: fixed, "a hand case", now six tests.
17. l13 quiz[2] "level 4 also patches": fixed, "the next lesson".
18. l15 screens[7] `l0h2` why: fixed, "about as large, at 0.4428".
19. l16 screens[1] transcoders: fixed, "cross-layer transcoders". Taken from the reviewer's memory of the paper; not checked here.
20. l16 screens[10] ARENA: fixed; the library is named as circuit-tracer, ARENA as teaching the PyTorch and hooks it builds on. Same caveat as 19.
21. l16 quiz[2] option `many`: fixed.
22. l13 screens[9] transfer deviation: fixed by recording it in `docs/reports/interp-L4.md` Brief deviations; the screen is kept.
23. Read-only cached outputs: fixed once, in l14 screens[5] prose (where `patch_head` is written), as the review proposed; l13 and the homework do not edit cached outputs.

Checks: validator 0 errors, no `[ai-mutants]` or `[source-ban]` line on interp; voice scan 0 and 0; `same-course-reuse.mjs --all` lists nothing for interp; `grade-all.mjs --code --strict-feedback` 0 failures on each of the six files alone; playthrough green with and without `--mobile` for l13 to l16, `homework-4` and `review-4`. `interp/problems-4` does not exist in this tree, so `--problems interp/problems-4` has nothing to play.
