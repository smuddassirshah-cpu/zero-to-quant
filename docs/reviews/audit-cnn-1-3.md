# Concept audit: cnn levels 1 to 3 (session AO)

Auditor: Fable, blind (no review of `cnn` and no author report opened before the ledger and these findings were committed). Scope: all 21 content files of `app/content/courses/cnn/`, `course.json`, and the frozen `cnn_ops_l1.py`, `cnn_ops_l2.py`, `cnn_ops_l3.py`, `cnn-digits.txt` and the five weight files in `app/content/data/ai/`. Bases: Goodfellow, Bengio and Courville, *Deep Learning* ch. 9 (and s5.3, s7.8, s8.1.3, s11.5); Bishop and Bishop, *Deep Learning* s9.5 and ch. 10; Murphy, *Probabilistic Machine Learning: An Introduction* s14.2 and s14.3.4; Hastie, Tibshirani and Friedman s3.2 and s7.4; derivations; and the course's own code run on its seeds and on fresh ones.

## Result

Ledger `docs/reports/audit-cnn-1-3-ledger.md`: 1,914 rows, 1,896 correct, 3 wrong, 12 imprecise, 3 misleading, 0 unverified. Nine findings: 3 `wrong`, 5 `imprecise`, 1 `misleading`; 0 serious, 9 minor. No graded key, slip value, formula, method or code solution is wrong. The stated training, accuracy, shift and residual figures all reproduce on the course's seeds.

## What was run

- Validator: 0 errors. Number scripts through the runner (`cnn-L1-numbers`, `cnn-L2-numbers`, `cnn-L3-numbers`): 3 passed, 0 failing.
- `node tools/grade-all.mjs --file <path> --code --jobs 1 --local-cdn <pkgs>` on each of the 21 files: 0 failures (every model solution passes, every starter fails, every mutant is caught).
- `docs/reports/cnn-concepts.py` (venv, one BLAS thread, 190 s): 55 checks, 53 pass, 2 fail, 3 notes, exit 1. The two failures are findings 1 and 2; each reads its content file and passes once the false sentence is gone. Notes are findings 3, 5 and 6.
- Playthrough: not run. No content file is changed by an audit (SESSION PROTOCOL 5).

## Claims the brief asked to be run (all hold unless a finding says otherwise)

| claim | course seeds | fresh seeds |
|---|---|---|
| Exit recipe (16 filters, Adam 0.02, cosine, 30 epochs) at least 0.98 held out | 0.9852, 0.9852, 0.9907; seed 0 equals the shipped weights | seeds 11 to 30: mean 0.9837, sd 0.0043, range 0.9741 to 0.9907, 15 of 20 at 0.98 or more (finding 3) |
| Rate 0.02 best on validation of 0.005, 0.01, 0.02 | 0.9802, 0.9841, 0.9921 (seed 0) | not rerun |
| 8-filter net, 10 epochs: 0.937 (0.01), 0.917 (0.1), 0.889 (0.001); peak 0.964 at epoch 9 | exact | 8 seeds: means 0.974, 0.927, 0.914; 0.001 always lowest; seed 0 is a poor draw for 0.01 |
| Adam at rate 3: first-epoch loss above 4, then above ln 10, one class for all 252 validation digits | seeds 0, 1, 2 | seeds 11, 12, 13: same |
| Plain deep net (sd 0.01, gradient descent 0.05) stuck 2, 3, 4 epochs; residual never, ends lower, below the shallow net | exact, curves to 3 places | seeds 11 to 15: stuck 3, 2, 2, 3, 2; residual never |
| "With He starts and Adam these layers train well" | seed 0: no stuck epoch, loss 0.008 | seeds 11, 12: 0.010, 0.016 |
| Zero second convolution: the residual net is the shallow net | exact equality of logits | seed 7 |
| One-pixel shifts: CNN 0.618, MLP 0.447; gap at least 0.10 (0.17 on validation, every pair) | 0.171, 0.184, 0.191; smallest validation pair 0.178 | seeds 11 to 15: 0.161, 0.216, 0.176, 0.136, 0.161 |
| Two pixels: both below 0.2 | yes | yes |
| Shifted copies: CNN above 0.96, MLP above 0.93, gaps 0.019, 0.023, 0.022; two-pixel gap back to 0.06 to 0.10 | exact; 0.098, 0.059, 0.076 | seeds 11, 12: gaps 0.022, 0.023 |
| Fine-tune one epoch: shifted validation 0.65 to 0.90 | 0.649 to 0.905, 0.901, 0.902 | n/a |
| Planted kernel: loss floor 0.0108, summed loss 92, 198,403, 441,416,103; short kernel 0.3454 | exact | 20 seeds: mean floor 0.0099; 10 seeds: mean 0.344 |
| k weights on n noisy days remove about k/n in sample | n/a | 4,000 paths: 0.0202 (5/250), 0.0199 (10/500) |

## Findings

1. `l9-reading-digits.json` | `screens[8].widget.options[3].why` | wrong, minor | "F1 is negative almost everywhere: it fires where there is no ink at all." F1 never fires. | Run on `cnn-w-exit.json`: filter index 1 has nine negative weights (−0.03 to −1.10) and bias −0.120. Grey levels are at least 0, so its pre-activation is at most −0.12; its largest ReLU output over all 1,797 digits and on a blank image is 0. Only filters 6, 8, 9, 12, 14 (positive bias) fire on a blank image. A filter cannot be read from its weights without its bias. | Replace the `why` with: "F1 has nine negative weights and a negative bias, so its output is never above 0: after the ReLU it is a dead filter."

2. `l6-pooling.json` | `screens[5].feedback.correct` | wrong, minor | "A shift that keeps each maximum inside its window changes nothing; one that crosses a window edge does." The lesson's own map refutes the first half. | The top-right window holds 2, 0, 1, 1. After the shift its maximum 2 is still inside (column 2 to column 3), yet the pooled value becomes 3 because a larger value moved in. The screen's explanation and l6 s1 say this correctly ("3 moved into the top window"). Derivation, and concepts script check "l6 s5 feedback". | Replace with: "A pooled value holds only while its maximum stays inside and nothing larger moves in; the right-hand windows failed that."

3. `l10-training-the-cnn.json` | `screens[9].prose`, `screens[9].explain.text`, `summary.ideas[2]` | misleading, minor | "On three seeds it scores at least 0.98 held out" and "clears 0.98 held out on three seeds" are true of seeds 0, 1 and 2, and read as a property of the recipe. It is not one. | Same `fit` call on seeds 11 to 30: 0.9815, 0.9889, 0.9796, 0.9852, 0.9778, 0.9778, 0.9870, 0.9852, 0.9741, 0.9833, 0.9889, 0.9833, 0.9815, 0.9889, 0.9870, 0.9833, 0.9907, 0.9870, 0.9796, 0.9833. Five of 20 are below 0.98; sd 0.0043, about two digits of 540. A learner who trains the recipe on a seed of their own misses the bar one time in four and has been told nothing about seed spread. Graded work is unaffected: every exit check uses the shipped weights. | `screens[9].prose`: replace "On three seeds it scores at least 0.98 held out." with "On seeds 0, 1 and 2 it scores at least 0.98 held out; on 20 other seeds it ranges from 0.974 to 0.991." `screens[9].explain.text`: append as the third sentence "A new seed moves the score by about 0.004, two digits of 540, so a run of your own can land just under the bar." `summary.ideas[2]`: "The exit net (16 filters, Adam 0.02 with cosine decay, 30 epochs) scores 0.9852 held out with the supplied weights; other seeds land between 0.974 and 0.991." The fix pass should make `cnn-L3-numbers.py` recompute the range on its own fresh seeds before the figures go on screen.

4. `l3-convolution-in-2d.json` | `screens[2].feedback.correct` (wrong), `screens[2].hints[1].text` and `screens[2].explain.text` (imprecise) | wrong, minor | "The horizontal-edge map is strongest along the top bar of the 7, where ink starts below empty rows." The strong cells record ink stopping, with the opposite sign. | Run of the valid slide on the printed image: output row 1 is −9, −12, −8, −7, whose windows (rows 1 to 3) have the bar in their top row (weight −1) and a nearly empty bottom row. The bar's top edge, empty above and ink below, would need the bar in a window's bottom row, which no valid window has (with zero padding that row would read up to +12). On screen 0 the same lesson teaches "a large value means ink starts to the right", so sign matters here. | `feedback.correct`: "The horizontal-edge map is strongest just below the top bar of the 7. There the bar sits in the window's top row with almost no ink in its bottom row, so the values are large and negative." `hints[1].text`: "Moving down from the bar to the row below it, the values drop from 4 to 0 or 1." `explain.text`: "The top bar is a horizontal line: just below it the ink stops, so the kernel gives $-9$, $-12$, $-8$ and $-7$, large and negative. The slanted stroke changes both ways and shows in both maps."

5. `l12-shifted-digits.json` | `screens[10].prose` | imprecise, minor | "There the CNN led the MLP by at least 0.17 on every pair of three seeds, and by under 0.03 once the MLP trained on shifted copies." The second figure is for a CNN that was also trained on shifted copies. | Run on shifted validation digits: augmented CNN minus augmented MLP is 0.028, 0.028, 0.022; the plain CNN minus an augmented MLP is −0.307, −0.316, −0.321, which is why screen 9's own test "against an MLP trained on shifted copies" is "not met". | Replace the last clause with "and by under 0.03 once both nets trained on shifted copies."

6. `l12-shifted-digits.json` | `quiz[2].explain.text`, `screens[6].explain.text` | imprecise, minor | A global average pool is offered as more tolerance "with no new data", with no cost stated. On this net it costs more than it buys. | Run: the 16 global averages do move little under a one-pixel shift (relative change 0.027 against 0.57 for the 256 pooled values), so the key holds. But conv, ReLU, global average, dense, trained by the exit recipe on seeds 0, 1, 2, scores 0.733, 0.713, 0.739 held out and 0.552, 0.561, 0.588 shifted: below the digits CNN's 0.62 on shifts and 0.25 below it on clean digits (max pool first, then the average: 0.81 to 0.83 clean, 0.54 to 0.58 shifted). Global pooling pays after several convolution layers (Murphy s14.3; Lin et al. 2014). | `quiz[2].explain.text`: "Averaging each map over all positions leaves 16 numbers that ignore where a feature sat, so a small shift barely changes them. On this one-layer net it also throws away too much: held-out accuracy falls to about 0.73, so global pooling pays only after more convolution layers." `screens[6].explain.text`, last sentence: "Augmentation would add more; so would a global pool, at a cost in clean accuracy on a net this shallow." The 0.73 needs a check in `cnn-L3-numbers.py`.

7. `l5-stride-and-padding.json` | `screens[4].prose`, `screens[4].explain.text`, `screens[11].feedback.byKey.test-4`, `summary.ideas[1]` | imprecise, minor | "Same padding ... needs an odd kernel" and "An even kernel cannot keep the size at stride 1" hold only when both sides get equal padding. | l2 screen 9 of this course writes `pad_same` for kernels of 2 and 4 with one more value on the right, and its tests check that the output keeps the input length. PyTorch `padding='same'` and TensorFlow `SAME` do the same. Derivation: total padding k − 1 keeps the size for any k; only the split is uneven when k is even. | `screens[4].prose`, last sentence: "This is **same** padding. With equal padding on both sides it needs an odd kernel; an even kernel takes one more zero on one side, as `pad_same` did in l2." `screens[4].explain.text`, second sentence: "An even kernel would need $p = 1.5$ a side, so it cannot be padded equally, which is why \"same\" kernels are usually odd." `screens[11].feedback.byKey.test-4`: "With equal padding on both sides an even kernel cannot keep the size at stride 1. Raise `ValueError` instead of returning a number." `summary.ideas[1]`: "\"Same\" padding $p = (k - 1)/2$ a side keeps the size at stride 1 and needs an odd kernel; stride 2 roughly halves each side."

8. `l1-rolling-mean-is-convolution.json` | `screens[6].prose` | imprecise, minor | "In `limits-thm` the density of $X + Y$ is the same sum" drops independence. | The density of a sum is the convolution of the two densities only for independent variables (Casella and Berger, Thm 5.2.9); for dependent ones it is an integral of the joint density. | Replace with "In `limits-thm` the density of $X + Y$, for independent $X$ and $Y$, is the same sum: a density slid against a reversed density."

9. `l4-learning-a-kernel.json` | `screens[6].explain.text`, `screens[6].hints[2].text` | imprecise, minor | "Their squares join the noise: $0.01 + 0.09 + 0.25$" needs inputs of variance 1, which the screen never states (quiz item 3 does). | Derivation: the unreached terms add $(0.3^2 + 0.5^2)\,\mathrm{Var}(x)$ for independent inputs; with inputs of variance 4 the floor would be 1.37, not 0.35. The data are `standard_normal`, so the number is right (seed 21: 0.3454; ten fresh seeds: mean 0.344). | `explain.text`, first sentence: "With independent inputs of variance 1, the learned weights match the three the kernel can see." `hints[2].text`: "The inputs have variance 1, so their squares join the noise: $0.01 + 0.09 + 0.25$."

## Checked and left alone

- l2 screen 2 says the sliding dot product "is largest where the window lines up with" the kernel before screen 6 and the summary trap correct it for unnormalised windows. The lesson is built on that reversal, so it is `correct` in the ledger.
- l11 screens 0 and 1 show the plain deep net stalling only because its extra filters start at sd 0.01 under plain gradient descent. The caption and the explanation say so, and "With He starts and Adam these layers train well" was run and holds, so the demonstration is honest.
- l7 and l12 call the 2,730-parameter CNN and the 3,010-parameter MLP "same-size"; both counts are printed beside the phrase.
- l10 screen 0 chooses the rate from one seed's final epoch, where the chosen curve had just fallen from 0.964 to 0.937. On eight fresh seeds 0.01 wins by a wide margin (0.974 against 0.927 and 0.914), so the choice is right.
- homework-3 item 7 says the CNN "needed no augmentation for most of its tolerance": 0.62 of its 0.97 comes without it, so the sentence holds.
- He et al. (2016) is cited for layout only (batch norm after each convolution, ReLU after the sum, later moved before the convolutions); no figure of the paper is quoted, so nothing is left for a networked session.

## For a networked session

Nothing: no claim rests on a paper's exact figure.

## Inbox bullets (for `docs/BACKLOG-INBOX.md`, written by the main session)

- `cnn-L3-numbers.py` claims the exit recipe "scores at least 0.98 held out on all three seeds" and stops there; 5 of 20 other seeds miss 0.98. A number script that states a recipe's reliability should run seeds no content file fixed, or the text should name its seeds (finding 3).
- A validator or number-script rule for filter readings: any sentence that says what a learned filter "fires on" should be checked against its bias and its activations on the data (finding 1; filter 1 of `cnn-w-exit.json` is dead).

## Overlap with the earlier reviews

Read after the first commit: `docs/reviews/review-cnn.md` (levels 1 and 2, with its fix pass), `docs/reviews/review-cnn-3.md` (level 3, with its fix pass) and the cnn lines of `docs/reviews/review-ai-backlog-stage2.md`. Counted as conceptual: a finding about what a sentence, hint, explanation or model answer claims. Not counted: findings about hidden tests, mutants, slip ids, item counts and the ops-module notes.

| | this audit only | earlier reviews only | both |
|---|---:|---:|---:|
| All conceptual findings | 9 | 23 (13 in levels 1 and 2, 9 in level 3, 1 in the backlog read) | 0 |
| Of which `wrong` (earlier: `error`) | 3 | 6 | 0 |

- The 23 earlier findings were fixed before this audit read the merged text, so none could be found twice; each fixed sentence was re-read here as a ledger row and is `correct`.
- None of the nine audit findings appears in an earlier review. Two sit beside earlier ones: the level 3 read corrected F7's line on l9 screen 8 and left F1's (finding 1); the level 1 and 2 read corrected the average-pooling sentences of l6 screens 2 and 5 and left the `feedback.correct` line (finding 2).
- Finding 8 is fix-pass text: the `limits-thm` sentence was added by the level 1 fix pass at the earlier reader's request, and nobody read it afterwards.
- Convergence rule: three new `wrong` in three levels that no earlier read found, so `cnn` does not close on this round. After the Opus fix pass and its fix-pass read it needs another blind audit.
