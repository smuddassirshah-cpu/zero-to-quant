# Claim ledger: least-squares levels 1 to 3, round 2 (blind)

Commit read: `12e5036`. One row per claim, hint, feedback line, key and slip. Where a row names several JSON paths (for example `hints[0..2]` or `wrong.a, b`), they carry one claim or one arithmetic chain checked together, and each was read. Script labels (C1.1 and so on) refer to `docs/reports/least-squares-L1-3-concepts-r2.py`. "Own program" refers to `docs/reports/least-squares-L1-3-concepts-r2-progs.mjs`. Strang is *Introduction to Linear Algebra*, 5th edition.

Rows: 1217. Verdicts: correct 1203, wrong 8, imprecise 6, misleading 0, unverified 0.

| file | rows | correct | wrong | imprecise | misleading |
|---|---|---|---|---|---|
| l1-perpendicular.json | 111 | 111 | 0 | 0 | 0 |
| l2-four-subspaces.json | 90 | 90 | 0 | 0 | 0 |
| l3-orthonormal.json | 74 | 73 | 0 | 1 | 0 |
| l4-straightening.json | 71 | 71 | 0 | 0 | 0 |
| l5-dropping-a-perpendicular.json | 74 | 73 | 0 | 1 | 0 |
| l6-projection-matrix.json | 65 | 64 | 0 | 1 | 0 |
| l7-error-perpendicular.json | 54 | 53 | 0 | 1 | 0 |
| l8-qr.json | 63 | 61 | 1 | 1 | 0 |
| l9-line-misses.json | 49 | 49 | 0 | 0 | 0 |
| l10-normal-equations.json | 55 | 55 | 0 | 0 | 0 |
| l11-fitting-a-line.json | 53 | 53 | 0 | 0 | 0 |
| fluency-l11-fitting-a-line.json | 14 | 14 | 0 | 0 | 0 |
| l12-beta-by-hand.json | 73 | 68 | 4 | 1 | 0 |
| review-1.json | 26 | 26 | 0 | 0 | 0 |
| homework-1.json | 31 | 31 | 0 | 0 | 0 |
| problems-1.json | 73 | 73 | 0 | 0 | 0 |
| review-2.json | 33 | 33 | 0 | 0 | 0 |
| homework-2.json | 49 | 47 | 2 | 0 | 0 |
| problems-2.json | 50 | 50 | 0 | 0 | 0 |
| review-3.json | 25 | 25 | 0 | 0 | 0 |
| homework-3.json | 40 | 39 | 1 | 0 | 0 |
| problems-3.json | 44 | 44 | 0 | 0 | 0 |

## l1-perpendicular.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1 | screens[0].prose | orthogonal directions: moving along one gets nowhere along the other; a one-number test exists | correct | component of v along u is (u.v)/\|u\|, zero iff u.v = 0 (Strang, ILA 5e, 4.1) |
| l1 | screens[1].canvas.derive.caption | caption shows u.v = 2x + y and the angle acos(u.v/(\|u\|\|v\|)), "undefined" at v = 0 | correct | definition of angle; \|u\| = sqrt 5; script C1.1 |
| l1 | screens[1].widget.options.right | u.v = 0 gives 90 degrees every time | correct | cos theta = 0 |
| l1 | screens[1].widget.options.depends.why | different stops, same 90 degrees in caption | correct | same |
| l1 | screens[1].widget.options.flat.why | opposite arrows give negative dot product; v = (-2,-1) reads -5 | correct | -4 - 1 = -5; point is on the 0.5 snap grid inside x [-4,4], y [-3,5] |
| l1 | screens[1].widget.options.small.why | close arrows give large positive dot product; v = (2,1) reads 5 | correct | 4 + 1 = 5; on grid |
| l1 | screens[1].hints[0] | try v = (-1,2) | correct | 2(-1) + 2 = 0; on grid |
| l1 | screens[1].feedback.correct | every non-zero v with u.v = 0 is at a right angle to u | correct | "non-zero" hypothesis stated |
| l1 | screens[1].feedback.generic | find two zero places and compare | correct | method prompt |
| l1 | screens[1].explain.text | zero positions are multiples of (-1,2), e.g. (1,-2); 2(-1)+1(2) = 0; zero dot product is the test for a right angle | correct | snapped zeros in domain: (+-0.5,-+1) ... (-2.5,5), (1.5,-3); all multiples (script C1.2) |
| l1 | screens[2].prose | u.v = 0 is called orthogonal; every vector orthogonal to (2,1) lies on one line through the origin | correct | in R^2 the complement of a line is a line |
| l1 | screens[2].widget.points.v | target (-2,4), tol 0.3 | correct | 2(-2) + 4 = 0; on grid, y range reaches 5 |
| l1 | screens[2].widget.wrong.opposite | region about (-2,-1) | correct | -u |
| l1 | screens[2].widget.wrong.flip-one | region about (-2,1) | correct | one sign of u flipped |
| l1 | screens[2].hints[0] | solve 2(-2) + 1.y = 0 | correct | y = 4 |
| l1 | screens[2].hints[1] | the test is the dot product with u | correct | definition |
| l1 | screens[2].hints[2] | -4 + y = 0, head to (-2,4) | correct | arithmetic |
| l1 | screens[2].feedback.correct | 2(-2) + 1(4) = 0 | correct | arithmetic |
| l1 | screens[2].feedback.generic | keep x = -2 and move until caption reads 0 | correct | caption is 2x + y |
| l1 | screens[2].feedback.byKey.opposite | reversed u, same line, dot product -5 | correct | (-2,-1).(2,1) = -5 |
| l1 | screens[2].feedback.byKey.flip-one | reflection not a quarter turn; dot product -4 + 1 = -3 | correct | (-2,1).(2,1) = -3; reflection in the y axis |
| l1 | screens[2].feedback.byKey.v | caption must read 0 at x = -2 | correct | restates the task |
| l1 | screens[2].explain.text | (-2,4) is twice (-1,2); every multiple passes; the orthogonal vectors fill one line | correct | linearity of the dot product |
| l1 | screens[3].prose | u = (2,1), v = (-2,4) orthogonal; \|u\|^2 = 5, \|v\|^2 = 20 | correct | 4+1, 4+16 |
| l1 | screens[3].widget.answer | \|u+v\|^2 = 25 | correct | u+v = (0,5) |
| l1 | screens[3].widget.wrong.length | 5 | correct | \|u+v\| unsquared |
| l1 | screens[3].widget.wrong.add-lengths | 45 | correct | (sqrt5 + sqrt20)^2 = 5 + 20 + 2 sqrt100 = 45 (script) |
| l1 | screens[3].hints[0] | add coordinate by coordinate | correct | method |
| l1 | screens[3].hints[1] | u+v = (0,5) | correct | arithmetic |
| l1 | screens[3].feedback.correct | 0^2 + 5^2 = 25 = 5 + 20 | correct | arithmetic |
| l1 | screens[3].feedback.generic | add the squares of the coordinates of u+v | correct | definition of squared length |
| l1 | screens[3].feedback.byKey.length | that is \|u+v\| = 5 | correct | sqrt 25 |
| l1 | screens[3].feedback.byKey.add-lengths | (sqrt5+sqrt20)^2 = 45; the sum arrow is shorter than the lengths end to end | correct | triangle inequality, strict for non-parallel vectors |
| l1 | screens[3].explain.text | Pythagoras holds because the legs are orthogonal | correct | expansion with u.v = 0 |
| l1 | screens[4].prose | w = (1,3) not orthogonal to u; \|u\|^2 + \|w\|^2 = 15 | correct | u.w = 5; 5 + 10 |
| l1 | screens[4].widget.answer | excess 10 | correct | \|(3,4)\|^2 - 15 |
| l1 | screens[4].widget.wrong.pythag | 0 | correct | assumes Pythagoras |
| l1 | screens[4].widget.wrong.once | 5 | correct | u.w once |
| l1 | screens[4].hints[0..1] | u+w = (3,4), squared length 25, subtract 15 | correct | arithmetic |
| l1 | screens[4].feedback.correct | 25 - 15 = 10 = 2 u.w | correct | arithmetic |
| l1 | screens[4].feedback.generic | same method | correct | arithmetic |
| l1 | screens[4].feedback.byKey.pythag | squared length is 25, not 15 | correct | arithmetic |
| l1 | screens[4].feedback.byKey.once | u.w = 5; excess counts it twice | correct | expansion has u.w and w.u |
| l1 | screens[4].explain.text | \|u+w\|^2 = \|u\|^2 + 2u.w + \|w\|^2; Pythagoras holds exactly when the middle term is 0 | correct | bilinearity and symmetry of the dot product |
| l1 | screens[5].prose | line through a = (1,2,-1); plane spanned by b1 = (2,-1,0), b2 = (1,0,1) | correct | b1, b2 independent |
| l1 | screens[5].widget.rows[0] | a.b1 = 0 | correct | 2 - 2 + 0 |
| l1 | screens[5].widget.rows[1] | a.b2 = 0 | correct | 1 + 0 - 1 |
| l1 | screens[5].widget.rows[2] | a.(3b1 - 2b2) = 0 | correct | (4,-3,-2); 4 - 6 + 2 |
| l1 | screens[5].hints[0] | multiply matching entries and add | correct | definition |
| l1 | screens[5].hints[1] | each product uses column a | correct | true |
| l1 | screens[5].hints[2] | 3b1 - 2b2 = (4,-3,-2); 4 - 6 + 2 = 0 | correct | arithmetic |
| l1 | screens[5].feedback.correct, generic | all three are 0; method | correct | arithmetic |
| l1 | screens[5].feedback.byKey.r0c1 | 1(2) + 2(-1) + (-1)(0) | correct | arithmetic |
| l1 | screens[5].feedback.byKey.r1c1 | 1(1) + 2(0) + (-1)(1) | correct | arithmetic |
| l1 | screens[5].feedback.byKey.r2c1 | build (4,-3,-2) first | correct | arithmetic |
| l1 | screens[5].explain.text | third follows by linearity, so two basis vectors cover the plane; definition of orthogonal subspaces | correct | Strang 4.1 definition |
| l1 | screens[6].prose | floor span{e1,e2}, wall span{e1,e3}, both through the origin | correct | model |
| l1 | screens[6].widget.options.no | not orthogonal: e1 lies in both, e1.e1 = 1 | correct | Strang 4.1 (wall and floor example) |
| l1 | screens[6].widget.options.yes-angle.why | every vector of one must be at 90 degrees to every vector of the other | correct | definition |
| l1 | screens[6].widget.options.yes-normals.why | normals measure the angle between the planes, not the vectors inside | correct | dihedral angle is the angle between normals |
| l1 | screens[6].widget.options.tilt.why | any two planes through the origin in R^3 share a whole line | correct | dim(V and W) >= 2 + 2 - 3 = 1 |
| l1 | screens[6].hints[0..2] | look for a shared vector; first columns; dot e1 with itself | correct | F-c0 and W-c0 are both e1 |
| l1 | screens[6].feedback.correct | no non-zero vector is orthogonal to itself | correct | v.v = \|v\|^2 > 0 (real vectors) |
| l1 | screens[6].feedback.generic | look for a common vector | correct | method |
| l1 | screens[6].feedback.byKey.yes-angle | e1 in both, e1.e1 = 1 | correct | arithmetic |
| l1 | screens[6].feedback.byKey.yes-normals | normals measure the angle between the planes | correct | as above |
| l1 | screens[6].explain.text | orthogonal subspaces share only 0; 2 + 2 > 3 so two planes always share a line | correct | dimension formula |
| l1 | screens[7].prose | V-perp defined; it is a subspace; line of a and plane of b1,b2 are complements in R^3 | correct | closed under sums and multiples; 1 + 2 = 3 and a is orthogonal to both |
| l1 | screens[7].widget.options.line | complement of a plane through 0 in R^3 is a line through 0 | correct | dim V + dim V-perp = 3 |
| l1 | screens[7].widget.options.plane.why | a second plane would share a line with the first | correct | dimension count |
| l1 | screens[7].widget.options.zero.why | the normal direction is in the complement | correct | definition of normal |
| l1 | screens[7].feedback.correct | dimensions 1 and 2 add to 3 | correct | dimension formula |
| l1 | screens[7].explain.text | nothing else is orthogonal to the whole plane; line and plane swap; dimensions add to 3 | correct | (V-perp)-perp = V in finite dimensions |
| l1 | screens[8].widget.lines p1..p4 | proof of \|u+v\|^2 = \|u\|^2 + 2u.v + \|v\|^2 and the Pythagoras condition | correct | standard expansion; "exactly when" is an iff, which holds |
| l1 | screens[8].hints[0..1] | start from the dot product form; expand, collect, use orthogonality | correct | proof order |
| l1 | screens[8].feedback.byKey.p2, p3, p4 | each step needs the previous one | correct | proof order |
| l1 | screens[8].explain.text | cross term 2u.v is the whole difference; 10 with w, 0 with v | correct | law of cosines form |
| l1 | screens[9].prose | market-neutral means w.beta = 0; long 100,000 A, short 60,000 B | correct | standard beta-neutral definition (positions in pounds times beta) |
| l1 | screens[9].widget.answer | -60,000 | correct | 120,000 - 30,000 + 1.5x = 0 |
| l1 | screens[9].widget.wrong.sign | 60,000 | correct | sign slip |
| l1 | screens[9].widget.wrong.no-beta | -90,000 | correct | forgets the 1.5 |
| l1 | screens[9].widget.wrong.ignored-b | -80,000 | correct | -120,000 / 1.5 |
| l1 | screens[9].hints[0..2] | A and B part is 90,000; solve 90,000 + 1.5x = 0 | correct | arithmetic |
| l1 | screens[9].feedback.correct | x = -60,000 | correct | arithmetic |
| l1 | screens[9].feedback.byKey.sign | a long adds beta; A and B carry 90,000 of beta-weighted exposure | correct | arithmetic |
| l1 | screens[9].feedback.byKey.no-beta | each pound of C carries beta 1.5 | correct | arithmetic |
| l1 | screens[9].feedback.byKey.ignored-b | short B removes 30,000 | correct | 60,000 x 0.5 |
| l1 | screens[9].explain.text | 1% market move changes value by 0.01 w.beta = 0 to first order; multi-factor neutral book lies in the complement of the span of the loadings | correct | single-index model; "to first order" stated |
| l1 | summary.ideas[0] | orthogonal iff u.v = 0; zero vector orthogonal to every vector | correct | definition |
| l1 | summary.ideas[1] | expansion; Pythagoras exactly for orthogonal vectors | correct | screen 8 |
| l1 | summary.ideas[2] | orthogonal subspaces; checking a basis of each is enough | correct | bilinearity |
| l1 | summary.formula | u perp v iff u.v = 0; then \|u+v\|^2 = \|u\|^2 + \|v\|^2 | correct | as above |
| l1 | summary.trap | floor and wall share the corner line; two planes in three dimensions never are orthogonal subspaces | correct | planes through the origin understood (subspaces) |
| l1 | quiz[0] key a | (2,-1,0) orthogonal to (1,2,2) | correct | 2 - 2 + 0 |
| l1 | quiz[0].options.b.why | opposite direction, dot product -9 | correct | -1 - 4 - 4 |
| l1 | quiz[0].options.c.why | 2 + 4 - 2 = 4 | correct | arithmetic |
| l1 | quiz[0].options.d.why | 2 + 0 + 2 = 4 | correct | arithmetic |
| l1 | quiz[0].feedback, explain | only a gives 0; others make an angle other than 90 degrees | correct | arithmetic |
| l1 | quiz[1] key yes | 0 is orthogonal to u | correct | definition by dot product |
| l1 | quiz[1].options.no-angle.why | orthogonality is defined by the dot product | correct | convention stated |
| l1 | quiz[1].options.only-zero.why | 0.u = 0 for every u | correct | arithmetic |
| l1 | quiz[1].explain | zero vector orthogonal to all, itself included; the one vector orthogonal subspaces always share | correct | v.v = 0 iff v = 0 |
| l1 | quiz[2] answer | \|u - v\| = 13 | correct | 25 + 144 |
| l1 | quiz[2].wrong subtract, add, square | 7, 17, 169 | correct | 12-5, 12+5, 13^2 |
| l1 | quiz[2].feedback.byKey.* | each names its slip | correct | as above |
| l1 | quiz[2].explain | \|u-v\|^2 = \|u\|^2 - 2u.v + \|v\|^2 = 169 | correct | expansion |
| l1 | quiz[3] key both | (1,1,-2) neutral to m and g | correct | 1.2 + 0.8 - 2 = 0; 1 - 1 = 0 |
| l1 | quiz[3].options.market-only.why | (2,-3,0): market 0, value 5 | correct | 2.4 - 2.4; 2 + 3 |
| l1 | quiz[3].options.dollar.why | (1,-1,0): cash-neutral, market 0.4, value 2 | correct | arithmetic |
| l1 | quiz[3].options.value-only.why | (1,1,2): value 0, market 4 | correct | arithmetic |
| l1 | quiz[3].explain | complement of span{m,g} in R^3 is one-dimensional, so every neutral book is a multiple | correct | m, g independent; 3 - 2 = 1 |

## l2-four-subspaces.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l2 | screens[0].prose, caption | A = (1 2); Ax = x1 + 2x2 | correct | row times column |
| l2 | screens[0].widget.options.perp | zeros of Ax lie on the line through 0 at right angles to r | correct | Ax = r.x |
| l2 | screens[0].widget.options.along.why | along r, Ax = t(1+4) = 5t, zero only at the origin; try (2,-1) | correct | r.r = 5; (2,-1) on the 0.5 grid |
| l2 | screens[0].widget.options.origin.why | (2,-1) also works: 2 - 2 = 0 | correct | arithmetic |
| l2 | screens[0].widget.options.negative.why | (-1,-1) gives -3; a negative coordinate is not enough | correct | -1 - 2 = -3 |
| l2 | screens[0].hints[0] | try (2,-1), then (-2,1) | correct | both give 0; inside x [-4,4], y [-3,4] |
| l2 | screens[0].feedback.correct | every solution of Ax = 0 is orthogonal to the row | correct | Strang 4.1 |
| l2 | screens[0].feedback.generic | find two or three zeros and look at their line | correct | method |
| l2 | screens[0].explain.text | Ax = r.x = 0; the points fill the line at right angles to r | correct | N(A) is the complement of the row in R^2 |
| l2 | screens[1].prose | nullspace N(A) = solutions of Ax = 0; row space C(A^T) = combinations of rows, named because rows of A are columns of A^T | correct | Strang 3.2, 3.5 notation |
| l2 | screens[1].widget.answer | P (2,-1), Q (-4,2), S (0,0) | correct | x1 + 2x2 = 0 for each (script C2.1) |
| l2 | screens[1].widget.wrong.no-origin | {P,Q} | correct | origin omitted |
| l2 | screens[1].hints[0] | compute x1 + 2x2 | correct | test |
| l2 | screens[1].hints[1] | do not forget the origin | correct | A0 = 0 |
| l2 | screens[1].hints[2] | R gives 10, T gives -3 | correct | 2 + 8; 1 - 4 |
| l2 | screens[1].feedback.correct, generic | in N(A) when x1 + 2x2 = 0 | correct | definition |
| l2 | screens[1].feedback.byKey.no-origin | A0 = 0, the zero vector is in every nullspace | correct | linearity |
| l2 | screens[1].feedback.byKey.R | R = (2,4) on the row line, 2 + 8 = 10 | correct | R = 2r |
| l2 | screens[1].feedback.byKey.T | T = (1,-2) gives -3; (-2,1) or (2,-1) would work | correct | arithmetic |
| l2 | screens[1].explain.text | nullspace line crosses the row space at a right angle; origin is the only shared vector | correct | orthogonal subspaces meet in {0} |
| l2 | screens[2].prose | 2 by 3: N(A) lives in R^3; x3 is free | correct | pivots in columns 1 and 2 |
| l2 | screens[2].widget.rows | x1 = 1, x2 = -3 with x3 = 1 | correct | back-substitution (script C2.2) |
| l2 | screens[2].hints[0..2] | row 2: x2 + 3 = 0; row 1: x1 - 3 + 2 = 0 | correct | arithmetic |
| l2 | screens[2].feedback.correct, generic | x = (1,-3,1); back-substitute | correct | arithmetic |
| l2 | screens[2].feedback.byKey.r0c1 | x1 - 3 + 2 = 0 | correct | arithmetic |
| l2 | screens[2].feedback.byKey.r1c1 | x2 + 3x3 = 0 | correct | row 2 |
| l2 | screens[2].explain.text | each equation of Ax = 0 says x is orthogonal to one row | correct | row picture |
| l2 | screens[3].prose | row space = combinations of r1, r2; y = 3r1 + 5r2 | correct | definition |
| l2 | screens[3].widget.options.zero | y.x = 0 whatever the coefficients | correct | linearity |
| l2 | screens[3].widget.options.eight.why | adding 3 + 5 is the slip; both brackets are 0 | correct | linearity |
| l2 | screens[3].widget.options.depends.why | y = (3,8,21); 3 - 24 + 21 = 0 | correct | script C2.3 |
| l2 | screens[3].hints[0..1] | y.x = 3(r1.x) + 5(r2.x) | correct | linearity |
| l2 | screens[3].feedback.correct, generic, byKey.eight | 3(0) + 5(0) = 0 | correct | arithmetic |
| l2 | screens[3].explain.text | x is orthogonal to the whole row space; N(A) and C(A^T) are orthogonal subspaces of R^3 | correct | Strang 4.1 |
| l2 | screens[4].prose | rank 2: row space a plane, nullspace the line through (1,-3,1); 2 + 1 = 3 | correct | rank-nullity |
| l2 | screens[4].widget.answer | dim N(B) = 3 for 3 by 5, rank 2 | correct | n - r |
| l2 | screens[4].widget.wrong.used-m, rank, n | 1, 2, 5 | correct | 3 - 2; r; n |
| l2 | screens[4].hints[0..1] | x has 5 entries; n - r = 5 - 2 | correct | rank-nullity |
| l2 | screens[4].feedback.correct | three free columns, three special solutions | correct | Strang 3.2 |
| l2 | screens[4].feedback.generic | nullspace and row space share the input space | correct | complements in R^n |
| l2 | screens[4].feedback.byKey.used-m | subtracted from the row count; N lives in R^5 | correct | as above |
| l2 | screens[4].feedback.byKey.rank | 2 is the row space dimension | correct | definition of rank |
| l2 | screens[4].feedback.byKey.n | rank 2 means two directions are not sent to zero | correct | the row space maps one to one onto the column space |
| l2 | screens[4].explain.text | R^5 splits r = 2 and n - r = 3 | correct | rank-nullity |
| l2 | screens[5].prose | A = [[1,3],[2,6]], both columns on the line of (1,2); partner of C(A) is N(A^T) | correct | column 2 = 3 column 1 |
| l2 | screens[5].canvas.derive.caption | A^T y = (y1 + 2y2, 3y1 + 6y2) | correct | transposed product |
| l2 | screens[5].widget.points.y | target (-2,1) | correct | -2 + 2 = 0; on the 0.5 grid |
| l2 | screens[5].widget.wrong.on-columns | region about (-2,-4) | correct | -2(1,2); inside y [-5,7] |
| l2 | screens[5].widget.wrong.row-null | region x in [-2.3,-1.7], y in [0.4,0.8] | correct | N(A) has x2 = 2/3 at x1 = -2; the snapped point (-2, 0.5) falls in the region and does not overlap the target tolerance at snapped points |
| l2 | screens[5].hints[0..2] | entries are columns dotted with y; y1 + 2y2 = 0 gives y2 = 1 | correct | arithmetic |
| l2 | screens[5].feedback.correct | (-2+2, -6+6) = (0,0) | correct | arithmetic |
| l2 | screens[5].feedback.byKey.on-columns | on the column line A^T y is far from zero | correct | at (-2,-4) the caption reads (-10,-30) |
| l2 | screens[5].feedback.byKey.row-null | near the nullspace of A, from x1 + 3x2 = 0; columns set y1 + 2y2 = 0 | correct | (-2,0.5) is within 0.17 of (-2,2/3); "near" is honest |
| l2 | screens[5].feedback.byKey.y | both entries must be 0 | correct | definition |
| l2 | screens[5].explain.text | y orthogonal to the column space; dims r = 1 and m - r = 1 in R^2 | correct | Strang 4.1 |
| l2 | screens[6].widget.options.cant | no dot product between a vector of R^2 and one of R^3 | correct | definition |
| l2 | screens[6].widget.options.one.why | pairing (1,0) with two entries of x drops the third | correct | 1(1) + 0(-3) = 1 |
| l2 | screens[6].widget.options.holds.why | Ax = 0 dots rows with x, not columns | correct | row picture |
| l2 | screens[6].widget.options.move.why | nullspace vectors have n = 3 entries | correct | definition |
| l2 | screens[6].hints[0..2] | c1 has 2 entries, x has 3 | correct | sizes |
| l2 | screens[6].feedback.* | columns in R^2, nullspace in R^3 | correct | sizes |
| l2 | screens[6].explain.text | N(A) pairs with the row space in R^3; C(A) with N(A^T) in R^2 | correct | fundamental theorem, part 2 (Strang 4.1) |
| l2 | screens[7].prose | two orthogonal pairs with dimensions (n-r)+r = n and (m-r)+r = m; each pair are orthogonal complements | correct | Strang 4.1; orthogonal plus dimensions filling the space gives complements |
| l2 | screens[7].widget.options.cat | C(A) and N(A^T) in R^4 | correct | m = 4 |
| l2 | screens[7].widget.options.nrow.why | orthogonal but in R^6 | correct | n = 6 |
| l2 | screens[7].widget.options.cn.why | different spaces, so no orthogonality | correct | m differs from n here |
| l2 | screens[7].feedback.correct | dimensions 3 + 1 = 4 | correct | r, m - r |
| l2 | screens[7].explain.text | dims 3, 1 in R^4; 3, 3 in R^6 | correct | r = 3, m - r = 1, n - r = 3 |
| l2 | screens[8].widget.lines s1..s4 | proof y.x = c^T A x = 0 | correct | (A^T c)^T = c^T A |
| l2 | screens[8].hints, feedback.byKey.s2..s4 | proof order | correct | each line needs the previous |
| l2 | screens[8].explain.text | c = (3,5) recovers the earlier screen; swap A for A^T for the other pair | correct | y = A^T c = 3r1 + 5r2 |
| l2 | screens[9].prose | rows of E hold betas and value loadings; trade t changes exposures by Et | correct | linear factor exposure |
| l2 | screens[9].widget.answer | k = -4 | correct | 2.4 + 1.6 + k = 0 |
| l2 | screens[9].widget.wrong.sign, one-stock | 4, -2.4 | correct | sign slip; cancels A only |
| l2 | screens[9].hints[0..2] | value row gives 0; market row 1.2(2) + 0.8(2) + k = 0 | correct | arithmetic |
| l2 | screens[9].feedback.* | sell 4m of C; both A and B offset | correct | arithmetic |
| l2 | screens[9].explain.text | (2,2,-4) in N(E); rank 2, 3 columns, so N(E) is a line; multiples of (1,1,-2) | correct | rows independent; script C2.4 |
| l2 | summary.ideas[0..2], formula | N(A) perp C(A^T) in R^n; N(A^T) perp C(A) in R^m; dimensions | correct | Strang 4.1 |
| l2 | summary.trap | nullspace pairs with the row space; n entries against m | correct | sizes |
| l2 | quiz[0] key | 3 by 5 rank 3: N(A) in R^5, dimension 2 | correct | n - r |
| l2 | quiz[0].options m, rank, mix why | each names its slip | correct | 3 - 3 = 0 in R^3; r; wrong home |
| l2 | quiz[0].explain | R^5 splits 3 + 2, orthogonal complements | correct | Strang 4.1 |
| l2 | quiz[1] key a | (3,0,-1) in N((1 2 3)) | correct | 3 - 3 = 0 |
| l2 | quiz[1].options row, two, neg why | 14; 2 - 2 + 3; -14 | correct | arithmetic |
| l2 | quiz[1].explain | N(A) is a plane of dimension 2 | correct | 3 - 1 |
| l2 | quiz[2] answer, slips | 5; 7; 25 | correct | sqrt(9 + 16) |
| l2 | quiz[2].explain | every input splits into a row space part and a nullspace part at right angles | correct | R^n = C(A^T) + N(A), direct and orthogonal |
| l2 | quiz[3] key zero | invertible: N(A) = {0} | correct | n - r = 0 |
| l2 | quiz[3].options empty, line, all why | 0 is always in N(A); row space is all of R^3; only the zero matrix kills everything | correct | definitions |
| l2 | quiz[3].explain | complement of R^3 is {0} | correct | definition |

## l3-orthonormal.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l3 | screens[0].prose, caption | c1 = q1.v, c2 = q2.v; the dashed box builds c1 q1 + c2 q2 | correct | q1, q2 orthonormal (0.36 + 0.64 = 1; -0.48 + 0.48 = 0) |
| l3 | screens[0].widget.options.on-v | the corner lands on the head of v wherever v is | correct | QQ^T = I for square orthogonal Q (script C3.1) |
| l3 | screens[0].widget.options.axis.why | v = (2,1) lies along neither, corner still on the head | correct | (2,1) is the start position, on grid |
| l3 | screens[0].widget.options.short.why | the parts are perpendicular sides of the box and v its diagonal | correct | orthogonal decomposition |
| l3 | screens[0].hints[0] | drag to (3,-2) | correct | on grid, in domain |
| l3 | screens[0].feedback.correct, generic | the two dot products rebuild v exactly | correct | as above |
| l3 | screens[0].explain.text | the dot products are the coordinates; no equations solved | correct | Strang 4.4 |
| l3 | screens[1].prose | unit length and orthogonal is called orthonormal; columns of Q, rows of Q^T | correct | definition |
| l3 | screens[1].widget.rows | 1, 0, 1 | correct | arithmetic |
| l3 | screens[1].hints, feedback.byKey.r0c1..r2c1 | 0.36 + 0.64; -0.48 + 0.48; 0.64 + 0.36 | correct | arithmetic |
| l3 | screens[1].explain.text | entries of Q^T Q are the dot products; orthonormal columns mean Q^T Q = I; a square such Q is an orthogonal matrix | correct | Strang 4.4 definition |
| l3 | screens[2].widget.rows | v = (5,5): c1 = 7, c2 = -1 | correct | 3 + 4; -4 + 3 |
| l3 | screens[2].hints[0..1] | dot products with (5,5) | correct | arithmetic |
| l3 | screens[2].feedback.byKey.r0c1 | 0.6(5) + 0.8(5) | correct | arithmetic |
| l3 | screens[2].feedback.byKey.r1c1 | -0.8(5) + 0.6(5); 5 is the standard coordinate | correct | arithmetic |
| l3 | screens[2].explain.text | 7(0.6,0.8) - (-0.8,0.6) = (5,5); c = Q^T v solves Qc = v, so Q^T is the inverse | correct | (4.2 + 0.8, 5.6 - 0.6) |
| l3 | screens[3].prose | Qx = 3q1 + 4q2 | correct | column picture |
| l3 | screens[3].widget.answer | \|Qx\| = 5 | correct | (-1.4, 4.8); 1.96 + 23.04 = 25 |
| l3 | screens[3].widget.wrong.add, no-root | 7, 25 | correct | 3 + 4; squared length |
| l3 | screens[3].hints[0..1] | Qx = (-1.4,4.8) | correct | (1.8 - 3.2, 2.4 + 2.4) |
| l3 | screens[3].feedback.correct | sqrt(1.96 + 23.04) = 5 = \|x\| | correct | arithmetic |
| l3 | screens[3].feedback.byKey.add | lengths combine by Pythagoras since q1, q2 orthogonal | correct | l1 result |
| l3 | screens[3].feedback.byKey.no-root | that is the squared length | correct | 25 |
| l3 | screens[3].explain.text | this Q rotated x and changed nothing else; angles kept | correct | det Q = 0.36 + 0.64 = 1, a rotation |
| l3 | screens[4].prose | R turns through 90 degrees, P reorders, S a shear, T stretches and squeezes | correct | matrices as shown |
| l3 | screens[4].widget key | R and P orthogonal | correct | columns orthonormal (script C3.2) |
| l3 | screens[4].widget.options.S.why | shear keeps area (det 1), not lengths; column (1,1) has length sqrt 2 | correct | det = 1 |
| l3 | screens[4].widget.options.T.why | det 1, yet doubles (1,0) | correct | 2 x 0.5 = 1 |
| l3 | screens[4].hints[0..2] | R: (0,1), (-1,0); P: three unit axes; S and T have a non-unit column | correct | columns |
| l3 | screens[4].feedback.correct, generic | R rotates, P permutes | correct | as above |
| l3 | screens[4].explain.text | R, P keep every length; S, T keep area; rotations, reflections and permutations are the standard orthogonal matrices | correct | Strang 4.4 examples |
| l3 | screens[5].prose | q1 = (1,2,2)/3, q2 = (2,1,-2)/3 orthonormal, Q^T Q = I_2 | correct | 2 + 2 - 4 = 0; 9/9 |
| l3 | screens[5].canvas C | QQ^T entries 5/9, 4/9, -2/9; 4/9, 5/9, 2/9; -2/9, 2/9, 8/9 | correct | script C3.3 |
| l3 | screens[5].widget.answer, accept | 5/9 = 0.5556 +- 0.001 | correct | 1/9 + 4/9 |
| l3 | screens[5].widget.wrong.identity, one-column | 1; 0.1111 | correct | assumed I; (1/3)^2 only |
| l3 | screens[5].hints[0..2] | entry (1,1) is row 1 of Q dotted with itself | correct | row times column |
| l3 | screens[5].feedback.* | 1/9 + 4/9 = 5/9, not 1 | correct | arithmetic |
| l3 | screens[5].explain.text | QQ^T dots rows; rank 2 so not I_3; level 2 shows it projects onto the plane of the columns | correct | P = QQ^T; level map: level 2 is Projections |
| l3 | screens[6].widget.options.two | Q^T Q = 2I, c = (1/2) Q^T b | correct | Q^-1 = Q^T / 2 |
| l3 | screens[6].widget.options.ident.why | diagonal holds squared lengths, 1 + 1 = 2 | correct | arithmetic |
| l3 | screens[6].widget.options.noinv.why | 2I is invertible; Q^-1 = Q^T / 2 | correct | arithmetic |
| l3 | screens[6].widget.options.zero.why | orthogonality zeros the off-diagonal only | correct | arithmetic |
| l3 | screens[6].hints, feedback.* | (1,1).(1,1) = 2; columns have length sqrt 2 | correct | arithmetic |
| l3 | screens[6].explain.text | orthogonal columns give a diagonal Q^T Q, unit columns give I | correct | definition |
| l3 | screens[7].prose | three rules; square Q is orthogonal with Q^-1 = Q^T | correct | Strang 4.4 |
| l3 | screens[7].widget.options.qt | x = Q^T b | correct | Q^T Q = I |
| l3 | screens[7].widget.options.elim.why | Q^T Q = I holds in any size | correct | definition |
| l3 | screens[7].widget.options.qb.why | "multiplying by Q again rotates further" | imprecise | an orthogonal matrix may be a reflection or a symmetric permutation, for which Q Q = I and x = Qb is correct; the lesson's own screen 4 lists reflections. Finding 1 |
| l3 | screens[7].feedback.correct, generic | multiply both sides by Q^T | correct | algebra |
| l3 | screens[7].explain.text | x_i = q_i . b | correct | rows of Q^T |
| l3 | screens[8].widget.lines l1..l4 | proof of \|Qx\| = \|x\| | correct | Strang 4.4 |
| l3 | screens[8].hints, feedback.byKey.l2..l4 | proof order | correct | each line needs the previous |
| l3 | screens[8].explain.text | proof uses only Q^T Q = I, so a tall Q too; (Qx).(Qy) = x.y so angles kept | correct | same algebra |
| l3 | screens[9].prose | f1 = q1.r, f2 = q2.r; for this data q1, q2 are the principal component directions | correct | data have zero mean and the rotated cross-product is 0, so q1, q2 are eigenvectors of the covariance (script C3.4) |
| l3 | screens[9].widget rows | day 1: f1 = 5, f2 = 1; printed days 2 to 4: (-5,1), (5,-1), (-5,-1) | correct | script C3.4 |
| l3 | screens[9].hints, feedback.byKey.r0c3, r0c4 | 1.32 + 3.68; -1.76 + 2.76 | correct | arithmetic |
| l3 | screens[9].explain.text | sum f1 f2 = 0 so uncorrelated; 38.56 + 65.44 = 104 = 100 + 4; an orthogonal change of basis keeps total variance | correct | both f series have zero mean; trace invariance (script C3.4) |
| l3 | summary.ideas[0..2] | Q^T Q = I; square gives Q^-1 = Q^T; coordinates are dot products; lengths and angles kept | correct | Strang 4.4 |
| l3 | summary.formula, note | tall Q has Q^T Q = I but QQ^T is not I | correct | rank argument |
| l3 | summary.trap | orthogonal non-unit columns give a diagonal Q^T Q | correct | screen 6 |
| l3 | quiz[0] answer | c2 = -2.2 | correct | -1.6 - 0.6 |
| l3 | quiz[0].wrong read-entry, sign, c1 | -1, 2.2, 0.4 | correct | entry of v; sign; q1.v = 1.2 - 0.8 |
| l3 | quiz[0].feedback.byKey.* | each names its slip | correct | as above |
| l3 | quiz[0].explain | 0.4(0.6,0.8) - 2.2(-0.8,0.6) = (2,-1) | correct | (0.24 + 1.76, 0.32 - 1.32) |
| l3 | quiz[1] key t | R^-1 = R^T | correct | orthogonal |
| l3 | quiz[1].options.same.why | rotating again turns further | correct | this R is a rotation (det 1) by a non-zero angle |
| l3 | quiz[1].options.neg.why | -R is R followed by a half turn | correct | -I is the half turn in the plane |
| l3 | quiz[1].options.recip.why | entrywise reciprocals 1.25, -1.67, 1.67 | correct | 1/0.8, 1/0.6 |
| l3 | quiz[1].explain | columns orthonormal so R^T R = I | correct | arithmetic |
| l3 | quiz[2] key, why lines | Q^T Q = I_2, QQ^T not I_3 (rank at most 2); Q^T Q is 2 by 2 | correct | rank |
| l3 | quiz[2].feedback.correct | rows of a tall Q are not orthonormal | correct | three orthonormal vectors cannot fit in R^2 |
| l3 | quiz[2].explain | \|Qx\| = \|x\| needs only Q^T Q = I | correct | screen 8 |
| l3 | quiz[3] key, why lines | divide by 5; Q^T Q = 25 I otherwise; dividing by 25 gives length 1/5 | correct | arithmetic |
| l3 | quiz[3].explain | gives (0.6,0.8) and (-0.8,0.6) | correct | arithmetic |

## l4-straightening.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l4 | screens[0].prose | a1 = (3,4), a2 = (2,6) independent, not orthogonal | correct | a1.a2 = 30; det = 10 |
| l4 | screens[0].canvas.derive | e = a2 - t a1; caption e.a1 = 3(2-3t) + 4(6-4t) | correct | = 30 - 25t |
| l4 | screens[0].widget.answer | t = 1.2 (step 0.1, tol 0.05) | correct | 30/25; reachable on the slider |
| l4 | screens[0].widget.wrong.tip | t in [0.95,1.05] | correct | t = 1 is the tip of a1 |
| l4 | screens[0].hints[0..2] | want e.a1 = 0; 30 - 25t = 0 | correct | algebra |
| l4 | screens[0].feedback.correct | e = (-1.6,1.2), e.a1 = -4.8 + 4.8 | correct | arithmetic |
| l4 | screens[0].feedback.byKey.tip | at the tip e = (-1,2), e.a1 = 5 | correct | -3 + 8 |
| l4 | screens[0].explain.text | 1.2 a1 = (3.6,4.8) is the foot of the perpendicular from a2 | correct | definition of projection |
| l4 | screens[1].prose | t a1 is the projection of a2 onto the line of a1; t = a2.a1 / a1.a1 | correct | Strang 4.2 |
| l4 | screens[1].widget.answer, accept | 1.2 or 6/5 | correct | 30/25 |
| l4 | screens[1].widget.wrong.one-length, no-divide, reversed | 6; 30; 0.75 | correct | 30/5; 30; 30/40 |
| l4 | screens[1].hints, feedback.correct | (6+24)/(9+16) | correct | arithmetic |
| l4 | screens[1].feedback.byKey.* | divisor is a1.a1 = 25, not \|a1\| = 5 or a2.a2 = 40 | correct | arithmetic |
| l4 | screens[1].explain.text | with q1 = a1/5 the projection is (a2.q1) q1 = 6 q1; level 2 builds projections | correct | 1.2 + 4.8 = 6; level map |
| l4 | screens[2].widget.points.e2 | target (-1.6,1.2), snap 0.2 | correct | on the 0.2 grid inside x [-3,5], y [-2,7] |
| l4 | screens[2].widget.wrong.flipped, tip | regions about (1.6,-1.2) and (-1,2) | correct | 1.2a1 - a2; a2 - a1; neither overlaps the target tolerance |
| l4 | screens[2].hints[0..1] | 1.2 a1 = (3.6,4.8); e2 = (2-3.6, 6-4.8) | correct | arithmetic |
| l4 | screens[2].feedback.correct, generic | e2 = (-1.6,1.2), e2.a1 = 0 | correct | arithmetic |
| l4 | screens[2].feedback.byKey.flipped | 1.2 a1 - a2 points the other way | correct | negative of the target |
| l4 | screens[2].feedback.byKey.tip | a2 - a1; caption shows it is not orthogonal | correct | caption reads 5.0 at (-1,2) |
| l4 | screens[2].feedback.byKey.e2 | caption a2 - e2 should read (3.6,4.8) | correct | caption prints to 1 dp |
| l4 | screens[2].explain.text | a2 splits into a part along a1 and a part perpendicular | correct | orthogonal decomposition |
| l4 | screens[3].prose | divide each straightened vector by its length; q1 = (0.6,0.8) | correct | \|a1\| = 5 |
| l4 | screens[3].widget.rows | \|e2\| = 2; q2 = (-0.8,0.6) | correct | sqrt(2.56 + 1.44) |
| l4 | screens[3].hints, feedback.* | arithmetic of the above | correct | arithmetic |
| l4 | screens[3].explain.text | q1, q2 are last lesson's basis; span the same plane; this is Gram-Schmidt | correct | l3 basis; level map |
| l4 | screens[4].prose | Gram-Schmidt on (1,2,2), (3,3,0) gives q1 = (1,2,2)/3, q2 = (2,1,-2)/3 | correct | a2.q1 = 3; e2 = (2,1,-2), length 3 (script C4.1) |
| l4 | screens[4].widget.rows | a3.q1 = 3, a3.q2 = 3, e3 = (2,-2,1) | correct | script C4.1 |
| l4 | screens[4].hints[0..2] | 3q1 = (1,2,2), 3q2 = (2,1,-2) | correct | arithmetic |
| l4 | screens[4].feedback.byKey.r0c1..r4c1 | (5+2+2)/3; (10+1-2)/3; the subtraction | correct | arithmetic |
| l4 | screens[4].explain.text | e3 orthogonal to both; length 3; q1, q2, q3 an orthonormal basis of R^3 | correct | script C4.1 |
| l4 | screens[5].widget.options.gs | (2,-2,1) is orthogonal to a1 and a2 | correct | 2 - 4 + 2; 6 - 6 |
| l4 | screens[5].widget.options.classmate | (1,-4,-1) is the classmate's vector; dot with a1 is -9 | correct | projections onto a1 and a2 are a1 and a2 themselves (9/9, 18/18); (5,1,1) - (1,2,2) - (3,3,0) |
| l4 | screens[5].widget.options.one.why | (4,-1,-1).a2 = 9; the q2 part is still there | correct | 12 - 3 |
| l4 | screens[5].widget.options.a3.why | a3.a1 = 9 | correct | 5 + 2 + 2 |
| l4 | screens[5].hints[0..2] | 1 - 8 - 2 | correct | arithmetic |
| l4 | screens[5].feedback.correct | 2 - 4 + 2 = 0 and 6 - 6 + 0 = 0 | correct | arithmetic |
| l4 | screens[5].feedback.byKey.classmate | a2 contains part of a1, so that part comes off twice | correct | a2 = 3q1 + 3q2 |
| l4 | screens[5].explain.text | projections onto non-orthogonal vectors overlap; onto orthogonal q they never overlap | correct | P = QQ^T is a sum of rank-one projections only for orthonormal q |
| l4 | screens[6].prose | a3 = (4,5,2): a3.q1 = 6, a3.q2 = 3 | correct | 18/3; 9/3 |
| l4 | screens[6].widget.options.zero | e3 = 0, no q3 | correct | (4,5,2) - (2,4,4) - (2,1,-2) |
| l4 | screens[6].widget.options.norm.why | zero vector cannot be normalised | correct | division by 0 |
| l4 | screens[6].widget.options.skip.why | a3/\|a3\| has dot product 6/sqrt 45 with q1 | correct | \|a3\|^2 = 45 |
| l4 | screens[6].widget.options.slip.why | zero exactly when the new vector is a combination of the earlier ones; a3 = a1 + a2 | correct | e_k = 0 iff a_k in span(q_1..q_{k-1}) |
| l4 | screens[6].hints, feedback.correct | the subtraction gives (0,0,0) | correct | arithmetic |
| l4 | screens[6].explain.text | zero leftover is the test for dependence; drop and carry on | correct | Strang 4.4 |
| l4 | screens[7].prose | Gram-Schmidt formula | correct | Strang 4.4 |
| l4 | screens[7].widget.options.len | subtracting shortens the vector, so divide last | correct | \|e\|^2 = \|a\|^2 - sum (a.q_j)^2 |
| l4 | screens[7].widget.options.free.why | normalising a2 first leaves length 2/sqrt 40 = 0.32 | correct | 0.3162 |
| l4 | screens[7].widget.options.angle.why | subtraction still removes the q1 part; the length goes wrong, not the angle | correct | linearity |
| l4 | screens[7].feedback.correct, explain | leftover is e2/\|a2\| | correct | linearity |
| l4 | screens[8].widget.lines d1..d4 | proof that e2.q1 = 0 | correct | algebra |
| l4 | screens[8].hints, feedback.byKey.d2..d4 | proof order | correct | each line needs the previous |
| l4 | screens[8].explain.text | with a1 in place of q1 the divisor a1.a1 is needed; each later step repeats once per q | correct | screen 1 formula |
| l4 | screens[9].prose | de-meaned market and value returns; orthogonalise market first | correct | both columns sum to 0 |
| l4 | screens[9].widget.answer, accept | 0.8 or 4/5 | correct | 8/10 |
| l4 | screens[9].widget.wrong.reversed, no-divide | 0.5714; 8 | correct | 8/14; 8 |
| l4 | screens[9].hints[0..2] | v.m = 4 + 0 + 1 + 3 = 8; m.m = 10 | correct | arithmetic |
| l4 | screens[9].feedback.correct | value carries a market beta of 0.8 | correct | no-intercept slope on de-meaned data is the OLS beta |
| l4 | screens[9].feedback.byKey.* | v.v = 14 projects the other way | correct | arithmetic |
| l4 | screens[9].explain.text | pure value (0.4,1.6,0.2,-2.2), orthogonal to the market; order decides which factor keeps the shared movement | correct | 0.8 - 3.2 + 0.2 + 2.2 = 0 (script C4.2) |
| l4 | summary.ideas[0..2], formula, trap | projection onto a line; subtract along q, normalise last; zero leftover is dropped | correct | as above |
| l4 | quiz[0] key, why lines | e2 = (-1,1); slips (0,2), (-3,-1), (1,-1) | correct | t = 4/2 = 2 |
| l4 | quiz[0].explain | (-1,1).(1,1) = 0 | correct | arithmetic |
| l4 | quiz[1] answer | \|e2\| = 3.4 | correct | (-2.72, 2.04); 7.3984 + 4.1616 = 11.56 |
| l4 | quiz[1].wrong no-subtract, dot | 7.0711; 6.2 | correct | sqrt 50; a2.q1 |
| l4 | quiz[1].feedback.byKey, explain | 50 = 38.44 + 11.56 | correct | Pythagoras |
| l4 | quiz[2] key, why lines | e2 = 0 since a2 = -2a1; -q1.q1 = -1; zero cannot be normalised | correct | t = -10/5 |
| l4 | quiz[2].explain | two vectors span a line, so only one q | correct | rank 1 |
| l4 | quiz[3] key, why lines | reversed order gives q1 = (1,1)/sqrt 2 | correct | first output is the first input normalised |
| l4 | quiz[3].explain | order decides which direction is untouched | correct | as screen 9 |

## l5-dropping-a-perpendicular.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l5 | screens[0].prose, canvas | line y = 4x/3 along a = (3,4); b = (5,10) off the line; caption is the distance from P to b | correct | 4(5)/3 is not 10 |
| l5 | screens[0].widget.points.P | target x = 6.6 on the line, tol 0.15, snapX 0.1 | correct | x = 55/25 = 2.2, p = (6.6,8.8); 6.6 is a snapped x inside the domain [-0.75,8.25] |
| l5 | screens[0].widget.wrong.tip, below, across | regions about (3,4), (5,6.67), (7.5,10) | correct | head of a; point under b; point level with b; none overlaps the target |
| l5 | screens[0].hints[0] | distance falls then rises | correct | convex in x |
| l5 | screens[0].hints[1] | closest point beyond the head of a, between x = 6 and 7 | correct | 6.6 |
| l5 | screens[0].hints[2] | smallest distance is exactly 2 | correct | \|(-1.6,1.2)\| = 2 |
| l5 | screens[0].feedback.correct | P = (6.6,8.8) is 2 from b; every other point is further | correct | strict minimum of a convex quadratic |
| l5 | screens[0].feedback.byKey.tip | head of a is 6.32 away | correct | sqrt 40 |
| l5 | screens[0].feedback.byKey.below | straight down is 3.33 away | correct | 10 - 20/3 |
| l5 | screens[0].feedback.byKey.across | straight across is 2.5 away; slide back towards the origin | correct | 7.5 - 5; 6.6 is less than 7.5 |
| l5 | screens[0].feedback.byKey.P, generic | stop where the caption is smallest | correct | method |
| l5 | screens[0].explain.text | closest point (6.6,8.8), distance 2; the dashed segment meets the line at a right angle | correct | e.a = -4.8 + 4.8 = 0 |
| l5 | screens[1].canvas.derive.caption | (b - P).a = 3(5 - Px) + 4(10 - Py) | correct | dot product |
| l5 | screens[1].widget.options.zero | 0 at the closest point | correct | 55 - 25(2.2) |
| l5 | screens[1].widget.options.dist.why | 2 is the distance; the dot product reads 0.0 at (6.6,8.8) | correct | caption to 1 dp |
| l5 | screens[1].widget.options.ab.why | 55 is the value at the origin and falls to 0 | correct | 15 + 40 |
| l5 | screens[1].widget.options.min.why | past the closest point the dot product keeps falling and turns negative | correct | at x = 8 it is -11.7; linear in x |
| l5 | screens[1].hints, feedback.* | read the dot product where the distance is 2.00 | correct | as above |
| l5 | screens[1].explain.text | with P = xa the dot product is 55 - 25x, zero at 2.2, where the distance is smallest | correct | d/dx \|b - xa\|^2 = -2(b - xa).a |
| l5 | screens[2].prose | projection p = xa; error e = b - p, perpendicular to a | correct | Strang 4.2 |
| l5 | screens[2].widget.answer, accept | 2.2 = 55/25 | correct | arithmetic |
| l5 | screens[2].widget.wrong.nodiv, len, flip, onto-b | 55; 11; 0.4545; 0.44 | correct | 55; 55/5; 25/55; 55/125 |
| l5 | screens[2].hints[0..2] | b.a - x(a.a) = 0; 55 and 25 | correct | arithmetic |
| l5 | screens[2].feedback.byKey.* | each names its slip | correct | as above |
| l5 | screens[2].explain.text | p = 2.2a = (6.6,8.8) | correct | arithmetic |
| l5 | screens[3].widget.rows | p = (6.6,8.8), e = (-1.6,1.2) | correct | arithmetic |
| l5 | screens[3].hints, feedback.byKey.r0c1..r1c2 | 2.2 x 3; 2.2 x 4; 5 - 6.6; 10 - 8.8 | correct | arithmetic |
| l5 | screens[3].explain.text | e.a = 0; \|e\| = 2, the smallest distance | correct | sqrt(2.56 + 1.44) |
| l5 | screens[4].widget.answer, accept | x = -1 for a = (1,2), b = (3,-4) | correct | -5/5 |
| l5 | screens[4].widget.wrong.sign, nodiv, len, onto-b | 1; -5; -2.2361; -0.2 | correct | sign; -5; -5/sqrt 5; -5/25 |
| l5 | screens[4].hints, feedback.* | a.b = 3 - 8 = -5; a.a = 5; p = (-1,-2) | correct | arithmetic |
| l5 | screens[4].feedback.byKey.sign | negative dot product: b leans away from a | correct | obtuse angle |
| l5 | screens[4].explain.text | x negative whenever a.b is negative (obtuse angle); error (4,-2) still perpendicular | correct | 4 - 4 = 0 |
| l5 | screens[5].widget.options.zero | b = (-8,6): p = 0 | correct | -24 + 24 = 0 |
| l5 | screens[5].widget.options.b, a, none why | b on the line is needed; x = 0/25; every point has a nearest point on the line | correct | a line through 0 is closed; projection exists |
| l5 | screens[5].hints, feedback.* | a.b = 3(-8) + 4(6) | correct | arithmetic |
| l5 | screens[5].explain.text | perpendicular b gives p = 0, e = b; b = (6,8) on the line gives p = b, e = 0 | correct | 50/25 = 2 |
| l5 | screens[6].prose | classmate divides 55 by \|a\| = 5 and gets 11a | correct | arithmetic |
| l5 | screens[6].widget.options.right | (6.6,8.8) | correct | 2.2a |
| l5 | screens[6].widget.options.len.why | (33,44) = 11a; far off the chart | correct | chart x to 8 |
| l5 | screens[6].widget.options.swap.why | (2.2,4.4) = 0.44b, projection of a onto b | correct | 55/125 |
| l5 | screens[6].widget.options.nodiv.why | (165,220) = 55a | correct | arithmetic |
| l5 | screens[6].hints[0..2] | a.a = 25 sits beside x | correct | algebra |
| l5 | screens[6].feedback.byKey.len | dividing once gives a length, 11, not the multiple | correct | a.b/\|a\| = \|p\| = 2.2 x 5 |
| l5 | screens[6].feedback.byKey.swap | projected a onto b | correct | as above |
| l5 | screens[6].explain.text | doubling a to (6,8): x = 110/100 = 1.1, same p; dividing by \|a\| once gives (110/10)(6,8), a different point | correct | (66,88) against (33,44) |
| l5 | screens[7].widget.lines d1..d5 | derivation of p = (a.b/a.a) a; a.a positive since a is non-zero | correct | Strang 4.2; hypothesis a non-zero stated |
| l5 | screens[7].hints, feedback.byKey.d3, d5 | derivation order | correct | each line needs the previous |
| l5 | screens[7].explain.text | never used 2D, so the formula holds in any dimension | correct | only dot products used |
| l5 | screens[8].prose | beta is the projection multiple of s onto m; "we ignore average returns for now" | correct | regression through the origin; convention stated; these columns both sum to 0, so it equals the usual beta here |
| l5 | screens[8].widget.answer, accept | beta = 1.2 = 12/10 | correct | script C5.1 |
| l5 | screens[8].widget.wrong.nodiv, len, swap | 12; 3.7947; 0.8141 | correct | 12; 12/sqrt 10; 12/14.74 |
| l5 | screens[8].hints[0..2] | m.s = 1.4 + 4.2 + 5.0 + 0 + 1.4; m.m = 1 + 4 + 4 + 0 + 1 | correct | arithmetic |
| l5 | screens[8].feedback.byKey.* | s.s = 14.74; \|m\| = sqrt 10 | correct | script C5.1 |
| l5 | screens[8].explain.text | on average the stock moves 1.2% per 1% of the market; 1.2m is the part the market explains | correct | slope interpretation |
| l5 | screens[9].prose | 1.2m systematic, s - 1.2m idiosyncratic | correct | standard single-index terms |
| l5 | screens[9].widget.rows | (0.2, 0.3, 0.1, -0.4, -0.2); dot with m is 0; printed systematic column and its dot 12 | correct | script C5.1 |
| l5 | screens[9].hints, feedback.byKey.r1c2, r4c2, r5c2 | day arithmetic | correct | arithmetic |
| l5 | screens[9].explain.text | 0.2 - 0.6 + 0.2 + 0 + 0.2 = 0; a hedge of 1.2 units of the market removes the systematic part | correct | s - 1.2m is the residual |
| l5 | summary.ideas[0..1] | closest point is the foot of the perpendicular; x = a.b/a.a; rescaling a leaves p unchanged | correct | as above |
| l5 | summary.ideas[2] | "A stock's beta is the projection multiple of its returns onto the market's" | imprecise | true only with average returns ignored (or removed); the screen and quiz carry that condition, the summary drops it. Usual beta is cov/var, the slope with an intercept. Finding 2 |
| l5 | summary.formula, note | p = (a.b/a.a) a; b on the line gives p = b; b perpendicular gives 0 | correct | as above |
| l5 | summary.trap | divide by \|a\|^2, not \|a\|; project b onto a | correct | screen 6 |
| l5 | quiz[0] key, why lines | (3,3); (6,6); (4.24,4.24); (1.2,0.6) | correct | 6/2; 6; 6/sqrt 2; 0.3b |
| l5 | quiz[0].explain | e = (1,-1) perpendicular to (1,1) | correct | arithmetic |
| l5 | quiz[1] key, why lines | b = 2a so p = b; a.b = 50; half comes from 50/100 | correct | arithmetic |
| l5 | quiz[1].explain | a point on the line is its own nearest point | correct | distance 0 |
| l5 | quiz[2] answer, accept | sqrt 20 = 4.4721 | correct | x = 15/5 = 3, p = (6,3), e = (-2,4) |
| l5 | quiz[2].wrong sq, plen | 20; 6.7082 | correct | \|e\|^2; sqrt 45 |
| l5 | quiz[2].feedback.byKey, explain | as above | correct | arithmetic |
| l5 | quiz[3] answer, accept | beta = 1.5 = 9/6, "ignoring average returns" | correct | condition stated |
| l5 | quiz[3].wrong nodiv, swap, len | 9; 0.6429; 3.6742 | correct | 9; 9/14; 9/sqrt 6 |
| l5 | quiz[3].explain | idiosyncratic part (0,0.5,0.5) perpendicular to m | correct | -0.5 + 0.5 |
| l5 | quiz[4] key, why lines, explain | replacing a by -2a leaves p unchanged; x scales by -1/2 | correct | (-2)/4 times -2 = 1 |

## l6-projection-matrix.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l6 | screens[0].canvas.derive.caption | p = (0.36 b1 + 0.48 b2, 0.48 b1 + 0.64 b2) | correct | aa^T/25 with a = (3,4) |
| l6 | screens[0].widget.options.double | p doubles when b doubles | correct | linearity |
| l6 | screens[0].widget.options.same.why | doubling a keeps the line; p went from (1.2,1.6) to (2.4,3.2) | correct | caption at (2,1), (4,2); both on the 0.5 grid |
| l6 | screens[0].widget.options.four.why | only a.b changes, and it doubles | correct | a.a fixed |
| l6 | screens[0].widget.options.turn.why | p always lies on the line through a; here only its length changes | correct | doubling b keeps the sign of a.b |
| l6 | screens[0].hints, feedback.* | read p at both positions | correct | as above |
| l6 | screens[0].explain.text | doubling doubles, sums add, so projection is linear and a linear map is a matrix | correct | Strang 4.2, 8.1 |
| l6 | screens[1].prose | a matrix is fixed by where it sends (1,0) and (0,1); those are its columns | correct | Strang 8.1 |
| l6 | screens[1].widget.rows | (0.36,0.48) and (0.48,0.64) | correct | 3/25 (3,4); 4/25 (3,4) |
| l6 | screens[1].hints, feedback.byKey.r0c1..r1c2 | 9/25, 12/25, 12/25, 16/25 | correct | arithmetic |
| l6 | screens[1].explain.text | b = b1(1,0) + b2(0,1) lands on b1(0.36,0.48) + b2(0.48,0.64) | correct | linearity |
| l6 | screens[2].prose | the two answers are the columns of P; b = (5,10) from the last lesson | correct | l5 uses b = (5,10) |
| l6 | screens[2].widget.rows | Pb = (6.6,8.8) | correct | 1.8 + 4.8; 2.4 + 6.4 |
| l6 | screens[2].hints, feedback.*, explain | row arithmetic; matches l5's closest point | correct | arithmetic |
| l6 | screens[3].prose | 25P = [[9,12],[12,16]]; each entry a product of two coordinates of a | correct | aa^T |
| l6 | screens[3].widget.rows | 9, 12, 12, 16 | correct | outer product |
| l6 | screens[3].hints[0..2] | 2 by 1 times 1 by 2 is 2 by 2; entry a_i a_j | correct | definition |
| l6 | screens[3].feedback.byKey.r0c1 | a column times a row is a matrix, not the number a^T a = 25 | correct | shapes |
| l6 | screens[3].feedback.byKey.r1c2 | 4 x 4 = 16 | correct | arithmetic |
| l6 | screens[3].explain.text | p = a (a^T b)/(a^T a) regroups to (aa^T / a^T a) b; top a matrix, bottom a number | correct | associativity |
| l6 | screens[4].widget.options.same | Pp = p | correct | 0.36(6.6) + 0.48(8.8) = 6.6; 0.48(6.6) + 0.64(8.8) = 8.8 |
| l6 | screens[4].widget.options.again.why | (14.52,19.36) is 2.2p | correct | arithmetic |
| l6 | screens[4].widget.options.zero.why | nothing of p is perpendicular to the line; (0,0) is (I - P)p | correct | p in the line |
| l6 | screens[4].widget.options.shrink.why | (2.38,5.63) uses the diagonal only | correct | 2.376, 5.632 |
| l6 | screens[4].hints, feedback.* | a point on the line is its own projection | correct | as above |
| l6 | screens[4].explain.text | P(Pb) = Pb for every b, so P^2 = P; P^T = P | correct | Strang 4.2 |
| l6 | screens[5].prose | (I - P)b = b - p = e | correct | algebra |
| l6 | screens[5].widget.rows | I - P = [[0.64,-0.48],[-0.48,0.36]] | correct | arithmetic |
| l6 | screens[5].hints, feedback.byKey.r0c1, r0c2, r1c1 | entrywise subtraction | correct | arithmetic |
| l6 | screens[5].explain.text | (I - P)(5,10) = (-1.6,1.2); I - P projects onto the perpendicular line through (-4,3); (I - P)^2 = I - P | correct | (-4,3).(3,4) = 0; I - 2P + P^2 = I - P |
| l6 | screens[6].prose | on a plane the number a^T a is replaced by the 2 by 2 matrix A^T A | correct | Strang 4.2 |
| l6 | screens[6].widget.rows | A^T A = [[3,3],[3,5]] | correct | script C6.1 |
| l6 | screens[6].hints, feedback.* | column dot products 3, 3, 5; every A^T A is symmetric | correct | (A^T A)^T = A^T A |
| l6 | screens[6].explain.text | with one column it shrinks to a^T a | correct | shapes |
| l6 | screens[7].prose | P = A (A^T A)^-1 A^T; inverse (1/6)[[5,-3],[-3,3]]; P as shown | correct | det 6; script C6.1. Independent columns are needed and are stated on screen 9 |
| l6 | screens[7].widget.rows | Pb = (5,2,-1) for b = (6,0,0) | correct | 6 times column 1 of P |
| l6 | screens[7].hints, feedback.* | 6 x 5/6, 6 x 2/6, 6 x -1/6 | correct | arithmetic |
| l6 | screens[7].explain.text | p = 5(1,1,1) - 3(0,1,2); e = (1,-2,1) perpendicular to both columns | correct | 1 - 2 + 1; -2 + 2 |
| l6 | screens[8].widget.options.right | the formula as it stands | correct | Strang 4.2 |
| l6 | screens[8].widget.options.cancel.why | a 3 by 2 matrix has no inverse; (6,0,0) went to (5,2,-1) | correct | screen 7 |
| l6 | screens[8].widget.options.divide.why | no dividing by a matrix; inverse sits in the middle | correct | shapes |
| l6 | screens[8].widget.options.front.why | 2 by 2 cannot multiply 3 by 3 | correct | shapes |
| l6 | screens[8].hints, feedback.* | shapes (3x2)(2x2)(2x3); (AB)^-1 = B^-1 A^-1 needs square invertible factors | correct | Strang 2.5 |
| l6 | screens[8].explain.text | square invertible A gives P = I, C(A) the whole space | correct | algebra |
| l6 | screens[9].prose | error perpendicular to every column; "assume the columns are independent" | correct | hypothesis stated |
| l6 | screens[9].widget.lines d1..d3, d5 | p = A x-hat; A^T(b - A x-hat) = 0; normal equations; substitute | correct | Strang 4.2 |
| l6 | screens[9].widget.lines d4 | A^T A x = 0 forces \|Ax\|^2 = 0, so A^T A is invertible | correct | x^T A^T A x = \|Ax\|^2; Ax = 0 gives x = 0 by the stated independence |
| l6 | screens[9].hints, feedback.byKey.d4, d5 | rows of A^T are columns of A; order | correct | as above |
| l6 | screens[9].explain.text | inverse lands in the middle; one column gives the line formula | correct | algebra |
| l6 | screens[10].prose | regress y on an intercept and market returns (-1,0,1); hat matrix H gives fitted values H y | correct | standard OLS name (Greene, Econometric Analysis, ch. 3) |
| l6 | screens[10].canvas H | H equals the P of screen 7 | correct | (0,1,2) = (1,1,1) + (-1,0,1); script C6.2 |
| l6 | screens[10].widget.rows | fitted (-0.75, 1, 2.75) | correct | script C6.2 |
| l6 | screens[10].hints, feedback.byKey.r0c1, r2c1 | (-5 + 3 - 2.5)/6; (1 + 3 + 12.5)/6 | correct | arithmetic |
| l6 | screens[10].feedback.correct, explain | fitted values lie on 1 + 1.75m: alpha 1%, beta 1.75; a projection matrix depends only on the space | correct | OLS of y on (1, m): mean 1, slope 3.5/2 (script C6.2) |
| l6 | summary.ideas[0] | projection is linear; P = aa^T / a^T a | correct | as above |
| l6 | summary.ideas[1], formula | "Onto the column space of A, P = A (A^T A)^-1 A^T" | imprecise | needs independent columns, or A^T A has no inverse; the condition appears only on screen 9. Finding 3 |
| l6 | summary.ideas[2] | P^2 = P, P^T = P; I - P projects onto the perpendicular space | correct | Strang 4.2 |
| l6 | summary.formula.note | orthonormal columns give P = QQ^T | correct | Q^T Q = I |
| l6 | summary.trap | no dividing by A^T A; A^-1 exists only when A is square | correct | necessary condition |
| l6 | quiz[0] key, why lines | (1/2)[[1,1],[1,1]]; slips; diag sends (1,-1) to (0.5,-0.5) | correct | arithmetic |
| l6 | quiz[0].explain | P(1,-1) = 0, P(1,1) = (1,1) | correct | arithmetic |
| l6 | quiz[1] key, why lines, explain | P = QQ^T; Q^T Q is 2 by 2; no inverse for 3 by 2 | correct | Strang 4.4 |
| l6 | quiz[2] key | [[1,0],[0,0]] is a projection matrix | correct | symmetric and idempotent |
| l6 | quiz[2].options nil, two, rot why | square zero and not symmetric; 4 in the corner; not symmetric, turns and shrinks | correct | rot is (1/sqrt 2) times a rotation by -45 degrees |
| l6 | quiz[3] key, why lines, explain | (I - P)b = (4,-2) for a = (1,2), b = (5,0) | correct | p = (1,2); 4 - 4 = 0 |

## l7-error-perpendicular.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l7 | screens[0].prose | line along a = (2,1); p = (2,1) is the projection of b = (1,3) | correct | a.b = 5, a.a = 5, x = 1 |
| l7 | screens[0].canvas.derive.caption | \|b - P\|^2 and \|P - p\|^2 | correct | formulae match b and p |
| l7 | screens[0].widget.options.five | the gap is always 5 | correct | Pythagoras at p; \|b - p\|^2 = 5; script C7.1 over every snapped P |
| l7 | screens[0].widget.options.zero.why | at P = (5,2.5) the caption reads 16.25 and 11.25 | correct | 16 + 0.25; 9 + 2.25; start position |
| l7 | screens[0].widget.options.depends.why | P = (0,0) and (4,2) both give 10 - 5 | correct | 1 + 9, 4 + 1; 9 + 1, 4 + 1 |
| l7 | screens[0].widget.options.ten.why | "10 is \|b - P\|^2 at P = (0,0) alone" | imprecise | read literally it says 10 occurs only at the origin, but the neighbouring option shows 10 at (4,2) as well. Finding 4 |
| l7 | screens[0].hints, feedback.* | subtract at several places; the gap is \|b - p\|^2 | correct | as above |
| l7 | screens[0].explain.text | \|b - P\|^2 = \|b - p\|^2 + \|P - p\|^2, right angle at p; any other P adds a positive amount, so p is closest | correct | Strang 4.2 |
| l7 | screens[1].prose | e = b - p = (-1,2); Pythagoras on triangle b, p, P | correct | arithmetic |
| l7 | screens[1].widget.options.right | P - p lies along the line and e is perpendicular to it | correct | e.a = 0 |
| l7 | screens[1].widget.options.bperp.why | a.b = 5; the right angle is at p, not the origin | correct | arithmetic |
| l7 | screens[1].widget.options.equal.why | at P = (6,3), \|e\|^2 = 5 and \|P - p\|^2 = 20 | correct | 16 + 4 |
| l7 | screens[1].widget.options.origin.why | gap was 5 at every P | correct | screen 0 |
| l7 | screens[1].hints, feedback.* | e.(P - p) = 0 for every P | correct | linearity |
| l7 | screens[1].explain.text | P - p is a multiple of a; e.a = -2 + 2 = 0; this is why the projection is closest | correct | as above |
| l7 | screens[2].prose | plane C(A), columns (1,1,1), (0,1,2); last lesson b = (6,0,0) gave p = (5,2,-1) | correct | l6 screen 7 |
| l7 | screens[2].widget.rows | e = (1,-2,1); A^T e = (0,0) | correct | script C6.1 |
| l7 | screens[2].hints, feedback.byKey.r0c1, r2c1, r4c1 | arithmetic of e and of row 2 | correct | arithmetic |
| l7 | screens[2].explain.text | A^T e = 0: e perpendicular to the plane; e lies in N(A^T), the left nullspace | correct | Strang 4.1, 4.2 |
| l7 | screens[3].prose | q = A(1,1) = (1,2,3) is another point of the plane | correct | column sum |
| l7 | screens[3].widget.answer, accept | \|b - q\|^2 = 38 | correct | 25 + 4 + 9 |
| l7 | screens[3].widget.wrong.e, pq, root | 6; 32; 6.1644 | correct | \|e\|^2; \|(4,0,-4)\|^2; sqrt 38 |
| l7 | screens[3].hints, feedback.byKey.* | each names its slip | correct | as above |
| l7 | screens[3].explain.text | 38 = 6 + 32 | correct | Pythagoras |
| l7 | screens[4].widget.options.zero | b = (1,-2,1) projects to 0 | correct | A^T b = 0 |
| l7 | screens[4].widget.options.b, col, half why | b is perpendicular to the plane; x-hat = 0; b/2 is not in the plane | correct | b non-zero and orthogonal to the plane |
| l7 | screens[4].hints, feedback.* | the formula ends in A^T b | correct | algebra |
| l7 | screens[4].explain.text | perpendicular b is all error; b = (1,2,3) in the plane has e = 0 | correct | (1,2,3) = col1 + col2 |
| l7 | screens[5].widget.options.ea | e.a = 0 | correct | -2 + 2 |
| l7 | screens[5].widget.options.eb, ba, ee why | 5; 5; 5 | correct | -1 + 6; 2 + 3; 1 + 4 |
| l7 | screens[5].hints, feedback.* | error perpendicular to the line, not to b | correct | as above |
| l7 | screens[5].explain.text | e.b = e.(p + e) = \|e\|^2; perpendicular to b only when e = 0 | correct | e.p = 0 |
| l7 | screens[6].prose | proof for A with independent columns | correct | hypothesis stated |
| l7 | screens[6].widget.lines c1..c5 | A^T p = A^T b; A^T e = 0; e perpendicular to C(A); split; Pythagoras inequality | correct | Strang 4.2, 4.3 |
| l7 | screens[6].hints, feedback.byKey.c3, c5 | order | correct | each line needs the previous |
| l7 | screens[6].feedback.correct | equality only when q = p, so p is the unique closest point | correct | \|p - q\|^2 = 0 iff q = p |
| l7 | screens[6].explain.text | this is why projection solves least squares | correct | Strang 4.3 |
| l7 | screens[7].prose, canvas | fit 0.1 + 1.2m; fitted 1.3, -0.5, 0.1, 1.9; columns 1 and m | correct | script C7.2 confirms this is the least squares fit of the table |
| l7 | screens[7].widget.rows | residuals (0.2,0.1,-0.2,-0.1); sum 0; m.e = 0 | correct | script C7.2 |
| l7 | screens[7].hints, feedback.byKey.r0c1, r1c1, r5c1 | day arithmetic; 0.2 - 0.05 + 0 - 0.15 | correct | arithmetic |
| l7 | screens[7].explain.text | sum zero because the intercept column is in A; with mean-zero residuals m.e = 0 means zero correlation with the market | correct | sample covariance = (m.e)/n - mean(m) mean(e) |
| l7 | screens[8].prose | a by-eye fit with residual sum 0 and m.e positive | correct | hypothetical |
| l7 | screens[8].widget.options.right | not least squares; a larger beta would shrink the squared errors | correct | d/d beta of \|e - t m\|^2 at t = 0 is -2 m.e, negative |
| l7 | screens[8].widget.options.alpha.why | alpha is the intercept; m.e concerns the slope | correct | normal equations, one per column |
| l7 | screens[8].widget.options.always.why | least squares residuals are perpendicular to every column | correct | A^T e = 0 |
| l7 | screens[8].widget.options.lower.why | residuals rising with m mean the fit is too flat | correct | sign of the derivative above |
| l7 | screens[8].hints, feedback.*, explain | part of e lies along m; moving it into the fit raises beta and lowers \|e\|^2 | correct | as above |
| l7 | summary.ideas[0..1] | A^T e = 0; Pythagoras gives the closest point | correct | as above |
| l7 | summary.ideas[2] | residuals perpendicular to every regressor; sum to zero with an intercept and are uncorrelated with each regressor | correct | intercept condition stated in the sentence |
| l7 | summary.formula, note, trap | A^T(b - p) = 0; e.b = \|e\|^2 | correct | as above |
| l7 | quiz[0] key, why lines, explain | e = (-2,-1,3); slips (2,1,-3), (0,1,5), (-8,-7,-3) | correct | p = 3a; b - a; b - 9a |
| l7 | quiz[1] answer, slips, explain | 6; 2; 36 | correct | sqrt(100 - 64) |
| l7 | quiz[2] key, why lines, explain | e.p = 0 always; e.b = \|e\|^2; A^T e = 0 not Ae; \|p\| less than \|b\| | correct | hypothesis e non-zero stated |
| l7 | quiz[3] answer, slips, explain | r = -0.4; residuals sum to 0 with an intercept | correct | 0.3 - 0.1 + 0.2 = 0.4 |

## l8-qr.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l8 | screens[0].prose | Gram-Schmidt turns the columns of A into orthonormal q1, q2, the columns of Q | correct | Strang 4.4 |
| l8 | screens[0].widget.rows, accept | q1 = (1/3, 2/3, 2/3) | correct | \|a1\| = 3 |
| l8 | screens[0].hints, feedback.byKey.r0c1 | length sqrt(1+4+4) = 3, not 1+2+2 = 5 | correct | arithmetic |
| l8 | screens[0].explain.text | a1 = 3 q1 | correct | arithmetic |
| l8 | screens[1].prose | v = a2 - (q1.a2) q1, then normalise | correct | Gram-Schmidt step |
| l8 | screens[1].widget.rows, accept | v = (2,1,-2), q2 = (2/3,1/3,-2/3) | correct | q1.a2 = 3; \|v\| = 3 |
| l8 | screens[1].hints, feedback.byKey.r2c1, r0c2 | arithmetic of v and its length | correct | arithmetic |
| l8 | screens[1].explain.text | v.q1 = 0; a2 = 3q1 + 3q2 | correct | (2 + 2 - 4)/3 |
| l8 | screens[2].prose | A = QR; multiplying by Q^T gives R = Q^T A since Q^T Q = I | correct | Strang 4.4 |
| l8 | screens[2].widget.rows | R = [[3,3],[0,3]] | correct | script C8.1 |
| l8 | screens[2].hints[0..2] | entry (i,j) is q_i . a_j; values 3, 3, 0, 3 | correct | script C8.1 |
| l8 | screens[2].feedback.byKey.r1c1 | q2.a1 = (2 + 2 - 4)/3 = 0; q2 built perpendicular to a1 | correct | arithmetic |
| l8 | screens[2].feedback.byKey.r0c2 | q1.a2 = 3, the amount removed | correct | arithmetic |
| l8 | screens[2].explain.text | lengths on the diagonal, removed amounts above; zero below is no accident | correct | Strang 4.4 |
| l8 | screens[3].prose | a_j is built from q_1..q_j only | correct | Gram-Schmidt construction |
| l8 | screens[3].widget.answer | the three entries below the diagonal are forced to 0 | correct | q_i perpendicular to span(a_1..a_j) for i greater than j |
| l8 | screens[3].widget.wrong.upper | the three above the diagonal | correct | transposed pattern |
| l8 | screens[3].hints[0..1] | q3 perpendicular to q1, q2 and so to a1, a2; zero when i exceeds j | correct | as above |
| l8 | screens[3].feedback.byKey.upper | "there q_i comes before a_j, which contains it, so they are not 0" | imprecise | entries above the diagonal are not forced to 0 but may be 0: orthogonal columns give a diagonal R (this lesson's own code screen has R diagonal for A = [1 m]). Finding 5 |
| l8 | screens[3].feedback.byKey.R-0-0 | q1.a1 = \|a1\|, not 0 | correct | a1 non-zero |
| l8 | screens[3].feedback.byKey.R-1-1 | diagonal entries are Gram-Schmidt lengths, positive | correct | independent columns (stated on screen 7) |
| l8 | screens[3].explain.text | q_i . a_j = 0 whenever i exceeds j, so R is always upper triangular | correct | as above |
| l8 | screens[4].prose | with A = QR the normal equations become R x-hat = Q^T b | correct | proved on screen 7 |
| l8 | screens[4].widget.rows | Q^T b = (6,-3) for b = (2,1,7) | correct | 18/3; -9/3 |
| l8 | screens[4].hints, feedback.byKey.r1c1 | (2+2+14)/3; (4+1-14)/3 | correct | arithmetic |
| l8 | screens[4].explain.text | p = 6q1 - 3q2 = (0,3,6) | correct | (2,4,4) - (2,1,-2) |
| l8 | screens[5].widget.rows | x-hat = (3,-1) | correct | back substitution |
| l8 | screens[5].hints, feedback.byKey.r0c1, r1c1 | 3 x2 = -3; 3 x1 - 3 = 6 | correct | arithmetic |
| l8 | screens[5].explain.text | A x-hat = (0,3,6); A^T A x-hat = (18,9) = A^T b | correct | script C8.1 |
| l8 | screens[6].widget.options.right | R = [[3,3],[0,3]] | correct | as above |
| l8 | screens[6].widget.options.lower.why | that is R^T = A^T Q | correct | transpose |
| l8 | screens[6].widget.options.aqt.why | (1/3)[[7,5,-4],[8,7,-2],[2,4,4]] is A Q^T, 3 by 3 | correct | script C8.1 |
| l8 | screens[6].widget.options.full.why | a non-zero entry below the diagonal would mean q2.a1 is non-zero | correct | as above |
| l8 | screens[6].hints, feedback.byKey.aqt, lower | shapes; order | correct | as above |
| l8 | screens[6].explain.text | Q^T A = Q^T Q R = R; QQ^T is a projection, not I | correct | tall Q |
| l8 | screens[7].widget.lines r1..r4 | normal equations to R x-hat = Q^T b; (R^T)^-1 exists as R is triangular with non-zero diagonal | correct | Strang 4.4; det of a triangular matrix |
| l8 | screens[7].hints, feedback.* | order; A^T A is never formed | correct | as above |
| l8 | screens[7].explain.text | diagonal of R positive when the columns are independent | correct | Gram-Schmidt lengths |
| l8 | screens[8].prose | a2 differs from a1 in the second decimal place of A but only the fourth of A^T A | correct | 3.0002 against 3 |
| l8 | screens[8].canvas G | A^T A = [[3,3],[3,3.0002]] | correct | 1 + 1.0201 + 0.9801 |
| l8 | screens[8].widget.answer, accept | determinant as stored is 0 | correct | 9 - 9 |
| l8 | screens[8].widget.wrong.exact, nine | 0.0006; 9 | correct | 9.0006 - 9; one product |
| l8 | screens[8].hints, feedback.* | stored matrix is all threes, singular | correct | arithmetic |
| l8 | screens[8].explain.text | 0.01^2 + 0.01^2 = 0.0002; condition number about 245 for A and about 60,000 for A^T A; R = [[1.732,1.732],[0,0.0141]] | correct | script C8.2: 244.95 and 60001; R entries sqrt 3 and 0.014142 |
| l8 | screens[9].prose | lstsq never forms A^T A; it takes an orthogonal route | correct | numpy.linalg.lstsq calls LAPACK gelsd (SVD) |
| l8 | screens[9].widget.solution | rhs = Q.T @ b; solve(R, rhs) | correct | passes 9 tests (grade-all) |
| l8 | screens[9].widget.tests[0..8] | expected outputs | correct | recomputed by lstsq in script C8.3 |
| l8 | screens[9].widget.how | 9 hidden tests, lists rounded to 6 places, isclose | correct | count matches |
| l8 | screens[9].hints[0..2] | Q.T @ b; solve(R, rhs) | correct | NumPy semantics |
| l8 | screens[9].feedback.correct, generic | alpha 1, beta 1.75 | correct | test 1 |
| l8 | screens[9].feedback.byKey.test-1 | check Q.T @ b, not Q @ b | correct | own wrong program (Q @ b) fails test 1 first; see code-widget table |
| l8 | screens[9].feedback.byKey.error | "your code stopped with an error. Replace both ... with expressions using Q, R and b" | wrong | the unfilled starter loads and fails test 1 (own run), so the mistake this line names never shows it; it shows only when the code fails to load. Finding 6 |
| l8 | screens[9].explain.text | reduced QR gives 3 by 2 Q and 2 by 2 R, perhaps with negative diagonal signs; signs cancel | correct | A = (QD)(DR) for a diagonal D of plus and minus ones |
| l8 | summary.ideas[0..1], formula, note | R = Q^T A upper triangular; R x-hat = Q^T b by back substitution | correct | as above |
| l8 | summary.ideas[2] | forming A^T A squares the condition number; QR works on A directly | correct | 2-norm: singular values of A^T A are squares (Trefethen and Bau, Lecture 18-19) |
| l8 | summary.trap | R = Q^T A, not A Q^T; a non-zero below the diagonal is a slip | correct | as above |
| l8 | quiz[0] key, why lines | R is 3 by 3 for a 5 by 3 A | correct | (3x5)(5x3) |
| l8 | quiz[0].explain | Gram-Schmidt gives a positive diagonal, NumPy may flip signs | correct | Householder sign convention |
| l8 | quiz[1] answer, slips, explain | r12 = 2.2; 11; 0 | correct | 0.6 + 1.6; a1.a2 = 3 + 8 |
| l8 | quiz[1].feedback.byKey.zero | above the diagonal R need not be 0; only r21 is forced | correct | precise wording |
| l8 | quiz[2] answer, slips, explain | x1 = 1.5; 2.5; 2 | correct | x2 = 2; (5 - 2)/2 |
| l8 | quiz[3] key, why lines | condition number of A^T A about 1,000,000 | correct | kappa squared |
| l8 | quiz[3].feedback.correct, explain | about log10 kappa digits lost, six instead of three; QR or the SVD is used | correct | rule of thumb, flagged "roughly" (Trefethen and Bau, Lecture 12) |

## l9-line-misses.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l9 | screens[0].prose | residual is the point's y minus the line's height | correct | standard sign convention, stated at first use |
| l9 | screens[0].canvas.derive.caption | residuals 1 - b, 3 - m - b, 2 - 2m - b | correct | points (0,1), (1,3), (2,2) |
| l9 | screens[0].widget.options.no | no line passes through all three | correct | slopes 2 then -1 |
| l9 | screens[0].widget.options.steep.why | slope 2, intercept 1 passes 3 above the third point, at (2,5) | correct | 1 + 4 = 5 |
| l9 | screens[0].widget.options.flat.why | y = 2 misses (0,1) and (1,3) by 1 each | correct | arithmetic |
| l9 | screens[0].hints, feedback.* | line through the first two has slope 2; corner at (1,3) | correct | as above |
| l9 | screens[0].explain.text | climbs 2 then falls 1; a line climbs the same each step | correct | equal x spacing |
| l9 | screens[1].prose | score a line by the sum of squared residuals; slope fixed at 0.5 | correct | definition of least squares |
| l9 | screens[1].widget.answer | C = 1.5 (step 0.05) | correct | minimiser of 2(1-C)^2 + (2.5-C)^2 (script C9.1) |
| l9 | screens[1].widget.wrong.through-first, through-middle | C near 1; C near 2.5 | correct | line through (0,1); through (1,3) |
| l9 | screens[1].hints[0..2] | residuals at x = 0 and 2 are equal, the middle one larger; sum 2(1-C)^2 + (2.5-C)^2, least value 1.5 at 1.5 | correct | 2.5 - C exceeds 1 - C |
| l9 | screens[1].feedback.byKey.through-first | middle point misses by 1.5 | correct | 3 - 1.5 |
| l9 | screens[1].feedback.byKey.through-middle | other two miss by 1.5 each | correct | 1 - 2.5; 2 - 3.5 |
| l9 | screens[1].explain.text | y = 1.5 + 0.5x; misses 0.5, 1, 0.5; sum 1.5; no line does better | correct | full least squares solution is (1.5, 0.5) (script C9.1) |
| l9 | screens[2].prose | each point gives C.1 + D.x_i = y_i; Ax = b with x = (C,D) | correct | Strang 4.3 |
| l9 | screens[2].widget.rows | column 2 = (0,1,2); b = (1,3,2) | correct | data |
| l9 | screens[2].hints, feedback.* | x in column 2, y in b | correct | as above |
| l9 | screens[2].explain.text | more equations than unknowns is overdetermined; this one has no solution | correct | definition; screen 0 |
| l9 | screens[3].prose | every Ax is a combination of the columns; these form C(A) | correct | definition |
| l9 | screens[3].widget.options.right | (4,3,2) is reachable | correct | C = 4, D = -1 |
| l9 | screens[3].widget.options.ours, rises, first-two why | steps 2, -1; 1, 2; 0, 1 are unequal | correct | arithmetic |
| l9 | screens[3].hints, feedback.*, explain | reachable vectors have equally spaced entries | correct | C, C + D, C + 2D |
| l9 | screens[4].prose | p = A (A^T A)^-1 A^T b = (1.5, 2, 2.5) | correct | script C9.1 |
| l9 | screens[4].widget.rows | C-hat = 1.5, D-hat = 0.5 | correct | rows 1 and 2; row 3 checks |
| l9 | screens[4].hints, feedback.*, explain | p in C(A) so A x-hat = p is exactly solvable | correct | definition of column space |
| l9 | screens[5].widget.answer, accept | least sum is 0 for (0,1), (1,2), (2,3) | correct | y = 1 + x; slope 1 and intercept 1 are slider values |
| l9 | screens[5].widget.wrong.old | 1.5 | correct | previous data's value |
| l9 | screens[5].hints, feedback.* | equal steps of 1 | correct | data |
| l9 | screens[5].explain.text | b in C(A) projects to itself; an overdetermined system can still be solved exactly | correct | consistent system |
| l9 | screens[6].widget.answer, accept | 9 for y = 1 + 2x | correct | residuals 0, 0, -3 |
| l9 | screens[6].widget.wrong.two-only, unsquared, signed | 0; 3; -3 | correct | each as named |
| l9 | screens[6].hints, feedback.byKey.* | line at x = 2 is 5; miss 3 costs 9 | correct | arithmetic |
| l9 | screens[6].explain.text | 9 against 1.5 for least squares | correct | as above |
| l9 | screens[7].prose | exact solution only when b lies in C(A); otherwise solve A x-hat = p | correct | Strang 4.3 |
| l9 | screens[7].widget.options.* | least squares aims at the closest vector; two-exact pays 9; squared length ranks the misses | correct | as above |
| l9 | screens[7].explain.text | sum of squared residuals is \|b - Ax\|^2; hence the name | correct | definition |
| l9 | screens[8].widget.lines s1..s5 | x-hat, p, e = (-0.5,1,-0.5), A^T e = (0,0), conclusion | correct | script C9.1 |
| l9 | screens[8].hints, feedback.byKey.s3, s4 | order | correct | each line needs the previous |
| l9 | screens[8].explain.text | perpendicular residual is the mark of the projection; next lesson runs the check backwards | correct | level map: l10 normal equations |
| l9 | screens[9].prose | closes 100, 102, 101 on days 0, 1, 2 | correct | not collinear |
| l9 | screens[9].widget.answer, accept | 101.50; projection (100.5, 101, 101.5) | correct | script C9.2 |
| l9 | screens[9].widget.wrong.two, close | 104; 101 | correct | 100 + 2(2); the close |
| l9 | screens[9].hints[0..2] | subtract 99 to get (1,3,2); shifting by a multiple of (1,1,1) shifts the projection by the same | correct | P(b + c1) = Pb + c1 as 1 is in C(A) |
| l9 | screens[9].feedback.*, explain | trend 100.5 + 0.5t; rises 0.50 a day | correct | script C9.2 |
| l9 | summary.ideas[0..2], formula, note, trap | n equations in two unknowns; exact only when b in C(A); solve A x-hat = p; 9 against 1.5 | correct | as above |
| l9 | quiz[0] key, why lines, explain | 20 by 2 | correct | rows are equations |
| l9 | quiz[1] key, why lines, explain | x = 0, 1, 3: (1,2,4) reachable; equal steps only for equally spaced x | correct | C = 1, D = 1 |
| l9 | quiz[2] answer, slips, explain | 1.5; 0; 1.2247 | correct | 0.25 + 1 + 0.25; sum of residuals; sqrt 1.5 |
| l9 | quiz[3] key, why lines, explain | y = 4 - x, exact fit | correct | collinear points |

## l10-normal-equations.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l10 | screens[0].prose | guess y = 1 + x has residuals e = b - Ax = (0,1,-1) | correct | Ax = (1,2,3) |
| l10 | screens[0].widget.rows | A^T e = (0,-1) | correct | 0 + 1 - 1; 1 - 2 |
| l10 | screens[0].hints[0..2] | row 1 is the sum of the residuals; row 2 is -1 | correct | arithmetic |
| l10 | screens[0].explain.text | e not perpendicular to the x column, so the guess is not the best line | correct | A^T e = 0 characterises the projection (l7) |
| l10 | screens[1].canvas.derive.caption | A^T e = (6 - 3b - 3m, 7 - 3b - 5m) | correct | sum of residuals and x-weighted sum (script C10.1) |
| l10 | screens[1].widget.options.right | y = 1.5 + 0.5x zeroes both | correct | 6 - 4.5 - 1.5; 7 - 4.5 - 2.5 |
| l10 | screens[1].widget.options.flat.why | y = 2: first entry 0, second 1 | correct | 6 - 6; 7 - 6 |
| l10 | screens[1].widget.options.guess.why | first 0, second -1 | correct | screen 0 |
| l10 | screens[1].widget.options.two.why | entries -3 and -6 | correct | 6 - 3 - 6; 7 - 3 - 10 |
| l10 | screens[1].hints, feedback.* | caption reads (0.00, 0.00) at slider values 0.5 and 1.5 | correct | step 0.1 reaches both |
| l10 | screens[1].explain.text | sum of squares smallest there too, 1.5; perpendicular error and least squares pick the same line | correct | l7 proof |
| l10 | screens[2].widget.lines n1..n4 | A^T e = 0 to A^T A x-hat = A^T b | correct | Strang 4.3 |
| l10 | screens[2].hints, feedback.byKey.n3, n4 | order | correct | each line needs the previous |
| l10 | screens[2].explain.text | normal means perpendicular; two unknowns give two equations however many points | correct | etymology and shape |
| l10 | screens[3].widget.rows | A^T A = [[3,3],[3,5]]; A^T b = (6,7) | correct | script C9.1 |
| l10 | screens[3].hints, feedback.*, explain | n, sum x, sum y, sum x^2, sum xy = 0 + 3 + 4 | correct | arithmetic |
| l10 | screens[4].prose | 3C + 3D = 6, 3C + 5D = 7 | correct | screen 3 |
| l10 | screens[4].widget.rows | C-hat = 1.5, D-hat = 0.5 | correct | 2D = 1 |
| l10 | screens[4].hints, feedback.*, explain | elimination; the normal equations always give the least squares line | correct | any solution of the normal equations minimises \|b - Ax\| |
| l10 | screens[5].canvas H | A A^T = [[1,1,1],[1,2,3],[1,3,5]] | correct | script C10.2 |
| l10 | screens[5].widget.options.right | x-hat = (A^T A)^-1 A^T b | correct | independent columns here |
| l10 | screens[5].widget.options.inv-a.why | a 3 by 2 matrix has no inverse and no exact solution exists | correct | l9 |
| l10 | screens[5].widget.options.aat.why | A A^T is 3 by 3 with rank 2, singular; x-hat has 2 entries | correct | rank(AA^T) = rank A |
| l10 | screens[5].widget.options.no-at.why | 2 by 2 cannot multiply a 3-vector | correct | shapes |
| l10 | screens[5].hints, feedback.byKey.inv-a | shapes | correct | as above |
| l10 | screens[5].feedback.byKey.aat | third row is twice the second minus the first | correct | (2,4,6) - (1,1,1) = (1,3,5) |
| l10 | screens[5].explain.text | determinant of A A^T is 0; transpose on the left | correct | script C10.2 |
| l10 | screens[6].prose | three readings at x = 2; columns (1,1,1) and (2,2,2) | correct | data |
| l10 | screens[6].widget.answer, accept | det = 0 | correct | 36 - 36 |
| l10 | screens[6].widget.wrong.diag, added | 36; 72 | correct | 3 x 12; 36 + 36 |
| l10 | screens[6].hints, feedback.byKey.* | ad - bc | correct | definition |
| l10 | screens[6].explain.text | every line through (2,2) fits equally well; A^T A invertible exactly when the columns are independent | correct | any C + 2D = 2 gives residuals (-1,1,0); N(A^T A) = N(A) (Strang 4.3) |
| l10 | screens[7].prose | independent columns: x-hat = (A^T A)^-1 A^T b, p = A x-hat | correct | hypothesis stated |
| l10 | screens[7].widget.options.* | 1,000 days still give a 2 by 2 matrix | correct | shapes |
| l10 | screens[7].explain.text | only building the sums grows with the data | correct | O(n) accumulation |
| l10 | screens[8].prose | E = (1-C)^2 + (3-C-D)^2 + (2-C-2D)^2; both partials vanish at the minimum | correct | calculus |
| l10 | screens[8].widget.options.right | dE/dD = 0 gives 3C + 5D = 7 | correct | SymPy in script C10.3 |
| l10 | screens[8].widget.options.dc.why | 3C + 3D = 6 comes from dE/dC | correct | SymPy |
| l10 | screens[8].widget.options.chain.why | 2C + 3D = 5 drops the factor 2 | correct | -2(3-C-D) - 2(2-C-2D) |
| l10 | screens[8].widget.options.middle.why | C + D = 3 uses the middle bracket only | correct | arithmetic |
| l10 | screens[8].hints[0..2] | dE/dD = -2(3-C-D) - 4(2-C-2D) = -2(7-3C-5D) | correct | SymPy |
| l10 | screens[8].feedback.*, explain | row 2 of the normal equations; x-hat minimises \|e\|^2 | correct | E is a convex quadratic |
| l10 | screens[9].widget.answer, accept | D-hat = 1.4, C-hat = 49.9 | correct | script C10.4 |
| l10 | screens[9].widget.wrong.ends, intercept | 1.6667; 49.9 | correct | 5/3; C-hat |
| l10 | screens[9].hints[0..2] | A^T A = [[4,6],[6,14]], A^T b = (208,319); 5D = 319 - 312 | correct | script C10.4 |
| l10 | screens[9].feedback.byKey.ends | days 1 and 2 pull the slope down | correct | 1.4 is below 1.667 |
| l10 | screens[9].explain.text | residuals 0.1, 0.7, -1.7, 0.9 | correct | script C10.4 |
| l10 | summary.ideas[0..2], formula, note | A^T e = 0; normal equations; invertible exactly when columns independent; calculus agrees | correct | as above |
| l10 | summary.trap | A A^T is large and singular; a 3 by 2 A has no inverse | correct | tall A |
| l10 | quiz[0] answer, slips, explain | 14; 36; 6; matrix [[3,6],[6,14]] | correct | arithmetic |
| l10 | quiz[1] key, why lines, explain | A^T A 2 by 2 invertible; A A^T rank 2; only square matrices have inverses | correct | rank |
| l10 | quiz[2] answer, slips | 0.5; 2; 5 | correct | 5/10; 8/4 |
| l10 | quiz[2].explain | diagonal A^T A happens when the x values average to 0 | correct | off-diagonal is sum x |
| l10 | quiz[3] key, why lines | singular for x = 4,4,4,4 only | correct | columns dependent iff all x equal |
| l10 | quiz[3].explain | det = 4 x 64 - 16^2 = 0; any spread in x fixes it | correct | det = n sum (x - mean)^2 |

## l11-fitting-a-line.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l11 | screens[0].prose | seven trades, size against impact; minimise the sum of squared residuals | correct | setup |
| l11 | screens[0].widget.options.right | slope about 1 bp per million | correct | least squares line is 2 + x (script C11.1) |
| l11 | screens[0].widget.options.flat.why | 0.5 is too flat; large orders sit well above | correct | at x = 5 the line 4 + 0.5x gives 6.5 against 8 |
| l11 | screens[0].widget.options.ends.why | joining first and last gives 0.75 (intercept 2.75); middle trades pull the best slope up | correct | (8 - 3.5)/6; 3.5 - 0.75 |
| l11 | screens[0].widget.options.steep.why | 1.5 overshoots the largest orders | correct | 10.5 against 8 at x = 7 |
| l11 | screens[0].hints, feedback.* | slope 1 with intercept 2 brings the sum to 4 | correct | script C11.1; both are slider values |
| l11 | screens[0].explain.text | best line 2 + x, sum 4; about 1 bp per extra million | correct | script C11.1 |
| l11 | screens[1].prose | fitted values A x-hat with A = [1, x]; A^T A built from sums | correct | Strang 4.3 |
| l11 | screens[1].widget.rows | A^T A = [[7,28],[28,140]] | correct | script C11.1 |
| l11 | screens[1].hints, feedback.*, explain | n = 7, sum x = 28, sum x^2 = 140; general shape [[n, sum x],[sum x, sum x^2]] | correct | arithmetic |
| l11 | screens[2].widget.rows | A^T y = (42,196) | correct | script C11.1 |
| l11 | screens[2].hints, explain | 3.5 + 6 + 13.5 + 26 + 40 + 51 + 56 = 196 | correct | arithmetic |
| l11 | screens[3].widget.rows | alpha-hat = 2, beta-hat = 1 | correct | script C11.1 |
| l11 | screens[3].hints[0..2] | alpha + 4 beta = 6; 28 beta = 28 | correct | arithmetic |
| l11 | screens[3].explain.text | row 1 over 7 says the line passes through the means (4,6) | correct | row 1 of the normal equations |
| l11 | screens[4].widget.lines d1..d5 | derivation of the centred slope formula | correct | sum (x - xbar)(y - ybar) = sum xy - n xbar ybar |
| l11 | screens[4].hints, feedback.byKey.d3, d5 | order | correct | each line needs the previous |
| l11 | screens[4].explain.text | slope is centred cross-products over centred squares; intercept puts the line through the means | correct | Casella and Berger 11.3.1 |
| l11 | screens[5].prose, canvas | deviations table; sum (x - xbar)^2 = 28 | correct | 9 + 4 + 1 + 0 + 1 + 4 + 9 |
| l11 | screens[5].widget.answer, accept | 28 | correct | 7.5 + 6 + 1.5 + 0 + 2 + 5 + 6 |
| l11 | screens[5].widget.wrong.zero, uncentred | 0; 196 | correct | column sums; raw sum xy |
| l11 | screens[5].hints, feedback.byKey.* | deviations from the mean always sum to 0 | correct | definition of the mean |
| l11 | screens[5].explain.text | beta-hat = 28/28 = 1, alpha-hat = 6 - 4 = 2 | correct | arithmetic |
| l11 | screens[6].prose | residual e_i = y_i - y-hat_i | correct | convention |
| l11 | screens[6].widget.answer, accept | sum of residuals 0 | correct | 0.5 - 1 - 0.5 + 0.5 + 1 + 0.5 - 1 |
| l11 | screens[6].widget.wrong.sse, abs | 4; 5 | correct | squares; absolute values |
| l11 | screens[6].hints, feedback.byKey.* | residual list | correct | script C11.1 |
| l11 | screens[6].explain.text | residuals of any fit with an intercept sum to 0; through the origin they need not | correct | row 1 of A^T e = 0 |
| l11 | screens[7].prose | sum (y - ybar)^2 = 32; R^2 = 1 - SSE/SST is the share explained | correct | intercept present, so SST = SSR + SSE |
| l11 | screens[7].widget.answer, accept | 0.875 | correct | 1 - 4/32 |
| l11 | screens[7].widget.wrong.unexplained, sse | 0.125; 4 | correct | 4/32; SSE |
| l11 | screens[7].hints, feedback.*, explain | squares 0.25, 1, 0.25, 0.25, 1, 0.25, 1; 87.5% explained | correct | arithmetic |
| l11 | screens[8].widget.options.right | least squares makes the vertical gaps small | correct | e = y - A x-hat |
| l11 | screens[8].widget.options.perp.why | least squares measures errors in y alone | correct | perpendicular distance is total least squares |
| l11 | screens[8].widget.options.horiz.why, canvas | size on impact gives a steeper line here: slope 1.142857, intercept 1.428571 | correct | 32/28; 6 - 4(32/28) (script C11.2) |
| l11 | screens[8].hints, feedback.byKey.perp, horiz | residual is vertical at fixed x; reverse regression has slope 1.14 on these axes | correct | script C11.2 |
| l11 | screens[8].explain.text | regressing size on impact gives slope 32/28 = 1.14 | correct | as above |
| l11 | screens[9].prose | six stocks; means 7 and 5.5; sum (x - xbar)^2 = 70 | correct | script C11.3 |
| l11 | screens[9].widget.answer, accept | -0.5 = -35/70 | correct | script C11.3 |
| l11 | screens[9].widget.wrong.sign, swap, ends | 0.5; -1.6667; -0.4 | correct | sign; -35/21; (3 - 7)/10 |
| l11 | screens[9].hints[0..2] | deviations and cross-products -7.5 - 6 - 1.5 + 0 - 7.5 - 12.5 | correct | arithmetic |
| l11 | screens[9].feedback.correct | each extra million shares goes with a spread 0.5 bps tighter | correct | associational wording, no causal claim |
| l11 | screens[9].feedback.byKey.* | sum (y - ybar)^2 = 21; middle stocks pull the slope to -0.5 | correct | script C11.3 |
| l11 | screens[9].explain.text | alpha-hat = 5.5 + 0.5 x 7 = 9; fit used to judge whether a spread looks wide for its volume | correct | arithmetic; use of residuals |
| l11 | summary.ideas[0..2], formula | sums in the normal equations; centred slope; residuals sum to 0 with an intercept; R^2 | correct | as above |
| l11 | summary.formula.note, trap | least squares minimises vertical gaps; x on y inverted gives a different, steeper line | correct | inverted slope is slope / r^2, steeper whenever \|r\| is below 1 |
| l11 | quiz[0] answer, slips, explain | 4; 20; 7 | correct | 12 - 8; 12 + 8; 12 - 5 |
| l11 | quiz[1] key, why lines, explain | without an intercept the residual sum need not be 0; only sum x e = 0 | correct | one normal equation per column |
| l11 | quiz[2] answer, slips, explain | 0.75; 0.25; 4 | correct | 1 - 12/48 |
| l11 | quiz[3] key, why lines | the trend describes the past window; high R^2 is not forecasting skill; vertical gaps are right for predicting price from time | correct | regression predicts the conditional mean of y |
| l11 | quiz[3].explain | "a trendless random walk gives a trend R^2 near 0.44 on average, above 0.8 about one time in seven" | correct | Monte Carlo, n = 252, 200,000 walks: mean 0.435, P(R^2 > 0.8) = 0.146 (script C11.4); Nelson and Kang (1984) report 0.44 |
| l11 | quiz[4] key, why lines | use 0.5 to predict y from x; 1/1.2 = 0.83 is a different line | correct | slopes consistent: 0.5 x 1.2 = r^2 = 0.6 |
| l11 | quiz[4].explain | the two agree only when the points lie exactly on a line | correct | r^2 = 1 |

## fluency-l11-fitting-a-line.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| fl11 | families[0].let | sxy = sum (x - xbar) y, sxx centred, key = sxy/sxx, raw = sum xy / sum x^2 | correct | sum (x - xbar) y equals the centred cross-product; all 50,000 draws checked against polyfit (script C11.5) |
| fl11 | families[0].where | excludes zero slope, slope of size 1, and keys within 0.01 of either slip | correct | script C11.5: no accepted draw has a slip within tolerance of the key or of the other slip |
| fl11 | families[0].widget.accept | fraction or decimal within 0.0005 | correct | matches tol |
| fl11 | families[0].wrong.upside-down | sxx/sxy: squares over cross-products | correct | as named |
| fl11 | families[0].wrong.not-centred | sum xy / sum x^2 forces the line through the origin | correct | one-column least squares |
| fl11 | families[0].solution[0..2] | means, centred sums, slope | correct | script C11.5 |
| fl11 | families[1].vars.nt | nine (n, sum x, sum x^2) triples | correct | each is a real data set: 1..3, 1..4, 1..5, 0..3, 0..2, 0..4, 2..5, odd 1..7, even 0..6 (script C11.6) |
| fl11 | families[1].let, widget.answer | right-hand sides built from (al, be); answer (al, be) | correct | determinant n sxx - sx^2 is positive for each triple, so the solution is unique |
| fl11 | families[1].wrong.swapped-order | (be, al); "give alpha first" | correct | where al != be keeps it distinct |
| fl11 | families[1].solution[0..2] | divide row 1 by n; subtract sx times it; back-substitute | correct | c2 = sxx - sx^2/n, h2 = r2 - sx h1 (script C11.6) |
| fl11 | families[2].let, widget.answer | key = ybar - b xbar | correct | line passes through the means |
| fl11 | families[2].wrong.sign-slip | ybar + b xbar | correct | distinct from key as b xbar is non-zero |
| fl11 | families[2].wrong.forgot-x-bar | ybar - b | correct | distinct from key as xbar is at least 2 |
| fl11 | families[2].solution[0..1] | alpha-hat = ybar - beta-hat xbar | correct | as above |

## l12-beta-by-hand.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l12 | screens[0].prose | the slope is the stock's beta: how far the stock moves per 1% market move | correct | definition of beta as the regression slope (Hull, ch. 3) |
| l12 | screens[0].widget.options.right | about 1.3 fits best | correct | least squares slope 1.275483 (script C12.1) |
| l12 | screens[0].widget.options.flat, one, steep why | 0.5 too flat; 1 is the "one for one" assumption; 2 overshoots | correct | script C12.1: the sum of squares at each exceeds the minimum |
| l12 | screens[0].hints, feedback.* | intercept near 0.1; a slope near 1.3 gives the smallest sum | correct | alpha-hat 0.1288 |
| l12 | screens[0].explain.text | best line has slope about 1.28 and intercept about 0.13 | correct | script C12.1 |
| l12 | screens[1].prose | A = [1, r_m]; column_stack puts 1D arrays side by side; np.ones(n) | correct | NumPy semantics |
| l12 | screens[1].widget.solution, tests[0..4], how | design matrix; 5 hidden tests | correct | grade-all --code; count matches |
| l12 | screens[1].hints[0..2] | column_stack([np.ones(len(rm)), rm]) | correct | as solution |
| l12 | screens[1].feedback.byKey.test-1 | three days give a 3 by 2 matrix, ones first | correct | own wrong programs (swapped columns; vstack) first fail test 1 |
| l12 | screens[1].feedback.byKey.error | "your code stopped with an error. Replace the ... with an expression that builds A" | wrong | an unreplaced ... loads and fails test 1, so this line never shows for the mistake it names; it shows only when the code fails to load. Finding 6 |
| l12 | screens[1].explain.text | A is 10 by 2; the ones column lets the line have an intercept | correct | as above |
| l12 | screens[2].prose | @ is the matrix product, .T the transpose; solve(M, v) solves Mz = v without forming an inverse | correct | LAPACK gesv (LU with pivoting) |
| l12 | screens[2].widget.solution, tests[0..5], how | expected [0.128826, 1.275483], [1.5, 0.5], [0.132318, 0.426895], [0.1, 1.2], [1.0, 2.0], [-0.073333, 1.117333]; 6 tests | correct | script C12.2 |
| l12 | screens[2].widget.mutants[0..1] | * for @ and A @ A.T both first fail test 1 | correct | grade-all --code |
| l12 | screens[2].hints[0..2] | solve(A.T @ A, A.T @ y) | correct | as solution |
| l12 | screens[2].feedback.correct, generic | alpha about 0.1288, beta about 1.2755; (0,1),(1,3),(2,2) gives [1.5, 0.5] | correct | script C12.1, C9.1 |
| l12 | screens[2].feedback.byKey.test-1 | check @ not *, and A.T @ A not A @ A.T | correct | authored mutants and own programs first fail test 1 |
| l12 | screens[2].feedback.byKey.error | code did not load, so no test ran; look for a syntax slip | correct | matches the grader: key "error" is a load failure |
| l12 | screens[2].explain.text | alpha-hat 0.1288 (% a day), beta-hat 1.2755; strictly alpha is the intercept for excess returns, the gap on raw daily returns is tiny | correct | Jensen's alpha; the gap is rf(1 - beta) |
| l12 | screens[3].prose | slope formula equals Cov/Var since both sums share the same divisor | correct | either n or n - 1 cancels |
| l12 | screens[3].widget.solution, tests[0..4], how | expected 1.275483, 0.5, 0.426895, 1.2, 1.117333; 5 tests | correct | script C12.2 |
| l12 | screens[3].hints[0..2] | dy = y - y.mean(); (dx @ dy)/(dx @ dx) | correct | as solution |
| l12 | screens[3].feedback.correct, generic | same beta 1.275483 by a different route | correct | script C12.1 |
| l12 | screens[3].feedback.byKey.test-1 | centre both arrays; divide the cross sum by the sum of squares of dx | correct | own wrong programs (uncentred; divided by dy @ dy) first fail test 1 |
| l12 | screens[3].feedback.byKey.error | "fill in both ... lines" | wrong | as l12 screens[1]: the unfilled starter is routed to test-1. Finding 6 |
| l12 | screens[3].explain.text | np.cov divides by n - 1, np.var by n by default; the ratio inflates beta by n/(n - 1) | correct | NumPy defaults (ddof); script C12.3 |
| l12 | screens[4].canvas lines | through-origin slope 1.34491018; with ones [0.12882615, 1.27548291] | correct | script C12.1 |
| l12 | screens[4].widget.options.right | without the ones column the line passes through (0,0), so beta tilts to absorb the average return | correct | one-column least squares |
| l12 | screens[4].widget.options.accuracy.why | "solve is accurate to about 15 digits; these differ in the second decimal" | imprecise | 1.3449 and 1.2755 already differ in the first decimal place (3 against 2); the gap is 0.07. Finding 7 |
| l12 | screens[4].widget.options.star.why | A0.T * A0 is a 10 by 10 table | correct | (1,10) broadcast against (10,1); script C12.3 |
| l12 | screens[4].widget.options.order.why | swapping columns only swaps the entries of x-hat | correct | permutation of unknowns |
| l12 | screens[4].hints[0..2] | alpha forced to 0; the stock averages 0.59% a day so the slope tilts up | correct | mean 0.588 |
| l12 | screens[4].feedback.byKey.accuracy | answers differ by 0.07, far beyond floating-point error | correct | 0.0694 |
| l12 | screens[4].feedback.byKey.star | * multiplies entry by entry; the bug is the missing ones column | correct | as above |
| l12 | screens[4].explain.text | stock averages 0.588%, market 0.36%; through the origin the slope is 1.345; keep the ones column unless there is a reason to force alpha = 0 | correct | script C12.1 |
| l12 | screens[5].prose | e = y - A x-hat is the part the market does not explain; R^2 = 1 - e.e / sum (y - ybar)^2 | correct | intercept present |
| l12 | screens[5].widget.solution, tests[0..4], how | expected 0.805295, 0.25, 0.702928, 1.0, 0.941176; 5 tests | correct | script C12.2 |
| l12 | screens[5].hints[0..2] | resid = y - A @ xhat; 1 - (resid @ resid)/(dy @ dy) | correct | as solution |
| l12 | screens[5].feedback.correct | the market explains about 81% of this stock's daily moves here | correct | 0.805 |
| l12 | screens[5].feedback.generic | (0,1),(1,3),(2,2) gives 0.25 | correct | 1 - 1.5/2 |
| l12 | screens[5].feedback.byKey.test-1 | residuals use A @ xhat; subtract the ratio from 1 | correct | own wrong programs (ratio not subtracted; resid = A @ xhat) first fail test 1 |
| l12 | screens[5].feedback.byKey.error | "fill in both ... lines" | wrong | as above. Finding 6 |
| l12 | screens[5].explain.text | residuals are the stock-specific moves; a beta hedge removes the market part | correct | l5 decomposition with an intercept |
| l12 | screens[6].widget.lines c1..c5 | recipe order: design, solve, unpack, residuals, R^2 | correct | each line uses the previous |
| l12 | screens[6].hints, feedback.byKey.c2, c4 | order | correct | dependencies |
| l12 | screens[6].explain.text | beta * rm is array times number, so * is right; between two matrices use @ | correct | NumPy semantics |
| l12 | screens[7].prose | x-hat = (A^T A)^-1 A^T y with A = [1, r_m] | correct | l10 |
| l12 | screens[7].widget.options.right | doubling every return doubles beta-hat and alpha-hat | correct | x-hat is linear in y |
| l12 | screens[7].widget.options.same, square why | linear in y, not squared | correct | as above |
| l12 | screens[7].feedback.correct, explain | leverage scales market exposure one for one | correct | under the stated "every daily return is doubled" |
| l12 | screens[8].widget.answer, accept | -2.43 = 0.13 + 1.28(-2) | correct | arithmetic |
| l12 | screens[8].widget.wrong.no-alpha | -2.56 | correct | 1.28(-2) |
| l12 | screens[8].widget.wrong.sign | 2.69 | correct | 0.13 + 2.56 |
| l12 | screens[8].widget.wrong.add-beta | -0.72 | correct | 1.28 + (-2), as the line names |
| l12 | screens[8].widget.wrong.decimal | -0.0243, tol 0.00049 | correct | -2.43% as a decimal; band clear of the key |
| l12 | screens[8].widget.wrong.sign2 | 2.43 | correct | 2.56 - 0.13 |
| l12 | screens[8].hints, feedback.byKey.* | each names its slip | correct | as above |
| l12 | screens[8].explain.text | a beta above 1 amplifies market falls; the actual return differs by that day's residual | correct | model y = alpha + beta m + e |
| l12 | screens[9].prose | both fits share A and A^T A; solve accepts a matrix right-hand side | correct | numpy.linalg.solve(a, b) with b of shape (M, K) |
| l12 | screens[9].widget.solution, tests[0..4], how | expected [1.275483, 0.426895], [0.5, 2.0], swapped, [1.2, -1.2], equal pair; 5 tests | correct | script C12.2 |
| l12 | screens[9].hints[0..2] | one fit per stock, or stack as columns of Y and take row 1 | correct | row 0 alphas, row 1 betas |
| l12 | screens[9].feedback.correct, generic | betas about 1.28 and 0.43 | correct | script C12.1 |
| l12 | screens[9].feedback.byKey.test-1 | return the slopes, not the intercepts | correct | own wrong program (return X[0]) first fails test 1 |
| l12 | screens[9].feedback.byKey.error | "replace the ... with code that returns two betas" | wrong | as above. Finding 6 |
| l12 | screens[9].explain.text | stock 2 has beta 0.43: defensive, moves less than half as much as the market | correct | 0.4269 |
| l12 | summary.ideas[0..2] | beta is the least squares slope with A = [1, r_m]; solve(A.T @ A, A.T @ y); covariance formula agrees; residuals and R^2 | correct | as above |
| l12 | summary.formula, note, trap | Cov/Var; keep the ones column; * is not the matrix product | correct | as above |
| l12 | quiz[0] key, why lines, explain | (A.T @ A).shape is (2,2) | correct | shapes |
| l12 | quiz[1] key | A.T * A raises ValueError: (2,250) and (250,2) do not broadcast | correct | script C12.3 |
| l12 | quiz[1].options gram, outer why, explain | * is element-wise; shapes must match or broadcast | correct | NumPy broadcasting rules |
| l12 | quiz[2] answer, slips, explain | 1.2; 0.8333; 0.6 | correct | 0.6/0.5; 0.5/0.6 |
| l12 | quiz[3] key, why lines | no ones column forces the line through (0,0), beta usually changes; residual sum no longer forced to 0 | correct | "usually" is right: unchanged only when alpha-hat is 0 or the market mean is 0 |
| l12 | quiz[3].explain | slope tilts if the stock's average is not beta times the market's; in the lesson it moved from 1.275 to 1.345 | correct | alpha-hat = ybar - beta xbar |

## review-1.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| review-1 | items[0].widget.answer | k = 10 | correct | 6 - k + 4 = 0 |
| review-1 | items[0].widget.wrong.sign | -10 | correct | middle term taken as +k: 10 + k = 0 |
| review-1 | items[0].widget.wrong.drop | 6 | correct | 6 - k = 0 without the third pair |
| review-1 | items[0].feedback.byKey.sign, drop, explain | as named | correct | arithmetic |
| review-1 | items[1].widget.answer | dim N(A^T) = 1 for 3 by 4, rank 2 | correct | m - r |
| review-1 | items[1].widget.wrong.used-n, used-m | 2; 3 | correct | n - r; m |
| review-1 | items[1].feedback.byKey.*, explain | N(A^T) is the complement of C(A) in R^3 | correct | Strang 4.1 |
| review-1 | items[2].widget.rows | c = (3,4) | correct | Q^T (5,0) |
| review-1 | items[2].feedback.byKey.r0c1, r1c1 | 0.6(5) + 0.8(0); 0.8(5) - 0.6(0) | correct | arithmetic |
| review-1 | items[2].explain | 3(0.6,0.8) + 4(0.8,-0.6) = (5,0); Q^-1 = Q^T | correct | columns orthonormal, Q square |
| review-1 | items[3].widget.rows | q2 = (-0.6,0.8) | correct | projection (1.6,1.2); e2 has length 1 |
| review-1 | items[3].feedback.byKey.*, explain | 10/25 = 0.4; normalising changes nothing here | correct | 0.36 + 0.64 = 1 |
| review-1 | items[4] key yes | line of (1,-1,0) orthogonal to the plane of (1,1,0), (0,0,1) | correct | 1 - 1 = 0; 0 |
| review-1 | items[4].options.origin.why | every pair of subspaces shares 0; orthogonal ones share nothing else | correct | l1 |
| review-1 | items[4].options.never.why | 1 + 2 = 3 fits; the normal line is the complement | correct | dimension count |
| review-1 | items[4].options.sum.why | spanning vectors are enough | correct | linearity |
| review-1 | items[4].explain | the line is the plane's orthogonal complement | correct | orthogonal and dimensions add to 3 |
| review-1 | items[5] key | (-2,1,0) spans N(A) | correct | -2 + 2; -4 + 4; rank 2 so nullity 1 |
| review-1 | items[5].options row, half, swap why | row space vector; -2 + 3 = 1; 1 - 4 = -3 | correct | arithmetic |
| review-1 | items[6] key | Q^T Q = I_2 and \|Qx\| = \|x\| true; QQ^T = I_3 and Q^-1 = Q^T false | correct | l3 |
| review-1 | items[6].options.inv.why | only a square matrix has an inverse; Q^T undoes Q from the left only | correct | left inverse |
| review-1 | items[6].explain | length preservation uses only Q^T Q = I | correct | l3 proof |
| review-1 | items[7].prose | demeaned m = (1,-1,2,-2), v = (3,1,0,-4) | correct | both sum to 0 |
| review-1 | items[7].widget.rows | coefficient 1; pure value (2,2,-2,-2) | correct | 10/10; v - m |
| review-1 | items[7].feedback.byKey.r0c1..r4c1 | v.m = 3 - 1 + 0 + 8; m.m = 10; monthly arithmetic | correct | arithmetic |
| review-1 | items[7].explain | 2 - 2 - 4 + 4 = 0 | correct | arithmetic |

## homework-1.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| homework-1 | items[0].widget.answer, accept | u.v = t^2 + 2t - 3 | correct | t.t + 1(-3) + 2t |
| homework-1 | items[0].widget.wrong.sign, dropped | t^2 + 2t + 3; t^2 + 2t | correct | sign of the middle product; middle product left out |
| homework-1 | items[0].feedback.byKey.sign, dropped, form | as named | correct | arithmetic |
| homework-1 | items[0].explain | orthogonal exactly when this is 0 | correct | definition |
| homework-1 | items[1] key | t = 1 or t = -3 | correct | (t + 3)(t - 1) |
| homework-1 | items[1].options signs, one, none why | roots of t^2 - 2t - 3; 9 - 6 - 3 = 0; 1 + 2 - 3 = 0 | correct | arithmetic |
| homework-1 | items[1].explain | checks at t = 1 and t = -3 | correct | 1 - 3 + 2; 9 - 3 - 6 |
| homework-1 | items[2].widget.rows | a = -2, b = 1 | correct | 1 - b = 0; a + 2b = 0 |
| homework-1 | items[2].feedback.byKey.*, explain | (1,-2,1) orthogonal to both, so to the plane | correct | linearity |
| homework-1 | items[3].widget.lines p1..p4 | proof N(A^T) perp C(A) | correct | (Ax)^T = x^T A^T |
| homework-1 | items[3].feedback.byKey.p2..p4 | order | correct | each line needs the previous |
| homework-1 | items[3].explain | both live in R^m with dimensions r and m - r, so orthogonal complements | correct | Strang 4.1 |
| homework-1 | items[4].widget.rows | c = -2, d = 2 | correct | size row 1 + 1 + c; market row 2 - 3 - 1 + d |
| homework-1 | items[4].feedback.byKey.r0c1, r1c1 | row arithmetic | correct | arithmetic |
| homework-1 | items[4].explain | rank 2, 4 columns: exposure-free trades form a plane | correct | 4 - 2 = 2; rows independent |
| homework-1 | items[5].prose | Q = (1/3)[[1,2,2],[2,1,-2],[2,-2,1]] is orthogonal | correct | script C13.1 |
| homework-1 | items[5].widget.rows | x = (4,-1,-1) | correct | Q^T b |
| homework-1 | items[5].feedback.byKey.r0c1..r2c1 | (0+6+6)/3; (0+3-6)/3; (0-6+3)/3 | correct | arithmetic |
| homework-1 | items[5].explain | 4q1 - q2 - q3 = (0,3,3) | correct | (0,9,9)/3 |
| homework-1 | items[6].widget.rows | c = (2,-1) | correct | Q^T b / 5 |
| homework-1 | items[6].feedback.generic, byKey.* | Q^T Q = 5I; 10/5; -5/5; 10 means the division was forgotten | correct | arithmetic |
| homework-1 | items[6].explain | Q^-1 = Q^T / 5; 2(1,2) - (-2,1) = (4,3) | correct | arithmetic |
| homework-1 | items[7].widget.rows | q2 = (1,-2,2)/3; q3 = (2,-1,-2)/3; tol 0.002 on 4 dp | correct | script C13.2; 1/3 is within 0.002 of 0.3333 |
| homework-1 | items[7].feedback.byKey.r0c1..r2c2 | a2.q1 = 3; e2 = (2,-4,4), length 6; a3.q1 = a3.q2 = 3; e3 = (2,-1,-2), length 3 | correct | script C13.2 |
| homework-1 | items[7].explain | q2.q3 = (2 + 2 - 4)/9 = 0 | correct | arithmetic |
| homework-1 | items[8].model (a) | v.m = 4, m.m = 10, beta 0.4; pure value (0.2,1.8,0.6,-2.6) | correct | script C13.3 |
| homework-1 | items[8].model (b) | r.m = 0; 1.6 + 10.4 = 12; about 13% market | correct | script C13.3 |
| homework-1 | items[8].model (c) | 4/12 = 1/3; cleaned market (5/3,-7/3,2/3,0), orthogonal to v | correct | 5/3 - 7/3 + 2/3 - 0 |
| homework-1 | items[8].model (d) | first vector untouched; order decides which factor owns the overlap; span and total fit unchanged | correct | Gram-Schmidt; same column space |
| homework-1 | items[8].model (d) | market first is the usual choice | correct | practitioner convention (Fama-French style orthogonalised factors keep the market) presented as an argued choice |
| homework-1 | items[8].rubric[0..6] | points match the model's figures | correct | as above |

## problems-1.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| problems-1 | items[0].prose | moving x1 along a1 and x2 along a2 moves the drone by Ax | correct | column picture |
| problems-1 | items[0].parts[0].widget.answer | y = (1,-1,1) | correct | 1 - c = 0; 1 + 2b + c = 0 |
| problems-1 | items[0].parts[0].widget.wrong.sign | (1,0,-1) | correct | a2 itself, a2.a2 = 2 |
| problems-1 | items[0].parts[0].widget.wrong.b-sign | (1,1,1) | correct | dot with a1 is 4 |
| problems-1 | items[0].parts[0].feedback.*, explain | y spans N(A^T), the line orthogonal to the column space | correct | 3 - 2 = 1 |
| problems-1 | items[0].parts[1].widget.answer | h = 2 | correct | 4 - 6 + h = 0 |
| problems-1 | items[0].parts[1].widget.wrong.sign | -2 | correct | at -2 the dot product is -4, as the line says |
| problems-1 | items[0].parts[1].widget.wrong.added | 10 | correct | 4 + 6 |
| problems-1 | items[0].parts[1].widget.wrong.added-solved | -10 | correct | 4 + 6 + h = 0 |
| problems-1 | items[0].parts[1].feedback.byKey.*, explain | reachable iff in C(A) iff y.b = 0 | correct | C(A) is the complement of N(A^T) |
| problems-1 | items[0].parts[2].widget.answer | (3,1) | correct | 18/6; 2/2 (a1.a2 = 0) |
| problems-1 | items[0].parts[2].widget.wrong.no-divide | (18,2) | correct | raw dot products |
| problems-1 | items[0].parts[2].widget.wrong.sign-x2 | (3,3) | correct | a2.b taken as 4 + 2 = 6 |
| problems-1 | items[0].parts[2].feedback.*, explain | 3(1,2,1) + (1,0,-1) = (4,6,2); dotting kills the other term | correct | orthogonal basis expansion |
| problems-1 | items[0].parts[3].widget.answer, accept | (3.5,-0.5,1) | correct | 21/6; -1/2; 3/3 (script C14.1) |
| problems-1 | items[0].parts[3].widget.wrong.kept-plan | (3,1,1) | correct | old plan plus x3 = 1 |
| problems-1 | items[0].parts[3].widget.wrong.no-divide-y | (3.5,-0.5,3) | correct | a3.b = 3 undivided |
| problems-1 | items[0].parts[3].widget.wrong.no-divide | (21,-1,3) | correct | raw dot products |
| problems-1 | items[0].parts[3].widget.wrong.sign | (3.5,0.5,1) | correct | sign of a2.b |
| problems-1 | items[0].parts[3].feedback.byKey.kept-plan | (0,0,3) is not along a3 alone, so x1, x2 change | correct | (0,0,3) = 0.5a1 - 1.5a2 + a3 |
| problems-1 | items[0].parts[3].feedback.byKey.sign | a2.(4,6,5) = -1; half a unit backwards | correct | arithmetic |
| problems-1 | items[0].parts[3].explain | the extra (0,0,3) needs (0.5,-1.5,1); totals agree | correct | script C14.1 |
| problems-1 | items[1].prose | station i sends x_i times its code; receiver hears the sum | correct | setup; codes mutually orthogonal |
| problems-1 | items[1].parts[0].widget.answer | c4 = (1,-1,-1,1) | correct | three zero dot products |
| problems-1 | items[1].parts[0].widget.wrong.c2-itself, flipped | (1,-1,1,-1); (-1,1,1,-1) | correct | c2.c2 = 4; negative of the key |
| problems-1 | items[1].parts[0].explain | three independent codes span a 3-space; complement a line; first entry 1 picks one vector | correct | 4 - 3 = 1 |
| problems-1 | items[1].parts[1].widget.answer | 2 | correct | 8/4 |
| problems-1 | items[1].parts[1].widget.wrong.no-divide, by-length | 8; 4 | correct | r.c4; 8/2 |
| problems-1 | items[1].parts[1].feedback.*, explain | dotting kills the other three terms | correct | orthogonality |
| problems-1 | items[1].parts[2].widget.answer | (3,1,-1,2) | correct | dot products 12, 4, -4, 8 over 4 (script C14.2) |
| problems-1 | items[1].parts[2].widget.wrong.no-divide, by-length, sign | (12,4,-4,8); (6,2,-2,4); (3,1,1,2) | correct | as named |
| problems-1 | items[1].parts[2].feedback.byKey.by-length | dividing by \|c_i\| gives coordinates on the unit codes c_i/2 | correct | r = sum (r.u_i) u_i |
| problems-1 | items[1].parts[2].explain | 3c1 + c2 - c3 + 2c4 = (5,-1,3,5) | correct | script C14.2 |
| problems-1 | items[1].parts[3].widget.answer | power rises by 60 | correct | 4(30) - 4(15); new r = (8,-4,6,2), 120 |
| problems-1 | items[1].parts[3].widget.wrong.cross-term | 36 | correct | \|3c2\|^2 |
| problems-1 | items[1].parts[3].widget.wrong.no-four | 15 | correct | 16 - 1 |
| problems-1 | items[1].parts[3].feedback.byKey.cross-term | the change is not orthogonal to the old r, which already holds c2 | correct | cross term 2(3)(1)(4) = 24; 36 + 24 = 60 |
| problems-1 | items[1].parts[3].explain | \|sum x_i c_i\|^2 = sum x_i^2 \|c_i\|^2 for orthogonal codes | correct | Pythagoras |
| problems-1 | items[2].prose | each Gram-Schmidt step slides an edge along earlier ones and keeps the volume, so volume = \|a1\|\|e2\|\|e3\| | correct | shear has determinant 1; \|det A\| = product of diag R; det = 27 (script C14.3) |
| problems-1 | items[2].parts[0].widget.answer | e2 = (2,-2,-1) | correct | 18/9 = 2 |
| problems-1 | items[2].parts[0].widget.wrong.length-not-squared | (-6,-6,-9) | correct | a2 - 6a1 |
| problems-1 | items[2].parts[0].widget.wrong.added | (10,2,7) | correct | a2 + 2a1 |
| problems-1 | items[2].parts[0].widget.wrong.normalised | (2/3,-2/3,-1/3) | correct | e2/3 |
| problems-1 | items[2].parts[0].feedback.*, explain | 4 - 2 - 2 = 0 | correct | arithmetic |
| problems-1 | items[2].parts[1].widget.answer | area 9 | correct | \|a1 x a2\| = 9 (script C14.3) |
| problems-1 | items[2].parts[1].widget.wrong.slanted, triangle | 20.12; 4.5 | correct | 3 sqrt 45; half |
| problems-1 | items[2].parts[1].feedback.*, explain | sliding a2 along a1 turns the face into a rectangle of equal area | correct | shear |
| problems-1 | items[2].parts[2].widget.answer | e3 = (1,2,-2) | correct | a3 - a1 - e2 |
| problems-1 | items[2].parts[2].widget.wrong.originals | (-0.6,0,-4.8) | correct | a3 - a1 - 0.6a2 (27/45) |
| problems-1 | items[2].parts[2].widget.wrong.unit-skipped | (-15,18,6) | correct | a3 - a1 - 9e2 |
| problems-1 | items[2].parts[2].widget.wrong.normalised | (1/3,2/3,-2/3) | correct | e3/3 |
| problems-1 | items[2].parts[2].feedback.*, explain | 2 + 2 - 4 = 0 and 2 - 4 + 2 = 0 | correct | arithmetic |
| problems-1 | items[2].parts[3].widget.answer | volume 27 | correct | det = 27 |
| problems-1 | items[2].parts[3].widget.wrong.no-straightening | 104.57 | correct | 3 sqrt 45 sqrt 27 |
| problems-1 | items[2].parts[3].widget.wrong.squared | 81 | correct | 9 x 9 |
| problems-1 | items[2].parts[3].widget.wrong.carried | 43.54 | correct | 9 x \|(-0.6,0,-4.8)\| = 9 x 4.837 |
| problems-1 | items[2].parts[3].feedback.*, explain | base area times height | correct | as above |
| problems-1 | items[3].prose | lift rule and roll rule are Ax = 0; safe changes form N(A) | correct | definition |
| problems-1 | items[3].parts[0].widget.answer | s2 = (-2,1,0,1) | correct | roll x2 = 1; lift x1 = -2 |
| problems-1 | items[3].parts[0].widget.wrong.roll-sign, lift-short, no-minus | (0,-1,0,1); (-1,1,0,1); (2,1,0,1) | correct | as named; totals 1 and 4 as the lines say |
| problems-1 | items[3].parts[0].explain | N(A) has dimension 2; s1, s2 span it | correct | rank 2; s1, s2 independent |
| problems-1 | items[3].parts[1].widget.answer | e2 = (-1,1,-1,1) | correct | s2 - s1 |
| problems-1 | items[3].parts[1].widget.wrong.no-divide, added, carried, normalised | (0,1,-2,1); (-3,1,1,1); (0,-1,0,1); half of e2 | correct | s2 - 2s1; s2 + s1; part-1 slip is already orthogonal to s1; e2/2 |
| problems-1 | items[3].parts[1].feedback.*, explain | e2 is still safe and orthogonal to s1 | correct | N(A) is a subspace; 1 - 1 = 0 |
| problems-1 | items[3].parts[2].question | the two rows, s1 and e2 are four orthogonal vectors in R^4 | correct | script C14.4 (Gram matrix diagonal) |
| problems-1 | items[3].parts[2].widget.answer | coefficient -2 | correct | -8/4 |
| problems-1 | items[3].parts[2].widget.wrong.no-divide, by-length, no-sign | -8; -4; 2 | correct | as named |
| problems-1 | items[3].parts[2].explain | rows are orthogonal to s1 and e2 because the row space is orthogonal to N(A) | correct | l2 |
| problems-1 | items[3].parts[3].widget.answer | safe change (3,-2,1,-2) | correct | -s1 - 2e2 |
| problems-1 | items[3].parts[3].widget.wrong.row-part | (1,2,1,0) | correct | d minus the safe part; (1,1,1,1) + (0,1,0,-1) |
| problems-1 | items[3].parts[3].widget.wrong.e2-only | (2,-2,2,-2) | correct | -2e2 |
| problems-1 | items[3].parts[3].widget.wrong.used-s2 | (13/3,-5/3,-1,-5/3) | correct | -s1 - (10/6)s2 (script C14.4) |
| problems-1 | items[3].parts[3].feedback.*, explain | 3 - 2 + 1 - 2 = 0; x2 - x4 = 0; the rest lies in the row space | correct | arithmetic |

## review-2.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| review-2 | items[0].widget.rows | p = (1,2,2), e = (2,1,-2) | correct | 9/9 = 1 |
| review-2 | items[0].feedback.byKey.r0c1 | divide by 9, not by \|a\| = 3 | correct | arithmetic |
| review-2 | items[0].feedback.byKey.r1c3, explain | 0 - 2 = -2; e.a = 2 + 2 - 4 = 0 | correct | arithmetic |
| review-2 | items[1].prose | "ignore average returns" | correct | convention stated |
| review-2 | items[1].widget.answer, accept | beta 0.75 = 4.5/6 | correct | script C15.1 |
| review-2 | items[1].widget.wrong.nodiv, swap, len | 4.5; 1.2; 1.8371 | correct | m.s; 4.5/3.75; 4.5/sqrt 6 |
| review-2 | items[1].feedback.byKey.*, explain | s.s = 3.75; s - 0.75m = (0,0.25,0.25,0.5), perpendicular to m | correct | -0.25 + 0.25 |
| review-2 | items[2].widget.rows | P = (1/5)[[1,2],[2,4]] | correct | aa^T / 5 |
| review-2 | items[2].feedback.byKey.r0c1, r1c2 | divide by 5, not sqrt 5; 4/5 | correct | arithmetic |
| review-2 | items[2].explain | P(1,2) = (1,2); P(2,-1) = 0 | correct | arithmetic |
| review-2 | items[3] key | P^2 = P, P^T = P, (I - P)^2 = I - P true | correct | l6 |
| review-2 | items[3].options.inv.why | P kills the perpendicular vectors, so no inverse | correct | 4 by 2: N(P) has dimension 2 |
| review-2 | items[3].options.eye.why | cancelling needs A^-1; a 4 by 2 matrix has none | correct | l6 |
| review-2 | items[3].feedback, explain | (I - P)^2 = I - 2P + P^2 | correct | algebra |
| review-2 | items[4] key | p in C(A) and A^T(b - p) = 0 confirms the projection | correct | l7: these two facts characterise p |
| review-2 | items[4].options.bp.why | b.p = 6 | correct | 6 + 0 + 0 |
| review-2 | items[4].options.short.why | every point nearer the origin than b passes | correct | not specific to p |
| review-2 | items[4].options.eb.why | (1,1,-1).(3,0,0) = 3 | correct | arithmetic |
| review-2 | items[4].feedback.correct, explain | p = 2(1,0,1) - (0,1,1); A^T e = (1 - 1, 1 - 1) | correct | arithmetic |
| review-2 | items[5].widget.answer, accept | e.b = 3 = \|e\|^2 | correct | 1 + 1 + 1 |
| review-2 | items[5].widget.wrong.zero, neg | 0; -3 | correct | as named |
| review-2 | items[5].explain | zero only when b is already in the space | correct | e.b = \|e\|^2 |
| review-2 | items[6].widget.rows | R = [[5,6.2],[0,3.4]] | correct | script C15.2 |
| review-2 | items[6].feedback.byKey.r1c1, r1c2 | zero below; leftover (-2.72,2.04), length 3.4 | correct | sqrt(7.3984 + 4.1616) |
| review-2 | items[6].explain | q2 = (-0.8,0.6) | correct | leftover / 3.4 |
| review-2 | items[7].widget.rows | x-hat = (7,-1) | correct | 5 x2 = -5; 2 x1 - 4 = 10 |
| review-2 | items[7].feedback.byKey.r0c1 | 7, not 5 | correct | 10/2 ignores x2 |
| review-2 | items[8] key | forming A^T A squares the condition number | correct | l8 |
| review-2 | items[8].options.diff.why | same x-hat in exact arithmetic | correct | both solve the normal equations |
| review-2 | items[8].options.fast.why | QR costs about twice as much as forming A^T A | correct | Householder 2mn^2 - (2/3)n^3 against mn^2 + n^3/3 flops (Golub and Van Loan, 5.3) |
| review-2 | items[8].options.inv.why | invertible with independent columns, just badly conditioned | correct | l10 |
| review-2 | items[8].feedback.correct | R has the condition number of A | correct | Q has orthonormal columns |
| review-2 | items[8].explain | A^T A has kappa squared, so twice as many digits at risk | correct | log10 of a square |

## homework-2.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| homework-2 | items[0].widget.rows | p = (4,-2,4), e = (-1,2,2), distance 3 | correct | 18/9 = 2 |
| homework-2 | items[0].feedback.byKey.r0c1, r2c1, explain | e.a = -2 - 2 + 4 = 0; sqrt(1 + 4 + 4) | correct | arithmetic |
| homework-2 | items[1].widget.answer, accept | k/(1 + k^2) | correct | aa^T / a^T a |
| homework-2 | items[1].widget.wrong.nodiv, len | k; k/sqrt(1 + k^2) | correct | as named |
| homework-2 | items[1].explain | 1/2 at k = 1; tends to 0 as k grows, the line turning to the y-axis | correct | limit; P tends to [[0,0],[0,1]] |
| homework-2 | items[2].prose | A^T A = [[2,1],[1,2]], inverse (1/3)[[2,-1],[-1,2]] | correct | det 3 |
| homework-2 | items[2].widget.rows | x-hat = (1,1), p = (1,1,2) | correct | script C15.3 |
| homework-2 | items[2].feedback.byKey.*, explain | A^T b = (3,3); e = (-1,-1,1), A^T e = 0 | correct | arithmetic |
| homework-2 | items[3].widget.lines s1..s5 | proofs of P^2 = P and P^T = P | correct | (A^T A)^-1 is symmetric as A^T A is |
| homework-2 | items[3].feedback, explain | (XYZ)^T = Z^T Y^T X^T | correct | transpose rule |
| homework-2 | items[4].prose | "ignore average returns"; hedge by shorting beta units | correct | convention stated |
| homework-2 | items[4].widget.rows | beta 1.25; hedged day 2 -0.25, day 3 0.5 | correct | 7.5/6 |
| homework-2 | items[4].feedback.*, explain | hedged (0,-0.25,0.5,-0.25), perpendicular to m | correct | 0.25 - 0.25 |
| homework-2 | items[5].widget.rows | R = [[3,6],[0,3]]; Q^T b = (6,6); x-hat = (-2,2) | correct | script C15.4 |
| homework-2 | items[5].feedback.generic, byKey.r0c2..r3c1 | q1 = (2,2,1)/3; q2 = (-1,2,-2)/3; back substitution | correct | script C15.4 |
| homework-2 | items[5].explain | p = (2,8,-2), e = (-2,1,2), perpendicular to both columns | correct | -4 + 2 + 2; -6 + 6 |
| homework-2 | items[6].prose | condition number about 2,449 | correct | script C15.5: 2449.49 |
| homework-2 | items[6].widget.answer, accept | about 6,000,000 within 5% | correct | 2449^2 = 5,997,601 |
| homework-2 | items[6].widget.wrong.same, double, root | 2449; 4898; 49.5 | correct | bands disjoint from the key's |
| homework-2 | items[6].explain | double precision has about 16 digits; normal equations lose about 7, QR about 3.4 | correct | log10(6e6) = 6.78; log10(2449) = 3.39 |
| homework-2 | items[7] key, why lines, explain | square invertible A gives P = I | correct | l6 |
| homework-2 | items[8].model (a) | A^T A = [[4,2],[2,6]]; A^T y = (4,8); beta 1.2, alpha 0.4 | correct | script C15.6 |
| homework-2 | items[8].model (b) | fitted (-0.8,0.4,1.6,2.8); e = (-0.2,0.6,-0.6,0.2); A^T e = 0; sum of squares 0.8 | correct | script C15.6 |
| homework-2 | items[8].model (b) | residuals sum to zero (intercept column) and are uncorrelated with the market (market column) | correct | both hold, so the covariance is zero |
| homework-2 | items[8].model (c) | Pythagoras proof; a = 0, b = 1.5 gives 1.5 = 0.8 + 0.7 | correct | script C15.6 |
| homework-2 | items[8].model (d) | forming A^T A squares the condition number; R keeps it; QR loses about half as many digits | correct | l8 |
| homework-2 | items[8].rubric[0..6] | points match the model | correct | as above |
| homework-2 | items[9].prose | neutral signal has F^T times it equal to 0; raise ValueError when columns are dependent, exactly or to within rounding; highly correlated factors are still independent | correct | definition of orthogonal projection; numerical rank |
| homework-2 | items[9].widget.solution | matrix_rank check, reduced QR, P = QQ^T | correct | passes 14 tests |
| homework-2 | items[9].widget.tests[0..13] | expected outputs | correct | recomputed with lstsq and by hand (script C15.7); T13 and T14 neutral (1,-1,-1,1) |
| homework-2 | items[9].widget.how | 14 hidden tests on nine factor sets, isclose within 1e-9 | correct | 14 tests; nine distinct F |
| homework-2 | items[9].widget.mutants[0..5] | first fail tests 1, 1, 1, 2, 3, 14 | correct | grade-all --code |
| homework-2 | items[9].feedback.generic | on the example the neutral signal is each score minus its sector's mean | correct | C(F) is spanned by the two sector indicators |
| homework-2 | items[9].feedback.byKey.test-1 | neutral is s minus fitted; (F^T F)^-1 in the middle | correct | own program (fitted - s) first fails test 1 |
| homework-2 | items[9].feedback.byKey.test-2 | fitted is Ps, length n, not the factor weights | correct | own program first fails test 2 |
| homework-2 | items[9].feedback.byKey.test-3 | P is 1/2 in each sector block; Q @ Q.T not Q.T @ Q | correct | own program first fails test 3 |
| homework-2 | items[9].feedback.byKey.test-4 | every factor counts at once | correct | own program (first two factors only) first fails test 4 |
| homework-2 | items[9].feedback.byKey.test-5 | fitted should be (4,3,3.5,1.5,0.5,2.5) | correct | own program first fails test 5; values from script C15.7 |
| homework-2 | items[9].feedback.byKey.test-6 | F^T times the neutral signal is not 0 | correct | true as stated; reached only by a neutral signal within 1e-9 of right but not exact (own program) |
| homework-2 | items[9].feedback.byKey.test-7 | "build it from all three columns of F, not only the first two" | wrong | a P built from the first two columns is 6 by 6, symmetric and idempotent, so it passes test 7; own program with that mistake first fails test 8. Finding 8 |
| homework-2 | items[9].feedback.byKey.test-8 | three independent factors on three stocks give P = I, neutral 0; a transpose may be missing | correct | own program (Q @ Q in the square case) first fails test 8 |
| homework-2 | items[9].feedback.byKey.test-9 | ones beside one flag per sector is dependent | correct | flags sum to the ones; own programs with no rank check first fail test 9 |
| homework-2 | items[9].feedback.byKey.test-10 | third factor is the second as a decimal; a determinant test for exactly 0 misses it, matrix_rank does not | correct | own program (det == 0) first fails test 10 |
| homework-2 | items[9].feedback.byKey.test-11 | three factors on two stocks cannot be independent | correct | rank at most 2; own program first fails test 11 |
| homework-2 | items[9].feedback.byKey.test-12 | ones alone: score minus the average score, 0.1 | correct | mean of s is 0.1 |
| homework-2 | items[9].feedback.byKey.test-13 | nearly parallel but independent; neutral (1,-1,-1,1) | correct | own programs first fail test 13 |
| homework-2 | items[9].feedback.byKey.test-14 | correlation above 0.9999, still independent | correct | correlation 0.99998 (script C15.7) |
| homework-2 | items[9].feedback.byKey.error | "your code stopped with an error. Check that F and s become float arrays and that you return a tuple of three" | wrong | both named mistakes load and fail test 1 (own runs); this line shows only when the code fails to load. Finding 6 |
| homework-2 | items[9].explain | P = F (F^T F)^-1 F^T = QQ^T with independent columns; (I - P)s is perpendicular to every column; matrix_rank flags dependence even after rounding | correct | l6, l8; SVD-based rank with tolerance |

## problems-2.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| problems-2 | items[0].prose | grey part is the projection onto the line of (1,1,1); colour part is (I - P)b | correct | definition used by the item |
| problems-2 | items[0].parts[0].widget.answer | (140,140,140) | correct | 420/3 |
| problems-2 | items[0].parts[0].widget.wrong.no-divide | (420,420,420) | correct | gg^T b |
| problems-2 | items[0].parts[0].explain | every entry of P is 1/3, so Pb is the mean | correct | gg^T / 3 |
| problems-2 | items[0].parts[1].widget.answer | (60,0,-60) | correct | b - Pb |
| problems-2 | items[0].parts[1].widget.wrong.reversed, carried | (-60,0,60); (-220,-280,-340) | correct | Pb - b; b - (420,420,420) |
| problems-2 | items[0].parts[1].explain | orthogonal to the grey line: 60 + 0 - 60 = 0 | correct | arithmetic |
| problems-2 | items[0].parts[2].widget.answer | Fb = (170,140,110) | correct | 140 + half of (60,0,-60) |
| problems-2 | items[0].parts[2].widget.wrong.halved-all, grey-halved | (100,70,40); (130,70,10) | correct | b/2; (70,70,70) + (60,0,-60) |
| problems-2 | items[0].parts[3].widget.answer | F(Fb) = (155,140,125) | correct | 140 + (15,0,-15) |
| problems-2 | items[0].parts[3].widget.wrong.projection, halved-twice-all | (170,140,110); (85,70,55) | correct | F taken as idempotent; Fb/2 |
| problems-2 | items[0].parts[3].feedback.byKey.projection | F is not a projection: the second pass halves the colour part again | correct | F^2 differs from F |
| problems-2 | items[0].parts[3].explain | P^2 = P and P(I - P) = 0 give F^2 = P + (1/4)(I - P) | correct | algebra (script C16.1) |
| problems-2 | items[1].parts[0].widget.answer | x-hat = 1.4 | correct | 35/25 |
| problems-2 | items[1].parts[0].widget.wrong.no-divide, by-length | 35; 7 | correct | a.b; 35/5 |
| problems-2 | items[1].parts[1].widget.answer, accept | e = (-3.6,4.8) | correct | (2,9) - (5.6,4.2) |
| problems-2 | items[1].parts[1].widget.wrong.p-not-e, added, carried, sign | (5.6,4.2); (7.6,13.2); (-26,-12); (3.6,4.8) | correct | p; b + p; b - 7a; sign of entry 1 |
| problems-2 | items[1].parts[1].explain | e.a = -14.4 + 14.4 = 0 | correct | arithmetic |
| problems-2 | items[1].parts[2].widget.answer | 6 km | correct | sqrt(12.96 + 23.04) |
| problems-2 | items[1].parts[2].widget.wrong.along, to-origin, squared | 7; 9.22; 36 | correct | \|p\| = 1.4 x 5; sqrt 85; \|e\|^2 |
| problems-2 | items[1].parts[2].explain | the perpendicular is the shortest route to the line | correct | l5, l7 |
| problems-2 | items[1].parts[3].question | J = (8,6) is on the line | correct | 2a |
| problems-2 | items[1].parts[3].widget.answer | 0.7082 km longer (tol 0.005, 2 dp asked) | correct | sqrt 45 - 6; 0.71 is inside the band |
| problems-2 | items[1].parts[3].widget.wrong.added, total, squares | 3; 6.708; 9 | correct | 9 - 6; sqrt 45; 45 - 36 |
| problems-2 | items[1].parts[3].feedback.*, explain | right angle at p; \|b - J\|^2 = 36 + 9 | correct | b - J = (-6,3), squared length 45 |
| problems-2 | items[2].prose | project onto the plane's normal line and subtract, instead of A (A^T A)^-1 A^T | correct | P_plane = I - P_n for complements in R^3 |
| problems-2 | items[2].parts[0].widget.answer | n = (-2,-1,1) | correct | n1 + 2 = 0; n2 + 1 = 0 |
| problems-2 | items[2].parts[0].widget.wrong.sign, one-edge | (-2,1,1); (-2,0,1) | correct | dot with a2 is 2; orthogonal to a1 only |
| problems-2 | items[2].parts[1].widget.answer, accept | e = (-4,-2,2) | correct | 12/6 = 2 |
| problems-2 | items[2].parts[1].widget.wrong.no-divide, carried | (-24,-12,12); (-14/3,7/3,7/3) | correct | 12n; projection onto (-2,1,1): 14/6 |
| problems-2 | items[2].parts[2].widget.answer | p = (2,3,7) | correct | b - e |
| problems-2 | items[2].parts[2].widget.wrong.added, carried | (-6,-1,11); (22,13,-3) | correct | b + e; b - 12n |
| problems-2 | items[2].parts[2].explain | plane and normal line are orthogonal complements, so projecting onto the plane is I - P_n | correct | l6 |
| problems-2 | items[2].parts[3].widget.answer | (2,3) | correct | entries 1 and 2; 4 + 3 = 7 |
| problems-2 | items[2].parts[3].widget.wrong.straight-down, carried | (-2,1); (-6,-1) | correct | (x,y) of b; reading of the part-3 slip |
| problems-2 | items[2].parts[3].feedback.byKey.carried | (-6,-1,11) is not in the plane: 2(-6) + (-1) = -13 | correct | arithmetic |
| problems-2 | items[2].parts[3].explain | A^T b = (16,10); 5x1 + 2x2 = 16, 2x1 + 2x2 = 10 gives (2,3) | correct | script C16.2 |
| problems-2 | items[3].parts[0].widget.answer | r12 = 7 | correct | 49/7 |
| problems-2 | items[3].parts[0].widget.wrong.no-unit, coefficient | 49; 1 | correct | a1.a2; 49/49 |
| problems-2 | items[3].parts[1].widget.answer, accept | q2 = (6,2,-3)/7 | correct | a2 - (2,3,6), length 7 |
| problems-2 | items[3].parts[1].widget.wrong.not-normalised, used-a1 | (6,2,-3); (-6,-16,-39) | correct | v; a2 - 7a1 |
| problems-2 | items[3].parts[1].explain | leftover length 7 is r22 | correct | Gram-Schmidt |
| problems-2 | items[3].parts[2].widget.answer | Q^T b = (21,7) | correct | 147/7; 49/7 |
| problems-2 | items[3].parts[2].widget.wrong.a-not-q, used-a2 | (147,196); (21,28) | correct | a1.b, a2.b; 196/7 |
| problems-2 | items[3].parts[2].explain | coordinates of the projection in the basis q1, q2 | correct | l3 |
| problems-2 | items[3].parts[3].widget.answer | x-hat = (2,1) | correct | back substitution |
| problems-2 | items[3].parts[3].widget.wrong.top-down, transposed | (3,1); (3,-2) | correct | drops 7 x2; solves R^T x = (21,7) |
| problems-2 | items[3].parts[4].widget.answer | miss 7 | correct | e = (-3,6,-2) |
| problems-2 | items[3].parts[4].widget.wrong.squared, carried, lengths | 49; 9.9; 1.08 | correct | \|e\|^2; sqrt 98 for mix (3,1); sqrt 539 - sqrt 490 |
| problems-2 | items[3].parts[4].feedback.*, explain | e perpendicular to both dyes; 539 = 490 + 49 | correct | script C16.3 |

## review-3.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| review-3 | items[0] key | x = 1, 2, 4: (3,5,9) is reachable | correct | C = 1, D = 2 |
| review-3 | items[0].options.equal.why | gaps must be D and 2D | correct | x gaps 1 and 2 |
| review-3 | items[0].options.first-two.why | D = 2, C = 0 gives a third height of 8 | correct | 0 + 4(2) |
| review-3 | items[0].options.falls.why | gaps -2 and -1 are not D and 2D | correct | arithmetic |
| review-3 | items[0].explain | height gaps in the ratio of the x gaps | correct | linear model |
| review-3 | items[1].widget.answer, accept | 16 | correct | residuals 0, 0, 4 |
| review-3 | items[1].widget.wrong.unsquared, two | 4; 0 | correct | as named |
| review-3 | items[1].explain | least squares line 4/3 + x pays 8/3 | correct | script C17.1 |
| review-3 | items[2].widget.rows | A^T A = [[3,7],[7,21]]; A^T b = (12,36) | correct | script C17.1 |
| review-3 | items[2].explain | 1 + 4 + 16; 2 + 6 + 28 | correct | arithmetic |
| review-3 | items[3].widget.answer, accept | C-hat = 0.5 | correct | D-hat = 1; (10 - 8)/4 |
| review-3 | items[3].widget.wrong.d, row-one | 1; 2.5 | correct | D-hat; 10/4 |
| review-3 | items[4] key, why lines, explain | A A^T (5 by 5, rank 2) is singular; A^T A invertible | correct | rank |
| review-3 | items[5].widget.answer, accept | slope 0.6 | correct | 6/10 |
| review-3 | items[5].widget.wrong.swap, ends | 1; 0.75 | correct | 6/6; 3/4 |
| review-3 | items[5].explain | cross-products 4, 0, 0, 0, 2; alpha-hat 2.2 | correct | 4 - 1.8 |
| review-3 | items[6].widget.answer, accept | R^2 = 0.6 | correct | 1 - 2.4/6 |
| review-3 | items[6].widget.wrong.unexplained, sse | 0.4; 2.4 | correct | as named |
| review-3 | items[6].explain | fitted 2.8, 3.4, 4, 4.6, 5.2; residuals -0.8, 0.6, 1, -0.6, -0.2 | correct | script C17.2 |
| review-3 | items[7].prose | np.cov divides by n - 1; np.var by n by default | correct | NumPy defaults |
| review-3 | items[7].widget.answer, accept | beta 1.08 | correct | 0.54 / (0.45 x 10/9) |
| review-3 | items[7].widget.wrong.mixed | 1.2 | correct | 0.54/0.45 |
| review-3 | items[7].widget.wrong.both-n | 0.972 | correct | covariance over n (0.486) over variance over n - 1 (0.5), as the line names |
| review-3 | items[7].feedback.byKey.both-n | match the divisors: 0.486/0.45 = 1.08 | correct | arithmetic |
| review-3 | items[7].explain | or use np.var(rm, ddof=1) | correct | NumPy API |

## homework-3.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| homework-3 | items[0].widget.rows | A^T A = [[4,2],[2,6]]; A^T b = (10,11) | correct | script C17.3 |
| homework-3 | items[0].explain | sum x = 2, sum x^2 = 6, sum y = 10, sum xy = -1 + 0 + 2 + 10 | correct | arithmetic |
| homework-3 | items[1].widget.answer, accept | prediction 5.5 at x = 3 | correct | C-hat 1.9, D-hat 1.2 |
| homework-3 | items[1].widget.wrong.slope, two-points | 1.2; 8 | correct | D-hat; 5 + 3 through the last two points |
| homework-3 | items[1].explain | determinant 20; Cramer's rule values | correct | (60 - 22)/20; (44 - 20)/20 |
| homework-3 | items[2].widget.lines o1..o5 | proof that x-hat minimises \|b - Ax\|^2; equality needs x = x-hat with independent columns | correct | l7; hypothesis stated |
| homework-3 | items[2].feedback, explain | cross term vanishes as e is perpendicular to C(A) | correct | A^T e = 0 |
| homework-3 | items[3].prose | the normal equations do not change; A gains a column per factor | correct | multiple regression |
| homework-3 | items[3].widget.solution, tests[0..6], how | expected [0.128826,1.275483], [0.1,1.2], [0.1,1.2,-0.5], [0.107429,1.407515,-0.522691], [0.115774,0.528979,-0.404135], swapped order, length 3; 7 tests | correct | script C17.4 (lstsq) |
| homework-3 | items[3].feedback.generic | with the market alone the answer matches fit | correct | test 1 |
| homework-3 | items[3].feedback.byKey.test-1 | start A with a column of ones | correct | own program (no ones column) first fails test 1 |
| homework-3 | items[3].feedback.byKey.test-3 | data is exactly 0.1 + 1.2 f1 - 0.5 f2; every factor needs its own column | correct | own programs (first factor only; one fit per factor) first fail test 3 |
| homework-3 | items[3].feedback.byKey.error | "your code stopped with an error. Build A with np.column_stack ..." | wrong | a wrong A loads and fails a numbered test; this line shows only on a load failure. Finding 6 |
| homework-3 | items[3].explain | adding the size factor moves the market beta from 1.275 to 1.408 because the factors overlap | correct | script C17.4; rm and smb have non-zero sample correlation |
| homework-3 | items[4] key, why lines, explain | sum e = 0 and sum x e = 0; least squares balances sums, not counts | correct | rows of A^T e = 0 |
| homework-3 | items[5].widget.answer, accept | R^2 = 0.8 | correct | 1 - 1.8/9 |
| homework-3 | items[5].widget.wrong.unexplained, sse | 0.2; 1.8 | correct | as named |
| homework-3 | items[5].explain | fitted 0.7, 1.9, 3.1, 4.3; residuals 0.3, 0.1, -1.1, 0.7; total 9 | correct | script C17.3 |
| homework-3 | items[6] key | per cent and decimal copies of one return make A^T A singular | correct | columns dependent |
| homework-3 | items[6].options.same.why | the split is arbitrary: infinitely many pairs give the same fit | correct | N(A) is a line |
| homework-3 | items[6].options.better.why | the third column adds no direction | correct | same column space |
| homework-3 | items[7].model (a) | first two days give alpha -0.5, beta 0.3, predicting -0.2 on day 3, not 1.3 | correct | arithmetic |
| homework-3 | items[7].model (b) | A^T A = [[5,5],[5,15]]; A^T b = (6.5,18.5) | correct | script C17.5 |
| homework-3 | items[7].model (c) | beta-hat 1.2, alpha-hat 0.1 | correct | script C17.5 |
| homework-3 | items[7].model (d) | fitted -1.1, 0.1, 1.3, 2.5, 3.7; e = (0.3,-0.6,0,0.6,-0.3); A^T e = 0 | correct | script C17.5 |
| homework-3 | items[7].model (e) | R^2 = 1 - 0.9/15.3 = 0.941 | correct | script C17.5 |
| homework-3 | items[7].model (f) | no-intercept beta 18.5/15 = 1.233 | correct | arithmetic |
| homework-3 | items[7].model (f) | the hedge uses the slope with the intercept free, 1.2: short 1.2m of futures per 1m of stock | correct | minimum-variance hedge ratio is Cov/Var (Hull, ch. 3.4) |
| homework-3 | items[7].model (f) | five days is noisy; in practice use far more data | correct | sampling error of a slope from n = 5 |
| homework-3 | items[7].rubric[0..5] | points match the model | correct | as above |
| homework-3 | items[8].prompt | scenario P&L vectors; selling x1, x2 contracts leaves b - Ax | correct | signs consistent: both futures lose when rates rise; in the steepener the 2-year gains and the 10-year loses |
| homework-3 | items[8].model setting | independent columns mean Az = 0 only for z = 0; no column is 0 | correct | definition |
| homework-3 | items[8].model (a) if | perpendicular error makes every other point of C(A) strictly further | correct | Pythagoras; equality only at q = p |
| homework-3 | items[8].model (a) only if | a column with c = a_j.e non-zero gives a closer point p + t a_j, t = c/\|a_j\|^2 | correct | \|e - t a_j\|^2 = \|e\|^2 - c^2/\|a_j\|^2 |
| homework-3 | items[8].model (b) | entry j of A^T e is a_j.e; normal equations; every step reversible | correct | algebra |
| homework-3 | items[8].model (c) | A^T A z = 0 gives \|Az\|^2 = 0, so z = 0; a square matrix with trivial nullspace is invertible; existence and uniqueness follow | correct | Strang 4.3 |
| homework-3 | items[8].model (d) | dot products 4, 2, 50, 14, 154; hedge (2,3); p = (-14,14,-7,7); e = (1,1,0,0); 492 falls to 2 | correct | script C17.6 |
| homework-3 | items[8].model (d) | a gain in both parallel moves is perpendicular to both futures; it is the book's convexity | correct | each future is antisymmetric across the two parallel scenarios; a P&L positive for both up and down moves is second order (Hull, ch. 4 convexity) |
| homework-3 | items[8].model optional | a3 = a1 + a2 leaves C(A), p and e unchanged; A^T A singular with z = (1,1,-1); hedges (2 - t, 3 - t, t) | correct | script C17.6 |
| homework-3 | items[8].rubric[0..4] | required parts and figures match the model | correct | as above |

## problems-3.json

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| problems-3 | items[0].parts[0].widget.answer | centred cross sum 59 | correct | 24 + 5 + 0 + 6 + 24 |
| problems-3 | items[0].parts[0].widget.wrong.uncentred, sxx | 7059; 10 | correct | sum xy; sum (x - xbar)^2 (script C18.1) |
| problems-3 | items[0].parts[0].feedback.*, explain | means 10 and 140; deviations -12, -5, -1, 6, 12 | correct | 700/5 |
| problems-3 | items[0].parts[1].widget.answer | slope 5.9 | correct | 59/10 |
| problems-3 | items[0].parts[1].widget.wrong.over-n, upside-down | 11.8; 0.1695 | correct | 59/5; 10/59 |
| problems-3 | items[0].parts[2].widget.answer | intercept 81 | correct | 140 - 59 |
| problems-3 | items[0].parts[2].widget.wrong.sign, no-xbar | 199; 134.1 | correct | 140 + 59; 140 - 5.9 |
| problems-3 | items[0].parts[2].explain | residuals sum to 0 with an intercept, so the line passes through the means | correct | row 1 of the normal equations |
| problems-3 | items[0].parts[3].question | the sixth run (10,146) is 6 above the line | correct | 81 + 59 = 140 |
| problems-3 | items[0].parts[3] key same | slope stays 5.9 | correct | refit of six points (script C18.1) |
| problems-3 | items[0].parts[3].options rises, falls, shrinks why | x deviation 0 changes neither sum; a higher ybar moves the intercept; the slope is a ratio of sums | correct | algebra |
| problems-3 | items[0].parts[3].explain | sum (x - xbar) = 0 makes the shift in ybar drop out of the cross sum | correct | algebra |
| problems-3 | items[0].parts[4].widget.answer | new intercept 82 | correct | 846/6 = 141; 141 - 59 |
| problems-3 | items[0].parts[4].widget.wrong.old, full-shift, mean-only | 81; 87; 141 | correct | as named |
| problems-3 | items[1].prose | model d = C + D t^2; columns (1,1,1) and (1,4,9) | correct | linear in C and D |
| problems-3 | items[1].parts[0].widget.answer | k = -8 | correct | 5 + k + 3 = 0; 5 - 32 + 27 = 0 |
| problems-3 | items[1].parts[0].explain | y spans N(A^T), a line since A has rank 2 | correct | 3 - 2 |
| problems-3 | items[1].parts[1].widget.answer, accept | e = (0.5,-0.8,0.3) | correct | 9.8/98 = 0.1 |
| problems-3 | items[1].parts[1].widget.wrong.no-divide, gave-p | (49,-78.4,29.4); (6,21,46) | correct | 9.8y; b - e |
| problems-3 | items[1].parts[1].explain | b.y = 9.8 is not 0, so b is not in C(A); the error is the projection onto N(A^T) | correct | b = p + e with e in N(A^T) |
| problems-3 | items[1].parts[2].widget.answer | (1,5) | correct | C + D = 6; C + 4D = 21; 1 + 45 = 46 |
| problems-3 | items[1].parts[2].widget.wrong.swapped | (5,1) | correct | order |
| problems-3 | items[1].parts[2].explain | A^T A rows (3,14), (14,98); A^T b = (73,504) | correct | script C18.2 |
| problems-3 | items[1].parts[3].widget.answer | 126 cm at t = 5 | correct | 1 + 125 |
| problems-3 | items[1].parts[3].widget.wrong.t-not-squared, no-intercept, swapped | 26; 125; 30 | correct | 1 + 25; 125; 5 + 25 |
| problems-3 | items[1].parts[3].explain | the fit is linear in C and D although the curve in t is not, which is why least squares applies | correct | linear in parameters |
| problems-3 | items[2].parts[0].widget.answer | (A.T @ A)[1,1] = 30 | correct | sum t^2; zero-based indexing |
| problems-3 | items[2].parts[0].widget.wrong.count, sum, sum-squared | 5; 10; 100 | correct | as named |
| problems-3 | items[2].parts[1].question | A.T @ A = [[5,10],[10,30]]; A.T @ yN = [-5,-30] | correct | script C18.3 |
| problems-3 | items[2].parts[1].widget.answer | (3,-2) | correct | 10 beta = -20 |
| problems-3 | items[2].parts[1].widget.wrong.diagonal, swapped, no-sign | (-1,-1); (-2,3); (3,2) | correct | -5/5, -30/30; order; sign |
| problems-3 | items[2].parts[2].question | A.T @ yS = [-5,-25] | correct | script C18.3 |
| problems-3 | items[2].parts[2].widget.answer, accept | (2,-1.5) | correct | 10 beta = -15 |
| problems-3 | items[2].parts[2].widget.wrong.diagonal, no-sign | (-1,-5/6); (2,1.5) | correct | -5/5, -25/30; sign |
| problems-3 | items[2].parts[2].explain | one solve with Y = column_stack([yN, yS]) returns both fits as columns | correct | l12 screen 9 |
| problems-3 | items[2].parts[3].widget.answer, accept | spread fit (1,-0.5) | correct | linearity in y (script C18.3) |
| problems-3 | items[2].parts[3].widget.wrong.added, reversed | (5,-3.5); (-1,0.5) | correct | sum; S minus N |
| problems-3 | items[2].parts[4].question | spread changes (1.5,-1,1.5,-1,-1) have mean 0 | correct | sum 0 |
| problems-3 | items[2].parts[4].widget.answer | R^2 = 0.3333 (3 dp asked, tol 0.0005) | correct | 1 - 5/7.5; 0.333 is inside the band |
| problems-3 | items[2].parts[4].widget.wrong.ratio | 0.6667 | correct | 5/7.5 |
| problems-3 | items[2].parts[4].widget.wrong.added-sse | 0.6 | correct | 1 - (1.5 + 1.5)/7.5 |
| problems-3 | items[2].parts[4].widget.wrong.hub-n | 0.9639 | correct | 1 - 1.5/41.5 |
| problems-3 | items[2].parts[4].feedback.byKey.added-sse | the spread's residuals are e_N - e_S, squares summing to 5 | correct | script C18.3 |
| problems-3 | items[2].parts[4].explain | temperature explains each hub well but only a third of the spread | correct | hub R^2 0.964 and 0.9375 (script C18.3) |
