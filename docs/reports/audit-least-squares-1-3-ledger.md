# Claim ledger: least-squares (topic 1.4), levels 1 to 3, audit round 1

Blind read on commit `71081a6`, 1 Dec 2026. Every row was judged by hand from the content string named; none was generated. Stage 1 course, so the ledger has full depth: definitions, results, method steps, conventions, graded keys, slips, and the reasoning in explanations, hints and feedback. Lines that only restate a row above them (a hint repeating the arithmetic of its key) are folded into that row.

Sources, cited by short name:
- **Strang**: G. Strang, *Introduction to Linear Algebra* (5th ed.), 3.5 (dimensions of the four subspaces), 4.1 (orthogonality of the four subspaces), 4.2 (projections), 4.3 (least squares approximations), 4.4 (orthonormal bases and Gram-Schmidt), 11.2 (norms and condition numbers).
- **Axler**: S. Axler, *Linear Algebra Done Right*, 6.A (inner products, Pythagoras), 6.B (orthonormal bases, Gram-Schmidt), 6.C (orthogonal complements, minimisation).
- **TB**: Trefethen and Bau, *Numerical Linear Algebra*, Lectures 7 and 8 (QR, Gram-Schmidt), 11 (least squares: normal equations, QR, SVD and their costs), 12 (conditioning), 18 and 19 (conditioning and stability of least squares).
- **Wooldridge**: J. Wooldridge, *Introductory Econometrics*, 2.2 (deriving OLS), 2.3 (algebraic properties of OLS, goodness of fit), 2.6 (regression through the origin).
- **BKM**: Bodie, Kane and Marcus, *Investments*, ch. 8 (the index model: alpha and beta from a regression of excess returns).
- **NK**: Nelson and Kang (1981), "Spurious periodicity in inappropriately detrended time series", *Econometrica* 49 (a driftless random walk regressed on time gives an R squared of about 0.44 whatever the sample length).
- **NumPy**: the NumPy reference for `linalg.qr`, `linalg.lstsq`, `linalg.solve`, `cov`, `var`, broadcasting.
- **script**: a check in `docs/reports/least-squares-L1-3-concepts.py` (own recomputation; MC marks the seeded Monte Carlo).
- **grader**: a run of my own programs under the page grader (`tools/code-runner.mjs`, Pyodide 0.27.7), repeated under CPython in the script.

Paths: `s3` is `screens[3]`, `q2` is `quiz[2]`, `i4` is `items[4]`, `i1p2` is `items[1].parts[2]`.

| file | path | claim (short) | verdict | basis |
|---|---|---|---|---|
| l1 | s1.widget, explain | u·v = 0 at (−1, 2) and its multiples; the arrows meet at 90° | correct | Strang 4.1; script |
| l1 | s1.feedback.correct | "Every place where u·v = 0 puts v at a right angle to u" | imprecise | The snap grid lets v sit on the origin, where the dot product is 0 and the lesson's own caption reads "undefined"; script F8 |
| l1 | s1.options flat, small | opposite arrows give −5; close arrows give 5 | correct | script |
| l1 | s2.prose | orthogonal defined by u·v = 0; the vectors orthogonal to (2, 1) fill one line through the origin | correct | Strang 4.1 |
| l1 | s2.widget, byKey | target (−2, 4); "opposite" has dot −5; "flip-one" has dot −3 and is a reflection | correct | script |
| l1 | s3 key, slips | \|u+v\|² = 25 = 5 + 20; 5 is the length; (√5 + √20)² = 45 | correct | script |
| l1 | s4 key, slips, explain | excess 10 = 2 u·w; \|u+w\|² = \|u\|² + 2u·w + \|w\|²; Pythagoras holds exactly when the middle term is 0 | correct | Axler 6.A; script |
| l1 | s5 key, explain | three dot products 0; checking the two basis vectors covers the plane; "orthogonal subspaces" defined | correct | Strang 4.1; script |
| l1 | s6 key, options, explain | floor and wall are not orthogonal subspaces; they share (1, 0, 0); two planes through 0 in R³ always share a line | correct | Strang 4.1 (dimension count 2 + 2 > 3) |
| l1 | s6.option yes-normals | normals (0, 0, 1) and (0, 1, 0) measure the angle between the planes | correct | derivation |
| l1 | s7.prose, key, explain | orthogonal complement defined; complement of a plane in R³ is a line; dimensions add to 3 | correct | Strang 4.1; Axler 6.C |
| l1 | s8 order | proof of \|u+v\|² expansion, four lines in order, each reason right | correct | Axler 6.A |
| l1 | s9 key, slips | short £60,000 of C; 60,000, −90,000, −80,000 slips | correct | script |
| l1 | s9.prose, explain | market-neutral book: w·β = 0; a 1% market move changes value by 0.01 w·β to first order; neutral to several factors means in the complement of their span | correct | BKM ch. 8 (beta as first-order market sensitivity); Strang 4.1 |
| l1 | summary.ideas, formula, trap | zero vector orthogonal to all; Pythagoras iff orthogonal; a basis check is enough; two planes in R³ never orthogonal | correct | Strang 4.1 |
| l1 | q0 | (2, −1, 0) ⟂ (1, 2, 2); other dots −9, 4, 4 | correct | script |
| l1 | q1 | 0 is orthogonal to every vector; orthogonality is defined by the dot product, not an angle | correct | Strang 4.1 |
| l1 | q2 key, slips, explain | \|u − v\| = 13; slips 7, 17, 169 | correct | script |
| l1 | q3 key, options, explain | (1, 1, −2) neutral to both; exposures of the other books 5, (0.4, 2), 4; one-dimensional complement | correct | script |
| l2 | s0 key, options, explain | solutions of Ax = 0 for A = (1 2) lie on the line at right angles to the row | correct | Strang 4.1; script |
| l2 | s1.prose | nullspace and row space defined; row space named C(Aᵀ) | correct | Strang 3.5 |
| l2 | s1.widget, byKey no-origin, R | P, Q, S in N(A); the zero vector is in every nullspace; R gives 10 | correct | script |
| l2 | s1.feedback.byKey.T | "(−1, 2) or (2, −1) would work" | wrong | −1 + 2(2) = 3, so (−1, 2) is not in N(A); (−2, 1) is; script F1 |
| l2 | s2 key, explain | x = (1, −3, 1); each equation says x is orthogonal to one row | correct | Strang 4.1; script |
| l2 | s3 key, options, explain | y·x = 0 for any combination of the rows; y = (3, 8, 21); N(A) ⟂ C(Aᵀ) | correct | Strang 4.1; script |
| l2 | s4 key, slips, explain | dim N(B) = n − r = 3; three free columns give three special solutions | correct | Strang 3.5 |
| l2 | s5.prose, key, explain | N(Aᵀ) partners C(A); target (−2, 1); dimensions r = 1 and m − r = 1 | correct | Strang 4.1; script |
| l2 | s5.widget.wrong on-columns | a wrong region at (−2, −4) with its own feedback line | imprecise | The canvas y range is −2 to 7 and the head is clamped to it (`vectors.js` line 209), so the region cannot be reached; script F7 |
| l2 | s5.byKey row-null | region near the nullspace of A, from x₁ + 3x₂ = 0 | correct | (−2, 0.5) is the snapped point; (−2, 2/3) is on that line; script |
| l2 | s6 key, options, explain | nullspace vectors have n entries, columns have m: no dot product between them | correct | Strang 3.5 |
| l2 | s7.prose, key, explain | two orthogonal pairs; dimensions fill each space so each pair are complements; 4 by 6 rank 3 dimensions | correct | Strang 4.1 (fundamental theorem, part 2) |
| l2 | s8 order | proof of N(A) ⟂ C(Aᵀ) via (Aᵀc)ᵀx = cᵀAx = 0 | correct | Strang 4.1 |
| l2 | s9 key, slips, explain | k = −4; N(E) is a line through (1, 1, −2) | correct | script |
| l2 | summary | row picture of Ax = 0; dimensions n − r, r, m − r, r; trap on spaces | correct | Strang 3.5, 4.1 |
| l2 | q0, q1 | N(A) of a 3 by 5 rank 3 matrix lives in R⁵ with dimension 2; (3, 0, −1) in N((1 2 3)) | correct | script |
| l2 | q2 key, explain | \|x + y\| = 5; every input splits into a row space part and a nullspace part | correct | Strang 4.1 |
| l2 | q3 key, options | invertible A has N(A) = {0}; never the empty set; all of R³ only for the zero matrix | correct | Strang 3.5 |
| l3 | s0 key, explain | c₁q₁ + c₂q₂ rebuilds v; the dot products are the coordinates | correct | Strang 4.4; Axler 6.B |
| l3 | s0.option short.why | "Dot products with unit vectors do not shrink anything" | imprecise | q·v = \|v\| cos θ is shorter than \|v\| off the axis; the corner reaches the head because the two parts are the legs of a right triangle; script F13 |
| l3 | s1.prose, key, explain | orthonormal defined; QᵀQ = I; a square Q with this is an orthogonal matrix | correct | Strang 4.4 |
| l3 | s2 key, explain | c = Qᵀv = (7, −1); Qᵀ is the inverse of Q (square case) | correct | script |
| l3 | s3 key, slips, explain | \|Qx\| = 5; Q is a rotation (det 1); angles are kept | correct | script; Strang 4.4 |
| l3 | s4 key, options | R and P orthogonal; S and T have determinant 1 but change lengths | correct | script |
| l3 | s4.explain | "Rotations and permutations are the standard orthogonal matrices" | imprecise | Reflections are the third standard family (Strang 4.4 lists rotation, permutation, reflection); a reflection has determinant −1 and is neither; script F4 |
| l3 | s5 key, slips, explain | top-left of QQᵀ is 5/9; QQᵀ is 3 by 3 of rank 2; it projects onto the column plane | correct | script; Strang 4.4 |
| l3 | s6 key, options, explain | orthogonal non-unit columns give 2I; c = ½Qᵀb | correct | script |
| l3 | s7.prose, key | three rules; Q⁻¹ = Qᵀ only when square | correct | Strang 4.4 |
| l3 | s8 order, explain | \|Qx\|² = xᵀQᵀQx = \|x\|²; holds for tall Q; (Qx)·(Qy) = x·y | correct | Strang 4.4 |
| l3 | s9 key, explain | f₁ = 5, f₂ = 1; Σf₁f₂ = 0 so uncorrelated (both series have mean 0); 104 = 100 + 4; q₁, q₂ are the principal directions of this data | correct | script (eigenvectors of the 2 by 2 sum-of-squares matrix, eigenvalues 100 and 4) |
| l3 | summary | QᵀQ = I; coordinates are dot products; lengths and angles kept; tall Q has QQᵀ ≠ I; trap | correct | Strang 4.4 |
| l3 | q0 to q3 | c₂ = −2.2; R⁻¹ = Rᵀ; tall Q statement; divide columns by 5 | correct | script |
| l4 | s0 key, slip, explain | t = 1.2 from 30 − 25t = 0; at the tip e·a₁ = 5; foot (3.6, 4.8) | correct | script |
| l4 | s1.prose, key, slips, explain | projection multiple a₂·a₁ / a₁·a₁; slips 6, 30, 0.75; with a unit q₁ the projection is (a₂·q₁)q₁ | correct | Strang 4.2 |
| l4 | s2 key, byKey | e₂ = (−1.6, 1.2); flipped and tip regions | correct | script |
| l4 | s3 key, explain | \|e₂\| = 2, q₂ = (−0.8, 0.6); same span; the process is Gram-Schmidt | correct | Strang 4.4; Axler 6.B |
| l4 | s4 key, explain | a₃·q₁ = a₃·q₂ = 3, e₃ = (2, −2, 1), length 3 | correct | script |
| l4 | s5 key, options, explain | subtracting projections onto the original a₁, a₂ removes the shared part twice; (1, −4, −1)·a₁ = −9 | correct | script; Strang 4.4 |
| l4 | s6 key, options, explain | zero leftover exactly when the vector depends on the earlier ones; 0 cannot be normalised; drop it | correct | Axler 6.B |
| l4 | s7.prose, key, options, explain | Gram-Schmidt formula; subtract then normalise; normalising first leaves length 2/√40 | correct | script |
| l4 | s8 order, explain | e₂·q₁ = 0 proof; unit length used on line 3 | correct | Axler 6.B |
| l4 | s9 key, slips, explain | 0.8; pure value (0.4, 1.6, 0.2, −2.2); the first factor keeps the shared movement | correct | script (both series have mean 0, so 0.8 is a regression beta) |
| l4 | summary | projection onto a line; Gram-Schmidt; zero leftover; subtract along the q's | correct | Strang 4.4 |
| l4 | q0 to q3 | e₂ = (−1, 1); \|e₂\| = 3.4; dependent pair; order decides the first direction | correct | script |
| r1 | i0 to i3 | k = 10; dim N(Aᵀ) = 1; c = (3, 4); q₂ = (−0.6, 0.8) | correct | script |
| r1 | i4, i5 | line and plane are orthogonal complements; (−2, 1, 0) spans N(A); option dots | correct | script |
| r1 | i6 | QᵀQ = I₂ and lengths kept; QQᵀ ≠ I₃; no inverse for a tall Q | correct | Strang 4.4 |
| r1 | i7 | coefficient 1; pure value (2, 2, −2, −2), orthogonal to the market | correct | script |
| h1 | i0, i1 | u·v = t² + 2t − 3; orthogonal at t = 1, −3 | correct | script |
| h1 | i2 | complement spanned by (1, −2, 1) | correct | script |
| h1 | i3 | N(Aᵀ) ⟂ C(A) proof; complements in Rᵐ | correct | Strang 4.1 |
| h1 | i4 | c = −2, d = 2; exposure-free trades form a plane (4 − 2) | correct | script |
| h1 | i5, i6 | x = Qᵀb = (4, −1, −1); non-unit columns need division by 5 | correct | script |
| h1 | i7 | q₂ = ⅓(1, −2, 2), q₃ = ⅓(2, −1, −2) | correct | script (signed QR) |
| h1 | i8.model, rubric | 0.4; (0.2, 1.8, 0.6, −2.6); 12 = 1.6 + 10.4; value first gives 1/3 and (5/3, −7/3, 2/3, 0); the order decides which factor keeps the overlap; span and total fit unchanged | correct | script; Strang 4.4 |
| p1 | i0 parts 0 to 3 | y = (1, −1, 1); h = 2; plan (3, 1); new plan (3.5, −0.5, 1); all slips | correct | script |
| p1 | i0p1.explain | C(A) is the orthogonal complement of N(Aᵀ), so reachable means y·b = 0 | correct | Strang 4.1 |
| p1 | i1 parts 0 to 3 | c₄ = (1, −1, −1, 1); readings (3, 1, −1, 2); power rises by 60; slips 36, 15 | correct | script |
| p1 | i2.prose | each Gram-Schmidt step slides an edge along the earlier ones and keeps the volume | correct | determinant unchanged by adding multiples of rows; script (det = 27) |
| p1 | i2 parts 0 to 3 | e₂ = (2, −2, −1); area 9; e₃ = (1, 2, −2); volume 27; all slips | correct | script |
| p1 | i3 parts 0 to 3 | s₂ = (−2, 1, 0, 1); e₂ = (−1, 1, −1, 1); coefficient −2; safe change (3, −2, 1, −2); all slips | correct | script |
| p1 | i3p2.explain | the rows are orthogonal to s₁ and e₂ because the row space is orthogonal to N(A) | correct | Strang 4.1 |
| l5 | s0 key, byKey, explain | closest point (6.6, 8.8), distance 2; 6.32, 3.33, 2.5 for the three slips; the dashed segment meets the line at a right angle | correct | script |
| l5 | s1 key, options, explain | dot product 55 − 25x is 0 exactly at the closest point; it keeps falling past it | correct | script |
| l5 | s2.prose, key, slips | projection and error defined; x = 2.2; slips 55, 11, 0.4545, 0.44 | correct | Strang 4.2; script |
| l5 | s3, s4, s5 | p and e in coordinates; x = −1 when a·b < 0 (obtuse angle); p = 0 when b ⟂ a; p = b when b is on the line | correct | script |
| l5 | s6 key, options, byKey, explain | divide by \|a\|², not \|a\|; a·b/\|a\| is the length of p; rescaling a leaves p unchanged | correct | Strang 4.2; script |
| l5 | s7 order, explain | derivation of p = (a·b / a·a) a for a non-zero a; valid in any dimension | correct | Strang 4.2 |
| l5 | s8.prose, key, slips, explain | beta as the projection multiple of s on m, "ignoring average returns"; β = 1.2; slips | correct | script; convention stated on the screen (and both series sum to 0 here) |
| l5 | s9 key, explain | idiosyncratic part (0.2, 0.3, 0.1, −0.4, −0.2), orthogonal to m; a hedge of β units removes the systematic part | correct | script; BKM ch. 8 |
| l5 | summary | foot of the perpendicular; formula; beta; trap | correct | Strang 4.2 |
| l5 | q0 to q4 | (3, 3); b itself; √20; β = 1.5; rescaling by −2 leaves p | correct | script |
| l6 | s0 key, explain | projection is linear, so a matrix does it | correct | Strang 4.2 |
| l6 | s1, s2, s3 | columns of P are the projections of (1, 0) and (0, 1); Pb = (6.6, 8.8); P = aaᵀ/aᵀa | correct | script |
| l6 | s4 key, options, explain | Pp = p; P² = P; Pᵀ = P | correct | Strang 4.2 |
| l6 | s5 key, explain | I − P gives the error and projects onto the perpendicular line through (−4, 3) | correct | script |
| l6 | s6, s7 | AᵀA = [[3, 3], [3, 5]], symmetric; inverse ⅙[[5, −3], [−3, 3]]; P printed; p = (5, 2, −1); e ⟂ both columns | correct | script |
| l6 | s8 key, options, explain | no cancelling for a tall A; legal for square invertible A, where P = I | correct | Strang 4.2 |
| l6 | s9.prose, order | derivation from Aᵀ(b − Ax̂) = 0 with independent columns assumed; AᵀAx = 0 forces \|Ax\|² = 0 so AᵀA is invertible | correct | Strang 4.2 (the hypothesis is stated in the prose) |
| l6 | s10 key, explain | fitted (−0.75, 1, 2.75); line 1 + 1.75m; H equals P because the columns span the same plane; a projection matrix depends only on the space | correct | script |
| l6 | s10.explain | "an alpha of 1% and a beta of 1.75" for the intercept and slope of a regression of returns | imprecise | First place the intercept is called alpha; no screen in levels 2 or 3 says whether returns are raw or in excess of the risk-free rate, and alpha is defined on excess returns (BKM ch. 8); script F12 |
| l6 | summary, q0 to q3 | formulas; P = QQᵀ for orthonormal columns; projection test P² = P, Pᵀ = P; (I − P)b = (4, −2) | correct | Strang 4.2, 4.4; script |
| l7 | s0 key, options, explain | \|b − P\|² − \|P − p\|² = 5 for every P on the line; p is the closest point | correct | script |
| l7 | s1 key, options | Pythagoras holds because P − p lies along the line and e ⟂ the line | correct | Axler 6.C |
| l7 | s2 key, explain | Aᵀe = 0; e lies in N(Aᵀ), the left nullspace | correct | Strang 4.2 |
| l7 | s3, s4 | \|b − q\|² = 38 = 6 + 32; a b ⟂ the plane projects to 0; b in the plane is its own projection | correct | script |
| l7 | s5 key, options, explain | e·a = 0 but e·b = \|e\|²; the error is perpendicular to b only when e = 0 | correct | derivation |
| l7 | s6 order, feedback.correct, explain | proof that e ⟂ C(A) and p is the unique closest point | correct | Strang 4.3; Axler 6.C |
| l7 | s7 key, explain | residuals (0.2, 0.1, −0.2, −0.1) sum to 0 and m·e = 0; with mean-zero residuals m·e = 0 means uncorrelated | correct | script (the printed fit is the least squares fit); Wooldridge 2.3 |
| l7 | s8 key, options, explain | m·e > 0 means beta is too low; raising it lowers \|e\|² | correct | d(SSE)/dβ = −2 m·e |
| l7 | summary, q0 to q3 | Aᵀe = 0; Pythagoras; residual facts with an intercept; e = (−2, −1, 3); 6; e·p = 0; r = −0.4 | correct | script; Wooldridge 2.3 |
| l8 | s0, s1, s2 | q₁ = ⅓(1, 2, 2); v = (2, 1, −2); R = QᵀA = [[3, 3], [0, 3]]; lengths on the diagonal, removed amounts above | correct | script; TB Lecture 7 |
| l8 | s3 key, byKey, explain | entries with i > j are 0; diagonal entries are positive lengths; R is always upper triangular | correct | TB Lecture 7 (independent columns) |
| l8 | s4, s5 | Qᵀb = (6, −3); p = (0, 3, 6); x̂ = (3, −1); normal-equation check (18, 9) | correct | script |
| l8 | s6 key, options, explain | R = QᵀA, not AQᵀ; QQᵀ is a projection, not I | correct | script |
| l8 | s7 order, feedback.correct, explain | Rx̂ = Qᵀb from the normal equations; Rᵀ is invertible when the columns are independent | correct | Strang 4.4; TB Lecture 11 |
| l8 | s8 key, slips | stored determinant 0; exact 0.0006 | correct | script |
| l8 | s8.explain | condition number about 245 for A and 60,000 for AᵀA; R = [[1.732, 1.732], [0, 0.0141]] | correct | script; TB Lecture 11 |
| l8 | s8.explain | "Forming AᵀA squares the small difference 0.01 into 0.0002" | imprecise | 0.01² = 0.0001; the 0.0002 is the sum of two such squares; script F5 |
| l8 | s9.prose | NumPy's `lstsq` never forms AᵀA; it takes an orthogonal route | correct | NumPy (`lstsq` calls LAPACK `gelsd`, an SVD route) |
| l8 | s9.widget, tests, how | solution passes 9 tests; starter fails; test figures | correct | script; grader |
| l8 | s9.feedback.byKey.test-1 | `Q @ b` instead of `Q.T @ b` | correct | grader: first fails test 1 |
| l8 | s9.explain | reduced QR gives 3 by 2 Q and 2 by 2 R, possibly with negative diagonal signs that cancel | correct | NumPy |
| l8 | summary, q0, q1, q2 | R is 3 by 3; r₁₂ = 2.2; x̂₁ = 1.5 | correct | script |
| l8 | q3 key, feedback, explain | κ(AᵀA) = κ(A)²; about log₁₀ κ digits lost; QR or the SVD is used | correct | TB Lectures 12, 19 (2-norm condition number; rule of thumb) |
| r2 | i0 to i2 | p = (1, 2, 2), e = (2, 1, −2); β = 0.75 with "ignore average returns"; P = ⅕[[1, 2], [2, 4]] | correct | script |
| r2 | i3 | P² = P, Pᵀ = P, (I − P)² = I − P; P not invertible | correct | Strang 4.2 |
| r2 | i4, i5 | projection test: in C(A) and Aᵀ(b − p) = 0; e·b = \|e\|² = 3 | correct | script |
| r2 | i6, i7 | R = [[5, 6.2], [0, 3.4]]; x̂ = (7, −1) | correct | script |
| r2 | i8 key, options, explain | AᵀA squares κ; both routes agree in exact arithmetic; QR costs about twice as much as forming AᵀA; R keeps κ | correct | TB Lecture 11 (work 2mn² − ⅔n³ against mn² + ⅓n³) |
| h2 | i0, i1, i2 | p = (4, −2, 4), distance 3; entry k/(1 + k²), tending to 0; x̂ = (1, 1), p = (1, 1, 2) | correct | script |
| h2 | i3 | proof of P² = P and Pᵀ = P | correct | Strang 4.2 |
| h2 | i4, i5 | β = 1.25, hedged (0, −0.25, 0.5, −0.25); R = [[3, 6], [0, 3]], Qᵀb = (6, 6), x̂ = (−2, 2) | correct | script |
| h2 | i6 key, slips, explain | κ(A) ≈ 2,449, κ(AᵀA) ≈ 6 × 10⁶; about 7 digits lost against 3.4 | correct | script |
| h2 | i7 | P = I for an invertible square A | correct | Strang 4.2 |
| h2 | i8.model, rubric | α = 0.4, β = 1.2; e = (−0.2, 0.6, −0.6, 0.2); 1.5 = 0.8 + 0.7; QR loses about half as many digits | correct | script; TB Lecture 19 |
| h2 | i9.prose, solution, explain | P = F(FᵀF)⁻¹Fᵀ = QQᵀ; the neutral part has Fᵀ(neutral) = 0; `matrix_rank` flags dependence after rounding | correct | Strang 4.4; NumPy; grader |
| h2 | i9.feedback.byKey test-1, 9, 10, 11 | the mistakes these lines name | correct | grader: each first fails the test whose line names it |
| h2 | i9.feedback.byKey.test-2 | "Adding the projections onto each column separately works only when the columns are perpendicular" | imprecise | True, but that program first fails test 1 (its neutral signal is wrong too), so the learner is told "not `fitted` minus `s`" instead; grader, script F10a |
| h2 | i9.feedback.byKey.test-3 | "Check that ... the inverse of FᵀF sits in the middle" | imprecise | A P without the inverse first fails test 1; the line shows only when P alone is wrong; script F10b |
| h2 | i9.feedback.byKey.test-7 | "`Q @ Q.T`, not `Q.T @ Q`" | imprecise | `Q.T @ Q` is k by k, so it first fails test 3 (or test 1 if used for `fitted`); the line cannot be reached by the mistake it names; script F10c |
| h2 | i9.feedback.byKey.test-13 | "These two factors are highly correlated but independent" | imprecise | One of the two is the ones column, and the correlation of a constant with anything is undefined (0/0); the columns are nearly parallel; script F11a |
| h2 | i9.prose, tests | "Factors that are only highly correlated are still independent, so do not refuse them" is enforced | imprecise | No hidden test has two non-constant columns with a high correlation; a program that refuses a correlation above 0.99 passes all 13 tests; grader, script F11b |
| p2 | i0 parts 0 to 3 | grey (140, 140, 140); colour (60, 0, −60); F b = (170, 140, 110); F² = P + ¼(I − P), so (155, 140, 125); F is not a projection | correct | script |
| p2 | i1 parts 0 to 3 | x̂ = 1.4; e = (−3.6, 4.8); 6 km; 0.71 km more to J by Pythagoras; all slips | correct | script |
| p2 | i2 parts 0 to 2 | n = (−2, −1, 1); e = 2n; p = b − e = (2, 3, 7); projecting onto the plane is I − Pₙ | correct | script; Strang 4.2 |
| p2 | i2p3.question | "where its plumb line should meet the panel", keyed on the foot of the normal (2, 3) | misleading | A plumb line hangs vertically; the vertical foot is the item's own wrong option (−2, 1); script F6 |
| p2 | i2p3 key, slips, explain | (2, 3); normal equations (16, 10) agree | correct | script |
| p2 | i3 parts 0 to 4 | r₁₂ = 7; q₂ = (6, 2, −3)/7; Qᵀb = (21, 7); x̂ = (2, 1); miss 7; 539 = 490 + 49; all slips | correct | script |
| l9 | s0 key, options, explain | no line through (0, 1), (1, 3), (2, 2); residual defined as the point's y minus the line's height | correct | script |
| l9 | s1 key, slips, explain | sum of squared residuals defined; with slope 0.5 the best intercept is 1.5, sum 1.5 | correct | script |
| l9 | s2, s3 | A is 3 by 2: overdetermined defined; reachable b has equally spaced entries; (4, 3, 2) | correct | Strang 4.3 |
| l9 | s4 key, explain | p = (1.5, 2, 2.5); Ax̂ = p has the exact solution (1.5, 0.5) | correct | script |
| l9 | s5 key, explain | points on a line give sum 0; an overdetermined system can still be solved exactly | correct | script |
| l9 | s6 key, slips, explain | dropping an equation costs 9 against 1.5 | correct | script |
| l9 | s7.prose, key, explain | exact solution only when b is in C(A); otherwise solve Ax̂ = p; the sum of squared residuals is \|b − Ax\|²; hence "least squares" | correct | Strang 4.3 (independent columns were assumed where the formula was derived, l6 s9, and are restated in l10 s7) |
| l9 | s8 order, explain | check Aᵀe = (0, 0) for the best line | correct | script |
| l9 | s9 key, slips, explain | trend 100.5 + 0.5t; shifting by a multiple of (1, 1, 1) shifts the projection | correct | script |
| l9 | summary, q0 to q3 | n equations in two unknowns; 20 by 2; (1, 2, 4); 1.5; y = 4 − x | correct | script |
| l10 | s0, s1 | Aᵀe = (0, −1) for the guess; caption (6 − 3C − 3D, 7 − 3C − 5D); both zero at 1.5 + 0.5x | correct | script |
| l10 | s2 order, explain | normal equations derived; "normal means perpendicular"; two equations however many points | correct | Strang 4.3 |
| l10 | s3, s4 | AᵀA and Aᵀb hold n, Σx, Σx², Σy, Σxy; solution (1.5, 0.5); the normal equations give the least squares line | correct | Strang 4.3; script |
| l10 | s5 key, options, byKey, explain | x̂ = (AᵀA)⁻¹Aᵀb; AAᵀ is 3 by 3 of rank 2 (row 3 = 2 row 2 − row 1); a 3 by 2 matrix has no inverse | correct | script |
| l10 | s6 key, slips, explain | equal x values make AᵀA singular; every line through (2, 2) fits equally well; AᵀA is invertible exactly when the columns are independent | correct | Strang 4.3 |
| l10 | s7.prose, key, explain | with independent columns x̂ = (AᵀA)⁻¹Aᵀb; AᵀA is 2 by 2 for any number of days | correct | Strang 4.3 |
| l10 | s8 key, options, explain | ∂E/∂D = −2(7 − 3C − 5D); calculus gives the same equations | correct | script; Strang 4.3 |
| l10 | s9 key, slips, explain | D̂ = 1.4, Ĉ = 49.9; residuals 0.1, 0.7, −1.7, 0.9 | correct | script |
| l10 | summary, q0 to q3 | 14; AᵀA invertible, AAᵀ not; D̂ = 0.5 with a diagonal AᵀA (x values average 0); all-equal x is singular, one repeat is not | correct | script |
| l11 | s0 key, options, explain | best line 2 + x, sum 4; ends line has slope 0.75 | correct | script |
| l11 | s0.explain | "Each extra £1m of order costs about 1 bp of impact" | correct | Reads the fitted slope; the direction (size moves price) is the standard market-impact mechanism, and the sentence claims no more than the fit |
| l11 | s1, s2, s3 | AᵀA = [[7, 28], [28, 140]]; Aᵀy = (42, 196); (2, 1); the line passes through the means (4, 6) | correct | script; Wooldridge 2.2 |
| l11 | s4 order, explain | slope = centred cross-products over centred squares; intercept ȳ − β̂x̄ | correct | Wooldridge 2.2 |
| l11 | s5 key, slip zero | Σ(x − x̄)(y − ȳ) = 28; adding each column on its own gives 0 | correct | script |
| l11 | s5.widget.wrong no-multiply, byKey | slip value 0.5 with "You added the y deviations and stopped" | wrong | The y deviations sum to 0 (the `zero` slip already holds that value); no reading of the named mistake gives 0.5; script F2 |
| l11 | s6 key, slips, explain | residuals sum to 0 with an intercept (row 1 of Aᵀe = 0); not forced without the ones column | correct | Wooldridge 2.3, 2.6 |
| l11 | s7.prose, key, slips, explain | R² = 1 − Σe²/Σ(y − ȳ)² = 0.875, the share of variation explained (fit with an intercept) | correct | Wooldridge 2.3; script |
| l11 | s8 key, options, byKey, explain | least squares minimises vertical gaps; regressing x on y gives slope 32/28 on these axes, a steeper line | correct | script; Cauchy-Schwarz (Sxy² ≤ Sxx Syy) |
| l11 | s9 key, slips, feedback, explain | β̂ = −0.5, α̂ = 9; "goes with a spread 0.5 bps tighter" | correct | script; associational wording |
| l11 | summary, q0, q1, q2, q4 | sums; α̂ = 4; no intercept gives only Σx e = 0; R² = 0.75; predict y from x with the y-on-x slope; the two lines agree only on an exact line | correct | Wooldridge 2.2, 2.6; script |
| l11 | q3 key, options | a fitted trend describes the past window; a high R² is not forecasting skill | correct | Wooldridge 2.3 |
| l11 | q3.explain | "The R² of a trend fitted to prices is high almost by default" | wrong | script MC: for a year of random-walk closes R² has mean 0.43 and median 0.44; it passes 0.8 on one path in seven and 0.9 on one in twenty-eight; NK give 0.44 |
| fluency-l11 | families[0] | slope family: key sxy/sxx; "upside-down" and "not-centred" slips; not-centred forces the line through the origin | correct | script; Wooldridge 2.6 |
| fluency-l11 | families[1] | normal-equation triples (n, Σx, Σx²) all come from real x values; elimination steps | correct | script |
| fluency-l11 | families[2] | α̂ = ȳ − β̂x̄; sign and missing-x̄ slips | correct | script |
| l12 | s0.prose, key, explain | beta is the slope of stock return on market return; best slope about 1.28, intercept 0.13 | correct | script; BKM ch. 8 |
| l12 | s1 widget, explain | `np.column_stack([np.ones(len(rm)), rm])`; the ones column gives the intercept | correct | NumPy; grader |
| l12 | s2.prose, widget, explain | `np.linalg.solve(A.T @ A, A.T @ y)` solves without forming an inverse; (0.128826, 1.275483) | correct | NumPy; script |
| l12 | s2.feedback.byKey.test-1 | `*` for `@`, or `A @ A.T` | correct | grader: both raise inside test 1, so the key is test-1 |
| l12 | s2.feedback.byKey.error | "A shape error often means `*` where `@` was needed, or `A @ A.T`" | imprecise | The `error` key fires only when the code fails to load; a shape error is raised when a test calls `fit`, and arrives as `test-1`; grader, script F9 |
| l12 | s3.prose, widget, explain | β̂ = Cov(rₛ, rₘ)/Var(rₘ) since both sums share a divisor; `np.cov` over `np.var` inflates beta by n/(n − 1) | correct | NumPy (`cov` uses n − 1, `var` uses n); script |
| l12 | s4 key, options, byKey, explain | without the ones column the line passes through the origin and beta moves to 1.345; means 0.588 and 0.36; `A0.T * A0` is 10 by 10 | correct | script; Wooldridge 2.6 |
| l12 | s5.prose, widget, feedback, explain | R² = 0.805: the market explains about 81% of the variation in these ten days | correct | script |
| l12 | s6 order, explain | five-line recipe; `*` is right between an array and a number | correct | NumPy |
| l12 | s7 key, options, explain | doubling y doubles α̂ and β̂: x̂ is linear in y | correct | derivation |
| l12 | s8 key, slips, byKey | −2.43; slips −2.56, 2.69, −0.72, −0.0243, 2.43 | correct | script |
| l12 | s9.prose, widget, explain | `solve` takes a matrix right-hand side; betas 1.275 and 0.427; stock 2 is defensive | correct | NumPy; script; grader |
| l12 | summary, q0, q2, q3 | (2, 2); β = 1.2 from sample covariance over sample variance; no ones column forces the origin | correct | script |
| l12 | q1 | `A.T * A` with shapes (2, 250) and (250, 2) raises `ValueError` | correct | script (run) |
| r3 | i0 to i4 | (3, 5, 9); 16 against 8/3; sums; Ĉ = 0.5; AAᵀ singular | correct | script |
| r3 | i5, i6 | β̂ = 0.6; R² = 0.6 | correct | script |
| r3 | i7 key, slips, explain | 1.08 once both divisors match; 1.2 and 0.972 slips | correct | script; NumPy |
| h3 | i0, i1 | sums; prediction 5.5 at x = 3 | correct | script |
| h3 | i2 | proof that x̂ minimises \|b − Ax\|²; equality needs x = x̂ with independent columns | correct | Strang 4.3 |
| h3 | i3.prose, widget, explain | more factors add columns; the normal equations do not change; market beta moves from 1.275 to 1.408 because the factors overlap | correct | script; grader |
| h3 | i3.feedback.byKey test-1, test-3 | no ones column; one factor only | correct | grader: first fail tests 1 and 3 |
| h3 | i4, i5, i6 | Σe = 0 and Σxe = 0; R² = 0.8; a per cent column beside its decimal copy makes AᵀA singular | correct | script; Strang 4.3 |
| h3 | i7.model, rubric | AᵀA = [[5, 5], [5, 15]], Aᵀb = (6.5, 18.5); (0.1, 1.2); R² ≈ 0.941; no-intercept beta 1.233; hedge with the slope that has a free intercept | correct | script; Wooldridge 2.6 |
| h3 | i8.model (a), (b), (c) | closest point iff error ⟂ every column (both directions); normal equations; AᵀA invertible from independent columns; existence and uniqueness | correct | Axler 6.C; Strang 4.3 |
| h3 | i8.model (d), optional, rubric | hedge (2, 3), hedged P&L (1, 1, 0, 0), 492 falls to 2; the residual gain in both parallel moves is the book's convexity; with the bundle future AᵀA is singular and (2 − t, 3 − t, t) all tie | correct | script |
| p3 | i0 parts 0 to 4 | 59; 5.9; 81; a point at x̄ leaves the slope; new intercept 82; all slips | correct | script |
| p3 | i1 parts 0 to 3 | k = −8; e = (0.5, −0.8, 0.3); (1, 5); 126; the fit is linear in C and D though not in t | correct | script; Strang 4.3 |
| p3 | i2 parts 0 to 2 | `(A.T @ A)[1, 1]` = 30; hub N (3, −2); hub S (2, −1.5); one `solve` returns both fits as columns | correct | script; NumPy |
| p3 | i2 parts 3, 4 | the fit of a difference is the difference of the fits; R² = 0.333 for the spread; slips 0.667, 0.6, 0.964 | correct | script |
| all | lesson pointers | "last lesson", "the next lesson", "Level 2", "part N" pointers in l3, l4, l6, l7, l8, l9, l12 and the three problem sets | correct | checked against `course.json` and the part order of each item |
| all | canvas hints and feedback | every quoted position or caption value (l1 s1, s2; l2 s0, s5; l3 s0; l4 s0, s2; l5 s0, s1; l6 s0; l7 s0; l9 s0, s1; l10 s1; l11 s0; l12 s0) sits on the control's snap grid and inside its range, bar the l2 s5 row above | correct | `vectors.js`, `plane.js` snap and clamp read; script |
