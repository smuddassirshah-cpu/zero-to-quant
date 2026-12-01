# Concept audit: eigen levels 1 to 3, round 2 (blind)

- **Commit read:** `4423b7c` (round 1 and its fix pass are in the base). Branch `audit14-eigen-1-3-r2`.
- **Scope:** course `eigen` (topic 1.4, Stage 1, full ledger). Lessons `l1` to `l12`, `review-1` to `-3`, `homework-1` to `-3`, `problems-1` to `-3`, `fluency-l2-characteristic`: 22 files.
- **Blind rule:** the findings below and the ledger were written and committed before any earlier read of these levels was opened (`docs/reviews/audit-eigen-*`, their ledgers, `docs/reports/eigen-L1-3-concepts*.py`, `docs/reviews/review-eigen*`, author reports). The scratch folder for this audit already held files from an earlier reader; I did not open them, and one run of my mutant loop printed three lines naming them (file name and "mutant passes" only, no finding).
- **Ledger:** `docs/reports/audit-eigen-1-3-r2-ledger.md`, 3,645 rows.
- **Script:** `docs/reports/eigen-L1-3-concepts-r2.py`, 881 checks, exit 0.
- **Sources:** Strang, *Introduction to Linear Algebra* (5th ed.) 6.1, 6.2, 6.4, 6.5, 7.1 to 7.3, 10.3; Axler, *Linear Algebra Done Right* 5 and 7; Horn and Johnson, *Matrix Analysis* 4.2.2 (Rayleigh) and 7.2.5 (Sylvester); Golub and Van Loan 2.4 (SVD, Eckart and Young); Jolliffe, *Principal Component Analysis* (2nd ed.) 1.1, 2.3, 3.5; Mardia, Kent and Bibby, *Multivariate Analysis* 1.4 and 2.5; Norris, *Markov Chains* 1.8; Litterman and Scheinkman (1991); the NumPy reference for `linalg.eigh`, `linalg.eig`, `linalg.svd`, `cov`, `var`.

## Verdict

The three levels are sound. Every definition, theorem, method step and convention in the ledger checks out, and every graded key, table cell and slip value (114 numeric widgets with 281 slips, 27 tables, 15 expression keys, 82 choice keys) recomputes. I found no `wrong`. One finding is serious: the capstone hedging screen of lesson 12 reads the 3.3% share of yield variance as what a hedged book keeps, and for the hedge it proposes the book keeps 10.7%. The other five are minor.

| Severity | Serious | Minor | Total |
|---|---|---|---|
| wrong | 0 | 0 | 0 |
| imprecise | 1 | 4 | 5 |
| misleading | 0 | 1 | 1 |
| **Total** | 1 | 5 | 6 |

Ledger rows: 3,645. Correct 3,631, imprecise 9, misleading 5, wrong 0, unverified 0. (Several findings cover more than one row.)

## Findings

**1. `l12-yield-curve.json` | `screens[8].explain.text`; also `homework-3.json` | `items[8].model`, part (d) | imprecise, serious**

- **Problem.** The explanation ends "What is left is exposed to PCs 3 to 5: 3.3% of the variance". The 3.3% is the share of the *yields'* variance in PCs 3 to 5. What a hedged book keeps is its own exposure to those components, squared and weighted by their variances, and that depends on the book and on the hedge instruments. A learner carries away "hedge PC1 and PC2 and 3.3% of the risk is left", which is a wrong reading of the statistic. The homework model repeats the inference: "PC1 and PC2 explain 96.7% of the variance, so two instruments remove almost all of it."
- **Evidence and basis.** With the lesson's data and book $\mathbf{s} = (-100, -200, -300, -200, -100)$: unhedged daily P&L variance $\mathbf{s}^T\mathbf{C}\mathbf{s} = 5{,}804{,}254$ (standard deviation £2,409). The 2y and 30y positions that zero the PC1 and PC2 exposures (597 and 302.5 £ per bp, the homework's own answer) add a PC3 exposure, since the 2y loads 0.73 on PC3. The hedged book has PC3 exposure about −676 per unit and variance 619,492: 10.7% of the unhedged variance, a standard deviation of £787. A 5y and 20y hedge would leave 0.6%. Neither is 3.3%. Derivation: P&L variance is $\sum_i e_i^2\lambda_i$ with $e_i$ the book's exposure to PC $i$ (Jolliffe 2.1; Litterman and Scheinkman 1991, section on hedging). Script: `l12 s8` checks and note.
- **Exact fix, lesson** (`screens[8].explain.text`): "The book's PC1 exposure is −£399 per unit, and its PC2 exposure is +£63. Two hedges, say 2y and 30y futures, can set both to zero. PCs 3 to 5 hold 3.3% of the yields' variance, but this hedged book keeps about 11% of its own P&L variance, because 2y and 30y positions load on curvature."
- **Exact fix, homework** (`items[8].model`, part (d)): replace "PC1 and PC2 explain $(36.08 + 7.16)/44.71 = 96.7\%$ of the variance, so two instruments remove almost all of it." with "PC1 and PC2 explain $(36.08 + 7.16)/44.71 = 96.7\%$ of the yields' variance, so two instruments remove most of the book's risk." Replace the first bullet with "- Curvature and the smaller components carry 3.3% of the yields' variance, and the 2y and 30y hedges load on curvature. This hedged book keeps about 11% of its P&L variance, a daily standard deviation near £790."
- The summary idea "Hedge a book against them, not against five yields" and the rubric need no change.

**2. `l12-yield-curve.json` | `screens[1]`, `screens[2]`, `screens[4]` `.feedback.byKey.error`; `homework-3.json` | `items[7].feedback.byKey.error`; `homework-2.json` | `items[9].feedback.byKey.error` | misleading, minor**

- **Problem.** Each `error` line names a run-time mistake: an unreplaced `...`, or a `Sigma` that is not square. The code widget's key `error` fires only when the code fails to load. An exception raised inside a test gives `test-N`. So these lines never show for the mistake they name, and they do show for a syntax slip, where the advice does not fit.
- **Evidence and basis.** `docs/AUTHORING.md`, engine pass 7 package 1, point (2). Under the page grader (`grade-all.mjs --code` with a `mutants` entry on a scratch copy): the l12 screen 1 starter with its `...` lines first fails test 1; `return ...` in `low_rank` first fails test 1; a non-square `Sigma` in `risk_from_returns` first fails test 1; a program with a syntax error is reported as not failing test 1 at all (it is the load error).
- **Exact fix.** In all five places set `"error": "Your code did not load. Look for a syntax slip, such as a missing bracket or colon."` and move the advice to `test-1`:
  - l12 `screens[1]`: `"test-1": "Test 1 checks the eigenvalues, largest first. Replace all three `...` lines: demean each column, divide by $n - 1$, and reverse the order."`
  - l12 `screens[2]`: `"test-1": "Test 1 checks the five shares. Replace the `...` with each eigenvalue divided by their sum."`
  - l12 `screens[4]`: `"test-1": "Test 1 checks all three columns. Replace both `...` lines: find the largest |loading| in each column, and flip the whole column when it is negative."`
  - homework-3 `items[7]`: `"test-1": "Test 1 checks the rank-1 matrix. Replace the `...` with the product of the first `k` columns of `U`, values of `s` and rows of `Vt`."`
  - homework-2 `items[9]`: `"test-1": "Test 1 expects $\\boldsymbol{\\Sigma}$ with entries 6.5, 3 and 2, one row and column per asset. Subtract each asset's mean first, and divide by the 4 days, not by 3."`
- Each proposed `test-1` line fits every mistake I found that first fails test 1 (see the watch list).

**3. `l1-directions-that-stay.json` | `screens[5].feedback.byKey.p` | imprecise, minor**

- **Problem.** "You picked the vector with the longest image." $\mathbf{T}\mathbf{p} = (4, 2)$ and $\mathbf{T}\mathbf{q} = (2, -4)$ have the same length, $\sqrt{20}$. The option the learner chose says "$\mathbf{T}$ stretches it the most", which is true as a factor (4.47 against 2 and 3.16).
- **Basis.** Direct computation, script note `l1 s5`.
- **Exact fix.** "You picked the vector with the largest stretch factor. Size does not matter: $(4, 2)$ is not a multiple of $(1, 0)$."

**4. `homework-1.json` | `items[5].explain.text`; `l11-principal-components.json` | `screens[3].explain.text` | imprecise, minor**

- **Problem.** Two printed sums do not follow from their printed operands. "$\approx 217.19 - 11.62 = 205.56$": the operands as printed give 205.57. "$z_1 = 0.894 \times 1.9 + 0.447 \times 1.2 = 2.236$": the operands as printed give 2.235. Every single figure is right at its own precision, and both graded keys (205.56, 2.236) are right. A learner who redoes the line gets a last digit that disagrees.
- **Basis.** Unrounded: $217.186 - 11.623 = 205.563$; $z_1 = \sqrt5 = 2.2361$. Validator `[shown-arithmetic]` warnings on both lines.
- **Exact fix.** homework-1: "… $\approx 217.186 - 11.623 = 205.56$." l11: "$z_1 = 0.8944 \times 1.9 + 0.4472 \times 1.2 = 2.236$."

**5. `review-2.json` | `items[6]` (`r-zero-eigenvalue`): `widget.options[0].text`, `options[2].why`, `explain.text` | imprecise, minor**

- **Problem.** The key says a zero eigenvalue means "one ETF is a mix of the others". That drops the added constant, and it fails when the zero-variance portfolio is a single ETF. The distractor "One ETF has zero variance" is told "You took an eigenvector to be a single asset. It is a portfolio", but an eigenvector can be a single asset.
- **Evidence and basis.** $\boldsymbol{\Sigma} = \operatorname{diag}(2.5, 0.8, 0)$ has the stated eigenvalues; its zero-variance portfolio is $(0, 0, 1)$ and no ETF is a mix of the others. What the eigenvalue 0 does imply is $\operatorname{Var}(\mathbf{w}^T\mathbf{r}) = 0$, so $\mathbf{w}^T\mathbf{r}$ is constant. The key stays the only option that must hold; only the wording overreaches.
- **Exact fix.** Option text: "Some portfolio of the three has a constant return". Distractor why: "That can happen, but the 0 does not say so. Its eigenvector is a portfolio, and it may mix all three ETFs." Explain: "The eigenvector $\mathbf{w}$ for 0 has $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = 0$, so its return is constant. If $\mathbf{w}$ holds two or more ETFs, one of them is a combination of the others plus a constant. An example is an ETF that tracks the sum of two others."

**6. `l6-bowls.json` | `screens[5].title` | imprecise, minor**

- **Problem.** The title reads "A matrix times its transpose", and the screen builds $\mathbf{R}^T\mathbf{R}$. A matrix times its transpose is $\mathbf{R}\mathbf{R}^T$, which here is $3 \times 3$ and only semidefinite.
- **Basis.** Strang 6.5: the test is $\mathbf{A} = \mathbf{R}^T\mathbf{R}$ with independent columns.
- **Exact fix.** Title: "A transpose times its matrix".

## Watch list

- **Numeric slips.** All 281 `wrong[]` values of the 114 numeric widgets are recomputed from the mistake their `byKey` line names (`num(...)` in the script asserts that no slip is left unchecked). None names a mistake that gives another value. The 12 slips of the three fluency families hold on every draw in range (exhaustive loops).
- **Keys, accept lines, printed figures.** All recomputed. Accept lines agree with their tolerances. Two shown sums are off by one in the last digit (finding 4). The plotted 40-day cloud of l8 has covariance (2.00, 1.60; 1.60, 2.00) dividing by $n$, as stated. The l11 ten-day cloud has sums 45, 18, 18 exactly; the second cloud has covariance $2\mathbf{I}$ exactly. The l10 pieces are the SVD pieces with $\sigma = 18, 9, 0.9$. The l12 eigenvalues, shares and loadings match an independent `eigh`.
- **Validator leads.** `[shown-arithmetic]` twice (finding 4). `[wrong-band]` twice on `problems-3` crab part 1: slips 134.4 and 15574.25 have zero tolerance while the part asks for a whole number, so a learner who rounds the slip misses its line. The values themselves are right; widening each `tol` to 0.5 closes it. Not counted as a finding.
- **Canvas labels and positions.** Every quoted position is reachable: l1 (snap 0.5), l3 screen 0 (snap 1; the slip point (9, 3) sits on the domain edge, and `vectors.js` clamps to the edge), l5, l6, l8 screen 6 (snap 0.25, target (2, 0)), l1 screen 8 (snap 0.05). In l11 screen 0 the `axis` region spans about ±11° of the half-circle, where the caption reads 4.10 to 5.66, while its line quotes 5.00, the on-axis value; the start position renders exactly 5.00. Not counted.
- **Code widgets** (5 widgets; `grade-all.mjs --file … --code --local-cdn` green on the three files; 45 programs of mine run through `mutants` on scratch copies).
  - `homework-2` `hw-sigma-code`, each `test-N` line reached by the mistake it names: no demeaning and $n - 1$ first fail test 1; rows of `W` as portfolios and diagonal-only variances first fail test 2; least variance as the smallest diagonal entry, as the budget-constrained minimum, as the largest eigenvalue, or as the least of the given portfolios first fail test 3; a two-asset variance formula first fails test 5; a 2 by 2 closed form for the eigenvalue first fails test 6; looping over `len(W)` first fails test 7; the smallest eigenvalue through the inverse of $\boldsymbol{\Sigma}$ first fails test 8.
  - Correct alternatives pass: `np.cov(bias=True)` with `einsum` and the last singular value; `min(abs(eigvals))`; `max(0, eigvalsh[0])`; PCA through the SVD of the demeaned data; `low_rank` through `eigh(A.T @ A)` or a sum of outer products.
  - No wrong program passed every hidden test. l12 `pca_eigen`: dividing by $n$, no demeaning, no sort, demeaning rows fail test 1; sorting values only, or indexing rows, fail test 2. `explained`: no normalising, squares, roots, cumulative all fail test 1. `loadings`: first-entry-positive, sum-positive, `abs`, signed `argmax`, no flip, flipping one entry all fail test 1. `low_rank`: last `k` pieces, no $\sigma$, $\sigma^2$, `V` for `Vt`, keeping the first rows and columns all fail test 1.
  - `byKey.error`: finding 2.
- **Lesson pointers.** All match the level map: l1 to "lesson 4"; l2 to "lesson 1" (twice) and "level 3"; l3 to "Lesson 4"; l10 to "the next lesson" (l11); l11 to "the covariance lesson" (l7, divides by $n$) and "the last lesson" (l10); l4 to "the Markov chains course" (`markov` exists); within-lesson "first screen" and "last screen" pointers in l4, l6, l7, l8, l12.
- **Hypotheses and conventions.** Stated where they first matter: column-stochastic Markov matrices (l3 screen 9, l4); "every other eigenvalue has $|\lambda| < 1$" for convergence (l4); symmetry for the definiteness tests and for perpendicular eigenvectors (l5, l6); leading minors do not carry over to semidefinite (l6 screen 7, with the counterexample); divide by $n$ in level 2, by $n - 1$ from l11 with the `np.cov`, `np.var`, `np.std` defaults said once (l11 screen 1); energy share against variance share (l10 screen 9, l11 screen 7, review-3); sign and order of `eigh` (l12). $\boldsymbol{\Sigma}$ as stretch matrix against covariance is disambiguated in l9 screen 3 and l11 screen 4.
- **Empirical claims, by Monte Carlo or exhaustive check in the script.** Markov matrices always have eigenvalue 1 and the other eigenvectors sum to 0 (2,000 matrices); spectral theorem (2,000); the eigenvalue, pivot and leading-minor tests agree (4,000); $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$ is the series variance and never negative (500); rank at most $n - 1$ after demeaning (three sizes); the mass inside $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x} \le c$ is $1 - e^{-c/2}$ for three covariance matrices (400,000 draws each); no rank-one matrix beats error energy 81.81 (40,000 tries); a negative determinant needs one reflection in the SVD (1,000); correlation of B with the PC1 score is 0.775 (400,000 draws); `np.linalg.eig` returned a complex array on 188 of 200 rank-deficient covariance matrices, `eigh` never.

## Overlap with earlier reads

Filled after the ledger, the script and the findings above were committed (`322a225`). Earlier reads then opened: `docs/reviews/audit-eigen-1-3.md` (round 1: 11 findings, 3 `wrong`, 8 `imprecise`, and its fix pass), `docs/reviews/review-1.4.md` (eigen section and fix pass) and `docs/reviews/review-problems-1.4-c.md`, searched for each of the six findings above.

| | Count |
|---|---|
| Found by this audit only | 6 (findings 1 to 6) |
| Found by earlier reads only | 25 (the 11 of round 1 and the 14 earlier-only findings round 1 counted; all fixed before this read, so no longer in the content) |
| Found by both (same defect) | 0 |

New `wrong` that no earlier read found: **0** in this round, and **0** from the fix-pass read of the round 1 fix (appended to `docs/reviews/audit-eigen-1-3.md`). That is within the convergence limit of one new `wrong` per three levels.

Notes on the overlap.

- None of the 11 round 1 defects survives: each fixed sentence is a `correct` row in this ledger, and a search of the 22 files found no surviving copy of the old wording.
- Finding 2 is a difference of judgement. Round 1 looked at the four `byKey.error` lines of l12 and homework-3 and passed them as "worded as a load failure, which matches when it fires". Their second sentence ("Replace all three `...` lines") names a run-time cause, which gives `test-1` and never `error` (mutant runs above). Round 1's inbox also noted that these widgets carry only `byKey.error`. The homework-2 `error` line ("Check that `Sigma` is square") was not commented on.
- Finding 1 sits on text `review-1.4.md` touched for another reason (the PC2 exposure, +£64 against +£63, and the layout of model part (d)). No read questioned the 3.3%.
- Finding 5 sits on a sentence `review-1.4.md` noted for its length only.
- Both reads noticed, and neither counted, the wide `axis` and `diag` drag regions of l11 screen 0.

## Gates

- `node tools/validate.mjs`: 0 errors (6,445 warnings across all content; on these files 2 `[shown-arithmetic]` and 2 `[wrong-band]`, covered above).
- `node tools/run-number-scripts.mjs --only eigen` with the venv Python: 4 of 507 scripts, 4 passed, 0 new failures.
- `node tools/grade-all.mjs --file <path> --code --local-cdn <pkgs>`: `homework-2.json` 7 widgets and 1 code widget, 0 failures; `l12-yield-curve.json` 9 widgets and 3 code widgets, 0 failures; `homework-3.json` 6 widgets and 1 code widget, 0 failures.
- `docs/reports/eigen-L1-3-concepts-r2.py`: 881 checks, exit 0.
- No playthrough (content unchanged).

## Fix pass

Opus fixer, branch `fix14-eigen-1-3-r2` from `cbc7228`. Keys, slips, tolerances and hidden tests unchanged. Scratch working: `hedge.py` in the fix scratch folder.

1. fixed differently | Recomputed from the l12 data (`np.cov`, `eigh`): unhedged $\mathbf{s}^T\mathbf{C}\mathbf{s} = 5{,}804{,}254$, equal to $\sum e_i^2\lambda_i$; with $a = 597$, $b = 302.5$ the hedged variance is 619,492 both ways (10.7%, sd £787), PC3 exposure +676, and the 2y loads 0.7345 on PC3. Lesson explain now keeps "instead of five yields hedged one by one" and says the hedged book keeps about 11% because the 2y loads 0.73 on PC3; homework-3 part (d) reads "yields' variance", "can remove most of the book's risk", and the first bullet gives about 11% and near £790 with the 0.73 reason. Same reading also fixed in `l11` `screens[9].explain` ("removes the 95%"): shorting B one for one gives $\text{Var}(A - B) = 2 + 2 - 3.6 = 0.4 = 2\lambda_2$, a fifth of $\text{Var}(A) = 2.0$, not 5%. Searched eigen level 4 (l13 to l17, `homework-4`, `problems-4`, `review-4`) and all exams for the same inference: none found (l17 and topic-1.4 hedges are least-squares or Greeks hedges, topic-1.4 item 29 states the level share only). Not searched: other courses.
2. fixed | AUTHORING engine pass 7 package 1 point (2): `error` fires only on load failure or an unfinished run. All five `error` lines now read as a load failure; the run-time advice moved to `test-1` (homework-2 merged with its existing `test-1`), worded to fit every mistake that first fails test 1. Added `mutants` (all `test: 1`, verified by `grade-all --code`, and a deliberately wrong test number on a scratch copy is caught): each starter, plus divide by $n$ and no reverse (l12 s1), no normalising (s2), no flip (s4), last `k` pieces (homework-3), $\mathbf{D}\mathbf{D}^T$ and $n - 1$ (homework-2).
3. fixed differently | $|\mathbf{T}\mathbf{p}| = |\mathbf{T}\mathbf{q}| = \sqrt{20}$; length factors 4.47, 2 and 3.16. Line now says the learner picked the vector whose length grows most, by $\sqrt{20} \approx 4.47$.
4. fixed | Both shown sums were `false as stated` at printed precision. homework-1: $217.19 - 11.62 = 205.57$, not 205.56; exact $\tfrac{400}{3}(1.05)^{10} - \tfrac{100}{3}(0.9)^{10} = 205.56334$ (8 s.f.); now $\tfrac{400}{3}(1.628895) - \tfrac{100}{3}(0.348678) \approx 217.186 - 11.623 = 205.563$. l11: $0.894 \times 1.9 + 0.447 \times 1.2 = 2.235$, not 2.236; exact $\sqrt5 = 2.2360680$ (8 s.f.); now $0.8944 \times 1.9 + 0.4472 \times 1.2 = 2.2360$ printed as 2.236. Keys 205.56 and 2.236 unchanged. Validator `[shown-arithmetic]` on eigen L1 to L3: none left (one remains in l16, level 4, not edited).
5. fixed | $\operatorname{diag}(2.5, 0.8, 0)$ has the stated eigenvalues with zero-variance portfolio $(0, 0, 1)$; eigenvalue 0 gives $\operatorname{Var}(\mathbf{w}^T\mathbf{r}) = 0$, so $\mathbf{w}^T\mathbf{r}$ is constant, and an ETF is an affine combination of others only when $\mathbf{w}$ has two or more non-zero entries. Key text, the `one-asset` why ("can mix two or all three ETFs") and the explain changed; key unchanged and still the only option that must hold.
6. fixed differently | $\mathbf{R}^T\mathbf{R}$ ($2 \times 2$, positive definite for independent columns, Strang 6.5) against $\mathbf{R}\mathbf{R}^T$ ($3 \times 3$, rank 2, semidefinite). Title now "A bowl from $\mathbf{R}^T\mathbf{R}$" (lesson screen titles take maths) instead of the awkward "A transpose times its matrix".

Gates: validator 0 errors (no eigen L1 to L3 `shown-arithmetic` or `float-example`); voice scan 35 on the 8 files, 0 over and 0 explanations over three sentences; concepts script 881 checks, exit 0 (unchanged); `run-number-scripts --only eigen` 4 of 4 passed; `grade-all --code` 0 failures on l12, homework-2, homework-3; playthrough green desktop and `--mobile` for l1, l6, l11, l12, homework-1 to -3, review-2.

## Fix-pass read (round 2 fix)

Reader: the round 3 auditor (Fable), after its own blind findings were committed (`11b8449` on `audit14-eigen-1-3-r3`). Read: `git diff cbc7228..94319ca -- app/content/courses/eigen/`, 8 files, 24 changed strings and 12 new `mutants` entries. Each new or changed sentence is a row below, with the verdicts and basis rules of the auditor brief. Numbers are recomputed in `docs/reports/eigen-L1-3-concepts-r3.py`; code lines were tested with my own programs under the page grader (`grade-all --code` on scratch copies, Pyodide 0.27.7).

| File | JSON path | New or changed claim (short) | Verdict | Basis |
|---|---|---|---|---|
| `homework-1.json` | `items[5].explain.text` | $\tfrac{400}{3}(1.628895) - \tfrac{100}{3}(0.348678) \approx 217.186 - 11.623 = 205.563$ | correct | $1.05^{10} = 1.628895$, $0.9^{10} = 0.348678$; the products are 217.186 and 11.623 at three places and their difference is 205.563; $\mathbf{G}^{10}(100, 100)$ gives 205.5633 by matrix power. Key 205.56 unchanged. |
| `homework-2.json` | `items[9].feedback.byKey.error` | The code did not load, so no test ran; look for a syntax slip | correct | `error` fires only on a load failure (AUTHORING, engine pass 7); no run-time mistake is named. |
| `homework-2.json` | `items[9].feedback.byKey.test-1` | Test 1 expects $\boldsymbol{\Sigma}$ with 6.5, 3 and 2, one row and column per asset; demean, divide by 4 not 3 | correct | $\boldsymbol{\Sigma} = (6.5, 3; 3, 2)$ with divisor $n = 4$ (`np.cov`, `bias=True`). Each named mistake first fails test 1 under the grader: $\mathbf{D}\mathbf{D}^T$, no demeaning, $n - 1$. |
| `homework-2.json` | `items[9].widget.mutants` (3) | starter; $\mathbf{D}\mathbf{D}^T$; $n - 1$: each first fails test 1 | correct | `grade-all --code` on the file: 0 failures. |
| `homework-3.json` | `items[7].feedback.byKey.error` | Load failure only | correct | As above. |
| `homework-3.json` | `items[7].feedback.byKey.test-1` | Test 1 checks the rank-1 matrix; multiply the first `k` columns of `U`, values of `s` and rows of `Vt`, no `...` left | correct | Under the grader the starter, the last `k` pieces, a product without `s`, and `V` in place of `Vt` all first fail test 1. A rank-1-only outer product first fails test 2, which has no line of its own and falls to the generic one. |
| `homework-3.json` | `items[7].widget.mutants` (2) | starter; last `k` pieces: first fail test 1 | correct | `grade-all --code`: 0 failures. |
| `homework-3.json` | `items[8].model`, part (d), second sentence | PC1 and PC2 explain 96.7% of the yields' variance, so two instruments can remove most of the book's risk | correct | $(36.08 + 7.16)/44.71 = 0.967$. The 2y and 30y hedge removes 89% of this book's P&L variance (script `h3 longform` check), so "most" holds and the share is now tied to the yields. |
| `homework-3.json` | `items[8].model`, part (d), first bullet | PCs 3 to 5 carry 3.3% of the yields' variance; the 2y loads 0.73 on PC3, so the hedge adds curvature exposure; the hedged book keeps about 11%, sd near £790 | correct | $\lambda_3 + \lambda_4 + \lambda_5 = 1.4718$ of 44.711 is 3.29%. PC3 loading of the 2y is 0.7345. PC3 exposure goes from +150 unhedged to +676 hedged. Hedged variance is 10.7% of 5,804,254, sd £787 (independent `np.cov` and `eigh` run). |
| `l1-directions-that-stay.json` | `screens[5].feedback.byKey.p` | The learner picked the vector whose length grows most, by $\sqrt{20} \approx 4.47$; growth does not matter | correct | Length factors: $\sqrt{20} = 4.47$ for $\mathbf{p}$, 2 for $\mathbf{q}$, $\sqrt{10} = 3.16$ for $\mathbf{r}$. $(4, 2)$ is not a multiple of $(1, 0)$. |
| `l11-principal-components.json` | `screens[3].explain.text` | $z_1 = 0.8944 \times 1.9 + 0.4472 \times 1.2 = 2.236$ | correct | $1.69936 + 0.53664 = 2.2360$; exact value $\sqrt5 = 2.23607$. |
| `l11-principal-components.json` | `screens[9].explain.text` (the edit outside the findings) | Shorting B against A removes the common move and keeps the spread: $\text{Var}(A - B) = 0.4$, a fifth of $\text{Var}(A) = 2.0$ | correct | From the six-day table with divisor $n - 1$: $\text{Var}(A) = \text{Var}(B) = 2.0$, $\text{Cov} = 1.8$, so $\text{Var}(A - B) = 2 + 2 - 3.6 = 0.4 = 2\lambda_2$. $A - B$ is $\sqrt2$ times the PC2 score and has no PC1 part, since $(1, -1) \perp (1, 1)$. $0.4/2.0 = \tfrac15$. The old "removes the 95%" confused a share of total variance with what one hedge leaves. |
| `l12-yield-curve.json` | `screens[1]`, `[2]`, `[4]` `.feedback.byKey.error` | Load failure only | correct | As above. |
| `l12-yield-curve.json` | `screens[1].feedback.byKey.test-1` | Test 1 checks the eigenvalues, largest first: demean, divide by $n - 1$, reverse, no `...` left | correct | Under the grader: starter, no demeaning, divide by $n$, rising order and an unsorted `eig` all first fail test 1. Values sorted with vectors left in place first fails test 2 (generic line). |
| `l12-yield-curve.json` | `screens[2].feedback.byKey.test-1` | Test 1 checks the five shares: divide each eigenvalue by their sum | correct | Starter, no division, share of the largest, squares and cumulative shares all first fail test 1. |
| `l12-yield-curve.json` | `screens[4].feedback.byKey.test-1` | Test 1 checks all three columns: largest absolute loading, flip the whole column when negative | correct | Starter, no flip, first-entry rule, sum rule, signed `argmax`, one entry flipped and `abs` all first fail test 1. A last-entry rule passes test 1 and first fails test 2 (generic line). `eigh` under Pyodide returns PC1 negative, so the no-flip program does fail. |
| `l12-yield-curve.json` | `screens[1]`, `[2]`, `[4]` `.widget.mutants` (7) | each first fails test 1 | correct | `grade-all --code`: 0 failures. |
| `l12-yield-curve.json` | `screens[8].explain.text` | Two hedges can zero PC1 and PC2, instead of five yields one by one; PCs 3 to 5 hold 3.3% of the yields' variance, yet this hedged book keeps about 11% of its P&L variance, because the 2y loads 0.73 on PC3 | correct | Exposures $-399$ and $+63$ from the table. The exact two-factor hedge (598.8 and 300.4 £ per bp) and the rounded one (597, 302.5) both leave 10.7%. Of the hedged PC3 exposure of 676, 438 comes from the 2y position, so the stated cause is the main one. |
| `l6-bowls.json` | `screens[5].title` | A bowl from $\mathbf{R}^T\mathbf{R}$ | correct | The screen builds $\mathbf{R}^T\mathbf{R} = (2, 1; 1, 2)$, positive definite since the columns of $\mathbf{R}$ are independent (Strang 6.5). |
| `review-2.json` | `items[6].widget.options[0].text` | Some portfolio of the three has a constant return | correct | Eigenvalue 0 with eigenvector $\mathbf{w}$ gives $\text{Var}(\mathbf{w}^T\mathbf{r}) = \mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = 0$. It is the only option that must hold. |
| `review-2.json` | `items[6].widget.options[2].why` | One ETF with zero variance can happen, but the 0 does not say so; the eigenvector can mix two or all three | correct | $\operatorname{diag}(2.5, 0.8, 0)$ is the single-asset case; $r_C = r_A + r_B$ is the mixed case. |
| `review-2.json` | `items[6].explain.text` | If $\mathbf{w}$ holds two or more ETFs, one is a combination of the others plus a constant | correct | $\mathbf{w}^T\mathbf{r} = c$ with $w_i \neq 0$ solves for $r_i$ as an affine combination of the rest. |

Result: 22 rows, all `correct`; **0 `wrong`**, 0 `imprecise`, 0 `misleading`. Nothing goes back to the fixer from this read.

One note for the round 3 fix pass. The first sentence of `homework-3` `items[8].model` part (d), "five separate hedges would hedge the same level move five times", is old text the round 2 fix kept. Round 3 files it as its finding 4 (`misleading`, minor). It is not counted here, because the fix pass did not write it.
