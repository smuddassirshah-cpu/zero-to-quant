# Review: AI drills pack 2 (second reader)

Scope: eight `mi-` drills, `drills/sessions/mi-sixty-2.json`, new rows in `drills/index.json`.

## Findings

| file | path | severity | finding | basis | suggested fix |
|---|---|---|---|---|---|
| mi-top-k-sample-probs.json | brief, planted[0] | misleading | The tie rule (exactly k, lowest index) differs from the cited l8, whose sampler keeps every tie. The near miss is l8's own method, and the prose does not say so (the BPE drill does). | `gpt/l8-generating-text` reference uses `np.sort(z)[-k]` and `z < kth` | Add "l8 kept every tie; here exactly k stay." |
| mi-top-k-sample-probs.json | tests | imprecise | The brief promises "lowest index on a tie" at temperature 0, but no test pins it. | Test list has one temperature-0 case, no tie | Add `[1.0, 3.0, 3.0]`, temperature 0, expecting `[0, 1, 0]` |
| mi-top-k-sample-probs.json | name, tests[2] | note | For temperature above 0 the order of division and cut gives the same set, so "temperature then top-k" cannot be pinned. | Division by a positive number is monotone | Say so in a note |
| mi-batchnorm-train.json | brief | imprecise | "Both variances divide by N, as in l7": l7 states this only for the normalising variance. Running-variance convention is the near miss and is not taught. | l7 screen "Name it" parenthesis | "The running variance uses the same divide-by-N variance." |
| mi-conv-valid.json | tests[2] | note | All-ones kernel and an all-8 map: flipped kernel passes it. | Replayed planted[1] | Use an asymmetric kernel |
| mi-adam-update, mi-bpe-one-merge, mi-td-zero | starter | note | The starter returns `None` and passes "Inputs unchanged". | Replayed starters: 8/9, 9/10, 9/10 fail | Helper returns `False` on `None` |
| mi-kl-rows.json | tests | note | No call mixes an `inf` row with a finite row. | Test list | Add one |
| mi-batchnorm-train.json | constraints | note | `eps` range allows 0 but prose says eps > 0. | Constraint entry | Range from 1e-12 |
| mi-sixty-2.json | drills | note | Brief says three drills; the validator needs two. Paces 1200 + 1200 = 40 of 60 minutes, as in `mi-sixty`. Consistent. | Both sessions | None |

## Checks run

- Number script: 1 of 1 passed (strict).
- My own recompute (SciPy `rel_entr`, `softmax`, loops): 0 mismatches over 88 expects; largest relative error 1e-11.
- Planted programs replayed per test: all 8 near misses fail exactly one test; solutions pass all.
- `planted-check --near-miss`: 0 failures, 8 drills.
- `fresh-check`: 0 hits each.
- Voice scan: no exclamation marks, em-dashes, US spellings or sentences of 30 words or more.
- Validator: 0 errors. Index rows match the drill files.

## Fix pass

- mi-top-k-sample-probs brief/planted[0] (misleading): fixed. Resolution: the drill keeps exactly k (lowest index), as torch.topk-style samplers do and as the brief already stated; the l8 keep-every-tie rule is a different convention, not a wrong one. The brief now says "l8 kept every logit equal to the k-th largest; here exactly k stay", the l8 pointer reads "the idea", and the near miss slip is reworded so it names l8's rule as the thing this drill rules out, not as a mistake. Near miss still fails exactly one test.
- mi-top-k-sample-probs tie test (imprecise): fixed. Test 11 `[1.0, 3.0, 3.0]`, temperature 0, expects `[0, 1, 0]`. Solution passes, starter fails, the near miss passes it (still one failure), and a new planted program (shares the chance between tied maxima at temperature 0) fails it. `how` now counts 11. Added to the number script.
- mi-top-k-sample-probs order of division and cut (note): fixed. Note added that for temperature above 0 the order cannot be pinned, as division by a positive number is monotone.
- mi-batchnorm-train brief (imprecise): fixed. It now says only the normalising variance divides by N as in l7, and that the running variance uses that same variance here. The N − 1 planted slip is unchanged.
- mi-batchnorm-train eps range (note): fixed. Range now 1e-12 to 1.
- mi-conv-valid test 3 (note): fixed. Kernel is `[[1,0,2],[0,1,0],[1,0,0]]`; expect `[[8,2],[2,5]]` (a flipped kernel gives `[[7,1],[1,6]]`). Script claim added that the two differ. planted[1] now fails tests 2 and 3, not just 2; it is not the near miss, so the rule holds.
- mi-adam-update, mi-bpe-one-merge, mi-td-zero starters (note): fixed. The "unchanged" helpers return False/None when the function returns None, so a `None`-returning starter now fails that test too.
- mi-kl-rows tests (note): fixed. Test 11 mixes an infinite row with a finite one (expects `[inf, 0.0201...]`). The old near miss (clip q) now fails two tests, so it is a plain planted program; a new near miss (one infinite row makes every row infinite) fails only test 11. `how` counts 11.
- mi-sixty-2 (note): no change, review says consistent.

Gates: validator 0 errors; voice scan clean for the edited files (the one over-35 sentence is in mi-cross-entropy-logits, not edited); strict number script passes; planted-check --near-miss 0 failures on all seven; fresh-check 0 hits; playthrough green with and without --mobile for all seven.
