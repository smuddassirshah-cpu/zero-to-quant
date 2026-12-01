# Concept audit: eigen L1 to L3, round 4 (blind)

Blind commit: `9e29f82` (branch `audit-s15-eigen-r4`). Auditor: Fable, with no sight of the earlier reviews, audits, ledgers or author reports of this course until the findings below were committed.

## Files read

All 22 files of levels 1 to 3 in `app/content/courses/eigen/`: `l1-directions-that-stay`, `l2-characteristic`, `l3-eigenbasis`, `l4-where-it-settles`, `l5-perpendicular-eigenvectors`, `l6-bowls`, `l7-covariance-psd`, `l8-ellipses`, `l9-rotate-stretch-rotate`, `l10-biggest-pieces`, `l11-principal-components`, `l12-yield-curve`, `review-1` to `review-3`, `homework-1` to `homework-3`, `problems-1` to `problems-3`, `fluency-l2-characteristic`. Stage 1 (topic 1.4), so the full ledger applies.

## Sources

- Strang, *Introduction to Linear Algebra* (5th ed.): 4.4 (orthogonal matrices), 6.1 (eigenvalues), 6.2 (diagonalisation), 6.4 (symmetric matrices), 6.5 (positive definite matrices), 7.1 to 7.3 (SVD and PCA), 10.3 (Markov matrices).
- Axler, *Linear Algebra Done Right* (3rd ed.): 5.A to 5.C (5.5, 5.6, 5.10, 5.41), 7.B (7.13, 7.29 real spectral theorem).
- Horn and Johnson, *Matrix Analysis* (2nd ed.): 4.1 (Hermitian matrices), 4.2 (Rayleigh quotient), 7.1 and 7.2 (positive definite matrices, Sylvester's criterion 7.2.5).
- Trefethen and Bau, *Numerical Linear Algebra*: Lectures 4 and 5 (SVD, image of the unit sphere).
- Golub and Van Loan, *Matrix Computations* (4th ed.): 2.4 (SVD, Eckart-Young 2.4.8). Eckart and Young (1936), *Psychometrika* 1.
- Mardia, Kent and Bibby, *Multivariate Analysis*: 1.4, 2.2, 2.5, 3.2 (covariance matrices, normal contours, conditional variance), 8 (PCA).
- Jolliffe, *Principal Component Analysis* (2nd ed.): 1.1, 2.3, 3.5, 6.1.
- Litterman and Scheinkman (1991), *Journal of Fixed Income* 1 (level, slope, curvature). Ledoit and Wolf (2004), *Journal of Multivariate Analysis* 88 (singular sample covariance).
- Norris, *Markov Chains*: 1.8 (convergence, periodicity).
- NumPy reference: `numpy.linalg.eigh`, `numpy.linalg.eig`, `numpy.linalg.svd`, `numpy.cov`, `numpy.var`.

## Ledger and script

- Ledger: `docs/reports/audit-eigen-1-3-r4-ledger.md`, 4,772 rows. Verdicts: correct 4,769, imprecise 2, misleading 1, wrong 0, unverified 0. (The blind commit `8779101` had the test-6 row as `correct` with a note; it was regraded `misleading` after the overlap read, see finding 3.)
- Script: `docs/reports/eigen-L1-3-concepts-r4.py`, 501 checks, 0 failed, exit 0, two NOTE lines (findings 1 and 3, neither false as stated). Every check reads the JSON at its path. 346 are keys, slips, printed figures, Monte Carlo and mutant replays; 155 are a scan of every printed sum and product in every string of the 22 files.
- Monte Carlo, fixed seed 20261201: credit chain (400,000 loans), lazy frog (300,000), Markov matrices (400), Rayleigh bound (20,000 unit vectors), spectral theorem (500), five definiteness tests (1,500 matrices), covariance PSD and rank (300 panels), zero sample variance out of sample (500 stocks, 250 days), normal contour share (400,000 draws, three covariance matrices), regression residual (400,000), Eckart-Young (300 matrices, 12,000 rank-k competitors), PC1 maximum and raw PCA on fresh panels (200), `eigh` and `eig` behaviour (200).
- Code widgets (5): every hidden test recomputed; 37 mutants (35 mine, 2 authored) replayed through the page grader (`tools/code-runner.mjs`, Pyodide), and 31 of mine plus the 14 authored ones through the script's copy of the hidden tests. Every `byKey` line is reached by a mutant that first fails there.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 0 | 2 | 2 |
| misleading | 0 | 1 | 1 |

No `wrong` in the content and none in the round 3 fix text. New `wrong` this round: 0. Finding 3 is the one a strict reader could count under the session 14 code-line ruling; the reasons for `misleading` are under the finding.

## What was checked

- Every graded key, table cell, drag target, accept line and expression key, recomputed independently (matrix products, `numpy` eigen and singular value routines, brute force where a formula is taught).
- Every slip value, recomputed from the mistake its feedback line names (for example 0.4013 as $1 - 0.95^{10}$, 24234 as the swapped coefficients, 440.25 as the carried $p = 0.075$, 9.1 as the sign slip in $\mathbf{w}^T\mathbf{K}\mathbf{w}$).
- Every printed figure at its printed precision, including all 138 printed sums and 16 printed products found by the scan. None is false at its printed precision.
- Definitions and theorems against the sources: eigenvector, characteristic equation, trace and determinant, diagonalisation and defective matrices, Markov steady state and periodicity, spectral theorem, the five tests for positive definiteness and the semidefinite caveat, covariance as $\tfrac{1}{n}\mathbf{R}^T\mathbf{R}$, quadratic-form ellipses, SVD, Eckart-Young, PCA and its link to the SVD.
- Conventions: population variance (divide by $n$) in level 2 and sample variance ($n - 1$) in level 3, each stated where it first matters, with `np.cov`, `np.var` and `np.std` defaults named correctly; energy share against variance share, kept apart in l10, l11, review-3 and homework-3.
- Hypotheses: symmetry for perpendicular eigenvectors, independent columns for $\mathbf{R}^T\mathbf{R}$, every other eigenvalue inside the unit circle for convergence, unit length (not budget) for the least variance.
- Order widgets: each proof has one valid order.
- Fluency families: key and slips distinct on a grid of draws.
- Code feedback: which test each named mistake first fails (table below).

Mutant replay of `homework-2` `hw-sigma-code` (page grader keys):

| mistake | first fails | line shown |
|---|---|---|
| not demeaned; divides by $n - 1$; `D @ D.T` | test 1 | test-1, names all three |
| portfolios read along rows of `W`; diagonal only | test 2 | test-2, names both |
| least = smallest of the variances; largest eigenvalue; budget rule; smallest diagonal; unsorted `eig` | test 3 | test-3 |
| two-asset variance formula (authored) | test 5 | test-5, names it, 12 recomputed |
| 2 by 2 closed form for the smallest eigenvalue | test 6 | test-6, which does not name it (finding 3) |
| first pair's cross term only (authored) | test 7 | test-7, names it, 2 recomputed |
| least through `inv` or `pinv` of a singular matrix | test 8 | test-8 |
| syntax error | error | error |
| exception at run time | test 1 | test-1 |

The `l12` and `homework-3` widgets have only `test-1` and `error` lines. Every mistake those `test-1` lines name first fails test 1: not demeaned, divided by $n$, order not reversed, shares not divided, column not flipped, last $k$ pieces kept, `...` left. A program that reorders the eigenvalues but not the vectors first fails test 2 of `pca_eigen`, which has no line.

## Fix-pass read (round 3 fix)

Diff `74a1a58..5239822`, content strings of `app/content/courses/eigen/`: four files, eight changed claims.

| site | claim | verdict | basis |
|---|---|---|---|
| `homework-2` items[9].feedback.byKey.test-5 | A two-asset formula gives 12 for $(1, -1, 1)$; use matrix products | correct | $5.2 + 2 + 2(1)(-1)(-2.4) = 12$; full value 14. The authored mutant first fails test 5 in the page grader |
| `homework-2` items[9].feedback.byKey.test-7 | If you get 2, the third asset's cross terms are missing: $2(1)(-2)(0.25) + 2(1)(-2)(0.25) = -2$ | correct | $\Sigma_{13} = \Sigma_{23} = 0.25$; the mutant returns 2 and first fails test 7 |
| `homework-2` items[9].widget.mutants[3] | two-asset formula, first fails test 5 | correct | replay: `test-5` |
| `homework-2` items[9].widget.mutants[4] | first pair's cross term only, first fails test 7 | correct | replay: `test-7`. It passes test 5 because the missing terms cancel there: $2(1)(1)(0.2) + 2(-1)(1)(0.2) = 0$ |
| `homework-3` items[8].model (d), sentences 1 to 3 | Five hedges remove every exposure but need five instruments; most of the risk has two dimensions; the gain is cost and simplicity, not accuracy | correct | Bucket hedge $h_i = -s_i$ leaves zero. PC1 and PC2 carry 96.7% of yield variance and 99.5% of this book's P&L variance. The two-instrument hedge keeps 10.7%, so it is the less accurate one |
| `l2-characteristic` screens[4].explain.text | $\mathbf{S}$ shears and doubles, and keeps only the line through $(1, 0)$ | correct | $\mathbf{S} = 2\begin{pmatrix}1&0.5\\0&1\end{pmatrix}$; $\mathbf{S} - 2\mathbf{I}$ has rank 1 |
| `l4-where-it-settles` screens[4].explain.text | Settling to one limit from every start needs every other eigenvalue to satisfy $\lvert\lambda\rvert < 1$ | correct | Norris 1.8; script `l4.mc.start-does-not-matter` |
| `l4-where-it-settles` summary.ideas[2] | With $\lambda_2 = -1$ the gap flips sign each step and never shrinks | correct | gap $= c_2(-1)^k\mathbf{x}_2$ |

No `wrong`, `imprecise` or `misleading` in the fix text.

## Findings

1. `homework-3.json` | `items[8].model`, part (c), the sentence beginning "Check:" | imprecise, minor | A sum is joined by "=" although its printed addends do not add to it. | $0.42 \times 597 = 250.74$ and $0.49 \times 302.5 = 148.225$, sum 398.965. The line prints $250.7 + 148.2 = 399$; those two figures add to 398.9. The total is right at whole-number precision, so this is not `wrong` under the session 14 ruling. The script prints it as its one NOTE line. | Replace the sentence with: `Check: $0.42(597) + 0.49(302.5) = 250.74 + 148.225 = 398.965 \approx 399$ and $-0.45(597) + 0.68(302.5) = -268.65 + 205.7 = -62.95 \approx -63$.` Basis: direct products. In the JSON each backslash is doubled.

2. `l5-perpendicular-eigenvectors.json` | `screens[5].widget.options[3].why` | imprecise, minor | "any pair will do" drops the word that makes it true. | For $4\mathbf{I}$ every non-zero vector is an eigenvector, so most pairs are not perpendicular: $(1, 0)$ and $(1, 1)$ meet at 45°. The explain of the same screen says "Any orthonormal pair". | Replace with: `You expected a repeated eigenvalue to break things. $4\mathbf{I}$ still has perpendicular eigenvectors: any perpendicular pair will do.` Basis: Axler 7.29 (an orthonormal eigenbasis exists; within an eigenspace it is chosen).

3. `homework-2.json` | `items[9].feedback.byKey.test-6` | misleading, minor | The line is true, but it speaks to mistakes that never reach it and says nothing to the learner who does. | "Test 6 expects 0.6608, below every single asset's variance and above the 0.6 of $(0.5, 0.5, 0)$, whose length is not 1." A program that returns a single asset's variance, or the smallest of the given variances, first fails test 3 (page grader: `least = float(np.min(np.diag(Sigma)))` and `least = float(np.min(variances))` both give `test-3`). The programs that first fail test 6 pass the two-asset test 3 and break on three assets: a 2 by 2 closed form gives `test-6` and returns 0.7156, which also lies below every asset variance (2.0) and above 0.6. So neither bound tells that learner what went wrong. No mistake is named, so I do not grade it `wrong` under the session 14 ruling; the round 3 `test-5` line was the same kind of mismatch with a remedy stated. | Replace with: `Test 6 expects 0.6608 for three assets, the smallest eigenvalue of $\boldsymbol{\Sigma}$. A formula written out for two assets fails here; `np.linalg.eigvalsh(Sigma)[0]` works for any number. The 0.6 of $(0.5, 0.5, 0)$ is lower only because its length is not 1.` Basis: replay above; $\lambda_{\min} = 0.6607914$; $(0.5, 0.5, 0)$ scaled to length 1 has variance 1.2. A guarding mutant for test 6 is in the notes below.

### Notes for the fixer (no verdict)

- `homework-2` `hw-sigma-code` has authored mutants for tests 1, 5 and 7 only. The lines for tests 2, 3, 6 and 8 are correct and reachable (table above), but no authored mutant guards them. Mutants that the page grader routes there: test 2 `variances = np.sum(W**2 * np.diag(Sigma)[:, None], axis=0)`; test 3 `least = float(np.min(variances))`; test 6 the 2 by 2 closed form for the smaller eigenvalue; test 8 `least = float(1.0 / np.linalg.eigvalsh(np.linalg.pinv(Sigma))[-1])`.
- Test 4 (the three-asset $\boldsymbol{\Sigma}$) has no line, so the generic line shows. A $\boldsymbol{\Sigma}$ written out entry by entry for two assets first fails there.

## Overlap with earlier reads

Filled after the blind commit (`8779101`). Then opened: `docs/reviews/audit-eigen-1-3.md` (round 1: 11 findings, 3 `wrong`; its overlap table counts 14 more from `review-1.4.md` and `review-problems-1.4-c.md`), `audit-eigen-1-3-r2.md` (round 2: 6 findings), `audit-eigen-1-3-r3.md` (round 3: 4 findings), their fix passes and fix-pass reads, the three earlier ledgers (searched for my three sites), the eigen rows of `docs/reports/concept-audit-log.md` and the session 14 rulings in `DECISIONS.md`.

| | count |
|---|---|
| Found by this audit only | 3 (findings 1 to 3) |
| Found by earlier reads only | 35 (round 3: 4; round 2: 6; round 1: 11; before round 1: 14; all fixed before this read) |
| Found by both (same defect at the same site) | 0 |

New `wrong` that no earlier read found: **0** in the content and **0** in the fix-pass read of the round 3 fix. That is inside the convergence limit of one new `wrong` per three levels.

Notes on the overlap.

- None of the 21 defects of rounds 1 to 3 survives. Each fixed sentence is a `correct` row in this ledger, and the round 3 fix text is read row by row above.
- Finding 1 is the class of round 2's finding 4 (shown sums in `homework-1` and `l11`), at a site no read named. Those two were false at their printed precision (205.56 for 205.57, 2.236 for 2.235) and were counted `wrong`. This one is not: the printed terms give 398.9 and the line prints 399, right at its own whole-number precision. So it stays `imprecise`. The validator's `[shown-arithmetic]` rule does not flag it.
- Finding 2 is a row all three earlier ledgers pass as `correct` on the basis $\mathbf{D} = 4\mathbf{I}$. None weighed "any pair".
- Finding 3 is a line every round replayed. Rounds 1, 2 and 3 each ran a 2 by 2 closed form, saw it first fail test 6, and recorded the line as reached. None compared what the line says with the program that reaches it. Round 3's finding 3 made that comparison for `test-5` and `test-7` only. After the blind commit I regraded the row from `correct` (with a note) to `misleading`, because the round 3 precedent and the session 14 ruling treat a line that addresses another test's mistakes as a defect.
- `homework-2` has authored mutants for tests 1, 5 and 7 only, and `grade-all --code` checks `byKey` lines against mutants in ai-strand files only. So the tool cannot see a line like test-6 here (inbox).

## Gates

- `node tools/validate.mjs`: 0 errors (6,491 warnings repo-wide). `content/manifest.json` restored, not committed.
- `node tools/run-number-scripts.mjs --only eigen` with the venv Python: 4 of 514 scripts, 4 passed, 0 new failures.
- `docs/reports/eigen-L1-3-concepts-r4.py`: 501 checks, 0 failed, exit 0, two NOTE lines (findings 1 and 3). Finding 2 has no check: it is a wording judgement.
- Earlier concepts scripts on this commit: `eigen-L1-3-concepts.py` 446 checks, exit 0; `eigen-L1-3-concepts-r2.py` 881 checks, exit 0; `eigen-L1-3-concepts-r3.py` 800 checks, exit 0.
- `node tools/grade-all.mjs --local-cdn <pkgs> --code --file <path>`: `homework-2.json` 7 widgets and 1 code widget, 0 failures; `l12-yield-curve.json` 9 widgets and 3 code widgets, 0 failures; `homework-3.json` 6 widgets and 1 code widget, 0 failures.
- Page-grader replay of 37 mutants (`tools/code-runner.mjs`): every key as in the table under "What was checked".
- No playthrough and no voice scan: content unchanged.
- Inbox: 2 bullets appended to `docs/BACKLOG-INBOX.md` under "Raised later (audit eigen r4)".

## Fix pass

Opus fixer, branch `fix-s15-eigen-r4`, base `51bcf7d`. Content edits in three files of `app/content/courses/eigen/`; no lesson id, `course.json` or engine file touched.

1. fixed. `homework-3` `items[8].model` (c): the check now reads `$0.42(597) + 0.49(302.5) = 250.74 + 148.225 = 398.965 \approx 399$ and $-0.45(597) + 0.68(302.5) = -268.65 + 205.7 = -62.95 \approx -63$`. Basis: exact decimal products, computed twice (by hand and with Python `Decimal`): 250.74, 148.225, sum 398.965; -268.65, 205.700, sum -62.950. The residuals come from the rounded $a = 597$ and $b = 302.5$, so "$\approx$" is the honest sign. True as stated by the auditor (imprecise, not false at whole-number precision).
2. fixed. `l5-perpendicular-eigenvectors` `screens[5].widget.options[3].why` now ends "any perpendicular pair will do." Basis: $4\mathbf{I}\mathbf{v} = 4\mathbf{v}$ for every $\mathbf{v}$, so every non-zero vector is an eigenvector, but $(1, 0)$ and $(1, 1)$ meet at 45°; any perpendicular pair is an orthogonal eigenbasis (Axler 7.29). True as stated.
3. fixed differently. `homework-2` `items[9].feedback.byKey.test-6` now reads: "Test 6 expects 0.6608, the smallest eigenvalue of the three-asset $\boldsymbol{\Sigma}$. The 2 by 2 formula for the smaller eigenvalue gives 0.7156: it uses only the first two assets. `np.linalg.eigvalsh(Sigma)[0]` works for any number of assets." Basis: my mutant (the closed form $\tfrac{a+d}{2} - \sqrt{(\tfrac{a-d}{2})^2 + b^2}$ on $\Sigma_{11}, \Sigma_{22}, \Sigma_{12}$) passes tests 1 to 5 (on test 3 it gives the exact 0.5, since $\boldsymbol{\Sigma}$ is 2 by 2 there) and first fails test 6 in the page grader (`grade-all --code`, checked by setting the mutant's `test` to 7 and seeing `mutant-wrong-test: first fails test 6`). On the test 6 data $\boldsymbol{\Sigma}_{1:2,1:2} = \begin{pmatrix}5.2&-2.4\\-2.4&2\end{pmatrix}$ gives $3.6 - \sqrt{8.32} = 0.715559$; `eigvalsh` of the full $\boldsymbol{\Sigma}$ gives 0.660791 (both recomputed twice: closed form and `eigvalsh` of the block). Departs from the auditor's text by naming the value the mistake returns, in the pattern of the test-5 and test-7 lines, and by dropping the $(0.5, 0.5, 0)$ sentence, which speaks to no program that reaches test 6. True as stated (misleading, minor).

Keys or slips changed: none. Mutants added: one, `homework-2` `items[9].widget.mutants[5]` (2 by 2 closed form for the smaller eigenvalue, `test: 6`). No hidden test added; existing tests unchanged. Model passes, starter fails, the new mutant first fails test 6.

Gates:
- `validate.mjs`: 0 errors (6,491 warnings, as at base); `content/manifest.json` restored.
- Concepts scripts, venv Python: `eigen-L1-3-concepts.py` 446 checks, exit 0; `-r2.py` 881, exit 0 (its 8 NOTE lines are earlier rounds'); `-r3.py` 800, exit 0; `-r4.py` 502 checks, 0 failed, exit 0, 0 NOTE lines (the finding 1 and 3 notes no longer fire).
- `run-number-scripts --only eigen`: 4 of 514, 4 passed, 0 new failures; `--changed 51bcf7d` after the commit: 13 of 514, 13 passed, 0 new failures.
- `grade-all --code --file`: `homework-2.json` 0 failures, `homework-3.json` 0 failures; `grade-all --file l5-perpendicular-eigenvectors.json` 0 failures.
- Voice (`voice-scan.py 35`, eigen): 0 over 35 words, 0 explanations over three sentences.
- Playthrough desktop and `--mobile`: `--lesson eigen/l5-perpendicular-eigenvectors`, `--set eigen/homework-2`, `--set eigen/homework-3`, all passed.

## Fix-pass read

Range `51bcf7d..99008a4`, course folder only (l5, homework-2, homework-3; no number or concepts script changed). Read blind, before the text above. Method: each changed string is a row; numbers recomputed in the venv Python (exact decimals and NumPy 2.0.2); the six `mutants` of `risk_from_returns` replayed against the eight hidden tests in the venv and through `grade-all --code --file homework-2.json` (Pyodide, 0 failures).

| # | Site | Claim | Verdict | Basis |
|---|---|---|---|---|
| 1 | `l5-perpendicular-eigenvectors.json`, choice `broken`, `why` | $4\mathbf{I}$ still has perpendicular eigenvectors: any perpendicular pair will do | correct | $4\mathbf{I}\mathbf{v} = 4\mathbf{v}$ for every $\mathbf{v}$, so every non-zero vector is an eigenvector and any two perpendicular non-zero vectors serve (Axler, *Linear Algebra Done Right*, 7.29, real spectral theorem: no distinctness hypothesis). The old "any pair" was false for a non-perpendicular pair. |
| 2 | `homework-2.json`, `byKey.test-6`, sentence 1 | Test 6 expects 0.6608, the smallest eigenvalue of the three-asset $\boldsymbol{\Sigma}$ | correct | Run: $\boldsymbol{\Sigma}$ = [[5.2, -2.4, 0.2], [-2.4, 2, 0.2], [0.2, 0.2, 2]], `eigvalsh` gives 0.66079142, 2.05326575, 6.48594284; the test expects 0.6607914. |
| 3 | same, sentence 2 | The 2 by 2 formula for the smaller eigenvalue gives 0.7156: it uses only the first two assets | correct | Derivation and run: $(5.2 + 2)/2 - \sqrt{1.6^2 + 2.4^2} = 3.6 - \sqrt{8.32} = 0.71555898$; equals `eigvalsh(Sigma[:2, :2])[0]`. |
| 4 | same, sentence 3 | `np.linalg.eigvalsh(Sigma)[0]` works for any number of assets | correct | NumPy reference, `numpy.linalg.eigvalsh`: eigenvalues returned in ascending order for any symmetric $n \times n$ input, so index 0 is the smallest. |
| 5 | same, as a `test-6` line | The named mistake first fails test 6 | correct | Run: the 2 by 2 formula program passes tests 1 to 5 and 7, fails 6 and 8, so its first failure is 6. `grade-all --code --file` reports no `mutant-wrong-test`. |
| 6 | `homework-2.json`, `mutants[5]` (`test: 6`, symptom "smaller eigenvalue from the 2 by 2 formula, first two assets only") | The program is the named mistake and its first failing test is 6 | correct | Run: results T T T T T F T F. The other five mutants still first fail their stated tests (1, 1, 1, 5, 7); the solution passes 8 of 8 and the starter fails all. |
| 7 | `homework-3.json`, longform `model`, (c) check, first equation | $0.42(597) + 0.49(302.5) = 250.74 + 148.225 = 398.965 \approx 399$ | correct | Exact decimals: 250.74, 148.225, sum 398.965. The old 250.7 + 148.2 = 398.9 did not sum to the printed 399. |
| 8 | same, second equation | $-0.45(597) + 0.68(302.5) = -268.65 + 205.7 = -62.95 \approx -63$ | correct | Exact decimals: -268.65, 205.7, sum -62.95. The old -268.7 was false at its precision (-268.65 rounds to -268.6 or -268.7 only by convention, and -268.7 + 205.7 is -63.0 exactly, hiding the rounding). |

Rows 8: correct 8, wrong 0, imprecise 0, misleading 0, unverified 0.

Gates on this read: validator 0 errors; `run-number-scripts --changed 51bcf7d` 13 of 514, 13 passed; voice scan 0 and 0; `grade-all --code --file homework-2.json` 0 failures.

Follow-ups: none.
