# Concept audit: eigen L4 (Factorisations at work), round 2 (blind)

Blind commit: a8b6f97 (branch `audit-s15-eigen-4-r2`). Auditor: Fable, with no sight of the earlier reviews, audits, ledgers, author reports or the inbox until the ledger, the script and the findings below were committed.

## Files read

All of `app/content/courses/eigen/`: `l13-same-map-new-basis.json`, `l14-continuous-time.json`, `l15-matrix-square-root.json`, `l16-correlated-normals.json`, `l17-best-possible-inverse.json`, `review-4.json`, `homework-4.json`, `problems-4.json`. No fluency file belongs to lessons 13 to 17 (the only one in the course is for lesson 2). `course.json` and `curriculum.json` were read for the level map, the stage (Stage 1, full ledger) and the pointer checks. Pointer targets were opened only at the sentence pointed to: eigen lessons 3, 5, 6, 7 and 8, `least-squares/course.json`, `limits-thm` lessons 14 and 15.

## Sources

- Strang, *Introduction to Linear Algebra* (5th ed.): 6.1 and 6.2 (eigenvalues, diagonalising, similar matrices), 6.3 (systems of differential equations, $e^{At}$, stability), 6.4 and 6.5 (symmetric and positive definite matrices, $LDL^T$), 4.2 and 4.3 (projections, normal equations), 7.4 (pseudoinverse), 8.2 (change of basis).
- Horn and Johnson, *Matrix Analysis*: 1.3 (similarity and its invariants).
- Golub and Van Loan, *Matrix Computations* (4th ed.): 4.2 (Cholesky, Theorem 4.2.7), 5.5 (rank-deficient least squares, pseudoinverse, truncation). Higham, *Accuracy and Stability of Numerical Algorithms*: 10.3 (semidefinite Cholesky).
- Anderson, *An Introduction to Multivariate Statistical Analysis*: 2.3 to 2.5 (multivariate normal, linear maps, conditional law), Theorem 3.3.3 (quadratic form is chi-squared). Casella and Berger, *Statistical Inference*: 4.5 (bivariate normal), exercise 4.47 (uncorrelated normals that are dependent). Mardia, Kent and Bibby, *Multivariate Analysis*: 1.6, 2.2 (Mahalanobis distance).
- Norris, *Markov Chains*: 2.1 (Q-matrices, $P(t) = e^{tQ}$), 3.5 (invariant distributions).
- Glasserman, *Monte Carlo Methods in Financial Engineering*: 2.3.3 (Cholesky generation). Hull, *Options, Futures and Other Derivatives*: ch. 22 (VaR). Rebonato and Jäckel (1999), spectral repair of a correlation matrix.
- Engine behaviour: `app/js/engine/widgets/code.js` (key `error` or `test-N` of the first failing test), `slider.js` (key band graded before slip bands), `tools/code-runner.mjs` (mutants).

## Ledger and script

- Ledger: `docs/reports/audit-eigen-4-r2-ledger.md`, 1,553 rows: correct 1,542, wrong 7, imprecise 4, misleading 0, unverified 0. The 7 `wrong` rows sit at 5 sites (findings 1 to 5) and the 4 `imprecise` rows are findings 6 to 9.
- Script: `docs/reports/eigen-L4-concepts-r2.py`. It reads each JSON value or string at its path and tests it against a figure recomputed in the script. 660 checks, 10 failing, and the 10 are exactly the 9 findings (finding 4 has two checks). It exits 1 until the content is fixed.
- Monte Carlo and simulation, fixed seeds: the two-variable tail $e^{-d^2/2}$ (4 million draws, separated from the one-variable tail by more than 20 standard errors); day B rarer than day A; conditional mean and sd at $x = -3$; $Y = SX$ uncorrelated but dependent; room for the stock to rise in the stress test; sd of the 1% quantile over 200 seeds of 100,000 days (157, against the printed "about £150"); stability of the truncated pseudoinverse under $10^{-8}$ noise, and its flip when a singular value sits at the cut.
- Code widgets: 68 programs run through the page grader (`tools/grade-all.mjs --code`, local Pyodide 0.27.7). 46 are wrong programs built from the JSON solutions; 22 are probes of the `byKey.error` line (a syntax error and a run-time error for each of the 11 widgets). Every solution passes and every starter fails.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 5 | 5 |
| imprecise | 0 | 4 | 4 |
| misleading | 0 | 0 | 0 |

No definition, theorem, method, convention or graded key is wrong. Every one of the 5 `wrong` findings is `wrong` only by a session 14 ruling: two are feedback lines whose named mistake stops at an earlier test, and three are figures carried from a rounded printed input. The fix-pass read of the round 1 fix found 0 `wrong`.

## What was checked

- Every graded key, table cell, slip value, accept line and option, recomputed from the screen's own inputs, and each slip from the mistake its line names.
- Every printed figure at its printed precision, against the exact value and against the item's own printed inputs. Two ties were left as correct: $\tfrac12(0.3679 \pm 0.0498)$ in l14 screen 3 is 0.20885 and 0.15905 from the printed inputs, and the exact values round to the printed 0.2088 and 0.1590.
- Theorems and "always, never, every, only" claims: similarity invariants and their insufficiency; $e^{At}$ by series and by eigenvalues; stability by the real parts; existence and uniqueness of the Cholesky factor; $\mathrm{Cov}(L z) = LL^T$; the Mahalanobis tail; the conditional normal; zero correlation and independence; the four pseudoinverse facts (minimum norm, both projections, the full-rank formulas, $A^+ = A^{-1}$).
- Conventions: column-stochastic generators with columns adding to 0, stated on each screen that uses one; 252 days; 2.33 for 99%; $\%^2$ units; `Z @ L.T` for draws in rows; a relative cut-off `tol` times the largest singular value.
- Code feedback: each `byKey.test-N` line against a mutant that makes the named mistake; each `byKey.error` line against a program that does not load and one that fails at run time. `how` lines against the test lists.
- Pointers: lessons 3, 5, 6, 7, 8 and 15 of this course; Orthogonality and Least Squares lessons 6 (The projection matrix) and 10 (The normal equations); Distributions and Limit Theorems; topic 1.5. All name a lesson or course that exists with that number and title, and the target holds the fact pointed to.
- Not checked in a browser: the order, tap, drag and slider widgets were read against their keys, not played.

## Fix-pass read (round 1 fix)

Range `82ea17c..8f39b65`, content strings of the course folder. One row per changed claim.

| site | claim | verdict | basis |
|---|---|---|---|
| homework-4 `items[0].feedback.correct` | $\mathbf{B}^2$ has eigenvalues 1, 4, 16, so its trace is 21 | correct | $\mathbf{B}^2 = \mathbf{M}^{-1}\mathbf{A}^2\mathbf{M}$; $1 + 4 + 16 = 21$ |
| all 11 code widgets, `feedback.byKey.error` | "Your code did not load. Check the brackets, colons and indentation" | correct | page grader: a syntax error stops before the tests (key `error`); a `NameError` inside the function is a failed test 1, so the line is load-only (22 probes) |
| homework-4 `items[8]` test 7, `how`, mutant, `byKey.test-7` | a matrix of entries $10^{-10}$; compare with `tol` times the largest | correct | solution passes, starter fails; the absolute cut-off first fails test 7; $2 \times 10^{-10} < 10^{-8}$ |
| homework-4 `items[10]` mutants, `byKey.test-1` | an `IndexError` means `full_matrices=False` is needed | correct | the full-`U` program first fails test 1 with an `IndexError`; the absolute cut-off first fails test 10 |
| l14 `screens[10].prose` | $e^{\mathbf{Q}t}$ is a Markov matrix for every $t \ge 0$ | correct | Norris 2.1; columns add to 1 and entries stay non-negative at $t = 0, 0.1, 1, 5, 60$ |
| l15 `objectives[2]`, `screens[8].explain.text`, `summary.ideas[2]` | no factor "with a positive diagonal" | correct | Golub and Van Loan Thm 4.2.7; $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ has the factor $\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$ with a zero on the diagonal |
| l15 `screens[1].feedback.correct`, `explain.text` | for normal draws the covariance fixes the cloud | correct | a normal law is fixed by its mean and covariance (Anderson 2.3) |
| l15 `screens[10].explain.text` | the 1% quantile is noisy by about £150 | correct | sd over 200 seeds 157; $\sqrt{p(1-p)/n}/f(q) = 155$ |
| l16 `screens[5].explain.text` | the spread is the vertical error, the residual of least squares | correct | conditional sd of $Y$ given $X$ is the residual sd of the regression of $Y$ on $X$ |
| l16 `screens[8].hints[0].text` | $\mathbf{d}^T\boldsymbol{\Sigma}^{-1}\mathbf{d} = \mathbf{d}^T\mathbf{w}$ with $\boldsymbol{\Sigma}\mathbf{w} = \mathbf{d}$, $\mathbf{d} = \mathbf{x} - \boldsymbol{\mu}$ | correct | substitution; the mutant that ignores $\boldsymbol{\mu}$ fails test 3 |
| l16 `quiz[3].widget.wrong[2]`, `byKey.mean` | slip 2.375 halves the total 4.75 once | correct | $4.75 / 2 = 2.375$; it is outside the key band |
| l17 `screens[1].prose`, `quiz[2].feedback.correct` | Orthogonality and Least Squares, lesson 10 (The normal equations) | correct | `least-squares/course.json`: course name and `l10-normal-equations` title match |
| l17 `screens[1].explain.text` | `inv` raises `LinAlgError: Singular matrix` | correct | NumPy 2.0.2 on $\begin{pmatrix} 14 & 14 \\ 14 & 14 \end{pmatrix}$: the pivot is exactly zero |
| l17 `screens[5].prose` | Orthogonality and Least Squares, lesson 6 (The projection matrix) | correct | `l6-projection-matrix` title matches; $\mathbf{X}\mathbf{X}^+$ is idempotent and symmetric |
| l17 `screens[6].hints[2].text` | the leftover is about 0.6 | correct | $|\mathbf{u}_2 \cdot \mathbf{y}| = 0.598$ |
| l17 `screens[6].feedback.byKey.err` | the columns are independent in exact arithmetic | correct | $\sigma_2 = 4.2 \times 10^{-7} > 0$ |
| l17 `screens[7].prose` | check against the normal equations | correct | the derivation that follows is $(\mathbf{A}^T\mathbf{A})^{-1}\mathbf{A}^T$ |
| l17 `screens[8]` test 8, `how`, mutant, `byKey.test-8` | singular values all below `tol`; use `tol` times the largest | correct | solution passes; the absolute cut-off first fails test 8 |
| l17 `screens[10].explain.text` | stable with a cut-off, unless a singular value sits near the cut | correct | 300 perturbed runs: change below $10^{-4}$ with the cut, above $10^3$ without; at the cut the value is kept in about half the runs |
| l17 `quiz[2].widget.options[2].why` | $\mathbf{A}\mathbf{A}^T$ is singular for a tall matrix; the product would be tall | correct | $\mathbf{A}\mathbf{A}^T$ is $m \times m$ of rank at most $n < m$ |

Fix-pass read: 20 rows, 0 `wrong`, 0 `imprecise`. Two of this round's findings sit on screens the fix touched (6: l14 screen 10; 2 and 1: homework item 10), but in sentences the fix did not write.

## Findings

Pattern: file | JSON path | severity, tag | problem | evidence and basis | exact fix.

1. `homework-4.json` | `items[10].feedback.byKey.test-11` | wrong, minor | The line names a mistake that stops at an earlier test. It says "count the singular values above the cut-off, not all of them", but a program that counts all of them fails test 2 first, so it is shown the test 2 line. | Page grader: the solution with `len(s)` in place of `int(keep.sum())` "first fails test 2, not test 11" (script `mutant:homework-4.json#items[10].widget byKey.test-11`). A count taken at the default cut-off, `int((s > 1e-10 * s.max()).sum())`, passes tests 1 to 10 and first fails test 11. Ruling (session 14): a `byKey.test-N` line whose named mistake first fails another test is `wrong`. | Replace the line with: "Test 11 expects 3 kept at the cut-off 1e-5. Count the singular values above the `tol` you were given, not above the default."
2. `homework-4.json` | `items[10].feedback.byKey.test-5` | wrong, minor | The line names "a part along the parity direction", but weights with such a part fail test 1 (the straddle) or test 4 (the covered call) first. No natural mistake reaches test 5. | Page grader: adding $0.5\,(100, -1, 1, -1)$ to the weights "first fails test 1, not test 5"; dropping the bond column fails test 4; rounding the weights to 6 places fails test 7; ridge and `eigh` variants fail tests 4 and 12. Only a part below $10^{-8}$ passes tests 1 and 4 and then fails test 5. Same ruling as finding 1. | Delete `byKey.test-5` and move its content to test 4. Replace `byKey.test-4` with: "Test 4 wants the shortest exact fit of the covered call. The stock minus a call fits too, but it is longer: it has a part along the parity direction $(100, -1, 1, -1)$, which pays nothing."
3. `l16-correlated-normals.json` | `screens[2].feedback.byKey.r1c1` and `screens[2].hints[2].text` | wrong, minor | The printed quotient does not follow from the printed input. $(-1 - 0.75 \times 2)/1.299 = -1.92456$, which is $-1.9246$ at four places, not $-1.9245$. | The exact value is $-2.5/\sqrt{1.6875} = -1.92450$, so the key $-1.9245$ and its band are right; only the two lines that divide by the rounded 1.299 are false as printed. Ruling: a printed figure is judged against the item's own printed inputs. Script `l16.s2.printed-quotient`. | `byKey.r1c1`: "$w_2 = (-1 - 0.75 \times 2)/\sqrt{1.6875} = -1.9245$. With the rounded 1.299 you get $-1.9246$, which is also accepted." `hints[2].text`: "$1.299w_2 = -1 - 1.5 = -2.5$, so $w_2 \approx -1.925$. To four places it is $-1.9245$, using $L_{22} = \sqrt{1.6875}$."
4. `l15-matrix-square-root.json` | `screens[10].hints[1].text` and `screens[10].hints[2].text` | wrong, minor | Two steps of the hint chain do not follow from their printed inputs. The root of the printed 0.000171 is 0.01308, not 0.01309, and $0.01309 \times 1{,}000{,}000$ is 13,090, not 13,093. | Exact: $0.0432/252 = 0.00017143$, root $0.013093$, so £13,093 and the key £30,507 are right. A learner who follows the hint with its own figures reaches £13,090 and £30,500, inside the band but not the printed numbers. Script `l15.s10.printed-root`, `l15.s10.printed-product`. | `hints[1].text`: "$0.0432 / 252 = 0.00017143$, whose root is $0.013093$." `hints[2].text`: "$0.013093 \times 1{,}000{,}000 = £13{,}093$ a day. Times 2.33 is about £30{,}507."
5. `homework-4.json` | `items[9].model`, part (a) | wrong, minor | The model answer prints $1.3994^2 = 1.9584$. $1.3994^2 = 1.95832$, which is 1.9583. | The exact $L_{32}^2 = 0.3721/0.19 = 1.95842$, so $-1.768$ is right either way; the middle step is false from its printed input. Script `hw.long.a.printed-square`. Every other figure of the model (0.4359, $-1.3994$, $-0.2$, 0.62, $-0.177$, 0.779, 0.233, 0.352, £5,930, £13,800, 7, 6.58, 3%) was recomputed and is correct. | Replace the sentence with: "The last pivot needs $L_{33}^2 = 1 - 0.81 - L_{32}^2 = 1 - 0.81 - 0.3721/0.19 = 1 - 0.81 - 1.9584 = -1.768$."
6. `l14-continuous-time.json` | `screens[10].prose` | imprecise, minor | The screen never prints $\mathbf{Q}$ or its rates. The hints use its eigenvectors, and two feedback lines say "0.1 is the rate" and "which the 0.3 rate allows", figures the learner has not been shown. | The prose gives only the eigenvalues 0 and $-0.4$; the entries appear in hidden tests of the two code screens. The key is still determined, from the eigenvalue and the canvas steady line 0.75, so the answer is not in doubt. Script `l14.s10.Q-printed`. | In the prose, replace "Each column adds to 0." with: "Here $\mathbf{Q} = \begin{pmatrix} -0.1 & 0.3 \\ 0.1 & -0.3 \end{pmatrix}$: Good turns Bad at rate 0.1 a year, and Bad recovers at rate 0.3. Each column adds to 0."
7. `l15-matrix-square-root.json` | `screens[9].widget.how` | imprecise, minor | "Three compare the sample covariance of 10,000 draws" miscounts the tests. Two compare the covariance, one the sample means and one the correlation, so the line also leaves one of the six tests unexplained. | Tests 3 and 4 call `np.cov`, test 5 calls `.mean(axis=0)`, test 6 calls `np.corrcoef`. Script `l15.s9.how-covariance-count`. | Replace the sentence with: "Four use 10,000 draws within a stated tolerance: two compare the sample covariance, one the sample means and one the correlation."
8. `l15-matrix-square-root.json` | `screens[4].hints[1].text` | imprecise, minor | "The second pivot is $5 - 3 \times \tfrac13 \times 3 / 3$" has the right value, 4, but it is not the elimination step the screen describes. | Row 2 minus $\tfrac13$ of row 1 gives $5 - \tfrac13 \times 3 = 4$ (Strang 2.2, 6.5). Script `l15.s4.hint-pivot-expression`. | "The second pivot is $5 - \tfrac13 \times 3$, which is 4."
9. `l13-same-map-new-basis.json` | `screens[6].explain.text` | imprecise, minor | "A rotation keeps no direction, so it has no real eigenvector" drops the angle. A half turn keeps every line, with eigenvalue $-1$, and a full turn is the identity. | Strang 6.1: the rotation by $\theta$ has eigenvalues $\cos\theta \pm i\sin\theta$, real when $\theta$ is 0 or 180 degrees. The claim is true of the quarter turn on the screen. Script `l13.s6.rotation-claim-scoped`. | Replace the first sentence with: "This quarter turn keeps no direction, so it has no real eigenvector."

Noted, not findings:

- l14 `screens[6].hints[1].text` has a stray factor, "$\tfrac12e^{-1}(1)(1) \cdot 1$"; the value is right.
- l16 screen 6 plots 160 dots of $(X, SX)$ with 87 on $y = x$ and 73 on $y = -x$, a sample correlation of 0.23. The screen's claim is about the population, which is 0.
- l14 screen 8: a solution without `np.real` passes, because complex entries with a zero imaginary part compare equal. That is not a wrong program.
- homework item 10, `byKey.test-6` names no mistake and none of the 18 programs tried reached test 6 first. It is a true description of the test.
- l15 screen 8, `hints[0]` says "lesson 15's recipe" on a screen of lesson 15 itself. The number and title are right.

## Overlap with earlier reads

Read after the blind commit 59e73b6: `docs/reviews/audit-eigen-4.md` (round 1, with its fix pass), its ledger `docs/reports/audit-eigen-4-ledger.md` at the sites of this round's findings, and the findings list of `docs/reviews/review-problems-eigen-4.md`. The round 1 audit records the older reads (delta reviews, band triage, percent keys); none touches a site below.

| | count | which |
|---|---|---|
| found by this audit only | 8 | findings 1 to 7 and 9 (5 wrong, 3 imprecise) |
| found by earlier reads only | 20 | the 16 findings of round 1 and the 4 older ones it lists. All were fixed before this read; the 16 are the rows of the fix-pass read above and read correct here |
| found by both | 1 | finding 8: round 1 named the pivot expression of l15 `screens[4].hints[1]` in its notes as clumsy, without counting it |

New `wrong` (no earlier read named the defect at the site): 5, all minor (findings 1 to 5). The round 1 ledger passed each of the seven rows as `correct`. For finding 3 its basis even records "with the printed 1.299 the quotient is -1.9246, inside the cell tolerance 0.003": the same fact under a different reading, so it counts as new under the strict count. Findings 1 and 2 were passed there on "one wrong program per test line"; the programs used were not the mistakes the two lines name.

Round 1 notes that this round also made, as notes: "lesson 15's recipe" inside lesson 15, and the solution without `np.real` that passes.

## Gates

At a8b6f97 plus this audit's three files; no content was edited. Commands run from `app/`.

| gate | result |
|---|---|
| `node tools/validate.mjs` | 0 errors (6,501 warnings, none new); `content/manifest.json` restored |
| `run-number-scripts.mjs --only eigen` | 4 of 514 scripts, 4 passed, exit 0 |
| `docs/reports/eigen-L4-concepts-r2.py` (this round) | 660 checks, 10 failed, exit 1: the 10 are findings 1 to 9 (finding 4 has two checks); 68 programs through the page grader |
| `docs/reports/eigen-L4-concepts.py` (round 1) | 351 checks, exit 0 |
| `eigen-L1-3-concepts.py`, `-r2`, `-r3`, `-r4` | exit 0 each (446, 881, 800, 502 checks) |
| `grade-all.mjs --code --file` l14, l15, l16, l17 | 2 Python widgets each, 0 failures, exit 0 |
| `grade-all.mjs --code --file` homework-4 | 3 Python widgets, 0 failures, exit 0 |
| `grade-all.mjs --file` l13, review-4, problems-4 (keys and slips) | 0 failures, exit 0 |

No playthrough was run: this audit changed no content file.

Inbox: 2 bullets appended to `docs/BACKLOG-INBOX.md` under "Raised later (audit eigen 4-r2)".

## Fix pass

Opus fixer, branch `fix-s15-eigen-4-r2`, base 6365945, content commit 9fc75b4. Each basis below is my own run or derivation (venv NumPy 2.0.2, exact fractions, and the page grader under local Pyodide 0.27.7).

1. fixed differently. Basis: under Pyodide, `len(s)` first fails test 2, while `int(np.linalg.matrix_rank(A))` and `int((s > tol).sum())` both first fail test 11 (KEYED keeps the 0.00008 value under both). New `byKey.test-11`: "Test 11 expects 3 kept at the cut-off 1e-5 times the largest. Count the singular values that cut keeps, not those above `tol` alone or the rank from `np.linalg.matrix_rank`." It names the two mistakes that reach test 11, not the default-cut count the auditor proposed.
2. fixed. Basis: test 4 checks each weight to 1e-6, so a parity part $c\,\mathbf{p}$ passes it only if $100c < 10^{-6}$; test 5 then sees at most $10003c < 10^{-4}$, and no natural program sits in that window. A parity part of 0.5 first fails test 1 under Pyodide. `byKey.test-5` deleted; `byKey.test-4` now ends "...but it is longer: it has a part along the parity direction $(100, -1, 1, -1)$, which pays nothing." Check: $(0, 1, -1, 0) \cdot \mathbf{p} = -2 \ne 0$, and removing that part gives the test 4 key $(200, 10001, -10001, -2)/10003$.
3. fixed differently. Choice: exact inputs, because screen 3 squares the same $w_2$ (3.7037 is $1.92450^2$; $1.9246^2 = 3.7041$) and the key $-1.9245$ is exact. The prose now says once that 1.299 is $\sqrt{1.6875}$ rounded and that the figures use the exact root. Hints 1 and 2 and `byKey.r1c1` divide by $\sqrt{1.6875}$; `r1c1` adds that the rounded 1.299 gives $-1.9246$, inside the 0.003 band. Basis: $-2.5/\sqrt{1.6875} = -1.924501$, $-2.5/1.299 = -1.924557$; the Cholesky solve gives $(2, -1.9245009)$.
4. fixed. Choice: exact inputs, printed to enough places. $0.0432/252 = 0.000171428$ (printed 0.00017143), root $0.0130931$ (printed 0.013093), times £1m is £13,093.07, and $2.33 \times 13{,}093 = 30{,}506.7$, the £30,507 of the key and accept line. No statement is needed, since 0.0432 is exact ($3 \times 0.0144$).
5. fixed. Choice: exact square. $L_{32}^2 = 0.61^2/0.19 = 3721/1900 = 1.958421$, so the line reads "$1 - 0.81 - L_{32}^2 = 1 - 0.81 - 0.3721/0.19 = 1 - 0.81 - 1.9584 = -1.768$" ($0.19 - 1.958421 = -1.768421$). $1.3994^2 = 1.958320$ is no longer printed.
6. fixed. Basis: $\mathbf{Q} = \begin{pmatrix} -0.1 & 0.3 \\ 0.1 & -0.3 \end{pmatrix}$ has column sums 0, eigenvalues 0 and $-0.4$ and steady state $(0.75, 0.25)$, matching the canvas (Norris 2.1). The prose prints it and names the two rates.
7. fixed differently. Basis: tests 3 and 4 call `np.cov`, test 5 `.mean(axis=0)`, test 6 `np.corrcoef`, test 1 the shape, test 2 the seeded draws. The `how` line takes the auditor's sentence and adds "One checks the shape of the output.", so all six tests are described.
8. fixed. Basis: row 2 minus $\tfrac{3}{9}$ of row 1 of $\begin{pmatrix} 9 & 3 \\ 3 & 5 \end{pmatrix}$ gives the pivot $5 - \tfrac13 \times 3 = 4$ (Strang 2.2).
9. fixed. Basis: the rotation by $\theta$ has eigenvalues $e^{\pm i\theta}$; at 180 degrees NumPy gives $-1, -1$. The screen's $\mathbf{R}$ is the quarter turn, so the claim now reads "This quarter turn keeps no direction".

Keys and slips changed: none. Recomputed twice: the l16 key $-1.9245$ (exact quotient and Cholesky solve) and the l15 key £30,507 (from 13,093 and from the exact root).

Mutants (homework item 11, `items[10].widget.mutants`, 14 entries, each first failing its test under Pyodide; `grade-all --code --file homework-4.json` 0 failures): full `U` (1, kept), normal equations (1), every singular value counted (2), the fit returned as the residual (3), bond column dropped, giving stock minus a call (4), a dropped singular value guarded with 1 instead of a zero reciprocal (6), fit minus target (7), reciprocals sized by the number of instruments (8), rank as instruments minus dropped values (9), absolute cut-off (10, kept), count from `np.linalg.matrix_rank` (11), count compared with `tol` alone (11), cut-off fixed at 1e-5 (12), `np.linalg.pinv` (13). Every remaining `byKey.test-N` line now has a recorded mutant. The test 6 mutant is new: no earlier read found a program that reaches test 6 first. `byKey.test-6` gains one sentence naming it: "A dropped singular value needs $1/\sigma$ set to zero: any other value adds a part along the parity direction, which pays nothing." The extra term is $(\mathbf{u}_4 \cdot \mathbf{y})\mathbf{v}_4$, zero for an exact fit and not for the digital. Item 10 (`items[9]`) has no code widget; item 9's single line, `byKey.test-7`, keeps its recorded mutant and passes. No hidden tests added.

Checks updated in `docs/reports/eigen-L4-concepts-r2.py` to read the new text: the l15 printed root (now at the printed precision, plus the printed quotient), the l16 quotients (exact and rounded, the stated choice, the hints), the homework printed square, and the item 11 mutant table (test 11's two mistakes, the parity part now expected at test 1, test 6). New checks: `test-5` deleted, and every `byKey.test-N` line has a mutant in the JSON.

Gates (from `app/`):

| gate | result |
|---|---|
| `eigen-L4-concepts-r2.py` | 670 checks, 0 failed, 70 mutants through the page grader, exit 0 |
| `eigen-L4-concepts.py` (round 1) | 350 checks, exit 0 (one fewer: it loops over the `byKey` test lines, and `test-5` is gone) |
| `eigen-L1-3-concepts.py`, `-r2`, `-r3`, `-r4` | exit 0 each (446, 881, 800, 502) |
| `run-number-scripts --changed 6365945` | 13 of 514, 13 passed; `--only eigen` 4 passed |
| `validate.mjs` | 0 errors, no warning at an edited site; manifest restored |
| voice scan 35 | 0 and 0 |
| `grade-all --code --file` homework-4, l13, l14, l15, l16 | 0 failures each |
| playthrough l13, l14, l15, l16, homework-4, desktop and `--mobile` | all passed |
