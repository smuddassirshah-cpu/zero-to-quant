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
