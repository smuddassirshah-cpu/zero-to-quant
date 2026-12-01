# Concept audit: eigen L4, round 3 (blind)

Blind commit: b103234 (branch `audit-s15-eigen-4-r3`). No earlier review, audit, ledger, author report or inbox was opened before the ledger and findings below were written.

## Files read

`app/content/courses/eigen/`: `l13-same-map-new-basis.json`, `l14-continuous-time.json`, `l15-matrix-square-root.json`, `l16-correlated-normals.json`, `l17-best-possible-inverse.json`, `review-4.json`, `homework-4.json`, `problems-4.json`. No fluency file belongs to L4 (the only one in the course is for l2). Stage 1 (topic 1.4), so the ledger is the full one.

## Sources

- Strang, *Introduction to Linear Algebra* (4th ed.): 6.1 and 6.2 (eigenvalues, diagonalisation), 6.3 (systems of differential equations, stability, the matrix exponential), 6.5 (positive definite matrices, pivots), 6.6 (similar matrices), 7.1 and 7.3 (SVD, pseudoinverse).
- Horn and Johnson, *Matrix Analysis*: 1.3 (similarity invariants).
- Golub and Van Loan, *Matrix Computations* (4th ed.): 4.2.3 and 4.2.8 (Cholesky, the semidefinite case), 5.5 (rank-deficient least squares, numerical rank).
- Casella and Berger, *Statistical Inference*: 4.5 (bivariate normal, conditional mean and variance).
- Mardia, Kent and Bibby, *Multivariate Analysis*: 2.2 and 3.2 (Mahalanobis distance, the quadratic form is chi-square).
- Blitzstein and Hwang, *Introduction to Probability*: 7.5 (multivariate normal, uncorrelated against independent).
- Norris, *Markov Chains*: 2.1 (generators and $e^{tQ}$).
- Glasserman, *Monte Carlo Methods in Financial Engineering*: 2.3.3 (Cholesky for correlated normals).
- Hull, *Options, Futures and Other Derivatives*: the model-building VaR chapter.
- Rebonato and Jäckel (1999), eigenvalue clipping of a correlation matrix.

## Ledger and script

- Ledger `docs/reports/audit-eigen-4-r3-ledger.md`: 1,678 rows. Verdicts: correct 1,670, imprecise 7, misleading 1, wrong 0, unverified 0. The 8 rows that are not `correct` make the 5 findings below (finding 3 covers 4 rows).
- Script `docs/reports/eigen-L4-concepts-r3.py`: 398 checks native, 473 with `--local-cdn` (74 programs replayed through the page grader under Pyodide). Exit 0 both ways. Every check loads the JSON and tests the value or string at its path. Monte Carlo runs use fixed seeds.

## Verdict

| severity | serious | minor |
|---|---|---|
| wrong | 0 | 0 |
| imprecise | 0 | 4 |
| misleading | 0 | 1 |

No `wrong` in the level and none in the round 2 fix. All five findings are wording that changes no graded answer.

## What was checked

- Every key, slip value, accept line, option, why, hint, feedback line and explain line of the eight files, against a recomputation (ledger).
- Every printed figure at its printed precision, from the inputs its screen names. One class of tie was found (finding 3). The l15 console figure, −30514, reproduces with `default_rng(2024)`; 40 fresh seeds give a quantile sd of £162, so "about £150" holds.
- Empirical claims by simulation: similarity invariants (300 random pairs); stability from real parts and the slow mode's rate (400 random systems); $\mathbf{X}e^{\boldsymbol{\Lambda}t}\mathbf{X}^{-1}$ against the series (100 matrices); $e^{\mathbf{Q}t}$ is a Markov matrix on a grid of $t$; pivots against the Cholesky diagonal (200 matrices); $\mathrm{Cov}(\mathbf{L}\mathbf{z})$ and $\mathrm{Cov}(\mathbf{L}^T\mathbf{z})$ (400,000 draws); the tail $e^{-d^2/2}$ (4,000,000 and 2,000,000 draws); the conditional mean and sd (a window at $x = -3$ and one at $x = 0.5$); $Y = SX$ is normal, uncorrelated and dependent; the pseudoinverse identities (100 matrices); the cut-off under perturbed data (300 copies); the 2 by 2 trace and determinant test (2,000 matrices).
- Code widgets (11): each solution passes, each starter fails, each `how` line counts its tests. All 16 authored mutants first fail their named test. For each of the 14 `byKey.test-N` lines in L4 (l17 screen 9 test 8; homework-4 item 9 test 7; homework-4 item 11 tests 1 to 4 and 6 to 13) one to three wrong programs were written here from the mistake the line names: 27 programs, each first fails the test its line belongs to, natively and under Pyodide. Nine programs using a method the lessons warn against (entrywise exponential, transposed factor, no cut-off, normal equations on duplicate columns, z-scores only, no positive-definite check) all fail.
- Test 5 of homework-4 item 11 has no `byKey` line and needs none: a program that passes test 4 (weights within 1e-6) passes test 5.
- Cross references: lessons 3, 5, 6, 7 and 8 of this course hold what L4 says they hold; Orthogonality and Least Squares lessons 6 and 10 carry the titles quoted; Distributions and Limit Theorems l14 proves the normal case of "uncorrelated means independent", and its l15 gives the polar change of variables behind $e^{-d^2/2}$.

Observations that are not findings: l15 screen 9 hint 1 says "Follow lesson 15's recipe" inside lesson 15 (true, but "this lesson's recipe" reads better). The 160 plotted dots of l16 screen 7 have sample correlation 0.23 (88 on $Y = X$, 72 on $Y = -X$), within sampling error of 0.

## Fix-pass read (round 2 fix)

Range `6365945..1ff2a2a`, course folder only. Every new or changed sentence is a row.

| site | claim | verdict | basis |
|---|---|---|---|
| homework-4 `items[9].model` (a) | $L_{33}^2 = 1 - 0.81 - L_{32}^2 = 1 - 0.81 - 0.3721/0.19 = 1 - 0.81 - 1.9584 = -1.768$ | correct | $0.61^2 = 0.3721$; $0.3721/0.19 = 1.958421$; sum $-1.768421$ |
| homework-4 `items[10].widget.mutants[1]` to `[8]`, `[10]` to `[13]` | 12 new mutants, named tests 1, 2, 3, 4, 6, 7, 8, 9, 11, 11, 12, 13 | correct | each first fails its named test, natively and under Pyodide (script, and `grade-all --code` 0 failures) |
| homework-4 `items[10].feedback.byKey.test-4` | stock minus a call fits but is longer: it has a part along $(100, -1, 1, -1)$, which pays nothing | correct | parity direction pays 0 in all five states; expected weights are $(0, 1, -1, 0) + \tfrac{2}{10003}(100, -1, 1, -1)$; dropped-bond program first fails test 4 |
| homework-4 `items[10].feedback.byKey.test-5` | line removed | correct | no program can first fail test 5 (see above) |
| homework-4 `items[10].feedback.byKey.test-6` | a dropped singular value needs $1/\sigma$ set to zero; any other value adds a part along the parity direction | correct | $\mathbf{v}_4$ is the parity direction; guards of 1 and of $\sigma_1$ both first fail test 6 |
| homework-4 `items[10].feedback.byKey.test-11` | 3 kept at 1e-5 times the largest; not those above `tol` alone, nor `matrix_rank` | correct | KEYED singular values 226.6, 22.4, 11.7, 0.0000828; ratio 3.7e-7; both named programs first fail test 11 |
| l13 `screens[6].explain.text` | this quarter turn keeps no direction, so it has no real eigenvector; eigenvalues $i$ and $-i$ | correct | $\lambda^2 + 1 = 0$ |
| l14 `screens[10].prose` | $\mathbf{Q} = \begin{pmatrix} -0.1 & 0.3 \\ 0.1 & -0.3 \end{pmatrix}$: Good turns Bad at rate 0.1, Bad recovers at rate 0.3 | correct | column $j$ holds the rates out of state $j$; columns add to 0; eigenvalues 0 and $-0.4$ |
| l15 `screens[4].hints[1].text` | the second pivot is $5 - \tfrac13 \times 3$, which is 4 | correct | row 2 minus a third of row 1 |
| l15 `screens[9].widget.how` | one shape test, one fixed-seed test, four on 10,000 draws (two covariance, one means, one correlation) | correct | matches the six tests |
| l15 `screens[10].hints[1].text` | $0.0432/252 = 0.00017143$, root $0.013093$ | correct | 0.000171429; 0.0130931 |
| l15 `screens[10].hints[2].text` | $0.013093 \times 1{,}000{,}000 = £13{,}093$; times 2.33 is about £30,507 | correct | 30,506.69 |
| l16 `screens[2].prose` | 1.299 is $\sqrt{1.6875}$ rounded; the figures use the exact root | correct | 1.299038 |
| l16 `screens[2].hints[1].text`, `hints[2].text` | $\sqrt{1.6875}\,w_2 = -2.5$, so $w_2 = -1.9245$ | correct | $-1.924501$ |
| l16 `screens[2].feedback.byKey.r1c1` | the rounded 1.299 gives $-1.9246$, also within the tolerance | correct | $-1.924557$; tolerance 0.003 |

No `wrong`, `imprecise` or `misleading` in the fix.

## Findings

1. `l13-same-map-new-basis.json` | `quiz[1].widget.options[3].why` | misleading, minor | The line reads "Trace 5 and determinant 6 again, so it is similar." It infers similarity from trace and determinant alone, which the lesson's own trap rules out. | $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ and $2\mathbf{I}$ share trace, determinant and eigenvalues and are not similar (screen 8, summary trap). The conclusion holds here because the eigenvalues 2 and 3 are distinct, so both matrices diagonalise to $\mathrm{diag}(2, 3)$ (screen 10; Strang 6.6). Option a's line already says "distinct". | Paste: `Its eigenvalues are 2 and 3, distinct, as for $\mathbf{P}$. Both matrices diagonalise to $\mathrm{diag}(2, 3)$, so they are similar.`

2. `l13-same-map-new-basis.json` | `screens[9].widget.options[3].why` | imprecise, minor | The line says "$\mathbf{A}$ is sandwiched as $\mathbf{X}\ldots\mathbf{X}^{-1}$ in the other order". In the displayed line $\mathbf{A}$ sits between $\mathbf{X}^{-1}$ on the left and $\mathbf{X}$ on the right. | $\mathbf{C} = \mathbf{Y}\mathbf{X}^{-1}\,\mathbf{A}\,\mathbf{X}\mathbf{Y}^{-1}$. With $\mathbf{M} = \mathbf{X}^{-1}\mathbf{Y}$, $\mathbf{M}^{-1}\mathbf{A}\mathbf{M} = \mathbf{Y}^{-1}\mathbf{X}\,\mathbf{A}\,\mathbf{X}^{-1}\mathbf{Y}$ (derivation; 100 random triples in the script). | Paste: `This gives $\mathbf{Y}^{-1}\mathbf{X}\,\mathbf{A}\,\mathbf{X}^{-1}\mathbf{Y}$. The displayed line has $\mathbf{X}^{-1}$ on the left of $\mathbf{A}$ and $\mathbf{X}$ on the right.`

3. `l14-continuous-time.json` | `screens[3].prose`, `screens[3].widget.accept`, `screens[3].hints[2].text`, `screens[3].explain.text`, `screens[6].hints[2].text` | imprecise, minor | The screens give $e^{-1} \approx 0.3679$ and $e^{-3} \approx 0.0498$, then print $\tfrac12(0.3679 + 0.0498) = 0.2088$ and $\tfrac12(0.3679 - 0.0498) = 0.1590$. On those inputs the sums are exactly 0.20885 and 0.15905, ties at four places. A learner who rounds half up gets 0.2089 and 0.1591. | The printed values come from the unrounded exponentials, 0.208833 and 0.159046. The key bands (0.001) take both forms, so no grade changes. This is a tie, not a figure false at its precision; it is listed for the orchestrator to rule. | Print the two inputs to five places. Paste, `screens[3].prose` last sentence: `You know $e^{-1} \approx 0.36788$ and $e^{-3} \approx 0.04979$.` `screens[3].widget.accept`: `0.2088: $\tfrac12(0.36788 + 0.04979)$`. `screens[3].hints[2].text`: `$\tfrac12(0.36788 + 0.04979) = 0.2088$.` `screens[3].explain.text` first sentence: `$u_1(1) = \tfrac12(0.36788 + 0.04979) = 0.2088$ and $u_2(1) = \tfrac12(0.36788 - 0.04979) = 0.1590$.` `screens[6].hints[2].text`: `$\tfrac12(0.36788 - 0.04979) = 0.1590$.` Basis: $0.41767/2 = 0.208835$ and $0.31809/2 = 0.159045$, neither a tie.

4. `l16-correlated-normals.json` | `screens[0].hints[2].text` | imprecise, minor | "The two stocks moved against their correlation, which almost never happens." Read as stated, two stocks with correlation 0.6 move in opposite directions on about three days in ten. | $P(\text{opposite signs}) = \arccos(0.6)/\pi = 0.295$ (Sheppard’s orthant formula; checked with the SciPy bivariate normal cdf). What is rare is a move this large: at least 1.2 sd each in opposite directions has chance 0.0009, and a day beyond B's contour has chance $e^{-3.6} = 0.027$ (script notes). | Paste: `B is at $(1.2, -1.2)$: the stocks moved 1.2 sd each in opposite directions, against a correlation of 0.6. Very few days do that.`

5. `l17-best-possible-inverse.json` | `screens[5].explain.text` | imprecise, minor | The second sentence, "The pseudoinverse leaves the projection unchanged however you choose $\boldsymbol{\beta}$", does not say what is meant. The pseudoinverse does not choose among several $\boldsymbol{\beta}$; the fact is that every best fit has the same fitted vector. | $\mathbf{X}\boldsymbol{\beta} = \tfrac{11}{14}(1, 2, 3)$ for every $\boldsymbol{\beta}$ with $\beta_1 + \beta_2 = \tfrac{11}{14}$ (Strang 7.3; Golub and Van Loan 5.5.1). | Paste, whole line: `The fitted vector is $\tfrac{11}{14}(1, 2, 3)$, so the fit on day 3 is $\tfrac{33}{14}$. Every best fit $\boldsymbol{\beta}$ gives this same fitted vector. $\mathbf{X}^+\mathbf{X} = \tfrac12\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ is the projection onto the row space, the line $(1, 1)$ where the shortest $\boldsymbol{\beta}$ lives.`

## Overlap with earlier reads

Read after the blind commit 69caa3d: `docs/reviews/audit-eigen-4.md` (round 1, with its fix pass), `docs/reviews/audit-eigen-4-r2.md` (round 2, with its fix pass) and the findings list of `docs/reviews/review-problems-eigen-4.md`. Round 1 records the older reads (delta reviews, band triage, percent keys).

| | count | which |
|---|---|---|
| found by this audit only | 4 | findings 1, 2, 4 and 5 (1 misleading, 3 imprecise) |
| found by earlier reads only | 29 | round 1 findings 1 to 16, round 2 findings 1 to 9, and the 4 older ones round 1 lists. All were fixed before this read and read correct here |
| found by both | 1 | finding 3: round 2 saw the two ties of l14 screen 4 ("Two ties were left as correct") and did not count them. This round lists them as imprecise for a ruling |

New `wrong` (no earlier read named the defect at the site): 0. The round 2 fix adds none.

Notes made by earlier rounds and again here, as notes: "lesson 15's recipe" inside lesson 15; the 160 dots of l16 screen 7 with sample correlation 0.23. Round 2's note that homework item 11 `byKey.test-6` named no mistake is now met: the line names the guard, and two guard programs first fail test 6.

On finding 3 and the session 14 ruling: the printed 0.2088 and 0.1590 lie exactly half a unit from the arithmetic on the printed inputs, so they are not false at their precision. If the orchestrator rules that a tie resolved against round-half-up is false, finding 3 becomes one `wrong`, minor, already seen by round 2.

## Gates

At b103234 plus this audit's three files; no content was edited. Commands run from `app/` unless stated.

| gate | result |
|---|---|
| `node tools/validate.mjs` | 0 errors (6,502 warnings), exit 0; `content/manifest.json` unchanged |
| `run-number-scripts.mjs --only eigen` | 4 of 514 scripts, 4 passed, exit 0 |
| `docs/reports/eigen-L4-concepts-r3.py` (this round) | 398 checks, 0 failed, exit 0; with `--local-cdn` 473 checks, 0 failed, exit 0, 74 programs through the page grader |
| `docs/reports/eigen-L4-concepts.py` (round 1) | 350 checks, 0 fail, exit 0 |
| `docs/reports/eigen-L4-concepts-r2.py --local-cdn` (round 2) | 670 checks, 0 failed, exit 0, 70 programs through the page grader |
| `grade-all.mjs --code --file` l14, l15, l16, l17 | 2 Python widgets each, 0 failures, exit 0 |
| `grade-all.mjs --code --file` homework-4 | 3 Python widgets, 0 failures, exit 0 |
| `grade-all.mjs --file` l13, review-4, problems-4 (keys and slips) | 0 failures, exit 0 |

No playthrough was run: this audit changed no content file.

Inbox: 1 bullet appended to `docs/BACKLOG-INBOX.md` under "Raised later (audit eigen 4-r3)".

## Fix pass

Opus fixer, branch `fix-s15-eigen-4-r3`, base 24a4017, content commit 6b7741a. Course folder edits only in `l13`, `l14`, `l16`, `l17`.

1. fixed differently. Basis: $\mathbf{P}$ is 2 by 2 with characteristic polynomial $\lambda^2 - 5\lambda + 6$, so its eigenvalues 2 and 3 are distinct and $\mathbf{P} = \mathbf{X}\,\mathrm{diag}(2, 3)\,\mathbf{X}^{-1}$ (Strang 6.2); option d is $\mathrm{diag}(2, 3)$ itself. True as stated that the old line inferred similarity from trace and determinant alone. New line: "Its eigenvalues are 2 and 3, distinct, as for $\mathbf{P}$. So $\mathbf{P}$ diagonalises to exactly this matrix, and the two are similar."
2. fixed. Basis: $\mathbf{M} = \mathbf{X}^{-1}\mathbf{Y}$ has $\mathbf{M}^{-1} = \mathbf{Y}^{-1}\mathbf{X}$, so $\mathbf{M}^{-1}\mathbf{A}\mathbf{M} = \mathbf{Y}^{-1}\mathbf{X}\,\mathbf{A}\,\mathbf{X}^{-1}\mathbf{Y}$ (derivation; 100 random triples in the script); the displayed line is $\mathbf{Y}\mathbf{X}^{-1}\,\mathbf{A}\,\mathbf{X}\mathbf{Y}^{-1}$. Text as the auditor's, with $\mathbf{M}^{-1}\mathbf{A}\mathbf{M} =$ added so "That gives" has a subject.
3. fixed (one more digit, per the session 15 ruling). Basis: $e^{-1} = 0.3678794$, $e^{-3} = 0.0497871$, printed as 0.36788 and 0.04979; $\tfrac12(0.36788 + 0.04979) = 0.208835$ and $\tfrac12(0.36788 - 0.04979) = 0.159045$, neither a tie, and both round to the printed 0.2088 and 0.1590, as do the exact 0.208833 and 0.159046. True as stated before the fix (ruling). Sites: `screens[3].prose`, `widget.accept`, `hints[2].text`, `explain.text`, and `screens[6].hints[2].text`. The option texts "$e^{-1} \approx 0.3679$" and the slip values are unchanged and remain correct roundings.
4. fixed differently. Basis: $P(\text{opposite signs}) = \arccos(0.6)/\pi = 0.2952$ (Sheppard), so the old line was false as read; $P(|X|, |Y| \ge 1.2$, opposite signs$) = 0.00088$ (SciPy bivariate normal cdf; same-direction moves of that size, 0.094). New line: "B is at $(1.2, -1.2)$: each stock moved 1.2 sd, in opposite directions, against a correlation of 0.6. Very few days have moves that large in opposite directions."
5. fixed differently. Basis: every solution of $\mathbf{X}^T\mathbf{X}\boldsymbol{\beta} = \mathbf{X}^T\mathbf{y}$ has $\mathbf{X}\boldsymbol{\beta} = \mathbf{X}\mathbf{X}^+\mathbf{y}$, here $\tfrac{11}{14}(1, 2, 3)$ (Strang 7.3; Golub and Van Loan 5.5.1; 21 solutions in the script). Only the second sentence changed, kept at three sentences: "Every least-squares solution $\boldsymbol{\beta}$ gives this same fitted vector, not only the shortest." ("Least-squares solution" is the lesson's own term.)

Counts: fixed 2, fixed differently 3, disputed 0.

Keys and slips changed: none (every numeric answer, tolerance, slip value and correct option is as before; the l14 key 0.2088 recomputed twice, from the exact exponentials and from the printed five-place inputs).

Tests added: none (no code finding).

Checks updated to read the JSON: `eigen-L4-concepts-r2.py` line 150 now expects the five-place inputs in l14 `screens[3].prose`; `eigen-L4-concepts-r3.py` reads the printed inputs from the prose, checks that the half-sum and half-difference are not half-unit ties and round to the printed figures, and that the accept, hints and explain print them; 30 new checks cover findings 1, 2, 4 and 5 (the old strings are checked absent).

Gates (from `app/` unless stated):

| gate | result |
|---|---|
| `validate.mjs` | 0 errors, 6,501 warnings; manifest not committed |
| voice scan 35 (repo root) | 0 over 35 words, 0 explanations over three sentences |
| `run-number-scripts --changed 24a4017` | 13 of 514, 13 passed, 0 new failures |
| `run-number-scripts --only eigen` | 4 of 514, 4 passed |
| `eigen-L4-concepts-r3.py` | native 428 checks, 0 failed; `--local-cdn` 503 checks, 0 failed, 74 programs through the page grader; exit 0 |
| `eigen-L4-concepts-r2.py --local-cdn` | 670 checks, 0 failed, exit 0 |
| `eigen-L4-concepts.py` | 350 checks, 0 fail, exit 0 |
| `eigen-L1-3-concepts.py`, `-r2`, `-r3`, `-r4` | 446, 881, 800, 502 checks, 0 failed each, exit 0 |
| `grade-all --file` l13, l14, l16, l17 | 0 failures each; `--code` on l14, l16, l17, 0 failures |
| playthrough l13, l14, l16, l17 | all passed, desktop and `--mobile` |
