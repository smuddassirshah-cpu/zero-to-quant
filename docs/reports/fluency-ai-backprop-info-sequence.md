# Fluency sets, AI strand (session AO, fluency agent A)

Four generated sets, one per host lesson, each committed on branch `ao-fluency-a` ("fluency <course> <lesson>").

| Set | Families (weight) | Number script |
|---|---|---|
| `backprop/fluency-l14-broadcasting-backwards` | row-bias (2), column-bias, scalar, mean-gradient, fee-rate, broadcast-shape | `docs/reports/fluency-ai-backprop-l14-broadcasting-backwards-numbers.py` |
| `backprop/fluency-l15-softmax-cross-entropy` | softmax-entry (2), cross-entropy-loss, gradient-entry (2), batch-gradient, equal-logits | `docs/reports/fluency-ai-backprop-l15-softmax-cross-entropy-numbers.py` |
| `info/fluency-l6-the-extra-bits` | kl-coins (2), kl-three (2), bits-to-nats, surprise, entropy, cross-entropy | `docs/reports/fluency-ai-info-l6-the-extra-bits-numbers.py` |
| `sequence/fluency-l8-scaled-dot-product` | score-spread (2), scale-a-score, divide-by-d, scaled-weight (2), output-row, count-scores | `docs/reports/fluency-ai-sequence-l8-scaled-dot-product-numbers.py` |

## What each set drills, and where it comes from

- **l14**: the host lesson's own screens: a bias row summed down its column, a `(2, 1)` column summed across its row, a scalar summed over everything, the `mean()` gradient $1/(rc)$, the fee-rate transfer (one basis point times the summed notionals), and the shape of `(a, 1) + (b,)` (the lesson's silent `(5, 5)` bug) typed as a vector. Slips: one row, the mean, the wrong axis, `sum()`, rows only, columns only, average trade, largest trade, the kept column shape.
- **l15**: softmax chance (with shifted logits up to 100 to drill shift invariance), loss $-\ln p_y$ in nats, $\mathbf p - \mathbf y$ for the true and another class, the batch division by $n$, and the $\ln K$ of equal logits. Slips: dividing the logits, equal chances, bits, $\log_{10}$, the chance itself, no $-1$, sign, $-1$ at every class, no $n$, dividing by the classes.
- **info l6**: $D(a\|b)$ for coins and for three outcomes, bits to nats, plus surprise, entropy (l1, l2) and cross-entropy (l5) in the lesson's $p$, $q$ notation. Slips: reversed, nats, $H(a)$, sizes of the terms, divided by $\ln 2$, the chance, the sign, unweighted and summed surprises, $H(p)$, swapped weights.
- **sequence l8**: spread $\sigma^2\sqrt d$ of a raw score (variance 1 and the edge case of sd 2 or 3), a score scaled by $\sqrt d$, the divide-by-$d$ trap, a scaled softmax weight, one output row (l7), and the count of scores (l7). Slips: the variance, 1, one entry's spread, dividing by $d$, the raw score, $\sqrt d$ scaling, the unscaled softmax, scores as weights, equal weights, the mean value, the top value, the sizes of $\mathbf Q$, $\mathbf K$ and the output.

Every slip that can meet the key or another slip is guarded by `where` or `when`; in info l6 and sequence l8 a slip is offered only where it is more than the two bands apart from the key and from every earlier slip.

## Checks (all four sets, final HEAD of the branch)

- `node tools/validate.mjs`: 0 errors, and no warning names any of the four files (6441 warnings, all in other files, unchanged).
- Voice scan, `VOICE_BASE` backprop, info and sequence, `voice-scan.py 35`: 0 doubled words, 0 explanations over three sentences, 0 sentences over 35 words. (The scanner skips Fluency templates; the validator's drawn-text voice rules pass with no warning.)
- `node tools/test-fluency.mjs --local-cdn <pkgs> --set ...`: 315/315, 312/312, 316/316, 316/316 passed.
- `node tools/grade-all.mjs --file <set> --fluency-seeds 60 --local-cdn <pkgs>`: 0 failures for each.
- Number scripts through `node tools/run-number-scripts.mjs --python <venv> --only fluency-ai-`: 4 of 4 passed (1260, 925, 1359 and 1288 checks at 60 seeds a family, each under 3 s). Each recomputes keys and slips from the drawn vars only: NumPy axis sums (l14), 40-digit central differences of the loss itself (l15, so $\mathbf p - \mathbf y$ is never assumed), `scipy.stats.entropy` (info), `sympy.stats` product variance and `scipy.special.softmax` (sequence). Three scripts also check that a learner who adds the solution's printed rounded terms lands inside the band; each new check was seen to fail with a tightened band.
- `node tools/same-course-reuse.mjs --all`: 0 errors; it does not read `fluency-*` files at all (inbox bullet).
- `node tools/playthrough.mjs --fluency <course>/<set> --local-cdn <pkgs>`, with and without `--mobile`: all eight runs green. Screenshots at 440 px read: matrices, vectors and solutions fit, no overflow.

## Notes

- `app/content/manifest.json` is rewritten by the validator to list the sets; it is committed with each set.
- Engine and tooling limits: four bullets in `docs/BACKLOG-INBOX.md` under "Raised later (fluency AI sets ...)" (expression `placeholder`, a thousands format, `same-course-reuse` skips Fluency, `fluency_check.py` has no expression path or shown-route helper).
- No `course.json` proposal.
