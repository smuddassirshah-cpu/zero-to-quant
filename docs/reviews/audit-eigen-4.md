# Concept audit: eigen level 4, round 1 (blind)

Blind commit: 09357a4 (branch `audit-s15-eigen-4`). Stage 1 course (topic 1.4), so the full ledger applies.
No earlier review, audit, ledger, author report or inbox entry of this course was opened before the ledger and findings were written.

## Files read

`app/content/courses/eigen/`: `l13-same-map-new-basis.json`, `l14-continuous-time.json`, `l15-matrix-square-root.json`, `l16-correlated-normals.json`, `l17-best-possible-inverse.json`, `review-4.json`, `homework-4.json`, `problems-4.json`. No fluency file belongs to these lessons (the only one in the folder is for l2). `course.json` was read for the level map and lesson names. Pointer targets were opened only to confirm they exist: eigen l3, l6, l7, l8; least-squares `course.json`; limits-thm l14 and l15.

## Sources

- Strang, *Introduction to Linear Algebra*, 5th ed.: 6.2 (diagonalising, similar matrices), 6.3 (systems of differential equations, $e^{At}$, stability, the trace and determinant test), 6.5 (positive definite matrices, pivots, Cholesky), 7.4 (pseudoinverse), 8.2 (change of basis), 12.2 to 12.3 (covariance, multivariate Gaussian).
- Horn and Johnson, *Matrix Analysis*, 2nd ed.: 1.3 (similarity; Theorem 1.3.3, Theorem 1.3.7), Corollary 7.2.9 (Cholesky: positive definite exactly when $A = LL^*$ with a positive diagonal, unique; semidefinite with a non-negative diagonal), 4.5 (congruence).
- Golub and Van Loan, *Matrix Computations*, 4th ed.: 4.2.3 (Theorem 4.2.7, Cholesky), 5.3.7 (normal equations and the squared condition number), 5.5.2 (pseudoinverse, the four Moore-Penrose conditions, minimum norm least squares), 9.3 (matrix exponential).
- Casella and Berger, *Statistical Inference*, 2nd ed., 4.5 (bivariate normal, conditional mean and variance). Johnson and Wichern, *Applied Multivariate Statistical Analysis*, 4.2 (density, contours, chi-square distance).
- Glasserman, *Monte Carlo Methods in Financial Engineering*, 2.3.3 (Cholesky for correlated normals). Hull, *Options, Futures and Other Derivatives*, ch. 22 (model-building VaR). Norris, *Markov Chains*, 2.1 (generators, $P(t) = e^{tQ}$). Rebonato and Jäckel (1999) for the spectral repair of a correlation matrix.

## Ledger and script

- Ledger: `docs/reports/audit-eigen-4-ledger.md`, 1768 rows: 1734 correct, 8 wrong, 13 imprecise, 13 misleading, 0 unverified.
- Script: `docs/reports/eigen-L4-concepts.py`, 338 checks that read the JSON; 307 pass, 31 fail, exit 1 (337 at the blind commit; the seed check of the printed VaR run was added after it). Every failing check is a site of a finding below (16 findings, 31 sites).
- Monte Carlo checks, fixed seeds: covariance of $\mathbf{L}\mathbf{z}$ and of $\mathbf{L}^T\mathbf{z}$ (400,000 draws); the tail $e^{-d^2/2}$ (2,000,000 draws); conditional mean and sd (4,000,000 draws); $Y = SX$ (1,000,000 draws); the regression slope and residual sd; the sd of a 1% quantile of 100,000 days (300 runs).
- Code: all 11 Python widgets. Each solution passes and each starter fails. 60 programs (11 starters, 1 solution, 2 load errors and 46 wrong programs) were run through the page grader (`tools/code-runner.mjs`, Pyodide 0.27.7). The script repeats 32 wrong programs with the same tests and tolerances and asserts the first failing test the page gave.

## Verdict

| severity | serious | minor | total |
|---|---|---|---|
| wrong | 0 | 4 | 4 |
| imprecise | 0 | 10 | 10 |
| misleading | 0 | 2 | 2 |

No graded key is wrong. Every key, accept line and slip value was recomputed; one slip value does not follow from its named mistake (finding 3).
The conventions asked for hold: the Cholesky factor is lower triangular with a positive diagonal and $\mathbf{L}\mathbf{z}$ is used, with the transposed factor shown as the trap; positive definiteness is tied to positive pivots; the pseudoinverse is $\mathbf{V}\boldsymbol{\Sigma}^+\mathbf{U}^T$ with the relative cut-off NumPy uses, and it meets the four Moore-Penrose conditions. The level states nothing about a symmetric square root, so its uniqueness does not arise.

## What was checked

- Similarity (l13): $\mathbf{B} = \mathbf{M}^{-1}\mathbf{A}\mathbf{M}$ entry by entry; the direction eigenvectors move ($\mathbf{M}^{-1}\mathbf{x}$ from $\mathbf{A}$ to $\mathbf{B}$, $\mathbf{M}\mathbf{y}$ back, as problems-4 uses); invariants; $2\mathbf{I}$ against the Jordan block; the congruence $\mathbf{M}^T\boldsymbol{\Sigma}\mathbf{M}$ kept apart from similarity.
- Continuous time (l14): the eigen route against the series; stability by real parts on 2000 random matrices; half-lives; the column convention of the generator; every printed exponential.
- Cholesky (l15): factors by NumPy; the two triangular solves; $\mathbf{L}^T\mathbf{L}$; the parametric VaR and its slips; the Monte Carlo figure against its sampling distribution.
- Multivariate normal (l16): Mahalanobis distances; the chi-square tail; conditional mean and sd; the uncorrelated but dependent pair; all slips.
- Pseudoinverse (l17): the SVD of the duplicate and the near-copy; both projections; the three special cases; the cut-off; the hedge table.
- Review, homework and problems: every key, slip, model figure and rubric figure; one wrong program for each `byKey.test-N` line of homework item 11.

## Fix-pass read (round N-1 fix)

Round 1: there is no earlier fix to read.

## Findings

1. `l17-best-possible-inverse.json` | `quiz[2].widget.options[2].why` | wrong, minor | The line says the sizes of $(\mathbf{A}\mathbf{A}^T)^{-1}\mathbf{A}$ do not multiply for a tall matrix. They do. | $\mathbf{A}\mathbf{A}^T$ is $m \times m$ and $\mathbf{A}$ is $m \times n$, so the product is defined. The fault is that $\mathbf{A}\mathbf{A}^T$ has rank at most $n < m$, so it is singular (Golub and Van Loan 5.5.2; the option above it says so). | Paste: `$\mathbf{A}\mathbf{A}^T$ is singular for a tall matrix, so it has no inverse. The product would also be tall, the wrong shape for $\mathbf{A}^+$.`

2. `l17-best-possible-inverse.json` | `screens[6].hints[2].text` | wrong, minor | "The leftover is about $0.4$." The part of $\mathbf{y}$ along the tiny direction is about 0.6. | $|\mathbf{u}_2 \cdot \mathbf{y}| = 0.5976$, and $0.5976 \times 2{,}366{,}432 = 1{,}414{,}214$, the length of $(1{,}000{,}001, -1{,}000{,}000)$. With 0.4 the coefficients would have length 946,573 (concepts script). | Paste: `The leftover is about $0.6$. The coefficients are of order $10^6$, and opposite in sign because the columns are nearly equal.`

3. `l16-correlated-normals.json` | `quiz[3].widget.wrong[2].value` (id `mean`) and `quiz[3].feedback.byKey.mean` | wrong, minor | The slip value 0.5938 does not follow from the mistake its line names. | "You halved the total once" gives $0.5 \times 4.75 = 2.375$. 0.5938 is $4.75/8$, which no named mistake produces, so a learner who halves once sees only the generic line. | Set the value to `2.375` (keep the tolerance 0.001). Paste for the line: `2.375 halves the total 4.75 once. The weights multiply twice, so each product is a quarter.`

4. `l17-best-possible-inverse.json` | `screens[1].prose`, `screens[5].prose`, `screens[7].prose`, `quiz[2].feedback.correct` | wrong, minor | Course pointers: "lesson 10" and "lesson 6" name no course. In this course lesson 10 is "Keeping the biggest pieces" and lesson 6 is "Bowls that only curve up". | The normal equations are lesson 10, and the projection matrix $\mathbf{P}$ is lesson 6, of Orthogonality and Least Squares (`least-squares/course.json`). Lesson 15 of this course uses "lesson 6" for the pivot test, so the bare number misleads. The mathematics is right. | Paste, in order: `Least squares, from lesson 10 of Orthogonality and Least Squares, solves $\mathbf{X}^T\mathbf{X}\hat{\boldsymbol{\beta}} = \mathbf{X}^T\mathbf{y}$. Form both sides for this $\mathbf{X}$. $\mathbf{X}^T\mathbf{y} = (11, 11)$.` Then, first sentence of `screens[5].prose`: `$\mathbf{X}\mathbf{X}^+$ is the projection onto the column space, the $\mathbf{P}$ of Orthogonality and Least Squares, lesson 6.` Then, first sentence of `screens[7].prose`: `Check the pseudoinverse against the normal equations when $\mathbf{A}$ has full column rank.` Then: `This is the normal-equations solution of Orthogonality and Least Squares.`

5. `l16-correlated-normals.json` | `screens[5].explain.text` | imprecise, minor | "The spread $\sqrt{1 - \rho^2}$ is the size of the perpendicular error around the line." In the picture the spread is vertical. | Monte Carlo at $\rho = -0.5$: the vertical sd about the line is 0.866 $= \sqrt{1 - \rho^2}$; the perpendicular sd is 0.775 $= \sqrt{(1 - \rho^2)/(1 + \rho^2)}$. "Perpendicular" is true only of the residual vector in least squares, not of distances on this plot (Casella and Berger 4.5). | Paste: `The spread $\sqrt{1 - \rho^2}$ is the size of the vertical error around the line, the residual of least squares. It is the same for every $x$, and smaller as $|\rho|$ grows.`

6. `l15-matrix-square-root.json` | `summary.ideas[2]`, `screens[8].explain.text`, `objectives[2]` | imprecise, minor | "A matrix that is not positive definite has no factor." A positive semidefinite matrix has one, with a zero on the diagonal. | $\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$ factors $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$, as `quiz[2].explain.text` of this lesson says. Horn and Johnson, Corollary 7.2.9. | Paste for the second sentence of `summary.ideas[2]`: `A matrix that is not positive definite has no factor with a positive diagonal.` First sentence of `screens[8].explain.text`: `The factor with a positive diagonal exists only when both numbers under the roots are positive.` `objectives[2]`: `Spot a matrix that has no factor with a positive diagonal.`

7. `l17-best-possible-inverse.json` | `screens[10].explain.text` | imprecise, minor | "It also stays stable when the data change a little." True only with the cut-off. | $\mathbf{A}^+$ is discontinuous where the rank changes (Golub and Van Loan 5.5). Screen 7 of this lesson shows it: a change of $10^{-6}$ moves $\mathbf{X}^+\mathbf{y}$ from $(0.39, 0.39)$ to about $(10^6, -10^6)$. | Paste for the last sentence: `With the cut-off, it also stays stable when the data change a little.`

8. `l17-best-possible-inverse.json` | `screens[1].explain.text` | imprecise, minor | "NumPy's `inv` returns a matrix of `nan` here, or raises an error." It raises; it returns no `nan`. | `np.linalg.inv([[14., 14.], [14., 14.]])` raises `LinAlgError: Singular matrix` (NumPy 2.0.2, concepts script). | Paste for that sentence: ``NumPy's `inv` raises `LinAlgError: Singular matrix` here.``

9. `l17-best-possible-inverse.json` | `screens[6].feedback.byKey.err` | imprecise, minor | "The matrix is invertible in exact arithmetic." $\mathbf{X}_\delta$ is $3 \times 2$; `quiz[2]` of this lesson says a tall matrix has no inverse. | It has independent columns, so $\mathbf{X}_\delta^T\mathbf{X}_\delta$ is invertible. | Paste: `No error: the columns are independent in exact arithmetic, only barely.`

10. `l14-continuous-time.json` | `screens[10].prose` | imprecise, minor | "$\mathbf{P}(t) = e^{\mathbf{Q}t}$ is a Markov matrix for every $t$." Only for $t \ge 0$. | $e^{-\mathbf{Q}} = \begin{pmatrix} 1.123 & -0.369 \\ -0.123 & 1.369 \end{pmatrix}$ has a negative entry (concepts script); Norris 2.1. | Paste for that sentence: `$\mathbf{P}(t) = e^{\mathbf{Q}t}$ is a Markov matrix for every $t \ge 0$.`

11. `l15-matrix-square-root.json` | `screens[1].explain.text` and `screens[1].feedback.correct` | imprecise, minor | "The covariance matrix fixes the cloud." Only for normal draws. | Lesson 16 screen 7 gives a pair with covariance $\mathbf{I}$ whose cloud is two lines; the concepts script reproduces it. The lesson has not yet said the draws are normal. | Paste for the last sentence of the explain: `The same cloud comes from $x_1 = 2z_1$ and $x_2 = z_1 + 2z_2$. For normal draws the covariance matrix fixes the cloud, and $\mathbf{L}$ is one recipe that produces it.` For the feedback: `$\rho = 1/\sqrt5 \approx 0.447$. For normal draws, the same $\boldsymbol{\Sigma}$ fixes the cloud.`

12. `l15-matrix-square-root.json` | `screens[10].explain.text` | imprecise, minor | "The 1% quantile is still noisy by about £100." It is about £150. | 300 seeded runs of 100,000 days give a quantile sd of £148; the asymptotic value $\sqrt{p(1-p)/n}/f(q)$ is £155. | Paste for that sentence: `With 100,000 days the 1% quantile is still noisy by about £150.`

13. `l16-correlated-normals.json` | `screens[8].hints[0].text` | imprecise, minor | The hint writes the squared distance as $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x}$. With a mean it is $\mathbf{d}^T\boldsymbol{\Sigma}^{-1}\mathbf{d}$. | Two hidden tests have $\boldsymbol{\mu} \ne \mathbf{0}$; for test 4, $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x} \ne \mathbf{d}^T\mathbf{w}$ (concepts script). | Paste: `$\mathbf{d}^T\boldsymbol{\Sigma}^{-1}\mathbf{d} = \mathbf{d}^T\mathbf{w}$, where $\boldsymbol{\Sigma}\mathbf{w} = \mathbf{d}$ and $\mathbf{d} = \mathbf{x} - \boldsymbol{\mu}$.`

14. `homework-4.json` | `items[0].feedback.correct` | imprecise, minor | "$\mathbf{B}^2$ has eigenvalues $1^2 + 2^2 + 4^2 = 21$." 21 is the trace, not the eigenvalues. | The eigenvalues are 1, 4 and 16; their sum is the trace. | Paste: `$\mathbf{B}^2 = \mathbf{M}^{-1}\mathbf{A}^2\mathbf{M}$ has eigenvalues $1, 4, 16$, so its trace is $1 + 4 + 16 = 21$.`

15. `l14` `screens[8]`, `screens[9]`; `l15` `screens[8]`, `screens[9]`; `l16` `screens[8]`, `screens[9]`; `l17` `screens[8]`, `screens[9]`; `homework-4.json` `items[7]`, `items[8]`, `items[10]` | `feedback.byKey.error` | misleading, minor (DECISIONS ruling, audit session 14) | Each line names a run-time mistake: an unfilled `...`, or in homework item 11 the shape of `U`. The page never shows it for that mistake. | The page gives the key `error` only when the source does not load. Every starter, and a run-time `IndexError` in item 11, graded `test-1` on the page grader, so the generic line showed. A missing bracket graded `error`. | Paste for all eleven: `Your code did not load. Check the brackets, colons and indentation, then run it again.` The advice about `...` already sits in each generic line or hint.

16. `l17-best-possible-inverse.json` `screens[8]` and `homework-4.json` `items[8]` | `widget.tests`, `widget.how` | misleading, minor | The rule taught is "below `tol` times the largest". A program with the absolute rule `keep = s > tol` passes every hidden test of both widgets. | Replayed on the page grader: key `null` on both. Homework item 11 does catch it (test 10). The absolute rule sends a matrix of tiny entries to zero. | Add one hidden test to each (the solution passes, the starter fails and the wrong program fails; checked). Lesson 17: `{ "call": "np.round(pinv_svd([[1e-12, 0], [0, 2e-12]], 1e-10) * 1e-12, 4).tolist()", "expect": [[1.0, 0.0], [0.0, 0.5]], "compare": "isclose" }`, and in `how` write `Check runs 8 hidden tests` and add `One test uses a matrix of tiny entries, so compare with `tol` times the largest singular value.` Homework: `{ "call": "np.round(lstsq_svd([[1e-10, 0], [0, 2e-10]], [1e-10, 4e-10]), 4).tolist()", "expect": [1.0, 2.0], "compare": "isclose" }`, and in `how` write `Check runs 7 hidden tests` and add the same sentence.

Notes that are not findings: `l15` `screens[4].hints[1]` prints the second pivot as $5 - 3 \times \tfrac13 \times 3/3$, which is 4 but clumsy ($5 - \tfrac13 \times 3$ is clearer). `l15` `screens[8].hints[0]` says "lesson 15's recipe" inside lesson 15. `l13` `screens[10]` shows $\boldsymbol{\Sigma}$ in full on the canvas, so the answer 2 is visible. In `l14` `screens[8]` a program without `np.real` passes.

## Overlap with earlier reads

Read after the blind commit c49b14e: `docs/reviews/review-problems-eigen-4.md` (with its two fix passes), the eigen lines of `review-delta-ac-3.md`, `review-delta-ae-1.md`, `triage-bands-ab.md` and `fix-pct-keys.md`, and the author report `docs/reports/eigen-4.md`. `review-1.4.md` predates level 4. No second read of lessons l13 to l17, review-4 or homework-4 exists: this audit is their first independent read.

| | count | which |
|---|---|---|
| found by this audit only | 16 | findings 1 to 16 (4 wrong, 10 imprecise, 2 misleading) |
| found by earlier reads only | 4 | problems-4 `p-wind-pair` `byKey.carried` naming one slip for a band of two (review-problems-eigen-4, finding 4); problems-4 `p-linked-lagoons` `byKey.unchanged` (review-delta-ac-3, 2.1); l16 `screens[10]` percent key (fix-pct-keys); l16 `screens[4]` slip band `half` (triage-bands-ab, ruled harmless). The first three were fixed before this audit and read correct here; the fourth is a ledger note here too |
| found by both | 0 | |

New `wrong` (no earlier read named the defect at the site): 4, all minor (findings 1 to 4). The other earlier findings on problems-4 were freshness and wording, not concept.
The author report gave the seed of the printed VaR run (2024); the script now reproduces −30,514 from it.

## Gates

| gate | result |
|---|---|
| validator (`node tools/validate.mjs`) | 0 errors |
| number scripts (`run-number-scripts.mjs --only eigen`) | 4 of 4 passed, 0 new failures |
| `docs/reports/eigen-L4-concepts.py` | exit 1: 338 checks, 307 pass, 31 fail (the 31 sites of findings 1 to 16) |
| earlier concepts scripts `eigen-L1-3-concepts.py`, `-r2`, `-r3`, `-r4` | exit 0, 0, 0, 0 |
| `grade-all --code --file` on l14, l15, l16, l17, homework-4 | 0 failures each (2, 2, 2, 2 and 3 Python widgets) |
| `grade-all --file` on l13, review-4, problems-4 | 42 widgets, 0 failures |

No content was edited. Three engine bullets were appended to `docs/BACKLOG-INBOX.md`.

## Fix pass

Opus fixer, branch `fix-s15-eigen-4` from `82ea17c`. Scratch working in the round folder `eigen-4-fix`. Each basis below is my own run or derivation.

1. fixed | The line is false as stated, `wrong` stands. $\mathbf{A}\mathbf{A}^T$ is $m \times m$ and $\mathbf{A}$ is $m \times n$, so the product is defined and $m \times n$, while $\mathbf{A}^+$ is $n \times m$. $\operatorname{rank}(\mathbf{A}\mathbf{A}^T) = \operatorname{rank}(\mathbf{A}) \le n < m$, so $\mathbf{A}\mathbf{A}^T$ is singular. Auditor's text used.
2. fixed | The printed 0.4 is false as stated, `wrong` stands: $|\mathbf{u}_2 \cdot \mathbf{y}| = 0.5976$ (NumPy SVD of $\mathbf{X}_\delta$), and $0.5976/\sigma_2 = 1{,}414{,}214$, the length of the exact solution $(1{,}000{,}001, -1{,}000{,}000)$ (SymPy, exact normal equations). Now 0.6.
3. fixed | The printed slip is false as stated, `wrong` stands: the named mistake gives $0.5 \times 4.75 = 2.375$; 0.5938 is $4.75/8$. Slip value set to 2.375 (tolerance 0.001 kept), recomputed twice: the four entries of $\boldsymbol{\Sigma}$ sum to $1 + 0.75 + 0.75 + 2.25 = 4.75$, halved; and $\mathbf{1}^T\boldsymbol{\Sigma}\mathbf{w}$ with $\mathbf{w} = (0.5, 0.5)$ is $0.875 + 1.5 = 2.375$. It is clear of the key 1.1875 and the slips 0.8125, 3.25 and 0.00011875. The line now names the figure.
4. fixed differently | The normal equations are lesson 10 (The normal equations) and $\mathbf{P}$ is lesson 6 (The projection matrix) of Orthogonality and Least Squares (`least-squares/course.json`). Pointers use the repository form "Course, lesson N (Title)": s1 "as in Orthogonality and Least Squares, lesson 10 (The normal equations)"; s5 "the $\mathbf{P}$ of Orthogonality and Least Squares, lesson 6 (The projection matrix)"; s7 "against the normal equations" (auditor's text); quiz[2] correct "the solution taught in Orthogonality and Least Squares, lesson 10 (The normal equations)".
5. fixed | $\operatorname{Var}(Y \mid X) = 1 - \rho^2$ is the vertical (conditional) variance (Casella and Berger 4.5); the perpendicular distance to a line of slope $\rho$ is the vertical residual times $1/\sqrt{1 + \rho^2}$, variance $(1 - \rho^2)/(1 + \rho^2)$. Auditor's text used.
6. fixed | $\mathbf{L}\mathbf{L}^T$ is always semidefinite, so an indefinite matrix has no real factor; a semidefinite one can have one with a zero diagonal, $\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ (Horn and Johnson, Cor. 7.2.9). All three sites now say "with a positive diagonal".
7. fixed differently | The pseudoinverse is discontinuous where the rank changes (Golub and Van Loan 5.5); with a relative cut-off it moves continuously only while no singular value crosses the cut. Text: "With a cut-off, it also stays stable when the data change a little, unless a singular value sits near the cut."
8. fixed | `np.linalg.inv([[14., 14.], [14., 14.]])` raises `LinAlgError: Singular matrix` (NumPy 2.0.2, my run); $\mathbf{X}^T\mathbf{X}$ has every entry 14 for columns $(1, 2, 3)$ twice. Auditor's text used.
9. fixed | $\mathbf{X}_\delta$ is $3 \times 2$, so it has no inverse; its columns are independent ($\sigma_2 = 4.2 \times 10^{-7} > 0$), so the formula runs. Auditor's text used.
10. fixed | $e^{-\mathbf{Q}}$ has the entry $-0.369$ (matrix exponential, concepts script); $\mathbf{P}(t)$ is stochastic only for $t \ge 0$ (Norris, *Markov Chains*, 2.1). Now "for every $t \ge 0$".
11. fixed | A covariance matrix fixes the law only for a Gaussian vector: $(z_1, \epsilon z_1)$ with an independent random sign $\epsilon$ has covariance $\mathbf{I}$ and lies on two lines. Auditor's text used; the explain stays at three sentences.
12. fixed | Asymptotic sd of a sample quantile, $\sqrt{p(1 - p)/n}/f(q)$ (van der Vaart, *Asymptotic Statistics*, ch. 21): with $\sigma_P = 30{,}507/2.3263 = 13{,}114$ and $f(q) = \varphi(2.3263)/\sigma_P$, it is $0.0003146 \times 13{,}114/0.026652 = £155$; the script's 300 runs give £148. Now "about £150".
13. fixed | The squared Mahalanobis distance is $(\mathbf{x} - \boldsymbol{\mu})^T\boldsymbol{\Sigma}^{-1}(\mathbf{x} - \boldsymbol{\mu})$ (Johnson and Wichern 4.2), and two hidden tests have $\boldsymbol{\mu} \ne \mathbf{0}$. Auditor's text used.
14. fixed | $\mathbf{B}^2$ is similar to $\mathbf{A}^2$, eigenvalues $1, 4, 16$; 21 is their sum, the trace. Auditor's text used.
15. fixed (made load-only, not removed) | `code.js` sets key `error` only when `r.error` is set (load failure or a run that cannot finish); every starter here loads and grades `test-1`. As in session 14 (eigen L1 to L3 round 2, finding 2), the eleven lines stay and are load-only: "Your code did not load. Check the brackets, colons and indentation, then run it again." The engine would allow removal (these widgets need no byKey line), but a load-only line keeps a specific message for a syntax slip. Homework item 11's run-time advice moved to `byKey.test-1`, which a `full_matrices=True` program reaches first (`IndexError` inside test 1): "If the run stopped with an `IndexError`, keep `full_matrices=False`, so `U` has one column per singular value."
16. fixed | Replayed: `keep = s > tol` passes all 7 (l17) and 6 (homework item 9) hidden tests. Added the auditor's two tests, with `expect` written as strings like the existing tests: l17 test 8, `pinv_svd([[1e-12, 0], [0, 2e-12]], 1e-10) * 1e-12` gives `[[1.0, 0.0], [0.0, 0.5]]`; homework test 7, `lstsq_svd([[1e-10, 0], [0, 2e-10]], [1e-10, 4e-10])` gives `[1.0, 2.0]`. Each `how` now says 8 and 7 tests and adds the auditor's tiny-entries sentence. New lines l17 `byKey.test-8` and homework `byKey.test-7`: "Test N uses a matrix whose singular values are all below `tol`. Compare each one with `tol` times the largest, not with `tol` alone."

Counts: fixed 14 (1 to 3, 5, 6, 8 to 16), fixed differently 2 (4, 7), disputed 0. Severities stand as the auditor gave them: 4 wrong, 10 imprecise, 2 misleading, all minor.

Keys or slips changed: one slip, l16 `quiz[3].widget.wrong[mean].value` 0.5938 to 2.375 (recomputed twice, finding 3). No key, tolerance or existing hidden test changed.

Tests added: 2 hidden tests (above). `mutants` added and checked under Pyodide 0.27.7 by `grade-all --code` (a deliberately wrong test number on a scratch copy is caught: "first fails test 8, not test 7"): l17 s8 absolute cut-off, test 8; homework item 9 absolute cut-off, test 7; homework item 11 `full_matrices=True`, test 1, and absolute cut-off, test 10. In each widget the model passes and the starter fails (grade-all), and the absolute-cut-off program first fails the new test, so each new `byKey.test-N` line is reachable.

Checks updated in `docs/reports/eigen-L4-concepts.py`: the `byKey.error` check now asks only a line that names a run-time mistake to be reached by it, and a new check asks each line to be load-only and a syntax slip to grade `error`; the cut-off check adds that the absolute program first fails the last (new) test, whose byKey line names the rule.

Gates: `eigen-L4-concepts.py` 351 checks, exit 0; `eigen-L1-3-concepts.py`, `-r2`, `-r3`, `-r4` exit 0; validator 0 errors (no warning on an edited path); voice scan 35: 0 over 35 words and 0 explanations over three sentences; `run-number-scripts --only eigen` 4 of 4 and `--changed 82ea17c` 13 of 13 passed, 0 new failures; `grade-all --code --file` 0 failures on l14, l15, l16, l17 and homework-4; playthrough green desktop and `--mobile` for l14, l15, l16, l17 and homework-4.
