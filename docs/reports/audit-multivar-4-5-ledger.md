# Claim ledger: multivar levels 4 and 5 (audit session 14, round 1)

Commit read: `704bd68`. One row per definition, result, method step, convention, key, slip, option, hint, feedback line and explanation. Rows of one screen share a basis: the derivation or source named there was checked against every row of that screen, and `docs/reports/multivar-L4-5-concepts.py` recomputes each key, slip and printed figure. Finding numbers (F1 to F22) refer to `docs/reviews/audit-multivar-4-5.md`. Stewart section numbers are those of the 8th edition.

Rows: 2008. Verdicts: correct 1979, imprecise 16, misleading 2, wrong 11, unverified 0.


## l13-volume

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Evaluate a double integral over a rectangle as repeated integration. | correct | Stewart, Calculus (8th ed.) 15.1 (double integrals over rectangles, iterated integrals). |
| `objectives[1]` | Explain why either order of integration gives the same volume. | correct | Stewart, Calculus (8th ed.) 15.1 (double integrals over rectangles, iterated integrals). |
| `screens[0].canvas.state.caption` | Heights of $z = xy$ at the six centres | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].prose` | The surface $z = xy$ sits over the floor $0 \le x \le 2$, $0 \le y \le 3$. We cut the floor into six 1 by 1... | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].widget.answer` | key 9 | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].widget.wrong[0]` | slip area: 6 | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].widget.wrong[1]` | slip tallest: 22.5 | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].widget.wrong[2]` | slip mean: 1.5 | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].widget.accept` | 9 exactly: $1.25 + 3.75 + 0.75 + 2.25 + 0.25 + 0.75$. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].hints[0].text` | A box on a 1 by 1 square has volume equal to its height. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].hints[1].text` | Add one row at a time. The top row holds $1.25 + 3.75$. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].hints[2].text` | Rows: $1.25 + 3.75 = 5$, $0.75 + 2.25 = 3$, $0.25 + 0.75 = 1$. Now add the rows. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].feedback.generic` | Not quite right. Each box's volume is its height times a base of 1. Add all six. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].feedback.byKey.area` | 6 is the floor's area. Each box also has a height, so multiply each base by its height. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].feedback.byKey.tallest` | You gave every box the tallest height, 3.75. Each square has its own height. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].feedback.byKey.mean` | 1.5 is the average height. Volume is the average height times the floor area, 6. | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[0].explain.text` | Each base is 1 by 1, so each box's volume is its height. The rows hold 5, 3 and 1, a total of 9. We will se... | correct | Riemann sum with six unit boxes at midpoints: 1.25+3.75+0.75+2.25+0.25+0.75 = 9; slips 6x3.75 = 22.5, 9/6 = 1.5 (script l13 s0). |
| `screens[1].canvas.state.caption` | Each row is one slab | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].prose` | Group the boxes by row. A row of boxes is a **slab**. It is a strip of floor 1 unit deep in $y$ and the ful... | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].widget.answer` | key ['r2c1', 'r2c2'] | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].widget.wrong[0]` | slip one-box: ['r2c2'] | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].widget.wrong[1]` | slip column: ['r1c1', 'r2c1', 'r3c1'] | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].hints[0].text` | Add the two boxes in each row. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].hints[1].text` | The middle row sits at $y = 1.5$. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].hints[2].text` | Rows hold $1.25 + 3.75 = 5$, $0.75 + 2.25 = 3$ and $0.25 + 0.75 = 1$. Shade both boxes of the 3 row. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].feedback.generic` | Not quite right. A slab is a whole row: shade both of its boxes. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].feedback.byKey.one-box` | That box holds 2.25 on its own. Its slab also has the 0.75 box beside it. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].feedback.byKey.column` | You shaded a column, which runs along $y$. A slab runs across $x$, so it is a row. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].feedback.byKey.r1c1` | The top row holds $1.25 + 3.75 = 5$. Look for the row that adds to 3. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].feedback.byKey.r1c2` | The top row holds $1.25 + 3.75 = 5$. Look for the row that adds to 3. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].feedback.byKey.r3c1` | The bottom row holds $0.25 + 0.75 = 1$. Look for the row that adds to 3. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].feedback.byKey.r3c2` | The bottom row holds $0.25 + 0.75 = 1$. Look for the row that adds to 3. | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[1].explain.text` | The slabs hold 1, 3 and 5 at $y = 0.5$, 1.5 and 2.5. Each is $2y$ at its centre. So a slab's volume is a sl... | correct | Row sums 5, 3, 1; a row at centre y holds 2y (midpoint sum of xy across x in [0,2]). |
| `screens[2].canvas.state.caption` | Slice at $y_0$ = 1.50: area 3.00 | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].prose` | Shrink a slab's thickness to nothing and we get a **slice**: the surface cut at a fixed $y = y_0$. Over the... | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].widget.options[0]` | option It is $2y_0$: it grows in a straight line [key] | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].widget.options[1]` | option It is $y_0^2$ -- At $y_0 = 3$ the area reads 6, not 9. Doubling $y_0$ doubles the area, so it is linear. | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].widget.options[2]` | option It stays at 2 -- That is the area at $y_0 = 1$ only. Move the slider: the line gets steeper as $y_0$ grows. | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].widget.options[3]` | option It is $2x$ -- The slice's area is a single number for each $y_0$. Integrating across $x$ uses $x$ up. | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].hints[0].text` | Read the caption at $y_0 = 1$, 2 and 3. | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].hints[1].text` | At $y_0 = 1$ the area is 2; at $y_0 = 3$ it is 6. | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].hints[2].text` | The area is twice $y_0$ every time: $A(y_0) = 2y_0$. | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].feedback.generic` | Not quite right. Read the area at two or three values of $y_0$ and compare. | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[2].explain.text` | Each slice is a triangle with base 2 and height $2y_0$, so its area is $2y_0$. At $y_0 = 1.5$ that is 3, th... | correct | Slice z = y0 x on [0,2] is a triangle, area (1/2)(2)(2 y0) = 2 y0. |
| `screens[3].canvas.state.caption` | The slice at $y = 2$ | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].prose` | The slice's area is an integral across $x$ with $y$ held fixed: $$A(y) = \int_0^2 xy\,dx.$$ This is the **i... | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].widget.answer` | key 2y | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].widget.wrong[0]` | slip no-limits: \frac{x^2y}{2} | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].widget.wrong[1]` | slip dropped-y: 2 | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].widget.wrong[2]` | slip wrong-var: \frac{9x}{2} | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].hints[0].text` | Treat $y$ like the number 5. What is $\int_0^2 5x\,dx$? | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].hints[1].text` | Pull $y$ outside: $y\int_0^2 x\,dx$. | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].hints[2].text` | $\int_0^2 x\,dx = \left[\tfrac{x^2}{2}\right]_0^2 = 2$, so $A(y) = 2y$. | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].feedback.generic` | Not quite right. Hold $y$ fixed, integrate $x$ from 0 to 2, then substitute the limits. | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].feedback.byKey.no-limits` | That is the antiderivative. Substitute $x = 2$ and $x = 0$ and subtract, so no $x$ is left. | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].feedback.byKey.dropped-y` | You integrated $x$ and dropped $y$. Here $y$ is a constant, so it stays as a factor. | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].feedback.byKey.wrong-var` | You integrated in $y$ from 0 to 3. The inner integral is $dx$, from 0 to 2. | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[3].explain.text` | With $y$ held fixed, $\int_0^2 xy\,dx = y\left[\tfrac{x^2}{2}\right]_0^2 = 2y$. No $x$ is left: we integrat... | correct | Partial integration with y held fixed: int_0^2 xy dx = 2y; slips are the antiderivative, y dropped, and the dy integral 9x/2 (sympy). |
| `screens[4].canvas.state.caption` | Slice area against $y$ | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].prose` | Now stack the slices. A slice at $y$ with thickness $dy$ holds about $A(y)\,dy$. Adding them from $y = 0$ t... | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].widget.answer` | key 9 | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].widget.wrong[0]` | slip dropped-y: 6 | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].widget.wrong[1]` | slip x-limits: 4 | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].widget.wrong[2]` | slip no-half: 18 | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].widget.accept` | 9 exactly: $[y^2]_0^3$. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].hints[0].text` | An antiderivative of $2y$ is $y^2$. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].hints[1].text` | Evaluate $y^2$ at 3 and at 0. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].hints[2].text` | $[y^2]_0^3 = 9 - 0 = 9$. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].feedback.generic` | Not quite right. Integrate $2y$ in $y$ from 0 to 3. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].feedback.byKey.dropped-y` | You integrated 2 instead of $2y$. Each slice's area grows with $y$. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].feedback.byKey.x-limits` | You used 0 to 2, the $x$ limits. The outer integral is in $y$, which runs from 0 to 3. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].feedback.byKey.no-half` | $2y$ integrates to $y^2$, not $2y^2$. Raising the power divides by 2. | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[4].explain.text` | $\int_0^3 2y\,dy = [y^2]_0^3 = 9$. So $\int_0^3 \int_0^2 xy\,dx\,dy = 9$, the same as the six boxes. The ce... | correct | int_0^3 2y dy = 9; slips int 2 dy = 6, int_0^2 2y dy = 4, 2y^2 at 3 = 18. Midpoint rule is exact for a bilinear integrand. |
| `screens[5].canvas.state.caption` | The slice at $x_0 = 1.5$ | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].prose` | Slice the other way. Hold $x$ fixed and cut along $y$. That slice is the line $z = x_0\,y$ for $0 \le y \le... | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].widget.answer` | key \frac{9x}{2} | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].widget.wrong[0]` | slip x-limits: 2x | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].widget.wrong[1]` | slip dropped-x: \frac{9}{2} | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].widget.wrong[2]` | slip y-const: 3x | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].hints[0].text` | Now $x$ is the constant. Pull it outside. | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].hints[1].text` | $x\int_0^3 y\,dy$. | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].hints[2].text` | $\int_0^3 y\,dy = \tfrac{9}{2}$, so $B(x) = \tfrac{9x}{2}$. | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].feedback.generic` | Not quite right. Hold $x$ fixed and integrate $y$ from 0 to 3. | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].feedback.byKey.x-limits` | You ran $y$ from 0 to 2, the $x$ limits. Here $y$ runs from 0 to 3. | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].feedback.byKey.dropped-x` | You integrated $y$ and dropped $x$. Here $x$ is a constant factor, so it stays. | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].feedback.byKey.y-const` | You integrated $y$ as if it were 1. $\int_0^3 y\,dy = \tfrac{9}{2}$, not 3. | correct | int_0^3 xy dy = 9x/2, int_0^2 9x/2 dx = 9. Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini) needs f continuous on the rectangle. |
| `screens[5].explain.text` | $\int_0^3 xy\,dy = \tfrac{9x}{2}$. Then $\int_0^2 \tfrac{9x}{2}\,dx = \tfrac{9}{4}\cdot 4 = 9$. Either orde... | imprecise | F12. Fubini named with no hypothesis on f. |
| `screens[6].canvas.state.caption` | $x\,e^y = g(x)\,h(y)$ | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].prose` | Here is $\displaystyle\int_0^{\ln 4}\!\int_0^2 x\,e^{y}\,dx\,dy$. The integrand is a function of $x$ times ... | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].widget.answer` | key 6 | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].widget.wrong[0]` | slip added: 5 | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].widget.wrong[1]` | slip no-lower: 8 | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].widget.accept` | 6 exactly: $2 \times 3$. | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].hints[0].text` | Do the inner integral first: $e^y$ is a constant there. | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].hints[1].text` | Inner: $e^y\int_0^2 x\,dx = 2e^y$. | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].hints[2].text` | Outer: $\int_0^{\ln 4} 2e^y\,dy = 2(e^{\ln 4} - e^0) = 2(4 - 1)$. | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].feedback.generic` | Not quite right. Integrate in $x$ with $e^y$ fixed, then integrate the result in $y$. | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].feedback.byKey.added` | You added the two areas, $2 + 3$. Each slice's area is $2e^y$, so the 2 multiplies. | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].feedback.byKey.no-lower` | You dropped the lower limit: $e^0 = 1$, not 0. So $\int_0^{\ln 4} e^y\,dy = 4 - 1 = 3$. | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[6].explain.text` | The inner integral is $2e^y$ and the outer is $2(4 - 1) = 6$. The 2 is the area under $g$ and the 3 is the ... | correct | Separable integrand: (int_0^2 x dx)(int_0^ln4 e^y dy) = 2 x 3 = 6; slips 2+3 and 2x4 (script l13 s6). |
| `screens[7].canvas.state.caption` | The slice of $z = x + y$ at $y = 1.5$ | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].prose` | A new surface, $z = x + y$, over the same floor $[0, 2] \times [0, 3]$. The slice at $y = 1.5$ is drawn: a ... | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].widget.options[0]` | option $15$ [key] | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].widget.options[1]` | option $10.5$ -- You wrote the inner integral as $2 + y$. A constant $y$ across a width of 2 is a rectangle of are... | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].widget.options[2]` | option $27$ -- You ran the inner $x$ integral from 0 to 3, the $y$ limits. Here $x$ only goes from 0 to 2. | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].widget.options[3]` | option $2 + 2y$ -- That is the inner integral, a slice's area. Integrate it over $y$ from 0 to 3 to finish. | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].hints[0].text` | At $y = 1.5$, what is the slice's area? Use the picture. | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].hints[1].text` | The rectangle has width 2 and height $y$, so area $2y$. The triangle has area 2. | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].hints[2].text` | Inner: $\int_0^2 (x + y)\,dx = 2 + 2y$. Outer: $\int_0^3 (2 + 2y)\,dy = 6 + 9$. | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].feedback.generic` | Not quite right. Find the slice's area first, then integrate it over $y$. | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].feedback.byKey.dropped` | You integrated $y$ in $dx$ as $y$. A constant across a width of 2 gives $2y$: look at the rectangle. | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[7].explain.text` | In the inner integral $y$ is a constant, so it integrates to $y \times 2$, the rectangle. The slice's area ... | correct | Inner int_0^2 (x+y) dx = 2+2y; outer 6+9 = 15; slips 10.5 (inner 2+y) and 27 (x to 3), sympy. |
| `screens[8].prose` | Each time we did two things. Hold one variable fixed and integrate the other: a slice's area. Then integrat... | imprecise | F12. Stewart, Calculus (8th ed.) 15.1 Theorem 10 states Fubini for f continuous on R; the hypothesis is not given. |
| `screens[8].widget.options[0]` | option $\displaystyle\int_0^2\!\int_0^3 xy\,dy\,dx$ [key] | correct | Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini, f continuous on R). Each option evaluated with sympy. |
| `screens[8].widget.options[1]` | option $\displaystyle\int_0^2\!\int_0^3 xy\,dx\,dy$ -- Here the inner $dx$ runs from 0 to 3, but $x$ only goes to ... | wrong | F1. int_0^2 int_0^3 xy dx dy = (9/2)(2) = 9, the key value: the distractor also "gives" the integral. |
| `screens[8].widget.options[2]` | option $\displaystyle\int_0^2 x\,dx + \int_0^3 y\,dy$ -- You added the two single integrals. A product $xy$ splits... | correct | Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini, f continuous on R). Each option evaluated with sympy. |
| `screens[8].feedback.generic` | Not quite right. Match each pair of limits to the variable it belongs to. | correct | Stewart, Calculus (8th ed.) 15.1 Theorem 10 (Fubini, f continuous on R). Each option evaluated with sympy. |
| `screens[9].prose` | Why did $x\,e^y$ split into $2 \times 3$? Take any $f = g(x)h(y)$ over $[a, b] \times [c, d]$. Write $G = \... | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].widget.answer` | key ['f1', 'f2', 'f3', 'f4'] | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].widget.lines[0]` | step $\int_c^d\!\int_a^b g(x)h(y)\,dx\,dy = \int_c^d h(y)\left(\int_a^b g(x)\,dx\right)dy$: $h(y)$ is a constant... | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].widget.lines[1]` | step $= \int_c^d h(y)\,G\,dy$: the inner integral is the number $G$ | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].widget.lines[2]` | step $= G\int_c^d h(y)\,dy$: a constant comes out of the outer integral | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].widget.lines[3]` | step $= \left(\int_a^b g(x)\,dx\right)\left(\int_c^d h(y)\,dy\right)$: write $G$ out in full | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].hints[0].text` | Start from the double integral and work on the inner integral first. | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].hints[1].text` | In the inner integral only $g(x)$ changes, so $h(y)$ can come outside it. | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].hints[2].text` | Pull out $h(y)$ and name the inner integral $G$. Pull $G$ out of the outer integral, then write $G$ in full. | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].feedback.generic` | Not quite right. Deal with the inner integral before the outer one. | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].feedback.byKey.f3` | $G$ can leave the outer integral only once the inner integral has become the number $G$. | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].feedback.byKey.f2` | The inner integral becomes $G$ only after $h(y)$ has been moved outside it. | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[9].explain.text` | In the inner integral $h(y)$ is a constant, and the inner integral itself is a number, $G$. A number comes ... | correct | Stewart, Calculus (8th ed.) 15.1 equation 11: iint g(x)h(y) dA = (int g)(int h) on a rectangle; derivation by pulling constants out. |
| `screens[10].canvas.state.caption` | Gain $xy$ (£ thousands) at the six centres | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].prose` | Tomorrow's gain per share, $X$, is uniform on £0 to £2. Your position, $Y$ thousand shares, is uniform on 0... | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].widget.answer` | key 1.5 | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].widget.wrong[0]` | slip no-density: 9 | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].widget.wrong[1]` | slip added: 2.5 | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].widget.accept` | 1.5, that is £1,500: $\tfrac{9}{6}$. | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].hints[0].text` | You already know $\iint xy\,dA$ over this rectangle. | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].hints[1].text` | It is 9. The density multiplies it. | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].hints[2].text` | $\tfrac{1}{6} \times 9 = 1.5$. | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].feedback.generic` | Not quite right. Multiply the volume under $xy$ by the density $\tfrac{1}{6}$. | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].feedback.byKey.no-density` | 9 is the volume under $xy$. An expectation weights by the density, $\tfrac{1}{6}$. | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].feedback.byKey.added` | You added $E[X] = 1$ and $E[Y] = 1.5$. The gain is a product, so its expectation multiplies them. | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `screens[10].explain.text` | $E[XY] = \tfrac{1}{6} \times 9 = 1.5$, so £1,500. It also equals $E[X]E[Y] = 1 \times 1.5$. Independence ma... | correct | E[XY] = iint xy (1/6) dA = 9/6 = 1.5 = E[X]E[Y] for independent X, Y (Casella and Berger, Theorem 4.2.10). |
| `summary.ideas[0]` | The volume under $z = f(x, y)$ is a sum of thin boxes: height times floor area. | correct | Stewart, Calculus (8th ed.) 15.1. |
| `summary.ideas[1]` | Integrate in one variable with the other held fixed to get a slice's area, then integrate the slice areas: ... | correct | Stewart, Calculus (8th ed.) 15.1. |
| `summary.ideas[2]` | Either order gives the same answer (Fubini), and a product $g(x)h(y)$ splits into two single integrals. | correct | Stewart, Calculus (8th ed.) 15.1. |
| `summary.formula.name` | Repeated integration over a rectangle | correct | Stewart, Calculus (8th ed.) 15.1. |
| `summary.formula.tex` | \iint_{[a,b]\times[c,d]} f\,dA = \int_c^d\left(\int_a^b f(x,y)\,dx\right)dy | correct | Stewart, Calculus (8th ed.) 15.1. |
| `summary.formula.note` | Inner limits belong to the inner variable. The other variable is a constant inside. | correct | Stewart, Calculus (8th ed.) 15.1. |
| `summary.trap` | A constant in the inner integral is not dropped: $\int_0^2 y\,dx = 2y$, a rectangle, not $y$. | correct | Stewart, Calculus (8th ed.) 15.1. |
| `quiz[0].prose` | Over the rectangle $0 \le x \le 2$, $0 \le y \le 1$: | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].widget.answer` | key 3 | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].widget.wrong[0]` | slip dropped: 2.5 | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].widget.wrong[1]` | slip stopped: 2 | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].widget.accept` | 3 exactly: inner $2 + 2y$, outer $2 + 1$. | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].feedback.generic` | Not quite right. In the inner integral $y$ is a constant across a width of 2. | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].feedback.byKey.dropped` | You integrated $y$ in $dx$ as $y$, not $2y$. A constant across a width of 2 doubles. | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].feedback.byKey.stopped` | You integrated the $x$ part only. The $y$ part adds $\int_0^1 2y\,dy = 1$. | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[0].explain.text` | Inner: $\int_0^2 (x + y)\,dx = 2 + 2y$. Outer: $\int_0^1 (2 + 2y)\,dy = 2 + 1 = 3$. Check: the average heig... | correct | Inner 2+2y, outer 3; slips 2.5 and 2 (script). |
| `quiz[1].prose` | Hold $x$ fixed. | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[1].widget.answer` | key 52x | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[1].widget.wrong[0]` | slip no-third: 156x | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[1].widget.wrong[1]` | slip no-lower: 54x | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[1].feedback.generic` | Not quite right. $6x$ is a constant; integrate $y^2$ from 1 to 3. | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[1].feedback.byKey.no-third` | You integrated $y^2$ as $y^3$. Raising the power divides by 3: $\tfrac{y^3}{3}$. | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[1].feedback.byKey.no-lower` | You dropped the lower limit. At $y = 1$, $2x y^3 = 2x$, which must be subtracted. | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[1].explain.text` | $6x\left[\tfrac{y^3}{3}\right]_1^3 = 2x(27 - 1) = 52x$. The $x$ stays because it is constant in the $dy$ in... | correct | 6x[y^3/3]_1^3 = 52x; slips 156x and 54x (sympy). |
| `quiz[2].prose` | Consider $\displaystyle\int_0^{\pi}\!\int_0^1 x\sin y\,dx\,dy$. | correct | (1/2)(2) = 1; slips -1 (cos as antiderivative), 2.5 (sum), 2. |
| `quiz[2].widget.options[0]` | option $1$ [key] | correct | (1/2)(2) = 1; slips -1 (cos as antiderivative), 2.5 (sum), 2. |
| `quiz[2].widget.options[1]` | option $-1$ -- You took $\cos y$ as the antiderivative of $\sin y$. It is $-\cos y$, so $\int_0^\pi \sin y\,dy = 2$. | correct | (1/2)(2) = 1; slips -1 (cos as antiderivative), 2.5 (sum), 2. |
| `quiz[2].widget.options[2]` | option $2.5$ -- You added $\tfrac{1}{2}$ and 2. A product integrand gives a product of integrals. | correct | (1/2)(2) = 1; slips -1 (cos as antiderivative), 2.5 (sum), 2. |
| `quiz[2].widget.options[3]` | option $2$ -- You took $\int_0^1 x\,dx$ as 1. It is $\tfrac{1}{2}$. | correct | (1/2)(2) = 1; slips -1 (cos as antiderivative), 2.5 (sum), 2. |
| `quiz[2].feedback.generic` | Not quite right. Split it into $\int_0^1 x\,dx$ times $\int_0^\pi \sin y\,dy$. | correct | (1/2)(2) = 1; slips -1 (cos as antiderivative), 2.5 (sum), 2. |
| `quiz[2].explain.text` | The integrand is $g(x)h(y)$, so it splits: $\int_0^1 x\,dx = \tfrac{1}{2}$ and $\int_0^\pi \sin y\,dy = [-\... | correct | (1/2)(2) = 1; slips -1 (cos as antiderivative), 2.5 (sum), 2. |
| `quiz[3].prose` | $R$ is the rectangle $1 \le x \le 4$, $0 \le y \le 2$. | correct | Limits pair with their own variable; both orders valid on a rectangle. |
| `quiz[3].widget.options[0]` | option $\displaystyle\int_0^2\!\int_1^4 f\,dx\,dy$ [key] | correct | Limits pair with their own variable; both orders valid on a rectangle. |
| `quiz[3].widget.options[1]` | option $\displaystyle\int_1^4\!\int_0^2 f\,dx\,dy$ -- The inner $dx$ has the $y$ limits, 0 to 2. Inner limits go w... | correct | Limits pair with their own variable; both orders valid on a rectangle. |
| `quiz[3].widget.options[2]` | option $\displaystyle\int_1^4 f\,dx$ -- That is one slice. You still need to add the slices over $y$ from 0 to 2. | correct | Limits pair with their own variable; both orders valid on a rectangle. |
| `quiz[3].feedback.generic` | Not quite right. Match each pair of limits to its own variable. | correct | Limits pair with their own variable; both orders valid on a rectangle. |
| `quiz[3].explain.text` | The inner integral is $dx$, so it takes the $x$ limits, 1 to 4. The outer $dy$ takes 0 to 2. Swapping both ... | correct | Limits pair with their own variable; both orders valid on a rectangle. |

## l14-other-regions

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Set up a double integral over a region with curved edges. | correct | Stewart, Calculus (8th ed.) 15.2 (double integrals over general regions, type I and type II). |
| `objectives[1]` | Reverse the order of integration by rewriting the limits. | correct | Stewart, Calculus (8th ed.) 15.2 (double integrals over general regions, type I and type II). |
| `screens[0].prose` | The shaded region $R$ lies between the line $y = x$ and the parabola $y = x^2$. A vertical strip runs acros... | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].widget.wrong[0]` | slip far-end: None | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].widget.wrong[1]` | slip near-start: None | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].hints[0].text` | Watch the length in the caption as you drag. | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].hints[1].text` | The strip shrinks to nothing at both corners, where the curves meet. | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].hints[2].text` | The length is $x - x^2$. It is largest halfway between the corners, at $x = \tfrac{1}{2}$. | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].feedback.generic` | Not quite right. Watch the length in the caption and stop where it peaks. | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].feedback.byKey.far-end` | Near $x = 1$ the line and the parabola meet, so the strip shrinks to nothing. | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].feedback.byKey.near-start` | Near $x = 0$ both curves start at 0, so the strip has almost no length. | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].feedback.byKey.P` | Close, but not the peak. The length $x - x^2$ is largest at $x = 0.5$. | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[0].explain.text` | The strip's length is top minus bottom, $x - x^2$. Its derivative $1 - 2x$ is zero at $x = \tfrac{1}{2}$, w... | correct | Strip length x - x^2, derivative 1 - 2x, maximum 1/4 at x = 1/2. Canvas: P snaps to multiples of 0.05 on y = x, so x = 0.5 is reachable (target tolerance 0.03). |
| `screens[1].prose` | Drag the strip from one corner of $R$ to the other. Watch both of its ends. | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].widget.options[0]` | option Bottom on $y = x^2$, top on $y = x$: both ends move with $x$ [key] | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].widget.options[1]` | option Bottom at $y = 0$, top at $y = 1$ -- That is the unit square around $R$. The strip starts on the parabola a... | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].widget.options[2]` | option Bottom on $y = x$, top on $y = x^2$ -- At $x = 0.5$ the parabola is at 0.25, below the line at 0.5. The par... | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].widget.options[3]` | option The bottom stays at 0 and only the top moves -- Drag to $x = 0.8$: the bottom sits at 0.64 on the parabola,... | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].hints[0].text` | Stop at $x = 0.5$ and read both ends. | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].hints[1].text` | At $x = 0.5$ the ends are 0.25 and 0.5. | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].hints[2].text` | 0.25 is $0.5^2$ and 0.5 is $0.5$: the parabola, then the line. | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].feedback.generic` | Not quite right. Read the two ends at two positions and compare. | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[1].explain.text` | Each strip runs from $y = x^2$ up to $y = x$. Unlike a rectangle, the limits change from strip to strip. Th... | correct | On 0 < x < 1, x^2 < x, so the parabola is the lower end. |
| `screens[2].prose` | A strip of width $dx$ has area about $(\text{top} - \text{bottom})\,dx$. As an integral, the strip's length... | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].widget.answer` | key x-x^2 | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].widget.wrong[0]` | slip reversed: x^2-x | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].widget.wrong[1]` | slip const: 1 | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].widget.wrong[2]` | slip from-zero: x | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].hints[0].text` | Integrating 1 in $y$ gives $y$. | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].hints[1].text` | Evaluate $y$ at the top, $x$, and at the bottom, $x^2$. | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].hints[2].text` | $[y]_{x^2}^{x} = x - x^2$. | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].feedback.generic` | Not quite right. Integrate 1 in $y$, then substitute the top limit minus the bottom limit. | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].feedback.byKey.reversed` | You took bottom minus top. That makes every strip negative; it is top minus bottom. | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].feedback.byKey.const` | You used the limits 0 and 1. In $R$ the strip starts at $x^2$ and stops at $x$. | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].feedback.byKey.from-zero` | You started the strip at $y = 0$. It starts on the parabola, at $y = x^2$. | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[2].explain.text` | $\int_{x^2}^{x} 1\,dy = x - x^2$: the strip's length. It still contains $x$, which is right: the outer inte... | correct | int_{x^2}^{x} 1 dy = x - x^2. |
| `screens[3].canvas.state.caption` | $\iint_R 1\,dA = \int_0^1\!\int_{x^2}^{x} 1\,dy\,dx$ | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].prose` | Add the strips from $x = 0$ to $x = 1$. With integrand 1, the double integral $\iint_R 1\,dA$ adds up floor... | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].widget.answer` | key 0.1667 | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].widget.wrong[0]` | slip line-only: 0.5 | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].widget.wrong[1]` | slip parabola-only: 0.3333 | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].widget.wrong[2]` | slip const: 1 | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].widget.wrong[3]` | slip reversed: -0.1667 | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].widget.accept` | Any form equal to $\tfrac{1}{6}$, or 0.1667 ± 0.0005. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].hints[0].text` | Integrate the strip length $x - x^2$ from 0 to 1. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].hints[1].text` | $\int_0^1 x\,dx = \tfrac{1}{2}$ and $\int_0^1 x^2\,dx = \tfrac{1}{3}$. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].hints[2].text` | $\tfrac{1}{2} - \tfrac{1}{3} = \tfrac{1}{6}$. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].feedback.generic` | Not quite right. Integrate the strip length $x - x^2$ over $x$ from 0 to 1. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].feedback.byKey.line-only` | That is the area under the line. Take away the area under the parabola. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].feedback.byKey.parabola-only` | That is the area under the parabola. $R$ is the gap between the two curves. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].feedback.byKey.const` | You integrated over the whole unit square. In $R$ each strip is only $x - x^2$ long. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].feedback.byKey.reversed` | An area cannot be negative. You took the parabola minus the line. | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[3].explain.text` | The strips add to $\int_0^1 (x - x^2)\,dx = \tfrac{1}{6}$. So $\iint_R 1\,dA = \tfrac{1}{6}$, the area of $... | correct | int_0^1 (x - x^2) dx = 1/6; slips 1/2, 1/3, 1, -1/6 (sympy). |
| `screens[4].canvas.state.caption` | $\iint_R x\,dA = \int_0^1\!\int_{x^2}^{x} x\,dy\,dx$ | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].prose` | Now a height that varies: $f(x, y) = x$ over the same region. Inside the strip at $x$, the height $x$ is co... | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].widget.answer` | key 0.0833 | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].widget.wrong[0]` | slip const: 0.5 | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].widget.wrong[1]` | slip area: 0.1667 | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].widget.accept` | Any form equal to $\tfrac{1}{12}$, or 0.0833 ± 0.0005. | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].hints[0].text` | The inner integral is $\int_{x^2}^{x} x\,dy$, with $x$ constant. | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].hints[1].text` | It is $x(x - x^2) = x^2 - x^3$. | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].hints[2].text` | $\int_0^1 (x^2 - x^3)\,dx = \tfrac{1}{3} - \tfrac{1}{4}$. | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].feedback.generic` | Not quite right. The inner integral is $x$ times the strip length. | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].feedback.byKey.const` | You used the limits 0 to 1 in $y$. In $R$ the strip runs from $x^2$ to $x$. | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].feedback.byKey.area` | That is the area of $R$. Each strip's area is multiplied by its height, $x$. | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[4].explain.text` | Each strip contributes height times length: $x(x - x^2)$. Then $\int_0^1 (x^2 - x^3)\,dx = \tfrac{1}{12}$. ... | correct | int_0^1 x(x - x^2) dx = 1/12; mean x = (1/12)/(1/6) = 1/2. |
| `screens[5].prose` | Slice the other way: a horizontal strip at height $y$. Drag $P$ and watch where the strip starts and stops. | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].widget.options[0]` | option $\displaystyle\int_0^1\!\int_{y}^{\sqrt{y}} 1\,dx\,dy$ [key] | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].widget.options[1]` | option $\displaystyle\int_0^1\!\int_{x^2}^{x} 1\,dx\,dy$ -- You swapped $dy\,dx$ to $dx\,dy$ but kept the old limi... | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].widget.options[2]` | option $\displaystyle\int_0^1\!\int_{\sqrt{y}}^{y} 1\,dx\,dy$ -- Left and right are the wrong way round. The line ... | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].widget.options[3]` | option $\displaystyle\int_0^1\!\int_{y^2}^{y} 1\,dx\,dy$ -- You solved $y = x^2$ as $x = y^2$. It gives $x = \sqrt... | wrong | F2. int_0^1 int_{y^2}^{y} 1 dx dy = 1/2 - 1/3 = 1/6, the area of R (mirror region): the distractor also gives the area. |
| `screens[5].hints[0].text` | At height $y$, which curve does the strip leave from, and which does it reach? | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].hints[1].text` | It starts on the line, where $x = y$, and ends on the parabola. | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].hints[2].text` | On the parabola $y = x^2$, so $x = \sqrt{y}$. The strip runs from $x = y$ to $x = \sqrt{y}$, and $y$ goes f... | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].feedback.generic` | Not quite right. Write both curves as $x$ in terms of $y$, then read left to right. | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[5].explain.text` | Write each curve as $x$ in terms of $y$: the line is $x = y$ and the parabola is $x = \sqrt{y}$. The strip ... | correct | Type II description: y <= x <= sqrt(y), 0 <= y <= 1; int (sqrt y - y) dy = 1/6. Each option evaluated with sympy. |
| `screens[6].canvas.state.caption` | $R$ fits inside the unit square, but it is not the square | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].prose` | A classmate writes $\iint_R xy\,dA = \int_0^1\!\int_0^1 xy\,dy\,dx$, because $R$ sits inside $0 \le x \le 1... | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].widget.options[0]` | option $\dfrac{1}{24}$ [key] | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].widget.options[1]` | option $\dfrac{1}{4}$ -- That integrates over the whole unit square, as the classmate did. Most of the square is o... | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].widget.options[2]` | option $-\dfrac{1}{24}$ -- You ran $y$ from $x$ down to $x^2$. With a positive integrand on $R$ the answer must be... | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].widget.options[3]` | option $\dfrac{x^2 - x^4}{4}$ -- You integrated in $x$ first but kept the $x$ limits. An answer that still contain... | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].hints[0].text` | Use the strips you already know: $y$ from $x^2$ to $x$. | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].hints[1].text` | Inner: $\int_{x^2}^{x} xy\,dy = x\cdot\tfrac{x^2 - x^4}{2}$. | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].hints[2].text` | Outer: $\tfrac{1}{2}\int_0^1 (x^3 - x^5)\,dx = \tfrac{1}{2}\left(\tfrac{1}{4} - \tfrac{1}{6}\right)$. | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].feedback.generic` | Not quite right. Keep the strips' own limits, $x^2$ to $x$, then integrate over $x$. | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].feedback.byKey.square` | You used constant limits, 0 to 1, on a curved region. That adds the volume over the whole square, $\tfrac{1... | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[6].explain.text` | Constant limits only fit a rectangle. With the strip limits, $\int_{x^2}^{x} xy\,dy = \tfrac{x^3 - x^5}{2}$... | correct | int_0^1 int_{x^2}^{x} xy dy dx = 1/24; square gives 1/4 = 6/24. |
| `screens[7].prose` | You set the region up both ways. If $R$ is $a \le x \le b$, $g_1(x) \le y \le g_2(x)$, or $c \le y \le d$, ... | imprecise | F22. "or" should be "and": both equalities need R to be type I and type II. |
| `screens[7].widget.options[0]` | option From $x = y$ to $x = 1$ [key] | correct | Stewart, Calculus (8th ed.) 15.2 equations 3 and 5: the two forms hold for a region that is both type I and type II. |
| `screens[7].widget.options[1]` | option From $x = 0$ to $x = y$ -- That strip lies left of the line $y = x$, in the other half of the square. | correct | Stewart, Calculus (8th ed.) 15.2 equations 3 and 5: the two forms hold for a region that is both type I and type II. |
| `screens[7].widget.options[2]` | option From $x = 0$ to $x = 1$ -- Constant limits fill the square. At height $y$ the triangle starts at the line $... | correct | Stewart, Calculus (8th ed.) 15.2 equations 3 and 5: the two forms hold for a region that is both type I and type II. |
| `screens[7].feedback.generic` | Not quite right. Draw a horizontal line at height $y$ and find where it enters and leaves $T$. | correct | Stewart, Calculus (8th ed.) 15.2 equations 3 and 5: the two forms hold for a region that is both type I and type II. |
| `screens[8].prose` | Write out the area of $R$ with horizontal strips, one justified line at a time. | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].widget.answer` | key ['d1', 'd2', 'd3', 'd4', 'd5'] | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].widget.lines[0]` | step For fixed $y$, $x$ runs from $x = y$ to $x = \sqrt{y}$; $y$ runs from 0 to 1 | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].widget.lines[1]` | step Area $= \int_0^1\!\int_{y}^{\sqrt{y}} 1\,dx\,dy$: integrate 1 across each strip, then stack the strips | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].widget.lines[2]` | step $= \int_0^1 (\sqrt{y} - y)\,dy$: the inner integral is right end minus left end | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].widget.lines[3]` | step $= \left[\tfrac{2}{3}y^{3/2} - \tfrac{1}{2}y^2\right]_0^1$: antiderivatives of $y^{1/2}$ and $y$ | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].widget.lines[4]` | step $= \tfrac{2}{3} - \tfrac{1}{2} = \tfrac{1}{6}$: the same area as with vertical strips | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].hints[0].text` | Before any integral, describe the region. | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].hints[1].text` | The limits come first, then the set-up, then the inner integral. | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].hints[2].text` | Describe the strips, write the double integral, do the inner integral, find antiderivatives, then evaluate. | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].feedback.generic` | Not quite right. The limits must be known before the integral can be written. | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].feedback.byKey.d1` | The description of the strips comes first: the set-up needs its limits. | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].feedback.byKey.d4` | The antiderivative comes after the inner integral has been done. | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[8].explain.text` | The description gives the limits, and the limits give the set-up. The inner integral is a strip's length, $... | correct | int_0^1 (sqrt y - y) dy = 2/3 - 1/2 = 1/6. |
| `screens[9].canvas.state.caption` | The band $/x - y/ \le 0.25$ | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].prose` | Two orders arrive at independent uniform times $X$ and $Y$ in a one-minute window. They cross only if they ... | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].widget.answer` | key 0.4375 | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].widget.wrong[0]` | slip gap: 0.25 | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].widget.wrong[1]` | slip strip: 0.5 | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].widget.wrong[2]` | slip complement: 0.5625 | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].widget.accept` | $\tfrac{7}{16} = 0.4375$: $1 - 0.75^2$. | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].hints[0].text` | The band is awkward, but what is left of the square is two triangles. | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].hints[1].text` | Each corner triangle has legs 0.75, so area $\tfrac{0.75^2}{2}$. | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].hints[2].text` | Band $= 1 - 2 \times \tfrac{0.75^2}{2} = 1 - 0.5625$. | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].feedback.generic` | Not quite right. Find the area of the two corner triangles and take it from 1. | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].feedback.byKey.gap` | 0.25 is the gap as a share of the minute. The band is wider than that: it extends 0.25 either side of the d... | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].feedback.byKey.strip` | You took the band as a full strip of width 0.5. Its ends are clipped by the corners of the square. | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].feedback.byKey.complement` | 0.5625 is the two corner triangles: the chance the orders miss each other. | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `screens[9].explain.text` | With density 1, a probability is an area. The two corner triangles have area $\tfrac{0.75^2}{2}$ each, so t... | correct | Band |x-y| <= 1/4 in the unit square: 1 - 0.75^2 = 7/16; Monte Carlo 400,000 draws (script l14 s9). |
| `summary.ideas[0]` | On a curved region, each strip has its own ends: the inner limits are functions of the outer variable. | correct | Stewart, Calculus (8th ed.) 15.2. |
| `summary.ideas[1]` | With integrand 1 the double integral is the region's area: $\iint_R 1\,dA = \tfrac{1}{6}$ between $y = x^2$... | correct | Stewart, Calculus (8th ed.) 15.2. |
| `summary.ideas[2]` | To swap the order, redraw the strips the other way. Then rewrite every curve as $x$ in terms of $y$. | correct | Stewart, Calculus (8th ed.) 15.2. |
| `summary.formula.name` | Integral over a region | correct | Stewart, Calculus (8th ed.) 15.2. |
| `summary.formula.tex` | \iint_R f\,dA = \int_a^b\!\int_{g_1(x)}^{g_2(x)} f(x, y)\,dy\,dx | correct | Stewart, Calculus (8th ed.) 15.2. |
| `summary.formula.note` | Outer limits are numbers. If the answer still contains a variable, the limits do not match the order. | correct | Stewart, Calculus (8th ed.) 15.2. |
| `summary.trap` | Constant limits on a curved region integrate over the bounding rectangle: $\tfrac{1}{4}$ instead of $\tfrac... | correct | Stewart, Calculus (8th ed.) 15.2. |
| `quiz[0].prose` | $R$ lies between $y = x^3$ and $y = x$ for $0 \le x \le 1$. | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].widget.answer` | key 0.25 | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].widget.wrong[0]` | slip line: 0.5 | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].widget.wrong[1]` | slip const: 1 | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].widget.accept` | $\tfrac{1}{4}$: $\tfrac{1}{2} - \tfrac{1}{4}$. | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].feedback.generic` | Not quite right. The inner integral is the strip length $x - x^3$. | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].feedback.byKey.line` | That is the area under the line. Take away the area under $y = x^3$. | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].feedback.byKey.const` | You used constant limits, which give the unit square. | correct | 1/2 - 1/4 = 1/4. |
| `quiz[0].explain.text` | The inner integral is $x - x^3$, the strip's length. Integrating from 0 to 1 gives $\tfrac{1}{2} - \tfrac{1... | correct | 1/2 - 1/4 = 1/4. |
| `quiz[1].prose` | $R$ is bounded by $y = 0$, $x = 1$ and $y = x^2$: the area under the parabola from 0 to 1. | correct | y <= x^2 means x >= sqrt y; area 1 - 2/3 = 1/3. |
| `quiz[1].widget.options[0]` | option From $x = \sqrt{y}$ to $x = 1$ [key] | correct | y <= x^2 means x >= sqrt y; area 1 - 2/3 = 1/3. |
| `quiz[1].widget.options[1]` | option From $x = 0$ to $x = \sqrt{y}$ -- That strip lies above the parabola, outside $R$. $R$ is to the right of t... | correct | y <= x^2 means x >= sqrt y; area 1 - 2/3 = 1/3. |
| `quiz[1].widget.options[2]` | option From $x = y^2$ to $x = 1$ -- You solved $y = x^2$ as $x = y^2$. It gives $x = \sqrt{y}$. | correct | y <= x^2 means x >= sqrt y; area 1 - 2/3 = 1/3. |
| `quiz[1].widget.options[3]` | option From $x = 0$ to $x = 1$ -- That fills the whole square. At height $y$, $R$ starts at the parabola. | correct | y <= x^2 means x >= sqrt y; area 1 - 2/3 = 1/3. |
| `quiz[1].feedback.generic` | Not quite right. Draw a horizontal line at height $y$ and find where it is inside $R$. | correct | y <= x^2 means x >= sqrt y; area 1 - 2/3 = 1/3. |
| `quiz[1].explain.text` | Under the parabola, a point at height $y$ needs $y \le x^2$, so $x \ge \sqrt{y}$. The edge $x = 1$ closes i... | correct | y <= x^2 means x >= sqrt y; area 1 - 2/3 = 1/3. |
| `quiz[2].prose` | $R$ is the region between $y = x^2$ and $y = x$ from the lesson. | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].widget.answer` | key 0.0667 | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].widget.wrong[0]` | slip const: 0.5 | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].widget.wrong[1]` | slip area: 0.1667 | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].widget.accept` | Any form equal to $\tfrac{1}{15}$, or 0.0667 ± 0.0005. | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].feedback.generic` | Not quite right. Inner: $\int_{x^2}^{x} y\,dy = \tfrac{x^2 - x^4}{2}$. | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].feedback.byKey.const` | You used the limits 0 to 1 for $y$, which covers the whole square. | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].feedback.byKey.area` | That is the area. Each point is weighted by its height $y$. | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[2].explain.text` | The inner integral is $\left[\tfrac{y^2}{2}\right]_{x^2}^{x} = \tfrac{x^2 - x^4}{2}$. Then $\tfrac{1}{2}\le... | correct | (1/2)(1/3 - 1/5) = 1/15. |
| `quiz[3].prose` | $X$ and $Y$ are independent and uniform on $[0, 1]$, so $(X, Y)$ is uniform on the unit square. | correct | Area under y = x^2 in the unit square is 1/3; Monte Carlo (script l14 q3). |
| `quiz[3].widget.options[0]` | option $\dfrac{1}{3}$ [key] | correct | Area under y = x^2 in the unit square is 1/3; Monte Carlo (script l14 q3). |
| `quiz[3].widget.options[1]` | option $\dfrac{2}{3}$ -- That is the area above the parabola, $P(Y > X^2)$. | correct | Area under y = x^2 in the unit square is 1/3; Monte Carlo (script l14 q3). |
| `quiz[3].widget.options[2]` | option $\dfrac{1}{2}$ -- That is $P(Y < X)$, under the diagonal. The parabola sits below the diagonal. | correct | Area under y = x^2 in the unit square is 1/3; Monte Carlo (script l14 q3). |
| `quiz[3].widget.options[3]` | option $\dfrac{1}{6}$ -- That is the region between $y = x^2$ and $y = x$, not the region under the parabola. | correct | Area under y = x^2 in the unit square is 1/3; Monte Carlo (script l14 q3). |
| `quiz[3].feedback.generic` | Not quite right. The probability is the area under $y = x^2$ inside the square. | correct | Area under y = x^2 in the unit square is 1/3; Monte Carlo (script l14 q3). |
| `quiz[3].explain.text` | With density 1 the probability is the area of $\{y < x^2\}$. Its strips run from 0 to $x^2$, so the area is... | correct | Area under y = x^2 in the unit square is 1/3; Monte Carlo (script l14 q3). |

## l15-polar

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Evaluate a double integral in polar coordinates. | correct | Stewart, Calculus (8th ed.) 15.3 (double integrals in polar coordinates). |
| `objectives[1]` | Explain why the area element is $r\,dr\,d\theta$. | correct | Stewart, Calculus (8th ed.) 15.3 (double integrals in polar coordinates). |
| `screens[0].prose` | Cut the plane like a dartboard: circles every $\Delta r = 0.3$ and rays every $\Delta\theta = 15°$. Every p... | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].widget.answer` | key 4 | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].widget.wrong[0]` | slip same: 1 | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].widget.wrong[1]` | slip square: 16 | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].widget.accept` | 4 exactly: the area is proportional to $r$, and $\tfrac{2}{0.5} = 4$. | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].hints[0].text` | Read the area in the caption at $r = 0.5$ and at $r = 2$. | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].hints[1].text` | The radial side stays 0.3. The arc side is $r\,\Delta\theta$, so it grows with $r$. | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].hints[2].text` | Areas: about 0.0393 at $r = 0.5$ and 0.1571 at $r = 2$. Divide. | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].feedback.generic` | Not quite right. Compare the two areas in the caption. | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].feedback.byKey.same` | Same $\Delta r$ and $\Delta\theta$ does not mean the same size. The arc side stretches as $r$ grows. | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].feedback.byKey.square` | Only one side grows with $r$. The radial side stays 0.3, so the area grows like $r$, not $r^2$. | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[0].explain.text` | The radial side is always 0.3, but the arc side is $r\,\Delta\theta$. So a cell's area is about $r\,\Delta ... | correct | Annular sector area (1/2)((r+0.15)^2 - (r-0.15)^2) dtheta = 0.3 r dtheta, linear in r: ratio 2/0.5 = 4. Slider reaches r = 0.5 and 2 (step 0.25). |
| `screens[1].prose` | Shrink the cell. It becomes a near-rectangle. One side is $dr$ along the ray. The other is an arc of angle ... | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].widget.options[0]` | option $dA = r\,dr\,d\theta$ [key] | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].widget.options[1]` | option $dA = dr\,d\theta$ -- That treats the cell as a square in $(r, \theta)$. The arc side is $r\,d\theta$, whic... | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].widget.options[2]` | option $dA = r^2\,dr\,d\theta$ -- Only the arc side carries an $r$. The radial side is $dr$, so one factor of $r$. | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].widget.options[3]` | option $dA = \tfrac{1}{2}r^2\,d\theta$ -- That is a whole wedge from the origin out to $r$, not a thin cell of dep... | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].hints[0].text` | An arc of angle $d\theta$ on a circle of radius $r$ has length $r\,d\theta$. | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].hints[1].text` | Multiply the two sides of the near-rectangle. | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].hints[2].text` | $dr \times r\,d\theta = r\,dr\,d\theta$. | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].feedback.generic` | Not quite right. Multiply the radial side by the arc side. | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[1].explain.text` | The sides are $dr$ and $r\,d\theta$, so $dA = r\,dr\,d\theta$. The extra $r$ is the stretch you saw: outer ... | correct | Stewart, Calculus (8th ed.) 15.3: dA = r dr dtheta. |
| `screens[2].canvas.state.caption` | A disc: $0 \le r \le a$, $0 \le \theta \le 2\pi$ (here $a = 2$) | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].prose` | A disc of radius $a$ is the rectangle $0 \le r \le a$, $0 \le \theta \le 2\pi$ in polar coordinates. Its ar... | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].widget.answer` | key \pi a^2 | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].widget.wrong[0]` | slip no-r: 2\pi a | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].widget.wrong[1]` | slip no-theta: \frac{a^2}{2} | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].widget.wrong[2]` | slip no-half: 2\pi a^2 | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].hints[0].text` | Inner first: $\int_0^a r\,dr$. | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].hints[1].text` | $\int_0^a r\,dr = \tfrac{a^2}{2}$, which does not depend on $\theta$. | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].hints[2].text` | Outer: $\int_0^{2\pi} \tfrac{a^2}{2}\,d\theta = 2\pi \cdot \tfrac{a^2}{2}$. | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].feedback.generic` | Not quite right. Integrate $r$ from 0 to $a$, then multiply by the $2\pi$ of the outer integral. | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].feedback.byKey.no-r` | You integrated 1 in $r$, dropping the $r$ from $dA$. That gives the circumference, $2\pi a$, not the area. | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].feedback.byKey.no-theta` | That is the inner integral only. The outer integral over $\theta$ multiplies by $2\pi$. | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].feedback.byKey.no-half` | $\int_0^a r\,dr = \tfrac{a^2}{2}$: raising the power divides by 2. | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[2].explain.text` | The inner integral is $\tfrac{a^2}{2}$ and the outer multiplies by $2\pi$: $\pi a^2$. Without the $r$ we wo... | correct | int_0^{2pi} int_0^a r dr dtheta = pi a^2; slips 2 pi a, a^2/2, 2 pi a^2. |
| `screens[3].canvas.state.caption` | Contours at $r = 0.5, 1, 1.5$: heights 0.78, 0.37, 0.11. Shaded: the unit disc | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].prose` | The height $e^{-(x^2 + y^2)}$ is a bump: 1 at the origin, falling off in every direction. In polar, $x^2 + ... | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].widget.answer` | key 1.9859 | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].widget.wrong[0]` | slip no-half: 3.9717 | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].widget.wrong[1]` | slip sign: -1.9859 | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].widget.wrong[2]` | slip no-theta: 0.3161 | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].widget.accept` | $\pi(1 - e^{-1}) \approx 1.9859$. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].hints[0].text` | Write it as $\int_0^{2\pi}\!\int_0^1 e^{-r^2}\,r\,dr\,d\theta$. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].hints[1].text` | Inner: substitute $u = r^2$, so $r\,dr = \tfrac{1}{2}\,du$. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].hints[2].text` | Inner $= \tfrac{1}{2}(1 - e^{-1})$. Multiply by $2\pi$. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].feedback.generic` | Not quite right. Use $dA = r\,dr\,d\theta$, then substitute $u = r^2$ in the inner integral. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].feedback.byKey.no-half` | With $u = r^2$, $du = 2r\,dr$, so $r\,dr = \tfrac{1}{2}\,du$. You dropped the $\tfrac{1}{2}$. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].feedback.byKey.sign` | The antiderivative of $e^{-u}$ is $-e^{-u}$. Evaluated from 0 to 1 it gives $1 - e^{-1}$, which is positive. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].feedback.byKey.no-theta` | That is the inner integral. The outer integral over $\theta$ multiplies by $2\pi$. | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[3].explain.text` | In polar the integral is $\int_0^{2\pi}\!\int_0^1 e^{-r^2} r\,dr\,d\theta$. The $r$ is exactly what $u = r^... | correct | pi(1 - e^-1) = 1.98587; checked by Cartesian quadrature over the disc (script l15 s3). Contour heights e^-0.25, e^-1, e^-2.25 = 0.78, 0.37, 0.11. |
| `screens[4].canvas.state.caption` | Two polar cells with equal $\Delta r$ and $\Delta\theta$ | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].prose` | A classmate converts $\iint (x^2 + y^2)\,dA$ over the unit disc to $\int_0^{2\pi}\!\int_0^1 r^2\,dr\,d\thet... | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].widget.options[0]` | option $\dfrac{\pi}{2}$ [key] | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].widget.options[1]` | option $\dfrac{2\pi}{3}$ -- That is the classmate's integral, with no $r$ from $dA$. It counts the near and far ce... | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].widget.options[2]` | option $\pi$ -- You used $x^2 + y^2 = 1$, its value on the rim. Inside the disc it is smaller, down to 0 at the ce... | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].widget.options[3]` | option $\dfrac{1}{4}$ -- That is the inner integral, $\int_0^1 r^3\,dr$. The outer integral multiplies by $2\pi$. | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].hints[0].text` | What is $dA$ in polar coordinates? | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].hints[1].text` | $dA = r\,dr\,d\theta$, and $x^2 + y^2 = r^2$, so the integrand becomes $r^2 \cdot r$. | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].hints[2].text` | $\int_0^1 r^3\,dr = \tfrac{1}{4}$. Times $2\pi$ gives $\tfrac{\pi}{2}$. | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].feedback.generic` | Not quite right. Convert the integrand and the area element: both change. | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].feedback.byKey.no-r` | You forgot the $r$ in $dA = r\,dr\,d\theta$. The far cell holds over twice the floor of the near one, and t... | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[4].explain.text` | The integrand becomes $r^2$ and the area element becomes $r\,dr\,d\theta$: together $r^3$. So the value is ... | correct | 2pi int_0^1 r^3 dr = pi/2; without r, 2pi/3; cell areas proportional to mid-radius 0.375 and 0.875. |
| `screens[5].canvas.state.caption` | $1 \le r \le 2$, $0 \le \theta \le \tfrac{\pi}{2}$ | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].prose` | Polar coordinates also handle a ring or a slice of one. This region is a quarter of a ring: $1 \le r \le 2$... | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].widget.answer` | key 2.3562 | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].widget.wrong[0]` | slip no-r: 1.5708 | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].widget.wrong[1]` | slip full: 9.4248 | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].widget.wrong[2]` | slip quarter-disc: 3.1416 | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].widget.accept` | $\tfrac{3\pi}{4} \approx 2.3562$. | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].hints[0].text` | The limits are constants: $r$ from 1 to 2, $\theta$ from 0 to $\tfrac{\pi}{2}$. | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].hints[1].text` | Inner: $\int_1^2 r\,dr = \tfrac{4 - 1}{2} = \tfrac{3}{2}$. | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].hints[2].text` | Outer: $\tfrac{3}{2} \times \tfrac{\pi}{2} = \tfrac{3\pi}{4}$. | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].feedback.generic` | Not quite right. Integrate $r$ from 1 to 2, then multiply by the angle, $\tfrac{\pi}{2}$. | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].feedback.byKey.no-r` | You integrated 1 in $r$ and got 1. With $dA = r\,dr\,d\theta$ the inner integral is $\int_1^2 r\,dr = \tfra... | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].feedback.byKey.full` | That is the whole ring, $\theta$ from 0 to $2\pi$. This region is a quarter of it. | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].feedback.byKey.quarter-disc` | That runs $r$ from 0 to 2. The hole of radius 1 is not part of the region. | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[5].explain.text` | In polar coordinates the region is a rectangle: $r$ from 1 to 2, $\theta$ from 0 to $\tfrac{\pi}{2}$. The a... | correct | (pi/2)(3/2) = 3pi/4 = 2.3562; slips pi/2, 3pi, pi. |
| `screens[6].prose` | To switch to polar, write $x = r\cos\theta$ and $y = r\sin\theta$. Describe the region by ranges of $r$ and... | correct | x^2+y^2 <= 4, y >= 0 is 0 <= r <= 2, 0 <= theta <= pi. |
| `screens[6].widget.options[0]` | option $0 \le r \le 2$, $0 \le \theta \le \pi$ [key] | correct | x^2+y^2 <= 4, y >= 0 is 0 <= r <= 2, 0 <= theta <= pi. |
| `screens[6].widget.options[1]` | option $0 \le r \le 2$, $0 \le \theta \le 2\pi$ -- That is the whole disc. $y \ge 0$ keeps only the top half, $\th... | correct | x^2+y^2 <= 4, y >= 0 is 0 <= r <= 2, 0 <= theta <= pi. |
| `screens[6].widget.options[2]` | option $0 \le r \le 4$, $0 \le \theta \le \pi$ -- $x^2 + y^2 \le 4$ means $r^2 \le 4$, so $r \le 2$. | correct | x^2+y^2 <= 4, y >= 0 is 0 <= r <= 2, 0 <= theta <= pi. |
| `screens[6].widget.options[3]` | option $0 \le r \le 2$, $0 \le \theta \le \tfrac{\pi}{2}$ -- That is the first quadrant only. $y \ge 0$ allows neg... | correct | x^2+y^2 <= 4, y >= 0 is 0 <= r <= 2, 0 <= theta <= pi. |
| `screens[6].feedback.generic` | Not quite right. Find the largest $r$, then the angles where $y \ge 0$. | correct | x^2+y^2 <= 4, y >= 0 is 0 <= r <= 2, 0 <= theta <= pi. |
| `screens[7].prose` | Now the bump over a disc of any radius $R$. Put the steps of $\iint e^{-(x^2+y^2)}\,dA = \pi(1 - e^{-R^2})$... | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].widget.answer` | key ['p1', 'p2', 'p3', 'p4', 'p5'] | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].widget.lines[0]` | step The disc is $0 \le r \le R$, $0 \le \theta \le 2\pi$, with $x^2 + y^2 = r^2$ and $dA = r\,dr\,d\theta$ | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].widget.lines[1]` | step $\iint e^{-(x^2+y^2)}\,dA = \int_0^{2\pi}\!\int_0^R e^{-r^2}\,r\,dr\,d\theta$: substitute all three | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].widget.lines[2]` | step Inner, with $u = r^2$ and $r\,dr = \tfrac{1}{2}\,du$: $\int_0^R e^{-r^2} r\,dr = \tfrac{1}{2}\int_0^{R^2} e... | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].widget.lines[3]` | step Outer: the inner result has no $\theta$ in it, so integrating over $\theta$ multiplies by $2\pi$ | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].widget.lines[4]` | step $= 2\pi \cdot \tfrac{1}{2}(1 - e^{-R^2}) = \pi(1 - e^{-R^2})$ | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].hints[0].text` | Describe the region and the area element before writing any integral. | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].hints[1].text` | After the set-up, do the inner $r$ integral by substitution. | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].hints[2].text` | Region, set-up, inner integral by $u = r^2$, outer integral by $2\pi$, then simplify. | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].feedback.generic` | Not quite right. The region and $dA$ come before the integral, and the inner integral before the outer. | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].feedback.byKey.p4` | The outer step multiplies the inner result, so the inner integral must be done first. | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].feedback.byKey.p2` | The polar set-up needs the region and $dA$ from the description line first. | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[7].explain.text` | The $r$ from $dA$ pairs with $e^{-r^2}$ so that $u = r^2$ works. Without it, $\int e^{-r^2}\,dr$ has no ele... | correct | u = r^2: int_0^R e^{-r^2} r dr = (1 - e^{-R^2})/2; e^{-x^2} has no elementary antiderivative (Liouville). |
| `screens[8].canvas.state.caption` | Contours of the density and the limit circle | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].prose` | Two currency positions move $X\%$ and $Y\%$ in a day, with joint density $\tfrac{1}{\pi}e^{-(x^2+y^2)}$. A ... | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].widget.answer` | key 0.1054 | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].widget.wrong[0]` | slip inside: 0.8946 | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].widget.wrong[1]` | slip not-squared: 0.2231 | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].widget.wrong[2]` | slip no-half: 0.2108 | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].widget.accept` | $e^{-2.25} \approx 0.1054$. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].hints[0].text` | First find the chance of staying inside the circle of radius 1.5. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].hints[1].text` | Inside: $\tfrac{1}{\pi} \cdot \pi(1 - e^{-1.5^2}) = 1 - e^{-2.25}$. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].hints[2].text` | A breach is everything outside: $e^{-2.25}$. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].feedback.generic` | Not quite right. Use $\pi(1 - e^{-R^2})$ with $R = 1.5$, times $\tfrac{1}{\pi}$, then take it from 1. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].feedback.byKey.inside` | That is the chance of staying inside the limit. A breach is the rest: $1 - 0.8946$. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].feedback.byKey.not-squared` | You used $e^{-1.5}$. The formula has $e^{-R^2}$, and $1.5^2 = 2.25$. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].feedback.byKey.no-half` | You dropped the $\tfrac{1}{2}$ from $r\,dr = \tfrac{1}{2}\,du$, which doubles the answer. | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `screens[8].explain.text` | Inside the circle the chance is $\tfrac{1}{\pi}\cdot\pi(1 - e^{-2.25}) = 0.8946$, so a breach has chance $e... | correct | Density (1/pi)e^{-(x^2+y^2)} is two independent N(0, 1/2): P(R > 1.5) = e^{-2.25} = 0.1054; Monte Carlo (script l15 s8). Slips 0.8946, e^-1.5, 2e^-2.25. |
| `summary.ideas[0]` | A polar cell is a near-rectangle with sides $dr$ and $r\,d\theta$, so $dA = r\,dr\,d\theta$. Cells far from... | correct | Stewart, Calculus (8th ed.) 15.3. |
| `summary.ideas[1]` | Discs, rings and sectors are rectangles in $(r, \theta)$, with constant limits. | correct | Stewart, Calculus (8th ed.) 15.3. |
| `summary.ideas[2]` | The extra $r$ is what makes $\int e^{-r^2} r\,dr$ solvable: $\iint_{r \le R} e^{-(x^2+y^2)}\,dA = \pi(1 - e... | correct | Stewart, Calculus (8th ed.) 15.3. |
| `summary.formula.name` | Polar coordinates | correct | Stewart, Calculus (8th ed.) 15.3. |
| `summary.formula.tex` | \iint_R f\,dA = \int_\alpha^\beta\!\int_{r_1}^{r_2} f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta | correct | Stewart, Calculus (8th ed.) 15.3. |
| `summary.formula.note` | Convert the integrand, the region and the area element: all three. | correct | Stewart, Calculus (8th ed.) 15.3. |
| `summary.trap` | Forgetting the $r$ in $dA$ gives $2\pi a$ for a disc's area. It also gives $\tfrac{2\pi}{3}$ instead of $\t... | correct | Stewart, Calculus (8th ed.) 15.3. |
| `quiz[0].prose` | A sector of a disc has radius 3 and angle $\tfrac{\pi}{3}$. | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].widget.answer` | key 4.7124 | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].widget.wrong[0]` | slip no-r: 3.1416 | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].widget.wrong[1]` | slip disc: 28.2743 | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].widget.accept` | $\tfrac{3\pi}{2} \approx 4.7124$. | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].feedback.generic` | Not quite right. Inner $\int_0^3 r\,dr = \tfrac{9}{2}$, then multiply by the angle. | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].feedback.byKey.no-r` | You integrated 1 in $r$, dropping the $r$ of $dA$. | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].feedback.byKey.disc` | That is the whole disc. The sector is a sixth of it. | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[0].explain.text` | $\int_0^3 r\,dr = \tfrac{9}{2}$ and the angle is $\tfrac{\pi}{3}$, so the area is $\tfrac{3\pi}{2} \approx ... | correct | (9/2)(pi/3) = 3pi/2; slips pi, 9pi. |
| `quiz[1].prose` | Let $R$ be the ring $1 \le x^2 + y^2 \le 4$. The origin is not in $R$, so $\tfrac{1}{x^2 + y^2}$ is finite ... | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].widget.answer` | key 4.3552 | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].widget.wrong[0]` | slip no-r: 3.1416 | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].widget.wrong[1]` | slip no-theta: 0.6931 | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].widget.accept` | $2\pi\ln 2 \approx 4.3552$. | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].feedback.generic` | Not quite right. The integrand is $\tfrac{1}{r^2}$ and $dA = r\,dr\,d\theta$, so integrate $\tfrac{1}{r}$. | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].feedback.byKey.no-r` | You integrated $\tfrac{1}{r^2}$ without the $r$ of $dA$. With it the inner integrand is $\tfrac{1}{r}$. | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].feedback.byKey.no-theta` | That is the inner integral, $\ln 2$. Multiply by $2\pi$. | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[1].explain.text` | In polar the integrand is $\tfrac{1}{r^2}$, and the $r$ from $dA$ turns it into $\tfrac{1}{r}$. So the inne... | correct | 2pi ln 2 = 4.3552; slips pi (no r), ln 2. |
| `quiz[2].prose` | Over a disc of radius $R$, $\iint e^{-(x^2+y^2)}\,dA = \pi(1 - e^{-R^2})$. | correct | pi(1 - e^{-R^2}) -> pi. |
| `quiz[2].widget.options[0]` | option It tends to $\pi$ [key] | correct | pi(1 - e^{-R^2}) -> pi. |
| `quiz[2].widget.options[1]` | option It grows without limit -- The disc grows, but the height falls like $e^{-r^2}$, fast enough that the total ... | correct | pi(1 - e^{-R^2}) -> pi. |
| `quiz[2].widget.options[2]` | option It tends to 0 -- $e^{-R^2} \to 0$, so $1 - e^{-R^2} \to 1$, not 0. | correct | pi(1 - e^{-R^2}) -> pi. |
| `quiz[2].widget.options[3]` | option It tends to $2\pi$ -- The $2\pi$ from the outer integral was already halved by the $\tfrac{1}{2}$ from $u =... | correct | pi(1 - e^{-R^2}) -> pi. |
| `quiz[2].feedback.generic` | Not quite right. Look at what $e^{-R^2}$ does for large $R$. | correct | pi(1 - e^{-R^2}) -> pi. |
| `quiz[2].explain.text` | As $R \to \infty$, $e^{-R^2} \to 0$, so the whole volume under the bump is $\pi$. A finite volume over an i... | correct | pi(1 - e^{-R^2}) -> pi. |
| `quiz[3].prose` | $Q$ is the quarter disc $x^2 + y^2 \le 1$, $x \ge 0$, $y \ge 0$. | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].widget.answer` | key 0.3333 | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].widget.wrong[0]` | slip no-r: 0.5 | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].widget.wrong[1]` | slip full-angle: 0 | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].widget.accept` | Any form equal to $\tfrac{1}{3}$, or 0.3333 ± 0.0005. | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].feedback.generic` | Not quite right. Write $x = r\cos\theta$ and $dA = r\,dr\,d\theta$, then split. | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].feedback.byKey.no-r` | You left out the $r$ of $dA$: $\int_0^1 r\,dr = \tfrac{1}{2}$, where it should be $\int_0^1 r^2\,dr = \tfra... | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].feedback.byKey.full-angle` | You let $\theta$ run all the way round, where $\cos\theta$ cancels. $Q$ is the first quadrant only. | correct | (1/3)(1) = 1/3; slips 1/2, 0. |
| `quiz[3].explain.text` | The integrand is $r\cos\theta \cdot r = r^2\cos\theta$, a product, so it splits. $\int_0^1 r^2\,dr = \tfrac... | correct | (1/3)(1) = 1/3; slips 1/2, 0. |

## l16-bell-curve-area

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Evaluate $\int e^{-x^2}\,dx$ by squaring it and switching to polar coordinates. | correct | Stewart, Calculus (8th ed.) 15.3 exercise 40 (Gaussian integral); Casella and Berger 3.3 (normal density). |
| `objectives[1]` | Show that the normal density integrates to one. | correct | Stewart, Calculus (8th ed.) 15.3 exercise 40 (Gaussian integral); Casella and Berger 3.3 (normal density). |
| `screens[0].prose` | The bell curve $e^{-x^2}$ has no antiderivative made of familiar functions. Yet its area is finite. Push th... | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].widget.answer` | key 0.886 | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].widget.wrong[0]` | slip at-one: 0.747 | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].widget.wrong[1]` | slip one: 1 | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].widget.wrong[2]` | slip whole: 1.772 | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].widget.accept` | About 0.886; the exact value is $\tfrac{\sqrt{\pi}}{2} \approx 0.8862$. | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].hints[0].text` | Move $a$ to 2, then to 3. How much does the area still change? | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].hints[1].text` | Beyond $a = 2.5$ the curve is almost 0, so the area barely moves. | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].hints[2].text` | At $a = 3$ the label reads about 0.8862. | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].feedback.generic` | Not quite right. Push $a$ to 3 and read the area. | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].feedback.byKey.at-one` | 0.747 is the area up to $a = 1$. Push $a$ further; the area keeps growing a little. | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].feedback.byKey.one` | The area is not 1. Push $a$ to 3 and read the label. | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].feedback.byKey.whole` | That is both halves, from $-a$ to $a$. The shaded area starts at 0. | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[0].explain.text` | The area settles at about 0.8862. By symmetry the whole area, from $-\infty$ to $\infty$, is twice that: ab... | correct | (sqrt(pi)/2) erf(3) = 0.88621; erf(1) value 0.7468 (scipy). Slider reaches a = 3. |
| `screens[1].canvas.state.caption` | $I \approx 1.7725$ | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].prose` | So $I = \int_{-\infty}^{\infty} e^{-x^2}\,dx \approx 1.7725$. Without an antiderivative, we need another ro... | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].widget.answer` | key 3.1418 | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].widget.wrong[0]` | slip doubled: 3.545 | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].widget.wrong[1]` | slip root: 1.3314 | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].widget.accept` | $1.7725^2 \approx 3.1418$, within rounding of $\pi = 3.1416$. | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].hints[0].text` | Multiply 1.7725 by itself. | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].hints[1].text` | $1.7725^2$ is a little more than $1.77^2 = 3.1329$. | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].hints[2].text` | $1.7725 \times 1.7725 = 3.14175\ldots$ | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].feedback.generic` | Not quite right. Multiply 1.7725 by itself. | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].feedback.byKey.doubled` | You doubled 1.7725. Squaring multiplies it by itself. | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].feedback.byKey.root` | You took the square root. Squaring multiplies it by itself. | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[1].explain.text` | $I^2 \approx 3.1416$, which is $\pi$. A circle is hiding in a one-variable integral. Squaring $I$ turns it ... | correct | 1.7725^2 = 3.14175625, rounds to 3.1418. |
| `screens[2].canvas.state.caption` | Contours of $e^{-x^2}e^{-y^2}$: circles | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].prose` | The name of the variable does not matter, so $I = \int e^{-x^2}\,dx = \int e^{-y^2}\,dy$. Then $I^2 = \left... | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].widget.options[0]` | option $\displaystyle\iint e^{-(x^2 + y^2)}\,dA$ [key] | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].widget.options[1]` | option $\displaystyle\int e^{-2x^2}\,dx$ -- You squared the integrand. $I^2$ squares the integral: two separate va... | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].widget.options[2]` | option $\displaystyle\iint e^{-x^2y^2}\,dA$ -- You multiplied the exponents. $e^{-x^2}e^{-y^2}$ adds them: $e^{-(x... | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].widget.options[3]` | option $\displaystyle\iint e^{-(x + y)^2}\,dA$ -- You squared the sum $x + y$. The exponents add as $x^2 + y^2$, w... | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].hints[0].text` | Run the product rule for double integrals backwards: $(\int g)(\int h) = \iint g(x)h(y)\,dA$. | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].hints[1].text` | Here $g(x) = e^{-x^2}$ and $h(y) = e^{-y^2}$. | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].hints[2].text` | $e^{-x^2}e^{-y^2} = e^{-x^2 - y^2} = e^{-(x^2 + y^2)}$. | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].feedback.generic` | Not quite right. A product of a single $x$ integral and a single $y$ integral is a double integral of the p... | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[2].explain.text` | A product of integrals is the double integral of the product, as in the first lesson of this level. The pro... | correct | Product of single integrals is the double integral of the product (l13 s9), with e^{-x^2}e^{-y^2} = e^{-(x^2+y^2)}. |
| `screens[3].canvas.state.caption` | Discs of radius $R$ fill the plane | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].prose` | From the last lesson, over a disc of radius $R$: $\iint e^{-(x^2+y^2)}\,dA = \pi(1 - e^{-R^2})$. The whole ... | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].widget.answer` | key 3.1416 | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].widget.wrong[0]` | slip two-pi: 6.2832 | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].widget.wrong[1]` | slip unit-disc: 1.9859 | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].widget.wrong[2]` | slip zero: 0 | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].widget.accept` | $\pi \approx 3.1416$. | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].hints[0].text` | What does $e^{-R^2}$ do as $R$ grows? | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].hints[1].text` | $e^{-R^2} \to 0$. | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].hints[2].text` | So $\pi(1 - e^{-R^2}) \to \pi(1 - 0) = \pi$. | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].feedback.generic` | Not quite right. Let $e^{-R^2}$ go to 0 and simplify. | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].feedback.byKey.two-pi` | The $2\pi$ from the angle was halved by the $\tfrac{1}{2}$ from $u = r^2$. The limit is $\pi$. | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].feedback.byKey.unit-disc` | That is the disc of radius 1. Let $R$ grow without limit. | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].feedback.byKey.zero` | $e^{-R^2}$ tends to 0, so $1 - e^{-R^2}$ tends to 1, not 0. | correct | lim pi(1 - e^{-R^2}) = pi. Exhaustion by discs is valid for a non-negative integrand (monotone convergence). |
| `screens[3].explain.text` | As $R \to \infty$, $e^{-R^2} \to 0$, so $I^2 = \pi$. That matches the clue, $1.7725^2 \approx 3.1416$. The ... | wrong | F9. 1.7725^2 = 3.14175625 rounds to 3.1418 (the key of screen 1), not 3.1416. |
| `screens[4].canvas.state.caption` | Disc of radius 1, square $[-1, 1]^2$, disc of radius $\sqrt{2}$ | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].prose` | One gap. The product $\left(\int_{-R}^{R} e^{-x^2}\,dx\right)^2$ is the integral over the **square** $[-R, ... | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].widget.options[0]` | option The square's integral is trapped between the two discs' integrals, and both tend to $\pi$ [key] | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].widget.options[1]` | option The square and the disc have the same area -- They do not: the square has area $4R^2$ and the disc $\pi R^2... | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].widget.options[2]` | option The square lies inside the disc of radius $R$ -- Its corners stick out of that disc. The square lies inside... | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].widget.options[3]` | option Any region gives $\pi$ for any $R$ -- For a fixed $R$ the three values differ. They agree only in the limit. | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].hints[0].text` | The integrand is positive. What happens to an integral when the region gets bigger? | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].hints[1].text` | Bigger region, bigger integral: disc $R$ ≤ square ≤ disc $R\sqrt{2}$. | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].hints[2].text` | $\pi(1 - e^{-R^2}) \le \left(\int_{-R}^{R} e^{-x^2}\,dx\right)^2 \le \pi(1 - e^{-2R^2})$, and both ends ten... | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].feedback.generic` | Not quite right. Compare the three regions: which contains which? | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[4].explain.text` | With a positive integrand, a bigger region gives a bigger integral. At $R = 1$: $1.9859 \le 2.2310 \le 2.71... | correct | D_R inside S_R inside D_{R sqrt2}; at R = 1: 1.9859 <= 2.2310 <= 2.7165 (scipy erf). Squeeze theorem. |
| `screens[5].canvas.state.caption` | The integrand is positive everywhere | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].prose` | We have $I^2 = \pi$. A classmate writes: so $I = \pm\sqrt{\pi}$. | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].widget.options[0]` | option $\sqrt{\pi}$ [key] | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].widget.options[1]` | option $\pm\sqrt{\pi}$ -- $I$ is one number, not two. Solving $I^2 = \pi$ gives two candidates; the integrand rule... | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].widget.options[2]` | option $-\sqrt{\pi}$ -- The curve is above the axis everywhere, so its area is positive. | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].widget.options[3]` | option $\pi$ -- That is $I^2$. Take the square root to get $I$. | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].hints[0].text` | Is $e^{-x^2}$ ever negative? | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].hints[1].text` | A positive integrand gives a positive integral. | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].hints[2].text` | Of $\pm\sqrt{\pi}$, only $+\sqrt{\pi}$ is positive. | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].feedback.generic` | Not quite right. Decide the sign of $I$ from the integrand. | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].feedback.byKey.both` | You kept both roots of $I^2 = \pi$. The integral is a single positive number, so reject $-\sqrt{\pi}$. | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[5].explain.text` | Squaring loses the sign, so $I^2 = \pi$ allows $\pm\sqrt{\pi}$. The integrand $e^{-x^2}$ is positive, so $I... | correct | I > 0 since the integrand is positive, so I = +sqrt(pi) = 1.77245. |
| `screens[6].prose` | Here is the whole argument. Each line carries its reason. | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].widget.answer` | key ['g1', 'g2', 'g3', 'g4', 'g5'] | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].widget.lines[0]` | step $I^2 = \left(\int e^{-x^2}\,dx\right)\left(\int e^{-y^2}\,dy\right)$: rename the variable in one copy | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].widget.lines[1]` | step $= \iint_{\mathbb{R}^2} e^{-(x^2 + y^2)}\,dA$: a product of single integrals is a double integral | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].widget.lines[2]` | step $= \int_0^{2\pi}\!\int_0^{\infty} e^{-r^2}\,r\,dr\,d\theta$: polar coordinates, $dA = r\,dr\,d\theta$ | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].widget.lines[3]` | step $= 2\pi \lim_{R \to \infty} \tfrac{1}{2}(1 - e^{-R^2}) = \pi$: $u = r^2$, then $e^{-R^2} \to 0$ | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].widget.lines[4]` | step $I = \sqrt{\pi}$: take the positive root, since $e^{-x^2} > 0$ | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].hints[0].text` | Start by squaring $I$. | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].hints[1].text` | Square, combine into one double integral, switch to polar, evaluate, take the root. | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].hints[2].text` | The order is: two copies, one double integral, polar, the limit, the root. | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].feedback.generic` | Not quite right. Polar coordinates only apply once there is a double integral. | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].feedback.byKey.g3` | Polar needs the double integral first: combine the two copies before switching. | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].feedback.byKey.g5` | The root comes last, once $I^2 = \pi$ is known. | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[6].explain.text` | Squaring turns one awkward integral into a double integral that depends only on $r$. In polar coordinates t... | correct | Standard polar-coordinates proof; order checked line by line. |
| `screens[7].canvas.state.caption` | $e^{-x^2/2}$ is $e^{-x^2}$ stretched sideways by $\sqrt{2}$ | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].prose` | The normal density uses $e^{-x^2/2}$, a wider bell. Substitute $x = \sqrt{2}\,u$, so $dx = \sqrt{2}\,du$ an... | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].widget.answer` | key 2.5066 | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].widget.wrong[0]` | slip no-dx: 1.7725 | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].widget.wrong[1]` | slip divided: 1.2533 | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].widget.wrong[2]` | slip no-root: 6.2832 | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].widget.accept` | $\sqrt{2\pi} \approx 2.5066$. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].hints[0].text` | After the substitution the integral is $\int e^{-u^2}\,\sqrt{2}\,du$. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].hints[1].text` | $\int e^{-u^2}\,du = \sqrt{\pi}$. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].hints[2].text` | $\sqrt{2} \times \sqrt{\pi} = \sqrt{2\pi}$. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].feedback.generic` | Not quite right. Change the integrand and $dx$, then use $I = \sqrt{\pi}$. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].feedback.byKey.no-dx` | You changed the integrand but not $dx$. With $x = \sqrt{2}\,u$, $dx = \sqrt{2}\,du$. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].feedback.byKey.divided` | You divided by $\sqrt{2}$. A wider bell has more area, so multiply. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].feedback.byKey.no-root` | That is $2\pi$. The area is its square root, $\sqrt{2\pi}$. | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[7].explain.text` | $\int e^{-x^2/2}\,dx = \sqrt{2}\int e^{-u^2}\,du = \sqrt{2\pi}$. Stretching a curve sideways by $\sqrt{2}$ ... | correct | x = sqrt2 u: int e^{-x^2/2} dx = sqrt(2 pi) = 2.50663; slips sqrt pi, sqrt(pi/2), 2pi. |
| `screens[8].prose` | With $x = \mu + \sigma\sqrt{2}\,u$ the same steps give $\int e^{-(x-\mu)^2/(2\sigma^2)}\,dx = \sigma\sqrt{2... | correct | x = mu + sigma sqrt2 u gives sigma sqrt(2pi); c e^{-x^2/8} has sigma = 2, c = 1/(2 sqrt(2pi)) = 0.1995. |
| `screens[8].widget.options[0]` | option $\dfrac{1}{2\sqrt{2\pi}}$ [key] | correct | x = mu + sigma sqrt2 u gives sigma sqrt(2pi); c e^{-x^2/8} has sigma = 2, c = 1/(2 sqrt(2pi)) = 0.1995. |
| `screens[8].widget.options[1]` | option $\dfrac{1}{\sqrt{2\pi}}$ -- That is for $\sigma = 1$. Here $2\sigma^2 = 8$, so $\sigma = 2$ and the bell is... | correct | x = mu + sigma sqrt2 u gives sigma sqrt(2pi); c e^{-x^2/8} has sigma = 2, c = 1/(2 sqrt(2pi)) = 0.1995. |
| `screens[8].widget.options[2]` | option $\dfrac{1}{4\sqrt{2\pi}}$ -- You divided by $\sigma^2 = 4$. The constant has $\sigma$, not $\sigma^2$. | correct | x = mu + sigma sqrt2 u gives sigma sqrt(2pi); c e^{-x^2/8} has sigma = 2, c = 1/(2 sqrt(2pi)) = 0.1995. |
| `screens[8].feedback.generic` | Not quite right. Match $\tfrac{x^2}{8}$ to $\tfrac{x^2}{2\sigma^2}$ to find $\sigma$. | correct | x = mu + sigma sqrt2 u gives sigma sqrt(2pi); c e^{-x^2/8} has sigma = 2, c = 1/(2 sqrt(2pi)) = 0.1995. |
| `screens[9].canvas.state.caption` | Is the shaded area 1? | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].prose` | A colleague models daily P&L $X$ (in £) with $f(x) = \dfrac{1}{200\sqrt{\pi}}\,e^{-(x - 50)^2/(2 \cdot 200^... | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].widget.answer` | key 1.4142 | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].widget.wrong[0]` | slip assumed: 1 | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].widget.wrong[1]` | slip inverted: 0.7071 | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].widget.accept` | $\sqrt{2} \approx 1.4142$: $\tfrac{200\sqrt{2\pi}}{200\sqrt{\pi}}$. | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].hints[0].text` | The exponent has $\sigma = 200$, so $\int e^{-(x-50)^2/(2\cdot 200^2)}\,dx = 200\sqrt{2\pi}$. | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].hints[1].text` | Divide that by the colleague's constant, $200\sqrt{\pi}$. | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].hints[2].text` | $\tfrac{200\sqrt{2\pi}}{200\sqrt{\pi}} = \sqrt{2}$. | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].feedback.generic` | Not quite right. Integrate the exponential with $\sigma = 200$, then divide by $200\sqrt{\pi}$. | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].feedback.byKey.assumed` | That assumes the model is right. Check it: the constant has $\sqrt{\pi}$ where $\sqrt{2\pi}$ belongs. | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].feedback.byKey.inverted` | You divided the other way round. The area is $\tfrac{200\sqrt{2\pi}}{200\sqrt{\pi}}$, which is more than 1. | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `screens[9].explain.text` | The total is $\sqrt{2}$, so every probability from this model is 41% too high. The fix is $\tfrac{1}{200\sq... | correct | int f = 200 sqrt(2pi) / (200 sqrt(pi)) = sqrt2 (quadrature, script l16 s9); pointers to random-vars and limits-thm are courses of topic 1.5. |
| `summary.ideas[0]` | $e^{-x^2}$ has no elementary antiderivative, but squaring its integral gives a double integral of $e^{-r^2}$. | correct | As screens 3 to 8. |
| `summary.ideas[1]` | In polar coordinates the extra $r$ makes it elementary: $I^2 = \pi$, and $I = \sqrt{\pi}$ because the integ... | correct | As screens 3 to 8. |
| `summary.ideas[2]` | The substitution $x = \mu + \sigma\sqrt{2}\,u$ turns this into $\int \tfrac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu... | correct | As screens 3 to 8. |
| `summary.formula.name` | The Gaussian integral | correct | As screens 3 to 8. |
| `summary.formula.tex` | \int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi} | correct | As screens 3 to 8. |
| `summary.formula.note` | So $\int e^{-x^2/2}\,dx = \sqrt{2\pi}$, the constant in the normal density. | correct | As screens 3 to 8. |
| `summary.trap` | $I^2 = \pi$ allows $\pm\sqrt{\pi}$; the negative root is rejected because $e^{-x^2} > 0$. | correct | As screens 3 to 8. |
| `quiz[0].prose` | We showed $\int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi}$. | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].widget.answer` | key 0.8862 | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].widget.wrong[0]` | slip whole: 1.7725 | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].widget.wrong[1]` | slip half-pi: 1.5708 | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].widget.accept` | $\tfrac{\sqrt{\pi}}{2} \approx 0.8862$. | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].feedback.generic` | Not quite right. The curve is symmetric about 0. | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].feedback.byKey.whole` | That is the area over the whole line. From 0 is one half of it. | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].feedback.byKey.half-pi` | You halved $\pi$, which is $I^2$. Halve $I = \sqrt{\pi}$ instead. | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[0].explain.text` | $e^{-x^2}$ is symmetric about 0, so each half has the same area. Half of $\sqrt{\pi}$ is $\tfrac{\sqrt{\pi}... | correct | sqrt(pi)/2 = 0.8862. |
| `quiz[1].prose` | Use a substitution and $\int e^{-u^2}\,du = \sqrt{\pi}$. | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].widget.answer` | key 1.0233 | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].widget.wrong[0]` | slip times: 3.07 | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].widget.wrong[1]` | slip over-three: 0.5908 | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].widget.accept` | $\sqrt{\pi/3} \approx 1.0233$. | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].feedback.generic` | Not quite right. Let $u = \sqrt{3}\,x$, so $dx = \tfrac{du}{\sqrt{3}}$. | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].feedback.byKey.times` | You multiplied by $\sqrt{3}$. The bell $e^{-3x^2}$ is narrower, so the area is smaller. | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].feedback.byKey.over-three` | You divided by 3. With $u = \sqrt{3}\,x$ the factor is $\tfrac{1}{\sqrt{3}}$. | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[1].explain.text` | Put $u = \sqrt{3}\,x$, so $3x^2 = u^2$ and $dx = \tfrac{du}{\sqrt{3}}$. The integral is $\tfrac{\sqrt{\pi}}... | correct | u = sqrt3 x: sqrt(pi/3) = 1.0233; slips sqrt(3pi) = 3.0700, sqrt(pi)/3 = 0.5908. |
| `quiz[2].prose` | A strategy's daily P&L $X$ (in £) has the normal density with $\mu = 50$ and $\sigma = 200$. Write $x = 50 ... | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].widget.answer` | key 50 | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].widget.wrong[0]` | slip odd: 0 | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].widget.wrong[1]` | slip sigma: 200 | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].widget.accept` | £50 exactly. | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].feedback.generic` | Not quite right. Split the integral using $x = 50 + (x - 50)$. | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].feedback.byKey.odd` | The density is symmetric about 50, not 0. Only the $(x - 50)$ part cancels. | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].feedback.byKey.sigma` | $\sigma$ measures spread, not the centre. | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[2].explain.text` | $\int (x - 50)f(x)\,dx = 0$, because $f$ is symmetric about 50 and $x - 50$ changes sign. The rest is $50\i... | correct | E[X] = mu by symmetry about mu and normalisation. |
| `quiz[3].prose` | From $I^2 = \pi$, where $I = \int_{-\infty}^{\infty} e^{-x^2}\,dx$: | correct | Positive integrand gives a positive integral. |
| `quiz[3].widget.options[0]` | option $e^{-x^2} > 0$ everywhere, so its integral is positive [key] | correct | Positive integrand gives a positive integral. |
| `quiz[3].widget.options[1]` | option Square roots are always positive -- $I^2 = \pi$ has two solutions, $\pm\sqrt{\pi}$. The integrand, not a co... | correct | Positive integrand gives a positive integral. |
| `quiz[3].widget.options[2]` | option Polar coordinates only give positive answers -- Polar coordinates gave $I^2$, and $I^2$ is positive either ... | correct | Positive integrand gives a positive integral. |
| `quiz[3].widget.options[3]` | option It is not ruled out: $I = \pm\sqrt{\pi}$ -- An integral is one number. A positive integrand makes it positive. | correct | Positive integrand gives a positive integral. |
| `quiz[3].feedback.generic` | Not quite right. Look at the sign of $e^{-x^2}$. | correct | Positive integrand gives a positive integral. |
| `quiz[3].explain.text` | Squaring hides the sign: both $\sqrt{\pi}$ and $-\sqrt{\pi}$ square to $\pi$. The integrand $e^{-x^2}$ is p... | correct | Positive integrand gives a positive integral. |

## l17-stretching-the-grid

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Change variables in a double integral with the Jacobian determinant. | correct | Stewart, Calculus (8th ed.) 15.9 (change of variables in multiple integrals, Jacobian). |
| `objectives[1]` | Recognise polar coordinates as one such change, with $/J/ = r$. | correct | Stewart, Calculus (8th ed.) 15.9 (change of variables in multiple integrals, Jacobian). |
| `screens[0].prose` | Each point $(u, v)$ on the left lands at $x = \tfrac{u+v}{2}$, $y = \tfrac{u-v}{2}$ on the right. The squar... | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].widget.answer` | key 0.5 | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].widget.wrong[0]` | slip same: 1 | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].widget.wrong[1]` | slip double: 2 | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].widget.wrong[2]` | slip side: 0.7071 | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].widget.wrong[3]` | slip quarter: 0.25 | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].widget.accept` | Half, wherever the cell sits. | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].hints[0].text` | Read the second number in the caption as you drag. Does it change? | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].hints[1].text` | Look at the image's edges. A cell edge of length 0.5 along $u$ becomes an edge of what length? | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].hints[2].text` | The edges become $(0.25, 0.25)$ and $(0.25, -0.25)$, each of length about 0.354. Their square is $0.125$, h... | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].feedback.generic` | Not quite right. Read the image's area in the caption and divide by 0.25. | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].feedback.byKey.same` | You kept the area at 1. The image is tilted and also smaller; read its area in the caption. | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].feedback.byKey.double` | You inverted the ratio. The image is the smaller shape, not the larger. | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].feedback.byKey.side` | 0.71 is the ratio of the sides. Area goes as the square of the side, so the area ratio is smaller. | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].feedback.byKey.quarter` | You squared the ratio twice. The caption shows 0.125 out of 0.25. | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[0].explain.text` | You dragged the cell and the caption always read 0.125 against 0.25. The cell's edges $(0.5, 0)$ and $(0, 0... | correct | Linear map with matrix [[1/2,1/2],[1/2,-1/2]], determinant -1/2: every area halves. Caption computes the image quadrilateral by the shoelace formula; any snapped P (step 0.25) reads 0.125. |
| `screens[1].prose` | A general cell maps to a parallelogram. Say its edges from the origin are $(3, 1)$ and $(1, 2)$. It sits in... | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].widget.answer` | key 5 | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].widget.wrong[0]` | slip pieces: 7 | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].widget.wrong[1]` | slip box: 12 | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].widget.wrong[2]` | slip ad: 6 | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].widget.accept` | 12 - 7 = 5. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].hints[0].text` | The box and the six pieces fill 12 square units together. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].hints[1].text` | Add the six piece areas, then take them from 12. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].hints[2].text` | Pieces: $1.5 + 1 + 1 + 1 + 1 + 1.5 = 7$. So the parallelogram is $12 - 7 = 5$. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].feedback.generic` | Not quite right. Box area minus the six pieces' total. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].feedback.byKey.pieces` | You added the six pieces. They are what is left over once the parallelogram is cut out of the box. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].feedback.byKey.box` | You gave the box. The parallelogram is the box with the six corner pieces removed. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].feedback.byKey.ad` | $3 \cdot 2$ is only part of it. The pieces on the other diagonal take away $1 \cdot 1$ as well. | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[1].explain.text` | The pieces add to 7, so the parallelogram is $12 - 7 = 5$. Compare with the edges $(3, 1)$ and $(1, 2)$: $3... | correct | Box 4 x 3 = 12 minus pieces 1.5+1+1+1+1+1.5 = 7 gives 5 = 3x2 - 1x1 (shoelace check). |
| `screens[2].canvas.state.caption` | Edges of a cell: $(x_u, y_u)\,du$ and $(x_v, y_v)\,dv$ | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].prose` | A cell $du$ by $dv$ has edges $(x_u, y_u)\,du$ and $(x_v, y_v)\,dv$. By the box method its image has area $... | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].widget.answer` | key -0.5 | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].widget.wrong[0]` | slip plus: 0 | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].widget.wrong[1]` | slip abs: 0.5 | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].widget.accept` | $-\tfrac12$. Its absolute value, $\tfrac12$, is the area factor. | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].hints[0].text` | Multiply the top-left by the bottom-right, then subtract the other diagonal. | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].hints[1].text` | Both products are $\tfrac12$ in size, but one is negative. | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].hints[2].text` | $\tfrac12 \cdot (-\tfrac12) - \tfrac12 \cdot \tfrac12 = -\tfrac14 - \tfrac14 = -\tfrac12$. | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].feedback.generic` | Not quite right. Take $x_u y_v$, then subtract $x_v y_u$. | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].feedback.byKey.plus` | You added the two products. The pattern is a difference: $x_u y_v - x_v y_u$. | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].feedback.byKey.abs` | You gave $+\tfrac12$. The number itself is $-\tfrac12$; its size, $\tfrac12$, is what scales the area. | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[2].explain.text` | $x_u y_v = \tfrac12 \cdot (-\tfrac12) = -\tfrac14$ and $x_v y_u = \tfrac12 \cdot \tfrac12 = \tfrac14$. The ... | correct | Stewart, Calculus (8th ed.) 15.9 definition 7: Jacobian x_u y_v - x_v y_u; here (1/2)(-1/2) - (1/2)(1/2) = -1/2 (sympy). |
| `screens[3].prose` | In $u, v$ the diamond is the square $-1 \le u, v \le 1$, the integrand $(x+y)^2$ is $u^2$, and $dA = /J/\,d... | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].widget.answer` | key 0.6667 | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].widget.wrong[0]` | slip nohalf: 1.3333 | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].widget.wrong[1]` | slip inverse: 2.6667 | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].widget.wrong[2]` | slip nodv: 0.3333 | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].widget.accept` | $\tfrac23$, or 0.6667. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].hints[0].text` | Inner integral first: $\int_{-1}^{1} u^2\,du$. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].hints[1].text` | $\int_{-1}^{1} u^2\,du = \tfrac23$. Then the $v$ integral has length 2, and the factor is $\tfrac12$. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].hints[2].text` | $\tfrac23 \cdot 2 \cdot \tfrac12 = \tfrac23$. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].feedback.generic` | Not quite right. Inner: $\int u^2\,du = \tfrac23$. Outer: multiply by 2 for $\int dv$. Then by $\tfrac12$. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].feedback.byKey.nohalf` | You left out the factor $/J/ = \tfrac12$. The cell $du\,dv$ is twice the area of its image in $x, y$. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].feedback.byKey.inverse` | You multiplied by 2, the Jacobian of the reverse map. Going from $u, v$ to $x, y$ the factor is $\tfrac12$. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].feedback.byKey.nodv` | You forgot that $\int_{-1}^{1} dv = 2$. The integrand does not depend on $v$, but the range still counts. | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[3].explain.text` | The inner integral is $\tfrac23$, the $v$ integral multiplies it by 2, and $/J/$ by $\tfrac12$: $\tfrac23$.... | correct | (x+y)^2 = u^2; int int u^2 (1/2) du dv = 2/3; direct check: iint x^2 over the diamond = 1/3 (sympy). |
| `screens[4].prose` | Polar coordinates are a change of variables too: $x = r\cos\theta$, $y = r\sin\theta$. The columns hold the... | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].widget.answer` | key r | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].widget.wrong[0]` | slip one: 1 | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].widget.wrong[1]` | slip rsq: r^2 | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].widget.wrong[2]` | slip neg: -r | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].hints[0].text` | Multiply the diagonal entries, then subtract the product of the other two. | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].hints[1].text` | You get $r\cos^2\theta$ and $-(-r\sin\theta)(\sin\theta)$. | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].hints[2].text` | $r\cos^2\theta + r\sin^2\theta = r(\cos^2\theta + \sin^2\theta) = r$. | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].feedback.generic` | Not quite right. Multiply top-left by bottom-right, then subtract the other product. | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].feedback.byKey.one` | You took $\cos^2\theta + \sin^2\theta = 1$ but dropped the common factor $r$ that both terms carry. | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].feedback.byKey.rsq` | You squared the $r$. Each product carries one $r$, and they add to give a single $r$. | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].feedback.byKey.neg` | You flipped the sign. $-(-r\sin\theta)(\sin\theta)$ is positive, so both terms add. | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[4].explain.text` | $x_r y_\theta = \cos\theta \cdot r\cos\theta$ and $x_\theta y_r = (-r\sin\theta)(\sin\theta)$. Their differ... | correct | det [[cos, -r sin],[sin, r cos]] = r (sympy). |
| `screens[5].prose` | A stretch $x = 2u$, $y = 3v$ turns the unit disc $u^2 + v^2 \le 1$ into an ellipse. Here $x_u = 2$, $x_v = ... | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].widget.answer` | key 18.85 | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].widget.wrong[0]` | slip pi: 3.1416 | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].widget.wrong[1]` | slip sum: 15.708 | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].widget.wrong[2]` | slip nopi: 6 | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].widget.accept` | $6\pi \approx 18.85$. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].hints[0].text` | Find $/J/$ first, then scale the disc's area. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].hints[1].text` | $/J/ = /2 \cdot 3 - 0 \cdot 0/ = 6$. The unit disc has area $\pi$. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].hints[2].text` | $6 \times \pi = 18.85$. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].feedback.generic` | Not quite right. The area is $/J/$ times the unit disc's area, $\pi$. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].feedback.byKey.pi` | You kept the disc's area. The stretch makes the shape bigger by $/J/$. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].feedback.byKey.sum` | You added the stretches, $2 + 3 = 5$, then multiplied by $\pi$. The Jacobian multiplies: $2 \cdot 3$. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].feedback.byKey.nopi` | You found $/J/ = 6$ and stopped. Multiply by the disc's area $\pi$. | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[5].explain.text` | The map stretches $x$ by 2 and $y$ by 3, so every area grows by $/J/ = 6$. The unit disc has area $\pi$, so... | correct | |J| = 6, area 6 pi = pi a b with a = 2, b = 3. |
| `screens[6].prose` | Not every map is one-to-one. Take $x = u^2$, $y = v$ on the square $-1 \le u, v \le 1$. The two halves of t... | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].widget.answer` | key 4 | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].widget.wrong[0]` | slip image: 2 | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].widget.wrong[1]` | slip signed: 0 | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].widget.accept` | 4, which is twice the image's area of 2. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].hints[0].text` | Integrate $2/u/$ over $u$ from $-1$ to $1$, then multiply by the length of the $v$ range. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].hints[1].text` | $\int_{-1}^{1} 2/u/\,du = 2$, and $\int_{-1}^{1} dv = 2$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].hints[2].text` | $2 \times 2 = 4$. The image has area $1 \times 2 = 2$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].feedback.generic` | Not quite right. Integrate $2/u/$ from $-1$ to $1$, then multiply by 2 for $v$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].feedback.byKey.image` | 2 is the image's true area. The formula counts every image point once for each $u$ that lands there, so it ... | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].feedback.byKey.signed` | You integrated $2u$, which is negative for $u < 0$ and cancels. Area needs $/J/ = 2/u/$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[6].explain.text` | The map sends $u$ and $-u$ to the same $x$. Both halves of the square land on the rectangle $0 \le x \le 1$... | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9 requires the map one-to-one (except perhaps on the boundary); int int 2|u| du dv = 4 against image area 2. |
| `screens[7].prose` | Find the area of the diamond $/x/ + /y/ \le 1$ as $\iint_{\text{square}} (\text{factor})\,du\,dv$, where th... | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].widget.options[0]` | option 2, from $\tfrac12 \times 4$ [key] | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].widget.options[1]` | option $-2$, from $-\tfrac12 \times 4$ -- You used $-\tfrac12$ as it stands. An area cannot be negative, so the fa... | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].widget.options[2]` | option 8, from $2 \times 4$ -- You used $u, v$ in terms of $x, y$, where the factor is 2. We need $x, y$ in terms ... | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].widget.options[3]` | option 4, the square's area -- You forgot the factor. The diamond is smaller than the square: each cell shrinks to... | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].hints[0].text` | Use the map that goes from $u, v$ to $x, y$. | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].hints[1].text` | The factor is the absolute value of $x_u y_v - x_v y_u$. | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].hints[2].text` | $/{-\tfrac12}/ = \tfrac12$, so the area is $\tfrac12 \times 4 = 2$. Check: the diagonals are both 2, so $\t... | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].feedback.generic` | Not quite right. Use $/x_u y_v - x_v y_u/$ for the map from $u, v$ to $x, y$. | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].feedback.byKey.neg` | You left the sign on. Swapping the order of $u$ and $v$ flips it, so only the absolute value is an area scale. | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].feedback.byKey.rev` | You took the reverse map's factor. It converts cells of the diamond into cells of the square, the wrong way... | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].feedback.byKey.none` | You gave the square's area. Without the factor you integrate over the wrong shape. | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[7].explain.text` | The integral over the $u, v$ square needs the factor for $x, y$ in terms of $u, v$, in absolute value: $\tf... | correct | Diamond with diagonals 2 and 2 has area 2 = (1/2)(4). Reverse map u = x+y, v = x-y has determinant -2. |
| `screens[8].prose` | Each time we did the same three things. Write the old variables in terms of the new. Find the region in the... | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].widget.options[0]` | option 3 [key] | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].widget.options[1]` | option 5 -- You added $3 + 2$. The factor is $x_u y_v - x_v y_u$, with $x_v = 0$ here. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].widget.options[2]` | option 6 -- You multiplied $x_u = 3$ by $y_u = 2$. The first factor pairs with $y_v$, not $y_u$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].widget.options[3]` | option 1 -- You took $y_v = 1$ alone. Multiply it by $x_u = 3$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].hints[0].text` | List $x_u$, $x_v$, $y_u$, $y_v$ first. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].hints[1].text` | $x_u = 3$, $x_v = 0$, $y_u = 2$, $y_v = 1$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].hints[2].text` | $3 \cdot 1 - 0 \cdot 2 = 3$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].feedback.generic` | Not quite right. Use $x_u y_v - x_v y_u$. | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[8].explain.text` | Here $x_v = 0$, so only $x_u y_v = 3 \cdot 1$ survives. Every cell triples in area. The $2u$ in $y$ shears ... | correct | Stewart, Calculus (8th ed.) 15.9 Theorem 9. vectors l10-undoing does define ad - bc as the determinant (checked). |
| `screens[9].canvas.state.caption` | Edges $(3, 1)$ and $(1, 2)$: box 12, pieces 7 | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].prose` | Why is the area factor $ad - bc$ for edges $(a, b)$ and $(c, d)$? Use the box method with all of $a, b, c, ... | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].widget.answer` | key ['box', 'expand', 'tri', 'rect', 'sub', 'abs'] | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].widget.lines[0]` | step The parallelogram sits in a box of width $a + c$ and height $b + d$ | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].widget.lines[1]` | step The box has area $(a + c)(b + d) = ab + ad + bc + cd$, by expanding | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].widget.lines[2]` | step Two triangles take away $ab$ and two take away $cd$: each pair has legs $a, b$ or $c, d$, and $2 \cdot \tfr... | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].widget.lines[3]` | step Two $c$ by $b$ rectangles take away $2bc$ | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].widget.lines[4]` | step Area $= ab + ad + bc + cd - ab - cd - 2bc = ad - bc$, collecting terms | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].widget.lines[5]` | step Swapping the edges flips the sign, so the area is $/ad - bc/$ | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].hints[0].text` | Box first, then what is cut away. | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].hints[1].text` | Triangles come before rectangles in the picture; the algebra can follow either order, but the box must come... | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].hints[2].text` | Box, expand, triangles, rectangles, collect, then the absolute value. | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].feedback.generic` | Not quite right. Start with the box, then subtract what is outside the parallelogram. | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].feedback.byKey.sub` | Collecting terms needs the box and every piece taken away first. | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].feedback.byKey.abs` | The sign comes last: it is the final remark on the result. | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[9].explain.text` | The box gives the whole, the triangles and rectangles are what is cut away, and the terms $ab$ and $cd$ can... | correct | Box (a+c)(b+d) minus two triangles ab/2, two cd/2 and two b-by-c rectangles gives ad - bc. |
| `screens[10].prose` | Two daily returns $X$ and $Y$, in %, have joint density $f(x, y) = \tfrac{1}{\pi}e^{-(x^2 + y^2)}$. A desk ... | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].widget.answer` | key 0.1592 | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].widget.wrong[0]` | slip nojac: 0.3183 | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].widget.wrong[1]` | slip inverse: 0.6366 | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].widget.accept` | $\tfrac{1}{2\pi} \approx 0.1592$. | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].hints[0].text` | At the origin the exponential is $e^0 = 1$. Only the constants matter. | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].hints[1].text` | Which direction of the map gives the factor? $x, y$ in terms of $u, v$, so $/J/ = \tfrac12$. | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].hints[2].text` | $\tfrac{1}{\pi} \cdot \tfrac12 = \tfrac{1}{2\pi} = 0.1592$. | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].feedback.generic` | Not quite right. Multiply $f$ at the origin by $/J/ = \tfrac12$. | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].feedback.byKey.nojac` | You kept $\tfrac1\pi$ and left out $/J/$. The density in $u, v$ must integrate to 1, and the $u, v$ plane i... | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].feedback.byKey.inverse` | You used 2, the factor for the reverse direction. A density spreads out as areas grow, so it gets smaller, ... | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `screens[10].explain.text` | The density of $(U, V)$ is $\tfrac{1}{2\pi}e^{-(u^2+v^2)/2}$, which is $0.1592$ at the origin. It factors i... | correct | Casella and Berger 4.3 (bivariate transformations): f_{U,V} = f_{X,Y}|J| = (1/2pi)e^{-(u^2+v^2)/2}; factorisation gives independence (Lemma 4.2.7). Monte Carlo (script l17 s10). |
| `summary.ideas[0]` | A map $x(u, v)$, $y(u, v)$ turns a $du$ by $dv$ cell into a parallelogram of area $/x_u y_v - x_v y_u/\,du\... | correct | Stewart, Calculus (8th ed.) 15.9. |
| `summary.ideas[1]` | To change variables, rewrite the integrand and the region in $u, v$ and multiply by the Jacobian $/J/$ of $... | correct | Stewart, Calculus (8th ed.) 15.9. |
| `summary.ideas[2]` | Take the absolute value, and use the map from $u, v$ to $x, y$, not its reverse. If the map folds, split th... | correct | Stewart, Calculus (8th ed.) 15.9. |
| `summary.formula.name` | Change of variables | correct | Stewart, Calculus (8th ed.) 15.9. |
| `summary.formula.tex` | \iint_R f\,dA = \iint_S f(x(u,v), y(u,v))\,\left/x_u y_v - x_v y_u\right/\,du\,dv | correct | Stewart, Calculus (8th ed.) 15.9. |
| `summary.formula.note` | The sum and difference of two returns have $/J/ = \tfrac12$. | correct | Stewart, Calculus (8th ed.) 15.9. |
| `summary.trap` | A negative Jacobian is not a negative area: take the absolute value. And $x, y$ in terms of $u, v$ gives $\... | correct | Stewart, Calculus (8th ed.) 15.9. |
| `quiz[0].prose` | A map is $x = 2u + v$, $y = u + 3v$. | correct | 2x3 - 1x1 = 5. |
| `quiz[0].widget.answer` | key 5 | correct | 2x3 - 1x1 = 5. |
| `quiz[0].widget.wrong[0]` | slip sum: 7 | correct | 2x3 - 1x1 = 5. |
| `quiz[0].widget.wrong[1]` | slip prod: 6 | correct | 2x3 - 1x1 = 5. |
| `quiz[0].widget.accept` | $2 \cdot 3 - 1 \cdot 1 = 5$. | correct | 2x3 - 1x1 = 5. |
| `quiz[0].feedback.generic` | Not quite right. Use $x_u y_v - x_v y_u$. | correct | 2x3 - 1x1 = 5. |
| `quiz[0].feedback.byKey.sum` | You added the products. The pattern is a difference. | correct | 2x3 - 1x1 = 5. |
| `quiz[0].feedback.byKey.prod` | You gave $x_u y_v$ alone. Subtract $x_v y_u = 1$. | correct | 2x3 - 1x1 = 5. |
| `quiz[0].explain.text` | $x_u = 2$, $x_v = 1$, $y_u = 1$, $y_v = 3$. So $2 \cdot 3 - 1 \cdot 1 = 5$. | correct | 2x3 - 1x1 = 5. |
| `quiz[1].prose` | At one point a map has $x_u y_v - x_v y_u = -3$. A tiny cell in the $u, v$ plane has area $0.01$. | correct | |-3| x 0.01 = 0.03. |
| `quiz[1].widget.options[0]` | option $0.03$ [key] | correct | |-3| x 0.01 = 0.03. |
| `quiz[1].widget.options[1]` | option $-0.03$ -- You kept the sign. An area is never negative, so the factor is $/-3/ = 3$. | correct | |-3| x 0.01 = 0.03. |
| `quiz[1].widget.options[2]` | option $0.0033$ -- You divided by 3. The image is larger than the cell, so multiply. | correct | |-3| x 0.01 = 0.03. |
| `quiz[1].widget.options[3]` | option $0.01$ -- You assumed the area is unchanged. The factor 3 triples it. | correct | |-3| x 0.01 = 0.03. |
| `quiz[1].feedback.generic` | Not quite right. Multiply the cell's area by $/J/$. | correct | |-3| x 0.01 = 0.03. |
| `quiz[1].explain.text` | The image's area is $/J/$ times the cell's: $3 \times 0.01 = 0.03$. | correct | |-3| x 0.01 = 0.03. |
| `quiz[2].prose` | The map $x = 4u$, $y = \tfrac{v}{2}$ sends the unit disc to an ellipse. | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].widget.answer` | key 6.2832 | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].widget.wrong[0]` | slip pi: 3.1416 | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].widget.wrong[1]` | slip sum: 14.1372 | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].widget.accept` | $2\pi \approx 6.283$. | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].feedback.generic` | Not quite right. Multiply $\pi$ by $/J/ = x_u y_v$. | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].feedback.byKey.pi` | You kept the disc's area. The factor is $4 \cdot \tfrac12 = 2$. | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].feedback.byKey.sum` | You added the stretches, $4 + \tfrac12$, then multiplied by $\pi$. The factor multiplies: $4 \cdot \tfrac12$. | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[2].explain.text` | $/J/ = 4 \cdot \tfrac12 - 0 = 2$. The unit disc has area $\pi$, so the ellipse has $2\pi$. | correct | |J| = 2, area 2pi; slip 4.5pi. |
| `quiz[3].prose` | $X$ and $Y$ are independent and uniform on $[0, 1]$, so $(X, Y)$ has density 1 on the unit square. Let $U =... | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].widget.answer` | key 0.5 | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].widget.wrong[0]` | slip two: 2 | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].widget.wrong[1]` | slip one: 1 | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].widget.accept` | $\tfrac12$. | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].feedback.generic` | Not quite right. Density in $(u, v)$ is $f(x, y)\,/J/$ with $/J/$ for $x, y$ in terms of $u, v$. | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].feedback.byKey.two` | You used the reverse factor 2. The $u, v$ region is twice the area, so the density halves. | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].feedback.byKey.one` | You kept the old density. The region doubled in area, so the density must fall. | correct | Density 1 x 1/2 on an image of area 2. |
| `quiz[3].explain.text` | The unit square maps to a region of area 2. So the density halves to $\tfrac12$, and the total stays 1. | correct | Density 1 x 1/2 on an image of area 2. |

## l18-three-inputs

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Evaluate a triple integral over a box and over a simple solid, setting the limits layer by layer. | correct | Stewart, Calculus (8th ed.) 15.6 (triple integrals), 15.7 (cylindrical), 15.8 (spherical). |
| `objectives[1]` | Use cylindrical and spherical coordinates, with the factors $r$ and $\rho^2\sin\phi$. | correct | Stewart, Calculus (8th ed.) 15.6 (triple integrals), 15.7 (cylindrical), 15.8 (spherical). |
| `screens[0].prose` | Three waits $X$, $Y$ and $Z$ are each uniform on $[0, 1]$. What is the chance their total is under 1? Fix $... | imprecise | F13. Independence of the three waits is not stated; without it the joint law is not uniform on the cube. |
| `screens[0].widget.answer` | key 0.8 | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].widget.wrong[0]` | slip flip: 0.2 | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].widget.wrong[1]` | slip half: 0.5 | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].widget.accept` | $z = 0.8$, since $\tfrac12(0.2)^2 = 0.02$. | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].hints[0].text` | Watch the area in the caption as you slide $z$. | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].hints[1].text` | Try values of $z$ near the top of the slider. The area falls quickly. | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].hints[2].text` | Solve $\tfrac12(1 - z)^2 = 0.02$: $(1 - z)^2 = 0.04$, so $1 - z = 0.2$ and $z = 0.8$. | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].feedback.generic` | Not quite right. Slide $z$ until the caption reads 0.0200. | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].feedback.byKey.flip` | You slid to $z = 0.2$, where the legs are 0.8 long and the area is 0.32. The triangle shrinks as $z$ grows. | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].feedback.byKey.half` | At $z = 0.5$ the area is $0.125$. It has to shrink further. | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[0].explain.text` | At $z = 0.8$ the triangle has legs of $1 - z = 0.2$, so its area is $\tfrac12(0.2)^2 = 0.02$. The slice are... | correct | Slice area (1/2)(1-z)^2 = 0.02 at z = 0.8; slider step 0.05 reaches 0.8. Volume equals probability only for independent waits. |
| `screens[1].prose` | Each slice at height $z$ has area $\tfrac12(1 - z)^2$. Stack the slices from $z = 0$ to $z = 1$, each of th... | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].widget.answer` | key 0.1667 | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].widget.wrong[0]` | slip top: 0.5 | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].widget.wrong[1]` | slip nohalf: 0.3333 | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].widget.wrong[2]` | slip trap: 0.25 | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].widget.accept` | $\tfrac16$, or 0.1667. | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].hints[0].text` | Expand or substitute $w = 1 - z$. | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].hints[1].text` | With $w = 1 - z$, the integral is $\int_0^1 \tfrac12 w^2\,dw$. | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].hints[2].text` | $\tfrac12 \cdot \tfrac{w^3}{3}$ from 0 to 1 is $\tfrac16$. | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].feedback.generic` | Not quite right. Integrate $\tfrac12(1 - z)^2$ from 0 to 1. | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].feedback.byKey.top` | You gave the height of the curve at $z = 0$. The area is much less than a full-height rectangle, since the ... | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].feedback.byKey.nohalf` | You integrated $(1 - z)^2$ and dropped the $\tfrac12$. | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].feedback.byKey.trap` | You averaged the end heights, $\tfrac{0.5 + 0}{2}$. The curve bends, so it sits below the straight line bet... | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[1].explain.text` | $\int_0^1 \tfrac12(1 - z)^2\,dz = \tfrac16$. We built it as three layers: $x$ across, $y$ up, $z$ through. ... | correct | int_0^1 (1/2)(1-z)^2 dz = 1/6; slips 1/2, 1/3, 1/4. |
| `screens[2].prose` | A box needs no new idea. Over $[0, 1] \times [0, 2] \times [0, 3]$ the integrand $xyz$ splits into a functi... | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].widget.answer` | key 4.5 | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].widget.wrong[0]` | slip vol: 6 | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].widget.wrong[1]` | slip z3: 3 | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].widget.wrong[2]` | slip x1: 9 | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].widget.accept` | $\tfrac12 \cdot 2 \cdot \tfrac92 = 4.5$. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].hints[0].text` | Do each single integral alone, then multiply. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].hints[1].text` | $\int_0^1 x\,dx = \tfrac12$ and $\int_0^2 y\,dy = 2$. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].hints[2].text` | $\int_0^3 z\,dz = \tfrac92$, so the product is $\tfrac12 \cdot 2 \cdot \tfrac92 = 4.5$. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].feedback.generic` | Not quite right. Multiply the three single integrals. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].feedback.byKey.vol` | 6 is the box's volume, $1 \cdot 2 \cdot 3$. You integrated 1 instead of $xyz$. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].feedback.byKey.z3` | You used the length 3 for the $z$ part. The integrand $z$ gives $\tfrac{3^2}{2} = 4.5$. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].feedback.byKey.x1` | You used 1 for the $x$ part. $\int_0^1 x\,dx = \tfrac12$. | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[2].explain.text` | The integrals are $\tfrac12$, $2$ and $\tfrac92$, and their product is $4.5$. The product rule works becaus... | correct | (1/2)(2)(9/2) = 4.5; slips 6, 3, 9. |
| `screens[3].canvas.state.caption` | The solid's shadow on the $xy$-plane | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].prose` | Now the corner solid $x + y + z \le 1$ with $x, y, z \ge 0$. Integrate $dz$ first, then $dy$, then $dx$. Th... | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].widget.slots[0]` | key Upper limit of $z$ (innermost) takes ['t1'] | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].widget.slots[1]` | key Upper limit of $y$ (middle) takes ['t2'] | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].widget.slots[2]` | key Upper limit of $x$ (outermost) takes ['t3'] | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].hints[0].text` | The innermost limit may use the outer variables $x$ and $y$. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].hints[1].text` | $z$ runs from the floor up to the plane $z = 1 - x - y$. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].hints[2].text` | $z$: $1 - x - y$. For a fixed $x$, $y$ runs to $1 - x$. Then $x$ runs from 0 to 1. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].feedback.generic` | Not quite right. The innermost limit uses both $x$ and $y$; each outer one uses fewer. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].feedback.byKey.t1` | $1 - x - y$ is the height of the plane above $(x, y)$: it belongs to the innermost $z$ integral. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].feedback.byKey.t2` | $1 - x$ is how far $y$ can go along the shadow for a fixed $x$. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].feedback.byKey.t3` | The outermost limit has no variable in it: $x$ runs over its full range, 0 to 1. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].feedback.byKey.d1` | $1 - y$ in the $y$ limit uses $y$ itself. A limit can only use variables that are further out. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].feedback.byKey.d2` | $1 - z$ puts the innermost variable into an outer limit. Inner variables are integrated away first. | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[3].explain.text` | The innermost limit, for $z$, is the plane's height $1 - x - y$. The middle limit follows the shadow's edge... | correct | z to 1-x-y, y to 1-x, x to 1: sympy gives 1/6. |
| `screens[4].canvas.state.caption` | 300 points seen from above. Inside: $x + y + z \le 1$ | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].prose` | A simulation checks the answer. Draw $n$ points uniformly in the unit cube with `random.Random(seed)`, taki... | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.tests[0]` | code mc_volume(10, 1) = 0.2 | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.tests[1]` | code mc_volume(1000, 1) = 0.169 | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.tests[2]` | code mc_volume(1000, 2) = 0.159 | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.tests[3]` | code mc_volume(5000, 7) = 0.1728 | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.tests[4]` | code mc_volume(200000, 42) = 0.16592 | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.tests[5]` | code mc_volume(200000, 2024) = 0.16667 | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.solution` | code reference solution: count x+y+z <= 1 over n seeded draws, return count / n | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].widget.how` | Submit runs 6 hidden tests. Four fixed seeds must match exactly (draw x, then y, then z, with `rng.random()... | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].hints[0].text` | Count the points that satisfy the condition, then divide by $n$. | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].hints[1].text` | Draw $x$, $y$, $z$ one after another from the same `rng`. | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].hints[2].text` | `count / n`, with `count` increased whenever `x + y + z <= 1`. | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].feedback.generic` | Not quite right. Draw $x$, $y$, $z$ in order and return the fraction inside. | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[4].explain.text` | Each point is inside when $x + y + z \le 1$, which has probability $\tfrac16$. The share converges to $0.16... | correct | CPython and Pyodide share the Mersenne Twister, so fixed seeds match; all six tests recomputed (script l18 s4) and run under the page grader in Pyodide 0.27.7 (audit watch list). se = sqrt((1/6)(5/6)/200000) = 0.00083; 0.003 is 3.6 se. |
| `screens[5].canvas.state.caption` | Floor of the cylinder: $dV = r\,dr\,d\theta\,dz$ | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].prose` | For a cylinder, use the polar cell from level 4 and stack it in $z$: $dV = r\,dr\,d\theta\,dz$. Take the cy... | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].widget.answer` | key 14.1372 | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].widget.wrong[0]` | slip nor: 28.2743 | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].widget.wrong[1]` | slip volume: 9.4248 | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].widget.wrong[2]` | slip notheta: 2.25 | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].widget.accept` | $\tfrac92\pi \approx 14.137$. | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].hints[0].text` | The three integrals split: $z$, $\theta$ and $r$. | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].hints[1].text` | $\int_0^3 z\,dz = \tfrac92$, $\int_0^{2\pi} d\theta = 2\pi$, $\int_0^1 r\,dr = \tfrac12$. | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].hints[2].text` | $\tfrac92 \cdot 2\pi \cdot \tfrac12 = \tfrac92\pi$. | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].feedback.generic` | Not quite right. Multiply the three single integrals: $z$, $\theta$ and $r$ (with its factor $r$). | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].feedback.byKey.nor` | You dropped the factor $r$, so $\int_0^1 dr = 1$ instead of $\tfrac12$. That doubles the answer. | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].feedback.byKey.volume` | $3\pi = 9.42$ is the cylinder's volume. The integrand $z$ weights the upper slices more. | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].feedback.byKey.notheta` | You left out $2\pi$ for the angle. The integrand does not depend on $\theta$, but the range still counts. | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[5].explain.text` | The integrals are $\tfrac92$ for $z$, $2\pi$ for $\theta$, and $\tfrac12$ for $r\,dr$. Their product is $\t... | correct | Stewart, Calculus (8th ed.) 15.7: dV = r dz dr dtheta; (9/2)(2pi)(1/2) = 9pi/2; slips 9pi, 3pi, 2.25. |
| `screens[6].canvas.state.caption` | A cell at P: sides $d\rho$, $\rho\,d\phi$ and $\rho\sin\phi\,d\theta$ | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].prose` | For a ball, use spherical coordinates: distance $\rho$ from the origin, angle $\phi$ down from the $z$-axis... | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].widget.answer` | key 4.1888 | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].widget.wrong[0]` | slip nosin: 6.5797 | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].widget.wrong[1]` | slip norho: 12.5664 | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].widget.wrong[2]` | slip bare: 19.7392 | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].widget.accept` | $\tfrac43\pi \approx 4.1888$. | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].hints[0].text` | Three single integrals again. | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].hints[1].text` | $\int_0^1 \rho^2\,d\rho = \tfrac13$, $\int_0^\pi \sin\phi\,d\phi = 2$, $\int_0^{2\pi} d\theta = 2\pi$. | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].hints[2].text` | $\tfrac13 \cdot 2 \cdot 2\pi = \tfrac43\pi \approx 4.1888$. | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].feedback.generic` | Not quite right. Multiply $\tfrac13$, $2$ and $2\pi$. | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].feedback.byKey.nosin` | You dropped $\sin\phi$, so the $\phi$ integral gave $\pi$ instead of 2. A cell near the poles is narrow, wh... | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].feedback.byKey.norho` | You dropped $\rho^2$, so the $\rho$ integral gave 1 instead of $\tfrac13$. Cells far from the centre are bi... | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].feedback.byKey.bare` | You dropped both $\rho^2$ and $\sin\phi$ and treated every cell as the same size. | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[6].explain.text` | $\int_0^1 \rho^2\,d\rho = \tfrac13$, $\int_0^\pi \sin\phi\,d\phi = 2$ and the angle gives $2\pi$. The produ... | correct | Stewart, Calculus (8th ed.) 15.8: dV = rho^2 sin(phi) drho dtheta dphi, phi from the z-axis; (1/3)(2)(2pi) = 4pi/3; slips 2pi^2/3, 4pi, 2pi^2. |
| `screens[7].canvas.state.caption` | The solid's shadow on the $xy$-plane | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].prose` | A classmate sets up the volume of the corner solid $x + y + z \le 1$ and gets $\tfrac13$, not $\tfrac16$. E... | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].widget.options[0]` | option $\displaystyle\int_0^1\!\int_0^{1-x}\!\int_0^{1-x-y} dz\,dy\,dx$ [key] | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].widget.options[1]` | option $\displaystyle\int_0^1\!\int_0^{1-x}\!\int_0^{1-x} dz\,dy\,dx$ -- The $z$ limit forgets $y$. That is the we... | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].widget.options[2]` | option $\displaystyle\int_0^1\!\int_0^1\!\int_0^1 dz\,dy\,dx$ -- You used the whole cube. Its volume is 1, six tim... | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].widget.options[3]` | option $\displaystyle\int_0^{1-x-y}\!\int_0^{1-x}\!\int_0^1 dz\,dy\,dx$ -- You put $x$ and $y$ in the outermost li... | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].hints[0].text` | Check that the answer has no variables left. | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].hints[1].text` | The $z$ limit must use both $x$ and $y$, the outermost none. | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].hints[2].text` | Only the integral with $1 - x - y$ innermost, $1 - x$ in the middle and a plain 1 outside. | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].feedback.generic` | Not quite right. Inner limits may use outer variables, never the reverse. | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].feedback.byKey.nofy` | You gave the wedge, $\int_0^1 (1 - x)^2\,dx = \tfrac13$. The roof is $1 - x - y$, not $1 - x$. | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].feedback.byKey.cube` | You integrated over the full cube, where nothing cuts off the corner. | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].feedback.byKey.outer` | An outer limit cannot use an inner variable. Inner variables are integrated away first. | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[7].explain.text` | The outermost limits are numbers, the middle ones may use $x$, and the innermost may use $x$ and $y$. Only ... | correct | Roof 1-x gives int_0^1 (1-x)^2 dx = 1/3 (sympy); cube 1; an outer limit may not hold an inner variable. |
| `screens[8].prose` | For a solid $E$, integrate layer by layer: $$\iiint_E f\,dV = \int_a^b\!\int_{g_1(x)}^{g_2(x)}\!\int_{h_1(x... | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].widget.options[0]` | option $x$ and $y$ [key] | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].widget.options[1]` | option $z$ only -- You let the innermost variable set its own limits. A limit cannot depend on the variable being ... | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].widget.options[2]` | option Nothing: they must be numbers -- Only the outermost limits must be numbers. The inner ones follow the solid... | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].widget.options[3]` | option $y$ only -- The roof can slope in $x$ as well. In the corner solid the $z$ limit was $1 - x - y$. | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].hints[0].text` | Think of the corner solid: what was the $z$ limit? | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].hints[1].text` | It was $1 - x - y$. | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].hints[2].text` | The innermost limits follow the surface above $(x, y)$, so they can use both. | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].feedback.generic` | Not quite right. Recall the $z$ limit of the corner solid. | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[8].explain.text` | Each layer may use the variables outside it, never inside it. So the innermost integral is a function of $x... | correct | Stewart, Calculus (8th ed.) 15.6 equation 6 (type 1 solid). |
| `screens[9].prose` | The three-dimensional bell $e^{-(x^2 + y^2 + z^2)}$ integrates over all space. We find it two ways and see ... | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].widget.answer` | key ['prod', 'split', 'cube', 'sph', 'parts', 'agree'] | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].widget.lines[0]` | step $e^{-(x^2+y^2+z^2)} = e^{-x^2}e^{-y^2}e^{-z^2}$, a function of each variable alone | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].widget.lines[1]` | step So $\iiint = \left(\int e^{-x^2}dx\right)\left(\int e^{-y^2}dy\right)\left(\int e^{-z^2}dz\right)$, as with... | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].widget.lines[2]` | step Each factor is $\sqrt{\pi}$, from level 4, so the total is $(\sqrt\pi)^3 = \pi^{3/2} \approx 5.5683$ | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].widget.lines[3]` | step Check in spherical coordinates: $x^2 + y^2 + z^2 = \rho^2$, so the integral is $4\pi\int_0^\infty \rho^2 e^... | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].widget.lines[4]` | step By parts, $\int_0^\infty \rho^2 e^{-\rho^2}\,d\rho = \tfrac{\sqrt\pi}{4}$, using $\int_0^\infty e^{-\rho^2}... | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].widget.lines[5]` | step $4\pi \cdot \tfrac{\sqrt\pi}{4} = \pi^{3/2}$: the two routes agree | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].hints[0].text` | The product route first, then the check. | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].hints[1].text` | The check starts with the spherical form and ends by comparing. | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].hints[2].text` | Product, split, cube, then spherical, by parts, agree. | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].feedback.generic` | Not quite right. Finish the product route before starting the check. | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].feedback.byKey.sph` | The spherical check comes after the product route has given a value to check against. | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].feedback.byKey.agree` | The comparison is the last line, once both routes have a value. | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[9].explain.text` | Level 4 gave $\int e^{-x^2}dx = \sqrt\pi$ in one variable. The box splits it into a cube of that, $\pi^{3/2... | correct | (sqrt pi)^3 = 5.5683; int_0^inf rho^2 e^{-rho^2} drho = sqrt(pi)/4 (quadrature). |
| `screens[10].canvas.state.caption` | Two desks: tail beyond 1.5 is $e^{-2.25} \approx 10.5\%$ | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].prose` | Each desk's P&L has density $\tfrac{1}{\sqrt\pi}e^{-x^2}$, in £m. With two uncorrelated desks, the chance t... | imprecise | F5. Zero correlation does not give a product density (Casella and Berger 4.5); counterexample Y = +-X in the script gives 0.134, not 0.105. |
| `screens[10].widget.options[0]` | option Larger [key] | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].widget.options[1]` | option Smaller -- You thought a third desk diversifies the risk. But the combined move is a distance, and a third ... | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].widget.options[2]` | option The same -- You treated the limit as fixed. The distance now has three squares to add up, so it is bigger o... | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].hints[0].text` | What does a third term do to $X^2 + Y^2$? | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].hints[1].text` | It adds a non-negative number: $X^2 + Y^2 + Z^2 \ge X^2 + Y^2$. | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].hints[2].text` | So the combined move is never smaller, and over the limit more often. | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].feedback.generic` | Not quite right. Compare $X^2 + Y^2 + Z^2$ with $X^2 + Y^2$. | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[10].explain.text` | The distance with three desks is at least the distance with two, whatever the draws. So it exceeds 1.5 at l... | correct | X^2+Y^2+Z^2 >= X^2+Y^2 pointwise. The two-desk figure needs a product joint density, that is independence (Casella and Berger 4.5: zero correlation does not give it). |
| `screens[11].prose` | Three uncorrelated desks have joint density $\pi^{-3/2}e^{-(x^2+y^2+z^2)}$. In spherical coordinates $P(R \... | imprecise | F5. Same word; the density is given here, so only the label is loose. |
| `screens[11].widget.answer` | key 0.2123 | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].widget.wrong[0]` | slip two: 0.1054 | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].widget.wrong[1]` | slip inside: 0.7877 | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].widget.accept` | About 21.2%. Two desks gave 10.5%. | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].hints[0].text` | Find $P(R \le 1.5)$ first, then subtract from 1. | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].hints[1].text` | $\tfrac{2a}{\sqrt\pi} = \tfrac{3}{1.7725} = 1.6926$, and times $e^{-2.25}$ that is $0.1784$. | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].hints[2].text` | $P(R \le 1.5) = 0.9661 - 0.1784 = 0.7877$, so $P(R > 1.5) = 0.2123$. | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].feedback.generic` | Not quite right. Compute $\operatorname{erf}(1.5) - \tfrac{3}{\sqrt\pi}e^{-2.25}$, then take its complement. | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].feedback.byKey.two` | 10.5% is the two-desk answer. A third desk raises it. | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].feedback.byKey.inside` | 0.7877 is the chance the move stays inside 1.5. The breach is the complement. | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `screens[11].explain.text` | $P(R \le 1.5) = 0.9661 - 0.1784 = 0.7877$, so the breach has chance $0.2123$. That is about double the two-... | correct | Maxwell-type radial law: P(R <= a) = erf(a) - (2a/sqrt pi)e^{-a^2}; at 1.5: 0.9661 - 0.1784 = 0.7877; Monte Carlo 400,000 draws gives 0.212 (script l18 s11). |
| `summary.ideas[0]` | A triple integral is one more layer of iteration. The innermost limits may use the outer variables, never t... | correct | Stewart, Calculus (8th ed.) 15.6 to 15.8. |
| `summary.ideas[1]` | A product integrand over a box splits into three single integrals. A cylinder has $dV = r\,dr\,d\theta\,dz$... | correct | Stewart, Calculus (8th ed.) 15.6 to 15.8. |
| `summary.ideas[2]` | The unit ball has volume $\tfrac43\pi$ and the three-dimensional bell integrates to $\pi^{3/2}$. Three desk... | correct | Stewart, Calculus (8th ed.) 15.6 to 15.8. |
| `summary.formula.name` | Spherical volume element | correct | Stewart, Calculus (8th ed.) 15.6 to 15.8. |
| `summary.formula.tex` | dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta | correct | Stewart, Calculus (8th ed.) 15.6 to 15.8. |
| `summary.formula.note` | $\rho \ge 0$, $0 \le \phi \le \pi$, $0 \le \theta \le 2\pi$ cover all space. | correct | Stewart, Calculus (8th ed.) 15.6 to 15.8. |
| `summary.trap` | Dropping $\rho^2\sin\phi$ treats every cell as the same size. And an outer limit cannot use an inner variable. | correct | Stewart, Calculus (8th ed.) 15.6 to 15.8. |
| `quiz[0].prose` | Over the box $[0, 2] \times [0, 1] \times [0, 3]$, consider $f = x\,y\,z^2$. | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].widget.answer` | key 9 | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].widget.wrong[0]` | slip nosq: 4.5 | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].widget.wrong[1]` | slip vol: 6 | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].widget.accept` | $2 \cdot \tfrac12 \cdot 9 = 9$. | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].feedback.generic` | Not quite right. Multiply the three single integrals. | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].feedback.byKey.nosq` | You integrated $z$ instead of $z^2$: $\tfrac{3^2}{2} = 4.5$. The integrand has $z^2$, giving 9. | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].feedback.byKey.vol` | 6 is the box's volume. The integrand $xyz^2$ weights it. | correct | 2 x 1/2 x 9 = 9. |
| `quiz[0].explain.text` | $\int_0^2 x\,dx = 2$, $\int_0^1 y\,dy = \tfrac12$ and $\int_0^3 z^2\,dz = 9$. Their product is 9. | correct | 2 x 1/2 x 9 = 9. |
| `quiz[1].prose` | A tent-shaped solid stands over the unit square $0 \le x, y \le 1$. Its height is $z \le \min(x, 1 - x)$, w... | correct | Two halves of 1/8 each. |
| `quiz[1].widget.answer` | key 0.25 | correct | Two halves of 1/8 each. |
| `quiz[1].widget.wrong[0]` | slip half: 0.5 | correct | Two halves of 1/8 each. |
| `quiz[1].widget.wrong[1]` | slip eighth: 0.125 | correct | Two halves of 1/8 each. |
| `quiz[1].widget.accept` | $\tfrac14$. | correct | Two halves of 1/8 each. |
| `quiz[1].feedback.generic` | Not quite right. Integrate $x$ for $0 \le x \le \tfrac12$ and $1 - x$ for $\tfrac12 \le x \le 1$, then mult... | correct | Two halves of 1/8 each. |
| `quiz[1].feedback.byKey.half` | You took the tent's height 0.5 times the unit area. The height is 0.5 only at the ridge. | correct | Two halves of 1/8 each. |
| `quiz[1].feedback.byKey.eighth` | That is half the tent. The ridge splits the solid into two equal pieces; add both. | correct | Two halves of 1/8 each. |
| `quiz[1].explain.text` | The roof is $z = x$ for $x \le \tfrac12$ and $z = 1 - x$ after. Each side gives $\int x\,dx$ over half a un... | correct | Two halves of 1/8 each. |
| `quiz[2].prose` | A ball of radius 2 is centred at the origin. | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[2].widget.answer` | key 33.5103 | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[2].widget.wrong[0]` | slip unit: 4.1888 | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[2].widget.wrong[1]` | slip r2: 16.7552 | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[2].widget.accept` | $\tfrac{32}{3}\pi \approx 33.51$. | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[2].feedback.generic` | Not quite right. $\int_0^2 \rho^2\,d\rho = \tfrac83$. | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[2].feedback.byKey.r2` | You used $\int_0^2 \rho^2\,d\rho = \tfrac43$. It is $\tfrac{2^3}{3} = \tfrac83$. | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[2].explain.text` | $\int_0^2 \rho^2\,d\rho = \tfrac83$. Times 2 for $\phi$ and $2\pi$ for $\theta$ gives $\tfrac{32}{3}\pi$, w... | correct | (8/3)(2)(2pi) = 32pi/3; slip (4/3)(2)(2pi). |
| `quiz[3].prose` | Evaluate $\displaystyle\int_0^1\!\int_0^x\!\int_0^y dz\,dy\,dx$. | correct | y, then x^2/2, then 1/6 (sympy). |
| `quiz[3].widget.answer` | key 0.1667 | correct | y, then x^2/2, then 1/6 (sympy). |
| `quiz[3].widget.wrong[0]` | slip half: 0.5 | correct | y, then x^2/2, then 1/6 (sympy). |
| `quiz[3].widget.wrong[1]` | slip third: 0.3333 | correct | y, then x^2/2, then 1/6 (sympy). |
| `quiz[3].widget.accept` | $\tfrac16$. | correct | y, then x^2/2, then 1/6 (sympy). |
| `quiz[3].feedback.generic` | Not quite right. Inner: $\int_0^y dz = y$. Next: $\int_0^x y\,dy = \tfrac{x^2}{2}$. | correct | y, then x^2/2, then 1/6 (sympy). |
| `quiz[3].feedback.byKey.half` | You stopped after the inner integral. $\int_0^y dz = y$, not the final answer. | wrong | F10. Stopping after the inner integral leaves y, not 0.5; 0.5 is int_0^1 y dy (middle integral skipped). |
| `quiz[3].feedback.byKey.third` | You stopped after the middle integral and integrated $x^2$ without the $\tfrac12$. | wrong | F10. The line says "stopped after the middle integral" yet goes on to integrate; 1/3 is int_0^1 x^2 dx (the 1/2 dropped). |
| `quiz[3].explain.text` | $\int_0^y dz = y$, then $\int_0^x y\,dy = \tfrac{x^2}{2}$, then $\int_0^1 \tfrac{x^2}{2}\,dx = \tfrac16$. I... | imprecise | F17. 0 <= z <= y <= x <= 1 is one of six order simplices of the cube, not of the corner solid x + y + z <= 1. |

## l19-many-constraints

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Optimise a function of three variables under one or two constraints, such as portfolio variance at a target... | correct | Stewart, Calculus (8th ed.) 14.8 (Lagrange multipliers, two constraints); Luenberger, Investment Science ch. 6 (Markowitz problem). |
| `objectives[1]` | Read the multiplier on the return constraint as the slope of the efficient frontier. | imprecise | F6. The curve is the minimum-variance frontier; the efficient frontier is its upper branch only. |
| `screens[0].prose` | Find the point of the plane $x + 2y + 3z = 14$ closest to the origin. Choosing $x$ and $y$ fixes $z = \tfra... | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].widget.answer` | key 14 | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].widget.wrong[0]` | slip dist: 3.7417 | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].widget.wrong[1]` | slip start: 22.44 | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].widget.accept` | 14, at $(x, y, z) = (1, 2, 3)$. | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].hints[0].text` | Watch the caption. Move P towards the middle of the contours. | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].hints[1].text` | The contours close in on one point. Try whole-number coordinates. | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].hints[2].text` | At $P = (1, 2)$, $z = \tfrac{14 - 1 - 4}{3} = 3$ and $1 + 4 + 9 = 14$. | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].feedback.generic` | Not quite right. Drag P until the caption stops falling. | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].feedback.byKey.dist` | $\sqrt{14} = 3.74$ is the distance. The caption shows its square, $x^2 + y^2 + z^2$. | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].feedback.byKey.start` | 22.44 is where P starts, at $(3, 0)$. Drag it towards the centre of the contours. | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[0].explain.text` | The closest point is $(1, 2, 3)$, where $x^2 + y^2 + z^2 = 14$. Every contour round it is higher, so it is ... | correct | Closest point of x+2y+3z = 14 to the origin is 14(1,2,3)/14 = (1,2,3), f = 14. P snaps to 0.5, so (1, 2) is reachable; start (3, 0) reads 22.44. |
| `screens[1].canvas.state.caption` | Together with $x + 2y + 3z = 14$: four equations, four unknowns | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].prose` | Now use Lagrange directly in three variables. Minimise $f = x^2 + y^2 + z^2$ on $g = x + 2y + 3z = 14$. The... | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].widget.answer` | key 2 | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].widget.wrong[0]` | slip f: 14 | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].widget.wrong[1]` | slip seven: 7 | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].widget.accept` | $\lambda = 2$, so $(x, y, z) = (1, 2, 3)$. | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].hints[0].text` | Write $x$, $y$ and $z$ in terms of $\lambda$. | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].hints[1].text` | $x = \tfrac\lambda2$, $y = \lambda$, $z = \tfrac{3\lambda}{2}$. Put them into the plane. | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].hints[2].text` | $\tfrac\lambda2 + 2\lambda + \tfrac{9\lambda}{2} = 7\lambda = 14$, so $\lambda = 2$. | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].feedback.generic` | Not quite right. Substitute $x = \tfrac\lambda2$, $y = \lambda$, $z = \tfrac{3\lambda}2$ into $x + 2y + 3z ... | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].feedback.byKey.f` | 14 is the value of $f$ at the minimum, not $\lambda$. The multiplier comes from the plane equation. | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].feedback.byKey.seven` | 7 is the coefficient of $\lambda$ in $7\lambda = 14$. Divide by it. | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[1].explain.text` | The three gradient equations give $(x, y, z) = \tfrac\lambda2(1, 2, 3)$. The plane then says $7\lambda = 14... | correct | x = lam/2, y = lam, z = 3lam/2; 7 lam = 14 (sympy). |
| `screens[2].prose` | Two constraints cut a line out of space. Find the point of the line $x + y + z = 3$, $x + 2y + 3z = 4$ clos... | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].widget.answer` | key 5 | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].widget.wrong[0]` | slip g-only: 3 | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].widget.wrong[1]` | slip h-only: 1.1429 | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].widget.accept` | 5, at $(2, 1, 0)$. | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].hints[0].text` | Solve the first three for $x$, $y$ and $z$ in terms of $\lambda$ and $\mu$. | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].hints[1].text` | Put them into both constraints: $\lambda + 2\mu = 2$ and $3\lambda + 7\mu = 4$. | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].hints[2].text` | $\mu = -2$, $\lambda = 6$, so $(x, y, z) = (2, 1, 0)$ and $f = 5$. | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].feedback.generic` | Not quite right. Five equations: solve for $\lambda$ and $\mu$ from the two constraints. | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].feedback.byKey.g-only` | 3 is the answer for the first constraint alone, at $(1, 1, 1)$. That point is not on the second plane. | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].feedback.byKey.h-only` | $\tfrac{16}{14} = 1.14$ is the answer for the second constraint alone. That point is not on the first plane. | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[2].explain.text` | Each constraint alone gives a smaller minimum, 3 or 1.14, because it leaves more room. Both together confin... | correct | Stewart, Calculus (8th ed.) 14.8 equation 16; lam + 2mu = 2, 3lam + 7mu = 4 give (6, -2), point (2,1,0), f = 5 (sympy). |
| `screens[3].prose` | Constraints can fail to work as a pair. Suppose the second is just the first doubled: $x + y + z = 3$ and $... | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].widget.options[0]` | option It is one plane twice: the answer is $(1, 1, 1)$ with value 3, and $\lambda$ and $\mu$ are not unique [key] | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].widget.options[1]` | option No point satisfies both constraints -- You took them for parallel planes. Parallel planes such as $x + y + ... | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].widget.options[2]` | option The point is $(2, 1, 0)$, as before -- You carried over the previous pair of constraints. This second plane... | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].widget.options[3]` | option The minimum is 6 -- You read the 6 on the right-hand side as the value. It is only the constant in the seco... | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].hints[0].text` | Divide the second constraint by 2. | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].hints[1].text` | It becomes $x + y + z = 3$, the first one again. | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].hints[2].text` | One constraint: the answer is $(1, 1, 1)$, $f = 3$. Any $\lambda + 2\mu = 2$ fits the first three equations. | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].feedback.generic` | Not quite right. Divide the second constraint by 2 and compare. | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].feedback.byKey.none` | Parallel planes never meet. These planes are identical, so they meet everywhere. | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].feedback.byKey.old` | The pair of constraints has changed, so the point changes too. | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].feedback.byKey.six` | The value is $x^2 + y^2 + z^2 = 3$ at $(1, 1, 1)$. | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[3].explain.text` | The second constraint adds nothing. We are back to one plane, with minimum 3 at $(1, 1, 1)$, and any $\lamb... | correct | Dependent constraint gradients: multipliers not unique (the regularity condition of the Lagrange theorem fails); minimum 3 at (1,1,1). |
| `screens[4].canvas.state.caption` | Weights, drawn as you type | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].prose` | Three uncorrelated assets have volatilities 20%, 30% and 40%. With only the budget $\sum w_i = 1$, the cond... | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].widget.rows[0][3]` | key A: 0.5902 | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].widget.rows[1][3]` | key B: 0.2623 | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].widget.rows[2][3]` | key C: 0.1475 | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].widget.rows[3][3]` | key Variance: 0.0236 | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].hints[0].text` | The three numbers $1/\sigma^2$ add to 42.36. Each weight is its share. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].hints[1].text` | $w_A = \tfrac{25}{42.36}$. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].hints[2].text` | $w = (0.5902, 0.2623, 0.1475)$. The variance is $\tfrac{1}{42.36} = 0.0236$. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].feedback.generic` | Not quite right. Divide each $1/\sigma^2$ by their sum, 42.36. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].feedback.byKey.r0c3` | $w_A = \tfrac{25}{42.36} = 0.5902$. The calmest asset gets the largest share. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].feedback.byKey.r1c3` | $w_B = \tfrac{11.11}{42.36} = 0.2623$. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].feedback.byKey.r2c3` | $w_C = \tfrac{6.25}{42.36} = 0.1475$. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].feedback.byKey.r3c3` | The variance is $\tfrac{1}{\sum 1/\sigma^2} = \tfrac{1}{42.36} = 0.0236$, not a volatility. | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[4].explain.text` | $\sum 1/\sigma_i^2 = 25 + 11.11 + 6.25 = 42.36$, so $w = (0.5902, 0.2623, 0.1475)$. The portfolio variance ... | correct | w_i = (1/sigma_i^2)/sum: 25, 11.11, 6.25 over 42.36; variance 1/42.36 = 0.02361, volatility 15.36% (numpy). |
| `screens[5].prose` | Now add a target return of 8%, with expected returns $m = (5\%, 8\%, 11\%)$. The budget and the target are ... | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].widget.rows[0][1]` | key Asset A: 0.08 | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].widget.rows[0][2]` | key Asset A: -0.05 | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].widget.rows[1][1]` | key Asset B: 0.18 | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].widget.rows[1][2]` | key Asset B: -0.08 | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].widget.rows[2][1]` | key Asset C: 0.32 | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].widget.rows[2][2]` | key Asset C: -0.11 | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].hints[0].text` | $\sigma_1 = 0.2$, so $2\sigma_1^2 = 2 \times 0.04$. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].hints[1].text` | $2\sigma^2$ is $0.08$, $0.18$ and $0.32$ for the three assets. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].hints[2].text` | The $\mu$ coefficient is $-m_i$: $-0.05$, $-0.08$, $-0.11$. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].feedback.generic` | Not quite right. $2\sigma^2$ uses the variance, not the volatility. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].feedback.byKey.r0c1` | $2\sigma_1^2 = 2 \times 0.2^2 = 0.08$. Square the volatility first. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].feedback.byKey.r1c1` | $2\sigma_2^2 = 2 \times 0.3^2 = 0.18$. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].feedback.byKey.r2c1` | $2\sigma_3^2 = 2 \times 0.4^2 = 0.32$. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].feedback.byKey.r0c2` | The coefficient of $\mu$ is $-m_1 = -0.05$, with its minus sign. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].feedback.byKey.r1c2` | The coefficient of $\mu$ is $-m_2 = -0.08$. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].feedback.byKey.r2c2` | The coefficient of $\mu$ is $-m_3 = -0.11$. | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[5].explain.text` | Each asset gives one equation: $2\sigma_i^2$ on its weight, $-1$ on $\lambda$ and $-m_i$ on $\mu$. With the... | correct | 2 sigma_i^2 w_i = lam + mu m_i from grad f = lam grad g + mu grad h. |
| `screens[6].prose` | Here is the system with the numbers in. Write each weight as $w_i = \tfrac{\lambda + \mu m_i}{2\sigma_i^2}$... | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].widget.answer` | key 0.3571 | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].widget.wrong[0]` | slip budget: 0.2623 | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].widget.wrong[1]` | slip w1: 0.3214 | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].widget.wrong[2]` | slip third: 0.3333 | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].widget.accept` | $\tfrac{10}{28} = 0.3571$. | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].hints[0].text` | Reduce to two unknowns: $\lambda$ and $\mu$. | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].hints[1].text` | $21.18\lambda + 1.413\mu = 1$ and $1.413\lambda + 0.1046\mu = 0.08$, from $\sum \tfrac{1}{2\sigma_i^2}$ and... | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].hints[2].text` | $\lambda = -0.03857$, $\mu = 1.2857$. Then $w_2 = \tfrac{-0.03857 + 0.08 \times 1.2857}{0.18} = 0.3571$. | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].feedback.generic` | Not quite right. Solve for $\lambda$ and $\mu$ from the two constraint rows, then find $w_2$. | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].feedback.byKey.budget` | 0.2623 is the middle weight with the budget alone. The target return changes it. | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].feedback.byKey.w1` | 0.3214 is $w_1$. The middle weight is the larger of the three. | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].feedback.byKey.third` | $\tfrac13$ is the equal-weight answer. The conditions do not give equal weights here. | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[6].explain.text` | Solving gives $\lambda = -0.03857$ and $\mu = 1.2857$, so $w = (0.3214, 0.3571, 0.3214)$. The return is $\t... | correct | 5 x 5 linear system solved with numpy: lam = -0.03857, mu = 9/7, w = (9, 10, 9)/28, variance 9/280; feasible-direction search finds nothing lower (script l19 s6). |
| `screens[7].prose` | A colleague wants the minimum-variance portfolio for an 8% target and uses the budget alone, getting $w = (... | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].widget.answer` | key 0.0667 | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].widget.wrong[0]` | slip target: 0.08 | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].widget.accept` | 6.67%, not 8%. | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].hints[0].text` | The return is $\sum w_i m_i$. | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].hints[1].text` | $0.5902 \times 5\% = 2.95\%$. | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].hints[2].text` | $2.95\% + 2.10\% + 1.62\% = 6.67\%$. | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].feedback.generic` | Not quite right. Compute $\sum w_i m_i$. | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].feedback.byKey.target` | You trusted the label, or averaged the three returns, which is also 8%. The budget-only solution never saw ... | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[7].explain.text` | The budget alone gives the one portfolio of least variance, which earns $0.05(0.5902) + 0.08(0.2623) + 0.11... | correct | 0.5902(5) + 0.2623(8) + 0.1475(11) = 6.67%. unit % with fraction key 0.0667 follows AUTHORING section 3. |
| `screens[8].prose` | With $n$ variables and $m$ constraints $g_k = c_k$ we solve $$\nabla f = \lambda_1\nabla g_1 + \dots + \lam... | misleading | F8. With three assets and a target, clipping a negative weight breaks the constraints; the problem is re-solved on the boundary (as l20 s10 and review-5 r-long-only teach). |
| `screens[8].widget.answer` | key 6 | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].widget.wrong[0]` | slip four: 4 | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].widget.wrong[1]` | slip five: 5 | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].widget.accept` | 4 weights plus 2 multipliers. | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].hints[0].text` | Count the weights, then the multipliers. | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].hints[1].text` | There are four weights. | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].hints[2].text` | Two constraints, so two multipliers: $4 + 2 = 6$. | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].feedback.generic` | Not quite right. Add the weights and the multipliers. | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].feedback.byKey.four` | You counted the weights only. Each constraint adds a multiplier. | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].feedback.byKey.five` | You counted one multiplier. A budget and a target are two constraints. | correct | Stewart, Calculus (8th ed.) 14.8; n + m equations in n + m unknowns. |
| `screens[8].explain.text` | Each constraint adds one multiplier and one equation. So the system stays square: $n + m$ unknowns and $n +... | imprecise | F14. A square system need not be solvable (screen 3 has non-unique multipliers), and elimination needs linear equations. |
| `screens[9].prose` | We now prove the inverse-variance rule for uncorrelated assets with only the budget. | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].widget.answer` | key ['setup', 'cond', 'wi', 'budget', 'final', 'var'] | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].widget.lines[0]` | step Minimise $\sum_i \sigma_i^2 w_i^2$ subject to $\sum_i w_i = 1$, so $\nabla f = \lambda\nabla g$ | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].widget.lines[1]` | step $2\sigma_i^2 w_i = \lambda$ for every $i$, matching components | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].widget.lines[2]` | step $w_i = \dfrac{\lambda}{2\sigma_i^2}$, dividing by $2\sigma_i^2$ | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].widget.lines[3]` | step $\dfrac\lambda2\sum_j \dfrac{1}{\sigma_j^2} = 1$, from the budget, so $\dfrac\lambda2 = \dfrac{1}{\sum_j 1/... | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].widget.lines[4]` | step $w_i = \dfrac{1/\sigma_i^2}{\sum_j 1/\sigma_j^2}$, substituting $\dfrac\lambda2$ | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].widget.lines[5]` | step $\sigma_p^2 = \left(\tfrac\lambda2\right)^2\sum_i \dfrac1{\sigma_i^2} = \dfrac{1}{\sum_j 1/\sigma_j^2}$ | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].hints[0].text` | Start with the problem, then the equations it gives. | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].hints[1].text` | The budget is used after $w_i$ is written in terms of $\lambda$. | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].hints[2].text` | Setup, condition, $w_i$, budget, final weights, variance. | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].feedback.generic` | Not quite right. The budget comes after $w_i = \tfrac{\lambda}{2\sigma_i^2}$. | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].feedback.byKey.budget` | Using the budget needs $w_i$ in terms of $\lambda$ first. | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].feedback.byKey.var` | The variance uses $\tfrac\lambda2$ from the budget line, so it comes last. | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[9].explain.text` | The rule $w_i \propto \tfrac{1}{\sigma_i^2}$ comes straight from $2\sigma_i^2 w_i = \lambda$: the riskier t... | correct | Algebra from 2 sigma_i^2 w_i = lam; variance (lam/2)^2 sum 1/sigma^2 = 1/sum(1/sigma^2). |
| `screens[10].title` | The efficient frontier | imprecise | F6. Targets below 6.67% are dominated (6%: 16.06% vol against 7%: 15.53%), so they are not efficient (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].prose` | The curve is the best volatility for each target, with the uncorrelated 20%, 30% and 40% assets. Its lowest... | imprecise | F6. Targets below 6.67% are dominated (6%: 16.06% vol against 7%: 15.53%), so they are not efficient (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].widget.answer` | key 0.0026 | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].widget.wrong[0]` | slip pct: 0.2571 | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].widget.wrong[1]` | slip mu: 1.2857 | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].widget.accept` | About $1.2857 \times 0.002 = 0.0026$. | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].hints[0].text` | The multiplier is variance gained per unit of extra target. | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].hints[1].text` | Multiply $\mu$ by the change in target, in decimals. | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].hints[2].text` | $1.2857 \times 0.002 = 0.00257$. | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].feedback.generic` | Not quite right. The rise in variance is $\mu$ times the rise in the target, 0.002. | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].feedback.byKey.pct` | You multiplied by 0.2, the target change in percent. The target is measured as a decimal, 0.002. | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].feedback.byKey.mu` | You gave $\mu$ itself. The rise is $\mu$ times the change in the target, 0.002. | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `screens[10].explain.text` | $\mu = \tfrac{d\sigma_p^2}{d(\text{target})}$ is the frontier's slope in variance terms. $1.2857 \times 0.0... | correct | Envelope theorem: d(min variance)/d(target) = mu = 9/7 (finite difference, script). Frontier variance 0.0236066 + 48.4127(r - 0.066721)^2; exact rise 0.00277. Efficient frontier is the upper branch only (Merton 1972; Bodie, Kane and Marcus ch. 7). |
| `summary.ideas[0]` | With $m$ constraints solve $\nabla f = \sum \lambda_k\nabla g_k$ together with every $g_k = c_k$: $n + m$ e... | correct | As screens 4 to 10. |
| `summary.ideas[1]` | Uncorrelated assets under a budget have weights $\propto \tfrac{1}{\sigma_i^2}$ and variance $\tfrac{1}{\su... | correct | As screens 4 to 10. |
| `summary.ideas[2]` | A target return adds $\mu$. At 8% the weights are $(\tfrac{9}{28}, \tfrac{10}{28}, \tfrac{9}{28})$ with var... | correct | As screens 4 to 10. |
| `summary.formula.name` | Two constraints | correct | As screens 4 to 10. |
| `summary.formula.tex` | \nabla f = \lambda\nabla g + \mu\nabla h,\quad g = c_1,\quad h = c_2 | correct | As screens 4 to 10. |
| `summary.formula.note` | Five unknowns for three variables: $x$, $y$, $z$, $\lambda$, $\mu$. | correct | As screens 4 to 10. |
| `summary.trap` | A budget-only solution ignores the target. It is a valid portfolio, but it earns 6.67%, not 8%. | correct | As screens 4 to 10. |
| `quiz[0].prose` | Minimise $x^2 + y^2 + z^2$ on the plane $x + y + z = 6$. | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].widget.answer` | key 12 | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].widget.wrong[0]` | slip six: 6 | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].widget.wrong[1]` | slip four: 4 | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].widget.accept` | 12, at $(2, 2, 2)$. | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].feedback.generic` | Not quite right. Put $x = y = z = \tfrac\lambda2$ into the plane. | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].feedback.byKey.six` | 6 is the plane's constant. The minimum is the sum of squares, $4 + 4 + 4$. | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].feedback.byKey.four` | 4 is $\lambda$. The question asks for the minimum value of $f$. | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[0].explain.text` | $2x = 2y = 2z = \lambda$, so $x = y = z$ and $3x = 6$. The point is $(2, 2, 2)$ and $f = 12$. | correct | x = y = z = 2, f = 12, lam = 4. |
| `quiz[1].prose` | A fund holds 5 assets with a budget constraint and a target return. | correct | 5 + 2 = 7. |
| `quiz[1].widget.answer` | key 7 | correct | 5 + 2 = 7. |
| `quiz[1].widget.wrong[0]` | slip five: 5 | correct | 5 + 2 = 7. |
| `quiz[1].widget.wrong[1]` | slip six: 6 | correct | 5 + 2 = 7. |
| `quiz[1].widget.accept` | 5 weights and 2 multipliers. | correct | 5 + 2 = 7. |
| `quiz[1].feedback.generic` | Not quite right. Add the weights and the multipliers. | correct | 5 + 2 = 7. |
| `quiz[1].feedback.byKey.five` | You counted the weights only. | correct | 5 + 2 = 7. |
| `quiz[1].feedback.byKey.six` | You counted one multiplier. There are two constraints. | correct | 5 + 2 = 7. |
| `quiz[1].explain.text` | Each constraint adds one multiplier: $n + m = 5 + 2 = 7$ unknowns and 7 equations. | correct | 5 + 2 = 7. |
| `quiz[2].prose` | Three uncorrelated assets have volatilities 10%, 20% and 20%. The only constraint is that weights sum to 1. | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].widget.answer` | key 0.6667 | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].widget.wrong[0]` | slip half: 0.5 | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].widget.wrong[1]` | slip third: 0.3333 | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].widget.accept` | $\tfrac23$. | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].feedback.generic` | Not quite right. The weights are proportional to $\tfrac{1}{\sigma^2}$: 100, 25, 25. | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].feedback.byKey.half` | You used $\tfrac1\sigma$ (10, 5, 5), which gives $\tfrac{10}{20} = \tfrac12$. The weights follow $\tfrac{1}... | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].feedback.byKey.third` | That is equal weighting. The calm asset should get more. | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[2].explain.text` | $\tfrac{1}{\sigma^2} = 100, 25, 25$, which sum to 150. The first weight is $\tfrac{100}{150} = \tfrac23$. | correct | 100/(100+25+25) = 2/3; slip 10/20. |
| `quiz[3].prose` | The minimum of $x^2 + y^2 + z^2$ on $x + y + z = 6$ is 12, with $\lambda = 4$ for $\nabla f = \lambda\nabla... | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].widget.answer` | key 1.2 | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].widget.wrong[0]` | slip lam: 4 | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].widget.wrong[1]` | slip new: 13.2 | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].widget.accept` | $4 \times 0.3 = 1.2$. The exact rise is 1.23. | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].feedback.generic` | Not quite right. The rise is $\lambda$ times the change in the constant, 0.3. | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].feedback.byKey.lam` | You gave $\lambda$ itself. The rise is $\lambda$ times the 0.3 change. | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].feedback.byKey.new` | 13.2 is the new minimum. The question asks for the rise. | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |
| `quiz[3].explain.text` | $\lambda$ is the gain per unit of constraint. A rise of 0.3 gives about $4 \times 0.3 = 1.2$. The exact min... | correct | lam x 0.3 = 1.2; exact 6.3^2/3 - 12 = 1.23. |

## l20-edges-count

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `objectives[0]` | Find the absolute maximum and minimum on a closed region by checking the interior and the boundary. | correct | Stewart, Calculus (8th ed.) 14.7 (absolute maximum and minimum values, closed interval method in two variables); Rudin, Principles, Theorem 4.16 (extreme value theorem). |
| `objectives[1]` | Handle position limits: when the unconstrained optimum breaks a limit, the best point sits on the boundary. | correct | Stewart, Calculus (8th ed.) 14.7 (absolute maximum and minimum values, closed interval method in two variables); Rudin, Principles, Theorem 4.16 (extreme value theorem). |
| `screens[0].prose` | Let $f(x, y) = x^2 + y^2 - 2x$ on the closed disc $x^2 + y^2 \le 4$. The blue curves are contours of $f$ an... | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].widget.answer` | key ['B'] | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].hints[0].text` | Contours of larger $f$ lie further from the point where $f$ is lowest. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].hints[1].text` | The contours are circles around $(1, 0)$. The biggest one that still touches the disc is the one furthest a... | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].hints[2].text` | The contour $f = 8$ touches the edge at $(-2, 0)$ from outside. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].feedback.generic` | Not quite right. Find which contour is the highest one that still meets the disc. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].feedback.byKey.A` | A is the bottom of the bowl: $f(1, 0) = -1$, the lowest value, not the highest. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].feedback.byKey.C` | At $(2, 0)$, $f = 4 - 4 = 0$. That is the lowest value on the edge. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].feedback.byKey.D` | At $(0, 2)$, $f = 4$. Contours with larger $f$ still meet the edge further left. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].feedback.byKey.E` | At $(0, -2)$, $f = 4$, the same as D. Larger contours still meet the edge further left. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].feedback.byKey.F` | At the centre $f = 0$. Values rise towards the left edge. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].feedback.byKey.G` | At G, $f = 4 + 2.83 = 6.83$. Close, but still rising as you slide round to $(-2, 0)$. | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[0].explain.text` | The contours of $f$ are circles centred at $(1, 0)$, and $f$ rises with the radius. The largest circle that... | correct | f = (x-1)^2 + y^2 - 1: on the disc of radius 2 the farthest point from (1,0) is (-2,0), f = 8; G gives 6.83. |
| `screens[1].prose` | The inside of the disc may hide a better point. Inside, look for stationary points: $f_x = 2x - 2 = 0$ and ... | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].widget.answer` | key -1 | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].widget.wrong[0]` | slip zero: 0 | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].widget.wrong[1]` | slip two: 2 | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].widget.wrong[2]` | slip one: 1 | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].widget.accept` | $-1$: the bottom of the bowl. | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].hints[0].text` | Substitute $x = 1$ and $y = 0$. | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].hints[1].text` | $x^2 + y^2 - 2x = 1 + 0 - 2$. | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].hints[2].text` | $1 - 2 = -1$. | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].feedback.generic` | Not quite right. Substitute into $x^2 + y^2 - 2x$. | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].feedback.byKey.zero` | You gave the value at the origin. The stationary point is $(1, 0)$. | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].feedback.byKey.two` | You dropped the $-2x$ term's sign or the square. $1 + 0 - 2 = -1$. | wrong | F11. Dropping the sign gives 1 + 2 = 3 and dropping the square gives 1 + 0 - 2 = -1; neither gives 2. |
| `screens[1].feedback.byKey.one` | You dropped the sign: $1 - 2$ is negative. | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[1].explain.text` | $f(1, 0) = 1 + 0 - 2 = -1$. The contours are circles centred at $(1, 0)$, so this is the lowest point: a pi... | correct | f(1,0) = -1, the vertex of the bowl. |
| `screens[2].prose` | Now the edge $x^2 + y^2 = 4$. There $x^2 + y^2$ is 4, so $f = 4 - 2x$ with $-2 \le x \le 2$, a straight lin... | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].widget.answer` | key 8 | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].widget.wrong[0]` | slip top: 4 | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].widget.wrong[1]` | slip min: 0 | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].widget.wrong[2]` | slip inner: -1 | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].widget.accept` | 8, at $(-2, 0)$. The smallest is 0, at $(2, 0)$. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].hints[0].text` | $4 - 2x$ is largest when $x$ is as small as it can be. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].hints[1].text` | $x \ge -2$ on the circle. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].hints[2].text` | $4 - 2(-2) = 8$. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].feedback.generic` | Not quite right. $4 - 2x$ with $x$ between $-2$ and $2$. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].feedback.byKey.top` | 4 is the value at $(0, \pm 2)$, halfway round. $x$ keeps falling until $x = -2$. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].feedback.byKey.min` | 0 is the smallest value on the edge, at $x = 2$. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].feedback.byKey.inner` | $-1$ is inside the disc. On the edge $f = 4 - 2x \ge 0$. | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[2].explain.text` | $f = 4 - 2x$ falls as $x$ rises from $-2$ to $2$, so the edge maximum is 8 and the edge minimum is 0. We co... | correct | On the circle f = 4 - 2x, x in [-2, 2]: max 8, min 0 (grid check). Lesson 11 is l11-on-a-constraint. |
| `screens[3].prose` | Here are all the candidates so far: the interior stationary point and the two edge extremes. Absolute extre... | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].widget.options[0]` | option Maximum 8 at $(-2, 0)$, minimum $-1$ at $(1, 0)$ [key] | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].widget.options[1]` | option Maximum 8, minimum 0, both on the edge -- You checked the edge only. The interior point has $f = -1$, lower... | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].widget.options[2]` | option Maximum and minimum are both $-1$ at $(1, 0)$ -- You stopped at the stationary point. The edge values 0 and... | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].widget.options[3]` | option Maximum 0 at $(2, 0)$, minimum $-1$ -- You took the edge's smallest value as the maximum. 8 is larger. | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].hints[0].text` | Rank the three values. | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].hints[1].text` | Largest of $-1$, 8 and 0, then smallest. | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].hints[2].text` | Largest 8, smallest $-1$. | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].feedback.generic` | Not quite right. Compare all three values. | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[3].explain.text` | Compare every candidate: $-1$, 8 and 0. The largest is 8, on the edge; the smallest is $-1$, inside. A cont... | correct | Extreme value theorem (continuous f on a compact set). |
| `screens[4].prose` | A triangle has three edges and three corners. Take $f = x^2 + y^2 - 2x - 2y$ on the triangle with corners $... | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].widget.rows[0][2]` | key 1. Interior stationary point: -2 | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].widget.rows[1][2]` | key 2. Edge $y = 0$, stationary along it: -1 | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].widget.rows[2][2]` | key 3. Edge $x = 0$, stationary along it: -1 | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].widget.rows[3][2]` | key 4. Edge $x + y = 3$, stationary along it: -1.5 | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].widget.rows[4][2]` | key 5. Corner: 0 | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].widget.rows[5][2]` | key 6. Corner: 3 | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].widget.rows[6][2]` | key 7. Corner: 3 | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].hints[0].text` | Substitute each point into $x^2 + y^2 - 2x - 2y$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].hints[1].text` | For the corner $(3, 0)$: $9 + 0 - 6 - 0 = 3$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].hints[2].text` | Values: $-2$, $-1$, $-1$, $-1.5$, $0$, $3$, $3$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.generic` | Not quite right. Substitute each point into $f$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.byKey.r0c2` | $f(1, 1) = 1 + 1 - 2 - 2 = -2$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.byKey.r1c2` | $f(1, 0) = 1 - 2 = -1$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.byKey.r2c2` | $f(0, 1) = 1 - 2 = -1$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.byKey.r3c2` | $f(1.5, 1.5) = 2.25 + 2.25 - 3 - 3 = -1.5$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.byKey.r4c2` | $f(0, 0) = 0$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.byKey.r5c2` | $f(3, 0) = 9 - 6 = 3$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].feedback.byKey.r6c2` | $f(0, 3) = 9 - 6 = 3$. | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[4].explain.text` | The seven values are $-2, -1, -1, -1.5, 0, 3, 3$. The maximum, 3, is at two corners, and the minimum, $-2$,... | correct | Seven candidates evaluated: -2, -1, -1, -1.5, 0, 3, 3. |
| `screens[5].prose` | A fund scores a pair of position sizes $(w_1, w_2)$ by $S = 2w_1 + w_2 - (w_1^2 + w_2^2 + w_1w_2)$, with li... | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].widget.answer` | key 0.88 | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].widget.wrong[0]` | slip peak: 1 | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].widget.wrong[1]` | slip corner: 0.84 | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].widget.wrong[2]` | slip far: 0.72 | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].widget.accept` | 0.88, at $(0.6, 0.2)$, not at a corner. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].hints[0].text` | The peak is outside, so the best point is on the boundary. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].hints[1].text` | On the edge $w_1 = 0.6$, maximise $0.84 + 0.4w_2 - w_2^2$. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].hints[2].text` | The best $w_2$ is $0.2$, giving $0.84 + 0.08 - 0.04 = 0.88$. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].feedback.generic` | Not quite right. Find the best $w_2$ on the edge $w_1 = 0.6$. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].feedback.byKey.peak` | 1 is the score at $(1, 0)$, which is outside the limits. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].feedback.byKey.corner` | 0.84 is the corner $(0.6, 0)$. Moving up the edge to $w_2 = 0.2$ does better. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].feedback.byKey.far` | 0.72 is the far corner $(0.6, 0.6)$. The score falls past $w_2 = 0.2$. | correct | Grid search on the square gives 0.88 at (0.6, 0.2). Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 (0.25), not at a corner. |
| `screens[5].explain.text` | On $w_1 = 0.6$ the derivative $0.4 - 2w_2$ is zero at $w_2 = 0.2$, so the edge maximum is $0.88$. It beats ... | wrong | F7. Edge w1 = 0: S = w2 - w2^2 peaks at w2 = 0.5 with 0.25, between the corners (0, 0.24). |
| `screens[6].prose` | Let $f = (x-1)^2 + (y-1)^2$ on the square $0 \le x, y \le 3$. A classmate finds the stationary point $(1, 1... | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].widget.options[0]` | option Maximum 8 at $(3, 3)$, minimum 0 at $(1, 1)$ [key] | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].widget.options[1]` | option Maximum 0 at $(1, 1)$ -- You reported the interior stationary point as the maximum. It is the bottom of the... | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].widget.options[2]` | option Maximum 4 at $(3, 1)$ -- You checked the stationary point on each edge but skipped the corners. The corner ... | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].widget.options[3]` | option Maximum 5 at $(3, 0)$ -- You picked a corner by guess. $(3, 3)$ is further from $(1, 1)$, so it scores high... | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].hints[0].text` | Which way do the contours grow from $(1, 1)$? | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].hints[1].text` | $f$ is the squared distance from $(1, 1)$. Which corner of the square is furthest away? | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].hints[2].text` | $(3, 3)$: $4 + 4 = 8$. The corners give 2, 5, 5 and 8. | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].feedback.generic` | Not quite right. Check the corners as well as the stationary points. | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].feedback.byKey.stat` | A stationary point is not always a maximum. Here it is the minimum. | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].feedback.byKey.edges` | Edge stationary points here are the edge minima. The maxima are at the ends of the edges, the corners. | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].feedback.byKey.c30` | That corner scores 5. Compare all four corners. | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[6].explain.text` | $f$ is the squared distance from $(1, 1)$, so the interior point is the minimum, 0. The edge stationary poi... | correct | Squared distance from (1,1): edge stationary values 1, 1, 4, 4; corners 2, 5, 5, 8. |
| `screens[7].prose` | Take $f = x^2 + y^2$ on the open disc $x^2 + y^2 < 4$, which does not include its edge. | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].widget.options[0]` | option There is none: $f$ gets as close to 4 as we like but never reaches it [key] | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].widget.options[1]` | option 4, at the edge -- The edge points are not in an open disc, so $f = 4$ is never reached. | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].widget.options[2]` | option 0, at the origin -- That is the smallest value, and it is reached. The question asks for the largest. | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].widget.options[3]` | option 2, halfway out -- You picked a point halfway out. Points further out score more. | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].hints[0].text` | Can you reach $f = 4$? | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].hints[1].text` | Only on the circle, which is not part of the region. | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].hints[2].text` | Any value below 4 can be beaten by a point slightly further out, so there is no largest. | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].feedback.generic` | Not quite right. Is there a point of the open disc with $f = 4$? | correct | sup f = 4 is not attained on the open disc. |
| `screens[7].explain.text` | Every point of the open disc has $f < 4$, and for any value below 4 a point further out does better. So the... | correct | sup f = 4 is not attained on the open disc. |
| `screens[8].prose` | To find the absolute extremes of a continuous $f$ on a closed, bounded region, take four steps. Find the st... | imprecise | F15. Candidate list needs f differentiable (or the points where it is not); "four steps" are listed as three sentences. |
| `screens[8].widget.options[0]` | option Interior stationary points, stationary points along each edge, and the three corners [key] | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].widget.options[1]` | option Interior stationary points only -- That misses the boundary, where the maximum often sits. | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].widget.options[2]` | option Interior stationary points and the corners -- You skipped the edges. An edge can hold the maximum away from... | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].widget.options[3]` | option Edge stationary points only -- That misses the interior, where the minimum of the disc example sat. | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].hints[0].text` | Interior, edges, corners. | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].hints[1].text` | Each part of the region can hold an extreme. | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].hints[2].text` | All three: interior, edges and corners. | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].feedback.generic` | Not quite right. Which parts of the region could hold an extreme? | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[8].explain.text` | An extreme is inside, where the gradient is zero, or on the boundary, at an edge optimum or a corner. We li... | correct | Stewart, Calculus (8th ed.) 14.7 method 9; candidates also include points where f is not differentiable. |
| `screens[9].prose` | On the edge of the disc, use Lagrange from lesson 11 instead of writing $f = 4 - 2x$. The constraint is $g ... | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].widget.answer` | key ['grads', 'match', 'cases', 'lam', 'pts', 'vals'] | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].widget.lines[0]` | step $\nabla f = (2x - 2,\ 2y)$ and $\nabla g = (2x,\ 2y)$ | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].widget.lines[1]` | step $2x - 2 = 2\lambda x$ and $2y = 2\lambda y$, matching components of $\nabla f = \lambda\nabla g$ | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].widget.lines[2]` | step From the second, $y = 0$ or $\lambda = 1$ | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].widget.lines[3]` | step $\lambda = 1$ gives $2x - 2 = 2x$, which is impossible, so $y = 0$ | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].widget.lines[4]` | step On the edge $y = 0$ gives $x = \pm 2$: the points $(2, 0)$ and $(-2, 0)$ | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].widget.lines[5]` | step $f(2, 0) = 0$ and $f(-2, 0) = 8$, so the edge extremes are 0 and 8 | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].hints[0].text` | Gradients, then the matching equations. | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].hints[1].text` | The cases come before eliminating one of them. | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].hints[2].text` | Gradients, match, cases, rule out, points, values. | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].feedback.generic` | Not quite right. Write the gradients first. | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].feedback.byKey.pts` | The points need $y = 0$ first, which comes from ruling out the other case. | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].feedback.byKey.vals` | The values come last, once the points are known. | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[9].explain.text` | The Lagrange conditions find the same edge points as the substitution $f = 4 - 2x$. The method works on any... | correct | 2y = 2 lam y gives y = 0 or lam = 1; lam = 1 contradicts 2x - 2 = 2x. |
| `screens[10].prose` | Three uncorrelated assets (volatilities 20%, 30%, 40%; returns 5%, 8%, 11%). The optimum for a 10% target i... | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].widget.answer` | key 28.48 | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].widget.wrong[0]` | slip free: 27.79 | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].widget.wrong[1]` | slip half: 25 | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].widget.wrong[2]` | slip decimal: 0.2848 | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].widget.accept` | $\sqrt{0.0811} \approx 28.48\%$, with $w = (0, \tfrac13, \tfrac23)$. | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].hints[0].text` | Two equations: $w_2 + w_3 = 1$ and $0.08w_2 + 0.11w_3 = 0.10$. | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].hints[1].text` | Subtract: $0.08 + 0.03w_3 = 0.10$, so $w_3 = \tfrac23$ and $w_2 = \tfrac13$. | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].hints[2].text` | Variance: $0.09 \times \tfrac19 + 0.16 \times \tfrac49 = 0.0811$. The square root is 0.2848. | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].feedback.generic` | Not quite right. Put $w_1 = 0$, then solve for $w_2$ and $w_3$. | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].feedback.byKey.free` | 27.79% is the unconstrained answer, with a short position that this fund cannot hold. | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].feedback.byKey.half` | 25% is the volatility of $(0, 0.5, 0.5)$, which earns only 9.5%. The target is 10%. | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].feedback.byKey.decimal` | 0.2848 is 28.48% written as a decimal. The field asks for the number of per cent, so type 28.48 without a %... | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `screens[10].explain.text` | With $w_1 = 0$: $w_3 = \tfrac23$, $w_2 = \tfrac13$, variance $0.0811$, volatility 28.48%. The optimum moved... | correct | Free optimum at 10% is (-1/12, 1/2, 7/12), vol 27.79%; long-only feasible set is the segment (a, 1/3 - 2a, 2/3 + a), 0 <= a <= 1/6, variance increasing in a (script), so the optimum is (0, 1/3, 2/3), vol 28.48%. |
| `summary.ideas[0]` | A continuous function on a closed, bounded region has an absolute maximum and minimum. Open regions need not. | correct | Stewart, Calculus (8th ed.) 14.7. |
| `summary.ideas[1]` | Check three kinds of candidate: interior stationary points, extremes along the boundary (by a parameter or ... | correct | Stewart, Calculus (8th ed.) 14.7. |
| `summary.ideas[2]` | Extremes can be inside, on an edge, or at a corner. With position limits the optimum sits on the boundary w... | correct | Stewart, Calculus (8th ed.) 14.7. |
| `summary.formula.name` | Absolute extremes | correct | Stewart, Calculus (8th ed.) 14.7. |
| `summary.formula.tex` | \max / \min \text{ of } f \text{ over } \{\text{interior stationary points}\} \cup \{\text{boundary candida... | correct | Stewart, Calculus (8th ed.) 14.7. |
| `summary.formula.note` | The boundary candidates include the corners. | correct | Stewart, Calculus (8th ed.) 14.7. |
| `summary.trap` | The interior stationary point is not always the maximum, and edge stationary points are not enough: check t... | correct | Stewart, Calculus (8th ed.) 14.7. |
| `quiz[0].prose` | Let $f = x + y$ on the closed disc $x^2 + y^2 \le 2$. It has no interior stationary point. | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].widget.answer` | key 2 | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].widget.wrong[0]` | slip sqrt: 1.4142 | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].widget.wrong[1]` | slip zero: 0 | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].widget.accept` | 2, at $(1, 1)$. | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].feedback.generic` | Not quite right. Maximise on the circle $x^2 + y^2 = 2$. | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].feedback.byKey.sqrt` | $\sqrt2$ is the radius. At $(1, 1)$, $f = 1 + 1 = 2$. | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].feedback.byKey.zero` | 0 is the value at the centre, which is not a stationary point. | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[0].explain.text` | $\nabla f = (1, 1)$ is never zero, so the maximum is on the edge. $1 = 2\lambda x$ and $1 = 2\lambda y$ giv... | correct | Max of x + y on x^2 + y^2 = 2 is 2 at (1,1) (Cauchy-Schwarz). |
| `quiz[1].prose` | Let $f = x^2 + y^2$ on the square $1 \le x, y \le 2$. | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].widget.answer` | key 2 | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].widget.wrong[0]` | slip zero: 0 | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].widget.wrong[1]` | slip eight: 8 | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].widget.accept` | 2, at the corner $(1, 1)$. | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].feedback.generic` | Not quite right. The stationary point is outside the region. | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].feedback.byKey.zero` | 0 is $f(0, 0)$, outside the square. | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].feedback.byKey.eight` | 8 is the maximum, at $(2, 2)$. | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[1].explain.text` | $\nabla f = \mathbf{0}$ only at the origin, outside the square. So extremes are on the boundary, and the sm... | correct | Minimum at the nearest corner (1,1), f = 2. |
| `quiz[2].prose` | Let $f = xy$ on the square $0 \le x, y \le 2$. Its only stationary point is $(0, 0)$, where $f = 0$. | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].widget.answer` | key 4 | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].widget.wrong[0]` | slip zero: 0 | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].widget.wrong[1]` | slip two: 2 | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].widget.accept` | 4, at the corner $(2, 2)$. | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].feedback.generic` | Not quite right. Compare the corners. | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].feedback.byKey.zero` | The stationary point $(0, 0)$ is a saddle, not the maximum. | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].feedback.byKey.two` | 2 is at $(1, 2)$ on an edge. The corner $(2, 2)$ scores more. | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[2].explain.text` | The corners give 0, 0, 0 and 4. On each edge the product is a straight line, so extremes are at the ends. T... | correct | xy on [0,2]^2: max 4 at (2,2). |
| `quiz[3].prose` | Let $f = x + y$ on the open triangle $x > 0$, $y > 0$, $x + y < 1$. | correct | sup 1 not attained on the open triangle. |
| `quiz[3].widget.options[0]` | option No: $f$ gets close to 1 but never reaches it [key] | correct | sup 1 not attained on the open triangle. |
| `quiz[3].widget.options[1]` | option Yes, 1, on the edge $x + y = 1$ -- Points on that edge are not in the open triangle. | correct | sup 1 not attained on the open triangle. |
| `quiz[3].widget.options[2]` | option Yes, 0, at the corner $(0, 0)$ -- That is the infimum, and the corner is excluded. It is also the smallest ... | imprecise | F16. 0 is the infimum and is not attained, so it is not "the smallest value". |
| `quiz[3].widget.options[3]` | option Yes, $\tfrac12$ at $(\tfrac14, \tfrac14)$ -- A point further out does better, so $\tfrac12$ is not the larg... | correct | sup 1 not attained on the open triangle. |
| `quiz[3].feedback.generic` | Not quite right. Is the edge $x + y = 1$ in the region? | correct | sup 1 not attained on the open triangle. |
| `quiz[3].explain.text` | Every point has $f < 1$, and we can get as close to 1 as we like. The region is not closed, so the extreme ... | correct | sup 1 not attained on the open triangle. |

## review-4

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose (r-rect-linear)` | Over the rectangle $1 \le x \le 2$, $0 \le y \le 3$: | correct | Inner 6x + 4.5, outer 13.5; slip 7.5 (sympy). |
| `items[0].widget.answer (r-rect-linear)` | key 13.5 | correct | Inner 6x + 4.5, outer 13.5; slip 7.5 (sympy). |
| `items[0].widget.wrong[0] (r-rect-linear)` | slip dropped: 7.5 | correct | Inner 6x + 4.5, outer 13.5; slip 7.5 (sympy). |
| `items[0].widget.accept (r-rect-linear)` | 13.5 exactly: inner $6x + 4.5$, outer $9 + 4.5$. | correct | Inner 6x + 4.5, outer 13.5; slip 7.5 (sympy). |
| `items[0].feedback.generic (r-rect-linear)` | Not quite right. In the inner $dy$ integral, $2x$ is a constant across a length of 3. | correct | Inner 6x + 4.5, outer 13.5; slip 7.5 (sympy). |
| `items[0].feedback.byKey.dropped (r-rect-linear)` | You integrated $2x$ in $dy$ as $2x$. A constant across $y$ from 0 to 3 gives $3 \cdot 2x = 6x$. | correct | Inner 6x + 4.5, outer 13.5; slip 7.5 (sympy). |
| `items[0].explain.text (r-rect-linear)` | With $x$ fixed, $\int_0^3 (2x + y)\,dy = 6x + \tfrac{9}{2}$. Then $\int_1^2 (6x + 4.5)\,dx = 3(4 - 1) + 4.5... | correct | Inner 6x + 4.5, outer 13.5; slip 7.5 (sympy). |
| `items[1].prose (r-exp-product)` | Consider $\displaystyle\int_0^1\!\int_0^1 e^{x + y}\,dx\,dy$. | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].widget.answer (r-exp-product)` | key 2.9525 | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].widget.wrong[0] (r-exp-product)` | slip corners: 6.3891 | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].widget.wrong[1] (r-exp-product)` | slip one: 1.7183 | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].widget.accept (r-exp-product)` | $(e - 1)^2 \approx 2.9525$. | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].feedback.generic (r-exp-product)` | Not quite right. Write $e^{x+y} = e^x e^y$ and split it into two single integrals. | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].feedback.byKey.corners (r-exp-product)` | You evaluated $e^{x+y}$ at the corners (1, 1) and (0, 0). Integrate in one variable at a time. | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].feedback.byKey.one (r-exp-product)` | That is one of the two factors. The other, $\int_0^1 e^y\,dy$, is also $e - 1$. | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[1].explain.text (r-exp-product)` | $e^{x+y} = e^x e^y$ is a product of a function of $x$ and a function of $y$. So the integral is $\left(\int... | correct | (e - 1)^2 = 2.9525; slips e^2 - 1, e - 1. |
| `items[2].prose (r-swap-limits)` | $R$ lies between $y = x^2$ (below) and $y = 2x$ (above), for $0 \le x \le 2$. | correct | Curves meet at (0,0), (2,4); y/2 <= x <= sqrt y; area 4/3 both ways (sympy). |
| `items[2].widget.options[0] (r-swap-limits)` | option $\displaystyle\int_0^4\!\int_{y/2}^{\sqrt{y}} f\,dx\,dy$ [key] | correct | Curves meet at (0,0), (2,4); y/2 <= x <= sqrt y; area 4/3 both ways (sympy). |
| `items[2].widget.options[1] (r-swap-limits)` | option $\displaystyle\int_0^2\!\int_{x^2}^{2x} f\,dx\,dy$ -- You swapped $dy\,dx$ but kept the old limits. Inner $... | correct | Curves meet at (0,0), (2,4); y/2 <= x <= sqrt y; area 4/3 both ways (sympy). |
| `items[2].widget.options[2] (r-swap-limits)` | option $\displaystyle\int_0^4\!\int_{\sqrt{y}}^{y/2} f\,dx\,dy$ -- Left and right are swapped. At height $y$ the l... | correct | Curves meet at (0,0), (2,4); y/2 <= x <= sqrt y; area 4/3 both ways (sympy). |
| `items[2].widget.options[3] (r-swap-limits)` | option $\displaystyle\int_0^2\!\int_{y/2}^{\sqrt{y}} f\,dx\,dy$ -- $y$ runs up to 4, where the curves meet at (2, ... | correct | Curves meet at (0,0), (2,4); y/2 <= x <= sqrt y; area 4/3 both ways (sympy). |
| `items[2].feedback.generic (r-swap-limits)` | Not quite right. Rewrite both curves as $x$ in terms of $y$ and find where they meet. | correct | Curves meet at (0,0), (2,4); y/2 <= x <= sqrt y; area 4/3 both ways (sympy). |
| `items[2].explain.text (r-swap-limits)` | The curves meet at (0, 0) and (2, 4), so $y$ runs from 0 to 4. At height $y$, the line gives $x = \tfrac{y}... | correct | Curves meet at (0,0), (2,4); y/2 <= x <= sqrt y; area 4/3 both ways (sympy). |
| `items[3].prose (r-fill-product)` | An order's fill is the product $XY$ of two independent fractions, each uniform on $[0, 1]$. So $(X, Y)$ is ... | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].widget.answer (r-fill-product)` | key 0.8466 | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].widget.wrong[0] (r-fill-product)` | slip half: 0.5 | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].widget.wrong[1] (r-fill-product)` | slip curve-only: 0.3466 | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].widget.wrong[2] (r-fill-product)` | slip complement: 0.1534 | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].widget.accept (r-fill-product)` | $\tfrac{1}{2} + \tfrac{1}{2}\ln 2 \approx 0.8466$. | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].feedback.generic (r-fill-product)` | Not quite right. Split at $x = \tfrac{1}{2}$: left of it every $y$ works; right of it $y \le \tfrac{1}{2x}$. | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].feedback.byKey.half (r-fill-product)` | The curve $xy = \tfrac{1}{2}$ does not cut the square in half. It bends towards the top right corner. | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].feedback.byKey.curve-only (r-fill-product)` | That is only the part with $x > \tfrac{1}{2}$. For $x \le \tfrac{1}{2}$ every $y$ works, adding $\tfrac{1}{... | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].feedback.byKey.complement (r-fill-product)` | That is $P(XY > 0.5)$, the region above the curve. | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[3].explain.text (r-fill-product)` | For $x \le \tfrac{1}{2}$, $xy \le \tfrac{1}{2}$ for every $y$: area $\tfrac{1}{2}$. For $x > \tfrac{1}{2}$ ... | correct | 1/2 + (1/2) ln 2 = 0.8466; Monte Carlo (script). |
| `items[4].prose (r-polar-r)` | $D$ is the disc $x^2 + y^2 \le 4$. | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].widget.answer (r-polar-r)` | key 16.7552 | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].widget.wrong[0] (r-polar-r)` | slip no-r: 12.5664 | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].widget.wrong[1] (r-polar-r)` | slip no-theta: 2.6667 | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].widget.accept (r-polar-r)` | $\tfrac{16\pi}{3} \approx 16.7552$. | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].feedback.generic (r-polar-r)` | Not quite right. The integrand is $r$, and $dA = r\,dr\,d\theta$. | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].feedback.byKey.no-r (r-polar-r)` | You integrated $r$ without the $r$ from $dA$. Together they make $r^2$. | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].feedback.byKey.no-theta (r-polar-r)` | That is the inner integral, $\tfrac{8}{3}$. Multiply by $2\pi$. | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[4].explain.text (r-polar-r)` | In polar, $\sqrt{x^2 + y^2} = r$ and $dA = r\,dr\,d\theta$, so the integrand is $r^2$. The inner integral i... | correct | 2pi(8/3) = 16pi/3; slips 4pi, 8/3. |
| `items[5].prose (r-quarter-xy)` | $Q$ is the quarter disc $x^2 + y^2 \le 4$ with $x \ge 0$ and $y \ge 0$. | correct | 4 x 1/2 = 2 (Cartesian sympy check); slip 4/3. |
| `items[5].widget.answer (r-quarter-xy)` | key 2 | correct | 4 x 1/2 = 2 (Cartesian sympy check); slip 4/3. |
| `items[5].widget.wrong[0] (r-quarter-xy)` | slip no-r: 1.3333 | correct | 4 x 1/2 = 2 (Cartesian sympy check); slip 4/3. |
| `items[5].widget.accept (r-quarter-xy)` | 2 exactly: $\int_0^2 r^3\,dr \cdot \int_0^{\pi/2}\cos\theta\sin\theta\,d\theta = 4 \cdot \tfrac{1}{2}$. | correct | 4 x 1/2 = 2 (Cartesian sympy check); slip 4/3. |
| `items[5].feedback.generic (r-quarter-xy)` | Not quite right. Write $xy = r^2\cos\theta\sin\theta$ and include the $r$ from $dA$. | correct | 4 x 1/2 = 2 (Cartesian sympy check); slip 4/3. |
| `items[5].feedback.byKey.no-r (r-quarter-xy)` | You left out the $r$ of $dA$: the $r$ integrand is $r^3$, not $r^2$. | correct | 4 x 1/2 = 2 (Cartesian sympy check); slip 4/3. |
| `items[5].explain.text (r-quarter-xy)` | The integrand is $r^2\cos\theta\sin\theta \cdot r$, a product, so it splits. $\int_0^2 r^3\,dr = 4$ and $\i... | correct | 4 x 1/2 = 2 (Cartesian sympy check); slip 4/3. |
| `items[6].prose (r-normal-const)` | We showed $\int_{-\infty}^{\infty} e^{-u^2}\,du = \sqrt{\pi}$. | correct | sqrt(2pi). |
| `items[6].widget.answer (r-normal-const)` | key 2.5066 | correct | sqrt(2pi). |
| `items[6].widget.wrong[0] (r-normal-const)` | slip no-dx: 1.7725 | correct | sqrt(2pi). |
| `items[6].widget.wrong[1] (r-normal-const)` | slip no-root: 6.2832 | correct | sqrt(2pi). |
| `items[6].widget.accept (r-normal-const)` | $\sqrt{2\pi} \approx 2.5066$. | correct | sqrt(2pi). |
| `items[6].feedback.generic (r-normal-const)` | Not quite right. Substitute $x = \sqrt{2}\,u$ and change $dx$ too. | correct | sqrt(2pi). |
| `items[6].feedback.byKey.no-dx (r-normal-const)` | You changed the integrand but not $dx$: $dx = \sqrt{2}\,du$. | correct | sqrt(2pi). |
| `items[6].feedback.byKey.no-root (r-normal-const)` | That is $2\pi$; the integral is its square root. | correct | sqrt(2pi). |
| `items[6].explain.text (r-normal-const)` | With $x = \sqrt{2}\,u$, $\tfrac{x^2}{2} = u^2$ and $dx = \sqrt{2}\,du$. So the integral is $\sqrt{2}\sqrt{\... | correct | sqrt(2pi). |
| `items[7].prose (r-shift)` | Shift the bell curve 3 units to the right. | correct | Translation invariance of the integral over the line. |
| `items[7].widget.options[0] (r-shift)` | option $\sqrt{\pi}$ [key] | correct | Translation invariance of the integral over the line. |
| `items[7].widget.options[1] (r-shift)` | option $\sqrt{\pi} - 3$ -- Sliding a curve sideways does not change its area. The substitution $u = x - 3$ has $du... | correct | Translation invariance of the integral over the line. |
| `items[7].widget.options[2] (r-shift)` | option $3\sqrt{\pi}$ -- A shift is not a stretch. Only a change of width changes the area. | correct | Translation invariance of the integral over the line. |
| `items[7].widget.options[3] (r-shift)` | option $e^{-9}\sqrt{\pi}$ -- You evaluated the shift at $x = 0$. Over the whole line the shift has no effect. | correct | Translation invariance of the integral over the line. |
| `items[7].feedback.generic (r-shift)` | Not quite right. Substitute $u = x - 3$. | correct | Translation invariance of the integral over the line. |
| `items[7].explain.text (r-shift)` | With $u = x - 3$, $du = dx$ and the limits stay $\pm\infty$. So the area is still $\sqrt{\pi}$. This is why... | correct | Translation invariance of the integral over the line. |
| `items[8].prose (r-two-bells)` | Over the whole plane, consider $\displaystyle\iint e^{-x^2 - 4y^2}\,dA$. | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].widget.answer (r-two-bells)` | key 1.5708 | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].widget.wrong[0] (r-two-bells)` | slip ignored-4: 3.1416 | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].widget.wrong[1] (r-two-bells)` | slip quarter: 0.7854 | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].widget.accept (r-two-bells)` | $\sqrt{\pi} \cdot \tfrac{\sqrt{\pi}}{2} = \tfrac{\pi}{2} \approx 1.5708$. | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].feedback.generic (r-two-bells)` | Not quite right. Split it as $\int e^{-x^2}\,dx \times \int e^{-4y^2}\,dy$. | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].feedback.byKey.ignored-4 (r-two-bells)` | You treated it as $e^{-(x^2+y^2)}$. The $4y^2$ narrows the bell in $y$ and halves that factor. | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].feedback.byKey.quarter (r-two-bells)` | You divided by 4. With $u = 2y$, $dy = \tfrac{du}{2}$, so the factor is $\tfrac{1}{2}$. | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |
| `items[8].explain.text (r-two-bells)` | $e^{-x^2 - 4y^2} = e^{-x^2}e^{-4y^2}$, so it splits. $\int e^{-x^2}\,dx = \sqrt{\pi}$ and, with $u = 2y$, $... | correct | sqrt(pi) x sqrt(pi)/2 = pi/2; slips pi, pi/4. |

## review-5

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose (r-jacobian)` | A map is $x = u + 2v$, $y = 3u - v$. | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].widget.answer (r-jacobian)` | key 7 | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].widget.wrong[0] (r-jacobian)` | slip plus: 5 | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].widget.wrong[1] (r-jacobian)` | slip signed: -7 | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].widget.accept (r-jacobian)` | $/1 \cdot (-1) - 2 \cdot 3/ = 7$. | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].feedback.generic (r-jacobian)` | Not quite right. Compute $x_u y_v - x_v y_u$ with $x_u = 1$, $x_v = 2$, $y_u = 3$, $y_v = -1$. | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].feedback.byKey.plus (r-jacobian)` | You added the products. The pattern is a difference: $-1 - 6$. | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].feedback.byKey.signed (r-jacobian)` | You left the sign on. An area factor is the absolute value. | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[0].explain.text (r-jacobian)` | $x_u y_v = 1 \cdot (-1) = -1$ and $x_v y_u = 2 \cdot 3 = 6$. The difference is $-7$, and the area factor is... | correct | |1(-1) - 2(3)| = 7; slip -1 + 6 = 5. |
| `items[1].prose (r-box-sum)` | Over the box $[0, 1] \times [0, 1] \times [0, 2]$, consider $f = x + y + z$. | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].widget.answer (r-box-sum)` | key 4 | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].widget.wrong[0] (r-box-sum)` | slip vol: 2 | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].widget.wrong[1] (r-box-sum)` | slip prod: 0.5 | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].widget.accept (r-box-sum)` | 4: the box has volume 2 and the mean of $f$ is 2. | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].feedback.generic (r-box-sum)` | Not quite right. A sum does not split into a product. Integrate each term over the box. | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].feedback.byKey.vol (r-box-sum)` | 2 is the box's volume. The integrand is not 1. | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].feedback.byKey.prod (r-box-sum)` | You multiplied the three single integrals, which works for a product integrand. $x + y + z$ is a sum. | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[1].explain.text (r-box-sum)` | $\iiint x\,dV = \tfrac12 \cdot 1 \cdot 2 = 1$, the same for $y$, and $\iiint z\,dV = 1 \cdot 1 \cdot 2 = 2$... | correct | 1 + 1 + 2 = 4 (sympy); slip 1/2 x 1/2 x 2. |
| `items[2].prose (r-two-constraints-var)` | Three uncorrelated assets have volatilities 10%, 20% and 20%. The only constraint is that the weights sum t... | correct | 1/150 = 0.00667. Equal weights give (0.01+0.04+0.04)/9 = 0.0100. |
| `items[2].widget.answer (r-two-constraints-var)` | key 0.00667 | correct | 1/150 = 0.00667. Equal weights give (0.01+0.04+0.04)/9 = 0.0100. |
| `items[2].widget.wrong[0] (r-two-constraints-var)` | slip single: 0.01 | correct | 1/150 = 0.00667. Equal weights give (0.01+0.04+0.04)/9 = 0.0100. |
| `items[2].widget.wrong[1] (r-two-constraints-var)` | slip equal: 0.0189 | wrong | F3. Equal weights give (0.01 + 0.04 + 0.04)/9 = 0.0100, not 0.0189. |
| `items[2].widget.accept (r-two-constraints-var)` | $\tfrac{1}{100 + 25 + 25} = \tfrac{1}{150} = 0.00667$. | correct | 1/150 = 0.00667. Equal weights give (0.01+0.04+0.04)/9 = 0.0100. |
| `items[2].feedback.generic (r-two-constraints-var)` | Not quite right. The variance is $\tfrac{1}{\sum 1/\sigma_i^2}$ with $\tfrac{1}{\sigma^2} = 100, 25, 25$. | correct | 1/150 = 0.00667. Equal weights give (0.01+0.04+0.04)/9 = 0.0100. |
| `items[2].feedback.byKey.single (r-two-constraints-var)` | 0.01 is the variance of the calmest asset alone. Mixing in the others does better. | correct | 1/150 = 0.00667. Equal weights give (0.01+0.04+0.04)/9 = 0.0100. |
| `items[2].feedback.byKey.equal (r-two-constraints-var)` | 0.0189 is the variance of equal weights. Inverse-variance weights do better. | wrong | F3. Equal weights give (0.01 + 0.04 + 0.04)/9 = 0.0100, not 0.0189. |
| `items[2].explain.text (r-two-constraints-var)` | $\sum \tfrac{1}{\sigma_i^2} = 100 + 25 + 25 = 150$, so the variance is $\tfrac{1}{150} = 0.00667$. The weig... | correct | 1/150 = 0.00667. Equal weights give (0.01+0.04+0.04)/9 = 0.0100. |
| `items[3].prose (r-circle-max)` | Let $f = xy$ on the closed disc $x^2 + y^2 \le 2$. Its only stationary point is $(0, 0)$, a saddle with $f ... | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].widget.answer (r-circle-max)` | key 1 | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].widget.wrong[0] (r-circle-max)` | slip zero: 0 | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].widget.wrong[1] (r-circle-max)` | slip two: 2 | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].widget.accept (r-circle-max)` | 1, at $(1, 1)$ and $(-1, -1)$. | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].feedback.generic (r-circle-max)` | Not quite right. Compare the interior value 0 with the edge values. | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].feedback.byKey.zero (r-circle-max)` | You reported the stationary point. It is a saddle, so the edge does better. | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].feedback.byKey.two (r-circle-max)` | 2 is $x^2 + y^2$, the constraint, not $xy$. | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[3].explain.text (r-circle-max)` | On the edge, $y = x$ gives $2x^2 = 2$, so $(1, 1)$ with $f = 1$; $y = -x$ gives $f = -1$. Compared with 0 i... | correct | xy on x^2+y^2 = 2: max 1 at (1,1), (-1,-1). |
| `items[4].prose (r-diamond-product)` | Use $u = x + y$, $v = x - y$, so $x = \tfrac{u+v}{2}$, $y = \tfrac{u-v}{2}$ and $/J/ = \tfrac12$, over the ... | correct | (1/2)(2/3)(2/3) = 2/9; factor 2 gives 8/9 = 0.8889. |
| `items[4].widget.answer (r-diamond-product)` | key 0.2222 | correct | (1/2)(2/3)(2/3) = 2/9; factor 2 gives 8/9 = 0.8889. |
| `items[4].widget.wrong[0] (r-diamond-product)` | slip nohalf: 0.4444 | correct | (1/2)(2/3)(2/3) = 2/9; factor 2 gives 8/9 = 0.8889. |
| `items[4].widget.wrong[1] (r-diamond-product)` | slip inverse: 1.7778 | wrong | F4. Multiplying by 2 in place of 1/2 gives (4/9)(2) = 0.8889, not 1.7778. |
| `items[4].widget.accept (r-diamond-product)` | $\tfrac12 \cdot \tfrac23 \cdot \tfrac23 = \tfrac29$. | correct | (1/2)(2/3)(2/3) = 2/9; factor 2 gives 8/9 = 0.8889. |
| `items[4].feedback.generic (r-diamond-product)` | Not quite right. The integrand is $u^2v^2$, the region is the square, and $dA = \tfrac12\,du\,dv$. | correct | (1/2)(2/3)(2/3) = 2/9; factor 2 gives 8/9 = 0.8889. |
| `items[4].feedback.byKey.nohalf (r-diamond-product)` | You left out $/J/ = \tfrac12$. | correct | (1/2)(2/3)(2/3) = 2/9; factor 2 gives 8/9 = 0.8889. |
| `items[4].feedback.byKey.inverse (r-diamond-product)` | You multiplied by 2, the factor for the reverse map. | wrong | F4. Multiplying by 2 in place of 1/2 gives (4/9)(2) = 0.8889, not 1.7778. |
| `items[4].explain.text (r-diamond-product)` | In $u, v$ the integrand is $u^2v^2$ over $-1 \le u, v \le 1$. It splits: $\tfrac23 \cdot \tfrac23 = \tfrac4... | correct | (1/2)(2/3)(2/3) = 2/9; factor 2 gives 8/9 = 0.8889. |
| `items[5].prose (r-ball-distance)` | A point is chosen with density 1 inside the unit ball. Its distance from the centre is $\rho$. | imprecise | F19. A probability density on the unit ball is 3/(4pi); "density 1" is not a probability density. |
| `items[5].widget.answer (r-ball-distance)` | key 3.1416 | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[5].widget.wrong[0] (r-ball-distance)` | slip vol: 4.1888 | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[5].widget.wrong[1] (r-ball-distance)` | slip norho: 6.2832 | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[5].widget.accept (r-ball-distance)` | $\pi$: $4\pi\int_0^1 \rho^3\,d\rho = \pi$. | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[5].feedback.generic (r-ball-distance)` | Not quite right. The integrand is $\rho$ and the volume element adds $\rho^2\sin\phi$. | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[5].feedback.byKey.vol (r-ball-distance)` | $\tfrac43\pi$ is the volume. The integrand $\rho$ weights the outer shells. | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[5].feedback.byKey.norho (r-ball-distance)` | You dropped the factor $\rho^2$ of the volume element, so $\int_0^1 \rho\,d\rho = \tfrac12$. Then $\tfrac12... | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[5].explain.text (r-ball-distance)` | $\rho \cdot \rho^2 = \rho^3$ integrates to $\tfrac14$. Times 2 for $\phi$ and $2\pi$ for $\theta$ gives $\p... | correct | 4pi int rho^3 = pi; mean distance 3/4. A uniform density on the ball is 3/(4pi), not 1. |
| `items[6].prose (r-two-constraints)` | Minimise $x^2 + y^2 + z^2$ subject to $x + y = 3$ and $y + z = 3$. | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].widget.answer (r-two-constraints)` | key 6 | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].widget.wrong[0] (r-two-constraints)` | slip one: 4.5 | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].widget.wrong[1] (r-two-constraints)` | slip eighteen: 18 | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].widget.accept (r-two-constraints)` | 6, at $(1, 2, 1)$. | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].feedback.generic (r-two-constraints)` | Not quite right. Five unknowns, five equations: use both constraints. | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].feedback.byKey.one (r-two-constraints)` | 4.5 is the minimum on $x + y = 3$ alone, at $(1.5, 1.5, 0)$. That point breaks the second constraint. | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].feedback.byKey.eighteen (r-two-constraints)` | 18 is $x^2 + y^2 + z^2$ at $(3, 0, 3)$, a feasible point but not the closest. | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[6].explain.text (r-two-constraints)` | From $2x = \lambda$, $2y = \lambda + \mu$, $2z = \mu$: the constraints give $x + y = \tfrac{2\lambda + \mu}... | correct | lam = mu = 2, point (1,2,1), f = 6 (sympy). |
| `items[7].prose (r-long-only)` | Three uncorrelated assets (20%, 30%, 40%; returns 5%, 8%, 11%). The unconstrained optimum for a 10% target ... | correct | As l20 s10; rescaled weights (0, 0.462, 0.538) earn 9.6%. |
| `items[7].widget.options[0] (r-long-only)` | option $(0,\ \tfrac13,\ \tfrac23)$ [key] | correct | As l20 s10; rescaled weights (0, 0.462, 0.538) earn 9.6%. |
| `items[7].widget.options[1] (r-long-only)` | option $(-0.083,\ 0.5,\ 0.583)$ -- You kept the short position. A long-only fund cannot hold it. | correct | As l20 s10; rescaled weights (0, 0.462, 0.538) earn 9.6%. |
| `items[7].widget.options[2] (r-long-only)` | option $(0,\ 0.462,\ 0.538)$ -- You set the short to zero and rescaled the rest to sum to 1. That portfolio earns ... | correct | As l20 s10; rescaled weights (0, 0.462, 0.538) earn 9.6%. |
| `items[7].widget.options[3] (r-long-only)` | option $(0,\ 0.5,\ 0.5)$ -- You split evenly between the two. That earns 9.5%, below the 10% target. | correct | As l20 s10; rescaled weights (0, 0.462, 0.538) earn 9.6%. |
| `items[7].feedback.generic (r-long-only)` | Not quite right. Put $w_1 = 0$, then solve the budget and target for the other two. | correct | As l20 s10; rescaled weights (0, 0.462, 0.538) earn 9.6%. |
| `items[7].explain.text (r-long-only)` | With $w_1 = 0$: $w_2 + w_3 = 1$ and $0.08w_2 + 0.11w_3 = 0.10$ give $w_3 = \tfrac23$. Clipping and rescalin... | correct | As l20 s10; rescaled weights (0, 0.462, 0.538) earn 9.6%. |

## homework-4

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose (h-inner-variable)` | The inner limits may depend on the outer variable. | correct | x^2 + x^2/2 (sympy). |
| `items[0].widget.answer (h-inner-variable)` | key \frac{3x^2}{2} | correct | x^2 + x^2/2 (sympy). |
| `items[0].widget.wrong[0] (h-inner-variable)` | slip dropped: x+\frac{x^2}{2} | correct | x^2 + x^2/2 (sympy). |
| `items[0].widget.wrong[1] (h-inner-variable)` | slip y-only: \frac{x^2}{2} | correct | x^2 + x^2/2 (sympy). |
| `items[0].feedback.generic (h-inner-variable)` | Not quite right. Hold $x$ fixed, integrate in $y$, and substitute $y = x$. | correct | x^2 + x^2/2 (sympy). |
| `items[0].feedback.byKey.dropped (h-inner-variable)` | You integrated the constant $x$ as $x$. Across $y$ from 0 to $x$ it gives $x \cdot x = x^2$. | correct | x^2 + x^2/2 (sympy). |
| `items[0].feedback.byKey.y-only (h-inner-variable)` | You integrated $y$ but dropped the $x$ term. It contributes $x \cdot x = x^2$. | correct | x^2 + x^2/2 (sympy). |
| `items[0].explain.text (h-inner-variable)` | With $x$ fixed, $\int_0^x x\,dy = x^2$ and $\int_0^x y\,dy = \tfrac{x^2}{2}$. The total is $\tfrac{3x^2}{2}... | correct | x^2 + x^2/2 (sympy). |
| `items[1].prose (h-triangle-xy)` | $T$ is the triangle $0 \le y \le x \le 2$. | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].widget.answer (h-triangle-xy)` | key 2 | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].widget.wrong[0] (h-triangle-xy)` | slip square: 4 | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].widget.wrong[1] (h-triangle-xy)` | slip no-x: 1.3333 | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].widget.accept (h-triangle-xy)` | 2 exactly: $\int_0^2 \tfrac{x^3}{2}\,dx$. | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].feedback.generic (h-triangle-xy)` | Not quite right. At fixed $x$, $y$ runs from 0 to $x$. | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].feedback.byKey.square (h-triangle-xy)` | You integrated over the square $[0, 2]^2$. The triangle is half of it. | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].feedback.byKey.no-x (h-triangle-xy)` | You integrated $y$ from 0 to $x$ but dropped the factor $x$: the inner result is $x \cdot \tfrac{x^2}{2}$. | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[1].explain.text (h-triangle-xy)` | For fixed $x$, $\int_0^x xy\,dy = \tfrac{x^3}{2}$. Then $\int_0^2 \tfrac{x^3}{2}\,dx = \tfrac{16}{8} = 2$. ... | correct | int_0^2 x^3/2 dx = 2; slips 4, 4/3. |
| `items[2].prose (h-reverse-order)` | $\displaystyle\int_0^1\!\int_x^1 e^{y^2}\,dy\,dx$ cannot be done in this order: $e^{y^2}$ has no elementary... | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].widget.answer (h-reverse-order)` | key 0.8591 | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].widget.wrong[0] (h-reverse-order)` | slip no-half: 1.7183 | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].widget.wrong[1] (h-reverse-order)` | slip kept: 1.4627 | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].widget.accept (h-reverse-order)` | $\tfrac{e - 1}{2} \approx 0.8591$. | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].feedback.generic (h-reverse-order)` | Not quite right. Sketch the triangle $x \le y \le 1$: at height $y$, $x$ runs from 0 to $y$. | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].feedback.byKey.no-half (h-reverse-order)` | With $u = y^2$, $y\,dy = \tfrac{1}{2}\,du$. You dropped the $\tfrac{1}{2}$. | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].feedback.byKey.kept (h-reverse-order)` | That is $\int_0^1 e^{y^2}\,dy$, with the inner length taken as 1. At height $y$ the strip has length $y$. | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[2].explain.text (h-reverse-order)` | The region is the triangle $0 \le x \le y \le 1$. With $dx$ inside, $x$ runs from 0 to $y$, so the inner in... | correct | (e-1)/2 = 0.8591 (quadrature in the given order too); slip int_0^1 e^{y^2} dy = 1.4627. |
| `items[3].prose (h-spread-call)` | Stocks A and B close at prices $X$ and $Y$ (in £). A model makes $(X, Y)$ uniform on the triangle $100 \le ... | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].widget.answer (h-spread-call)` | key 0.4167 | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].widget.wrong[0] (h-spread-call)` | slip square: 0.2083 | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].widget.wrong[1] (h-spread-call)` | slip no-density: 20.8333 | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].widget.accept (h-spread-call)` | $\tfrac{1}{50} \cdot \tfrac{125}{6} = \tfrac{5}{12} \approx \text{£}0.4167$. | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].feedback.generic (h-spread-call)` | Not quite right. The payoff is positive only where $x - y > 5$; set up that piece of the triangle, with den... | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].feedback.byKey.square (h-spread-call)` | You used density $\tfrac{1}{100}$, from the square. The triangle has area 50, so the density is $\tfrac{1}{... | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].feedback.byKey.no-density (h-spread-call)` | That is $\iint (x - y - 5)^+\,dA$. An expectation also weights by the density, $\tfrac{1}{50}$. | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[3].explain.text (h-spread-call)` | The payoff is positive where $y < x - 5$, which needs $x > 105$. For such $x$, $\int_{100}^{x - 5} (x - y -... | correct | (1/50)(125/6) = 5/12; Monte Carlo on the triangle (script). |
| `items[4].prose (h-polar-moment)` | Over the whole plane, consider $\displaystyle\iint (x^2 + y^2)\,e^{-(x^2 + y^2)}\,dA$. | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].widget.answer (h-polar-moment)` | key 3.1416 | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].widget.wrong[0] (h-polar-moment)` | slip no-r: 2.7842 | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].widget.wrong[1] (h-polar-moment)` | slip no-theta: 0.5 | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].widget.accept (h-polar-moment)` | $\pi \approx 3.1416$. | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].feedback.generic (h-polar-moment)` | Not quite right. In polar the integrand is $r^2 e^{-r^2}$, times $r$ from $dA$; then let $u = r^2$. | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].feedback.byKey.no-r (h-polar-moment)` | You left out the $r$ of $dA$. With it the integrand is $r^3 e^{-r^2}$, which $u = r^2$ handles. | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].feedback.byKey.no-theta (h-polar-moment)` | That is the inner integral, $\tfrac{1}{2}$. Multiply by $2\pi$. | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[4].explain.text (h-polar-moment)` | In polar the integral is $\int_0^{2\pi}\!\int_0^\infty r^3 e^{-r^2}\,dr\,d\theta$. With $u = r^2$, $\int_0^... | correct | 2pi(1/2) = pi; slip 2pi sqrt(pi)/4 = 2.7842. |
| `items[5].prose (h-normal-const)` | A model uses the density $c\,e^{-(x - 1)^2/18}$. | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].widget.answer (h-normal-const)` | key 0.133 | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].widget.wrong[0] (h-normal-const)` | slip variance: 0.0443 | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].widget.wrong[1] (h-normal-const)` | slip standard: 0.3989 | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].widget.accept (h-normal-const)` | $\tfrac{1}{3\sqrt{2\pi}} \approx 0.1330$. | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].feedback.generic (h-normal-const)` | Not quite right. Match $\tfrac{(x-1)^2}{18}$ with $\tfrac{(x - \mu)^2}{2\sigma^2}$. | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].feedback.byKey.variance (h-normal-const)` | You divided by $\sigma^2 = 9$. The constant has $\sigma$, so divide by 3. | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].feedback.byKey.standard (h-normal-const)` | That is the standard normal constant, for $\sigma = 1$. Here $\sigma = 3$. | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[5].explain.text (h-normal-const)` | $2\sigma^2 = 18$ gives $\sigma = 3$; the shift $\mu = 1$ does not matter. The integral of $e^{-(x-1)^2/18}$... | correct | sigma = 3: 1/(3 sqrt(2pi)) = 0.1330. |
| `items[6].prose (h-normal-variance)` | Let $\varphi(x) = \tfrac{1}{\sqrt{2\pi}}e^{-x^2/2}$, the standard normal density. Show that $E[X^2] = \int ... | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].widget.answer (h-normal-variance)` | key ['v1', 'v2', 'v3', 'v4', 'v5'] | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].widget.lines[0] (h-normal-variance)` | step $\varphi'(x) = -x\,\varphi(x)$: the chain rule on $e^{-x^2/2}$ | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].widget.lines[1] (h-normal-variance)` | step So $x^2\varphi(x) = x \cdot \left(-\varphi'(x)\right)$: substitute for $x\varphi(x)$ | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].widget.lines[2] (h-normal-variance)` | step Parts with $u = x$, $v = -\varphi$: $\int x^2\varphi\,dx = \left[-x\varphi(x)\right]_{-\infty}^{\infty} + \... | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].widget.lines[3] (h-normal-variance)` | step The boundary term is 0, since $x\,e^{-x^2/2} \to 0$ as $x \to \pm\infty$ | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].widget.lines[4] (h-normal-variance)` | step $\int \varphi(x)\,dx = 1$, the normalisation, so $E[X^2] = 1$ | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].feedback.generic (h-normal-variance)` | Not quite right. Find $\varphi'$ first: the parts step needs it. | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].feedback.byKey.v3 (h-normal-variance)` | Parts needs $x\varphi$ written as $-\varphi'$ first, so the derivative lines come before it. | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].feedback.byKey.v5 (h-normal-variance)` | The normalisation is used last, after the boundary term has gone. | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[6].explain.text (h-normal-variance)` | Writing $x\varphi = -\varphi'$ sets up parts with $v = -\varphi$. The boundary term vanishes and what is le... | correct | Integration by parts with phi' = -x phi; quadrature gives 1. |
| `items[7].prompt (h-long-gaussian)` | Let $I_R = \int_{-R}^{R} e^{-x^2}\,dx$ and $I = \lim_{R \to \infty} I_R$. Write $S_R = [-R, R]^2$ and $D_\r... | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].model (h-long-gaussian)` | **(a)** The variable of integration is a dummy, so $I_R = \int_{-R}^{R} e^{-y^2}\,dy$ as well. Hence $$\beg... | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].rubric[0].text (h-long-gaussian)` | (a) Renames the dummy variable and writes $I_R^2$ as a double integral over the square. Cites the product r... | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].rubric[1].text (h-long-gaussian)` | (b) Converts to polar with $dA = r\,dr\,d\theta$ and evaluates the inner integral by $u = r^2$, reaching $\... | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].rubric[2].text (h-long-gaussian)` | (c) Justifies both inclusions and uses the positivity of the integrand to order the three integrals. | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].rubric[3].text (h-long-gaussian)` | (c) Takes $R \to \infty$ in both bounds and squeezes $I_R^2 \to \pi$. | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].rubric[4].text (h-long-gaussian)` | (c) Concludes $I = \sqrt{\pi}$, rejecting $-\sqrt{\pi}$ because $e^{-x^2} > 0$ makes $I > 0$. | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].rubric[5].text (h-long-gaussian)` | (d) Substitutes $x = \mu + \sigma\sqrt{2}\,u$ with $dx = \sigma\sqrt{2}\,du$ and shows the constant cancels... | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].rubric[6].text (h-long-gaussian)` | (e) Computes $1.9859 \le 2.2310 \le 2.7165$. | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[7].explain.text (h-long-gaussian)` | Squaring turns the integral into one over a square, which is trapped between two discs. Polar coordinates m... | correct | As l16 s2 to s8; figures 1.9859, 2.2310, 2.7165 recomputed. |
| `items[8].prose (h-disc-moment)` | $D_a$ is the disc of radius $a$ centred at the origin. | correct | 2pi a^4/4. |
| `items[8].widget.answer (h-disc-moment)` | key \frac{\pi a^4}{2} | correct | 2pi a^4/4. |
| `items[8].widget.wrong[0] (h-disc-moment)` | slip no-r: \frac{2\pi a^3}{3} | correct | 2pi a^4/4. |
| `items[8].widget.wrong[1] (h-disc-moment)` | slip no-theta: \frac{a^4}{4} | correct | 2pi a^4/4. |
| `items[8].feedback.generic (h-disc-moment)` | Not quite right. The integrand is $r^2$, and $dA = r\,dr\,d\theta$. | correct | 2pi a^4/4. |
| `items[8].feedback.byKey.no-r (h-disc-moment)` | You integrated $r^2$ without the $r$ of $dA$. With it the integrand is $r^3$. | correct | 2pi a^4/4. |
| `items[8].feedback.byKey.no-theta (h-disc-moment)` | That is the inner integral. The outer integral over $\theta$ multiplies by $2\pi$. | correct | 2pi a^4/4. |
| `items[8].explain.text (h-disc-moment)` | In polar, $x^2 + y^2 = r^2$ and $dA = r\,dr\,d\theta$, so the integrand is $r^3$. $\int_0^a r^3\,dr = \tfra... | correct | 2pi a^4/4. |
| `items[9].prose (h-arrivals-10s)` | Two orders arrive at independent uniform times in a one-minute window. They cross only if they arrive withi... | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].widget.answer (h-arrivals-10s)` | key 0.3056 | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].widget.wrong[0] (h-arrivals-10s)` | slip gap: 0.1667 | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].widget.wrong[1] (h-arrivals-10s)` | slip strip: 0.3333 | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].widget.wrong[2] (h-arrivals-10s)` | slip complement: 0.6944 | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].widget.accept (h-arrivals-10s)` | $1 - \left(\tfrac{5}{6}\right)^2 = \tfrac{11}{36} \approx 0.3056$. | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].feedback.generic (h-arrivals-10s)` | Not quite right. In minutes the gap is $\tfrac{1}{6}$. Find the two corner triangles and take them from 1. | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].feedback.byKey.gap (h-arrivals-10s)` | $\tfrac{1}{6}$ is the gap as a share of the minute. The band reaches $\tfrac{1}{6}$ either side of the diag... | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].feedback.byKey.strip (h-arrivals-10s)` | You took a full strip of width $\tfrac{2}{6}$. The corners of the square clip its ends. | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].feedback.byKey.complement (h-arrivals-10s)` | That is the chance they miss each other: the two corner triangles. | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |
| `items[9].explain.text (h-arrivals-10s)` | In minutes the condition is $/X - Y/ \le \tfrac{1}{6}$. Each corner triangle has legs $\tfrac{5}{6}$, so to... | correct | 1 - (5/6)^2 = 11/36; Monte Carlo (script). |

## homework-5

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose (h-parallelogram)` | Let $R$ be the parallelogram with vertices $(0, 0)$, $(2, 1)$, $(3, 3)$ and $(1, 2)$. Use $x = 2u + v$, $y ... | correct | |J| = 3, integrand 3(u+v): 9; x + y linear so mean = centre value 3, area 3. |
| `items[0].widget.answer (h-parallelogram)` | key 9 | correct | |J| = 3, integrand 3(u+v): 9; x + y linear so mean = centre value 3, area 3. |
| `items[0].widget.wrong[0] (h-parallelogram)` | slip noJ: 3 | correct | |J| = 3, integrand 3(u+v): 9; x + y linear so mean = centre value 3, area 3. |
| `items[0].widget.accept (h-parallelogram)` | 9: $/J/ = 3$ and $\iint 3(u + v) \cdot 3\,du\,dv = 9$. | correct | |J| = 3, integrand 3(u+v): 9; x + y linear so mean = centre value 3, area 3. |
| `items[0].feedback.generic (h-parallelogram)` | Not quite right. Find $/J/$, rewrite $x + y = 3u + 3v$, and integrate over the unit square. | correct | |J| = 3, integrand 3(u+v): 9; x + y linear so mean = centre value 3, area 3. |
| `items[0].feedback.byKey.noJ (h-parallelogram)` | You integrated $x + y$ over the unit square without the Jacobian 3, or gave the area of $R$, which is also ... | correct | |J| = 3, integrand 3(u+v): 9; x + y linear so mean = centre value 3, area 3. |
| `items[0].explain.text (h-parallelogram)` | $x + y = 3u + 3v$ and $dA = 3\,du\,dv$. So the integral is $9\int_0^1\!\int_0^1 (u + v)\,du\,dv = 9 \cdot 1... | correct | |J| = 3, integrand 3(u+v): 9; x + y linear so mean = centre value 3, area 3. |
| `items[1].prose (h-hyperbolas)` | Let $R$ be the part of the first quadrant with $1 \le xy \le 4$ and $x \le y \le 2x$. Use $u = xy$, $v = \d... | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].widget.answer (h-hyperbolas)` | key 1.0397 | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].widget.wrong[0] (h-hyperbolas)` | slip inverse: 9 | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].widget.wrong[1] (h-hyperbolas)` | slip nojac: 3 | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].widget.wrong[2] (h-hyperbolas)` | slip nohalf: 2.0794 | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].widget.accept (h-hyperbolas)` | $\tfrac32\ln 2 \approx 1.0397$. | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].feedback.generic (h-hyperbolas)` | Not quite right. The factor given is for $u, v$ in terms of $x, y$. For $x, y$ in terms of $u, v$ take its ... | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].feedback.byKey.inverse (h-hyperbolas)` | You integrated $2v$, the factor given. That converts cells of $R$ into cells of the $u, v$ rectangle. The i... | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].feedback.byKey.nojac (h-hyperbolas)` | 3 is the area of the $u, v$ rectangle. The Jacobian $\tfrac{1}{2v}$ is missing. | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].feedback.byKey.nohalf (h-hyperbolas)` | You used $\tfrac1v$. The reciprocal of $2v$ is $\tfrac{1}{2v}$. | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[1].explain.text (h-hyperbolas)` | The given determinant is $\partial(u, v)/\partial(x, y) = 2v$. The area factor from $u, v$ to $x, y$ is its... | correct | d(u,v)/d(x,y) = 2y/x = 2v (sympy); area 3 (ln 2)/2 = 1.0397, confirmed by Monte Carlo in x, y (script). |
| `items[2].prose (h-paraboloid)` | A solid lies between the paraboloid $z = x^2 + y^2$ and the plane $z = 4$. | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].widget.answer (h-paraboloid)` | key 25.1327 | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].widget.wrong[0] (h-paraboloid)` | slip nor: 33.5103 | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].widget.wrong[1] (h-paraboloid)` | slip cyl: 50.2655 | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].widget.accept (h-paraboloid)` | $8\pi \approx 25.13$. | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].feedback.generic (h-paraboloid)` | Not quite right. In cylindrical coordinates the height is $4 - r^2$ and $dV$ carries a factor $r$. | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].feedback.byKey.nor (h-paraboloid)` | You dropped the factor $r$: $\int_0^2 (4 - r^2)\,dr = \tfrac{16}{3}$, giving $\tfrac{32\pi}{3}$. | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].feedback.byKey.cyl (h-paraboloid)` | $16\pi$ is the volume of the whole cylinder under $z = 4$. The paraboloid takes part of it away. | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[2].explain.text (h-paraboloid)` | The paraboloid meets the plane at $r = 2$. The height at radius $r$ is $4 - r^2$, so the volume is $2\pi\in... | correct | 2pi int_0^2 (4r - r^3) dr = 8pi. |
| `items[3].prose (h-ball-moment)` | The unit ball has density 1. The moment of inertia about its centre is $\iiint (x^2 + y^2 + z^2)\,dV$. | imprecise | F18. "Moment of inertia" is taken about an axis (8pi/15 for the unit ball); the integral shown is the polar moment about the centre point. |
| `items[3].widget.answer (h-ball-moment)` | key 2.5133 | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[3].widget.wrong[0] (h-ball-moment)` | slip vol: 4.1888 | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[3].widget.wrong[1] (h-ball-moment)` | slip nosin: 3.9478 | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[3].widget.accept (h-ball-moment)` | $\tfrac{4\pi}{5} \approx 2.5133$. | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[3].feedback.generic (h-ball-moment)` | Not quite right. In spherical coordinates $x^2 + y^2 + z^2 = \rho^2$, and $dV = \rho^2\sin\phi\,d\rho\,d\ph... | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[3].feedback.byKey.vol (h-ball-moment)` | That is the volume. You integrated 1, not $\rho^2$. | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[3].feedback.byKey.nosin (h-ball-moment)` | You dropped $\sin\phi$, so the $\phi$ integral gave $\pi$ instead of 2. | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[3].explain.text (h-ball-moment)` | The integrand is $\rho^2$ and the volume element adds $\rho^2\sin\phi$, so the radial integral is $\int_0^1... | correct | 4pi/5. Moment of inertia of a ball about an axis is 8pi/15; 4pi/5 is the polar moment about the centre point. |
| `items[4].prose (h-max-product)` | Maximise $V = xyz$ subject to $x + 2y + 3z = 12$, with $x, y, z > 0$. | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].widget.answer (h-max-product)` | key 10.67 | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].widget.wrong[0] (h-max-product)` | slip sym: 8 | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].widget.wrong[1] (h-max-product)` | slip lam: 2.67 | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].widget.accept (h-max-product)` | $\tfrac{32}{3} \approx 10.67$, at $(4, 2, \tfrac43)$. | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].feedback.generic (h-max-product)` | Not quite right. Solve $\nabla V = \lambda\nabla g$ with $\nabla g = (1, 2, 3)$. | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].feedback.byKey.sym (h-max-product)` | You took $x = y = z = 2$ by symmetry. The constraint weights the variables 1, 2 and 3, so the optimum is no... | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].feedback.byKey.lam (h-max-product)` | $\tfrac83$ is $\lambda = yz$ at the optimum, not the value $V$. | correct | x = 2y = 3z, 3x = 12: (4, 2, 4/3), V = 32/3; random search on the plane (script). |
| `items[4].explain.text (h-max-product)` | Matching components: $yz = \lambda$, $xz = 2\lambda$, $xy = 3\lambda$. Dividing gives $x = 2y$ and $x = 3z$... | imprecise | F20. "3x x 1/3 x 3 = 12" is not the working; the step is x + 2y + 3z = 3x = 12. |
| `items[5].prose (h-line-closest)` | Find the point of the line $x + z = 4$, $y + z = 5$ nearest the origin. Use $\nabla f = \lambda\nabla g + \... | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].widget.answer (h-line-closest)` | key 14 | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].widget.wrong[0] (h-line-closest)` | slip first: 8 | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].widget.wrong[1] (h-line-closest)` | slip second: 12.5 | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].widget.accept (h-line-closest)` | 14, at $(1, 2, 3)$, with $\lambda = 2$ and $\mu = 4$. | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].feedback.generic (h-line-closest)` | Not quite right. Use both constraints: five unknowns, five equations. | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].feedback.byKey.first (h-line-closest)` | 8 is the minimum on $x + z = 4$ alone, at $(2, 0, 2)$. That point is not on $y + z = 5$. | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].feedback.byKey.second (h-line-closest)` | 12.5 is the minimum on $y + z = 5$ alone, at $(0, 2.5, 2.5)$. That point is not on $x + z = 4$. | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[5].explain.text (h-line-closest)` | Matching components: $x = \tfrac\lambda2$, $y = \tfrac\mu2$, $z = \tfrac{\lambda + \mu}{2}$. The constraint... | correct | lam = 2, mu = 4, (1,2,3), f = 14 (sympy). |
| `items[6].prose (h-triangle)` | Let $f(x, y) = 6x + 6y - x^2 - y^2 - xy$ on the closed triangle with corners $(0, 0)$, $(3, 0)$ and $(0, 3)... | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].widget.answer (h-triangle)` | key 11.25 | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].widget.wrong[0] (h-triangle)` | slip outside: 12 | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].widget.wrong[1] (h-triangle)` | slip corner: 9 | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].widget.accept (h-triangle)` | 11.25, at $(1.5, 1.5)$ on the long edge. | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].feedback.generic (h-triangle)` | Not quite right. Check where $(2, 2)$ is, then the edges, then the corners. | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].feedback.byKey.outside (h-triangle)` | $(2, 2)$ has $x + y = 4 > 3$, so it is outside the triangle. Its value 12 is not available. | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].feedback.byKey.corner (h-triangle)` | 9 is the value at the corners $(3, 0)$ and $(0, 3)$. The edge between them does better, at its midpoint. | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[6].explain.text (h-triangle)` | The stationary point $(2, 2)$ is outside. On $y = 0$ the value rises to 9 at the corner $(3, 0)$, while on ... | correct | On x + y = 3, f = 9 + xy <= 11.25; grid search (script). |
| `items[7].prose (h-independence)` | $X$ and $Y$ have joint density $f(x, y) = \tfrac1\pi e^{-(x^2+y^2)}$. Show that $U = X + Y$ and $V = X - Y$... | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].widget.answer (h-independence)` | key ['map', 'jac', 'exp', 'dens', 'fact', 'ind'] | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].widget.lines[0] (h-independence)` | step Write $x = \tfrac{u+v}{2}$ and $y = \tfrac{u-v}{2}$: solve $u = x + y$, $v = x - y$ for $x$ and $y$ | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].widget.lines[1] (h-independence)` | step $x_u y_v - x_v y_u = -\tfrac12$, so $/J/ = \tfrac12$: differentiate the formulas for $x$ and $y$ | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].widget.lines[2] (h-independence)` | step $x^2 + y^2 = \tfrac{(u+v)^2 + (u-v)^2}{4} = \tfrac{u^2 + v^2}{2}$: expand and add | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].widget.lines[3] (h-independence)` | step The density of $(U, V)$ is $f(x, y)\,/J/ = \tfrac{1}{2\pi}e^{-(u^2+v^2)/2}$: multiply by the area factor | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].widget.lines[4] (h-independence)` | step $\tfrac{1}{2\pi}e^{-(u^2+v^2)/2} = \tfrac{e^{-u^2/2}}{\sqrt{2\pi}} \cdot \tfrac{e^{-v^2/2}}{\sqrt{2\pi}}$: ... | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].widget.lines[5] (h-independence)` | step A density that is a product of a function of $u$ and one of $v$ makes $U$ and $V$ independent | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].feedback.generic (h-independence)` | Not quite right. The map and its Jacobian come before the density. | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].feedback.byKey.dens (h-independence)` | The density needs $/J/$ and the new exponent first. | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].feedback.byKey.ind (h-independence)` | Independence is the conclusion, after the density has factored. | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[7].explain.text (h-independence)` | The Jacobian $\tfrac12$ and the exponent $\tfrac{u^2 + v^2}{2}$ give the new density. It factors, and the r... | correct | Casella and Berger 4.3 and Lemma 4.2.7. |
| `items[8].prompt (h-long-frontier)` | Three uncorrelated assets have volatilities $\sigma = (20\%, 30\%, 40\%)$ and expected returns $m = (5\%, 8... | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].model (h-long-frontier)` | **(a)** Let $f = \sum \sigma_i^2 w_i^2$, $g = \sum w_i = 1$ and $h = \sum m_i w_i = 0.09$. Then $\nabla f =... | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[0].text (h-long-frontier)` | (a) Writes $2\sigma_i^2 w_i = \lambda + \mu m_i$ and both constraints, and counts five unknowns and five eq... | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[1].text (h-long-frontier)` | (b) Writes $w_i$ in terms of $\lambda$ and $\mu$, substitutes into the constraints and solves the $2 \times... | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[2].text (h-long-frontier)` | (b) Reaches $w = (\tfrac{5}{42}, \tfrac37, \tfrac{19}{42})$ with variance $0.0498$ and volatility $22.3\%$. | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[3].text (h-long-frontier)` | (c) States that no weight is negative; a negative weight is a short position, so long-only costs nothing here. | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[4].text (h-long-frontier)` | (d) Identifies $w_3 = \tfrac{19}{42} > 0.45$ as the broken limit. | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[5].text (h-long-frontier)` | (d) Finds $w = (\tfrac{7}{60}, \tfrac{13}{30}, 0.45)$ from the budget and target with $w_3$ fixed. | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[6].text (h-long-frontier)` | (d) Explains the boundary: the variance is convex in $w_3$, minimal above 0.45, so the cap is the best allo... | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].rubric[7].text (h-long-frontier)` | (e) Says a 50% cap does not change the answer because every weight is below 0.5. | correct | numpy solve at 9%: lam = -13/126, mu = 142/63, w = (5, 18, 19)/42, variance 157/3150; cap 45%: (7/60, 13/30, 0.45), cost 0.000003. |
| `items[8].explain.text (h-long-frontier)` | The Lagrange system gives the free optimum. A cap it breaks pushes the answer to the nearest allowed value.... | misleading | F21. The constrained optimum is not in general the nearest allowed point to the free one; here it is because one weight is free. |

## problems-4

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose (p-weighted-rectangle)` | A model gives the pair $(X, Y)$ the density $f(x, y) = c\,xy^2$ on the rectangle $0 \le x \le 1$, $0 \le y ... | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[0].widget.answer (p-weighted-rectangle)` | key \frac{y^2}{2} | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[0].widget.wrong[0] (p-weighted-rectangle)` | slip wrong-var: \frac{xy^3}{3} | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[0].widget.wrong[1] (p-weighted-rectangle)` | slip no-half: y^2 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[0].feedback.generic (p-weighted-rectangle)` | Not quite. Treat $y^2$ as a constant and integrate $x$ from 0 to 1. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[0].feedback.byKey.wrong-var (p-weighted-rectangle)` | You integrated in $y$. The inner integral runs over $x$, with $y$ held fixed. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[0].feedback.byKey.no-half (p-weighted-rectangle)` | You left out the $\tfrac12$ from $\int_0^1 x\,dx$. The slice is $\tfrac{y^2}{2}$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[0].explain.text (p-weighted-rectangle)` | With $y$ fixed, $\int_0^1 xy^2\,dx = y^2 \left[\tfrac{x^2}{2}\right]_0^1 = \tfrac{y^2}{2}$. This is the sli... | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].widget.answer (p-weighted-rectangle)` | key 0.75 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].widget.wrong[0] (p-weighted-rectangle)` | slip not-inverted: 1.3333333333333333 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].widget.wrong[1] (p-weighted-rectangle)` | slip no-third: 0.25 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].widget.wrong[2] (p-weighted-rectangle)` | slip carried: 0.375 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].feedback.generic (p-weighted-rectangle)` | Not quite. Find the total of $xy^2$ first, then choose $c$ so that $c$ times it is 1. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].feedback.byKey.not-inverted (p-weighted-rectangle)` | That is the total of $xy^2$ itself. $c$ is its reciprocal, $\tfrac34$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].feedback.byKey.no-third (p-weighted-rectangle)` | You took $\int_0^2 y^2\,dy$ as 8. It is $\tfrac{8}{3}$, so the total is $\tfrac43$ and $c = \tfrac34$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].feedback.byKey.carried (p-weighted-rectangle)` | That uses the slice $y^2$ without its $\tfrac12$. With $\tfrac{y^2}{2}$ the total is $\tfrac43$, so $c = \t... | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[1].explain.text (p-weighted-rectangle)` | The total of $xy^2$ is $\int_0^2 \tfrac{y^2}{2}\,dy = \tfrac43$, the product $\tfrac12 \times \tfrac83$. So... | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].widget.answer (p-weighted-rectangle)` | key 2x^4 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].widget.wrong[0] (p-weighted-rectangle)` | slip rect-limits: 2x | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].widget.wrong[1] (p-weighted-rectangle)` | slip cube-two: \frac{x^4}{2} | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].widget.wrong[2] (p-weighted-rectangle)` | slip carried: \frac{32x^4}{9} | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].feedback.generic (p-weighted-rectangle)` | Not quite. Integrate $y^2$ to $\tfrac{y^3}{3}$, then put in the top limit $y = 2x$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].feedback.byKey.rect-limits (p-weighted-rectangle)` | You used the rectangle's limits, 0 to 2. Here the strip stops at $y = 2x$, so the limit depends on $x$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].feedback.byKey.cube-two (p-weighted-rectangle)` | You wrote $(2x)^3$ as $2x^3$. It is $8x^3$, which gives $2x^4$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].feedback.byKey.carried (p-weighted-rectangle)` | That uses $c = \tfrac43$. With $c = \tfrac34$ the inner integral is $2x^4$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[2].explain.text (p-weighted-rectangle)` | The strip at $x$ runs from $y = 0$ up to the line $y = 2x$. So $\int_0^{2x} \tfrac34 xy^2\,dy = \tfrac{x}{4... | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].widget.answer (p-weighted-rectangle)` | key 0.4 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].widget.wrong[0] (p-weighted-rectangle)` | slip rect-limits: 1 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].widget.wrong[1] (p-weighted-rectangle)` | slip cube-two: 0.1 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].widget.wrong[2] (p-weighted-rectangle)` | slip complement: 0.6 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].widget.wrong[3] (p-weighted-rectangle)` | slip carried: 0.7111111111111111 | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].feedback.generic (p-weighted-rectangle)` | Not quite. Integrate $2x^4$ from $x = 0$ to $x = 1$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].feedback.byKey.rect-limits (p-weighted-rectangle)` | That is the whole rectangle, so it must be 1. The event covers only the part under $y = 2x$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].feedback.byKey.cube-two (p-weighted-rectangle)` | That comes from the inner integral $\tfrac{x^4}{2}$. With $2x^4$ the chance is $\tfrac25$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].feedback.byKey.complement (p-weighted-rectangle)` | That is $P(Y > 2X)$. The event $Y \le 2X$ has chance $1 - 0.6 = 0.4$. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].feedback.byKey.carried (p-weighted-rectangle)` | That comes from $c = \tfrac43$, which makes the total more than 1. With $c = \tfrac34$ it is 0.4. | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[0].parts[3].explain.text (p-weighted-rectangle)` | Add the strips from $x = 0$ to $x = 1$: $\int_0^1 2x^4\,dx = \tfrac25$. The density piles up at large $y$, ... | correct | Total of xy^2 is 4/3, c = 3/4; inner 2x^4; P = 2/5; every slip recomputed (script p4). |
| `items[1].prose (p-corner-sprinkler)` | A sprinkler in the corner of a walled garden, at the origin, wets the quarter disc $x^2 + y^2 \le 9$ with $... | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[0].widget.answer (p-corner-sprinkler)` | key 9-r^2 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[0].widget.wrong[0] (p-corner-sprinkler)` | slip r-not-squared: 9-r | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[0].widget.wrong[1] (p-corner-sprinkler)` | slip with-r: 9r-r^3 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[0].feedback.generic (p-corner-sprinkler)` | Not quite. Write $x^2 + y^2$ in polar. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[0].feedback.byKey.r-not-squared (p-corner-sprinkler)` | You wrote $x^2 + y^2$ as $r$. It is $r^2$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[0].feedback.byKey.with-r (p-corner-sprinkler)` | That already carries the area factor $r$. The depth alone is $9 - r^2$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[0].explain.text (p-corner-sprinkler)` | In polar $x^2 + y^2 = r^2$, so the depth is $9 - r^2$. It is 9 mm at the sprinkler and 0 at the edge $r = 3$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[1].widget.answer (p-corner-sprinkler)` | key 9r-r^3 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[1].widget.wrong[0] (p-corner-sprinkler)` | slip no-r: 9-r^2 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[1].widget.wrong[1] (p-corner-sprinkler)` | slip r-not-squared: 9r-r^2 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[1].feedback.generic (p-corner-sprinkler)` | Not quite. Write $x^2 + y^2$ in polar, then multiply by the factor in $dA = r\,dr\,d\theta$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[1].feedback.byKey.no-r (p-corner-sprinkler)` | You left out the factor $r$ in $dA = r\,dr\,d\theta$. Outer cells are bigger. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[1].feedback.byKey.r-not-squared (p-corner-sprinkler)` | You wrote $x^2 + y^2$ as $r$. It is $r^2$, so the depth is $9 - r^2$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[1].explain.text (p-corner-sprinkler)` | In polar the depth is $9 - r^2$. A cell has area $r\,dr\,d\theta$, so the integrand is $9r - r^3$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[2].widget.answer (p-corner-sprinkler)` | key 20.25 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[2].widget.wrong[0] (p-corner-sprinkler)` | slip no-r: 18 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[2].widget.wrong[1] (p-corner-sprinkler)` | slip r-not-squared: 31.5 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[2].feedback.generic (p-corner-sprinkler)` | Not quite. Integrate to $\tfrac{9r^2}{2} - \tfrac{r^4}{4}$ and put in $r = 3$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[2].feedback.byKey.no-r (p-corner-sprinkler)` | That is $\int_0^3 (9 - r^2)\,dr$, without the factor $r$. With it the integral is 20.25. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[2].feedback.byKey.r-not-squared (p-corner-sprinkler)` | That is $\int_0^3 (9r - r^2)\,dr$. The depth is $9 - r^2$, which gives 20.25. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[2].explain.text (p-corner-sprinkler)` | $\int_0^3 9r\,dr = 40.5$ and $\int_0^3 r^3\,dr = 20.25$. Their difference is 20.25. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].widget.answer (p-corner-sprinkler)` | key 31.81 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].widget.wrong[0] (p-corner-sprinkler)` | slip full-turn: 127.23 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].widget.wrong[1] (p-corner-sprinkler)` | slip no-theta: 20.25 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].widget.wrong[2] (p-corner-sprinkler)` | slip carried: 28.27 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].feedback.generic (p-corner-sprinkler)` | Not quite. The outer integral runs over $\theta$ from 0 to $\tfrac{\pi}{2}$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].feedback.byKey.full-turn (p-corner-sprinkler)` | You took $\theta$ round the whole circle. The garden is a quarter disc, so $\theta$ stops at $\tfrac{\pi}{2}$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].feedback.byKey.no-theta (p-corner-sprinkler)` | That is the inner integral alone. Multiply it by the $\theta$ range, $\tfrac{\pi}{2}$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].feedback.byKey.carried (p-corner-sprinkler)` | That comes from the inner integral 18, without the factor $r$. With 20.25 the water is 31.81 litres. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[3].explain.text (p-corner-sprinkler)` | The inner integral does not depend on $\theta$, so the outer one multiplies it by $\tfrac{\pi}{2}$. That gi... | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].widget.answer (p-corner-sprinkler)` | key 1.62 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].widget.wrong[0] (p-corner-sprinkler)` | slip half-radius: 1.5 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].widget.wrong[1] (p-corner-sprinkler)` | slip no-root: 2.64 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].widget.wrong[2] (p-corner-sprinkler)` | slip half-area: 2.12 | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].feedback.generic (p-corner-sprinkler)` | Not quite. Integrate $9r - r^3$ from 0 to $a$, times $\tfrac{\pi}{2}$, and set it equal to half the total. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].feedback.byKey.half-radius (p-corner-sprinkler)` | Half the radius does not hold half the water. Solve $\tfrac{81 - (9 - a^2)^2}{4} = 10.125$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].feedback.byKey.no-root (p-corner-sprinkler)` | That is $a^2$. Take the square root: $a \approx 1.62$. | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].feedback.byKey.half-area (p-corner-sprinkler)` | That radius holds half the area, $3 / \sqrt2$. The water is deeper near the sprinkler, so half of it falls ... | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[1].parts[4].explain.text (p-corner-sprinkler)` | The water inside $r \le a$ is $\tfrac{\pi}{2} \cdot \tfrac{81 - (9 - a^2)^2}{4}$. Setting it to $\tfrac{81\... | correct | Inner 20.25, total 81pi/8 = 31.81; half radius sqrt(9 - 9/sqrt2) = 1.62 (script p4). |
| `items[2].prose (p-drone-landing)` | A drone lands near a target at the origin. Its landing errors $X$ and $Y$, in metres, have joint density $f... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].widget.answer (p-drone-landing)` | key 10.0265 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].widget.wrong[0] (p-drone-landing)` | slip no-scale: 1.7725 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].widget.wrong[1] (p-drone-landing)` | slip inverted: 0.3133 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].widget.wrong[2] (p-drone-landing)` | slip sigma-root32: 14.1796 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].feedback.generic (p-drone-landing)` | Not quite. Substitute $x = 4\sqrt2\,u$ so the exponent becomes $-u^2$, and keep the factor from $dx$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].feedback.byKey.no-scale (p-drone-landing)` | That is $\sqrt\pi$, the integral of $e^{-u^2}$. The substitution brings a factor $4\sqrt2$ from $dx$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].feedback.byKey.inverted (p-drone-landing)` | You divided by $4\sqrt2$. Since $dx = 4\sqrt2\,du$, multiply by it. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].feedback.byKey.sigma-root32 (p-drone-landing)` | You took $\sigma^2 = 32$. The exponent is $-\tfrac{x^2}{2\sigma^2}$, so $2\sigma^2 = 32$ and $\sigma = 4$: ... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[0].explain.text (p-drone-landing)` | $e^{-x^2/32}$ is a bell with $\sigma = 4$. The integral is $\sigma\sqrt{2\pi} = 4\sqrt{2\pi} = \sqrt{32\pi}... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].widget.answer (p-drone-landing)` | key 32\pi | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].widget.wrong[0] (p-drone-landing)` | slip not-squared: \sqrt{32\pi} | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].widget.wrong[1] (p-drone-landing)` | slip doubled: 2\sqrt{32\pi} | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].widget.wrong[2] (p-drone-landing)` | slip carried: \pi | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].feedback.generic (p-drone-landing)` | Not quite. The integrand splits into a function of $x$ times a function of $y$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].feedback.byKey.not-squared (p-drone-landing)` | That is one of the two single integrals. The double integral is their product, $\sqrt{32\pi} \times \sqrt{3... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].feedback.byKey.doubled (p-drone-landing)` | You added the two single integrals. A product integrand gives the product, $32\pi$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].feedback.byKey.carried (p-drone-landing)` | That is $\left(\sqrt\pi\right)^2$, without the factor from $dx$. With $\sqrt{32\pi}$ each the result is $32... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[1].explain.text (p-drone-landing)` | $e^{-(x^2+y^2)/32}$ is $g(x)g(y)$ with $g = e^{-x^2/32}$. So the double integral is $\left(\int g\right)^2 ... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].widget.answer (p-drone-landing)` | key \frac{1}{32\pi} | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].widget.wrong[0] (p-drone-landing)` | slip not-inverted: 32\pi | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].widget.wrong[1] (p-drone-landing)` | slip from-root: \frac{1}{\sqrt{32\pi}} | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].widget.wrong[2] (p-drone-landing)` | slip carried: \frac{1}{\pi} | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].feedback.generic (p-drone-landing)` | Not quite. Choose $c$ so that $c$ times the whole-plane integral is 1. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].feedback.byKey.not-inverted (p-drone-landing)` | That is the integral itself. $c$ is its reciprocal, $\tfrac{1}{32\pi}$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].feedback.byKey.from-root (p-drone-landing)` | That uses one single integral. The density covers the plane, so divide by $32\pi$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].feedback.byKey.carried (p-drone-landing)` | That comes from the integral $\pi$. With $32\pi$, $c = \tfrac{1}{32\pi}$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[2].explain.text (p-drone-landing)` | $c\iint e^{-(x^2+y^2)/32}\,dA = 1$ gives $c = \tfrac{1}{32\pi} \approx 0.0099$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].widget.answer (p-drone-landing)` | key 0.6753 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].widget.wrong[0] (p-drone-landing)` | slip r-not-squared: 0.171 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].widget.wrong[1] (p-drone-landing)` | slip no-2pi: 0.1075 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].widget.wrong[2] (p-drone-landing)` | slip outside: 0.3247 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].feedback.generic (p-drone-landing)` | Not quite. Integrate $c\,e^{-r^2/32}\,r$ for $r$ from 0 to 6, then $\theta$ round the full turn. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].feedback.byKey.r-not-squared (p-drone-landing)` | That is $1 - e^{-6/32}$. The exponent is $-\tfrac{r^2}{32}$, so at $r = 6$ it is $-\tfrac{36}{32}$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].feedback.byKey.no-2pi (p-drone-landing)` | You left out the $\theta$ integral. It multiplies by $2\pi$, which cancels the $\pi$ in $c$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].feedback.byKey.outside (p-drone-landing)` | That is the chance of landing more than 6 m away. Within 6 m it is $1 - 0.3247$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[3].explain.text (p-drone-landing)` | $\int_0^6 e^{-r^2/32}\,r\,dr = 16(1 - e^{-9/8})$, and the $\theta$ integral gives $2\pi$. Times $\tfrac{1}{... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].widget.answer (p-drone-landing)` | key 8.58 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].widget.wrong[0] (p-drone-landing)` | slip no-root: 73.68 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].widget.wrong[1] (p-drone-landing)` | slip tail-swap: 1.84 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].widget.wrong[2] (p-drone-landing)` | slip log10: 5.66 | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].feedback.generic (p-drone-landing)` | Not quite. Set $1 - e^{-a^2/32} = 0.9$ and solve for $a$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].feedback.byKey.no-root (p-drone-landing)` | That is $a^2$. Take the square root: $a \approx 8.58$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].feedback.byKey.tail-swap (p-drone-landing)` | You set $e^{-a^2/32} = 0.9$, so 90% lands outside $a$. The tail beyond $a$ is 0.1. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].feedback.byKey.log10 (p-drone-landing)` | You used $\log_{10} 10 = 1$. The logarithm here is natural: $\ln 10 \approx 2.3026$. | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |
| `items[2].parts[4].explain.text (p-drone-landing)` | Solving $e^{-a^2/32} = 0.1$ gives $a = \sqrt{32\ln 10} \approx 8.58$ m. The radius grows by under a half to... | correct | sigma = 4: sqrt(32pi); c = 1/(32pi); P(R <= 6) = 1 - e^{-9/8} = 0.6753 (Monte Carlo); 90% radius sqrt(32 ln 10) = 8.58. |

## problems-5

| JSON path | claim | verdict | basis |
|---|---|---|---|
| `items[0].prose (p-three-strategies)` | A fund splits its capital across three strategies in shares $x$, $y$ and $z$, with $x + y + z = 1$ and no s... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[0].widget.answer (p-three-strategies)` | key 1.3333 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[0].widget.wrong[0] (p-three-strategies)` | slip no-two: 1.6667 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[0].widget.wrong[1] (p-three-strategies)` | slip no-budget: 2 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[0].feedback.generic (p-three-strategies)` | Not quite. Write each share in terms of $\lambda$, then put them into $x + y + z = 1$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[0].feedback.byKey.no-two (p-three-strategies)` | You took $\tfrac{\partial}{\partial x}(x^2)$ as $x$. It is $2x$, so $x = \tfrac{3 - \lambda}{2}$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[0].feedback.byKey.no-budget (p-three-strategies)` | You set $6 - 3\lambda$ to 0. The shares add to 1, so $\tfrac{6 - 3\lambda}{2} = 1$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[0].explain.text (p-three-strategies)` | Each condition gives a share: $x = \tfrac{3 - \lambda}{2}$, $y = \tfrac{2 - \lambda}{2}$, $z = \tfrac{1 - \... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].widget.answer (p-three-strategies)` | key -0.1667 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].widget.wrong[0] (p-three-strategies)` | slip sign: 0.1667 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].widget.wrong[1] (p-three-strategies)` | slip carried: -0.6667 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].widget.wrong[2] (p-three-strategies)` | slip carried-budget: -0.5 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].feedback.generic (p-three-strategies)` | Not quite. Rearrange $1 - 2z = \tfrac43$ for $z$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].feedback.byKey.sign (p-three-strategies)` | Check the sign: $1 - 2z = \tfrac43$ gives $2z = -\tfrac13$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].feedback.byKey.carried (p-three-strategies)` | That comes from $\lambda = \tfrac53$ and $z = 1 - \lambda$, without the 2. With $\lambda = \tfrac43$, $z = ... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].feedback.byKey.carried-budget (p-three-strategies)` | That comes from $\lambda = 2$. With $\lambda = \tfrac43$, $z = -\tfrac16$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[1].explain.text (p-three-strategies)` | $2z = 1 - \tfrac43 = -\tfrac13$, so $z = -\tfrac16$. The Lagrange point asks the fund to short the third st... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[2].widget.options[0] (p-three-strategies)` | option On the boundary: check each edge, where one share is 0, and each corner, then compare the values. [key] | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[2].widget.options[1] (p-three-strategies)` | option At $z = 0$ with $x = \tfrac56$ and $y = \tfrac13$ kept. -- The shares would add to $\tfrac76$, which breaks... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[2].widget.options[2] (p-three-strategies)` | option At the Lagrange point anyway, since a small short is close enough. -- The fund may not short, so $z = -\tfr... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[2].widget.options[3] (p-three-strategies)` | option Nowhere: once the Lagrange point is ruled out there is no best point. -- $G$ is continuous on a closed, bou... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[2].feedback.generic (p-three-strategies)` | Not quite. The allowed shares form a closed triangle on the plane $x + y + z = 1$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[2].explain.text (p-three-strategies)` | With no allowed stationary point inside, the largest value is on the boundary. Each edge sets one share to ... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].widget.answer (p-three-strategies)` | key 0.75 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].widget.wrong[0] (p-three-strategies)` | slip clipped: 0.8333333333333334 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].widget.wrong[1] (p-three-strategies)` | slip rescaled: 0.7142857142857143 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].widget.wrong[2] (p-three-strategies)` | slip equal: 0.5 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].feedback.generic (p-three-strategies)` | Not quite. The $x$ and $y$ rows share $\lambda$: set $3 - 2x = 2 - 2y$ and use $x + y = 1$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].feedback.byKey.clipped (p-three-strategies)` | That is $x$ from the Lagrange point. With $z = 0$ the shares must be solved again. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].feedback.byKey.rescaled (p-three-strategies)` | You scaled $\tfrac56$ and $\tfrac13$ up to add to 1. That keeps their ratio, but the conditions on the edge... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].feedback.byKey.equal (p-three-strategies)` | Equal shares ignore the gains. The conditions give $x - y = \tfrac12$, so $x = \tfrac34$. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[3].explain.text (p-three-strategies)` | $\mu$ only enters the $z$ row, so the $x$ and $y$ rows say $3 - 2x = 2 - 2y = \lambda$. With $x + y = 1$, $... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].widget.answer (p-three-strategies)` | key 2.125 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].widget.wrong[0] (p-three-strategies)` | slip infeasible: 2.1666666666666665 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].widget.wrong[1] (p-three-strategies)` | slip clipped: 2.361111111111111 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].widget.wrong[2] (p-three-strategies)` | slip corner: 2 | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].feedback.generic (p-three-strategies)` | Not quite. Put $x = \tfrac34$, $y = \tfrac14$, $z = 0$ into $G$ and compare it with the other edges. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].feedback.byKey.infeasible (p-three-strategies)` | That is $G$ at the Lagrange point, about 2.1667. It needs a short, so it is not allowed. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].feedback.byKey.clipped (p-three-strategies)` | That is $G$ at $(\tfrac56, \tfrac13, 0)$, whose shares add to $\tfrac76$. It breaks the budget. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].feedback.byKey.corner (p-three-strategies)` | That is the corner $(1, 0, 0)$. The edge $z = 0$ does better: 2.125. | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[0].parts[4].explain.text (p-three-strategies)` | The candidates are 2.125, 2 and 1.125, and the other corners give 1 and 0. The largest is $G = 2.125$, a li... | correct | lam = 4/3, z = -1/6; edge z = 0: (3/4, 1/4, 0), G = 2.125; grid search on the simplex (script p5). |
| `items[1].prose (p-dome-tent)` | A dome tent has the floor $x^2 + 4y^2 \le 4$, an ellipse, in metres. Its roof is $z = 2 - \tfrac{x^2 + 4y^2... | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[0].widget.answer (p-dome-tent)` | key 2 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[0].widget.wrong[0] (p-dome-tent)` | slip inverse: 0.5 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[0].widget.wrong[1] (p-dome-tent)` | slip sum: 3 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[0].feedback.generic (p-dome-tent)` | Not quite. Find the four partial derivatives and form $x_u y_v - x_v y_u$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[0].feedback.byKey.inverse (p-dome-tent)` | That is the factor of the map back from $(x, y)$ to $(u, v)$. Here $x = 2u$, so the floor is twice the disc. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[0].feedback.byKey.sum (p-dome-tent)` | You added the stretches. Areas multiply: $2 \times 1 = 2$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[0].explain.text (p-dome-tent)` | The map stretches $u$ by 2 and leaves $v$ alone, so each cell doubles in area. $/J/ = 2$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[1].widget.answer (p-dome-tent)` | key 2-2u^2-2v^2 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[1].widget.wrong[0] (p-dome-tent)` | slip no-square: 2-u^2-2v^2 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[1].widget.wrong[1] (p-dome-tent)` | slip inverse-map: 2-\frac{u^2}{8}-2v^2 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[1].feedback.generic (p-dome-tent)` | Not quite. Put $x = 2u$ and $y = v$ into $x^2 + 4y^2$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[1].feedback.byKey.no-square (p-dome-tent)` | You wrote $(2u)^2$ as $2u^2$. It is $4u^2$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[1].feedback.byKey.inverse-map (p-dome-tent)` | You used $x = \tfrac{u}{2}$. The map is $x = 2u$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[1].explain.text (p-dome-tent)` | $(2u)^2 + 4v^2 = 4(u^2 + v^2)$. Half of that is $2(u^2 + v^2)$, so the roof is $2 - 2(u^2 + v^2)$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].widget.answer (p-dome-tent)` | key 2\pi | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].widget.wrong[0] (p-dome-tent)` | slip no-jacobian: \pi | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].widget.wrong[1] (p-dome-tent)` | slip no-r: \frac{16\pi}{3} | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].widget.wrong[2] (p-dome-tent)` | slip carried: \frac{\pi}{2} | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].feedback.generic (p-dome-tent)` | Not quite. In polar the integrand is $4(1 - r^2)$ times $r$, for $r$ from 0 to 1 and $\theta$ round the cir... | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].feedback.byKey.no-jacobian (p-dome-tent)` | You left out $/J/ = 2$. The floor is twice the disc, so the volume doubles. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].feedback.byKey.no-r (p-dome-tent)` | You left out the $r$ in $r\,dr\,d\theta$. With it, $\int_0^1 4(1 - r^2)r\,dr = 1$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].feedback.byKey.carried (p-dome-tent)` | That uses the factor $\tfrac12$. With $/J/ = 2$ the volume is $2\pi$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[2].explain.text (p-dome-tent)` | $\int_0^1 4(1 - r^2)\,r\,dr = 4 \times \tfrac14 = 1$, and $\theta$ adds a factor $2\pi$. The tent holds $2\... | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[3].widget.answer (p-dome-tent)` | key \frac{4\pi}{3} | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[3].widget.wrong[0] (p-dome-tent)` | slip no-half: \frac{8\pi}{3} | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[3].widget.wrong[1] (p-dome-tent)` | slip no-jacobian: \frac{2\pi}{3} | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[3].feedback.generic (p-dome-tent)` | Not quite. Integrate $\tfrac{h^2}{2}$ times $/J/$ over the disc, in polar. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[3].feedback.byKey.no-half (p-dome-tent)` | You used $h^2$ for $\int_0^h z\,dz$. It is $\tfrac{h^2}{2}$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[3].feedback.byKey.no-jacobian (p-dome-tent)` | You left out $/J/ = 2$. Each cell of the disc stands for twice the floor. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[3].explain.text (p-dome-tent)` | $\tfrac{h^2}{2} \cdot 2 = 4(1 - r^2)^2$, and $\int_0^1 (1 - r^2)^2\,r\,dr = \tfrac16$. So $\iiint z\,dV = 2... | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].widget.answer (p-dome-tent)` | key 0.6667 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].widget.wrong[0] (p-dome-tent)` | slip roof: 1 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].widget.wrong[1] (p-dome-tent)` | slip no-half: 1.3333 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].widget.wrong[2] (p-dome-tent)` | slip flipped: 1.5 | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].feedback.generic (p-dome-tent)` | Not quite. Divide $\tfrac{4\pi}{3}$ by $2\pi$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].feedback.byKey.roof (p-dome-tent)` | That is the average roof height, the volume over the floor area $2\pi$. The air sits below the roof, so its... | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].feedback.byKey.no-half (p-dome-tent)` | That comes from $\iiint z\,dV = \tfrac{8\pi}{3}$, without the $\tfrac12$. With $\tfrac{4\pi}{3}$ it is $\tf... | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].feedback.byKey.flipped (p-dome-tent)` | You divided the volume by $\iiint z\,dV$. Divide $\tfrac{4\pi}{3}$ by $2\pi$. | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[1].parts[4].explain.text (p-dome-tent)` | The average height is $\tfrac{4\pi/3}{2\pi} = \tfrac23$ m. Most of the air is near the floor, where the ten... | correct | |J| = 2; volume 2pi; iiint z dV = 4pi/3; mean height 2/3 (sympy). |
| `items[2].prose (p-triangle-field)` | A triangular field has corners $(0, 0)$, $(4, 0)$ and $(0, 2)$, in units of 100 m. Its crop yield per unit ... | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[0].widget.answer (p-triangle-field)` | key 8 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[0].widget.wrong[0] (p-triangle-field)` | slip inverse: 0.125 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[0].widget.wrong[1] (p-triangle-field)` | slip sum: 6 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[0].feedback.generic (p-triangle-field)` | Not quite. Find the four partial derivatives and form $x_u y_v - x_v y_u$. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[0].feedback.byKey.inverse (p-triangle-field)` | That is the factor of the map back to $(u, v)$. The field is 8 times the small triangle. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[0].feedback.byKey.sum (p-triangle-field)` | You added the stretches. Areas multiply: $4 \times 2 = 8$. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[0].explain.text (p-triangle-field)` | The map stretches $u$ by 4 and $v$ by 2, so each cell grows 8 times. The small triangle has area $\tfrac12$... | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].widget.answer (p-triangle-field)` | key 2.1333 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].widget.wrong[0] (p-triangle-field)` | slip no-jacobian: 0.2667 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].widget.wrong[1] (p-triangle-field)` | slip square-two: 1.0667 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].widget.wrong[2] (p-triangle-field)` | slip inverse: 0.0333 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].feedback.generic (p-triangle-field)` | Not quite. Simplify the integrand to $128uv^2$, then let $v$ run from 0 to $1 - u$. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].feedback.byKey.no-jacobian (p-triangle-field)` | You left out $/J/ = 8$. Each small cell stands for 8 times its area of field. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].feedback.byKey.square-two (p-triangle-field)` | You wrote $(2v)^2$ as $2v^2$. It is $4v^2$, so the integrand is $128uv^2$. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].feedback.byKey.inverse (p-triangle-field)` | That uses the factor $\tfrac18$. The field is bigger than the small triangle, so multiply by 8. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[1].explain.text (p-triangle-field)` | The inner limit $1 - u$ follows the edge $u + v = 1$. $\int_0^1 \tfrac{u(1-u)^3}{3}\,du = \tfrac{1}{60}$, a... | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[2].widget.answer (p-triangle-field)` | key 0.5333 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[2].widget.wrong[0] (p-triangle-field)` | slip uv-area: 4.2667 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[2].widget.wrong[1] (p-triangle-field)` | slip carried: 0.0667 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[2].feedback.generic (p-triangle-field)` | Not quite. Divide the total by the field's area, 4. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[2].feedback.byKey.uv-area (p-triangle-field)` | You divided by $\tfrac12$, the area of the small triangle. The yield is spread over the field, of area 4. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[2].feedback.byKey.carried (p-triangle-field)` | That comes from the total $\tfrac{4}{15}$, without $/J/$. With $\tfrac{32}{15}$ the average is $\tfrac{8}{1... | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[2].explain.text (p-triangle-field)` | The average is the total over the area: $\tfrac{32}{15} \div 4 = \tfrac{8}{15} \approx 0.5333$. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[3].widget.answer (p-triangle-field)` | key 2.3704 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[3].widget.wrong[0] (p-triangle-field)` | slip corner: 0 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[3].widget.wrong[1] (p-triangle-field)` | slip mid-edge: 2 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[3].feedback.generic (p-triangle-field)` | Not quite. There is no stationary point inside. Write $f$ along the slanted edge $x = 4 - 2y$ and maximise it. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[3].feedback.byKey.corner (p-triangle-field)` | Every corner gives 0, as do the edges $x = 0$ and $y = 0$. The slanted edge does better. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[3].feedback.byKey.mid-edge (p-triangle-field)` | That is $f$ at the middle of the slanted edge, $(2, 1)$. Its peak is at $y = \tfrac43$. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[3].explain.text (p-triangle-field)` | The two straight edges give $f = 0$. On $x = 4 - 2y$, $\tfrac{d}{dy}(4y^2 - 2y^3) = 8y - 6y^2 = 0$ at $y = ... | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].widget.answer (p-triangle-field)` | key 0.225 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].widget.wrong[0] (p-triangle-field)` | slip mid-edge: 0.2667 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].widget.wrong[1] (p-triangle-field)` | slip inverted: 4.4444 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].widget.wrong[2] (p-triangle-field)` | slip total: 0.9 | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].feedback.generic (p-triangle-field)` | Not quite. Divide $\tfrac{8}{15}$ by $\tfrac{64}{27}$. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].feedback.byKey.mid-edge (p-triangle-field)` | That uses the largest value 2, from the middle of the edge. With $\tfrac{64}{27}$ the share is 0.225. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].feedback.byKey.inverted (p-triangle-field)` | You divided the largest value by the average. The share is the average over the largest. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].feedback.byKey.total (p-triangle-field)` | You used the total $\tfrac{32}{15}$, not the average. Divide the average $\tfrac{8}{15}$ instead. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
| `items[2].parts[4].explain.text (p-triangle-field)` | $\tfrac{8/15}{64/27} = \tfrac{9}{40} = 0.225$. The field averages under a quarter of its best spot's yield. | correct | |J| = 8; total 32/15 (direct sympy integral in x, y); max 64/27 on x = 4 - 2y; share 9/40. |
