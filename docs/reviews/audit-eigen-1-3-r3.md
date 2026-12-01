# Concept audit: eigen levels 1 to 3, round 3 (blind)

- Commit read: `94319ca` (branch `audit14-eigen-1-3-r3`). Rounds 1 and 2 and their fix passes are in this base.
- Scope: topic 1.4, Stage 1, full ledger. Lessons l1 to l12, `review-1` to `-3`, `homework-1` to `-3`, `problems-1` to `-3`, `fluency-l2-characteristic` (22 files).
- Blind rule: the findings, ledger and concepts script below were written and committed before any earlier review, audit, ledger, concepts script or author report for this course was opened. Overlap and the fix-pass read were added afterwards.
- Sources: Strang, *Introduction to Linear Algebra* (5th ed.) 6.1, 6.2, 6.4, 6.5, 7.1 to 7.3, 10.3; Axler, *Linear Algebra Done Right* (3rd ed.) 5.A, 7.B; Horn and Johnson, *Matrix Analysis* (2nd ed.) 4.2, 7.2, 7.4; Jolliffe, *Principal Component Analysis* (2nd ed.) ch. 1 to 3; Eckart and Young (1936); Litterman and Scheinkman (1991); Norris, *Markov Chains* 1.8; the NumPy reference (`linalg.eig`, `linalg.eigh`, `linalg.svd`, `cov`, `var`).
- Ledger: `docs/reports/audit-eigen-1-3-r3-ledger.md` (3,575 rows). Concepts script: `docs/reports/eigen-L1-3-concepts-r3.py` (403 checks; 4 fail, one per finding).

## Verdict

The mathematics of all three levels is sound. Every key, table cell, slip value and printed figure I recomputed agrees at its printed precision (403 script checks, among them 12 simulations). Every variance share measures what it is said to measure: energy shares use $\sigma_i^2$ over the sum of squared entries, PCA shares use $\lambda_i$ over the trace, and the two are kept apart wherever both appear (l10 s9, l11 s7, review-3, homework-3). The four findings are all minor.

| | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 0 | 3 | 3 |
| misleading | 0 | 1 | 1 |
| total | 0 | 4 | 4 |

Ledger verdicts: correct 3,570, imprecise 4 (two rows belong to finding 2), wrong 0, misleading 1, unverified 0. Finding 3 was graded `wrong` in the blind commit (`11b8449`) and is regraded `imprecise` here; the reason is under the finding.

## Findings

1. `l2-characteristic.json` | `screens[4].explain.text` | imprecise, minor | The matrix $\mathbf{S} = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ is called "the shear $\mathbf{S}$". It is a shear followed by a doubling. | A shear fixes every point of one line and has determinant 1; lesson 1 defines it that way ("slides each point sideways by its height", $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$), and l3 and l9 use that matrix. Here $\mathbf{S}(1, 0) = (2, 0)$ and $\det\mathbf{S} = 4$. The count of eigen-directions on the screen is right; only the name is loose (Strang 6.1, shear example). | Replace `explain.text` with: "A repeated eigenvalue can come with one direction or two. $\mathbf{S}$ shears and doubles, and it keeps only the line through $(1, 0)$. $2\mathbf{I}$ doubles every vector, so every direction is an eigen-direction."

2. `l4-where-it-settles.json` | `summary.ideas[2]` and `screens[4].explain.text` | imprecise, minor | "With $|\lambda_2| = 1$, as in a swap, it never settles" and "Settling needs every other eigenvalue to satisfy $|\lambda| < 1$" are false when the second eigenvalue is $+1$. | A chain with two absorbing states, $\begin{pmatrix} 1 & 0.5 & 0 \\ 0 & 0 & 0 \\ 0 & 0.5 & 1 \end{pmatrix}$, has eigenvalues 1, 1, 0 and settles from every start after one step; so does $\mathbf{I}$. What a second eigenvalue of $+1$ costs is the single limit: the limit then depends on the start. Only $\lambda = -1$ (or a complex eigenvalue of size 1) keeps the swing alive (Norris 1.8; Strang 10.3). The quiz line "Look for an eigenvalue other than 1 with $|\lambda| = 1$" and the problems-1 line "every eigenvalue other than 1" are already exact. Concepts script: counterexample check. | `summary.ideas[2]`: "The next eigenvalue sets the speed: the gap shrinks by $|\lambda_2|$ each step. With $\lambda_2 = -1$, as in a swap, it never settles." `screens[4].explain.text`: "Settling to one limit from every start needs every other eigenvalue to satisfy $|\lambda| < 1$. Here $\lambda = -1$, so $(-1)^k$ keeps the swing alive. Such a chain is called periodic."

3. `homework-2.json` | `items[9].feedback.byKey.test-5` (and `test-7`) | imprecise, minor | The test-5 line tells the learner to take columns as portfolios "cross terms included". Taken at its word, neither mistake first fails test 5, and test 5 cannot see the cross terms a three-asset program is most likely to drop. | Under the page grader (Pyodide 0.27.7, `grade-all --code` on my own programs): rows of `W` as portfolios first fails test 2; no cross terms at all first fails test 2; cross terms kept for the first pair but dropped for the third asset passes test 5 and first fails test 7. Test 5 cannot see the third asset's cross terms: for its third column $(1, -1, 1)$ they are $2(1)(1)(0.2) + 2(-1)(1)(0.2) = 0$, so $[5.2, 0.6, 14]$ is unchanged. The one program I found that first fails test 5 is a formula written out for two assets, which leaves the third asset out altogether. The test-7 line, where the dropped cross terms do surface, names no mistake. | `test-5`: "Test 5 expects 5.2, 0.6 and 14 for three assets. A formula written out for two assets leaves the third out. Sum `W * (Sigma @ W)` down each column, for any number of assets." `test-7`: "Test 7 expects 0 for $(1, 1, -2)$: the third asset returns half of A plus half of B every day, so that portfolio never moves. A value above 0 means the cross terms with the third asset are missing." Optional, for an engine or author pass: change the third column of `W` in tests 4 to 6 to $(1, 1, 1)$ (expected variance 5.2; the pair-only formula gives 4.4), so that test 5 does see those terms. **Grade.** The blind commit called this `wrong` under a strict reading of the session 14 ruling. It is `imprecise`: the line is reached by a mistake it loosely names (the two-asset formula does lack the third asset's cross terms), which my own blind run showed and both earlier rounds had recorded. What remains is a test that hides one form of the mistake and a test-7 line that does not diagnose it.

4. `homework-3.json` | `items[8].model`, part (d), first sentence | misleading, minor | "Five yields move together, so five separate hedges would hedge the same level move five times, with five instruments." Five single-yield hedges hedge nothing twice. | Hedging each of the five sensitivities sets the book's exposure vector to zero, so its P&L variance is $\mathbf{0}^T\boldsymbol{\Sigma}\mathbf{0} = 0$: a complete hedge, with no move covered more than once. The two-component hedge is the cheaper one, not the more accurate one: the same model answer says it leaves about 11% of the P&L variance. A learner should not carry away that key-rate hedging over-hedges (Tuckman and Serrat, *Fixed Income Securities*, ch. 5 and 6, key rates against PCA). | Replace the sentence with: "Five separate hedges would remove all the yield risk, but they need five instruments. The five yields move almost together, so most of that risk has only two dimensions. The gain is cost and simplicity, not accuracy."

## Watch list

- **Slip values.** Every numeric `wrong[]` value in scope was recomputed from the mistake its `byKey` line names (script `slip(...)` checks and hand checks in the ledger notes). None disagrees. Examples that needed a real computation: l3 s9 `no-cure` $1 - 0.95^{10} = 0.4013$; l4 s3 `no-third` 13 and `linear` 4; problems-1 `carried` $(86, 29)$, `swapped` 24234, `first-entry` 105469; problems-2 `sign` 9.1, `no-eigenvalue` 1.78, `no-cov` 1.335; problems-3 `raw` 15574.25, `total` 1.116.
- **Keys, accept lines, printed figures.** All keys recomputed. Accept lines agree with their bands (l9 s0 "3.97 to 4.03" for 4 ± 0.03; l9 s6 "1.727 and 1.737"; l10 s4 accepts 3,500 as its line says; every `unit: "%"` key is a fraction and its accept figure lies in band). The validator prints no `[shown-arithmetic]` warning for these files. Two `[wrong-band]` warnings stand on `problems-3` `items[1].parts[0]` (`over-n` 134.4 and `raw` 15574.25 against "Give a whole number"): a learner who rounds the slip as asked gets the generic line. Not a concept fault; left to the engine list.
- **Canvas positions.** Each hint or feedback line that quotes a position was checked against the snap and domain: l1 s8 (snap 0.05; (0.6, 0.4), (0.3, 0.2), (0.9, 0.6), (0.4, 0.6), (0.5, 0.5) all reachable inside $[-0.1, 1.1]$); l3 s0 (snap 1; (7, 5), (9, 3), (6, 1), (5, -1) inside the frame); l8 s6 (snap 0.25; 0.25, 0.5, 2 and 4 on the grid, 4 inside $x \le 4.5$); l5, l6 (snap 0.5; (1, -1), (1, 1), (1, 2)); l6 s2, l9 s0, s1 and l11 s0, s2 ride a curve, and the quoted readings (0.50; 4.00 and 1.00; 6.00, 5.00, 5.50, 1.00) are the caption values at the quoted points. Slider stops reach every quoted value (l2 s0 step 0.25; l6 s1 $b = 2$, 2.5; l7 s1 $k = 0.8$, 1, 2; l4 s3 $k = 9$, 10).
- **Code widgets.** Five widgets (l12 s1, s2, s4; homework-2 item 9; homework-3 item 7). `grade-all --code` is green on all three files. I ran 33 programs of my own under the page grader. Correct alternatives (ten: `np.cov`, SVD of the data, `argsort(-vals)`, list returns, `eigh`, `einsum`, smallest singular value of the demeaned data, sum of outer products, broadcasting) all pass. Wrong programs first fail where expected, except the one behind finding 3. No wrong program passed every hidden test. Every `byKey.error` line names a load failure only.
- **Lesson pointers.** "lesson 4" (l1 s8, l3 s9), "lesson 1" (l2 s0, s3), "level 3" (l2 s8), "the covariance lesson divided by $n$" (l11 s1, l7 does), "the next lesson" (l10 s9, l11), "the last lesson" (l11 s7, l10), "the Markov chains course" (l4 s8, `markov` exists): all agree with the level map.
- **Conventions.** Columns-from convention for Markov matrices is stated at first use (l3 s9, l4 s8, homework). Population divisor $n$ is stated in l7 s2 and held through level 2 (the l8 s9 cloud has $\boldsymbol{\Sigma} = (2, 1.6; 1.6, 2)$ with divisor $n$); the switch to $n - 1$ is stated in l11 s1 with the NumPy defaults. Positive definiteness is tested for symmetric matrices only (l6 s7). Singular values are stated non-negative and sorted.

## Overlap with earlier reads

Filled after the blind commit (`11b8449`). Then opened: `docs/reviews/audit-eigen-1-3.md` (round 1: 11 findings, 3 `wrong`; its overlap table counts 14 more from `review-1.4.md` and `review-problems-1.4-c.md`), `docs/reviews/audit-eigen-1-3-r2.md` (round 2: 6 findings, 0 `wrong`) and both fix passes. Each of my four findings was searched for in all of them.

| | Count |
|---|---|
| Found by this audit only | 4 (findings 1 to 4) |
| Found by earlier reads only | 31 (round 2: 6; round 1: 11; before round 1: 14; all fixed before this read) |
| Found by both (same defect) | 0 |

New `wrong` that no earlier read found: **0** in this round, and **0** from the fix-pass read of the round 2 fix (appended to `docs/reviews/audit-eigen-1-3-r2.md`). That is inside the convergence limit of one new `wrong` per three levels.

Notes on the overlap.

- None of the 17 defects of rounds 1 and 2 survives. Each fixed sentence is a `correct` row in this ledger.
- Finding 2 sits beside round 1's finding 8, which rewrote `summary.ideas[0]` and the trap of l4 and moved the condition "into `ideas[2]`". The round 2 reader, reading that fix, noted that the identity matrix is the exception to idea 2 and left idea 3 ("covers the swap") alone. No read tested idea 3 against a second eigenvalue of $+1$.
- Finding 3 is a difference of evidence, not of method. Rounds 1 and 2 both ran a two-asset formula, saw it first fail test 5, and passed the line. Neither ran a program that keeps every variance and drops only the third asset's cross terms; that one passes test 5 and reaches test 7.
- Finding 4 is the first sentence of the paragraph round 2 corrected (its finding 1, the 3.3% reading). The round 2 fix changed the second sentence and the first bullet and kept the first sentence. No read questioned "five times".
- Finding 1 is in text no earlier read commented on.
- Round 2 and I both saw, and neither counted, the two `[wrong-band]` warnings on the crab part and the wide `axis` drag region of l11 screen 0 (its line quotes the on-axis 5.00; at the edges of the region the caption reads 5.66 and 4.10).

## Fix-pass read (round 2 fix)

Done after the blind commit, on `git diff cbc7228..94319ca -- app/content/courses/eigen/` (8 files, 24 changed strings and 12 new `mutants` entries, among them the edit outside the findings in l11 screen 9). Every row is `correct`; **0 `wrong`**. The table is appended to `docs/reviews/audit-eigen-1-3-r2.md` as `## Fix-pass read (round 2 fix)`. The one sentence of that paragraph I do fault (finding 4) is old text the fix left in place.

## Gates

- `node tools/validate.mjs`: 0 errors (6,444 warnings repo-wide; on these files only style and `[wrong-band]` warnings, listed above).
- `node tools/run-number-scripts.mjs --only eigen`: 4 of 4 passed.
- `node tools/grade-all.mjs --file <f> --code --local-cdn <pkgs>` on `l12-yield-curve.json`, `homework-2.json`, `homework-3.json`: 0 failures (5 Python widgets).
- `docs/reports/eigen-L1-3-concepts-r3.py`: 403 checks, 4 failing (findings 1 to 4), exit 1; exit 0 expected after the fix pass. Each failing check reads the sentence or test from the JSON and passes once the fix above is pasted.
- No playthrough (content unchanged).
