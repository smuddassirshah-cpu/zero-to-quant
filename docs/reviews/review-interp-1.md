# interp level 1 (The residual stream and the logit lens): second-reader findings

Scope: `app/content/courses/interp/` l1 to l4, `review-1.json`, `homework-1.json`; `app/content/data/ai/interp_ops_l1.py`; `docs/reports/interp-L1-numbers.py`; at `db246a91`. Context read: `docs/briefs/interp.md` Level 1, `docs/reports/interp-L1.md`, `docs/reviews/review-gpt-24.md` (the four `gpt` module notes), `docs/briefs/ai-strand-interfaces.md` ("Attention ops"), `docs/briefs/ai-wave-rules.md`, `docs/AUTHORING.md` section 9.
Method, no browser: (1) module: my own base64 weight reader and my own forward pass (heads one at a time, explicit causal mask, no `gpt_ops_l2`) on the shipped two-block weights, against every function of `interp_ops_l1.py` on the 62 held-out windows; the stream after each attention and each block, the lens with and without the final norm, per-part writes and per-position contributions; SHA-256 of both modules; every widget's `data` map and imports read. No function has a backward pass, so there is nothing to gradient-check. (2) The number script through `run-number-scripts.mjs --only interp-L1` (1 of 1 passed, 5 s) and directly with default threads and `ZQ_NUMBERS_STRICT=1` (226 of 226, exit 0, 0 uncovered, 13 literals), then read line by line. (3) `grade-all.mjs --file <path> --code --strict-feedback --local-cdn <pkgs>` on each of the six files alone (0 failures each; 10 Python widgets); 48 wrong solutions of my own plus 2 correct alternatives, graded by `tools/code-runner.mjs` (the page's harness, local Pyodide 0.27.7, the page's limits) through a scratch harness, and cross-checked in CPython with the number script's judge (same first failing test for all 50); solution times under the same runner; `same-course-reuse.mjs --all` (no interp error); validator (0 errors); voice scan (0 and 0). (4) Every on-screen tiny-GPT figure recomputed by my own forward pass (write norms, the c5 table, the BUCKI, BUCKINGHA and `As i` lens tables with their top-2 characters, the zero-ablation falls, the 14 contributions and the bias term, the means, spread and share above 0); every hand case and distractor recomputed from its `why`; claims read against nostalgebraist (2020), Elhage et al. (2021) and Belrose et al. (2023).
Format: `path | screen/item | severity | what is wrong | fix`. Severity: error = wrong number, false claim or wrong grading; warning = weak explanation, teaching issue or a test gap that lets a taught bug pass; note = style, script or minor wording.

Counts: 4 errors, 6 warnings, 10 notes. No module error. Reviewer wrong solutions: 5 of 48 survive (4 real bugs, 1 harmless tie probe).

## Module: `interp_ops_l1.py` v1.0

Verdict: correct; nothing to change in the file.

- Forward and stream: `gpt_ops_l2.forward_cache` agrees with my loop forward to $1.0 \times 10^{-14}$ on every stage (`x0`, `h0.mid`, `h0.post`, `h1.mid`, `h1.post`) and $4.1 \times 10^{-14}$ on the logits. `stream_parts` returns the 14 names in the documented order; each part equals my own write to $9.8 \times 10^{-15}$ and the parts add to `h1.post` to $9.8 \times 10^{-15}$. `split_head_writes` sums to `z @ W_O` to $1.8 \times 10^{-15}$ on a random 3-head case, with shapes `(..., d_model)`.
- Lens: `lens_logits` with the final norm equals $\text{LN}_f(x) W_U + b_U$ exactly (difference 0.0) at all five stages, and equals the model's logits on `h1.post`; with `ln_gain=None` it equals $x W_U + b_U$ exactly. `final_scale` equals $\sqrt{\text{var} + 10^{-5}}$ with shape `(..., 1)`. `lens_curve` gives 0.10272, 0.28152, 0.35502 (my route the same to every digit). Without the norm: 0.0232, 0.1054, 0.1575. Mean stream length 1.239, 3.681, 6.202.
- Attribution: `direct_attribution` equals my centred, frozen-scale contributions to $2.8 \times 10^{-14}$ at every position of every fifth window; my contributions plus the bias term give the logit difference to $7.1 \times 10^{-15}$. `gamma=None` gives the plain dot product (the hand case $-2, 1, 1$ against $(-2, 1, 1)$ as a check).
- `held_out` equals my own cut of the last 2,000 characters (62 windows, 1,984 predictions). No exact ties anywhere: the smallest gap between the top two lens logits is $7.9 \times 10^{-5}$, so every argmax and every runner-up is stable.
- The four `gpt` notes of `review-gpt-24.md`: level 1 calls neither `eval_loss` nor `bigram_loss` nor `sample_text`; `forward_cache` is used only unmasked; the zero-ablation figures are computed in the number script by its own forward (route A zeroes the head's slice of `z`, route B its rows of `proj_w`), not by a widget.
- Imports: the module imports NumPy and `gpt_ops_l2` only. No widget star-imports `autograd` or imports `softmax` by name; each prelude defines its own `_sm` or inline softmax on an unmasked logit row. "Attention ops" is followed.
- Byte identity: SHA-256 `interp_ops_l1.py` 4ec8d00d0ef4, `gpt_ops_l2.py` d6477cfcc475 (unchanged since `be0256ff`, as in `review-gpt-24.md`). Every widget ships them by path through `data`, and the number script asserts byte identity for each.

- app/content/data/ai/interp_ops_l1.py | file name | note | The brief names one appended file, `interp_ops.py`; the author followed the interfaces doc's per-level modules (`interp_ops_l1.py`), which is binding. The level 2 and 3 agents now writing must import `interp_ops_l1` and add `interp_ops_l2.py` and so on, not append. | One line in `docs/briefs/interp.md` ("Shared code files") naming the per-level files.

## Lessons

- app/content/courses/interp/l1-the-stream-as-a-sum.json | screens[9] (numeric, answer 12; accept, hints[2], feedback.correct, byKey.all, explain) | error | Wrong answer key. Block 1's MLP reads every term written before it: tok and pos, block 0's six terms, and block 1's four heads and bias, which is $2 + 6 + 4 + 1 = 13$ (13 of 14, all but itself; `NAMES.index('L1.mlp')` is 13). The screen states "$2 + 6 + 5 = 12$" three times, and $2 + 6 + 5 = 13$. A learner who answers 13 is marked wrong. | `answer` 13, `accept` "13: every term written before it"; feedback.correct "13: $2 + 6 + 5$."; byKey.all "...: $2 + 6 + 5 = 13$."; explain "...: $2 + 6 + 5 = 13$."; add `wrong` 12 `nobias` with byKey "You left out block 1's attention bias. It is written before the MLP reads the stream." Replace the script's claim (see Number script).
- app/content/courses/interp/l4-lens-on-the-tiny-gpt.json | screens[6] options[0] (correct) and explain; screens[5] explain; review-1.json items[7] options[0] (correct); homework-1.json items[5] model | error | "On average it slightly opposes the answer" is taught as the fair reading of block 1's MLP's mean of $-0.082$. That mean is largely an artefact of the measure. The runner-up is picked from the final logits, which this MLP helped set, so where the model is wrong (1,040 of 1,984 positions) the "rival" is the MLP's own top pick. Split by outcome, its mean is $+0.382$ where the model is right (944) and $-0.503$ where it is wrong; against a rival fixed before block 1 (the best other character on the lens after block 0) its mean is $+0.989$, the largest of the 14; against the mean of all logits it is $+1.858$. l2 already shows the same MLP lifting the mean chance of the true character from 0.290 to 0.355. So the level teaches two contradictory verdicts. | l4 screens[6] correct option: "One position is not the rule: on average it is near zero on this measure, with a wide spread." Add to its explain: "The runner-up comes from the final logits, so where the model is wrong a part that set the final guess scores below zero: 0.382 where it is right, -0.503 where it is wrong." Same wording for review items[7] options[0] and feedback.correct. Model answer: "has a mean of -0.082 against the best rival, 0.382 where the model is right and -0.503 where it is wrong, with a spread of 1.38". l4 screens[5] explain: add "Where the model is wrong the runner-up is its own top guess, so these means mix two kinds of position." Cover 0.382 and -0.503 in the script.
- app/content/courses/interp/review-1.json | items[4] (r5) question; l2-the-logit-lens.json screens[6] options[2].why and byKey.late | error | "Why is the gap largest after the embedding?" The item's own numbers say otherwise: the gaps are $0.103 - 0.023 = 0.080$, $0.282 - 0.105 = 0.177$ and $0.355 - 0.158 = 0.197$, so the gap is smallest after the embedding. It is largest only as a ratio (4.4, 2.7 and 2.25 times). l2's "the early stream is the shortest, so it is the one the missing norm hurts most" has the same slip. | r5 question: "Why does leaving out the norm cut the embedding's reading by the largest factor, from 0.103 to 0.023?" l2 why and byKey: "...hurts most in proportion: 0.103 falls to 0.023, over four times lower." Cover the ratios in the script.
- app/content/courses/interp/l1-the-stream-as-a-sum.json | screens[1] options[1].why, options[3].why, byKey.tok, byKey.pos | error | Two whys are false in the views the learner slides through. "Both MLPs write more than twice that": after BUCKINGHA block 0's MLP writes 1.682 against the token's 1.051 (1.6 times). "The position embedding is the shortest write but one": it is the 6th shortest at BUCKI (0.528; L1H1 0.208, L1.bias 0.223, L0.bias 0.273, L1H3 0.375, L0H2 0.415 are shorter), 5th at BUCKINGHA and 7th on the mean. | options[1].why "The token embedding is about 1.1 long. In every view block 1's MLP writes more than twice that." byKey.tok "...under half of block 1's MLP write." options[3].why and byKey.pos "The position embedding is about 0.5 long, under a fifth of block 1's MLP write in every view." (0.136, 0.157, 0.143.)
- app/content/courses/interp/l1-the-stream-as-a-sum.json | quiz[2] options[1].why | warning | "You used head 2's output with column 1" gives $3 \times (2, 0) = (6, 0)$, not the option $(2, 0)$. $(2, 0)$ is head 1's output 1 times column 1. | "You took column 1 of $\mathbf W_O$ with head 1's output. Head 2 owns row 2."
- app/content/courses/interp/l2-the-logit-lens.json | quiz[0] options[3].why | warning | "You used row 1 for the second entry" gives $2 \times (1, -1) = (2, -2)$, not $(-2, 2)$. $(-2, 2)$ is the stream dotted with each row of $\mathbf W_U$, that is $\mathbf W_U$ used transposed, the slip the lens code screen also guards. | "You dotted the stream with the rows of $\mathbf W_U$. Each token's logit uses its column."
- app/content/courses/interp/l3-direct-logit-attribution.json | screens[7] explain | warning | "Zeroing it moves the difference by only -0.06, as later parts compensate." For L1H0 the only later part is block 1's MLP, and zeroing a head also changes the final norm's divisor, which direct attribution holds frozen. The screen asserts a mechanism it has not measured. | "L1H0 shows the reverse: direct -0.82, but zeroing it moves the difference by only -0.06. Removing a write also changes block 1's MLP and the final norm's divisor, which direct attribution holds fixed. Direct attribution is a reading; level 4 intervenes."
- app/content/courses/interp/l1 to l4 | whole level | warning | No screen says what a two-block, 32-wide character model can and cannot show (see the section below). The lessons draw "the work happens in block 1" and "block 0's MLP adds most" from three lens readings and one held-out page, and the l2 generalise screen mentions the tuned lens without saying why it exists. | l2 screens[8] prose, after the formula: "This model has two blocks, so its lens has three readings. In deep models the logit lens can mislead in early layers, which is why the tuned lens exists." l4 screens[9]: "These figures describe one tiny model on one page of text; a larger model can behave differently."
- app/content/courses/interp/homework-1.json | items[5] model, "What it shows" | note | The model answer takes the step before the MLP as "after block 0" (0.1402 to 0.8534). The reading straight before block 1's MLP is after block 1's attention: 0.1313 at BUCKINGHA (l2 screens[1], BUCKINGHA frame). That is the cleaner evidence for "inside the MLP". | "...0.1313 after block 1's attention and 0.8534 after its MLP, so the readable answer appears inside the MLP."
- app/content/courses/interp/l4-lens-on-the-tiny-gpt.json | screens[2] explain | note | "Block 1 settles 43.2% of the final guesses on its own": the lens first agrees after block 1 at those positions, but block 1 reads everything block 0 wrote. | "At 43.2% of positions the final guess is readable only after block 1."
- app/content/courses/interp/l4-lens-on-the-tiny-gpt.json | screens[8] prose and explain | note | "1040" without a comma beside "1,984". | "1,040" in both.
- app/content/courses/interp/l1-the-stream-as-a-sum.json | screens[9] prose | note | "This is the paths view of Elhage et al. (2021)": the displayed sum is their residual stream decomposition. Their path expansion multiplies out attention-only layers with the patterns held fixed, which the MLPs and layer norms here do not allow. | "Elhage et al. (2021) call this the residual stream view; they then expand it into paths through the heads."
- app/content/courses/interp/review-1.json | items[1] (r2) feedback.correct and explain | note | Rows of $\mathbf W_O$ are counted from 0 ("rows 2 and 3") while the entries of $\mathbf z$ are counted from 1 ("$z_3 = 2$ and $z_4 = 1$") in the same sentence. | "Rows 2 and 3, matching head 2's slice $(2, 1)$."
- app/content/courses/interp/l4-lens-on-the-tiny-gpt.json | screens[7] solution | note | `cache[f'h{len(names) // 6 - 1}.post']` finds the last block only because each block has 4 heads (6 terms); with another head count it reads the wrong block, and learners see this solution. | `cache[[k for k in cache if k.endswith('.post')][-1]]`, as the homework solution does.

## Code widgets: tests and surviving wrong solutions

- app/content/courses/interp/l1-the-stream-as-a-sum.json | screens[5] `stream_parts` tests | warning | No test checks that a named head part is that head's write. Three wrong solutions pass all 5 tests: an interleaved split (`z[..., h::4] @ W_O[h::4]`), the heads in reverse order, and every head given a quarter of the attention write (appendix, `stream_parts` items 1, 5 and 6). Each mislabels every head while the sum stays exact, and per-head labels are what l3 and l4 attribute to. | Add test 6: `bool(np.allclose(stream_parts(W, X, C)[1][4], C['h0.z'][..., 16:24] @ W['h0.proj_w'][16:24], rtol=0, atol=1e-12))`, expect `True`; add the reversed-heads source as a mutant on test 6 and `byKey["test-6"]`: "Test 6 checks L0H2 against its own slice of `h0.z` times rows 16 to 23 of `h0.proj_w`."
- app/content/courses/interp/l2-the-logit-lens.json | screens[4] `lens_logits` tests | note | A `lens_logits` whose no-norm branch returns `resid @ W_U` without `b_U` passes all 4 tests (appendix, `lens_logits` item 3): test 1 uses the default `b_U = 0`. | Add a test `lens_logits(H3[2:], None, None, WU3, np.array([1., 0., 0.])).tolist()`, expect `[[0.0, 2.0, 1.0]]`, with that source as a mutant and a `byKey` line.

The other 43 wrong solutions fail a test, each with a `byKey` line where a recorded mutant reaches it. The taught bugs are all caught: the lens without the final norm (`lens_curve`, `first_layer_agreeing`, `layer_report`), the norm applied where the lesson has none (`lens_logits`, `direct_attribution`), the stream read after attention instead of after the block, the block's write read instead of the stream, `W_U` read by rows, a per-part divisor, a divisor from the wrong stage or position, ties broken by list order or reverse name, readings numbered from 1, and positions dropped. A tie-break to the last index survives in `first_layer_agreeing` and is harmless here, since no two top logits tie.

## What a 32-wide, two-block model shows and cannot

It shows exactly, at any size: the stream is a sum of 14 named writes; attention's write splits into one write per head; with the final norm's divisor frozen, a logit difference splits exactly into one contribution per part plus a bias term. It also shows, on real text, that a lens reading needs the final norm, that one striking position differs from the mean, and that direct and total effects differ (L0H2: $-0.21$ direct, a fall of 2.05 when zeroed). It cannot show how a prediction is refined over many layers (the lens has three readings, five with the attention stages), the early-layer lens failures in deep models that motivated the tuned lens (Belrose et al. 2023), or whether "block 0's MLP adds most" holds anywhere else. Its averages mix two regimes, since the model is right at only 47.6% of positions, and a 32-wide stream changes scale a lot (final-norm divisor 0.22 after the embedding, 1.10 at the end), which is why the lens and the raw head differ so much. The lessons should say the first part plainly (warning above).

## Number script (`docs/reports/interp-L1-numbers.py`)

It recomputes the tiny-GPT figures two ways (vectorised through `gpt_ops_l2` and `interp_ops_l1`, and a per-position, per-head loop with its own layer norm), runs every code widget with the page's judge, and asserts byte identity. Every figure I recomputed matches it.

- docs/reports/interp-L1-numbers.py | claim '14 terms; block 1 MLP reads 12' | warning | `2 + 6 + 4 + 1 == 13 and 2 + 6 + 5 - 1 == 12` with `covers=[14, 12]` is coverage by arithmetic on constants, not from the model; the `- 1` is what lets the wrong 12 in l1 screens[9] pass strict coverage. | `NAMES.index('L1.mlp') == 13`, covering 13, after the content fix.
- docs/reports/interp-L1-numbers.py | claims 'hand differences', 'softmax items', 'quiz dot -4' | note | `covers` lists values the claim never computes: 1.6, 1.3, $-1.25$ (hand differences), 0.75 and $1/3$ (softmax items), $-3$ (quiz dot). Each is right (checked by hand), but the slip values are covered by fiat, and no wrong value is checked with `lv.slip`, as the wave rules ask ("check it in the number script"). | Compute each in its claim (`5.2 - 3.9 + 0.3`, `5.2 - 3.9`, `-1 / 0.8`, `3 / 4`, `1 + (-4)`) or use `lv.slip`.
- docs/reports/interp-L1-numbers.py | claim 'L1H3 near zero at the edge position'; `rawMb` | note | The first half of the claim compares `NORMS[...] / NORMS[11].mean()` with the same quotient (always true); `rawMb = att_b(0, 10, Mi, Mi)[0]` is computed and never used. | Drop the tautology and the dead line.

## Margins

Solution case times under the app's runner (node, Pyodide 0.27.7) against the page's limits: the thinnest are l4 screens[7] test 1 (296 ms of 35 s, 118x) and homework items[0] test 5 (246 ms of 35 s, 142x); every other case is above 580x. Threshold: `layer_report` on the training slice ends at 0.3944 against the test's 0.38 and rises 0.108, 0.310, 0.394 (deterministic weights, so the 3.6% headroom is ample). Tolerances: every relative $10^{-6}$ and absolute $10^{-9}$ test passes in both Pyodide and CPython; one numeric widget to watch is l4 screens[2], answer 0.432 $\pm$ 0.0005 for $858 / 1984 = 0.43246$.

## Automated checks (no finding)

`grade-all --code --strict-feedback`, each file alone: 0 failures (l1 13 widgets, l2 12, l3 12, l4 12, review 8, homework 2 plus 2 Python). `same-course-reuse.mjs --all`: no interp error. Validator: 0 errors. Voice: 0 sentences over 35 words, 0 explanations over three sentences, no em-dash, no exclamation mark, no American spelling. Every on-screen tiny-GPT figure matches my own forward pass to the printed digits, including the top-2 characters of the three lens tables, the zero-ablation falls (0.550, 2.048, 1.472, $-0.063$) and the mean frozen difference 0.1251.

## Appendix: reviewer wrong solutions

Each source is the widget's own solution with the edit named, run whole. Each was graded by `tools/code-runner.mjs` (the page's harness, local Pyodide 0.27.7, the page's limits) through a scratch harness, and again in CPython with the number script's judge; both give the same result. The result is the first hidden test it fails, or SURVIVES. 50 sources: 48 wrong solutions (43 fail a test, 5 survive: 4 real bugs and 1 harmless tie probe) and 2 correct alternatives, marked and not counted.

### l1-the-stream-as-a-sum.json screens[4] `split_head_writes`

1. split: heads interleaved, z[..., h::n]: fails test 5

```python
import numpy as np


def split_head_writes(z, W_O, n_heads):
    dh = z.shape[-1] // n_heads
    return [z[..., h::n_heads] @ W_O[h::n_heads] for h in range(n_heads)]
```

2. split: rows of the transposed W_O: fails test 1

```python
import numpy as np


def split_head_writes(z, W_O, n_heads):
    dh = z.shape[-1] // n_heads
    return [z[..., h * dh:(h + 1) * dh] @ W_O.T[h * dh:(h + 1) * dh] for h in range(n_heads)]
```


### l1-the-stream-as-a-sum.json screens[5] `stream_parts`

1. stream_parts: own interleaved head split: SURVIVES

```python
import numpy as np


def stream_parts(weights, idx, cache, n_head=4):
    idx = np.asarray(idx)
    shape = idx.shape + (weights['wte'].shape[1],)
    names = ['tok', 'pos']
    vecs = [weights['wte'][idx], np.broadcast_to(weights['wpe'][:idx.shape[-1]], shape)]
    i = 0
    while f'h{i}.proj_w' in weights:
        for h, part in enumerate([cache[f'h{i}.z'][..., j::n_head] @ weights[f'h{i}.proj_w'][j::n_head] for j in range(n_head)]):
            names.append(f'L{i}H{h}')
            vecs.append(part)
        names += [f'L{i}.bias', f'L{i}.mlp']
        vecs += [np.broadcast_to(weights[f'h{i}.proj_b'], shape), cache[f'h{i}.mlp_out']]
        i += 1
    return names, vecs
```

2. stream_parts: position not broadcast: fails test 5

```python
import numpy as np


def stream_parts(weights, idx, cache, n_head=4):
    idx = np.asarray(idx)
    shape = idx.shape + (weights['wte'].shape[1],)
    names = ['tok', 'pos']
    vecs = [weights['wte'][idx], weights['wpe'][:idx.shape[-1]]]
    i = 0
    while f'h{i}.proj_w' in weights:
        for h, part in enumerate(split_head_writes(cache[f'h{i}.z'], weights[f'h{i}.proj_w'], n_head)):
            names.append(f'L{i}H{h}')
            vecs.append(part)
        names += [f'L{i}.bias', f'L{i}.mlp']
        vecs += [np.broadcast_to(weights[f'h{i}.proj_b'], shape), cache[f'h{i}.mlp_out']]
        i += 1
    return names, vecs
```

3. stream_parts: tok read as x0 (token plus position): fails test 3

```python
import numpy as np


def stream_parts(weights, idx, cache, n_head=4):
    idx = np.asarray(idx)
    shape = idx.shape + (weights['wte'].shape[1],)
    names = ['tok', 'pos']
    vecs = [cache['x0'], np.broadcast_to(weights['wpe'][:idx.shape[-1]], shape)]
    i = 0
    while f'h{i}.proj_w' in weights:
        for h, part in enumerate(split_head_writes(cache[f'h{i}.z'], weights[f'h{i}.proj_w'], n_head)):
            names.append(f'L{i}H{h}')
            vecs.append(part)
        names += [f'L{i}.bias', f'L{i}.mlp']
        vecs += [np.broadcast_to(weights[f'h{i}.proj_b'], shape), cache[f'h{i}.mlp_out']]
        i += 1
    return names, vecs
```

4. stream_parts: MLP term read as `h<i>.post`, the stream after the add, instead of the write: fails test 3

```python
import numpy as np


def stream_parts(weights, idx, cache, n_head=4):
    idx = np.asarray(idx)
    shape = idx.shape + (weights['wte'].shape[1],)
    names = ['tok', 'pos']
    vecs = [weights['wte'][idx], np.broadcast_to(weights['wpe'][:idx.shape[-1]], shape)]
    i = 0
    while f'h{i}.proj_w' in weights:
        for h, part in enumerate(split_head_writes(cache[f'h{i}.z'], weights[f'h{i}.proj_w'], n_head)):
            names.append(f'L{i}H{h}')
            vecs.append(part)
        names += [f'L{i}.bias', f'L{i}.mlp']
        vecs += [np.broadcast_to(weights[f'h{i}.proj_b'], shape), cache[f'h{i}.post']]
        i += 1
    return names, vecs
```

5. stream_parts: every head given an equal share of the attention write, less its share of the bias: SURVIVES

```python
import numpy as np


def stream_parts(weights, idx, cache, n_head=4):
    idx = np.asarray(idx)
    shape = idx.shape + (weights['wte'].shape[1],)
    names = ['tok', 'pos']
    vecs = [weights['wte'][idx], np.broadcast_to(weights['wpe'][:idx.shape[-1]], shape)]
    i = 0
    while f'h{i}.proj_w' in weights:
        for h, part in enumerate(split_head_writes(cache[f'h{i}.z'], weights[f'h{i}.proj_w'], n_head)):
            names.append(f'L{i}H{h}')
            vecs.append(part * 0 + cache[f'h{i}.attn_out'] / n_head - weights[f'h{i}.proj_b'] / n_head)
        names += [f'L{i}.bias', f'L{i}.mlp']
        vecs += [np.broadcast_to(weights[f'h{i}.proj_b'], shape), cache[f'h{i}.mlp_out']]
        i += 1
    return names, vecs
```

6. stream_parts: heads in reverse order: SURVIVES

```python
import numpy as np


def stream_parts(weights, idx, cache, n_head=4):
    idx = np.asarray(idx)
    shape = idx.shape + (weights['wte'].shape[1],)
    names = ['tok', 'pos']
    vecs = [weights['wte'][idx], np.broadcast_to(weights['wpe'][:idx.shape[-1]], shape)]
    i = 0
    while f'h{i}.proj_w' in weights:
        for h, part in enumerate(split_head_writes(cache[f'h{i}.z'], weights[f'h{i}.proj_w'], n_head)[::-1]):
            names.append(f'L{i}H{h}')
            vecs.append(part)
        names += [f'L{i}.bias', f'L{i}.mlp']
        vecs += [np.broadcast_to(weights[f'h{i}.proj_b'], shape), cache[f'h{i}.mlp_out']]
        i += 1
    return names, vecs
```


### l2-the-logit-lens.json screens[4] `lens_logits`

1. lens: mean and variance over positions (axis 0): fails test 2

```python
import numpy as np


def lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0):
    if ln_gain is None:
        return resid @ W_U + b_U
    mu = resid.mean(0, keepdims=True)
    sd = np.sqrt(((resid - mu) ** 2).mean(0, keepdims=True) + 1e-5)
    return (ln_gain * (resid - mu) / sd + ln_bias) @ W_U + b_U
```

2. lens: unembeds with the transposed W_U: fails test 1

```python
import numpy as np


def lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0):
    if ln_gain is None:
        return resid @ W_U.T + b_U
    mu = resid.mean(-1, keepdims=True)
    sd = np.sqrt(((resid - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
    return (ln_gain * (resid - mu) / sd + ln_bias) @ W_U.T + b_U
```

3. lens: no-norm branch forgets b_U: SURVIVES

```python
import numpy as np


def lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0):
    if ln_gain is None:
        return resid @ W_U
    mu = resid.mean(-1, keepdims=True)
    sd = np.sqrt(((resid - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
    return (ln_gain * (resid - mu) / sd + ln_bias) @ W_U + b_U
```

4. lens: always normalises (gain 1, bias 0 when None): fails test 1

```python
import numpy as np


def lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0):
    if ln_gain is None:
        ln_gain, ln_bias = 1.0, 0.0
    mu = resid.mean(-1, keepdims=True)
    sd = np.sqrt(((resid - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
    return (ln_gain * (resid - mu) / sd + ln_bias) @ W_U + b_U
```

5. lens: np.std, no epsilon: fails test 2

```python
import numpy as np


def lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0):
    if ln_gain is None:
        return resid @ W_U + b_U
    mu = resid.mean(-1, keepdims=True)
    sd = resid.std(-1, keepdims=True)
    return (ln_gain * (resid - mu) / sd + ln_bias) @ W_U + b_U
```

6. lens: epsilon added outside the root: fails test 2

```python
import numpy as np


def lens_logits(resid, ln_gain, ln_bias, W_U, b_U=0.0):
    if ln_gain is None:
        return resid @ W_U + b_U
    mu = resid.mean(-1, keepdims=True)
    sd = np.sqrt(((resid - mu) ** 2).mean(-1, keepdims=True)) + 1e-5
    return (ln_gain * (resid - mu) / sd + ln_bias) @ W_U + b_U
```


### l2-the-logit-lens.json screens[5] `lens_curve`

1. lens_curve: five readings (mid and post): fails test 1

```python
import numpy as np


def lens_curve(weights, cache, targets):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages += [cache[f'h{i}.mid'], cache[f'h{i}.post']]
        i += 1
    out = []
    for r in stages:
        z = lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b'])
        z = z - z.max(-1, keepdims=True)
        p = np.exp(z) / np.exp(z).sum(-1, keepdims=True)
        out.append(float(np.take_along_axis(p, targets[..., None], -1).mean()))
    return out
```

2. lens_curve: head only, through lens_logits with None: fails test 2

```python
import numpy as np


def lens_curve(weights, cache, targets):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    out = []
    for r in stages:
        z = lens_logits(r, None, None, weights['head_w'], weights['head_b'])
        z = z - z.max(-1, keepdims=True)
        p = np.exp(z) / np.exp(z).sum(-1, keepdims=True)
        out.append(float(np.take_along_axis(p, targets[..., None], -1).mean()))
    return out
```

3. lens_curve: share of top-1 hits instead of mean chance: fails test 2

```python
import numpy as np


def lens_curve(weights, cache, targets):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    out = []
    for r in stages:
        z = lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b'])
        z = z - z.max(-1, keepdims=True)
        p = np.exp(z) / np.exp(z).sum(-1, keepdims=True)
        out.append(float((p.argmax(-1) == targets).mean()))
    return out
```

4. lens_curve: reads block 0's write `h0.mlp_out` instead of the stream `h0.post` after the add: fails test 3

```python
import numpy as np


def lens_curve(weights, cache, targets):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.mlp_out'] if f'h{i + 1}.post' in cache else cache[f'h{i}.post'])
        i += 1
    out = []
    for r in stages:
        z = lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b'])
        z = z - z.max(-1, keepdims=True)
        p = np.exp(z) / np.exp(z).sum(-1, keepdims=True)
        out.append(float(np.take_along_axis(p, targets[..., None], -1).mean()))
    return out
```


### l3-direct-logit-attribution.json screens[4] `direct_attribution`

1. attribution: divides by gamma: fails test 3

```python
import numpy as np


def direct_attribution(parts, scale, gamma, w_diff):
    parts = np.asarray(parts, dtype=float)
    if gamma is None:
        return parts @ w_diff
    centred = parts - parts.mean(-1, keepdims=True)
    return (centred / (gamma * scale)) @ w_diff
```

2. attribution: centres over parts (axis 0): fails test 3

```python
import numpy as np


def direct_attribution(parts, scale, gamma, w_diff):
    parts = np.asarray(parts, dtype=float)
    if gamma is None:
        return parts @ w_diff
    centred = parts - parts.mean(0, keepdims=True)
    return (gamma * centred / scale) @ w_diff
```

3. attribution: centres in the no-norm branch too: fails test 1

```python
import numpy as np


def direct_attribution(parts, scale, gamma, w_diff):
    parts = np.asarray(parts, dtype=float)
    if gamma is None:
        return (parts - parts.mean(-1, keepdims=True)) @ w_diff
    centred = parts - parts.mean(-1, keepdims=True)
    return (gamma * centred / scale) @ w_diff
```

4. attribution: multiplies by the scale: fails test 3

```python
import numpy as np


def direct_attribution(parts, scale, gamma, w_diff):
    parts = np.asarray(parts, dtype=float)
    if gamma is None:
        return parts @ w_diff
    centred = parts - parts.mean(-1, keepdims=True)
    return (gamma * centred * scale) @ w_diff
```


### l3-direct-logit-attribution.json screens[6] `top_writers`

1. top_writers: ties by reverse name: fails test 2

```python
def top_writers(names, contribs, k):
    order = sorted(zip(names, contribs), key=lambda p: (p[1], p[0]), reverse=True)
    return [n for n, _ in order[:k]]
```

2. top_writers: repeated max in list order: fails test 2

```python
def top_writers(names, contribs, k):
    pairs = list(zip(names, contribs))
    out = []
    while pairs and len(out) < k:
        best = max(pairs, key=lambda p: p[1])
        out.append(best[0])
        pairs.remove(best)
    return out
```

3. (correct alternative) top_writers: sort by name, then stable sort by value: SURVIVES (correct alternative, not counted)

```python
def top_writers(names, contribs, k):
    pairs = sorted(zip(names, contribs))
    pairs.sort(key=lambda p: p[1], reverse=True)
    return [n for n, _ in pairs[:k]]
```


### l4-lens-on-the-tiny-gpt.json screens[4] `first_layer_agreeing`

1. first_agreeing: head without the final norm: fails test 4

```python
import numpy as np


def first_layer_agreeing(weights, cache):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    tops = [(r @ weights['head_w'] + weights['head_b']).argmax(-1) for r in stages]
    agree = np.stack([t == tops[-1] for t in tops])
    return np.argmax(agree, axis=0)
```

2. first_agreeing: numbers readings from 1: fails test 2

```python
import numpy as np


def first_layer_agreeing(weights, cache):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    tops = [lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b']).argmax(-1) for r in stages]
    agree = np.stack([t == tops[-1] for t in tops])
    return np.argmax(agree, axis=0) + 1
```

3. first_agreeing: drops the last position of each window: fails test 1

```python
import numpy as np


def first_layer_agreeing(weights, cache):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    tops = [lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b']).argmax(-1) for r in stages]
    agree = np.stack([t == tops[-1] for t in tops])
    return np.argmax(agree, axis=0)[:, :-1]
```

4. first_agreeing: reads after attention (h<i>.mid): fails test 2

```python
import numpy as np


def first_layer_agreeing(weights, cache):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.mid' in cache:
        stages.append(cache[f'h{i}.mid'])
        i += 1
    tops = [lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b']).argmax(-1) for r in stages]
    agree = np.stack([t == tops[-1] for t in tops])
    return np.argmax(agree, axis=0)
```

5. first_agreeing: ties broken to the last index (argmax of the reversed logits; harmless here, no exact ties): SURVIVES

```python
import numpy as np


def first_layer_agreeing(weights, cache):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    tops = [lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b'])[..., ::-1].argmax(-1) for r in stages]
    agree = np.stack([t == tops[-1] for t in tops])
    return np.argmax(agree, axis=0)
```

6. first_agreeing: top guess from chances rounded to 2 places (ties to first): fails test 4

```python
import numpy as np


def first_layer_agreeing(weights, cache):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    def _p(z):
        e = np.exp(z - z.max(-1, keepdims=True))
        return np.round(e / e.sum(-1, keepdims=True), 2)
    tops = [_p(lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b'])).argmax(-1) for r in stages]
    agree = np.stack([t == tops[-1] for t in tops])
    return np.argmax(agree, axis=0)
```

7. first_agreeing: last agreeing reading before the final (argmax over flipped): fails test 3

```python
import numpy as np


def first_layer_agreeing(weights, cache):
    stages = [cache['x0']]
    i = 0
    while f'h{i}.post' in cache:
        stages.append(cache[f'h{i}.post'])
        i += 1
    tops = [lens_logits(r, weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b']).argmax(-1) for r in stages]
    agree = np.stack([t == tops[-1] for t in tops])
    return len(tops) - 1 - np.argmax(agree[::-1], axis=0)
```


### l4-lens-on-the-tiny-gpt.json screens[7] `mean_attribution_table`

1. table: scale from h1.mid: fails test 3

```python
import numpy as np
from interp_ops_l1 import stream_parts, final_scale, direct_attribution
import gpt_ops_l2 as G


def mean_attribution_table(weights, idx, targets):
    cache = G.forward_cache(weights, idx)
    names, vecs = stream_parts(weights, idx, cache)
    scale = final_scale(cache[f'h{len(names) // 6 - 1}.mid'])
    logits = cache['logits'].copy()
    np.put_along_axis(logits, targets[..., None], -np.inf, -1)
    rival = logits.argmax(-1)
    U = weights['head_w']
    w_diff = np.moveaxis(U[:, targets] - U[:, rival], 0, -1)
    parts = np.stack(vecs, axis=-2)
    cen = parts - parts.mean(-1, keepdims=True)
    contrib = ((weights['lnf_g'] * cen / scale[..., None, :]) * w_diff[..., None, :]).sum(-1)
    return contrib.reshape(-1, len(names)).mean(0)[:, None]
```

2. table: rival from the lens after block 0: fails test 3

```python
import numpy as np
from interp_ops_l1 import stream_parts, final_scale, direct_attribution
import gpt_ops_l2 as G


def mean_attribution_table(weights, idx, targets):
    cache = G.forward_cache(weights, idx)
    names, vecs = stream_parts(weights, idx, cache)
    scale = final_scale(cache[f'h{len(names) // 6 - 1}.post'])
    from interp_ops_l1 import lens_logits
    logits = lens_logits(cache['h0.post'], weights['lnf_g'], weights['lnf_b'], weights['head_w'], weights['head_b'])
    np.put_along_axis(logits, targets[..., None], -np.inf, -1)
    rival = logits.argmax(-1)
    U = weights['head_w']
    w_diff = np.moveaxis(U[:, targets] - U[:, rival], 0, -1)
    parts = np.stack(vecs, axis=-2)
    cen = parts - parts.mean(-1, keepdims=True)
    contrib = ((weights['lnf_g'] * cen / scale[..., None, :]) * w_diff[..., None, :]).sum(-1)
    return contrib.reshape(-1, len(names)).mean(0)[:, None]
```

3. table: no gain: fails test 3

```python
import numpy as np
from interp_ops_l1 import stream_parts, final_scale, direct_attribution
import gpt_ops_l2 as G


def mean_attribution_table(weights, idx, targets):
    cache = G.forward_cache(weights, idx)
    names, vecs = stream_parts(weights, idx, cache)
    scale = final_scale(cache[f'h{len(names) // 6 - 1}.post'])
    logits = cache['logits'].copy()
    np.put_along_axis(logits, targets[..., None], -np.inf, -1)
    rival = logits.argmax(-1)
    U = weights['head_w']
    w_diff = np.moveaxis(U[:, targets] - U[:, rival], 0, -1)
    parts = np.stack(vecs, axis=-2)
    cen = parts - parts.mean(-1, keepdims=True)
    contrib = ((cen / scale[..., None, :]) * w_diff[..., None, :]).sum(-1)
    return contrib.reshape(-1, len(names)).mean(0)[:, None]
```

4. (correct alternative) table: U.T[targets] - U.T[rival]: SURVIVES (correct alternative, not counted)

```python
import numpy as np
from interp_ops_l1 import stream_parts, final_scale, direct_attribution
import gpt_ops_l2 as G


def mean_attribution_table(weights, idx, targets):
    cache = G.forward_cache(weights, idx)
    names, vecs = stream_parts(weights, idx, cache)
    scale = final_scale(cache[f'h{len(names) // 6 - 1}.post'])
    logits = cache['logits'].copy()
    np.put_along_axis(logits, targets[..., None], -np.inf, -1)
    rival = logits.argmax(-1)
    U = weights['head_w']
    w_diff = (U.T[targets] - U.T[rival])
    parts = np.stack(vecs, axis=-2)
    cen = parts - parts.mean(-1, keepdims=True)
    contrib = ((weights['lnf_g'] * cen / scale[..., None, :]) * w_diff[..., None, :]).sum(-1)
    return contrib.reshape(-1, len(names)).mean(0)[:, None]
```

5. table: rows of W_U as if it were V by d: fails test 1

```python
import numpy as np
from interp_ops_l1 import stream_parts, final_scale, direct_attribution
import gpt_ops_l2 as G


def mean_attribution_table(weights, idx, targets):
    cache = G.forward_cache(weights, idx)
    names, vecs = stream_parts(weights, idx, cache)
    scale = final_scale(cache[f'h{len(names) // 6 - 1}.post'])
    logits = cache['logits'].copy()
    np.put_along_axis(logits, targets[..., None], -np.inf, -1)
    rival = logits.argmax(-1)
    U = weights['head_w']
    w_diff = U[targets % 32] - U[rival % 32]
    parts = np.stack(vecs, axis=-2)
    cen = parts - parts.mean(-1, keepdims=True)
    contrib = ((weights['lnf_g'] * cen / scale[..., None, :]) * w_diff[..., None, :]).sum(-1)
    return contrib.reshape(-1, len(names)).mean(0)[:, None]
```

6. table: drops the last position of each window: fails test 3

```python
import numpy as np
from interp_ops_l1 import stream_parts, final_scale, direct_attribution
import gpt_ops_l2 as G


def mean_attribution_table(weights, idx, targets):
    cache = G.forward_cache(weights, idx)
    names, vecs = stream_parts(weights, idx, cache)
    scale = final_scale(cache[f'h{len(names) // 6 - 1}.post'])
    logits = cache['logits'].copy()
    np.put_along_axis(logits, targets[..., None], -np.inf, -1)
    rival = logits.argmax(-1)
    U = weights['head_w']
    w_diff = np.moveaxis(U[:, targets] - U[:, rival], 0, -1)
    parts = np.stack(vecs, axis=-2)
    cen = parts - parts.mean(-1, keepdims=True)
    contrib = ((weights['lnf_g'] * cen / scale[..., None, :]) * w_diff[..., None, :]).sum(-1)
    return contrib[:, :-1].reshape(-1, len(names)).mean(0)[:, None]
```


### homework-1.json items[0] `layer_report` (performance task)

1. report: final norm only on the last reading: fails test 3

```python
import numpy as np
import gpt_ops_l2 as G

W = G.read_weights('gpt-w2-embed.json', 'gpt-w2-block0.json', 'gpt-w2-block1.json')


def layer_report(text):
    ids = np.array(G.encode(text[-2000:]))
    k = (len(ids) - 1) // 32
    X, Y = ids[:k * 32].reshape(k, 32), ids[1:k * 32 + 1].reshape(k, 32)
    c = G.forward_cache(W, X)
    stages = [c['x0']] + [c[f'h{i}.post'] for i in range(2)]
    tops, chances = [], []
    for j, r in enumerate(stages):
        mu = r.mean(-1, keepdims=True)
        sd = np.sqrt(((r - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
        z = ((W['lnf_g'] * (r - mu) / sd + W['lnf_b']) if j == len(stages) - 1 else r) @ W['head_w'] + W['head_b']
        p = np.exp(z - z.max(-1, keepdims=True))
        p /= p.sum(-1, keepdims=True)
        tops.append(z.argmax(-1))
        chances.append(float(np.take_along_axis(p, Y[..., None], -1).mean()))
    return np.array([[float((t == tops[-1]).mean()), ch] for t, ch in zip(tops, chances)])
```

2. report: reads after attention (h<i>.mid): fails test 2

```python
import numpy as np
import gpt_ops_l2 as G

W = G.read_weights('gpt-w2-embed.json', 'gpt-w2-block0.json', 'gpt-w2-block1.json')


def layer_report(text):
    ids = np.array(G.encode(text[-2000:]))
    k = (len(ids) - 1) // 32
    X, Y = ids[:k * 32].reshape(k, 32), ids[1:k * 32 + 1].reshape(k, 32)
    c = G.forward_cache(W, X)
    stages = [c['x0']] + [c[f'h{i}.mid'] for i in range(2)]
    tops, chances = [], []
    for r in stages:
        mu = r.mean(-1, keepdims=True)
        sd = np.sqrt(((r - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
        z = (W['lnf_g'] * (r - mu) / sd + W['lnf_b']) @ W['head_w'] + W['head_b']
        p = np.exp(z - z.max(-1, keepdims=True))
        p /= p.sum(-1, keepdims=True)
        tops.append(z.argmax(-1))
        chances.append(float(np.take_along_axis(p, Y[..., None], -1).mean()))
    return np.array([[float((t == tops[-1]).mean()), ch] for t, ch in zip(tops, chances)])
```

3. report: drops the last position of each window: fails test 2

```python
import numpy as np
import gpt_ops_l2 as G

W = G.read_weights('gpt-w2-embed.json', 'gpt-w2-block0.json', 'gpt-w2-block1.json')


def layer_report(text):
    ids = np.array(G.encode(text[-2000:]))
    k = (len(ids) - 1) // 32
    X, Y = ids[:k * 32].reshape(k, 32), ids[1:k * 32 + 1].reshape(k, 32)
    X, Y = X, Y
    Y = Y[:, :-1]
    X = X
    c = G.forward_cache(W, X)
    c = {k_: (v[:, :-1] if hasattr(v, 'ndim') and v.ndim == 3 and v.shape[1] == 32 else v) for k_, v in c.items()}
    stages = [c['x0']] + [c[f'h{i}.post'] for i in range(2)]
    tops, chances = [], []
    for r in stages:
        mu = r.mean(-1, keepdims=True)
        sd = np.sqrt(((r - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
        z = (W['lnf_g'] * (r - mu) / sd + W['lnf_b']) @ W['head_w'] + W['head_b']
        p = np.exp(z - z.max(-1, keepdims=True))
        p /= p.sum(-1, keepdims=True)
        tops.append(z.argmax(-1))
        chances.append(float(np.take_along_axis(p, Y[..., None], -1).mean()))
    return np.array([[float((t == tops[-1]).mean()), ch] for t, ch in zip(tops, chances)])
```

4. report: windows of 31 (X and Y cut one short): fails test 2

```python
import numpy as np
import gpt_ops_l2 as G

W = G.read_weights('gpt-w2-embed.json', 'gpt-w2-block0.json', 'gpt-w2-block1.json')


def layer_report(text):
    ids = np.array(G.encode(text[-2000:]))
    k = (len(ids) - 1) // 32
    ids = ids[1:]
    X, Y = ids[:k * 32].reshape(k, 32), ids[1:k * 32 + 1].reshape(k, 32)
    c = G.forward_cache(W, X)
    stages = [c['x0']] + [c[f'h{i}.post'] for i in range(2)]
    tops, chances = [], []
    for r in stages:
        mu = r.mean(-1, keepdims=True)
        sd = np.sqrt(((r - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
        z = (W['lnf_g'] * (r - mu) / sd + W['lnf_b']) @ W['head_w'] + W['head_b']
        p = np.exp(z - z.max(-1, keepdims=True))
        p /= p.sum(-1, keepdims=True)
        tops.append(z.argmax(-1))
        chances.append(float(np.take_along_axis(p, Y[..., None], -1).mean()))
    return np.array([[float((t == tops[-1]).mean()), ch] for t, ch in zip(tops, chances)])
```

5. report: agreement measured on chances rounded to 2 places: fails test 3

```python
import numpy as np
import gpt_ops_l2 as G

W = G.read_weights('gpt-w2-embed.json', 'gpt-w2-block0.json', 'gpt-w2-block1.json')


def layer_report(text):
    ids = np.array(G.encode(text[-2000:]))
    k = (len(ids) - 1) // 32
    X, Y = ids[:k * 32].reshape(k, 32), ids[1:k * 32 + 1].reshape(k, 32)
    c = G.forward_cache(W, X)
    stages = [c['x0']] + [c[f'h{i}.post'] for i in range(2)]
    tops, chances = [], []
    for r in stages:
        mu = r.mean(-1, keepdims=True)
        sd = np.sqrt(((r - mu) ** 2).mean(-1, keepdims=True) + 1e-5)
        z = (W['lnf_g'] * (r - mu) / sd + W['lnf_b']) @ W['head_w'] + W['head_b']
        p = np.exp(z - z.max(-1, keepdims=True))
        p /= p.sum(-1, keepdims=True)
        tops.append(np.round(p, 2).argmax(-1))
        chances.append(float(np.take_along_axis(p, Y[..., None], -1).mean()))
    return np.array([[float((t == tops[-1]).mean()), ch] for t, ch in zip(tops, chances)])
```


### homework-1.json items[1] `attribute_pair`

1. pair: rows of W_U (transposed reading), M and S ids both under 32: fails test 1

```python
import numpy as np
import gpt_ops_l2 as G
from interp_ops_l1 import stream_parts, final_scale, direct_attribution


def attribute_pair(weights, ids, t, a, b):
    ids = np.asarray(ids)
    c = G.forward_cache(weights, ids)
    names, vecs = stream_parts(weights, ids, c)
    last = c[[k for k in c if k.endswith('.post')][-1]]
    s = float(final_scale(last)[t, 0])
    U = weights['head_w']
    w_diff = U[a] - U[b]
    vals = list(direct_attribution(np.stack([v[t] for v in vecs]), s, weights['lnf_g'], w_diff))
    bias = float(weights['lnf_b'] @ w_diff + weights['head_b'][a] - weights['head_b'][b])
    return names + ['bias'], [float(v) for v in vals] + [bias]
```

2. pair: rows of W_U cut to width 32: fails test 2

```python
import numpy as np
import gpt_ops_l2 as G
from interp_ops_l1 import stream_parts, final_scale, direct_attribution


def attribute_pair(weights, ids, t, a, b):
    ids = np.asarray(ids)
    c = G.forward_cache(weights, ids)
    names, vecs = stream_parts(weights, ids, c)
    last = c[[k for k in c if k.endswith('.post')][-1]]
    s = float(final_scale(last)[t, 0])
    U = weights['head_w']
    w_diff = U[a, :32] - U[b, :32]
    vals = list(direct_attribution(np.stack([v[t] for v in vecs]), s, weights['lnf_g'], w_diff))
    bias = float(weights['lnf_b'] @ w_diff + weights['head_b'][a] - weights['head_b'][b])
    return names + ['bias'], [float(v) for v in vals] + [bias]
```

3. pair: divisor without epsilon: fails test 2

```python
import numpy as np
import gpt_ops_l2 as G
from interp_ops_l1 import stream_parts, final_scale, direct_attribution


def attribute_pair(weights, ids, t, a, b):
    ids = np.asarray(ids)
    c = G.forward_cache(weights, ids)
    names, vecs = stream_parts(weights, ids, c)
    last = c[[k for k in c if k.endswith('.post')][-1]]
    s = float(last[t].std())
    U = weights['head_w']
    w_diff = U[:, a] - U[:, b]
    vals = list(direct_attribution(np.stack([v[t] for v in vecs]), s, weights['lnf_g'], w_diff))
    bias = float(weights['lnf_b'] @ w_diff + weights['head_b'][a] - weights['head_b'][b])
    return names + ['bias'], [float(v) for v in vals] + [bias]
```

4. pair: bias term set to 0: fails test 2

```python
import numpy as np
import gpt_ops_l2 as G
from interp_ops_l1 import stream_parts, final_scale, direct_attribution


def attribute_pair(weights, ids, t, a, b):
    ids = np.asarray(ids)
    c = G.forward_cache(weights, ids)
    names, vecs = stream_parts(weights, ids, c)
    last = c[[k for k in c if k.endswith('.post')][-1]]
    s = float(final_scale(last)[t, 0])
    U = weights['head_w']
    w_diff = U[:, a] - U[:, b]
    vals = list(direct_attribution(np.stack([v[t] for v in vecs]), s, weights['lnf_g'], w_diff))
    bias = float(weights['lnf_b'] @ w_diff + weights['head_b'][a] - weights['head_b'][b])
    return names + ['bias'], [float(v) for v in vals] + [0.0]
```

5. pair: forgets the final norm bias: fails test 2

```python
import numpy as np
import gpt_ops_l2 as G
from interp_ops_l1 import stream_parts, final_scale, direct_attribution


def attribute_pair(weights, ids, t, a, b):
    ids = np.asarray(ids)
    c = G.forward_cache(weights, ids)
    names, vecs = stream_parts(weights, ids, c)
    last = c[[k for k in c if k.endswith('.post')][-1]]
    s = float(final_scale(last)[t, 0])
    U = weights['head_w']
    w_diff = U[:, a] - U[:, b]
    vals = list(direct_attribution(np.stack([v[t] for v in vecs]), s, weights['lnf_g'], w_diff))
    bias = float(weights['head_b'][a] - weights['head_b'][b])
    return names + ['bias'], [float(v) for v in vals] + [bias]
```

6. pair: scale read at position t - 1: fails test 2

```python
import numpy as np
import gpt_ops_l2 as G
from interp_ops_l1 import stream_parts, final_scale, direct_attribution


def attribute_pair(weights, ids, t, a, b):
    ids = np.asarray(ids)
    c = G.forward_cache(weights, ids)
    names, vecs = stream_parts(weights, ids, c)
    last = c[[k for k in c if k.endswith('.post')][-1]]
    s = float(final_scale(last)[t - 1, 0])
    U = weights['head_w']
    w_diff = U[:, a] - U[:, b]
    vals = list(direct_attribution(np.stack([v[t] for v in vecs]), s, weights['lnf_g'], w_diff))
    bias = float(weights['lnf_b'] @ w_diff + weights['head_b'][a] - weights['head_b'][b])
    return names + ['bias'], [float(v) for v in vals] + [bias]
```

7. pair: the stream before the final block's MLP add (h1.mid) as the divisor source: fails test 2

```python
import numpy as np
import gpt_ops_l2 as G
from interp_ops_l1 import stream_parts, final_scale, direct_attribution


def attribute_pair(weights, ids, t, a, b):
    ids = np.asarray(ids)
    c = G.forward_cache(weights, ids)
    names, vecs = stream_parts(weights, ids, c)
    last = c['h1.mid']
    s = float(final_scale(last)[t, 0])
    U = weights['head_w']
    w_diff = U[:, a] - U[:, b]
    vals = list(direct_attribution(np.stack([v[t] for v in vecs]), s, weights['lnf_g'], w_diff))
    bias = float(weights['lnf_b'] @ w_diff + weights['head_b'][a] - weights['head_b'][b])
    return names + ['bias'], [float(v) for v in vals] + [bias]
```

## Fix pass

Every corrected number was recomputed before it was written: the number script (`docs/reports/interp-L1-numbers.py`) computes each new figure by the vectorised route and by the per-position loop (944 right and 1,040 wrong positions, means +0.382 and -0.503, a rival fixed after block 0 giving +0.989, the 13 terms from `NAMES`, the norm ratios, the L0H2 row range). I agree with the reviewer on all 20 findings. No change to `interp_ops_l1.py`, `course.json` or any lesson id. Both script routes exit 0 (247 of 247 checks, 0 uncovered).

1. l1 screens[9] block 1's MLP reads 13 terms: fixed. Answer, accept, correct, byKey.all and explain now say 13; a `nobias` wrong value 12 (slip `2 + 6 + 4`, checked by `check_slips`) with its byKey line is added. Graded answer changed: 12 to 13.
2. Block 1's MLP mean (l4 screens[5] and [6], review r8, homework model): fixed. The trap table now shows +0.382 where right (944), -0.503 where wrong (1,040) and +0.989 against a rival fixed after block 0, beside -0.082. The correct option, hints, feedback, explain, r8 and the model answer teach the selection artefact. Option ids and keys are unchanged. l4 screens[5] now says "on this measure" and defines the runner-up.
3. r5 and l2 screens[6]: fixed. The r5 question asks for the largest factor (4.4, 2.7, 2.25 times, computed in the script); the l2 why and byKey say "most in proportion".
4. l1 screens[1] false whys: fixed with the reviewer's wording. The script checks the token write is under half and the position write under a fifth of block 1's MLP write in all three views.
5. l1 quiz[2] option b why: fixed (column 1 with head 1's output).
6. l2 quiz[0] option d why: fixed (the rows of W_U).
7. l3 screens[7] explain: fixed; it no longer asserts compensation, and names block 1's MLP and the final norm's divisor.
8. Whole level, what a two-block model shows: fixed. l2 screens[8] has the two-block and tuned-lens sentences; l4 screens[9] has the one-model caveat.
9. l1 stream_parts head mislabels: fixed. Test 6 checks L0H2 against `h0.z[..., 16:24] @ h0.proj_w[16:24]`; the interleaved, reversed and equal-quarter versions are mutants on test 6, with a byKey line.
10. Script claim '14 terms; block 1 MLP reads 12': fixed. It counts the names before `L1.mlp` from the model (13 of 14); 12 is covered as the count of parts without `.bias`.
11. Homework model, step before the MLP: fixed (0.1313 after block 1's attention, 0.8534 after its MLP); the rubric line follows.
12. l4 screens[2] explain: fixed (readable only after block 1).
13. l4 screens[8] "1040": fixed in prose and explain.
14. l1 screens[9] Elhage et al. wording: fixed.
15. review r2 feedback.correct: fixed (head 2's slice $(2, 1)$).
16. l4 screens[7] solution and its three mutants: fixed; they read the last block as `cache[[k for k in cache if k.endswith('.post')][-1]]`.
17. l2 lens_logits without a norm dropping b_U: fixed. Test 5 (`[[0.0, 2.0, 1.0]]`), the mutant on test 5 and a byKey line are added; the `how` text says 5 tests.
18. Script 'hand differences', 'softmax items', 'quiz dot -4': fixed. 1.6, 1.3, -1.25, 0.75, 1/3 and -3 are now computed in their claims; `check_slips` is called.
19. Script tautology and dead `rawMb`: fixed (both removed).
20. `interp_ops_l1.py` file-name note: deferred. The line for `docs/briefs/interp.md` ("Shared code files") is outside the level 1 files this pass may touch; the level 2 and 3 agent already follows the per-level names.

Status: fixed 19, disputed 0, deferred 1.
