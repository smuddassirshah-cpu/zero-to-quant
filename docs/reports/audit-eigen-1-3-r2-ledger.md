# Claim ledger: eigen levels 1 to 3, round 2 (blind)

Commit read: `4423b7c`. One row per definition, rule, claim, hint, feedback line, graded key, option and slip of the 22 files in scope. The basis column names the source, derivation or check for that row's unit (screen, quiz item, set item or part); numeric keys and slips are each recomputed by name in `docs/reports/eigen-L1-3-concepts-r2.py` (881 checks, exit 0). Verdicts other than `correct` carry the finding number of `docs/reviews/audit-eigen-1-3-r2.md`.

Rows: 3645. correct 3631, imprecise 9, misleading 5, unverified 0, wrong 0.

## l1-directions-that-stay.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | An eigenvector is a non-zero vector that $\mathbf{A}$ keeps on its own line: $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: definition Av = lambda v with v non-zero; multiples of eigenvectors; rotation and shear cases. |
| `summary.ideas[1]` | The eigenvalue $\lambda$ is the stretch factor. A negative $\lambda$ flips the arrow; $\lambda = 0$ squashes it to $\mathbf{0}$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: definition Av = lambda v with v non-zero; multiples of eigenvectors; rotation and shear cases. |
| `summary.ideas[2]` | Any non-zero multiple of an eigenvector is one too, with the same $\lambda$. A rotation by 90° has no real one; a shear has one line. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: definition Av = lambda v with v non-zero; multiples of eigenvectors; rotation and shear cases. |
| `summary.formula` | \mathbf{A}\mathbf{v} = \lambda\mathbf{v}, \quad \mathbf{v} \neq \mathbf{0} \| Direction decides it: the image must lie on the line through $\mathbf{v… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: definition Av = lambda v with v non-zero; multiples of eigenvectors; rotation and shear cases. |
| `summary.trap` | An eigenvector need not come back unchanged ($\lambda = 1$), and a long $\mathbf{A}\mathbf{v}$ proves nothing. Check the direction. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: definition Av = lambda v with v non-zero; multiples of eigenvectors; rotation and shear cases. |
| `objectives[0]` | Find the vectors a matrix only stretches. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: definition Av = lambda v with v non-zero; multiples of eigenvectors; rotation and shear cases. |
| `objectives[1]` | Read an eigenvalue as a stretch factor, with a negative one as a flip. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: definition Av = lambda v with v non-zero; multiples of eigenvectors; rotation and shear cases. |
| `screens[0].title` | Find the lines that stay put | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].prose` | The matrix $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ moves most vectors off their own line. Drag the head of $\mathbf{u}$ and watch… | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].question` | Select all that apply: along which directions does $\mathbf{A}\mathbf{u}$ stay on the line through $\mathbf{u}$? | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].widget.options[e1].text` | option $(1, 0)$ | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].widget.options[e1].why` | At $(1, 0)$, $\mathbf{A}\mathbf{u} = (2, 1)$. It points above the line through $\mathbf{u}$, so it has turned. | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].widget.options[d1].text` | KEY $(1, 1)$ | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].widget.options[d2].text` | KEY $(1, -1)$ | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].widget.options[v12].text` | option $(1, 2)$ | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].widget.options[v12].why` | At $(1, 2)$, $\mathbf{A}\mathbf{u} = (4, 5)$. That is not a multiple of $(1, 2)$, so it has turned. | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].feedback.correct` | Two directions stay on their own line: $(1, 1)$ and $(1, -1)$. | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].feedback.generic` | Not quite right. Drag $\mathbf{u}$ to each direction and check whether $\mathbf{A}\mathbf{u}$ sits in the shaded band. | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].feedback.byKey.e1` | At $(1, 0)$, $\mathbf{A}\mathbf{u} = (2, 1)$, which leaves the band. | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].feedback.byKey.v12` | At $(1, 2)$, $\mathbf{A}\mathbf{u} = (4, 5)$, which leaves the band. | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[0].explain.text` | $\mathbf{A}$ sends $(1, 1)$ to $(3, 3)$, three times as long, and $(1, -1)$ to itself. Every other direction you tried was turned. These two lines ar… | correct | Direct products with A = (2 1; 1 2): A(1,1) = (3,3), A(1,-1) = (1,-1), A(1,0) = (2,1), A(1,2) = (4,5); concepts-r2 script "l1 A(...)". |
| `screens[1].title` | Eigenvectors and eigenvalues | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].prose` | A non-zero $\mathbf{v}$ with $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ is an **eigenvector** of $\mathbf{A}$. The number $\lambda$ is its **eigenval… | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].question` | What is the eigenvalue for $\mathbf{v} = (1, -1)$? | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].widget.answer` | KEY 1 | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].widget.accept` | 1 exactly: $\mathbf{A}(1, -1) = (1, -1)$. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].widget.wrong[zero]` | SLIP 0 | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].widget.wrong[three]` | SLIP 3 | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].widget.wrong[flip]` | SLIP -1 | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].hints[0]` | hint (nudge): Drag $\mathbf{u}$ to $(1, -1)$ and read $\mathbf{A}\mathbf{u}$ in the caption. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].hints[1]` | hint (point): Compare $\mathbf{A}\mathbf{u}$ with $\mathbf{u}$ entry by entry. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].hints[2]` | hint (step): $\mathbf{A}(1, -1) = (2 - 1, 1 - 2) = (1, -1)$. That is 1 times $\mathbf{v}$. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].feedback.correct` | $\mathbf{A}\mathbf{v} = \mathbf{v}$, so $\lambda = 1$. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].feedback.generic` | Not quite right. Work out $\mathbf{A}(1, -1)$ and ask what number times $(1, -1)$ gives it. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].feedback.byKey.zero` | You may have read no change as no stretch at all. $\mathbf{A}\mathbf{v} = (1, -1)$, not $\mathbf{0}$, so the factor is 1. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].feedback.byKey.three` | 3 belongs to $(1, 1)$. Along $(1, -1)$, $\mathbf{A}\mathbf{v} = (1, -1)$. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].feedback.byKey.flip` | A factor of $-1$ would turn $\mathbf{v}$ round to $(-1, 1)$. Here $\mathbf{A}\mathbf{v}$ points the same way as $\mathbf{v}$. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[1].explain.text` | $\mathbf{A}(1, -1) = (1, -1)$: same line, same length. So $(1, -1)$ is an eigenvector with $\lambda = 1$. $\mathbf{A}$ has two eigenvalues, 3 and 1. | correct | A(1,-1) = (2-1, 1-2) = (1,-1) = 1 v; slips 0, 3, -1 recomputed; Strang, Introduction to Linear Algebra (5th ed.) 6.1 definition. |
| `screens[2].prose` | Same matrix. You found two eigen-directions. Do the other arrows on those lines count as well? | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].question` | Tap every arrow that $\mathbf{A}$ only stretches. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].widget.answer` | KEY ['a', 'b', 'c'] | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].widget.wrong[no-flip]` | SLIP ['a', 'c'] | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].widget.wrong[no-one]` | SLIP ['a', 'b'] | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].hints[0]` | hint (nudge): Multiply each arrow by $\mathbf{A}$, or ask which line it lies on. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].hints[1]` | hint (point): Check $\mathbf{b}$: $\mathbf{A}\mathbf{b} = (-4.5, -4.5)$. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].hints[2]` | hint (step): $\mathbf{a}$ and $\mathbf{b}$ lie on the line through $(1, 1)$. $\mathbf{c}$ lies on the line through $(1, -1)$. $\mathbf{d}$ and $\math… | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.correct` | $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{c}$: every arrow on an eigen-line. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.generic` | Not quite right. An arrow counts when its image is a multiple of the arrow itself. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.byKey.no-flip` | You left out $\mathbf{b}$. It points away from $(1, 1)$, but $\mathbf{A}\mathbf{b} = (-4.5, -4.5) = 3\mathbf{b}$. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.byKey.no-one` | You left out $\mathbf{c}$. $\mathbf{A}\mathbf{c} = (-2, 2) = \mathbf{c}$, and a stretch by 1 still counts. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.byKey.a` | You left out $\mathbf{a}$: $\mathbf{A}\mathbf{a} = (6, 6) = 3\mathbf{a}$. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.byKey.b` | You left out $\mathbf{b}$: $\mathbf{A}\mathbf{b} = (-4.5, -4.5) = 3\mathbf{b}$. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.byKey.c` | You left out $\mathbf{c}$: $\mathbf{A}\mathbf{c} = (-2, 2) = 1\mathbf{c}$. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.byKey.d` | $\mathbf{A}\mathbf{d} = (6, 3)$, which points above $\mathbf{d}$. That is a turn. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].feedback.byKey.e` | $\mathbf{A}\mathbf{e} = (-1.5, -4.5)$, which is not a multiple of $(0.5, -2.5)$. | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[2].explain.text` | Every arrow on the line through $(1, 1)$ is stretched by 3, whichever way it points. Every arrow on the line through $(1, -1)$ is stretched by 1. So … | correct | Images of a, b, c, d, e under A computed in concepts-r2 script "l1 s2 image"; an arrow on an eigen-line stays on it (linearity). |
| `screens[3].prose` | A new matrix, $\mathbf{B} = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$. It stretches $(1, 1)$ by 3. Find its other eigen-direction, and look at wh… | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].question` | What is the eigenvalue along that other direction? | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].widget.answer` | KEY -1 | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].widget.accept` | $-1$: $\mathbf{B}(1, -1) = (-1, 1)$. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].widget.wrong[plus1]` | SLIP 1 | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].widget.wrong[three]` | SLIP 3 | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].widget.wrong[zero]` | SLIP 0 | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].hints[0]` | hint (nudge): Try $\mathbf{u} = (1, -1)$. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].hints[1]` | hint (point): Read $\mathbf{B}\mathbf{u}$ and compare its direction with $\mathbf{u}$. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].hints[2]` | hint (step): $\mathbf{B}(1, -1) = (1 - 2, 2 - 1) = (-1, 1)$. What number times $(1, -1)$ gives $(-1, 1)$? | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].feedback.correct` | $\mathbf{B}(1, -1) = (-1, 1)$: the same line, turned round. $\lambda = -1$. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].feedback.generic` | Not quite right. Find $\mathbf{B}(1, -1)$ and the number that turns $(1, -1)$ into it. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].feedback.byKey.plus1` | $\mathbf{B}\mathbf{u}$ has the same length as $\mathbf{u}$ but points the other way. That is a factor of $-1$, not 1. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].feedback.byKey.three` | 3 is the eigenvalue along $(1, 1)$. The other direction has its own. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].feedback.byKey.zero` | $\mathbf{B}(1, -1) = (-1, 1)$ is not $\mathbf{0}$, so the factor is not 0. | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[3].explain.text` | At $\mathbf{u} = (1, -1)$, $\mathbf{B}\mathbf{u} = (-1, 1) = -1 \cdot \mathbf{u}$. A negative eigenvalue flips the arrow along its own line. The line… | correct | B(1,-1) = (1-2, 2-1) = (-1,1) = -1 (1,-1); negative eigenvalue reverses the arrow, Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[4].prose` | $\mathbf{R} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ turns every vector a quarter turn anticlockwise. Drag $\mathbf{u}$ all the way round. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].question` | How many eigen-directions does $\mathbf{R}$ have? | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].widget.options[none].text` | KEY None | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].widget.options[one].text` | option One | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].widget.options[one].why` | Try $(1, 0)$: $\mathbf{R}\mathbf{u} = (0, 1)$, at right angles to $\mathbf{u}$. Every direction you try turns by 90°. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].widget.options[two].text` | option Two, like $\mathbf{A}$ | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].widget.options[two].why` | Try $(1, 1)$: $\mathbf{R}\mathbf{u} = (-1, 1)$, at right angles again. No direction survives a quarter turn. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].widget.options[all].text` | option Every direction | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].widget.options[all].why` | $\mathbf{R}\mathbf{u}$ has the same length as $\mathbf{u}$, but it never lies on the line through $\mathbf{u}$. Equal length is not enough; the direc… | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].hints[0]` | hint (nudge): Is $\mathbf{R}\mathbf{u}$ ever inside the shaded band? | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].hints[1]` | hint (point): Look at the angle between $\mathbf{u}$ and $\mathbf{R}\mathbf{u}$. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].hints[2]` | hint (step): A quarter turn moves every line through the origin to the perpendicular line. So no line stays put. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].feedback.correct` | None. A quarter turn moves every line, so $\mathbf{R}$ has no real eigenvector. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].feedback.generic` | Not quite right. Watch whether $\mathbf{R}\mathbf{u}$ ever enters the band through $\mathbf{u}$. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].feedback.byKey.all` | Same length is not the test. $\mathbf{R}\mathbf{u}$ must lie on the line through $\mathbf{u}$, and it never does. | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[4].explain.text` | Wherever you dragged $\mathbf{u}$, $\mathbf{R}\mathbf{u}$ sat at right angles to it. No real line stays put, so $\mathbf{R}$ has no real eigenvalue. … | correct | R = (0 -1; 1 0): det(R - lambda I) = lambda^2 + 1 has no real root; R u is perpendicular to u since u.Ru = 0. concepts-r2 script "l1 s4". |
| `screens[5].prose` | $\mathbf{T} = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$ sends $\mathbf{p} = (1, 0)$ to $(4, 2)$, $\mathbf{q} = (1, -2)$ to $(2, -4)$ and $\mathbf… | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].question` | Which one is an eigenvector of $\mathbf{T}$? | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].widget.options[p].text` | option $\mathbf{p}$: $\mathbf{T}$ stretches it the most | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].widget.options[p].why` | $\mathbf{T}\mathbf{p} = (4, 2)$ is long, but it points along $(2, 1)$, not along $(1, 0)$. A long image that turns is not a stretch. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].widget.options[q].text` | KEY $\mathbf{q}$ | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].widget.options[r].text` | option $\mathbf{r}$ | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].widget.options[r].why` | $\mathbf{T}\mathbf{r} = (1, 3)$ leans right of the line through $(0, 1)$, so $\mathbf{r}$ is turned. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].widget.options[none].text` | option None of them: no vector comes back unchanged | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].widget.options[none].why` | An eigenvector need not come back unchanged. $\mathbf{T}\mathbf{q} = (2, -4) = 2\mathbf{q}$: doubled, on its own line, so $\lambda = 2$. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].hints[0]` | hint (nudge): For each vector, ask whether its image is a multiple of it. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].hints[1]` | hint (point): Compare $(2, -4)$ with $(1, -2)$. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].hints[2]` | hint (step): $(2, -4) = 2(1, -2)$, so $\mathbf{T}\mathbf{q} = 2\mathbf{q}$. Neither $(4, 2)$ nor $(1, 3)$ is a multiple of its own vector. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].feedback.correct` | $\mathbf{T}\mathbf{q} = 2\mathbf{q}$: an eigenvector with $\lambda = 2$. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].feedback.generic` | Not quite right. The test is direction: is the image a multiple of the vector? | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].feedback.byKey.p` | You picked the vector with the longest image. Length does not matter: $(4, 2)$ is not a multiple of $(1, 0)$. | imprecise | Finding 3: \|Tp\| = \|Tq\| = sqrt 20; p has the largest stretch factor, not the only longest image. |
| `screens[5].feedback.byKey.none` | You looked for a vector that comes back unchanged. That is only the case $\lambda = 1$. Here $\mathbf{q}$ comes back doubled. | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[5].explain.text` | $\mathbf{T}\mathbf{q} = (2, -4) = 2\mathbf{q}$, so $\mathbf{q}$ is an eigenvector with $\lambda = 2$. $\mathbf{T}\mathbf{p}$ is long but leaves the l… | correct | T(1,0) = (4,2), T(1,-2) = (2,-4) = 2q, T(0,1) = (1,3); stretch factors 4.47, 2, 3.16; image lengths \|Tp\| = \|Tq\| = sqrt 20. concepts-r2 script "l1 s5". |
| `screens[6].prose` | Each time you asked one question: does $\mathbf{A}\mathbf{v}$ stay on the line through $\mathbf{v}$? $$\mathbf{A}\mathbf{v} = \lambda\mathbf{v}, \qqu… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].question` | Why does the definition rule out $\mathbf{v} = \mathbf{0}$? | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].widget.options[every].text` | KEY $\mathbf{A}\mathbf{0} = \lambda\mathbf{0}$ for every $\lambda$, so every number would be an eigenvalue | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].widget.options[undefined].text` | option $\mathbf{A}$ cannot act on the zero vector | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].widget.options[undefined].why` | $\mathbf{A}\mathbf{0} = \mathbf{0}$ is perfectly defined. The trouble is that it fits every $\lambda$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].widget.options[lam0].text` | option So that $\lambda = 0$ cannot happen | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].widget.options[lam0].why` | $\lambda = 0$ is allowed: it means $\mathbf{A}\mathbf{v} = \mathbf{0}$ for a non-zero $\mathbf{v}$, a vector in the nullspace. Only $\mathbf{v} = \ma… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].feedback.correct` | Allowing $\mathbf{0}$ would make every number an eigenvalue. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].feedback.generic` | Not quite right. Try $\mathbf{v} = \mathbf{0}$ in $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ with $\lambda = 7$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[6].explain.text` | Both sides of $\mathbf{A}\mathbf{0} = \lambda\mathbf{0}$ are $\mathbf{0}$ whatever $\lambda$ is. So the zero vector carries no information about $\ma… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: A0 = lambda 0 for every lambda, so 0 is excluded; lambda = 0 allowed (nullspace vector). Axler, LADR 5.5 to 5.7. |
| `screens[7].prose` | You saw that $(2, 2)$ and $(-1.5, -1.5)$ are eigenvectors because $(1, 1)$ is. Prove it for any multiple $c\mathbf{v}$, where $\mathbf{A}\mathbf{v} =… | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].question` | Put the lines of the proof in order. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].widget.answer` | KEY ['lin', 'eig', 'swap', 'end'] | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].widget.lines[lin]` | step 1: $\mathbf{A}(c\mathbf{v}) = c(\mathbf{A}\mathbf{v})$, since a matrix can act before or after scaling | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].widget.lines[eig]` | step 2: $= c(\lambda\mathbf{v})$, since $\mathbf{v}$ is an eigenvector | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].widget.lines[swap]` | step 3: $= \lambda(c\mathbf{v})$, since numbers multiply in either order | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].widget.lines[end]` | step 4: $c\mathbf{v} \neq \mathbf{0}$, so $c\mathbf{v}$ is an eigenvector with the same $\lambda$ | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].hints[0]` | hint (nudge): Start from what you want to compute: $\mathbf{A}$ times $c\mathbf{v}$. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].hints[1]` | hint (point): The fact $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ can only be used once $\mathbf{A}$ meets $\mathbf{v}$ alone. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].hints[2]` | hint (step): Pull $c$ out first. Then replace $\mathbf{A}\mathbf{v}$ by $\lambda\mathbf{v}$, regroup, and say why $c\mathbf{v}$ qualifies. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].feedback.correct` | $\mathbf{A}(c\mathbf{v}) = \lambda(c\mathbf{v})$: same eigenvalue, any non-zero multiple. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].feedback.generic` | Not quite right. Begin with the matrix acting on $c\mathbf{v}$, and end with the conclusion. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].feedback.byKey.eig` | You can only use $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ after $c$ has been pulled out. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].feedback.byKey.end` | The conclusion comes last, after the algebra has produced $\lambda(c\mathbf{v})$. | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[7].explain.text` | With your $\mathbf{A}$: $\mathbf{A}(-1.5, -1.5) = -1.5 \cdot \mathbf{A}(1, 1) = -1.5 \cdot 3(1, 1) = 3(-1.5, -1.5)$. The scale factor rides along and… | correct | Linearity: A(cv) = c Av = c lambda v = lambda (cv), cv non-zero when c is. Axler 5.7. |
| `screens[8].title` | Market share | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].prose` | Each year firm X keeps 80% of its customers and loses 20% to firm Y. Y keeps 70% and loses 30% to X. With shares $\mathbf{s} = (x, y)$, next year's s… | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].question` | Drag $\mathbf{s}$ to the split that next year leaves unchanged, with shares adding to 1. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].widget.wrong[half-size]` | SLIP {'x': [0.27, 0.33], 'y': [0.17, 0.23]} | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].widget.wrong[big]` | SLIP {'x': [0.87, 0.93], 'y': [0.57, 0.63]} | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].widget.wrong[swapped]` | SLIP {'x': [0.37, 0.43], 'y': [0.57, 0.63]} | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].widget.wrong[equal]` | SLIP {'x': [0.47, 0.53], 'y': [0.47, 0.53]} | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].widget.points` | KEY target [0.6, 0.4] tol 0.03 | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].hints[0]` | hint (nudge): Move $\mathbf{s}$ along the line $x + y = 1$ and watch $\mathbf{M}\mathbf{s}$. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].hints[1]` | hint (point): You want $\mathbf{M}\mathbf{s} = \mathbf{s}$: an eigenvector with $\lambda = 1$. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].hints[2]` | hint (step): X gains $0.3y$ and loses $0.2x$. These balance when $0.2x = 0.3y$, so $x : y = 3 : 2$. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].feedback.correct` | $\mathbf{s} = (0.6, 0.4)$: X keeps 60% of the market, year after year. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].feedback.generic` | Not quite right. Look for the point on $x + y = 1$ where $\mathbf{M}\mathbf{s}$ lands on $\mathbf{s}$. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].feedback.byKey.half-size` | $\mathbf{M}\mathbf{s} = \mathbf{s}$ here, so this is an eigenvector. But the shares add to 0.5, not 1. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].feedback.byKey.big` | $\mathbf{M}\mathbf{s} = \mathbf{s}$ here too, but the shares add to 1.5. Scale it down to add to 1. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].feedback.byKey.swapped` | You swapped the shares. At $(0.4, 0.6)$, next year is $(0.5, 0.5)$: X gains. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].feedback.byKey.equal` | At an equal split, next year is $(0.55, 0.45)$. X gains more than it loses, so equal is not stable. | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `screens[8].explain.text` | $\mathbf{M}(0.6, 0.4) = (0.48 + 0.12, 0.12 + 0.28) = (0.6, 0.4)$. It is an eigenvector with $\lambda = 1$, the split that stays put. In lesson 4 we s… | correct | M = (0.8 0.3; 0.2 0.7): M(0.6,0.4) = (0.6,0.4); balance 0.2x = 0.3y; slip points recomputed in concepts-r2 script "l1 s8". Strang 10.3 (Markov matrices). |
| `quiz[0].prose` | The shear $\mathbf{S} = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ slides each point sideways by its height. | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].question` | How many eigen-directions does $\mathbf{S}$ have? | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].widget.options[none].text` | option None, like a rotation | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].widget.options[none].why` | $\mathbf{S}(1, 0) = (1, 0)$. The horizontal line stays put, so there is one. | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].widget.options[one].text` | KEY One: the horizontal line | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].widget.options[two].text` | option Two | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].widget.options[two].why` | Any vector with height $y \neq 0$ slides sideways by $y$, which turns it. Only the horizontal line survives. | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].widget.options[all].text` | option Every direction | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].widget.options[all].why` | $\mathbf{S}(0, 1) = (1, 1)$, which has turned. Only height-zero vectors stay on their line. | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].feedback.correct` | One: $\mathbf{S}(x, 0) = (x, 0)$, with $\lambda = 1$. | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].feedback.generic` | Not quite right. Test $(1, 0)$, then a vector with non-zero height. | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[0].explain.text` | $\mathbf{S}(x, y) = (x + y, y)$. This is a multiple of $(x, y)$ only when $y = 0$. So the shear keeps exactly one line, the horizontal axis, with $\l… | correct | S(x,y) = (x+y, y) is a multiple of (x,y) only when y = 0; eigenvalue 1, one eigen-line. |
| `quiz[1].prose` | $\mathbf{A} = \begin{pmatrix} 3 & 0 \\ 0 & -2 \end{pmatrix}$ and $\mathbf{v} = (0, 1)$. | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].question` | What is the eigenvalue for $\mathbf{v}$? | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].widget.answer` | KEY -2 | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].widget.accept` | $-2$: $\mathbf{A}(0, 1) = (0, -2)$. | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].widget.wrong[three]` | SLIP 3 | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].widget.wrong[abs]` | SLIP 2 | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].feedback.correct` | $\mathbf{A}\mathbf{v} = (0, -2) = -2\mathbf{v}$. | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].feedback.generic` | Not quite right. Compute $\mathbf{A}(0, 1)$, the second column. | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].feedback.byKey.three` | 3 stretches $(1, 0)$. $(0, 1)$ picks the second column, $(0, -2)$. | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].feedback.byKey.abs` | $\mathbf{A}\mathbf{v} = (0, -2)$ points down, opposite to $\mathbf{v}$. Keep the minus sign. | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[1].explain.text` | $\mathbf{A}(0, 1)$ is the second column, $(0, -2) = -2(0, 1)$. The eigenvalue is $-2$: doubled and flipped. | correct | A(0,1) is column 2, (0,-2) = -2 (0,1). |
| `quiz[2].prose` | $\mathbf{v}$ is an eigenvector of $\mathbf{A}$ with eigenvalue 4. | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].question` | What is $\mathbf{A}(-2\mathbf{v})$? | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].widget.options[right].text` | KEY $-8\mathbf{v}$ | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].widget.options[same].text` | option $-2\mathbf{v}$ | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].widget.options[same].why` | You kept the multiple but forgot that $\mathbf{A}$ stretches by 4. | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].widget.options[dropc].text` | option $4\mathbf{v}$ | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].widget.options[dropc].why` | You applied the eigenvalue but dropped the $-2$. | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].widget.options[sign].text` | option $8\mathbf{v}$ | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].widget.options[sign].why` | You lost the sign of $-2$. $\mathbf{A}(-2\mathbf{v}) = -2 \cdot 4\mathbf{v}$. | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].feedback.correct` | $\mathbf{A}(-2\mathbf{v}) = -2\mathbf{A}\mathbf{v} = -8\mathbf{v}$. | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].feedback.generic` | Not quite right. Pull out the $-2$, then use the eigenvalue. | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[2].explain.text` | $\mathbf{A}(-2\mathbf{v}) = -2(\mathbf{A}\mathbf{v}) = -2(4\mathbf{v}) = -8\mathbf{v}$. So $-2\mathbf{v}$ is an eigenvector too, still with $\lambda … | correct | A(-2v) = -2 Av = -8v by linearity. |
| `quiz[3].prose` | $\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ and $\mathbf{v} = (1, 1)$. | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].question` | $\mathbf{v}$ is an eigenvector. What is its eigenvalue? | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].widget.answer` | KEY 3 | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].widget.accept` | 3: $\mathbf{A}(1, 1) = (3, 3)$. | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].widget.wrong[one]` | SLIP 1 | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].widget.wrong[len]` | SLIP 4.24 | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].feedback.correct` | $\mathbf{A}(1, 1) = (1 + 2, 0 + 3) = (3, 3) = 3\mathbf{v}$. | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].feedback.generic` | Not quite right. Compute $\mathbf{A}(1, 1)$ row by row. | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].feedback.byKey.one` | 1 is the top-left entry. Compute $\mathbf{A}(1, 1) = (3, 3)$ instead. | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].feedback.byKey.len` | That is the length of $\mathbf{A}\mathbf{v}$. The eigenvalue compares $\mathbf{A}\mathbf{v}$ with $\mathbf{v}$: $(3, 3) = 3(1, 1)$. | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |
| `quiz[3].explain.text` | Row 1 gives $1 + 2 = 3$ and row 2 gives $0 + 3 = 3$. So $\mathbf{A}\mathbf{v} = (3, 3) = 3\mathbf{v}$ and $\lambda = 3$. | correct | A(1,1) = (1+2, 0+3) = (3,3); \|Av\| = sqrt 18 = 4.24 for the length slip; concepts-r2 script. |

## l2-characteristic.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | $\lambda$ is an eigenvalue exactly when $\mathbf{A} - \lambda\mathbf{I}$ squashes a non-zero vector to $\mathbf{0}$, so $\det(\mathbf{A} - \lambda\ma… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: det(A - lambda I) = 0; for 2 by 2, lambda^2 - trace lambda + det; nullspace of A - lambda I. |
| `summary.ideas[1]` | For a $2 \times 2$ matrix this is $\lambda^2 - (\text{trace})\lambda + \det\mathbf{A} = 0$: the eigenvalues add to the trace and multiply to the dete… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: det(A - lambda I) = 0; for 2 by 2, lambda^2 - trace lambda + det; nullspace of A - lambda I. |
| `summary.ideas[2]` | Each eigenvector comes from the nullspace of $\mathbf{A} - \lambda\mathbf{I}$. A repeated eigenvalue may give one direction or two. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: det(A - lambda I) = 0; for 2 by 2, lambda^2 - trace lambda + det; nullspace of A - lambda I. |
| `summary.formula` | \det(\mathbf{A} - \lambda\mathbf{I}) = \lambda^2 - (a + d)\lambda + (ad - bc) = 0 \| Check: the roots add to $a + d$ and multiply to $ad - bc$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: det(A - lambda I) = 0; for 2 by 2, lambda^2 - trace lambda + det; nullspace of A - lambda I. |
| `summary.trap` | $\det\mathbf{A} = \lambda$ is not the equation, and a list of eigenvalues is not the end: solve $(\mathbf{A} - \lambda\mathbf{I})\mathbf{v} = \mathbf… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: det(A - lambda I) = 0; for 2 by 2, lambda^2 - trace lambda + det; nullspace of A - lambda I. |
| `objectives[0]` | Find eigenvalues from $\det(\mathbf{A} - \lambda\mathbf{I}) = 0$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: det(A - lambda I) = 0; for 2 by 2, lambda^2 - trace lambda + det; nullspace of A - lambda I. |
| `objectives[1]` | Find each eigenvector by solving for the nullspace of $\mathbf{A} - \lambda\mathbf{I}$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: det(A - lambda I) = 0; for 2 by 2, lambda^2 - trace lambda + det; nullspace of A - lambda I. |
| `screens[0].title` | When does the square go flat? | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].prose` | Take $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ again. The slider sets $\lambda$, and the shaded shape is the unit square after $\ma… | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].question` | For which $\lambda$ does the square flatten onto a line? | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].widget.options[two].text` | KEY $\lambda = 1$ and $\lambda = 3$ | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].widget.options[mid].text` | option $\lambda = 2$ only | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].widget.options[mid].why` | At $\lambda = 2$ the matrix is $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. It flips the square over but keeps its size: signed area $-1$. | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].widget.options[zero].text` | option $\lambda = 0$ only | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].widget.options[zero].why` | At $\lambda = 0$ you see $\mathbf{A}$ itself, and its parallelogram has area 3. | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].widget.options[never].text` | option No value of $\lambda$ | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].widget.options[never].why` | Slide to $\lambda = 1$: both arrows land on $(1, 1)$ and the shape is a segment. | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].feedback.correct` | The square goes flat at $\lambda = 1$ and at $\lambda = 3$. | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].feedback.generic` | Not quite right. Watch the caption: find every $\lambda$ where the area reads 0. | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[0].explain.text` | At $\lambda = 1$ both columns become $(1, 1)$, and at $\lambda = 3$ they become $(-1, 1)$ and $(1, -1)$. Either way the square collapses onto a line … | correct | det(A - lambda I) = (2 - lambda)^2 - 1, zero at 1 and 3, -1 at 2, 3 at 0; columns at 3 are (-1,1), (1,-1). concepts-r2 script "l2 s0". |
| `screens[1].title` | The characteristic equation | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].prose` | A flat image means $\mathbf{A} - \lambda\mathbf{I}$ sends some non-zero $\mathbf{v}$ to $\mathbf{0}$. Then $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$… | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].question` | Fill in the determinant for each $\lambda$. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].widget.rows[1][1]` | KEY cell 2 = 0 | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].widget.rows[2][1]` | KEY cell 3 = -2 | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].widget.rows[3][1]` | KEY cell 4 = -2 | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].widget.rows[4][1]` | KEY cell 5 = 0 | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].hints[0]` | hint (nudge): Put each $\lambda$ into both diagonal entries, multiply them, then subtract $1 \cdot 2$. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].hints[1]` | hint (point): The diagonal product at $\lambda = 2$ is $2 \times 1$. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].hints[2]` | hint (step): $\lambda = 2$: $2 \cdot 1 - 2 = 0$. $\lambda = 3$: $1 \cdot 0 - 2$. $\lambda = 4$: $0 \cdot (-1) - 2$. $\lambda = 5$: $(-1)(-2) - 2$. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].feedback.correct` | The determinant is 0 at $\lambda = 2$ and $\lambda = 5$: the eigenvalues. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].feedback.generic` | Not quite right. Multiply the two diagonal entries, then subtract 2. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].feedback.byKey.r1c1` | At $\lambda = 2$: $(4 - 2)(3 - 2) - 2 = 2 - 2 = 0$. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].feedback.byKey.r2c1` | At $\lambda = 3$: $(1)(0) - 2 = -2$. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].feedback.byKey.r3c1` | At $\lambda = 4$: $(0)(-1) - 2 = -2$. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].feedback.byKey.r4c1` | At $\lambda = 5$: $(-1)(-2) - 2 = 2 - 2 = 0$. Two negatives make a positive. | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[1].explain.text` | The determinant is 0 at $\lambda = 2$ and at $\lambda = 5$, so those are the eigenvalues of $\mathbf{A}$. Between them it dips below 0, where the ima… | correct | (4 - lambda)(3 - lambda) - 2 at lambda = 1..5 gives 4, 0, -2, -2, 0; concepts-r2 script "l2 s1". Strang, Introduction to Linear Algebra (5th ed.) 6.1. |
| `screens[2].prose` | Expanding, $(4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10$. Notice that $7 = 4 + 3$, the diagonal sum, and $10 = 4 \cdot 3 - 1 \cdot 2 =… | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].question` | Find the two eigenvalues of this $\mathbf{A}$. | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].widget.rows[0][1]` | KEY cell smaller = 2 | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].widget.rows[1][1]` | KEY cell larger = 7 | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].hints[0]` | hint (nudge): Write $\lambda^2 - (\text{diagonal sum})\lambda + \det\mathbf{A} = 0$. | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].hints[1]` | hint (point): The diagonal sum is 9 and $\det\mathbf{A} = 18 - 4 = 14$. | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].hints[2]` | hint (step): $\lambda^2 - 9\lambda + 14 = (\lambda - 2)(\lambda - 7) = 0$. | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].feedback.correct` | $\lambda^2 - 9\lambda + 14 = (\lambda - 2)(\lambda - 7)$, so 2 and 7. | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].feedback.generic` | Not quite right. Build the quadratic from the diagonal sum and the determinant, then factorise. | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].feedback.byKey.r0c1` | The equation is $\lambda^2 - 9\lambda + 14 = 0$. Which two numbers add to 9 and multiply to 14? | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].feedback.byKey.r1c1` | The equation is $\lambda^2 - 9\lambda + 14 = 0$. Its roots are 2 and 7. | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[2].explain.text` | The diagonal sum is $6 + 3 = 9$ and $\det\mathbf{A} = 6 \cdot 3 - 2 \cdot 2 = 14$. So $\lambda^2 - 9\lambda + 14 = 0$, with roots 2 and 7. Check: $2 … | correct | A = (6 2; 2 3): trace 9, det 14, lambda^2 - 9 lambda + 14 = (lambda - 2)(lambda - 7). |
| `screens[3].prose` | Eigenvalues are only half the answer. For each $\lambda$, the eigenvectors are the nullspace of $\mathbf{A} - \lambda\mathbf{I}$. Back to $\mathbf{A}… | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].question` | Each eigenvector has first entry 1. Solve $(\mathbf{A} - \lambda\mathbf{I})\mathbf{v} = \mathbf{0}$ for the second entry. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].widget.rows[0][2]` | KEY cell 5 = 1 | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].widget.rows[1][2]` | KEY cell 2 = -2 | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].hints[0]` | hint (nudge): Each matrix has two equal rows, up to a multiple. One row is enough. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].hints[1]` | hint (point): Row 1 of $\mathbf{A} - 5\mathbf{I}$ says $-v_1 + v_2 = 0$. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].hints[2]` | hint (step): For 5: $-1 + v_2 = 0$. For 2: row 1 says $2v_1 + v_2 = 0$, so $2 + v_2 = 0$. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].feedback.correct` | $(1, 1)$ goes with 5 and $(1, -2)$ with 2. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].feedback.generic` | Not quite right. Set $v_1 = 1$ and solve row 1 of each matrix for $v_2$. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].feedback.byKey.r0c2` | Row 1 of $\mathbf{A} - 5\mathbf{I}$ says $-v_1 + v_2 = 0$, so $v_2 = v_1 = 1$. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].feedback.byKey.r1c2` | Row 1 of $\mathbf{A} - 2\mathbf{I}$ says $2v_1 + v_2 = 0$, so $v_2 = -2$. | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[3].explain.text` | Both rows of each matrix say the same thing, as they must when the determinant is 0. So $(1, 1)$ goes with 5 and $(1, -2)$ with 2. Check: $\mathbf{A}… | correct | A - 5I = (-1 1; 2 -2) gives (1,1); A - 2I = (2 1; 2 1) gives (1,-2); A(1,-2) = (2,-4). |
| `screens[4].prose` | $\mathbf{S} = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ and $2\mathbf{I}$ share the equation $(2 - \lambda)^2 = 0$, so $\lambda = 2$ twice. A tri… | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].question` | How many independent eigenvectors does each matrix have? | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].widget.rows[0][1]` | KEY cell $\mathbf{S}$ = 1 | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].widget.rows[1][1]` | KEY cell $2\mathbf{I}$ = 2 | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].hints[0]` | hint (nudge): Solve $(\mathbf{S} - 2\mathbf{I})\mathbf{v} = \mathbf{0}$: what does row 1 force? | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].hints[1]` | hint (point): Row 1 of $\mathbf{S} - 2\mathbf{I}$ reads $0v_1 + 1v_2 = 0$. | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].hints[2]` | hint (step): So $v_2 = 0$ and every eigenvector of $\mathbf{S}$ lies along $(1, 0)$. The zero matrix sends every vector to $\mathbf{0}$. | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].feedback.correct` | $\mathbf{S}$ has one eigen-direction; $2\mathbf{I}$ has two. | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].feedback.generic` | Not quite right. Find the nullspace of each matrix and count its independent directions. | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].feedback.byKey.r0c1` | $\mathbf{S} - 2\mathbf{I}$ forces $v_2 = 0$, so every eigenvector lies along $(1, 0)$: one direction. | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].feedback.byKey.r1c1` | $2\mathbf{I} - 2\mathbf{I}$ is the zero matrix. Every vector is in its nullspace, so there are two independent directions. | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[4].explain.text` | A repeated eigenvalue can come with one direction or two. The shear $\mathbf{S}$ keeps only the line through $(1, 0)$. $2\mathbf{I}$ doubles every ve… | correct | S - 2I = (0 1; 0 0) has rank 1 (one direction); 2I - 2I = 0 (two). Triangular matrix: eigenvalues on the diagonal (Strang, Introduction to Linear Algebra (5th ed.) 6.1). |
| `screens[5].prose` | A classmate is asked for the eigenvalues of $\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 3 & 2 \end{pmatrix}$. They work out $\det\mathbf{A} = 2 - 6 = -4$ … | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].question` | What are the eigenvalues of $\mathbf{A}$? | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].widget.options[right].text` | KEY $4$ and $-1$ | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].widget.options[det].text` | option $-4$ | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].widget.options[det].why` | That solves $\det\mathbf{A} = \lambda$. The $\lambda$ belongs inside the determinant: $\det(\mathbf{A} - \lambda\mathbf{I}) = 0$. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].widget.options[diag].text` | option $1$ and $2$ | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].widget.options[diag].why` | Those are the diagonal entries. A triangular matrix shows its eigenvalues there, but this one has non-zero entries on both sides of the diagonal. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].widget.options[pos].text` | option $4$ only | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].widget.options[pos].why` | You found one root and dropped the other. $\lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1)$, and $-1$ is a root too. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].hints[0]` | hint (nudge): Put $\lambda$ inside: $\det(\mathbf{A} - \lambda\mathbf{I})$. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].hints[1]` | hint (point): The diagonal sum is 3 and $\det\mathbf{A} = -4$. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].hints[2]` | hint (step): $\lambda^2 - 3\lambda - 4 = 0$ factorises as $(\lambda - 4)(\lambda + 1) = 0$. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].feedback.correct` | $\lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1)$: eigenvalues 4 and $-1$. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].feedback.generic` | Not quite right. Subtract $\lambda$ from the diagonal, take the determinant, and solve. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].feedback.byKey.det` | You used $\det\mathbf{A}$ as the eigenvalue. The determinant enters the quadratic as its constant term, $-4$, not as an answer. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].feedback.byKey.diag` | You read the diagonal. That shortcut holds for a triangular matrix, with zeros on one side of the diagonal, and this one is not triangular. | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[5].explain.text` | $\det(\mathbf{A} - \lambda\mathbf{I}) = (1 - \lambda)(2 - \lambda) - 6 = \lambda^2 - 3\lambda - 4$. The roots are 4 and $-1$. Check: $4 + (-1) = 3$, … | correct | (1 - lambda)(2 - lambda) - 6 = lambda^2 - 3 lambda - 4 = (lambda - 4)(lambda + 1); det A = -4 is the constant term only. |
| `screens[6].prose` | Each time you expanded the same determinant. For any $2 \times 2$ matrix, $$\det\begin{pmatrix} a - \lambda & b \\ c & d - \lambda \end{pmatrix} = \l… | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].question` | $\mathbf{A}$ has trace 6 and determinant 8. What are its eigenvalues? | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].widget.options[right].text` | KEY $2$ and $4$ | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].widget.options[raw].text` | option $6$ and $8$ | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].widget.options[raw].why` | Those are the trace and the determinant themselves. The eigenvalues add to 6 and multiply to 8. | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].widget.options[neg].text` | option $-2$ and $-4$ | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].widget.options[neg].why` | Those add to $-6$. The sum must equal the trace, $+6$. | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].widget.options[prod].text` | option $1$ and $8$ | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].widget.options[prod].why` | Those multiply to 8 but add to 9, not 6. | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].feedback.correct` | $\lambda^2 - 6\lambda + 8 = (\lambda - 2)(\lambda - 4)$. | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].feedback.generic` | Not quite right. Find two numbers that add to 6 and multiply to 8. | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[6].explain.text` | The equation is $\lambda^2 - 6\lambda + 8 = 0$, which factorises as $(\lambda - 2)(\lambda - 4)$. Check: $2 + 4 = 6$ and $2 \times 4 = 8$. | correct | Expansion of det (a - lambda, b; c, d - lambda); Vieta: roots sum to trace, multiply to det. 2 + 4 = 6, 2 x 4 = 8. |
| `screens[7].prose` | Why is $\det(\mathbf{A} - \lambda\mathbf{I}) = 0$ the right test? Rebuild the argument from the definition. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].question` | Put the lines of the argument in order. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].widget.answer` | KEY ['def', 'ident', 'factor', 'noinv', 'det'] | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].widget.lines[def]` | step 1: $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ for some $\mathbf{v} \neq \mathbf{0}$, the definition | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].widget.lines[ident]` | step 2: $\mathbf{A}\mathbf{v} - \lambda\mathbf{I}\mathbf{v} = \mathbf{0}$, since $\lambda\mathbf{v} = \lambda\mathbf{I}\mathbf{v}$ | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].widget.lines[factor]` | step 3: $(\mathbf{A} - \lambda\mathbf{I})\mathbf{v} = \mathbf{0}$, taking $\mathbf{v}$ out on the right | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].widget.lines[noinv]` | step 4: $\mathbf{A} - \lambda\mathbf{I}$ sends a non-zero vector to $\mathbf{0}$, so it has no inverse | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].widget.lines[det]` | step 5: $\det(\mathbf{A} - \lambda\mathbf{I}) = 0$, since a matrix with no inverse has determinant 0 | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].hints[0]` | hint (nudge): Start from the definition and end with the determinant. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].hints[1]` | hint (point): You cannot subtract the number $\lambda$ from the matrix $\mathbf{A}$. Something must turn $\lambda\mathbf{v}$ into a matrix times $\ma… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].hints[2]` | hint (step): Write $\lambda\mathbf{v} = \lambda\mathbf{I}\mathbf{v}$, take $\mathbf{v}$ out, then use the nullspace to rule out an inverse. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].feedback.correct` | From $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ to $\det(\mathbf{A} - \lambda\mathbf{I}) = 0$, one reason per line. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].feedback.generic` | Not quite right. Each line must follow from the one above it. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].feedback.byKey.factor` | Taking $\mathbf{v}$ out needs both terms to be a matrix times $\mathbf{v}$. Insert $\mathbf{I}$ first. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].feedback.byKey.det` | The determinant is the last step: it follows from having no inverse. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[7].explain.text` | The step people skip is $\lambda\mathbf{v} = \lambda\mathbf{I}\mathbf{v}$. Without it, $\mathbf{A} - \lambda$ would subtract a number from a matrix. … | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: Av = lambda v iff (A - lambda I)v = 0 with v non-zero iff A - lambda I singular iff det = 0. Axler 5.6. |
| `screens[8].title` | Two bank shares | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].prose` | Daily returns of two bank shares have covariance matrix $\boldsymbol{\Sigma} = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$, in %². Among mixes whos… | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].question` | Find both eigenvalues, and the second entry of the top eigenvector $(2, v_2)$. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].widget.rows[0][1]` | KEY cell larger eigenvalue = 6 | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].widget.rows[1][1]` | KEY cell smaller eigenvalue = 1 | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].widget.rows[2][1]` | KEY cell $v_2$ in $(2, v_2)$ = 1 | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].hints[0]` | hint (nudge): Use the trace and the determinant to write the quadratic. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].hints[1]` | hint (point): Trace $5 + 2 = 7$ and $\det\boldsymbol{\Sigma} = 10 - 4 = 6$. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].hints[2]` | hint (step): $\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$. Then row 1 of $\boldsymbol{\Sigma} - 6\mathbf{I}$ is $(-1, 2)$. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].feedback.correct` | Eigenvalues 6 and 1; the top eigenvector is $(2, 1)$. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].feedback.generic` | Not quite right. Find the eigenvalues first, then solve the nullspace for the larger one. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].feedback.byKey.r0c1` | $\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$, so the larger root is 6. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].feedback.byKey.r1c1` | $\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$, so the smaller root is 1. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].feedback.byKey.r2c1` | You need the nullspace step. Row 1 of $\boldsymbol{\Sigma} - 6\mathbf{I}$ gives $-2 + 2v_2 = 0$, so $v_2 = 1$. | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `screens[8].explain.text` | $\boldsymbol{\Sigma}(2, 1) = (12, 6) = 6(2, 1)$ and $\boldsymbol{\Sigma}(1, -2) = (1, -2)$. For weights of a fixed length, holding the shares 2 to 1 … | correct | Sigma = (5 2; 2 2): lambda^2 - 7 lambda + 6, roots 6 and 1; Sigma(2,1) = (12,6), Sigma(1,-2) = (1,-2). Rayleigh quotient extremes at eigenvectors (Strang 6.4; Horn and Johnson 4.2.2); Monte Carlo in concepts-r2 script "l2 s8". |
| `quiz[0].prose` | $\mathbf{A} = \begin{pmatrix} 3 & 5 \\ 0 & -1 \end{pmatrix}$. | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].question` | What are the eigenvalues of $\mathbf{A}$? | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].widget.options[right].text` | KEY $3$ and $-1$ | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].widget.options[row].text` | option $3$ and $5$ | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].widget.options[row].why` | Those are the top row. A triangular matrix shows its eigenvalues on the diagonal. | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].widget.options[trace].text` | option $2$ | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].widget.options[trace].why` | That is the trace, the sum of the eigenvalues. There are two eigenvalues to find. | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].widget.options[det].text` | option $-3$ | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].widget.options[det].why` | That is the determinant, the product of the eigenvalues, not an eigenvalue itself. | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].feedback.correct` | $\det(\mathbf{A} - \lambda\mathbf{I}) = (3 - \lambda)(-1 - \lambda)$, so 3 and $-1$. | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].feedback.generic` | Not quite right. The 0 below the diagonal makes the determinant a product of diagonal entries. | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[0].explain.text` | With a 0 below the diagonal, $\det(\mathbf{A} - \lambda\mathbf{I}) = (3 - \lambda)(-1 - \lambda) - 5 \cdot 0$. The roots are the diagonal entries 3 a… | correct | det(A - lambda I) = (3 - lambda)(-1 - lambda) - 5 x 0. |
| `quiz[1].prose` | $\mathbf{A} = \begin{pmatrix} 7 & -2 \\ 4 & 1 \end{pmatrix}$. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].question` | What is the larger eigenvalue of $\mathbf{A}$? | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].widget.answer` | KEY 5 | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].widget.accept` | 5: $\lambda^2 - 8\lambda + 15 = (\lambda - 3)(\lambda - 5)$. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].widget.wrong[det]` | SLIP 15 | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].widget.wrong[trace]` | SLIP 8 | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].widget.wrong[diag]` | SLIP 7 | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].feedback.correct` | $\lambda^2 - 8\lambda + 15 = (\lambda - 3)(\lambda - 5)$. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].feedback.generic` | Not quite right. Trace 8, determinant $7 + 8 = 15$; now solve the quadratic. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].feedback.byKey.det` | 15 is the determinant, the product of the eigenvalues. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].feedback.byKey.trace` | 8 is the trace, the sum of the eigenvalues. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].feedback.byKey.diag` | 7 is a diagonal entry. This matrix is not triangular, so the diagonal is not the answer. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[1].explain.text` | Trace $7 + 1 = 8$ and $\det\mathbf{A} = 7 - (-8) = 15$. So $\lambda^2 - 8\lambda + 15 = 0$, with roots 3 and 5. | correct | A = (7 -2; 4 1): trace 8, det 7 + 8 = 15, roots 3 and 5. |
| `quiz[2].prose` | $\mathbf{A} = \begin{pmatrix} 7 & -2 \\ 4 & 1 \end{pmatrix}$ has eigenvalue 3. | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].question` | Which vector is an eigenvector for $\lambda = 3$? | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].widget.options[right].text` | KEY $(1, 2)$ | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].widget.options[swap].text` | option $(2, 1)$ | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].widget.options[swap].why` | $(\mathbf{A} - 3\mathbf{I})(2, 1) = (8 - 2, 8 - 2) = (6, 6)$, not $\mathbf{0}$. | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].widget.options[other].text` | option $(1, 1)$ | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].widget.options[other].why` | $\mathbf{A}(1, 1) = (5, 5)$: that eigenvector belongs to 5, not 3. | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].widget.options[row].text` | option $(4, -2)$ | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].widget.options[row].why` | You copied row 1 of $\mathbf{A} - 3\mathbf{I}$. The eigenvector must make that row give 0: $(\mathbf{A} - 3\mathbf{I})(4, -2) = (20, 20)$. | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].feedback.correct` | $\mathbf{A}(1, 2) = (3, 6) = 3(1, 2)$. | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].feedback.generic` | Not quite right. Solve $(\mathbf{A} - 3\mathbf{I})\mathbf{v} = \mathbf{0}$. | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[2].explain.text` | $\mathbf{A} - 3\mathbf{I}$ has rows $(4, -2)$ and $(4, -2)$. Row 1 says $4v_1 - 2v_2 = 0$, so $v_2 = 2v_1$. With $v_1 = 1$ we get $(1, 2)$. | correct | A - 3I = (4 -2; 4 -2): v2 = 2 v1; option arithmetic recomputed in script. |
| `quiz[3].prose` | A $2 \times 2$ matrix has eigenvalues 2 and $-3$. | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].question` | What is $\det\mathbf{A}$? | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].widget.answer` | KEY -6 | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].widget.accept` | $-6$: the product of the eigenvalues. | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].widget.wrong[sum]` | SLIP -1 | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].widget.wrong[sign]` | SLIP 6 | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].feedback.correct` | $\det\mathbf{A} = 2 \times (-3) = -6$. | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].feedback.generic` | Not quite right. The determinant is the product of the eigenvalues. | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].feedback.byKey.sum` | $-1$ is the sum, which is the trace. The determinant is the product. | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].feedback.byKey.sign` | $2 \times (-3)$ is negative. | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |
| `quiz[3].explain.text` | The characteristic equation is $(\lambda - 2)(\lambda + 3) = \lambda^2 + \lambda - 6$. Its constant term is $\det\mathbf{A} = -6$, and the trace is $… | correct | Product of eigenvalues is the determinant: 2 x (-3) = -6; sum -1 is the trace. |

## fluency-l2-characteristic.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `families[0].prompt` | Take $\mathbf{{A}} = \begin{{pmatrix}} {a} & {b} \\ {c} & {d} \end{{pmatrix}}$. Expand $\det(\mathbf{{A}} - \lambda\mathbf{{I}})$ as a quadratic in $… | correct | det(A - lambda I) = lambda^2 - (a + d) lambda + (ad - bc); slips flip the sign of s or add bc; b, c non-zero and s, p, q non-zero keep slips distinct from the key. |
| `families[0].let/where` | let {"s": "a + d", "p": "a*d - b*c", "ad": "a*d", "bc": "b*c", "q": "a*d + b*c"} where ["a != 0", "d != 0", "s != 0", "p != 0", "q != 0"] | correct | det(A - lambda I) = lambda^2 - (a + d) lambda + (ad - bc); slips flip the sign of s or add bc; b, c non-zero and s, p, q non-zero keep slips distinct from the key. |
| `families[0].widget.answer` | KEY {poly(lam; 1, -s, p)} | correct | det(A - lambda I) = lambda^2 - (a + d) lambda + (ad - bc); slips flip the sign of s or add bc; b, c non-zero and s, p, q non-zero keep slips distinct from the key. |
| `families[0].wrong[sign-of-sum]` | SLIP {poly(lam; 1, s, p)} \| The middle coefficient is minus the diagonal sum: $-({s})$, which is ${-s}$. | correct | det(A - lambda I) = lambda^2 - (a + d) lambda + (ad - bc); slips flip the sign of s or add bc; b, c non-zero and s, p, q non-zero keep slips distinct from the key. |
| `families[0].wrong[added-bc]` | SLIP {poly(lam; 1, -s, q)} \| The constant is $\det\mathbf{{A}} = ad - bc$, so subtract $bc = {bc}$. | correct | det(A - lambda I) = lambda^2 - (a + d) lambda + (ad - bc); slips flip the sign of s or add bc; b, c non-zero and s, p, q non-zero keep slips distinct from the key. |
| `families[0].solution[0]` | The diagonal sum is ${a}{d:+} = {s}$ and $\det\mathbf{{A}} = {ad} - {bc:()} = {p}$. | correct | det(A - lambda I) = lambda^2 - (a + d) lambda + (ad - bc); slips flip the sign of s or add bc; b, c non-zero and s, p, q non-zero keep slips distinct from the key. |
| `families[0].solution[1]` | So $\det(\mathbf{{A}} - \lambda\mathbf{{I}}) = {poly(lam; 1, -s, p)}$. | correct | det(A - lambda I) = lambda^2 - (a + d) lambda + (ad - bc); slips flip the sign of s or add bc; b, c non-zero and s, p, q non-zero keep slips distinct from the key. |
| `families[1].prompt` | Find the two eigenvalues of $\mathbf{{A}} = \begin{{pmatrix}} {a} & {b} \\ {c} & {d} \end{{pmatrix}}$. | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].let/where` | let {"l2": "l1 + gp", "g": "gp - t", "a": "l1 + t", "d": "l1 + gp - t", "b": "sg*if(sw == 0, t, gp - t)", "c": "sg*if(sw == 0, gp - t, t)", "s": "l1 … | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].widget.answer` | KEY ['{l1}', '{l2}'] | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].widget.accept` | ${l1}$ and ${l2}$, in either order | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].wrong[diagonal-entries]` | SLIP {a}, {d} \| Those are the diagonal entries. A triangular matrix shows its eigenvalues there, but this one is not triangular. | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].wrong[signs-flipped]` | SLIP {-l1}, {-l2} \| Each factor $\lambda - r$ gives the root $r$, so check the signs of your roots. | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].solution[0]` | The diagonal sum is ${s}$ and $\det\mathbf{{A}} = {ad} - {bc:()} = {p}$. | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].solution[1]` | So ${poly(lam; 1, -s, p)} = 0$, which is $(\lambda{-l1:+})(\lambda{-l2:+}) = 0$. | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[1].solution[2]` | The eigenvalues are ${l1}$ and ${l2}$. | correct | With a = l1 + t, d = l1 + gp - t, bc = t(gp - t): trace 2 l1 + gp, det l1(l1 + gp); exhaustive check over the ranges in concepts-r2 script "fluency both-eigenvalues". |
| `families[2].prompt` | $\mathbf{{A}} = \begin{{pmatrix}} {a} & {b} \\ {c} & {d} \end{{pmatrix}}$ has the eigenvalue ${l}$. Its eigenvector is $(1, v)$. Find $v$ as a fracti… | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |
| `families[2].let/where` | let {"am": "a - l", "g": "gcd(abs(l - a), abs(b))", "d": "l - b*n/gcd(abs(l - a), abs(b))", "c": "(l - a)*n/gcd(abs(l - a), abs(b))", "key": "(l - a)… | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |
| `families[2].widget.answer` | KEY {key} | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |
| `families[2].widget.accept` | ${key:frac}$, or a decimal within 0.0005 | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |
| `families[2].wrong[sign-slip]` | SLIP {flip} \| Row 1 says ${am}{b:+c}v = 0$, so $v = {-am} \div {b:()}$. Check the sign. | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |
| `families[2].wrong[upside-down]` | SLIP {inv} when abs(am) != abs(b) \| You divided the wrong way round. Divide ${-am}$ by ${b}$, the number in front of $v$. | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |
| `families[2].solution[0]` | With $\lambda = {l}$, row 1 of $\mathbf{{A}} - \lambda\mathbf{{I}}$ is $({am}, {b})$. | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |
| `families[2].solution[1]` | With $v_1 = 1$ it says ${am}{b:+c}v = 0$, so $v = {key:frac}$. | correct | Row 1 of A - l I: (a - l) + b v = 0, v = (l - a)/b; row 2 consistent by construction of c, d; exhaustive check in concepts-r2 script "fluency eigenvector". |

## l3-eigenbasis.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | In eigen-coordinates a diagonalisable matrix is just stretches: $(c_1, c_2) \mapsto (\lambda_1 c_1, \lambda_2 c_2)$. | correct | Strang 6.2: A = X Lambda X^-1, A^k = X Lambda^k X^-1, defective matrices. |
| `summary.ideas[1]` | Put the eigenvectors in the columns of $\mathbf{X}$ and the eigenvalues, in the same order, in $\boldsymbol{\Lambda}$: $\mathbf{A} = \mathbf{X}\bolds… | correct | Strang 6.2: A = X Lambda X^-1, A^k = X Lambda^k X^-1, defective matrices. |
| `summary.ideas[2]` | Powers come cheap: $\mathbf{A}^k = \mathbf{X}\boldsymbol{\Lambda}^k\mathbf{X}^{-1}$. A matrix with too few independent eigenvectors, like a shear, ca… | correct | Strang 6.2: A = X Lambda X^-1, A^k = X Lambda^k X^-1, defective matrices. |
| `summary.formula` | \mathbf{A} = \mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1}, \qquad \mathbf{A}^k = \mathbf{X}\boldsymbol{\Lambda}^k\mathbf{X}^{-1} \| $\mathbf{X}^{-1}… | correct | Strang 6.2: A = X Lambda X^-1, A^k = X Lambda^k X^-1, defective matrices. |
| `summary.trap` | $\boldsymbol{\Lambda}$ must list the eigenvalues in the order of the columns of $\mathbf{X}$, and the product is $\mathbf{X}\boldsymbol{\Lambda}\math… | correct | Strang 6.2: A = X Lambda X^-1, A^k = X Lambda^k X^-1, defective matrices. |
| `objectives[0]` | Diagonalise a matrix and use it to compute powers quickly. | correct | Strang 6.2: A = X Lambda X^-1, A^k = X Lambda^k X^-1, defective matrices. |
| `objectives[1]` | Read a matrix as two stretches in its eigenvector basis. | correct | Strang 6.2: A = X Lambda X^-1, A^k = X Lambda^k X^-1, defective matrices. |
| `screens[0].title` | A grid made of eigenvectors | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].prose` | $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ triples $\mathbf{x}_1 = (1, 1)$ and keeps $\mathbf{x}_2 = (1, -1)$. The grid is built fro… | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].question` | Drag the head of $\mathbf{w}$ to $\mathbf{A}\mathbf{u}$. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].widget.wrong[triple-u]` | SLIP {'x': [8.7, 9.3], 'y': [2.7, 3.3]} | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].widget.wrong[coords]` | SLIP {'x': [5.7, 6.3], 'y': [0.7, 1.3]} | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].widget.wrong[swapped]` | SLIP {'x': [4.7, 5.3], 'y': [-1.3, -0.7]} | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].widget.points` | KEY target [7, 5] tol 0.3 | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].hints[0]` | hint (nudge): Work in grid steps: what happens to the 2 steps along $\mathbf{x}_1$, and to the 1 step along $\mathbf{x}_2$? | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].hints[1]` | hint (point): The 2 steps along $\mathbf{x}_1$ become 6. The step along $\mathbf{x}_2$ stays 1. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].hints[2]` | hint (step): $6\mathbf{x}_1 + 1\mathbf{x}_2 = (6, 6) + (1, -1) = (7, 5)$. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].feedback.correct` | $\mathbf{A}\mathbf{u} = 6\mathbf{x}_1 + \mathbf{x}_2 = (7, 5)$. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].feedback.generic` | Not quite right. Count grid steps: triple the $\mathbf{x}_1$ steps, keep the $\mathbf{x}_2$ step. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].feedback.byKey.triple-u` | You tripled all of $\mathbf{u}$. Only the $\mathbf{x}_1$ part is tripled; the $\mathbf{x}_2$ part stays. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].feedback.byKey.coords` | $(6, 1)$ are the grid steps of $\mathbf{A}\mathbf{u}$, not its coordinates. Walk 6 along $\mathbf{x}_1$, then 1 along $\mathbf{x}_2$. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].feedback.byKey.swapped` | You tripled the $\mathbf{x}_2$ step. $\mathbf{A}$ triples $\mathbf{x}_1 = (1, 1)$ and keeps $\mathbf{x}_2$. | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[0].explain.text` | In grid steps $\mathbf{u}$ is $(2, 1)$ and $\mathbf{A}\mathbf{u}$ is $(6, 1)$: only the $\mathbf{x}_1$ count changes. Converting back gives $6(1, 1) … | correct | u = (3,1) = 2(1,1) + 1(1,-1); Au = 6(1,1) + (1,-1) = (7,5); slips (9,3), (6,1), (5,-1). |
| `screens[1].prose` | The grid steps are the **eigen-coordinates** $(c_1, c_2)$: $\mathbf{u} = c_1\mathbf{x}_1 + c_2\mathbf{x}_2$. Drag $\mathbf{u}$ and compare its eigen-… | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].question` | In eigen-coordinates, what does $\mathbf{A}$ do to $(c_1, c_2)$? | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].widget.options[right].text` | KEY $(c_1, c_2) \mapsto (3c_1, c_2)$ | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].widget.options[both].text` | option $(c_1, c_2) \mapsto (3c_1, 3c_2)$ | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].widget.options[both].why` | Only the $\mathbf{x}_1$ count is tripled. At $\mathbf{u} = (2, 0)$ the caption reads $(1, 1)$ then $(3, 1)$, not $(3, 3)$. | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].widget.options[std].text` | option $(c_1, c_2) \mapsto (2c_1 + c_2, c_1 + 2c_2)$ | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].widget.options[std].why` | That is $\mathbf{A}$ in ordinary coordinates. In eigen-coordinates the mixing disappears. | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].widget.options[swap].text` | option $(c_1, c_2) \mapsto (c_1, 3c_2)$ | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].widget.options[swap].why` | The tripled direction is $\mathbf{x}_1 = (1, 1)$, which is the first coordinate. | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].feedback.correct` | In eigen-coordinates $\mathbf{A}$ is just two stretches: by 3 and by 1. | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].feedback.generic` | Not quite right. Read both pairs in the caption for a few positions of $\mathbf{u}$. | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[1].explain.text` | Each count is multiplied by its own eigenvalue and nothing mixes. In the eigenbasis, $\mathbf{A}$ is the diagonal matrix $\begin{pmatrix} 3 & 0 \\ 0 … | correct | c1 = (x + y)/2, c2 = (x - y)/2; A triples c1 and keeps c2: in the eigenbasis A is diag(3, 1). |
| `screens[2].title` | Diagonalisation | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].prose` | Read $\mathbf{A}$ as three moves. $\mathbf{X}^{-1}$ turns $\mathbf{u}$ into eigen-coordinates, $\boldsymbol{\Lambda}$ stretches them, and $\mathbf{X}… | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].question` | Fill in $\mathbf{X}^{-1}$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].widget.rows[0][1]` | KEY cell row 1 = 0.5 | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].widget.rows[0][2]` | KEY cell row 1 = 0.5 | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].widget.rows[1][1]` | KEY cell row 2 = 0.5 | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].widget.rows[1][2]` | KEY cell row 2 = -0.5 | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].hints[0]` | hint (nudge): For a $2 \times 2$ inverse, swap the diagonal, negate the off-diagonal, and divide by the determinant. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].hints[1]` | hint (point): $\det\mathbf{X} = (1)(-1) - (1)(1) = -2$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].hints[2]` | hint (step): $\frac{1}{-2}\begin{pmatrix} -1 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 0.5 & 0.5 \\ 0.5 & -0.5 \end{pmatrix}$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].feedback.correct` | $\mathbf{X}^{-1} = \begin{pmatrix} 0.5 & 0.5 \\ 0.5 & -0.5 \end{pmatrix}$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].feedback.generic` | Not quite right. Use the $2 \times 2$ inverse with $\det\mathbf{X} = -2$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].feedback.byKey.r0c1` | Top left: $-1$ divided by $-2$ is $0.5$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].feedback.byKey.r0c2` | Top right: $-1$ divided by $-2$ is $0.5$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].feedback.byKey.r1c1` | Bottom left: $-1$ divided by $-2$ is $0.5$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].feedback.byKey.r1c2` | Bottom right: the swapped entry is 1, and $1 / (-2) = -0.5$. | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[2].explain.text` | $\det\mathbf{X} = -2$, so $\mathbf{X}^{-1} = \begin{pmatrix} 0.5 & 0.5 \\ 0.5 & -0.5 \end{pmatrix}$. Its rows give the eigen-coordinates you watched:… | correct | X = (1 1; 1 -1), det -2, inverse (0.5 0.5; 0.5 -0.5) by the 2 by 2 adjugate formula. |
| `screens[3].prose` | Square it: $\mathbf{A}^2 = \mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1}\mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1}$. The middle $\mathbf{X}^{-1}\m… | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].question` | Multiply out the top row of $\mathbf{X}\boldsymbol{\Lambda}^2\mathbf{X}^{-1}$. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].widget.rows[0][1]` | KEY cell $(\mathbf{A}^2)_{11}$ = 5 | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].widget.rows[1][1]` | KEY cell $(\mathbf{A}^2)_{12}$ = 4 | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].hints[0]` | hint (nudge): Do $\mathbf{X}\boldsymbol{\Lambda}^2$ first: it scales column 1 of $\mathbf{X}$ by 9. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].hints[1]` | hint (point): Row 1 of $\mathbf{X}\boldsymbol{\Lambda}^2$ is $(9, 1)$. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].hints[2]` | hint (step): $(9, 1)$ times the columns of $\mathbf{X}^{-1}$: $9(0.5) + 1(0.5) = 5$ and $9(0.5) + 1(-0.5) = 4$. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].feedback.correct` | Top row $(5, 4)$, the same as $\mathbf{A}\mathbf{A}$. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].feedback.generic` | Not quite right. Scale the columns of $\mathbf{X}$ by 9 and 1, then multiply by $\mathbf{X}^{-1}$. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].feedback.byKey.r0c1` | $9 \times 0.5 + 1 \times 0.5 = 5$. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].feedback.byKey.r1c1` | $9 \times 0.5 + 1 \times (-0.5) = 4$. | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[3].explain.text` | Row 1 of $\mathbf{X}\boldsymbol{\Lambda}^2$ is $(9, 1)$, and $(9, 1)\mathbf{X}^{-1} = (5, 4)$. Directly, row 1 of $\mathbf{A}\mathbf{A}$ is $(4 + 1, … | correct | X Lambda^2 X^-1 top row (9,1) X^-1 = (5,4) = top row of AA. |
| `screens[4].prose` | Now $\mathbf{A}^{10}$. Multiplying directly takes nine matrix products. The eigen route needs only $3^{10} = 59049$ and $1^{10} = 1$, then one sandwi… | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].question` | What is the top row of $\mathbf{A}^{10}$? | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].widget.rows[0][1]` | KEY cell $(\mathbf{A}^{10})_{11}$ = 29525 | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].widget.rows[1][1]` | KEY cell $(\mathbf{A}^{10})_{12}$ = 29524 | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].hints[0]` | hint (nudge): Same pattern as the last screen, with 59049 in place of 9. | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].hints[1]` | hint (point): Row 1 of $\mathbf{X}\boldsymbol{\Lambda}^{10}$ is $(59049, 1)$. | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].hints[2]` | hint (step): $59049 \times 0.5 + 1 \times 0.5 = 29525$ and $59049 \times 0.5 - 1 \times 0.5 = 29524$. | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].feedback.correct` | Top row $(29525, 29524)$. | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].feedback.generic` | Not quite right. Halve $59049 + 1$ and $59049 - 1$. | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].feedback.byKey.r0c1` | $(59049 + 1)/2 = 29525$. | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].feedback.byKey.r1c1` | $(59049 - 1)/2 = 29524$. | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[4].explain.text` | In general $\mathbf{A}^k = \frac{1}{2}\begin{pmatrix} 3^k + 1 & 3^k - 1 \\ 3^k - 1 & 3^k + 1 \end{pmatrix}$. For $k = 10$ that gives 29525 and 29524,… | correct | 3^10 = 59049; A^10 = (1/2)(3^10 + 1, 3^10 - 1; ...) = (29525 29524; ...); integer matrix power in concepts-r2 script "l3 s4". |
| `screens[5].prose` | The shear $\mathbf{S} = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ has $\lambda = 1$ twice, and every eigenvector lies along $(1, 0)$. Try to buil… | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].question` | Why can $\mathbf{S}$ not be diagonalised? | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].widget.options[right].text` | KEY Its eigenvectors all lie on one line, so no invertible $\mathbf{X}$ exists | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].widget.options[repeat].text` | option A repeated eigenvalue can never be diagonalised | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].widget.options[repeat].why` | $2\mathbf{I}$ has $\lambda = 2$ twice and is already diagonal. A repeat is fine when there are two independent eigenvectors. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].widget.options[noeig].text` | option $\mathbf{S}$ has no eigenvalues | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].widget.options[noeig].why` | $\mathbf{S} - \mathbf{I}$ sends $(1, 0)$ to $\mathbf{0}$, so $\lambda = 1$ is an eigenvalue. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].widget.options[zero].text` | option $\boldsymbol{\Lambda}$ would need a 0 on its diagonal | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].widget.options[zero].why` | $\boldsymbol{\Lambda} = \mathbf{I}$ here, with no zero. The block is $\mathbf{X}$, not $\boldsymbol{\Lambda}$. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].hints[0]` | hint (nudge): What is $\det\mathbf{X}$ for the $\mathbf{X}$ shown? | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].hints[1]` | hint (point): Both columns of $\mathbf{X}$ lie along $(1, 0)$. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].hints[2]` | hint (step): $\det\mathbf{X} = 0$, so $\mathbf{X}^{-1}$ does not exist. With only one eigen-direction there is no second column to choose. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].feedback.correct` | Two eigenvectors on one line make $\det\mathbf{X} = 0$. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].feedback.generic` | Not quite right. Check whether the $\mathbf{X}$ shown can be inverted. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].feedback.byKey.repeat` | You blamed the repeated eigenvalue. $2\mathbf{I}$ repeats $\lambda = 2$ yet has two eigen-directions. | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[5].explain.text` | A $2 \times 2$ matrix needs two independent eigenvectors to fill $\mathbf{X}$. The shear has only one direction, so any $\mathbf{X}$ built from its e… | correct | Strang 6.2: n independent eigenvectors needed; the shear has a one-dimensional eigenspace, so det X = 0. |
| `screens[6].prose` | $\mathbf{A} = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$ has eigenvalue 5 with $(1, 1)$ and eigenvalue 2 with $(1, -2)$. So $\mathbf{X} = \begin{p… | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].question` | Which product gives back $\mathbf{A}$? | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].widget.options[right].text` | KEY $\mathbf{X}\,\mathrm{diag}(5, 2)\,\mathbf{X}^{-1}$ | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].widget.options[order].text` | option $\mathbf{X}\,\mathrm{diag}(2, 5)\,\mathbf{X}^{-1}$ | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].widget.options[order].why` | You put 2 first, but column 1 of $\mathbf{X}$ is $(1, 1)$, whose eigenvalue is 5. This product is $\begin{pmatrix} 3 & -1 \\ -2 & 4 \end{pmatrix}$. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].widget.options[flip].text` | option $\mathbf{X}^{-1}\,\mathrm{diag}(5, 2)\,\mathbf{X}$ | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].widget.options[flip].why` | You reversed the outer factors. That product is $\begin{pmatrix} 4 & 2 \\ 1 & 3 \end{pmatrix}$, the transpose of $\mathbf{A}$ here. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].widget.options[bare].text` | option $\mathrm{diag}(5, 2)$ on its own | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].widget.options[bare].why` | $\boldsymbol{\Lambda}$ is $\mathbf{A}$ in eigen-coordinates. In ordinary coordinates you must convert in and out. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].hints[0]` | hint (nudge): The right-most factor acts first. It should turn $\mathbf{u}$ into eigen-coordinates. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].hints[1]` | hint (point): Column $i$ of $\mathbf{X}$ must sit with the $i$-th diagonal entry of $\boldsymbol{\Lambda}$. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].hints[2]` | hint (step): $\mathbf{X}^{-1}$ first, then $\mathrm{diag}(5, 2)$ in column order, then $\mathbf{X}$. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].feedback.correct` | $\mathbf{X}\,\mathrm{diag}(5, 2)\,\mathbf{X}^{-1} = \mathbf{A}$. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].feedback.generic` | Not quite right. Match the eigenvalue order to the columns of $\mathbf{X}$, and let $\mathbf{X}^{-1}$ act first. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].feedback.byKey.order` | You ordered the eigenvalues differently from the columns. Each $\lambda_i$ must sit under its own eigenvector $\mathbf{x}_i$. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].feedback.byKey.flip` | You wrote $\mathbf{X}^{-1}\boldsymbol{\Lambda}\mathbf{X}$. That converts the wrong way round. | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[6].explain.text` | $\mathbf{A}\mathbf{X} = \mathbf{X}\boldsymbol{\Lambda}$ holds column by column only when $\lambda_i$ sits under $\mathbf{x}_i$. Then multiplying on t… | correct | X = (1 1; 1 -2): X diag(5,2) X^-1 = A; diag(2,5) gives (3 -1; -2 4); X^-1 diag(5,2) X = A^T. concepts-r2 script "l3 s6". |
| `screens[7].prose` | Stack the eigenvector equations side by side. Column $i$ of $\mathbf{A}\mathbf{X}$ is $\mathbf{A}\mathbf{x}_i$, and column $i$ of $\mathbf{X}\boldsym… | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].question` | What is column 2 of $\mathbf{X}\boldsymbol{\Lambda}$? | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].widget.options[right].text` | KEY $\lambda_2\mathbf{x}_2$ | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].widget.options[l1].text` | option $\lambda_1\mathbf{x}_2$ | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].widget.options[l1].why` | Column 2 of $\boldsymbol{\Lambda}$ has $\lambda_2$ in row 2 and 0 elsewhere, so it picks $\lambda_2$. | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].widget.options[x1].text` | option $\lambda_2\mathbf{x}_1$ | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].widget.options[x1].why` | $\mathbf{X}$ times column 2 of $\boldsymbol{\Lambda}$ takes $\lambda_2$ copies of column 2 of $\mathbf{X}$, which is $\mathbf{x}_2$. | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].widget.options[plain].text` | option $\mathbf{x}_2$ | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].widget.options[plain].why` | $\boldsymbol{\Lambda}$ scales each column of $\mathbf{X}$ by its eigenvalue. | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].feedback.correct` | $\mathbf{X}\boldsymbol{\Lambda}$ scales column $i$ of $\mathbf{X}$ by $\lambda_i$. | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].feedback.generic` | Not quite right. Multiply $\mathbf{X}$ by column 2 of $\boldsymbol{\Lambda}$, which is $(0, \lambda_2)$. | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[7].explain.text` | $\mathbf{X}(0, \lambda_2) = \lambda_2\mathbf{x}_2$. So $\mathbf{X}\boldsymbol{\Lambda}$ has columns $\lambda_1\mathbf{x}_1$ and $\lambda_2\mathbf{x}_… | correct | AX = X Lambda column by column (Strang 6.2). |
| `screens[8].prose` | You found $\mathbf{A}^2$ and $\mathbf{A}^{10}$ by powering only $\boldsymbol{\Lambda}$. Now justify it for any power $k$. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].question` | Put the lines of the derivation in order. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].widget.answer` | KEY ['sq', 'assoc', 'cancel', 'k', 'diag'] | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].widget.lines[sq]` | step 1: $\mathbf{A}^2 = (\mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1})(\mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1})$, by diagonalisation | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].widget.lines[assoc]` | step 2: $= \mathbf{X}\boldsymbol{\Lambda}(\mathbf{X}^{-1}\mathbf{X})\boldsymbol{\Lambda}\mathbf{X}^{-1}$, regrouping the product | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].widget.lines[cancel]` | step 3: $= \mathbf{X}\boldsymbol{\Lambda}^2\mathbf{X}^{-1}$, since $\mathbf{X}^{-1}\mathbf{X} = \mathbf{I}$ | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].widget.lines[k]` | step 4: $\mathbf{A}^k = \mathbf{X}\boldsymbol{\Lambda}^k\mathbf{X}^{-1}$, since each extra factor cancels one more pair | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].widget.lines[diag]` | step 5: $\boldsymbol{\Lambda}^k = \mathrm{diag}(\lambda_1^k, \lambda_2^k)$, since a diagonal matrix powers entry by entry | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].hints[0]` | hint (nudge): Start with two copies of $\mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1}$ side by side. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].hints[1]` | hint (point): The inner $\mathbf{X}^{-1}\mathbf{X}$ is what disappears. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].hints[2]` | hint (step): Write $\mathbf{A}^2$, regroup, cancel to $\mathbf{I}$, extend to $k$, then power the diagonal. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].feedback.correct` | $\mathbf{A}^k = \mathbf{X}\boldsymbol{\Lambda}^k\mathbf{X}^{-1}$: only the eigenvalues get powered. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].feedback.generic` | Not quite right. Each line should follow from the one before. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].feedback.byKey.cancel` | You need the regrouping first, so that $\mathbf{X}^{-1}\mathbf{X}$ sits together. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].feedback.byKey.k` | The general $k$ comes after you have seen one pair cancel. | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[8].explain.text` | Between neighbouring copies, $\mathbf{X}^{-1}\mathbf{X} = \mathbf{I}$ drops out, so $k$ copies leave $\mathbf{X}\boldsymbol{\Lambda}^k\mathbf{X}^{-1}… | correct | Telescoping X^-1 X = I; a diagonal matrix powers entry by entry. |
| `screens[9].title` | Ten years of credit migration | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].prose` | A loan is rated Good or Bad each year. Column $j$ of $\mathbf{P} = \begin{pmatrix} 0.95 & 0.1 \\ 0.05 & 0.9 \end{pmatrix}$ gives next year's chances … | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].question` | What is the chance that a Good loan is Bad after 10 years? | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].widget.answer` | KEY 0.2677 | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].widget.accept` | 0.2677 ± 0.001: $(1 - 0.85^{10})/3$. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].widget.wrong[add]` | SLIP 0.5 | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].widget.wrong[no-cure]` | SLIP 0.4013 | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].widget.wrong[limit]` | SLIP 0.3333 | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].widget.wrong[one-year]` | SLIP 0.05 | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].hints[0]` | hint (nudge): You need the entry in row Bad, column Good of $\mathbf{P}^{10}$. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].hints[1]` | hint (point): Row 2 of $\mathbf{X}\boldsymbol{\Lambda}^{10}$ is $(1, -0.1969)$. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].hints[2]` | hint (step): Times column 1 of $\mathbf{X}^{-1}$, $(\tfrac{1}{3}, \tfrac{1}{3})$: $\tfrac{1}{3} - \tfrac{0.1969}{3} \approx 0.2677$. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].feedback.correct` | $(1 - 0.85^{10})/3 \approx 0.268$. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].feedback.generic` | Not quite right. Read the (Bad, Good) entry of $\mathbf{X}\boldsymbol{\Lambda}^{10}\mathbf{X}^{-1}$. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].feedback.byKey.add` | You added the yearly 5% ten times. Chances do not add across years, and Bad loans can recover. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].feedback.byKey.no-cure` | $1 - 0.95^{10}$ assumes a loan that turns Bad stays Bad. $\mathbf{P}$ lets 10% recover each year. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].feedback.byKey.limit` | $\tfrac{1}{3}$ is the long-run share, reached as $k$ grows. After 10 years $0.85^{10}$ has not yet died away. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].feedback.byKey.one-year` | 0.05 is the chance for one year. You need ten. | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `screens[9].explain.text` | $\mathbf{P}^{10}$ has (Bad, Good) entry $\tfrac{1}{3}(1 - 0.85^{10}) = \tfrac{1}{3}(1 - 0.1969) \approx 0.268$. As $k$ grows, $0.85^k \to 0$ and the … | correct | P = (0.95 0.1; 0.05 0.9): eigenpairs (1; (2,1)), (0.85; (1,-1)); (P^10)_{Bad,Good} = (1 - 0.85^10)/3 = 0.2677; slips 0.5, 0.4013, 1/3, 0.05. concepts-r2 script "l3 s9". |
| `quiz[0].prose` | $\mathbf{A}$ has eigenvalue 2 with $(1, 0)$ and eigenvalue 3 with $(1, 1)$. We take $\mathbf{X} = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].question` | Which $\boldsymbol{\Lambda}$ makes $\mathbf{A} = \mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1}$? | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].widget.options[right].text` | KEY $\begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$ | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].widget.options[swap].text` | option $\begin{pmatrix} 3 & 0 \\ 0 & 2 \end{pmatrix}$ | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].widget.options[swap].why` | Column 1 of $\mathbf{X}$ is $(1, 0)$, whose eigenvalue is 2. The order must match. | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].widget.options[x].text` | option $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].widget.options[x].why` | That is $\mathbf{X}$ itself. $\boldsymbol{\Lambda}$ is diagonal and holds the eigenvalues. | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].feedback.correct` | $\mathrm{diag}(2, 3)$, in the order of the columns of $\mathbf{X}$. | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].feedback.generic` | Not quite right. Match each eigenvalue to its column. | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[0].explain.text` | Column 1 of $\mathbf{X}$ is $(1, 0)$, which goes with 2, and column 2 is $(1, 1)$, which goes with 3. So $\boldsymbol{\Lambda} = \mathrm{diag}(2, 3)$. | correct | Column i of X pairs with entry i of Lambda. |
| `quiz[1].prose` | $\mathbf{A} = \mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1}$ with $\boldsymbol{\Lambda} = \mathrm{diag}(2, -1)$. | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].question` | What are the eigenvalues of $\mathbf{A}^4$? | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].widget.options[right].text` | KEY $16$ and $1$ | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].widget.options[times].text` | option $8$ and $-4$ | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].widget.options[times].why` | You multiplied by 4. $\mathbf{A}^4 = \mathbf{X}\boldsymbol{\Lambda}^4\mathbf{X}^{-1}$ raises each eigenvalue to the fourth power. | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].widget.options[sign].text` | option $16$ and $-1$ | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].widget.options[sign].why` | $(-1)^4 = 1$: an even power removes the sign. | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].widget.options[same].text` | option $2$ and $-1$ | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].widget.options[same].why` | $\mathbf{A}^4$ has the same eigenvectors, but its eigenvalues are powered. | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].feedback.correct` | $2^4 = 16$ and $(-1)^4 = 1$. | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].feedback.generic` | Not quite right. Power each diagonal entry of $\boldsymbol{\Lambda}$. | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[1].explain.text` | $\mathbf{A}^4 = \mathbf{X}\boldsymbol{\Lambda}^4\mathbf{X}^{-1}$ and $\boldsymbol{\Lambda}^4 = \mathrm{diag}(16, 1)$. The eigenvectors stay the same. | correct | A^4 = X Lambda^4 X^-1: 2^4 = 16, (-1)^4 = 1. |
| `quiz[2].prose` | $\mathbf{A} = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix} = \mathbf{X}\,\mathrm{diag}(4, 2)\,\mathbf{X}^{-1}$, with $\mathbf{X} = \begin{pmatrix} 1 … | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].question` | What is the top-left entry of $\mathbf{A}^3$? | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].widget.answer` | KEY 36 | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].widget.accept` | 36: $(4^3 + 2^3)/2$. | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].widget.wrong[entry]` | SLIP 27 | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].widget.wrong[half]` | SLIP 72 | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].widget.wrong[sum]` | SLIP 216 | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].feedback.correct` | $(64 + 8)/2 = 36$. | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].feedback.generic` | Not quite right. Row 1 of $\mathbf{X}\boldsymbol{\Lambda}^3$ is $(64, 8)$; then use $\mathbf{X}^{-1}$. | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].feedback.byKey.entry` | You cubed the entry 3. Matrix powers do not work entry by entry. | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].feedback.byKey.half` | You forgot the $\tfrac{1}{2}$ in $\mathbf{X}^{-1}$. | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].feedback.byKey.sum` | $216 = 6^3$ cubes the sum of the eigenvalues. Cube each one: 64 and 8. | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[2].explain.text` | Row 1 of $\mathbf{X}\,\mathrm{diag}(64, 8)$ is $(64, 8)$, and column 1 of $\mathbf{X}^{-1}$ is $(0.5, 0.5)$. So the entry is $32 + 4 = 36$. Direct: $… | correct | (4^3 + 2^3)/2 = 36; A^2 top row (10,6); slips 27, 72, 216. |
| `quiz[3].prose` | One of these matrices cannot be diagonalised. | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].question` | Which one? | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].widget.options[right].text` | KEY $\begin{pmatrix} 4 & 1 \\ 0 & 4 \end{pmatrix}$ | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].widget.options[scalar].text` | option $\begin{pmatrix} 4 & 0 \\ 0 & 4 \end{pmatrix}$ | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].widget.options[scalar].why` | It repeats 4, but every vector is an eigenvector. It is already diagonal. | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].widget.options[distinct].text` | option $\begin{pmatrix} 4 & 1 \\ 0 & 3 \end{pmatrix}$ | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].widget.options[distinct].why` | Its eigenvalues 4 and 3 differ, so it has two independent eigenvectors. | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].widget.options[swap].text` | option $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].widget.options[swap].why` | Eigenvalues 1 and $-1$, with $(1, 1)$ and $(1, -1)$: two directions. | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].feedback.correct` | $\begin{pmatrix} 4 & 1 \\ 0 & 4 \end{pmatrix}$ repeats 4 with only the direction $(1, 0)$. | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].feedback.generic` | Not quite right. Look for a repeated eigenvalue with a single eigen-direction. | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |
| `quiz[3].explain.text` | For $\begin{pmatrix} 4 & 1 \\ 0 & 4 \end{pmatrix}$, $\mathbf{A} - 4\mathbf{I}$ has row $(0, 1)$, forcing $v_2 = 0$. One direction cannot fill a $2 \t… | correct | A - 4I = (0 1; 0 0) forces v2 = 0: one direction. |

## l4-where-it-settles.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | Repeated multiplication $\mathbf{M}^k\mathbf{s}_0$ multiplies each eigenvector part by $\lambda^k$. For a Markov matrix the part with $\lambda = 1$ s… | correct | Strang 10.3 (Markov matrices); Norris, Markov Chains 1.8 (convergence needs the other eigenvalues inside the unit circle). |
| `summary.ideas[1]` | A Markov matrix (columns adding to 1) always has eigenvalue 1. Its eigenvector, scaled to add to 1, is the steady state. | correct | Strang 10.3 (Markov matrices); Norris, Markov Chains 1.8 (convergence needs the other eigenvalues inside the unit circle). |
| `summary.ideas[2]` | The next eigenvalue sets the speed: the gap shrinks by $\|\lambda_2\|$ each step. With $\|\lambda_2\| = 1$, as in a swap, it never settles. | correct | Strang 10.3 (Markov matrices); Norris, Markov Chains 1.8 (convergence needs the other eigenvalues inside the unit circle). |
| `summary.formula` | \mathbf{M}^k\mathbf{s}_0 = c_1\mathbf{x}_1 + c_2\lambda_2^k\mathbf{x}_2 \to c_1\mathbf{x}_1 \| For a Markov matrix, $\lambda_1 = 1$ and $c_1\mathbf{x… | correct | Strang 10.3 (Markov matrices); Norris, Markov Chains 1.8 (convergence needs the other eigenvalues inside the unit circle). |
| `summary.trap` | An eigenvector from software has length 1, not sum 1: rescale before reading it as shares. And when every other eigenvalue has $\|\lambda\| < 1$, the… | correct | Strang 10.3 (Markov matrices); Norris, Markov Chains 1.8 (convergence needs the other eigenvalues inside the unit circle). |
| `objectives[0]` | Find a steady state as the eigenvector with eigenvalue 1. | correct | Strang 10.3 (Markov matrices); Norris, Markov Chains 1.8 (convergence needs the other eigenvalues inside the unit circle). |
| `objectives[1]` | Use the other eigenvalues to judge how fast a chain settles, or whether it does. | correct | Strang 10.3 (Markov matrices); Norris, Markov Chains 1.8 (convergence needs the other eigenvalues inside the unit circle). |
| `screens[0].title` | Where do the shares go? | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].prose` | Each month broker X keeps 90% of its clients and loses 10% to broker Y. Y keeps 80% and loses 20% to X. After $k$ months the shares are $\mathbf{M}^k… | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].question` | Where do the shares settle? | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].widget.options[right].text` | KEY About $\tfrac{2}{3}$ for X and $\tfrac{1}{3}$ for Y, from any start | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].widget.options[start].text` | option It depends on the starting split | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].widget.options[start].why` | Set the start to 0 and slide $k$ to 25. X still ends near 0.667. | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].widget.options[half].text` | option Half each | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].widget.options[half].why` | X wins 20% of Y's clients but loses only 10% of its own, so an equal split tips towards X. | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].widget.options[all].text` | option X ends up with every client | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].widget.options[all].why` | Y keeps winning 10% of X's clients each month. The flows balance before X takes everything. | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].feedback.correct` | Every start drifts to $(\tfrac{2}{3}, \tfrac{1}{3})$. | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].feedback.generic` | Not quite right. Slide $k$ to the end for two or three different starts. | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[0].explain.text` | Whatever the start, the bars approach 0.667 and 0.333. At that split X gains $0.2 \times \tfrac{1}{3}$ and loses $0.1 \times \tfrac{2}{3}$: the same … | correct | M = (0.9 0.2; 0.1 0.8): eigenvalues 1 and 0.7; M^k s0 = (2/3,1/3) + (a - 2/3) 0.7^k (1,-1); 11 starts iterated in concepts-r2 script "l4 s0". |
| `screens[1].title` | The steady state | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].prose` | The settled split $\mathbf{s}$ does not move: $\mathbf{M}\mathbf{s} = \mathbf{s}$. So it is an eigenvector with eigenvalue 1, called the **steady sta… | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].question` | Which vector solves $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$? | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].widget.options[right].text` | KEY $(2, 1)$ | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].widget.options[swap].text` | option $(1, 2)$ | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].widget.options[swap].why` | $(\mathbf{M} - \mathbf{I})(1, 2) = (-0.1 + 0.4, 0.1 - 0.4) = (0.3, -0.3)$, not $\mathbf{0}$. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].widget.options[other].text` | option $(1, -1)$ | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].widget.options[other].why` | $(\mathbf{M} - \mathbf{I})(1, -1) = (-0.3, 0.3)$. $(1, -1)$ is the eigenvector for 0.7, the other eigenvalue. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].widget.options[ones].text` | option $(1, 1)$ | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].widget.options[ones].why` | $(\mathbf{M} - \mathbf{I})(1, 1) = (0.1, -0.1)$. Rows of $\mathbf{M}$ do not add to 1; columns do. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].hints[0]` | hint (nudge): Row 1 of $\mathbf{M} - \mathbf{I}$ gives one equation in $s_1$ and $s_2$. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].hints[1]` | hint (point): Row 1: $-0.1s_1 + 0.2s_2 = 0$. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].hints[2]` | hint (step): So $s_1 = 2s_2$. With $s_2 = 1$ that is $(2, 1)$. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].feedback.correct` | $-0.1(2) + 0.2(1) = 0$, and row 2 agrees. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].feedback.generic` | Not quite right. Solve row 1 of $\mathbf{M} - \mathbf{I}$ for $s_1$ in terms of $s_2$. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].feedback.byKey.other` | You picked the other eigenvector. $(1, -1)$ goes with 0.7, not with 1. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[1].explain.text` | Row 1 says $0.1s_1 = 0.2s_2$: the clients X loses equal the clients it wins. So $s_1 = 2s_2$, and $(2, 1)$ is the direction of the steady state. | correct | (M - I) = (-0.1 0.2; 0.1 -0.2): s1 = 2 s2; option products recomputed. |
| `screens[2].prose` | $(2, 1)$ is only a direction: every multiple of it solves $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$. Shares must add to 1, which picks out o… | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].question` | What is the steady state, as shares? | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].widget.rows[0][1]` | KEY cell X = 0.6667 | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].widget.rows[1][1]` | KEY cell Y = 0.3333 | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].hints[0]` | hint (nudge): What do 2 and 1 add to? | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].hints[1]` | hint (point): Divide each entry by the total. | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].hints[2]` | hint (step): $(2, 1)/3 = (\tfrac{2}{3}, \tfrac{1}{3}) \approx (0.667, 0.333)$. | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].feedback.correct` | $(\tfrac{2}{3}, \tfrac{1}{3})$, the split the bars settled at. | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].feedback.generic` | Not quite right. Scale $(2, 1)$ so the entries add to 1. | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].feedback.byKey.r0c1` | Divide 2 by $2 + 1 = 3$: $\tfrac{2}{3} \approx 0.667$. | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].feedback.byKey.r1c1` | Divide 1 by 3: $\tfrac{1}{3} \approx 0.333$. | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[2].explain.text` | Dividing by the total $2 + 1 = 3$ gives $(\tfrac{2}{3}, \tfrac{1}{3})$. That matches the explore screen. Any other scaling is still an eigenvector, b… | correct | (2,1)/3 = (0.667, 0.333). |
| `screens[3].prose` | Split the start into eigenvectors: $(1, 0) = \tfrac{1}{3}(2, 1) + \tfrac{1}{3}(1, -1)$. Each month the first part stays, and the $(1, -1)$ part is mu… | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].question` | What is the smallest $k$ with X's share within 0.01 of $\tfrac{2}{3}$? | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].widget.answer` | KEY 10 | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].widget.accept` | 10: $\tfrac{1}{3}(0.7)^{10} \approx 0.0094$, while $k = 9$ gives 0.0135. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].widget.wrong[nine]` | SLIP 9 | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].widget.wrong[no-third]` | SLIP 13 | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].widget.wrong[linear]` | SLIP 4 | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].hints[0]` | hint (nudge): You need $\tfrac{1}{3}(0.7)^k < 0.01$. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].hints[1]` | hint (point): Slide $k$ and read the gap in the caption. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].hints[2]` | hint (step): $(0.7)^k < 0.03$. Since $(0.7)^9 \approx 0.040$ and $(0.7)^{10} \approx 0.028$, the answer is 10. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].feedback.correct` | $k = 10$: the gap is $\tfrac{1}{3}(0.7)^{10} \approx 0.0094$. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].feedback.generic` | Not quite right. Find where the caption's gap first drops below 0.01. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].feedback.byKey.nine` | At $k = 9$ the gap is $\tfrac{1}{3}(0.7)^9 \approx 0.0135$, still above 0.01. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].feedback.byKey.no-third` | You solved $(0.7)^k < 0.01$ and dropped the starting gap $\tfrac{1}{3}$. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].feedback.byKey.linear` | The gap does not fall by a fixed amount each month. It is multiplied by 0.7, so it shrinks ever more slowly. | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[3].explain.text` | The gap starts at $\tfrac{1}{3}$ and is multiplied by 0.7 each month. $\tfrac{1}{3}(0.7)^{9} \approx 0.0135$ and $\tfrac{1}{3}(0.7)^{10} \approx 0.00… | correct | (1,0) = (1/3)(2,1) + (1/3)(1,-1); gap (1/3)0.7^k: 0.0135 at 9, 0.0094 at 10; slips 9, 13 (0.7^k < 0.01), 4 (linear). |
| `screens[4].prose` | A different chain. Each month every client of X moves to Y and every client of Y moves to X. $\mathbf{P} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatri… | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].question` | Why does this chain never settle from $(1, 0)$? | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].widget.options[right].text` | KEY Its other eigenvalue is $-1$, so the $(1, -1)$ part flips sign forever and never shrinks | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].widget.options[nosteady].text` | option It has no steady state | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].widget.options[nosteady].why` | $(0.5, 0.5)$ is a steady state: $\mathbf{P}(0.5, 0.5) = (0.5, 0.5)$. Set the start to 0.5 and nothing moves. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].widget.options[start].text` | option Only $(1, 0)$ fails; other starts settle | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].widget.options[start].why` | Try a start of 0.3. It swaps between 0.3 and 0.7 forever. Only 0.5 sits still. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].widget.options[cols].text` | option Its columns do not add to 1 | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].widget.options[cols].why` | Each column is $(0, 1)$ or $(1, 0)$, and both add to 1. It is a Markov matrix. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].hints[0]` | hint (nudge): Find the eigenvalues of $\mathbf{P}$: trace 0, determinant $-1$. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].hints[1]` | hint (point): $\lambda^2 - 1 = 0$, so $\lambda = 1$ or $\lambda = -1$. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].hints[2]` | hint (step): $(1, 0) = \tfrac{1}{2}(1, 1) + \tfrac{1}{2}(1, -1)$. The second part is multiplied by $(-1)^k$, which never dies away. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].feedback.correct` | $\|-1\| = 1$, so the $(1, -1)$ part keeps its size and just flips. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].feedback.generic` | Not quite right. Look at the eigenvalues of $\mathbf{P}$ and what $(-1)^k$ does. | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[4].explain.text` | Settling needs every other eigenvalue to satisfy $\|\lambda\| < 1$. Here $\lambda = -1$, so $(-1)^k$ keeps the swing alive. Such a chain is called pe… | correct | P = (0 1; 1 0): lambda^2 - 1 = 0; (-1)^k does not decay; (0.5,0.5) is fixed. Periodic chain: Norris 1.8. |
| `screens[5].prose` | For $\mathbf{M} = \begin{pmatrix} 0.8 & 0.6 \\ 0.2 & 0.4 \end{pmatrix}$, a library returns the eigenvector $(0.949, 0.316)$ for eigenvalue 1. Most so… | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].question` | In the long run, what share is in state 1? | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].widget.options[unit].text` | option $0.949$ | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].widget.options[unit].why` | That entry comes from a vector of length 1. Shares must add to 1, and $0.949 + 0.316 = 1.265$. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].widget.options[right].text` | KEY $0.75$ | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].widget.options[half].text` | option $0.5$ | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].widget.options[half].why` | The chain does not split evenly: state 1 wins 60% of state 2 each step and loses only 20%. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].widget.options[start].text` | option It depends on the starting split | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].widget.options[start].why` | The other eigenvalue is $0.8 + 0.4 - 1 = 0.2$. Its part dies away, so every start ends in the same place. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].hints[0]` | hint (nudge): Shares add to 1. Does the returned vector? | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].hints[1]` | hint (point): $0.949 + 0.316 = 1.265$. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].hints[2]` | hint (step): Divide by the sum: $0.949 / 1.265 \approx 0.75$. Or solve $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$: $s_1 = 3s_2$. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].feedback.correct` | $(0.949, 0.316)/1.265 = (0.75, 0.25)$. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].feedback.generic` | Not quite right. Rescale the eigenvector so its entries add to 1. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].feedback.byKey.unit` | You used the eigenvector as returned. It has length 1, not sum 1; divide by $0.949 + 0.316$. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].feedback.byKey.start` | You expected the start to matter. With the other eigenvalue inside $(-1, 1)$, it never does. | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[5].explain.text` | $(0.949, 0.316)$ is $(3, 1)/\sqrt{10}$, scaled to length 1. Scaling to sum 1 instead gives $(0.75, 0.25)$. Same direction, but only one scaling is a … | correct | M = (0.8 0.6; 0.2 0.4): steady direction (3,1); (3,1)/sqrt 10 = (0.949, 0.316), sum 1.265; other eigenvalue 0.2. |
| `screens[6].prose` | Write the start in eigenvectors, $\mathbf{s}_0 = c_1\mathbf{x}_1 + c_2\mathbf{x}_2$, with $\lambda_1 = 1$. Then $$\mathbf{M}^k\mathbf{s}_0 = c_1\math… | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].question` | With eigenvalues 1 and 0.7, the gap to the steady state after $k$ steps is the starting gap times what? | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].widget.options[right].text` | KEY $0.7^k$ | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].widget.options[comp].text` | option $0.3^k$ | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].widget.options[comp].why` | 0.3 is $1 - 0.7$. The gap is multiplied by the eigenvalue itself, 0.7, each step. | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].widget.options[lin].text` | option $0.7k$ | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].widget.options[lin].why` | The factor compounds: each step multiplies by 0.7 again, so it is a power, not a product with $k$. | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].widget.options[one].text` | option $1^k$ | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].widget.options[one].why` | $1^k$ multiplies the steady part $c_1\mathbf{x}_1$, which does not shrink. The gap is the other part. | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].feedback.correct` | The gap is $c_2\lambda_2^k\mathbf{x}_2$, so it shrinks by $0.7$ each step. | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].feedback.generic` | Not quite right. Which term in $\mathbf{M}^k\mathbf{s}_0$ is the gap? | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[6].explain.text` | The steady part $c_1\mathbf{x}_1$ never changes. The gap is $c_2(0.7)^k\mathbf{x}_2$, as you saw on the speed screen. For a Markov matrix, $\mathbf{x… | correct | M^k s0 = c1 x1 + c2 lambda2^k x2; 1^T x2 = 0 when lambda2 is not 1 (apply 1^T to M x2 = lambda2 x2). Monte Carlo in concepts-r2 script "l4 s6/s7". |
| `screens[7].prose` | Every Markov matrix you met had eigenvalue 1. Prove it for any $\mathbf{M}$ whose columns add to 1. Write $\mathbf{1} = (1, 1, \dots, 1)$. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].question` | Put the lines of the proof in order. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].widget.answer` | KEY ['cols', 'row', 'tr', 'detT', 'det'] | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].widget.lines[cols]` | step 1: Each column of $\mathbf{M}$ adds to 1, the Markov property | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].widget.lines[row]` | step 2: $\mathbf{1}^T\mathbf{M} = \mathbf{1}^T$, since $\mathbf{1}^T$ times a column adds up that column | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].widget.lines[tr]` | step 3: $\mathbf{M}^T\mathbf{1} = \mathbf{1}$, transposing both sides | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].widget.lines[detT]` | step 4: $\det(\mathbf{M}^T - \mathbf{I}) = 0$, since $\mathbf{1} \neq \mathbf{0}$ is in the nullspace of $\mathbf{M}^T - \mathbf{I}$ | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].widget.lines[det]` | step 5: $\det(\mathbf{M} - \mathbf{I}) = 0$, since a matrix and its transpose share a determinant; so 1 is an eigenvalue of $\mathbf{M}$ | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].hints[0]` | hint (nudge): Start from the Markov property and end with the characteristic equation at $\lambda = 1$. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].hints[1]` | hint (point): A row of ones times $\mathbf{M}$ adds up each column of $\mathbf{M}$. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].hints[2]` | hint (step): Columns add to 1, so $\mathbf{1}^T\mathbf{M} = \mathbf{1}^T$. Transpose, read off an eigenvector of $\mathbf{M}^T$, then move the determ… | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].feedback.correct` | So $\lambda = 1$ solves $\det(\mathbf{M} - \lambda\mathbf{I}) = 0$ for every Markov matrix. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].feedback.generic` | Not quite right. Each line must follow from the one before. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].feedback.byKey.tr` | Transposing needs a statement about $\mathbf{M}$ first: $\mathbf{1}^T\mathbf{M} = \mathbf{1}^T$. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].feedback.byKey.det` | Moving back to $\mathbf{M}$ is the last step, after the determinant of $\mathbf{M}^T - \mathbf{I}$. | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[7].explain.text` | With $\mathbf{M} = \begin{pmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{pmatrix}$: $(1, 1)\mathbf{M} = (1, 1)$. So $(1, 1)$ is an eigenvector of $\mathbf{M}^T… | correct | 1^T M = 1^T, so M^T 1 = 1 and det(M - I) = det(M^T - I) = 0 (Strang 10.3 (Markov matrices)). |
| `screens[8].title` | A bond book in the long run | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].prose` | A fund's £500m of bonds move between ratings each year: investment grade (IG), high yield (HY) and distressed (D). Column $j$ of $\mathbf{M}$ holds t… | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].question` | Find the long-run share of the book in each rating. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].widget.rows[0][1]` | KEY cell IG share = 0.6 | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].widget.rows[1][1]` | KEY cell HY share = 0.3 | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].widget.rows[2][1]` | KEY cell D share = 0.1 | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].widget.rows[3][1]` | KEY cell £m in D = 50 | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].hints[0]` | hint (nudge): Solve $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$, then scale so the shares add to 1. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].hints[1]` | hint (point): Row 1 of $\mathbf{M} - \mathbf{I}$: $-0.05s_1 + 0.10s_2 = 0$, so $s_1 = 2s_2$. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].hints[2]` | hint (step): Row 3: $0.05s_2 - 0.15s_3 = 0$, so $s_2 = 3s_3$. So $\mathbf{s} \propto (6, 3, 1)$. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].feedback.correct` | $(0.6, 0.3, 0.1)$, so £50m sits in D. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].feedback.generic` | Not quite right. Use rows 1 and 3 of $\mathbf{M} - \mathbf{I}$, then divide by the total. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].feedback.byKey.r0c1` | $(6, 3, 1)/10$ gives IG $0.6$. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].feedback.byKey.r1c1` | $(6, 3, 1)/10$ gives HY $0.3$. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].feedback.byKey.r2c1` | $(6, 3, 1)/10$ gives D $0.1$. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].feedback.byKey.r3c1` | $0.1 \times \text{£}500\text{m} = \text{£}50\text{m}$. | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `screens[8].explain.text` | $\mathbf{s} = (6, 3, 1)/10$; check row 2: $0.05(0.6) + 0.85(0.3) + 0.15(0.1) = 0.3$. The other eigenvalues are 0.9 and 0.75, so the gap shrinks only … | correct | Rows 1 and 3 of M - I give s proportional to (6,3,1); eigenvalues 1, 0.9, 0.75 by numpy in concepts-r2 script "l4 s8". |
| `quiz[0].prose` | $\mathbf{M} = \begin{pmatrix} 0.7 & 0.4 \\ 0.3 & 0.6 \end{pmatrix}$ moves shares between two states. | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].question` | What is the long-run share in state 1? | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].widget.answer` | KEY 0.5714 | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].widget.accept` | $\tfrac{4}{7} \approx 0.571$. | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].widget.wrong[unit]` | SLIP 0.8 | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].widget.wrong[half]` | SLIP 0.5 | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].widget.wrong[keep]` | SLIP 0.7 | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].feedback.correct` | $(4, 3)/7$: state 1 holds $\tfrac{4}{7}$. | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].feedback.generic` | Not quite right. Solve $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$ and scale to sum 1. | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].feedback.byKey.unit` | 0.8 comes from $(4, 3)/5$, the eigenvector scaled to length 1. Scale to sum 1: divide by 7. | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].feedback.byKey.half` | An even split is not stable: $\mathbf{M}(0.5, 0.5) = (0.55, 0.45)$. | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].feedback.byKey.keep` | 0.7 is the chance state 1 keeps its share for one step, not the long-run share. | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[0].explain.text` | Row 1 of $\mathbf{M} - \mathbf{I}$ is $(-0.3, 0.4)$, so $0.3s_1 = 0.4s_2$ and $\mathbf{s} \propto (4, 3)$. Dividing by 7 gives $(\tfrac{4}{7}, \tfrac… | correct | Row 1 of M - I: 0.3 s1 = 0.4 s2, (4,3)/7; slips 0.8 = 4/5, 0.5, 0.7. |
| `quiz[1].prose` | The same $\mathbf{M} = \begin{pmatrix} 0.7 & 0.4 \\ 0.3 & 0.6 \end{pmatrix}$. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].question` | By what factor does the gap to the steady state shrink each step? | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].widget.answer` | KEY 0.3 | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].widget.accept` | 0.3: the other eigenvalue, trace $- 1 = 1.3 - 1$. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].widget.wrong[keep]` | SLIP 0.7 | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].widget.wrong[trace]` | SLIP 1.3 | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].widget.wrong[six]` | SLIP 0.6 | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].feedback.correct` | The eigenvalues add to the trace 1.3; one is 1, so the other is 0.3. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].feedback.generic` | Not quite right. Find the second eigenvalue from the trace. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].feedback.byKey.keep` | 0.7 is the chance of staying in state 1, an entry of $\mathbf{M}$, not an eigenvalue. The gap shrinks by $\lambda_2 = 1.3 - 1 = 0.3$. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].feedback.byKey.trace` | 1.3 is the trace, the sum of both eigenvalues. One of them is 1, so the other is 0.3. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].feedback.byKey.six` | 0.6 is an entry of $\mathbf{M}$. The shrink factor is the second eigenvalue, $\lambda_2 = 0.3$. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[1].explain.text` | The eigenvalues add to $0.7 + 0.6 = 1.3$, and one of them is 1. So $\lambda_2 = 0.3$, and the gap is multiplied by 0.3 each step: fast. | correct | Trace 1.3 minus 1 = 0.3. |
| `quiz[2].prose` | A three-state Markov matrix has eigenvector $(2, 3, 5)$ for eigenvalue 1, and its other eigenvalues have size below 1. | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].question` | What is the long-run share in state 3? | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].widget.answer` | KEY 0.5 | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].widget.accept` | 0.5: $5/(2 + 3 + 5)$. | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].widget.wrong[raw]` | SLIP 5 | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].widget.wrong[equal]` | SLIP 0.3333 | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].feedback.correct` | $5/10 = 0.5$. | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].feedback.generic` | Not quite right. Scale $(2, 3, 5)$ to add to 1. | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].feedback.byKey.raw` | 5 is the entry before scaling. Shares add to 1. | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].feedback.byKey.equal` | The steady state is not an even split; it follows the eigenvector. | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[2].explain.text` | $(2, 3, 5)/10 = (0.2, 0.3, 0.5)$. State 3 holds half of everything in the long run, from any start. | correct | 5/(2 + 3 + 5) = 0.5. |
| `quiz[3].prose` | Each matrix below moves shares between two states, starting from $(1, 0)$. | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].question` | Which one never settles? | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].widget.options[right].text` | KEY $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].widget.options[avg].text` | option $\begin{pmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{pmatrix}$ | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].widget.options[avg].why` | Its other eigenvalue is 0, so it settles at $(0.5, 0.5)$ in one step. | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].widget.options[usual].text` | option $\begin{pmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{pmatrix}$ | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].widget.options[usual].why` | Its other eigenvalue is 0.7, so it settles at $(\tfrac{2}{3}, \tfrac{1}{3})$. | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].widget.options[absorb].text` | option $\begin{pmatrix} 1 & 0.5 \\ 0 & 0.5 \end{pmatrix}$ | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].widget.options[absorb].why` | State 1 keeps everything, and $(1, 0)$ is already its steady state. | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].feedback.correct` | The swap matrix has eigenvalue $-1$, so it flips forever. | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].feedback.generic` | Not quite right. Look for an eigenvalue other than 1 with $\|\lambda\| = 1$. | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |
| `quiz[3].explain.text` | The swap sends $(1, 0)$ to $(0, 1)$ and back, for ever. Its eigenvalues are 1 and $-1$, and $(-1)^k$ never shrinks. | correct | Swap matrix has eigenvalue -1; the other options have second eigenvalues 0, 0.7 and 0.5. |

## review-1.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | $\mathbf{A} = \begin{pmatrix} 3 & 2 \\ 1 & 4 \end{pmatrix}$ and $\mathbf{v} = (2, -1)$. | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].question` | Is $\mathbf{v}$ an eigenvector of $\mathbf{A}$? | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].widget.options[right].text` | KEY Yes, with $\lambda = 2$ | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].widget.options[unchanged].text` | option No, because $\mathbf{A}\mathbf{v} \neq \mathbf{v}$ | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].widget.options[unchanged].why` | An eigenvector need not come back unchanged. $\mathbf{A}\mathbf{v} = (4, -2) = 2\mathbf{v}$ is on the same line. | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].widget.options[sign].text` | option Yes, with $\lambda = -2$ | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].widget.options[sign].why` | $\mathbf{A}\mathbf{v} = (4, -2)$ points the same way as $(2, -1)$, so the factor is $+2$. | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].widget.options[long].text` | option No, because $\mathbf{A}\mathbf{v}$ is longer than $\mathbf{v}$ | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].widget.options[long].why` | Length does not matter; direction does. A stretch makes it longer and still counts. | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].feedback.correct` | $\mathbf{A}\mathbf{v} = (6 - 2, 2 - 4) = (4, -2) = 2\mathbf{v}$. | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].feedback.generic` | Not quite right. Compute $\mathbf{A}\mathbf{v}$ and compare it with $\mathbf{v}$. | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].feedback.byKey.unchanged` | You tested for $\mathbf{A}\mathbf{v} = \mathbf{v}$. That is only the case $\lambda = 1$. | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[0].explain.text` | $\mathbf{A}(2, -1) = (3 \cdot 2 - 2, 2 - 4) = (4, -2) = 2(2, -1)$. So $\mathbf{v}$ is an eigenvector with $\lambda = 2$. The other eigenvalue is 5, s… | correct | A(2,-1) = (6-2, 2-4) = (4,-2) = 2v; trace 7 gives the other eigenvalue 5. |
| `items[1].prose` | $\mathbf{A} = \begin{pmatrix} 1 & 4 \\ 2 & 3 \end{pmatrix}$. | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].question` | Find both eigenvalues of $\mathbf{A}$. | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].widget.rows[0][1]` | KEY cell smaller = -1 | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].widget.rows[1][1]` | KEY cell larger = 5 | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].feedback.correct` | $\lambda^2 - 4\lambda - 5 = (\lambda - 5)(\lambda + 1)$. | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].feedback.generic` | Not quite right. Use trace 4 and determinant $3 - 8 = -5$. | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].feedback.byKey.r0c1` | The roots of $\lambda^2 - 4\lambda - 5$ are 5 and $-1$; the smaller is $-1$. | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].feedback.byKey.r1c1` | The roots of $\lambda^2 - 4\lambda - 5$ are 5 and $-1$; the larger is 5. | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[1].explain.text` | Trace $1 + 3 = 4$ and $\det\mathbf{A} = 3 - 8 = -5$. So $\lambda^2 - 4\lambda - 5 = 0$, with roots 5 and $-1$. Check: $5 + (-1) = 4$ and $5 \times (-… | correct | Trace 4, det -5: (lambda - 5)(lambda + 1). |
| `items[2].prose` | $\mathbf{A} = \begin{pmatrix} 1 & 4 \\ 2 & 3 \end{pmatrix}$ has eigenvalues 5 and $-1$. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].question` | Which is an eigenvector for $\lambda = 5$? | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].widget.options[right].text` | KEY $(1, 1)$ | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].widget.options[other].text` | option $(2, -1)$ | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].widget.options[other].why` | $\mathbf{A}(2, -1) = (-2, 1) = -1 \cdot (2, -1)$. That eigenvector belongs to $-1$. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].widget.options[row].text` | option $(-4, 4)$ | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].widget.options[row].why` | You copied row 1 of $\mathbf{A} - 5\mathbf{I}$. The eigenvector must make that row give 0: $(-4)(-4) + 4 \cdot 4 = 32$. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].widget.options[lam].text` | option $(1, 5)$ | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].widget.options[lam].why` | $\mathbf{A}(1, 5) = (21, 17)$, not a multiple of $(1, 5)$. The eigenvalue does not go into the vector. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].feedback.correct` | $\mathbf{A}(1, 1) = (5, 5)$. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].feedback.generic` | Not quite right. Solve $(\mathbf{A} - 5\mathbf{I})\mathbf{v} = \mathbf{0}$. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].feedback.byKey.other` | You found the eigenvector for the other eigenvalue. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[2].explain.text` | $\mathbf{A} - 5\mathbf{I}$ has row 1 $(-4, 4)$, so $-4v_1 + 4v_2 = 0$ and $v_1 = v_2$. Hence $(1, 1)$, and $\mathbf{A}(1, 1) = (5, 5)$ confirms it. | correct | A - 5I row (-4, 4): v1 = v2; A(2,-1) = (-2,1); A(1,5) = (21,17). |
| `items[3].prose` | $\mathbf{A} = \mathbf{X}\boldsymbol{\Lambda}\mathbf{X}^{-1}$ with $\mathbf{X} = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, $\boldsymbol{\Lambda}… | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].question` | Find the top row of $\mathbf{A}$. | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].widget.rows[0][1]` | KEY cell $a_{11}$ = 3 | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].widget.rows[1][1]` | KEY cell $a_{12}$ = 1 | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].feedback.correct` | $\mathbf{A} = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$. | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].feedback.generic` | Not quite right. Row 1 of $\mathbf{X}\boldsymbol{\Lambda}$ is $(4, 2)$; multiply it by $\mathbf{X}^{-1}$. | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].feedback.byKey.r0c1` | $(4, 2) \cdot (0.5, 0.5) = 2 + 1 = 3$. | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].feedback.byKey.r1c1` | $(4, 2) \cdot (0.5, -0.5) = 2 - 1 = 1$. | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[3].explain.text` | Row 1 of $\mathbf{X}\boldsymbol{\Lambda}$ is $(4, 2)$. Against the columns of $\mathbf{X}^{-1}$, $(0.5, 0.5)$ and $(0.5, -0.5)$, it gives 3 and 1. Ch… | correct | Row 1 of X Lambda = (4,2); times X^-1 columns (0.5,0.5), (0.5,-0.5): 3 and 1. |
| `items[4].prose` | The same $\mathbf{A} = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix} = \mathbf{X}\,\mathrm{diag}(4, 2)\,\mathbf{X}^{-1}$. | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].question` | What is the top-right entry of $\mathbf{A}^5$? | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].widget.answer` | KEY 496 | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].widget.accept` | 496: $(4^5 - 2^5)/2 = (1024 - 32)/2$. | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].widget.wrong[diag]` | SLIP 528 | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].widget.wrong[entry]` | SLIP 1 | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].widget.wrong[nohalf]` | SLIP 992 | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].feedback.correct` | $(1024 - 32)/2 = 496$. | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].feedback.generic` | Not quite right. Row 1 of $\mathbf{X}\boldsymbol{\Lambda}^5$ is $(1024, 32)$; then use column 2 of $\mathbf{X}^{-1}$. | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].feedback.byKey.diag` | 528 is the top-left entry, $(1024 + 32)/2$. The top-right subtracts. | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].feedback.byKey.entry` | Powers of a matrix are not powers of its entries: $1^5 = 1$ is wrong here. | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].feedback.byKey.nohalf` | You forgot the $\tfrac{1}{2}$ in $\mathbf{X}^{-1}$. | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[4].explain.text` | $\mathbf{A}^5 = \mathbf{X}\,\mathrm{diag}(1024, 32)\,\mathbf{X}^{-1}$. Its top row is $\tfrac{1}{2}(1024 + 32, 1024 - 32) = (528, 496)$. Four direct … | correct | (4^5 - 2^5)/2 = 496; slips 528, 1, 992. |
| `items[5].prose` | Three of these matrices can be diagonalised. | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].question` | Which one cannot? | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].widget.options[right].text` | KEY $\begin{pmatrix} 3 & 1 \\ 0 & 3 \end{pmatrix}$ | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].widget.options[scalar].text` | option $\begin{pmatrix} 3 & 0 \\ 0 & 3 \end{pmatrix}$ | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].widget.options[scalar].why` | It repeats 3, but every vector is an eigenvector, so any invertible $\mathbf{X}$ works. | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].widget.options[tri].text` | option $\begin{pmatrix} 3 & 1 \\ 0 & 2 \end{pmatrix}$ | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].widget.options[tri].why` | Its eigenvalues 3 and 2 differ, which guarantees two independent eigenvectors. | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].widget.options[sym].text` | option $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].widget.options[sym].why` | Eigenvalues 3 and $-1$ with $(1, 1)$ and $(1, -1)$: two directions. | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].feedback.correct` | The repeated 3 has only the direction $(1, 0)$. | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].feedback.generic` | Not quite right. Look for a repeated eigenvalue with one eigen-direction. | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[5].explain.text` | For $\begin{pmatrix} 3 & 1 \\ 0 & 3 \end{pmatrix}$, $\mathbf{A} - 3\mathbf{I}$ has row $(0, 1)$, which forces $v_2 = 0$. One direction cannot fill a … | correct | A - 3I = (0 1; 0 0): one eigen-direction; distinct eigenvalues diagonalise. |
| `items[6].prose` | $\mathbf{F} = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ reflects the plane in the line $y = x$. | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].question` | What is the eigenvalue for $\mathbf{v} = (1, -1)$? | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].widget.answer` | KEY -1 | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].widget.accept` | $-1$: $\mathbf{F}(1, -1) = (-1, 1)$. | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].widget.wrong[one]` | SLIP 1 | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].widget.wrong[zero]` | SLIP 0 | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].feedback.correct` | $\mathbf{F}(1, -1) = (-1, 1) = -\mathbf{v}$. | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].feedback.generic` | Not quite right. Swap the entries of $(1, -1)$ and compare with $\mathbf{v}$. | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].feedback.byKey.one` | $\mathbf{F}\mathbf{v}$ has the same length but points the opposite way. That is $-1$, not 1. | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].feedback.byKey.zero` | $\mathbf{F}\mathbf{v} = (-1, 1)$, not $\mathbf{0}$. | correct | F(1,-1) = (-1,1) = -v. |
| `items[6].explain.text` | The mirror line $y = x$ is kept, with $\lambda = 1$. The perpendicular line through $(1, -1)$ is flipped, with $\lambda = -1$. | correct | F(1,-1) = (-1,1) = -v. |
| `items[7].prose` | $\mathbf{M} = \begin{pmatrix} 0.6 & 0.2 \\ 0.4 & 0.8 \end{pmatrix}$ moves shares between two states. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].question` | What is the long-run share in state 2? | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].widget.answer` | KEY 0.6667 | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].widget.accept` | $\tfrac{2}{3}$: the eigenvector $(1, 2)$ divided by 3. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].widget.wrong[unscaled]` | SLIP 2 | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].widget.wrong[keep]` | SLIP 0.8 | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].widget.wrong[half]` | SLIP 0.5 | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].widget.wrong[swap]` | SLIP 0.3333 | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].feedback.correct` | $(1, 2)/3$, so state 2 holds $\tfrac{2}{3}$. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].feedback.generic` | Not quite right. Solve $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$ and scale to sum 1. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].feedback.byKey.unscaled` | 2 is an entry of the eigenvector $(1, 2)$ before scaling. Divide by the total, 3. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].feedback.byKey.keep` | 0.8 is the one-step chance of staying in state 2. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].feedback.byKey.half` | An even split moves: $\mathbf{M}(0.5, 0.5) = (0.4, 0.6)$. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].feedback.byKey.swap` | $\tfrac{1}{3}$ is state 1's share. State 2 wins more than it loses. | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[7].explain.text` | Row 1 of $\mathbf{M} - \mathbf{I}$ is $(-0.4, 0.2)$, so $0.4s_1 = 0.2s_2$ and $\mathbf{s} \propto (1, 2)$. Scaled to sum 1, $\mathbf{s} = (\tfrac{1}{… | correct | Row 1 of M - I: 0.4 s1 = 0.2 s2, (1,2)/3; M(0.5,0.5) = (0.4,0.6). |
| `items[8].prose` | For the same $\mathbf{M} = \begin{pmatrix} 0.6 & 0.2 \\ 0.4 & 0.8 \end{pmatrix}$, a chain starts away from its steady state. | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].question` | After 3 steps, the gap to the steady state is the starting gap times what? | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].widget.answer` | KEY 0.064 | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].widget.accept` | 0.064: $\lambda_2 = 1.4 - 1 = 0.4$, and $0.4^3 = 0.064$. | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].widget.wrong[one]` | SLIP 0.4 | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].widget.wrong[lin]` | SLIP 1.2 | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].widget.wrong[keep]` | SLIP 0.216 | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].feedback.correct` | $\lambda_2 = 0.4$ and $0.4^3 = 0.064$. | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].feedback.generic` | Not quite right. Find the second eigenvalue from the trace, then raise it to the third power. | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].feedback.byKey.one` | 0.4 is the factor for one step. Three steps multiply it three times. | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].feedback.byKey.lin` | $3 \times 0.4$ adds the factor up. It compounds: $0.4^3$. | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].feedback.byKey.keep` | $0.6^3$ cubes the top-left entry. The gap shrinks by the eigenvalue 0.4, not by an entry. | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |
| `items[8].explain.text` | The eigenvalues add to the trace $0.6 + 0.8 = 1.4$; one is 1, so $\lambda_2 = 0.4$. The gap is multiplied by 0.4 each step: $0.4^3 = 0.064$ after thr… | correct | lambda2 = 1.4 - 1 = 0.4; 0.4^3 = 0.064; slips 0.4, 1.2, 0.216. |

## homework-1.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | $\mathbf{A} = \begin{pmatrix} 5 & -2 \\ 1 & 2 \end{pmatrix}$. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].question` | Find both eigenvalues and an eigenvector for each, in the form shown. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].widget.rows[0][1]` | KEY cell larger eigenvalue = 4 | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].widget.rows[1][1]` | KEY cell $v_2$ in its eigenvector $(2, v_2)$ = 1 | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].widget.rows[2][1]` | KEY cell smaller eigenvalue = 3 | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].widget.rows[3][1]` | KEY cell $v_2$ in its eigenvector $(1, v_2)$ = 1 | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].feedback.correct` | $\lambda = 4$ with $(2, 1)$ and $\lambda = 3$ with $(1, 1)$. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].feedback.generic` | Not quite right. Trace 7, determinant $10 + 2 = 12$; then solve each nullspace. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].feedback.byKey.r0c1` | $\lambda^2 - 7\lambda + 12 = (\lambda - 3)(\lambda - 4)$; the larger root is 4. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].feedback.byKey.r1c1` | Row 1 of $\mathbf{A} - 4\mathbf{I}$ is $(1, -2)$: $2 - 2v_2 = 0$, so $v_2 = 1$. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].feedback.byKey.r2c1` | $\lambda^2 - 7\lambda + 12 = (\lambda - 3)(\lambda - 4)$; the smaller root is 3. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].feedback.byKey.r3c1` | Row 1 of $\mathbf{A} - 3\mathbf{I}$ is $(2, -2)$: $2 - 2v_2 = 0$, so $v_2 = 1$. | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[0].explain.text` | Trace 7 and determinant $5 \cdot 2 - (-2)(1) = 12$ give $\lambda^2 - 7\lambda + 12 = 0$, so 4 and 3. Check: $\mathbf{A}(2, 1) = (8, 4) = 4(2, 1)$ and… | correct | Trace 7, det 12: roots 4 and 3; A(2,1) = (8,4), A(1,1) = (3,3). |
| `items[1].prose` | $\mathbf{A} = \begin{pmatrix} 2 & 1 & 0 \\ 0 & 3 & 1 \\ 0 & 0 & -1 \end{pmatrix}$. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].question` | List the eigenvalues from largest to smallest, and complete the eigenvector $(1, v_2, v_3)$ for the largest. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].widget.rows[0][1]` | KEY cell largest eigenvalue = 3 | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].widget.rows[1][1]` | KEY cell middle eigenvalue = 2 | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].widget.rows[2][1]` | KEY cell smallest eigenvalue = -1 | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].widget.rows[3][1]` | KEY cell $v_2$ = 1 | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].widget.rows[4][1]` | KEY cell $v_3$ = 0 | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].feedback.correct` | Eigenvalues 3, 2, $-1$; eigenvector $(1, 1, 0)$ for 3. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].feedback.generic` | Not quite right. Read the diagonal, then solve $(\mathbf{A} - 3\mathbf{I})\mathbf{v} = \mathbf{0}$ from the bottom row up. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].feedback.byKey.r0c1` | Upper triangular: the eigenvalues are the diagonal entries 2, 3 and $-1$. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].feedback.byKey.r1c1` | The diagonal holds 2, 3 and $-1$; the middle one is 2. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].feedback.byKey.r2c1` | The diagonal holds 2, 3 and $-1$; the smallest is $-1$. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].feedback.byKey.r3c1` | Row 1 of $\mathbf{A} - 3\mathbf{I}$ is $(-1, 1, 0)$: $-1 + v_2 = 0$. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].feedback.byKey.r4c1` | Row 3 of $\mathbf{A} - 3\mathbf{I}$ is $(0, 0, -4)$, so $-4v_3 = 0$. | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[1].explain.text` | $\det(\mathbf{A} - \lambda\mathbf{I}) = (2 - \lambda)(3 - \lambda)(-1 - \lambda)$, so the eigenvalues are the diagonal. For 3, rows 3 and 2 give $v_3… | correct | Triangular: eigenvalues 2, 3, -1; (A - 3I)v = 0 gives (1,1,0); det -6. |
| `items[2].prose` | $\mathbf{A} = \begin{pmatrix} 3 & 1 \\ 2 & 2 \end{pmatrix}$. Write $x$ in place of $\lambda$. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].question` | Expand $\det(\mathbf{A} - x\mathbf{I})$ as a polynomial in $x$. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].widget.answer` | KEY x^2-5x+4 | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].widget.accept` | accepted forms: x^2-5x+4; x^2-5*x+4; x^2+4-5x; 4-5x+x^2 | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].widget.wrong[no-bc]` | SLIP x^2-5x+6 | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].widget.wrong[det-minus]` | SLIP 4-x | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].widget.wrong[sign]` | SLIP x^2+5x+4 | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].feedback.correct` | $(3 - x)(2 - x) - 2 = x^2 - 5x + 4 = (x - 1)(x - 4)$. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].feedback.generic` | Not quite right. Multiply the diagonal entries of $\mathbf{A} - x\mathbf{I}$, then subtract the off-diagonal product. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].feedback.byKey.no-bc` | You expanded $(3 - x)(2 - x)$ but did not subtract $1 \times 2$. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].feedback.byKey.det-minus` | You wrote $\det\mathbf{A} - x$. The $x$ goes inside: subtract it from each diagonal entry first. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].feedback.byKey.sign` | The $x$ term is $-(3 + 2)x$: minus the trace. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].feedback.byKey.form` | Multiply out the brackets, so the answer reads as a sum of powers of $x$. | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[2].explain.text` | $(3 - x)(2 - x) = x^2 - 5x + 6$, and subtracting $1 \cdot 2$ gives $x^2 - 5x + 4$. Its roots are 1 and 4, which add to the trace 5 and multiply to $\… | correct | (3 - x)(2 - x) - 2 = x^2 - 5x + 4; numpy poly in script. |
| `items[3].prose` | $\mathbf{A}\mathbf{x}_1 = \lambda_1\mathbf{x}_1$ and $\mathbf{A}\mathbf{x}_2 = \lambda_2\mathbf{x}_2$, with $\lambda_1 \neq \lambda_2$ and both vecto… | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].question` | Put the lines of the proof in order. | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].widget.answer` | KEY ['sup', 'mul', 'sub', 'c1', 'c2'] | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].widget.lines[sup]` | step 1: Suppose $c_1\mathbf{x}_1 + c_2\mathbf{x}_2 = \mathbf{0}$, the test for independence | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].widget.lines[mul]` | step 2: Multiply by $\mathbf{A}$: $c_1\lambda_1\mathbf{x}_1 + c_2\lambda_2\mathbf{x}_2 = \mathbf{0}$, since $\mathbf{A}\mathbf{x}_i = \lambda_i\mathb… | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].widget.lines[sub]` | step 3: Subtract $\lambda_2$ times the first equation: $c_1(\lambda_1 - \lambda_2)\mathbf{x}_1 = \mathbf{0}$ | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].widget.lines[c1]` | step 4: $\lambda_1 - \lambda_2 \neq 0$ and $\mathbf{x}_1 \neq \mathbf{0}$, so $c_1 = 0$ | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].widget.lines[c2]` | step 5: Then $c_2\mathbf{x}_2 = \mathbf{0}$ with $\mathbf{x}_2 \neq \mathbf{0}$, so $c_2 = 0$: $\mathbf{X}$ has independent columns and an inverse | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].feedback.correct` | Only $c_1 = c_2 = 0$ works, so the eigenvectors are independent. | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].feedback.generic` | Not quite right. Assume a combination is zero, use $\mathbf{A}$ to get a second equation, and eliminate. | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].feedback.byKey.sub` | You need two equations before you can subtract. Multiply by $\mathbf{A}$ first. | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].feedback.byKey.c2` | $c_2$ comes last: it follows once $c_1 = 0$ is known. | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[3].explain.text` | Applying $\mathbf{A}$ gives a second equation with the same vectors but new weights. Eliminating $\mathbf{x}_2$ leaves $c_1(\lambda_1 - \lambda_2)\ma… | correct | Strang 6.2 (distinct eigenvalues give independent eigenvectors); Axler 5.10. |
| `items[4].prose` | $\mathbf{A} = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix} = \mathbf{X}\,\mathrm{diag}(5, 2)\,\mathbf{X}^{-1}$, with $\mathbf{X} = \begin{pmatrix} 1 … | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].question` | Find the top-left entry of $\mathbf{A}^n$ as a formula in $n$. | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].widget.answer` | KEY \frac{2\cdot5^n+2^n}{3} | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].widget.accept` | accepted forms: (2*5^n+2^n)/3; (2*5^n + 2^n)/3; 2/3*5^n+1/3*2^n; (2^n+2*5^n)/3 | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].widget.wrong[avg]` | SLIP \frac{5^n+2^n}{2} | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].widget.wrong[top]` | SLIP 5^n | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].widget.wrong[swap]` | SLIP \frac{5^n+2\cdot2^n}{3} | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].feedback.correct` | $\tfrac{1}{3}(2 \cdot 5^n + 2^n)$: at $n = 1$ it gives 4, at $n = 3$ it gives 86. | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].feedback.generic` | Not quite right. Row 1 of $\mathbf{X}\boldsymbol{\Lambda}^n$ is $(5^n, 2^n)$; take it against column 1 of $\mathbf{X}^{-1}$. | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].feedback.byKey.avg` | That uses $\mathbf{X}^{-1}$ for a symmetric matrix. Here column 1 of $\mathbf{X}^{-1}$ is $(\tfrac{2}{3}, \tfrac{1}{3})$. | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].feedback.byKey.top` | $5^n$ is only the dominant term. The $2^n$ part matters for small $n$: at $n = 1$ you need 4, not 5. | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].feedback.byKey.swap` | You paired 5 with the wrong weight. Column 1 of $\mathbf{X}^{-1}$ is $(\tfrac{2}{3}, \tfrac{1}{3})$, so $5^n$ gets $\tfrac{2}{3}$. | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[4].explain.text` | $(5^n, 2^n) \cdot (\tfrac{2}{3}, \tfrac{1}{3}) = \tfrac{2 \cdot 5^n + 2^n}{3}$. Check: $n = 2$ gives $\tfrac{50 + 4}{3} = 18$, and $\mathbf{A}^2$ has… | correct | (5^n, 2^n).(2/3, 1/3); checked against matrix powers n = 0..6 in concepts-r2 script. |
| `items[5].prose` | A two-sector economy: output $\mathbf{x}_t = (\text{manufacturing}, \text{services})$ in £bn grows as $\mathbf{x}_{t+1} = \mathbf{G}\mathbf{x}_t$, wi… | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].question` | Find the long-run growth and mix, and manufacturing output after 10 years. | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].widget.rows[0][1]` | KEY cell long-run growth factor per year = 1.05 | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].widget.rows[1][1]` | KEY cell long-run share of manufacturing = 0.6667 | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].widget.rows[2][1]` | KEY cell manufacturing after 10 years (£bn) = 205.56 | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].feedback.correct` | Growth 5% a year, a 2 : 1 mix, and £205.56bn after 10 years. | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].feedback.generic` | Not quite right. Write $\mathbf{x}_0$ in eigenvectors, then power each eigenvalue. | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].feedback.byKey.r0c1` | The largest eigenvalue, 1.05, wins in the long run: 5% growth a year. | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].feedback.byKey.r1c1` | The output lines up with $(2, 1)$, so manufacturing is $\tfrac{2}{3}$ of the total. | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].feedback.byKey.r2c1` | $\mathbf{x}_0 = \tfrac{200}{3}(2, 1) - \tfrac{100}{3}(1, -1)$. Manufacturing is $\tfrac{400}{3}(1.05)^{10} - \tfrac{100}{3}(0.9)^{10}$. | correct | G(2,1) = 1.05(2,1), G(1,-1) = 0.9(1,-1); x0 = (200/3)(2,1) - (100/3)(1,-1); G^10 x0 first entry 205.563 in concepts-r2 script. |
| `items[5].explain.text` | Solving $2c_1 + c_2 = 100$ and $c_1 - c_2 = 100$ gives $c_1 = \tfrac{200}{3}$, $c_2 = -\tfrac{100}{3}$. After 10 years manufacturing is $\tfrac{400}{… | imprecise | Finding 4: printed operands 217.19 - 11.62 give 205.57; unrounded 217.186 - 11.623 = 205.563. |
| `items[6].prose` | Market regimes each month are calm, normal or stressed. Column $j$ of $\mathbf{M} = \begin{pmatrix} 0.9 & 0.15 & 0 \\ 0.1 & 0.8 & 0.1 \\ 0 & 0.05 & 0… | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].question` | In the long run, what share of months are stressed, and what is the average monthly P&L? | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].widget.rows[0][1]` | KEY cell share of stressed months = 0.1667 | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].widget.rows[1][1]` | KEY cell average monthly P&L (£m) = 0.8333 | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].feedback.correct` | Steady state $(\tfrac{1}{2}, \tfrac{1}{3}, \tfrac{1}{6})$; P&L $1 + \tfrac{1}{3} - \tfrac{1}{2} \approx$ £0.83m a month. | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].feedback.generic` | Not quite right. Solve $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$, scale to sum 1, then weight the P&L. | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].feedback.byKey.r0c1` | Row 1 of $\mathbf{M} - \mathbf{I}$ gives $0.1s_1 = 0.15s_2$; row 3 gives $0.05s_2 = 0.1s_3$. So $\mathbf{s} \propto (3, 2, 1)$ and stressed is $\tfra… | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].feedback.byKey.r1c1` | Weight each month's P&L by its share: $\tfrac{1}{2}(2) + \tfrac{1}{3}(1) + \tfrac{1}{6}(-3) \approx 0.833$. | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[6].explain.text` | From rows 1 and 3, $s_1 = 1.5s_2$ and $s_3 = 0.5s_2$, so $\mathbf{s} \propto (3, 2, 1)$, or $(\tfrac{1}{2}, \tfrac{1}{3}, \tfrac{1}{6})$. The long-ru… | correct | Rows 1 and 3 of M - I: s proportional to (3,2,1); P&L 1 + 1/3 - 1/2; eigenvalues 1, 0.9, 0.7 by numpy. |
| `items[7].prose` | Let $\mathbf{A}$ be a real $2 \times 2$ matrix. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].question` | Select all that apply: which statements are always true? | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[multiple].text` | KEY If $\mathbf{v}$ is an eigenvector, so is $-3\mathbf{v}$ | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[zero-eig].text` | KEY An eigenvalue of 0 is possible, and it means $\mathbf{A}$ has no inverse | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[zero-vec].text` | option The zero vector is an eigenvector of every matrix | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[zero-vec].why` | $\mathbf{A}\mathbf{0} = \lambda\mathbf{0}$ holds for every $\lambda$, so the definition excludes $\mathbf{0}$. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[long].text` | option If $\mathbf{A}\mathbf{v}$ is longer than $\mathbf{v}$, then $\mathbf{v}$ is an eigenvector | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[long].why` | Length says nothing about direction. $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ sends $(1, 0)$ to the longer $(2, 1)$, which has turned. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[diag].text` | option Every such matrix can be diagonalised | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].widget.options[diag].why` | The shear $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ has only one eigen-direction, so no invertible $\mathbf{X}$ exists. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].feedback.correct` | Multiples of eigenvectors are eigenvectors, and a zero eigenvalue means a non-zero nullspace. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].feedback.generic` | Not quite right. Test each statement against the definition and the edge cases: a shear, a zero vector, a long image. | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[7].explain.text` | $\mathbf{A}(-3\mathbf{v}) = -3\lambda\mathbf{v} = \lambda(-3\mathbf{v})$. $\lambda = 0$ means $\mathbf{A}\mathbf{v} = \mathbf{0}$ for some $\mathbf{v… | correct | Strang, Introduction to Linear Algebra (5th ed.) 6.1: multiples; lambda = 0 iff singular; zero vector excluded; length is no test; shear is defective. |
| `items[8].title` | Where a client's order flow settles | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].prompt` | Each month a client sends its order flow to our desk (state 1) or to a rival (state 2). Column $j$ of $$\mathbf{P} = \begin{pmatrix} 0.7 & 0.2 \\ 0.3… | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].model[0]` | **(a) Eigenvalues.** The trace is $0.7 + 0.8 = 1.5$ and $\det\mathbf{P} = 0.56 - 0.06 = 0.5$. So $$\lambda^2 - 1.5\lambda + 0.5 = (\lambda - 1)(\lamb… | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].model[1]` | **Eigenvectors.** For $\lambda_1 = 1$, row 1 of $\mathbf{P} - \mathbf{I}$ is $(-0.3, 0.2)$, so $0.3v_1 = 0.2v_2$ and $\mathbf{x}_1 = (2, 3)$. For $\l… | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].model[2]` | **(b) Diagonalise.** Put the eigenvectors in the columns of $\mathbf{X}$, with the eigenvalues in the same order: $$\mathbf{X} = \begin{pmatrix} 2 & … | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].model[3]` | **(c) The path.** $\mathbf{X}^{-1}\mathbf{s}_0 = (0.2, 0.6)$, so $\mathbf{s}_0 = 0.2(2, 3) + 0.6(1, -1)$. Each month the first part is multiplied by … | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].model[4]` | **(d) Speed.** Our share is $0.6(0.5)^k$ above 0.4. We need $0.6(0.5)^k < 0.01$, so $(0.5)^k < \tfrac{1}{60}$ and $k > \log_2 60 \approx 5.91$. At $k… | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].model[5]` | **(e) The start does not matter.** Any start whose entries add to 1 splits as $c_1(2, 3) + c_2(1, -1)$. The entries of $(1, -1)$ add to 0 and those o… | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].model[6]` | **The swap matrix.** Its eigenvalues are 1 and $-1$, with eigenvectors $(1, 1)$ and $(1, -1)$. The second part is multiplied by $(-1)^k$, which never… | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].rubric[0]` | 2 pt: Writes the characteristic equation $\lambda^2 - 1.5\lambda + 0.5 = 0$ and finds $\lambda = 1$ and $0.5$, with the trace or determinant check. | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].rubric[1]` | 2 pt: Finds the eigenvectors $(2, 3)$ and $(1, -1)$, or multiples, by solving $(\mathbf{P} - \lambda\mathbf{I})\mathbf{v} = \mathbf{0}$. | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].rubric[2]` | 1 pt: Builds $\mathbf{X}$ and $\boldsymbol{\Lambda}$ in matching order, finds $\mathbf{X}^{-1}$, and writes $\mathbf{P}^k = \mathbf{X}\boldsymbol{\La… | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].rubric[3]` | 2 pt: Finds $\mathbf{s}_k = (0.4 + 0.6(0.5)^k, 0.6 - 0.6(0.5)^k)$ and the limit $(0.4, 0.6)$, scaled to add to 1. | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].rubric[4]` | 1 pt: Finds $k = 6$, showing the gap at $k = 5$ is still above 0.01. | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].rubric[5]` | 1 pt: Explains why the start does not matter: $c_1$ is fixed by the total, and the $(1, -1)$ part decays. | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |
| `items[8].rubric[6]` | 1 pt: For the swap matrix, names the eigenvalue $-1$ and explains that the shares oscillate and never settle. | correct | P = (0.7 0.2; 0.3 0.8): eigen 1, 0.5; s_k = (0.4 + 0.6 0.5^k, ...); k = 6; all recomputed in concepts-r2 script "h1 longform". |

## problems-1.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A drawing app applies one linear warp to every point of a sketch: $\mathbf{A} = \begin{pmatrix} 4 & b \\ 1 & -1 \end{pmatrix}$, but the entry $b$ has… | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[0].question` | The second entry of $\mathbf{A}\mathbf{v}$ does not involve $b$. Use it to find the eigenvalue $\lambda$ for $\mathbf{v}$. Give a whole number. | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[0].widget.answer` | KEY 2 | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[0].widget.wrong[sign]` | SLIP 4 | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[0].feedback.correct` | The second entry of $\mathbf{A}\mathbf{v}$ is $1 \cdot 3 + (-1) \cdot 1 = 2$, and the second entry of $\lambda\mathbf{v}$ is $\lambda$. So $\lambda =… | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[0].feedback.generic` | Not quite. Match the second entry of $\mathbf{A}\mathbf{v}$ with the second entry of $\lambda\mathbf{v}$. | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[0].feedback.byKey.sign` | You added the second row as $3 + 1$. The entry is $-1$, so it is $1 \cdot 3 + (-1) \cdot 1 = 2$. | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[0].explain.text` | $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ holds entry by entry. The second row gives $3 - 1 = \lambda \cdot 1$, so $\lambda = 2$ without knowing $b$. | correct | Second row of Av = lambda v: 3 - 1 = lambda. |
| `items[0].parts[1].question` | Using $\lambda = 2$ from part 1, the first entry of $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ is an equation for $b$. Find $b$. Give a whole number. | correct | First row: 12 + b = 6. |
| `items[0].parts[1].widget.answer` | KEY -6 | correct | First row: 12 + b = 6. |
| `items[0].parts[1].widget.wrong[dropped-sign]` | SLIP 6 | correct | First row: 12 + b = 6. |
| `items[0].parts[1].widget.wrong[wrong-entry]` | SLIP -10 | correct | First row: 12 + b = 6. |
| `items[0].parts[1].widget.wrong[carried]` | SLIP 0 | correct | First row: 12 + b = 6. |
| `items[0].parts[1].feedback.correct` | The first entry of $\mathbf{A}\mathbf{v}$ is $4 \cdot 3 + b \cdot 1 = 12 + b$, and of $\lambda\mathbf{v}$ it is $2 \cdot 3 = 6$. So $b = -6$. | correct | First row: 12 + b = 6. |
| `items[0].parts[1].feedback.generic` | Not quite. Write the first entry of $\mathbf{A}\mathbf{v}$ in terms of $b$ and set it equal to $2 \cdot 3$. | correct | First row: 12 + b = 6. |
| `items[0].parts[1].feedback.byKey.dropped-sign` | Check the sign. $12 + b = 6$ gives $b = 6 - 12 = -6$. | correct | First row: 12 + b = 6. |
| `items[0].parts[1].feedback.byKey.wrong-entry` | You set $12 + b$ equal to 2, the second entry of $\lambda\mathbf{v}$. The first entry of $\lambda\mathbf{v}$ is $2 \cdot 3 = 6$. | correct | First row: 12 + b = 6. |
| `items[0].parts[1].feedback.byKey.carried` | That follows from $\lambda = 4$. With $\lambda = 2$ the first entry of $\lambda\mathbf{v}$ is 6, so $12 + b = 6$. | correct | First row: 12 + b = 6. |
| `items[0].parts[1].explain.text` | $12 + b = 6$, so $b = -6$. Check: $(4 \cdot 3 - 6, 3 - 1) = (6, 2) = 2(3, 1)$. | correct | First row: 12 + b = 6. |
| `items[0].parts[2].question` | Using $b = -6$ from part 2, $\mathbf{A} = \begin{pmatrix} 4 & -6 \\ 1 & -1 \end{pmatrix}$. Its two eigenvalues add to its trace. Using $\lambda = 2$ … | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].widget.answer` | KEY 1 | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].widget.wrong[added]` | SLIP 5 | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].widget.wrong[trace-sign]` | SLIP 3 | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].widget.wrong[det-sign]` | SLIP -5 | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].feedback.correct` | The trace is $4 + (-1) = 3$, so $\mu = 3 - 2 = 1$. The determinant agrees: $-4 + 6 = 2 = 2 \cdot 1$. | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].feedback.generic` | Not quite. The eigenvalues add to $4 + (-1)$. | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].feedback.byKey.added` | You added 2 to the trace. The eigenvalues add to the trace, so $\mu = 3 - 2$. | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].feedback.byKey.trace-sign` | That is the trace itself, $4 + (-1) = 3$, or $5 - 2$ with the trace taken as $4 + 1$. The two eigenvalues add to 3, so take the 2 off it. | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].feedback.byKey.det-sign` | That divides $\det\mathbf{A}$ by 2 with a sign slip: $\det\mathbf{A} = 4 \cdot (-1) - (-6) \cdot 1 = 2$, so $\mu = 2 \div 2 = 1$. | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[2].explain.text` | $\lambda + \mu$ is the trace, 3, so $\mu = 1$. As a check, $\lambda\mu$ is the determinant, $-4 + 6 = 2$. | correct | Trace 3 = 2 + mu; det -4 + 6 = 2. |
| `items[0].parts[3].question` | Find the eigenvector for $\mu = 1$ whose second entry is 1. Type it as $(a, 1)$. | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].widget.answer` | KEY (2, 1) | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].widget.accept` | accepted forms: (2,1); [2, 1] | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].widget.wrong[other]` | SLIP (3, 1) | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].widget.wrong[sign]` | SLIP (-2, 1) | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].widget.wrong[swapped]` | SLIP (1, 2) | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].feedback.correct` | $\mathbf{A} - \mathbf{I} = \begin{pmatrix} 3 & -6 \\ 1 & -2 \end{pmatrix}$, and its second row gives $a - 2 = 0$. So $(2, 1)$, and $\mathbf{A}(2, 1) … | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].feedback.generic` | Not quite. Solve $(\mathbf{A} - \mathbf{I})(a, 1) = \mathbf{0}$ for $a$. | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].feedback.byKey.other` | That is $\mathbf{v}$, the eigenvector for 2. For $\mu = 1$ solve $(\mathbf{A} - \mathbf{I})\mathbf{x} = \mathbf{0}$. | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].feedback.byKey.sign` | Check the sign. The second row of $\mathbf{A} - \mathbf{I}$ is $(1, -2)$, so $a - 2 = 0$ and $a = 2$. | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].feedback.byKey.swapped` | That has the entries swapped. $a - 2 \cdot 1 = 0$ gives $a = 2$, so the vector is $(2, 1)$. | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[3].explain.text` | The eigenvectors for $\mu = 1$ are the nullspace of $\mathbf{A} - \mathbf{I}$. Its rows $(3, -6)$ and $(1, -2)$ both give $a = 2$. | correct | A - I = (3 -6; 1 -2): a = 2. |
| `items[0].parts[4].question` | The designer takes $\mathbf{w} = (5, 2)$. Using $\mathbf{v} = (3, 1)$ with eigenvalue 2 and $(2, 1)$ with eigenvalue 1 from part 4, find $\mathbf{A}^… | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].widget.answer` | KEY (50, 17) | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].widget.accept` | accepted forms: (50,17); [50, 17]; 16(3, 1) + (2, 1); (48, 16) + (2, 1) | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].widget.wrong[one-warp]` | SLIP (8, 3) | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].widget.wrong[times-four]` | SLIP (32, 12) | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].widget.wrong[carried]` | SLIP (86, 29) | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].feedback.correct` | $\mathbf{w} = (3, 1) + (2, 1)$. So $\mathbf{A}^4\mathbf{w} = 2^4(3, 1) + 1^4(2, 1) = (48, 16) + (2, 1) = (50, 17)$. | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].feedback.generic` | Not quite. Write $\mathbf{w}$ as a sum of the two eigenvectors, then raise each eigenvalue to the power 4. | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].feedback.byKey.one-warp` | That is $\mathbf{A}\mathbf{w}$, one warp. Four warps multiply the $(3, 1)$ part by $2^4 = 16$. | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].feedback.byKey.times-four` | You multiplied each eigenvalue by 4. Four warps raise it to the power 4: $2^4 = 16$ and $1^4 = 1$. | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].feedback.byKey.carried` | That uses $(-2, 1)$ as the second eigenvector, but $\mathbf{A}(-2, 1) = (-14, -3)$. With $(2, 1)$, $\mathbf{w} = (3, 1) + (2, 1)$. | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[0].parts[4].explain.text` | In eigen-coordinates $\mathbf{w}$ is $(1, 1)$. Four warps make them $(2^4, 1^4) = (16, 1)$, and $16(3, 1) + (2, 1) = (50, 17)$. | correct | w = (3,1) + (2,1); A^4 w = 16(3,1) + (2,1) = (50,17); slips (8,3), (32,12), (86,29) recomputed. |
| `items[1].prose` | A garden path is 1 metre wide and $n$ metres long. It is paved with square 1 by 1 slabs, all alike, and long 1 by 2 slabs in six colours. Let $t_n$ c… | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].question` | Find both eigenvalues of $\mathbf{A}$. Type them separated by a comma. | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].widget.answers` | KEY [3, -2] | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].widget.wrong[sign]` | SLIP 2, -3 | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].widget.wrong[dropped-sign]` | SLIP 3, 2 | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].widget.wrong[diagonal]` | SLIP 1, 0 | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].feedback.correct` | $\det(\mathbf{A} - \lambda\mathbf{I}) = (1 - \lambda)(-\lambda) - 6 = \lambda^2 - \lambda - 6 = (\lambda - 3)(\lambda + 2)$. So 3 and $-2$. | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].feedback.generic` | Not quite. Use $\lambda^2 - (\text{trace})\lambda + \det\mathbf{A} = 0$, with trace 1 and determinant $-6$. | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].feedback.byKey.sign` | Those solve $\lambda^2 + \lambda - 6 = 0$. The trace is $+1$, so the equation is $\lambda^2 - \lambda - 6 = 0$. | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].feedback.byKey.dropped-sign` | Check the sign of the second root: $(\lambda - 3)(\lambda + 2) = 0$ gives $\lambda = -2$. | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].feedback.byKey.diagonal` | Those are the diagonal entries. A triangular matrix shows its eigenvalues there, but $\mathbf{A}$ is not triangular. | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[0].explain.text` | The trace is 1 and $\det\mathbf{A} = 0 - 6 = -6$, so $\lambda^2 - \lambda - 6 = 0$. Its roots are 3 and $-2$. | correct | lambda^2 - lambda - 6 = (lambda - 3)(lambda + 2). |
| `items[1].parts[1].question` | Using $\lambda = 3$ from part 1, find the eigenvector whose second entry is 1. Type it as $(a, 1)$. | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].widget.answer` | KEY (3, 1) | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].widget.accept` | accepted forms: (3,1); [3, 1] | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].widget.wrong[other]` | SLIP (-2, 1) | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].widget.wrong[sign]` | SLIP (-3, 1) | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].feedback.correct` | $\mathbf{A} - 3\mathbf{I} = \begin{pmatrix} -2 & 6 \\ 1 & -3 \end{pmatrix}$, and $a - 3 = 0$. So $(3, 1)$: $\mathbf{A}(3, 1) = (9, 3)$. | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].feedback.generic` | Not quite. Solve $(\mathbf{A} - 3\mathbf{I})(a, 1) = \mathbf{0}$ for $a$. | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].feedback.byKey.other` | That is the eigenvector for $-2$. For 3 solve $(\mathbf{A} - 3\mathbf{I})(a, 1) = \mathbf{0}$. | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].feedback.byKey.sign` | Check the sign. The second row of $\mathbf{A} - 3\mathbf{I}$ is $(1, -3)$, so $a - 3 = 0$. | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[1].explain.text` | The second row of $\mathbf{A} - 3\mathbf{I}$ gives $a = 3$. Check: $\mathbf{A}(3, 1) = (3 + 6, 3) = 3(3, 1)$. | correct | A - 3I second row (1,-3): a = 3. |
| `items[1].parts[2].question` | The eigenvector for $-2$ is $(-2, 1)$ in the same way. Using $(3, 1)$ from part 2, write $\mathbf{u}_0 = c_1(3, 1) + c_2(-2, 1)$. Find $(c_1, c_2)$ a… | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].widget.answer` | KEY (\frac{3}{5}, \frac{2}{5}) | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].widget.accept` | accepted forms: (3/5, 2/5); (0.6, 0.4); [0.6, 0.4]; \frac{1}{5}(3, 2); 0.2(3, 2); (3/5,2/5) | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].widget.wrong[swapped]` | SLIP (\frac{2}{5}, \frac{3}{5}) | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].widget.wrong[not-split]` | SLIP (1, 1) | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].widget.wrong[carried]` | SLIP (-3, 4) | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].feedback.correct` | $3c_1 - 2c_2 = 1$ and $c_1 + c_2 = 1$. Then $5c_1 = 3$, so $c_1 = \tfrac35$ and $c_2 = \tfrac25$. | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].feedback.generic` | Not quite. Match both entries: $3c_1 - 2c_2 = 1$ and $c_1 + c_2 = 1$. | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].feedback.byKey.swapped` | The coefficients are swapped. Check: $\tfrac25(3, 1) + \tfrac35(-2, 1) = (0, 1)$, not $(1, 1)$. | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].feedback.byKey.not-split` | That is $\mathbf{u}_0$ itself, in the usual coordinates. Solve $3c_1 - 2c_2 = 1$ and $c_1 + c_2 = 1$. | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].feedback.byKey.carried` | That splits $(1, 1)$ along $(-3, 1)$ and $(-2, 1)$. The eigenvector for 3 is $(3, 1)$. | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].feedback.byKey.length` | Give both coefficients, as $(c_1, c_2)$. | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[2].explain.text` | Substitute $c_2 = 1 - c_1$ into the first equation: $5c_1 - 2 = 1$. So $(c_1, c_2) = (\tfrac35, \tfrac25)$. | correct | 3c1 - 2c2 = 1, c1 + c2 = 1: (3/5, 2/5). |
| `items[1].parts[3].question` | Part 3 gave $c_1 = \tfrac35$ and $c_2 = \tfrac25$, with eigenvalue 3 for $(3, 1)$ and $-2$ for $(-2, 1)$. Find $t_{10}$, the number of ways to pave a… | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].widget.answer` | KEY 35839 | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].widget.wrong[sign]` | SLIP 35019.8 | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].widget.wrong[first-entry]` | SLIP 105469 | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].widget.wrong[one-short]` | SLIP 11605 | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].widget.wrong[swapped]` | SLIP 24234 | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].feedback.correct` | $\mathbf{u}_{10} = \tfrac35 \cdot 3^{10}(3, 1) + \tfrac25(-2)^{10}(-2, 1)$. Its second entry is $t_{10} = \tfrac35 \cdot 59049 + \tfrac25 \cdot 1024 … | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].feedback.generic` | Not quite. $\mathbf{u}_{10} = c_1 3^{10}(3, 1) + c_2(-2)^{10}(-2, 1)$, and $t_{10}$ is its second entry. | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].feedback.byKey.sign` | $(-2)^{10}$ is positive, since the power is even. So add $\tfrac25 \cdot 1024$. | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].feedback.byKey.first-entry` | That is the first entry of $\mathbf{u}_{10}$, which is $t_{11}$. The second entry is $t_{10}$. | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].feedback.byKey.one-short` | That is $t_9$, the second entry of $\mathbf{u}_9$. Raise the eigenvalues to the power 10. | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].feedback.byKey.swapped` | You put $\tfrac25$ on $3^{10}$ and $\tfrac35$ on $(-2)^{10}$. Each coefficient stays with its own eigenvector. | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[1].parts[3].explain.text` | The eigenvalues differ, so the eigenvectors are independent and $\mathbf{A}^{10}$ acts on each part alone. The second entries give $t_n = \tfrac35 \c… | correct | t_n = (3/5)3^n + (2/5)(-2)^n; t_10 = 35839 also by direct recursion in concepts-r2 script; recurrence t_(n+1) = t_n + 6 t_(n-1) by last-slab cases. |
| `items[2].prose` | A bike scheme has 600 bikes and two stations, Hill and River. Each night a share $p$ of the bikes at Hill are ridden down to River, and 15% of the bi… | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].question` | In the steady state the bikes leaving Hill each night match the bikes arriving. Find the $p$ that gives 200 at Hill and 400 at River. Give a decimal. | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].widget.answer` | KEY 0.3 | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].widget.wrong[swapped]` | SLIP 0.075 | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].widget.wrong[total]` | SLIP 0.45 | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].feedback.correct` | $200p = 0.15 \times 400 = 60$, so $p = 0.3$. | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].feedback.generic` | Not quite. Set the flow out of Hill, $200p$, equal to the flow in from River. | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].feedback.byKey.swapped` | That sends a share $p$ of River's 400 down. The share $p$ applies to Hill's 200: $200p = 0.15 \times 400$. | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].feedback.byKey.total` | You used all 600 bikes as River's count. River holds 400, so $200p = 0.15 \times 400 = 60$. | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[0].explain.text` | A steady state solves $\mathbf{M}\mathbf{s} = \mathbf{s}$. The first row gives $(1 - p)200 + 0.15 \times 400 = 200$, so $200p = 60$ and $p = 0.3$. | correct | Balance 200p = 0.15 x 400. |
| `items[2].parts[1].question` | Using $p = 0.3$ from part 1, $\mathbf{M} = \begin{pmatrix} 0.7 & 0.15 \\ 0.3 & 0.85 \end{pmatrix}$. One eigenvalue is 1. Use the trace to find the ot… | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].widget.answer` | KEY 0.55 | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].widget.wrong[trace]` | SLIP 1.55 | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].widget.wrong[det-sign]` | SLIP 0.64 | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].widget.wrong[carried]` | SLIP 0.775 | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].feedback.correct` | The trace is $0.7 + 0.85 = 1.55$, so the other eigenvalue is $1.55 - 1 = 0.55$. The determinant agrees: $0.595 - 0.045 = 0.55$. | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].feedback.generic` | Not quite. The eigenvalues add to $0.7 + 0.85$. | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].feedback.byKey.trace` | That is the trace itself. The two eigenvalues add to it, so the other is $1.55 - 1$. | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].feedback.byKey.det-sign` | That adds $0.15 \times 0.3$ in the determinant. $\det\mathbf{M} = 0.595 - 0.045 = 0.55$, the product of the eigenvalues. | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].feedback.byKey.carried` | That follows from $p = 0.075$. With $p = 0.3$ the trace is $0.7 + 0.85 = 1.55$. | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[1].explain.text` | $1 + \lambda_2 = 1.55$, so $\lambda_2 = 0.55$. Every Markov matrix has eigenvalue 1, so the trace gives the other one. | correct | Trace 1.55 - 1; det 0.595 - 0.045. |
| `items[2].parts[2].question` | All 600 bikes start at Hill, and $(1, -1)$ is an eigenvector for $\lambda_2 = 0.55$ from part 2. How many bikes are at Hill after two nights? Give a … | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].widget.answer` | KEY 321 | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].widget.wrong[one-night]` | SLIP 420 | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].widget.wrong[no-steady]` | SLIP 181.5 | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].widget.wrong[river]` | SLIP 279 | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].widget.wrong[carried]` | SLIP 440.25 | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].feedback.correct` | $(600, 0) = (200, 400) + 400(1, -1)$. After two nights Hill holds $200 + 400 \times 0.55^2 = 200 + 121 = 321$. | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].feedback.generic` | Not quite. Split $(600, 0)$ into the steady state plus a multiple of $(1, -1)$, then shrink only that multiple. | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].feedback.byKey.one-night` | That is after one night. Two nights multiply the $(1, -1)$ part by $0.55^2 = 0.3025$. | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].feedback.byKey.no-steady` | You shrank all 600 bikes. Only the part away from the steady state shrinks: $(600, 0) = (200, 400) + 400(1, -1)$. | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].feedback.byKey.river` | That is River's count. Hill holds $200 + 121 = 321$. | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].feedback.byKey.carried` | That uses 0.775 from $p = 0.075$. With $\lambda_2 = 0.55$, the excess is $400 \times 0.3025 = 121$. | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[2].explain.text` | The steady part stays and the $(1, -1)$ part is multiplied by 0.55 each night. Directly: night 1 gives $(420, 180)$, night 2 gives $0.7 \times 420 + … | correct | (600,0) = (200,400) + 400(1,-1); 200 + 400 x 0.3025 = 321; direct iteration agrees. |
| `items[2].parts[3].question` | Using Hill $= 200 + 400(0.55)^k$ after $k$ nights, from part 3, after which night $k$ does Hill first hold fewer than 230 bikes? Give a whole number. | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].widget.answer` | KEY 5 | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].widget.wrong[rounded-down]` | SLIP 4 | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].widget.wrong[no-steady]` | SLIP 6 | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].feedback.correct` | The excess $400(0.55)^k$ must fall below 30: $0.55^4 = 0.0915$ gives 36.6, and $0.55^5 = 0.0503$ gives 20.1. So $k = 5$. | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].feedback.generic` | Not quite. Find the first $k$ with $400(0.55)^k < 30$. | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].feedback.byKey.rounded-down` | After 4 nights Hill holds $200 + 400 \times 0.0915 = 236.6$, still above 230. Round $k$ up. | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].feedback.byKey.no-steady` | You took the excess as 600. Hill starts 400 above the steady 200, so solve $400(0.55)^k < 30$. | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[2].parts[3].explain.text` | $(0.55)^k < 0.075$ needs $k > \ln 0.075 / \ln 0.55 = 4.33$. So night 5 is the first, with about 220 bikes at Hill. | correct | 400 x 0.55^k < 30: k = 5 (0.55^4 = 0.0915, 0.55^5 = 0.0503). |
| `items[3].prose` | A frog sits on one of three lily pads in a row: pad 1, pad 2 and pad 3. Each minute it hops to a neighbouring pad, choosing evenly when it has two. C… | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].question` | Find the steady state $\mathbf{s}$, with $\mathbf{M}\mathbf{s} = \mathbf{s}$ and entries adding to 1. Type it as $(s_1, s_2, s_3)$, with exact decima… | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].widget.answer` | KEY (0.25, 0.5, 0.25) | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].widget.accept` | accepted forms: (\frac{1}{4}, \frac{1}{2}, \frac{1}{4}); (1/4, 1/2, 1/4); [0.25, 0.5, 0.25]; \frac{1}{4}(1, 2, 1); 0.25(1, 2, 1); (0.25,0.5,0.25) | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].widget.wrong[unscaled]` | SLIP (1, 2, 1) | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].widget.wrong[uniform]` | SLIP (\frac{1}{3}, \frac{1}{3}, \frac{1}{3}) | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].feedback.correct` | $\mathbf{M}\mathbf{s} = \mathbf{s}$ gives $s_1 = \tfrac12 s_2$ and $s_3 = \tfrac12 s_2$, so $\mathbf{s}$ is a multiple of $(1, 2, 1)$. Scaled to add … | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].feedback.generic` | Not quite. Solve $(\mathbf{M} - \mathbf{I})\mathbf{s} = \mathbf{0}$, then scale so the entries add to 1. | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].feedback.byKey.unscaled` | That is the right direction, but shares add to 1. Divide by $1 + 2 + 1 = 4$. | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].feedback.byKey.uniform` | An even split is not steady here: $\mathbf{M}$ sends all of pads 1 and 3 to pad 2, so pad 2 would get $\tfrac23$. | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].feedback.byKey.length` | Give all three shares, as $(s_1, s_2, s_3)$. | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[0].explain.text` | The first and third rows of $\mathbf{M} - \mathbf{I}$ give $s_1 = s_3 = \tfrac12 s_2$. Dividing $(1, 2, 1)$ by 4 gives $(0.25, 0.5, 0.25)$. | correct | Rows 1 and 3 of M - I: s1 = s3 = s2/2. |
| `items[3].parts[1].question` | Find $\mathbf{M}(1, -2, 1)$. The vector $(1, -2, 1)$ is an eigenvector of $\mathbf{M}$. What is its eigenvalue? Give a whole number. | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].widget.answer` | KEY -1 | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].widget.wrong[dropped-sign]` | SLIP 1 | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].widget.wrong[middle-entry]` | SLIP -2 | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].feedback.correct` | $\mathbf{M}(1, -2, 1) = (0.5 \cdot (-2), 1 + 1, 0.5 \cdot (-2)) = (-1, 2, -1)$. That is $-1$ times the vector, so the eigenvalue is $-1$. | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].feedback.generic` | Not quite. Multiply out $\mathbf{M}(1, -2, 1)$ and compare it with $(1, -2, 1)$. | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].feedback.byKey.dropped-sign` | Check the sign. $\mathbf{M}(1, -2, 1) = (-1, 2, -1)$, which is $-1$ times $(1, -2, 1)$. | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].feedback.byKey.middle-entry` | That is the middle entry of the vector. The eigenvalue is the factor: $(-1, 2, -1) = -1 \cdot (1, -2, 1)$. | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[1].explain.text` | Row 1 gives $0.5 \times (-2) = -1$, row 2 gives $1 + 1 = 2$, row 3 gives $-1$. So $\mathbf{M}$ flips $(1, -2, 1)$: eigenvalue $-1$. | correct | M(1,-2,1) = (-1,2,-1). |
| `items[3].parts[2].question` | The frog starts on pad 1. Using the eigenvalue $-1$ from part 2, do the chances of the three pads settle to $\mathbf{s}$ as the minutes pass? | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].widget.options[flips].text` | KEY No. The part of the start along $(1, -2, 1)$ is multiplied by $-1$ each minute, so it never shrinks. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].widget.options[has-one].text` | option Yes, because $\mathbf{M}$ has eigenvalue 1 and its columns add to 1. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].widget.options[has-one].why` | Eigenvalue 1 gives the steady state. To settle, every other eigenvalue must also be below 1 in size, and $-1$ is not. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].widget.options[below-one].text` | option Yes, because $-1$ is less than 1. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].widget.options[below-one].why` | Size matters, not sign. The part along $(1, -2, 1)$ keeps its size and only flips, since $\|-1\| = 1$. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].widget.options[equal-ends].text` | option No, because pads 1 and 3 have the same steady share. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].widget.options[equal-ends].why` | Equal shares do not stop a chain settling. What stops it is the eigenvalue $-1$, whose part flips every minute. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].feedback.correct` | Right. The $(1, -2, 1)$ part flips sign each minute, so the frog alternates: after an odd number of hops it is always on pad 2. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].feedback.generic` | Not quite. A chain settles only when every eigenvalue other than 1 is below 1 in size. | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[2].explain.text` | From pad 1 the frog is on pad 2 after 1, 3, 5, ... minutes and never there after an even number. The part along $(1, -2, 1)$ keeps size 1 and flips, … | correct | Eigenvalue -1 has size 1: periodic, no convergence (Norris 1.8). |
| `items[3].parts[3].question` | The frog grows lazy: each minute it stays put with chance $\tfrac12$ and otherwise hops as before. Its chain is $\mathbf{L} = \tfrac12(\mathbf{I} + \… | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].widget.answer` | KEY (0, 0.5) | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].widget.accept` | accepted forms: (0, \frac{1}{2}); (0, 1/2); [0, 0.5]; (0,0.5) | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].widget.wrong[kept-m]` | SLIP (-1, 0) | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].widget.wrong[no-half]` | SLIP (0, 1) | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].widget.wrong[halved-only]` | SLIP (-0.5, 0) | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].widget.wrong[order]` | SLIP (0.5, 0) | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].feedback.correct` | If $\mathbf{M}\mathbf{x} = \lambda\mathbf{x}$ then $\mathbf{L}\mathbf{x} = \tfrac12(1 + \lambda)\mathbf{x}$. So $\tfrac12(1 - 1) = 0$ and $\tfrac12(1… | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].feedback.generic` | Not quite. Apply $\mathbf{L} = \tfrac12(\mathbf{I} + \mathbf{M})$ to each vector: $\mathbf{I}$ keeps it and $\mathbf{M}$ multiplies it by its eigenva… | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].feedback.byKey.kept-m` | Those are the eigenvalues of $\mathbf{M}$. $\mathbf{L}$ multiplies an eigenvector of $\mathbf{M}$ with eigenvalue $\lambda$ by $\tfrac12(1 + \lambda)… | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].feedback.byKey.no-half` | That is $1 + \lambda$, for $\mathbf{I} + \mathbf{M}$. $\mathbf{L}$ halves it: $\tfrac12(1 + 0) = \tfrac12$. | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].feedback.byKey.halved-only` | You halved $\mathbf{M}$'s eigenvalues but left out the $\mathbf{I}$. $\mathbf{L}$ gives $\tfrac12(1 + \lambda)$. | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].feedback.byKey.order` | Those are the two eigenvalues in the other order. Type the one for $(1, -2, 1)$ first. | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[3].explain.text` | $\mathbf{L}(1, -2, 1) = \tfrac12((1, -2, 1) + (-1, 2, -1)) = \mathbf{0}$, and $\mathbf{L}(1, 0, -1) = \tfrac12(1, 0, -1)$. So 0 and 0.5. | correct | L = (I + M)/2 maps eigenvalue lambda to (1 + lambda)/2: 0 and 0.5. |
| `items[3].parts[4].question` | The lazy frog starts on pad 1, and $(1, 0, 0) = \mathbf{s} + \tfrac12(1, 0, -1) + \tfrac14(1, -2, 1)$. Use $\mathbf{s}$ from part 1 and the eigenvalu… | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].widget.answer` | KEY 0.3125 | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].widget.wrong[half-dropped]` | SLIP 0.375 | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].widget.wrong[steady-only]` | SLIP 0.25 | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].widget.wrong[not-lazy]` | SLIP 0 | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].widget.wrong[carried]` | SLIP 0.75 | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].feedback.correct` | After 3 minutes the chances are $\mathbf{s} + \tfrac12(0.5)^3(1, 0, -1) + \tfrac14 \cdot 0^3(1, -2, 1)$. On pad 1 that is $0.25 + 0.0625 = 0.3125$. | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].feedback.generic` | Not quite. Keep $\mathbf{s}$, multiply the $(1, 0, -1)$ part by $0.5^3$ and the $(1, -2, 1)$ part by $0^3$. | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].feedback.byKey.half-dropped` | That adds 0.125 to 0.25. Either the $\tfrac12$ in front of $(1, 0, -1)$ was dropped, or 0.5 was squared instead of cubed. | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].feedback.byKey.steady-only` | That is the steady share alone. After 3 minutes the $(1, 0, -1)$ part is still $\tfrac12 \times 0.5^3 = 0.0625$. | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].feedback.byKey.not-lazy` | That uses $\mathbf{M}$'s eigenvalues, $-1$ and 0: the frog that always hops is never on pad 1 after 3 minutes. The lazy frog's are 0 and 0.5. | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].feedback.byKey.carried` | That uses eigenvalue 1 for $(1, 0, -1)$, from $\mathbf{I} + \mathbf{M}$. $\mathbf{L}$ halves it to 0.5. | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |
| `items[3].parts[4].explain.text` | Each eigen-part is multiplied by its eigenvalue each minute. The $(1, -2, 1)$ part is gone after one minute, and the $(1, 0, -1)$ part leaves $\tfrac… | correct | s + (1/2)(0.5)^3(1,0,-1): 0.25 + 0.0625; L^3 e1 by numpy. |

## l5-perpendicular-eigenvectors.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | A real symmetric matrix has real eigenvalues and perpendicular eigenvectors. Without symmetry, eigenvectors can slant. | correct | Strang 6.4 (spectral theorem); Axler 7.29 (real spectral theorem). |
| `summary.ideas[1]` | Unit eigenvectors as the columns of $\mathbf{Q}$ give $\mathbf{A} = \mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}^T$, and $\mathbf{Q}^{-1} = \mathbf{Q}^T$… | correct | Strang 6.4 (spectral theorem); Axler 7.29 (real spectral theorem). |
| `summary.ideas[2]` | Column by row, $\mathbf{A} = \sum_i \lambda_i\mathbf{q}_i\mathbf{q}_i^T$: one rank-one piece per eigen-direction. | correct | Strang 6.4 (spectral theorem); Axler 7.29 (real spectral theorem). |
| `summary.formula` | \mathbf{A} = \mathbf{A}^T \implies \mathbf{A} = \mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}^T = \sum_i \lambda_i\,\mathbf{q}_i\mathbf{q}_i^T \| $\mathbf… | correct | Strang 6.4 (spectral theorem); Axler 7.29 (real spectral theorem). |
| `summary.trap` | Distinct real eigenvalues do not make eigenvectors perpendicular: $\begin{pmatrix}2&1\\0&3\end{pmatrix}$ has eigenvectors 45° apart. Symmetry does. | correct | Strang 6.4 (spectral theorem); Axler 7.29 (real spectral theorem). |
| `objectives[0]` | Use the spectral theorem for symmetric matrices. | correct | Strang 6.4 (spectral theorem); Axler 7.29 (real spectral theorem). |
| `objectives[1]` | Write a symmetric matrix as $\mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}^T$ and as a sum of rank-one pieces. | correct | Strang 6.4 (spectral theorem); Axler 7.29 (real spectral theorem). |
| `screens[0].title` | A direction that only stretches | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].prose` | The matrix $\mathbf{A} = \begin{pmatrix}2&1\\1&2\end{pmatrix}$ sends $\mathbf{v}$ to $\mathbf{A}\mathbf{v}$. Drag the head of $\mathbf{v}$ and watch … | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].question` | Which $\mathbf{v}$ has its image $\mathbf{A}\mathbf{v}$ on the shaded line? | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].widget.options[diag].text` | KEY $\mathbf{v} = (1, 1)$, with $\mathbf{A}\mathbf{v} = (3, 3)$ | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].widget.options[axis].text` | option $\mathbf{v} = (1, 0)$, with $\mathbf{A}\mathbf{v} = (2, 0)$ | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].widget.options[axis].why` | You read the 2 on the diagonal as a stretch of $(1, 0)$. But $\mathbf{A}(1, 0) = (2, 1)$, which leaves the line. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].widget.options[longer].text` | option $\mathbf{v} = (1, 2)$, with $\mathbf{A}\mathbf{v} = (4, 5)$ | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].widget.options[longer].why` | You picked an image that is longer, but it has also turned. $(4, 5)$ is not a multiple of $(1, 2)$. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].widget.options[none].text` | option None: $\mathbf{A}$ turns every arrow | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].widget.options[none].why` | You stopped too soon. Drag $\mathbf{v}$ onto the diagonal and look again. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].hints[0]` | hint (nudge): Try arrows whose two entries are equal. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].hints[1]` | hint (point): Drag $\mathbf{v}$ onto the diagonal $y = x$. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].hints[2]` | hint (step): At $\mathbf{v} = (1, 1)$: $\mathbf{A}\mathbf{v} = (2 + 1, 1 + 2) = (3, 3) = 3\mathbf{v}$. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].feedback.correct` | $\mathbf{A}(1, 1) = (3, 3)$: stretched by 3, not turned. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].feedback.generic` | Not quite right. Drag $\mathbf{v}$ until $\mathbf{A}\mathbf{v}$ lies on the shaded line. | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[0].explain.text` | You found $\mathbf{v} = (1, 1)$, where $\mathbf{A}\mathbf{v} = 3\mathbf{v}$. So $(1, 1)$ is an eigenvector with eigenvalue 3. Every multiple of it wo… | correct | A(1,1) = (3,3); A(1,0) = (2,1); A(1,2) = (4,5). |
| `screens[1].title` | The second direction | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].prose` | $\mathbf{A}$ only stretches one more direction. The green arrow marks the first one, $(1, 1)$. Drag $\mathbf{v}$ round until $\mathbf{A}\mathbf{v}$ a… | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].question` | What angle does the second direction make with $(1, 1)$? | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].widget.options[ninety].text` | KEY 90° | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].widget.options[fortyfive].text` | option 45° | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].widget.options[fortyfive].why` | You stopped at $(1, 0)$ or $(0, 1)$, 45° from $(1, 1)$. Their images leave the shaded line. | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].widget.options[reverse].text` | option 180° | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].widget.options[reverse].why` | You found $(-1, -1)$. That is the same line as $(1, 1)$, just reversed. Look for a new line. | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].widget.options[only-one].text` | option There is no second direction | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].widget.options[only-one].why` | You did not try the other diagonal. Drag $\mathbf{v}$ to $(1, -1)$. | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].hints[0]` | hint (nudge): Try the other diagonal, through $(1, -1)$. | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].hints[1]` | hint (point): At $\mathbf{v} = (1, -1)$, compute $\mathbf{A}\mathbf{v}$. | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].feedback.correct` | $(1, -1)$ is the second direction, at a right angle to $(1, 1)$. | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].feedback.generic` | Not quite right. Drag $\mathbf{v}$ to $(1, -1)$ and read the caption. | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[1].explain.text` | At $(1, -1)$ you saw $\mathbf{A}\mathbf{v} = (1, -1) = \mathbf{v}$: eigenvalue 1. The dot product $(1, 1) \cdot (1, -1) = 1 - 1 = 0$. The two eigenve… | correct | A(1,-1) = (1,-1); (1,1).(1,-1) = 0. |
| `screens[2].title` | Eigenvectors as a basis | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].prose` | $\mathbf{A}$ equals its own transpose: it is **symmetric**. Scale its eigenvectors to length 1: $\mathbf{q}_1 = \tfrac{1}{\sqrt{2}}(1, 1)$ and $\math… | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].question` | Fill in $\mathbf{Q}^T\mathbf{A}\mathbf{Q}$. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].widget.rows[0][1]` | KEY cell Row 1 = 3 | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].widget.rows[0][2]` | KEY cell Row 1 = 0 | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].widget.rows[1][1]` | KEY cell Row 2 = 0 | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].widget.rows[1][2]` | KEY cell Row 2 = 1 | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].hints[0]` | hint (nudge): $\mathbf{A}\mathbf{Q}$ has columns $\mathbf{A}\mathbf{q}_1 = 3\mathbf{q}_1$ and $\mathbf{A}\mathbf{q}_2 = \mathbf{q}_2$. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].hints[1]` | hint (point): Entry $(i, j)$ of $\mathbf{Q}^T(\mathbf{A}\mathbf{Q})$ is $\mathbf{q}_i$ dotted with column $j$ of $\mathbf{A}\mathbf{Q}$. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].hints[2]` | hint (step): $\mathbf{q}_1 \cdot 3\mathbf{q}_1 = 3$, $\mathbf{q}_2 \cdot \mathbf{q}_2 = 1$, and every $\mathbf{q}_1 \cdot \mathbf{q}_2$ is 0. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].feedback.correct` | $\mathbf{Q}^T\mathbf{A}\mathbf{Q} = \begin{pmatrix}3&0\\0&1\end{pmatrix}$: the eigenvalues, on the diagonal. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].feedback.generic` | Not quite right. Use $\mathbf{A}\mathbf{q}_1 = 3\mathbf{q}_1$ and $\mathbf{A}\mathbf{q}_2 = \mathbf{q}_2$, then take dot products. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].feedback.byKey.r0c1` | Your top-left entry is off. It is $\mathbf{q}_1 \cdot \mathbf{A}\mathbf{q}_1 = 3\,\mathbf{q}_1 \cdot \mathbf{q}_1 = 3$. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].feedback.byKey.r0c2` | Your off-diagonal entry is not 0. It is $\mathbf{q}_1 \cdot \mathbf{q}_2$ times an eigenvalue, and $\mathbf{q}_1 \cdot \mathbf{q}_2 = 0$. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].feedback.byKey.r1c1` | Your off-diagonal entry is not 0. It is $\mathbf{q}_2 \cdot 3\mathbf{q}_1$, and $\mathbf{q}_2 \cdot \mathbf{q}_1 = 0$. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].feedback.byKey.r1c2` | Your bottom-right entry is off. It is $\mathbf{q}_2 \cdot \mathbf{A}\mathbf{q}_2 = \mathbf{q}_2 \cdot \mathbf{q}_2 = 1$. | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[2].explain.text` | $\mathbf{A}\mathbf{Q}$ has columns $3\mathbf{q}_1$ and $\mathbf{q}_2$. Multiplying by $\mathbf{Q}^T$ takes dot products with $\mathbf{q}_1$ and $\mat… | correct | Q^T A Q with q1 = (1,1)/sqrt 2, q2 = (-1,1)/sqrt 2 gives diag(3,1); numpy in script. |
| `screens[3].title` | An inverse for free | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].prose` | To get $\mathbf{A}$ back from $\mathbf{Q}^T\mathbf{A}\mathbf{Q} = \boldsymbol{\Lambda}$, we must undo $\mathbf{Q}$ and $\mathbf{Q}^T$. So we need $\m… | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].question` | Which matrix is $\mathbf{Q}^{-1}$? | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].widget.options[transpose].text` | KEY $\mathbf{Q}^T = \begin{pmatrix}\tfrac{1}{\sqrt{2}}&\tfrac{1}{\sqrt{2}}\\-\tfrac{1}{\sqrt{2}}&\tfrac{1}{\sqrt{2}}\end{pmatrix}$ | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].widget.options[recip].text` | option $\begin{pmatrix}\sqrt{2}&-\sqrt{2}\\\sqrt{2}&\sqrt{2}\end{pmatrix}$ | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].widget.options[recip].why` | You inverted each entry. An inverse undoes the whole map, not each number: this times $\mathbf{Q}$ is $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$, not $\… | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].widget.options[same].text` | option $\mathbf{Q} = \begin{pmatrix}\tfrac{1}{\sqrt{2}}&-\tfrac{1}{\sqrt{2}}\\\tfrac{1}{\sqrt{2}}&\tfrac{1}{\sqrt{2}}\end{pmatrix}$ | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].widget.options[same].why` | You used $\mathbf{Q}$ itself. $\mathbf{Q}$ turns the plane by 45°, and turning twice gives 90°, not $\mathbf{I}$. | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].widget.options[neg].text` | option $-\mathbf{Q} = \begin{pmatrix}-\tfrac{1}{\sqrt{2}}&\tfrac{1}{\sqrt{2}}\\-\tfrac{1}{\sqrt{2}}&-\tfrac{1}{\sqrt{2}}\end{pmatrix}$ | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].widget.options[neg].why` | You flipped every sign. That turns by 225°, and $-\mathbf{Q}\mathbf{Q} = -\mathbf{Q}^2$ is not $\mathbf{I}$. | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].hints[0]` | hint (nudge): What is $\mathbf{Q}^T\mathbf{Q}$ when the columns of $\mathbf{Q}$ are orthonormal? | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].hints[1]` | hint (point): Entry $(i, j)$ of $\mathbf{Q}^T\mathbf{Q}$ is $\mathbf{q}_i \cdot \mathbf{q}_j$. | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].hints[2]` | hint (step): $\mathbf{q}_i \cdot \mathbf{q}_j$ is 1 when $i = j$ and 0 otherwise, so $\mathbf{Q}^T\mathbf{Q} = \mathbf{I}$. | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].feedback.correct` | $\mathbf{Q}^T\mathbf{Q} = \mathbf{I}$, so $\mathbf{Q}^{-1} = \mathbf{Q}^T$. | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].feedback.generic` | Not quite right. Find the matrix whose rows dot with the columns of $\mathbf{Q}$ to give $\mathbf{I}$. | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[3].explain.text` | The rows of $\mathbf{Q}^T$ are $\mathbf{q}_1$ and $\mathbf{q}_2$, so $\mathbf{Q}^T\mathbf{Q}$ holds their dot products: $\mathbf{I}$. No elimination … | correct | Orthonormal columns give Q^T Q = I (Strang 6.4; Strang 4.4); option products recomputed. |
| `screens[4].title` | One piece per direction | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].prose` | Multiply out $\mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}^T$ column by row: $$\mathbf{A} = \lambda_1\mathbf{q}_1\mathbf{q}_1^T + \lambda_2\mathbf{q}_2\m… | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].question` | Fill in $\mathbf{C} = 5\,\mathbf{q}_1\mathbf{q}_1^T + 1\,\mathbf{q}_2\mathbf{q}_2^T$. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].widget.rows[0][1]` | KEY cell Row 1 = 3 | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].widget.rows[0][2]` | KEY cell Row 1 = 2 | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].widget.rows[1][1]` | KEY cell Row 2 = 2 | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].widget.rows[1][2]` | KEY cell Row 2 = 3 | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].hints[0]` | hint (nudge): Scale the first piece by 5 and the second by 1, then add. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].hints[1]` | hint (point): Every entry of $\mathbf{q}_1\mathbf{q}_1^T$ is $\tfrac{1}{2}$. The second piece has $-\tfrac{1}{2}$ off the diagonal. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].hints[2]` | hint (step): Diagonal: $5 \times \tfrac{1}{2} + \tfrac{1}{2} = 3$. Off the diagonal: $5 \times \tfrac{1}{2} - \tfrac{1}{2} = 2$. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].feedback.correct` | $\mathbf{C} = \begin{pmatrix}3&2\\2&3\end{pmatrix}$, and $\mathbf{C}(1, 1) = (5, 5)$ as planned. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].feedback.generic` | Not quite right. Add $5 \times$ the first piece to $1 \times$ the second, entry by entry. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].feedback.byKey.r0c1` | Your diagonal entry is off: $5 \times \tfrac{1}{2} + 1 \times \tfrac{1}{2} = 3$. Each piece carries a $\tfrac{1}{2}$. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].feedback.byKey.r1c2` | Your diagonal entry is off: $5 \times \tfrac{1}{2} + 1 \times \tfrac{1}{2} = 3$. Each piece carries a $\tfrac{1}{2}$. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].feedback.byKey.r0c2` | Your off-diagonal entry is off. The second piece subtracts there: $5 \times \tfrac{1}{2} - 1 \times \tfrac{1}{2} = 2$. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].feedback.byKey.r1c1` | Your off-diagonal entry is off. The second piece subtracts there: $5 \times \tfrac{1}{2} - 1 \times \tfrac{1}{2} = 2$. | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[4].explain.text` | You scaled each rank-one piece by its eigenvalue and added. Check: $\mathbf{C}(1, 1) = (5, 5)$ and $\mathbf{C}(-1, 1) = (-1, 1)$. Choosing perpendicu… | correct | q1 q1^T = (0.5 0.5; 0.5 0.5), q2 q2^T = (0.5 -0.5; -0.5 0.5); 5 and 1 weights give (3 2; 2 3). |
| `screens[5].title` | Two equal eigenvalues | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].prose` | Same pieces, but give both directions the eigenvalue 4. Then $\mathbf{D} = 4\,\mathbf{q}_1\mathbf{q}_1^T + 4\,\mathbf{q}_2\mathbf{q}_2^T = 4(\mathbf{… | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].question` | Which vectors are eigenvectors of $\mathbf{D}$? | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].widget.options[all].text` | KEY Every non-zero vector | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].widget.options[two].text` | option Only multiples of $\mathbf{q}_1$ and $\mathbf{q}_2$ | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].widget.options[two].why` | You kept the directions you built with. But the pieces add to $\mathbf{I}$, so $\mathbf{D} = 4\mathbf{I}$ stretches everything by 4. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].widget.options[axes].text` | option Only multiples of $(1, 0)$ and $(0, 1)$ | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].widget.options[axes].why` | You read $\mathbf{D}$ as diagonal and stopped at the axes. $4\mathbf{I}$ stretches every arrow, not only those. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].widget.options[broken].text` | option None: the theorem needs distinct eigenvalues | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].widget.options[broken].why` | You expected a repeated eigenvalue to break things. $4\mathbf{I}$ still has perpendicular eigenvectors: any pair will do. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].hints[0]` | hint (nudge): Add $\mathbf{q}_1\mathbf{q}_1^T$ and $\mathbf{q}_2\mathbf{q}_2^T$ entry by entry. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].hints[1]` | hint (point): The $\tfrac{1}{2}$ and $-\tfrac{1}{2}$ off the diagonal cancel. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].hints[2]` | hint (step): The pieces add to $\mathbf{I}$, so $\mathbf{D} = 4\mathbf{I}$ and $\mathbf{D}\mathbf{v} = 4\mathbf{v}$ for every $\mathbf{v}$. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].feedback.correct` | $\mathbf{D} = 4\mathbf{I}$, so every non-zero vector is an eigenvector. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].feedback.generic` | Not quite right. Add the two pieces and see what $\mathbf{D}$ is. | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[5].explain.text` | The pieces sum to $\mathbf{I}$, so $\mathbf{D} = 4\mathbf{I}$. With a repeated eigenvalue the eigen-directions fill a whole plane. Any orthonormal pa… | correct | The two projections add to I, so D = 4I; repeated eigenvalue: whole plane of eigenvectors. |
| `screens[6].title` | A matrix that is not symmetric | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].prose` | Now take $\mathbf{B} = \begin{pmatrix}2&1\\0&3\end{pmatrix}$, which is not symmetric. Its eigenvalues are 2 and 3, distinct and real. Drag $\mathbf{v… | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].question` | What angle do the two eigen-directions of $\mathbf{B}$ make? | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].widget.options[perp].text` | option 90°, as for $\mathbf{A}$ | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].widget.options[perp].why` | You assumed two distinct eigenvalues force a right angle. That needs symmetry. Drag $\mathbf{v}$ to $(1, 0)$, then to $(1, 1)$. | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].widget.options[forty-five].text` | KEY 45° | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].widget.options[one].text` | option There is only one eigen-direction | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].widget.options[one].why` | You found $(1, 0)$ and stopped. Two distinct eigenvalues give two directions: try $(1, 1)$. | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].hints[0]` | hint (nudge): Start with $\mathbf{v} = (1, 0)$. Then try the diagonal. | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].hints[1]` | hint (point): $\mathbf{B}(1, 0) = (2, 0)$. Where does $(1, 1)$ go? | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].hints[2]` | hint (step): $\mathbf{B}(1, 1) = (3, 3)$. The directions $(1, 0)$ and $(1, 1)$ meet at 45°. | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].feedback.correct` | $(1, 0)$ and $(1, 1)$, 45° apart. | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].feedback.generic` | Not quite right. Drag $\mathbf{v}$ to $(1, 0)$ and to $(1, 1)$ and compare. | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].feedback.byKey.perp` | You assumed two distinct eigenvalues force a right angle. Only a symmetric matrix promises that. $\mathbf{B}$'s eigenvectors $(1, 0)$ and $(1, 1)$ ar… | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[6].explain.text` | $\mathbf{B}(1, 0) = (2, 0)$ and $\mathbf{B}(1, 1) = (3, 3)$. The dot product $(1, 0) \cdot (1, 1) = 1$ is not 0, so the angle is 45°. Real, distinct … | correct | B = (2 1; 0 3): B(1,0) = (2,0), B(1,1) = (3,3); angle 45 degrees. |
| `screens[7].title` | The spectral theorem | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].prose` | Both symmetric matrices had perpendicular eigenvectors, and $\mathbf{B}$ did not. The **spectral theorem**: a real symmetric matrix has real eigenval… | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].question` | Which matrix is sure to have orthonormal eigenvectors? | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].widget.options[sym].text` | KEY $\begin{pmatrix}2&2\\2&-1\end{pmatrix}$ | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].widget.options[tri].text` | option $\begin{pmatrix}2&2\\0&-1\end{pmatrix}$ | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].widget.options[tri].why` | You saw distinct real eigenvalues, 2 and $-1$, and stopped. Without symmetry the eigenvectors $(1, 0)$ and $(2, -3)$ are not perpendicular. | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].widget.options[rot].text` | option $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].widget.options[rot].why` | You may have taken the zeros on the diagonal as a good sign. This is a quarter turn: no real direction is only stretched. | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].widget.options[near].text` | option $\begin{pmatrix}3&1\\2&3\end{pmatrix}$ | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].widget.options[near].why` | You matched the diagonal and ignored the corners. 1 and 2 differ, so this is not symmetric. | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].hints[0]` | hint (nudge): Compare each matrix with its transpose. | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].feedback.correct` | Only $\begin{pmatrix}2&2\\2&-1\end{pmatrix}$ equals its transpose. | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].feedback.generic` | Not quite right. The theorem needs $\mathbf{A} = \mathbf{A}^T$: the two off-diagonal entries must match. | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[7].explain.text` | Its eigenvalues are 3 and $-2$, with eigenvectors $(2, 1)$ and $(1, -2)$: perpendicular, as promised. The triangular matrix has real eigenvalues but … | correct | Strang 6.4; (2 2; 2 -1) has eigenpairs (3; (2,1)), (-2; (1,-2)); (2 2; 0 -1) has (2,-3) for -1. |
| `screens[8].title` | Why perpendicular | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].prose` | Take $\mathbf{A} = \mathbf{A}^T$ with $\mathbf{A}\mathbf{v}_1 = \lambda_1\mathbf{v}_1$, $\mathbf{A}\mathbf{v}_2 = \lambda_2\mathbf{v}_2$ and $\lambda… | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].question` | Put the lines of the derivation in order. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].widget.answer` | KEY ['start', 'transpose', 'symmetric', 'other', 'conclude'] | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].widget.lines[start]` | step 1: $\lambda_1(\mathbf{v}_1 \cdot \mathbf{v}_2) = (\mathbf{A}\mathbf{v}_1) \cdot \mathbf{v}_2$, since $\mathbf{A}\mathbf{v}_1 = \lambda_1\mathbf{… | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].widget.lines[transpose]` | step 2: $= \mathbf{v}_1^T\mathbf{A}^T\mathbf{v}_2$, since $(\mathbf{A}\mathbf{v}_1)^T = \mathbf{v}_1^T\mathbf{A}^T$ | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].widget.lines[symmetric]` | step 3: $= \mathbf{v}_1^T\mathbf{A}\mathbf{v}_2 = \mathbf{v}_1 \cdot (\mathbf{A}\mathbf{v}_2)$, since $\mathbf{A}^T = \mathbf{A}$ | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].widget.lines[other]` | step 4: $= \lambda_2(\mathbf{v}_1 \cdot \mathbf{v}_2)$, since $\mathbf{A}\mathbf{v}_2 = \lambda_2\mathbf{v}_2$ | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].widget.lines[conclude]` | step 5: So $(\lambda_1 - \lambda_2)(\mathbf{v}_1 \cdot \mathbf{v}_2) = 0$, and $\lambda_1 \neq \lambda_2$ forces $\mathbf{v}_1 \cdot \mathbf{v}_2 = 0$ | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].hints[0]` | hint (nudge): Start from $\lambda_1$ and finish with $\lambda_2$. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].hints[1]` | hint (point): Symmetry is used once, after the transpose appears. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].hints[2]` | hint (step): Eigenvector, transpose, symmetry, eigenvector, then subtract the two ends. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].feedback.correct` | Symmetry carried $\mathbf{A}$ across the dot product. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].feedback.generic` | Not quite right. Start with $\lambda_1$, write the dot product as a transpose, use symmetry, then reach $\lambda_2$. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].feedback.byKey.symmetric` | You used symmetry before there was an $\mathbf{A}^T$ to replace. Write $(\mathbf{A}\mathbf{v}_1)^T$ as $\mathbf{v}_1^T\mathbf{A}^T$ first. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].feedback.byKey.conclude` | The conclusion needs both ends: $\lambda_1(\mathbf{v}_1 \cdot \mathbf{v}_2)$ and $\lambda_2(\mathbf{v}_1 \cdot \mathbf{v}_2)$. Put it last. | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[8].explain.text` | Only one line used symmetry: replacing $\mathbf{A}^T$ by $\mathbf{A}$. For $\mathbf{B}$ in the trap that line fails, and so does the conclusion. With… | correct | Strang 6.4 proof: lambda1 v1.v2 = (Av1).v2 = v1.(Av2) = lambda2 v1.v2. |
| `screens[9].title` | Perpendicular portfolios | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].prose` | A risk model gives two stocks' daily covariance matrix, in $\%^2$: $\boldsymbol{\Sigma} = \begin{pmatrix}1.1&0.3\\0.3&1.9\end{pmatrix}$. A covariance… | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].question` | Without solving anything, which is the other eigen-direction? | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].widget.options[perp].text` | KEY $(3, -1)$ | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].widget.options[flip].text` | option $(1, -3)$ | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].widget.options[flip].why` | You flipped one sign. $(1, 3) \cdot (1, -3) = 1 - 9 = -8$, not 0. | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].widget.options[swap].text` | option $(3, 1)$ | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].widget.options[swap].why` | You swapped the entries without a sign change. $(1, 3) \cdot (3, 1) = 6$, not 0. | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].widget.options[reverse].text` | option $(-1, -3)$ | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].widget.options[reverse].why` | That is $(1, 3)$ reversed: the same line, not a new direction. | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].hints[0]` | hint (nudge): $\boldsymbol{\Sigma}$ is symmetric. What does the spectral theorem say about its eigenvectors? | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].hints[1]` | hint (point): You need a direction with zero dot product with $(1, 3)$. | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].hints[2]` | hint (step): $(1, 3) \cdot (3, -1) = 3 - 3 = 0$. | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].feedback.correct` | $(1, 3) \cdot (3, -1) = 0$. | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].feedback.generic` | Not quite right. Find the direction whose dot product with $(1, 3)$ is 0. | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `screens[9].explain.text` | Symmetry made the second eigenvector perpendicular, with no algebra. Check: $\boldsymbol{\Sigma}(1, 3) = (2.0, 6.0)$, eigenvalue 2.0, and $\boldsymbo… | correct | Sigma(1,3) = (2,6), Sigma(3,-1) = (3,-1); perpendicular by symmetry. |
| `quiz[0].prose` | $\mathbf{Q} = \begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$ has orthonormal columns. | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].question` | What is the top-right entry of $\mathbf{Q}^{-1}$? | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].widget.answer` | KEY 0.8 | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].widget.accept` | 0.8: $\mathbf{Q}^{-1} = \mathbf{Q}^T$, whose top-right entry is the bottom-left of $\mathbf{Q}$. | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].widget.wrong[copied]` | SLIP -0.8 | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].widget.wrong[recip]` | SLIP -1.25 | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].feedback.correct` | $\mathbf{Q}^{-1} = \mathbf{Q}^T$, so the top-right entry is 0.8. | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].feedback.generic` | Not quite right. Orthonormal columns give $\mathbf{Q}^{-1} = \mathbf{Q}^T$. | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].feedback.byKey.copied` | You copied the entry of $\mathbf{Q}$. The inverse is the transpose: its top-right is $\mathbf{Q}$'s bottom-left. | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].feedback.byKey.recip` | You took $1/(-0.8)$. An inverse matrix is not the reciprocal of each entry. | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[0].explain.text` | The columns are orthonormal: $0.6^2 + 0.8^2 = 1$ and $(0.6)(-0.8) + (0.8)(0.6) = 0$. So $\mathbf{Q}^T\mathbf{Q} = \mathbf{I}$ and $\mathbf{Q}^{-1} = … | correct | Q^-1 = Q^T: top-right is 0.8; slips -0.8, -1.25. |
| `quiz[1].prose` | A symmetric $\mathbf{A}$ has eigenvalue 4 along $\mathbf{q}_1 = \tfrac{1}{\sqrt{2}}(1, 1)$ and eigenvalue 2 along $\mathbf{q}_2 = \tfrac{1}{\sqrt{2}}… | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].question` | What is the off-diagonal entry of $\mathbf{A}$? | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].widget.answer` | KEY 1 | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].widget.accept` | 1: $\mathbf{A} = 4\mathbf{q}_1\mathbf{q}_1^T + 2\mathbf{q}_2\mathbf{q}_2^T = \begin{pmatrix}3&1\\1&3\end{pmatrix}$. | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].widget.wrong[diag]` | SLIP 3 | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].widget.wrong[no-half]` | SLIP 2 | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].widget.wrong[sum]` | SLIP 6 | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].feedback.correct` | $4 \times \tfrac{1}{2} - 2 \times \tfrac{1}{2} = 1$. | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].feedback.generic` | Not quite right. Add $4\,\mathbf{q}_1\mathbf{q}_1^T$ and $2\,\mathbf{q}_2\mathbf{q}_2^T$. | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].feedback.byKey.diag` | That is the diagonal entry, $4 \times \tfrac{1}{2} + 2 \times \tfrac{1}{2}$. Off the diagonal the second piece subtracts. | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].feedback.byKey.no-half` | You left out the $\tfrac{1}{2}$ in each $\mathbf{q}\mathbf{q}^T$: $4 - 2 = 2$. Each unit vector carries $\tfrac{1}{\sqrt{2}}$. | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].feedback.byKey.sum` | You added the eigenvalues. Their sum, 6, is the sum of the diagonal entries. | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[1].explain.text` | $\mathbf{q}_1\mathbf{q}_1^T$ has every entry $\tfrac{1}{2}$, and $\mathbf{q}_2\mathbf{q}_2^T$ has $-\tfrac{1}{2}$ off the diagonal. So $\mathbf{A} = … | correct | 4(1/2) - 2(1/2) = 1; A = (3 1; 1 3). |
| `quiz[2].prose` | $\mathbf{A} = \begin{pmatrix}7&0\\0&7\end{pmatrix}$ has the eigenvalue 7 twice. | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].question` | Which statement is true? | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].widget.options[any].text` | KEY Every non-zero vector is an eigenvector, and any orthonormal pair can be $\mathbf{q}_1, \mathbf{q}_2$ | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].widget.options[axes].text` | option Only $(1, 0)$ and $(0, 1)$ are eigenvectors | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].widget.options[axes].why` | You read the eigenvectors off the diagonal shape. $7\mathbf{I}$ stretches every vector by 7. | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].widget.options[fails].text` | option The spectral theorem fails: the eigenvalues repeat | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].widget.options[fails].why` | You took distinct eigenvalues as a condition of the theorem. It is only a condition of the perpendicularity proof. | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].widget.options[none].text` | option It has no eigenvectors | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].widget.options[none].why` | You may have looked for a single special direction. Every direction is special here. | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].feedback.correct` | $7\mathbf{I}\mathbf{v} = 7\mathbf{v}$ for every $\mathbf{v}$. | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].feedback.generic` | Not quite right. Compute $\mathbf{A}\mathbf{v}$ for any $\mathbf{v}$. | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[2].explain.text` | $\mathbf{A}\mathbf{v} = 7\mathbf{v}$ for every $\mathbf{v}$, so every non-zero vector is an eigenvector. Any rotation $\mathbf{Q}$ gives $\mathbf{Q}(… | correct | 7I v = 7v for every v; the spectral theorem holds with repeated eigenvalues (Axler 7.29). |
| `quiz[3].prose` | Each matrix has two distinct real eigenvalues. | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].question` | Which one has eigenvectors that are not perpendicular? | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].widget.options[tri].text` | KEY $\begin{pmatrix}1&1\\0&2\end{pmatrix}$ | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].widget.options[s1].text` | option $\begin{pmatrix}5&2\\2&1\end{pmatrix}$ | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].widget.options[s1].why` | You may have been put off by the uneven diagonal. This one is symmetric, so its eigenvectors are perpendicular. | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].widget.options[diag].text` | option $\begin{pmatrix}1&0\\0&7\end{pmatrix}$ | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].widget.options[diag].why` | A diagonal matrix is symmetric. Its eigenvectors are the axes, at 90°. | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].widget.options[s2].text` | option $\begin{pmatrix}4&-3\\-3&4\end{pmatrix}$ | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].widget.options[s2].why` | You may have read the negative entries as a problem. They match, so this is symmetric: eigenvectors $(1, 1)$ and $(1, -1)$. | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].feedback.correct` | $(1, 0)$ and $(1, 1)$ are its eigenvectors, 45° apart. | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].feedback.generic` | Not quite right. Find the matrix that is not equal to its transpose. | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |
| `quiz[3].explain.text` | $\begin{pmatrix}1&1\\0&2\end{pmatrix}$ sends $(1, 0)$ to itself and $(1, 1)$ to $(2, 2)$. Those eigenvectors have dot product 1, so they are not perp… | correct | (1 1; 0 2): eigenvectors (1,0), (1,1), dot product 1. |

## l6-bowls.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | $\mathbf{A}$ is positive definite when $\mathbf{x}^T\mathbf{A}\mathbf{x} > 0$ for every $\mathbf{x} \neq \mathbf{0}$: its graph is a bowl. | correct | Strang 6.5: the equivalent tests for positive definiteness; semidefinite case. |
| `summary.ideas[1]` | For symmetric $\mathbf{A}$ the tests agree: positive eigenvalues, positive pivots, positive leading determinants, or $\mathbf{R}^T\mathbf{R}$ with in… | correct | Strang 6.5: the equivalent tests for positive definiteness; semidefinite case. |
| `summary.ideas[2]` | Semidefinite allows 0: a trough with a flat direction, where some $\mathbf{x} \neq \mathbf{0}$ gives $\mathbf{x}^T\mathbf{A}\mathbf{x} = 0$. | correct | Strang 6.5: the equivalent tests for positive definiteness; semidefinite case. |
| `summary.formula` | \mathbf{x}^T\mathbf{A}\mathbf{x} = \lambda_1c_1^2 + \lambda_2c_2^2 \| Here $\mathbf{x} = c_1\mathbf{q}_1 + c_2\mathbf{q}_2$. Every $\lambda_i > 0$ gi… | correct | Strang 6.5: the equivalent tests for positive definiteness; semidefinite case. |
| `summary.trap` | Positive entries do not make a bowl: $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ has eigenvalues 3 and $-1$, and $(1, -1)$ gives $-2$. | correct | Strang 6.5: the equivalent tests for positive definiteness; semidefinite case. |
| `objectives[0]` | Test a matrix for positive definiteness in several ways. | correct | Strang 6.5: the equivalent tests for positive definiteness; semidefinite case. |
| `objectives[1]` | Tell a bowl from a trough and a saddle by the signs of the eigenvalues. | correct | Strang 6.5: the equivalent tests for positive definiteness; semidefinite case. |
| `screens[0].title` | A number from a matrix | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].prose` | For $\mathbf{A} = \begin{pmatrix}2&1\\1&2\end{pmatrix}$ and $\mathbf{x} = (x, y)$, multiply out $\mathbf{x}^T\mathbf{A}\mathbf{x} = 2x^2 + 2xy + 2y^2… | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].question` | What is $\mathbf{x}^T\mathbf{A}\mathbf{x}$ at $\mathbf{x} = (1, -1)$? | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].widget.answer` | KEY 2 | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].widget.accept` | 2: $2(1)^2 + 2(1)(-1) + 2(-1)^2 = 2 - 2 + 2$. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].widget.wrong[plus]` | SLIP 6 | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].widget.wrong[no-cross]` | SLIP 4 | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].widget.wrong[half-cross]` | SLIP 3 | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].hints[0]` | hint (nudge): Drag P to $(1, -1)$, or put $x = 1$, $y = -1$ into the formula. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].hints[1]` | hint (point): The cross term $2xy$ is negative here. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].hints[2]` | hint (step): $2 - 2 + 2 = 2$. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].feedback.correct` | $2 - 2 + 2 = 2$: still positive. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].feedback.generic` | Not quite right. Put $x = 1$ and $y = -1$ into $2x^2 + 2xy + 2y^2$. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].feedback.byKey.plus` | You used $(1, 1)$, where the cross term adds. At $(1, -1)$ it subtracts. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].feedback.byKey.no-cross` | You dropped the cross term $2xy$. Both off-diagonal 1s contribute to it. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].feedback.byKey.half-cross` | You counted the off-diagonal entry once. It appears twice in $\mathbf{x}^T\mathbf{A}\mathbf{x}$, giving $2xy$. | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[0].explain.text` | At $(1, -1)$ the cross term $-2$ cancels one square, leaving 2. Each off-diagonal entry adds $xy$, so the two give $2xy$. P sits on the ring where th… | correct | x^T A x = 2x^2 + 2xy + 2y^2; at (1,-1): 2; slips 6, 4, 3. |
| `screens[1].title` | Slide the corner entries | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].prose` | Now $\mathbf{A} = \begin{pmatrix}2&b\\b&2\end{pmatrix}$, so $\mathbf{x}^T\mathbf{A}\mathbf{x} = 2x^2 + 2bxy + 2y^2$. Blue rings are where it equals 1… | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].question` | For which $b$ are the blue curves closed rings round the origin? | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].widget.options[inside].text` | KEY $-2 < b < 2$ | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].widget.options[positive].text` | option $b > 0$ | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].widget.options[positive].why` | You tried only positive $b$. At $b = -1$ the rings close too, and at $b = 2.5$ they open. | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].widget.options[closed].text` | option $-2 \le b \le 2$ | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].widget.options[closed].why` | You included the ends. At $b = 2$ the rings open into parallel lines: a trough. | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].widget.options[all].text` | option Every $b$ | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].widget.options[all].why` | Slide past 2. The amber curves appear: the value goes negative, so the bowl is gone. | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].hints[0]` | hint (nudge): Watch the caption as the rings open. Which eigenvalue reaches 0? | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].feedback.correct` | Both eigenvalues $2 \pm b$ are positive exactly when $-2 < b < 2$. | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].feedback.generic` | Not quite right. Slide $b$ to 2 and to $-2$, and watch the rings. | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[1].explain.text` | Inside $-2 < b < 2$ both eigenvalues are positive and the rings close: a bowl. At $b = \pm 2$ one eigenvalue is 0 and the rings become parallel lines… | correct | Eigenvalues 2 + b and 2 - b; both positive iff -2 < b < 2; at b = 2 the form is 2(x + y)^2. |
| `screens[2].title` | The lowest point on the circle | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].prose` | When $\mathbf{x}^T\mathbf{A}\mathbf{x} > 0$ for every $\mathbf{x} \neq \mathbf{0}$, $\mathbf{A}$ is **positive definite**: its graph is a bowl. How s… | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].question` | What is the smallest value of $\mathbf{x}^T\mathbf{A}\mathbf{x}$ on the unit circle? | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].widget.answer` | KEY 0.5 | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].widget.accept` | 0.5, at $\pm\tfrac{1}{\sqrt{2}}(1, -1)$: the smaller eigenvalue $2 - 1.5$. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].widget.wrong[largest]` | SLIP 3.5 | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].widget.wrong[start]` | SLIP 2 | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].widget.wrong[zero]` | SLIP 0 | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].hints[0]` | hint (nudge): Drag P all the way round and watch the caption. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].hints[1]` | hint (point): The value is lowest on the diagonal through $(1, -1)$. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].hints[2]` | hint (step): At $\tfrac{1}{\sqrt{2}}(1, -1)$: $\tfrac{1}{2}(2 - 3 + 2) = 0.5$. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].feedback.correct` | 0.5, at $\tfrac{1}{\sqrt{2}}(1, -1)$, the eigenvector of the smaller eigenvalue. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].feedback.generic` | Not quite right. Drag P round the whole circle and take the lowest reading. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].feedback.byKey.largest` | That is the largest value, at $\tfrac{1}{\sqrt{2}}(1, 1)$. Keep going round to the other diagonal. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].feedback.byKey.start` | That is the value where P started, at $(1, 0)$. Drag it round the circle. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].feedback.byKey.zero` | Zero happens only at the origin, which is off the circle. On the circle the bowl is at least 0.5 high. | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[2].explain.text` | The lowest reading, 0.5, came at the unit eigenvector $\mathbf{q}_2 = \tfrac{1}{\sqrt{2}}(1, -1)$. There $\mathbf{q}_2^T\mathbf{A}\mathbf{q}_2 = \lam… | correct | Rayleigh quotient minimum is the smallest eigenvalue 0.5 at (1,-1)/sqrt 2 (Strang 6.5; Horn and Johnson 4.2.2); grid over the circle in concepts-r2 script. |
| `screens[3].title` | A test by elimination | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].prose` | Eigenvalues are slow to find for big matrices. Elimination is quicker. For a symmetric matrix, the pivots are positive exactly when the eigenvalues a… | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].question` | What is the second pivot? | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].widget.answer` | KEY 1.5 | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].widget.accept` | 1.5: $2 - \tfrac{1}{2} \times 1$. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].widget.wrong[full-row]` | SLIP 1 | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].widget.wrong[eigen]` | SLIP 3 | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].widget.wrong[added]` | SLIP 2.5 | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].hints[0]` | hint (nudge): Subtract $\tfrac{1}{2}$ of row 1 from row 2. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].hints[1]` | hint (point): Row 2 is $(1, 2)$ and half of row 1 is $(1, \tfrac{1}{2})$. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].hints[2]` | hint (step): $(1, 2) - (1, \tfrac{1}{2}) = (0, 1.5)$. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].feedback.correct` | Pivots 2 and 1.5, both positive. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].feedback.generic` | Not quite right. Subtract half of row 1 from row 2, then read the new diagonal entry. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].feedback.byKey.full-row` | You subtracted all of row 1. The multiplier is $\tfrac{1}{2}$, so only half of the 1 comes off. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].feedback.byKey.eigen` | That is the larger eigenvalue. Pivots and eigenvalues differ, but they agree in sign. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].feedback.byKey.added` | You added half of row 1. Elimination subtracts it, to clear the entry below the pivot. | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[3].explain.text` | Pivots 2 and 1.5 are both positive, as the eigenvalues 3 and 1 are. Their product, 3, is $\det\mathbf{A}$, and so is $3 \times 1$. For $\begin{pmatri… | correct | Second pivot 2 - (1/2)1 = 1.5; pivots and eigenvalues share signs for symmetric matrices (Strang 6.5, law of inertia). |
| `screens[4].title` | Corner determinants | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].prose` | The pivots can be read from determinants. Take the top-left $1 \times 1$, $2 \times 2$ and $3 \times 3$ corners of $\mathbf{K}$, the **leading** subm… | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].question` | Fill in the three leading determinants. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].widget.rows[0][1]` | KEY cell $1 \times 1$ = 2 | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].widget.rows[1][1]` | KEY cell $2 \times 2$ = 3 | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].widget.rows[2][1]` | KEY cell $3 \times 3$ = 4 | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].hints[0]` | hint (nudge): The $2 \times 2$ corner is $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].hints[1]` | hint (point): Expand the $3 \times 3$ along the first row; the 0 kills one term. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].hints[2]` | hint (step): $2(4 - 1) - (-1)(-2 - 0) = 6 - 2 = 4$. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].feedback.correct` | 2, 3 and 4: all positive, so $\mathbf{K}$ is positive definite. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].feedback.generic` | Not quite right. Compute each corner's determinant in turn. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].feedback.byKey.r1c1` | Your $2 \times 2$ is off: $2 \times 2 - (-1)(-1) = 3$. The two $-1$s multiply to $+1$. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].feedback.byKey.r2c1` | Your $3 \times 3$ is off. Along row 1: $2(2 \cdot 2 - 1) - (-1)((-1)(2) - 0) = 6 - 2 = 4$. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].feedback.byKey.r0c1` | The $1 \times 1$ corner is just the entry 2. | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[4].explain.text` | The determinants are 2, 3 and 4. Each pivot is a ratio of them: $2$, $\tfrac{3}{2}$ and $\tfrac{4}{3}$. All positive, so $\mathbf{K}$ is positive def… | correct | Leading minors 2, 3, 4; pivots are their ratios; Sylvester criterion (Horn and Johnson 7.2.5); eigenvalues 2, 2 +- sqrt 2. |
| `screens[5].title` | A matrix times its transpose | imprecise | Finding 6: the screen builds R^T R, a transpose times its matrix; "a matrix times its transpose" is R R^T, here 3 by 3. |
| `screens[5].prose` | A last test builds the bowl directly. If $\mathbf{A} = \mathbf{R}^T\mathbf{R}$, then $\mathbf{x}^T\mathbf{A}\mathbf{x} = (\mathbf{R}\mathbf{x})^T(\ma… | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].question` | Fill in $\mathbf{R}^T\mathbf{R}$. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].widget.rows[0][1]` | KEY cell Row 1 = 2 | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].widget.rows[0][2]` | KEY cell Row 1 = 1 | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].widget.rows[1][1]` | KEY cell Row 2 = 1 | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].widget.rows[1][2]` | KEY cell Row 2 = 2 | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].hints[0]` | hint (nudge): Entry $(i, j)$ is column $i$ of $\mathbf{R}$ dotted with column $j$. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].hints[1]` | hint (point): The columns of $\mathbf{R}$ are $(1, 1, 0)$ and $(0, 1, 1)$. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].hints[2]` | hint (step): $(1,1,0)\cdot(1,1,0) = 2$, $(1,1,0)\cdot(0,1,1) = 1$, $(0,1,1)\cdot(0,1,1) = 2$. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].feedback.correct` | $\mathbf{R}^T\mathbf{R} = \mathbf{A}$, the matrix from the first screen. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].feedback.generic` | Not quite right. Dot the columns of $\mathbf{R}$ with each other. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].feedback.byKey.r0c1` | Your top-left entry is off: column 1 dotted with itself is $1 + 1 + 0 = 2$. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].feedback.byKey.r1c2` | Your bottom-right entry is off: column 2 dotted with itself is $0 + 1 + 1 = 2$. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].feedback.byKey.r0c2` | Your off-diagonal entry is off: the columns share only the middle 1, so the dot product is 1. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].feedback.byKey.r1c1` | Your off-diagonal entry is off: the columns share only the middle 1, so the dot product is 1. | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[5].explain.text` | $\mathbf{R}^T\mathbf{R}$ is $\mathbf{A}$ again. At $\mathbf{x} = (1, -1)$, $\mathbf{R}\mathbf{x} = (1, 0, -1)$ and $\|\mathbf{R}\mathbf{x}\|^2 = 2$, … | correct | R^T R = (2 1; 1 2); x^T R^T R x = \|Rx\|^2 (Strang 6.5). |
| `screens[6].title` | Positive entries | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].prose` | Every entry of $\mathbf{T} = \begin{pmatrix}1&2\\2&1\end{pmatrix}$ is positive. Its form is $\mathbf{x}^T\mathbf{T}\mathbf{x} = x^2 + 4xy + y^2$. Dra… | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].question` | Is $\mathbf{T}$ positive definite? | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].widget.options[entries].text` | option Yes: every entry is positive | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].widget.options[entries].why` | You read positive entries as a positive matrix. The test is about $\mathbf{x}^T\mathbf{T}\mathbf{x}$: try P at $(1, -1)$. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].widget.options[diagonal].text` | option Yes: both diagonal entries are positive | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].widget.options[diagonal].why` | You checked only the axes, where the value is $x^2$ or $y^2$. Off the axes the $4xy$ term can win. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].widget.options[no].text` | KEY No: at $(1, -1)$ the value is $-2$ | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].widget.options[zero].text` | option No: at $(1, -1)$ the value is 0 | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].widget.options[zero].why` | You used $2xy$, counting the off-diagonal 2 once. It counts twice: $4xy = -4$, so the value is $1 - 4 + 1 = -2$. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].hints[0]` | hint (nudge): Positive definite needs a positive value at every $\mathbf{x} \neq \mathbf{0}$. Look for one that fails. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].hints[1]` | hint (point): Make $xy$ negative: try P at $(1, -1)$. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].hints[2]` | hint (step): $1 + 4(1)(-1) + 1 = -2$. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].feedback.correct` | $\mathbf{x}^T\mathbf{T}\mathbf{x} = -2$ at $(1, -1)$, so $\mathbf{T}$ is not positive definite. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].feedback.generic` | Not quite right. Drag P to $(1, -1)$ and read the value. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].feedback.byKey.entries` | You read positive entries as a positive definite matrix. At $(1, -1)$ the value is $1 - 4 + 1 = -2$. The eigenvalues are 3 and $-1$. | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[6].explain.text` | At $(1, -1)$ the cross term $-4$ beats the squares: $1 - 4 + 1 = -2$. The eigenvalues are 3 and $-1$, and the second pivot is $1 - 4 = -3$. The conto… | correct | x^2 + 4xy + y^2 = -2 at (1,-1); eigenvalues 3, -1; second pivot -3. |
| `screens[7].title` | Five ways to say bowl | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].prose` | For a symmetric $\mathbf{A}$, each test implies the others: - $\mathbf{x}^T\mathbf{A}\mathbf{x} > 0$ for every $\mathbf{x} \neq \mathbf{0}$ - every e… | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].question` | Is $\begin{pmatrix}3&5\\5&9\end{pmatrix}$ positive definite? | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].widget.options[yes].text` | KEY Yes: the leading determinants are 3 and 2 | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].widget.options[big-corner].text` | option No: the off-diagonal 5 is bigger than the diagonal 3 | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].widget.options[big-corner].why` | You compared one corner with one diagonal entry. The test is $3 \times 9 - 5^2 = 2 > 0$. | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].widget.options[det].text` | option No: the determinant is $27 - 10 = 17$, too far from 0 | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].widget.options[det].why` | You subtracted $2 \times 5$, not $5^2$. And any positive determinant passes, with $3 > 0$. | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].widget.options[cannot].text` | option Cannot tell without the eigenvalues | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].widget.options[cannot].why` | You reached for eigenvalues. Any one test settles it, and determinants are quickest here. | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].hints[0]` | hint (nudge): Use the leading determinants: the top-left entry, then the whole determinant. | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].feedback.correct` | $3 > 0$ and $27 - 25 = 2 > 0$. | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].feedback.generic` | Not quite right. Check $3 > 0$ and $3 \times 9 - 5^2 > 0$. | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[7].explain.text` | Both leading determinants, 3 and 2, are positive, so it is a bowl. The bowl is narrow: the eigenvalues are about 11.83 and 0.17. A positive determina… | correct | Strang 6.5 five tests; semidefinite needs all principal minors >= 0 (Horn and Johnson 7.2.5 note; counterexample diag(0,-1)); Monte Carlo agreement of three tests in concepts-r2 script "l6 s7". |
| `screens[8].title` | Why the eigenvalue test works | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].prose` | Take a symmetric $2 \times 2$ $\mathbf{A}$ with orthonormal eigenvectors $\mathbf{q}_1, \mathbf{q}_2$ and eigenvalues $\lambda_1, \lambda_2$. We rewr… | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].question` | Put the lines of the derivation in order. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].widget.answer` | KEY ['basis', 'apply', 'dot', 'ortho', 'sign'] | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].widget.lines[basis]` | step 1: $\mathbf{x} = c_1\mathbf{q}_1 + c_2\mathbf{q}_2$, since $\mathbf{q}_1, \mathbf{q}_2$ are a basis | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].widget.lines[apply]` | step 2: $\mathbf{A}\mathbf{x} = c_1\lambda_1\mathbf{q}_1 + c_2\lambda_2\mathbf{q}_2$, since each $\mathbf{q}_i$ is an eigenvector | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].widget.lines[dot]` | step 3: $\mathbf{x}^T\mathbf{A}\mathbf{x} = (c_1\mathbf{q}_1 + c_2\mathbf{q}_2) \cdot (c_1\lambda_1\mathbf{q}_1 + c_2\lambda_2\mathbf{q}_2)$, dotting… | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].widget.lines[ortho]` | step 4: $= \lambda_1c_1^2 + \lambda_2c_2^2$, since $\mathbf{q}_i \cdot \mathbf{q}_i = 1$ and $\mathbf{q}_1 \cdot \mathbf{q}_2 = 0$ | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].widget.lines[sign]` | step 5: This is $> 0$ for every $\mathbf{x} \neq \mathbf{0}$ exactly when $\lambda_1 > 0$ and $\lambda_2 > 0$ | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].hints[0]` | hint (nudge): Express $\mathbf{x}$ first, then apply $\mathbf{A}$. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].hints[1]` | hint (point): The cross terms vanish because the eigenvectors are perpendicular. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].hints[2]` | hint (step): Basis, apply $\mathbf{A}$, dot, simplify, read the sign. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].feedback.correct` | In the eigenvector basis the form is a weighted sum of squares. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].feedback.generic` | Not quite right. Write $\mathbf{x}$ in the eigenvector basis before applying $\mathbf{A}$. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].feedback.byKey.ortho` | The simplification needs the dot product written out first. Put the dotting line before it. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].feedback.byKey.apply` | You applied $\mathbf{A}$ before $\mathbf{x}$ was written in the eigenvector basis. Start with the basis. | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[8].explain.text` | The perpendicular eigenvectors killed the cross terms, leaving $\lambda_1c_1^2 + \lambda_2c_2^2$. Taking $c_2 = 0$ shows $\lambda_1 > 0$ is needed, a… | correct | x = c1 q1 + c2 q2 gives x^T A x = lambda1 c1^2 + lambda2 c2^2. |
| `screens[9].title` | A hedge with a flat bottom | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].prose` | You hedge a position with $h_1$ and $h_2$ units of two index futures. The leftover variance is a quadratic in $\mathbf{h}$ whose Hessian is $2\mathbf… | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].question` | Is there exactly one best hedge? | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].widget.options[trough].text` | KEY No: $\det\mathbf{S} = 0$, so the bowl has a flat direction | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].widget.options[entries].text` | option Yes: every entry of $\mathbf{S}$ is positive | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].widget.options[entries].why` | You read positive entries as a bowl again. Check the determinant: $36 - 36 = 0$. | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].widget.options[variances].text` | option Yes: both variances, 4 and 9, are positive | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].widget.options[variances].why` | You checked the diagonal only. The second leading determinant, $4 \times 9 - 6^2$, is 0. | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].widget.options[saddle].text` | option No: the variance has a saddle, so no minimum | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].widget.options[saddle].why` | You took $\det = 0$ as negative. The eigenvalues are 13 and 0: a trough, not a saddle. | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].hints[0]` | hint (nudge): Run the leading determinant test on $\mathbf{S}$. | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].hints[1]` | hint (point): $4 > 0$, but what is $4 \times 9 - 6^2$? | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].hints[2]` | hint (step): $4 > 0$ and $\det\mathbf{S} = 0$, so $\mathbf{S}$ is only semidefinite: one eigenvalue is 0. | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].feedback.correct` | $4 > 0$ and $\det\mathbf{S} = 0$: semidefinite, so the best hedges form a line. | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].feedback.generic` | Not quite right. Test whether $\mathbf{S}$ is positive definite or only semidefinite. | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `screens[9].explain.text` | $\mathbf{S}(3, -2) = (0, 0)$: long 3 of the first future and short 2 of the second has zero variance. The second future moves 1.5 times the first, so… | correct | S = (4 6; 6 9): det 0, S(3,-2) = 0, eigenvalues 13 and 0; Var = const - 2c.h + h^T S h has Hessian 2S. |
| `quiz[0].prose` | A diagonal matrix has its eigenvalues on the diagonal. | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].question` | Which diagonal matrix is positive definite? | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].widget.options[pd].text` | KEY $\begin{pmatrix}3&0&0\\0&0.01&0\\0&0&2\end{pmatrix}$ | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].widget.options[neg].text` | option $\begin{pmatrix}3&0&0\\0&-1&0\\0&0&5\end{pmatrix}$ | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].widget.options[neg].why` | You may have counted two positives out of three. The $-1$ makes $\mathbf{x}^T\mathbf{A}\mathbf{x} = -1$ at $(0, 1, 0)$. | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].widget.options[semi].text` | option $\begin{pmatrix}4&0&0\\0&0&0\\0&0&1\end{pmatrix}$ | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].widget.options[semi].why` | You treated 0 as positive. At $(0, 1, 0)$ the value is 0: semidefinite only. | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].widget.options[small].text` | option $\begin{pmatrix}0.5&0&0\\0&-0.5&0\\0&0&0.5\end{pmatrix}$ | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].widget.options[small].why` | You may have looked at sizes, not signs. The $-0.5$ gives a negative value at $(0, 1, 0)$. | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].feedback.correct` | 3, 0.01 and 2 are all positive, small or not. | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].feedback.generic` | Not quite right. A diagonal matrix is positive definite exactly when every diagonal entry is positive. | correct | x^T D x = sum d_i x_i^2. |
| `quiz[0].explain.text` | For a diagonal matrix, $\mathbf{x}^T\mathbf{D}\mathbf{x} = d_1x_1^2 + d_2x_2^2 + d_3x_3^2$. This is positive for every $\mathbf{x} \neq \mathbf{0}$ e… | correct | x^T D x = sum d_i x_i^2. |
| `quiz[1].prose` | $\mathbf{A} = \begin{pmatrix}a&3\\3&2\end{pmatrix}$. | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].question` | What is the smallest whole number $a$ that makes $\mathbf{A}$ positive definite? | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].widget.answer` | KEY 5 | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].widget.accept` | 5: we need $a > 0$ and $2a - 9 > 0$, so $a > 4.5$. | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].widget.wrong[corner]` | SLIP 4 | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].widget.wrong[no-square]` | SLIP 2 | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].feedback.correct` | $2a > 9$ needs $a \ge 5$ among whole numbers. | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].feedback.generic` | Not quite right. Use the determinant: $2a - 3^2 > 0$. | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].feedback.byKey.corner` | At $a = 4$ the determinant is $8 - 9 = -1$. Bigger than the off-diagonal 3 is not enough. | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].feedback.byKey.no-square` | You used $2a - 3 > 0$. The determinant subtracts $3^2 = 9$. | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[1].explain.text` | The leading determinants are $a$ and $2a - 9$. Both are positive when $a > 4.5$. The smallest whole number is 5, giving determinant 1. | correct | a > 0 and 2a - 9 > 0: a = 5; slips 4, 2. |
| `quiz[2].prose` | Eliminate $\mathbf{A} = \begin{pmatrix}4&2\\2&3\end{pmatrix}$. | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].question` | What is the second pivot? | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].widget.answer` | KEY 2 | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].widget.accept` | 2: $3 - \tfrac{2}{4} \times 2 = 3 - 1$. | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].widget.wrong[full]` | SLIP 1 | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].widget.wrong[det]` | SLIP 8 | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].feedback.correct` | $3 - \tfrac{2^2}{4} = 2$, so both pivots are positive. | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].feedback.generic` | Not quite right. Subtract $\tfrac{2}{4}$ of row 1 from row 2. | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].feedback.byKey.full` | You subtracted all of row 1: $3 - 2 = 1$. The multiplier is $\tfrac{2}{4} = \tfrac{1}{2}$, so subtract half of it. | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].feedback.byKey.det` | 8 is $\det\mathbf{A}$, the product of the pivots 4 and 2. The second pivot alone is $8/4 = 2$. | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[2].explain.text` | The multiplier is $\tfrac{2}{4} = \tfrac{1}{2}$. Row 2 becomes $(2, 3) - \tfrac{1}{2}(4, 2) = (0, 2)$. Pivots 4 and 2 multiply to $\det\mathbf{A} = 8… | correct | 3 - (2/4)2 = 2; det 8 = 4 x 2. |
| `quiz[3].prose` | $\mathbf{R} = \begin{pmatrix}1&2\\2&4\end{pmatrix}$ has a second column twice its first. Let $\mathbf{M} = \mathbf{R}^T\mathbf{R}$. | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].question` | Which is true of $\mathbf{M}$? | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].widget.options[semi].text` | KEY Semidefinite but not definite: $\mathbf{x} = (2, -1)$ gives 0 | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].widget.options[pd].text` | option Positive definite: it has the form $\mathbf{R}^T\mathbf{R}$ | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].widget.options[pd].why` | You forgot the condition on the columns. $\mathbf{R}(2, -1) = \mathbf{0}$, so $\mathbf{x}^T\mathbf{M}\mathbf{x} = 0$ there. | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].widget.options[indef].text` | option Neither: some $\mathbf{x}$ gives a negative value | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].widget.options[indef].why` | You may have seen the zero determinant as a sign change. $\|\mathbf{R}\mathbf{x}\|^2$ is never negative. | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].widget.options[zero].text` | option $\mathbf{M}$ is the zero matrix | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].widget.options[zero].why` | You confused one zero direction with every direction. $\mathbf{M} = \begin{pmatrix}5&10\\10&20\end{pmatrix}$. | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].feedback.correct` | $\|\mathbf{R}\mathbf{x}\|^2 \ge 0$, with 0 at $(2, -1)$. | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].feedback.generic` | Not quite right. Look for an $\mathbf{x} \neq \mathbf{0}$ with $\mathbf{R}\mathbf{x} = \mathbf{0}$. | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |
| `quiz[3].explain.text` | $\mathbf{x}^T\mathbf{M}\mathbf{x} = \|\mathbf{R}\mathbf{x}\|^2 \ge 0$ always. But $\mathbf{R}(2, -1) = (0, 0)$, so the value is 0 there. $\mathbf{M}$… | correct | R(2,-1) = 0; M = (5 10; 10 20), eigenvalues 25 and 0. |

## l7-covariance-psd.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | For demeaned returns $\mathbf{R}$, one column per asset, $\boldsymbol{\Sigma} = \tfrac{1}{n}\mathbf{R}^T\mathbf{R}$: variances on the diagonal, covar… | correct | Sigma = R^T R/n for demeaned R; w^T Sigma w = \|Rw\|^2/n >= 0 (Strang 6.5; Mardia, Kent and Bibby, Multivariate Analysis 1.4); rank at most n - 1. |
| `summary.ideas[1]` | A portfolio's variance is $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = \tfrac{1}{n}\|\mathbf{R}\mathbf{w}\|^2 \ge 0$, so $\boldsymbol{\Sigma}$ is pos… | correct | Sigma = R^T R/n for demeaned R; w^T Sigma w = \|Rw\|^2/n >= 0 (Strang 6.5; Mardia, Kent and Bibby, Multivariate Analysis 1.4); rank at most n - 1. |
| `summary.ideas[2]` | Zero variance means $\mathbf{R}\mathbf{w} = \mathbf{0}$: a redundant asset. With more assets than days, $\boldsymbol{\Sigma}$ is always singular. | correct | Sigma = R^T R/n for demeaned R; w^T Sigma w = \|Rw\|^2/n >= 0 (Strang 6.5; Mardia, Kent and Bibby, Multivariate Analysis 1.4); rank at most n - 1. |
| `summary.formula` | \mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = \tfrac{1}{n}\|\mathbf{R}\mathbf{w}\|^2 \ge 0 \| $\mathbf{R}\mathbf{w}$ is the portfolio's demeaned return… | correct | Sigma = R^T R/n for demeaned R; w^T Sigma w = \|Rw\|^2/n >= 0 (Strang 6.5; Mardia, Kent and Bibby, Multivariate Analysis 1.4); rank at most n - 1. |
| `summary.trap` | Symmetric with positive variances is not enough. A correlation of 1.2 gives $(1, -1)$ the variance $-0.4$. | correct | Sigma = R^T R/n for demeaned R; w^T Sigma w = \|Rw\|^2/n >= 0 (Strang 6.5; Mardia, Kent and Bibby, Multivariate Analysis 1.4); rank at most n - 1. |
| `objectives[0]` | Show that any covariance matrix is positive semidefinite. | correct | Sigma = R^T R/n for demeaned R; w^T Sigma w = \|Rw\|^2/n >= 0 (Strang 6.5; Mardia, Kent and Bibby, Multivariate Analysis 1.4); rank at most n - 1. |
| `objectives[1]` | Build $\boldsymbol{\Sigma}$ from returns and read portfolio variances from it. | correct | Sigma = R^T R/n for demeaned R; w^T Sigma w = \|Rw\|^2/n >= 0 (Strang 6.5; Mardia, Kent and Bibby, Multivariate Analysis 1.4); rank at most n - 1. |
| `screens[0].title` | A hedged position | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].prose` | Two stocks' daily returns, in %, over five days. You buy £100 of A and sell short £100 of B. Each day your P&L in £ is $r_A - r_B$. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].question` | Fill in your daily P&L. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].widget.rows[0][3]` | KEY cell 1 = -1 | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].widget.rows[1][3]` | KEY cell 2 = -1 | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].widget.rows[2][3]` | KEY cell 3 = 1 | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].widget.rows[3][3]` | KEY cell 4 = 1 | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].widget.rows[4][3]` | KEY cell 5 = 0 | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].hints[0]` | hint (nudge): Subtract B's return from A's on each day. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].hints[1]` | hint (point): Day 1: $1 - 2$. A short position gains when B falls. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].hints[2]` | hint (step): The P&L is $-1, -1, 1, 1, 0$. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].feedback.correct` | $-1, -1, 1, 1, 0$: the two stocks mostly move together, so the P&L is small. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].feedback.generic` | Not quite right. On each day take A's return minus B's. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].feedback.byKey.r0c3` | Day 1 is $1 - 2 = -1$: B rose more than A, and you are short B. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].feedback.byKey.r1c3` | Day 2 is $-1 - 0 = -1$. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].feedback.byKey.r2c3` | Day 3 is $2 - 1 = 1$. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].feedback.byKey.r3c3` | Day 4 is $0 - (-1) = 1$: B fell, and the short gains. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].feedback.byKey.r4c3` | Day 5 is $3 - 3 = 0$: the moves cancel. | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[0].explain.text` | Your P&L was $-1, -1, 1, 1, 0$ pounds. Each stock alone swung from $-1\%$ to $3\%$. The hedge cancels most of the common move, leaving a much quieter… | correct | P&L = r_A - r_B day by day: -1, -1, 1, 1, 0. |
| `screens[1].title` | How much to short | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].prose` | Now short $k \times$ £100 of B instead, so each day's P&L is $r_A - k\,r_B$. The caption gives the variance of the P&L column: subtract its mean, squ… | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].question` | What is the smallest variance you can reach? | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].widget.options[min].text` | KEY About 0.72, at $k = 0.8$ | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].widget.options[zero].text` | option 0, at $k = 1$: the stocks cancel | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].widget.options[zero].why` | You expected a full hedge to remove all risk. At $k = 1$ the caption reads 0.80: the stocks do not move in lockstep. | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].widget.options[one].text` | option 0.80, at $k = 1$ | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].widget.options[one].why` | You stopped at the one-for-one hedge. Slide a little lower: at $k = 0.8$ the variance is 0.72. | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].widget.options[negative].text` | option It goes negative for large $k$ | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].widget.options[negative].why` | You may have expected a short to subtract variance without limit. Slide to 2: the variance climbs back to 3.60. | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].hints[0]` | hint (nudge): Slide $k$ down from 1 a step at a time and watch the caption. | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].feedback.correct` | 0.72 at $k = 0.8$, and never below. | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].feedback.generic` | Not quite right. Slide $k$ across its whole range and note the lowest variance. | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[1].explain.text` | The variance traced $2 - 3.2k + 2k^2$, lowest at $k = 0.8$ with 0.72. It never went below zero, whatever you shorted. This lesson shows why no portfo… | correct | Var(r_A - k r_B) = 2 - 3.2k + 2k^2, minimum 0.72 at k = 0.8; numpy variance at each slider step in concepts-r2 script "l7 s1". |
| `screens[2].title` | The covariance matrix | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].prose` | Subtract each stock's mean return, 1%. These **demeaned** returns are the columns of a $5 \times 2$ matrix $\mathbf{R}$. The **covariance matrix** is… | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].question` | Fill in $\boldsymbol{\Sigma}$. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].widget.rows[0][1]` | KEY cell A = 2 | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].widget.rows[0][2]` | KEY cell A = 1.6 | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].widget.rows[1][1]` | KEY cell B = 1.6 | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].widget.rows[1][2]` | KEY cell B = 2 | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].hints[0]` | hint (nudge): The diagonal entries are each stock's variance: its squared demeaned returns, averaged. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].hints[1]` | hint (point): Off the diagonal, multiply A and B day by day, add, and divide by 5. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].hints[2]` | hint (step): $\tfrac{1}{5}(0 + 4 + 1 + 1 + 4) = 2$ for each variance; $\tfrac{1}{5}(0 + 2 + 0 + 2 + 4) = 1.6$ for the covariance. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].feedback.correct` | $\boldsymbol{\Sigma} = \begin{pmatrix}2&1.6\\1.6&2\end{pmatrix}$, in $\%^2$. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].feedback.generic` | Not quite right. Dot the columns of $\mathbf{R}$ with each other and divide by 5. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].feedback.byKey.r0c1` | Your variance of A is off: $\tfrac{1}{5}(0^2 + 2^2 + 1^2 + 1^2 + 2^2) = 2$. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].feedback.byKey.r1c2` | Your variance of B is off: $\tfrac{1}{5}(1^2 + 1^2 + 0^2 + 2^2 + 2^2) = 2$. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].feedback.byKey.r0c2` | Your covariance is off: $\tfrac{1}{5}(0 \cdot 1 + (-2)(-1) + 1 \cdot 0 + (-1)(-2) + 2 \cdot 2) = 1.6$. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].feedback.byKey.r1c1` | Your covariance is off: $\tfrac{1}{5}(0 \cdot 1 + (-2)(-1) + 1 \cdot 0 + (-1)(-2) + 2 \cdot 2) = 1.6$. | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[2].explain.text` | Both variances are 2 and the covariance is 1.6, so the correlation is $1.6/2 = 0.8$. $\boldsymbol{\Sigma}$ is symmetric because dotting column A with… | correct | Demeaned columns (0,-2,1,-1,2), (1,-1,0,-2,2): variances 2, covariance 1.6 (divide by n = 5). |
| `screens[3].title` | Variance from the matrix | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].prose` | A portfolio with weights $\mathbf{w}$ has demeaned daily returns $\mathbf{R}\mathbf{w}$. Its variance works out as $\mathbf{w}^T\boldsymbol{\Sigma}\m… | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].question` | What is $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$ for $\mathbf{w} = (1, -1)$? | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].widget.answer` | KEY 0.8 | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].widget.accept` | 0.8: $2 + 2 - 2 \times 1.6$. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].widget.wrong[once]` | SLIP 2.4 | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].widget.wrong[plus]` | SLIP 7.2 | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].widget.wrong[no-cov]` | SLIP 4 | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].hints[0]` | hint (nudge): $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = w_1^2\sigma_A^2 + 2w_1w_2\sigma_{AB} + w_2^2\sigma_B^2$. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].hints[1]` | hint (point): Here $w_1w_2 = -1$, so the covariance term subtracts. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].hints[2]` | hint (step): $2 + 2 - 2(1.6) = 0.8$. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].feedback.correct` | 0.8, the same variance you saw at $k = 1$, now from the matrix alone. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].feedback.generic` | Not quite right. Expand $w_1^2\sigma_A^2 + 2w_1w_2\sigma_{AB} + w_2^2\sigma_B^2$. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].feedback.byKey.once` | You subtracted the covariance once. It sits in two corners of $\boldsymbol{\Sigma}$, so it counts twice. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].feedback.byKey.plus` | You added the covariance terms. With $w_2 = -1$, the product $w_1w_2$ is negative. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].feedback.byKey.no-cov` | You added the two variances and ignored the covariance. The stocks move together, which the hedge exploits. | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[3].explain.text` | $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = 2 + 2 - 3.2 = 0.8$. That matches the variance of the P&L column, $\tfrac{1}{5}(1 + 1 + 1 + 1 + 0) = 0.8$… | correct | 2 + 2 - 2(1.6) = 0.8; equals the variance of the P&L series; slips 2.4, 7.2, 4. |
| `screens[4].title` | Perpendicular portfolios | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].prose` | $\boldsymbol{\Sigma}$ is symmetric, so its unit eigenvectors are perpendicular: $\mathbf{q}_1 = \tfrac{1}{\sqrt{2}}(1, 1)$ with eigenvalue 3.6, and $… | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].question` | What is the variance of the portfolio $\mathbf{q}_2$? | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].widget.answer` | KEY 0.4 | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].widget.accept` | 0.4: $\mathbf{q}_2^T\boldsymbol{\Sigma}\mathbf{q}_2 = \lambda_2\,\mathbf{q}_2^T\mathbf{q}_2 = 0.4$. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].widget.wrong[unscaled]` | SLIP 0.8 | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].widget.wrong[root]` | SLIP 0.566 | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].widget.wrong[big]` | SLIP 3.6 | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].hints[0]` | hint (nudge): $\mathbf{q}_2$ is $(1, -1)$ scaled by $\tfrac{1}{\sqrt{2}}$. How does scaling $\mathbf{w}$ change $\mathbf{w}^T\boldsymbol{\Sigma}\math… | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].hints[1]` | hint (point): Scaling $\mathbf{w}$ by $c$ scales the variance by $c^2$. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].hints[2]` | hint (step): $\tfrac{1}{2} \times 0.8 = 0.4$, which is $\lambda_2$. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].feedback.correct` | 0.4: the eigenvalue is the variance along its eigenvector. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].feedback.generic` | Not quite right. $\mathbf{q}_2$ is half as long, squared, as $(1, -1)$. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].feedback.byKey.unscaled` | That is the variance of $(1, -1)$. $\mathbf{q}_2$ has length 1, so scale by $(\tfrac{1}{\sqrt{2}})^2 = \tfrac{1}{2}$. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].feedback.byKey.root` | You scaled the variance by $\tfrac{1}{\sqrt{2}}$. Variance scales by the square: $\tfrac{1}{2}$. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].feedback.byKey.big` | That is $\lambda_1$, the variance of $\mathbf{q}_1 = \tfrac{1}{\sqrt{2}}(1, 1)$. The hedge $\mathbf{q}_2$ is the quiet one. | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[4].explain.text` | Variance scales with the square of the weights: $\tfrac{1}{2} \times 0.8 = 0.4 = \lambda_2$. Likewise $\mathbf{q}_1$, the equal-weight portfolio, has… | correct | Eigenvalues 3.6, 0.4; q2^T Sigma q2 = 0.4; slips 0.8, 0.566, 3.6. |
| `screens[5].title` | More assets than days | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].prose` | Three assets, only two days. After demeaning, day 2 is exactly minus day 1, since each column must sum to 0. So $\boldsymbol{\Sigma} = \tfrac{1}{2}\m… | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].question` | What is the rank of $\boldsymbol{\Sigma}$? | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].widget.answer` | KEY 1 | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].widget.accept` | 1: $\mathbf{R}$ has one independent row, so $\mathbf{R}^T\mathbf{R}$ has rank 1. | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].widget.wrong[days]` | SLIP 2 | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].widget.wrong[assets]` | SLIP 3 | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].hints[0]` | hint (nudge): The rank of $\mathbf{R}^T\mathbf{R}$ equals the rank of $\mathbf{R}$. | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].hints[1]` | hint (point): How many independent rows does $\mathbf{R}$ have? | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].hints[2]` | hint (step): Row 2 is $-1$ times row 1, so $\mathbf{R}$, and so $\boldsymbol{\Sigma}$, has rank 1. | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].feedback.correct` | Rank 1: two days leave one independent row after demeaning. | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].feedback.generic` | Not quite right. Count the independent rows of $\mathbf{R}$. | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].feedback.byKey.days` | You counted two days. Demeaning ties them together: day 2 is minus day 1. | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].feedback.byKey.assets` | You counted three assets. The rank cannot exceed the number of independent rows of $\mathbf{R}$. | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[5].explain.text` | With $n$ days the demeaned rows sum to zero, so $\mathbf{R}$ has rank at most $n - 1$. Here that is 1, and $\boldsymbol{\Sigma}$ has two zero eigenva… | correct | Row 2 = -row 1, rank 1; R(2,1,0) = 0. |
| `screens[6].title` | A suspect matrix | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].prose` | A colleague's spreadsheet reports this covariance matrix for two stocks, in $\%^2$. It is symmetric and both variances are positive. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].question` | Could this matrix come from any data? | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].widget.options[yes].text` | option Yes: it is symmetric with positive variances | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].widget.options[yes].why` | You checked the shape and the diagonal. Test a portfolio: $(1, -1)$ gets variance $1 + 1 - 2.4 = -0.4$. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].widget.options[no].text` | KEY No: the portfolio $(1, -1)$ would have variance $-0.4$ | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].widget.options[rare].text` | option Yes, for very strongly linked stocks | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].widget.options[rare].why` | You read 1.2 as extra-strong correlation. A correlation is capped at 1; past that a variance goes negative. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].widget.options[zero].text` | option No: the portfolio $(1, -1)$ would have variance 0 | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].widget.options[zero].why` | You may have used a covariance of 1, the most these variances allow. With 1.2 the variance is $1 + 1 - 2 \times 1.2 = -0.4$. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].hints[0]` | hint (nudge): Every portfolio's variance must be at least 0. Try a hedge. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].hints[1]` | hint (point): Compute $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$ for $\mathbf{w} = (1, -1)$. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].hints[2]` | hint (step): $1 + 1 - 2(1.2) = -0.4 < 0$. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].feedback.correct` | A negative variance is impossible, so no data can produce this matrix. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].feedback.generic` | Not quite right. Compute the variance of the portfolio $(1, -1)$. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].feedback.byKey.yes` | You treated symmetric with positive variances as enough. It is not: $\mathbf{w} = (1, -1)$ gives $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = -0.4$. | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[6].explain.text` | The hedge $(1, -1)$ gives $1 + 1 - 2.4 = -0.4$, a negative variance. Equivalently, $\det = 1 - 1.44 < 0$, so one eigenvalue is negative: they are 2.2… | correct | 1 + 1 - 2.4 = -0.4; eigenvalues 2.2 and -0.2; a correlation cannot exceed 1 (Cauchy-Schwarz). |
| `screens[7].title` | Why no variance is negative | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].prose` | Take any demeaned returns $\mathbf{R}$, $n$ days by $m$ assets, and any weights $\mathbf{w}$. Show that $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} \g… | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].question` | Put the lines of the derivation in order. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].widget.answer` | KEY ['def', 'transpose', 'length', 'days', 'sign'] | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].widget.lines[def]` | step 1: $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = \tfrac{1}{n}\mathbf{w}^T\mathbf{R}^T\mathbf{R}\mathbf{w}$, since $\boldsymbol{\Sigma} = \tfrac{1… | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].widget.lines[transpose]` | step 2: $= \tfrac{1}{n}(\mathbf{R}\mathbf{w})^T(\mathbf{R}\mathbf{w})$, since $\mathbf{w}^T\mathbf{R}^T = (\mathbf{R}\mathbf{w})^T$ | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].widget.lines[length]` | step 3: $= \tfrac{1}{n}\|\mathbf{R}\mathbf{w}\|^2$, a vector dotted with itself | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].widget.lines[days]` | step 4: $= \tfrac{1}{n}\sum_t p_t^2$, where $p_t$ is the portfolio's demeaned return on day $t$ | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].widget.lines[sign]` | step 5: $\ge 0$, since a sum of squares is never negative | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].hints[0]` | hint (nudge): Start from the definition of $\boldsymbol{\Sigma}$. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].hints[1]` | hint (point): Group $\mathbf{w}^T\mathbf{R}^T$ as one transpose. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].hints[2]` | hint (step): Definition, transpose, length, day by day, sign. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].feedback.correct` | Every portfolio variance is an average of squares. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].feedback.generic` | Not quite right. Substitute $\boldsymbol{\Sigma}$, then group the product into $(\mathbf{R}\mathbf{w})^T(\mathbf{R}\mathbf{w})$. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].feedback.byKey.length` | The squared length needs $(\mathbf{R}\mathbf{w})^T(\mathbf{R}\mathbf{w})$ on the page first. Put the transpose line before it. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].feedback.byKey.sign` | The sign is the conclusion. It comes after the sum of squares is written out. | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[7].explain.text` | $\mathbf{R}\mathbf{w}$ is the portfolio's demeaned P&L day by day, so $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$ is its variance, an average of squa… | correct | w^T R^T R w/n = \|Rw\|^2/n, a mean of squares. |
| `screens[8].title` | Positive semidefinite, always | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].prose` | For every $\mathbf{w}$, $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = \tfrac{1}{n}\|\mathbf{R}\mathbf{w}\|^2 \ge 0$. So every covariance matrix is **p… | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].question` | Fund C always returns exactly A's return plus B's. Which portfolio has zero variance? | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].widget.options[hedge].text` | KEY $\mathbf{w} = (1, 1, -1)$ | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].widget.options[all-long].text` | option $\mathbf{w} = (1, 1, 1)$ | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].widget.options[all-long].why` | You added C instead of netting it out. That portfolio returns $2(r_A + r_B)$, which moves. | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].widget.options[pair].text` | option $\mathbf{w} = (1, -1, 0)$ | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].widget.options[pair].why` | That nets A against B, but they are different stocks. C is the redundant one. | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].widget.options[none].text` | option None: every portfolio has some variance | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].widget.options[none].why` | You missed the redundancy. Long A and B and short C returns $r_A + r_B - r_C = 0$ every day. | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].hints[0]` | hint (nudge): Look for weights that make the daily return $w_1r_A + w_2r_B + w_3r_C$ zero every day. | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].feedback.correct` | $r_A + r_B - r_C = 0$ every day, so the variance is 0. | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].feedback.generic` | Not quite right. Choose weights that cancel C against A and B. | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[8].explain.text` | With $r_C = r_A + r_B$, the portfolio $(1, 1, -1)$ returns 0 every day. So $\mathbf{R}(1, 1, -1) = \mathbf{0}$ and $\boldsymbol{\Sigma}$ has eigenval… | correct | r_C = r_A + r_B gives R(1,1,-1) = 0. |
| `screens[9].title` | A big universe, a short history | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].prose` | A quant estimates the covariance matrix of 500 stocks from 250 days of returns, demeaning each stock first. $\boldsymbol{\Sigma}$ is $500 \times 500$. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].question` | What is the largest rank $\boldsymbol{\Sigma}$ can have? | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].widget.answer` | KEY 249 | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].widget.accept` | 249: demeaning leaves at most $250 - 1$ independent rows. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].widget.wrong[days]` | SLIP 250 | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].widget.wrong[stocks]` | SLIP 500 | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].hints[0]` | hint (nudge): The rank of $\boldsymbol{\Sigma}$ is the rank of $\mathbf{R}$, at most its number of independent rows. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].hints[1]` | hint (point): Demeaning makes every column of $\mathbf{R}$ sum to 0. What does that do to the rows? | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].hints[2]` | hint (step): The rows sum to the zero vector, so at most $250 - 1 = 249$ are independent. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].feedback.correct` | 249, so at least 251 eigenvalues of $\boldsymbol{\Sigma}$ are 0. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].feedback.generic` | Not quite right. The rank is limited by the days, less one for demeaning. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].feedback.byKey.days` | You counted the days. Demeaning makes the rows sum to zero, which costs one: 249. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].feedback.byKey.stocks` | You counted the stocks. With only 250 days, $\mathbf{R}$ cannot have 500 independent columns. | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `screens[9].explain.text` | Rank at most 249 leaves at least 251 zero eigenvalues. Each is a portfolio with zero variance in the sample, though its real risk is not zero. A mini… | correct | Demeaned rows sum to zero: rank at most 249; simulated 250 by 500 sample in concepts-r2 script. |
| `quiz[0].prose` | Two assets have $\boldsymbol{\Sigma} = \begin{pmatrix}4&-1\\-1&1\end{pmatrix}$, in $\%^2$. | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].question` | What is the variance of the portfolio $\mathbf{w} = (0.5, 0.5)$? | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].widget.answer` | KEY 0.75 | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].widget.accept` | 0.75: $0.25 \times 4 + 2 \times 0.25 \times (-1) + 0.25 \times 1$. | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].widget.wrong[no-cov]` | SLIP 1.25 | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].widget.wrong[once]` | SLIP 1.0 | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].feedback.correct` | $1 - 0.5 + 0.25 = 0.75$. | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].feedback.generic` | Not quite right. Expand $w_1^2\sigma_A^2 + 2w_1w_2\sigma_{AB} + w_2^2\sigma_B^2$. | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].feedback.byKey.no-cov` | You left out the covariance. Here it is negative, which lowers the variance. | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].feedback.byKey.once` | You counted the covariance once. It appears twice in $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$. | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[0].explain.text` | $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = 0.25(4) + 2(0.25)(-1) + 0.25(1) = 1 - 0.5 + 0.25 = 0.75$. The negative covariance diversifies: the mix i… | correct | 0.25(4) + 2(0.25)(-1) + 0.25(1) = 0.75. |
| `quiz[1].prose` | Four matrices from four spreadsheets, in $\%^2$. | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].question` | Which one could be a covariance matrix? | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].widget.options[ok].text` | KEY $\begin{pmatrix}4&2\\2&1\end{pmatrix}$ | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].widget.options[big].text` | option $\begin{pmatrix}4&3\\3&1\end{pmatrix}$ | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].widget.options[big].why` | You checked symmetry only. The correlation is $3/2 = 1.5$, and $\mathbf{w} = (1, -2)$ gets $4 - 12 + 4 = -4$. | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].widget.options[asym].text` | option $\begin{pmatrix}4&2\\1&1\end{pmatrix}$ | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].widget.options[asym].why` | You checked the diagonal only. $\tfrac{1}{n}\mathbf{R}^T\mathbf{R}$ is always symmetric, and this is not. | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].widget.options[negvar].text` | option $\begin{pmatrix}-1&0\\0&2\end{pmatrix}$ | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].widget.options[negvar].why` | You may have read the zeros as harmless. A variance on the diagonal cannot be $-1$. | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].feedback.correct` | Symmetric, $4 > 0$ and $\det = 4 - 4 = 0$: semidefinite, so it is allowed. | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].feedback.generic` | Not quite right. Check symmetry, then that no portfolio gets a negative variance. | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[1].explain.text` | $\begin{pmatrix}4&2\\2&1\end{pmatrix}$ has eigenvalues 5 and 0: positive semidefinite. It describes two perfectly correlated assets, with B's return … | correct | (4 2; 2 1) has eigenvalues 5, 0; (4 3; 3 1) gives -4 at (1,-2). |
| `quiz[2].prose` | You estimate $\boldsymbol{\Sigma}$ for 10 assets from 3 days of returns, demeaning each asset first. | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].question` | What is the largest rank $\boldsymbol{\Sigma}$ can have? | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].widget.answer` | KEY 2 | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].widget.accept` | 2: three days leave at most $3 - 1$ independent demeaned rows. | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].widget.wrong[days]` | SLIP 3 | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].widget.wrong[assets]` | SLIP 10 | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].feedback.correct` | At most $3 - 1 = 2$. | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].feedback.generic` | Not quite right. Count independent rows of the demeaned $\mathbf{R}$. | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].feedback.byKey.days` | You counted the days. Demeaning makes the three rows sum to zero, so only two are independent. | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].feedback.byKey.assets` | You counted the assets. Three days cannot give ten independent directions. | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[2].explain.text` | Demeaned rows sum to the zero vector, so 3 days give at most 2 independent rows. The $10 \times 10$ matrix $\boldsymbol{\Sigma}$ has rank at most 2, … | correct | 3 demeaned days: rank at most 2; simulated in concepts-r2 script. |
| `quiz[3].prose` | A portfolio returned $2\%$, $-1\%$, $0\%$ and $3\%$ over four days. Its weights $\mathbf{w}$ and the assets' $\boldsymbol{\Sigma}$ come from the same… | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].question` | What value of $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$ should you get? | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].widget.answer` | KEY 2.5 | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].widget.accept` | 2.5: mean 1, squared deviations $1 + 4 + 1 + 4 = 10$, over 4. | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].widget.wrong[raw]` | SLIP 3.5 | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].widget.wrong[n-minus-1]` | SLIP 3.333 | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].feedback.correct` | $\tfrac{10}{4} = 2.5$, the variance of the series itself. | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].feedback.generic` | Not quite right. Demean the four returns, square, and average over 4. | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].feedback.byKey.raw` | You squared the raw returns. Subtract the mean, 1, first. | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].feedback.byKey.n-minus-1` | You divided by $n - 1 = 3$. This $\boldsymbol{\Sigma}$ divides by $n = 4$, so the match needs the same. | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |
| `quiz[3].explain.text` | $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$ is the variance of the portfolio's own return series. The mean is 1, the deviations are $1, -2, -1, 2$, a… | correct | Mean 1, squared deviations 1, 4, 1, 4: 10/4 = 2.5; slips 3.5, 3.333. |

## l8-ellipses.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | $\mathbf{x}^T\mathbf{A}\mathbf{x} = 1$, with positive eigenvalues, is an ellipse whose axes lie along the eigenvectors. | correct | Strang 6.5 (ellipse x^T A x = 1, axes along eigenvectors, half-axes 1/sqrt lambda). |
| `summary.ideas[1]` | The half-axis along $\mathbf{q}_i$ is $1/\sqrt{\lambda_i}$: a big eigenvalue means a short axis. Opposite signs give a hyperbola. | correct | Strang 6.5 (ellipse x^T A x = 1, axes along eigenvectors, half-axes 1/sqrt lambda). |
| `summary.ideas[2]` | For a covariance matrix, $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x} = c$ has half-axes $\sqrt{c\,\lambda_i}$: its long axis follows the largest … | correct | Strang 6.5 (ellipse x^T A x = 1, axes along eigenvectors, half-axes 1/sqrt lambda). |
| `summary.formula` | \mathbf{x}^T\mathbf{A}\mathbf{x} = c \;\Rightarrow\; \text{half-axis along } \mathbf{q}_i = \sqrt{c/\lambda_i} \| For $\boldsymbol{\Sigma}^{-1}$ the … | correct | Strang 6.5 (ellipse x^T A x = 1, axes along eigenvectors, half-axes 1/sqrt lambda). |
| `summary.trap` | The half-axis is $1/\sqrt{\lambda}$, not $\lambda$: $0.25x^2 + y^2 = 1$ reaches $x = 2$. | correct | Strang 6.5 (ellipse x^T A x = 1, axes along eigenvectors, half-axes 1/sqrt lambda). |
| `objectives[0]` | Read the shape of a quadratic form from its eigenvalues. | correct | Strang 6.5 (ellipse x^T A x = 1, axes along eigenvectors, half-axes 1/sqrt lambda). |
| `objectives[1]` | Find the axes of $\mathbf{x}^T\mathbf{A}\mathbf{x} = c$ and of a risk ellipse. | correct | Strang 6.5 (ellipse x^T A x = 1, axes along eigenvectors, half-axes 1/sqrt lambda). |
| `screens[0].title` | A curve from a matrix | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].prose` | Take $\mathbf{A} = \begin{pmatrix}4&0\\0&1\end{pmatrix}$, so $\mathbf{x}^T\mathbf{A}\mathbf{x} = 4x^2 + y^2$. The curve is every point where this equ… | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].question` | How far from the origin does the curve cross the positive $x$-axis? | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].widget.answer` | KEY 0.5 | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].widget.accept` | 0.5: on the axis $y = 0$, so $4x^2 = 1$ and $x = \tfrac{1}{2}$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].widget.wrong[lambda]` | SLIP 4 | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].widget.wrong[inverse]` | SLIP 0.25 | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].widget.wrong[root]` | SLIP 2 | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].hints[0]` | hint (nudge): Drag P down onto the $x$-axis and read its $x$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].hints[1]` | hint (point): On the $x$-axis, $y = 0$. Solve $4x^2 = 1$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].hints[2]` | hint (step): $x^2 = \tfrac{1}{4}$, so $x = \tfrac{1}{2}$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].feedback.correct` | $4x^2 = 1$ gives $x = \tfrac{1}{2}$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].feedback.generic` | Not quite right. Put $y = 0$ and solve $4x^2 = 1$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].feedback.byKey.lambda` | You read the 4 in the matrix as the distance. It multiplies $x^2$, so the curve is pulled in, not pushed out. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].feedback.byKey.inverse` | You solved $4x = 1$. The form has $x^2$, so take a square root: $x = \tfrac{1}{2}$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].feedback.byKey.root` | You took $\sqrt{4}$. The 4 multiplies $x^2$, so $x = 1/\sqrt{4}$. | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[0].explain.text` | On the axis $4x^2 = 1$, so the curve crosses at $x = \tfrac{1}{2}$, and at $y = 1$ on the other axis. The curve is an ellipse. The bigger entry, 4, g… | correct | 4x^2 = 1 gives x = 1/2. |
| `screens[1].title` | Two eigenvalues and a turn | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].prose` | Now $\mathbf{A}$ has eigenvalue $\lambda_1$ along $\mathbf{q}_1$ and $\lambda_2$ along $\mathbf{q}_2$. The angle turns both eigenvectors together. Th… | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].question` | Take $\lambda_1$ from 1 to 4. What happens to the half-axis along $\mathbf{q}_1$? | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].widget.options[half].text` | KEY It halves | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].widget.options[quarter].text` | option It shrinks to a quarter | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].widget.options[quarter].why` | You expected the length to follow $\lambda$ down in step. The caption reads 1.00, then 0.50: a half. | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].widget.options[times4].text` | option It grows four times | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].widget.options[times4].why` | You read a bigger eigenvalue as a longer axis. A bigger $\lambda$ makes the form climb faster, so the curve sits closer in. | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].widget.options[turns].text` | option It turns to a new direction | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].widget.options[turns].why` | You may have mixed the sliders. Only the angle turns the axes; $\lambda_1$ changes a length. | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].hints[0]` | hint (nudge): Set the angle anywhere, then watch the first half-axis as $\lambda_1$ goes from 1 to 4. | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].feedback.correct` | Four times the eigenvalue, half the length: the half-axis is $1/\sqrt{\lambda}$. | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].feedback.generic` | Not quite right. Read the first half-axis in the caption at $\lambda_1 = 1$ and at $\lambda_1 = 4$. | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[1].explain.text` | The caption went from 1.00 to 0.50: the half-axis is $1/\sqrt{\lambda_1}$. The angle slider turned the ellipse without changing its shape. Its axes a… | correct | Form l1 (x.q1)^2 + l2 (x.q2)^2 = 1: half-axis 1/sqrt l1 along q1. |
| `screens[2].title` | Principal axes | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].prose` | For $\mathbf{A} = \begin{pmatrix}2&1\\1&2\end{pmatrix}$, eigenvalue 3 goes with $(1, 1)$ and eigenvalue 1 with $(1, -1)$. The ellipse $\mathbf{x}^T\m… | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].question` | How long is the half-axis along $(1, 1)$? | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].widget.answer` | KEY 0.577 | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].widget.accept` | $1/\sqrt{3} \approx 0.577$. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].widget.wrong[lambda]` | SLIP 3 | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].widget.wrong[inverse]` | SLIP 0.333 | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].widget.wrong[root]` | SLIP 1.732 | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].widget.wrong[other]` | SLIP 1 | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].hints[0]` | hint (nudge): Drag P onto the dashed line $y = x$ and read the distance. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].hints[1]` | hint (point): The half-axis is $1/\sqrt{\lambda}$ for the eigenvalue of that direction. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].hints[2]` | hint (step): Along $(1, 1)$, $\lambda = 3$, so the half-axis is $1/\sqrt{3} \approx 0.577$. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].feedback.correct` | $1/\sqrt{3} \approx 0.577$, the short half-axis. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].feedback.generic` | Not quite right. Find the eigenvalue for $(1, 1)$ and take $1/\sqrt{\lambda}$. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].feedback.byKey.lambda` | You used the eigenvalue itself as the length. The half-axis is $1/\sqrt{3}$. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].feedback.byKey.inverse` | You took $1/\lambda$. The form is quadratic, so the length is $1/\sqrt{\lambda}$. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].feedback.byKey.root` | You took $\sqrt{3}$. A bigger eigenvalue gives a shorter axis: $1/\sqrt{3}$. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].feedback.byKey.other` | That is the long half-axis, along $(1, -1)$ with $\lambda = 1$. Measure along $(1, 1)$. | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[2].explain.text` | Along $(1, 1)$ the distance was smallest, $1/\sqrt{3} \approx 0.577$. Along $(1, -1)$ it was largest, $1/\sqrt{1} = 1$. The principal axes are the ei… | correct | Eigenvalue 3 along (1,1): half-axis 1/sqrt 3 = 0.577; 1 along (1,-1). |
| `screens[3].title` | Which axis is long | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].prose` | Now $\mathbf{A} = \begin{pmatrix}5&3\\3&5\end{pmatrix}$, with eigenvalue 8 along $(1, 1)$ and 2 along $(1, -1)$. The ellipse $\mathbf{x}^T\mathbf{A}\… | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].question` | Along which direction is the long axis, and how long is its half? | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].widget.options[right].text` | KEY Along $(1, -1)$, half-axis $1/\sqrt{2} \approx 0.71$ | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].widget.options[big-short].text` | option Along $(1, 1)$, half-axis $1/\sqrt{8} \approx 0.35$ | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].widget.options[big-short].why` | You matched the long axis to the big eigenvalue. $1/\sqrt{8}$ is the short half-axis. | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].widget.options[lambda].text` | option Along $(1, 1)$, half-axis 8 | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].widget.options[lambda].why` | You read the eigenvalue as a length. Lengths are $1/\sqrt{\lambda}$, so big $\lambda$ means short. | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].widget.options[inverse].text` | option Along $(1, -1)$, half-axis $\tfrac{1}{2}$ | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].widget.options[inverse].why` | Right direction, but you took $1/\lambda$. The half-axis is $1/\sqrt{2}$. | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].hints[0]` | hint (nudge): Which eigenvalue makes $1/\sqrt{\lambda}$ larger? | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].hints[1]` | hint (point): The smaller eigenvalue, 2, goes with $(1, -1)$. | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].hints[2]` | hint (step): Long half-axis: $1/\sqrt{2} \approx 0.71$ along $(1, -1)$. | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].feedback.correct` | The smaller eigenvalue gives the longer axis: $1/\sqrt{2}$ along $(1, -1)$. | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].feedback.generic` | Not quite right. Compute $1/\sqrt{\lambda}$ for both eigenvalues. | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[3].explain.text` | Half-axes are $1/\sqrt{8} \approx 0.35$ along $(1, 1)$ and $1/\sqrt{2} \approx 0.71$ along $(1, -1)$. The long axis is twice the short one, since $\s… | correct | Eigenvalues 8 and 2: half-axes 0.35 and 0.71. |
| `screens[4].title` | A higher level | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].prose` | Back to $\mathbf{A} = \begin{pmatrix}4&0\\0&1\end{pmatrix}$. The inner curve is $\mathbf{x}^T\mathbf{A}\mathbf{x} = 1$. The outer curve, hidden for n… | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].question` | Where does $\mathbf{x}^T\mathbf{A}\mathbf{x} = 9$ cross the positive $x$-axis? | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].widget.answer` | KEY 1.5 | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].widget.accept` | 1.5: $4x^2 = 9$ gives $x = \tfrac{3}{2}$. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].widget.wrong[no-c]` | SLIP 0.5 | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].widget.wrong[times9]` | SLIP 4.5 | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].widget.wrong[over4]` | SLIP 2.25 | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].hints[0]` | hint (nudge): On the $x$-axis, $y = 0$. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].hints[1]` | hint (point): Solve $4x^2 = 9$. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].hints[2]` | hint (step): $x^2 = \tfrac{9}{4}$, so $x = \tfrac{3}{2}$: three times the level-1 half-axis. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].feedback.correct` | $x = \tfrac{3}{2}$: the level 9 scales every half-axis by $\sqrt{9} = 3$. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].feedback.generic` | Not quite right. Put $y = 0$ and solve $4x^2 = 9$. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].feedback.byKey.no-c` | That is the crossing at level 1. At level 9, solve $4x^2 = 9$. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].feedback.byKey.times9` | You multiplied the half-axis 0.5 by 9. Lengths scale by $\sqrt{9} = 3$. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].feedback.byKey.over4` | You solved $4x = 9$. The form has $x^2$: take a square root. | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[4].explain.text` | $4x^2 = 9$ gives $x = 1.5$, three times the 0.5 at level 1. In general $\mathbf{x}^T\mathbf{A}\mathbf{x} = c$ has half-axes $\sqrt{c/\lambda}$. The s… | correct | 4x^2 = 9 gives x = 1.5; half-axes sqrt(c/lambda). |
| `screens[5].title` | Eigenvalues of both signs | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].prose` | $\mathbf{T} = \begin{pmatrix}1&2\\2&1\end{pmatrix}$ has eigenvalue 3 along $(1, 1)$ and $-1$ along $(1, -1)$. The curve $\mathbf{x}^T\mathbf{T}\mathb… | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].question` | What does $\mathbf{x}^T\mathbf{T}\mathbf{x} = 1$ look like? | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].widget.options[hyper].text` | KEY A hyperbola: it crosses the $(1, 1)$ line at $1/\sqrt{3}$ and never meets the $(1, -1)$ line | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].widget.options[abs].text` | option An ellipse with half-axes $1/\sqrt{3}$ and 1 | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].widget.options[abs].why` | You dropped the sign of $-1$. Along $(1, -1)$ the form is $-\|\mathbf{x}\|^2$, which never reaches 1. | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].widget.options[lines].text` | option Two parallel lines | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].widget.options[lines].why` | Parallel lines come from an eigenvalue of 0. Here it is $-1$, not 0. | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].widget.options[none].text` | option Nothing: no point gives 1 | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].widget.options[none].why` | You may have looked only along $(1, -1)$. Along $(1, 1)$ the form is $3\|\mathbf{x}\|^2$, which does reach 1. | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].hints[0]` | hint (nudge): Along each eigen-direction, $\mathbf{x}^T\mathbf{T}\mathbf{x} = \lambda\|\mathbf{x}\|^2$. Which directions can reach 1? | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].hints[1]` | hint (point): Along $(1, -1)$, $\lambda = -1$, so the form is negative there. | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].hints[2]` | hint (step): The curve meets the $(1, 1)$ line at $1/\sqrt{3}$ and bends away from the $(1, -1)$ line forever: a hyperbola. | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].feedback.correct` | A hyperbola: the level set of a saddle. | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].feedback.generic` | Not quite right. Ask, direction by direction, whether $\lambda\|\mathbf{x}\|^2$ can equal 1. | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[5].explain.text` | Along $(1, 1)$, $3\|\mathbf{x}\|^2 = 1$ at distance $1/\sqrt{3}$. Along $(1, -1)$ the form is never positive, so the curve never gets there. Opposite… | correct | Eigenvalues 3 and -1: hyperbola meeting the (1,1) line at 1/sqrt 3. |
| `screens[6].title` | Reading the length | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].prose` | $\mathbf{A} = \begin{pmatrix}0.25&0\\0&1\end{pmatrix}$, so $\mathbf{x}^T\mathbf{A}\mathbf{x} = 0.25x^2 + y^2$. The ellipse where it equals 1 is hidde… | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].question` | Drag P to where the ellipse crosses the positive $x$-axis. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].widget.wrong[lambda]` | SLIP {'x': [0.1, 0.4], 'y': [-0.3, 0.3]} | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].widget.wrong[root]` | SLIP {'x': [0.4, 0.65], 'y': [-0.3, 0.3]} | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].widget.wrong[inverse]` | SLIP {'x': [3.7, 4.3], 'y': [-0.3, 0.3]} | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].widget.points` | KEY target [2, 0] tol 0.15 | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].hints[0]` | hint (nudge): On the $x$-axis, $y = 0$, so solve $0.25x^2 = 1$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].hints[1]` | hint (point): $x^2 = 1/0.25 = 4$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].hints[2]` | hint (step): $x = 2 = 1/\sqrt{0.25}$. Put P at $(2, 0)$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].feedback.correct` | $(2, 0)$: half-axis $1/\sqrt{0.25} = 2$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].feedback.generic` | Not quite right. Solve $0.25x^2 = 1$ for $x > 0$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].feedback.byKey.lambda` | You put P at 0.25, reading the eigenvalue as the length. A small eigenvalue gives a long axis: $1/\sqrt{0.25} = 2$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].feedback.byKey.root` | You took $\sqrt{0.25} = 0.5$. The length is the reciprocal of that: $1/\sqrt{0.25} = 2$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].feedback.byKey.inverse` | You took $1/0.25 = 4$. That is $x^2$; the crossing is its square root, 2. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].feedback.byKey.P` | P is not on the crossing yet. Solve $0.25x^2 = 1$. | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[6].explain.text` | $0.25x^2 = 1$ gives $x^2 = 4$ and $x = 2$. The eigenvalue 0.25 is small, so the form climbs slowly and the curve reaches far out. Half-axis $= 1/\sqr… | correct | 0.25 x^2 = 1 gives x = 2. |
| `screens[7].title` | Why one over root lambda | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].prose` | Let $\mathbf{q}$ be a unit eigenvector of symmetric $\mathbf{A}$, with $\mathbf{A}\mathbf{q} = \lambda\mathbf{q}$ and $\lambda > 0$. Walk out from th… | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].question` | Put the lines of the derivation in order. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].widget.answer` | KEY ['walk', 'pull', 'eig', 'unit', 'solve'] | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].widget.lines[walk]` | step 1: Put $\mathbf{x} = t\mathbf{q}$ with $t > 0$, a point along $\mathbf{q}$ | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].widget.lines[pull]` | step 2: $\mathbf{x}^T\mathbf{A}\mathbf{x} = t^2\,\mathbf{q}^T\mathbf{A}\mathbf{q}$, taking the number $t$ out twice | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].widget.lines[eig]` | step 3: $= t^2\,\mathbf{q}^T(\lambda\mathbf{q}) = \lambda t^2\,\mathbf{q}^T\mathbf{q}$, since $\mathbf{A}\mathbf{q} = \lambda\mathbf{q}$ | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].widget.lines[unit]` | step 4: $= \lambda t^2$, since $\mathbf{q}^T\mathbf{q} = 1$ | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].widget.lines[solve]` | step 5: $\lambda t^2 = 1$ gives $t = 1/\sqrt{\lambda}$, the half-axis along $\mathbf{q}$ | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].hints[0]` | hint (nudge): Start by naming the point on the line through $\mathbf{q}$. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].hints[1]` | hint (point): Use the eigenvector equation before the unit length. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].hints[2]` | hint (step): Point, pull out $t$, eigenvector, unit length, solve. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].feedback.correct` | Along an eigenvector the form is just $\lambda t^2$. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].feedback.generic` | Not quite right. Name the point first, then simplify $\mathbf{x}^T\mathbf{A}\mathbf{x}$ one fact at a time. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].feedback.byKey.unit` | $\mathbf{q}^T\mathbf{q}$ only appears after $\mathbf{A}\mathbf{q}$ is replaced by $\lambda\mathbf{q}$. Put the eigenvector line first. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].feedback.byKey.solve` | Solving needs the form reduced to $\lambda t^2$. It comes last. | correct | x = t q: x^T A x = lambda t^2. |
| `screens[7].explain.text` | Along $\mathbf{q}$ the form is $\lambda t^2$, so it reaches 1 at $t = 1/\sqrt{\lambda}$. At level $c$ it is $\sqrt{c/\lambda}$. With $\lambda \le 0$ … | correct | x = t q: x^T A x = lambda t^2. |
| `screens[8].title` | Risk ellipses | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].prose` | The curve $\mathbf{x}^T\mathbf{A}\mathbf{x} = c$ has axes along the eigenvectors and half-axes $\sqrt{c/\lambda_i}$. For a covariance matrix $\boldsy… | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].question` | $\boldsymbol{\Sigma}$ has eigenvalues 9 and 1. What are the half-axes of $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x} = 1$? | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].widget.options[right].text` | KEY 3 and 1 | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].widget.options[sigma].text` | option $\tfrac{1}{3}$ and 1 | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].widget.options[sigma].why` | You used the eigenvalues of $\boldsymbol{\Sigma}$ in $1/\sqrt{\lambda}$. The matrix in the form is $\boldsymbol{\Sigma}^{-1}$, with eigenvalues $\tfr… | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].widget.options[lambda].text` | option 9 and 1 | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].widget.options[lambda].why` | You read variances as lengths. Lengths are standard deviations: $\sqrt{9} = 3$. | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].widget.options[inverse].text` | option $\tfrac{1}{9}$ and 1 | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].widget.options[inverse].why` | You used the eigenvalues of $\boldsymbol{\Sigma}^{-1}$ as lengths. Take $1/\sqrt{1/9} = 3$. | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].hints[0]` | hint (nudge): The eigenvalues of $\boldsymbol{\Sigma}^{-1}$ are $\tfrac{1}{9}$ and 1. Apply $1/\sqrt{\lambda}$. | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].feedback.correct` | $1/\sqrt{1/9} = 3$ and $1/\sqrt{1} = 1$: the standard deviations. | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].feedback.generic` | Not quite right. Find the eigenvalues of $\boldsymbol{\Sigma}^{-1}$, then take $1/\sqrt{\lambda}$. | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[8].explain.text` | For $\boldsymbol{\Sigma}^{-1}$ the half-axes are $\sqrt{c\,\lambda_i(\boldsymbol{\Sigma})}$: standard deviations along each eigen-portfolio. So the l… | correct | Mean-zero normal density is constant on x^T Sigma^-1 x = c; the mass inside is 1 - exp(-c/2) for every Sigma (Mardia, Kent and Bibby 2.5); Monte Carlo in concepts-r2 script "l8 s8". |
| `screens[9].title` | The shape of a return cloud | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].prose` | Forty days of returns for two stocks, in %. Their $\boldsymbol{\Sigma} = \begin{pmatrix}2&1.6\\1.6&2\end{pmatrix}$ has eigenvalue 3.6 along $(1, 1)$ … | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].question` | How many times longer is a risk ellipse's long axis than its short axis? | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].widget.answer` | KEY 3 | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].widget.accept` | 3: $\sqrt{3.6/0.4} = \sqrt{9}$. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].widget.wrong[variance]` | SLIP 9 | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].widget.wrong[flip]` | SLIP 0.333 | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].widget.wrong[eig-diff]` | SLIP 3.2 | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].hints[0]` | hint (nudge): The half-axes of $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x} = c$ are $\sqrt{c\,\lambda_i}$, with $\lambda_i$ the eigenvalues of $\… | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].hints[1]` | hint (point): The $c$ cancels in the ratio. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].hints[2]` | hint (step): $\sqrt{3.6}/\sqrt{0.4} = \sqrt{9} = 3$. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].feedback.correct` | 3: the cloud is three times as long along $(1, 1)$ as across it. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].feedback.generic` | Not quite right. Divide the two half-axes $\sqrt{c\,\lambda_i}$. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].feedback.byKey.variance` | You divided the variances. Lengths are standard deviations: $\sqrt{9} = 3$. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].feedback.byKey.flip` | You divided short by long. The long axis is along $(1, 1)$, the larger eigenvalue. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].feedback.byKey.eig-diff` | You subtracted the eigenvalues. The axes compare as a ratio of square roots. | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `screens[9].explain.text` | Standard deviations along the axes are $\sqrt{3.6} \approx 1.90$ and $\sqrt{0.4} \approx 0.63$, a ratio of 3. The cloud runs along $(1, 1)$, the stoc… | correct | sqrt(3.6/0.4) = 3; the 40 plotted days have covariance (2.00, 1.60; 1.60, 2.00) dividing by n (concepts-r2 script "l8 s9"). |
| `quiz[0].prose` | $\mathbf{A} = \begin{pmatrix}9&0\\0&4\end{pmatrix}$, and the curve is $\mathbf{x}^T\mathbf{A}\mathbf{x} = 1$. | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].question` | How long is the long half-axis? | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].widget.answer` | KEY 0.5 | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].widget.accept` | 0.5: $1/\sqrt{4}$, from the smaller eigenvalue. | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].widget.wrong[short]` | SLIP 0.333 | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].widget.wrong[lambda]` | SLIP 9 | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].widget.wrong[inverse]` | SLIP 0.25 | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].feedback.correct` | $1/\sqrt{4} = 0.5$, along the $y$-axis. | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].feedback.generic` | Not quite right. Compute $1/\sqrt{\lambda}$ for each eigenvalue and take the larger. | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].feedback.byKey.short` | That is $1/\sqrt{9}$, the short half-axis. The smaller eigenvalue gives the long one. | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].feedback.byKey.lambda` | You read the eigenvalue as a length. Lengths are $1/\sqrt{\lambda}$. | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].feedback.byKey.inverse` | You took $1/4$. The length is $1/\sqrt{4}$. | correct | 1/sqrt 4 = 0.5. |
| `quiz[0].explain.text` | Half-axes are $1/\sqrt{9} = \tfrac{1}{3}$ along $x$ and $1/\sqrt{4} = \tfrac{1}{2}$ along $y$. The long one is 0.5. | correct | 1/sqrt 4 = 0.5. |
| `quiz[1].prose` | $\mathbf{A} = \begin{pmatrix}3&1\\1&3\end{pmatrix}$ has eigenvalue 4 along $(1, 1)$ and 2 along $(1, -1)$. | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].question` | Where is the long axis of $\mathbf{x}^T\mathbf{A}\mathbf{x} = 1$? | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].widget.options[right].text` | KEY Along $(1, -1)$, half-axis $1/\sqrt{2}$ | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].widget.options[big].text` | option Along $(1, 1)$, half-axis $\tfrac{1}{2}$ | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].widget.options[big].why` | You paired the long axis with the big eigenvalue. $\tfrac{1}{2}$ is the short half-axis. | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].widget.options[x-axis].text` | option Along the $x$-axis, half-axis $1/\sqrt{3}$ | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].widget.options[x-axis].why` | You read the diagonal entry 3 as an eigenvalue. The off-diagonal 1 turns the axes to the diagonals. | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].widget.options[lambda].text` | option Along $(1, -1)$, half-axis 2 | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].widget.options[lambda].why` | Right direction, but the length is $1/\sqrt{2}$, not the eigenvalue. | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].feedback.correct` | The smaller eigenvalue, 2, gives the long half-axis $1/\sqrt{2} \approx 0.71$. | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].feedback.generic` | Not quite right. The long axis goes with the smaller eigenvalue. | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[1].explain.text` | Half-axes are $1/\sqrt{4} = 0.5$ along $(1, 1)$ and $1/\sqrt{2} \approx 0.71$ along $(1, -1)$. The ellipse is stretched along $(1, -1)$. | correct | Smaller eigenvalue 2 along (1,-1): 1/sqrt 2. |
| `quiz[2].prose` | $\mathbf{A} = \begin{pmatrix}1&0\\0&0\end{pmatrix}$ has eigenvalues 1 and 0. | correct | x^2 = 1: two lines. |
| `quiz[2].question` | What is the curve $\mathbf{x}^T\mathbf{A}\mathbf{x} = 1$? | correct | x^2 = 1: two lines. |
| `quiz[2].widget.options[lines].text` | KEY The two lines $x = 1$ and $x = -1$ | correct | x^2 = 1: two lines. |
| `quiz[2].widget.options[circle].text` | option A circle of radius 1 | correct | x^2 = 1: two lines. |
| `quiz[2].widget.options[circle].why` | You treated the 0 like a 1. The form is $x^2$ alone; $y$ is free. | correct | x^2 = 1: two lines. |
| `quiz[2].widget.options[point].text` | option The two points $(\pm 1, 0)$ | correct | x^2 = 1: two lines. |
| `quiz[2].widget.options[point].why` | You fixed $y = 0$. The form ignores $y$, so every $y$ works. | correct | x^2 = 1: two lines. |
| `quiz[2].widget.options[ellipse].text` | option A long ellipse with half-axes 1 and 100 | correct | x^2 = 1: two lines. |
| `quiz[2].widget.options[ellipse].why` | You took a zero eigenvalue as a small one. $1/\sqrt{0}$ is not a number: the curve never closes. | correct | x^2 = 1: two lines. |
| `quiz[2].feedback.correct` | $x^2 = 1$ for every $y$: two parallel lines. | correct | x^2 = 1: two lines. |
| `quiz[2].feedback.generic` | Not quite right. Write out $\mathbf{x}^T\mathbf{A}\mathbf{x}$ and see which variable is missing. | correct | x^2 = 1: two lines. |
| `quiz[2].explain.text` | $\mathbf{x}^T\mathbf{A}\mathbf{x} = x^2$, so the curve is $x = \pm 1$ for any $y$. A zero eigenvalue stretches that axis to infinity: the level set o… | correct | x^2 = 1: two lines. |
| `quiz[3].prose` | Two uncorrelated returns have $\boldsymbol{\Sigma} = \begin{pmatrix}4&0\\0&1\end{pmatrix}$, in $\%^2$. | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].question` | How long is the long half-axis of $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x} = 1$? | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].widget.answer` | KEY 2 | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].widget.accept` | 2: $\boldsymbol{\Sigma}^{-1}$ has eigenvalue $\tfrac{1}{4}$ along $x$, so $1/\sqrt{1/4} = 2$. | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].widget.wrong[sigma]` | SLIP 0.5 | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].widget.wrong[variance]` | SLIP 4 | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].feedback.correct` | 2, the standard deviation of the first return. | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].feedback.generic` | Not quite right. Invert $\boldsymbol{\Sigma}$ first, then take $1/\sqrt{\lambda}$. | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].feedback.byKey.sigma` | You used $\boldsymbol{\Sigma}$ in place of $\boldsymbol{\Sigma}^{-1}$: $1/\sqrt{4}$. The form uses the inverse, so the length is $\sqrt{4}$. | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].feedback.byKey.variance` | You used the variance as the length. The half-axis is its square root, 2. | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |
| `quiz[3].explain.text` | $\boldsymbol{\Sigma}^{-1} = \begin{pmatrix}\tfrac{1}{4}&0\\0&1\end{pmatrix}$, so the curve is $\tfrac{x^2}{4} + y^2 = 1$. It crosses the $x$-axis at … | correct | Sigma^-1 = diag(1/4, 1): x^2/4 + y^2 = 1 crosses at 2. |

## review-2.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | The symmetric matrix $\mathbf{A} = \begin{pmatrix}6&2\\2&3\end{pmatrix}$ has eigenvector $(2, 1)$, with eigenvalue 7. | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].question` | Which of these is another eigenvector? | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].widget.options[perp].text` | KEY $(1, -2)$ | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].widget.options[flip].text` | option $(2, -1)$ | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].widget.options[flip].why` | You flipped one sign but kept the order. $(2, 1) \cdot (2, -1) = 3$, not 0. | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].widget.options[same].text` | option $(-2, -1)$ | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].widget.options[same].why` | That is $(2, 1)$ reversed: the same eigen-direction, not a new one. | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].widget.options[swap].text` | option $(1, 2)$ | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].widget.options[swap].why` | You swapped the entries without a sign. $(2, 1) \cdot (1, 2) = 4$, not 0. | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].feedback.correct` | $\mathbf{A}(1, -2) = (2, -4) = 2(1, -2)$. | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].feedback.generic` | Not quite right. A symmetric matrix has perpendicular eigenvectors. | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[0].explain.text` | $\mathbf{A}$ is symmetric, so the second eigenvector is perpendicular to $(2, 1)$: $(1, -2)$. Check: $\mathbf{A}(1, -2) = (2, -4)$, eigenvalue 2. The… | correct | A(1,-2) = (2,-4); perpendicular to (2,1). |
| `items[1].prose` | Four symmetric matrices. | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].question` | Which one is positive definite? | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].widget.options[pd].text` | KEY $\begin{pmatrix}2&3\\3&5\end{pmatrix}$ | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].widget.options[det-neg].text` | option $\begin{pmatrix}2&3\\3&4\end{pmatrix}$ | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].widget.options[det-neg].why` | You saw a positive diagonal and stopped. $\det = 8 - 9 = -1 < 0$. | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].widget.options[neg-def].text` | option $\begin{pmatrix}-2&1\\1&-3\end{pmatrix}$ | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].widget.options[neg-def].why` | You checked only the determinant, $6 - 1 = 5 > 0$. The first entry, $-2$, is negative: an upside-down bowl. | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].widget.options[semi].text` | option $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].widget.options[semi].why` | You treated the 0 on the diagonal as harmless. $(0, 1)$ gives 0, so this is only semidefinite. | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].feedback.correct` | $2 > 0$ and $10 - 9 = 1 > 0$. | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].feedback.generic` | Not quite right. Check the top-left entry and the determinant are both positive. | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[1].explain.text` | $\begin{pmatrix}2&3\\3&5\end{pmatrix}$ has leading determinants 2 and 1, both positive. Its eigenvalues are about 6.85 and 0.15: a narrow bowl, but a… | correct | Minors 2 and 1; eigenvalues 6.85 and 0.15. |
| `items[2].prose` | Over three days, A returned $1\%$, $2\%$, $3\%$ and B returned $4\%$, $1\%$, $1\%$. | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].question` | What is the covariance $\sigma_{AB}$, dividing by $n = 3$? | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].widget.answer` | KEY -1 | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].widget.accept` | $-1$: demeaned returns $(-1, 0, 1)$ and $(2, -1, -1)$; products sum to $-3$, over 3. | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].widget.wrong[n-minus-1]` | SLIP -1.5 | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].widget.wrong[raw]` | SLIP 3 | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].widget.wrong[sign]` | SLIP 1 | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].feedback.correct` | $\tfrac{1}{3}(-2 + 0 - 1) = -1$. | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].feedback.generic` | Not quite right. Subtract each mean, multiply day by day, add, and divide by 3. | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].feedback.byKey.n-minus-1` | You divided by $n - 1 = 2$. This question divides by $n = 3$. | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].feedback.byKey.raw` | You multiplied the raw returns. Subtract each stock's mean, 2, first. | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].feedback.byKey.sign` | The products −2, 0 and −1 add to −3, and −3/3 is −1: the series moved in opposite directions. A positive 1 drops that minus sign. | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[2].explain.text` | Both means are 2. Demeaned, A is $(-1, 0, 1)$ and B is $(2, -1, -1)$. The products are $-2, 0, -1$, so $\sigma_{AB} = -3/3 = -1$: they tended to move… | correct | Demeaned (-1,0,1), (2,-1,-1): products -2, 0, -1; -3/3. |
| `items[3].prose` | $\mathbf{A} = \begin{pmatrix}5&-2\\-2&5\end{pmatrix}$ has eigenvalue 7 along $(1, -1)$ and 3 along $(1, 1)$. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].question` | How long is the long half-axis of $\mathbf{x}^T\mathbf{A}\mathbf{x} = 3$? | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].widget.answer` | KEY 1 | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].widget.accept` | 1: $\sqrt{3/3}$, along $(1, 1)$. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].widget.wrong[short]` | SLIP 0.655 | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].widget.wrong[no-c]` | SLIP 0.577 | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].widget.wrong[lambda]` | SLIP 3 | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].feedback.correct` | $\sqrt{c/\lambda} = \sqrt{3/3} = 1$, along $(1, 1)$. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].feedback.generic` | Not quite right. The half-axes are $\sqrt{c/\lambda}$; the long one uses the smaller $\lambda$. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].feedback.byKey.short` | That is $\sqrt{3/7}$, the short half-axis. The long one uses the smaller eigenvalue, 3. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].feedback.byKey.no-c` | You used level 1, $1/\sqrt{3}$. At level 3 multiply by $\sqrt{3}$. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].feedback.byKey.lambda` | You read the eigenvalue as a length. The half-axis is $\sqrt{c/\lambda}$. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[3].explain.text` | Half-axes are $\sqrt{3/7} \approx 0.65$ along $(1, -1)$ and $\sqrt{3/3} = 1$ along $(1, 1)$. The long axis follows the smaller eigenvalue. | correct | sqrt(3/3) = 1 along (1,1); sqrt(3/7) = 0.655. |
| `items[4].prose` | A symmetric $\mathbf{C}$ has eigenvalue 10 along $\mathbf{q}_1 = \tfrac{1}{5}(3, 4)$ and eigenvalue 5 along $\mathbf{q}_2 = \tfrac{1}{5}(-4, 3)$. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].question` | Fill in $\mathbf{C} = 10\,\mathbf{q}_1\mathbf{q}_1^T + 5\,\mathbf{q}_2\mathbf{q}_2^T$. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].widget.rows[0][1]` | KEY cell Row 1 = 6.8 | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].widget.rows[0][2]` | KEY cell Row 1 = 2.4 | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].widget.rows[1][1]` | KEY cell Row 2 = 2.4 | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].widget.rows[1][2]` | KEY cell Row 2 = 8.2 | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].feedback.correct` | $\mathbf{C} = \begin{pmatrix}6.8&2.4\\2.4&8.2\end{pmatrix}$. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].feedback.generic` | Not quite right. $\mathbf{q}_1\mathbf{q}_1^T = \tfrac{1}{25}\begin{pmatrix}9&12\\12&16\end{pmatrix}$; build the other piece the same way. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].feedback.byKey.r0c1` | Top left: $10 \times \tfrac{9}{25} + 5 \times \tfrac{16}{25} = 3.6 + 3.2 = 6.8$. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].feedback.byKey.r0c2` | Off the diagonal: $10 \times \tfrac{12}{25} + 5 \times \tfrac{-12}{25} = 4.8 - 2.4 = 2.4$. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].feedback.byKey.r1c1` | Off the diagonal: $10 \times \tfrac{12}{25} + 5 \times \tfrac{-12}{25} = 4.8 - 2.4 = 2.4$. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].feedback.byKey.r1c2` | Bottom right: $10 \times \tfrac{16}{25} + 5 \times \tfrac{9}{25} = 6.4 + 1.8 = 8.2$. | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[4].explain.text` | $\mathbf{q}_1\mathbf{q}_1^T = \tfrac{1}{25}\begin{pmatrix}9&12\\12&16\end{pmatrix}$ and $\mathbf{q}_2\mathbf{q}_2^T = \tfrac{1}{25}\begin{pmatrix}16&… | correct | 10 q1 q1^T + 5 q2 q2^T = (6.8 2.4; 2.4 8.2). |
| `items[5].prose` | $\mathbf{A} = \begin{pmatrix}1&b\\b&4\end{pmatrix}$ with $b > 0$. | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].question` | At what value of $b$ does $\mathbf{A}$ stop being positive definite? | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].widget.answer` | KEY 2 | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].widget.accept` | 2: $\det = 4 - b^2$ reaches 0 at $b = 2$. | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].widget.wrong[diag]` | SLIP 4 | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].widget.wrong[mean]` | SLIP 2.5 | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].widget.wrong[one]` | SLIP 1 | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].feedback.correct` | $4 - b^2 > 0$ needs $b < 2$. | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].feedback.generic` | Not quite right. Find where $\det\mathbf{A} = 4 - b^2$ hits 0. | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].feedback.byKey.diag` | You compared $b$ with the larger diagonal entry. The test is $b^2 < 1 \times 4$. | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].feedback.byKey.mean` | You averaged the diagonal. The limit is the geometric mean, $\sqrt{1 \times 4} = 2$. | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].feedback.byKey.one` | You compared $b$ with the smaller diagonal entry. The test is $b^2 < 1 \times 4$. | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[5].explain.text` | The leading determinants are 1 and $4 - b^2$. The second is positive for $b < 2$ and 0 at $b = 2$. There the bowl becomes a trough: $\mathbf{A}(2, -1… | correct | det = 4 - b^2 = 0 at b = 2. |
| `items[6].prose` | A covariance matrix of three ETFs has eigenvalues 2.5, 0.8 and 0, in $\%^2$. | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].question` | What does the eigenvalue 0 tell you? | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].widget.options[redundant].text` | KEY Some portfolio of the three has a constant return: one ETF is a mix of the others | imprecise | Finding 5: true up to an added constant, and when the zero-variance portfolio is one ETF alone (diag(2.5, 0.8, 0)) no ETF is a mix of the others. |
| `items[6].widget.options[invalid].text` | option The matrix cannot be a covariance matrix | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].widget.options[invalid].why` | You read 0 as a warning sign. Covariance matrices only need eigenvalues $\ge 0$; 0 is allowed. | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].widget.options[one-asset].text` | option One ETF has zero variance | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].widget.options[one-asset].why` | You took an eigenvector to be a single asset. It is a portfolio: a mix of the three with zero variance. | imprecise | Finding 5: an eigenvector can be a single asset, (0, 0, 1) for diag(2.5, 0.8, 0). |
| `items[6].widget.options[error].text` | option A data error made one variance negative | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].widget.options[error].why` | You may have mixed up 0 and negative. No eigenvalue here is negative. | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].feedback.correct` | Eigenvalue 0 means $\mathbf{R}\mathbf{w} = \mathbf{0}$: a portfolio whose return never moves. | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].feedback.generic` | Not quite right. An eigenvalue is the variance of the portfolio along its eigenvector. | correct | w^T Sigma w = 0 means w.r is constant; counterexample Sigma = diag(2.5, 0.8, 0) in concepts-r2 script. |
| `items[6].explain.text` | The eigenvector $\mathbf{w}$ for 0 has $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = 0$, so its return is constant. That ties the three ETFs together.… | imprecise | Finding 5: as the key option. |
| `items[7].prose` | Take $f(\mathbf{x}) = \mathbf{x}^T\mathbf{A}\mathbf{x}$ with $\mathbf{A} = \begin{pmatrix}2&3\\3&2\end{pmatrix}$. | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].question` | What do the level curves $f = 1$ look like? | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].widget.options[ellipse].text` | option Ellipses round the origin | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].widget.options[ellipse].why` | You trusted the positive entries. $\det = 4 - 9 = -5 < 0$, so the eigenvalues have opposite signs. | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].widget.options[hyperbola].text` | KEY Hyperbolas: the origin is a saddle | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].widget.options[lines].text` | option Pairs of parallel lines | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].widget.options[lines].why` | Parallel lines need a zero eigenvalue. Here they are 5 and $-1$. | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].widget.options[circles].text` | option Circles, since the diagonal entries are equal | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].widget.options[circles].why` | Equal diagonals give circles only with a zero off-diagonal. The 3s turn and split the axes. | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].feedback.correct` | Eigenvalues 5 and $-1$: a saddle, with hyperbolas for contours. | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].feedback.generic` | Not quite right. Find the signs of the eigenvalues, or check the determinant. | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |
| `items[7].explain.text` | The eigenvalues are 5 along $(1, 1)$ and $-1$ along $(1, -1)$. Along $(1, -1)$ the form is negative, so $f = 1$ is never reached there. The level cur… | correct | Eigenvalues 5 and -1: hyperbola crossing the (1,1) line at 1/sqrt 5. |

## homework-2.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A symmetric $2 \times 2$ matrix has eigenvalue 6 along $(1, 1)$ and eigenvalue $t$ along $(1, -1)$. | correct | 6(1/2) - t(1/2). |
| `items[0].question` | Write its off-diagonal entry as an expression in $t$. | correct | 6(1/2) - t(1/2). |
| `items[0].widget.answer` | KEY 3-\frac{t}{2} | correct | 6(1/2) - t(1/2). |
| `items[0].widget.accept` | accepted forms: 3-t/2; (6-t)/2; 3-0.5t; 3-0.5*t; -t/2+3; (6 - t)/2; 3 - t/2 | correct | 6(1/2) - t(1/2). |
| `items[0].widget.wrong[no-half]` | SLIP 6-t | correct | 6(1/2) - t(1/2). |
| `items[0].widget.wrong[diagonal]` | SLIP 3+\frac{t}{2} | correct | 6(1/2) - t(1/2). |
| `items[0].widget.wrong[swap]` | SLIP \frac{t}{2}-3 | correct | 6(1/2) - t(1/2). |
| `items[0].feedback.correct` | $6 \times \tfrac{1}{2} - t \times \tfrac{1}{2} = 3 - \tfrac{t}{2}$. | correct | 6(1/2) - t(1/2). |
| `items[0].feedback.generic` | Not quite right. Write the matrix as $6\,\mathbf{q}_1\mathbf{q}_1^T + t\,\mathbf{q}_2\mathbf{q}_2^T$ with unit vectors. | correct | 6(1/2) - t(1/2). |
| `items[0].feedback.byKey.no-half` | You left out the $\tfrac{1}{2}$ from the unit vectors $\tfrac{1}{\sqrt{2}}(1, \pm 1)$. | correct | 6(1/2) - t(1/2). |
| `items[0].feedback.byKey.diagonal` | That is the diagonal entry. Off the diagonal the second piece subtracts. | correct | 6(1/2) - t(1/2). |
| `items[0].feedback.byKey.swap` | You took the pieces the wrong way round. The 6 goes with $(1, 1)$, whose piece is all $+\tfrac{1}{2}$. | correct | 6(1/2) - t(1/2). |
| `items[0].explain.text` | The matrix is $\begin{pmatrix}3 + \tfrac{t}{2} & 3 - \tfrac{t}{2}\\ 3 - \tfrac{t}{2} & 3 + \tfrac{t}{2}\end{pmatrix}$. Check at $t = 6$: the off-diag… | correct | 6(1/2) - t(1/2). |
| `items[1].prose` | Prove that a real symmetric $\mathbf{A}$ has only real eigenvalues. Write $\bar{\mathbf{x}}$ for the complex conjugate of $\mathbf{x}$; note $\bar{\m… | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].question` | Put the lines of the proof in order. | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].widget.answer` | KEY ['suppose', 'left', 'also', 'conj', 'subtract', 'conclude'] | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].widget.lines[suppose]` | step 1: Let $\mathbf{A}\mathbf{x} = \lambda\mathbf{x}$ with $\mathbf{x} \neq \mathbf{0}$, where $\lambda$ and $\mathbf{x}$ may be complex | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].widget.lines[left]` | step 2: Multiply by $\bar{\mathbf{x}}^T$: $\bar{\mathbf{x}}^T\mathbf{A}\mathbf{x} = \lambda\,\bar{\mathbf{x}}^T\mathbf{x}$ | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].widget.lines[also]` | step 3: Also $\bar{\mathbf{x}}^T\mathbf{A}\mathbf{x} = (\mathbf{A}^T\bar{\mathbf{x}})^T\mathbf{x} = (\mathbf{A}\bar{\mathbf{x}})^T\mathbf{x}$, since … | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].widget.lines[conj]` | step 4: $= \bar{\lambda}\,\bar{\mathbf{x}}^T\mathbf{x}$, since conjugating $\mathbf{A}\mathbf{x} = \lambda\mathbf{x}$ with $\mathbf{A}$ real gives $\… | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].widget.lines[subtract]` | step 5: Subtract: $(\lambda - \bar{\lambda})\,\bar{\mathbf{x}}^T\mathbf{x} = 0$ | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].widget.lines[conclude]` | step 6: $\bar{\mathbf{x}}^T\mathbf{x} = \sum_i \|x_i\|^2 > 0$, so $\lambda = \bar{\lambda}$: $\lambda$ is real | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].feedback.correct` | The number $\bar{\mathbf{x}}^T\mathbf{A}\mathbf{x}$ equals both $\lambda$ and $\bar{\lambda}$ times a positive number. | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].feedback.generic` | Not quite right. Compute $\bar{\mathbf{x}}^T\mathbf{A}\mathbf{x}$ two ways, then compare. | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].feedback.byKey.conj` | The conjugate eigenvalue appears only after $\mathbf{A}$ has moved onto $\bar{\mathbf{x}}$. Put the symmetry line first. | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].feedback.byKey.conclude` | The positivity of $\bar{\mathbf{x}}^T\mathbf{x}$ is used last, to cancel it from the subtracted line. | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[1].explain.text` | We computed $\bar{\mathbf{x}}^T\mathbf{A}\mathbf{x}$ twice: once as $\lambda\,\bar{\mathbf{x}}^T\mathbf{x}$, once as $\bar{\lambda}\,\bar{\mathbf{x}}… | correct | Strang 6.4 proof via x-bar^T A x; Axler 7.13. |
| `items[2].prose` | $\mathbf{A} = \begin{pmatrix}t&2&0\\2&t&2\\0&2&t\end{pmatrix}$. Its leading determinants are $t$, $t^2 - 4$ and $t^3 - 8t$. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].question` | Above what value of $t$ is $\mathbf{A}$ positive definite? Give 3 decimal places. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].widget.answer` | KEY 2.828 | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].widget.accept` | $2\sqrt{2} \approx 2.828$: all three determinants are positive exactly when $t > 2\sqrt{2}$. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].widget.wrong[two-by-two]` | SLIP 2 | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].widget.wrong[zero]` | SLIP 0 | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].widget.wrong[eight]` | SLIP 8 | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].feedback.correct` | $t > 0$, $t^2 > 4$ and $t^2 > 8$ together need $t > 2\sqrt{2}$. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].feedback.generic` | Not quite right. Make each leading determinant positive and keep the strictest condition. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].feedback.byKey.two-by-two` | You stopped at the $2 \times 2$ condition, $t > 2$. The $3 \times 3$ needs $t(t^2 - 8) > 0$, so $t > 2\sqrt{2}$. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].feedback.byKey.zero` | $t > 0$ is only the first condition. The bigger corners demand more. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].feedback.byKey.eight` | You solved $t^2 > 8$ as $t > 8$. Take the square root: $t > 2\sqrt{2}$. | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[2].explain.text` | With $t > 0$, $t^3 - 8t = t(t^2 - 8) > 0$ needs $t^2 > 8$, which also covers $t^2 > 4$. So the threshold is $2\sqrt{2} \approx 2.828$. The eigenvalue… | correct | Minors t, t^2 - 4, t^3 - 8t; eigenvalues t, t +- 2 sqrt 2; numpy either side of the threshold in concepts-r2 script. |
| `items[3].prose` | Over three days, A returned $2\%$, $-1\%$, $2\%$ and B returned $1\%$, $0\%$, $-4\%$. Divide by $n = 3$ throughout. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].question` | Fill in $\boldsymbol{\Sigma}$, then the variance of the portfolio $(1, 1)$ computed straight from its return series. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].widget.rows[0][1]` | KEY cell $\sigma_A^2$ = 2 | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].widget.rows[1][1]` | KEY cell $\sigma_B^2$ = 4.667 | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].widget.rows[2][1]` | KEY cell $\sigma_{AB}$ = -1 | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].widget.rows[3][1]` | KEY cell Variance of $r_A + r_B$ = 4.667 | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].feedback.correct` | $\boldsymbol{\Sigma} = \begin{pmatrix}2&-1\\-1&4.667\end{pmatrix}$, and $2 + 4.667 - 2 = 4.667$ matches the series. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].feedback.generic` | Not quite right. Demean each stock (means 1 and $-1$), then average the squares and products. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].feedback.byKey.r0c1` | A demeaned is $(1, -2, 1)$, so $\sigma_A^2 = \tfrac{1}{3}(1 + 4 + 1) = 2$. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].feedback.byKey.r1c1` | B demeaned is $(2, 1, -3)$, so $\sigma_B^2 = \tfrac{1}{3}(4 + 1 + 9) = \tfrac{14}{3} \approx 4.667$. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].feedback.byKey.r2c1` | The products are $2, -2, -3$, so $\sigma_{AB} = -\tfrac{3}{3} = -1$. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].feedback.byKey.r3c1` | The portfolio returned $3, -1, -2$ with mean 0, so its variance is $\tfrac{1}{3}(9 + 1 + 4) = \tfrac{14}{3}$. | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[3].explain.text` | Demeaned, A is $(1, -2, 1)$ and B is $(2, 1, -3)$, giving $\sigma_A^2 = 2$, $\sigma_B^2 = \tfrac{14}{3}$ and $\sigma_{AB} = -1$. Then $\mathbf{w}^T\b… | correct | Demeaned (1,-2,1), (2,1,-3): 2, 14/3, -1; series 3, -1, -2 has variance 14/3. |
| `items[4].prose` | Two returns have $\boldsymbol{\Sigma} = \begin{pmatrix}5&4\\4&5\end{pmatrix}$, in $\%^2$, with eigenvalue 9 along $(1, 1)$ and 1 along $(1, -1)$. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].question` | How long is the long half-axis of the ellipse $\mathbf{x}^T\boldsymbol{\Sigma}^{-1}\mathbf{x} = 4$, in %? | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].widget.answer` | KEY 6 | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].widget.accept` | 6: $\sqrt{c\,\lambda} = \sqrt{4 \times 9}$, along $(1, 1)$. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].widget.wrong[sigma-not-inverse]` | SLIP 0.667 | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].widget.wrong[variance]` | SLIP 36 | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].widget.wrong[no-c]` | SLIP 3 | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].widget.wrong[decimal]` | SLIP 0.06 | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].feedback.correct` | $\sqrt{4 \times 9} = 6$, along $(1, 1)$. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].feedback.generic` | Not quite right. $\boldsymbol{\Sigma}^{-1}$ has eigenvalues $\tfrac{1}{9}$ and 1; the half-axes are $\sqrt{c/\lambda}$ for those. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].feedback.byKey.sigma-not-inverse` | You used $\boldsymbol{\Sigma}$'s eigenvalue in $\sqrt{c/\lambda}$. The form uses $\boldsymbol{\Sigma}^{-1}$, whose eigenvalue is $\tfrac{1}{9}$. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].feedback.byKey.variance` | You forgot the square root: $4 \times 9 = 36$ is a squared length. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].feedback.byKey.no-c` | That is the half-axis at level 1. At level 4 multiply by $\sqrt{4} = 2$. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].feedback.byKey.decimal` | 0.06 is 6% written as a decimal. The field asks for the number of per cent, so type 6 without a % sign. | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[4].explain.text` | $\boldsymbol{\Sigma}^{-1}$ has eigenvalues $\tfrac{1}{9}$ along $(1, 1)$ and 1 along $(1, -1)$. Half-axes are $\sqrt{4 \times 9} = 6$ and $\sqrt{4 \t… | correct | sqrt(4 x 9) = 6; slips 0.667, 36, 3, 0.06. |
| `items[5].prose` | You hedge a position with $h_1, h_2$ units of two futures. The leftover variance, in $\%^2$, is $V(\mathbf{h}) = 9 - 2\mathbf{c}^T\mathbf{h} + \mathb… | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].question` | What is the smallest leftover variance? Give 3 decimal places. | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].widget.answer` | KEY 5.857 | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].widget.accept` | $\tfrac{41}{7} \approx 5.857$, at $\mathbf{h} = \mathbf{S}^{-1}\mathbf{c} = (\tfrac{4}{7}, \tfrac{5}{7})$. | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].widget.wrong[unhedged]` | SLIP 9 | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].widget.wrong[sign]` | SLIP 12.143 | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].widget.wrong[value-h]` | SLIP 0.571 | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].feedback.correct` | $V_{\min} = 9 - \mathbf{c}^T\mathbf{S}^{-1}\mathbf{c} = 9 - \tfrac{22}{7} = \tfrac{41}{7}$. | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].feedback.generic` | Not quite right. Set the gradient $2\mathbf{S}\mathbf{h} - 2\mathbf{c}$ to zero, solve for $\mathbf{h}$, then evaluate $V$. | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].feedback.byKey.unhedged` | That is the variance with no hedge. The bowl's lowest point is lower. | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].feedback.byKey.sign` | You added $\mathbf{c}^T\mathbf{S}^{-1}\mathbf{c}$. At the minimum, $V = 9 - 2\mathbf{c}^T\mathbf{h} + \mathbf{h}^T\mathbf{c} = 9 - \mathbf{c}^T\mathb… | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].feedback.byKey.value-h` | That is $h_1 = \tfrac{4}{7}$, the hedge itself. The question asks for the variance left over. | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[5].explain.text` | The gradient is $2\mathbf{S}\mathbf{h} - 2\mathbf{c}$, zero at $\mathbf{h} = \mathbf{S}^{-1}\mathbf{c} = \tfrac{1}{7}(4, 5)$. Then $V = 9 - \mathbf{c… | correct | h = S^-1 c = (4/7, 5/7); V = 9 - c^T h = 41/7; grid search in concepts-r2 script. |
| `items[6].title` | One covariance matrix, read four ways | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].prompt` | Two stocks have daily covariance matrix $\boldsymbol{\Sigma} = \begin{pmatrix}5&2\\2&2\end{pmatrix}$, in $\%^2$. 1. Show $\boldsymbol{\Sigma}$ is pos… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].model[0]` | **1. Positive definite.** Leading determinants: $5 > 0$ and $5 \times 2 - 2^2 = 6 > 0$. Pivots: 5, then $2 - \tfrac{2}{5} \times 2 = \tfrac{6}{5} > 0… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].model[1]` | **2. Eigen-decomposition.** $\det(\boldsymbol{\Sigma} - \lambda\mathbf{I}) = (5 - \lambda)(2 - \lambda) - 4 = \lambda^2 - 7\lambda + 6 = (\lambda - 6… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].model[2]` | $$\begin{aligned}\boldsymbol{\Sigma} &= \mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}^T, \\ \mathbf{Q} &= \tfrac{1}{\sqrt{5}}\begin{pmatrix}2&1\\1&-2\end{… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].model[3]` | Check: $6 \cdot \tfrac{1}{5}\begin{pmatrix}4&2\\2&1\end{pmatrix} + 1 \cdot \tfrac{1}{5}\begin{pmatrix}1&-2\\-2&4\end{pmatrix} = \tfrac{1}{5}\begin{pm… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].model[4]` | **3. Least variance.** Write $\mathbf{w} = c_1\mathbf{q}_1 + c_2\mathbf{q}_2$ with $c_1^2 + c_2^2 = 1$. Then $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].model[5]` | **4. Risk ellipse.** $\boldsymbol{\Sigma}^{-1}$ has the same eigenvectors with eigenvalues $\tfrac{1}{6}$ and 1. The half-axes are $1/\sqrt{1/6} = \s… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].model[6]` | **5. The trader's hedge.** $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w} = 5(1)^2 + 2 \cdot 2 \cdot (1)(-2) + 2(-2)^2 = 5 - 8 + 8 = 5$. Equivalently $\m… | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].rubric[0]` | 2 pt: Applies two valid tests (leading determinants 5 and 6, pivots 5 and $\tfrac{6}{5}$, or eigenvalues) with correct numbers. | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].rubric[1]` | 2 pt: Finds eigenvalues 6 and 1 and eigenvectors along $(2, 1)$ and $(1, -2)$, normalised. | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].rubric[2]` | 2 pt: Writes $\mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}^T$ correctly and checks the sum of rank-one pieces returns $\boldsymbol{\Sigma}$. | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].rubric[3]` | 2 pt: Identifies $\pm\mathbf{q}_2$ with variance 1, justified by $6c_1^2 + c_2^2$ or an equivalent argument. | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].rubric[4]` | 1 pt: Gives half-axes $\sqrt{6}$ along $(2, 1)$ and 1 along $(1, -2)$. | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[6].rubric[5]` | 1 pt: Computes variance 5 for $(1, -2)$ and explains why it is not riskless. | correct | Sigma = (5 2; 2 2): minors 5, 6; pivots 5, 6/5; eigen 6, 1; variance of (1,-2) is 5. |
| `items[7].prose` | $\mathbf{Q} = \tfrac{1}{3}\begin{pmatrix}2&2&1\\-2&1&2\\1&-2&2\end{pmatrix}$ has orthonormal columns. | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].question` | What is the entry in row 1, column 2 of $\mathbf{Q}^{-1}$? Give 3 decimal places. | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].widget.answer` | KEY -0.667 | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].widget.accept` | $-\tfrac{2}{3}$: $\mathbf{Q}^{-1} = \mathbf{Q}^T$, so it is row 2, column 1 of $\mathbf{Q}$. | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].widget.wrong[copied]` | SLIP 0.667 | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].widget.wrong[recip]` | SLIP -1.5 | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].feedback.correct` | $(\mathbf{Q}^T)_{12} = Q_{21} = -\tfrac{2}{3}$. | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].feedback.generic` | Not quite right. Orthonormal columns give $\mathbf{Q}^{-1} = \mathbf{Q}^T$; no elimination needed. | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].feedback.byKey.copied` | You copied row 1, column 2 of $\mathbf{Q}$. The inverse is the transpose: read row 2, column 1. | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].feedback.byKey.recip` | You inverted an entry, $1/(-\tfrac{2}{3})$. A matrix inverse is not entry by entry. | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[7].explain.text` | Each column has length 1, for example $\tfrac{1}{9}(4 + 4 + 1) = 1$, and the columns are perpendicular. So $\mathbf{Q}^T\mathbf{Q} = \mathbf{I}$ and … | correct | Q^T Q = I checked by numpy; (Q^T)_12 = Q_21 = -2/3. |
| `items[8].prose` | A risk model estimates $\boldsymbol{\Sigma}$ for 60 stocks from 40 days of returns, demeaning each stock first. | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].question` | At least how many eigenvalues of $\boldsymbol{\Sigma}$ are 0? | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].widget.answer` | KEY 21 | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].widget.accept` | 21: rank at most $40 - 1 = 39$, so at least $60 - 39 = 21$ zero eigenvalues. | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].widget.wrong[no-demean]` | SLIP 20 | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].widget.wrong[rank]` | SLIP 39 | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].widget.wrong[days]` | SLIP 40 | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].feedback.correct` | $60 - 39 = 21$. | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].feedback.generic` | Not quite right. Find the largest possible rank, then subtract from 60. | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].feedback.byKey.no-demean` | You used rank 40. Demeaning makes the 40 rows sum to zero, so the rank is at most 39. | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].feedback.byKey.rank` | That is the largest possible rank. The zero eigenvalues are the rest of the 60. | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].feedback.byKey.days` | You counted the days. Subtract the largest rank, 39, from the 60 stocks. | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[8].explain.text` | The demeaned $40 \times 60$ matrix $\mathbf{R}$ has rows summing to zero, so its rank is at most 39. $\boldsymbol{\Sigma}$ is $60 \times 60$ with the… | correct | Rank at most 39, so at least 21 zero eigenvalues; simulated in concepts-r2 script. |
| `items[9].title` | A covariance matrix and its portfolios, in code | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].prose` | `R` is a table of daily returns in %, a list of rows: one row per day and one column per asset. `W` holds portfolios as its columns, so column $j$ li… | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].question` | Write `risk_from_returns(R, W)` from the stub. It returns three things in order. First the covariance matrix $\boldsymbol{\Sigma}$, then the variance… | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.solution` | solution code: risk_from_returns(R, W): """Sigma from R (a row per day), the variance of each portfolio (a column of W), and the least variance of a … | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[0]` | test 1: risk_from_returns(R, W)[0] expects [[6.5, 3.0], [3.0, 2.0]] | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[1]` | test 2: risk_from_returns(R, W)[1] expects [2.5, 2.0] | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[2]` | test 3: risk_from_returns(R, W)[2] expects 0.5 | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[3]` | test 4: risk_from_returns(R, W)[0] expects [[5.2, -2.4, 0.2], [-2.4, 2.0, 0.2], [0.2, 0.2, 2.0]] | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[4]` | test 5: risk_from_returns(R, W)[1] expects [5.2, 0.6, 14.0] | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[5]` | test 6: risk_from_returns(R, W)[2] expects 0.6607914 | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[6]` | test 7: risk_from_returns(R, W)[1] expects [0.0, 2.5] | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.tests[7]` | test 8: risk_from_returns(R, W)[2] expects 0.0 | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].widget.how` | Check runs 8 hidden tests on three tables of returns, each answer within 1e-6. You may use NumPy. The first run loads it: 1 to 3 seconds. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.correct` | $\boldsymbol{\Sigma}$, each $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$, and the smallest eigenvalue as the least variance of length 1. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.generic` | Some tests failed. Read the first failing test against the description above. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.byKey.error` | Your code stopped with an error. Check that `Sigma` is square, one row and column per asset. | misleading | Finding 2: a non-square Sigma raises inside test 1 (mutant "shape-error" first fails test 1), key test-1. |
| `items[9].feedback.byKey.test-1` | Test 1 expects $\boldsymbol{\Sigma}$ with entries 6.5, 3 and 2. Subtract each asset's mean first, and divide by the 4 days, not by 3. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.byKey.test-2` | Test 2 reads the portfolios down the columns of `W`: $(1, -1)$ and $(0, 1)$. Each variance needs the cross terms $2w_iw_j\Sigma_{ij}$ as well as the … | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.byKey.test-3` | Test 3 expects 0.5. Over $\|\mathbf{w}\| = 1$, $\mathbf{w}^T\boldsymbol{\Sigma}\mathbf{w}$ is least along the eigenvector with the smallest eigenvalu… | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.byKey.test-5` | Test 5 expects 5.2, 0.6 and 14. Take each column of `W` as one portfolio, cross terms included. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.byKey.test-6` | Test 6 expects 0.6608, below every single asset's variance and above the 0.6 of $(0.5, 0.5, 0)$, whose length is not 1. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.byKey.test-7` | Test 7 expects 0 for $(1, 1, -2)$: the third asset returns half of A plus half of B every day, so that portfolio never moves. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].feedback.byKey.test-8` | Test 8 expects 0. A portfolio that never moves gives $\boldsymbol{\Sigma}$ a zero eigenvalue, and no variance can be lower. | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |
| `items[9].explain.text` | $\boldsymbol{\Sigma} = \tfrac{1}{n}\mathbf{D}^T\mathbf{D}$ for the demeaned $\mathbf{D}$, and each portfolio's variance is $\mathbf{w}^T\boldsymbol{\… | correct | Every expected value recomputed with np.cov(bias=True) and eigvalsh in concepts-r2 script "h2 code test"; lambda_min is the least variance over unit weights (Rayleigh); 19 programs of mine run under the page grader (audit, watch list). |

## problems-2.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A park's oval pond has its centre at the origin. Its edge is the curve $41x^2 + 14xy + 89y^2 = 360$, with $x$ and $y$ in metres. | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[0].question` | Write the edge as $\mathbf{x}^T\mathbf{A}\mathbf{x} = 360$ with $\mathbf{A}$ symmetric. What is the off-diagonal entry of $\mathbf{A}$? Give a whole … | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[0].widget.answer` | KEY 7 | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[0].widget.wrong[whole-cross]` | SLIP 14 | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[0].feedback.correct` | $\mathbf{x}^T\mathbf{A}\mathbf{x} = a x^2 + 2bxy + d y^2$, so $2b = 14$ and $b = 7$: $\mathbf{A} = \begin{pmatrix} 41 & 7 \\ 7 & 89 \end{pmatrix}$. | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[0].feedback.generic` | Not quite. Multiply out $(x, y)\begin{pmatrix} a & b \\ b & d \end{pmatrix}(x, y)$ and match the $xy$ term. | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[0].feedback.byKey.whole-cross` | That puts all of $14xy$ in one corner. A symmetric $\mathbf{A}$ splits it between two corners: $7xy + 7yx$. | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[0].explain.text` | The off-diagonal entry appears twice in $\mathbf{x}^T\mathbf{A}\mathbf{x}$, once for $xy$ and once for $yx$. So it is half of 14, which is 7. | correct | x^T A x = a x^2 + 2b xy + d y^2: b = 7. |
| `items[0].parts[1].question` | Using $\mathbf{A} = \begin{pmatrix} 41 & 7 \\ 7 & 89 \end{pmatrix}$ from part 1, find both eigenvalues of $\mathbf{A}$. Type them separated by a comm… | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].widget.answers` | KEY [40, 90] | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].widget.wrong[diagonal]` | SLIP 41, 89 | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].widget.wrong[sign]` | SLIP -40, -90 | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].feedback.correct` | The trace is 130 and $\det\mathbf{A} = 3649 - 49 = 3600$, so $\lambda^2 - 130\lambda + 3600 = (\lambda - 40)(\lambda - 90)$. The eigenvalues are 40 a… | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].feedback.generic` | Not quite. Solve $\lambda^2 - 130\lambda + 3600 = 0$, from the trace 130 and the determinant 3600. | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].feedback.byKey.diagonal` | Those are the diagonal entries. $\mathbf{A}$ is symmetric and not diagonal, so its eigenvalues differ from them. | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].feedback.byKey.sign` | Check the sign: $\lambda^2 - 130\lambda + 3600 = (\lambda - 40)(\lambda - 90)$, so both are positive. | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[1].explain.text` | $\lambda^2 - (\text{trace})\lambda + \det\mathbf{A} = 0$ gives $\lambda^2 - 130\lambda + 3600 = 0$. Its roots, 40 and 90, are both positive, so the c… | correct | Trace 130, det 3600: 40 and 90. |
| `items[0].parts[2].question` | Using the eigenvalues 40 and 90 from part 2, the pond's long axis runs along the eigenvector for 40. Find that direction. Type it as $(7, b)$. | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].widget.answer` | KEY (7, -1) | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].widget.accept` | accepted forms: (7,-1); [7, -1] | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].widget.wrong[big]` | SLIP (7, 49) | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].widget.wrong[sign]` | SLIP (7, 1) | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].feedback.correct` | $\mathbf{A} - 40\mathbf{I} = \begin{pmatrix} 1 & 7 \\ 7 & 49 \end{pmatrix}$, so $7 + 7b = 0$ and $b = -1$. The long axis runs along $(7, -1)$. | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].feedback.generic` | Not quite. Solve $(\mathbf{A} - 40\mathbf{I})(7, b) = \mathbf{0}$ for $b$. | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].feedback.byKey.big` | That is along $(1, 7)$, the eigenvector for 90. The larger eigenvalue gives the short axis, since the half-axis is $\sqrt{360/\lambda}$. | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].feedback.byKey.sign` | Check the sign. $\mathbf{A} - 40\mathbf{I}$ has first row $(1, 7)$, so $7 + 7b = 0$ and $b = -1$. | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[2].explain.text` | Along a unit eigenvector the form is $\lambda t^2$, so the smaller $\lambda$ lets the curve reach further. $\mathbf{A}$ is symmetric, so this axis is… | correct | A - 40I = (1 7; 7 49): (7,-1). |
| `items[0].parts[3].question` | Along the direction $(7, -1)$ from part 3, the eigenvector for 40, how far is the edge from the centre? Give metres as a whole number. | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].widget.answer` | KEY 3 | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].widget.wrong[short]` | SLIP 2 | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].widget.wrong[no-root]` | SLIP 9 | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].widget.wrong[full-axis]` | SLIP 6 | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].feedback.correct` | Along a unit eigenvector the form is $40t^2$, and $40t^2 = 360$ gives $t = 3$ metres. | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].feedback.generic` | Not quite. The half-axis along an eigenvector is $\sqrt{c/\lambda}$, with $c = 360$ and $\lambda = 40$. | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].feedback.byKey.short` | That is $\sqrt{360/90}$, the short half-axis along $(1, 7)$. Along $(7, -1)$ the eigenvalue is 40. | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].feedback.byKey.no-root` | That is $360/40$. The edge is where $40t^2 = 360$, so take the square root: $t = 3$. | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].feedback.byKey.full-axis` | That is the whole long axis, from edge to edge. The centre is halfway along, 3 m from each end. | correct | sqrt(360/40) = 3. |
| `items[0].parts[3].explain.text` | Put $\mathbf{x} = t\mathbf{q}$ with $\mathbf{q}$ a unit vector along $(7, -1)$. Then $\mathbf{x}^T\mathbf{A}\mathbf{x} = 40t^2 = 360$, so the half-ax… | correct | sqrt(360/40) = 3. |
| `items[0].parts[4].question` | The short half-axis is $\sqrt{360/90} = 2$ m. An ellipse with half-axes $a$ and $b$ has area $\pi ab$. Using the long half-axis from part 4, what is … | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].widget.answer` | KEY 18.85 | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].widget.wrong[no-root]` | SLIP 113.1 | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].widget.wrong[full-axes]` | SLIP 75.4 | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].widget.wrong[one-axis]` | SLIP 28.27 | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].feedback.correct` | The area is $\pi \times 3 \times 2 = 6\pi = 18.85$ square metres. | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].feedback.generic` | Not quite. Multiply $\pi$ by the two half-axes, 3 and 2. | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].feedback.byKey.no-root` | That is $\pi \times 9 \times 4$, using $360/\lambda$ without the square roots. The half-axes are 3 and 2. | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].feedback.byKey.full-axes` | That uses the full axes, 6 and 4. The formula takes the half-axes: $\pi \times 3 \times 2$. | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].feedback.byKey.one-axis` | That is $\pi \times 3^2$, a circle of radius 3. The pond's short half-axis is 2, so the area is $\pi \times 3 \times 2$. | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[0].parts[4].explain.text` | The half-axes are $\sqrt{360/40} = 3$ and $\sqrt{360/90} = 2$, so the area is $6\pi = 18.85$ m². As a check, $360\pi / \sqrt{\det\mathbf{A}} = 360\pi… | correct | pi x 3 x 2 = 18.85 = 360 pi/sqrt(det A). |
| `items[1].prose` | Three strain gauges, A, B and C, sit on a bridge cable. The noise in their readings has covariance matrix $\mathbf{K} = \begin{pmatrix} 8 & 4 & 4 \\ … | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].question` | Eliminate below the first pivot, 8: subtract a multiple of row 1 from row 2. What is the second pivot? Give a whole number. | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].widget.answer` | KEY 5 | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].widget.wrong[multiplier-one]` | SLIP 3 | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].widget.wrong[multiplier-two]` | SLIP -9 | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].feedback.correct` | The multiplier is $4/8 = \tfrac12$, so the second pivot is $7 - \tfrac12 \times 4 = 5$. The corner determinant agrees: $8 \times 5 = 56 - 16 = 40$. | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].feedback.generic` | Not quite. Row 2 becomes row 2 minus $\tfrac48$ times row 1, and the second pivot is its new second entry. | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].feedback.byKey.multiplier-one` | That subtracts row 1 as it stands, a multiplier of 1. The multiplier is $4/8 = \tfrac12$, so the pivot is $7 - \tfrac12 \times 4 = 5$. | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].feedback.byKey.multiplier-two` | That uses the entry 4 as the multiplier. The multiplier is $4/8 = \tfrac12$, so the pivot is $7 - \tfrac12 \times 4 = 5$. | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[0].explain.text` | Row 2 minus $\tfrac12$ of row 1 leaves $(0, 5, 1)$. So the second pivot is 5, and $8 \times 5 = 40$ is the corner determinant. | correct | 7 - (4/8)4 = 5. |
| `items[1].parts[1].question` | Using the second pivot 5 from part 1, finish the elimination of $\mathbf{K}$. The third pivot has the form $c - d$. Find $d$. Give a decimal. | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].widget.answer` | KEY 2.2 | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].widget.wrong[one-step]` | SLIP 2 | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].widget.wrong[big-multiplier]` | SLIP 3 | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].widget.wrong[added]` | SLIP 1.8 | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].feedback.correct` | Row 3 minus $\tfrac12$ of row 1 is $(0, 1, c - 2)$. Then row 3 minus $\tfrac15 = 0.2$ of row 2, $(0, 5, 1)$, leaves $c - 2 - 0.2 = c - 2.2$. | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].feedback.generic` | Not quite. Clear row 3's first entry with row 1, then its second entry with row 2. What is left in the third place is $c - d$. | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].feedback.byKey.one-step` | That stops after the first step, which leaves $c - 2$. The second step has multiplier $1/5 = 0.2$ and takes off $0.2 \times 1 = 0.2$ more. | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].feedback.byKey.big-multiplier` | That uses 1 as the second multiplier. It is $1/5 = 0.2$, the entry divided by the pivot 5, so the second step takes off $0.2 \times 1 = 0.2$. | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].feedback.byKey.added` | That adds the second step instead of subtracting it. The pivot is $c - 2 - 0.2 = c - 2.2$. | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[1].explain.text` | The pivots are 8, 5 and $c - 2.2$, so $\det\mathbf{K} = 40(c - 2.2) = 40c - 88$. All three are positive exactly when $c > 2.2$. | correct | Third pivot c - 2 - 0.2. |
| `items[1].parts[2].question` | The pivots are positive exactly when $c > 2.2$, the value of $d$ from part 2. Put $c = 2.2$ in $\mathbf{K}$. Its third pivot is then 0, so some $\mat… | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].widget.answer` | KEY (-0.4, -0.2, 1) | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].widget.accept` | accepted forms: (-0.4,-0.2,1); [-0.4, -0.2, 1]; (-\frac{2}{5}, -\frac{1}{5}, 1); (-2/5, -1/5, 1); \frac{1}{5}(-2, -1, 5); 0.2(-2, -1, 5) | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].widget.wrong[sign]` | SLIP (0.4, 0.2, 1) | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].widget.wrong[swapped]` | SLIP (-0.2, -0.4, 1) | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].widget.wrong[no-b]` | SLIP (-0.5, -0.2, 1) | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].feedback.correct` | The pivot rows give $5b + 1 = 0$, so $b = -0.2$, and then $8a + 4b + 4 = 0$ gives $a = -0.4$. Row 3 checks: $-1.6 - 0.6 + 2.2 = 0$. | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].feedback.generic` | Not quite. Back-substitute from the pivot rows: $5b + 1 = 0$ first, then $8a + 4b + 4 = 0$. | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].feedback.byKey.sign` | Check the signs. $5b + 1 = 0$ gives $b = -0.2$, and $8a + 4b + 4 = 0$ gives $a = -0.4$. | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].feedback.byKey.swapped` | That has $a$ and $b$ swapped. $b$ comes first, from $5b + 1 = 0$: $b = -0.2$. Then $a = -0.4$. | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].feedback.byKey.no-b` | That leaves $4b$ out of row 1. The row is $8a + 4b + 4 = 0$, and with $b = -0.2$ it gives $a = -0.4$. | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[2].explain.text` | Rows 1 and 2 give $a = -0.4$ and $b = -0.2$, and row 3 checks. So at $c = 2.2$ the mix $z_C - 0.4z_A - 0.2z_B$ has variance 0: gauge C adds nothing n… | correct | Back-substitution: b = -0.2, a = -0.4; K w = 0 at c = 2.2 by numpy. |
| `items[1].parts[3].question` | At the planned $c = 2.5$, the mix $z_C - 0.4z_A - 0.2z_B$, which is $\mathbf{w} = (-0.4, -0.2, 1)$ from part 3, removes what A and B predict of C. Fi… | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].widget.answer` | KEY 0.3 | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].widget.wrong[c-only]` | SLIP 2.5 | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].widget.wrong[sign]` | SLIP 9.1 | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].widget.wrong[boundary]` | SLIP 2.2 | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].feedback.correct` | $\mathbf{K}\mathbf{w} = (-3.2 - 0.8 + 4,\ -1.6 - 1.4 + 3,\ -1.6 - 0.6 + 2.5) = (0, 0, 0.3)$. So $\mathbf{w}^T\mathbf{K}\mathbf{w} = 0.3$. | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].feedback.generic` | Not quite. Find $\mathbf{K}\mathbf{w}$ with $c = 2.5$, then dot it with $\mathbf{w}$. | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].feedback.byKey.c-only` | That is the variance of gauge C alone, $c = 2.5$. The mix subtracts what A and B predict, which lowers it. | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].feedback.byKey.sign` | That uses $(0.4, 0.2, 1)$, which adds the A and B terms instead of subtracting them. Use $\mathbf{w} = (-0.4, -0.2, 1)$. | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].feedback.byKey.boundary` | That is the value of $c$ where the variance reaches 0, from part 2. At $c = 2.5$ the mix keeps $2.5 - 2.2 = 0.3$. | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[3].explain.text` | Rows 1 and 2 of $\mathbf{K}\mathbf{w}$ still vanish, and only the corner entry rises from 2.2 to 2.5. So $\mathbf{w}^T\mathbf{K}\mathbf{w} = c - 2.2 … | correct | K w = (0, 0, 0.3) at c = 2.5; w is the regression residual of C on A, B (concepts-r2 script). |
| `items[1].parts[4].question` | Gauge C has variance 2.5 at the planned $c$, and the mix in part 4 leaves 0.3 of it unexplained. Using those two values, what fraction of C's varianc… | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].widget.answer` | KEY 0.88 | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].widget.wrong[unexplained]` | SLIP 0.12 | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].widget.wrong[not-scaled]` | SLIP 0.7 | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].feedback.correct` | The unexplained share is $0.3/2.5 = 0.12$, so A and B explain $1 - 0.12 = 0.88$. | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].feedback.generic` | Not quite. Divide the unexplained variance by the total variance of C, then take that from 1. | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].feedback.byKey.unexplained` | That is the share A and B leave unexplained, $0.3/2.5$. The explained share is $1 - 0.12 = 0.88$. | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].feedback.byKey.not-scaled` | That takes 0.3 from 1 without dividing by C's variance, 2.5. The unexplained share is $0.3/2.5 = 0.12$. | correct | 1 - 0.3/2.5 = 0.88. |
| `items[1].parts[4].explain.text` | A and B explain $2.5 - 0.3 = 2.2$ of C's 2.5, which is 0.88. This is $2.2/c$, so a larger $c$ leaves more of C unexplained. | correct | 1 - 0.3/2.5 = 0.88. |
| `items[2].prose` | Three thermometers sit in one tank. Their reading errors share a common part, so their covariance matrix is $\mathbf{S} = \begin{pmatrix} 3 & 1 & 1 \… | correct | Row sums 5. |
| `items[2].parts[0].question` | $(1, 1, 1)$ is an eigenvector of $\mathbf{S}$. What is its eigenvalue? Give a whole number. | correct | Row sums 5. |
| `items[2].parts[0].widget.answer` | KEY 5 | correct | Row sums 5. |
| `items[2].parts[0].widget.wrong[diagonal]` | SLIP 3 | correct | Row sums 5. |
| `items[2].parts[0].widget.wrong[all-entries]` | SLIP 15 | correct | Row sums 5. |
| `items[2].parts[0].feedback.correct` | Each row of $\mathbf{S}$ adds to $3 + 1 + 1 = 5$, so $\mathbf{S}(1, 1, 1) = (5, 5, 5) = 5(1, 1, 1)$. | correct | Row sums 5. |
| `items[2].parts[0].feedback.generic` | Not quite. Multiply out $\mathbf{S}(1, 1, 1)$. | correct | Row sums 5. |
| `items[2].parts[0].feedback.byKey.diagonal` | That is a diagonal entry. $\mathbf{S}(1, 1, 1) = (5, 5, 5)$, so the factor is 5. | correct | Row sums 5. |
| `items[2].parts[0].feedback.byKey.all-entries` | That adds all of $\mathbf{S}(1, 1, 1) = (5, 5, 5)$. The eigenvalue is the factor on each entry, 5. | correct | Row sums 5. |
| `items[2].parts[0].explain.text` | $\mathbf{S}$ times $(1, 1, 1)$ adds each row. Every row adds to 5, so the eigenvalue is 5. | correct | Row sums 5. |
| `items[2].parts[1].question` | Find $\mathbf{S}(1, -1, 0)$. Using $(1, 1, 1)$ from part 1, note that $(1, -1, 0)$ is perpendicular to it. What is the eigenvalue of $(1, -1, 0)$? Gi… | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].widget.answer` | KEY 2 | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].widget.wrong[added]` | SLIP 4 | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].widget.wrong[sign]` | SLIP -2 | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].feedback.correct` | $\mathbf{S}(1, -1, 0) = (3 - 1, 1 - 3, 1 - 1) = (2, -2, 0) = 2(1, -1, 0)$. The eigenvalue is 2. | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].feedback.generic` | Not quite. Multiply out $\mathbf{S}(1, -1, 0)$ and compare it with $(1, -1, 0)$. | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].feedback.byKey.added` | That adds the diagonal and off-diagonal entries. $\mathbf{S}(1, -1, 0) = (3 - 1, 1 - 3, 0) = (2, -2, 0)$. | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].feedback.byKey.sign` | That reads the second entry of $(2, -2, 0)$. The factor on $(1, -1, 0)$ is $+2$. | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[1].explain.text` | Any vector whose entries add to 0 gives $\mathbf{S}\mathbf{x} = 3\mathbf{x} - \mathbf{x} = 2\mathbf{x}$. So $(1, -1, 0)$ has eigenvalue 2. | correct | S(1,-1,0) = (2,-2,0). |
| `items[2].parts[2].question` | The eigenvalues of $\mathbf{S}$ add to its trace. Using 5 from part 1 and 2 from part 2, what is the third eigenvalue? Give a whole number. | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].widget.answer` | KEY 2 | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].widget.wrong[no-second]` | SLIP 4 | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].widget.wrong[no-first]` | SLIP 7 | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].feedback.correct` | The trace is $3 + 3 + 3 = 9$, so the third eigenvalue is $9 - 5 - 2 = 2$. | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].feedback.generic` | Not quite. Subtract both eigenvalues you have from the trace, 9. | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].feedback.byKey.no-second` | That takes off only the 5. The trace 9 is the sum of all three eigenvalues: $9 - 5 - 2 = 2$. | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].feedback.byKey.no-first` | That takes off only the 2. The trace is $5 + 2 + \lambda_3 = 9$, so $\lambda_3 = 2$. | correct | Trace 9 - 5 - 2. |
| `items[2].parts[2].explain.text` | $9 - 5 - 2 = 2$, so 2 is repeated. $\mathbf{S}$ is symmetric, so every vector perpendicular to $(1, 1, 1)$ is an eigenvector with eigenvalue 2. | correct | Trace 9 - 5 - 2. |
| `items[2].parts[3].question` | The lab averages the three readings: $\mathbf{w} = \tfrac13(1, 1, 1)$. Using eigenvalue 5 for $(1, 1, 1)$ from part 1, find $\mathbf{w}^T\mathbf{S}\m… | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].widget.answer` | KEY 1.667 | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].widget.wrong[no-length]` | SLIP 5 | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].widget.wrong[ninth]` | SLIP 0.556 | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].feedback.correct` | $\mathbf{S}\mathbf{w} = 5\mathbf{w}$, so $\mathbf{w}^T\mathbf{S}\mathbf{w} = 5\|\mathbf{w}\|^2 = 5 \times \tfrac13 = \tfrac53 = 1.667$. | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].feedback.generic` | Not quite. $\mathbf{w}$ is an eigenvector, so $\mathbf{w}^T\mathbf{S}\mathbf{w} = 5\,\mathbf{w}^T\mathbf{w}$. | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].feedback.byKey.no-length` | That leaves out $\|\mathbf{w}\|^2$. Along an eigenvector $\mathbf{w}^T\mathbf{S}\mathbf{w} = 5\|\mathbf{w}\|^2$, and $\|\mathbf{w}\|^2 = \tfrac13$. | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].feedback.byKey.ninth` | That uses $\|\mathbf{w}\|^2 = \tfrac19$. It is $3 \times \tfrac19 = \tfrac13$, so the variance is $\tfrac53$. | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[3].explain.text` | $\mathbf{w}^T\mathbf{w} = 3 \times \tfrac19 = \tfrac13$, so the variance is $\tfrac53 = 1.667$. That is less than 3, the variance of one thermometer. | correct | 5 \|w\|^2 = 5/3. |
| `items[2].parts[4].question` | A technician weights the readings by $\mathbf{w} = (0.6, 0.25, 0.15)$ instead. Write $\mathbf{w} = \tfrac13(1, 1, 1) + \mathbf{d}$, where $\mathbf{d}… | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].widget.answer` | KEY 1.89 | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].widget.wrong[no-eigenvalue]` | SLIP 1.78 | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].widget.wrong[d-only]` | SLIP 0.22 | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].widget.wrong[no-cov]` | SLIP 1.335 | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].feedback.correct` | $\mathbf{d} = (\tfrac{4}{15}, -\tfrac{1}{12}, -\tfrac{11}{60})$, with $\|\mathbf{d}\|^2 = \tfrac{67}{600} = 0.1117$. So $\mathbf{w}^T\mathbf{S}\mathb… | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].feedback.generic` | Not quite. The two parts are perpendicular eigenvectors, so $\mathbf{w}^T\mathbf{S}\mathbf{w} = \tfrac53 + 2\|\mathbf{d}\|^2$. | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].feedback.byKey.no-eigenvalue` | That adds $\|\mathbf{d}\|^2$ without its eigenvalue. The $\mathbf{d}$ part adds $2\|\mathbf{d}\|^2 = 2 \times 0.1117 = 0.223$. | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].feedback.byKey.d-only` | That is the $\mathbf{d}$ part alone. Add the $\tfrac53$ from the average part. | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].feedback.byKey.no-cov` | That uses only the diagonal of $\mathbf{S}$. The off-diagonal 1s add $2(0.15 + 0.09 + 0.0375) = 0.555$. | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |
| `items[2].parts[4].explain.text` | The cross term vanishes, since $\mathbf{S}\mathbf{d} = 2\mathbf{d}$ is perpendicular to $(1, 1, 1)$. Directly: $3(0.445) + 2(0.2775) = 1.89$. Any wei… | correct | 5/3 + 2 \|d\|^2 with \|d\|^2 = 67/600: 1.89. |

## l9-rotate-stretch-rotate.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | Any matrix sends the unit circle to an ellipse; the semi-axes have lengths $\sigma_1 \ge \sigma_2$, the singular values. | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `summary.ideas[1]` | $\mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$: turn by $\mathbf{V}^T$, stretch by $\boldsymbol{\Sigma}$, turn by $\mathbf{U}$, so $\mathbf… | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `summary.ideas[2]` | $\sigma_i = \sqrt{\lambda_i}$ for the eigenvalues of $\mathbf{A}^T\mathbf{A}$; every matrix has an SVD, square or not. | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `summary.formula` | \mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T, \quad \mathbf{A}\mathbf{v}_i = \sigma_i\mathbf{u}_i, \quad \sigma_i = \sqrt{\lambda_i(\mathbf… | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `summary.trap` | Eigenvalues are not singular values: a shear has eigenvalues 1 and 1 but stretches by 1.618. | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `objectives[0]` | Interpret $\mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$ geometrically. | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `objectives[1]` | Find singular values from the eigenvalues of $\mathbf{A}^T\mathbf{A}$. | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `objectives[2]` | Tell singular values apart from eigenvalues. | correct | Strang 7.1 to 7.2: A = U Sigma V^T, A v_i = sigma_i u_i, sigma_i^2 eigenvalues of A^T A; Golub and Van Loan 2.4. |
| `screens[0].title` | Stretch the circle | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].prose` | The matrix $\mathbf{A} = \begin{pmatrix} 2 & 0 \\ 3 & 2 \end{pmatrix}$ sends each point $\mathbf{x}$ on the unit circle to $\mathbf{A}\mathbf{x}$. Dr… | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].question` | What is the largest length $\|\mathbf{A}\mathbf{x}\|$ you can reach? | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].widget.answer` | KEY 4 | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].widget.accept` | 4, reached at $\mathbf{x} = (0.89, 0.45)$. Answers from 3.97 to 4.03 are accepted. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].widget.wrong[start]` | SLIP 3.61 | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].widget.wrong[eigen]` | SLIP 2 | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].hints[0]` | hint (nudge): Try directions between the two axes, not only the axes themselves. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].hints[1]` | hint (point): The arrow $\mathbf{A}\mathbf{x}$ is longest when it points at the far end of the tilted ellipse. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].hints[2]` | hint (step): Drag $\mathbf{x}$ to about 27° above the positive $x$-axis and read the caption. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].feedback.correct` | The longest image has length 4. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].feedback.generic` | Not quite right. Keep dragging and read the largest value the caption shows. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].feedback.byKey.start` | 3.61 is the length at the starting point, $\mathbf{x} = (1, 0)$. Drag further round: a direction between the axes does better. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].feedback.byKey.eigen` | 2 is an eigenvalue of $\mathbf{A}$, but no direction you drag stops at 2 as the longest. Drag and read the caption. | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[0].explain.text` | You found the longest image, length 4, at $\mathbf{x} = (0.89, 0.45)$, about 27° above the axis. Every point of the circle lands on the tilted ellips… | correct | A = (2 0; 3 2): A^T A = (13 6; 6 4), eigenvalues 16, 1; sigma1 = 4 at v1 = (2,1)/sqrt 5; numpy svd in concepts-r2 script. |
| `screens[1].prose` | That longest stretch, 4, is the first **singular value** of $\mathbf{A}$, written $\sigma_1$. The direction that reaches it is $\mathbf{v}_1 = (0.89,… | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].question` | What is the smallest length $\|\mathbf{A}\mathbf{x}\|$ you can reach? | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].widget.answer` | KEY 1 | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].widget.accept` | 1, reached at $\mathbf{x} = (-0.45, 0.89)$. Answers from 0.97 to 1.03 are accepted. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].widget.wrong[eigen]` | SLIP 2 | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].widget.wrong[zero]` | SLIP 0 | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].hints[0]` | hint (nudge): The shortest image points at the nearest part of the ellipse. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].hints[1]` | hint (point): Try the direction at right angles to $\mathbf{v}_1$. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].hints[2]` | hint (step): Drag $\mathbf{x}$ to about 117°, up and to the left, and read the caption. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].feedback.correct` | The shortest image has length 1. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].feedback.generic` | Not quite right. Drag until the caption shows its smallest value. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].feedback.byKey.eigen` | 2 is an eigenvalue of $\mathbf{A}$. One direction is squeezed below that: drag and read the caption. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].feedback.byKey.zero` | No point of the circle is sent to the origin: $\mathbf{A}$ is invertible. Read the smallest length the caption shows. | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[1].explain.text` | You found length 1 at $\mathbf{x} = (-0.45, 0.89)$, at right angles to $\mathbf{v}_1$. So $\sigma_2 = 1$ and that direction is $\mathbf{v}_2$. The el… | correct | sigma2 = 1 at v2 = (-1,2)/sqrt 5. |
| `screens[2].title` | Three moves | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].prose` | $\mathbf{A}$ can be done as three simple moves in turn. Slide the stage from 0 to 3. Watch the circle and the two directions $\mathbf{v}_1$ and $\mat… | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].question` | Which stage changes the shape of the circle? | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].widget.options[one].text` | option Stage 1 | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].widget.options[one].why` | During stage 1 the circle only turns. It is still a circle, and only the arrows move. | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].widget.options[two].text` | KEY Stage 2 | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].widget.options[three].text` | option Stage 3 | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].widget.options[three].why` | Stage 3 turns the ellipse but keeps its shape. Slide back to stage 2 to see where the shape changes. | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].widget.options[all].text` | option All three stages | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].widget.options[all].why` | Slide through stages 1 and 3 again. A turn moves the arrows but leaves the shape alone. | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].feedback.correct` | Only the stretch changes the shape. | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].feedback.generic` | Not quite right. Slide one stage at a time and watch the outline, not the arrows. | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[2].explain.text` | Stage 1 turns the plane so $\mathbf{v}_1$ and $\mathbf{v}_2$ lie on the axes. Stage 2 stretches along the axes, by 4 and by 1, and only this changes … | correct | V^T is a turn by -26.6 degrees, Sigma = diag(4,1), U a turn by +63.4 degrees. |
| `screens[3].prose` | Each stage is a matrix. Stage 1 is a rotation $\mathbf{V}^T$, stage 2 a stretch $\boldsymbol{\Sigma}$ along the axes, stage 3 a rotation $\mathbf{U}$… | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].question` | Where is $\mathbf{v}_1$ at the end of stage 1? | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].widget.options[e1].text` | KEY At $(1, 0)$, on the $x$-axis | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].widget.options[e2].text` | option At $(0, 1)$, on the $y$-axis | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].widget.options[e2].why` | That is where $\mathbf{v}_2$ goes. $\mathbf{v}_1$ is the long direction, so it goes to the axis that stage 2 stretches by 4. | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].widget.options[same].text` | option Where it started | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].widget.options[same].why` | Stage 1 turns every vector by −27°, so $\mathbf{v}_1$ moves. Look at the arrow at stage 1. | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].widget.options[four].text` | option At $(4, 0)$ | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].widget.options[four].why` | That is after stage 2 as well. A rotation keeps lengths, so after stage 1 the arrow still has length 1. | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].hints[0]` | hint (nudge): A rotation keeps lengths. How long is the arrow after stage 1? | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].hints[1]` | hint (point): Look at the arrow for $\mathbf{v}_1$ when the slider reads 1. | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].hints[2]` | hint (step): $\mathbf{V}^T$ turns $\mathbf{v}_1$ by −27°, from 27° down to 0°. It lands on the positive $x$-axis with length 1. | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].feedback.correct` | $\mathbf{V}^T$ turns $\mathbf{v}_1$ onto the $x$-axis. | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].feedback.generic` | Not quite right. Read the arrow at the end of stage 1, and remember a turn keeps lengths. | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[3].explain.text` | $\mathbf{V}^T$ turns $\mathbf{v}_1$ onto $(1, 0)$. Then $\boldsymbol{\Sigma}$ makes it $(4, 0)$, and $\mathbf{U}$ turns it to $4\mathbf{u}_1$. So $\m… | correct | det A = det U det V sigma1 sigma2: a negative determinant needs one reflection; Monte Carlo in concepts-r2 script "l9 s3". |
| `screens[4].title` | Stretches without dragging | correct | Column dot products: 13, 6, 4. |
| `screens[4].prose` | To compute the stretches, square them: $\|\mathbf{A}\mathbf{x}\|^2 = (\mathbf{A}\mathbf{x})^T(\mathbf{A}\mathbf{x}) = \mathbf{x}^T\mathbf{A}^T\mathbf… | correct | Column dot products: 13, 6, 4. |
| `screens[4].question` | Fill in $\mathbf{A}^T\mathbf{A}$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].widget.rows[0][1]` | KEY cell Row 1 = 13 | correct | Column dot products: 13, 6, 4. |
| `screens[4].widget.rows[0][2]` | KEY cell Row 1 = 6 | correct | Column dot products: 13, 6, 4. |
| `screens[4].widget.rows[1][1]` | KEY cell Row 2 = 6 | correct | Column dot products: 13, 6, 4. |
| `screens[4].widget.rows[1][2]` | KEY cell Row 2 = 4 | correct | Column dot products: 13, 6, 4. |
| `screens[4].hints[0]` | hint (nudge): Entry $(i, j)$ of $\mathbf{A}^T\mathbf{A}$ is column $i$ of $\mathbf{A}$ dotted with column $j$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].hints[1]` | hint (point): The columns of $\mathbf{A}$ are $(2, 3)$ and $(0, 2)$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].hints[2]` | hint (step): $(2,3)\cdot(2,3) = 13$, $(2,3)\cdot(0,2) = 6$ and $(0,2)\cdot(0,2) = 4$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].feedback.correct` | $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 13 & 6 \\ 6 & 4 \end{pmatrix}$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].feedback.generic` | Not quite right. Dot each column of $\mathbf{A}$ with each column. | correct | Column dot products: 13, 6, 4. |
| `screens[4].feedback.byKey.r0c1` | Row 1, column 1 is $(2,3)\cdot(2,3) = 4 + 9$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].feedback.byKey.r0c2` | Row 1, column 2 is $(2,3)\cdot(0,2) = 0 + 6$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].feedback.byKey.r1c1` | The matrix is symmetric, so row 2, column 1 matches row 1, column 2. | correct | Column dot products: 13, 6, 4. |
| `screens[4].feedback.byKey.r1c2` | Row 2, column 2 is $(0,2)\cdot(0,2) = 0 + 4$. | correct | Column dot products: 13, 6, 4. |
| `screens[4].explain.text` | Each entry is a dot product of two columns of $\mathbf{A}$. The result is symmetric, so its eigenvectors are perpendicular. Those eigenvectors will b… | correct | Column dot products: 13, 6, 4. |
| `screens[5].prose` | $\mathbf{A}^T\mathbf{A}$ has eigenvalues 16 and 1. Its eigenvectors are $(0.89, 0.45)$ and $(-0.45, 0.89)$: exactly the directions $\mathbf{v}_1$ and… | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].question` | What are the singular values $\sigma_1$ and $\sigma_2$ of $\mathbf{A}$? | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].widget.options[roots].text` | KEY 4 and 1 | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].widget.options[squares].text` | option 16 and 1 | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].widget.options[squares].why` | You took the eigenvalues of $\mathbf{A}^T\mathbf{A}$. They are squared lengths, since $\|\mathbf{A}\mathbf{x}\|^2 = \mathbf{x}^T\mathbf{A}^T\mathbf{A… | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].widget.options[eig].text` | option 2 and 2 | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].widget.options[eig].why` | Those are the eigenvalues of $\mathbf{A}$ itself, read off its diagonal. Singular values come from $\mathbf{A}^T\mathbf{A}$. | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].widget.options[diag].text` | option 13 and 4 | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].widget.options[diag].why` | You read the diagonal of $\mathbf{A}^T\mathbf{A}$. Its eigenvalues are 16 and 1, not its diagonal entries. | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].hints[0]` | hint (nudge): Put $\mathbf{x} = \mathbf{v}_1$ into $\|\mathbf{A}\mathbf{x}\|^2 = \mathbf{x}^T\mathbf{A}^T\mathbf{A}\mathbf{x}$. | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].hints[1]` | hint (point): $\mathbf{A}^T\mathbf{A}\mathbf{v}_1 = 16\mathbf{v}_1$ and $\mathbf{v}_1^T\mathbf{v}_1 = 1$. | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].hints[2]` | hint (step): $\|\mathbf{A}\mathbf{v}_1\|^2 = 16$, so $\|\mathbf{A}\mathbf{v}_1\| = 4$. Likewise $\|\mathbf{A}\mathbf{v}_2\| = 1$. | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].feedback.correct` | $\sigma_i = \sqrt{\lambda_i}$: $\sqrt{16} = 4$ and $\sqrt{1} = 1$. | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].feedback.generic` | Not quite right. The eigenvalues of $\mathbf{A}^T\mathbf{A}$ are squared stretches. | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[5].explain.text` | $\|\mathbf{A}\mathbf{v}_1\|^2 = \mathbf{v}_1^T(16\mathbf{v}_1) = 16$, so $\sigma_1 = 4$, the length you dragged to. Likewise $\sigma_2 = \sqrt{1} = 1… | correct | sigma_i = sqrt(lambda_i(A^T A)): 4 and 1. |
| `screens[6].title` | Not square | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].prose` | $\mathbf{B}$ sends 3-d vectors to the plane, so it has no eigenvalues at all. It still has singular values. $\mathbf{B}\mathbf{B}^T$ has eigenvalues … | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].question` | What is the largest singular value $\sigma_1$ of $\mathbf{B}$? | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].widget.answer` | KEY 1.732 | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].widget.accept` | $\sqrt{3} \approx 1.732$, between 1.727 and 1.737 | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].widget.wrong[noroot]` | SLIP 3 | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].widget.wrong[zero]` | SLIP 0 | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].widget.wrong[two]` | SLIP 2 | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].hints[0]` | hint (nudge): Singular values are square roots of eigenvalues, as before. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].hints[1]` | hint (point): The largest eigenvalue on offer is 3. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].hints[2]` | hint (step): $\sigma_1 = \sqrt{3} \approx 1.732$, and $\sigma_2 = \sqrt{1} = 1$. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].feedback.correct` | $\sigma_1 = \sqrt{3} \approx 1.732$. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].feedback.generic` | Not quite right. Take the square root of the largest eigenvalue. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].feedback.byKey.noroot` | 3 is the eigenvalue, a squared stretch. Take its square root. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].feedback.byKey.zero` | 0 is the extra eigenvalue of the 3 by 3 matrix $\mathbf{B}^T\mathbf{B}$: a direction $\mathbf{B}$ sends to zero. Ask for the largest instead. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].feedback.byKey.two` | 2 is a diagonal entry of $\mathbf{B}\mathbf{B}^T$, not an eigenvalue. Use the eigenvalue 3. | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[6].explain.text` | $\sigma_1 = \sqrt3$ and $\sigma_2 = 1$. The two products share their non-zero eigenvalues: if $\mathbf{B}^T\mathbf{B}\mathbf{v} = \lambda\mathbf{v}$ … | correct | B B^T = (2 1; 1 2): 3, 1; B^T B has 3, 1, 0; shared non-zero eigenvalues (Strang 7.1 to 7.2). |
| `screens[7].title` | Eigenvalues are not stretches | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].prose` | The shear $\mathbf{S} = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ has eigenvalues 1 and 1. A colleague concludes it stretches nothing. | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].question` | What is the largest singular value of $\mathbf{S}$? | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].widget.options[one].text` | option 1 | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].widget.options[one].why` | You used the eigenvalues of $\mathbf{S}$. They describe only the direction $(1, 0)$, which keeps its line. The ellipse reaches well past the circle e… | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].widget.options[phi].text` | KEY 1.618 | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].widget.options[noroot].text` | option 2.618 | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].widget.options[noroot].why` | 2.618 is an eigenvalue of $\mathbf{S}^T\mathbf{S}$, a squared stretch. Take its square root. | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].widget.options[two].text` | option 2 | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].widget.options[two].why` | You added the entries of a row. The stretch comes from the eigenvalues of $\mathbf{S}^T\mathbf{S}$. | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].hints[0]` | hint (nudge): Is the dashed circle the same size as the ellipse? | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].hints[1]` | hint (point): Singular values are square roots of the eigenvalues of $\mathbf{S}^T\mathbf{S}$. | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].hints[2]` | hint (step): $\mathbf{S}^T\mathbf{S} = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ has eigenvalues 2.618 and 0.382. Take square roots: 1.618 and 0.… | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].feedback.correct` | $\sigma_1 = \sqrt{2.618} = 1.618$. | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].feedback.generic` | Not quite right. Take square roots of the eigenvalues of $\mathbf{S}^T\mathbf{S}$. | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].feedback.byKey.one` | You used the eigenvalues of $\mathbf{S}$. They only say $(1, 0)$ keeps its line and its length. Other directions stretch by up to 1.618. | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[7].explain.text` | The ellipse reaches 1.618 from the centre in direction $\mathbf{S}\mathbf{v}_1$, with $\mathbf{v}_1 = (0.53, 0.85)$. Eigenvalues describe directions … | correct | S^T S = (1 1; 1 2): eigenvalues 2.618, 0.382; sigma 1.618, 0.618; v1 = (0.53, 0.85). |
| `screens[8].prose` | You found input directions with $\mathbf{A}\mathbf{v}_i = \sigma_i\mathbf{u}_i$. Together they give the **singular value decomposition** $$\mathbf{A}… | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].question` | Which line is the SVD of $\mathbf{A}$? | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].widget.options[right].text` | KEY $\mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$ | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].widget.options[noT].text` | option $\mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}$ | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].widget.options[noT].why` | You dropped the transpose. The rows of $\mathbf{V}^T$ are the $\mathbf{v}_i$, so $\mathbf{V}^T\mathbf{v}_1 = (1, 0)$ puts $\mathbf{v}_1$ on the axis. | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].widget.options[swap].text` | option $\mathbf{A} = \mathbf{V}\boldsymbol{\Sigma}\mathbf{U}^T$ | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].widget.options[swap].why` | You swapped the roles. $\mathbf{V}$ holds the input directions and acts first; $\mathbf{U}$ holds the output directions. | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].widget.options[inv].text` | option $\mathbf{A} = \mathbf{U}^T\boldsymbol{\Sigma}\mathbf{V}$ | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].widget.options[inv].why` | $\mathbf{U}^T$ would turn the axes away from the ellipse. The last turn must carry the axes onto $\mathbf{u}_1$ and $\mathbf{u}_2$. | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].feedback.correct` | Turn, stretch, turn: the matrix next to $\mathbf{x}$ acts first. | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].feedback.generic` | Not quite right. Read the product from right to left: turn, stretch, turn. | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].feedback.byKey.noT` | You dropped the transpose. $\mathbf{V}^T$, not $\mathbf{V}$, turns $\mathbf{v}_1$ onto the axis. | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[8].explain.text` | Read right to left: $\mathbf{V}^T$ turns $\mathbf{v}_i$ onto the axes, $\boldsymbol{\Sigma}$ stretches by $\sigma_i$, $\mathbf{U}$ turns the axes ont… | correct | Strang 7.1 to 7.2; the printed U, Sigma, V^T multiply back to A (concepts-r2 script "l9 s8"). |
| `screens[9].prose` | Now show the factorisation follows from $\mathbf{A}\mathbf{v}_i = \sigma_i\mathbf{u}_i$. Let $\mathbf{V}$ have columns $\mathbf{v}_1, \mathbf{v}_2$ a… | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].question` | Put the lines of the derivation in order. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].widget.answer` | KEY ['each', 'stack', 'mult', 'done'] | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].widget.lines[each]` | step 1: $\mathbf{A}\mathbf{v}_1 = \sigma_1\mathbf{u}_1$ and $\mathbf{A}\mathbf{v}_2 = \sigma_2\mathbf{u}_2$: what the stages do to each direction | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].widget.lines[stack]` | step 2: $\mathbf{A}\mathbf{V} = \mathbf{U}\boldsymbol{\Sigma}$: put the two equations side by side as columns | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].widget.lines[mult]` | step 3: $\mathbf{A}\mathbf{V}\mathbf{V}^T = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$: multiply both sides on the right by $\mathbf{V}^T$ | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].widget.lines[done]` | step 4: $\mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$: the columns of $\mathbf{V}$ are orthonormal, so $\mathbf{V}\mathbf{V}^T = \mathbf{I… | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].hints[0]` | hint (nudge): Start from the fact about single directions. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].hints[1]` | hint (point): Column $i$ of $\mathbf{U}\boldsymbol{\Sigma}$ is $\sigma_i\mathbf{u}_i$. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].hints[2]` | hint (step): Stack the two equations into $\mathbf{A}\mathbf{V} = \mathbf{U}\boldsymbol{\Sigma}$, then undo $\mathbf{V}$ with $\mathbf{V}^T$. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].feedback.correct` | Each line follows from the one before. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].feedback.generic` | Not quite right. Begin with single directions, then stack, then remove $\mathbf{V}$. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].feedback.byKey.done` | $\mathbf{V}\mathbf{V}^T = \mathbf{I}$ can only be used once $\mathbf{V}\mathbf{V}^T$ appears. Multiply by $\mathbf{V}^T$ first. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].feedback.byKey.mult` | You need $\mathbf{A}\mathbf{V} = \mathbf{U}\boldsymbol{\Sigma}$ before you can multiply it by $\mathbf{V}^T$. | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[9].explain.text` | Stacking turns two vector equations into one matrix equation. Multiplying by $\mathbf{V}^T$ and using $\mathbf{V}\mathbf{V}^T = \mathbf{I}$ isolates … | correct | A V = U Sigma, then V V^T = I for square orthogonal V. |
| `screens[10].title` | When the SVD is nothing new | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].prose` | $\mathbf{S} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ is symmetric positive definite, so $\mathbf{S} = \mathbf{Q}\boldsymbol{\Lambda}\mathbf{Q}… | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].question` | What is the SVD of $\mathbf{S}$? | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].widget.options[same].text` | KEY $\mathbf{U} = \mathbf{V} = \mathbf{Q}$ and $\boldsymbol{\Sigma} = \boldsymbol{\Lambda}$ | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].widget.options[roots].text` | option $\mathbf{U} = \mathbf{V} = \mathbf{Q}$ and $\boldsymbol{\Sigma} = \sqrt{\boldsymbol{\Lambda}}$ | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].widget.options[roots].why` | You took square roots of the eigenvalues of $\mathbf{S}$. The roots come from $\mathbf{S}^T\mathbf{S} = \mathbf{S}^2$, whose eigenvalues are 9 and 1.… | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].widget.options[ident].text` | option $\mathbf{U} = \mathbf{Q}$, $\mathbf{V} = \mathbf{I}$ and $\boldsymbol{\Sigma} = \boldsymbol{\Lambda}$ | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].widget.options[ident].why` | With $\mathbf{V} = \mathbf{I}$ the stretch would act along the plain axes. Here the stretch acts along the eigenvectors, so $\mathbf{V} = \mathbf{Q}$… | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].widget.options[none].text` | option It has no SVD; it already has an eigendecomposition | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].widget.options[none].why` | Every matrix has an SVD. For this one it simply coincides with the eigendecomposition. | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].hints[0]` | hint (nudge): Which directions does $\mathbf{S}$ stretch most and least? | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].hints[1]` | hint (point): The ellipse's axes lie along the eigenvectors. | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].hints[2]` | hint (step): $\mathbf{S}$ turns nothing: it stretches along $\mathbf{q}_1$ by 3 and along $\mathbf{q}_2$ by 1. So $\mathbf{V} = \mathbf{U} = \mathbf{… | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].feedback.correct` | For a symmetric positive definite matrix the two decompositions agree. | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].feedback.generic` | Not quite right. Check which directions are stretched and by how much. | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[10].explain.text` | The ellipse's axes are the eigenvectors, with lengths 3 and 1. So $\mathbf{v}_i = \mathbf{u}_i = \mathbf{q}_i$ and $\sigma_i = \lambda_i$. With a neg… | correct | Symmetric positive definite: SVD equals the eigendecomposition; (1 2; 2 1) has singular values 3, 1. |
| `screens[11].title` | The biggest combined move | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].prose` | Two desks face a rates shock $r$ and an equity shock $q$, in standard deviations. Desk 1 makes $2r + 2q$ and desk 2 makes $-r + q$, in £k. A risk man… | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].question` | What is the largest length of the P&L vector, in £k? | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].widget.answer` | KEY 2.83 | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].widget.accept` | $2\sqrt2 \approx 2.83$, from 2.82 to 2.84 | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].widget.wrong[both]` | SLIP 4 | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].widget.wrong[onefactor]` | SLIP 2.24 | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].widget.wrong[noroot]` | SLIP 8 | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].hints[0]` | hint (nudge): The P&L matrix is $\begin{pmatrix} 2 & 2 \\ -1 & 1 \end{pmatrix}$. The answer is its largest singular value. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].hints[1]` | hint (point): Its $\mathbf{M}^T\mathbf{M}$ is $\begin{pmatrix} 5 & 3 \\ 3 & 5 \end{pmatrix}$, with eigenvalues 8 and 2. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].hints[2]` | hint (step): $\sigma_1 = \sqrt{8} = 2.83$, from the shock $(r, q) = (0.71, 0.71)$. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].feedback.correct` | $\sigma_1 = \sqrt8 \approx$ £2.83k. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].feedback.generic` | Not quite right. Find the largest singular value of the P&L matrix. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].feedback.byKey.both` | You moved both factors by a full unit. That shock has length $\sqrt2$, more than the manager allows. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].feedback.byKey.onefactor` | $\sqrt5 = 2.24$ is one factor at a time. Moving both together, $(0.71, 0.71)$, moves the P&L further. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].feedback.byKey.noroot` | 8 is an eigenvalue of $\mathbf{M}^T\mathbf{M}$, a squared length. Take its square root. | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `screens[11].explain.text` | The largest move comes from $\mathbf{v}_1 = (0.71, 0.71)$, rates and equity moving together: P&L $(2.83, 0)$. The opposite shock, $-\mathbf{v}_1$, gi… | correct | M = (2 2; -1 1): M^T M = (5 3; 3 5), sigma1 = sqrt 8; M has complex eigenvalues. |
| `quiz[0].prose` | A $2 \times 2$ matrix $\mathbf{A}$ has $\mathbf{A}^T\mathbf{A}$ with eigenvalues 25 and 4. | correct | sqrt 25 = 5. |
| `quiz[0].question` | What is $\sigma_1$? | correct | sqrt 25 = 5. |
| `quiz[0].widget.answer` | KEY 5 | correct | sqrt 25 = 5. |
| `quiz[0].widget.accept` | 5 exactly | correct | sqrt 25 = 5. |
| `quiz[0].widget.wrong[noroot]` | SLIP 25 | correct | sqrt 25 = 5. |
| `quiz[0].widget.wrong[small]` | SLIP 2 | correct | sqrt 25 = 5. |
| `quiz[0].feedback.correct` | $\sigma_1 = \sqrt{25} = 5$. | correct | sqrt 25 = 5. |
| `quiz[0].feedback.generic` | Not quite right. Singular values are square roots of the eigenvalues of $\mathbf{A}^T\mathbf{A}$. | correct | sqrt 25 = 5. |
| `quiz[0].feedback.byKey.noroot` | 25 is a squared stretch. Take its square root. | correct | sqrt 25 = 5. |
| `quiz[0].feedback.byKey.small` | 2 is $\sigma_2$, the smaller one. $\sigma_1$ is the largest. | correct | sqrt 25 = 5. |
| `quiz[0].explain.text` | $\|\mathbf{A}\mathbf{v}_1\|^2 = 25$, so $\sigma_1 = 5$ and $\sigma_2 = 2$. | correct | sqrt 25 = 5. |
| `quiz[1].prose` | $\mathbf{D} = \begin{pmatrix} 4 & 0 \\ 0 & -2 \end{pmatrix}$. | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].question` | What are the singular values of $\mathbf{D}$? | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].widget.options[right].text` | KEY 4 and 2 | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].widget.options[sign].text` | option 4 and −2 | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].widget.options[sign].why` | Singular values are lengths of stretches, so they are never negative. The minus sign goes into $\mathbf{U}$. | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].widget.options[sq].text` | option 16 and 4 | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].widget.options[sq].why` | Those are the eigenvalues of $\mathbf{D}^T\mathbf{D}$. Take square roots. | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].feedback.correct` | 4 and 2: the sign is a flip, not a stretch. | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].feedback.generic` | Not quite right. Ask how much each axis is stretched, ignoring flips. | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[1].explain.text` | $\mathbf{D}^T\mathbf{D} = \begin{pmatrix} 16 & 0 \\ 0 & 4 \end{pmatrix}$, so $\sigma = 4, 2$. One SVD is $\mathbf{U} = \begin{pmatrix} 1 & 0 \\ 0 & -… | correct | D^T D = diag(16,4): 4 and 2. |
| `quiz[2].prose` | The shear $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ has eigenvalues 1 and 1. Its $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{p… | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].question` | What is its largest singular value, to two decimal places? | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].widget.answer` | KEY 2.41 | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].widget.accept` | $1 + \sqrt2 \approx 2.41$ | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].widget.wrong[eig]` | SLIP 1 | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].widget.wrong[noroot]` | SLIP 5.83 | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].feedback.correct` | $\sqrt{5.83} \approx 2.41$. | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].feedback.generic` | Not quite right. Take the square root of the larger eigenvalue of $\mathbf{A}^T\mathbf{A}$. | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].feedback.byKey.eig` | 1 is an eigenvalue of the shear. It says nothing about the longest stretch. | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].feedback.byKey.noroot` | 5.83 is a squared stretch. Take its square root. | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[2].explain.text` | $\sigma_1 = \sqrt{3 + 2\sqrt2} = 1 + \sqrt2 \approx 2.41$ and $\sigma_2 = \sqrt2 - 1 \approx 0.41$. Their product is 1, the determinant. | correct | sigma1 = sqrt(3 + 2 sqrt 2) = 1 + sqrt 2. |
| `quiz[3].prose` | $\mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$ with columns $\mathbf{u}_i$ of $\mathbf{U}$ and $\mathbf{v}_i$ of $\mathbf{V}$. | correct | A v2 = sigma2 u2. |
| `quiz[3].question` | Which vector does $\mathbf{A}$ send to $\sigma_2\mathbf{u}_2$? | correct | A v2 = sigma2 u2. |
| `quiz[3].widget.options[v2].text` | KEY $\mathbf{v}_2$ | correct | A v2 = sigma2 u2. |
| `quiz[3].widget.options[u2].text` | option $\mathbf{u}_2$ | correct | A v2 = sigma2 u2. |
| `quiz[3].widget.options[u2].why` | $\mathbf{u}_2$ is an output direction. The input that lands there is $\mathbf{v}_2$. | correct | A v2 = sigma2 u2. |
| `quiz[3].widget.options[e2].text` | option $(0, 1)$ | correct | A v2 = sigma2 u2. |
| `quiz[3].widget.options[e2].why` | $(0, 1)$ is where $\mathbf{V}^T$ sends $\mathbf{v}_2$, halfway through. $\mathbf{A}$ itself starts from $\mathbf{v}_2$. | correct | A v2 = sigma2 u2. |
| `quiz[3].feedback.correct` | $\mathbf{A}\mathbf{v}_2 = \sigma_2\mathbf{u}_2$. | correct | A v2 = sigma2 u2. |
| `quiz[3].feedback.generic` | Not quite right. Follow an input through turn, stretch, turn. | correct | A v2 = sigma2 u2. |
| `quiz[3].explain.text` | $\mathbf{V}^T\mathbf{v}_2 = (0, 1)$, $\boldsymbol{\Sigma}$ makes it $(0, \sigma_2)$, and $\mathbf{U}$ turns that to $\sigma_2\mathbf{u}_2$. | correct | A v2 = sigma2 u2. |

## l10-biggest-pieces.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | The SVD writes $\mathbf{A}$ as a sum of rank-1 pieces $\sigma_i\mathbf{u}_i\mathbf{v}_i^T$, biggest first. | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `summary.ideas[1]` | Keeping the $k$ biggest gives $\mathbf{A}_k$, the closest rank-$k$ matrix in squared entries (Eckart–Young). | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `summary.ideas[2]` | The energy $\sum \sigma_i^2$ splits cleanly: $\mathbf{A}_k$ keeps the first $k$ terms and the error holds the rest. | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `summary.formula` | \mathbf{A}_k = \sum_{i=1}^{k} \sigma_i\mathbf{u}_i\mathbf{v}_i^T, \qquad \\|\mathbf{A} - \mathbf{A}_k\\|^2 = \sum_{i > k} \sigma_i^2 \| Share kept: $… | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `summary.trap` | Rank 1 is not the first row and column: it is $\sigma_1\mathbf{u}_1\mathbf{v}_1^T$, the biggest piece. | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `objectives[0]` | Approximate a matrix with its largest singular values. | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `objectives[1]` | Measure how much of a matrix the first $k$ pieces keep. | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `objectives[2]` | State the Eckart–Young result in words. | correct | Eckart and Young (1936); Golub and Van Loan Theorem 2.4.8; Strang 7.2. |
| `screens[0].title` | Three pieces | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].prose` | The $3 \times 3$ matrix $\mathbf{A}$ is the sum of three pieces. Each piece has a special shape: every row is a multiple of one row. You may keep onl… | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].question` | Which piece do you drop to stay closest to $\mathbf{A}$? | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].widget.options[p1].text` | option Piece 1 | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].widget.options[p1].why` | Piece 1 has entries up to 8. Dropping it moves some entries of $\mathbf{A}$ by 8. | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].widget.options[p2].text` | option Piece 2 | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].widget.options[p2].why` | Piece 2 has entries up to 4. Dropping it moves some entries by 4. | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].widget.options[p3].text` | KEY Piece 3 | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].hints[0]` | hint (nudge): Dropping a piece changes $\mathbf{A}$ by exactly that piece. | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].hints[1]` | hint (point): Compare the sizes of the entries in the three pieces. | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].hints[2]` | hint (step): Piece 3 has no entry bigger than 0.4. Dropping it changes every entry of $\mathbf{A}$ by at most 0.4. | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].feedback.correct` | Piece 3 is tiny: dropping it changes no entry by more than 0.4. | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].feedback.generic` | Not quite right. The error after dropping a piece is that piece itself. | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[0].explain.text` | You dropped the smallest piece, so what is left differs from $\mathbf{A}$ by piece 3 alone. Its entries are at most 0.4. Pieces 1 and 2 carry nearly … | correct | The three pieces are sigma_i u_i v_i^T with sigma = 18, 9, 0.9 (numpy svd, concepts-r2 script "l10 s0"). |
| `screens[1].title` | Keep the biggest | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].prose` | Each piece has a size, shown as a bar: 18, 9 and 0.9. Slide $k$ to keep the $k$ biggest pieces and add them up. Compare the sum $\mathbf{A}_k$ with $… | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].question` | What is the smallest $k$ that puts every entry of $\mathbf{A}_k$ within 0.5 of $\mathbf{A}$? | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].widget.answer` | KEY 2 | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].widget.accept` | 2: the sum of pieces 1 and 2 is within 0.4 everywhere | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].widget.wrong[one]` | SLIP 1 | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].widget.wrong[three]` | SLIP 3 | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].hints[0]` | hint (nudge): Slide to $k = 2$ and compare the two matrices entry by entry. | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].hints[1]` | hint (point): Row 2, column 1 is 9 in $\mathbf{A}_2$ and 8.6 in $\mathbf{A}$. | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].hints[2]` | hint (step): At $k = 1$ some entries are off by more than 4. At $k = 2$ the worst gap is 0.4. | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].feedback.correct` | Two pieces already match every entry to within 0.4. | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].feedback.generic` | Not quite right. Compare $\mathbf{A}_k$ with $\mathbf{A}$ entry by entry at each $k$. | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].feedback.byKey.one` | At $k = 1$ the bottom-right entry is 8 against 11.9. One piece is not enough. | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].feedback.byKey.three` | $k = 3$ matches exactly, but $k = 2$ is already within 0.5. | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[1].explain.text` | With $k = 2$ you get whole numbers, each within 0.4 of $\mathbf{A}$. The third piece is ten times smaller than the second. Keeping the biggest pieces… | correct | Entry errors 4.2 at k = 1, 0.4 at k = 2. |
| `screens[2].prose` | The pieces are $\sigma_i\mathbf{u}_i\mathbf{v}_i^T$ from the SVD, with $\sigma = 18, 9, 0.9$. Keeping the $k$ biggest gives the **rank-$k$ approximat… | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].question` | What share of the energy does $\mathbf{A}_1$ keep? | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].widget.answer` | KEY 0.798 | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].widget.accept` | 79.8%: $324 / 405.81 = 0.798$ | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].widget.wrong[sigma]` | SLIP 0.6452 | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].widget.wrong[all]` | SLIP 1 | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].hints[0]` | hint (nudge): The energy of piece $i$ is $\sigma_i^2$. | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].hints[1]` | hint (point): Piece 1 has energy $18^2 = 324$. | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].hints[2]` | hint (step): $324 / 405.81 = 0.798$, so 79.8%. | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].feedback.correct` | $324 / 405.81$ is 79.8%. | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].feedback.generic` | Not quite right. Divide $\sigma_1^2$ by the total energy. | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].feedback.byKey.sigma` | You divided $\sigma_1$ by the sum of the $\sigma$s, $18 / 27.9$. Energy squares them: use $\sigma_i^2$. | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].feedback.byKey.all` | One piece keeps most, but not all, of the energy. Divide 324 by 405.81. | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[2].explain.text` | $\mathbf{A}_1$ keeps $\sigma_1^2 = 324$ of the 405.81 total, which is 79.8%. Adding piece 2 brings it to $405 / 405.81$, or 99.8%. Squaring makes the… | correct | Energy 324 + 81 + 0.81 = 405.81 = sum of squared entries; 324/405.81 = 0.798. |
| `screens[3].prose` | The error $\mathbf{A} - \mathbf{A}_1$ is piece 2 plus piece 3. Its energy is the sum of its squared entries. | correct | 81 + 0.81 = 81.81. |
| `screens[3].question` | What is the energy of $\mathbf{A} - \mathbf{A}_1$? | correct | 81 + 0.81 = 81.81. |
| `screens[3].widget.answer` | KEY 81.81 | correct | 81 + 0.81 = 81.81. |
| `screens[3].widget.accept` | 81.81 | correct | 81 + 0.81 = 81.81. |
| `screens[3].widget.wrong[p2]` | SLIP 81 | correct | 81 + 0.81 = 81.81. |
| `screens[3].widget.wrong[sig]` | SLIP 9.9 | correct | 81 + 0.81 = 81.81. |
| `screens[3].widget.wrong[kept]` | SLIP 324 | correct | 81 + 0.81 = 81.81. |
| `screens[3].hints[0]` | hint (nudge): The pieces are perpendicular, so their energies add. | correct | 81 + 0.81 = 81.81. |
| `screens[3].hints[1]` | hint (point): The dropped pieces are 2 and 3. | correct | 81 + 0.81 = 81.81. |
| `screens[3].hints[2]` | hint (step): $81 + 0.81 = 81.81$. | correct | 81 + 0.81 = 81.81. |
| `screens[3].feedback.correct` | $81 + 0.81 = 81.81$. | correct | 81 + 0.81 = 81.81. |
| `screens[3].feedback.generic` | Not quite right. Add the energies of the pieces you dropped. | correct | 81 + 0.81 = 81.81. |
| `screens[3].feedback.byKey.p2` | You counted piece 2 only. Piece 3 is dropped too: add 0.81. | correct | 81 + 0.81 = 81.81. |
| `screens[3].feedback.byKey.sig` | $9 + 0.9$ adds the $\sigma$s. Energy uses their squares. | correct | 81 + 0.81 = 81.81. |
| `screens[3].feedback.byKey.kept` | 324 is what $\mathbf{A}_1$ keeps. The error is what it drops. | correct | 81 + 0.81 = 81.81. |
| `screens[3].explain.text` | The error is $\sigma_2^2 + \sigma_3^2 = 81.81$. Kept plus dropped gives $324 + 81.81 = 405.81$: energy splits cleanly between the pieces. That works … | correct | 81 + 0.81 = 81.81. |
| `screens[4].title` | Why keep pieces | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].prose` | A piece $\sigma\mathbf{u}\mathbf{v}^T$ is a column times a row. A $3 \times 3$ piece is fixed by $3 + 3 + 1 = 7$ numbers, not 9. Now take 500 days of… | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].question` | How many numbers store its rank-5 approximation? | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].widget.answer` | KEY 3505 | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].widget.accept` | 3,505: five pieces of $500 + 200 + 1$ numbers (3,500 if each $\sigma$ is folded into its $\mathbf{u}$) | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].widget.wrong[full]` | SLIP 100000 | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].widget.wrong[one]` | SLIP 701 | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].widget.wrong[five]` | SLIP 5 | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].hints[0]` | hint (nudge): Count the numbers in one piece first. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].hints[1]` | hint (point): One piece needs a column of 500, a row of 200 and one $\sigma$. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].hints[2]` | hint (step): $5 \times (500 + 200 + 1) = 3505$. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].feedback.correct` | 3,505 numbers instead of 100,000. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].feedback.generic` | Not quite right. Count one piece, then multiply by 5. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].feedback.byKey.full` | 100,000 stores the whole matrix. The approximation stores only its five pieces. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].feedback.byKey.one` | 701 is one piece. The rank-5 approximation has five. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].feedback.byKey.five` | Five is the number of pieces. Each piece needs 701 numbers. | correct | 5(500 + 200 + 1) = 3505. |
| `screens[4].explain.text` | Each piece needs a $\mathbf{u}$ of length 500, a $\mathbf{v}$ of length 200 and a $\sigma$. Five pieces need 3,505 numbers, 3.5% of the full 100,000.… | correct | 5(500 + 200 + 1) = 3505. |
| `screens[5].title` | What rank 1 means | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].prose` | A colleague builds a rank-1 approximation of $\mathbf{A}$ another way. She keeps its first row and column and sets the rest to zero. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].question` | Which matrix is the best rank-1 approximation $\mathbf{A}_1$? | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].widget.options[svd].text` | KEY $\begin{pmatrix} 4 & 2 & 4 \\ 8 & 4 & 8 \\ 8 & 4 & 8 \end{pmatrix}$ | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].widget.options[rowcol].text` | option $\begin{pmatrix} 6.4 & 5.6 & −0.2 \\ 8.6 & 0 & 0 \\ 6.2 & 0 & 0 \end{pmatrix}$ | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].widget.options[rowcol].why` | You kept the first row and column. That matrix has rank 2: rows $(6.4, 5.6, −0.2)$ and $(8.6, 0, 0)$ are not multiples. Its error energy is 221.05, n… | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].widget.options[small].text` | option $\begin{pmatrix} 0.4 & −0.4 & −0.2 \\ −0.4 & 0.4 & 0.2 \\ 0.2 & −0.2 & −0.1 \end{pmatrix}$ | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].widget.options[small].why` | You kept the smallest piece and dropped the biggest. Its error energy is 405, almost all of $\mathbf{A}$. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].widget.options[big].text` | option $\begin{pmatrix} 6.4 & 5.6 & 0 \\ 8.6 & 6.4 & 6.2 \\ 6.2 & 0 & 11.9 \end{pmatrix}$ | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].widget.options[big].why` | You zeroed the small entries. That still has rank 3; low rank is about rows sharing one direction, not about small entries. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].hints[0]` | hint (nudge): In a rank-1 matrix every row is a multiple of one row. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].hints[1]` | hint (point): Check which option has every row a multiple of $(2, 1, 2)$. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].hints[2]` | hint (step): Piece 1 has rows $2(2,1,2)$, $4(2,1,2)$, $4(2,1,2)$. It is $18\,\mathbf{u}_1\mathbf{v}_1^T$. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].feedback.correct` | $\mathbf{A}_1 = 18\,\mathbf{u}_1\mathbf{v}_1^T$, piece 1. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].feedback.generic` | Not quite right. A rank-1 matrix has every row a multiple of one row. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].feedback.byKey.rowcol` | You kept the first row and column. That is not rank 1, and its error energy is 221.05 against 81.81 for piece 1. | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[5].explain.text` | Every row of piece 1 is a multiple of $(2, 1, 2)$, so it has rank 1. Its error energy, 81.81, is the smallest any rank-1 matrix can achieve. Keeping … | correct | Row-and-column matrix has rank 2, error 221.05; Eckart-Young: 81.81 is the least rank-one error (Monte Carlo in concepts-r2 script). |
| `screens[6].title` | No biggest piece | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].prose` | $\mathbf{R}$ is a $3 \times 3$ rotation. It turns the sphere but stretches nothing, so all three singular values are 1. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].question` | What share of the energy does $\mathbf{R}_1$ keep? | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].widget.answer` | KEY 0.3333 | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].widget.accept` | $\tfrac{1}{3}$, about 33.3% | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].widget.wrong[all]` | SLIP 1 | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].widget.wrong[most]` | SLIP 0.5 | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].hints[0]` | hint (nudge): Each piece has energy $\sigma_i^2 = 1$. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].hints[1]` | hint (point): The total energy is $1 + 1 + 1$. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].hints[2]` | hint (step): $1 / 3$, about 33.3%. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].feedback.correct` | One third: no piece stands out. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].feedback.generic` | Not quite right. Divide $\sigma_1^2$ by the sum of all three. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].feedback.byKey.all` | A rotation has three equal pieces. Keeping one loses two thirds. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].feedback.byKey.most` | There are three equal pieces, not two. | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[6].explain.text` | With equal singular values every piece is as big as every other. $\mathbf{R}_1$ keeps $1/3$ of the energy, and no rank-1 matrix does better. Low-rank… | correct | Orthogonal matrix: all singular values 1; share 1/3. |
| `screens[7].prose` | You kept the biggest pieces of the SVD: $$\mathbf{A}_k = \sum_{i=1}^{k} \sigma_i\mathbf{u}_i\mathbf{v}_i^T$$ The **Eckart–Young theorem** says no ran… | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].question` | A matrix has singular values 10, 4, 2 and 1. What is the error energy of its best rank-2 approximation? | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].widget.options[five].text` | KEY 5 | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].widget.options[last].text` | option 1 | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].widget.options[last].why` | You dropped only $\sigma_4$. Rank 2 keeps two pieces and drops two: $\sigma_3$ and $\sigma_4$. | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].widget.options[kept].text` | option 116 | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].widget.options[kept].why` | 116 is what is kept, $10^2 + 4^2$. The error is what is dropped. | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].widget.options[nosq].text` | option 3 | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].widget.options[nosq].why` | You added $2 + 1$. Energy adds the squares: $4 + 1$. | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].feedback.correct` | $2^2 + 1^2 = 5$. | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].feedback.generic` | Not quite right. Add the squares of the dropped singular values. | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[7].explain.text` | Rank 2 keeps $\sigma_1 = 10$ and $\sigma_2 = 4$. It drops $\sigma_3 = 2$ and $\sigma_4 = 1$, so the error energy is $4 + 1 = 5$. That is 4% of the to… | correct | Dropped 2^2 + 1^2 = 5 of 121. |
| `screens[8].prose` | Why does the energy of $\mathbf{A}$ equal $\sum \sigma_i^2$? Write $\\|\mathbf{A}\\|^2$ for the sum of squared entries of a square $\mathbf{A} = \mat… | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].question` | Put the lines of the derivation in order. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].widget.answer` | KEY ['trace', 'sub', 'uu', 'cyc', 'end'] | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].widget.lines[trace]` | step 1: $\\|\mathbf{A}\\|^2 = \operatorname{tr}(\mathbf{A}^T\mathbf{A})$: diagonal entry $j$ of $\mathbf{A}^T\mathbf{A}$ is the squared length of col… | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].widget.lines[sub]` | step 2: $= \operatorname{tr}(\mathbf{V}\boldsymbol{\Sigma}\mathbf{U}^T\mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T)$: substitute the SVD; $\boldsymbol{\… | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].widget.lines[uu]` | step 3: $= \operatorname{tr}(\mathbf{V}\boldsymbol{\Sigma}^2\mathbf{V}^T)$: $\mathbf{U}^T\mathbf{U} = \mathbf{I}$ | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].widget.lines[cyc]` | step 4: $= \operatorname{tr}(\boldsymbol{\Sigma}^2\mathbf{V}^T\mathbf{V})$: a trace is unchanged when the factors are cycled | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].widget.lines[end]` | step 5: $= \sigma_1^2 + \sigma_2^2 + \sigma_3^2$: $\mathbf{V}^T\mathbf{V} = \mathbf{I}$, leaving the diagonal of $\boldsymbol{\Sigma}^2$ | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].hints[0]` | hint (nudge): Start by turning a sum of squares into a trace. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].hints[1]` | hint (point): Substitute the SVD next, then cancel the orthogonal matrices one at a time. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].hints[2]` | hint (step): Trace, substitute, cancel $\mathbf{U}^T\mathbf{U}$, cycle, cancel $\mathbf{V}^T\mathbf{V}$. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].feedback.correct` | Each line uses one fact. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].feedback.generic` | Not quite right. Begin with the trace, and cancel $\mathbf{U}$ before cycling. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].feedback.byKey.cyc` | You cycled before cancelling $\mathbf{U}^T\mathbf{U}$. Cancel the inner pair first. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].feedback.byKey.end` | The diagonal of $\boldsymbol{\Sigma}^2$ appears only once both orthogonal matrices are gone. | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[8].explain.text` | Turning lengths into a trace lets the orthogonal matrices cancel. Rotations keep lengths, so only the stretches $\sigma_i$ are left. The same argumen… | correct | \|\|A\|\|_F^2 = tr(A^T A) = tr(Sigma^2). |
| `screens[9].title` | One factor for five banks | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].prose` | Five bank stocks have correlation 0.6 between every pair, and 1 on the diagonal. Each row of the correlation matrix $\mathbf{C}$ sums to $1 + 4 \time… | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].question` | What share of the energy of $\mathbf{C}$ does the one-factor approximation $\mathbf{C}_1$ keep? | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].widget.answer` | KEY 0.9475 | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].widget.accept` | 94.8%: $3.4^2 / (3.4^2 + 4 \times 0.4^2) = 11.56 / 12.2$ | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].widget.wrong[sigma]` | SLIP 0.68 | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].widget.wrong[one]` | SLIP 0.2 | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].hints[0]` | hint (nudge): Energy is the sum of $\sigma_i^2$. | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].hints[1]` | hint (point): $\sigma_1^2 = 11.56$ and each of the other four is $0.16$. | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].hints[2]` | hint (step): $11.56 / (11.56 + 0.64) = 11.56 / 12.2 = 0.948$. | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].feedback.correct` | One factor keeps 94.8% of the energy, the share of squared entries. PCA's share of variance, in the next lesson, is $3.4/5$, or 68%: a different meas… | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].feedback.generic` | Not quite right. Divide $\sigma_1^2$ by the sum of all five $\sigma_i^2$. | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].feedback.byKey.sigma` | You divided $3.4$ by $5$, the sum of the $\sigma$s. That is PCA's share of variance, not the energy share asked here: energy squares them, $11.56 / 1… | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].feedback.byKey.one` | One of five factors is not one fifth of the energy. The market piece is far bigger than the rest. | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `screens[9].explain.text` | $\mathbf{C}_1 = 3.4 \times \tfrac{1}{5}\mathbf{J}$, every entry $0.68$ ($\mathbf{J}$ is all ones), and it keeps 94.8% of the energy. The rest is nois… | correct | Equicorrelation matrix: eigenvalues 3.4 and 0.4 (four times); 11.56/12.2 = 0.9475; C_1 = 0.68 J. |
| `quiz[0].prose` | A matrix has singular values 5, 2 and 1. | correct | 25/30. |
| `quiz[0].question` | What share of the energy does its best rank-1 approximation keep? | correct | 25/30. |
| `quiz[0].widget.answer` | KEY 0.8333 | correct | 25/30. |
| `quiz[0].widget.accept` | $25/30$, about 83.3% | correct | 25/30. |
| `quiz[0].widget.wrong[nosq]` | SLIP 0.625 | correct | 25/30. |
| `quiz[0].feedback.correct` | $25 / 30 = 83.3\%$. | correct | 25/30. |
| `quiz[0].feedback.generic` | Not quite right. Divide $\sigma_1^2$ by $\sigma_1^2 + \sigma_2^2 + \sigma_3^2$. | correct | 25/30. |
| `quiz[0].feedback.byKey.nosq` | You divided $5$ by $8$. Energy squares the singular values: $25 / 30$. | correct | 25/30. |
| `quiz[0].explain.text` | Energy is $25 + 4 + 1 = 30$, and $\mathbf{A}_1$ keeps $25$ of it. | correct | 25/30. |
| `quiz[1].prose` | The same matrix, with singular values 5, 2 and 1. | correct | 4 + 1. |
| `quiz[1].question` | What is the error energy of its best rank-1 approximation? | correct | 4 + 1. |
| `quiz[1].widget.answer` | KEY 5 | correct | 4 + 1. |
| `quiz[1].widget.accept` | $2^2 + 1^2 = 5$ | correct | 4 + 1. |
| `quiz[1].widget.wrong[nosq]` | SLIP 3 | correct | 4 + 1. |
| `quiz[1].widget.wrong[kept]` | SLIP 25 | correct | 4 + 1. |
| `quiz[1].feedback.correct` | $4 + 1 = 5$. | correct | 4 + 1. |
| `quiz[1].feedback.generic` | Not quite right. Add the squares of the dropped singular values. | correct | 4 + 1. |
| `quiz[1].feedback.byKey.nosq` | You added $2 + 1$. Square them first. | correct | 4 + 1. |
| `quiz[1].feedback.byKey.kept` | 25 is the kept energy. The error is what is dropped. | correct | 4 + 1. |
| `quiz[1].explain.text` | Eckart–Young: the best rank-1 error is $\sigma_2^2 + \sigma_3^2 = 5$. | correct | 4 + 1. |
| `quiz[2].prose` | $\mathbf{D} = \begin{pmatrix} 3 & 0 \\ 0 & 5 \end{pmatrix}$. | correct | sigma1 = 5 at (0,1). |
| `quiz[2].question` | What is the best rank-1 approximation $\mathbf{D}_1$? | correct | sigma1 = 5 at (0,1). |
| `quiz[2].widget.options[right].text` | KEY $\begin{pmatrix} 0 & 0 \\ 0 & 5 \end{pmatrix}$ | correct | sigma1 = 5 at (0,1). |
| `quiz[2].widget.options[first].text` | option $\begin{pmatrix} 3 & 0 \\ 0 & 0 \end{pmatrix}$ | correct | sigma1 = 5 at (0,1). |
| `quiz[2].widget.options[first].why` | You kept the first entry. $\sigma_1$ is the largest singular value, 5, which sits in the second position here. | correct | sigma1 = 5 at (0,1). |
| `quiz[2].widget.options[avg].text` | option $\begin{pmatrix} 4 & 0 \\ 0 & 4 \end{pmatrix}$ | correct | sigma1 = 5 at (0,1). |
| `quiz[2].widget.options[avg].why` | That has rank 2. A rank-1 approximation keeps one piece only. | correct | sigma1 = 5 at (0,1). |
| `quiz[2].feedback.correct` | Keep the biggest piece, 5, wherever it sits. | correct | sigma1 = 5 at (0,1). |
| `quiz[2].feedback.generic` | Not quite right. Keep the piece with the largest singular value. | correct | sigma1 = 5 at (0,1). |
| `quiz[2].explain.text` | The singular values are 5 and 3, so $\sigma_1 = 5$ with $\mathbf{u}_1 = \mathbf{v}_1 = (0, 1)$. The error energy is $3^2 = 9$, against $25$ if you ke… | correct | sigma1 = 5 at (0,1). |
| `quiz[3].prose` | Four stocks have correlation 0.5 between every pair. The one-factor approximation of their correlation matrix puts the same number in every entry. | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].question` | What is that number? | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].widget.answer` | KEY 0.625 | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].widget.accept` | $\sigma_1 / 4 = 2.5 / 4 = 0.625$ | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].widget.wrong[rho]` | SLIP 0.5 | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].widget.wrong[sig]` | SLIP 2.5 | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].feedback.correct` | $2.5 / 4 = 0.625$. | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].feedback.generic` | Not quite right. Find $\sigma_1$ from a row sum, then use $\mathbf{u}_1 = \tfrac{1}{2}(1,1,1,1)$. | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].feedback.byKey.rho` | 0.5 is the true off-diagonal correlation. The one-factor matrix also has to fit the diagonal 1s, so it lands in between. | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].feedback.byKey.sig` | 2.5 is $\sigma_1$. Each entry is $\sigma_1 \times \tfrac12 \times \tfrac12$. | correct | 2.5 x (1/2)(1/2) = 0.625. |
| `quiz[3].explain.text` | Each row sums to $1 + 3 \times 0.5 = 2.5$, so $\sigma_1 = 2.5$ with $\mathbf{u}_1 = \tfrac12(1,1,1,1)$. Every entry of $2.5\,\mathbf{u}_1\mathbf{u}_1… | correct | 2.5 x (1/2)(1/2) = 0.625. |

## l11-principal-components.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | Demean the data, form $\boldsymbol{\Sigma} = \mathbf{X}^T\mathbf{X}/(n-1)$; its eigenvectors, sorted by eigenvalue, are the principal components. | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `summary.ideas[1]` | PC1 is the unit direction of largest variance; the variance along $\mathbf{v}_i$ is $\lambda_i$ and the scores are $\mathbf{X}\mathbf{V}$. | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `summary.ideas[2]` | The SVD of $\mathbf{X}$ gives the same $\mathbf{V}$, with $\lambda_i = s_i^2/(n-1)$. | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `summary.formula` | \boldsymbol{\Sigma} = \frac{\mathbf{X}^T\mathbf{X}}{n-1} = \mathbf{V}\boldsymbol{\Lambda}\mathbf{V}^T, \qquad \text{share}_i = \frac{\lambda_i}{\sum_… | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `summary.trap` | Skipping the demeaning step pulls PC1 towards the mean and away from the cloud's long axis. | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `objectives[0]` | Find the principal components of data from its covariance matrix. | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `objectives[1]` | Compute scores and the share of variance each component explains. | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `objectives[2]` | Link PCA to the SVD of the data matrix. | correct | Jolliffe, Principal Component Analysis (2nd ed.) 1.1, 2.1, 3.5; Strang 7.3. |
| `screens[0].title` | Find the widest spread | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].prose` | Each dot is one day of returns on two stocks, with the average day moved to the origin. Drag the handle to turn the line. The small dots show where e… | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].question` | Turn the line to the direction where the days are most spread out. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].widget.wrong[axis]` | SLIP {'x': [2.85, 3.1], 'y': [-0.6, 0.6]} | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].widget.wrong[diag]` | SLIP {'x': [1.9, 2.3], 'y': [1.9, 2.3]} | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].widget.points` | KEY target [2.683, 1.342] tol 0.2 | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].hints[0]` | hint (nudge): Watch the caption: it is the variance of the small dots along the line. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].hints[1]` | hint (point): The best direction is between the 45° line and stock A's axis. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].hints[2]` | hint (step): Drag the handle to about 27° above the horizontal, where the caption peaks at 6.00. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].feedback.correct` | The spread peaks at 6.00 along this direction. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].feedback.generic` | Not quite right. Turn the line until the caption stops rising. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].feedback.byKey.axis` | Along stock A's axis the variance is 5.00, just A's own variance. Tilt the line up a little: B moves with A. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].feedback.byKey.diag` | At 45° the variance is 5.50. Stock A moves more than B, so tilt the line down towards A's axis. | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[0].explain.text` | You found the direction $(0.89, 0.45)$, where the variance reaches 6.00. No other direction spreads the days more. This direction is the **first prin… | correct | Variance along unit d is d^T Sigma d with Sigma = (5 2; 2 2); maximum 6 at (2,1)/sqrt 5; 5.00 on the axis, 5.50 at 45 degrees. |
| `screens[1].prose` | The direction you found is the **first principal component**, PC1. To compute it, put the demeaned returns in a $10 \times 2$ matrix $\mathbf{X}$, on… | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].question` | Fill in the covariance matrix $\boldsymbol{\Sigma} = \mathbf{X}^T\mathbf{X}/(n-1)$. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].widget.rows[0][1]` | KEY cell $\text{Var}(A)$ = 5 | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].widget.rows[1][1]` | KEY cell $\text{Cov}(A, B)$ = 2 | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].widget.rows[2][1]` | KEY cell $\text{Var}(B)$ = 2 | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].hints[0]` | hint (nudge): Divide each sum by $n - 1$. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].hints[1]` | hint (point): There are 10 days, so divide by 9. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].hints[2]` | hint (step): $45 / 9 = 5$, $18 / 9 = 2$ and $18 / 9 = 2$. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].feedback.correct` | $\boldsymbol{\Sigma} = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].feedback.generic` | Not quite right. Divide each sum by $n - 1 = 9$. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].feedback.byKey.r0c1` | Var(A) is $45 / 9$. Did you divide by 10 instead of 9? | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].feedback.byKey.r1c1` | Cov(A, B) is $18 / 9$. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].feedback.byKey.r2c1` | Var(B) is $18 / 9$. | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[1].explain.text` | $\boldsymbol{\Sigma} = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$. The variance along a unit direction $\mathbf{d}$ is $\mathbf{d}^T\boldsymbol{\S… | correct | Sums 45, 18, 18 over n - 1 = 9; np.cov uses n - 1, np.var and np.std use n by default (NumPy reference; concepts-r2 script "l11 np.cov"). |
| `screens[2].prose` | Now find the direction of least spread. The eigenvalues of $\boldsymbol{\Sigma}$ come from $\lambda^2 - 7\lambda + 6 = 0$. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].question` | What is the smallest variance along any line? | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].widget.answer` | KEY 1 | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].widget.accept` | 1.00, along $(0.45, -0.89)$, at right angles to PC1 | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].widget.wrong[b]` | SLIP 2 | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].widget.wrong[zero]` | SLIP 0 | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].hints[0]` | hint (nudge): Turn the line until the caption is as small as it gets. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].hints[1]` | hint (point): Try the direction at right angles to PC1. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].hints[2]` | hint (step): $\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1)$, so the smallest variance is 1. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].feedback.correct` | The smallest variance is 1.00. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].feedback.generic` | Not quite right. Drag until the caption reaches its lowest value. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].feedback.byKey.b` | 2 is Var(B), along stock B's axis. Tilt the line further: the least spread is across the cloud. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].feedback.byKey.zero` | The days do not all lie on one line, so no direction has zero spread. | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[2].explain.text` | The least spread, 1, is at right angles to PC1, along $(0.45, -0.89)$. The two extremes 6 and 1 are the eigenvalues of $\boldsymbol{\Sigma}$. Their e… | correct | lambda^2 - 7 lambda + 6: least variance 1 along (1,-2)/sqrt 5. |
| `screens[3].prose` | A day's **score** on PC1 is how far along the line it lands: $z = \mathbf{x}^T\mathbf{v}_1$ with $\mathbf{v}_1 = (2, 1)/\sqrt5$. Day 1 had returns $(… | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].question` | What is day 1's score on PC1? | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].widget.answer` | KEY 2.236 | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].widget.accept` | $5/\sqrt5 = \sqrt5 \approx 2.236$ | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].widget.wrong[sum]` | SLIP 3.1 | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].widget.wrong[noroot]` | SLIP 5 | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].hints[0]` | hint (nudge): A score is a dot product with the unit direction. | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].hints[1]` | hint (point): Day 1 is highlighted, with its landing point on the line. | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].hints[2]` | hint (step): $(1.9 \times 2 + 1.2 \times 1)/\sqrt5 = 5/\sqrt5 = 2.236$. | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].feedback.correct` | $z = 5/\sqrt5 \approx 2.236$. | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].feedback.generic` | Not quite right. Dot the returns with $(2, 1)/\sqrt5$. | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].feedback.byKey.sum` | You added the two returns. Weight them by the loadings 0.89 and 0.45. | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].feedback.byKey.noroot` | You used $(2, 1)$, which has length $\sqrt5$. Divide by $\sqrt5$ to use a unit direction. | correct | (1.9 x 2 + 1.2)/sqrt 5 = sqrt 5 = 2.236. |
| `screens[3].explain.text` | $z_1 = 0.894 \times 1.9 + 0.447 \times 1.2 = 2.236$. Stacking every day gives the scores $\mathbf{X}\mathbf{V}$, one column per component. The varian… | imprecise | Finding 4: printed operands give 2.235; the exact score is sqrt 5 = 2.2361. |
| `screens[4].title` | The SVD of the data | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].prose` | You can skip $\boldsymbol{\Sigma}$ and take the SVD of $\mathbf{X}$ itself. Write it $\mathbf{X} = \mathbf{U}\mathbf{S}\mathbf{V}^T$, since $\boldsym… | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].question` | What are the variances along PC1 and PC2? | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].widget.options[right].text` | KEY 6 and 1 | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].widget.options[raw].text` | option 7.348 and 3 | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].widget.options[raw].why` | Those are singular values of $\mathbf{X}$, not variances. Square them and divide by $n - 1 = 9$. | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].widget.options[nosq].text` | option 0.816 and 0.333 | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].widget.options[nosq].why` | You divided by 9 without squaring. Variance is $s_i^2/(n - 1)$. | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].widget.options[nodiv].text` | option 54 and 9 | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].widget.options[nodiv].why` | You squared but did not divide by $n - 1$. $\mathbf{X}^T\mathbf{X}$ is 9 times the covariance. | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].hints[0]` | hint (nudge): How is $\mathbf{X}^T\mathbf{X}$ related to $\boldsymbol{\Sigma}$? | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].hints[1]` | hint (point): $\boldsymbol{\Sigma} = \mathbf{X}^T\mathbf{X}/9$, and the eigenvalues of $\mathbf{X}^T\mathbf{X}$ are the squared singular values. | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].hints[2]` | hint (step): $7.348^2 / 9 = 6$ and $3^2 / 9 = 1$. | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].feedback.correct` | $\lambda_i = s_i^2/(n-1)$: 6 and 1. | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].feedback.generic` | Not quite right. Square each singular value, then divide by $n - 1$. | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[4].explain.text` | $\lambda_i = s_i^2/(n - 1)$ gives $54/9 = 6$ and $9/9 = 1$, the variances you dragged to. The rows of `Vt` are $\pm\mathbf{v}_1$ and $\pm\mathbf{v}_2… | correct | X^T X = V S^2 V^T: lambda_i = s_i^2/(n - 1); numpy svd gives 7.348, 3.000. |
| `screens[5].title` | Forgetting the mean | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].prose` | In a takeover, stock A is the target and B the bidder. Over ten days A averaged $+2\%$ a day and B $-2\%$. A colleague runs PCA on the raw returns, s… | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].question` | What does the colleague's first component, line a, mostly capture? | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].widget.options[mean].text` | KEY The average day's offset from the origin | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].widget.options[together].text` | option How A and B move together from day to day | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].widget.options[together].why` | That is line b, found after demeaning. Line a passes through the origin and is pulled towards the average day. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].widget.options[same].text` | option The same thing as line b: demeaning only shifts the dots | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].widget.options[same].why` | Shifting the dots changes $\mathbf{X}^T\mathbf{X}$. Without demeaning it adds $\tfrac{n}{n-1}\boldsymbol{\mu}\boldsymbol{\mu}^T$, which points at the… | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].hints[0]` | hint (nudge): Line a must pass through the origin. Where is the cloud? | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].hints[1]` | hint (point): Compare line a with the dot marking the average day. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].hints[2]` | hint (step): Raw $\mathbf{X}^T\mathbf{X}/(n-1)$ equals $\boldsymbol{\Sigma} + \tfrac{n}{n-1}\boldsymbol{\mu}\boldsymbol{\mu}^T$. The extra term point… | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].feedback.correct` | Without demeaning, the first component chases the mean. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].feedback.generic` | Not quite right. Look at where line a points: from the origin towards the cloud. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].feedback.byKey.same` | You assumed shifting the dots changes nothing. Line a tilts down to $-29°$, while line b keeps PC1's $+27°$. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[5].explain.text` | Line a is pulled towards the average day: it sits at $-29°$, between the cloud's $+27°$ and the mean's $-45°$. The cloud's own long axis, line b, sti… | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T; its top eigenvector sits at -29 degrees (concepts-r2 script "l11 s5"). Jolliffe 3.5 (uncentred PCA). |
| `screens[6].title` | No favourite direction | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].prose` | Two other stocks are uncorrelated, and each has variance 2, so $\boldsymbol{\Sigma} = 2\mathbf{I}$. Drag the line round. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].question` | Which direction has the largest variance? | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].widget.options[tie].text` | KEY Every direction ties at 2 | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].widget.options[axis].text` | option Stock A's axis | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].widget.options[axis].why` | Drag the line: the caption reads 2.00 on A's axis and everywhere else. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].widget.options[diag].text` | option The 45° line | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].widget.options[diag].why` | The caption reads 2.00 at 45° too. With no correlation and equal variances, nothing stands out. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].hints[0]` | hint (nudge): Drag the line through several angles and watch the caption. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].hints[1]` | hint (point): The caption does not change. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].hints[2]` | hint (step): $\mathbf{d}^T(2\mathbf{I})\mathbf{d} = 2\|\mathbf{d}\|^2 = 2$ for every unit $\mathbf{d}$. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].feedback.correct` | Every direction gives 2. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].feedback.generic` | Not quite right. Turn the line and read the caption at several angles. | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[6].explain.text` | $\boldsymbol{\Sigma} = 2\mathbf{I}$ has eigenvalue 2 twice, so every vector is an eigenvector. There is no preferred direction, and PC1 is not define… | correct | Sigma = 2I: every unit direction has variance 2; PC1 not unique. |
| `screens[7].prose` | What you did is **principal component analysis**. Demean the columns of $\mathbf{X}$, form $$\boldsymbol{\Sigma} = \frac{\mathbf{X}^T\mathbf{X}}{n-1}… | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].question` | A covariance matrix has eigenvalues 9 and 1. What share of the total variance does PC1 explain? | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].widget.answer` | KEY 0.9 | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].widget.accept` | 90%: $9 / (9 + 1)$ | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].widget.wrong[sq]` | SLIP 0.9878 | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].widget.wrong[root]` | SLIP 0.75 | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].feedback.correct` | $9 / 10 = 90\%$. | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].feedback.generic` | Not quite right. Divide $\lambda_1$ by the sum of the eigenvalues. | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].feedback.byKey.sq` | You squared the eigenvalues. They are variances already: use $9/10$. | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].feedback.byKey.root` | You used square roots, $3/4$. Eigenvalues of $\boldsymbol{\Sigma}$ are variances: use $9/10$. | correct | 9/(9 + 1); total variance is the trace. |
| `screens[7].explain.text` | The total variance is the trace, $9 + 1 = 10$, the same in any rotated axes, and PC1 carries 9 of it. Eigenvalues of $\boldsymbol{\Sigma}$ are alread… | correct | 9/(9 + 1); total variance is the trace. |
| `screens[8].prose` | Why does $\mathbf{v}_1$ maximise $\mathbf{d}^T\boldsymbol{\Sigma}\mathbf{d}$ over unit vectors $\mathbf{d}$? Use the eigenvectors $\mathbf{v}_1, \mat… | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].question` | Put the lines of the argument in order. | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].widget.answer` | KEY ['basis', 'quad', 'bound', 'equal'] | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].widget.lines[basis]` | step 1: $\mathbf{d} = c_1\mathbf{v}_1 + c_2\mathbf{v}_2$ with $c_1^2 + c_2^2 = 1$: the $\mathbf{v}_i$ are an orthonormal basis and $\|\mathbf{d}\| = … | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].widget.lines[quad]` | step 2: $\mathbf{d}^T\boldsymbol{\Sigma}\mathbf{d} = \lambda_1c_1^2 + \lambda_2c_2^2$: $\boldsymbol{\Sigma}\mathbf{v}_i = \lambda_i\mathbf{v}_i$ and … | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].widget.lines[bound]` | step 3: $\le \lambda_1(c_1^2 + c_2^2) = \lambda_1$: replace $\lambda_2$ by the larger $\lambda_1$ | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].widget.lines[equal]` | step 4: Equality when $c_1 = 1$, $c_2 = 0$: that is $\mathbf{d} = \mathbf{v}_1$ | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].hints[0]` | hint (nudge): Write $\mathbf{d}$ in the eigenvector basis first. | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].hints[1]` | hint (point): $\mathbf{v}_1^T\mathbf{v}_2 = 0$ kills the cross terms. | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].hints[2]` | hint (step): Expand, bound by $\lambda_1$, then ask when the bound is reached. | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].feedback.correct` | The variance is a weighted average of the eigenvalues, so it peaks at $\lambda_1$. | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].feedback.generic` | Not quite right. Expand $\mathbf{d}$ in the eigenvectors before bounding. | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[8].explain.text` | In the eigenvector basis the variance is $\lambda_1c_1^2 + \lambda_2c_2^2$, an average of the eigenvalues weighted by $c_i^2$. It is largest when all… | correct | Rayleigh quotient argument (Jolliffe 1.1). |
| `screens[9].title` | Two banks | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].prose` | Two bank stocks, A and B, over six days. Their means are 0.3% and 0.2%. After demeaning, $\text{Var}(A) = \text{Var}(B) = 2.0$ and $\text{Cov}(A, B) … | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].question` | What share of the variance does PC1 explain? | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].widget.answer` | KEY 0.95 | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].widget.accept` | 95%: $\lambda = 2 \pm 1.8$, so $3.8 / 4$ | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].widget.wrong[half]` | SLIP 0.5 | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].widget.wrong[corr]` | SLIP 0.9 | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].hints[0]` | hint (nudge): For $\begin{pmatrix} a & b \\ b & a \end{pmatrix}$ the eigenvalues are $a + b$ and $a - b$. | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].hints[1]` | hint (point): Here $a = 2.0$ and $b = 1.8$. | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].hints[2]` | hint (step): $\lambda_1 = 3.8$, $\lambda_2 = 0.2$; $3.8 / 4.0 = 0.95$. | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].feedback.correct` | PC1 carries 95% of the variance. | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].feedback.generic` | Not quite right. Find both eigenvalues, then divide the larger by their sum. | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].feedback.byKey.half` | You split the variance evenly between two stocks. Most of it is the common move, $\lambda_1 = 3.8$. | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].feedback.byKey.corr` | 0.9 is the correlation. The share is $(1 + \rho)/2 = 0.95$. | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `screens[9].explain.text` | $\lambda_1 = 3.8$ is the common bank move; $\lambda_2 = 0.2$ is the A-minus-B spread. A pairs trader lives on that 5%. A hedger who shorts B against … | correct | Sample covariance (2 1.8; 1.8 2): eigenvalues 3.8, 0.2; share 0.95 = (1 + rho)/2. |
| `quiz[0].prose` | $\boldsymbol{\Sigma} = \begin{pmatrix} 4 & 0 \\ 0 & 1 \end{pmatrix}$ for two demeaned return series. | correct | 4/5. |
| `quiz[0].question` | What share of the variance does PC1 explain? | correct | 4/5. |
| `quiz[0].widget.answer` | KEY 0.8 | correct | 4/5. |
| `quiz[0].widget.accept` | 80%: $4/5$ | correct | 4/5. |
| `quiz[0].widget.wrong[root]` | SLIP 0.6667 | correct | 4/5. |
| `quiz[0].feedback.correct` | $4/5 = 80\%$, along the first axis. | correct | 4/5. |
| `quiz[0].feedback.generic` | Not quite right. Divide the largest eigenvalue by the trace. | correct | 4/5. |
| `quiz[0].feedback.byKey.root` | You used standard deviations, $2/3$. Use variances: $4/5$. | correct | 4/5. |
| `quiz[0].explain.text` | $\boldsymbol{\Sigma}$ is diagonal, so the axes are the PCs. PC1 is the first axis, with variance 4 of the total 5. | correct | 4/5. |
| `quiz[1].prose` | For $\boldsymbol{\Sigma} = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$, PC1 is $(0.894, 0.447)$ with $\lambda_1 = 6$. A colleague reads the 0.447 a… | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].question` | What is the correlation of B with the PC1 score? | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].widget.options[load].text` | option 0.447 | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].widget.options[load].why` | That is the loading, a weight in a unit vector. A correlation also scales by $\sqrt{\lambda_1}$ and by B's standard deviation. | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].widget.options[right].text` | KEY 0.775 | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].widget.options[ab].text` | option 0.632 | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].widget.options[ab].why` | 0.632 is the correlation between A and B, not between B and the score. | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].widget.options[one].text` | option 1 | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].widget.options[one].why` | B is only partly explained by PC1; PC2 carries the rest. | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].feedback.correct` | $0.447\sqrt6/\sqrt2 = 0.775$. | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].feedback.generic` | Not quite right. Use $\text{Cov}(\mathbf{x}, z_1) = \boldsymbol{\Sigma}\mathbf{v}_1 = \lambda_1\mathbf{v}_1$. | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[1].explain.text` | $\text{Cov}(B, z_1) = \lambda_1 \times 0.447 = 2.683$. Dividing by $\sqrt{\text{Var}(B)\,\text{Var}(z_1)} = \sqrt{2 \times 6}$ gives 0.775. Loadings … | correct | Cov(x, z1) = Sigma v1 = lambda1 v1; corr(B, z1) = 0.447 sqrt 6/sqrt 2 = 0.775 (Jolliffe 2.3); Monte Carlo in concepts-r2 script. |
| `quiz[2].prose` | PC1 is $\mathbf{v}_1 = (2, 1)/\sqrt5$. A demeaned day has returns $(3, 1)$. | correct | 7/sqrt 5. |
| `quiz[2].question` | What is its score on PC1? | correct | 7/sqrt 5. |
| `quiz[2].widget.answer` | KEY 3.13 | correct | 7/sqrt 5. |
| `quiz[2].widget.accept` | $7/\sqrt5 \approx 3.130$ | correct | 7/sqrt 5. |
| `quiz[2].widget.wrong[noroot]` | SLIP 7 | correct | 7/sqrt 5. |
| `quiz[2].widget.wrong[sum]` | SLIP 4 | correct | 7/sqrt 5. |
| `quiz[2].feedback.correct` | $7/\sqrt5 \approx 3.130$. | correct | 7/sqrt 5. |
| `quiz[2].feedback.generic` | Not quite right. Dot the day with the unit vector $\mathbf{v}_1$. | correct | 7/sqrt 5. |
| `quiz[2].feedback.byKey.noroot` | 7 uses $(2, 1)$, which is not a unit vector. Divide by $\sqrt5$. | correct | 7/sqrt 5. |
| `quiz[2].feedback.byKey.sum` | You added the returns. Weight them by the loadings. | correct | 7/sqrt 5. |
| `quiz[2].explain.text` | $z = (3 \times 2 + 1 \times 1)/\sqrt5 = 7/\sqrt5 = 3.130$. | correct | 7/sqrt 5. |
| `quiz[3].prose` | A demeaned data matrix $\mathbf{X}$ has 21 rows and singular values 10 and 4. | correct | 100/116. |
| `quiz[3].question` | What share of the variance does PC1 explain? | correct | 100/116. |
| `quiz[3].widget.answer` | KEY 0.8621 | correct | 100/116. |
| `quiz[3].widget.accept` | 86.2%: variances $100/20 = 5$ and $16/20 = 0.8$ | correct | 100/116. |
| `quiz[3].widget.wrong[nosq]` | SLIP 0.7143 | correct | 100/116. |
| `quiz[3].feedback.correct` | $5 / 5.8 = 86.2\%$. | correct | 100/116. |
| `quiz[3].feedback.generic` | Not quite right. Square the singular values before comparing them. | correct | 100/116. |
| `quiz[3].feedback.byKey.nosq` | You compared $10/14$. Variances are $s_i^2/(n - 1)$: compare $100/116$. | correct | 100/116. |
| `quiz[3].explain.text` | $\lambda_i = s_i^2/20$ gives 5 and 0.8. The $n - 1$ cancels in the share, so it is $100/116 = 86.2\%$. | correct | 100/116. |

## l12-yield-curve.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `summary.ideas[0]` | Demean, form the covariance, `eigh`, then sort descending: the columns are the principal components. | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `summary.ideas[1]` | On yield curve changes the first three are level (no sign change), slope (one) and curvature (two). | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `summary.ideas[2]` | Two or three components explain almost all the variance. Hedge a book against them, not against five yields. | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `summary.formula` | \text{share}_i = \frac{\lambda_i}{\lambda_1 + \cdots + \lambda_5} \| `vals / vals.sum()` after sorting. | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `summary.trap` | `eigh` returns the smallest eigenvalue first, and `eig` promises no order: sort before you read PC1. | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `objectives[0]` | Run PCA on yield curve changes in NumPy and name the factors. | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `objectives[1]` | Sort `eigh` output and fix eigenvector signs. | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `objectives[2]` | Use the first components to describe and hedge curve risk. | correct | Litterman and Scheinkman (1991), Common factors affecting bond returns; NumPy reference, linalg.eigh (ascending order) and linalg.eig (no order). |
| `screens[0].title` | Fifteen days of the curve | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].prose` | Each bar is the day's change in one gilt yield, from 2 years to 30 years, in basis points. Slide through the fifteen days. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].question` | On how many of the 15 days do all five yields move in the same direction? | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].widget.answer` | KEY 11 | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].widget.accept` | 11 (days 1, 2, 3, 5, 6, 7, 9, 10, 11, 12 and 13); 10 or 12 also accepted | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].widget.wrong[few]` | SLIP 3 | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].widget.wrong[all]` | SLIP 15 | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].hints[0]` | hint (nudge): A day counts when every bar is above zero, or every bar is below. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].hints[1]` | hint (point): Day 1 counts: all five bars are below zero. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].hints[2]` | hint (step): Only days 4, 8, 14 and 15 have bars on both sides of zero. That leaves 11. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].feedback.correct` | Most days the whole curve shifts one way. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].feedback.generic` | Not quite right. Step through each day and count those with every bar on one side of zero. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].feedback.byKey.few` | You may have counted only big moves. Small days count too, if all five bars share a sign. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].feedback.byKey.all` | Days 4, 8, 14 and 15 have bars on both sides of zero. Day 15 flattens the curve: short yields up, long yields down. | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[0].explain.text` | On 11 of 15 days the whole curve moved one way. Day 15 is different: the short end rose and the long end fell. PCA will separate those two kinds of m… | correct | 11 of the 15 rows have one sign (counted in script). |
| `screens[1].title` | Covariance and eigh | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].prose` | The matrix `X` holds the 15 days, one column per maturity. Complete `pca_eigen` so it returns the eigenvalues of the covariance matrix, largest first… | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].question` | Complete `pca_eigen(X)`. | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.solution` | solution code: pca_eigen(X): X = np.asarray(X, dtype=float) Xc = X - X.mean(axis=0) C = Xc.T @ Xc / (len(X) - 1) vals, vecs = np.linalg.eigh(C) order… | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.tests[0]` | test 1: [round(float(v), 4) for v in pca_eigen(X)[0]] expects [36.0779, 7.1616, 1.3558, 0.0925, 0.0235] | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.tests[1]` | test 2: [round(float(v), 4) for v in np.abs(pca_eigen(X)[1][:, 0])] expects [0.4184, 0.4265, 0.4389, 0.4539, 0.4944] | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.tests[2]` | test 3: list(pca_eigen(X)[1].shape) expects [5, 5] | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.tests[3]` | test 4: all(a >= b for a, b in zip(v, v[1:])) expects True | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.tests[4]` | test 5: [round(float(v), 4) for v in pca_eigen(Y)[0]] expects [3.222, 0.7112, 0.5622] | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.tests[5]` | test 6: [round(float(v), 4) for v in np.abs(pca_eigen(Y)[1][:, 0])] expects [0.6253, 0.7798, 0.0308] | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].widget.how` | Check runs 6 hidden tests on `X` and on a second data set. Each value is rounded to 4 decimal places and must match, a tolerance of 0.00005. The firs… | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].hints[0]` | hint (nudge): Demean with `X.mean(axis=0)`; it gives one mean per column. | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].hints[1]` | hint (point): `np.argsort(vals)` lists positions smallest first. Reverse it with `[::-1]`. | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].hints[2]` | hint (step): `Xc = X - X.mean(axis=0)`, `C = Xc.T @ Xc / (len(X) - 1)`, `order = np.argsort(vals)[::-1]`. | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].feedback.correct` | Eigenvalues 36.08, 7.16, 1.36, 0.09 and 0.02, largest first. | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].feedback.generic` | Some tests failed. Check the demeaning, the $n - 1$ and the order. | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[1].feedback.byKey.error` | Your code stopped with an error. Replace all three `...` lines. | misleading | Finding 2: leaving a `...` raises inside test 1, key test-1 (mutant run); `error` fires only on a load failure (AUTHORING, code widget keys). |
| `screens[1].explain.text` | The covariance is $\mathbf{X}_c^T\mathbf{X}_c/(n-1)$ after demeaning each column. `eigh` returns ascending eigenvalues, so the order is reversed. ```… | correct | Eigenvalues 36.0779, 7.1616, 1.3558, 0.0925, 0.0235 by an independent eigh in concepts-r2 script; 8 programs of mine under the page grader. |
| `screens[2].title` | Share of the variance | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].prose` | The total variance is the sum of the eigenvalues. Each component's share is its eigenvalue over that total. `pca_eigen` from the last screen is alrea… | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].question` | Complete `explained(X)` so it returns each component's share, largest first. | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].widget.solution` | solution code: explained(X): vals, vecs = pca_eigen(X) return vals / vals.sum()  | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].widget.tests[0]` | test 1: [round(float(v), 4) for v in explained(X)] expects [0.8069, 0.1602, 0.0303, 0.0021, 0.0005] | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].widget.tests[1]` | test 2: round(float(sum(explained(X))), 4) expects 1.0 | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].widget.tests[2]` | test 3: round(float(explained(X)[0] + explained(X)[1]), 4) expects 0.9671 | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].widget.tests[3]` | test 4: [round(float(v), 4) for v in explained(Y)] expects [0.7167, 0.1582, 0.1251] | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].widget.how` | Check runs 4 hidden tests. Values are rounded to 4 decimal places and must match, a tolerance of 0.00005. | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].hints[0]` | hint (nudge): A share is one eigenvalue divided by all of them added up. | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].hints[1]` | hint (point): `vals.sum()` is the total variance. | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].hints[2]` | hint (step): `return vals / vals.sum()` | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].feedback.correct` | 80.7%, 16.0%, 3.0%, 0.2% and 0.05%. | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].feedback.generic` | Some tests failed. Divide every eigenvalue by their sum. | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[2].feedback.byKey.error` | Your code stopped with an error. Replace the `...` with an expression. | misleading | Finding 2: as l12 s1. |
| `screens[2].explain.text` | `vals / vals.sum()` divides every eigenvalue by the trace. The first component carries 80.7% of the daily variance, the first two 96.7%. Five yields … | correct | Shares 0.8069, 0.1602, 0.0303, 0.0021, 0.0005. |
| `screens[3].title` | Which end is PC1 | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].prose` | A colleague skips the sorting step: ```python vals, vecs = np.linalg.eigh(C) pc1 = vecs[:, 0] ``` The table shows the `vals` that `eigh` returned for… | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].question` | What is the colleague's `pc1`? | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].widget.options[smallest].text` | KEY The component with the smallest variance, 0.0235 | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].widget.options[level].text` | option PC1, the level move | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].widget.options[level].why` | `eigh` sorts eigenvalues from smallest to largest. Column 0 is the least important component, not the most. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].widget.options[random].text` | option An arbitrary component: the order is not defined | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].widget.options[random].why` | That is true of `np.linalg.eig`, not `eigh`. `eigh` always returns ascending order, so column 0 is the smallest. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].widget.options[flip].text` | option PC1 with its sign flipped | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].widget.options[flip].why` | Signs can flip, but the order here is wrong too. Column 0 belongs to eigenvalue 0.0235. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].hints[0]` | hint (nudge): Read the eigenvalue in position 0. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].hints[1]` | hint (point): Position 0 holds the smallest eigenvalue. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].hints[2]` | hint (step): `vecs[:, 0]` goes with 0.0235, which explains 0.05% of the variance. PC1 is `vecs[:, -1]`. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].feedback.correct` | Column 0 of `eigh` is the smallest component. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].feedback.generic` | Not quite right. Look at which eigenvalue sits in position 0. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].feedback.byKey.level` | You assumed `eigh` sorts largest first. It sorts smallest first, so column 0 is noise. | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[3].explain.text` | `eigh` returns ascending eigenvalues, so PC1 is the last column. `np.linalg.eig` is worse on a covariance matrix: it promises no order and may return… | correct | eigh returns ascending eigenvalues (NumPy reference); eig returned complex arrays on rank-deficient covariance matrices in concepts-r2 script "l12 s3". |
| `screens[4].title` | Fix the signs | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].prose` | An eigenvector and its negative are equally valid, so a library may return either. To make loadings repeatable, flip each column so its largest-magni… | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].question` | Complete `loadings(X, k)` so it returns the first `k` components, one per column, with that sign rule. | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].widget.solution` | solution code: loadings(X, k=3): vals, vecs = pca_eigen(X) L = vecs[:, :k].copy() for j in range(k): i = np.argmax(np.abs(L[:, j])) if L[i, j] < 0: L… | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].widget.tests[0]` | test 1: np.round(loadings(X), 4).tolist() expects [[0.4184, -0.4474, 0.7345], [0.4265, -0.4927, -0.2779], [0.4389, -0.1422, -0.4791], [0.4539, 0.2717… | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].widget.tests[1]` | test 2: np.round(loadings(Y, 2), 4).tolist() expects [[0.6253, 0.3474], [0.7798, -0.2428], [-0.0308, 0.9057]] | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].widget.tests[2]` | test 3: all(L[np.argmax(np.abs(L[:, j])), j] > 0 for j in range(3)) expects True | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].widget.tests[3]` | test 4: list(loadings(X, 2).shape) expects [5, 2] | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].widget.how` | Check runs 4 hidden tests. Loadings are rounded to 4 decimal places and must match, a tolerance of 0.00005. | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].hints[0]` | hint (nudge): `np.abs(L[:, j])` gives the sizes in column j. | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].hints[1]` | hint (point): `np.argmax` returns the position of the largest one. | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].hints[2]` | hint (step): `i = np.argmax(np.abs(L[:, j]))`, then `L[:, j] = -L[:, j]` when `L[i, j] < 0`. | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].feedback.correct` | Every column now has a fixed sign. | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].feedback.generic` | Some tests failed. Find the largest \|loading\| in each column and make it positive. | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[4].feedback.byKey.error` | Your code stopped with an error. Replace both `...` lines. | misleading | Finding 2: as l12 s1. |
| `screens[4].explain.text` | Flipping a whole column changes nothing about the component, only how it is reported. A fixed rule makes results comparable across days and libraries… | correct | Loadings recomputed with the largest-magnitude-positive rule; 6 programs of mine under the page grader. |
| `screens[5].title` | Level, slope, curvature | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].prose` | The bars are the loadings your function returned. Slide between the first three components. Count how often each one changes sign along the curve. | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].question` | Name each component. | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].widget.slots[s1]` | KEY PC1 accepts ['level'] | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].widget.slots[s2]` | KEY PC2 accepts ['slope'] | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].widget.slots[s3]` | KEY PC3 accepts ['curve'] | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].hints[0]` | hint (nudge): Count the sign changes from 2y to 30y in each component. | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].hints[1]` | hint (point): PC2 is negative at the short end and positive at the long end. | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].hints[2]` | hint (step): PC1 has no sign change, PC2 one, PC3 two. | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].feedback.correct` | Level, slope, curvature: 81%, 16% and 3% of the variance. | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].feedback.generic` | Not quite right. Slide to each component and count the sign changes. | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[5].explain.text` | PC1 moves every yield the same way: a parallel shift. PC2 lifts the long end against the short end: steepening. PC3 bends the middle against both end… | correct | Sign changes 0, 1, 2 (Litterman and Scheinkman 1991). |
| `screens[6].prose` | Another library, run on the same data, reports PC1 with every loading negative. | correct | Sigma(-v) = lambda(-v). |
| `screens[6].question` | What does that tell you? | correct | Sigma(-v) = lambda(-v). |
| `screens[6].widget.options[same].text` | KEY Nothing new: it is the same level component with the opposite sign | correct | Sigma(-v) = lambda(-v). |
| `screens[6].widget.options[fall].text` | option This factor is about yields falling, not rising | correct | Sigma(-v) = lambda(-v). |
| `screens[6].widget.options[fall].why` | A component is a direction for both rises and falls. Its scores flip sign with it, so the product is unchanged. | correct | Sigma(-v) = lambda(-v). |
| `screens[6].widget.options[bug].text` | option One of the libraries has a bug | correct | Sigma(-v) = lambda(-v). |
| `screens[6].widget.options[bug].why` | Both answers are correct. $\boldsymbol{\Sigma}\mathbf{v} = \lambda\mathbf{v}$ holds for $-\mathbf{v}$ too. | correct | Sigma(-v) = lambda(-v). |
| `screens[6].hints[0]` | hint (nudge): Is $-\mathbf{v}$ an eigenvector when $\mathbf{v}$ is? | correct | Sigma(-v) = lambda(-v). |
| `screens[6].hints[1]` | hint (point): $\boldsymbol{\Sigma}(-\mathbf{v}) = \lambda(-\mathbf{v})$. | correct | Sigma(-v) = lambda(-v). |
| `screens[6].hints[2]` | hint (step): Flip every bar and you get your PC1. Scores flip too, so each day's fitted move is the same. | correct | Sigma(-v) = lambda(-v). |
| `screens[6].feedback.correct` | Same component; the sign is a convention. | correct | Sigma(-v) = lambda(-v). |
| `screens[6].feedback.generic` | Not quite right. Ask whether $-\mathbf{v}$ satisfies the eigenvector equation. | correct | Sigma(-v) = lambda(-v). |
| `screens[6].explain.text` | Your sign rule makes the largest loading positive, so you would flip this to match. That is the edge case PCA always has: a component is a line, not … | correct | Sigma(-v) = lambda(-v). |
| `screens[7].prose` | The pipeline you wrote computes $$\boldsymbol{\Sigma} = \mathbf{V}\boldsymbol{\Lambda}\mathbf{V}^T, \qquad \text{share}_i = \frac{\lambda_i}{\sum_j \… | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].question` | What share of the variance do level and slope explain together? | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].widget.answer` | KEY 0.9671 | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].widget.accept` | 96.7%: 80.7% plus 16.0% | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].widget.wrong[one]` | SLIP 0.8069 | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].feedback.correct` | $80.7\% + 16.0\% = 96.7\%$. | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].feedback.generic` | Not quite right. Add the shares of PC1 and PC2. | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].feedback.byKey.one` | That is PC1 alone. Add PC2's 16.0%. | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[7].explain.text` | Two numbers a day describe 96.7% of how five yields move. That is why desks quote curve risk as level and slope. | correct | 0.8069 + 0.1602 = 0.9671. |
| `screens[8].title` | Hedging a bond book | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].prose` | A gilt book loses money when yields rise. Its sensitivity column is the P&L in £ for a 1 bp rise at each maturity. A move of one unit of PC1 raises e… | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].question` | What is the book's P&L, in £, for a one-unit PC1 move? | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].widget.answer` | KEY -399 | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].widget.accept` | −£399: $\sum$ sensitivity × loading | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].widget.wrong[sum]` | SLIP -900 | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].widget.wrong[sign]` | SLIP 399 | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].hints[0]` | hint (nudge): P&L is each sensitivity times that yield's move, added up. | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].hints[1]` | hint (point): The 10y moves 0.44 bp and costs £300 per bp. | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].hints[2]` | hint (step): $-100(0.42) - 200(0.43) - 300(0.44) - 200(0.45) - 100(0.49) = -399$. | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].feedback.correct` | About −£399 per unit of PC1. | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].feedback.generic` | Not quite right. Multiply each sensitivity by its PC1 loading and add. | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].feedback.byKey.sum` | −£900 assumes every yield rises a full 1 bp. A unit of PC1 moves each yield by its loading, under 0.5 bp. | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].feedback.byKey.sign` | Yields rise in a positive PC1 move, and this book loses when yields rise. | correct | Exposure is s.v1 = -399, s.v2 = +63; yields: PCs 3 to 5 hold 3.3% of the variance; this book after a 2y/30y hedge keeps 10.7% of its P&L variance (concepts-r2 script "l12 s8"). |
| `screens[8].explain.text` | The book's PC1 exposure is −£399 per unit, and its PC2 exposure is +£63. Two hedges, say 2y and 30y futures, can set both to zero. What is left is ex… | imprecise | Finding 1: 3.3% is the share of yield variance in PCs 3 to 5, not what this hedged book keeps (10.7% of its P&L variance with the 2y/30y hedge the sentence proposes); concepts-r2 "l12 s8". |
| `quiz[0].prose` | `vals, vecs = np.linalg.eigh(C)` on a covariance matrix `C`. | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].question` | Which expression is PC1? | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].widget.options[last].text` | KEY `vecs[:, -1]` | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].widget.options[first].text` | option `vecs[:, 0]` | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].widget.options[first].why` | `eigh` sorts ascending, so column 0 has the smallest eigenvalue. | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].widget.options[row].text` | option `vecs[-1]` | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].widget.options[row].why` | That is the last row. Eigenvectors are the columns of `vecs`. | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].feedback.correct` | The last column has the largest eigenvalue. | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].feedback.generic` | Not quite right. `eigh` sorts ascending, and eigenvectors are columns. | correct | eigh ascending, eigenvectors in columns. |
| `quiz[0].explain.text` | `eigh` returns eigenvalues smallest first, with eigenvectors as columns. So `vecs[:, -1]` belongs to the largest eigenvalue. | correct | eigh ascending, eigenvectors in columns. |
| `quiz[1].prose` | A component has loadings $(0.55, -0.10, -0.60, -0.20, 0.50)$ on the 2y, 5y, 10y, 20y and 30y yields. | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].question` | Which name fits it? | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].widget.options[level].text` | option Level | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].widget.options[level].why` | Level has every loading the same sign. This one has both signs. | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].widget.options[slope].text` | option Slope | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].widget.options[slope].why` | Slope changes sign once. This one changes sign twice, from 2y to 5y and from 20y to 30y. | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].widget.options[curve].text` | KEY Curvature | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].feedback.correct` | Two sign changes: the ends against the middle. | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].feedback.generic` | Not quite right. Count the sign changes from 2y to 30y. | correct | Signs +, -, -, -, +: two changes. |
| `quiz[1].explain.text` | The signs run $+, -, -, -, +$: the ends move against the belly. That is curvature. | correct | Signs +, -, -, -, +: two changes. |
| `quiz[2].prose` | The eigenvalues of a yield-change covariance matrix are 40, 8, 1.5, 0.4 and 0.1. | correct | 48/50. |
| `quiz[2].question` | What share of the variance do the first two components explain? | correct | 48/50. |
| `quiz[2].widget.answer` | KEY 0.96 | correct | 48/50. |
| `quiz[2].widget.accept` | 96%: $48/50$ | correct | 48/50. |
| `quiz[2].widget.wrong[one]` | SLIP 0.8 | correct | 48/50. |
| `quiz[2].feedback.correct` | $48/50 = 96\%$. | correct | 48/50. |
| `quiz[2].feedback.generic` | Not quite right. Add the first two eigenvalues and divide by the total. | correct | 48/50. |
| `quiz[2].feedback.byKey.one` | That is PC1 alone, $40/50$. | correct | 48/50. |
| `quiz[2].explain.text` | The total is $40 + 8 + 1.5 + 0.4 + 0.1 = 50$. Level and slope carry 48 of it. | correct | 48/50. |
| `quiz[3].prose` | A component comes back as $(-0.20, 0.30, -0.93)$. Your rule makes the largest-magnitude loading positive. | correct | Flip the whole vector. |
| `quiz[3].question` | What do you report? | correct | Flip the whole vector. |
| `quiz[3].widget.options[flip].text` | KEY $(0.20, -0.30, 0.93)$ | correct | Flip the whole vector. |
| `quiz[3].widget.options[keep].text` | option $(-0.20, 0.30, -0.93)$ | correct | Flip the whole vector. |
| `quiz[3].widget.options[keep].why` | The largest magnitude is 0.93, and it is negative. The rule flips the column. | correct | Flip the whole vector. |
| `quiz[3].widget.options[abs].text` | option $(0.20, 0.30, 0.93)$ | correct | Flip the whole vector. |
| `quiz[3].widget.options[abs].why` | You took absolute values. That changes the direction; flip every sign together instead. | correct | Flip the whole vector. |
| `quiz[3].feedback.correct` | Flip the whole column. | correct | Flip the whole vector. |
| `quiz[3].feedback.generic` | Not quite right. Find the largest \|loading\|; if it is negative, flip every sign. | correct | Flip the whole vector. |
| `quiz[3].explain.text` | $\|-0.93\|$ is the largest, and it is negative, so multiply the whole vector by $-1$. Flipping every sign keeps the same component. | correct | Flip the whole vector. |

## review-3.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | $\mathbf{A} = \begin{pmatrix} 0 & 2 \\ -1 & 0 \end{pmatrix}$ has no real eigenvalues: they are $\pm 1.414i$. | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].question` | What is its largest singular value $\sigma_1$? | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].widget.answer` | KEY 2 | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].widget.accept` | 2 exactly | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].widget.wrong[noroot]` | SLIP 4 | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].widget.wrong[eig]` | SLIP 1.414 | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].feedback.correct` | $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 1 & 0 \\ 0 & 4 \end{pmatrix}$, so $\sigma_1 = 2$. | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].feedback.generic` | Not quite right. Find $\mathbf{A}^T\mathbf{A}$ and take square roots of its eigenvalues. | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].feedback.byKey.noroot` | 4 is an eigenvalue of $\mathbf{A}^T\mathbf{A}$. Take its square root. | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].feedback.byKey.eig` | 1.414 is the size of the complex eigenvalues. Singular values come from $\mathbf{A}^T\mathbf{A}$. | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[0].explain.text` | The columns of $\mathbf{A}$ are $(0, -1)$ and $(2, 0)$, so $\mathbf{A}^T\mathbf{A} = \operatorname{diag}(1, 4)$. Then $\sigma = 2, 1$. A matrix with … | correct | A^T A = diag(1,4): sigma 2, 1; eigenvalues +- sqrt 2 i. |
| `items[1].prose` | $\mathbf{A} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$, so $\mathbf{A}\mathbf{v}_1 = \sigma_1\mathbf{u}_1$. | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].question` | Which of these also holds? | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].widget.options[right].text` | KEY $\mathbf{A}^T\mathbf{u}_1 = \sigma_1\mathbf{v}_1$ | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].widget.options[swap].text` | option $\mathbf{A}\mathbf{u}_1 = \sigma_1\mathbf{v}_1$ | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].widget.options[swap].why` | $\mathbf{A}$ acts on input directions $\mathbf{v}_i$. Going back from $\mathbf{u}_1$ needs $\mathbf{A}^T$. | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].widget.options[eig].text` | option $\mathbf{A}\mathbf{v}_1 = \sigma_1\mathbf{v}_1$ | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].widget.options[eig].why` | That would make $\mathbf{v}_1$ an eigenvector. In general $\mathbf{A}$ turns $\mathbf{v}_1$ into a different direction, $\mathbf{u}_1$. | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].widget.options[tv].text` | option $\mathbf{A}^T\mathbf{v}_1 = \sigma_1\mathbf{u}_1$ | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].widget.options[tv].why` | $\mathbf{A}^T = \mathbf{V}\boldsymbol{\Sigma}\mathbf{U}^T$ acts on the $\mathbf{u}_i$, not the $\mathbf{v}_i$. | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].feedback.correct` | $\mathbf{A}^T = \mathbf{V}\boldsymbol{\Sigma}\mathbf{U}^T$ sends $\mathbf{u}_1$ to $\sigma_1\mathbf{v}_1$. | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].feedback.generic` | Not quite right. Transpose the SVD and read it right to left. | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[1].explain.text` | Transposing gives $\mathbf{A}^T = \mathbf{V}\boldsymbol{\Sigma}\mathbf{U}^T$. It turns $\mathbf{u}_1$ onto the first axis, stretches by $\sigma_1$, a… | correct | A^T = V Sigma U^T; Monte Carlo in concepts-r2 script. |
| `items[2].prose` | A matrix has singular values 6, 3 and 2. | correct | 36/49. |
| `items[2].question` | What share of the energy does its best rank-1 approximation keep? | correct | 36/49. |
| `items[2].widget.answer` | KEY 0.7347 | correct | 36/49. |
| `items[2].widget.accept` | 73.5%: $36/49$ | correct | 36/49. |
| `items[2].widget.wrong[nosq]` | SLIP 0.5455 | correct | 36/49. |
| `items[2].feedback.correct` | $36/49 = 73.5\%$. | correct | 36/49. |
| `items[2].feedback.generic` | Not quite right. Divide $\sigma_1^2$ by the sum of all $\sigma_i^2$. | correct | 36/49. |
| `items[2].feedback.byKey.nosq` | You divided $6$ by $11$. Energy uses squares: $36/49$. | correct | 36/49. |
| `items[2].explain.text` | The energy is $36 + 9 + 4 = 49$, and $\mathbf{A}_1$ keeps $\sigma_1^2 = 36$ of it. This is a share of squared entries, not the share of variance that… | correct | 36/49. |
| `items[3].prose` | The same matrix, with singular values 6, 3 and 2. | correct | sigma3^2 = 4. |
| `items[3].question` | What is the error energy of its best rank-2 approximation? | correct | sigma3^2 = 4. |
| `items[3].widget.answer` | KEY 4 | correct | sigma3^2 = 4. |
| `items[3].widget.accept` | 4: $\sigma_3^2$ | correct | sigma3^2 = 4. |
| `items[3].widget.wrong[nosq]` | SLIP 2 | correct | sigma3^2 = 4. |
| `items[3].widget.wrong[two]` | SLIP 13 | correct | sigma3^2 = 4. |
| `items[3].widget.wrong[kept]` | SLIP 45 | correct | sigma3^2 = 4. |
| `items[3].feedback.correct` | Only $\sigma_3 = 2$ is dropped, so the error energy is 4. | correct | sigma3^2 = 4. |
| `items[3].feedback.generic` | Not quite right. Square the singular values that rank 2 drops and add them. | correct | sigma3^2 = 4. |
| `items[3].feedback.byKey.nosq` | 2 is $\sigma_3$ itself. Energy is its square. | correct | sigma3^2 = 4. |
| `items[3].feedback.byKey.two` | 13 drops two pieces. Rank 2 keeps two and drops one. | correct | sigma3^2 = 4. |
| `items[3].feedback.byKey.kept` | 45 is the kept energy. | correct | sigma3^2 = 4. |
| `items[3].explain.text` | By Eckart–Young the best rank-2 error is $\sigma_3^2 = 4$, which is $4/49 = 8.2\%$ of the energy. No other rank-2 matrix gets closer. | correct | sigma3^2 = 4. |
| `items[4].prose` | Two demeaned return series have $\boldsymbol{\Sigma} = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$. | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].question` | What share of the variance does PC1 explain? | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].widget.answer` | KEY 0.6667 | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].widget.accept` | 66.7%: eigenvalues 4 and 2, so $4/6$ | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].widget.wrong[half]` | SLIP 0.5 | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].widget.wrong[sq]` | SLIP 0.8 | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].feedback.correct` | $\lambda = 3 \pm 1$, so $4/6 = 66.7\%$. | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].feedback.generic` | Not quite right. Find both eigenvalues, then divide the larger by their sum. | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].feedback.byKey.half` | Equal variances do not mean an equal split. The correlation makes the common move bigger: $\lambda_1 = 4$. | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].feedback.byKey.sq` | You squared the eigenvalues. They are variances already. | correct | Eigenvalues 4, 2: 4/6. |
| `items[4].explain.text` | PC1 is $(1, 1)/\sqrt2$ with variance $3 + 1 = 4$; PC2 is $(1, -1)/\sqrt2$ with variance 2. The total is the trace, 6. This is the share of variance; … | correct | Eigenvalues 4, 2: 4/6. |
| `items[5].prose` | An analyst runs PCA on daily returns of two stocks that both rallied hard all month. She forms $\mathbf{X}^T\mathbf{X}/(n-1)$ from the raw returns. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].question` | What does her first component mostly capture? | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].widget.options[mean].text` | KEY The direction from the origin to the average day | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].widget.options[co].text` | option How the two stocks move together day to day | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].widget.options[co].why` | That is what PC1 captures after demeaning. Without it, the large mean adds $\tfrac{n}{n-1}\boldsymbol{\mu}\boldsymbol{\mu}^T$, which dominates. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].widget.options[none].text` | option Nothing changes: the mean cancels in the covariance | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].widget.options[none].why` | The mean only cancels if you subtract it. Raw $\mathbf{X}^T\mathbf{X}$ keeps it. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].feedback.correct` | Without demeaning, PC1 chases the mean. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].feedback.generic` | Not quite right. Ask what raw $\mathbf{X}^T\mathbf{X}$ contains beyond the covariance. | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[5].explain.text` | Raw $\mathbf{X}^T\mathbf{X}/(n-1) = \boldsymbol{\Sigma} + \tfrac{n}{n-1}\boldsymbol{\mu}\boldsymbol{\mu}^T$. A large mean makes the second term domin… | correct | Raw X^T X/(n - 1) = Sigma + n/(n - 1) mu mu^T (Jolliffe 3.5). |
| `items[6].prose` | ```python vals, vecs = np.linalg.eigh(C) ``` `C` is a $5 \times 5$ covariance matrix. | correct | NumPy reference: eigh ascending, columns. |
| `items[6].question` | Which expression holds the PC1 loadings? | correct | NumPy reference: eigh ascending, columns. |
| `items[6].widget.options[last].text` | KEY `vecs[:, -1]` | correct | NumPy reference: eigh ascending, columns. |
| `items[6].widget.options[first].text` | option `vecs[:, 0]` | correct | NumPy reference: eigh ascending, columns. |
| `items[6].widget.options[first].why` | `eigh` sorts ascending, so column 0 is the smallest component. | correct | NumPy reference: eigh ascending, columns. |
| `items[6].widget.options[row].text` | option `vecs[-1]` | correct | NumPy reference: eigh ascending, columns. |
| `items[6].widget.options[row].why` | That is a row. Eigenvectors are the columns. | correct | NumPy reference: eigh ascending, columns. |
| `items[6].widget.options[vals].text` | option `vals[-1]` | correct | NumPy reference: eigh ascending, columns. |
| `items[6].widget.options[vals].why` | That is the eigenvalue, PC1's variance, not its loadings. | correct | NumPy reference: eigh ascending, columns. |
| `items[6].feedback.correct` | The last column goes with the largest eigenvalue. | correct | NumPy reference: eigh ascending, columns. |
| `items[6].feedback.generic` | Not quite right. `eigh` sorts ascending, and eigenvectors are columns. | correct | NumPy reference: eigh ascending, columns. |
| `items[6].explain.text` | `eigh` returns eigenvalues smallest first, with eigenvectors in the columns of `vecs`. PC1 is the last column. | correct | NumPy reference: eigh ascending, columns. |
| `items[7].prose` | A component of yield curve changes has loadings $(-0.60, -0.35, 0.05, 0.40, 0.58)$ on the 2y, 5y, 10y, 20y and 30y yields. | correct | Signs -, -, +, +, +: one change. |
| `items[7].question` | Which name fits it? | correct | Signs -, -, +, +, +: one change. |
| `items[7].widget.options[level].text` | option Level | correct | Signs -, -, +, +, +: one change. |
| `items[7].widget.options[level].why` | Level has all loadings of one sign. This one has both. | correct | Signs -, -, +, +, +: one change. |
| `items[7].widget.options[slope].text` | KEY Slope | correct | Signs -, -, +, +, +: one change. |
| `items[7].widget.options[curve].text` | option Curvature | correct | Signs -, -, +, +, +: one change. |
| `items[7].widget.options[curve].why` | Curvature changes sign twice. This one changes once, between 5y and 10y. | correct | Signs -, -, +, +, +: one change. |
| `items[7].feedback.correct` | One sign change: short end against long end. | correct | Signs -, -, +, +, +: one change. |
| `items[7].feedback.generic` | Not quite right. Count the sign changes from 2y to 30y. | correct | Signs -, -, +, +, +: one change. |
| `items[7].explain.text` | The signs run $-, -, +, +, +$: one change. A positive score lifts the long end and lowers the short end, a steepening. | correct | Signs -, -, +, +, +: one change. |
| `items[8].prose` | A demeaned data matrix $\mathbf{X}$ has 17 rows and two columns. Its singular values are 12 and 4. | correct | 144/160. |
| `items[8].question` | What share of the variance does PC1 explain? | correct | 144/160. |
| `items[8].widget.answer` | KEY 0.9 | correct | 144/160. |
| `items[8].widget.accept` | 90%: variances $144/16 = 9$ and $16/16 = 1$ | correct | 144/160. |
| `items[8].widget.wrong[nosq]` | SLIP 0.75 | correct | 144/160. |
| `items[8].feedback.correct` | $9/10 = 90\%$. | correct | 144/160. |
| `items[8].feedback.generic` | Not quite right. Variances are $\sigma_i^2/(n-1)$. | correct | 144/160. |
| `items[8].feedback.byKey.nosq` | You compared $12/16$. Square the singular values first: $144/160$. | correct | 144/160. |
| `items[8].explain.text` | $\lambda_i = \sigma_i^2/(n-1)$ gives 9 and 1. The factor $n - 1$ cancels in the share, which is $144/160 = 90\%$. | correct | 144/160. |
| `items[9].prose` | $\mathbf{A} = \begin{pmatrix} 1 & 1 \\ 1 & -1 \\ 1 & 1 \end{pmatrix}$ is $3 \times 2$. | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].question` | What is its smaller singular value $\sigma_2$? | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].widget.answer` | KEY 1.414 | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].widget.accept` | $\sqrt2 \approx 1.414$ | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].widget.wrong[noroot]` | SLIP 2 | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].widget.wrong[zero]` | SLIP 0 | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].feedback.correct` | $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ has eigenvalues 4 and 2, so $\sigma_2 = \sqrt2$. | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].feedback.generic` | Not quite right. Form the $2 \times 2$ matrix $\mathbf{A}^T\mathbf{A}$ and take square roots of its eigenvalues. | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].feedback.byKey.noroot` | 2 is an eigenvalue of $\mathbf{A}^T\mathbf{A}$ (and also $\sigma_1$). Take the square root of the smaller eigenvalue, 2. | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].feedback.byKey.zero` | The columns are independent, so neither singular value is 0. The zero eigenvalue belongs to the $3 \times 3$ matrix $\mathbf{A}\mathbf{A}^T$. | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |
| `items[9].explain.text` | Column dot products give $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$, with eigenvalues $3 \pm 1$. So $\sigma_1 = 2$ and $… | correct | A^T A = (3 1; 1 3): 4, 2; sigma2 = sqrt 2. |

## homework-3.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | $\mathbf{S} = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ is symmetric with eigenvalues 3 and $-1$. | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].question` | What is its smaller singular value $\sigma_2$? | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].widget.answer` | KEY 1 | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].widget.accept` | 1 | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].widget.wrong[neg]` | SLIP -1 | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].widget.wrong[sq]` | SLIP 9 | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].feedback.correct` | $\sigma_2 = \|-1\| = 1$. | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].feedback.generic` | Not quite right. For a symmetric matrix, the singular values are the sizes of the eigenvalues. | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].feedback.byKey.neg` | Singular values are lengths and never negative. The sign of $-1$ goes into $\mathbf{U}$. | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].feedback.byKey.sq` | 9 is an eigenvalue of $\mathbf{S}^2$. Take square roots: 3 and 1. | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[0].explain.text` | $\mathbf{S}^T\mathbf{S} = \mathbf{S}^2$ has eigenvalues $9$ and $1$, so $\sigma = 3, 1$. Here $\mathbf{V} = \mathbf{Q}$ and $\mathbf{U}$ is $\mathbf{… | correct | Singular values are \|eigenvalues\| for a symmetric matrix; U = Q with one column negated (numpy check). |
| `items[1].prose` | $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \\ 1 & -1 \end{pmatrix}$. | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].question` | Fill in $\mathbf{A}^T\mathbf{A}$ and the two singular values, to 3 decimal places where needed. | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].widget.rows[0][1]` | KEY cell $(\mathbf{A}^T\mathbf{A})_{11}$ = 6 | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].widget.rows[1][1]` | KEY cell $(\mathbf{A}^T\mathbf{A})_{12}$ = 3 | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].widget.rows[2][1]` | KEY cell $(\mathbf{A}^T\mathbf{A})_{22}$ = 6 | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].widget.rows[3][1]` | KEY cell $\sigma_1$ = 3 | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].widget.rows[4][1]` | KEY cell $\sigma_2$ = 1.732 | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].feedback.correct` | $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 6 & 3 \\ 3 & 6 \end{pmatrix}$, eigenvalues 9 and 3, so $\sigma = 3$ and $\sqrt3$. | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].feedback.generic` | Not quite right. Dot the columns of $\mathbf{A}$, then take square roots of the eigenvalues. | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].feedback.byKey.r1c1` | The off-diagonal entry is $(2,1,1)\cdot(1,2,-1) = 2 + 2 - 1$. | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].feedback.byKey.r3c1` | $\sigma_1$ is the square root of the larger eigenvalue, $6 + 3 = 9$. | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].feedback.byKey.r4c1` | $\sigma_2$ is the square root of $6 - 3 = 3$. | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[1].explain.text` | The columns $(2,1,1)$ and $(1,2,-1)$ have squared lengths 6 and dot product 3. The eigenvalues of $\begin{pmatrix} 6 & 3 \\ 3 & 6 \end{pmatrix}$ are … | correct | A^T A = (6 3; 3 6): 9, 3; sigma 3, sqrt 3. |
| `items[2].prose` | Show that the right singular vectors are eigenvectors of $\mathbf{A}^T\mathbf{A}$, with eigenvalues $\sigma_i^2$. Start from $\mathbf{A} = \mathbf{U}… | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].question` | Put the lines of the derivation in order. | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].widget.answer` | KEY ['sub', 'rev', 'uu', 'mulv', 'col'] | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].widget.lines[sub]` | step 1: $\mathbf{A}^T\mathbf{A} = (\mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T)^T(\mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T)$: substitute the SVD | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].widget.lines[rev]` | step 2: $= \mathbf{V}\boldsymbol{\Sigma}^T\mathbf{U}^T\mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T$: the transpose of a product reverses the order | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].widget.lines[uu]` | step 3: $= \mathbf{V}\boldsymbol{\Sigma}^T\boldsymbol{\Sigma}\mathbf{V}^T$: $\mathbf{U}^T\mathbf{U} = \mathbf{I}$ | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].widget.lines[mulv]` | step 4: $\mathbf{A}^T\mathbf{A}\mathbf{V} = \mathbf{V}\boldsymbol{\Sigma}^T\boldsymbol{\Sigma}$: multiply on the right by $\mathbf{V}$ and use $\math… | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].widget.lines[col]` | step 5: $\mathbf{A}^T\mathbf{A}\mathbf{v}_i = \sigma_i^2\mathbf{v}_i$: read column $i$; $\boldsymbol{\Sigma}^T\boldsymbol{\Sigma}$ is diagonal with e… | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].feedback.correct` | Each line uses one fact about transposes or orthogonal matrices. | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].feedback.generic` | Not quite right. Substitute, reverse the transpose, cancel $\mathbf{U}$, then multiply by $\mathbf{V}$. | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].feedback.byKey.mulv` | Multiplying by $\mathbf{V}$ only helps once $\mathbf{U}$ has cancelled. | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].feedback.byKey.col` | Reading off columns is the last step. | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[2].explain.text` | $\mathbf{A}^T\mathbf{A} = \mathbf{V}(\boldsymbol{\Sigma}^T\boldsymbol{\Sigma})\mathbf{V}^T$ is an eigendecomposition of a symmetric matrix. Its eigen… | correct | Strang 7.1 to 7.2: A^T A = V Sigma^T Sigma V^T. |
| `items[3].prose` | $\mathbf{D} = \begin{pmatrix} 1 & 0 \\ 0 & t \end{pmatrix}$ with $t > 1$. | correct | t^2/(1 + t^2). |
| `items[3].question` | Write the share of the energy kept by the best rank-1 approximation $\mathbf{D}_1$, in terms of $t$. | correct | t^2/(1 + t^2). |
| `items[3].widget.answer` | KEY \frac{t^2}{1+t^2} | correct | t^2/(1 + t^2). |
| `items[3].widget.accept` | accepted forms: t^2/(1+t^2); t^2/(t^2+1); 1-1/(1+t^2) | correct | t^2/(1 + t^2). |
| `items[3].widget.wrong[nosq]` | SLIP \frac{t}{1+t} | correct | t^2/(1 + t^2). |
| `items[3].widget.wrong[small]` | SLIP \frac{1}{1+t^2} | correct | t^2/(1 + t^2). |
| `items[3].feedback.correct` | $\dfrac{t^2}{1 + t^2}$. | correct | t^2/(1 + t^2). |
| `items[3].feedback.generic` | Not quite right. $\sigma_1 = t$ is kept; divide its square by the total energy. | correct | t^2/(1 + t^2). |
| `items[3].feedback.byKey.nosq` | You used $\sigma_i$ instead of $\sigma_i^2$. Energy is the sum of squares. | correct | t^2/(1 + t^2). |
| `items[3].feedback.byKey.small` | That is the share kept by the smaller piece, the one rank 1 drops. | correct | t^2/(1 + t^2). |
| `items[3].explain.text` | Since $t > 1$, $\sigma_1 = t$ and $\sigma_2 = 1$. The energy is $t^2 + 1$, of which $\mathbf{D}_1$ keeps $t^2$. As $t$ grows the share tends to 1; at… | correct | t^2/(1 + t^2). |
| `items[4].prose` | Four stocks have correlation 0.5 between every pair and 1 on the diagonal. | correct | 6.25/7. |
| `items[4].question` | What share of the energy of the correlation matrix does the one-factor approximation keep? | correct | 6.25/7. |
| `items[4].widget.answer` | KEY 0.8929 | correct | 6.25/7. |
| `items[4].widget.accept` | 89.3%: $2.5^2/(2.5^2 + 3 \times 0.5^2) = 6.25/7$ | correct | 6.25/7. |
| `items[4].widget.wrong[var]` | SLIP 0.625 | correct | 6.25/7. |
| `items[4].widget.wrong[quarter]` | SLIP 0.25 | correct | 6.25/7. |
| `items[4].feedback.correct` | $6.25/7 = 89.3\%$ of the energy, the share of squared entries. PCA's share of variance for PC1 is $2.5/4$, or 62.5%: a different measure. | correct | 6.25/7. |
| `items[4].feedback.generic` | Not quite right. Find the singular values from a row sum and the trace, then square them. | correct | 6.25/7. |
| `items[4].feedback.byKey.var` | $2.5/4 = 62.5\%$ divides by the trace without squaring. That is PC1's share of variance in PCA; the energy share asked here uses $\sigma_i^2$. | correct | 6.25/7. |
| `items[4].feedback.byKey.quarter` | One of four factors is not one quarter of the energy. The market factor dominates. | correct | 6.25/7. |
| `items[4].explain.text` | Each row sums to $1 + 3 \times 0.5 = 2.5$, so $\sigma_1 = 2.5$. The trace is 4, so the other three share $1.5$: each is 0.5. Energy $= 6.25 + 3 \time… | correct | 6.25/7. |
| `items[5].prose` | Two stocks have $\boldsymbol{\Sigma} = \begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix}$ in daily $\%^2$. PC2 is $(1, -1)/\sqrt2$ with $\lambda_2 = 2$. | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].question` | What is the variance of the spread $A - B$? | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].widget.answer` | KEY 4 | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].widget.accept` | 4: $4 + 4 - 2 \times 2$, or $2\lambda_2$ | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].widget.wrong[lam]` | SLIP 2 | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].widget.wrong[plus]` | SLIP 12 | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].feedback.correct` | $\text{Var}(A - B) = 4 + 4 - 4 = 4$. | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].feedback.generic` | Not quite right. Use $\text{Var}(A - B) = \text{Var}(A) + \text{Var}(B) - 2\,\text{Cov}(A, B)$. | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].feedback.byKey.lam` | 2 is the variance of the PC2 score, $(A - B)/\sqrt2$. The spread $A - B$ is $\sqrt2$ times that, so its variance is twice as big. | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].feedback.byKey.plus` | You added the covariance term. It enters with a minus sign for a difference. | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[5].explain.text` | $A - B = \sqrt2 \times z_2$, with $z_2$ the PC2 score, so $\text{Var}(A - B) = 2\lambda_2 = 4$. The spread carries only the small component, yet here… | correct | Var(A - B) = 4 + 4 - 4 = 4 = 2 lambda2; 2 sigma^2 (1 - rho) < sigma^2 iff rho > 0.5. |
| `items[6].prose` | `C` is a $5 \times 5$ covariance matrix of yield changes. | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].question` | Which line reliably gives PC1's loadings as a real vector? | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].widget.options[eigh].text` | KEY `np.linalg.eigh(C)[1][:, -1]` | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].widget.options[eig0].text` | option `np.linalg.eig(C)[1][:, 0]` | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].widget.options[eig0].why` | `eig` promises no order, and on a covariance matrix it may return a complex array. Column 0 need not be PC1. | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].widget.options[eighrow].text` | option `np.linalg.eigh(C)[1][-1]` | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].widget.options[eighrow].why` | That is the last row. Eigenvectors are columns. | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].widget.options[eigh0].text` | option `np.linalg.eigh(C)[1][:, 0]` | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].widget.options[eigh0].why` | `eigh` sorts ascending, so column 0 is the smallest component. | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].feedback.correct` | `eigh` is for symmetric matrices, sorted ascending: take the last column. | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].feedback.generic` | Not quite right. Use `eigh`, and remember its order. | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[6].explain.text` | `eigh` uses the symmetry, returns real values, and sorts eigenvalues ascending. So PC1 is the last column. Fix its sign before you report it. | correct | NumPy reference: eigh for symmetric input, ascending. |
| `items[7].prose` | `np.linalg.svd(A, full_matrices=False)` returns `U`, the singular values `s` (largest first) and `Vt`, the transpose of $\mathbf{V}$. | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].question` | Complete `low_rank(A, k)` so it returns the best rank-`k` approximation of `A`. | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.solution` | solution code: low_rank(A, k): A = np.asarray(A, dtype=float) U, s, Vt = np.linalg.svd(A, full_matrices=False) return U[:, :k] @ np.diag(s[:k]) @ Vt[… | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.tests[0]` | test 1: np.round(low_rank(A, 1), 4).tolist() expects [[4.0, 2.0, 4.0], [8.0, 4.0, 8.0], [8.0, 4.0, 8.0]] | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.tests[1]` | test 2: np.round(low_rank(A, 2), 4).tolist() expects [[6.0, 6.0, 0.0], [9.0, 6.0, 6.0], [6.0, -0.0, 12.0]] | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.tests[2]` | test 3: np.round(low_rank(A, 3), 4).tolist() expects [[6.4, 5.6, -0.2], [8.6, 6.4, 6.2], [6.2, -0.2, 11.9]] | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.tests[3]` | test 4: round(float(((np.array(A) - low_rank(A, 1)) ** 2).sum()), 4) expects 81.81 | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.tests[4]` | test 5: np.round(low_rank([[2, 1], [1, 2], [1, -1]], 1), 4).tolist() expects [[1.5, 1.5], [1.5, 1.5], [-0.0, -0.0]] | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.tests[5]` | test 6: int(np.linalg.matrix_rank(low_rank([[2, 1], [1, 2], [1, -1]], 1))) expects 1 | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].widget.how` | Check runs 6 hidden tests, on the $3 \times 3$ matrix from the lesson and on a $3 \times 2$ matrix. Values are rounded to 4 decimal places and must m… | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].feedback.correct` | Keep the first `k` columns of `U`, values of `s` and rows of `Vt`. | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].feedback.generic` | Some tests failed. Slice the first `k` pieces and multiply them back together. | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[7].feedback.byKey.error` | Your code stopped with an error. Replace the `...` with a matrix product. | misleading | Finding 2: `return ...` raises inside test 1 (mutant run), key test-1. |
| `items[7].explain.text` | Keep the first `k` columns of `U`, values of `s` and rows of `Vt`. Multiplying them back gives $\mathbf{A}_k$. ```python return U[:, :k] @ np.diag(s[… | correct | Truncated SVD (Eckart-Young); every test value recomputed in concepts-r2 script; 8 programs of mine under the page grader. |
| `items[8].title` | Hedging a gilt book with two components | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].prompt` | PCA of 15 days of gilt yield changes gave eigenvalues 36.08, 7.16, 1.36, 0.09 and 0.02. The yields are the 2y, 5y, 10y, 20y and 30y, in bp. To 2 deci… | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].model[0]` | **(a)** $e_1 = -100(0.42) - 200(0.43) - 300(0.44) - 200(0.45) - 100(0.49) = -42 - 86 - 132 - 90 - 49 = -399$ £ per unit of PC1. $e_2 = -100(-0.45) - … | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].model[1]` | **(b)** P&L from the two components is $e_1z_1 + e_2z_2$ with $z_1, z_2$ uncorrelated. Its variance is $\lambda_1e_1^2 + \lambda_2e_2^2 = 36.08(399^2… | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].model[2]` | **(c)** The 2y position adds $0.42a$ to $e_1$ and $-0.45a$ to $e_2$; the 30y adds $0.49b$ and $0.68b$. Set both totals to zero: $$\begin{aligned} 0.4… | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].model[3]` | **(d)** Five yields move together, so five separate hedges would hedge the same level move five times, with five instruments. PC1 and PC2 explain $(3… | imprecise | Finding 1: the 96.7% is a share of yield variance; the model answer's own 2y/30y hedge leaves 10.7% of this book's P&L variance (concepts-r2 "l12 s8"). |
| `items[8].model[4]` | - Curvature and the smaller components carry 3.3% of the variance, and the hedged book stays exposed to them. - The loadings come from only 15 days a… | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].rubric[0]` | 2 pt: Computes $e_1 = -399$ and $e_2 = 63$ (allow small rounding) as dot products of sensitivities with loadings. | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].rubric[1]` | 2 pt: Uses $\lambda_1e_1^2 + \lambda_2e_2^2$ for the variance, citing uncorrelated scores, and gets about £2,400. | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].rubric[2]` | 3 pt: Sets up the two hedge equations correctly and solves them, $a \approx 597$ and $b \approx 302$, with a check. | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].rubric[3]` | 2 pt: Explains why two components suffice, citing the 96.7% share or the common level move. | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |
| `items[8].rubric[4]` | 1 pt: Names at least two remaining risks, such as PC3, unstable loadings or basis. | correct | e1 = -399, e2 = 63; variance 5,772,390; a = 597, b = 302.5 by Cramer; all recomputed in concepts-r2 script "h3 longform". |

## problems-3.json

| JSON path | Claim (short) | Verdict | Basis |
|---|---|---|---|
| `items[0].prose` | A shop chain records this week's change in sales, in units, of two products at three branches. Rows are branches and columns are products: $\mathbf{A… | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].question` | Find the off-diagonal entry of $\mathbf{A}^T\mathbf{A}$. Give a whole number. | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].widget.answer` | KEY 21 | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].widget.wrong[diagonal-or-sign]` | SLIP 29 | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].widget.wrong[aat]` | SLIP 24 | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].feedback.correct` | The off-diagonal entry dots column 1 with column 2: $4 \times 4 + 3 \times 3 + 2 \times (-2) = 16 + 9 - 4 = 21$. | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].feedback.generic` | Not quite. Dot the first column of $\mathbf{A}$ with the second. | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].feedback.byKey.diagonal-or-sign` | That is $16 + 9 + 4$: either a diagonal entry, or the off-diagonal one with the sign of $2 \times (-2)$ dropped. | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].feedback.byKey.aat` | That is an entry of $\mathbf{A}\mathbf{A}^T$, rows dotted with rows. $\mathbf{A}^T\mathbf{A}$ dots the two columns. | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[0].explain.text` | Entry $(i, j)$ of $\mathbf{A}^T\mathbf{A}$ is column $i$ dotted with column $j$. So $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 29 & 21 \\ 21 & 29 \end… | correct | Column 1 . column 2 = 16 + 9 - 4. |
| `items[0].parts[1].question` | Using the off-diagonal 21 from part 1, $\mathbf{A}^T\mathbf{A} = \begin{pmatrix} 29 & 21 \\ 21 & 29 \end{pmatrix}$. Find both of its eigenvalues. Typ… | correct | 29 +- 21. |
| `items[0].parts[1].widget.answers` | KEY [50, 8] | correct | 29 +- 21. |
| `items[0].parts[1].widget.wrong[entries]` | SLIP 29, 21 | correct | 29 +- 21. |
| `items[0].parts[1].widget.wrong[carried]` | SLIP 58, 0 | correct | 29 +- 21. |
| `items[0].parts[1].feedback.correct` | $\mathbf{A}^T\mathbf{A}(1, 1) = (50, 50)$ and $\mathbf{A}^T\mathbf{A}(1, -1) = (8, -8)$. So the eigenvalues are 50 and 8, and $\sigma_1 = \sqrt{50}$,… | correct | 29 +- 21. |
| `items[0].parts[1].feedback.generic` | Not quite. Try $\mathbf{A}^T\mathbf{A}$ on $(1, 1)$ and on $(1, -1)$. | correct | 29 +- 21. |
| `items[0].parts[1].feedback.byKey.entries` | Those are the entries of $\mathbf{A}^T\mathbf{A}$. Its eigenvalues are $29 + 21$ and $29 - 21$, along $(1, 1)$ and $(1, -1)$. | correct | 29 +- 21. |
| `items[0].parts[1].feedback.byKey.carried` | That follows from an off-diagonal of 29. With 21 the eigenvalues are $29 \pm 21$, so 50 and 8. | correct | 29 +- 21. |
| `items[0].parts[1].explain.text` | The trace is 58 and the determinant $29^2 - 21^2 = 400$, so $\lambda^2 - 58\lambda + 400 = (\lambda - 50)(\lambda - 8)$. The singular values of $\mat… | correct | 29 +- 21. |
| `items[0].parts[2].question` | Using the eigenvalue 50 from part 2, $\sigma_1 = \sqrt{50}$ and $\mathbf{v}_1 = \tfrac{1}{\sqrt{2}}(1, 1)$. Find $\mathbf{u}_1 = \mathbf{A}\mathbf{v}… | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].widget.answer` | KEY (0.8, 0.6, 0) | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].widget.accept` | accepted forms: (0.8,0.6,0); [0.8, 0.6, 0]; (\frac{4}{5}, \frac{3}{5}, 0); (4/5, 3/5, 0); \frac{1}{10}(8, 6, 0); 0.1(8, 6, 0); \frac{1}{5}(4, 3, 0); … | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].widget.wrong[unscaled]` | SLIP (8, 6, 0) | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].widget.wrong[no-root]` | SLIP (0.16, 0.12, 0) | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].feedback.correct` | $\mathbf{A}(1, 1) = (8, 6, 0)$, so $\mathbf{u}_1 = \dfrac{(8, 6, 0)}{\sqrt{2}\sqrt{50}} = \tfrac{1}{10}(8, 6, 0) = (0.8, 0.6, 0)$. | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].feedback.generic` | Not quite. Multiply $\mathbf{A}$ by $(1, 1)$, then divide by $\sqrt{2} \times \sqrt{50}$. | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].feedback.byKey.unscaled` | That is $\mathbf{A}(1, 1)$. Divide by $\sqrt{2}$ for $\mathbf{v}_1$ and by $\sigma_1 = \sqrt{50}$: $\sqrt{2}\sqrt{50} = 10$. | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].feedback.byKey.no-root` | That divides $(8, 6, 0)$ by 50. The divisor is $\sqrt{2} \times \sqrt{50} = 10$. | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].feedback.byKey.length` | $\mathbf{u}_1$ has three entries, one per branch. | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[2].explain.text` | $\mathbf{A}\mathbf{v}_1 = \sigma_1\mathbf{u}_1$ defines $\mathbf{u}_1$. It has length 1: $0.64 + 0.36 = 1$. | correct | A(1,1)/(sqrt 2 sqrt 50) = (0.8, 0.6, 0). |
| `items[0].parts[3].question` | Using $\mathbf{u}_1 = (0.8, 0.6, 0)$ from part 3, the best rank-1 approximation is $\mathbf{A}_1 = \sigma_1\mathbf{u}_1\mathbf{v}_1^T$. Find its firs… | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].widget.answer` | KEY (4, 3, 0) | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].widget.accept` | accepted forms: (4,3,0); [4, 3, 0]; 5(0.8, 0.6, 0) | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].widget.wrong[u-only]` | SLIP (0.8, 0.6, 0) | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].widget.wrong[carried]` | SLIP (40, 30, 0) | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].feedback.correct` | Column 1 of $\mathbf{A}_1$ is $\sigma_1 \times \tfrac{1}{\sqrt2} \times \mathbf{u}_1 = \sqrt{25}\,(0.8, 0.6, 0) = (4, 3, 0)$. | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].feedback.generic` | Not quite. Column 1 is $\mathbf{u}_1$ times $\sigma_1$ times the first entry of $\mathbf{v}_1$. | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].feedback.byKey.u-only` | That is $\mathbf{u}_1$ alone. Multiply by $\sigma_1 = \sqrt{50}$ and by the first entry of $\mathbf{v}_1$, $\tfrac{1}{\sqrt2}$: together 5. | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].feedback.byKey.carried` | That uses $(8, 6, 0)$ for $\mathbf{u}_1$. With $\mathbf{u}_1 = (0.8, 0.6, 0)$ the column is $5\mathbf{u}_1 = (4, 3, 0)$. | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[3].explain.text` | $\sqrt{50}/\sqrt{2} = 5$, and both entries of $\mathbf{v}_1$ are equal, so both columns of $\mathbf{A}_1$ are $(4, 3, 0)$. The common pattern sells t… | correct | sqrt 50 x (1/sqrt 2) u1 = (4,3,0). |
| `items[0].parts[4].question` | Using $\mathbf{A}_1$ from part 4, whose two columns are both $(4, 3, 0)$, what share of the energy of $\mathbf{A}$ does $\mathbf{A}_1$ keep? Energy i… | correct | 50/58. |
| `items[0].parts[4].widget.answer` | KEY 0.862 | correct | 50/58. |
| `items[0].parts[4].widget.wrong[unsquared]` | SLIP 0.714 | correct | 50/58. |
| `items[0].parts[4].widget.wrong[error-share]` | SLIP 0.138 | correct | 50/58. |
| `items[0].parts[4].widget.wrong[half]` | SLIP 0.5 | correct | 50/58. |
| `items[0].parts[4].feedback.correct` | $\mathbf{A}_1$ has energy $2(16 + 9) = 50$ and $\mathbf{A}$ has $32 + 18 + 8 = 58$. So the share is $50/58 = 0.862$. | correct | 50/58. |
| `items[0].parts[4].feedback.generic` | Not quite. Divide the energy of $\mathbf{A}_1$ by the energy of $\mathbf{A}$. | correct | 50/58. |
| `items[0].parts[4].feedback.byKey.unsquared` | That uses $\sigma_1/(\sigma_1 + \sigma_2)$. Energy goes with the squares: $50/58$. | correct | 50/58. |
| `items[0].parts[4].feedback.byKey.error-share` | That is the share left in the error, $8/58$. $\mathbf{A}_1$ keeps $50/58$. | correct | 50/58. |
| `items[0].parts[4].feedback.byKey.half` | Keeping one of two pieces does not keep half the energy. The pieces have energies 50 and 8. | correct | 50/58. |
| `items[0].parts[4].explain.text` | The energy of $\mathbf{A}_1$ is $\sigma_1^2 = 50$, and the error $\mathbf{A} - \mathbf{A}_1$ has rows $(0, 0)$, $(0, 0)$, $(2, -2)$, energy $8 = \sig… | correct | 50/58. |
| `items[1].prose` | A biologist measures five crabs. Shell widths are 191, 151, 145, 139 and 99 mm, and claw lengths are 88, 118, 85, 52 and 82 mm, in the same order. Th… | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].question` | Demean both columns and divide by $n - 1 = 4$. Find the covariance of width and claw length. Give a whole number. | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].widget.answer` | KEY 168 | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].widget.wrong[over-n]` | SLIP 134.4 | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].widget.wrong[no-divide]` | SLIP 672 | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].widget.wrong[raw]` | SLIP 15574.25 | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].feedback.correct` | The demeaned crabs are $(46, 3)$, $(6, 33)$, $(0, 0)$, $(-6, -33)$ and $(-46, -3)$. The products add to $138 + 198 + 0 + 198 + 138 = 672$, and $672/4… | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].feedback.generic` | Not quite. Take off the means, multiply each crab's two deviations, add, and divide by 4. | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].feedback.byKey.over-n` | That divides by 5. The question asks for $n - 1 = 4$: $672/4 = 168$. | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].feedback.byKey.no-divide` | That is the sum of products. Divide it by $n - 1 = 4$. | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].feedback.byKey.raw` | That uses the raw measurements. Take off the means first, so crab 1 is $(46, 3)$. | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[0].explain.text` | Covariance is the average product of the deviations, dividing by $n - 1$ as `np.cov` does. The products of the demeaned pairs add to 672, so the cova… | correct | Products of deviations sum to 672; /4. |
| `items[1].parts[1].question` | Using the covariance 168 from part 1, the covariance matrix is $\boldsymbol{\Sigma} = \begin{pmatrix} 1076 & 168 \\ 168 & 549 \end{pmatrix}$. Find bo… | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].widget.answers` | KEY [1125, 500] | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].widget.wrong[diagonal]` | SLIP 1076, 549 | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].widget.wrong[over-n]` | SLIP 900, 400 | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].feedback.correct` | The trace is 1625 and $\det\boldsymbol{\Sigma} = 590724 - 28224 = 562500$. So $\lambda^2 - 1625\lambda + 562500 = 0$, with roots 1125 and 500. | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].feedback.generic` | Not quite. Solve $\lambda^2 - 1625\lambda + 562500 = 0$. | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].feedback.byKey.diagonal` | Those are the two variances. The eigenvalues are the variances along the principal directions, not the axes. | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].feedback.byKey.over-n` | That is the matrix divided by 5. With $n - 1 = 4$, the eigenvalues are 1125 and 500. | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[1].explain.text` | $\lambda^2 - (\text{trace})\lambda + \det\boldsymbol{\Sigma} = 0$. The roots are 1125 and 500, and $1125 \times 500 = 562500$ as it should be. | correct | Trace 1625, det 562500: 1125, 500. |
| `items[1].parts[2].question` | A colleague's run of `vals, vecs = np.linalg.eigh(S)` gave `vals = [500., 1125.]` and `vecs = [[-0.28, -0.96], [0.96, -0.28]]`, with eigenvectors as … | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].widget.answer` | KEY (0.96, 0.28) | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].widget.accept` | accepted forms: (0.96,0.28); [0.96, 0.28]; (\frac{24}{25}, \frac{7}{25}); (24/25, 7/25); \frac{1}{25}(24, 7); 0.04(24, 7) | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].widget.wrong[first-column]` | SLIP (-0.28, 0.96) | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].widget.wrong[no-flip]` | SLIP (-0.96, -0.28) | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].feedback.correct` | PC1 goes with 1125, the last column: $(-0.96, -0.28)$. Its largest-magnitude loading is negative, so flip it to $(0.96, 0.28)$. | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].feedback.generic` | Not quite. Take the column for the largest eigenvalue, then make its largest-magnitude entry positive. | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].feedback.byKey.first-column` | That is `vecs[:, 0]`, for the smallest eigenvalue, 500. `eigh` sorts smallest first, so PC1 is the last column. | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].feedback.byKey.no-flip` | That is the right column, `vecs[:, -1]`, but its largest-magnitude entry, $-0.96$, is negative. Flip the signs. | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[2].explain.text` | `eigh` returns eigenvalues smallest first, so PC1 is `vecs[:, -1]`. An eigenvector and its negative are equally valid, and the sign rule picks $(0.96… | correct | eigh ascending: PC1 is the last column; sign rule. |
| `items[1].parts[3].question` | Using PC1 loadings $(0.96, 0.28)$ from part 3, what is crab 1's score on PC1? Use its demeaned measurements. Give a whole number. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].widget.answer` | KEY 45 | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].widget.wrong[no-flip]` | SLIP -45 | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].widget.wrong[raw]` | SLIP 208 | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].widget.wrong[pc2]` | SLIP 10 | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].widget.wrong[first-column]` | SLIP -10 | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].feedback.correct` | Crab 1 demeaned is $(191 - 145, 88 - 85) = (46, 3)$. Its score is $0.96 \times 46 + 0.28 \times 3 = 44.16 + 0.84 = 45$. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].feedback.generic` | Not quite. Dot the demeaned crab $(46, 3)$ with $(0.96, 0.28)$. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].feedback.byKey.no-flip` | That uses $(-0.96, -0.28)$. With the sign rule the loadings are $(0.96, 0.28)$, so the score is $+45$. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].feedback.byKey.raw` | That scores the raw $(191, 88)$. Scores use the demeaned crab, $(46, 3)$. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].feedback.byKey.pc2` | That is the score on $(0.28, -0.96)$, the second component. PC1 is $(0.96, 0.28)$. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].feedback.byKey.first-column` | That uses $(-0.28, 0.96)$, the column for 500, part 3's slip. PC1 is $(0.96, 0.28)$. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[3].explain.text` | A score is how far along PC1 the demeaned point lands: $z = \mathbf{x}^T\mathbf{v}_1$. For crab 1 that is $44.16 + 0.84 = 45$. | correct | 0.96 x 46 + 0.28 x 3 = 45. |
| `items[1].parts[4].question` | The PC1 scores have variance 1125, the eigenvalue from part 2. Using the score 45 from part 4, how many standard deviations above the average size is… | correct | 45/sqrt 1125. |
| `items[1].parts[4].widget.answer` | KEY 1.342 | correct | 45/sqrt 1125. |
| `items[1].parts[4].widget.wrong[variance]` | SLIP 0.04 | correct | 45/sqrt 1125. |
| `items[1].parts[4].widget.wrong[total]` | SLIP 1.116 | correct | 45/sqrt 1125. |
| `items[1].parts[4].widget.wrong[pc2-sd]` | SLIP 2.012 | correct | 45/sqrt 1125. |
| `items[1].parts[4].feedback.correct` | The standard deviation of the scores is $\sqrt{1125} = 33.541$, so crab 1 is $45/33.541 \approx 1.342$ standard deviations above average. | correct | 45/sqrt 1125. |
| `items[1].parts[4].feedback.generic` | Not quite. Divide the score by the square root of the PC1 variance. | correct | 45/sqrt 1125. |
| `items[1].parts[4].feedback.byKey.variance` | That divides by the variance, 1125. Divide by the standard deviation, $\sqrt{1125} = 33.541$. | correct | 45/sqrt 1125. |
| `items[1].parts[4].feedback.byKey.total` | That uses $\sqrt{1625}$, the total variance. The PC1 scores have variance 1125. | correct | 45/sqrt 1125. |
| `items[1].parts[4].feedback.byKey.pc2-sd` | That uses $\sqrt{500}$, the second eigenvalue. PC1's variance is 1125. | correct | 45/sqrt 1125. |
| `items[1].parts[4].explain.text` | The scores have mean 0, since the data were demeaned, and variance $\lambda_1 = 1125$. So $45/\sqrt{1125} \approx 1.342$. | correct | 45/sqrt 1125. |
| `items[2].prose` | A weather service has daily temperature anomalies at four sites over 31 days, in °C. It demeans each site's column to get `Xc`, 31 by 4, and runs `U,… | correct | 1170/30. |
| `items[2].parts[0].question` | Each component's variance is $s_i^2/(n - 1)$. What is the total variance of the four sites? Give a whole number. | correct | 1170/30. |
| `items[2].parts[0].widget.answer` | KEY 39 | correct | 1170/30. |
| `items[2].parts[0].widget.wrong[no-divide]` | SLIP 1170 | correct | 1170/30. |
| `items[2].parts[0].widget.wrong[over-n]` | SLIP 37.74 | correct | 1170/30. |
| `items[2].parts[0].widget.wrong[unsquared]` | SLIP 1.8 | correct | 1170/30. |
| `items[2].parts[0].feedback.correct` | $s_i^2$ are 900, 225, 36 and 9, adding to 1170. So the total variance is $1170/30 = 39$. | correct | 1170/30. |
| `items[2].parts[0].feedback.generic` | Not quite. Square each $s_i$, add, and divide by 30. | correct | 1170/30. |
| `items[2].parts[0].feedback.byKey.no-divide` | That is the sum of $s_i^2$. Divide by $n - 1 = 30$. | correct | 1170/30. |
| `items[2].parts[0].feedback.byKey.over-n` | That divides by 31. The variances divide by $n - 1 = 30$. | correct | 1170/30. |
| `items[2].parts[0].feedback.byKey.unsquared` | That adds the $s_i$ themselves. Square them first: $900 + 225 + 36 + 9 = 1170$. | correct | 1170/30. |
| `items[2].parts[0].explain.text` | The variances of the components are $30, 7.5, 1.2$ and $0.3$. They add to 39, the sum of the four sites' variances. | correct | 1170/30. |
| `items[2].parts[1].question` | Using the total variance 39 from part 1, what share of it do PC1 and PC2 explain together? Give a decimal to 3 places. | correct | 37.5/39. |
| `items[2].parts[1].widget.answer` | KEY 0.962 | correct | 37.5/39. |
| `items[2].parts[1].widget.wrong[unsquared]` | SLIP 0.833 | correct | 37.5/39. |
| `items[2].parts[1].widget.wrong[pc1-only]` | SLIP 0.769 | correct | 37.5/39. |
| `items[2].parts[1].widget.wrong[carried]` | SLIP 0.032 | correct | 37.5/39. |
| `items[2].parts[1].feedback.correct` | PC1 and PC2 have variances $900/30 = 30$ and $225/30 = 7.5$. Their share is $37.5/39 = 0.962$. | correct | 37.5/39. |
| `items[2].parts[1].feedback.generic` | Not quite. Add the first two variances and divide by 39. | correct | 37.5/39. |
| `items[2].parts[1].feedback.byKey.unsquared` | That uses $(30 + 15)/54$. Shares go with $s_i^2$: $(30 + 7.5)/39$. | correct | 37.5/39. |
| `items[2].parts[1].feedback.byKey.pc1-only` | That is PC1 alone, $30/39$. Add PC2's $7.5$. | correct | 37.5/39. |
| `items[2].parts[1].feedback.byKey.carried` | That divides by 1170 without dividing the top by 30. Both sides are variances: $37.5/39$. | correct | 37.5/39. |
| `items[2].parts[1].explain.text` | The share of component $i$ is $\lambda_i / \sum_j \lambda_j$, with $\lambda_i = s_i^2/30$. The first two give $(30 + 7.5)/39 = 0.962$. | correct | 37.5/39. |
| `items[2].parts[2].question` | The service keeps the fewest components that explain at least 99% of the variance. Two explain 0.962, from part 2. How many does it keep? Give a whol… | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].widget.answer` | KEY 3 | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].widget.wrong[two]` | SLIP 2 | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].widget.wrong[all]` | SLIP 4 | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].feedback.correct` | Two give 0.962. Three give $(30 + 7.5 + 1.2)/39 = 38.7/39 = 0.992$, at least 0.99. So it keeps 3. | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].feedback.generic` | Not quite. Add the variances in order until the share reaches 0.99. | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].feedback.byKey.two` | Two components explain 0.962, below 0.99. Adding PC3's 1.2 gives $38.7/39 = 0.992$. | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].feedback.byKey.all` | Three already reach $38.7/39 = 0.992$, which is at least 0.99. | correct | 38.7/39 = 0.992. |
| `items[2].parts[2].explain.text` | The running shares are 0.769, 0.962, 0.992 and 1. The first to reach 0.99 is at 3 components. | correct | 38.7/39 = 0.992. |
| `items[2].parts[3].question` | Part 3 keeps 3 components, which gives the best rank-3 approximation `Xk`. What is the energy of the error `Xc - Xk`, the sum of its squared entries?… | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].widget.answer` | KEY 9 | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].widget.wrong[unsquared]` | SLIP 3 | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].widget.wrong[rank-two]` | SLIP 45 | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].widget.wrong[kept]` | SLIP 1161 | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].widget.wrong[variance]` | SLIP 0.3 | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].feedback.correct` | Rank 3 drops only the fourth piece, so the error energy is $s_4^2 = 3^2 = 9$, out of 1170. | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].feedback.generic` | Not quite. The error energy is the sum of $s_i^2$ for the pieces you drop. | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].feedback.byKey.unsquared` | That is $s_4$ itself. The error energy is the sum of the dropped $s_i^2$: $3^2 = 9$. | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].feedback.byKey.rank-two` | That is the error of rank 2, $36 + 9$. Part 3 keeps three components, so only $s_4^2$ is dropped. | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].feedback.byKey.kept` | That is the energy kept, $900 + 225 + 36$. The error holds what was dropped. | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].feedback.byKey.variance` | That is PC4's variance, $s_4^2/30$. Energy is the plain sum of squares, with no division by $n - 1$. | correct | s4^2 = 9 (Eckart-Young). |
| `items[2].parts[3].explain.text` | By the Eckart–Young theorem no rank-3 matrix is closer to `Xc`, and its error energy is $s_4^2 = 9$. That is 0.8% of the 1170. | correct | s4^2 = 9 (Eckart-Young). |
