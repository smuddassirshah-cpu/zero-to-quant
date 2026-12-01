# Claim ledger: elimination levels 1 to 3 (audit session 14, round 1)

Commit read: 7f49692. One row per definition, result, method step, convention, graded key, slip, option, hint, feedback line and explanation in the 23 files of the scope. Every row was read by the auditor; figures were recomputed in `docs/reports/elimination-L1-3-concepts.py` (the check label is in the basis). The claim column is cut at 90 characters. Source short names: Strang ILA is Strang, *Introduction to Linear Algebra*, 5th edition.

Rows: 2504. Verdicts: correct 2487, imprecise 17, wrong 0, misleading 0, unverified 0.

Basis codes. K: graded key recomputed independently in the concepts script (the label is the check prefix, file tag then screen, quiz or item number). S: slip value recomputed from the mistake its feedback line names, same script. D: statement or reasoning checked by hand derivation against the recomputed figures of that screen and the source section below. P: code run under Pyodide 0.27.7 with `grade-all --code`, with the mutants listed in the audit. A longer basis is written out on the rows that needed one.

| file | tag | source for D rows |
|---|---|---|
| l1-one-pivot-at-a-time | l1 | Strang, Introduction to Linear Algebra (5th ed.) s2.2 |
| l2-back-substitution | l2 | Strang ILA s2.2 (back substitution) and s2.6 (operation counts) |
| l3-factorisation | l3 | Strang ILA s2.6 (A = LU, unit lower triangular L) |
| l4-zero-pivot | l4 | Strang ILA s2.7 (PA = LU); Trefethen and Bau, Numerical Linear Algebra, Lectures 21 and 22 (pivoting); Hull, Options, Futures and Other Derivatives, ch. 19 (Greeks) |
| l5-everything-reachable | l5 | Strang ILA s3.1 (column space) |
| l6-inputs-to-zero | l6 | Strang ILA s3.2 (nullspace, special solutions) |
| l7-bases | l7 | Strang ILA s3.4 (independence, basis, dimension) |
| l8-real-directions | l8 | Strang ILA s3.3 and s3.5 (rank, complete solution, rank plus nullity) |
| l9-area-scale | l9 | Strang ILA s5.1 (properties of determinants) and s5.3 (area and volume) |
| l10-computing-dets | l10 | Strang ILA s5.1 and s5.2 (pivot formula, cofactors) |
| l11-squashed | l11 | Strang ILA s5.1 (singular iff det = 0); Trefethen and Bau Lecture 12 (condition number) |
| l12-redundant-assets | l12 | LeRoy and Werner, Principles of Financial Economics, ch. 1 and 2 (redundant securities, law of one price); Hull ch. 11 (put-call parity) |
| review-1 | r1 | Strang ILA s2.2, s2.6, s2.7 |
| homework-1 | h1 | Strang ILA s2.2, s2.6, s2.7; Trefethen and Bau Lectures 20 to 22 |
| problems-1 | p1 | Strang ILA s2.2, s2.6, s2.7 |
| fluency-l2-back-substitution | fluency l2 | Strang ILA s2.2 |
| review-2 | r2 | Strang ILA s3.1 to s3.5 |
| homework-2 | h2 | Strang ILA s3.1 to s3.5 |
| problems-2 | p2 | Strang ILA s3.2 to s3.5 |
| review-3 | r3 | Strang ILA s5.1 to s5.3; LeRoy and Werner ch. 1 |
| homework-3 | h3 | Strang ILA s5.1 to s5.3; LeRoy and Werner ch. 1 and 2; Trefethen and Bau Lecture 12 |
| problems-3 | p3 | Strang ILA s5.1 to s5.3; LeRoy and Werner ch. 1 |
| fluency-l10-computing-dets | fluency l10 | Strang ILA s5.1 and s5.2 |

| file | JSON path | claim | verdict | basis |
|---|---|---|---|---|
| l1-one-pivot-at-a-time | objectives[0] | Reduce a system to triangular form by elimination. | correct | D: l1 |
| l1-one-pivot-at-a-time | screens[0].prose | Three equations in three unknowns look tangled. We will remove one unknown at a time, u... | correct | D: l1 s0 |
| l1-one-pivot-at-a-time | screens[1].prose | Two equations, $2x - y = 1$ and $4x + y = 11$, are two lines that cross at their soluti... | correct | D: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].widget.answer | key 2 | correct | K: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].widget.wrong[plain] | slip 1: You subtracted the equations as they stand, $m = 1$. That leaves $2x + 2y = 10$... | correct | S: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].widget.wrong[half] | slip 0.5: You took $m = \tfrac{1}{2}$, the ratio $2/4$. That leaves $3x$; the ratio you... | correct | S: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].hints[0] | A flat line has no $x$ in its equation. | correct | D: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].hints[1] | Compare the $x$ terms: $4x$ in the second equation, $2x$ in the first. | correct | D: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].hints[2] | Taking $m$ copies of $2x$ from $4x$ leaves $(4 - 2m)x$. That is zero at $m = 2$. | correct | D: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].feedback.correct | At $m = 2$ the new equation is $3y = 9$, with no $x$ left. | correct | D: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].feedback.generic | Not quite right. Watch the $x$ term in the caption as you drag. | correct | D: l1 s1 |
| l1-one-pivot-at-a-time | screens[1].explain.text | At $m = 2$ the $x$ terms cancel: $4x - 2(2x) = 0$. What is left, $3y = 9$, gives $y = 3... | correct | D: l1 s1 |
| l1-one-pivot-at-a-time | screens[2].prose | Same two lines. Move $m$ anywhere you like and watch the dashed line swing. | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].widget.options[cross] | correct option: $(2, 3)$, where the first two lines cross | correct | K: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].widget.options[axis] | wrong option: $(0, 11)$, where the second line meets the $y$-axis / why: You followed w... | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].widget.options[none] | wrong option: No single point: it depends on $m$ / why: You watched the slope change, w... | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].hints[0] | Drag slowly and keep your eye on one spot. | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].hints[1] | Look where the first two lines meet. | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].feedback.correct | Every new line passes through $(2, 3)$. | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].feedback.generic | Not quite right. Find the spot that never moves as you drag. | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[2].explain.text | A point that solves both equations also solves the second minus $m$ times the first. So... | correct | D: l1 s2 |
| l1-one-pivot-at-a-time | screens[3].prose | Now three equations. Keep only the numbers, with the right-hand sides after the bar: th... | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].canvas.state.caption | $2x + y + z = 6$, $\;4x + 3y + z = 16$, $\;-2x + 2y - z = 3$ | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].widget.answer | key 2; accept line: 2 exactly: $4 - 2 \times 2 = 0$. | correct | K: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].widget.wrong[four] | slip 4: You used the entry itself. Four copies take away $4 \times 2 = 8$ and overshoot... | correct | S: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].widget.wrong[half] | slip 0.5: You divided the pivot by the entry, $2/4$. Half a row 1 takes away only 1, le... | correct | S: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].widget.wrong[one] | slip 1: You subtracted row 1 once. That takes away 2 and leaves 2 behind. | correct | S: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].hints[0] | Each copy of row 1 takes 2 away from the first entry of row 2. | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].hints[1] | The entry to clear is 4. The pivot is 2. | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].hints[2] | $4 / 2 = 2$ copies of row 1. | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].feedback.correct | Two copies: $4 - 2 \times 2 = 0$. | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].feedback.generic | Not quite right. Count how many 2s make 4. | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[3].explain.text | The **multiplier** is the entry over the pivot: $\ell_{21} = 4/2 = 2$. Row 2 becomes $R... | correct | D: l1 s3 |
| l1-one-pivot-at-a-time | screens[4].prose | Row 3 starts with $-2$, so its multiplier is $\ell_{31} = -2/2 = -1$. Subtracting $-1$ ... | correct | D: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].widget.rows[0][0] | key 0: Your first entry is not 0. You subtracted row 1, but subtracting $-1$ copies add... | correct | K: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].widget.rows[0][1] | key 3: Check the $y$ entry: $2 + 1 = 3$. | correct | K: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].widget.rows[0][2] | key 0: Check the $z$ entry: $-1 + 1 = 0$. | correct | K: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].widget.rows[0][3] | key 9: Check the right side: $3 + 6 = 9$. | correct | K: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].hints[0] | Add row 1 to row 3, entry by entry. | correct | D: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].hints[1] | Row 1 is $(2, 1, 1 \mid 6)$. Row 3 is $(-2, 2, -1 \mid 3)$. | correct | D: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].hints[2] | $(-2 + 2,\; 2 + 1,\; -1 + 1 \mid 3 + 6) = (0, 3, 0 \mid 9)$. | correct | D: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].feedback.correct | The new row 3 is $(0, 3, 0 \mid 9)$. | correct | D: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].feedback.generic | Not quite right. Add row 1 to row 3, one entry at a time. | correct | D: l1 s4 |
| l1-one-pivot-at-a-time | screens[4].explain.text | Adding row 1 cleared the $-2$ and gave $(0, 3, 0 \mid 9)$. Column 1 is now clear below ... | correct | D: l1 s4 |
| l1-one-pivot-at-a-time | screens[5].prose | Column 1 is done. The next pivot sits in row 2, column 2. Elimination has changed that ... | correct | D: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].widget.answer | key 3; accept line: 3 exactly: the entry 3 over the pivot 1. | correct | K: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].widget.wrong[old] | slip 1: You divided by 3, the entry row 2 had at the start. Elimination changed it to 1... | correct | S: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].widget.wrong[inv] | slip 0.3333: You divided the pivot by the entry, $1/3$. The multiplier is the entry ove... | correct | S: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].hints[0] | The multiplier is always the entry to clear over the pivot. | correct | D: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].hints[1] | The pivot is the circled entry, as the matrix stands now. | correct | D: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].hints[2] | $\ell_{32} = 3 / 1 = 3$. | correct | D: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].feedback.correct | $\ell_{32} = 3/1 = 3$. | correct | D: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].feedback.generic | Not quite right. Divide the entry to clear by the circled pivot. | correct | D: l1 s5 |
| l1-one-pivot-at-a-time | screens[5].explain.text | The pivot is the current entry, 1, so $\ell_{32} = 3/1 = 3$. The original 3 in row 2 no... | correct | D: l1 s5 |
| l1-one-pivot-at-a-time | screens[6].prose | Row 1 also has a 1 in column 2. A classmate suggests clearing the 3 with row 1 instead ... | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].widget.states.s0.ops[m-row1] | $R_3 - 3R_1$ -> m-row1: You used row 1, so $x$ came back into row 3 as $-6$. Clear belo... | correct | K: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].widget.states.s0.ops[s1] | $R_3 - 3R_2$ -> s1 | correct | K: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].widget.states.s0.ops[m-plain] | $R_3 - R_2$ -> m-plain: You subtracted one copy of row 2, so a 2 is left in column 2. Y... | correct | K: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].feedback.byKey.m-row1 | You used row 1, so its 2 in column 1 put $-6x$ back into row 3. Only the pivot row has ... | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].feedback.byKey.m-plain | You subtracted row 2 once, leaving a 2 in column 2. The multiplier is 3. | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].hints[0] | Which row has a 0 in column 1 and the pivot in column 2? | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].hints[1] | Row 2 is the pivot row for column 2. | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].hints[2] | $R_3 - 3R_2$: $(0, 3, 0 \mid 9) - 3(0, 1, -1 \mid 4) = (0, 0, 3 \mid -3)$. | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].feedback.correct | $R_3 - 3R_2 = (0, 0, 3 \mid -3)$. The matrix is triangular. | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].feedback.generic | Not quite right. Use the row that holds the pivot of column 2. | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[6].explain.text | Row 2 starts with 0, so subtracting it leaves column 1 alone. Row 1 starts with 2, so i... | correct | D: l1 s6 |
| l1-one-pivot-at-a-time | screens[7].prose | You worked column by column. For each pivot $a_{jj}$ and each row $i$ below it, using t... | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].widget.options[pivot] | correct option: Row 2, the pivot row | correct | K: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].widget.options[top] | wrong option: Row 1, because it is the top row / why: You reached for row 1. Its entry ... | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].widget.options[match] | wrong option: Any row with the same entry in column 2 / why: You looked for a matching ... | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].hints[0] | On the trap screen, which row kept column 1 clear? | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].hints[1] | Row 2 starts with 0 after column 1 is done. It is the pivot row for column 2. | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].feedback.correct | The pivot row: row 2 for column 2. | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].feedback.generic | Not quite right. Think about which row has zeros to the left of the pivot. | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[7].explain.text | The pivot row has zeros in every column cleared so far. Subtracting it from a row below... | correct | D: l1 s7 |
| l1-one-pivot-at-a-time | screens[8].prose | On the plane, the new line always passed through the crossing. Here is why a step $R_i ... | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].widget.lines[0] | Suppose $\mathbf{x}$ solves equations $i$ and $j$ of the old system. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].widget.lines[1] | Then $\mathbf{x}$ solves equation $i$ minus $\ell$ times equation $j$: equals minus equ... | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].widget.lines[2] | So every solution of the old system solves the new one. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].widget.lines[3] | Going back, old equation $i$ is new equation $i$ plus $\ell$ times equation $j$. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].widget.lines[4] | So every solution of the new system solves the old one, and the solutions match. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].widget.answer | order d1 d2 d3 d4 d5 | correct | K: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].hints[0] | Start from a solution of the old system. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].hints[1] | Show old solutions solve the new system, then undo the step to show the reverse. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].feedback.correct | Each direction uses one step: subtract to go forward, add back to return. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].feedback.generic | Not quite right. Prove old to new first, then new to old. | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[8].explain.text | Subtracting equal amounts from both sides keeps an equation true, so old solutions surv... | correct | D: l1 s8 |
| l1-one-pivot-at-a-time | screens[9].prose | A share worth £100 will be worth £80, £100 or £120 next month. You hold $b$ bonds payin... | correct | D: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].canvas.state.caption | Each row is one state of the world: share at £80, £100 or £120. | correct | D: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].widget.rows[0][0] | key 0: Column 1 should be clear: $\ell_{31} = 1/1 = 1$, and $1 - 1 = 0$. | correct | K: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].widget.rows[0][1] | key 0: Your share entry is not 0. After column 1, row 3 is $(0, 40, 20 \mid 40)$; take ... | correct | K: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].widget.rows[0][2] | key 20: Check the call entry. Rows 1 and 2 have 0 there, so the 20 never changes. | correct | K: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].widget.rows[0][3] | key 20: Check the right side: $50 - 10 = 40$, then $40 - 2 \times 10 = 20$. | correct | K: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].hints[0] | Clear column 1 with row 1, then column 2 with row 2. | correct | D: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].hints[1] | After column 1, rows 2 and 3 are $(0, 20, 0 \mid 10)$ and $(0, 40, 20 \mid 40)$. | correct | D: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].hints[2] | $\ell_{32} = 40/20 = 2$, and $(0, 40, 20 \mid 40) - 2(0, 20, 0 \mid 10) = (0, 0, 20 \mi... | correct | D: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].feedback.correct | The last row is $(0, 0, 20 \mid 20)$, so $20c = 20$. | correct | D: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].feedback.generic | Not quite right. Clear column 1 first, then use the new row 2 on row 3. | correct | D: l1 s9 |
| l1-one-pivot-at-a-time | screens[9].explain.text | $\ell_{21} = \ell_{31} = 1$, then $\ell_{32} = 40/20 = 2$. The last row says $20c = 20$... | correct | recomputed (b, s, c) = (-30, 0.5, 1); "next lesson" is l2 back substitution in the level map, the method that finishes it |
| l1-one-pivot-at-a-time | quiz[0].prose | Elimination starts on $$\mathbf{A} = \begin{pmatrix} 3 & -1 & 2 \\ -6 & 4 & 1 \\ 9 & 1 ... | correct | D: l1 q0 |
| l1-one-pivot-at-a-time | quiz[0].widget.options[right] | correct option: $-2$ | correct | K: l1 q0 |
| l1-one-pivot-at-a-time | quiz[0].widget.options[sign] | wrong option: $2$ / why: You dropped the sign of $-6$. The multiplier is $-6/3$, and $R... | correct | D: l1 q0 |
| l1-one-pivot-at-a-time | quiz[0].widget.options[inv] | wrong option: $-\tfrac{1}{2}$ / why: You divided the pivot by the entry. The multiplier... | correct | D: l1 q0 |
| l1-one-pivot-at-a-time | quiz[0].widget.options[entry] | wrong option: $-6$ / why: You used the entry itself. Six copies of row 1 overshoot; div... | correct | D: l1 q0 |
| l1-one-pivot-at-a-time | quiz[0].feedback.correct | $\ell_{21} = -6/3 = -2$. | correct | D: l1 q0 |
| l1-one-pivot-at-a-time | quiz[0].feedback.generic | Not quite right. Divide the entry below the pivot by the pivot. | correct | D: l1 q0 |
| l1-one-pivot-at-a-time | quiz[0].explain.text | The entry to clear is $-6$ and the pivot is 3, so $\ell_{21} = -2$. Then $R_2 - (-2)R_1... | correct | D: l1 q0 |
| l1-one-pivot-at-a-time | quiz[1].prose | Elimination starts on $$\mathbf{A} = \begin{pmatrix} 2 & 1 & 3 \\ 4 & -1 & 1 \\ 0 & 5 &... | correct | D: l1 q1 |
| l1-one-pivot-at-a-time | quiz[1].widget.options[none] | correct option: Nothing: $\ell_{31} = 0$, so row 3 stays as it is | correct | K: l1 q1 |
| l1-one-pivot-at-a-time | quiz[1].widget.options[sub] | wrong option: Subtract row 1 once / why: You subtracted row 1 anyway. That turns the 0 ... | correct | D: l1 q1 |
| l1-one-pivot-at-a-time | quiz[1].widget.options[swap] | wrong option: Swap it to the top / why: You moved the zero row up. The pivot 2 is fine ... | correct | D: l1 q1 |
| l1-one-pivot-at-a-time | quiz[1].feedback.correct | The entry is already 0, so the multiplier is $0/2 = 0$. | correct | D: l1 q1 |
| l1-one-pivot-at-a-time | quiz[1].feedback.generic | Not quite right. Look at the entry below the pivot in row 3. | correct | D: l1 q1 |
| l1-one-pivot-at-a-time | quiz[1].explain.text | Row 3 already has no $x$: $\ell_{31} = 0/2 = 0$. Subtracting zero copies of row 1 chang... | correct | D: l1 q1 |
| l1-one-pivot-at-a-time | quiz[2].prose | Column 1 is already clear: $$\left[\begin{array}{rrr} 1 & 2 & 1 \\ 0 & 2 & -1 \\ 0 & 6 ... | correct | D: l1 q2 |
| l1-one-pivot-at-a-time | quiz[2].widget.options[right] | correct option: $R_3 - 3R_2$ | correct | K: l1 q2 |
| l1-one-pivot-at-a-time | quiz[2].widget.options[row1] | wrong option: $R_3 - 3R_1$ / why: You used row 1, which clears the 6 but puts $-3x$ bac... | correct | D: l1 q2 |
| l1-one-pivot-at-a-time | quiz[2].widget.options[plain] | wrong option: $R_3 - R_2$ / why: You subtracted one copy of row 2. That leaves 4 in col... | correct | D: l1 q2 |
| l1-one-pivot-at-a-time | quiz[2].widget.options[inv] | wrong option: $R_3 - \tfrac{1}{3}R_2$ / why: You divided the pivot by the entry. The mu... | correct | D: l1 q2 |
| l1-one-pivot-at-a-time | quiz[2].feedback.correct | $\ell_{32} = 6/2 = 3$, using the pivot row. | correct | D: l1 q2 |
| l1-one-pivot-at-a-time | quiz[2].feedback.generic | Not quite right. Use row 2, the pivot row, with multiplier entry over pivot. | correct | D: l1 q2 |
| l1-one-pivot-at-a-time | quiz[2].explain.text | The pivot of column 2 is the 2 in row 2. The multiplier is $6/2 = 3$, so $R_3 - 3R_2 = ... | correct | D: l1 q2 |
| l1-one-pivot-at-a-time | quiz[3].prose | The point $(x, y, z) = (1, 1, 1)$ solves a system. You replace equation 2 with equation... | correct | D: l1 q3 |
| l1-one-pivot-at-a-time | quiz[3].widget.options[yes] | correct option: Yes, always | correct | K: l1 q3 |
| l1-one-pivot-at-a-time | quiz[3].widget.options[no] | wrong option: No, the new equation has different numbers / why: You compared the number... | correct | D: l1 q3 |
| l1-one-pivot-at-a-time | quiz[3].widget.options[depends] | wrong option: Only if the multiplier is 1 / why: You expected only plain subtraction to... | correct | D: l1 q3 |
| l1-one-pivot-at-a-time | quiz[3].feedback.correct | A row operation never changes the solutions. | correct | D: l1 q3 |
| l1-one-pivot-at-a-time | quiz[3].feedback.generic | Not quite right. Ask whether equal things minus equal things stay equal. | correct | D: l1 q3 |
| l1-one-pivot-at-a-time | quiz[3].explain.text | At $(1, 1, 1)$ equation 2 and 4 times equation 1 are both true. Their difference is tru... | correct | D: l1 q3 |
| l1-one-pivot-at-a-time | summary.ideas[0] | Subtracting a multiple of one equation from another keeps every solution. | correct | D: l1 |
| l1-one-pivot-at-a-time | summary.ideas[1] | The multiplier is the entry to clear over the current pivot: $\ell_{ij} = a_{ij}/a_{jj}$. | correct | D: l1 |
| l1-one-pivot-at-a-time | summary.ideas[2] | Clear each column below its pivot with the pivot row, left to right, until the matrix i... | correct | D: l1 |
| l1-one-pivot-at-a-time | summary.formula | \ell_{ij} = \dfrac{a_{ij}}{a_{jj}}, \qquad R_i \to R_i - \ell_{ij} R_j / Use the pivot ... | correct | D: l1 |
| l1-one-pivot-at-a-time | summary.trap | Clearing an entry with a row other than the pivot row brings back an unknown you alread... | correct | D: l1 |
| l2-back-substitution | objectives[0] | Solve a triangular system from the bottom up. | correct | D: l2 |
| l2-back-substitution | screens[0].prose | Elimination left this system, with the right side after the bar. The zeros mean some eq... | correct | D: l2 s0 |
| l2-back-substitution | screens[0].canvas.state.caption | $2x + y + z = 6$, $\;y - z = 4$, $\;3z = -3$ | correct | D: l2 s0 |
| l2-back-substitution | screens[0].widget.answer | key ['A-2-2'] | correct | K: l2 s0 |
| l2-back-substitution | screens[0].feedback.byKey.A-0-0 | You started at the top. Row 1 holds $x$, $y$ and $z$, so dividing by 2 gives $x$ only i... | correct | D: l2 s0 |
| l2-back-substitution | screens[0].feedback.byKey.A-1-1 | Row 2 holds $y$ and $z$ together. It gives $y$ only once $z$ is known. | correct | D: l2 s0 |
| l2-back-substitution | screens[0].feedback.byKey.b-2-0 | That is the right side of row 3. You divide it by the coefficient of $z$. | correct | D: l2 s0 |
| l2-back-substitution | screens[0].hints[0] | Which equation has only one unknown in it? | correct | D: l2 s0 |
| l2-back-substitution | screens[0].hints[1] | Row 3 has zeros in columns 1 and 2. | correct | D: l2 s0 |
| l2-back-substitution | screens[0].hints[2] | Row 3 says $3z = -3$. Divide by the 3. | correct | D: l2 s0 |
| l2-back-substitution | screens[0].feedback.correct | Row 3 says $3z = -3$, so one division gives $z$. | correct | D: l2 s0 |
| l2-back-substitution | screens[0].feedback.generic | Not quite right. Find the row with a single unknown. | correct | D: l2 s0 |
| l2-back-substitution | screens[0].explain.text | Row 3 reads $3z = -3$, one unknown, so $z = -1$ after one division. Rows 1 and 2 each h... | correct | D: l2 s0 |
| l2-back-substitution | screens[1].prose | Now you know $z = -1$. Row 2 says $y - z = 4$. | correct | D: l2 s1 |
| l2-back-substitution | screens[1].canvas.state.caption | $z = -1$ | correct | D: l2 s1 |
| l2-back-substitution | screens[1].widget.answer | key 3; accept line: 3 exactly. | correct | K: l2 s1 |
| l2-back-substitution | screens[1].widget.wrong[sign] | slip 5: You took $z$ away from 4. Moving $-z$ across gives $y = 4 + z = 4 - 1$. | correct | S: l2 s1 |
| l2-back-substitution | screens[1].widget.wrong[ignore] | slip 4: You left $z$ out of row 2. It is $-1$, and it still counts. | correct | S: l2 s1 |
| l2-back-substitution | screens[1].hints[0] | Put $z = -1$ into $y - z = 4$. | correct | D: l2 s1 |
| l2-back-substitution | screens[1].hints[1] | Row 2 has a 1 under $y$ and a $-1$ under $z$. | correct | D: l2 s1 |
| l2-back-substitution | screens[1].hints[2] | $y - (-1) = 4$, so $y + 1 = 4$. | correct | D: l2 s1 |
| l2-back-substitution | screens[1].feedback.correct | $y - (-1) = 4$ gives $y = 3$. | correct | D: l2 s1 |
| l2-back-substitution | screens[1].feedback.generic | Not quite right. Replace $z$ with $-1$, then solve for $y$. | correct | D: l2 s1 |
| l2-back-substitution | screens[1].explain.text | $y - (-1) = 4$, so $y + 1 = 4$ and $y = 3$. Knowing $z$ turned row 2 into an equation i... | correct | D: l2 s1 |
| l2-back-substitution | screens[2].prose | Now $y = 3$ and $z = -1$. Row 1 says $2x + y + z = 6$. | correct | D: l2 s2 |
| l2-back-substitution | screens[2].canvas.state.caption | $z = -1$, $\;y = 3$ | correct | D: l2 s2 |
| l2-back-substitution | screens[2].widget.answer | key 2; accept line: 2 exactly. | correct | K: l2 s2 |
| l2-back-substitution | screens[2].widget.wrong[nodiv] | slip 4: You found $2x = 4$ and stopped. Divide by the pivot 2. | correct | S: l2 s2 |
| l2-back-substitution | screens[2].widget.wrong[zsign] | slip 1: You used $z = +1$. With $z = -1$, row 1 is $2x + 3 - 1 = 6$. | correct | S: l2 s2 |
| l2-back-substitution | screens[2].widget.wrong[ignore] | slip 3: You divided 6 by 2 and dropped $y$ and $z$. They are known now, so put them in. | correct | S: l2 s2 |
| l2-back-substitution | screens[2].hints[0] | Put both known values into row 1. | correct | D: l2 s2 |
| l2-back-substitution | screens[2].hints[1] | Row 1 has $2x$, then $y$ and $z$ with coefficient 1. | correct | D: l2 s2 |
| l2-back-substitution | screens[2].hints[2] | $2x + 3 - 1 = 6$, so $2x = 4$. | correct | D: l2 s2 |
| l2-back-substitution | screens[2].feedback.correct | $2x + 3 + (-1) = 6$, so $x = 2$. | correct | D: l2 s2 |
| l2-back-substitution | screens[2].feedback.generic | Not quite right. Substitute $y$ and $z$, then divide by the pivot 2. | correct | D: l2 s2 |
| l2-back-substitution | screens[2].explain.text | You solved from the bottom up, putting each value into the row above. This is **back su... | correct | D: l2 s2 |
| l2-back-substitution | screens[3].prose | A new triangular system: $x + 2y - z = -3$, $\;2y + 3z = 4$, $\;4z = 8$. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].widget.lines[0] | Row 3: $4z = 8$, so $z = 2$. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].widget.lines[1] | Row 2: $2y + 3(2) = 4$, so $2y = -2$ and $y = -1$. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].widget.lines[2] | Row 1: $x + 2(-1) - 2 = -3$, so $x = 1$. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].widget.lines[3] | The solution is $(x, y, z) = (1, -1, 2)$. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].widget.answer | order o1 o2 o3 o4 | correct | K: l2 s3 |
| l2-back-substitution | screens[3].hints[0] | Each step needs the values found before it. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].hints[1] | Start with the row that has two zeros. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].hints[2] | Row 3 first, then row 2, then row 1. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].feedback.correct | Bottom row first, then each row above uses what you found. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].feedback.generic | Not quite right. A step can only use values already found. | correct | D: l2 s3 |
| l2-back-substitution | screens[3].explain.text | Row 3 needs nothing, row 2 needs $z$, and row 1 needs $y$ and $z$. So the order is forc... | correct | D: l2 s3 |
| l2-back-substitution | screens[4].prose | Some systems have their zeros above the diagonal instead: $2x = 6$, $\;x + y = 5$, $\;x... | correct | D: l2 s4 |
| l2-back-substitution | screens[4].widget.answer | key -1; accept line: $-1$ exactly. | correct | K: l2 s4 |
| l2-back-substitution | screens[4].widget.wrong[zero] | slip 0: You read row 3 as $z = 0$, but it still holds $x$ and $y$. Here the top row has... | correct | S: l2 s4 |
| l2-back-substitution | screens[4].widget.wrong[sign] | slip 1: You found $z = 1$. Row 3 is $3 - 2 + z = 0$, so $z = -1$. | correct | S: l2 s4 |
| l2-back-substitution | screens[4].hints[0] | Which row has a single unknown now? | correct | D: l2 s4 |
| l2-back-substitution | screens[4].hints[1] | Row 1 has zeros after its first entry. | correct | D: l2 s4 |
| l2-back-substitution | screens[4].hints[2] | $x = 3$ from row 1, then $y = 2$ from row 2, then $3 - 2 + z = 0$. | correct | D: l2 s4 |
| l2-back-substitution | screens[4].feedback.correct | $x = 3$, $y = 2$, and then $z = -1$. | correct | D: l2 s4 |
| l2-back-substitution | screens[4].feedback.generic | Not quite right. Start from the row with one unknown, here the top. | correct | D: l2 s4 |
| l2-back-substitution | screens[4].explain.text | Here the top row has one unknown: $x = 3$, then $y = 2$, then $3 - 2 + z = 0$ gives $z ... | correct | D: l2 s4 |
| l2-back-substitution | screens[5].prose | Row 3 of $x - y + 2z = -2$, $\;3y - z = 5$, $\;2z = -4$ gave $z = -2$. A classmate want... | correct | D: l2 s5 |
| l2-back-substitution | screens[5].widget.states.s0.ops[m-row1] | Put $z = -2$ into row 1 -> m-row1: You went to row 1 next, but it still holds $x$ and $... | correct | K: l2 s5 |
| l2-back-substitution | screens[5].widget.states.s0.ops[s1] | Put $z = -2$ into row 2 -> s1 | correct | K: l2 s5 |
| l2-back-substitution | screens[5].widget.states.s0.ops[m-top] | Solve row 1 for $x$ -> m-top: You solved row 1 first, so $x$ is stuck in terms of $y$ a... | correct | K: l2 s5 |
| l2-back-substitution | screens[5].widget.states.s1.ops[s2] | Put $y = 1$ and $z = -2$ into row 1 -> s2 | correct | K: l2 s5 |
| l2-back-substitution | screens[5].feedback.byKey.m-row1 | You put $z$ into row 1 and were left with $x - y = 2$: two unknowns in one equation. Ro... | correct | D: l2 s5 |
| l2-back-substitution | screens[5].feedback.byKey.m-top | You solved the top row first, so $x$ came out as $-2 + y - 2z$. Without $y$ that is not... | correct | D: l2 s5 |
| l2-back-substitution | screens[5].hints[0] | Which row has exactly one unknown left once $z$ is known? | correct | D: l2 s5 |
| l2-back-substitution | screens[5].hints[1] | Row 2 holds only $y$ and $z$. | correct | D: l2 s5 |
| l2-back-substitution | screens[5].hints[2] | Row 2: $3y + 2 = 5$, so $y = 1$. Then row 1 gives $x = 3$. | correct | D: l2 s5 |
| l2-back-substitution | screens[5].feedback.correct | $y = 1$ from row 2, then $x = 3$ from row 1. | correct | D: l2 s5 |
| l2-back-substitution | screens[5].feedback.generic | Not quite right. Use the row just above the one you solved. | correct | D: l2 s5 |
| l2-back-substitution | screens[5].explain.text | Row 1 has two unknowns left after $z$ goes in, so it cannot finish. Row 2 has one, so i... | correct | D: l2 s5 |
| l2-back-substitution | screens[6].prose | How much work was back substitution? Count every product $u_{ij}x_j$ and every division... | correct | D: l2 s6 |
| l2-back-substitution | screens[6].canvas.state.caption | $2x + y + z = 6$, $\;y - z = 4$, $\;3z = -3$ | correct | D: l2 s6 |
| l2-back-substitution | screens[6].widget.answer | key 6; accept line: 6: one for row 3, two for row 2, three for row 1. | correct | K: l2 s6 |
| l2-back-substitution | screens[6].widget.wrong[perrow] | slip 3: You counted 3: one per row, or the products alone, $0 + 1 + 2$. Count both: eac... | correct | S: l2 s6 |
| l2-back-substitution | screens[6].widget.wrong[full] | slip 9: You counted all nine entries. The zeros below the diagonal never get used. | correct | S: l2 s6 |
| l2-back-substitution | screens[6].hints[0] | Row 3 needs one division. What does row 2 need? | correct | D: l2 s6 |
| l2-back-substitution | screens[6].hints[1] | Row 1 multiplies two known values by their entries, then divides. | correct | D: l2 s6 |
| l2-back-substitution | screens[6].hints[2] | Row 3: 1. Row 2: 1 product and 1 division. Row 1: 2 products and 1 division. | correct | D: l2 s6 |
| l2-back-substitution | screens[6].feedback.correct | $1 + 2 + 3 = 6$ operations. | correct | D: l2 s6 |
| l2-back-substitution | screens[6].feedback.generic | Not quite right. Count row by row, from the bottom. | correct | D: l2 s6 |
| l2-back-substitution | screens[6].explain.text | Row 3 costs 1, row 2 costs 2, row 1 costs 3. The row $k$ from the bottom costs $k$: $k ... | correct | D: l2 s6 |
| l2-back-substitution | screens[7].prose | You found the last unknown first, then moved up one row at a time. With pivots $u_{ii}$... | correct | D: l2 s7 |
| l2-back-substitution | screens[7].widget.options[piv] | correct option: Every pivot $u_{ii}$ is non-zero | correct | K: l2 s7 |
| l2-back-substitution | screens[7].widget.options[above] | wrong option: Every entry above the diagonal is non-zero / why: You looked at the entri... | correct | D: l2 s7 |
| l2-back-substitution | screens[7].widget.options[rhs] | wrong option: The right side $\mathbf{c}$ has no zeros / why: A zero on the right side ... | correct | D: l2 s7 |
| l2-back-substitution | screens[7].hints[0] | Which operation in the formula can fail? | correct | D: l2 s7 |
| l2-back-substitution | screens[7].hints[1] | You cannot divide by zero, and each row divides by $u_{ii}$. | correct | D: l2 s7 |
| l2-back-substitution | screens[7].feedback.correct | Each step divides by a pivot, so no pivot may be zero. | correct | D: l2 s7 |
| l2-back-substitution | screens[7].feedback.generic | Not quite right. Look for the division in the formula. | correct | D: l2 s7 |
| l2-back-substitution | screens[7].explain.text | Every row ends by dividing by its pivot. Zeros elsewhere only skip a product. A zero pi... | correct | D: l2 s7 |
| l2-back-substitution | screens[8].prose | Row $k$ from the bottom needs $k - 1$ products and one division: $k$ operations. So $n$... | correct | D: l2 s8 |
| l2-back-substitution | screens[8].widget.answer | key \frac{n(n+1)}{2} | correct | K: l2 s8 |
| l2-back-substitution | screens[8].widget.wrong[square] | slip n^2: You counted a full $n$ by $n$ square. Only the triangle on and above the diag... | correct | S: l2 s8 |
| l2-back-substitution | screens[8].widget.wrong[pairs] | slip n(n+1): You found $2S = n(n + 1)$ and stopped. Halve it to get $S$. | correct | S: l2 s8 |
| l2-back-substitution | screens[8].widget.wrong[lin] | slip n: You counted one operation per row. Row $k$ from the bottom costs $k$. | correct | S: l2 s8 |
| l2-back-substitution | screens[8].hints[0] | Check your formula at $n = 3$: it should give 6. | correct | D: l2 s8 |
| l2-back-substitution | screens[8].hints[1] | Each column adds to $n + 1$, and there are $n$ columns. That total is $2S$. | correct | D: l2 s8 |
| l2-back-substitution | screens[8].feedback.correct | $1 + 2 + \dots + n = \tfrac{n(n+1)}{2}$. | correct | D: l2 s8 |
| l2-back-substitution | screens[8].feedback.generic | Not quite right. Your formula should give 6 at $n = 3$. | correct | D: l2 s8 |
| l2-back-substitution | screens[8].explain.text | $n$ columns of $n + 1$ make $2S$, so $S = \tfrac{n(n+1)}{2}$, about $\tfrac{n^2}{2}$. E... | correct | operation counts by instrumented loops in the concepts script: n(n+1)/2 and (n^3 - n)/3; 500,500 against 333,333,000 at n = 1000 |
| l2-back-substitution | screens[9].prose | A desk must add delta 1,250, gamma 700 and vega £8,000. It can trade shares, a 3-month ... | correct | D: l2 s9 |
| l2-back-substitution | screens[9].canvas.state.caption | Per contract. Vega is in £ per volatility point. | correct | D: l2 s9 |
| l2-back-substitution | screens[9].widget.rows[0][1] | key 150: Clear vega first: $\ell_{32} = 20/4 = 5$, so $40 - 5 \times 2 = 30$ and $8000 ... | correct | K: l2 s9 |
| l2-back-substitution | screens[9].widget.rows[1][1] | key 100: Gamma row: $4n_A + 2(150) = 700$, so $4n_A = 400$. | correct | K: l2 s9 |
| l2-back-substitution | screens[9].widget.rows[2][1] | key -12000: Delta row: $s + 50(100) + 55(150) = 1250$, so $s = 1250 - 13250$. Negative ... | correct | K: l2 s9 |
| l2-back-substitution | screens[9].hints[0] | The vega row minus 5 times the gamma row clears the 20. | correct | D: l2 s9 |
| l2-back-substitution | screens[9].hints[1] | After that step the vega row reads $30 n_B = 4500$. | correct | D: l2 s9 |
| l2-back-substitution | screens[9].hints[2] | $n_B = 150$. Gamma: $4n_A + 300 = 700$. Delta: $s + 5000 + 8250 = 1250$. | correct | D: l2 s9 |
| l2-back-substitution | screens[9].feedback.correct | 150 of B, 100 of A, and sell 12,000 shares. | correct | D: l2 s9 |
| l2-back-substitution | screens[9].feedback.generic | Not quite right. Clear vega with gamma, then work up from call B. | correct | D: l2 s9 |
| l2-back-substitution | screens[9].explain.text | One step, vega minus 5 times gamma, leaves $30n_B = 4500$, so $n_B = 150$. Back substit... | correct | D: l2 s9 |
| l2-back-substitution | quiz[0].prose | Solve $2x + y - z = 3$, $\;3y + z = 5$, $\;2z = 4$. | correct | D: l2 q0 |
| l2-back-substitution | quiz[0].widget.answer | key 2; accept line: 2: $z = 2$, $y = 1$, then $2x + 1 - 2 = 3$. | correct | K: l2 q0 |
| l2-back-substitution | quiz[0].widget.wrong[nodiv] | slip 4: You reached $2x = 4$. Divide by the pivot 2. | correct | S: l2 q0 |
| l2-back-substitution | quiz[0].widget.wrong[zsign] | slip 0: You used $z = -2$ in row 1. Row 3 gives $z = +2$. | correct | S: l2 q0 |
| l2-back-substitution | quiz[0].feedback.correct | $z = 2$, $y = 1$, and $x = 2$. | correct | D: l2 q0 |
| l2-back-substitution | quiz[0].feedback.generic | Not quite right. Find $z$, then $y$, then $x$. | correct | D: l2 q0 |
| l2-back-substitution | quiz[0].explain.text | Row 3 gives $z = 2$. Row 2: $3y + 2 = 5$, so $y = 1$. Row 1: $2x + 1 - 2 = 3$, so $x = 2$. | correct | D: l2 q0 |
| l2-back-substitution | quiz[1].prose | A triangular system has 5 unknowns and no zero pivots. | correct | D: l2 q1 |
| l2-back-substitution | quiz[1].widget.answer | key 15; accept line: 15: $1 + 2 + 3 + 4 + 5$. | correct | K: l2 q1 |
| l2-back-substitution | quiz[1].widget.wrong[sq] | slip 25: You counted a full 5 by 5 square. Only the upper triangle is used. | correct | S: l2 q1 |
| l2-back-substitution | quiz[1].widget.wrong[lin] | slip 5: You counted one per row. Row $k$ from the bottom costs $k$. | correct | S: l2 q1 |
| l2-back-substitution | quiz[1].feedback.correct | $\tfrac{5 \times 6}{2} = 15$. | correct | D: l2 q1 |
| l2-back-substitution | quiz[1].feedback.generic | Not quite right. Row $k$ from the bottom costs $k$ operations. | correct | D: l2 q1 |
| l2-back-substitution | quiz[1].explain.text | The rows cost 1, 2, 3, 4 and 5 from the bottom. That adds to $\tfrac{5 \times 6}{2} = 15$. | correct | D: l2 q1 |
| l2-back-substitution | quiz[2].prose | Solve $3x = 6$, $\;2x + y = 7$, $\;x - y + 2z = 1$. | correct | D: l2 q2 |
| l2-back-substitution | quiz[2].widget.answer | key 1; accept line: 1: $x = 2$, $y = 3$, then $2 - 3 + 2z = 1$. | correct | K: l2 q2 |
| l2-back-substitution | quiz[2].widget.wrong[alone] | slip 0.5: You solved row 3 as $2z = 1$, dropping $x$ and $y$. Find them from the rows a... | correct | S: l2 q2 |
| l2-back-substitution | quiz[2].widget.wrong[sign] | slip -1: You found $z = -1$. Row 3 is $2 - 3 + 2z = 1$, so $2z = 2$. | correct | S: l2 q2 |
| l2-back-substitution | quiz[2].feedback.correct | $x = 2$, $y = 3$, so $2z = 2$ and $z = 1$. | correct | D: l2 q2 |
| l2-back-substitution | quiz[2].feedback.generic | Not quite right. Here the top row has one unknown; start there. | correct | D: l2 q2 |
| l2-back-substitution | quiz[2].explain.text | The zeros sit above the diagonal, so we go top down. $x = 2$, then $4 + y = 7$ gives $y... | correct | D: l2 q2 |
| l2-back-substitution | quiz[3].prose | You are back-substituting in $x + y + z = 6$, $\;2y + z = 7$, $\;3z = 9$, and have $z =... | correct | D: l2 q3 |
| l2-back-substitution | quiz[3].widget.options[r2] | correct option: $2y + z = 7$, which gives $y = 2$ | correct | K: l2 q3 |
| l2-back-substitution | quiz[3].widget.options[r1] | wrong option: $x + y + z = 6$, which gives $x = 3$ / why: You put $z$ into row 1 and se... | correct | D: l2 q3 |
| l2-back-substitution | quiz[3].widget.options[r3] | wrong option: $3z = 9$ again, which checks $z$ / why: You went back to row 3. It has no... | correct | D: l2 q3 |
| l2-back-substitution | quiz[3].feedback.correct | Row 2 has one unknown once $z$ is known. | correct | D: l2 q3 |
| l2-back-substitution | quiz[3].feedback.generic | Not quite right. Pick the row that has exactly one unknown left. | correct | D: l2 q3 |
| l2-back-substitution | quiz[3].explain.text | With $z = 3$, row 2 reads $2y + 3 = 7$, so $y = 2$. Only then does row 1 give $x = 1$. | correct | D: l2 q3 |
| l2-back-substitution | summary.ideas[0] | A triangular system always has one equation with a single unknown; start there. | correct | D: l2 |
| l2-back-substitution | summary.ideas[1] | Each value you find turns the next row up into an equation in one unknown. | correct | D: l2 |
| l2-back-substitution | summary.ideas[2] | Back substitution costs about $n^2/2$ operations, far less than the $n^3/3$ of eliminat... | correct | D: l2 |
| l2-back-substitution | summary.formula | x_i = \dfrac{c_i - \sum_{j > i} u_{ij} x_j}{u_{ii}} / Work from $i = n$ up to $i = 1$; ... | correct | D: l2 |
| l2-back-substitution | summary.trap | Putting a value into the top row too early leaves two unknowns in one equation. | correct | D: l2 |
| l3-factorisation | objectives[0] | Record the elimination steps as $A = LU$. | correct | D: l3 |
| l3-factorisation | screens[0].prose | In lesson 1, three steps turned $\mathbf{A}$ into $\mathbf{U}$: $R_2 - 2R_1$, then $R_3... | correct | D: l3 s0 |
| l3-factorisation | screens[0].widget.rows[0][0] | key 4: You subtracted again. Undoing $R_2 - 2R_1$ adds 2 copies back: $0 + 2 \times 2 =... | correct | K: l3 s0 |
| l3-factorisation | screens[0].widget.rows[0][1] | key 3: Check the middle entry: $1 + 2 \times 1 = 3$. | correct | K: l3 s0 |
| l3-factorisation | screens[0].widget.rows[0][2] | key 1: Check the last entry: $-1 + 2 \times 1 = 1$. | correct | K: l3 s0 |
| l3-factorisation | screens[0].hints[0] | To undo taking 2 copies away, put 2 copies back. | correct | D: l3 s0 |
| l3-factorisation | screens[0].hints[1] | Row 1 is $(2, 1, 1)$ and row 2 of $\mathbf{U}$ is $(0, 1, -1)$. | correct | D: l3 s0 |
| l3-factorisation | screens[0].hints[2] | $(0, 1, -1) + 2(2, 1, 1) = (4, 3, 1)$. | correct | D: l3 s0 |
| l3-factorisation | screens[0].feedback.correct | $(0, 1, -1) + 2(2, 1, 1) = (4, 3, 1)$. | correct | D: l3 s0 |
| l3-factorisation | screens[0].feedback.generic | Not quite right. Add 2 copies of row 1 to row 2 of $\mathbf{U}$. | correct | D: l3 s0 |
| l3-factorisation | screens[0].explain.text | Undoing a subtraction adds. Row 2 of $\mathbf{A}$ is row 2 of $\mathbf{U}$ plus 2 copie... | correct | D: l3 s0 |
| l3-factorisation | screens[1].prose | Row 3 took two steps: first $R_3 - (-1)R_1$, then $R_3 - 3R_2$ using the new row 2. Und... | correct | D: l3 s1 |
| l3-factorisation | screens[1].widget.rows[0][1] | key -1: You used $+1$ for row 1. That gives a first entry of $+2$, but $a_{31} = -2$. T... | correct | K: l3 s1 |
| l3-factorisation | screens[1].widget.rows[1][1] | key 3: Undo $R_3 - 3R_2$ by adding 3 copies of row 2 of $\mathbf{U}$. | correct | K: l3 s1 |
| l3-factorisation | screens[1].widget.rows[2][1] | key 1: Row 3 of $\mathbf{U}$ itself is in the mix once. | correct | K: l3 s1 |
| l3-factorisation | screens[1].hints[0] | Undo the last step first: add 3 copies of row 2. | correct | D: l3 s1 |
| l3-factorisation | screens[1].hints[1] | The first entry of row 3 of $\mathbf{A}$ is $-2$, and only row 1 of $\mathbf{U}$ has an... | correct | D: l3 s1 |
| l3-factorisation | screens[1].hints[2] | $-1(2, 1, 1) + 3(0, 1, -1) + 1(0, 0, 3) = (-2, 2, -1)$. | correct | D: l3 s1 |
| l3-factorisation | screens[1].feedback.correct | $-1$ of row 1, 3 of row 2 and 1 of row 3. | correct | D: l3 s1 |
| l3-factorisation | screens[1].feedback.generic | Not quite right. Undo each step, adding back what it took away. | correct | D: l3 s1 |
| l3-factorisation | screens[1].explain.text | Row 3 of $\mathbf{A}$ is $-1$ times row 1, plus 3 times row 2, plus row 3 of $\mathbf{U... | correct | D: l3 s1 |
| l3-factorisation | screens[2].prose | Collect the amounts in a matrix $\mathbf{L}$. Row $i$ holds the copies of each row of $... | correct | D: l3 s2 |
| l3-factorisation | screens[2].widget.rows[0][1] | key 2: Row 2 of $\mathbf{A}$ is 2 copies of row 1 of $\mathbf{U}$ plus row 2, so $\ell_... | correct | K: l3 s2 |
| l3-factorisation | screens[2].widget.rows[1][1] | key -1: Row 3 used $-1$ copies of row 1 of $\mathbf{U}$: the multiplier $\ell_{31} = -1... | correct | K: l3 s2 |
| l3-factorisation | screens[2].widget.rows[2][1] | key 3: Row 3 used 3 copies of row 2 of $\mathbf{U}$, so $\ell_{32} = 3$. | correct | K: l3 s2 |
| l3-factorisation | screens[2].hints[0] | Row 2 of $\mathbf{A}$ used 2 copies of row 1 of $\mathbf{U}$. | correct | D: l3 s2 |
| l3-factorisation | screens[2].hints[1] | The gaps sit below the diagonal, where the multipliers go. | correct | D: l3 s2 |
| l3-factorisation | screens[2].hints[2] | Row 2 of $\mathbf{L}$ is $(2, 1, 0)$ and row 3 is $(-1, 3, 1)$. | correct | D: l3 s2 |
| l3-factorisation | screens[2].feedback.correct | $\ell_{21} = 2$, $\ell_{31} = -1$, $\ell_{32} = 3$. | correct | D: l3 s2 |
| l3-factorisation | screens[2].feedback.generic | Not quite right. Each gap is the multiplier you used for that entry. | correct | D: l3 s2 |
| l3-factorisation | screens[2].explain.text | $\mathbf{L}$ has 1s on its diagonal and the multipliers below it. It is **lower triangu... | correct | D: l3 s2 |
| l3-factorisation | screens[3].prose | Check the factorisation by multiplying. Entry $(3, 3)$ of $\mathbf{L}\mathbf{U}$ is row... | correct | D: l3 s3 |
| l3-factorisation | screens[3].widget.answer | key -1; accept line: $-1$: $(-1)(1) + (3)(-1) + (1)(3)$. | correct | K: l3 s3 |
| l3-factorisation | screens[3].widget.wrong[neg] | slip 1: You used $+1$ for $\ell_{31}$. With $-1$ the first product is $-1$, and the tot... | correct | S: l3 s3 |
| l3-factorisation | screens[3].widget.wrong[diag] | slip 3: You multiplied only the diagonal entries, $1 \times 3$. Every entry of the row ... | correct | S: l3 s3 |
| l3-factorisation | screens[3].hints[0] | Multiply matching entries of $(-1, 3, 1)$ and $(1, -1, 3)$, then add. | correct | D: l3 s3 |
| l3-factorisation | screens[3].hints[1] | Row 3 of $\mathbf{L}$ and column 3 of $\mathbf{U}$. | correct | D: l3 s3 |
| l3-factorisation | screens[3].hints[2] | $(-1)(1) + (3)(-1) + (1)(3) = -1 - 3 + 3$. | correct | D: l3 s3 |
| l3-factorisation | screens[3].feedback.correct | $-1 - 3 + 3 = -1$, which is $a_{33}$. | correct | D: l3 s3 |
| l3-factorisation | screens[3].feedback.generic | Not quite right. Dot row 3 of $\mathbf{L}$ with column 3 of $\mathbf{U}$. | correct | D: l3 s3 |
| l3-factorisation | screens[3].explain.text | $(-1)(1) + (3)(-1) + (1)(3) = -1$, which is $a_{33}$. Every entry of $\mathbf{L}\mathbf... | correct | D: l3 s3 |
| l3-factorisation | screens[4].prose | A classmate copies the row operations into $\mathbf{L}$ as written: $R_2 - 2R_1$ gives ... | correct | D: l3 s4 |
| l3-factorisation | screens[4].widget.options[right] | correct option: $\begin{pmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 3 & 1 \end{pmatrix}$ | correct | K: l3 s4 |
| l3-factorisation | screens[4].widget.options[neg] | wrong option: $\begin{pmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 1 & -3 & 1 \end{pmatrix}$ / w... | correct | D: l3 s4 |
| l3-factorisation | screens[4].widget.options[upper] | wrong option: $\begin{pmatrix} 1 & 2 & -1 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{pmatrix}$ / wh... | correct | D: l3 s4 |
| l3-factorisation | screens[4].widget.options[pivots] | wrong option: $\begin{pmatrix} 2 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 3 & 3 \end{pmatrix}$ / wh... | correct | D: l3 s4 |
| l3-factorisation | screens[4].feedback.byKey.neg | You copied the signs of the operations, $-2$, $+1$ and $-3$. Those take rows away; $\ma... | correct | D: l3 s4 |
| l3-factorisation | screens[4].feedback.byKey.upper | You put the multipliers above the diagonal. Then $\mathbf{L}$ is not lower triangular, ... | correct | D: l3 s4 |
| l3-factorisation | screens[4].hints[0] | Multiply each candidate's row 2 by $\mathbf{U}$. Which gives $(4, 3, 1)$? | correct | D: l3 s4 |
| l3-factorisation | screens[4].hints[1] | Row 2 of $\mathbf{A}$ starts with 4. | correct | D: l3 s4 |
| l3-factorisation | screens[4].hints[2] | Undoing $R_2 - 2R_1$ adds 2 copies back, so $\ell_{21} = +2$. | correct | D: l3 s4 |
| l3-factorisation | screens[4].feedback.correct | $\mathbf{L}$ holds the multipliers themselves: 2, $-1$ and 3. | correct | D: l3 s4 |
| l3-factorisation | screens[4].feedback.generic | Not quite right. $\mathbf{L}$ rebuilds $\mathbf{A}$, so it undoes each step. | correct | D: l3 s4 |
| l3-factorisation | screens[4].explain.text | The operation $R_2 - 2R_1$ subtracts; $\mathbf{L}$ adds the 2 back. So $\mathbf{L}$ sto... | correct | D: l3 s4 |
| l3-factorisation | screens[5].prose | Now use $\mathbf{L}$ to solve $\mathbf{A}\mathbf{x} = \mathbf{b}$ with $\mathbf{b} = (6... | correct | D: l3 s5 |
| l3-factorisation | screens[5].widget.rows[0][1] | key 6 | correct | K: l3 s5 |
| l3-factorisation | screens[5].widget.rows[1][1] | key 4: Row 2: $2c_1 + c_2 = 16$ with $c_1 = 6$, so $c_2 = 4$. | correct | K: l3 s5 |
| l3-factorisation | screens[5].widget.rows[2][1] | key -3: Row 3: $-6 + 3(4) + c_3 = 3$, so $c_3 = -3$. Use $c_2 = 4$, not $b_2 = 16$. | correct | K: l3 s5 |
| l3-factorisation | screens[5].hints[0] | Row 1 of $\mathbf{L}$ is $(1, 0, 0)$, so $c_1 = 6$ at once. | correct | D: l3 s5 |
| l3-factorisation | screens[5].hints[1] | Row 2 says $2c_1 + c_2 = 16$. | correct | D: l3 s5 |
| l3-factorisation | screens[5].hints[2] | $c_2 = 16 - 12 = 4$. Row 3: $-c_1 + 3c_2 + c_3 = 3$, so $c_3 = 3 + 6 - 12$. | correct | D: l3 s5 |
| l3-factorisation | screens[5].feedback.correct | $\mathbf{c} = (6, 4, -3)$. | correct | D: l3 s5 |
| l3-factorisation | screens[5].feedback.generic | Not quite right. Go top down, using each $c$ you have found. | correct | D: l3 s5 |
| l3-factorisation | screens[5].explain.text | $\mathbf{c} = (6, 4, -3)$: the right side elimination produced in lesson 1. Forward sub... | correct | D: l3 s5 |
| l3-factorisation | screens[6].prose | Elimination records itself as $$\mathbf{A} = \mathbf{L}\mathbf{U}, \qquad \mathbf{L} = ... | correct | D: l3 s6 |
| l3-factorisation | screens[6].widget.options[id] | correct option: The identity $\mathbf{I}$ | correct | K: l3 s6 |
| l3-factorisation | screens[6].widget.options[a] | wrong option: $\mathbf{A}$ itself / why: You gave $\mathbf{L}$ the job of $\mathbf{U}$.... | correct | D: l3 s6 |
| l3-factorisation | screens[6].widget.options[none] | wrong option: There is none: nothing was eliminated / why: You expected a factorisation... | correct | D: l3 s6 |
| l3-factorisation | screens[6].widget.options[zero] | wrong option: The zero matrix / why: You set the diagonal to 0 as well. $\mathbf{L}$ al... | correct | D: l3 s6 |
| l3-factorisation | screens[6].hints[0] | How many elimination steps does an upper triangular matrix need? | correct | D: l3 s6 |
| l3-factorisation | screens[6].hints[1] | None, so every multiplier is 0. What is left in $\mathbf{L}$? | correct | D: l3 s6 |
| l3-factorisation | screens[6].feedback.correct | No steps, so every $\ell_{ij} = 0$ and $\mathbf{L} = \mathbf{I}$. | correct | D: l3 s6 |
| l3-factorisation | screens[6].feedback.generic | Not quite right. Work out the multipliers when nothing needs clearing. | correct | D: l3 s6 |
| l3-factorisation | screens[6].explain.text | There is nothing below the diagonal to clear, so all multipliers are 0. $\mathbf{L}$ ke... | correct | D: l3 s6 |
| l3-factorisation | screens[7].prose | Why do two triangular solves give the answer to $\mathbf{A}\mathbf{x} = \mathbf{b}$? Ea... | correct | D: l3 s7 |
| l3-factorisation | screens[7].widget.lines[0] | Replace $\mathbf{A}$ by $\mathbf{L}\mathbf{U}$: $\mathbf{L}(\mathbf{U}\mathbf{x}) = \ma... | correct | D: l3 s7 |
| l3-factorisation | screens[7].widget.lines[1] | Name the bracket $\mathbf{c} = \mathbf{U}\mathbf{x}$, so $\mathbf{L}\mathbf{c} = \mathb... | correct | D: l3 s7 |
| l3-factorisation | screens[7].widget.lines[2] | $\mathbf{L}$ is lower triangular with 1s on its diagonal, so forward substitution finds... | correct | D: l3 s7 |
| l3-factorisation | screens[7].widget.lines[3] | $\mathbf{U}$ is upper triangular with non-zero pivots, so back substitution finds $\mat... | correct | D: l3 s7 |
| l3-factorisation | screens[7].widget.lines[4] | Check: $\mathbf{A}\mathbf{x} = \mathbf{L}(\mathbf{U}\mathbf{x}) = \mathbf{L}\mathbf{c} ... | correct | D: l3 s7 |
| l3-factorisation | screens[7].widget.answer | order d1 d2 d3 d4 d5 | correct | K: l3 s7 |
| l3-factorisation | screens[7].hints[0] | Start by writing $\mathbf{A}$ as $\mathbf{L}\mathbf{U}$. | correct | D: l3 s7 |
| l3-factorisation | screens[7].hints[1] | You can only solve for $\mathbf{x}$ once you know $\mathbf{c}$. | correct | D: l3 s7 |
| l3-factorisation | screens[7].feedback.correct | Factor, name $\mathbf{U}\mathbf{x}$, solve for $\mathbf{c}$, solve for $\mathbf{x}$, th... | correct | D: l3 s7 |
| l3-factorisation | screens[7].feedback.generic | Not quite right. $\mathbf{c}$ has to be found before $\mathbf{x}$. | correct | D: l3 s7 |
| l3-factorisation | screens[7].explain.text | Naming $\mathbf{c} = \mathbf{U}\mathbf{x}$ splits one hard system into two triangular o... | correct | D: l3 s7 |
| l3-factorisation | screens[8].prose | Each morning the desk from lesson 2 re-hedges with the same shares and calls A and B. S... | correct | D: l3 s8 |
| l3-factorisation | screens[8].canvas.state.caption | Rows: delta, gamma, vega. Columns of $\mathbf{U}$: shares, call A, call B. | correct | D: l3 s8 |
| l3-factorisation | screens[8].widget.rows[0][1] | key 3600: Row 3 of $\mathbf{L}$: $5 \times 600 + c_3 = 6600$, so $c_3 = 3600$. | correct | K: l3 s8 |
| l3-factorisation | screens[8].widget.rows[1][1] | key 120: $30n_B = c_3 = 3600$, so $n_B = 120$. | correct | K: l3 s8 |
| l3-factorisation | screens[8].widget.rows[2][1] | key 90: Gamma row of $\mathbf{U}$: $4n_A + 2(120) = 600$, so $4n_A = 360$. | correct | K: l3 s8 |
| l3-factorisation | screens[8].widget.rows[3][1] | key -10500: Delta row: $s + 50(90) + 55(120) = 600$, so $s = 600 - 11100$. | correct | K: l3 s8 |
| l3-factorisation | screens[8].hints[0] | $c_1 = 600$ and $c_2 = 600$; only $c_3$ needs work. | correct | D: l3 s8 |
| l3-factorisation | screens[8].hints[1] | Row 3 of $\mathbf{L}$ says $5c_2 + c_3 = 6600$. | correct | D: l3 s8 |
| l3-factorisation | screens[8].hints[2] | $c_3 = 3600$, so $30n_B = 3600$. Then $4n_A + 2n_B = 600$ and $s + 50n_A + 55n_B = 600$. | correct | D: l3 s8 |
| l3-factorisation | screens[8].feedback.correct | $c_3 = 3600$, then 120 of B, 90 of A, and sell 10,500 shares. | correct | D: l3 s8 |
| l3-factorisation | screens[8].feedback.generic | Not quite right. Forward first for $\mathbf{c}$, then back for the holdings. | correct | D: l3 s8 |
| l3-factorisation | screens[8].explain.text | Forward: $c_3 = 6600 - 5 \times 600 = 3600$. Back: $n_B = 120$, $n_A = 90$, $s = -10{,}... | correct | D: l3 s8 |
| l3-factorisation | quiz[0].prose | Elimination on a 3 by 3 matrix used $\ell_{21} = -1$, $\ell_{31} = 2$ and $\ell_{32} = ... | correct | D: l3 q0 |
| l3-factorisation | quiz[0].widget.options[right] | correct option: $\begin{pmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ 2 & -3 & 1 \end{pmatrix}$ | correct | K: l3 q0 |
| l3-factorisation | quiz[0].widget.options[neg] | wrong option: $\begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ -2 & 3 & 1 \end{pmatrix}$ / wh... | correct | D: l3 q0 |
| l3-factorisation | quiz[0].widget.options[upper] | wrong option: $\begin{pmatrix} 1 & -1 & 2 \\ 0 & 1 & -3 \\ 0 & 0 & 1 \end{pmatrix}$ / w... | correct | D: l3 q0 |
| l3-factorisation | quiz[0].widget.options[swap] | wrong option: $\begin{pmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ -3 & 2 & 1 \end{pmatrix}$ / w... | correct | D: l3 q0 |
| l3-factorisation | quiz[0].feedback.correct | Each $\ell_{ij}$ goes in row $i$, column $j$, sign unchanged. | correct | D: l3 q0 |
| l3-factorisation | quiz[0].feedback.generic | Not quite right. Place $\ell_{ij}$ in row $i$, column $j$. | correct | D: l3 q0 |
| l3-factorisation | quiz[0].explain.text | $\ell_{21} = -1$ goes in row 2, column 1. $\ell_{31} = 2$ and $\ell_{32} = -3$ fill row... | correct | D: l3 q0 |
| l3-factorisation | quiz[1].prose | Factor $$\mathbf{A} = \begin{pmatrix} 3 & 1 & 2 \\ 0 & 2 & 5 \\ 0 & 0 & 4 \end{pmatrix}.$$ | correct | D: l3 q1 |
| l3-factorisation | quiz[1].widget.options[right] | correct option: $\mathbf{L} = \mathbf{I}$ and $\mathbf{U} = \mathbf{A}$ | correct | K: l3 q1 |
| l3-factorisation | quiz[1].widget.options[swap] | wrong option: $\mathbf{L} = \mathbf{A}$ and $\mathbf{U} = \mathbf{I}$ / why: You put $\... | correct | D: l3 q1 |
| l3-factorisation | quiz[1].widget.options[none] | wrong option: It has no $\mathbf{L}\mathbf{U}$ factorisation / why: You expected a fact... | correct | D: l3 q1 |
| l3-factorisation | quiz[1].feedback.correct | No elimination is needed, so $\mathbf{L} = \mathbf{I}$. | correct | D: l3 q1 |
| l3-factorisation | quiz[1].feedback.generic | Not quite right. Count the elimination steps this matrix needs. | correct | D: l3 q1 |
| l3-factorisation | quiz[1].explain.text | Everything below the diagonal is already 0, so every multiplier is 0. $\mathbf{L}$ is t... | correct | D: l3 q1 |
| l3-factorisation | quiz[2].prose | $$\mathbf{L} = \begin{pmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 3 & 1 \end{pmatrix}, \qqu... | correct | D: l3 q2 |
| l3-factorisation | quiz[2].widget.answer | key 2; accept line: 2: $(-1)(1) + (3)(1) + (1)(0)$. | correct | K: l3 q2 |
| l3-factorisation | quiz[2].widget.wrong[neg] | slip 4: You took $\ell_{31}$ as $+1$. Row 3 of $\mathbf{L}$ starts with $-1$. | correct | S: l3 q2 |
| l3-factorisation | quiz[2].widget.wrong[diag] | slip 3: You multiplied $\ell_{32} = 3$ by $u_{22} = 1$ alone. Add the other two product... | correct | S: l3 q2 |
| l3-factorisation | quiz[2].feedback.correct | $-1 + 3 + 0 = 2$. | correct | D: l3 q2 |
| l3-factorisation | quiz[2].feedback.generic | Not quite right. Dot row 3 of $\mathbf{L}$ with column 2 of $\mathbf{U}$. | correct | D: l3 q2 |
| l3-factorisation | quiz[2].explain.text | Row 3 of $\mathbf{L}$ is $(-1, 3, 1)$ and column 2 of $\mathbf{U}$ is $(1, 1, 0)$. The ... | correct | D: l3 q2 |
| l3-factorisation | quiz[3].prose | $$\mathbf{L} = \begin{pmatrix} 1 & 0 & 0 \\ 4 & 1 & 0 \\ -2 & 1 & 1 \end{pmatrix}, \qqu... | correct | D: l3 q3 |
| l3-factorisation | quiz[3].widget.answer | key -1; accept line: $-1$: $c_1 = 1$, $c_2 = 3$, then $-2 + 3 + c_3 = 0$. | correct | K: l3 q3 |
| l3-factorisation | quiz[3].widget.wrong[usedb] | slip -5: You used $b_2 = 7$ in row 3. Row 3 needs $c_2 = 7 - 4 = 3$. | correct | S: l3 q3 |
| l3-factorisation | quiz[3].widget.wrong[back] | slip 0: You started from the bottom, as with $\mathbf{U}$. $\mathbf{L}$ is lower triang... | correct | S: l3 q3 |
| l3-factorisation | quiz[3].widget.wrong[sign] | slip 1: Row 3 gives −2 + 3 + c₃ = 0, so 1 + c₃ = 0. Moving the 1 across leaves c₃ = −1,... | correct | S: l3 q3 |
| l3-factorisation | quiz[3].feedback.correct | $c_1 = 1$, $c_2 = 3$, $c_3 = -1$. | correct | D: l3 q3 |
| l3-factorisation | quiz[3].feedback.generic | Not quite right. Go top down, using the $c$ values you find. | correct | D: l3 q3 |
| l3-factorisation | quiz[3].explain.text | Row 1: $c_1 = 1$. Row 2: $4 + c_2 = 7$, so $c_2 = 3$. Row 3: $-2 + 3 + c_3 = 0$, so $c_... | correct | D: l3 q3 |
| l3-factorisation | quiz[4].prose | A desk solves $\mathbf{A}\mathbf{x} = \mathbf{b}$ every day for a year. $\mathbf{A}$ st... | correct | D: l3 q4 |
| l3-factorisation | quiz[4].widget.options[cost] | correct option: Elimination is the costly part; each new $\mathbf{b}$ then needs only t... | correct | K: l3 q4 |
| l3-factorisation | quiz[4].widget.options[exact] | wrong option: $\mathbf{L}\mathbf{U}$ gives a more exact answer than elimination / why: ... | correct | D: l3 q4 |
| l3-factorisation | quiz[4].widget.options[b] | wrong option: $\mathbf{L}$ and $\mathbf{U}$ store every future $\mathbf{b}$ / why: You ... | correct | D: l3 q4 |
| l3-factorisation | quiz[4].feedback.correct | Factor once at about $n^3/3$; each day costs about $n^2$. | correct | D: l3 q4 |
| l3-factorisation | quiz[4].feedback.generic | Not quite right. Compare the cost of elimination with two triangular solves. | correct | D: l3 q4 |
| l3-factorisation | quiz[4].explain.text | Elimination costs about $n^3/3$ operations and depends only on $\mathbf{A}$. Each new $... | correct | D: l3 q4 |
| l3-factorisation | summary.ideas[0] | Undoing elimination adds the multipliers back, so each row of $\mathbf{A}$ is a mix of ... | correct | D: l3 |
| l3-factorisation | summary.ideas[1] | $\mathbf{L}$ holds the multipliers $\ell_{ij}$ below a diagonal of 1s, signs as compute... | correct | D: l3 |
| l3-factorisation | summary.ideas[2] | Factor once, then for each new right side solve $\mathbf{L}\mathbf{c} = \mathbf{b}$ for... | correct | D: l3 |
| l3-factorisation | summary.formula | \mathbf{A} = \mathbf{L}\mathbf{U}, \quad \mathbf{L}\mathbf{c} = \mathbf{b}, \quad \math... | correct | D: l3 |
| l3-factorisation | summary.trap | Copying the signs of the row operations into $\mathbf{L}$ gives $-\ell_{ij}$; $\mathbf{... | correct | D: l3 |
| l4-zero-pivot | objectives[0] | Swap rows when a pivot is zero, and spot when elimination breaks down. | correct | D: l4 |
| l4-zero-pivot | screens[0].prose | A new system: $2y + z = 3$, $\;x + y + z = 2$, $\;2x + 6y + 3z = 11$. Elimination wants... | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].widget.options[none] | correct option: None: it would be $1/0$ | correct | K: l4 s0 |
| l4-zero-pivot | screens[0].widget.options[zero] | wrong option: $\ell_{21} = 0$ / why: You took 0 copies of row 1. That changes nothing, ... | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].widget.options[one] | wrong option: $\ell_{21} = 1$ / why: $R_2 - R_1 = (1, -1, 0 \mid -1)$. The 1 is still t... | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].hints[0] | What does any multiple of row 1 have in column 1? | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].hints[1] | The pivot place holds 0. | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].hints[2] | Every multiple of row 1 starts with 0, so subtracting it never touches the 1. | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].feedback.correct | The multiplier would be $1/0$, which does not exist. | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].feedback.generic | Not quite right. Look at what row 1 has in column 1. | correct | D: l4 s0 |
| l4-zero-pivot | screens[0].explain.text | Any multiple of row 1 has 0 in column 1, so subtracting it can never clear the 1. The m... | correct | D: l4 s0 |
| l4-zero-pivot | screens[1].prose | The order of the equations does not matter to the solution. So we may swap two rows, wr... | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].widget.states.s0.ops[m-sub] | $R_2 - R_1$ -> m-sub: You subtracted row 1, but its 0 cannot clear the 1 below it. Swap... | correct | K: l4 s1 |
| l4-zero-pivot | screens[1].widget.states.s0.ops[s1] | $R_1 \leftrightarrow R_2$ -> s1 | correct | K: l4 s1 |
| l4-zero-pivot | screens[1].widget.states.s1.ops[m-row2] | $R_3 - 2R_2$ -> m-row2: You used row 2, which leaves the 2 in column 1. Clear column 1 ... | correct | K: l4 s1 |
| l4-zero-pivot | screens[1].widget.states.s1.ops[s2] | $R_3 - 2R_1$ -> s2 | correct | K: l4 s1 |
| l4-zero-pivot | screens[1].widget.states.s2.ops[m-big] | $R_3 - 4R_2$ -> m-big: You used the entry 4 as the multiplier. The multiplier is the en... | correct | K: l4 s1 |
| l4-zero-pivot | screens[1].widget.states.s2.ops[s3] | $R_3 - 2R_2$ -> s3 | correct | K: l4 s1 |
| l4-zero-pivot | screens[1].feedback.byKey.m-sub | You subtracted row 1 with its 0 pivot, and the 1 in column 1 stayed. Swap first. | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].feedback.byKey.m-row2 | You cleared with row 2, which has no $x$, so the 2 in column 1 survived. Use row 1. | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].feedback.byKey.m-big | You used 4 copies of row 2. The multiplier is $4/2 = 2$. | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].hints[0] | Which row has a non-zero entry in column 1 to act as pivot? | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].hints[1] | Row 2 starts with 1. | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].hints[2] | Swap rows 1 and 2, then $R_3 - 2R_1$, then $R_3 - 2R_2$. | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].feedback.correct | One swap, then two ordinary steps. | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].feedback.generic | Not quite right. Get a non-zero pivot first, then eliminate as before. | correct | D: l4 s1 |
| l4-zero-pivot | screens[1].explain.text | Swapping rows 1 and 2 put a 1 in the pivot place. Two ordinary steps then gave $\mathbf... | correct | D: l4 s1 |
| l4-zero-pivot | screens[2].prose | A swap is a matrix too. Multiplying $\mathbf{A}$ on the left by a reordered identity, $... | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].widget.options[right] | correct option: $\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ | correct | K: l4 s2 |
| l4-zero-pivot | screens[2].widget.options[r13] | wrong option: $\begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix}$ / why... | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].widget.options[r23] | wrong option: $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}$ / why... | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].widget.options[cycle] | wrong option: $\begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix}$ / why... | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].hints[0] | Row 1 of $\mathbf{P}\mathbf{A}$ should be row 2 of $\mathbf{A}$. | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].hints[1] | Row 1 of $\mathbf{P}$ times $\mathbf{A}$ must give $(1, 1, 1)$. | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].hints[2] | Swap rows 1 and 2 of the identity: $(0, 1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$. | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].feedback.correct | Swap rows 1 and 2 of $\mathbf{I}$. | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].feedback.generic | Not quite right. Row $i$ of $\mathbf{P}$ chooses which row of $\mathbf{A}$ goes to plac... | correct | D: l4 s2 |
| l4-zero-pivot | screens[2].explain.text | Row 1 of $\mathbf{P}$ is $(0, 1, 0)$, so it picks row 2 of $\mathbf{A}$. Such a reorder... | correct | D: l4 s2 |
| l4-zero-pivot | screens[3].prose | Another matrix. Column 1 is done, and the pivot place in row 2, column 2 holds 0. | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].canvas.state.caption | From $\mathbf{A}$ with rows $(1, 2, 1)$, $(2, 4, 3)$, $(3, 6, 5)$ | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].widget.options[stuck] | correct option: No row below has a non-zero entry in column 2: this pivot cannot be filled | correct | K: l4 s3 |
| l4-zero-pivot | screens[3].widget.options[swap] | wrong option: Swap rows 2 and 3 / why: You swapped, but row 3 also has 0 in column 2. T... | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].widget.options[divide] | wrong option: Divide by the 0 and continue / why: You tried to divide by 0, which has n... | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].widget.options[unique] | wrong option: Move to column 3; there is still exactly one solution / why: Moving on is... | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].hints[0] | Look at column 2 from the pivot place down. | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].hints[1] | Both entries are 0. | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].hints[2] | A swap only brings up a row from below, and every one has 0 in column 2. | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].feedback.correct | Column 2 has no pivot, whatever you swap. | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].feedback.generic | Not quite right. Check every entry from the pivot place down. | correct | D: l4 s3 |
| l4-zero-pivot | screens[3].explain.text | Rows 2 and 3 both have 0 in column 2, so no swap supplies a pivot. Moving on, $R_3 - 2R... | correct | D: l4 s3 |
| l4-zero-pivot | screens[4].prose | Computers round. Say ours keeps 3 significant figures. Solve $0.0001x + y = 1$, $\;x + ... | correct | 3-significant-figure arithmetic simulated in the concepts script: -9999 and -9998 both round to -10000 |
| l4-zero-pivot | screens[4].widget.rows[0][1] | key 1: Rounded row 2 is $-10000y = -10000$, so $y = 1$. | correct | K: l4 s4 |
| l4-zero-pivot | screens[4].widget.rows[1][1] | key 0: You solved exactly. With $y$ rounded to 1, row 1 gives $0.0001x = 0$, so the rou... | correct | K: l4 s4 |
| l4-zero-pivot | screens[4].hints[0] | After rounding, row 2 says $-10000y = -10000$. | correct | D: l4 s4 |
| l4-zero-pivot | screens[4].hints[1] | Then put $y$ into row 1, $0.0001x + y = 1$. | correct | D: l4 s4 |
| l4-zero-pivot | screens[4].hints[2] | $y = 1$, so $0.0001x = 1 - 1 = 0$ and $x = 0$. | correct | D: l4 s4 |
| l4-zero-pivot | screens[4].feedback.correct | $y = 1$ and $x = 0$, though the true $x$ is about 1.0001. | correct | D: l4 s4 |
| l4-zero-pivot | screens[4].feedback.generic | Not quite right. Use the rounded row 2, then row 1. | correct | D: l4 s4 |
| l4-zero-pivot | screens[4].explain.text | Rounding $y = 0.9999$ to 1 left $0.0001x = 0$, so $x = 0$ instead of 1.0001. Swap first... | imprecise | Finding 9: "largest entry"; LAPACK getrf takes the largest absolute value at or below the pivot place (Trefethen and Bau Lecture 21), and the lesson's own slip line marks largest value as wrong |
| l4-zero-pivot | screens[5].prose | A third matrix. After column 1 the pivot place in row 2, column 2 holds 0 again. | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].canvas.state.caption | From $\mathbf{A}$ with rows $(1, 2, 1)$, $(2, 4, 3)$, $(1, 3, 2)$ | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].widget.options[singular] | wrong option: Stop: a zero pivot means the matrix is singular / why: You stopped at the... | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].widget.options[swap] | correct option: Swap rows 2 and 3, then carry on | correct | K: l4 s5 |
| l4-zero-pivot | screens[5].widget.options[divide] | wrong option: Use $\ell_{32} = 1/0$ / why: You tried to divide by the zero pivot. That ... | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].widget.options[row1] | wrong option: Clear the 1 in row 3 with row 1 / why: You reached for row 1, which puts ... | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].feedback.byKey.singular | You declared the matrix singular at the first zero. Row 3 has a 1 in column 2, so swapp... | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].hints[0] | Is there a non-zero entry below the zero pivot? | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].hints[1] | Row 3 has a 1 in column 2. | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].hints[2] | Swap rows 2 and 3. The matrix is then already triangular. | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].feedback.correct | A swap fixes it: the pivots are then 1, 1 and 1. | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].feedback.generic | Not quite right. Look below the zero pivot before you decide. | correct | D: l4 s5 |
| l4-zero-pivot | screens[5].explain.text | Row 3 has a 1 in column 2, so swapping rows 2 and 3 gives a pivot. The result is alread... | correct | D: l4 s5 |
| l4-zero-pivot | screens[6].prose | In each column, if the pivot place holds 0, swap up a row from below with a non-zero en... | correct | D: l4 s6 |
| l4-zero-pivot | screens[6].widget.options[r2] | correct option: Row 2, with $-3$ | correct | K: l4 s6 |
| l4-zero-pivot | screens[6].widget.options[r3] | wrong option: Row 3, with $2$ / why: You picked the largest value. Partial pivoting com... | correct | D: l4 s6 |
| l4-zero-pivot | screens[6].widget.options[r1] | wrong option: Row 1 stays, since $0.001$ is not zero / why: You kept the tiny pivot bec... | correct | D: l4 s6 |
| l4-zero-pivot | screens[6].hints[0] | Compare the sizes $/0.001/$, $/-3/$ and $/2/$. | correct | D: l4 s6 |
| l4-zero-pivot | screens[6].hints[1] | The largest size is 3, in row 2. | correct | D: l4 s6 |
| l4-zero-pivot | screens[6].feedback.correct | $/-3/ = 3$ is the largest size. | correct | D: l4 s6 |
| l4-zero-pivot | screens[6].feedback.generic | Not quite right. Compare absolute values, not signed values. | correct | D: l4 s6 |
| l4-zero-pivot | screens[6].explain.text | Partial pivoting picks the entry largest in size, here $-3$. Every multiplier is then a... | correct | D: l4 s6 |
| l4-zero-pivot | screens[7].prose | The singular matrix from earlier eliminated to $$\mathbf{U} = \begin{pmatrix} 1 & 2 & 1... | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].widget.lines[0] | Row operations keep solutions, so $\mathbf{A}\mathbf{x} = \mathbf{0}$ and $\mathbf{U}\m... | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].widget.lines[1] | Row 2 of $\mathbf{U}$ says $z = 0$. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].widget.lines[2] | With $z = 0$, row 1 says $x + 2y = 0$, so $x = -2y$; nothing fixes $y$. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].widget.lines[3] | Take $y = 1$: $\mathbf{x} = (-2, 1, 0)$, which is not $\mathbf{0}$. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].widget.lines[4] | So $\mathbf{A}$ sends a non-zero vector to $\mathbf{0}$, and no inverse could undo that. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].widget.answer | order d1 d2 d3 d4 d5 | correct | K: l4 s7 |
| l4-zero-pivot | screens[7].hints[0] | First say why $\mathbf{U}$ can stand in for $\mathbf{A}$. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].hints[1] | Then back-substitute: row 2 first, then row 1, then pick the free unknown. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].feedback.correct | Swap $\mathbf{A}$ for $\mathbf{U}$, back-substitute, then choose the free unknown. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].feedback.generic | Not quite right. Back substitution still goes bottom up. | correct | D: l4 s7 |
| l4-zero-pivot | screens[7].explain.text | The missing pivot left $y$ free, and a free unknown gives a non-zero solution of $\math... | correct | D: l4 s7 |
| l4-zero-pivot | screens[8].prose | The desk from lesson 2 replaces the 1-year call B with call C, another 3-month call at ... | correct | Black-Scholes: vega = S^2 sigma T gamma for every strike at one expiry and one volatility (Hull ch. 19); checked numerically in the concepts script |
| l4-zero-pivot | screens[8].canvas.state.caption | Per contract. Both calls expire in 3 months. | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].widget.options[none] | correct option: $0 = 4500$: no hedge hits all three targets | correct | K: l4 s8 |
| l4-zero-pivot | screens[8].widget.options[b] | wrong option: $30n_C = 4500$, so $n_C = 150$ / why: You reused call B's numbers. Call C... | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].widget.options[many] | wrong option: $0 = 0$: many hedges work / why: The left side clears, but the right side... | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].widget.options[swap] | wrong option: Swap the gamma and vega rows to find a pivot / why: You looked for a swap... | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].hints[0] | Compute the vega row minus 5 times the gamma row, entry by entry. | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].hints[1] | Call C: $15 - 5 \times 3$. Target: $8000 - 5 \times 700$. | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].hints[2] | The left side is $(0, 0, 0)$ and the right side is 4500. | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].feedback.correct | The vega row becomes $0 = 4500$: impossible. | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].feedback.generic | Not quite right. Subtract 5 times the gamma row from the vega row, target included. | correct | D: l4 s8 |
| l4-zero-pivot | screens[8].explain.text | Vega minus 5 times gamma clears both calls: the row reads $0 = 8000 - 3500 = 4500$. Sam... | correct | D: l4 s8 |
| l4-zero-pivot | quiz[0].prose | Elimination starts on $$\mathbf{A} = \begin{pmatrix} 0 & 1 & 2 \\ 0 & 3 & 1 \\ 4 & 1 & ... | correct | D: l4 q0 |
| l4-zero-pivot | quiz[0].widget.options[r13] | correct option: Swap rows 1 and 3 | correct | K: l4 q0 |
| l4-zero-pivot | quiz[0].widget.options[r12] | wrong option: Swap rows 1 and 2 / why: You swapped in row 2, but it also starts with 0.... | correct | D: l4 q0 |
| l4-zero-pivot | quiz[0].widget.options[sing] | wrong option: Stop: the matrix is singular / why: You gave up at the first zero pivot. ... | correct | D: l4 q0 |
| l4-zero-pivot | quiz[0].feedback.correct | Only row 3 has a non-zero entry in column 1. | correct | D: l4 q0 |
| l4-zero-pivot | quiz[0].feedback.generic | Not quite right. Find a row below with a non-zero entry in column 1. | correct | D: l4 q0 |
| l4-zero-pivot | quiz[0].explain.text | Rows 1 and 2 both start with 0, and row 3 starts with 4. Swapping rows 1 and 3 puts a 4... | correct | D: l4 q0 |
| l4-zero-pivot | quiz[1].prose | Eliminate $x + y = 3$, $\;2x + 2y = 7$. | correct | D: l4 q1 |
| l4-zero-pivot | quiz[1].widget.options[none] | correct option: No solution: row 2 becomes $0 = 1$ | correct | K: l4 q1 |
| l4-zero-pivot | quiz[1].widget.options[one] | wrong option: One solution, found by back substitution / why: You expected a second piv... | correct | D: l4 q1 |
| l4-zero-pivot | quiz[1].widget.options[many] | wrong option: Infinitely many solutions / why: That would need row 2 to become $0 = 0$.... | correct | D: l4 q1 |
| l4-zero-pivot | quiz[1].feedback.correct | $R_2 - 2R_1$ gives $0 = 1$. | correct | D: l4 q1 |
| l4-zero-pivot | quiz[1].feedback.generic | Not quite right. Carry out $R_2 - 2R_1$ on both sides. | correct | D: l4 q1 |
| l4-zero-pivot | quiz[1].explain.text | $R_2 - 2R_1$ gives $0x + 0y = 7 - 6 = 1$. No numbers make that true. The lines are para... | correct | D: l4 q1 |
| l4-zero-pivot | quiz[2].prose | You need to swap rows 2 and 3 of a 3 by 3 matrix. | correct | D: l4 q2 |
| l4-zero-pivot | quiz[2].widget.options[right] | correct option: $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}$ | correct | K: l4 q2 |
| l4-zero-pivot | quiz[2].widget.options[r12] | wrong option: $\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ / why... | correct | D: l4 q2 |
| l4-zero-pivot | quiz[2].widget.options[i] | wrong option: $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ / why... | correct | D: l4 q2 |
| l4-zero-pivot | quiz[2].feedback.correct | Swap rows 2 and 3 of the identity. | correct | D: l4 q2 |
| l4-zero-pivot | quiz[2].feedback.generic | Not quite right. Apply the swap you want to the rows of $\mathbf{I}$. | correct | D: l4 q2 |
| l4-zero-pivot | quiz[2].explain.text | Row 2 of $\mathbf{P}$ is $(0, 0, 1)$, which picks row 3. Row 3 of $\mathbf{P}$ is $(0, ... | correct | D: l4 q2 |
| l4-zero-pivot | quiz[3].prose | NumPy's solver swaps the largest entry of each column into the pivot place, even when t... | imprecise | Finding 9: "largest entry of each column" without "in size, at or below the pivot place" |
| l4-zero-pivot | quiz[3].widget.options[round] | correct option: A tiny pivot makes huge multipliers, which magnify rounding errors | correct | K: l4 q3 |
| l4-zero-pivot | quiz[3].widget.options[exact] | wrong option: Swapping makes the arithmetic exact / why: You expected swaps to remove r... | correct | D: l4 q3 |
| l4-zero-pivot | quiz[3].widget.options[diff] | wrong option: Larger pivots lead to a different, better solution / why: Row swaps never... | correct | D: l4 q3 |
| l4-zero-pivot | quiz[3].feedback.correct | Multipliers stay at most 1 in size, so rounding is not blown up. | correct | D: l4 q3 |
| l4-zero-pivot | quiz[3].feedback.generic | Not quite right. Think about the size of the multipliers. | correct | D: l4 q3 |
| l4-zero-pivot | quiz[3].explain.text | With pivot 0.0001 the multiplier was 10,000, and one rounded digit wiped out $x$. With ... | correct | D: l4 q3 |
| l4-zero-pivot | quiz[4].prose | Factor $$\mathbf{A} = \begin{pmatrix} 0 & 2 \\ 3 & 1 \end{pmatrix}$$ with a row swap, $... | correct | D: l4 q4 |
| l4-zero-pivot | quiz[4].widget.options[i] | correct option: $\mathbf{I}$, because $\mathbf{P}\mathbf{A}$ is already upper triangular | correct | K: l4 q4 |
| l4-zero-pivot | quiz[4].widget.options[a] | wrong option: $\begin{pmatrix} 1 & 0 \\ 0 & 1.5 \end{pmatrix}$ / why: You put a pivot r... | correct | D: l4 q4 |
| l4-zero-pivot | quiz[4].widget.options[none] | wrong option: None exists, because $a_{11} = 0$ / why: You stopped at the zero pivot. T... | correct | D: l4 q4 |
| l4-zero-pivot | quiz[4].feedback.correct | After the swap no elimination is needed. | correct | D: l4 q4 |
| l4-zero-pivot | quiz[4].feedback.generic | Not quite right. Write out $\mathbf{P}\mathbf{A}$ first. | correct | D: l4 q4 |
| l4-zero-pivot | quiz[4].explain.text | Swapping gives $\mathbf{P}\mathbf{A}$ with rows $(3, 1)$ and $(0, 2)$. It is already up... | correct | D: l4 q4 |
| l4-zero-pivot | summary.ideas[0] | A zero in the pivot place with a non-zero entry below: swap rows, record it in $\mathbf... | correct | D: l4 |
| l4-zero-pivot | summary.ideas[1] | A zero pivot with zeros all the way below means no swap helps: the matrix is singular. | correct | D: l4 |
| l4-zero-pivot | summary.ideas[2] | Tiny pivots magnify rounding, so solvers swap the entry largest in size into each pivot... | correct | D: l4 |
| l4-zero-pivot | summary.formula | \mathbf{P}\mathbf{A} = \mathbf{L}\mathbf{U} / $\mathbf{P}$ is the identity with its row... | correct | D: l4 |
| l4-zero-pivot | summary.trap | Declaring a matrix singular at the first zero pivot, when a row below could be swapped up. | correct | D: l4 |
| l5-everything-reachable | objectives[0] | Describe the column space of a matrix. | correct | D: l5 |
| l5-everything-reachable | objectives[1] | Decide whether $\mathbf{A}\mathbf{x} = \mathbf{b}$ has a solution by testing whether $\... | correct | D: l5 |
| l5-everything-reachable | screens[0].prose | The matrix $\mathbf{A}$ has columns $\mathbf{a}_1 = (2, 1)$ and $\mathbf{a}_2 = (1, 2)$... | correct | D: l5 s0 |
| l5-everything-reachable | screens[0].widget.options[swap] | wrong option: $x_1 = 2,\ x_2 = 1$ / why: You swapped the weights. $2\mathbf{a}_1 + \mat... | correct | D: l5 s0 |
| l5-everything-reachable | screens[0].widget.options[right] | correct option: $x_1 = 1,\ x_2 = 2$ | correct | K: l5 s0 |
| l5-everything-reachable | screens[0].widget.options[copy] | wrong option: $x_1 = 4,\ x_2 = 5$ / why: You copied the entries of $\mathbf{b}$ as weig... | correct | D: l5 s0 |
| l5-everything-reachable | screens[0].widget.options[first] | wrong option: $x_1 = 1.5,\ x_2 = 1$ / why: That matches the first entry, $3 + 1 = 4$. T... | correct | D: l5 s0 |
| l5-everything-reachable | screens[0].hints[0] | Start with $x_2 = 0$ and move $x_1$. Then add some $\mathbf{a}_2$ to climb towards $\ma... | correct | D: l5 s0 |
| l5-everything-reachable | screens[0].feedback.correct | $1 \cdot (2, 1) + 2 \cdot (1, 2) = (4, 5)$. | correct | D: l5 s0 |
| l5-everything-reachable | screens[0].feedback.generic | Not quite right. Set the sliders to each pair and watch where $\mathbf{A}\mathbf{x}$ ends. | correct | D: l5 s0 |
| l5-everything-reachable | screens[0].explain.text | One copy of $\mathbf{a}_1$ and two of $\mathbf{a}_2$, head to tail, end at $(4, 5)$. So... | correct | D: l5 s0 |
| l5-everything-reachable | screens[1].prose | A new matrix, with columns $\mathbf{a}_1 = (1, 2)$ and $\mathbf{a}_2 = (2, 4)$. The tar... | correct | D: l5 s1 |
| l5-everything-reachable | screens[1].widget.options[right] | correct option: No. Every combination lands on one line through the origin, and $\mathb... | correct | K: l5 s1 |
| l5-everything-reachable | screens[1].widget.options[bigger] | wrong option: Yes, with weights larger than the sliders allow / why: Larger weights onl... | correct | D: l5 s1 |
| l5-everything-reachable | screens[1].widget.options[negative] | wrong option: Yes, with the right mix of positive and negative weights / why: Negative ... | correct | D: l5 s1 |
| l5-everything-reachable | screens[1].hints[0] | Watch the direction of $\mathbf{A}\mathbf{x}$ as you move each slider. Does it ever lea... | correct | D: l5 s1 |
| l5-everything-reachable | screens[1].feedback.correct | $\mathbf{a}_2 = 2\mathbf{a}_1$, so both arrows point along the same line. | correct | D: l5 s1 |
| l5-everything-reachable | screens[1].feedback.generic | Not quite right. Compare $\mathbf{a}_2$ with $\mathbf{a}_1$: one is a multiple of the o... | correct | D: l5 s1 |
| l5-everything-reachable | screens[1].explain.text | $\mathbf{a}_2 = 2\mathbf{a}_1$, so $x_1\mathbf{a}_1 + x_2\mathbf{a}_2 = (x_1 + 2x_2)\ma... | correct | D: l5 s1 |
| l5-everything-reachable | screens[2].prose | Everything $\mathbf{A}$ can reach is its **column space**, $C(\mathbf{A})$: every combi... | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].widget.answer | key ['P', 'Q', 'O'] | correct | K: l5 s2 |
| l5-everything-reachable | screens[2].widget.wrong[no-origin] | wrong set ['P', 'Q']: You left out the origin. Weights $x_1 = x_2 = 0$ reach it, so it ... | correct | S: l5 s2 |
| l5-everything-reachable | screens[2].widget.wrong[positive] | wrong set ['P', 'O']: You left out $Q = (-1, -2)$. Weights may be negative: $-1 \cdot \... | correct | S: l5 s2 |
| l5-everything-reachable | screens[2].widget.wrong[positive-only] | wrong set ['P']: You kept only P. Negative weights reach Q, and zero weights reach the ... | correct | S: l5 s2 |
| l5-everything-reachable | screens[2].feedback.byKey.R | $R = (2, 1)$ has second entry half its first, not twice. It is off the line. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].feedback.byKey.S | $S = (1, 3)$: 3 is not twice 1, so S is off the line. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].feedback.byKey.P | You missed $P = (3, 6) = 3\mathbf{a}_1$. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].feedback.byKey.Q | You missed $Q = (-1, -2) = -\mathbf{a}_1$. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].feedback.byKey.O | You missed the origin: zero weights reach it. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].hints[0] | A point is reachable when its second entry is twice its first. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].hints[1] | Check each point against the line through $\mathbf{a}_1$: is $y = 2x$? | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].hints[2] | P: $6 = 2 \times 3$. Q: $-2 = 2 \times (-1)$. O: $0 = 2 \times 0$. R and S fail. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].feedback.correct | P, Q and the origin sit on the line $y = 2x$. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].feedback.generic | Not quite right. A point is in $C(\mathbf{A})$ when it is a multiple of $(1, 2)$. | correct | D: l5 s2 |
| l5-everything-reachable | screens[2].explain.text | You kept P, Q and O, the points on the line $y = 2x$. That line is $C(\mathbf{A})$. The... | correct | D: l5 s2 |
| l5-everything-reachable | screens[3].prose | Now $\mathbf{A}$ is $3 \times 2$, with columns $\mathbf{a}_1 = (1, 0, 1)$ and $\mathbf{... | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].widget.options[right] | correct option: $(2, 3, 5)$ | correct | K: l5 s3 |
| l5-everything-reachable | screens[3].widget.options[six] | wrong option: $(2, 3, 6)$ / why: The first two entries force $x_1 = 2$ and $x_2 = 3$. T... | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].widget.options[up] | wrong option: $(0, 0, 1)$ / why: Three entries do not mean three directions. $(0, 0, 1)... | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].widget.options[ones] | wrong option: $(1, 1, 1)$ / why: Weights $x_1 = x_2 = 1$ match the first two entries, b... | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].hints[0] | Read $x_1$ and $x_2$ straight off the first two entries of the target. | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].hints[1] | The third entry of $\mathbf{A}\mathbf{x}$ is always $x_1 + x_2$. | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].hints[2] | For $(2, 3, \cdot)$ the weights are 2 and 3, so the third entry must be 5. | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].feedback.correct | $\mathbf{x} = (2, 3)$ gives $(2, 3, 5)$. | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].feedback.generic | Not quite right. In every reachable point the third entry is the sum of the first two. | correct | D: l5 s3 |
| l5-everything-reachable | screens[3].explain.text | Every $\mathbf{A}\mathbf{x}$ has the form $(x_1, x_2, x_1 + x_2)$. Only $(2, 3, 5)$ pas... | correct | D: l5 s3 |
| l5-everything-reachable | screens[4].prose | Same $\mathbf{A}$. The target is $\mathbf{b} = (4, -1, c)$, and only $c$ is up to you. | correct | D: l5 s4 |
| l5-everything-reachable | screens[4].widget.answer | key 3; accept line: 3 exactly: $x_1 = 4$, $x_2 = -1$, so $c = 4 + (-1)$. | correct | K: l5 s4 |
| l5-everything-reachable | screens[4].widget.wrong[sign] | slip 5: You subtracted the $-1$. Row 3 adds the weights: $4 + (-1) = 3$. | correct | S: l5 s4 |
| l5-everything-reachable | screens[4].widget.wrong[any] | slip 0: You treated $c$ as free. Once $x_1$ and $x_2$ are fixed, row 3 fixes $c$ too. | correct | S: l5 s4 |
| l5-everything-reachable | screens[4].hints[0] | The first two rows fix the weights. | correct | D: l5 s4 |
| l5-everything-reachable | screens[4].hints[1] | Row 1 gives $x_1 = 4$ and row 2 gives $x_2 = -1$. | correct | D: l5 s4 |
| l5-everything-reachable | screens[4].hints[2] | Row 3 then reads $c = x_1 + x_2$. | correct | D: l5 s4 |
| l5-everything-reachable | screens[4].feedback.correct | $c = 4 + (-1) = 3$. | correct | D: l5 s4 |
| l5-everything-reachable | screens[4].feedback.generic | Not quite right. Find $x_1$ and $x_2$ from rows 1 and 2, then use row 3. | correct | D: l5 s4 |
| l5-everything-reachable | screens[4].explain.text | Rows 1 and 2 force $x_1 = 4$ and $x_2 = -1$, and row 3 then gives $c = 3$. Any other $c... | correct | D: l5 s4 |
| l5-everything-reachable | screens[5].prose | Now $\mathbf{A}$ is $3 \times 3$: three columns for three entries. They are $(1, 0, 1)$... | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].widget.options[square] | wrong option: Yes. A $3 \times 3$ matrix reaches every target in 3D. / why: You counted... | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].widget.options[guess] | wrong option: Yes, with $\mathbf{x} = (1, 1, 0)$ / why: Check it: $1 \cdot (1, 0, 1) + ... | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].widget.options[right] | correct option: No. Every column has third entry equal to the sum of the first two, and... | correct | K: l5 s5 |
| l5-everything-reachable | screens[5].feedback.byKey.square | You counted three columns and assumed three directions. Column 3 is column 1 plus colum... | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].hints[0] | Compare column 3 with columns 1 and 2. | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].hints[1] | Column 3 is $(1, 0, 1) + (0, 1, 1)$. | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].hints[2] | Every column satisfies $z = x + y$, so every combination does too. Does $(1, 1, 1)$? | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].feedback.correct | $1 + 1 \neq 1$, so $\mathbf{b}$ is off the plane. | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].feedback.generic | Not quite right. Look for a relation among the columns before trusting the shape. | correct | D: l5 s5 |
| l5-everything-reachable | screens[5].explain.text | Column 3 equals column 1 plus column 2, so every combination still has $z = x + y$. The... | correct | D: l5 s5 |
| l5-everything-reachable | screens[6].prose | Each time, you asked which combinations of the columns exist. $$\mathbf{A}\mathbf{x} = ... | correct | D: l5 s6 |
| l5-everything-reachable | screens[6].widget.options[right] | correct option: A plane through the origin in 3D | correct | K: l5 s6 |
| l5-everything-reachable | screens[6].widget.options[all] | wrong option: All of 3D / why: Two weights move in only two directions. Filling 3D need... | correct | D: l5 s6 |
| l5-everything-reachable | screens[6].widget.options[line] | wrong option: A line through the origin / why: That happens only when the two columns a... | correct | D: l5 s6 |
| l5-everything-reachable | screens[6].widget.options[offset] | wrong option: A plane that may miss the origin / why: Weights $\mathbf{x} = \mathbf{0}$... | correct | D: l5 s6 |
| l5-everything-reachable | screens[6].feedback.correct | Two independent directions span a plane, and it passes through the origin. | correct | D: l5 s6 |
| l5-everything-reachable | screens[6].feedback.generic | Not quite right. Count the directions the two columns give. | correct | D: l5 s6 |
| l5-everything-reachable | screens[6].explain.text | All combinations of two non-parallel arrows fill a plane. It contains $\mathbf{0}$, fro... | correct | D: l5 s6 |
| l5-everything-reachable | screens[7].prose | Why is $\mathbf{A}\mathbf{x}$ a combination of the columns? Take a general $2 \times 2$... | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].widget.lines[0] | $\mathbf{A}\mathbf{x} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x_1... | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].widget.lines[1] | $= \begin{pmatrix} a x_1 + b x_2 \\ c x_1 + d x_2 \end{pmatrix}$, each row times $\math... | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].widget.lines[2] | $= \begin{pmatrix} a x_1 \\ c x_1 \end{pmatrix} + \begin{pmatrix} b x_2 \\ d x_2 \end{p... | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].widget.lines[3] | $= x_1\begin{pmatrix} a \\ c \end{pmatrix} + x_2\begin{pmatrix} b \\ d \end{pmatrix}$, ... | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].widget.answer | order d1 d2 d3 d4 | correct | K: l5 s7 |
| l5-everything-reachable | screens[7].feedback.byKey.d3 | You can only split the entries once the product is multiplied out. | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].feedback.byKey.d4 | Taking out $x_1$ and $x_2$ needs them in separate vectors first. | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].hints[0] | Start from the product itself. | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].hints[1] | Multiply out first, then split the result into two vectors. | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].hints[2] | The last line pulls $x_1$ and $x_2$ out as weights. | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].feedback.correct | Row by row, then split, then factor out the weights. | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].feedback.generic | Not quite right. Multiply out before you split anything. | correct | D: l5 s7 |
| l5-everything-reachable | screens[7].explain.text | Row times $\mathbf{x}$ gives $ax_1 + bx_2$ and $cx_1 + dx_2$. Splitting the terms and t... | correct | D: l5 s7 |
| l5-everything-reachable | screens[8].prose | A desk hedges with two instruments. The table gives each one’s exposure per contract to... | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].canvas.state.caption | The sensitivity matrix $\mathbf{S}$: one column per instrument | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].widget.options[right] | correct option: $(-30, 10, -4)$ | correct | K: l5 s8 |
| l5-everything-reachable | screens[8].widget.options[future-only] | wrong option: $(-30, 10, -6)$ / why: You matched the FX of the futures alone, $0.2 \tim... | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].widget.options[pure-fx] | wrong option: $(0, 0, 5)$ / why: Pure FX needs no equity and no rates exposure, so no c... | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].widget.options[no-fx] | wrong option: $(-30, 10, 0)$ / why: You checked equity and rates only. The contracts th... | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].hints[0] | Holding $a$ futures and $b$ swaps gives exposure $(10a, 5b, 2a + b)$. | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].hints[1] | Equity and rates fix $a$ and $b$. FX is then forced. | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].hints[2] | To cancel equity $-30$ and rates $10$ you need $a = 3$ and $b = -2$. Their FX is $6 - 2... | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].feedback.correct | 3 futures and $-2$ swaps give $(30, -10, 4)$, which cancels it. | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].feedback.generic | Not quite right. A book is hedgeable only if its exposure is in $C(\mathbf{S})$: FX mus... | correct | D: l5 s8 |
| l5-everything-reachable | screens[8].explain.text | Holding $a$ futures and $b$ swaps gives $(10a, 5b, 2a + b)$. To cancel $(-30, 10, -4)$ ... | correct | D: l5 s8 |
| l5-everything-reachable | quiz[0].prose | $\mathbf{A}$ has columns $(1, 3)$ and $(2, 6)$. | correct | D: l5 q0 |
| l5-everything-reachable | quiz[0].widget.options[right] | correct option: $(3, 9)$ | correct | K: l5 q0 |
| l5-everything-reachable | quiz[0].widget.options[swap] | wrong option: $(9, 3)$ / why: You read the ratio the wrong way round. The second entry ... | correct | D: l5 q0 |
| l5-everything-reachable | quiz[0].widget.options[close] | wrong option: $(3, 8)$ / why: Close, but 8 is not $3 \times 3$. Both columns have secon... | correct | D: l5 q0 |
| l5-everything-reachable | quiz[0].widget.options[row] | wrong option: $(1, 2)$ / why: That is the first row of $\mathbf{A}$, not a column. Colu... | correct | D: l5 q0 |
| l5-everything-reachable | quiz[0].feedback.correct | $(3, 9) = 3 \cdot (1, 3)$. | correct | D: l5 q0 |
| l5-everything-reachable | quiz[0].feedback.generic | Not quite right. Both columns lie on the line $y = 3x$. | correct | D: l5 q0 |
| l5-everything-reachable | quiz[0].explain.text | $(2, 6) = 2 \cdot (1, 3)$, so $C(\mathbf{A})$ is the line $y = 3x$. Only $(3, 9)$ lies ... | correct | D: l5 q0 |
| l5-everything-reachable | quiz[1].prose | $\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 0 & 1 \\ 3 & 4 \end{pmatrix}$ and $\mathbf{b} = ... | correct | D: l5 q1 |
| l5-everything-reachable | quiz[1].widget.answer | key 11; accept line: 11: $x_2 = 2$, $x_1 = 1$, so $c = 3 + 8$. | correct | K: l5 q1 |
| l5-everything-reachable | quiz[1].widget.wrong[copied] | slip 23: You took $x_1 = 5$ from the first entry. Row 1 is $x_1 + 2x_2 = 5$, so $x_1 = 1$. | correct | S: l5 q1 |
| l5-everything-reachable | quiz[1].widget.wrong[sum] | slip 7: You added the first two entries of $\mathbf{b}$. Row 3 is $3x_1 + 4x_2$. | correct | S: l5 q1 |
| l5-everything-reachable | quiz[1].feedback.correct | $\mathbf{x} = (1, 2)$, so $c = 3 \cdot 1 + 4 \cdot 2 = 11$. | correct | D: l5 q1 |
| l5-everything-reachable | quiz[1].feedback.generic | Not quite right. Solve rows 1 and 2 for the weights, then use row 3. | correct | D: l5 q1 |
| l5-everything-reachable | quiz[1].explain.text | Row 2 gives $x_2 = 2$. Row 1 gives $x_1 + 4 = 5$, so $x_1 = 1$. Row 3 then forces $c = ... | correct | D: l5 q1 |
| l5-everything-reachable | quiz[2].prose | $\mathbf{A}$ is $2 \times 3$, with columns $(1, 0)$, $(0, 1)$ and $(1, 1)$. | correct | D: l5 q2 |
| l5-everything-reachable | quiz[2].widget.options[right] | correct option: The whole plane | correct | K: l5 q2 |
| l5-everything-reachable | quiz[2].widget.options[3d] | wrong option: All of 3D / why: Each column has two entries, so every combination lives ... | correct | D: l5 q2 |
| l5-everything-reachable | quiz[2].widget.options[line] | wrong option: A line through the origin / why: $(1, 0)$ and $(0, 1)$ point in different... | correct | D: l5 q2 |
| l5-everything-reachable | quiz[2].feedback.correct | $(1, 0)$ and $(0, 1)$ alone reach every point of the plane. | correct | D: l5 q2 |
| l5-everything-reachable | quiz[2].feedback.generic | Not quite right. Count the entries in each column first. | correct | D: l5 q2 |
| l5-everything-reachable | quiz[2].explain.text | Any $(p, q)$ equals $p(1, 0) + q(0, 1)$. So $C(\mathbf{A})$ is the whole plane. The thi... | correct | D: l5 q2 |
| l5-everything-reachable | quiz[3].prose | $\mathbf{A}\mathbf{x} = \mathbf{b}$ and $\mathbf{A}\mathbf{y} = \mathbf{c}$ both have s... | correct | D: l5 q3 |
| l5-everything-reachable | quiz[3].widget.options[right] | correct option: Yes: $\mathbf{A}(\mathbf{x} + \mathbf{y}) = \mathbf{b} + \mathbf{c}$ | correct | K: l5 q3 |
| l5-everything-reachable | quiz[3].widget.options[maybe] | wrong option: Only if $\mathbf{b}$ and $\mathbf{c}$ are parallel / why: Parallel or not... | correct | D: l5 q3 |
| l5-everything-reachable | quiz[3].widget.options[no] | wrong option: Not necessarily: the sum may leave the column space / why: Adding two com... | correct | D: l5 q3 |
| l5-everything-reachable | quiz[3].feedback.correct | Combinations of combinations are combinations. | correct | D: l5 q3 |
| l5-everything-reachable | quiz[3].feedback.generic | Not quite right. Try the input $\mathbf{x} + \mathbf{y}$. | correct | D: l5 q3 |
| l5-everything-reachable | quiz[3].explain.text | $\mathbf{A}(\mathbf{x} + \mathbf{y}) = \mathbf{A}\mathbf{x} + \mathbf{A}\mathbf{y} = \m... | imprecise | Finding 6: "always a line, a plane or more" omits {0} |
| l5-everything-reachable | summary.ideas[0] | $\mathbf{A}\mathbf{x}$ is a combination of the columns of $\mathbf{A}$, with the entrie... | correct | D: l5 |
| l5-everything-reachable | summary.ideas[1] | The column space $C(\mathbf{A})$ holds every such combination: a line, a plane or more,... | imprecise | Finding 6: the zero matrix has C(A) = {0}; Strang s3.1 lists the zero subspace |
| l5-everything-reachable | summary.ideas[2] | $\mathbf{A}\mathbf{x} = \mathbf{b}$ has a solution exactly when $\mathbf{b}$ is in $C(\... | correct | D: l5 |
| l5-everything-reachable | summary.formula | C(\mathbf{A}) = \{\, x_1\mathbf{a}_1 + \cdots + x_n\mathbf{a}_n \,\} / Count the direct... | correct | D: l5 |
| l5-everything-reachable | summary.trap | A square matrix need not reach everything. A column that is a combination of the others... | correct | D: l5 |
| l6-inputs-to-zero | objectives[0] | Find the nullspace from the free variables. | correct | D: l6 |
| l6-inputs-to-zero | objectives[1] | Tell pivot variables from free variables after elimination. | correct | D: l6 |
| l6-inputs-to-zero | screens[0].prose | The matrix from last time has columns $\mathbf{a}_1 = (1, 2)$ and $\mathbf{a}_2 = (2, 4... | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[0].widget.options[zero] | wrong option: $x_1 = 0,\ x_2 = 0$ / why: That works for every matrix, so it tells us no... | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[0].widget.options[right] | correct option: $x_1 = 2,\ x_2 = -1$ | correct | K: l6 s0 |
| l6-inputs-to-zero | screens[0].widget.options[one-each] | wrong option: $x_1 = 1,\ x_2 = -1$ / why: That gives $(1 - 2, 2 - 4) = (-1, -2)$. One c... | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[0].widget.options[swapped] | wrong option: $x_1 = -1,\ x_2 = 2$ / why: You put the 2 on $\mathbf{a}_2$. That gives $... | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[0].hints[0] | $\mathbf{a}_2$ is twice $\mathbf{a}_1$. How many copies of $\mathbf{a}_1$ does one $\ma... | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[0].feedback.correct | $2\mathbf{a}_1 - \mathbf{a}_2 = (2, 4) - (2, 4) = (0, 0)$. | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[0].feedback.generic | Not quite right. Try each pair on the sliders and watch where $\mathbf{A}\mathbf{x}$ ends. | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[0].explain.text | $2\mathbf{a}_1$ goes out to $(2, 4)$, and $-\mathbf{a}_2$ comes straight back. The chai... | correct | D: l6 s0 |
| l6-inputs-to-zero | screens[1].prose | Now we look at the inputs instead. Each point is an input $\mathbf{x} = (x_1, x_2)$, fo... | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[1].widget.options[right] | correct option: On the line through the origin and $(2, -1)$ | correct | K: l6 s1 |
| l6-inputs-to-zero | screens[1].widget.options[two] | wrong option: Only at $(2, -1)$ and the origin / why: Try $(4, -2)$: $\mathbf{A}\mathbf... | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[1].widget.options[offset] | wrong option: On a line that misses the origin / why: $\mathbf{x} = (0, 0)$ always give... | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[1].widget.options[all] | wrong option: Everywhere: $\mathbf{A}$ flattens every input to zero / why: Try $(1, 0)$... | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[1].hints[0] | Drag $\mathbf{x}$ to $(4, -2)$, then to $(-2, 1)$. Read $\mathbf{A}\mathbf{x}$ each time. | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[1].feedback.correct | Every multiple of $(2, -1)$ goes to zero, and nothing else does. | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[1].feedback.generic | Not quite right. Drag $\mathbf{x}$ to several points where $\mathbf{A}\mathbf{x} = (0, ... | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[1].explain.text | $\mathbf{A}\mathbf{x} = (x_1 + 2x_2)(1, 2)$, which is zero exactly when $x_1 + 2x_2 = 0... | correct | D: l6 s1 |
| l6-inputs-to-zero | screens[2].prose | The inputs with $\mathbf{A}\mathbf{x} = \mathbf{0}$ form the **nullspace** $N(\mathbf{A... | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].widget.options[right] | correct option: $x_2$ and $x_3$ | correct | K: l6 s2 |
| l6-inputs-to-zero | screens[2].widget.options[x1] | wrong option: $x_1$ only / why: $x_1$ sits in the pivot column. Row 1 fixes it once $x_... | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].widget.options[x3] | wrong option: $x_3$ only / why: Row 2 vanished, so it pins nothing down. Columns 2 and ... | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].widget.options[none] | wrong option: None of them / why: One equation cannot fix three unknowns. Only $x_1$ is... | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].hints[0] | After elimination, only row 1 says anything. | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].hints[1] | The pivot is circled in column 1. Columns 2 and 3 have none. | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].hints[2] | Row 1 reads $x_1 + 2x_2 + 3x_3 = 0$. Pick $x_2$ and $x_3$, and $x_1$ follows. | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].feedback.correct | Columns 2 and 3 have no pivot, so $x_2$ and $x_3$ are free. | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].feedback.generic | Not quite right. Find the columns that hold a pivot after elimination. | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[2].explain.text | Column 1 holds the pivot, so $x_1$ is a **pivot variable**. Columns 2 and 3 have none, ... | correct | D: l6 s2 |
| l6-inputs-to-zero | screens[3].prose | Set one free variable to 1 and the other to 0. Row 1 then fixes $x_1$. Each result is a... | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[3].canvas.state.caption | Row 1: $x_1 + 2x_2 + 3x_3 = 0$ | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[3].widget.rows[0][1] | key -2: Check $\mathbf{s}_1$: with $x_2 = 1$ and $x_3 = 0$, row 1 reads $x_1 + 2 = 0$. | correct | K: l6 s3 |
| l6-inputs-to-zero | screens[3].widget.rows[1][1] | key -3: Check $\mathbf{s}_2$: with $x_2 = 0$ and $x_3 = 1$, row 1 reads $x_1 + 3 = 0$. | correct | K: l6 s3 |
| l6-inputs-to-zero | screens[3].hints[0] | Put $x_2 = 1$ and $x_3 = 0$ into $x_1 + 2x_2 + 3x_3 = 0$. | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[3].hints[1] | Row 1 is the only equation left. | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[3].hints[2] | $x_1 + 2 = 0$ gives $x_1 = -2$. Then $x_1 + 3 = 0$ gives $x_1 = -3$. | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[3].feedback.correct | $\mathbf{s}_1 = (-2, 1, 0)$ and $\mathbf{s}_2 = (-3, 0, 1)$. | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[3].feedback.generic | Not quite right. Each row of the table must make $x_1 + 2x_2 + 3x_3$ equal to 0. | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[3].explain.text | With $x_2 = 1$, $x_3 = 0$, row 1 gives $x_1 = -2$. With $x_2 = 0$, $x_3 = 1$, it gives ... | correct | D: l6 s3 |
| l6-inputs-to-zero | screens[4].prose | Every combination $c_1\mathbf{s}_1 + c_2\mathbf{s}_2$ also satisfies row 1. So $N(\math... | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].canvas.state.caption | Row 1: $x_1 + 2x_2 + 3x_3 = 0$ | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].widget.options[a] | correct option: $(1, 1, -1)$ | correct | K: l6 s4 |
| l6-inputs-to-zero | screens[4].widget.options[b] | correct option: $(3, 0, -1)$ | correct | K: l6 s4 |
| l6-inputs-to-zero | screens[4].widget.options[c] | correct option: $(0, 0, 0)$ | correct | K: l6 s4 |
| l6-inputs-to-zero | screens[4].widget.options[d] | wrong option: $(1, 1, 1)$ / why: $1 + 2 + 3 = 6$, not 0. Equal entries do not make the ... | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].widget.options[e] | wrong option: $(2, 1, 0)$ / why: $2 + 2 + 0 = 4$. The sign of $x_1$ must be opposite to... | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].feedback.byKey.c | You left out the zero vector. $\mathbf{A}\mathbf{0} = \mathbf{0}$, so it is in every nu... | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].hints[0] | Test each vector in $x_1 + 2x_2 + 3x_3$. | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].hints[1] | Row 1 is the whole test. | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].hints[2] | $(1, 1, -1)$: $1 + 2 - 3 = 0$. $(3, 0, -1)$: $3 - 3 = 0$. The zero vector always passes. | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].feedback.correct | Three of the five make row 1 vanish. | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].feedback.generic | Not quite right. Put each vector into $x_1 + 2x_2 + 3x_3$ and keep those giving 0. | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[4].explain.text | $(1, 1, -1) = \mathbf{s}_1 - \mathbf{s}_2$ and $(3, 0, -1) = -\mathbf{s}_2$, and $\math... | correct | D: l6 s4 |
| l6-inputs-to-zero | screens[5].prose | A new matrix, $\mathbf{A} = \begin{pmatrix}1&1\\1&2\end{pmatrix}$. One elimination step... | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].widget.options[right] | correct option: Only the zero vector, $\{\mathbf{0}\}$ | correct | K: l6 s5 |
| l6-inputs-to-zero | screens[5].widget.options[line] | wrong option: A line through the origin / why: A line needs a free variable. Both colum... | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].widget.options[empty] | wrong option: Empty: no input gives $\mathbf{0}$ / why: $\mathbf{x} = \mathbf{0}$ alway... | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].hints[0] | Count the free variables first. | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].hints[1] | Both columns have a circled pivot. | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].hints[2] | Row 2 gives $x_2 = 0$, and row 1 then gives $x_1 = 0$. | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].feedback.correct | No free variables, so only $\mathbf{x} = \mathbf{0}$. | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].feedback.generic | Not quite right. Solve the reduced rows from the bottom up with right-hand side 0. | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[5].explain.text | Back substitution gives $x_2 = 0$, then $x_1 = 0$. With a pivot in every column, $\math... | correct | D: l6 s5 |
| l6-inputs-to-zero | screens[6].prose | Here $\mathbf{A} = \begin{pmatrix}1&-1\\-2&2\end{pmatrix}$. No entry is zero. | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].widget.options[nonzero-matrix] | wrong option: No. $\mathbf{A}$ is not the zero matrix, so only $\mathbf{x} = \mathbf{0}... | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].widget.options[right] | correct option: Yes, $\mathbf{x} = (1, 1)$ | correct | K: l6 s6 |
| l6-inputs-to-zero | screens[6].widget.options[alternate] | wrong option: Yes, $\mathbf{x} = (1, -1)$ / why: Check it: $(1 + 1, -2 - 2) = (2, -4)$.... | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].feedback.byKey.nonzero-matrix | Non-zero entries do not stop cancelling. The columns $(1, -2)$ and $(-1, 2)$ point oppo... | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].hints[0] | Compare the two columns. | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].hints[1] | Column 2 is $-1$ times column 1. | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].hints[2] | Then $1 \cdot \mathbf{a}_1 + 1 \cdot \mathbf{a}_2 = \mathbf{0}$. | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].feedback.correct | $(1 - 1, -2 + 2) = (0, 0)$. | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].feedback.generic | Not quite right. Eliminate first, then look for a column without a pivot. | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[6].explain.text | Elimination, $R_2 + 2R_1$, turns row 2 into zeros. Column 2 has no pivot, so $x_2$ is f... | correct | D: l6 s6 |
| l6-inputs-to-zero | screens[7].prose | You followed the same steps each time. Eliminate. Each column without a pivot gives a f... | correct | D: l6 s7 |
| l6-inputs-to-zero | screens[7].widget.options[right] | correct option: 2 | correct | K: l6 s7 |
| l6-inputs-to-zero | screens[7].widget.options[pivots] | wrong option: 3 / why: That counts the pivot columns. Special solutions come from the c... | correct | D: l6 s7 |
| l6-inputs-to-zero | screens[7].widget.options[cols] | wrong option: 5 / why: That counts every column. Only the free ones give special soluti... | correct | D: l6 s7 |
| l6-inputs-to-zero | screens[7].widget.options[zero] | wrong option: 0 / why: Three equations cannot pin down five unknowns. Two stay free. | correct | D: l6 s7 |
| l6-inputs-to-zero | screens[7].feedback.correct | $5 - 3 = 2$ free variables, one special solution each. | correct | D: l6 s7 |
| l6-inputs-to-zero | screens[7].feedback.generic | Not quite right. Count the columns with no pivot. | correct | D: l6 s7 |
| l6-inputs-to-zero | screens[7].explain.text | Five columns, three with pivots, leaves two free variables. Each gives one special solu... | correct | D: l6 s7 |
| l6-inputs-to-zero | screens[8].prose | Here is the general solution of $\mathbf{A}\mathbf{x} = \mathbf{0}$ for $\mathbf{A} = \... | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].widget.lines[0] | $x_1 + 2x_2 + 3x_3 = 0$, the one equation left after elimination | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].widget.lines[1] | $x_1 = -2x_2 - 3x_3$, solve for the pivot variable | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].widget.lines[2] | $\mathbf{x} = (-2x_2 - 3x_3,\ x_2,\ x_3)$, write the whole input using the free variables | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].widget.lines[3] | $\mathbf{x} = x_2(-2, 1, 0) + x_3(-3, 0, 1)$, split by free variable: $x_2\mathbf{s}_1 ... | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].widget.answer | order d1 d2 d3 d4 | correct | K: l6 s8 |
| l6-inputs-to-zero | screens[8].feedback.byKey.d3 | You can only write $\mathbf{x}$ in free variables once $x_1$ is solved for. | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].feedback.byKey.d4 | Splitting by free variable needs the whole vector written out first. | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].hints[0] | Start from what elimination leaves. | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].hints[1] | Solve for the pivot variable before writing the vector. | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].hints[2] | The last line separates the $x_2$ terms from the $x_3$ terms. | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].feedback.correct | Eliminate, solve for the pivot variable, then split by free variable. | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].feedback.generic | Not quite right. Start from the equation left after elimination. | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[8].explain.text | Elimination leaves one equation, which fixes $x_1$. Writing $\mathbf{x}$ through $x_2$ ... | correct | D: l6 s8 |
| l6-inputs-to-zero | screens[9].prose | A portfolio holds stocks A, B and C. The table gives each stock’s exposure per £1 held.... | correct | D: l6 s9 |
| l6-inputs-to-zero | screens[9].canvas.state.caption | The exposure matrix $\mathbf{E}$ | correct | D: l6 s9 |
| l6-inputs-to-zero | screens[9].widget.answer | key -20000; accept line: $-20000$: sell £20,000 of C, after buying £10,000 each of A an... | correct | K: l6 s9 |
| l6-inputs-to-zero | screens[9].widget.wrong[sign] | slip 20000: Buying more C would add beta. To cancel the beta you added, you sell C. | correct | S: l6 s9 |
| l6-inputs-to-zero | screens[9].widget.wrong[beta-only] | slip -12000: You cancelled the beta of A alone. Size forces you to buy £10,000 of B as ... | correct | S: l6 s9 |
| l6-inputs-to-zero | screens[9].widget.wrong[one-for-one] | slip -10000: Swapping £1 for £1 ignores the betas and the size row. Solve both rows of ... | correct | S: l6 s9 |
| l6-inputs-to-zero | screens[9].hints[0] | Size must stay unchanged too. What does that force you to do in B? | correct | D: l6 s9 |
| l6-inputs-to-zero | screens[9].hints[1] | Size: $0.5a - 0.5b = 0$, so $b = a$. | correct | D: l6 s9 |
| l6-inputs-to-zero | screens[9].hints[2] | Beta: $1.2(10000) + 0.8(10000) + c = 0$. | correct | D: l6 s9 |
| l6-inputs-to-zero | screens[9].feedback.correct | Buy £10,000 of A and of B, sell £20,000 of C. | correct | D: l6 s9 |
| l6-inputs-to-zero | screens[9].feedback.generic | Not quite right. Write $\mathbf{E}\mathbf{t} = \mathbf{0}$ as two equations, one per ro... | correct | D: l6 s9 |
| l6-inputs-to-zero | screens[9].explain.text | The size row forces $b = a = 10000$. The beta row then needs $12000 + 8000 + c = 0$, so... | correct | D: l6 s9 |
| l6-inputs-to-zero | quiz[0].prose | $\mathbf{A} = \begin{pmatrix}1&3\\2&6\end{pmatrix}$. Elimination leaves $x_1 + 3x_2 = 0... | correct | D: l6 q0 |
| l6-inputs-to-zero | quiz[0].widget.options[right] | correct option: $(-3, 1)$ | correct | K: l6 q0 |
| l6-inputs-to-zero | quiz[0].widget.options[sign] | wrong option: $(3, 1)$ / why: You dropped the minus sign: $3 + 3 = 6$, not 0. | correct | D: l6 q0 |
| l6-inputs-to-zero | quiz[0].widget.options[swap] | wrong option: $(1, -3)$ / why: You set the pivot variable to 1. The free variable $x_2$... | correct | D: l6 q0 |
| l6-inputs-to-zero | quiz[0].widget.options[row] | wrong option: $(1, 3)$ / why: That is the first row of $\mathbf{A}$, not an input it se... | correct | D: l6 q0 |
| l6-inputs-to-zero | quiz[0].feedback.correct | $x_2 = 1$ gives $x_1 = -3$. | correct | D: l6 q0 |
| l6-inputs-to-zero | quiz[0].feedback.generic | Not quite right. Set the free variable to 1 and solve for the other. | correct | D: l6 q0 |
| l6-inputs-to-zero | quiz[0].explain.text | Set $x_2 = 1$. Then $x_1 + 3 = 0$, so $x_1 = -3$. Every multiple of $(-3, 1)$ is in $N(... | correct | D: l6 q0 |
| l6-inputs-to-zero | quiz[1].prose | After elimination, $\mathbf{U} = \begin{pmatrix}1&0&2\\0&1&-1\end{pmatrix}$. Column 3 h... | correct | D: l6 q1 |
| l6-inputs-to-zero | quiz[1].widget.answer | key -2; accept line: $-2$: row 1 reads $x_1 + 2 = 0$. | correct | K: l6 q1 |
| l6-inputs-to-zero | quiz[1].widget.wrong[sign] | slip 2: Row 1 reads $x_1 + 2 = 0$, so $x_1$ is negative. | correct | S: l6 q1 |
| l6-inputs-to-zero | quiz[1].widget.wrong[row2] | slip 1: That is $x_2$, from row 2: $x_2 - 1 = 0$. Row 1 gives $x_1$. | correct | S: l6 q1 |
| l6-inputs-to-zero | quiz[1].feedback.correct | $x_1 = -2$, and the special solution is $(-2, 1, 1)$. | correct | D: l6 q1 |
| l6-inputs-to-zero | quiz[1].feedback.generic | Not quite right. Row 1 is $x_1 + 2x_3 = 0$. | correct | D: l6 q1 |
| l6-inputs-to-zero | quiz[1].explain.text | Row 1: $x_1 + 2(1) = 0$, so $x_1 = -2$. Row 2: $x_2 - 1 = 0$, so $x_2 = 1$. The special... | correct | D: l6 q1 |
| l6-inputs-to-zero | quiz[2].prose | $N(\mathbf{A})$ contains a vector $\mathbf{s} \neq \mathbf{0}$, and $\mathbf{x}_p$ solv... | correct | D: l6 q2 |
| l6-inputs-to-zero | quiz[2].widget.options[right] | correct option: Infinitely many: $\mathbf{x}_p + c\mathbf{s}$ for every $c$ | correct | K: l6 q2 |
| l6-inputs-to-zero | quiz[2].widget.options[one] | wrong option: Exactly one, $\mathbf{x}_p$ / why: $\mathbf{A}(\mathbf{x}_p + \mathbf{s})... | correct | D: l6 q2 |
| l6-inputs-to-zero | quiz[2].widget.options[two] | wrong option: Exactly two, $\mathbf{x}_p$ and $\mathbf{x}_p + \mathbf{s}$ / why: Any mu... | correct | D: l6 q2 |
| l6-inputs-to-zero | quiz[2].feedback.correct | Adding any nullspace vector leaves $\mathbf{A}\mathbf{x}$ unchanged. | correct | D: l6 q2 |
| l6-inputs-to-zero | quiz[2].feedback.generic | Not quite right. Compute $\mathbf{A}(\mathbf{x}_p + c\mathbf{s})$. | correct | D: l6 q2 |
| l6-inputs-to-zero | quiz[2].explain.text | $\mathbf{A}(\mathbf{x}_p + c\mathbf{s}) = \mathbf{A}\mathbf{x}_p + c\mathbf{A}\mathbf{s... | correct | D: l6 q2 |
| l6-inputs-to-zero | quiz[3].prose | Two stocks both have market beta 1.5. A trade buys £$a$ of the first and £$b$ of the se... | correct | D: l6 q3 |
| l6-inputs-to-zero | quiz[3].widget.options[right] | correct option: Every trade with $b = -a$ | correct | K: l6 q3 |
| l6-inputs-to-zero | quiz[3].widget.options[none] | wrong option: Only the empty trade / why: $\mathbf{E} = (1.5,\ 1.5)$ has a free variabl... | correct | D: l6 q3 |
| l6-inputs-to-zero | quiz[3].widget.options[same] | wrong option: Every trade with $b = a$ / why: Buying both adds $1.5a + 1.5a = 3a$ of be... | correct | D: l6 q3 |
| l6-inputs-to-zero | quiz[3].feedback.correct | $1.5a + 1.5b = 0$ exactly when $b = -a$. | correct | D: l6 q3 |
| l6-inputs-to-zero | quiz[3].feedback.generic | Not quite right. Solve $1.5a + 1.5b = 0$. | correct | D: l6 q3 |
| l6-inputs-to-zero | quiz[3].explain.text | The beta change is $1.5a + 1.5b$. It is zero when $b = -a$: a line of trades, the nulls... | correct | D: l6 q3 |
| l6-inputs-to-zero | summary.ideas[0] | The nullspace $N(\mathbf{A})$ holds every $\mathbf{x}$ with $\mathbf{A}\mathbf{x} = \ma... | correct | D: l6 |
| l6-inputs-to-zero | summary.ideas[1] | Eliminate. Each column without a pivot gives a free variable and one special solution. | correct | D: l6 |
| l6-inputs-to-zero | summary.ideas[2] | $N(\mathbf{A})$ is every combination of the special solutions. It is a line, a plane, o... | correct | D: l6 |
| l6-inputs-to-zero | summary.formula | N(\mathbf{A}) = \{\mathbf{x} : \mathbf{A}\mathbf{x} = \mathbf{0}\} / Special solutions:... | correct | D: l6 |
| l6-inputs-to-zero | summary.trap | Non-zero entries do not mean only $\mathbf{x} = \mathbf{0}$ works. Columns can cancel. | correct | D: l6 |
| l7-bases | objectives[0] | Test vectors for independence and choose a basis. | correct | D: l7 |
| l7-bases | objectives[1] | Read the dimension of a space as the size of any basis. | correct | D: l7 |
| l7-bases | screens[0].prose | Three arrows in the plane: $\mathbf{u} = (2, 1)$, $\mathbf{v} = (1, 3)$ and $\mathbf{w}... | correct | D: l7 s0 |
| l7-bases | screens[0].widget.answer | key ['u', 'v', 'w'] | correct | K: l7 s0 |
| l7-bases | screens[0].widget.wrong[only-sum] | wrong set ['w']: You spotted $\mathbf{w} = \mathbf{u} + \mathbf{v}$. Rearranged, $\math... | correct | S: l7 s0 |
| l7-bases | screens[0].feedback.byKey.u | You missed $\mathbf{u}$: $\mathbf{u} = \mathbf{w} - \mathbf{v} = (3 - 1, 4 - 3)$. | correct | D: l7 s0 |
| l7-bases | screens[0].feedback.byKey.v | You missed $\mathbf{v}$: $\mathbf{v} = \mathbf{w} - \mathbf{u} = (3 - 2, 4 - 1)$. | correct | D: l7 s0 |
| l7-bases | screens[0].feedback.byKey.w | You missed $\mathbf{w}$: $\mathbf{w} = \mathbf{u} + \mathbf{v}$. | correct | D: l7 s0 |
| l7-bases | screens[0].hints[0] | Add $\mathbf{u}$ and $\mathbf{v}$. What do you get? | correct | D: l7 s0 |
| l7-bases | screens[0].hints[1] | $\mathbf{w} = \mathbf{u} + \mathbf{v}$. Now rearrange that equation. | correct | D: l7 s0 |
| l7-bases | screens[0].hints[2] | $\mathbf{u} = \mathbf{w} - \mathbf{v}$ and $\mathbf{v} = \mathbf{w} - \mathbf{u}$. | correct | D: l7 s0 |
| l7-bases | screens[0].feedback.correct | Each arrow can be built from the other two. | correct | D: l7 s0 |
| l7-bases | screens[0].feedback.generic | Not quite right. Find one relation between the three arrows, then rearrange it. | correct | D: l7 s0 |
| l7-bases | screens[0].explain.text | The parallelogram shows $\mathbf{u} + \mathbf{v} = \mathbf{w}$. Move terms across and e... | correct | D: l7 s0 |
| l7-bases | screens[1].prose | The sliders set weights $c_1$, $c_2$ and $c_3$. The arrows chain $c_1\mathbf{u}$, then ... | correct | D: l7 s1 |
| l7-bases | screens[1].widget.options[zero] | wrong option: $c_1 = c_2 = c_3 = 0$ / why: That always works and tells us nothing. We w... | correct | D: l7 s1 |
| l7-bases | screens[1].widget.options[right] | correct option: $c_1 = 1,\ c_2 = 1,\ c_3 = -1$ | correct | K: l7 s1 |
| l7-bases | screens[1].widget.options[all-one] | wrong option: $c_1 = c_2 = c_3 = 1$ / why: Adding all three goes out to $(6, 8)$. $\mat... | correct | D: l7 s1 |
| l7-bases | screens[1].widget.options[flip-v] | wrong option: $c_1 = 1,\ c_2 = -1,\ c_3 = 1$ / why: That ends at $(2 - 1 + 3, 1 - 3 + 4... | correct | D: l7 s1 |
| l7-bases | screens[1].hints[0] | Recall $\mathbf{w} = \mathbf{u} + \mathbf{v}$. Which weight undoes the trip out along $... | correct | D: l7 s1 |
| l7-bases | screens[1].feedback.correct | $\mathbf{u} + \mathbf{v} - \mathbf{w} = \mathbf{0}$. | correct | D: l7 s1 |
| l7-bases | screens[1].feedback.generic | Not quite right. Set each pair of weights on the sliders and watch where the chain ends. | correct | D: l7 s1 |
| l7-bases | screens[1].explain.text | With weights $(1, 1, -1)$ the chain goes out along $\mathbf{u}$ and $\mathbf{v}$, then ... | correct | D: l7 s1 |
| l7-bases | screens[2].prose | Vectors are **independent** when the only combination giving $\mathbf{0}$ has every wei... | correct | D: l7 s2 |
| l7-bases | screens[2].widget.options[right] | correct option: $\mathbf{a}$ and $\mathbf{b}$ | correct | K: l7 s2 |
| l7-bases | screens[2].widget.options[ac] | wrong option: $\mathbf{a}$ and $\mathbf{c}$ / why: $c_1(2, 1) + c_2(1, 2) = \mathbf{0}$... | correct | D: l7 s2 |
| l7-bases | screens[2].widget.options[bc] | wrong option: $\mathbf{b}$ and $\mathbf{c}$ / why: $\mathbf{b}$ and $\mathbf{c}$ point ... | correct | D: l7 s2 |
| l7-bases | screens[2].hints[0] | Look for two arrows on the same line through the origin, even if they point opposite ways. | correct | D: l7 s2 |
| l7-bases | screens[2].hints[1] | Compare $\mathbf{b}$ with $\mathbf{a}$. | correct | D: l7 s2 |
| l7-bases | screens[2].hints[2] | $\mathbf{b} = -2\mathbf{a}$, so $2\mathbf{a} + \mathbf{b} = \mathbf{0}$. | correct | D: l7 s2 |
| l7-bases | screens[2].feedback.correct | $2\mathbf{a} + \mathbf{b} = \mathbf{0}$ with weights $(2, 1)$. | correct | D: l7 s2 |
| l7-bases | screens[2].feedback.generic | Not quite right. Find a pair with non-zero weights that cancel. | correct | D: l7 s2 |
| l7-bases | screens[2].explain.text | $\mathbf{b} = -2\mathbf{a}$ points the opposite way along the same line. Weights $(2, 1... | correct | D: l7 s2 |
| l7-bases | screens[3].prose | In 3D we cannot eyeball it. Put the vectors $(1, 1, 0)$, $(0, 1, 1)$ and $(1, 0, 1)$ in... | correct | D: l7 s3 |
| l7-bases | screens[3].widget.answer | key 3; accept line: 3: one in each column. | correct | K: l7 s3 |
| l7-bases | screens[3].widget.wrong[two] | slip 2: Row 3 ends as $(0, 0, 2)$, not all zeros. Its 2 is a third pivot. | correct | S: l7 s3 |
| l7-bases | screens[3].hints[0] | A pivot is the first non-zero entry in a row, after elimination. | correct | D: l7 s3 |
| l7-bases | screens[3].hints[1] | Look at row 3 after elimination. | correct | D: l7 s3 |
| l7-bases | screens[3].hints[2] | Rows start with 1, 1 and 2, in columns 1, 2 and 3. | correct | D: l7 s3 |
| l7-bases | screens[3].feedback.correct | Three pivots, one in every column. | correct | D: l7 s3 |
| l7-bases | screens[3].feedback.generic | Not quite right. Count the rows that keep a non-zero entry after elimination. | correct | D: l7 s3 |
| l7-bases | screens[3].explain.text | Every column has a pivot, so there is no free variable. Then $\mathbf{A}\mathbf{c} = \m... | correct | D: l7 s3 |
| l7-bases | screens[4].prose | Back to the plane. Put $\mathbf{u}$, $\mathbf{v}$ and $\mathbf{w}$ from the start into ... | correct | D: l7 s4 |
| l7-bases | screens[4].widget.answer | key 2; accept line: 2: at most one pivot per row. | correct | K: l7 s4 |
| l7-bases | screens[4].widget.wrong[per-col] | slip 3: You expected one pivot per column. Each pivot also needs its own row, and there... | correct | S: l7 s4 |
| l7-bases | screens[4].hints[0] | Each pivot sits in its own row. | correct | D: l7 s4 |
| l7-bases | screens[4].hints[1] | Count the rows. | correct | D: l7 s4 |
| l7-bases | screens[4].hints[2] | Two rows, so at most two pivots. One of the three columns must miss out. | correct | D: l7 s4 |
| l7-bases | screens[4].feedback.correct | Two rows allow two pivots, so one column is always free. | correct | D: l7 s4 |
| l7-bases | screens[4].feedback.generic | Not quite right. Pivots need separate rows as well as separate columns. | correct | D: l7 s4 |
| l7-bases | screens[4].explain.text | With two rows there are at most two pivots, so one column is free. A free variable give... | correct | D: l7 s4 |
| l7-bases | screens[5].prose | Three vectors in 3D: $\mathbf{a}_1 = (1, 2, 3)$, $\mathbf{a}_2 = (4, 5, 6)$ and $\mathb... | correct | D: l7 s5 |
| l7-bases | screens[5].widget.options[pairwise] | wrong option: Yes. No two of them are parallel. / why: You checked pairs only. Dependen... | correct | D: l7 s5 |
| l7-bases | screens[5].widget.options[right] | correct option: No. $\mathbf{a}_3 = 2\mathbf{a}_2 - \mathbf{a}_1$. | correct | K: l7 s5 |
| l7-bases | screens[5].widget.options[sum] | wrong option: No. $\mathbf{a}_3 = \mathbf{a}_1 + \mathbf{a}_2$. / why: Check it: $\math... | correct | D: l7 s5 |
| l7-bases | screens[5].feedback.byKey.pairwise | You checked pairs only. Dependence can need all three at once: $\mathbf{a}_1 - 2\mathbf... | correct | D: l7 s5 |
| l7-bases | screens[5].hints[0] | Eliminate and count the pivots. | correct | D: l7 s5 |
| l7-bases | screens[5].hints[1] | $R_2 - 2R_1$ and $R_3 - 3R_1$ give rows $(0, -3, -6)$ and $(0, -6, -12)$. | correct | D: l7 s5 |
| l7-bases | screens[5].hints[2] | Then $R_3 - 2R_2$ is all zeros. Column 3 has no pivot. | correct | D: l7 s5 |
| l7-bases | screens[5].feedback.correct | $2(4, 5, 6) - (1, 2, 3) = (7, 8, 9)$. | correct | D: l7 s5 |
| l7-bases | screens[5].feedback.generic | Not quite right. Run elimination and look for a column without a pivot. | correct | D: l7 s5 |
| l7-bases | screens[5].explain.text | Elimination leaves row 3 all zeros, so column 3 has no pivot. Setting $c_3 = 1$ gives $... | correct | D: l7 s5 |
| l7-bases | screens[6].prose | A **basis** is a set of independent vectors that spans the space. Here $\mathbf{b}_1 = ... | correct | D: l7 s6 |
| l7-bases | screens[6].widget.options[right] | correct option: $c_1 = 2,\ c_2 = 1$ | correct | K: l7 s6 |
| l7-bases | screens[6].widget.options[coords] | wrong option: $c_1 = 3,\ c_2 = 1$ / why: Those are the coordinates of $\mathbf{p}$ on t... | correct | D: l7 s6 |
| l7-bases | screens[6].widget.options[swap] | wrong option: $c_1 = 1,\ c_2 = 2$ / why: $1(1, 1) + 2(1, -1) = (3, -1)$. You swapped th... | correct | D: l7 s6 |
| l7-bases | screens[6].hints[0] | Write it out: $c_1 + c_2 = 3$ and $c_1 - c_2 = 1$. | correct | D: l7 s6 |
| l7-bases | screens[6].hints[1] | Count steps along the skewed grid lines from the origin to $\mathbf{p}$. | correct | D: l7 s6 |
| l7-bases | screens[6].hints[2] | Add the two equations: $2c_1 = 4$. | correct | D: l7 s6 |
| l7-bases | screens[6].feedback.correct | $2(1, 1) + 1(1, -1) = (3, 1)$. | correct | D: l7 s6 |
| l7-bases | screens[6].feedback.generic | Not quite right. Solve $c_1 + c_2 = 3$ and $c_1 - c_2 = 1$. | correct | D: l7 s6 |
| l7-bases | screens[6].explain.text | $c_1 + c_2 = 3$ and $c_1 - c_2 = 1$ give $c_1 = 2$, $c_2 = 1$. On the skewed grid $\mat... | correct | D: l7 s6 |
| l7-bases | screens[7].prose | Four arrows: $\mathbf{p} = (1, 2)$, $\mathbf{q} = (1, -1)$, $\mathbf{r} = (2, 1)$ and $... | correct | D: l7 s7 |
| l7-bases | screens[7].widget.options[right] | correct option: $\{\mathbf{p}, \mathbf{q}\}$ | correct | K: l7 s7 |
| l7-bases | screens[7].widget.options[ps] | wrong option: $\{\mathbf{p}, \mathbf{s}\}$ / why: $\mathbf{s} = -\mathbf{p}$. They lie ... | correct | D: l7 s7 |
| l7-bases | screens[7].widget.options[pqr] | wrong option: $\{\mathbf{p}, \mathbf{q}, \mathbf{r}\}$ / why: These span the plane, but... | correct | D: l7 s7 |
| l7-bases | screens[7].widget.options[r] | wrong option: $\{\mathbf{r}\}$ / why: One vector spans a line, not the plane. | correct | D: l7 s7 |
| l7-bases | screens[7].hints[0] | A basis must span the plane and have no spare vector. | correct | D: l7 s7 |
| l7-bases | screens[7].hints[1] | Two of the arrows lie on one line. One arrow is the sum of two others. | correct | D: l7 s7 |
| l7-bases | screens[7].hints[2] | $\mathbf{p}$ and $\mathbf{q}$ point in different directions, and nothing in the set is ... | correct | D: l7 s7 |
| l7-bases | screens[7].feedback.correct | $\mathbf{p}$ and $\mathbf{q}$ are independent and span the plane. | correct | D: l7 s7 |
| l7-bases | screens[7].feedback.generic | Not quite right. Check each set: does it span the plane, and is any vector spare? | correct | D: l7 s7 |
| l7-bases | screens[7].explain.text | $\{\mathbf{p}, \mathbf{q}\}$ spans the plane with nothing spare. Every basis of the pla... | correct | D: l7 s7 |
| l7-bases | screens[8].prose | Vectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ are independent when $$c_1\mathbf{v}_1 + \c... | correct | D: l7 s8 |
| l7-bases | screens[8].widget.options[right] | correct option: They are dependent | correct | K: l7 s8 |
| l7-bases | screens[8].widget.options[pairs] | wrong option: They are independent if no two are parallel / why: Pairwise checks miss r... | correct | D: l7 s8 |
| l7-bases | screens[8].widget.options[basis] | wrong option: They could be a basis of 3D / why: A basis of 3D has exactly 3 vectors. F... | correct | D: l7 s8 |
| l7-bases | screens[8].feedback.correct | Three rows allow at most three pivots, and there are four columns. | correct | D: l7 s8 |
| l7-bases | screens[8].feedback.generic | Not quite right. Count the most pivots a $3 \times 4$ matrix can have. | correct | D: l7 s8 |
| l7-bases | screens[8].explain.text | Put the four vectors in a $3 \times 4$ matrix. Three rows give at most three pivots, so... | correct | D: l7 s8 |
| l7-bases | screens[9].prose | You regress a fund’s daily returns on three factors: large caps $L$, small caps $S$, an... | correct | D: l7 s9 |
| l7-bases | screens[9].canvas.state.caption | Factor returns over four days | correct | D: l7 s9 |
| l7-bases | screens[9].widget.answer | key 0.2; accept line: 0.2: $0.8L + 0.2S + 0.2(S - L) = 0.6L + 0.4S$. | correct | K: l7 s9 |
| l7-bases | screens[9].widget.wrong[sign] | slip -0.2: With $-0.2$ the $L$ term is $0.8 + 0.2 = 1.0$. SMB adds $-L$, so a positive ... | correct | S: l7 s9 |
| l7-bases | screens[9].widget.wrong[unique] | slip 0: You assumed the loadings are unique. Since SMB $= S - L$, different loadings ca... | correct | S: l7 s9 |
| l7-bases | screens[9].hints[0] | Write the second fit as $0.8L + 0.2S + k(S - L)$ and match it to $0.6L + 0.4S$. | correct | D: l7 s9 |
| l7-bases | screens[9].hints[1] | Match the $L$ terms: $0.8 - k = 0.6$. | correct | D: l7 s9 |
| l7-bases | screens[9].hints[2] | Then $k = 0.2$. Check the $S$ terms: $0.2 + k = 0.4$. | correct | D: l7 s9 |
| l7-bases | screens[9].feedback.correct | $0.8L + 0.2S + 0.2(S - L) = 0.6L + 0.4S$. | correct | D: l7 s9 |
| l7-bases | screens[9].feedback.generic | Not quite right. Expand SMB as $S - L$ and match the $L$ and $S$ terms. | correct | D: l7 s9 |
| l7-bases | screens[9].explain.text | SMB is a combination of $L$ and $S$, so the three factor columns are dependent. Adding ... | correct | perfect collinearity: fitted values equal for loadings (0.6, 0.4, 0) and (0.8, 0.2, 0.2) on the four days (concepts script); Greene, Econometric Analysis, s4.7 |
| l7-bases | quiz[0].prose | Two vectors: $(1, 2)$ and $(-3, -6)$. | correct | D: l7 q0 |
| l7-bases | quiz[0].widget.options[right] | correct option: No: $(-3, -6) = -3(1, 2)$ | correct | K: l7 q0 |
| l7-bases | quiz[0].widget.options[opposite] | wrong option: Yes: they point in opposite directions / why: Opposite directions lie on ... | correct | D: l7 q0 |
| l7-bases | quiz[0].widget.options[no-zero] | wrong option: Yes: neither is the zero vector / why: Non-zero vectors can still be depe... | correct | D: l7 q0 |
| l7-bases | quiz[0].feedback.correct | $3(1, 2) + 1(-3, -6) = \mathbf{0}$. | correct | D: l7 q0 |
| l7-bases | quiz[0].feedback.generic | Not quite right. Look for non-zero weights that cancel the pair. | correct | D: l7 q0 |
| l7-bases | quiz[0].explain.text | $(-3, -6) = -3(1, 2)$, so $3(1, 2) + (-3, -6) = \mathbf{0}$ with non-zero weights. The ... | correct | D: l7 q0 |
| l7-bases | quiz[1].prose | The vectors $(1, 2)$ and $(3, k)$. | correct | D: l7 q1 |
| l7-bases | quiz[1].widget.answer | key 6; accept line: 6: then $(3, 6) = 3(1, 2)$. | correct | K: l7 q1 |
| l7-bases | quiz[1].widget.wrong[add] | slip 5: You added 3 to 2. Dependence needs a multiple: $(3, k) = 3(1, 2)$. | correct | S: l7 q1 |
| l7-bases | quiz[1].widget.wrong[flip] | slip 1.5: You divided 3 by 2. The first entry triples, so the second must too: $k = 3 \... | correct | S: l7 q1 |
| l7-bases | quiz[1].feedback.correct | $(3, 6) = 3(1, 2)$. | correct | D: l7 q1 |
| l7-bases | quiz[1].feedback.generic | Not quite right. $(3, k)$ must be a multiple of $(1, 2)$. | correct | D: l7 q1 |
| l7-bases | quiz[1].explain.text | Dependent here means $(3, k)$ is a multiple of $(1, 2)$. The first entry is 3 times big... | correct | D: l7 q1 |
| l7-bases | quiz[2].prose | $\mathbf{A} = \begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}$ has special solutions $(-2, 1, ... | correct | D: l7 q2 |
| l7-bases | quiz[2].widget.options[right] | correct option: 2 | correct | K: l7 q2 |
| l7-bases | quiz[2].widget.options[three] | wrong option: 3 / why: Each vector has three entries, but the dimension counts basis ve... | correct | D: l7 q2 |
| l7-bases | quiz[2].widget.options[one] | wrong option: 1 / why: The two special solutions are independent: each has a 1 where th... | correct | D: l7 q2 |
| l7-bases | quiz[2].feedback.correct | Two independent special solutions span it. | correct | D: l7 q2 |
| l7-bases | quiz[2].feedback.generic | Not quite right. Count the vectors in a basis of the nullspace. | correct | D: l7 q2 |
| l7-bases | quiz[2].explain.text | The special solutions span $N(\mathbf{A})$, and they are independent. So they form a ba... | correct | D: l7 q2 |
| l7-bases | quiz[3].prose | Four candidate sets in the plane. | correct | D: l7 q3 |
| l7-bases | quiz[3].widget.options[right] | correct option: $\{(1, 0),\ (1, 1)\}$ | correct | K: l7 q3 |
| l7-bases | quiz[3].widget.options[zero] | wrong option: $\{(0, 0),\ (1, 0)\}$ / why: Any set holding $\mathbf{0}$ is dependent: $... | correct | D: l7 q3 |
| l7-bases | quiz[3].widget.options[three] | wrong option: $\{(1, 0),\ (0, 1),\ (1, 1)\}$ / why: These span the plane, but $(1, 1) =... | correct | D: l7 q3 |
| l7-bases | quiz[3].widget.options[parallel] | wrong option: $\{(2, 4),\ (1, 2)\}$ / why: $(2, 4) = 2(1, 2)$, so they span only a line. | correct | D: l7 q3 |
| l7-bases | quiz[3].feedback.correct | Two independent vectors in the plane. | correct | D: l7 q3 |
| l7-bases | quiz[3].feedback.generic | Not quite right. A basis of the plane has two independent vectors. | correct | D: l7 q3 |
| l7-bases | quiz[3].explain.text | $(1, 0)$ and $(1, 1)$ point in different directions, so they are independent and span t... | correct | D: l7 q3 |
| l7-bases | summary.ideas[0] | Vectors are independent when the only combination giving $\mathbf{0}$ has every weight ... | correct | D: l7 |
| l7-bases | summary.ideas[1] | Test by elimination: put the vectors in columns. Independent means a pivot in every col... | correct | D: l7 |
| l7-bases | summary.ideas[2] | A basis is an independent set that spans. Every basis of a space has the same size, its... | correct | D: l7 |
| l7-bases | summary.formula | c_1\mathbf{v}_1 + \cdots + c_n\mathbf{v}_n = \mathbf{0} \implies \text{every } c_i = 0 ... | correct | D: l7 |
| l7-bases | summary.trap | Checking pairs is not enough. $(1, 2, 3)$, $(4, 5, 6)$ and $(7, 8, 9)$ are pairwise non... | correct | D: l7 |
| l8-real-directions | objectives[0] | Find the rank and use it to count the solutions of a system. | correct | D: l8 |
| l8-real-directions | objectives[1] | Use rank plus nullity equals the number of columns. | correct | D: l8 |
| l8-real-directions | screens[0].prose | This $3 \times 3$ matrix has three rows, and none of them is zero. One row is not new i... | correct | D: l8 s0 |
| l8-real-directions | screens[0].widget.options[right] | correct option: Row 3 = row 1 + row 2 | correct | K: l8 s0 |
| l8-real-directions | screens[0].widget.options[double] | wrong option: Row 2 = 2 × row 1 / why: Close: $2 \times (1, 2, 1) = (2, 4, 2)$, but row... | correct | D: l8 s0 |
| l8-real-directions | screens[0].widget.options[triple] | wrong option: Row 3 = 3 × row 1 / why: $3 \times (1, 2, 1) = (3, 6, 3)$, but row 3 ends... | correct | D: l8 s0 |
| l8-real-directions | screens[0].widget.options[none] | wrong option: No row depends on the others / why: Add rows 1 and 2 entry by entry, then... | correct | D: l8 s0 |
| l8-real-directions | screens[0].hints[0] | Try adding two rows. | correct | D: l8 s0 |
| l8-real-directions | screens[0].hints[1] | Add rows 1 and 2 entry by entry. | correct | D: l8 s0 |
| l8-real-directions | screens[0].hints[2] | $(1, 2, 1) + (2, 4, 3) = (3, 6, 4)$. | correct | D: l8 s0 |
| l8-real-directions | screens[0].feedback.correct | $(1, 2, 1) + (2, 4, 3) = (3, 6, 4)$. | correct | D: l8 s0 |
| l8-real-directions | screens[0].feedback.generic | Not quite right. Test each relation entry by entry. | correct | D: l8 s0 |
| l8-real-directions | screens[0].explain.text | $(1, 2, 1) + (2, 4, 3) = (3, 6, 4)$, which is row 3. So row 3 adds nothing new. Three n... | correct | D: l8 s0 |
| l8-real-directions | screens[1].prose | Elimination takes $\mathbf{A}$ to $\mathbf{U}$: $R_2 - 2R_1$, $R_3 - 3R_1$, then $R_3 -... | correct | D: l8 s1 |
| l8-real-directions | screens[1].widget.answer | key ['U-0-0', 'U-1-2'] | correct | K: l8 s1 |
| l8-real-directions | screens[1].widget.wrong[diagonal] | wrong set ['U-0-0', 'U-1-1', 'U-2-2']: You tapped the diagonal. A pivot is the first no... | correct | S: l8 s1 |
| l8-real-directions | screens[1].widget.wrong[diagonal-two] | wrong set ['U-0-0', 'U-1-1']: The middle entry of row 2 is 0. Row 2 starts at column 3. | correct | S: l8 s1 |
| l8-real-directions | screens[1].feedback.byKey.U-1-1 | That entry is 0. A zero is never a pivot. | correct | D: l8 s1 |
| l8-real-directions | screens[1].feedback.byKey.U-2-2 | That entry is 0, and row 3 has no pivot at all. | correct | D: l8 s1 |
| l8-real-directions | screens[1].feedback.byKey.U-0-1 | Row 1 already has its pivot in column 1. | correct | D: l8 s1 |
| l8-real-directions | screens[1].feedback.byKey.U-0-2 | Row 1 already has its pivot in column 1. | correct | D: l8 s1 |
| l8-real-directions | screens[1].hints[0] | A pivot is the first non-zero entry in its row. | correct | D: l8 s1 |
| l8-real-directions | screens[1].hints[1] | Row 2 of $\mathbf{U}$ starts with two zeros. | correct | D: l8 s1 |
| l8-real-directions | screens[1].hints[2] | Row 1 starts at column 1. Row 2 starts at column 3. Row 3 has no non-zero entry. | correct | D: l8 s1 |
| l8-real-directions | screens[1].feedback.correct | Two pivots, in columns 1 and 3. | correct | D: l8 s1 |
| l8-real-directions | screens[1].feedback.generic | Not quite right. In each row, tap the first entry that is not zero. | correct | D: l8 s1 |
| l8-real-directions | screens[1].explain.text | Row 1 starts in column 1 and row 2 in column 3. Row 3 vanished. The number of pivots is... | correct | D: l8 s1 |
| l8-real-directions | screens[2].prose | Columns 1 and 3 of $\mathbf{U}$ hold the pivots. The same columns of $\mathbf{A}$, $(1,... | correct | D: l8 s2 |
| l8-real-directions | screens[2].widget.options[right] | correct option: 2 × column 1 | correct | K: l8 s2 |
| l8-real-directions | screens[2].widget.options[sum] | wrong option: column 1 + column 3 / why: $(1, 2, 3) + (1, 3, 4) = (2, 5, 7)$, not $(2, ... | correct | D: l8 s2 |
| l8-real-directions | screens[2].widget.options[diff] | wrong option: column 3 − column 1 / why: $(1, 3, 4) - (1, 2, 3) = (0, 1, 1)$, not $(2, ... | correct | D: l8 s2 |
| l8-real-directions | screens[2].widget.options[new] | wrong option: None: column 2 adds a new direction / why: Column 2 has no pivot, so it i... | correct | D: l8 s2 |
| l8-real-directions | screens[2].hints[0] | Compare column 2 with column 1 entry by entry. | correct | D: l8 s2 |
| l8-real-directions | screens[2].hints[1] | Columns 1 and 2 of $\mathbf{A}$. | correct | D: l8 s2 |
| l8-real-directions | screens[2].hints[2] | $2 \times (1, 2, 3) = (2, 4, 6)$. | correct | D: l8 s2 |
| l8-real-directions | screens[2].feedback.correct | $(2, 4, 6) = 2(1, 2, 3)$. | correct | D: l8 s2 |
| l8-real-directions | screens[2].feedback.generic | Not quite right. Try simple multiples of column 1 first. | correct | D: l8 s2 |
| l8-real-directions | screens[2].explain.text | Column 2 is twice column 1, so $C(\mathbf{A})$ is spanned by the two pivot columns: a p... | correct | D: l8 s2 |
| l8-real-directions | screens[3].prose | Keep $\mathbf{A}$, which has rank 2. Now solve $\mathbf{A}\mathbf{x} = \mathbf{b}$ for ... | correct | D: l8 s3 |
| l8-real-directions | screens[3].widget.options[right] | correct option: None | correct | K: l8 s3 |
| l8-real-directions | screens[3].widget.options[one] | wrong option: Exactly one / why: Rank 2 with 3 columns leaves a free variable, so one s... | correct | D: l8 s3 |
| l8-real-directions | screens[3].widget.options[many] | wrong option: Infinitely many / why: The free variable only helps once a solution exist... | correct | D: l8 s3 |
| l8-real-directions | screens[3].hints[0] | Since row 3 of $\mathbf{A}$ is row 1 + row 2, what must $b_3$ be? | correct | D: l8 s3 |
| l8-real-directions | screens[3].hints[1] | Elimination turns $\mathbf{b}$ into $(1, 0, 1)$. | correct | D: l8 s3 |
| l8-real-directions | screens[3].hints[2] | Row 3 now reads $0x_1 + 0x_2 + 0x_3 = 1$. | correct | D: l8 s3 |
| l8-real-directions | screens[3].feedback.correct | Row 3 reads $0 = 1$, so $\mathbf{b}$ is outside $C(\mathbf{A})$. | correct | D: l8 s3 |
| l8-real-directions | screens[3].feedback.generic | Not quite right. Apply $R_2 - 2R_1$, $R_3 - 3R_1$ and $R_3 - R_2$ to $\mathbf{b}$ as well. | correct | D: l8 s3 |
| l8-real-directions | screens[3].explain.text | The row steps turn $\mathbf{b}$ into $(1, 0, 1)$, and row 3 reads $0 = 1$. Equivalently... | correct | D: l8 s3 |
| l8-real-directions | screens[4].prose | Same $\mathbf{A}$. Now $\mathbf{b} = (2, 5, 7)$. | correct | D: l8 s4 |
| l8-real-directions | screens[4].widget.options[none] | wrong option: None / why: Here $2 + 5 = 7$, so $b_3 = b_1 + b_2$ holds. Elimination end... | correct | D: l8 s4 |
| l8-real-directions | screens[4].widget.options[one] | wrong option: Exactly one / why: Column 2 has no pivot, so $x_2$ is free. Each value of... | correct | D: l8 s4 |
| l8-real-directions | screens[4].widget.options[right] | correct option: Infinitely many | correct | K: l8 s4 |
| l8-real-directions | screens[4].hints[0] | First check $b_3 = b_1 + b_2$. | correct | D: l8 s4 |
| l8-real-directions | screens[4].hints[1] | Elimination turns $\mathbf{b}$ into $(2, 1, 0)$. | correct | D: l8 s4 |
| l8-real-directions | screens[4].hints[2] | Row 3 reads $0 = 0$. Column 2 has no pivot, so $x_2$ is free. | correct | D: l8 s4 |
| l8-real-directions | screens[4].feedback.correct | Consistent, with one free variable. | correct | D: l8 s4 |
| l8-real-directions | screens[4].feedback.generic | Not quite right. Reduce $\mathbf{b}$ alongside $\mathbf{A}$, then count free variables. | correct | D: l8 s4 |
| l8-real-directions | screens[4].explain.text | Elimination turns $\mathbf{b}$ into $(2, 1, 0)$, so row 3 reads $0 = 0$. One solution i... | correct | D: l8 s4 |
| l8-real-directions | screens[5].prose | Another $3 \times 3$ matrix. Every row has non-zero entries. | correct | D: l8 s5 |
| l8-real-directions | screens[5].widget.answer | key 1; accept line: 1: rows 2 and 3 are multiples of row 1. | correct | K: l8 s5 |
| l8-real-directions | screens[5].widget.wrong[nonzero-rows] | slip 3: You counted the non-zero rows before eliminating. Rows 2 and 3 are multiples of... | correct | S: l8 s5 |
| l8-real-directions | screens[5].widget.wrong[two] | slip 2: Row 3 is $3 \times$ row 1 as well, so $R_3 - 3R_1$ clears it too. | correct | S: l8 s5 |
| l8-real-directions | screens[5].hints[0] | Eliminate before you count. | correct | D: l8 s5 |
| l8-real-directions | screens[5].hints[1] | Compare rows 2 and 3 with row 1. | correct | D: l8 s5 |
| l8-real-directions | screens[5].hints[2] | Row 2 $= -2 \times$ row 1 and row 3 $= 3 \times$ row 1. Both vanish. | correct | D: l8 s5 |
| l8-real-directions | screens[5].feedback.correct | One pivot, so rank 1. | correct | D: l8 s5 |
| l8-real-directions | screens[5].feedback.generic | Not quite right. Run elimination, then count the pivots. | correct | D: l8 s5 |
| l8-real-directions | screens[5].explain.text | $R_2 + 2R_1$ and $R_3 - 3R_1$ clear rows 2 and 3. One pivot is left, so the rank is 1. ... | correct | D: l8 s5 |
| l8-real-directions | screens[6].prose | The $3 \times 2$ matrix from the column-space lesson has rank 2: a pivot in every colum... | correct | D: l8 s6 |
| l8-real-directions | screens[6].widget.options[right] | correct option: Exactly one | correct | K: l8 s6 |
| l8-real-directions | screens[6].widget.options[many] | wrong option: Infinitely many / why: No column lacks a pivot, so no variable is free. N... | correct | D: l8 s6 |
| l8-real-directions | screens[6].widget.options[none] | wrong option: None / why: $2 + 3 = 5$, so $\mathbf{b}$ is on the plane $z = x + y$. | correct | D: l8 s6 |
| l8-real-directions | screens[6].hints[0] | Count the free variables. | correct | D: l8 s6 |
| l8-real-directions | screens[6].hints[1] | Both columns hold a pivot. | correct | D: l8 s6 |
| l8-real-directions | screens[6].hints[2] | Rows 1 and 2 give $x_1 = 2$, $x_2 = 3$. Row 3 checks: $2 + 3 = 5$. | correct | D: l8 s6 |
| l8-real-directions | screens[6].feedback.correct | $\mathbf{x} = (2, 3)$, and nothing else. | correct | D: l8 s6 |
| l8-real-directions | screens[6].feedback.generic | Not quite right. Check $\mathbf{b}$ is reachable, then count free variables. | correct | D: l8 s6 |
| l8-real-directions | screens[6].explain.text | Rank 2 equals the number of columns, so $N(\mathbf{A}) = \{\mathbf{0}\}$. A solution ex... | correct | D: l8 s6 |
| l8-real-directions | screens[7].prose | Three matrices you have met before. Each column of a reduced matrix holds a pivot or gi... | correct | D: l8 s7 |
| l8-real-directions | screens[7].widget.rows[0][3] | key 1: Row 2 of $\mathbf{P}$ is twice row 1, so elimination leaves one pivot. | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[0][4] | key 2 | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[0][5] | key many: $\mathbf{P}$ has two free variables, so every reachable $\mathbf{b}$ has infi... | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[1][3] | key 2 | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[1][4] | key 0: $\mathbf{Q}$ has a pivot in both columns, so nothing is free. | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[1][5] | key one: $\mathbf{Q}$ has no free variable, so a reachable $\mathbf{b}$ has exactly one... | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[2][3] | key 2: $\mathbf{R}$ reduces to two non-zero rows: rank 2, though no row of $\mathbf{R}$... | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[2][4] | key 1 | correct | K: l8 s7 |
| l8-real-directions | screens[7].widget.rows[2][5] | key many: $\mathbf{R}$ has a free variable, so every reachable $\mathbf{b}$ has infinit... | correct | K: l8 s7 |
| l8-real-directions | screens[7].hints[0] | Eliminate each matrix and count its pivots. Free variables are columns minus rank. | correct | D: l8 s7 |
| l8-real-directions | screens[7].hints[1] | $\mathbf{P}$: row 2 is twice row 1. $\mathbf{R}$: row 3 vanished in the independence le... | correct | D: l8 s7 |
| l8-real-directions | screens[7].hints[2] | Ranks 1, 2 and 2; free variables 2, 0 and 1. A free variable means infinitely many solu... | correct | D: l8 s7 |
| l8-real-directions | screens[7].feedback.correct | Rank plus free variables equals the columns, and free variables decide the count. | correct | D: l8 s7 |
| l8-real-directions | screens[7].feedback.generic | Not quite right. Count pivots after elimination, subtract from the columns, then ask wh... | correct | D: l8 s7 |
| l8-real-directions | screens[7].explain.text | In every row, rank plus free variables is the number of columns. Each free variable giv... | correct | D: l8 s7 |
| l8-real-directions | screens[8].prose | For an $m \times n$ matrix of rank $r$: $$r = \dim C(\mathbf{A}) = \dim(\text{row space... | correct | D: l8 s8 |
| l8-real-directions | screens[8].widget.options[right] | correct option: Infinitely many, for every $\mathbf{b}$ | correct | K: l8 s8 |
| l8-real-directions | screens[8].widget.options[one] | wrong option: Exactly one, for every $\mathbf{b}$ / why: Rank 3 with 5 columns leaves $... | correct | D: l8 s8 |
| l8-real-directions | screens[8].widget.options[some-none] | wrong option: None for some $\mathbf{b}$, infinitely many for others / why: Three pivot... | correct | D: l8 s8 |
| l8-real-directions | screens[8].feedback.correct | Every $\mathbf{b}$ is reachable, and two variables are free. | correct | D: l8 s8 |
| l8-real-directions | screens[8].feedback.generic | Not quite right. Compare the rank with the number of rows, then with the number of colu... | correct | D: l8 s8 |
| l8-real-directions | screens[8].explain.text | Rank 3 equals the number of rows, so $C(\mathbf{A})$ is all of 3D and every $\mathbf{b}... | correct | D: l8 s8 |
| l8-real-directions | screens[9].prose | Why does $r + \dim N(\mathbf{A}) = n$ always hold? Each line follows from the one before. | correct | D: l8 s9 |
| l8-real-directions | screens[9].widget.lines[0] | Each of the $n$ columns of $\mathbf{U}$ either holds a pivot or does not | correct | D: l8 s9 |
| l8-real-directions | screens[9].widget.lines[1] | $r$ columns hold pivots, by the definition of rank, so $n - r$ variables are free | correct | D: l8 s9 |
| l8-real-directions | screens[9].widget.lines[2] | Each free variable gives one special solution, and they are independent: each has a 1 w... | correct | independence shown here; spanning is the lesson 6 derivation x = x2 s1 + x3 s2 (Strang s3.2), so the special solutions are a basis |
| l8-real-directions | screens[9].widget.lines[3] | So $\dim N(\mathbf{A}) = n - r$, and $r + \dim N(\mathbf{A}) = n$ | correct | D: l8 s9 |
| l8-real-directions | screens[9].widget.answer | order d1 d2 d3 d4 | correct | K: l8 s9 |
| l8-real-directions | screens[9].feedback.byKey.d3 | Special solutions come from free variables, so count the free variables first. | correct | D: l8 s9 |
| l8-real-directions | screens[9].feedback.byKey.d4 | The conclusion needs the special solutions to be a basis first. | correct | D: l8 s9 |
| l8-real-directions | screens[9].hints[0] | Start by sorting the columns. | correct | D: l8 s9 |
| l8-real-directions | screens[9].hints[1] | Count pivots before you count special solutions. | correct | D: l8 s9 |
| l8-real-directions | screens[9].hints[2] | The special solutions form a basis of the nullspace, so they give its dimension. | correct | D: l8 s9 |
| l8-real-directions | screens[9].feedback.correct | Sort the columns, count each kind, then read off the dimension. | correct | D: l8 s9 |
| l8-real-directions | screens[9].feedback.generic | Not quite right. Begin with what every column is: pivot or free. | correct | D: l8 s9 |
| l8-real-directions | screens[9].explain.text | Every column is a pivot column or a free one, so the two counts add to $n$. The special... | correct | D: l8 s9 |
| l8-real-directions | screens[10].prose | A sensitivity matrix $\mathbf{S}$ has one row per risk factor and one column per instru... | correct | D: l8 s10 |
| l8-real-directions | screens[10].widget.solution | solution passes every hidden test and the starter fails | correct | P |
| l8-real-directions | screens[10].widget.tests | 9 hidden tests discriminate wrong programs | imprecise | Finding 1: a wrong can_hedge (rank([S e]) < rows) passes all 9 tests under Pyodide 0.27.7; no test has full row rank or a short-rank unreachable e |
| l8-real-directions | screens[10].feedback.byKey.error | Your code stopped with an error. Check that both `...` lines are replaced. | imprecise | Finding 4: code.js gives key error only when the code fails to load; a "..." left in place loads and fails test 1 (run under Pyodide) |
| l8-real-directions | screens[10].hints[0] | `np.linalg.matrix_rank(np.array(S))` counts the pivots for you. | imprecise | Finding 7: "counts the pivots for you" |
| l8-real-directions | screens[10].hints[1] | For `can_hedge`, compare the rank of $\mathbf{S}$ with the rank of $\mathbf{S}$ with $\... | correct | D: l8 s10 |
| l8-real-directions | screens[10].hints[2] | `np.column_stack([S, e])` adds `e` as a last column. | correct | D: l8 s10 |
| l8-real-directions | screens[10].feedback.correct | Rank counts the independent risks, and an unchanged rank means the exposure is reachable. | correct | D: l8 s10 |
| l8-real-directions | screens[10].feedback.generic | Some tests failed. Return the rank as a whole number, and compare two ranks in `can_hed... | correct | D: l8 s10 |
| l8-real-directions | screens[10].explain.text | `matrix_rank` counts pivots, so a book with three factors but rank 2 can hedge only two... | imprecise | Finding 7: numpy.linalg.matrix_rank counts singular values above a tolerance (NumPy reference); a pivot of 4.4e-16 survives elimination and not the tolerance |
| l8-real-directions | quiz[0].prose | $\mathbf{A} = \begin{pmatrix}2&4\\1&2\\3&6\end{pmatrix}$. | correct | D: l8 q0 |
| l8-real-directions | quiz[0].widget.answer | key 1; accept line: 1: column 2 is twice column 1. | correct | K: l8 q0 |
| l8-real-directions | quiz[0].widget.wrong[cols] | slip 2: Rank is at most 2 here, but column 2 is $2 \times$ column 1. Only one is indepe... | correct | S: l8 q0 |
| l8-real-directions | quiz[0].widget.wrong[rows] | slip 3: You counted the non-zero rows. Each row is a multiple of $(1, 2)$, so eliminati... | correct | S: l8 q0 |
| l8-real-directions | quiz[0].feedback.correct | One pivot: every row is a multiple of $(1, 2)$. | correct | D: l8 q0 |
| l8-real-directions | quiz[0].feedback.generic | Not quite right. Eliminate and count pivots. | correct | D: l8 q0 |
| l8-real-directions | quiz[0].explain.text | Column 2 is twice column 1, and each row is a multiple of $(1, 2)$. Elimination leaves ... | correct | D: l8 q0 |
| l8-real-directions | quiz[1].prose | A $3 \times 4$ matrix has rank 2. | correct | D: l8 q1 |
| l8-real-directions | quiz[1].widget.answer | key 2; accept line: 2: $4 - 2$. | correct | K: l8 q1 |
| l8-real-directions | quiz[1].widget.wrong[rows] | slip 1: You subtracted from the number of rows. Free variables come from columns: $4 - 2$. | correct | S: l8 q1 |
| l8-real-directions | quiz[1].feedback.correct | $n - r = 4 - 2 = 2$. | correct | D: l8 q1 |
| l8-real-directions | quiz[1].feedback.generic | Not quite right. Use $r + \dim N(\mathbf{A}) = n$, with $n$ the number of columns. | correct | D: l8 q1 |
| l8-real-directions | quiz[1].explain.text | Four columns, two with pivots, leaves two free variables. So $\dim N(\mathbf{A}) = 4 - ... | correct | D: l8 q1 |
| l8-real-directions | quiz[2].prose | A $3 \times 3$ matrix has rank 2, and $\mathbf{b}$ is in its column space. | correct | D: l8 q2 |
| l8-real-directions | quiz[2].widget.options[right] | correct option: Infinitely many | correct | K: l8 q2 |
| l8-real-directions | quiz[2].widget.options[one] | wrong option: Exactly one / why: Rank 2 with 3 columns leaves one free variable, so sol... | correct | D: l8 q2 |
| l8-real-directions | quiz[2].widget.options[none] | wrong option: None / why: $\mathbf{b}$ is in $C(\mathbf{A})$, so at least one solution ... | correct | D: l8 q2 |
| l8-real-directions | quiz[2].feedback.correct | Reachable, with one free variable. | correct | D: l8 q2 |
| l8-real-directions | quiz[2].feedback.generic | Not quite right. A solution exists; now count free variables. | correct | D: l8 q2 |
| l8-real-directions | quiz[2].explain.text | $\mathbf{b}$ in $C(\mathbf{A})$ means a solution exists. Rank 2 below 3 columns leaves ... | correct | D: l8 q2 |
| l8-real-directions | quiz[3].prose | A desk has four instruments exposed to three risk factors. Its sensitivity matrix has r... | correct | D: l8 q3 |
| l8-real-directions | quiz[3].widget.answer | key 2; accept line: 2: the rank. | correct | K: l8 q3 |
| l8-real-directions | quiz[3].widget.wrong[instruments] | slip 4: You counted instruments. Some are combinations of others and add no new direction. | correct | S: l8 q3 |
| l8-real-directions | quiz[3].widget.wrong[factors] | slip 3: You counted factors. With rank 2, one direction of factor risk is out of reach. | correct | S: l8 q3 |
| l8-real-directions | quiz[3].feedback.correct | The rank: 2. | correct | D: l8 q3 |
| l8-real-directions | quiz[3].feedback.generic | Not quite right. The hedgeable exposures form the column space. Its dimension is the rank. | correct | D: l8 q3 |
| l8-real-directions | quiz[3].explain.text | The exposures the desk can create form $C(\mathbf{S})$, of dimension equal to the rank.... | correct | D: l8 q3 |
| l8-real-directions | summary.ideas[0] | The rank $r$ is the number of pivots. It equals the dimension of the column space and o... | correct | D: l8 |
| l8-real-directions | summary.ideas[1] | Every column is a pivot column or a free one, so $r + \dim N(\mathbf{A}) = n$. | correct | D: l8 |
| l8-real-directions | summary.ideas[2] | $\mathbf{A}\mathbf{x} = \mathbf{b}$ has no solution if $\mathbf{b}$ is outside $C(\math... | correct | D: l8 |
| l8-real-directions | summary.formula | r + \dim N(\mathbf{A}) = n / $n$ counts columns, not rows. | correct | D: l8 |
| l8-real-directions | summary.trap | Count pivots after elimination, not non-zero rows before it. A matrix with no zero row ... | correct | D: l8 |
| l9-area-scale | objectives[0] | Read a determinant as the factor by which a matrix scales area. | correct | D: l9 |
| l9-area-scale | objectives[1] | Use the sign of a determinant and the product rule $\det(\mathbf{AB}) = \det \mathbf{A}... | correct | D: l9 |
| l9-area-scale | screens[0].prose | A matrix moves the unit square. Here $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 0 & d \end{... | correct | D: l9 s0 |
| l9-area-scale | screens[0].widget.answer | key 1.5 | correct | K: l9 s0 |
| l9-area-scale | screens[0].widget.wrong[height-three] | slip 2.9: You set the height to 3. The base is 2 long, so that area is $2 \times 3 = 6$. | correct | S: l9 s0 |
| l9-area-scale | screens[0].hints[0] | The bottom edge lies along the $x$-axis. How long is it? | correct | D: l9 s0 |
| l9-area-scale | screens[0].hints[1] | The top edge sits at height $d$, however far it slides sideways. | correct | D: l9 s0 |
| l9-area-scale | screens[0].hints[2] | A parallelogram's area is base times height: $2 \times d = 3$. | correct | D: l9 s0 |
| l9-area-scale | screens[0].feedback.correct | At $d = 1.5$ the parallelogram is 2 wide and 1.5 tall: area 3. | correct | D: l9 s0 |
| l9-area-scale | screens[0].feedback.generic | Not quite right. Find the base and the height of the parallelogram, then multiply them. | correct | D: l9 s0 |
| l9-area-scale | screens[0].explain.text | The base runs from $(0, 0)$ to $(2, 0)$, so it is 2 long. The height is $d = 1.5$, so t... | correct | D: l9 s0 |
| l9-area-scale | screens[1].prose | Now all four entries of $\mathbf{A} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ mov... | correct | D: l9 s1 |
| l9-area-scale | screens[1].widget.options[right] | correct option: $/ad - bc/$ | correct | K: l9 s1 |
| l9-area-scale | screens[1].widget.options[diag] | wrong option: $/ad/$ / why: You kept the diagonal only. Try $a = b = c = d = 1$: the im... | correct | D: l9 s1 |
| l9-area-scale | screens[1].widget.options[plus] | wrong option: $/ad + bc/$ / why: Set $a = b = c = d = 1$. Both columns are $(1, 1)$, so... | correct | D: l9 s1 |
| l9-area-scale | screens[1].widget.options[trace] | wrong option: $/a + d/$ / why: You added the diagonal. With $a = d = 1$ and $b = c = 0$... | correct | D: l9 s1 |
| l9-area-scale | screens[1].hints[0] | Test each formula on a setting where the area is easy to see, such as a flat image. | correct | D: l9 s1 |
| l9-area-scale | screens[1].feedback.correct | The area is always $/ad - bc/$. | correct | D: l9 s1 |
| l9-area-scale | screens[1].feedback.generic | Not quite right. Test each formula on a setting where $b$ and $c$ are not zero. | correct | D: l9 s1 |
| l9-area-scale | screens[1].explain.text | Every setting fits $/ad - bc/$. Your starting matrix gives $2 \times 2 - 1 \times 1 = 3... | correct | D: l9 s1 |
| l9-area-scale | screens[2].prose | The number $ad - bc$ is the **determinant** of $\mathbf{A}$, written $\det \mathbf{A}$.... | correct | D: l9 s2 |
| l9-area-scale | screens[2].widget.answer | key 5; accept line: 5 exactly: $3 \times 2 - 1 \times 1$ | correct | K: l9 s2 |
| l9-area-scale | screens[2].widget.wrong[plus] | slip 7: You added $bc$. The slant takes area away: $3 \times 2 - 1 \times 1$. | correct | S: l9 s2 |
| l9-area-scale | screens[2].widget.wrong[diag] | slip 6: You multiplied the diagonal only. Subtract $bc = 1 \times 1$ as well. | correct | S: l9 s2 |
| l9-area-scale | screens[2].hints[0] | Use the formula you found: $/ad - bc/$. | correct | D: l9 s2 |
| l9-area-scale | screens[2].hints[1] | $a = 3$, $b = 1$, $c = 1$ and $d = 2$. | correct | D: l9 s2 |
| l9-area-scale | screens[2].hints[2] | $3 \times 2 - 1 \times 1 = 5$. | correct | D: l9 s2 |
| l9-area-scale | screens[2].feedback.correct | $\det \mathbf{A} = 6 - 1 = 5$. | correct | D: l9 s2 |
| l9-area-scale | screens[2].feedback.generic | Not quite right. Multiply the diagonal, then subtract the product of the other two entr... | correct | D: l9 s2 |
| l9-area-scale | screens[2].explain.text | $\det \mathbf{A} = 3 \times 2 - 1 \times 1 = 5$. The parallelogram with corners $(0, 0)... | correct | D: l9 s2 |
| l9-area-scale | screens[3].prose | The determinant scales every area, not only the square's. Take $\mathbf{T} = \begin{pma... | correct | D: l9 s3 |
| l9-area-scale | screens[3].canvas.state.caption | The triangle and its image under $\mathbf{T}$ | correct | D: l9 s3 |
| l9-area-scale | screens[3].widget.answer | key 4; accept line: 4 exactly: $2 \times 2$ | correct | K: l9 s3 |
| l9-area-scale | screens[3].widget.wrong[same] | slip 2: 2 is the area before the move. $\mathbf{T}$ doubles every area, since $\det \ma... | correct | S: l9 s3 |
| l9-area-scale | screens[3].widget.wrong[squared] | slip 8: You multiplied by $2^2$. The area scale is $\det \mathbf{T} = 2$ itself, not it... | correct | S: l9 s3 |
| l9-area-scale | screens[3].hints[0] | Find $\det \mathbf{T}$ first. | correct | D: l9 s3 |
| l9-area-scale | screens[3].hints[1] | $\det \mathbf{T} = 1 \times 1 - 1 \times (-1) = 2$. | correct | D: l9 s3 |
| l9-area-scale | screens[3].hints[2] | The triangle has area $\tfrac12 \times 2 \times 2 = 2$. Multiply it by 2. | correct | D: l9 s3 |
| l9-area-scale | screens[3].feedback.correct | The triangle's area 2, times $\det \mathbf{T} = 2$. | correct | D: l9 s3 |
| l9-area-scale | screens[3].feedback.generic | Not quite right. Find the triangle's area, then multiply by $\det \mathbf{T}$. | correct | D: l9 s3 |
| l9-area-scale | screens[3].explain.text | $\det \mathbf{T} = 1 - (-1) = 2$ and the triangle has area 2, so its image has area 4. ... | correct | D: l9 s3 |
| l9-area-scale | screens[4].prose | Here $\mathbf{A} = \begin{pmatrix} a & 1 \\ 0 & 1 \end{pmatrix}$, so $\det \mathbf{A} =... | correct | D: l9 s4 |
| l9-area-scale | screens[4].widget.options[right] | correct option: $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ | correct | K: l9 s4 |
| l9-area-scale | screens[4].widget.options[pos] | wrong option: $\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$ / why: Its determinant is ... | correct | D: l9 s4 |
| l9-area-scale | screens[4].widget.options[half] | wrong option: $\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$ / why: You saw minus sig... | correct | D: l9 s4 |
| l9-area-scale | screens[4].widget.options[neg] | wrong option: $\begin{pmatrix} 1 & -2 \\ 1 & 1 \end{pmatrix}$ / why: A negative entry i... | correct | D: l9 s4 |
| l9-area-scale | screens[4].hints[0] | A flip shows up as a negative determinant. | correct | D: l9 s4 |
| l9-area-scale | screens[4].hints[1] | Compute $ad - bc$ for each option. On the canvas, a flip puts the two arrows in the oth... | correct | D: l9 s4 |
| l9-area-scale | screens[4].hints[2] | Only one option gives a negative value: $1 \times 4 - 2 \times 3 = -2$. | correct | D: l9 s4 |
| l9-area-scale | screens[4].feedback.correct | $1 \times 4 - 2 \times 3 = -2$: double the area, face down. | correct | D: l9 s4 |
| l9-area-scale | screens[4].feedback.generic | Not quite right. Compute $ad - bc$ for each option and look for a negative value. | correct | D: l9 s4 |
| l9-area-scale | screens[4].explain.text | $\det = 1 \times 4 - 2 \times 3 = -2$, so area doubles and the square turns face down. ... | correct | D: l9 s4 |
| l9-area-scale | screens[5].prose | Stretch with $\mathbf{S} = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}$, then shear wi... | correct | D: l9 s5 |
| l9-area-scale | screens[5].canvas.state.caption | After $\mathbf{S}$: a 3 by 1 rectangle | correct | D: l9 s5 |
| l9-area-scale | screens[5].widget.answer | key 3; accept line: 3 exactly: $3 \times 1$ | correct | K: l9 s5 |
| l9-area-scale | screens[5].widget.wrong[added] | slip 4: You added the two determinants, $3 + 1$. The second step acts on the area the f... | correct | S: l9 s5 |
| l9-area-scale | screens[5].widget.wrong[entry] | slip 6: You used the shear's 2 as an area factor. A shear slides the top edge and keeps... | correct | S: l9 s5 |
| l9-area-scale | screens[5].hints[0] | What does each step do to area on its own? | correct | D: l9 s5 |
| l9-area-scale | screens[5].hints[1] | $\det \mathbf{S} = 3$ and $\det \mathbf{H} = 1$. | correct | D: l9 s5 |
| l9-area-scale | screens[5].hints[2] | Area triples, then stays the same. Check with $\det(\mathbf{HS}) = 3 \times 1 - 2 \time... | correct | D: l9 s5 |
| l9-area-scale | screens[5].feedback.correct | Triple, then keep: $3 \times 1 = 3$. | correct | D: l9 s5 |
| l9-area-scale | screens[5].feedback.generic | Not quite right. Follow the area through each step: first the stretch, then the shear. | correct | D: l9 s5 |
| l9-area-scale | screens[5].explain.text | The stretch triples the area and the shear keeps it, so the total factor is $3 \times 1... | correct | D: l9 s5 |
| l9-area-scale | screens[6].prose | $\mathbf{A} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ squashes the square onto th... | correct | D: l9 s6 |
| l9-area-scale | screens[6].widget.options[added] | wrong option: $0$ / why: You added the two determinants, $0 + 0$. But $\mathbf{A} + \ma... | correct | D: l9 s6 |
| l9-area-scale | screens[6].widget.options[right] | correct option: $1$ | correct | K: l9 s6 |
| l9-area-scale | screens[6].widget.options[diag] | wrong option: $2$ / why: You added the diagonal entries. $\mathbf{A} + \mathbf{B} = \ma... | correct | D: l9 s6 |
| l9-area-scale | screens[6].feedback.byKey.added | You added the determinants, $0 + 0$. The sum is the identity, which keeps the square: d... | correct | D: l9 s6 |
| l9-area-scale | screens[6].hints[0] | Add the matrices entry by entry first. | correct | D: l9 s6 |
| l9-area-scale | screens[6].hints[1] | $\mathbf{A} + \mathbf{B} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$. | correct | D: l9 s6 |
| l9-area-scale | screens[6].hints[2] | That is the identity, which leaves every area alone. | correct | D: l9 s6 |
| l9-area-scale | screens[6].feedback.correct | $\mathbf{A} + \mathbf{B} = \mathbf{I}$, with determinant 1. | correct | D: l9 s6 |
| l9-area-scale | screens[6].feedback.generic | Not quite right. Add the matrices first, then take the determinant of the sum. | correct | D: l9 s6 |
| l9-area-scale | screens[6].explain.text | $\mathbf{A} + \mathbf{B} = \mathbf{I}$, so its determinant is 1, not $0 + 0$. Determina... | correct | D: l9 s6 |
| l9-area-scale | screens[7].prose | You measured the same thing each time. For $\mathbf{A} = \begin{pmatrix} a & b \\ c & d... | correct | D: l9 s7 |
| l9-area-scale | screens[7].widget.options[right] | correct option: Its image has area 12 and is turned face down | correct | K: l9 s7 |
| l9-area-scale | screens[7].widget.options[negarea] | wrong option: Its image has area $-12$ / why: You kept the sign on the area. Areas are ... | correct | D: l9 s7 |
| l9-area-scale | screens[7].widget.options[same] | wrong option: Its image has area 12, the same way up / why: You dropped the minus sign.... | correct | D: l9 s7 |
| l9-area-scale | screens[7].widget.options[add] | wrong option: Its image has area 1 / why: You added $-4$ and 3. Areas are multiplied by... | correct | D: l9 s7 |
| l9-area-scale | screens[7].hints[0] | Split the determinant into its size and its sign. | correct | D: l9 s7 |
| l9-area-scale | screens[7].hints[1] | Size 4 scales the area to $4 \times 3 = 12$. The minus sign means a flip. | correct | D: l9 s7 |
| l9-area-scale | screens[7].feedback.correct | Size 4 scales the area; the sign flips it. | correct | D: l9 s7 |
| l9-area-scale | screens[7].feedback.generic | Not quite right. The size of the determinant scales area, and its sign records a flip. | correct | D: l9 s7 |
| l9-area-scale | screens[7].explain.text | $/\det \mathbf{A}/ = 4$, so the area becomes $4 \times 3 = 12$. The minus sign means th... | correct | D: l9 s7 |
| l9-area-scale | screens[8].prose | Edge case: multiply every entry of a $2 \times 2$ matrix by $k$. The picture shows $k =... | correct | D: l9 s8 |
| l9-area-scale | screens[8].canvas.state.caption | $2\mathbf{I}$: area 4, not 2 | correct | D: l9 s8 |
| l9-area-scale | screens[8].widget.lines[0] | $\det(k\mathbf{A}) = (ka)(kd) - (kb)(kc)$, the $2 \times 2$ formula on $k\mathbf{A}$ | correct | D: l9 s8 |
| l9-area-scale | screens[8].widget.lines[1] | $= k^2 ad - k^2 bc$, each product picks up $k$ twice | correct | D: l9 s8 |
| l9-area-scale | screens[8].widget.lines[2] | $= k^2 (ad - bc)$, take out the common factor $k^2$ | correct | D: l9 s8 |
| l9-area-scale | screens[8].widget.lines[3] | $= k^2 \det \mathbf{A}$, the bracket is $\det \mathbf{A}$ | correct | D: l9 s8 |
| l9-area-scale | screens[8].widget.answer | order s1 s2 s3 s4 | correct | K: l9 s8 |
| l9-area-scale | screens[8].feedback.byKey.s4 | Naming $\det \mathbf{A}$ comes last, once the bracket $ad - bc$ appears. | correct | D: l9 s8 |
| l9-area-scale | screens[8].hints[0] | Start by applying the formula $ad - bc$ to the matrix with entries $ka$, $kb$, $kc$ and... | correct | D: l9 s8 |
| l9-area-scale | screens[8].hints[1] | Each product has one entry from each row, so it holds two factors of $k$. | correct | D: l9 s8 |
| l9-area-scale | screens[8].hints[2] | Formula, collect the $k$s, factor out $k^2$, then name the bracket. | correct | D: l9 s8 |
| l9-area-scale | screens[8].feedback.correct | $\det(k\mathbf{A}) = k^2 \det \mathbf{A}$ for a $2 \times 2$ matrix. | correct | D: l9 s8 |
| l9-area-scale | screens[8].feedback.generic | Not quite right. Start from the formula applied to $k\mathbf{A}$, then simplify one ste... | correct | D: l9 s8 |
| l9-area-scale | screens[8].explain.text | Each product takes one entry from each row, so it picks up $k$ twice. Doubling every en... | correct | D: l9 s8 |
| l9-area-scale | screens[9].prose | A risk model builds two stocks' daily returns, in %, from two independent shocks $u$ an... | correct | D: l9 s9 |
| l9-area-scale | screens[9].canvas.state.caption | Shocks in the dashed square map to returns in the shaded region | correct | D: l9 s9 |
| l9-area-scale | screens[9].widget.answer | key 6; accept line: 6 exactly: $2 \times 3 - 0 \times 1$ | correct | K: l9 s9 |
| l9-area-scale | screens[9].widget.wrong[trace] | slip 5: You added the diagonal, $2 + 3$. Area scales by the determinant, $2 \times 3 - ... | correct | S: l9 s9 |
| l9-area-scale | screens[9].widget.wrong[added] | slip 7: You added the 1 from $y = u + 3v$. It sits off the diagonal, and its partner is... | correct | S: l9 s9 |
| l9-area-scale | screens[9].hints[0] | Write the map as a matrix acting on $(u, v)$. | correct | D: l9 s9 |
| l9-area-scale | screens[9].hints[1] | The matrix is $\begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$. | correct | D: l9 s9 |
| l9-area-scale | screens[9].hints[2] | $\det = 2 \times 3 - 0 \times 1 = 6$, and the square has area 1. | correct | D: l9 s9 |
| l9-area-scale | screens[9].feedback.correct | The map's determinant is 6, so area 1 becomes area 6. | correct | D: l9 s9 |
| l9-area-scale | screens[9].feedback.generic | Not quite right. Write the map as a $2 \times 2$ matrix and take its determinant. | correct | D: l9 s9 |
| l9-area-scale | screens[9].explain.text | The map has matrix $\begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$, with determinant $2 ... | correct | D: l9 s9 |
| l9-area-scale | quiz[0].prose | $\mathbf{A} = \begin{pmatrix} 4 & 2 \\ 1 & 3 \end{pmatrix}$ acts on a rectangle of area... | correct | D: l9 q0 |
| l9-area-scale | quiz[0].widget.answer | key 15; accept line: 15 exactly: $10 \times 1.5$ | correct | K: l9 q0 |
| l9-area-scale | quiz[0].widget.wrong[plus] | slip 21: You added $bc$: $12 + 2 = 14$. The determinant is $12 - 2 = 10$. | correct | S: l9 q0 |
| l9-area-scale | quiz[0].widget.wrong[det-only] | slip 10: 10 is the area scale. Multiply it by the rectangle's area, 1.5. | correct | S: l9 q0 |
| l9-area-scale | quiz[0].feedback.correct | $\det \mathbf{A} = 12 - 2 = 10$, and $10 \times 1.5 = 15$. | correct | D: l9 q0 |
| l9-area-scale | quiz[0].feedback.generic | Not quite right. Find $\det \mathbf{A}$, then multiply the area by it. | correct | D: l9 q0 |
| l9-area-scale | quiz[0].explain.text | $\det \mathbf{A} = 4 \times 3 - 2 \times 1 = 10$, so every area grows by a factor of 10... | correct | D: l9 q0 |
| l9-area-scale | quiz[1].prose | $\det \mathbf{A} = 3$ and $\det \mathbf{B} = -2$. | correct | D: l9 q1 |
| l9-area-scale | quiz[1].widget.options[right] | correct option: $-6$ | correct | K: l9 q1 |
| l9-area-scale | quiz[1].widget.options[added] | wrong option: $1$ / why: You added the determinants. Doing one step after another multi... | correct | D: l9 q1 |
| l9-area-scale | quiz[1].widget.options[nosign] | wrong option: $6$ / why: You dropped the sign. One of the two steps flips the plane, so... | correct | D: l9 q1 |
| l9-area-scale | quiz[1].widget.options[unknown] | wrong option: It depends on the entries / why: The product rule needs only the determin... | correct | D: l9 q1 |
| l9-area-scale | quiz[1].feedback.correct | $3 \times (-2) = -6$. | correct | D: l9 q1 |
| l9-area-scale | quiz[1].feedback.generic | Not quite right. Area scales multiply when one step follows another. | correct | D: l9 q1 |
| l9-area-scale | quiz[1].explain.text | $\det(\mathbf{AB}) = \det \mathbf{A}\,\det \mathbf{B} = 3 \times (-2) = -6$. Area grows... | correct | D: l9 q1 |
| l9-area-scale | quiz[2].prose | $\mathbf{A}$ is $2 \times 2$ with $\det \mathbf{A} = 2$. Every entry is multiplied by 3. | correct | D: l9 q2 |
| l9-area-scale | quiz[2].widget.answer | key 18; accept line: 18 exactly: $3^2 \times 2$ | correct | K: l9 q2 |
| l9-area-scale | quiz[2].widget.wrong[times-k] | slip 6: You multiplied by 3 once. Each product holds two entries, so it picks up $3^2 =... | correct | S: l9 q2 |
| l9-area-scale | quiz[2].widget.wrong[cubed] | slip 54: You used $3^3$, the factor for a $3 \times 3$ matrix. A $2 \times 2$ gets $3^2$. | correct | S: l9 q2 |
| l9-area-scale | quiz[2].feedback.correct | $3^2 \times 2 = 18$. | correct | D: l9 q2 |
| l9-area-scale | quiz[2].feedback.generic | Not quite right. Each product $ad$ and $bc$ holds two entries, and each entry picks up ... | correct | D: l9 q2 |
| l9-area-scale | quiz[2].explain.text | $\det(3\mathbf{A}) = (3a)(3d) - (3b)(3c) = 9(ad - bc) = 9 \times 2 = 18$. Both sides of... | correct | D: l9 q2 |
| l9-area-scale | quiz[3].prose | For a $3 \times 3$ matrix the determinant is the factor by which it scales **volume**. ... | correct | true of the size |det|; the sign convention is set in screens[4] and screens[7] of this lesson (Strang s5.3) |
| l9-area-scale | quiz[3].widget.answer | key 3; accept line: 3: $2 \times 3 \times 0.5$ | correct | K: l9 q3 |
| l9-area-scale | quiz[3].widget.wrong[sum] | slip 5.5: You added the stretches. A box's volume is the product of its sides. | correct | S: l9 q3 |
| l9-area-scale | quiz[3].feedback.correct | A box 2 by 3 by 0.5 has volume 3. | correct | D: l9 q3 |
| l9-area-scale | quiz[3].feedback.generic | Not quite right. The cube becomes a box. Multiply its three side lengths. | correct | D: l9 q3 |
| l9-area-scale | quiz[3].explain.text | The cube becomes a box with sides 2, 3 and 0.5, of volume $2 \times 3 \times 0.5 = 3$. ... | correct | D: l9 q3 |
| l9-area-scale | summary.ideas[0] | A $2 \times 2$ matrix multiplies every area by $/ad - bc/$. A negative determinant turn... | correct | D: l9 |
| l9-area-scale | summary.ideas[1] | Steps multiply: $\det(\mathbf{AB}) = \det \mathbf{A}\,\det \mathbf{B}$. Sums do not add... | correct | D: l9 |
| l9-area-scale | summary.ideas[2] | Scaling every entry by $k$ scales a $2 \times 2$ determinant by $k^2$. For a $3 \times ... | correct | D: l9 |
| l9-area-scale | summary.formula | \det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc / Its size is the area scal... | correct | D: l9 |
| l9-area-scale | summary.trap | $\det(\mathbf{A} + \mathbf{B})$ is not $\det \mathbf{A} + \det \mathbf{B}$. The product... | correct | D: l9 |
| l10-computing-dets | objectives[0] | Compute determinants by cofactors and by elimination. | correct | D: l10 |
| l10-computing-dets | objectives[1] | Track how row operations change a determinant. | correct | D: l10 |
| l10-computing-dets | screens[0].prose | For a $3 \times 3$ matrix the determinant is a **volume** scale. This $\mathbf{A}$ stre... | correct | D: l10 s0 |
| l10-computing-dets | screens[0].widget.answer | key 8; accept line: 8 exactly: $2 \times 4$ | correct | K: l10 s0 |
| l10-computing-dets | screens[0].widget.wrong[added] | slip 6: You added the 2 and the block's 4. A box's volume is length times area, so the ... | correct | S: l10 s0 |
| l10-computing-dets | screens[0].widget.wrong[plus] | slip 16: The block's determinant is $3 \times 2 - 1 \times 2 = 4$. You added the $1 \ti... | correct | S: l10 s0 |
| l10-computing-dets | screens[0].widget.wrong[block] | slip 4: 4 is the block's area scale alone. The $x$ direction is also stretched by 2. | correct | S: l10 s0 |
| l10-computing-dets | screens[0].hints[0] | The block scales area in the $y$–$z$ plane. The 2 stretches the third direction. | correct | D: l10 s0 |
| l10-computing-dets | screens[0].hints[1] | The block's determinant is $3 \times 2 - 1 \times 2 = 4$. | correct | D: l10 s0 |
| l10-computing-dets | screens[0].hints[2] | Volume is length times area, so the factor is $2 \times 4$. | correct | D: l10 s0 |
| l10-computing-dets | screens[0].feedback.correct | A length scale of 2 times an area scale of 4. | correct | D: l10 s0 |
| l10-computing-dets | screens[0].feedback.generic | Not quite right. Find the block's area scale, then combine it with the stretch of 2. | correct | D: l10 s0 |
| l10-computing-dets | screens[0].explain.text | The block scales area in the $y$–$z$ plane by $3 \times 2 - 1 \times 2 = 4$. The $x$ di... | correct | D: l10 s0 |
| l10-computing-dets | screens[1].prose | The 2 was multiplied by the block left when its row and column are crossed out. That bl... | correct | D: l10 s1 |
| l10-computing-dets | screens[1].canvas.state.caption | Row 1 and column 2 are shaded | correct | D: l10 s1 |
| l10-computing-dets | screens[1].widget.answer | key ['A-1-0', 'A-1-2', 'A-2-0', 'A-2-2'] | correct | K: l10 s1 |
| l10-computing-dets | screens[1].widget.wrong[first-block] | wrong set ['A-1-1', 'A-1-2', 'A-2-1', 'A-2-2']: That block belongs to the 2 in the corn... | correct | S: l10 s1 |
| l10-computing-dets | screens[1].feedback.byKey.A-1-1 | The 5 sits in column 2, which is crossed out. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].feedback.byKey.A-2-1 | The 2 in the bottom row sits in column 2, which is crossed out. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].feedback.byKey.A-0-0 | Row 1 is crossed out, so its entries are not in the block. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].feedback.byKey.A-0-2 | Row 1 is crossed out, so its entries are not in the block. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].hints[0] | Which entries are not in row 1 and not in column 2? | correct | D: l10 s1 |
| l10-computing-dets | screens[1].hints[1] | Row 1 is the top row; column 2 is the middle column. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].hints[2] | The corners of rows 2 and 3 survive: 4, 3, −2 and 4. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].feedback.correct | The minor of the 1 comes from $\begin{pmatrix} 4 & 3 \\ -2 & 4 \end{pmatrix}$. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].feedback.generic | Not quite right. Skip every entry in the top row and every entry in the middle column. | correct | D: l10 s1 |
| l10-computing-dets | screens[1].explain.text | Crossing out row 1 and column 2 leaves $\begin{pmatrix} 4 & 3 \\ -2 & 4 \end{pmatrix}$.... | correct | D: l10 s1 |
| l10-computing-dets | screens[2].prose | $\mathbf{B}$ is the first matrix with its first two columns swapped. Now the 2 sits in ... | correct | D: l10 s2 |
| l10-computing-dets | screens[2].widget.answer | key -8; accept line: $-8$ exactly | correct | K: l10 s2 |
| l10-computing-dets | screens[2].widget.wrong[nosign] | slip 8: You multiplied the 2 by its minor, $2 \times 4 = 8$. But swapping two columns m... | correct | S: l10 s2 |
| l10-computing-dets | screens[2].hints[0] | Swapping two columns swaps the images of $\mathbf{e}_1$ and $\mathbf{e}_2$. What did a ... | correct | D: l10 s2 |
| l10-computing-dets | screens[2].hints[1] | The box has the same volume as before, 8, but it is mirrored. | correct | D: l10 s2 |
| l10-computing-dets | screens[2].hints[2] | Same size, opposite sign: $-8$. | correct | D: l10 s2 |
| l10-computing-dets | screens[2].feedback.correct | Same volume, mirrored: $\det \mathbf{B} = -8$. | correct | D: l10 s2 |
| l10-computing-dets | screens[2].feedback.generic | Not quite right. The volume is unchanged, but a swap mirrors the box. | correct | D: l10 s2 |
| l10-computing-dets | screens[2].explain.text | The swap keeps the volume, 8, but mirrors the box, so $\det \mathbf{B} = -8$. Yet $2 \t... | correct | D: l10 s2 |
| l10-computing-dets | screens[3].prose | Each entry $a_{ij}$ enters with the sign $(-1)^{i+j}$. That is $+$ in the top-left corn... | correct | D: l10 s3 |
| l10-computing-dets | screens[3].widget.answer | key ['S-0-1', 'S-1-0', 'S-1-2', 'S-2-1'] | correct | K: l10 s3 |
| l10-computing-dets | screens[3].widget.wrong[row2] | wrong set ['S-0-1', 'S-1-0', 'S-1-1', 'S-1-2', 'S-2-1']: You gave the centre a minus to... | correct | S: l10 s3 |
| l10-computing-dets | screens[3].feedback.byKey.S-1-1 | The centre is $(-1)^{2+2} = +1$. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].feedback.byKey.S-0-0 | The top-left corner is $(-1)^{1+1} = +1$. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].feedback.byKey.S-0-2 | The corner (1, 3) is $(-1)^{4} = +1$. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].feedback.byKey.S-2-0 | The corner (3, 1) is $(-1)^{4} = +1$. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].feedback.byKey.S-2-2 | The corner (3, 3) is $(-1)^{6} = +1$. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].hints[0] | Start at $+$ in the top left and alternate as you step right or down. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].hints[1] | $(-1)^{1+2} = -1$, but $(-1)^{2+2} = +1$. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].hints[2] | The minus signs sit at (1, 2), (2, 1), (2, 3) and (3, 2): the four edge middles. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].feedback.correct | Minus at the four edge middles; plus on the corners and the centre. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].feedback.generic | Not quite right. Compute $(-1)^{i+j}$ for each position: odd $i + j$ gives a minus. | correct | D: l10 s3 |
| l10-computing-dets | screens[3].explain.text | Odd $i + j$ gives a minus: positions (1, 2), (2, 1), (2, 3) and (3, 2). The corners and... | correct | D: l10 s3 |
| l10-computing-dets | screens[4].prose | Along row 1: $\det \mathbf{A} = a_{11}M_{11} - a_{12}M_{12} + a_{13}M_{13}$, where $M_{... | correct | D: l10 s4 |
| l10-computing-dets | screens[4].widget.rows[1][1] | key 22: Cross out row 1 and column 2: $\det \begin{pmatrix} 4 & 3 \\ -2 & 4 \end{pmatri... | correct | K: l10 s4 |
| l10-computing-dets | screens[4].widget.rows[1][2] | key -22: The middle term carries a minus sign: $-1 \times 22 = -22$. | correct | K: l10 s4 |
| l10-computing-dets | screens[4].widget.rows[2][1] | key 18: Cross out row 1 and column 3: $4 \times 2 - 5 \times (-2) = 18$. | correct | K: l10 s4 |
| l10-computing-dets | screens[4].widget.rows[2][2] | key 18: Position (1, 3) takes a plus: $+1 \times 18$. | correct | K: l10 s4 |
| l10-computing-dets | screens[4].widget.rows[3][2] | key 24: Add the three signed terms: $28 - 22 + 18$. | correct | K: l10 s4 |
| l10-computing-dets | screens[4].hints[0] | Cross out row 1 and the entry's column, then take the $2 \times 2$ determinant. | correct | D: l10 s4 |
| l10-computing-dets | screens[4].hints[1] | $M_{12} = \det \begin{pmatrix} 4 & 3 \\ -2 & 4 \end{pmatrix} = 22$ and $M_{13} = \det \... | correct | D: l10 s4 |
| l10-computing-dets | screens[4].hints[2] | Signed terms: $+2(14)$, $-1(22)$, $+1(18)$. Add them. | correct | D: l10 s4 |
| l10-computing-dets | screens[4].feedback.correct | $28 - 22 + 18 = 24$. | correct | D: l10 s4 |
| l10-computing-dets | screens[4].feedback.generic | Not quite right. Check each minor, then the checkerboard sign on each term. | correct | D: l10 s4 |
| l10-computing-dets | screens[4].explain.text | $\det \mathbf{A} = 2(14) - 1(22) + 1(18) = 24$. Without the minus on the middle term yo... | correct | D: l10 s4 |
| l10-computing-dets | screens[5].prose | Elimination takes $\mathbf{A}$ to $\mathbf{U}$ with three steps of one kind: subtract a... | correct | D: l10 s5 |
| l10-computing-dets | screens[5].widget.answer | key 24; accept line: 24 exactly: $2 \times 3 \times 4$ | correct | K: l10 s5 |
| l10-computing-dets | screens[5].widget.wrong[sum] | slip 9: You added the diagonal. The determinant multiplies it: $2 \times 3 \times 4$. | correct | S: l10 s5 |
| l10-computing-dets | screens[5].widget.wrong[zero] | slip 0: The zeros kill the other terms, not the whole determinant. The 2 times its mino... | correct | S: l10 s5 |
| l10-computing-dets | screens[5].hints[0] | Down column 1, only the 2 is non-zero. | correct | D: l10 s5 |
| l10-computing-dets | screens[5].hints[1] | Its minor is $\det \begin{pmatrix} 3 & 1 \\ 0 & 4 \end{pmatrix} = 12$. | correct | D: l10 s5 |
| l10-computing-dets | screens[5].hints[2] | $2 \times 12 = 24$. | correct | D: l10 s5 |
| l10-computing-dets | screens[5].feedback.correct | $2 \times 3 \times 4 = 24$, the same as $\det \mathbf{A}$. | correct | D: l10 s5 |
| l10-computing-dets | screens[5].feedback.generic | Not quite right. Only the 2 survives in column 1. Multiply it by its minor. | correct | D: l10 s5 |
| l10-computing-dets | screens[5].explain.text | Only the 2 survives: $\det \mathbf{U} = 2 \times \det \begin{pmatrix} 3 & 1 \\ 0 & 4 \e... | correct | D: l10 s5 |
| l10-computing-dets | screens[6].prose | Start again from $\mathbf{A}$, with $\det \mathbf{A} = 24$. Apply each row operation to... | correct | D: l10 s6 |
| l10-computing-dets | screens[6].widget.rows[0][1] | key -24: A swap mirrors the box: the determinant changes sign, to $-24$. | correct | K: l10 s6 |
| l10-computing-dets | screens[6].widget.rows[1][1] | key 72: Tripling one row triples one edge of the box, so the volume triples: 72. | correct | K: l10 s6 |
| l10-computing-dets | screens[6].widget.rows[2][1] | key 24: Subtracting a multiple of another row is a shear. It leaves the volume alone: s... | correct | K: l10 s6 |
| l10-computing-dets | screens[6].hints[0] | A swap mirrors, tripling an edge triples the volume, and adding a multiple of a row is ... | correct | D: l10 s6 |
| l10-computing-dets | screens[6].hints[1] | The arrow shows the swap. A mirror flips the sign. | correct | D: l10 s6 |
| l10-computing-dets | screens[6].hints[2] | $-24$, $3 \times 24 = 72$, and 24 unchanged. | correct | D: l10 s6 |
| l10-computing-dets | screens[6].feedback.correct | Swap negates, scaling scales, adding changes nothing. | correct | D: l10 s6 |
| l10-computing-dets | screens[6].feedback.generic | Not quite right. Treat each operation separately, starting from 24 each time. | correct | D: l10 s6 |
| l10-computing-dets | screens[6].explain.text | Swapping two rows negates the determinant: $-24$. Scaling one row by 3 scales it by 3: ... | correct | D: l10 s6 |
| l10-computing-dets | screens[7].prose | $\mathbf{B}$ has a 0 where the first pivot should be, so swap $R_1$ and $R_2$. Then $R_... | correct | D: l10 s7 |
| l10-computing-dets | screens[7].widget.options[unsigned] | wrong option: $18$ / why: You multiplied the pivots, $3 \times 2 \times 3$, but forgot ... | correct | D: l10 s7 |
| l10-computing-dets | screens[7].widget.options[right] | correct option: $-18$ | correct | K: l10 s7 |
| l10-computing-dets | screens[7].widget.options[zero] | wrong option: $0$ / why: You saw a 0 in the pivot position. The swap fixed it, so the p... | correct | D: l10 s7 |
| l10-computing-dets | screens[7].widget.options[doubled] | wrong option: $-36$ / why: $R_3 - 2R_2$ adds a multiple of a row. That changes nothing;... | correct | D: l10 s7 |
| l10-computing-dets | screens[7].feedback.byKey.unsigned | You multiplied the pivots but forgot the swap. One row swap flips the sign: $-18$. | correct | D: l10 s7 |
| l10-computing-dets | screens[7].hints[0] | Which of the two steps changes the determinant? | correct | D: l10 s7 |
| l10-computing-dets | screens[7].hints[1] | The pivots of $\mathbf{U}$ are 3, 2 and 3. | correct | D: l10 s7 |
| l10-computing-dets | screens[7].hints[2] | One swap: $-(3 \times 2 \times 3)$. | correct | D: l10 s7 |
| l10-computing-dets | screens[7].feedback.correct | One swap: $-(3 \times 2 \times 3) = -18$. | correct | D: l10 s7 |
| l10-computing-dets | screens[7].feedback.generic | Not quite right. Multiply the pivots, then flip the sign once for each row swap. | correct | D: l10 s7 |
| l10-computing-dets | screens[7].explain.text | The pivots are 3, 2 and 3, with one swap, so $\det \mathbf{B} = -(3 \times 2 \times 3) ... | correct | D: l10 s7 |
| l10-computing-dets | screens[8].prose | Two routes to one number. Expand along any row $i$: $$\det \mathbf{A} = \sum_{j} (-1)^{... | imprecise | Finding 3: product of pivots needs a pivot in every column; Strang s5.1 gives det = 0 for singular A separately. Lesson 8 matrix has pivots 1, 1 and det 0 |
| l10-computing-dets | screens[8].widget.options[right] | correct option: $-10$ | correct | K: l10 s8 |
| l10-computing-dets | screens[8].widget.options[flipped] | wrong option: $10$ / why: You flipped the sign for the swaps. Two swaps flip it twice, ... | correct | D: l10 s8 |
| l10-computing-dets | screens[8].widget.options[sum] | wrong option: $4$ / why: You added the pivots. The determinant multiplies them. | correct | D: l10 s8 |
| l10-computing-dets | screens[8].hints[0] | Multiply the pivots first. | correct | D: l10 s8 |
| l10-computing-dets | screens[8].hints[1] | $1 \times (-2) \times 5 = -10$, and two flips cancel. | correct | D: l10 s8 |
| l10-computing-dets | screens[8].feedback.correct | $(-1)^2 \times (1)(-2)(5) = -10$. | correct | D: l10 s8 |
| l10-computing-dets | screens[8].feedback.generic | Not quite right. Multiply the pivots, then apply one sign flip per swap. | correct | D: l10 s8 |
| l10-computing-dets | screens[8].explain.text | The pivots multiply to $1 \times (-2) \times 5 = -10$. Two swaps flip the sign twice, w... | correct | D: l10 s8 |
| l10-computing-dets | screens[9].prose | Check the rule on a $2 \times 2$. Add $k$ times row 1 to row 2 of $\begin{pmatrix} a & ... | correct | D: l10 s9 |
| l10-computing-dets | screens[9].widget.lines[0] | $\det \begin{pmatrix} a & b \\ c + ka & d + kb \end{pmatrix} = a(d + kb) - b(c + ka)$, ... | correct | D: l10 s9 |
| l10-computing-dets | screens[9].widget.lines[1] | $= ad + kab - bc - kab$, multiply out both brackets | correct | D: l10 s9 |
| l10-computing-dets | screens[9].widget.lines[2] | $= ad - bc$, the two $kab$ terms cancel | correct | D: l10 s9 |
| l10-computing-dets | screens[9].widget.lines[3] | $= \det \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, the determinant we started with | correct | D: l10 s9 |
| l10-computing-dets | screens[9].widget.answer | order s1 s2 s3 s4 | correct | K: l10 s9 |
| l10-computing-dets | screens[9].feedback.byKey.s3 | Cancelling needs both $kab$ terms in view, so expand the brackets first. | correct | D: l10 s9 |
| l10-computing-dets | screens[9].hints[0] | Start by applying $ad - bc$ to the new matrix. | correct | D: l10 s9 |
| l10-computing-dets | screens[9].hints[1] | Multiplying out gives a $+kab$ and a $-kab$. | correct | D: l10 s9 |
| l10-computing-dets | screens[9].hints[2] | Formula, expand, cancel, then recognise the original determinant. | correct | D: l10 s9 |
| l10-computing-dets | screens[9].feedback.correct | The $k$ terms cancel, so the determinant is unchanged. | correct | D: l10 s9 |
| l10-computing-dets | screens[9].feedback.generic | Not quite right. Start from the formula on the new matrix, then expand before cancelling. | correct | D: l10 s9 |
| l10-computing-dets | screens[9].explain.text | Expanding gives $+kab$ from $a(d + kb)$ and $-kab$ from $b(c + ka)$. They cancel, so th... | correct | D: l10 s9 |
| l10-computing-dets | screens[10].prose | A desk runs three portfolios built from three stocks. Row $i$ of $\mathbf{W}$ holds por... | correct | D: l10 s10 |
| l10-computing-dets | screens[10].widget.answer | key 3; accept line: 3 exactly: pivots 1, 1 and 3 | correct | K: l10 s10 |
| l10-computing-dets | screens[10].widget.wrong[negative] | slip -3: No rows were swapped, so the sign does not flip. | correct | S: l10 s10 |
| l10-computing-dets | screens[10].widget.wrong[nosign] | slip 17: You added the middle cofactor term: $1(10) + 1(7)$. Its sign is minus: $10 - 7... | correct | S: l10 s10 |
| l10-computing-dets | screens[10].hints[0] | Clear column 1 with $R_2 - 2R_1$ and $R_3 - R_1$. | correct | D: l10 s10 |
| l10-computing-dets | screens[10].hints[1] | That leaves rows $(0, 1, 1)$ and $(0, 1, 4)$. Then $R_3 - R_2$. | correct | D: l10 s10 |
| l10-computing-dets | screens[10].hints[2] | The pivots are 1, 1 and 3, with no swaps. | correct | D: l10 s10 |
| l10-computing-dets | screens[10].feedback.correct | Pivots 1, 1 and 3, no swaps: $\det \mathbf{W} = 3$. | correct | D: l10 s10 |
| l10-computing-dets | screens[10].feedback.generic | Not quite right. Eliminate below each pivot, then multiply the pivots. | correct | D: l10 s10 |
| l10-computing-dets | screens[10].explain.text | $R_2 - 2R_1$ and $R_3 - R_1$ give $(0, 1, 1)$ and $(0, 1, 4)$; then $R_3 - R_2$ gives $... | correct | D: l10 s10 |
| l10-computing-dets | quiz[0].prose | $\mathbf{L} = \begin{pmatrix} 3 & 0 & 0 \\ 5 & -2 & 0 \\ 1 & 4 & 6 \end{pmatrix}$. | correct | D: l10 q0 |
| l10-computing-dets | quiz[0].widget.answer | key -36; accept line: $-36$ exactly: $3 \times (-2) \times 6$ | correct | K: l10 q0 |
| l10-computing-dets | quiz[0].widget.wrong[sum] | slip 7: You added the diagonal. A triangular determinant multiplies it. | correct | S: l10 q0 |
| l10-computing-dets | quiz[0].widget.wrong[nosign] | slip 36: You dropped the sign of the $-2$. | correct | S: l10 q0 |
| l10-computing-dets | quiz[0].feedback.correct | The product of the diagonal: $3 \times (-2) \times 6 = -36$. | correct | D: l10 q0 |
| l10-computing-dets | quiz[0].feedback.generic | Not quite right. The matrix is triangular, so use its diagonal. | correct | D: l10 q0 |
| l10-computing-dets | quiz[0].explain.text | $\mathbf{L}$ is triangular: every entry above the diagonal is 0. Its determinant is the... | correct | D: l10 q0 |
| l10-computing-dets | quiz[1].prose | You expand a $3 \times 3$ determinant along row 3. | correct | D: l10 q1 |
| l10-computing-dets | quiz[1].widget.options[right] | correct option: Minus | correct | K: l10 q1 |
| l10-computing-dets | quiz[1].widget.options[plus] | wrong option: Plus / why: You may have started each row with a plus. Row 3 starts with ... | correct | D: l10 q1 |
| l10-computing-dets | quiz[1].widget.options[none] | wrong option: It depends on the sign of $a_{32}$ / why: The checkerboard sign depends o... | correct | D: l10 q1 |
| l10-computing-dets | quiz[1].feedback.correct | $(-1)^{3+2} = -1$. | correct | D: l10 q1 |
| l10-computing-dets | quiz[1].feedback.generic | Not quite right. Compute $(-1)^{i+j}$ for $i = 3$, $j = 2$. | correct | D: l10 q1 |
| l10-computing-dets | quiz[1].explain.text | $(-1)^{3+2} = (-1)^5 = -1$. Row 3 reads $+, -, +$, the same as row 1. | correct | D: l10 q1 |
| l10-computing-dets | quiz[2].prose | $\det \mathbf{A} = 5$ for a $3 \times 3$ matrix. $\mathbf{B}$ comes from $\mathbf{A}$ b... | correct | D: l10 q2 |
| l10-computing-dets | quiz[2].widget.options[right] | correct option: $-5$ | correct | K: l10 q2 |
| l10-computing-dets | quiz[2].widget.options[times4] | wrong option: $-20$ / why: $R_2 + 4R_1$ adds a multiple of a row. That does not scale t... | correct | D: l10 q2 |
| l10-computing-dets | quiz[2].widget.options[nosign] | wrong option: $5$ / why: You missed the swap. One swap flips the sign. | correct | D: l10 q2 |
| l10-computing-dets | quiz[2].widget.options[both] | wrong option: $20$ / why: You scaled by 4 and missed the swap. Adding rows changes noth... | correct | D: l10 q2 |
| l10-computing-dets | quiz[2].feedback.correct | One swap, one row addition: $-5$. | correct | D: l10 q2 |
| l10-computing-dets | quiz[2].feedback.generic | Not quite right. Go through the two operations one at a time. | correct | D: l10 q2 |
| l10-computing-dets | quiz[2].explain.text | The swap negates the determinant, giving $-5$. Adding 4 times row 1 to row 2 is a shear... | correct | D: l10 q2 |
| l10-computing-dets | quiz[3].prose | $\mathbf{M} = \begin{pmatrix} 1 & 2 & 0 \\ 3 & -1 & 2 \\ 0 & 1 & 4 \end{pmatrix}$. | correct | D: l10 q3 |
| l10-computing-dets | quiz[3].widget.answer | key -30; accept line: $-30$ exactly | correct | K: l10 q3 |
| l10-computing-dets | quiz[3].widget.wrong[nosign] | slip 18: You added the middle term. With its minus sign it is $-2 \times 12 = -24$. | correct | S: l10 q3 |
| l10-computing-dets | quiz[3].widget.wrong[sign] | slip 30: 1(−6) − 2(12) is −6 − 24, because the middle term is subtracted. A positive 30... | correct | S: l10 q3 |
| l10-computing-dets | quiz[3].feedback.correct | $1(-6) - 2(12) + 0 = -30$. | correct | D: l10 q3 |
| l10-computing-dets | quiz[3].feedback.generic | Not quite right. Find each minor, then use the signs $+, -, +$. | correct | D: l10 q3 |
| l10-computing-dets | quiz[3].explain.text | $M_{11} = (-1)(4) - 2(1) = -6$ and $M_{12} = 3(4) - 2(0) = 12$. The third term is 0. So... | correct | D: l10 q3 |
| l10-computing-dets | summary.ideas[0] | Cofactors: along a row, each entry times its minor, with signs $(-1)^{i+j}$ in a checke... | correct | D: l10 |
| l10-computing-dets | summary.ideas[1] | Elimination: the determinant is the product of the pivots, flipped once per row swap. A... | imprecise | Finding 3: same dropped hypothesis as screens[8].prose |
| l10-computing-dets | summary.ideas[2] | Adding a multiple of a row changes nothing. Swapping two rows negates the determinant. ... | correct | D: l10 |
| l10-computing-dets | summary.formula | \det \mathbf{A} = a_{11}M_{11} - a_{12}M_{12} + a_{13}M_{13} / $M_{1j}$ is the determin... | correct | D: l10 |
| l10-computing-dets | summary.trap | The middle term carries a minus sign. Each row swap in elimination flips the sign of th... | correct | D: l10 |
| l11-squashed | objectives[0] | Link a zero determinant to a singular matrix and dependent columns. | correct | D: l11 |
| l11-squashed | objectives[1] | Tell a singular matrix from one with a merely small determinant. | correct | D: l11 |
| l11-squashed | screens[0].prose | Take $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 1 & d \end{pmatrix}$, so $\det \mathbf{A} =... | correct | D: l11 s0 |
| l11-squashed | screens[0].widget.answer | key 0.5 | correct | K: l11 s0 |
| l11-squashed | screens[0].widget.wrong[zero] | slip -0.01: At $d = 0$ the second arrow is $(1, 0)$, off the line of $(2, 1)$. The area... | correct | S: l11 s0 |
| l11-squashed | screens[0].hints[0] | The image is flat when both arrows point along one line. | correct | D: l11 s0 |
| l11-squashed | screens[0].hints[1] | $\mathbf{A}\mathbf{e}_1 = (2, 1)$ is fixed. When is $(1, d)$ on the same line? | correct | D: l11 s0 |
| l11-squashed | screens[0].hints[2] | Half of $(2, 1)$ is $(1, 0.5)$, so $d = 0.5$. | correct | D: l11 s0 |
| l11-squashed | screens[0].feedback.correct | At $d = 0.5$ both arrows lie on one line, and the area is 0. | correct | D: l11 s0 |
| l11-squashed | screens[0].feedback.generic | Not quite right. Find the $d$ that puts the two arrows on one line. | correct | D: l11 s0 |
| l11-squashed | screens[0].explain.text | At $d = 0.5$ the second column, $(1, 0.5)$, is half the first, $(2, 1)$. The square col... | correct | D: l11 s0 |
| l11-squashed | screens[1].prose | Fix $d = 0.5$, so $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 0.5 \end{pmatrix}$. Drag t... | correct | D: l11 s1 |
| l11-squashed | screens[1].widget.options[right] | correct option: On one line through the origin, $y = x/2$ | correct | K: l11 s1 |
| l11-squashed | screens[1].widget.options[anywhere] | wrong option: Anywhere in the plane / why: Watch the trail: it never leaves one line. B... | correct | D: l11 s1 |
| l11-squashed | screens[1].widget.options[origin] | wrong option: Only at the origin / why: Only some inputs go to the origin. $\mathbf{x} ... | correct | D: l11 s1 |
| l11-squashed | screens[1].widget.options[follows] | wrong option: On the line through $\mathbf{x}$ and the origin / why: The image does not... | correct | D: l11 s1 |
| l11-squashed | screens[1].hints[0] | Drag $\mathbf{x}$ to several far-apart places and look at the trail. | correct | D: l11 s1 |
| l11-squashed | screens[1].feedback.correct | Every image lies on the line $y = x/2$. | correct | D: l11 s1 |
| l11-squashed | screens[1].feedback.generic | Not quite right. Drag $\mathbf{x}$ to several places and look at the shape of the trail. | correct | D: l11 s1 |
| l11-squashed | screens[1].explain.text | $\mathbf{A}\mathbf{x} = x_1(2, 1) + x_2(1, 0.5) = (2x_1 + x_2)(1, 0.5)$. Every image is... | correct | D: l11 s1 |
| l11-squashed | screens[2].prose | Some inputs land on the origin itself. Now $\mathbf{x}$ has first entry 1 and slides on... | correct | D: l11 s2 |
| l11-squashed | screens[2].widget.answer | key [{'id': 'X', 'target': [1, -2], 'tol': 0.3}] | correct | K: l11 s2 |
| l11-squashed | screens[2].widget.wrong[half] | wrong set {'x': [0.7, 1.3], 'y': [-0.8, -0.2]}: You set $x_2 = -0.5$. The first entry i... | correct | S: l11 s2 |
| l11-squashed | screens[2].feedback.byKey.X | Not there yet. The first entry of $\mathbf{A}\mathbf{x}$ is $2 + x_2$, so it must be 0. | correct | D: l11 s2 |
| l11-squashed | screens[2].hints[0] | The first entry of $\mathbf{A}\mathbf{x}$ is $2(1) + x_2$. | correct | D: l11 s2 |
| l11-squashed | screens[2].hints[1] | Set $2 + x_2 = 0$. | correct | D: l11 s2 |
| l11-squashed | screens[2].hints[2] | $x_2 = -2$. Check the second entry: $1 + 0.5(-2) = 0$. | correct | D: l11 s2 |
| l11-squashed | screens[2].feedback.correct | $\mathbf{A}(1, -2) = (2 - 2, 1 - 1) = (0, 0)$. | correct | D: l11 s2 |
| l11-squashed | screens[2].feedback.generic | Not quite right. Make both entries of $\mathbf{A}\mathbf{x}$ zero: $2 + x_2 = 0$. | correct | D: l11 s2 |
| l11-squashed | screens[2].explain.text | $\mathbf{A}(1, -2) = 1 \cdot (2, 1) - 2 \cdot (1, 0.5) = (0, 0)$. Two inputs, $\mathbf{... | correct | D: l11 s2 |
| l11-squashed | screens[3].prose | In three dimensions a zero determinant squashes space flat. $\mathbf{B}$ has $\det \mat... | correct | D: l11 s3 |
| l11-squashed | screens[3].widget.rows[0][1] | key -1: Check the top row: $3 = p \times 1 + q \times 2$. With $q = 2$ that needs $p = ... | correct | K: l11 s3 |
| l11-squashed | screens[3].widget.rows[1][1] | key 2: Check the second row: $6 = 4p + 5q$. With $p = -1$, $q = 2$. | correct | K: l11 s3 |
| l11-squashed | screens[3].hints[0] | Down each row the entries go up in equal steps: 1, 2, 3. | correct | D: l11 s3 |
| l11-squashed | screens[3].hints[1] | Column 2 $-$ column 1 $= (1, 1, 1)$, and so does column 3 $-$ column 2. | correct | D: l11 s3 |
| l11-squashed | screens[3].hints[2] | Column 3 $=$ column 2 $+ (1, 1, 1) = 2 \times$ column 2 $-$ column 1. | correct | D: l11 s3 |
| l11-squashed | screens[3].feedback.correct | Column 3 $= -1 \times$ column 1 $+ 2 \times$ column 2. | correct | D: l11 s3 |
| l11-squashed | screens[3].feedback.generic | Not quite right. Check the top row first: $3 = p + 2q$. Then check the second row. | correct | D: l11 s3 |
| l11-squashed | screens[3].explain.text | $-1 \cdot (1, 4, 7) + 2 \cdot (2, 5, 8) = (3, 6, 9)$. So the three columns span only a ... | correct | D: l11 s3 |
| l11-squashed | screens[4].prose | One entry of $\mathbf{C}$ is free. Expand along row 1 to find $\det \mathbf{C}$ in term... | correct | D: l11 s4 |
| l11-squashed | screens[4].widget.answer | key -3; accept line: $-3$ exactly: $\det \mathbf{C} = k + 3$ | correct | K: l11 s4 |
| l11-squashed | screens[4].widget.wrong[nosign] | slip 5: You added the middle term. With its minus sign, $-2(0 - 2) = +4$, so $\det \mat... | correct | S: l11 s4 |
| l11-squashed | screens[4].widget.wrong[first] | slip 1: You kept only the first term, $k - 1$. The middle term adds 4. | correct | S: l11 s4 |
| l11-squashed | screens[4].widget.wrong[sign] | slip 3: k + 3 = 0 gives k = −3, because the 3 moves across with a minus sign. A positiv... | correct | S: l11 s4 |
| l11-squashed | screens[4].hints[0] | Expand along row 1: $1 \cdot M_{11} - 2 \cdot M_{12} + 0$. | correct | D: l11 s4 |
| l11-squashed | screens[4].hints[1] | $M_{11} = k - 1$ and $M_{12} = 0 \cdot k - 1 \cdot 2 = -2$. | correct | D: l11 s4 |
| l11-squashed | screens[4].hints[2] | $\det \mathbf{C} = (k - 1) - 2(-2) = k + 3$. Set it to 0. | correct | D: l11 s4 |
| l11-squashed | screens[4].feedback.correct | $\det \mathbf{C} = k + 3 = 0$ at $k = -3$. | correct | D: l11 s4 |
| l11-squashed | screens[4].feedback.generic | Not quite right. Expand along row 1 with the signs $+, -, +$, then set the result to 0. | correct | D: l11 s4 |
| l11-squashed | screens[4].explain.text | $\det \mathbf{C} = 1(k - 1) - 2(0 - 2) + 0 = k + 3$, which is 0 at $k = -3$. Then colum... | correct | D: l11 s4 |
| l11-squashed | screens[5].prose | $\mathbf{S} = 0.001\,\mathbf{I}$ has $\det \mathbf{S} = 10^{-6}$. $\mathbf{N} = \begin{... | correct | D: l11 s5 |
| l11-squashed | screens[5].canvas.state.caption | Left: the image under $\mathbf{S}$, zoomed in 1000 times. Right: the image under $\math... | correct | D: l11 s5 |
| l11-squashed | screens[5].widget.options[smaller] | wrong option: $\mathbf{S}$, since its determinant is smaller / why: You compared the de... | correct | D: l11 s5 |
| l11-squashed | screens[5].widget.options[right] | correct option: $\mathbf{N}$, since its columns almost line up | correct | K: l11 s5 |
| l11-squashed | screens[5].widget.options[neither] | wrong option: Neither: both determinants are non-zero / why: Both are invertible, but n... | correct | D: l11 s5 |
| l11-squashed | screens[5].feedback.byKey.smaller | You read a small determinant as nearly singular. Scaling all entries by 0.001 scales th... | correct | D: l11 s5 |
| l11-squashed | screens[5].hints[0] | Look at the shapes, not the sizes. | correct | D: l11 s5 |
| l11-squashed | screens[5].hints[1] | $\mathbf{N}$'s columns are $(1, 1)$ and $(1, 1.0001)$. | correct | D: l11 s5 |
| l11-squashed | screens[5].hints[2] | A tiny nudge makes $\mathbf{N}$'s columns equal. No tiny nudge flattens a square. | correct | D: l11 s5 |
| l11-squashed | screens[5].feedback.correct | $\mathbf{N}$'s columns nearly coincide; $\mathbf{S}$ only shrinks. | correct | D: l11 s5 |
| l11-squashed | screens[5].feedback.generic | Not quite right. Ask how small a change would make each matrix singular. | correct | D: l11 s5 |
| l11-squashed | screens[5].explain.text | $\mathbf{S}$'s image is still a square, only small, so $\mathbf{S}$ is easy to undo. $\... | correct | numpy.linalg.cond gives 1 and 40,002 (concepts script); Trefethen and Bau Lecture 12 |
| l11-squashed | screens[6].prose | For a square matrix $\mathbf{A}$, these all say the same thing: $$\det \mathbf{A} = 0$$... | correct | D: l11 s6 |
| l11-squashed | screens[6].widget.options[dep] | correct option: Its columns are dependent | correct | K: l11 s6 |
| l11-squashed | screens[6].widget.options[null] | correct option: $\mathbf{M}\mathbf{x} = \mathbf{0}$ has a solution $\mathbf{x} \ne \mat... | correct | K: l11 s6 |
| l11-squashed | screens[6].widget.options[noinv] | correct option: $\mathbf{M}$ has no inverse | correct | K: l11 s6 |
| l11-squashed | screens[6].widget.options[allb] | wrong option: $\mathbf{M}\mathbf{x} = \mathbf{b}$ has a solution for every $\mathbf{b}$... | correct | D: l11 s6 |
| l11-squashed | screens[6].widget.options[zero] | wrong option: Some entry of $\mathbf{M}$ is 0 / why: $\begin{pmatrix} 1 & 2 \\ 2 & 4 \e... | correct | D: l11 s6 |
| l11-squashed | screens[6].hints[0] | A zero determinant means space is squashed. What can and cannot be reached? | correct | D: l11 s6 |
| l11-squashed | screens[6].hints[1] | Dependent columns, a non-zero input sent to $\mathbf{0}$, and no inverse all follow. Re... | correct | D: l11 s6 |
| l11-squashed | screens[6].feedback.correct | Dependent columns, a non-zero solution of $\mathbf{M}\mathbf{x} = \mathbf{0}$, and no i... | correct | D: l11 s6 |
| l11-squashed | screens[6].feedback.generic | Not quite right. A zero determinant is about the columns as a whole, not single entries. | correct | D: l11 s6 |
| l11-squashed | screens[6].explain.text | A zero determinant means the columns are dependent, so some $\mathbf{x} \ne \mathbf{0}$... | correct | D: l11 s6 |
| l11-squashed | screens[7].prose | Why do dependent columns force a zero? In $\begin{pmatrix} a & b \\ c & d \end{pmatrix}... | correct | D: l11 s7 |
| l11-squashed | screens[7].widget.lines[0] | $\det \mathbf{A} = ad - bc$, the $2 \times 2$ formula | correct | D: l11 s7 |
| l11-squashed | screens[7].widget.lines[1] | $= a(tc) - (ta)c$, substitute $d = tc$ and $b = ta$ | correct | D: l11 s7 |
| l11-squashed | screens[7].widget.lines[2] | $= tac - tac$, reorder each product | correct | D: l11 s7 |
| l11-squashed | screens[7].widget.lines[3] | $= 0$, the two terms are equal | correct | D: l11 s7 |
| l11-squashed | screens[7].widget.answer | order s1 s2 s3 s4 | correct | K: l11 s7 |
| l11-squashed | screens[7].hints[0] | Start from the formula, before substituting anything. | correct | D: l11 s7 |
| l11-squashed | screens[7].hints[1] | Replace $d$ and $b$ next. | correct | D: l11 s7 |
| l11-squashed | screens[7].hints[2] | Formula, substitute, reorder, cancel. | correct | D: l11 s7 |
| l11-squashed | screens[7].feedback.correct | Parallel columns make the two products equal, so they cancel. | correct | D: l11 s7 |
| l11-squashed | screens[7].feedback.generic | Not quite right. Start from $ad - bc$, substitute, then simplify. | correct | D: l11 s7 |
| l11-squashed | screens[7].explain.text | With $b = ta$ and $d = tc$, both products equal $tac$, so $ad - bc = 0$. In pictures: t... | correct | D: l11 s7 |
| l11-squashed | screens[8].prose | Stocks A and B have annual volatilities of 20% and 30%, with correlation 1. Their covar... | correct | D: l11 s8 |
| l11-squashed | screens[8].widget.answer | key 2000; accept line: £2,000: $0.2 \times 3000 = 0.3 \times 2000$ | correct | K: l11 s8 |
| l11-squashed | screens[8].widget.wrong[same] | slip 3000: Equal amounts leave B's larger swings uncovered. Match the risks: $0.2 \time... | correct | S: l11 s8 |
| l11-squashed | screens[8].widget.wrong[inverted] | slip 4500: You scaled by $0.3/0.2$, the wrong way round. B is the more volatile stock, ... | correct | S: l11 s8 |
| l11-squashed | screens[8].hints[0] | With correlation 1, the two stocks move in lockstep, scaled by their volatilities. | correct | D: l11 s8 |
| l11-squashed | screens[8].hints[1] | A £1 position in A carries risk 0.2; in B, 0.3. | correct | D: l11 s8 |
| l11-squashed | screens[8].hints[2] | Match the risks: $0.2 \times 3000 = 0.3 \times x$. | correct | D: l11 s8 |
| l11-squashed | screens[8].feedback.correct | £2,000 short of B cancels the £600 of risk in A. | correct | D: l11 s8 |
| l11-squashed | screens[8].feedback.generic | Not quite right. Match the risk of the two positions: volatility times amount. | correct | D: l11 s8 |
| l11-squashed | screens[8].explain.text | Risk matches when $0.2 \times 3000 = 0.3 \times x$, so $x = \text{£}2{,}000$. The posit... | imprecise | Finding 2: "if returns differ" is not the condition; returns of 2% and 3% make w = (3000, -2000) earn 0, equal returns of 5% make it earn 50. Markowitz first-order condition, Sigma w = lambda mu |
| l11-squashed | quiz[0].prose | $\mathbf{A} = \begin{pmatrix} 2 & 6 \\ 1 & 3 \end{pmatrix}$. | correct | D: l11 q0 |
| l11-squashed | quiz[0].widget.options[right] | correct option: Column 2 is 3 times column 1, so $\det \mathbf{A} = 0$ | correct | K: l11 q0 |
| l11-squashed | quiz[0].widget.options[noinv-no] | wrong option: $\mathbf{A}$ has an inverse, because no entry is 0 / why: Zero entries do... | correct | D: l11 q0 |
| l11-squashed | quiz[0].widget.options[point] | wrong option: $\mathbf{A}$ squashes the plane to a single point / why: Its columns are ... | correct | D: l11 q0 |
| l11-squashed | quiz[0].feedback.correct | $(6, 3) = 3(2, 1)$, and $6 - 6 = 0$. | correct | D: l11 q0 |
| l11-squashed | quiz[0].feedback.generic | Not quite right. Compare the two columns, then compute $ad - bc$. | correct | D: l11 q0 |
| l11-squashed | quiz[0].explain.text | Column 2, $(6, 3)$, is 3 times column 1, $(2, 1)$. So $\det \mathbf{A} = 2 \times 3 - 6... | correct | D: l11 q0 |
| l11-squashed | quiz[1].prose | $\mathbf{A} = \begin{pmatrix} k & 4 \\ 1 & k \end{pmatrix}$. | correct | D: l11 q1 |
| l11-squashed | quiz[1].widget.options[right] | correct option: $k = 2$ or $k = -2$ | correct | K: l11 q1 |
| l11-squashed | quiz[1].widget.options[pos] | wrong option: $k = 2$ only / why: You took the positive root only. $(-2)^2 - 4 = 0$ as ... | correct | D: l11 q1 |
| l11-squashed | quiz[1].widget.options[four] | wrong option: $k = 4$ / why: You set $k$ equal to the 4. The determinant is $k^2 - 4$, ... | correct | D: l11 q1 |
| l11-squashed | quiz[1].widget.options[never] | wrong option: No value of $k$ / why: $\det \mathbf{A} = k^2 - 4$ does reach 0, at two v... | correct | D: l11 q1 |
| l11-squashed | quiz[1].feedback.correct | $k^2 - 4 = 0$ at $k = \pm 2$. | correct | D: l11 q1 |
| l11-squashed | quiz[1].feedback.generic | Not quite right. Write $\det \mathbf{A}$ in terms of $k$ and set it to 0. | correct | D: l11 q1 |
| l11-squashed | quiz[1].explain.text | $\det \mathbf{A} = k \cdot k - 4 \cdot 1 = k^2 - 4$. It is 0 when $k^2 = 4$, so at $k =... | correct | D: l11 q1 |
| l11-squashed | quiz[2].prose | Every column of $\mathbf{B} = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 3 & 6 & 9 \end{... | correct | D: l11 q2 |
| l11-squashed | quiz[2].widget.options[right] | correct option: A line | correct | K: l11 q2 |
| l11-squashed | quiz[2].widget.options[plane] | wrong option: A plane / why: A zero determinant allows a plane, but here every column l... | correct | D: l11 q2 |
| l11-squashed | quiz[2].widget.options[point] | wrong option: A single point / why: Only the zero matrix sends everything to one point.... | correct | D: l11 q2 |
| l11-squashed | quiz[2].feedback.correct | All columns lie along $(1, 2, 3)$, so the image is a line. | correct | D: l11 q2 |
| l11-squashed | quiz[2].feedback.generic | Not quite right. The image is everything the columns can reach together. | correct | D: l11 q2 |
| l11-squashed | quiz[2].explain.text | Columns 2 and 3 are 2 and 3 times column 1. Every $\mathbf{B}\mathbf{x}$ is a multiple ... | correct | D: l11 q2 |
| l11-squashed | quiz[3].prose | $\mathbf{T} = 0.01\,\mathbf{I}$ is $3 \times 3$, so $\det \mathbf{T} = 10^{-6}$. | correct | D: l11 q3 |
| l11-squashed | quiz[3].widget.options[right] | correct option: Yes: its inverse is $100\,\mathbf{I}$ | correct | K: l11 q3 |
| l11-squashed | quiz[3].widget.options[nearly] | wrong option: No: its determinant is practically 0 / why: A determinant is not a closen... | correct | D: l11 q3 |
| l11-squashed | quiz[3].widget.options[depends] | wrong option: Only if $10^{-6}$ is above some cut-off / why: Any non-zero determinant m... | correct | D: l11 q3 |
| l11-squashed | quiz[3].feedback.correct | $\mathbf{T}$ is invertible: $(0.01\,\mathbf{I})(100\,\mathbf{I}) = \mathbf{I}$. | correct | D: l11 q3 |
| l11-squashed | quiz[3].feedback.generic | Not quite right. Check whether some matrix undoes $\mathbf{T}$. | correct | D: l11 q3 |
| l11-squashed | quiz[3].explain.text | $\det \mathbf{T} = 0.01^3 = 10^{-6}$, which is small but not 0. $\mathbf{T}$ shrinks ev... | correct | D: l11 q3 |
| l11-squashed | summary.ideas[0] | $\det \mathbf{A} = 0$ exactly when the columns are dependent: the plane is squashed ont... | correct | D: l11 |
| l11-squashed | summary.ideas[1] | Then $\mathbf{A}$ has no inverse, and $\mathbf{A}\mathbf{x} = \mathbf{0}$ has solutions... | correct | D: l11 |
| l11-squashed | summary.ideas[2] | A small determinant is not a warning on its own: $0.001\,\mathbf{I}$ is perfectly inver... | correct | D: l11 |
| l11-squashed | summary.formula | \det \mathbf{A} = 0 \iff \mathbf{A}\mathbf{x} = \mathbf{0} \text{ for some } \mathbf{x}... | correct | D: l11 |
| l11-squashed | summary.trap | A tiny determinant can come from shrinking everything evenly. Nearly parallel columns, ... | correct | D: l11 |
| l12-redundant-assets | objectives[0] | Detect a redundant asset in a payoff matrix from its rank. | correct | D: l12 |
| l12-redundant-assets | objectives[1] | Price a redundant asset by replication and spot an arbitrage. | correct | D: l12 |
| l12-redundant-assets | screens[0].prose | Three assets pay out in one year. Each row is a state of the world, and each column is ... | correct | D: l12 s0 |
| l12-redundant-assets | screens[0].canvas.state.caption | Payoffs in £ in one year, one row per state of the world | correct | D: l12 s0 |
| l12-redundant-assets | screens[0].widget.rows[0][1] | key 0.5: Check the Down row: bond units $\times 100$ + stock units $\times 80$ must mak... | correct | K: l12 s0 |
| l12-redundant-assets | screens[0].widget.rows[1][1] | key 0.5: Check the Up row: bond units $\times 100$ + stock units $\times 130$ must make... | correct | K: l12 s0 |
| l12-redundant-assets | screens[0].hints[0] | In the Flat state everything pays 100. Try the Down and Up rows. | correct | D: l12 s0 |
| l12-redundant-assets | screens[0].hints[1] | In each state the fund pays exactly halfway between the bond and the stock. | correct | D: l12 s0 |
| l12-redundant-assets | screens[0].hints[2] | $0.5 \times 100 + 0.5 \times 80 = 90$. Check the Up row the same way. | correct | D: l12 s0 |
| l12-redundant-assets | screens[0].feedback.correct | Half a bond and half a stock pay 90, 100 and 115. | correct | D: l12 s0 |
| l12-redundant-assets | screens[0].feedback.generic | Not quite right. In each row, bond units times the bond payoff plus stock units times t... | correct | D: l12 s0 |
| l12-redundant-assets | screens[0].explain.text | Half a bond plus half a stock pays $50 + 40 = 90$, $50 + 50 = 100$ and $50 + 65 = 115$.... | correct | D: l12 s0 |
| l12-redundant-assets | screens[1].prose | Today the bond costs £95 and the stock £100. Half a bond and half a stock pay what the ... | correct | D: l12 s1 |
| l12-redundant-assets | screens[1].canvas.state.caption | Payoffs in £ in one year, one row per state of the world | correct | D: l12 s1 |
| l12-redundant-assets | screens[1].widget.answer | key 97.5; accept line: £97.50: $0.5 \times 95 + 0.5 \times 100$ | correct | K: l12 s1 |
| l12-redundant-assets | screens[1].widget.wrong[whole] | slip 195: You bought a whole bond and a whole stock. That pays twice the fund, so halve... | correct | S: l12 s1 |
| l12-redundant-assets | screens[1].widget.wrong[average] | slip 101.67: You averaged the fund's payoffs. Today's price comes from what its copy co... | correct | S: l12 s1 |
| l12-redundant-assets | screens[1].hints[0] | What does the copy cost? | correct | D: l12 s1 |
| l12-redundant-assets | screens[1].hints[1] | You buy half a bond and half a stock. | correct | D: l12 s1 |
| l12-redundant-assets | screens[1].hints[2] | $0.5 \times 95 + 0.5 \times 100$. | correct | D: l12 s1 |
| l12-redundant-assets | screens[1].feedback.correct | The copy costs £97.50, so the fund must too. | correct | D: l12 s1 |
| l12-redundant-assets | screens[1].feedback.generic | Not quite right. Price the copy: half a bond plus half a stock. | correct | D: l12 s1 |
| l12-redundant-assets | screens[1].explain.text | The copy costs $0.5 \times 95 + 0.5 \times 100 = \text{£}97.50$. Two things with the sa... | correct | D: l12 s1 |
| l12-redundant-assets | screens[2].prose | An asset whose payoff column is a combination of the others is **redundant**: you can r... | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].widget.options[right] | correct option: 2 | correct | K: l12 s2 |
| l12-redundant-assets | screens[2].widget.options[three] | wrong option: 3 / why: Three columns, but the fund's is half the bond's plus half the s... | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].widget.options[one] | wrong option: 1 / why: The bond and stock columns are not multiples of each other: one ... | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].hints[0] | Rank counts the independent columns. | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].hints[1] | Column 3 is half of column 1 plus half of column 2. | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].hints[2] | Columns 1 and 2 are independent, and column 3 adds nothing. | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].feedback.correct | Two independent columns: rank 2. | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].feedback.generic | Not quite right. Count the columns that are not combinations of the others. | correct | D: l12 s2 |
| l12-redundant-assets | screens[2].explain.text | The bond and the stock are independent, and the fund adds nothing new. So $\operatornam... | imprecise | Finding 5: "leave one redundant asset" against the definition in the prose of the same screen |
| l12-redundant-assets | screens[3].prose | Keep the bond, paying 100 in every state, and the stock, paying 80, 100 and 130. Four n... | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].canvas.state.caption | Payoffs in £ | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].widget.options[fund] | correct option: Fund | correct | K: l12 s3 |
| l12-redundant-assets | screens[3].widget.options[geared] | correct option: Geared | correct | K: l12 s3 |
| l12-redundant-assets | screens[3].widget.options[digital] | wrong option: Digital / why: A bond-and-stock mix paying 0 when Down and Flat holds non... | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].widget.options[note] | wrong option: Note / why: Matching Down and Flat needs 1.4 bonds and $-0.5$ stock. That... | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].hints[0] | Use Down and Flat to fix the units, then test the Up state. | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].hints[1] | Geared is 2 stocks minus 1 bond: $160 - 100 = 60$ when Down. | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].hints[2] | Fund and Geared pass the Up test; Digital and Note fail it. | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].feedback.correct | Fund and Geared can be copied; Digital and Note cannot. | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].feedback.generic | Not quite right. For each asset, solve Down and Flat for the units, then check Up. | correct | D: l12 s3 |
| l12-redundant-assets | screens[3].explain.text | Fund $= \tfrac12$ bond $+ \tfrac12$ stock and Geared $= 2$ stocks $- 1$ bond. Digital a... | correct | D: l12 s3 |
| l12-redundant-assets | screens[4].prose | The fund trades at £99, above its copy at £97.50. You sell 2 funds and buy 1 bond and 1... | correct | D: l12 s4 |
| l12-redundant-assets | screens[4].canvas.state.caption | Payoffs in £ in one year | correct | D: l12 s4 |
| l12-redundant-assets | screens[4].widget.answer | key 3; accept line: £3: $2 \times 99 - 95 - 100$ | correct | K: l12 s4 |
| l12-redundant-assets | screens[4].widget.wrong[per-fund] | slip 1.5: That is the profit per fund. You sold two. | correct | S: l12 s4 |
| l12-redundant-assets | screens[4].widget.wrong[sign] | slip -3: Selling brings cash in. You receive £198 and pay £195, a gain of £3. | correct | S: l12 s4 |
| l12-redundant-assets | screens[4].hints[0] | You receive the price of what you sell and pay the price of what you buy. | correct | D: l12 s4 |
| l12-redundant-assets | screens[4].hints[1] | Selling 2 funds brings in $2 \times 99 = 198$. | correct | D: l12 s4 |
| l12-redundant-assets | screens[4].hints[2] | $198 - 95 - 100 = 3$. | correct | D: l12 s4 |
| l12-redundant-assets | screens[4].feedback.correct | You keep £3 today and owe nothing later. | correct | D: l12 s4 |
| l12-redundant-assets | screens[4].feedback.generic | Not quite right. Add what you receive for the funds, then subtract the bond and the stock. | correct | D: l12 s4 |
| l12-redundant-assets | screens[4].explain.text | You receive $2 \times 99 = \text{£}198$ and pay $95 + 100 = \text{£}195$, so you keep £... | correct | D: l12 s4 |
| l12-redundant-assets | screens[5].prose | A colleague says the fund is redundant, so it adds nothing and is worth nothing. The bo... | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].canvas.state.caption | Payoffs in £ in one year, one row per state of the world | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].widget.options[zero] | wrong option: £0 / why: You read redundant as worthless. The fund pays at least £90 in ... | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].widget.options[right] | correct option: £97.50 | correct | K: l12 s5 |
| l12-redundant-assets | screens[5].widget.options[unpriceable] | wrong option: It cannot be priced, since $\det \mathbf{P} = 0$ / why: The zero determin... | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].widget.options[market] | wrong option: £99, the market quote / why: That is the quote you just traded against. T... | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].feedback.byKey.zero | You read redundant as worthless. The fund still pays £90 to £115. Its copy costs £97.50... | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].hints[0] | What does it cost to build the fund's payoff another way? | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].hints[1] | Half a bond and half a stock pay what the fund pays. | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].hints[2] | $0.5 \times 95 + 0.5 \times 100$. | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].feedback.correct | Redundant means replicable, so the price is the copy's cost, £97.50. | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].feedback.generic | Not quite right. A redundant asset still pays out. Price it by what its copy costs. | correct | D: l12 s5 |
| l12-redundant-assets | screens[5].explain.text | Redundant means replicable, not worthless. The fund pays £90 to £115, and its copy cost... | correct | D: l12 s5 |
| l12-redundant-assets | screens[6].prose | A market has two states, Down and Up, and three assets. The columns of $\mathbf{Q}$ are... | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].widget.options[right] | correct option: 1 | correct | K: l12 s6 |
| l12-redundant-assets | screens[6].widget.options[none] | wrong option: 0 / why: No column is a multiple of another, but there are only two rows.... | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].widget.options[two] | wrong option: 2 / why: Any two of these columns are independent, so the rank is 2. That... | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].hints[0] | How large can the rank of a matrix with two rows be? | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].hints[1] | Rank is at most the number of rows: 2. | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].hints[2] | Three assets minus rank 2 is 1. | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].feedback.correct | Rank at most 2, so at least one of three assets is redundant. | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].feedback.generic | Not quite right. Compare the number of assets with the largest rank possible. | correct | D: l12 s6 |
| l12-redundant-assets | screens[6].explain.text | A matrix with 2 rows has rank at most 2. Three assets with rank 2 leave $3 - 2 = 1$ red... | correct | D: l12 s6 |
| l12-redundant-assets | screens[7].prose | With many assets, let NumPy find the rank. `np.linalg.matrix_rank(P)` returns the rank ... | correct | D: l12 s7 |
| l12-redundant-assets | screens[7].widget.solution | solution passes every hidden test and the starter fails | correct | P |
| l12-redundant-assets | screens[7].widget.tests | 8 hidden tests discriminate wrong programs | correct | P |
| l12-redundant-assets | screens[7].feedback.byKey.error | Your code stopped with an error. Check that both `...` lines are replaced. | imprecise | Finding 4: as lesson 8; the starter loads and fails test 1 (run under Pyodide) |
| l12-redundant-assets | screens[7].hints[0] | The number of assets is the number of columns. | correct | D: l12 s7 |
| l12-redundant-assets | screens[7].hints[1] | `P.shape` is (states, assets), so `P.shape[1]` counts the assets. | correct | D: l12 s7 |
| l12-redundant-assets | screens[7].hints[2] | `n_assets = P.shape[1]` and `rank = np.linalg.matrix_rank(P)`. | correct | D: l12 s7 |
| l12-redundant-assets | screens[7].feedback.correct | Assets minus rank counts the redundant ones. | correct | D: l12 s7 |
| l12-redundant-assets | screens[7].feedback.generic | Some tests failed. Count columns, not rows, and use `np.linalg.matrix_rank`. | correct | D: l12 s7 |
| l12-redundant-assets | screens[7].explain.text | Columns are assets, so `P.shape[1]` counts them. Each independent column adds one to th... | correct | D: l12 s7 |
| l12-redundant-assets | screens[8].prose | You counted directions, not assets: $$\text{redundant assets} = \text{assets} - \operat... | imprecise | Finding 5: by the screens[2] definition all three of bond, stock, fund are combinations of the others; assets minus rank counts how many can be dropped together |
| l12-redundant-assets | screens[8].widget.options[right] | correct option: 1 | correct | K: l12 s8 |
| l12-redundant-assets | screens[8].widget.options[none] | wrong option: 0 / why: The rank is as large as 4 rows allow, but there are 5 assets. On... | correct | D: l12 s8 |
| l12-redundant-assets | screens[8].widget.options[four] | wrong option: 4 / why: 4 is the rank: the number of independent assets. The redundant c... | correct | D: l12 s8 |
| l12-redundant-assets | screens[8].hints[0] | Subtract the rank from the number of assets. | correct | D: l12 s8 |
| l12-redundant-assets | screens[8].hints[1] | $5 - 4 = 1$. | correct | D: l12 s8 |
| l12-redundant-assets | screens[8].feedback.correct | $5 - 4 = 1$. | correct | D: l12 s8 |
| l12-redundant-assets | screens[8].feedback.generic | Not quite right. Redundant assets are the assets beyond the rank. | correct | D: l12 s8 |
| l12-redundant-assets | screens[8].explain.text | Rank 4 means four independent payoff columns. The fifth asset is a combination of them,... | correct | D: l12 s8 |
| l12-redundant-assets | screens[9].prose | Write $\mathbf{c}_1$, $\mathbf{c}_2$ and $\mathbf{c}_3$ for the payoff columns of the b... | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].widget.lines[0] | $\mathbf{c}_3 = \tfrac12 \mathbf{c}_1 + \tfrac12 \mathbf{c}_2$, the fund's column is a ... | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].widget.lines[1] | So half a bond and half a stock pay $\mathbf{c}_3$, state by state | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].widget.lines[2] | Same payoff in every state means same price today, by the law of one price | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].widget.lines[3] | $\pi_3 = \tfrac12 \pi_1 + \tfrac12 \pi_2 = \text{£}97.50$, the prices combine like the ... | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].widget.answer | order s1 s2 s3 s4 | correct | K: l12 s9 |
| l12-redundant-assets | screens[9].hints[0] | Start from the payoff columns. | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].hints[1] | The portfolio comes next, then the principle that links payoffs to prices. | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].hints[2] | Columns, portfolio, law of one price, then the number. | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].feedback.correct | Payoffs combine, so prices combine with the same weights. | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].feedback.generic | Not quite right. Begin with the columns and end with the price. | correct | D: l12 s9 |
| l12-redundant-assets | screens[9].explain.text | The weights that build the payoff also build the price: $\pi_3 = \tfrac12(95) + \tfrac1... | correct | D: l12 s9 |
| l12-redundant-assets | screens[10].prose | A stock trades at £100. In three months it ends at £80, £100 or £120. A call with strik... | correct | D: l12 s10 |
| l12-redundant-assets | screens[10].canvas.state.caption | Payoffs in £ at expiry; the put and the call both have strike £100 | correct | D: l12 s10 |
| l12-redundant-assets | screens[10].widget.rows[0][1] | key 1: Without a call, bond minus stock pays $-20$ when the stock ends at £120. One cal... | correct | K: l12 s10 |
| l12-redundant-assets | screens[10].widget.rows[1][1] | key -1: You need to be short one stock: bond minus stock pays $100 - 80 = 20$ in the lo... | correct | K: l12 s10 |
| l12-redundant-assets | screens[10].widget.rows[2][1] | key 1: One bond supplies the £100 strike in every state. | correct | K: l12 s10 |
| l12-redundant-assets | screens[10].widget.rows[3][1] | key 7.5: Price the holdings: $8.50 - 100 + 99.00 = 7.50$. | correct | K: l12 s10 |
| l12-redundant-assets | screens[10].hints[0] | The put pays 20 only in the £80 state. Start from the bond and subtract the stock. | correct | D: l12 s10 |
| l12-redundant-assets | screens[10].hints[1] | Bond minus stock pays $20, 0, -20$. A call adds back 20 in the top state. | correct | D: l12 s10 |
| l12-redundant-assets | screens[10].hints[2] | 1 call, $-1$ stock, 1 bond. Price: $8.50 - 100 + 99.00$. | correct | D: l12 s10 |
| l12-redundant-assets | screens[10].feedback.correct | Put = call − stock + bond, so it costs £7.50. | correct | D: l12 s10 |
| l12-redundant-assets | screens[10].feedback.generic | Not quite right. Match the put's payoff in each state, then price the holdings. | correct | D: l12 s10 |
| l12-redundant-assets | screens[10].explain.text | Call minus stock plus bond pays $(20, 0, 0)$, so the put's column adds nothing to the r... | correct | D: l12 s10 |
| l12-redundant-assets | quiz[0].prose | Two states. A bond pays £100 in both and costs £96. A stock pays £50 or £150 and costs ... | correct | D: l12 q0 |
| l12-redundant-assets | quiz[0].widget.answer | key 194; accept line: £194: one bond plus one stock | correct | K: l12 q0 |
| l12-redundant-assets | quiz[0].widget.wrong[payoff-avg] | slip 200: You averaged the fund's payoffs. Price its copy instead: one bond plus one st... | correct | S: l12 q0 |
| l12-redundant-assets | quiz[0].feedback.correct | Fund = bond + stock, so £96 + £98 = £194. | correct | D: l12 q0 |
| l12-redundant-assets | quiz[0].feedback.generic | Not quite right. Write the fund's payoffs as units of the bond and the stock. | correct | D: l12 q0 |
| l12-redundant-assets | quiz[0].explain.text | One bond plus one stock pays $100 + 50 = 150$ and $100 + 150 = 250$, the fund's payoffs... | correct | D: l12 q0 |
| l12-redundant-assets | quiz[1].prose | A $3 \times 3$ payoff matrix has $\det \mathbf{P} = 0$. | correct | D: l12 q1 |
| l12-redundant-assets | quiz[1].widget.options[right] | correct option: At least one asset can be replicated from the others | correct | K: l12 q1 |
| l12-redundant-assets | quiz[1].widget.options[worthless] | wrong option: One asset is worth nothing / why: Redundant assets still pay out. They ar... | correct | D: l12 q1 |
| l12-redundant-assets | quiz[1].widget.options[arb] | wrong option: There is an arbitrage / why: A zero determinant only says one asset is re... | correct | D: l12 q1 |
| l12-redundant-assets | quiz[1].feedback.correct | Dependent columns: some asset is a combination of the others. | correct | D: l12 q1 |
| l12-redundant-assets | quiz[1].feedback.generic | Not quite right. A zero determinant is a statement about the payoff columns. | correct | D: l12 q1 |
| l12-redundant-assets | quiz[1].explain.text | $\det \mathbf{P} = 0$ means the columns are dependent, so some asset's payoff is a comb... | correct | D: l12 q1 |
| l12-redundant-assets | quiz[2].prose | A redundant asset's copy costs £50.00, but the asset itself trades at £48.00. | correct | D: l12 q2 |
| l12-redundant-assets | quiz[2].widget.options[right] | correct option: Buy the asset and sell the copy | correct | K: l12 q2 |
| l12-redundant-assets | quiz[2].widget.options[reverse] | wrong option: Sell the asset and buy the copy / why: That sells the cheap side and buys... | correct | D: l12 q2 |
| l12-redundant-assets | quiz[2].widget.options[hold] | wrong option: Buy the asset and hold it / why: Holding it alone leaves you exposed to t... | correct | D: l12 q2 |
| l12-redundant-assets | quiz[2].feedback.correct | Buy cheap, sell dear: £2 today, nothing owed later. | correct | D: l12 q2 |
| l12-redundant-assets | quiz[2].feedback.generic | Not quite right. Buy whichever side is cheap and sell the other. | correct | D: l12 q2 |
| l12-redundant-assets | quiz[2].explain.text | Buy the asset for £48 and sell its copy for £50: you take in £2 today. The two payoffs ... | correct | D: l12 q2 |
| l12-redundant-assets | quiz[3].prose | A market has 3 states and 5 assets. | correct | D: l12 q3 |
| l12-redundant-assets | quiz[3].widget.answer | key 2; accept line: 2: the rank is at most 3 | correct | K: l12 q3 |
| l12-redundant-assets | quiz[3].widget.wrong[zero] | slip 0: With only 3 states, the rank is at most 3, so 5 assets cannot all be independent. | correct | S: l12 q3 |
| l12-redundant-assets | quiz[3].widget.wrong[three] | slip 3: 3 is the largest possible rank. The redundant count is $5 - 3$. | correct | S: l12 q3 |
| l12-redundant-assets | quiz[3].feedback.correct | Rank at most 3, so at least $5 - 3 = 2$. | correct | D: l12 q3 |
| l12-redundant-assets | quiz[3].feedback.generic | Not quite right. The rank cannot exceed the number of states. | correct | D: l12 q3 |
| l12-redundant-assets | quiz[3].explain.text | A payoff matrix with 3 rows has rank at most 3. So at most 3 assets are independent, an... | correct | D: l12 q3 |
| l12-redundant-assets | summary.ideas[0] | A payoff matrix has one row per state and one column per asset. An asset is redundant w... | correct | D: l12 |
| l12-redundant-assets | summary.ideas[1] | Redundant assets $=$ assets $-$ rank. More assets than states forces at least one redun... | imprecise | Finding 5: same count against the definition in summary.ideas[0] |
| l12-redundant-assets | summary.ideas[2] | A redundant asset is priced by its copy, by the law of one price. Any other market pric... | correct | D: l12 |
| l12-redundant-assets | summary.formula | \mathbf{c}_3 = x_1 \mathbf{c}_1 + x_2 \mathbf{c}_2 \;\Rightarrow\; \pi_3 = x_1 \pi_1 + ... | correct | D: l12 |
| l12-redundant-assets | summary.trap | Redundant does not mean worthless. It means the asset can be copied, so its price is th... | correct | D: l12 |
| review-1 | items[0].prose | Elimination starts on $$\mathbf{A} = \begin{pmatrix} 4 & 2 & -1 \\ -2 & 3 & 5 \\ 8 & 0 ... | correct | D: r1 0 |
| review-1 | items[0].widget.answer | key -0.5; accept line: $-0.5$: the entry $-2$ over the pivot 4. | correct | K: r1 0 |
| review-1 | items[0].widget.wrong[inv] | slip -2: You divided the pivot by the entry, $4/(-2)$. The multiplier is the entry over... | correct | S: r1 0 |
| review-1 | items[0].widget.wrong[sign] | slip 0.5: You dropped the minus sign of $-2$. The multiplier keeps it. | correct | S: r1 0 |
| review-1 | items[0].widget.wrong[row3] | slip 2: You used row 3's entry, 8. That gives $\ell_{31} = 2$; $\ell_{21}$ uses row 2. | correct | S: r1 0 |
| review-1 | items[0].feedback.correct | $\ell_{21} = -2/4 = -0.5$. | correct | D: r1 0 |
| review-1 | items[0].feedback.generic | Not quite right. Divide the entry below the pivot by the pivot. | correct | D: r1 0 |
| review-1 | items[0].explain.text | The entry to clear is $-2$ and the pivot is 4, so $\ell_{21} = -0.5$. Then $R_2 - (-0.5... | correct | D: r1 0 |
| review-1 | items[1].prose | Same matrix with right side $\mathbf{b} = (3, 1, 10)$: $$\left[\begin{array}{rrr/r} 4 &... | correct | D: r1 1 |
| review-1 | items[1].widget.rows[0][0] | key 0 | correct | K: r1 1 |
| review-1 | items[1].widget.rows[0][1] | key -4: Check the $y$ entry: $0 - 2 \times 2 = -4$. | correct | K: r1 1 |
| review-1 | items[1].widget.rows[0][2] | key 3: Check the $z$ entry: $1 - 2 \times (-1) = 3$. Subtracting a negative adds. | correct | K: r1 1 |
| review-1 | items[1].widget.rows[0][3] | key 4: Check the right side: $10 - 2 \times 3 = 4$. | correct | K: r1 1 |
| review-1 | items[1].feedback.correct | $(8, 0, 1 \mid 10) - 2(4, 2, -1 \mid 3) = (0, -4, 3 \mid 4)$. | correct | D: r1 1 |
| review-1 | items[1].feedback.generic | Not quite right. Subtract twice row 1 from row 3, entry by entry. | correct | D: r1 1 |
| review-1 | items[1].explain.text | Each entry of row 3 loses twice the entry above it in row 1. The $-1$ in row 1 turns in... | correct | D: r1 1 |
| review-1 | items[2].prose | Solve $3x - y + 2z = 2$, $\;2y - z = 5$, $\;4z = -4$. | correct | D: r1 2 |
| review-1 | items[2].widget.rows[0][1] | key 2: Row 1: $3x - 2 + 2(-1) = 2$, so $3x = 6$. | correct | K: r1 2 |
| review-1 | items[2].widget.rows[1][1] | key 2: Row 2: $2y - (-1) = 5$, so $2y = 4$. | correct | K: r1 2 |
| review-1 | items[2].widget.rows[2][1] | key -1: Row 3: $4z = -4$, so $z = -1$. | correct | K: r1 2 |
| review-1 | items[2].feedback.correct | $z = -1$, $y = 2$, $x = 2$. | correct | D: r1 2 |
| review-1 | items[2].feedback.generic | Not quite right. Work from the bottom row up. | correct | D: r1 2 |
| review-1 | items[2].explain.text | Row 3 gives $z = -1$. Row 2: $2y + 1 = 5$, so $y = 2$. Row 1: $3x - 2 - 2 = 2$, so $x =... | correct | D: r1 2 |
| review-1 | items[3].prose | Back substitution on a triangular system with 4 unknowns and non-zero pivots. | correct | D: r1 3 |
| review-1 | items[3].widget.answer | key 10; accept line: 10: $1 + 2 + 3 + 4$. | correct | K: r1 3 |
| review-1 | items[3].widget.wrong[sq] | slip 16: You counted a full 4 by 4 square. Only the triangle on and above the diagonal ... | correct | S: r1 3 |
| review-1 | items[3].widget.wrong[lin] | slip 4: You counted one per row. Row $k$ from the bottom also has $k - 1$ products. | correct | S: r1 3 |
| review-1 | items[3].widget.wrong[nodiv] | slip 6: You counted the products, $0 + 1 + 2 + 3$, but not the four divisions. | correct | S: r1 3 |
| review-1 | items[3].feedback.correct | $\tfrac{4 \times 5}{2} = 10$. | correct | D: r1 3 |
| review-1 | items[3].feedback.generic | Not quite right. Row $k$ from the bottom costs $k$ operations. | correct | D: r1 3 |
| review-1 | items[3].explain.text | From the bottom, the rows cost 1, 2, 3 and 4. The total is $\tfrac{n(n+1)}{2}$ with $n ... | correct | D: r1 3 |
| review-1 | items[4].prose | Elimination used $\ell_{21} = 3$, $\ell_{31} = -2$ and $\ell_{32} = 4$. | correct | D: r1 4 |
| review-1 | items[4].widget.options[right] | correct option: $\begin{pmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ -2 & 4 & 1 \end{pmatrix}$ | correct | K: r1 4 |
| review-1 | items[4].widget.options[neg] | wrong option: $\begin{pmatrix} 1 & 0 & 0 \\ -3 & 1 & 0 \\ 2 & -4 & 1 \end{pmatrix}$ / w... | correct | D: r1 4 |
| review-1 | items[4].widget.options[upper] | wrong option: $\begin{pmatrix} 1 & 3 & -2 \\ 0 & 1 & 4 \\ 0 & 0 & 1 \end{pmatrix}$ / wh... | correct | D: r1 4 |
| review-1 | items[4].widget.options[swap] | wrong option: $\begin{pmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 4 & -2 & 1 \end{pmatrix}$ / wh... | correct | D: r1 4 |
| review-1 | items[4].feedback.correct | Each $\ell_{ij}$ sits in row $i$, column $j$, sign as computed. | correct | D: r1 4 |
| review-1 | items[4].feedback.generic | Not quite right. Place each multiplier at its own row and column. | correct | D: r1 4 |
| review-1 | items[4].explain.text | $\ell_{21} = 3$ goes in row 2, column 1. Row 3 holds $\ell_{31} = -2$ and $\ell_{32} = ... | correct | D: r1 4 |
| review-1 | items[5].prose | $$\mathbf{L} = \begin{pmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 3 & 1 \end{pmatrix}, \qqu... | correct | D: r1 5 |
| review-1 | items[5].widget.answer | key 5; accept line: 5: $c_1 = 4$, $c_2 = 2$, then $-4 + 6 + c_3 = 7$. | correct | K: r1 5 |
| review-1 | items[5].widget.wrong[usedb] | slip -19: You used $b_2 = 10$ in row 3. Row 3 needs $c_2 = 10 - 8 = 2$. | correct | S: r1 5 |
| review-1 | items[5].widget.wrong[back] | slip 7: You read $c_3 = 7$ from the bottom row alone. Row 3 of $\mathbf{L}$ also holds ... | correct | S: r1 5 |
| review-1 | items[5].feedback.correct | $c_1 = 4$, $c_2 = 2$, $c_3 = 5$. | correct | D: r1 5 |
| review-1 | items[5].feedback.generic | Not quite right. Go top down, using each $c$ you have found. | correct | D: r1 5 |
| review-1 | items[5].explain.text | $c_1 = 4$. Row 2: $8 + c_2 = 10$, so $c_2 = 2$. Row 3: $-4 + 6 + c_3 = 7$, so $c_3 = 5$. | correct | D: r1 5 |
| review-1 | items[6].prose | Elimination starts on $$\mathbf{A} = \begin{pmatrix} 0 & 3 & 1 \\ 2 & 1 & 4 \\ 0 & 5 & ... | correct | D: r1 6 |
| review-1 | items[6].widget.options[r12] | correct option: Swap rows 1 and 2 | correct | K: r1 6 |
| review-1 | items[6].widget.options[r13] | wrong option: Swap rows 1 and 3 / why: You swapped in row 3, but it also starts with 0.... | correct | D: r1 6 |
| review-1 | items[6].widget.options[sing] | wrong option: Stop: $\mathbf{A}$ is singular / why: You gave up at the zero pivot. Row ... | correct | D: r1 6 |
| review-1 | items[6].widget.options[sub] | wrong option: $R_2 - R_1$ / why: You subtracted the zero-pivot row. It has 0 in column ... | correct | D: r1 6 |
| review-1 | items[6].feedback.correct | Row 2 is the only row with a non-zero entry in column 1. | correct | D: r1 6 |
| review-1 | items[6].feedback.generic | Not quite right. Look down column 1 for a non-zero entry. | correct | D: r1 6 |
| review-1 | items[6].explain.text | Rows 1 and 3 start with 0; row 2 starts with 2. Swapping rows 1 and 2 gives the pivot 2... | correct | D: r1 6 |
| review-1 | items[7].prose | Three matrices, part way through elimination. Column 1 is done in each. | correct | D: r1 7 |
| review-1 | items[7].widget.options[a] | correct option: $\begin{pmatrix} 1 & 2 & 3 \\ 0 & 0 & 4 \\ 0 & 0 & 5 \end{pmatrix}$ | correct | K: r1 7 |
| review-1 | items[7].widget.options[b] | wrong option: $\begin{pmatrix} 1 & 2 & 3 \\ 0 & 0 & 4 \\ 0 & 6 & 5 \end{pmatrix}$ / why... | correct | D: r1 7 |
| review-1 | items[7].widget.options[c] | wrong option: $\begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 0 & 0 & 0.001 \end{pmatrix}$ /... | correct | D: r1 7 |
| review-1 | items[7].feedback.correct | Column 2 is 0 from the pivot place down, so no swap helps. | correct | D: r1 7 |
| review-1 | items[7].feedback.generic | Not quite right. Look for a pivot place with only zeros at and below it. | correct | D: r1 7 |
| review-1 | items[7].explain.text | In the first matrix, column 2 has 0 in rows 2 and 3, so no swap helps. In the second a ... | correct | D: r1 7 |
| review-1 | items[8].prose | Solve $x + 2y - z = 2$, $\;3x + 5y - z = 10$, $\;-2x - 3y + 2z = -2$ by elimination and... | correct | D: r1 8 |
| review-1 | items[8].widget.rows[0][1] | key 1: Row 1: $x + 2(2) - 3 = 2$, so $x = 1$. | correct | K: r1 8 |
| review-1 | items[8].widget.rows[1][1] | key 2: Row 2 of $\mathbf{U}$ is $(0, -1, 2 \mid 4)$: $-y + 6 = 4$, so $y = 2$. | correct | K: r1 8 |
| review-1 | items[8].widget.rows[2][1] | key 3: After $\ell_{21} = 3$, $\ell_{31} = -2$ and $\ell_{32} = -1$, row 3 is $(0, 0, 2... | correct | K: r1 8 |
| review-1 | items[8].feedback.correct | $(x, y, z) = (1, 2, 3)$. | correct | D: r1 8 |
| review-1 | items[8].feedback.generic | Not quite right. Clear column 1, then column 2, then back-substitute. | correct | D: r1 8 |
| review-1 | items[8].explain.text | $R_2 - 3R_1 = (0, -1, 2 \mid 4)$ and $R_3 + 2R_1 = (0, 1, 0 \mid 2)$. Then $R_3 + R_2 =... | correct | D: r1 8 |
| homework-1 | items[0].prose | Eliminate $$\mathbf{A} = \begin{pmatrix} 1 & 1 & 2 \\ 2 & 3 & 3 \\ -1 & 1 & 1 \end{pmat... | correct | D: h1 0 |
| homework-1 | items[0].widget.rows[0][1] | key 1: $R_2 - 2R_1 = (0, 1, -1)$, so $u_{22} = 1$. | correct | K: h1 0 |
| homework-1 | items[0].widget.rows[1][1] | key -1: $R_2 - 2R_1 = (0, 1, -1)$, so $u_{23} = -1$. | correct | K: h1 0 |
| homework-1 | items[0].widget.rows[2][1] | key 5: Row 3 after column 1 is $(0, 2, 3)$. Then $\ell_{32} = 2$ and $3 - 2(-1) = 5$. | correct | K: h1 0 |
| homework-1 | items[0].feedback.correct | $u_{22} = 1$, $u_{23} = -1$, $u_{33} = 5$. | correct | D: h1 0 |
| homework-1 | items[0].feedback.generic | Not quite right. Clear column 1 with row 1, then column 2 with the new row 2. | correct | D: h1 0 |
| homework-1 | items[0].explain.text | $\ell_{21} = 2$ gives row 2 $(0, 1, -1)$; $\ell_{31} = -1$ gives row 3 $(0, 2, 3)$. The... | correct | D: h1 0 |
| homework-1 | items[1].prose | Solve $2x - y + 3z = -1$, $\;4y + z = 0.5$, $\;-2z = 3$. | correct | D: h1 1 |
| homework-1 | items[1].widget.rows[0][1] | key 2: Row 1: $2x - 0.5 + 3(-1.5) = -1$, so $2x = 4$. | correct | K: h1 1 |
| homework-1 | items[1].widget.rows[1][1] | key 0.5: Row 2: $4y - 1.5 = 0.5$, so $4y = 2$. | correct | K: h1 1 |
| homework-1 | items[1].widget.rows[2][1] | key -1.5: Row 3: $-2z = 3$, so $z = -1.5$. | correct | K: h1 1 |
| homework-1 | items[1].feedback.correct | $z = -1.5$, $y = 0.5$, $x = 2$. | correct | D: h1 1 |
| homework-1 | items[1].feedback.generic | Not quite right. Bottom row first; keep the signs. | correct | D: h1 1 |
| homework-1 | items[1].explain.text | $z = 3 / (-2) = -1.5$. Then $4y = 0.5 + 1.5 = 2$, so $y = 0.5$. Then $2x = -1 + 0.5 + 4... | correct | D: h1 1 |
| homework-1 | items[2].prose | Factor $$\mathbf{A} = \begin{pmatrix} 2 & 1 & 0 \\ 6 & 4 & 1 \\ -4 & 1 & 5 \end{pmatrix... | correct | D: h1 2 |
| homework-1 | items[2].widget.rows[0][1] | key 3: $\ell_{21} = 6/2 = 3$. | correct | K: h1 2 |
| homework-1 | items[2].widget.rows[1][1] | key -2: $\ell_{31} = -4/2 = -2$, sign kept. | correct | K: h1 2 |
| homework-1 | items[2].widget.rows[2][1] | key 3: After column 1, row 2 is $(0, 1, 1)$ and row 3 is $(0, 3, 5)$. So $\ell_{32} = 3... | correct | K: h1 2 |
| homework-1 | items[2].widget.rows[3][1] | key 2: $R_3 - 3R_2 = (0, 0, 5 - 3) = (0, 0, 2)$. | correct | K: h1 2 |
| homework-1 | items[2].feedback.correct | $\ell_{21} = 3$, $\ell_{31} = -2$, $\ell_{32} = 3$, $u_{33} = 2$. | correct | D: h1 2 |
| homework-1 | items[2].feedback.generic | Not quite right. Each multiplier is the current entry over the current pivot. | correct | D: h1 2 |
| homework-1 | items[2].explain.text | Column 1: $\ell_{21} = 3$ and $\ell_{31} = -2$ leave rows $(0, 1, 1)$ and $(0, 3, 5)$. ... | correct | D: h1 2 |
| homework-1 | items[3].prose | With the same factors, $$\mathbf{L} = \begin{pmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ -2 & 3 ... | correct | D: h1 3 |
| homework-1 | items[3].widget.rows[0][1] | key 3.5: $2x_1 + x_2 = 4$ with $x_2 = -3$, so $2x_1 = 7$. | correct | K: h1 3 |
| homework-1 | items[3].widget.rows[1][1] | key -3: $c_2 = 13 - 12 = 1$, and $x_2 + x_3 = 1$. | correct | K: h1 3 |
| homework-1 | items[3].widget.rows[2][1] | key 4: $c_3 = 3 + 8 - 3 = 8$, and $2x_3 = 8$. | correct | K: h1 3 |
| homework-1 | items[3].feedback.correct | $\mathbf{c} = (4, 1, 8)$ and $\mathbf{x} = (3.5, -3, 4)$. | correct | D: h1 3 |
| homework-1 | items[3].feedback.generic | Not quite right. Solve $\mathbf{L}\mathbf{c} = \mathbf{b}$ first, then $\mathbf{U}\math... | correct | D: h1 3 |
| homework-1 | items[3].explain.text | Forward: $c_1 = 4$, $c_2 = 13 - 12 = 1$, $c_3 = 3 + 8 - 3 = 8$. Back: $x_3 = 4$, $x_2 =... | correct | D: h1 3 |
| homework-1 | items[4].prose | $$\mathbf{A} = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 2 & 1 \\ 2 & 7 & 9 \end{pmatrix}$$ need... | correct | D: h1 4 |
| homework-1 | items[4].widget.rows[0][1] | key 0: After the swap, row 2 is $(0, 1, 2)$: already clear, so $\ell_{21} = 0$. | correct | K: h1 4 |
| homework-1 | items[4].widget.rows[1][1] | key 2: Row 3 is $(2, 7, 9)$ and the pivot is 1, so $\ell_{31} = 2$. | correct | K: h1 4 |
| homework-1 | items[4].widget.rows[2][1] | key 3: After column 1, row 3 is $(0, 3, 7)$; the pivot is 1, so $\ell_{32} = 3$. | correct | K: h1 4 |
| homework-1 | items[4].widget.rows[3][1] | key 1: $(0, 3, 7) - 3(0, 1, 2) = (0, 0, 1)$. | correct | K: h1 4 |
| homework-1 | items[4].feedback.correct | $\ell_{21} = 0$, $\ell_{31} = 2$, $\ell_{32} = 3$, $u_{33} = 1$. | correct | D: h1 4 |
| homework-1 | items[4].feedback.generic | Not quite right. Swap first, then eliminate $\mathbf{P}\mathbf{A}$ as usual. | correct | D: h1 4 |
| homework-1 | items[4].explain.text | $\mathbf{P}\mathbf{A}$ has rows $(1, 2, 1)$, $(0, 1, 2)$, $(2, 7, 9)$. Then $\ell_{21} ... | correct | D: h1 4 |
| homework-1 | items[5].prose | A computer keeps 3 significant figures. Solve $0.0001x + y = 1$, $\;x + 2y = 4$ twice: ... | correct | D: h1 5 |
| homework-1 | items[5].widget.rows[0][1] | key 0: No swap: $\ell_{21} = 10000$, so $-9998y = -9996$ rounds to $-10000y = -10000$, ... | correct | K: h1 5 |
| homework-1 | items[5].widget.rows[1][1] | key 2: Swap: $\ell_{21} = 0.0001$, so $0.9998y = 0.9996$ rounds to $y = 1.00$. Then $x ... | correct | K: h1 5 |
| homework-1 | items[5].feedback.correct | No swap gives $x = 0$; swapping gives $x = 2.00$. | correct | D: h1 5 |
| homework-1 | items[5].feedback.generic | Not quite right. Round every result to 3 significant figures as you go. | correct | D: h1 5 |
| homework-1 | items[5].explain.text | Without the swap, a multiplier of 10,000 swamps the small digits, and $x$ comes out 0. ... | imprecise | Finding 9: "pivot on the largest entry" |
| homework-1 | items[6].prose | A desk hedges delta, gamma and vega with shares and two 3-month calls. Per contract, ca... | correct | D: h1 6 |
| homework-1 | items[6].widget.rows[0][1] | key 3500: Vega minus 5 times gamma gives $0 = V - 3500$. Only $V = 3500$ makes that true. | correct | K: h1 6 |
| homework-1 | items[6].widget.rows[1][1] | key 100: Gamma: $4n_A + 3(100) = 700$, so $4n_A = 400$. | correct | K: h1 6 |
| homework-1 | items[6].widget.rows[2][1] | key -6750: Delta: $s + 50(100) + 30(100) = 1250$, so $s = 1250 - 8000$. | correct | K: h1 6 |
| homework-1 | items[6].feedback.correct | $V = 3500$, then 100 of A and $-6{,}750$ shares. | correct | D: h1 6 |
| homework-1 | items[6].feedback.generic | Not quite right. Eliminate vega with gamma, then read off what the last row needs. | correct | D: h1 6 |
| homework-1 | items[6].explain.text | Each call's vega is 5 times its gamma, so the vega row minus 5 times the gamma row read... | correct | D: h1 6 |
| homework-1 | items[7].prose | Why are the entries of $\mathbf{L}$ the multipliers? Write $\mathbf{a}_i$ and $\mathbf{... | correct | D: h1 7 |
| homework-1 | items[7].widget.lines[0] | Row 1 never changes, so $\mathbf{u}_1 = \mathbf{a}_1$. | correct | D: h1 7 |
| homework-1 | items[7].widget.lines[1] | Clearing column 1 subtracts $\ell_{31}$ copies of row 1, turning row 3 into $\mathbf{a}... | correct | D: h1 7 |
| homework-1 | items[7].widget.lines[2] | Clearing column 2 subtracts $\ell_{32}$ copies of the final row 2, $\mathbf{u}_2$: $\ma... | correct | D: h1 7 |
| homework-1 | items[7].widget.lines[3] | Move the subtracted rows across: $\mathbf{a}_3 = \ell_{31}\mathbf{u}_1 + \ell_{32}\math... | correct | D: h1 7 |
| homework-1 | items[7].widget.lines[4] | That is row $(\ell_{31}, \ell_{32}, 1)$ times $\mathbf{U}$, the definition of a row of ... | correct | D: h1 7 |
| homework-1 | items[7].widget.answer | order o1 o2 o3 o4 o5 | correct | K: h1 7 |
| homework-1 | items[7].feedback.correct | Track row 3 through both steps, then rearrange. | correct | D: h1 7 |
| homework-1 | items[7].feedback.generic | Not quite right. Follow the elimination steps in the order they happen. | correct | D: h1 7 |
| homework-1 | items[7].explain.text | Row 3 loses $\ell_{31}\mathbf{u}_1$, then $\ell_{32}\mathbf{u}_2$, and what remains is ... | correct | D: h1 7 |
| homework-1 | items[8].prose | Count the work to clear column 1 of an $n$ by $n$ matrix, ignoring the right side. Each... | correct | D: h1 8 |
| homework-1 | items[8].widget.answer | key n(n-1) | correct | K: h1 8 |
| homework-1 | items[8].widget.wrong[nodiv] | slip (n-1)^2: You counted the multiplications but not the division for each multiplier.... | correct | S: h1 8 |
| homework-1 | items[8].widget.wrong[square] | slip n^2: You counted $n$ rows. The pivot row itself is not changed, so only $n - 1$ ro... | correct | S: h1 8 |
| homework-1 | items[8].feedback.correct | $(n - 1)(1 + n - 1) = n(n - 1)$. | correct | D: h1 8 |
| homework-1 | items[8].feedback.generic | Not quite right. Multiply the number of rows by the work per row. | correct | D: h1 8 |
| homework-1 | items[8].explain.text | $n - 1$ rows, each costing $n$ operations, give $n(n - 1)$. The next column is the same... | correct | D: h1 8 |
| homework-1 | items[9].prompt | Let $$\mathbf{A} = \begin{pmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{pmatrix}.... | correct | D: h1 9 |
| homework-1 | items[9].model[0] | **Step 1: column 1.** The pivot is 2. $\ell_{21} = 4/2 = 2$, so $R_2 - 2R_1 = (0, -8, -... | correct | D: h1 9 |
| homework-1 | items[9].model[1] | **Step 2: column 2.** The pivot is $-8$. $\ell_{32} = 8/(-8) = -1$, so $R_3 + R_2 = (0,... | correct | D: h1 9 |
| homework-1 | items[9].model[2] | **Step 3: the factors.** $$\begin{aligned} \mathbf{U} &= \begin{pmatrix} 2 & 1 & 1 \\ 0... | correct | D: h1 9 |
| homework-1 | items[9].model[3] | **Step 4: check.** Row 3 of $\mathbf{L}\mathbf{U}$ is $-1(2, 1, 1) - 1(0, -8, -2) + 1(0... | correct | D: h1 9 |
| homework-1 | items[9].model[4] | **Step 5: first right side.** $\mathbf{L}\mathbf{c} = (5, -2, 9)$ top down: $c_1 = 5$, ... | correct | D: h1 9 |
| homework-1 | items[9].model[5] | **Step 6: second right side.** Reuse $\mathbf{L}$ and $\mathbf{U}$. For $(1, 4, -4)$: $... | correct | D: h1 9 |
| homework-1 | items[9].model[6] | **Step 7: cost.** Elimination costs about $n^3/3$ multiplications and depends only on $... | correct | D: h1 9 |
| homework-1 | items[9].model[7] | **Step 8: a zero pivot.** If a zero appeared in a pivot place, we would look below it. ... | correct | D: h1 9 |
| homework-1 | items[9].rubric[0] | Finds $\ell_{21} = 2$, $\ell_{31} = -1$ and $\ell_{32} = -1$, showing each row operation. | correct | D: h1 9 |
| homework-1 | items[9].rubric[1] | States $\mathbf{U}$ with rows $(2, 1, 1)$, $(0, -8, -2)$, $(0, 0, 1)$. | correct | D: h1 9 |
| homework-1 | items[9].rubric[2] | States $\mathbf{L}$ as unit lower triangular with the multipliers, signs as computed. | correct | D: h1 9 |
| homework-1 | items[9].rubric[3] | Checks at least one full row of $\mathbf{L}\mathbf{U}$ against $\mathbf{A}$. | correct | D: h1 9 |
| homework-1 | items[9].rubric[4] | Solves $\mathbf{L}\mathbf{c} = \mathbf{b}$ then $\mathbf{U}\mathbf{x} = \mathbf{c}$ for... | correct | D: h1 9 |
| homework-1 | items[9].rubric[5] | Reuses the factors for the second right side, reaching $(1, 0, -1)$. | correct | D: h1 9 |
| homework-1 | items[9].rubric[6] | Explains the cost: about $n^3/3$ once for the factors, about $n^2$ per right side. | correct | D: h1 9 |
| homework-1 | items[9].rubric[7] | Explains a zero pivot: swap with a non-zero entry below ($\mathbf{P}\mathbf{A} = \mathb... | correct | D: h1 9 |
| problems-1 | items[0].prose | A florist prices roses, tulips and lilies by the stem. Write $x$, $y$ and $z$ for the t... | correct | D: p1 0 |
| problems-1 | items[0].parts[0].widget.answer | key (0, 4, 3, 17) | correct | K: p1 0.0 |
| problems-1 | items[0].parts[0].widget.wrong[upside-down] | slip (-3, 1, -3, -11.5): You took 2 copies of row 1, from $2/1$. The multiplier is $a_{... | correct | S: p1 0.0 |
| problems-1 | items[0].parts[0].widget.wrong[added] | slip (2, 6, 7, 36): You added half of row 1. Subtract it, so that the 1 in column 1 bec... | correct | S: p1 0.0 |
| problems-1 | items[0].parts[0].feedback.correct | $\ell_{31} = 1/2$, so $R_3 - \tfrac{1}{2}R_1 = (1, 5, 5, 26.5) - (1, 1, 2, 9.5) = (0, 4... | correct | D: p1 0.0 |
| problems-1 | items[0].parts[0].feedback.generic | Not quite. The multiplier is the entry to clear divided by the pivot. | correct | D: p1 0.0 |
| problems-1 | items[0].parts[0].explain.text | The multiplier is $\ell_{31} = a_{31}/a_{11} = 1/2$. Half of row 1 is $(1, 1, 2, 9.5)$.... | correct | D: p1 0.0 |
| problems-1 | items[0].parts[1].widget.answer | key 3 | correct | K: p1 0.1 |
| problems-1 | items[0].parts[1].widget.wrong[cost-kept] | slip 17: You cleared the left side but kept the old cost, 17. The cost column changes t... | correct | S: p1 0.1 |
| problems-1 | items[0].parts[1].feedback.correct | $\ell_{32} = 4/2 = 2$ and $R_3 - 2R_2 = (0, 0, 1 \mid 3)$, so $z = 3$: a lily costs £3. | correct | D: p1 0.1 |
| problems-1 | items[0].parts[1].feedback.generic | Not quite. Subtract 2 copies of row 2 from row 3, the cost included. | correct | D: p1 0.1 |
| problems-1 | items[0].parts[1].explain.text | The multiplier is $\ell_{32} = 4/2 = 2$. Row 3 becomes $(0, 0, 1 \mid 17 - 14)$, which ... | correct | D: p1 0.1 |
| problems-1 | items[0].parts[2].widget.answer | key 2 | correct | K: p1 0.2 |
| problems-1 | items[0].parts[2].widget.wrong[no-subtract] | slip 3.5: You divided 7 by 2 and left out $z$. Take $z = 3$ off first: $2y = 4$. | correct | S: p1 0.2 |
| problems-1 | items[0].parts[2].widget.wrong[added] | slip 5: You added $z$ instead of subtracting it. $2y + 3 = 7$ gives $2y = 4$. | correct | S: p1 0.2 |
| problems-1 | items[0].parts[2].feedback.correct | $2y = 7 - 3 = 4$, so $y = 2$: a tulip costs £2. | correct | D: p1 0.2 |
| problems-1 | items[0].parts[2].feedback.generic | Not quite. Move the known $z$ to the right, then divide by the pivot. | correct | D: p1 0.2 |
| problems-1 | items[0].parts[2].explain.text | Back substitution puts the known $z = 3$ into row 2. Then $2y = 7 - 3 = 4$ and $y = 2$. | correct | D: p1 0.2 |
| problems-1 | items[0].parts[3].widget.answer | key 1.5 | correct | K: p1 0.3 |
| problems-1 | items[0].parts[3].widget.wrong[coefficients] | slip 7: You subtracted $y$ and $z$ without their counts. Take off $2 \times 2$ and $4 \... | correct | S: p1 0.3 |
| problems-1 | items[0].parts[3].widget.wrong[no-divide] | slip 3: That is $2x = 3$. Divide by the pivot 2 to get $x$. | correct | S: p1 0.3 |
| problems-1 | items[0].parts[3].feedback.correct | $2x = 19 - 4 - 12 = 3$, so $x = 1.5$: a rose costs £1.50. | correct | D: p1 0.3 |
| problems-1 | items[0].parts[3].feedback.generic | Not quite. Multiply each known price by its count, subtract, then divide by the pivot. | correct | D: p1 0.3 |
| problems-1 | items[0].parts[3].explain.text | Row 1 needs $2y = 4$ and $4z = 12$ taken off. That leaves $2x = 3$, so $x = 1.5$. | correct | D: p1 0.3 |
| problems-1 | items[0].parts[4].widget.answer | key 18 | correct | K: p1 0.4 |
| problems-1 | items[0].parts[4].widget.wrong[carried] | slip 40: That uses $x = 7$, the slip in part 4. With $x = 1.5$ the roses cost £6. | correct | S: p1 0.4 |
| problems-1 | items[0].parts[4].widget.wrong[counts-swapped] | slip 21: You gave the 4 to the lilies and the 2 to the roses. The bouquet has 4 roses a... | correct | S: p1 0.4 |
| problems-1 | items[0].parts[4].feedback.correct | $4 \times 1.5 + 3 \times 2 + 2 \times 3 = 6 + 6 + 6 = 18$, so £18. | correct | D: p1 0.4 |
| problems-1 | items[0].parts[4].feedback.generic | Not quite. Multiply each count by its price and add. | correct | D: p1 0.4 |
| problems-1 | items[0].parts[4].explain.text | The bouquet costs $4x + 3y + 2z$. With the prices found that is $6 + 6 + 6 = 18$ pounds. | correct | D: p1 0.4 |
| problems-1 | items[1].prose | A food plant runs three production lines for $x_1$, $x_2$ and $x_3$ hours a day. Column... | correct | D: p1 1 |
| problems-1 | items[1].parts[0].widget.answer | key \begin{pmatrix}1&0&0\\3&1&0\\0.5&2&1\end{pmatrix} | correct | K: p1 1.0 |
| problems-1 | items[1].parts[0].widget.wrong[signs] | slip \begin{pmatrix}1&0&0\\-3&1&0\\-0.5&-2&1\end{pmatrix}: You wrote the multipliers wi... | correct | S: p1 1.0 |
| problems-1 | items[1].parts[0].widget.wrong[transposed] | slip \begin{pmatrix}1&3&0.5\\0&1&2\\0&0&1\end{pmatrix}: You put the multipliers above t... | correct | S: p1 1.0 |
| problems-1 | items[1].parts[0].widget.wrong[stale] | slip \begin{pmatrix}1&0&0\\3&1&0\\0.5&3&1\end{pmatrix}: You used the 3 of the original ... | correct | S: p1 1.0 |
| problems-1 | items[1].parts[0].feedback.correct | $\ell_{21} = 6/2 = 3$ and $\ell_{31} = 1/2$. The new rows are $(0, 1, 3)$ and $(0, 2, 8... | correct | D: p1 1.0 |
| problems-1 | items[1].parts[0].feedback.generic | Not quite. Each multiplier is the entry to clear over its pivot, using the rows as they... | correct | D: p1 1.0 |
| problems-1 | items[1].parts[0].explain.text | Column 1 uses $\ell_{21} = 3$ and $\ell_{31} = 1/2$, which leave row 3 as $(0, 2, 8)$. ... | correct | D: p1 1.0 |
| problems-1 | items[1].parts[1].widget.answer | key (12, 5, 2) | correct | K: p1 1.1 |
| problems-1 | items[1].parts[1].widget.wrong[signs] | slip (12, 77, 178): That uses $\mathbf{L}$ with minus signs, so you added $36$ instead ... | correct | S: p1 1.1 |
| problems-1 | items[1].parts[1].widget.wrong[stale] | slip (12, 5, -3): That uses $\ell_{32} = 3$. With $\ell_{32} = 2$, $c_3 = 18 - 6 - 10 =... | correct | S: p1 1.1 |
| problems-1 | items[1].parts[1].feedback.correct | From the top: $c_1 = 12$, $c_2 = 41 - 3 \times 12 = 5$, $c_3 = 18 - 0.5 \times 12 - 2 \... | correct | D: p1 1.1 |
| problems-1 | items[1].parts[1].feedback.generic | Not quite. $\mathbf{L}$ is lower triangular, so solve from the top down. | correct | D: p1 1.1 |
| problems-1 | items[1].parts[1].explain.text | Row 1 gives $c_1 = 12$. Row 2 gives $c_2 = 41 - 36 = 5$. Row 3 gives $c_3 = 18 - 6 - 10... | correct | D: p1 1.1 |
| problems-1 | items[1].parts[2].widget.answer | key (3, 2, 1) | correct | K: p1 1.2 |
| problems-1 | items[1].parts[2].widget.wrong[b-not-c] | slip (-17, 14, 9): You solved $\mathbf{U}\mathbf{x} = \mathbf{b}$. The right side for $... | correct | S: p1 1.2 |
| problems-1 | items[1].parts[2].widget.wrong[no-divide] | slip (10, -1, 2): You did not divide by the pivots 2. Row 3 is $2x_3 = 2$, so $x_3 = 1$. | correct | S: p1 1.2 |
| problems-1 | items[1].parts[2].feedback.correct | From the bottom: $x_3 = 2/2 = 1$, $x_2 = 5 - 3 = 2$, $x_1 = (12 - 4 - 2)/2 = 3$. | correct | D: p1 1.2 |
| problems-1 | items[1].parts[2].feedback.generic | Not quite. Back-substitute from the bottom row, dividing by each pivot. | correct | D: p1 1.2 |
| problems-1 | items[1].parts[2].explain.text | Row 3 gives $2x_3 = 2$, so $x_3 = 1$. Then $x_2 = 5 - 3 = 2$ and $2x_1 = 12 - 4 - 2$, s... | correct | D: p1 1.2 |
| problems-1 | items[1].parts[3].widget.answer | key (4, 4, 3) | correct | K: p1 1.3 |
| problems-1 | items[1].parts[3].widget.wrong[extra-only] | slip (1, 2, 2): Those are the hours for the extra alone. Tuesday also makes Monday's or... | correct | S: p1 1.3 |
| problems-1 | items[1].parts[3].widget.wrong[added-c] | slip (13, 10, 5): You added $\mathbf{c} = (10, 8, 4)$, the halfway vector. Finish with ... | correct | S: p1 1.3 |
| problems-1 | items[1].parts[3].feedback.correct | The extra needs $\mathbf{c} = (10, 8, 4)$ and then $(1, 2, 2)$ hours. Added to $(3, 2, ... | correct | D: p1 1.3 |
| problems-1 | items[1].parts[3].feedback.generic | Not quite. Solve for the extra hours with $\mathbf{L}$ and $\mathbf{U}$, then add Monda... | correct | D: p1 1.3 |
| problems-1 | items[1].parts[3].explain.text | Two triangular solves give the extra: $\mathbf{c} = (10, 8, 4)$, then $(1, 2, 2)$ hours... | correct | D: p1 1.3 |
| problems-1 | items[2].prose | A courier times three delivery rounds to find the minutes each drop takes. A small parc... | correct | D: p1 2 |
| problems-1 | items[2].parts[0].widget.answer | key \begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix} | correct | K: p1 2.0 |
| problems-1 | items[2].parts[0].widget.wrong[swap-1-3] | slip \begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}: Row 3 also starts with 0, so that... | correct | S: p1 2.0 |
| problems-1 | items[2].parts[0].feedback.correct | Only row 2 has a non-zero first entry, so swap rows 1 and 2: $\mathbf{P}$ is the identi... | correct | D: p1 2.0 |
| problems-1 | items[2].parts[0].feedback.generic | Not quite. Swap up a row with a non-zero entry in column 1. | correct | D: p1 2.0 |
| problems-1 | items[2].parts[0].explain.text | Rows 1 and 3 both start with 0, so the swap brings up row 2. $\mathbf{P}$ is $\mathbf{I... | correct | D: p1 2.0 |
| problems-1 | items[2].parts[1].widget.answer | key \begin{pmatrix}1&0&0\\0&1&0\\0&2&1\end{pmatrix} | correct | K: p1 2.1 |
| problems-1 | items[2].parts[1].widget.wrong[signs] | slip \begin{pmatrix}1&0&0\\0&1&0\\0&-2&1\end{pmatrix}: You copied the minus of $R_3 - 2... | correct | S: p1 2.1 |
| problems-1 | items[2].parts[1].widget.wrong[transposed] | slip \begin{pmatrix}1&0&0\\0&1&2\\0&0&1\end{pmatrix}: You put $\ell_{32}$ above the dia... | correct | S: p1 2.1 |
| problems-1 | items[2].parts[1].feedback.correct | After the swap column 1 is clear, so $\ell_{21} = \ell_{31} = 0$. Then $\ell_{32} = 6/3... | correct | D: p1 2.1 |
| problems-1 | items[2].parts[1].feedback.generic | Not quite. Record each multiplier below the diagonal, with its own sign. | correct | D: p1 2.1 |
| problems-1 | items[2].parts[1].explain.text | $\mathbf{PA}$ has rows $(4, 1, 1)$, $(0, 3, 2)$, $(0, 6, 7)$, so only $\ell_{32} = 6/3 ... | correct | D: p1 2.1 |
| problems-1 | items[2].parts[2].widget.answer | key (15, 18, 9) | correct | K: p1 2.2 |
| problems-1 | items[2].parts[2].widget.wrong[unswapped] | slip (18, 15, 15): You used $\mathbf{b}$ unswapped. The rows were swapped, so their tim... | correct | S: p1 2.2 |
| problems-1 | items[2].parts[2].widget.wrong[signs] | slip (15, 18, 81): You added $2 \times 18$. Row 3 of $\mathbf{L}$ reads $2c_2 + c_3 = 4... | correct | S: p1 2.2 |
| problems-1 | items[2].parts[2].feedback.correct | $\mathbf{P}\mathbf{b} = (15, 18, 45)$. Then $c_1 = 15$, $c_2 = 18$ and $c_3 = 45 - 2 \t... | correct | D: p1 2.2 |
| problems-1 | items[2].parts[2].feedback.generic | Not quite. Swap the entries of $\mathbf{b}$ as $\mathbf{P}$ swaps the rows, then solve ... | correct | D: p1 2.2 |
| problems-1 | items[2].parts[2].explain.text | $\mathbf{P}$ swaps the first two times: $\mathbf{P}\mathbf{b} = (15, 18, 45)$. Top down... | correct | D: p1 2.2 |
| problems-1 | items[2].parts[3].widget.answer | key (2, 4, 3) | correct | K: p1 2.3 |
| problems-1 | items[2].parts[3].widget.wrong[no-divide] | slip (6, 0, 9): You did not divide by the pivots. Row 3 is $3z = 9$, so $z = 3$. | correct | S: p1 2.3 |
| problems-1 | items[2].parts[3].widget.wrong[reversed] | slip (3, 4, 2): Those are right but in reverse order. Give $(x, y, z)$: small, large, t... | correct | S: p1 2.3 |
| problems-1 | items[2].parts[3].feedback.correct | $z = 9/3 = 3$, $y = (18 - 6)/3 = 4$ and $x = (15 - 4 - 3)/4 = 2$. | correct | D: p1 2.3 |
| problems-1 | items[2].parts[3].feedback.generic | Not quite. Start from the bottom row and divide by each pivot. | correct | D: p1 2.3 |
| problems-1 | items[2].parts[3].explain.text | Row 3 gives $3z = 9$, so $z = 3$. Row 2 gives $3y = 18 - 6 = 12$, so $y = 4$. Row 1 giv... | correct | D: p1 2.3 |
| problems-1 | items[2].parts[4].widget.answer | key 30 | correct | K: p1 2.4 |
| problems-1 | items[2].parts[4].widget.wrong[reversed] | slip 31: That uses $(3, 4, 2)$, the reversed order. Small parcels take $x = 2$ minutes. | correct | S: p1 2.4 |
| problems-1 | items[2].parts[4].feedback.correct | $5 \times 2 + 2 \times 4 + 4 \times 3 = 10 + 8 + 12 = 30$ minutes. | correct | D: p1 2.4 |
| problems-1 | items[2].parts[4].feedback.generic | Not quite. Multiply each count by its minutes per drop and add. | correct | D: p1 2.4 |
| problems-1 | items[2].parts[4].explain.text | The round takes $5x + 2y + 4z$ minutes. That is $10 + 8 + 12 = 30$. | correct | D: p1 2.4 |
| problems-1 | items[3].prose | A coffee roaster wants the price per kilo of three green beans, $x$, $y$ and $z$ in pou... | correct | D: p1 3 |
| problems-1 | items[3].parts[0].widget.answer | key (0, k-2, 3) | correct | K: p1 3.0 |
| problems-1 | items[3].parts[0].widget.wrong[added] | slip (8, k+2, 15): You added two copies of row 1. Subtract them, so the 4 becomes 0. | correct | S: p1 3.0 |
| problems-1 | items[3].parts[0].widget.wrong[triple] | slip (-2, k-3, 0): You used 3 copies of row 1, the multiplier for row 2. Row 3 needs $\... | correct | S: p1 3.0 |
| problems-1 | items[3].parts[0].feedback.correct | $\ell_{31} = 4/2 = 2$, so $R_3 - 2R_1 = (4, k, 9) - (4, 2, 6) = (0, k - 2, 3)$. | correct | D: p1 3.0 |
| problems-1 | items[3].parts[0].feedback.generic | Not quite. Divide the entry to clear by the pivot, then subtract that many copies of ro... | correct | D: p1 3.0 |
| problems-1 | items[3].parts[0].explain.text | The multiplier is $\ell_{31} = 4/2 = 2$. Two copies of row 1 are $(4, 2, 6)$, which lea... | correct | D: p1 3.0 |
| problems-1 | items[3].parts[1].widget.answer | key 2 | correct | K: p1 3.1 |
| problems-1 | items[3].parts[1].widget.wrong[k-zero] | slip 0: At $k = 0$ the entry is $k - 2 = -2$, which is a fine pivot after a swap. The t... | correct | S: p1 3.1 |
| problems-1 | items[3].parts[1].widget.wrong[triple] | slip 3: That comes from $k - 3$, the row with 3 copies taken off. Row 3 is $(0, k - 2, ... | correct | S: p1 3.1 |
| problems-1 | items[3].parts[1].feedback.correct | Row 2 has 0 in column 2, so a swap needs $k - 2 \neq 0$. At $k = 2$ both rows have 0 th... | correct | D: p1 3.1 |
| problems-1 | items[3].parts[1].feedback.generic | Not quite. Row 2 is no help, so everything rests on the entry $k - 2$. | correct | D: p1 3.1 |
| problems-1 | items[3].parts[1].explain.text | The pivot place of column 2 holds 0, and only row 3 can be swapped up. That works unles... | correct | D: p1 3.1 |
| problems-1 | items[3].parts[2].widget.options[c-only] | correct option: Bean C costs £5 a kilo, but many prices for A and B fit. | correct | K: p1 3.2 |
| problems-1 | items[3].parts[2].widget.options[contradict] | wrong option: No prices fit, because the three costs contradict each other. / why: Row ... | correct | D: p1 3.2 |
| problems-1 | items[3].parts[2].widget.options[swap] | wrong option: One set of prices, found by swapping rows 2 and 3. / why: Both rows have ... | correct | D: p1 3.2 |
| problems-1 | items[3].parts[2].widget.options[fifteen] | wrong option: Bean C costs £15 a kilo, but many prices for A and B fit. / why: Row 3 re... | correct | D: p1 3.2 |
| problems-1 | items[3].parts[2].feedback.correct | Rows 2 and 3 become $(0, 0, 1 \mid 5)$ and $(0, 0, 3 \mid 15)$. So $z = 5$, and row 1 o... | correct | D: p1 3.2 |
| problems-1 | items[3].parts[2].feedback.generic | Not quite. Work out what rows 2 and 3 say once the costs are included. | correct | D: p1 3.2 |
| problems-1 | items[3].parts[2].explain.text | Costs carried through give $110 - 105 = 5$ and $85 - 70 = 15$, so row 3 is 3 times row ... | correct | D: p1 3.2 |
| problems-1 | items[3].parts[3].widget.answer | key 8 | correct | K: p1 3.3 |
| problems-1 | items[3].parts[3].widget.wrong[no-z] | slip 15.5: You divided 31 by 2 and left out $3z$. Take off $3 \times 5 = 15$ first. | correct | S: p1 3.3 |
| problems-1 | items[3].parts[3].widget.wrong[cost-kept] | slip 43: You used the cost 101 before clearing column 1. The step $R_3 - 2R_1$ changes ... | correct | S: p1 3.3 |
| problems-1 | items[3].parts[3].feedback.correct | Row 3 after column 1 is $(0, 2, 3 \mid 101 - 70) = (0, 2, 3 \mid 31)$. So $2y = 31 - 15... | correct | D: p1 3.3 |
| problems-1 | items[3].parts[3].feedback.generic | Not quite. After the swap, the new row 2 holds $y$ and $z$; put $z = 5$ into it. | correct | D: p1 3.3 |
| problems-1 | items[3].parts[3].explain.text | With $k = 4$ row 3 becomes $(0, 2, 3 \mid 31)$ and moves up to row 2. Putting in $z = 5... | correct | D: p1 3.3 |
| problems-1 | items[3].parts[4].widget.answer | key (6, 8, 5) | correct | K: p1 3.4 |
| problems-1 | items[3].parts[4].widget.wrong[carried] | slip (2.25, 15.5, 5): That carries $y = 15.5$ from the slip in part 4. With $y = 8$, $2... | correct | S: p1 3.4 |
| problems-1 | items[3].parts[4].widget.wrong[no-divide] | slip (12, 8, 5): That is $2x = 12$. Divide by the pivot 2: $x = 6$. | correct | S: p1 3.4 |
| problems-1 | items[3].parts[4].feedback.correct | $2x = 35 - 8 - 15 = 12$, so $x = 6$ and the prices are $(6, 8, 5)$. | correct | D: p1 3.4 |
| problems-1 | items[3].parts[4].feedback.generic | Not quite. Put $y$ and $z$ into row 1 and divide by its pivot. | correct | D: p1 3.4 |
| problems-1 | items[3].parts[4].explain.text | Row 1 gives $2x = 35 - 8 - 15 = 12$, so $x = 6$. Bean A costs £6, B £8 and C £5 a kilo. | correct | D: p1 3.4 |
| fluency-l2-back-substitution | families[0].widget.answer | key template ({x0}, {y0}, {z0}); let {"r1": "a*x0 + b*y0 + c*z0", "r2": "e*y0 + f*z0", ... | correct | K: fluency l2 family 0 |
| fluency-l2-back-substitution | families[0].wrong[pivot-not-divided] | slip template ({ax}, {y0}, {z0}): You found ${a:c}x = {ax}$ and stopped. Divide by the ... | correct | S: fluency l2 family 0 |
| fluency-l2-back-substitution | families[0].wrong[found-order] | slip template ({z0}, {y0}, {x0}): You listed the values in the order you found them. Th... | correct | S: fluency l2 family 0 |
| fluency-l2-back-substitution | families[0].wrong[sign-not-changed] | slip template ({xs:frac}, {ys:frac}, {z0}): In row 2, moving ${fz}$ across the equals s... | correct | S: fluency l2 family 0 |
| fluency-l2-back-substitution | families[0].solution[0] | Row 3: ${g:c}z = {r3}$, so $z = {z0}$. | correct | D: fluency l2 family 0 |
| fluency-l2-back-substitution | families[0].solution[1] | Row 2: ${e:c}y{fz:+} = {r2}$, so $y = {y0}$. | correct | D: fluency l2 family 0 |
| fluency-l2-back-substitution | families[0].solution[2] | Row 1: ${a:c}x{known:+} = {r1}$, so $x = {x0}$. The solution is $({x0}, {y0}, {z0})$. | correct | D: fluency l2 family 0 |
| fluency-l2-back-substitution | families[1].widget.answer | key template ({x0}, {y0}, {z0}); let {"r1": "a*x0", "r2": "b*x0 + e*y0", "r3": "c*x0 + ... | correct | K: fluency l2 family 1 |
| fluency-l2-back-substitution | families[1].wrong[pivot-not-divided] | slip template ({x0}, {y0}, {gz}): You found ${g:c}z = {gz}$ and stopped. Divide by the ... | correct | S: fluency l2 family 1 |
| fluency-l2-back-substitution | families[1].wrong[sign-not-changed] | slip template ({x0}, {ys:frac}, {zs:frac}): In row 2, moving ${bx}$ across the equals s... | correct | S: fluency l2 family 1 |
| fluency-l2-back-substitution | families[1].solution[0] | Row 1 has one unknown: ${a:c}x = {r1}$, so $x = {x0}$. | correct | D: fluency l2 family 1 |
| fluency-l2-back-substitution | families[1].solution[1] | Row 2: ${bx}{e:+c}y = {r2}$, so $y = {y0}$. | correct | D: fluency l2 family 1 |
| fluency-l2-back-substitution | families[1].solution[2] | Row 3: ${known}{g:+c}z = {r3}$, so $z = {z0}$. The solution is $({x0}, {y0}, {z0})$. | correct | D: fluency l2 family 1 |
| review-2 | items[0].prose | $\mathbf{A}$ has columns $(2, 1)$ and $(4, 2)$. | correct | D: r2 0 |
| review-2 | items[0].widget.options[right] | correct option: $(6, 3)$ | correct | K: r2 0 |
| review-2 | items[0].widget.options[flip] | wrong option: $(3, 6)$ / why: You read the ratio upside down. Each column has first ent... | correct | D: r2 0 |
| review-2 | items[0].widget.options[row] | wrong option: $(2, 4)$ / why: That is the first row of $\mathbf{A}$. Rows are not what ... | correct | D: r2 0 |
| review-2 | items[0].widget.options[ones] | wrong option: $(1, 1)$ / why: Both columns lie on the line $x = 2y$, and $(1, 1)$ is of... | correct | D: r2 0 |
| review-2 | items[0].feedback.correct | $(6, 3) = 3(2, 1)$. | correct | D: r2 0 |
| review-2 | items[0].feedback.generic | Not quite right. $C(\mathbf{A})$ is the line through $(2, 1)$. | correct | D: r2 0 |
| review-2 | items[0].explain.text | $(4, 2) = 2(2, 1)$, so $C(\mathbf{A})$ is the line of multiples of $(2, 1)$. Only $(6, ... | correct | D: r2 0 |
| review-2 | items[1].prose | Elimination gives $\mathbf{U} = \begin{pmatrix}1&0&2\\0&1&-1\end{pmatrix}$. Column 3 ha... | correct | D: r2 1 |
| review-2 | items[1].widget.rows[0][1] | key -2: Row 1: $x_1 + 2 = 0$, so $x_1 = -2$. | correct | K: r2 1 |
| review-2 | items[1].widget.rows[0][2] | key 1: Row 2: $x_2 - 1 = 0$, so $x_2 = +1$. | correct | K: r2 1 |
| review-2 | items[1].feedback.correct | $\mathbf{s} = (-2, 1, 1)$. | correct | D: r2 1 |
| review-2 | items[1].feedback.generic | Not quite right. Row 1 is $x_1 + 2x_3 = 0$ and row 2 is $x_2 - x_3 = 0$. | correct | D: r2 1 |
| review-2 | items[1].explain.text | With $x_3 = 1$, row 1 gives $x_1 = -2$ and row 2 gives $x_2 = 1$. $N(\mathbf{A})$ is th... | correct | D: r2 1 |
| review-2 | items[2].prose | Three vectors in 3D: $(1, 1, 0)$, $(0, 1, 1)$ and $(1, 2, 1)$. | correct | D: r2 2 |
| review-2 | items[2].widget.options[right] | correct option: No: the third is the sum of the first two | correct | K: r2 2 |
| review-2 | items[2].widget.options[pairwise] | wrong option: Yes: no two of them are parallel / why: Pairs are not enough. $(1, 1, 0) ... | correct | D: r2 2 |
| review-2 | items[2].widget.options[three] | wrong option: Yes: three vectors in 3D are always independent / why: Three vectors in 3... | correct | D: r2 2 |
| review-2 | items[2].feedback.correct | $(1, 1, 0) + (0, 1, 1) = (1, 2, 1)$. | correct | D: r2 2 |
| review-2 | items[2].feedback.generic | Not quite right. Look for a combination of all three that gives zero. | correct | D: r2 2 |
| review-2 | items[2].explain.text | $(1, 1, 0) + (0, 1, 1) = (1, 2, 1)$, so weights $(1, 1, -1)$ give $\mathbf{0}$. Elimina... | correct | D: r2 2 |
| review-2 | items[3].prose | $\mathbf{A} = \begin{pmatrix}1&3\\2&6\\-1&-3\end{pmatrix}$. | correct | D: r2 3 |
| review-2 | items[3].widget.answer | key 1; accept line: 1: every row is a multiple of $(1, 3)$. | correct | K: r2 3 |
| review-2 | items[3].widget.wrong[cols] | slip 2: You used the number of columns. Column 2 is $3 \times$ column 1, so only one is... | correct | S: r2 3 |
| review-2 | items[3].widget.wrong[rows] | slip 3: You counted non-zero rows before eliminating. Rows 2 and 3 are multiples of row 1. | correct | S: r2 3 |
| review-2 | items[3].feedback.correct | One pivot. | correct | D: r2 3 |
| review-2 | items[3].feedback.generic | Not quite right. Eliminate, then count pivots. | correct | D: r2 3 |
| review-2 | items[3].explain.text | $R_2 - 2R_1$ and $R_3 + R_1$ clear rows 2 and 3. One pivot is left, so the rank is 1. | correct | D: r2 3 |
| review-2 | items[4].prose | A $3 \times 3$ matrix has rank 3. | correct | D: r2 4 |
| review-2 | items[4].widget.options[right] | correct option: Exactly one, for every $\mathbf{b}$ | correct | K: r2 4 |
| review-2 | items[4].widget.options[some] | wrong option: Exactly one for some $\mathbf{b}$, none for others / why: Three pivots in... | correct | D: r2 4 |
| review-2 | items[4].widget.options[many] | wrong option: Infinitely many / why: Every column has a pivot, so no variable is free a... | correct | D: r2 4 |
| review-2 | items[4].feedback.correct | Every $\mathbf{b}$ is reachable, and nothing is free. | correct | D: r2 4 |
| review-2 | items[4].feedback.generic | Not quite right. Compare the rank with the rows, then with the columns. | correct | D: r2 4 |
| review-2 | items[4].explain.text | Rank 3 equals the number of rows, so every $\mathbf{b}$ is in $C(\mathbf{A})$. Rank 3 a... | correct | D: r2 4 |
| review-2 | items[5].prose | A $3 \times 5$ matrix has a nullspace of dimension 2. | correct | D: r2 5 |
| review-2 | items[5].widget.answer | key 3; accept line: 3: $5 - 2$. | correct | K: r2 5 |
| review-2 | items[5].widget.wrong[rows] | slip 1: You subtracted from the 3 rows. The count that splits into pivots and free vari... | correct | S: r2 5 |
| review-2 | items[5].widget.wrong[same] | slip 2: Rank and nullity need not match. They add up to the number of columns. | correct | S: r2 5 |
| review-2 | items[5].feedback.correct | $r = n - \dim N(\mathbf{A}) = 5 - 2 = 3$. | correct | D: r2 5 |
| review-2 | items[5].feedback.generic | Not quite right. Use $r + \dim N(\mathbf{A}) = n$, where $n$ counts columns. | correct | D: r2 5 |
| review-2 | items[5].explain.text | Five columns split into pivot columns and free ones. Two are free, so three hold pivots... | correct | D: r2 5 |
| review-2 | items[6].prose | The vectors $(1, 2, 3)$, $(0, 1, 1)$ and $(1, 3, k)$. | correct | D: r2 6 |
| review-2 | items[6].widget.answer | key 4; accept line: 4: then $(1, 3, 4) = (1, 2, 3) + (0, 1, 1)$. | correct | K: r2 6 |
| review-2 | items[6].widget.wrong[copy] | slip 3: With $k = 3$ elimination still leaves $k - 4 = -1$ in row 3, a third pivot. | correct | S: r2 6 |
| review-2 | items[6].feedback.correct | $(1, 2, 3) + (0, 1, 1) = (1, 3, 4)$. | correct | D: r2 6 |
| review-2 | items[6].feedback.generic | Not quite right. Eliminate with $k$ in place and make row 3 vanish. | correct | D: r2 6 |
| review-2 | items[6].explain.text | The first two entries of $(1, 3, k)$ match $(1, 2, 3) + (0, 1, 1)$. So it is a combinat... | correct | D: r2 6 |
| review-2 | items[7].prose | A desk trades three instruments exposed to three risk factors. Each column of $\mathbf{... | correct | D: r2 7 |
| review-2 | items[7].widget.answer | key 2; accept line: 2: the rank of $\mathbf{S}$. | correct | K: r2 7 |
| review-2 | items[7].widget.wrong[count] | slip 3: You counted instruments or factors. Row 3 is row 1 plus row 2, so elimination c... | correct | S: r2 7 |
| review-2 | items[7].widget.wrong[one] | slip 1: No column is a multiple of another, so the rank is more than 1. | correct | S: r2 7 |
| review-2 | items[7].feedback.correct | Rank 2: row 3 is row 1 + row 2. | correct | D: r2 7 |
| review-2 | items[7].feedback.generic | Not quite right. Eliminate $\mathbf{S}$ and count its pivots. | correct | D: r2 7 |
| review-2 | items[7].explain.text | Row 3 equals row 1 plus row 2, so elimination leaves two pivots: rank 2. Column 3 is $2... | correct | D: r2 7 |
| review-2 | items[8].prose | Futures and swaps have these exposures per contract, in £k per 1% move. A book has expo... | correct | D: r2 8 |
| review-2 | items[8].widget.answer | key -1; accept line: $-1$: FX must be $0.2 \times (-20) + 0.2 \times 15$. | correct | K: r2 8 |
| review-2 | items[8].widget.wrong[sign] | slip 1: That is the FX of the hedge itself. The book’s FX is its negative. | correct | S: r2 8 |
| review-2 | items[8].widget.wrong[future-only] | slip -4: You used the futures’ FX alone. The swaps carry FX too. | correct | S: r2 8 |
| review-2 | items[8].feedback.correct | $c = -4 + 3 = -1$. | correct | D: r2 8 |
| review-2 | items[8].feedback.generic | Not quite right. Find the contracts that cancel equity and rates, then read off their FX. | correct | D: r2 8 |
| review-2 | items[8].explain.text | To cancel the book, the hedge needs $(20, -15, -c)$: $a = 2$ futures and $b = -3$ swaps... | correct | D: r2 8 |
| review-2 | items[9].prose | Stocks A, B and C have market betas 1.2, 0.6 and 1.5. You buy £10,000 of A and £20,000 ... | correct | D: r2 9 |
| review-2 | items[9].widget.answer | key -16000; accept line: $-16000$: $12000 + 12000 + 1.5c = 0$. | correct | K: r2 9 |
| review-2 | items[9].widget.wrong[sign] | slip 16000: Buying C adds beta. You need to remove beta, so sell. | correct | S: r2 9 |
| review-2 | items[9].widget.wrong[pounds] | slip -30000: You matched pounds, not beta. Beta-weight each trade. | correct | S: r2 9 |
| review-2 | items[9].widget.wrong[no-divide] | slip -24000: That is the beta to remove. Each £1 of C carries 1.5 of beta, so divide by... | correct | S: r2 9 |
| review-2 | items[9].feedback.correct | Sell £16,000 of C. | correct | D: r2 9 |
| review-2 | items[9].feedback.generic | Not quite right. Solve $1.2(10000) + 0.6(20000) + 1.5c = 0$. | correct | D: r2 9 |
| review-2 | items[9].explain.text | The trade is in the nullspace of $\mathbf{E} = (1.2,\ 0.6,\ 1.5)$ when $12000 + 12000 +... | correct | D: r2 9 |
| homework-2 | items[0].prose | $\mathbf{A} = \begin{pmatrix}1&0\\0&1\\2&-1\end{pmatrix}$ and $\mathbf{b} = (3, 1, c)$. | correct | D: h2 0 |
| homework-2 | items[0].widget.answer | key 5; accept line: 5: $x_1 = 3$, $x_2 = 1$, so $c = 6 - 1$. | correct | K: h2 0 |
| homework-2 | items[0].widget.wrong[sign] | slip 7: Row 3 is $2x_1 - x_2$, so the $x_2$ term is subtracted. | correct | S: h2 0 |
| homework-2 | items[0].widget.wrong[sum] | slip 4: You added the first two entries. Row 3 is $2x_1 - x_2$, not $x_1 + x_2$. | correct | S: h2 0 |
| homework-2 | items[0].feedback.correct | $c = 2(3) - 1 = 5$. | correct | D: h2 0 |
| homework-2 | items[0].feedback.generic | Not quite right. Rows 1 and 2 fix the weights. Row 3 then fixes $c$. | correct | D: h2 0 |
| homework-2 | items[0].explain.text | Rows 1 and 2 give $x_1 = 3$ and $x_2 = 1$. Row 3 forces $c = 2(3) - 1 = 5$. $C(\mathbf{... | correct | D: h2 0 |
| homework-2 | items[1].prose | $\mathbf{A} = \begin{pmatrix}1&2&0\\2&4&1\\3&6&1\end{pmatrix}$. Eliminate. Column 2 tur... | correct | D: h2 1 |
| homework-2 | items[1].widget.rows[0][1] | key -2: Row 1 reads $x_1 + 2x_2 = 0$, so $x_1 = -2$. | correct | K: h2 1 |
| homework-2 | items[1].widget.rows[0][3] | key 0: Row 2 after elimination is $(0, 0, 1)$, so $x_3 = 0$. | correct | K: h2 1 |
| homework-2 | items[1].feedback.correct | $\mathbf{s} = (-2, 1, 0)$. | correct | D: h2 1 |
| homework-2 | items[1].feedback.generic | Not quite right. After elimination, row 2 is $(0, 0, 1)$ and row 1 is $(1, 2, 0)$. | correct | D: h2 1 |
| homework-2 | items[1].explain.text | $R_2 - 2R_1 = (0, 0, 1)$, $R_3 - 3R_1 = (0, 0, 1)$, and $R_3 - R_2$ vanishes. Row 2 giv... | correct | D: h2 1 |
| homework-2 | items[2].prose | Prove: if the columns of $\mathbf{A}$ are independent, then $\mathbf{A}\mathbf{x} = \ma... | correct | D: h2 2 |
| homework-2 | items[2].widget.lines[0] | Suppose $\mathbf{A}\mathbf{x} = \mathbf{b}$ and $\mathbf{A}\mathbf{y} = \mathbf{b}$, tw... | correct | D: h2 2 |
| homework-2 | items[2].widget.lines[1] | $\mathbf{A}\mathbf{x} - \mathbf{A}\mathbf{y} = \mathbf{0}$, since both equal $\mathbf{b}$ | correct | D: h2 2 |
| homework-2 | items[2].widget.lines[2] | $\mathbf{A}(\mathbf{x} - \mathbf{y}) = \mathbf{0}$, since matrix multiplication distrib... | correct | D: h2 2 |
| homework-2 | items[2].widget.lines[3] | $(x_1 - y_1)\mathbf{a}_1 + \cdots + (x_n - y_n)\mathbf{a}_n = \mathbf{0}$, since $\math... | correct | D: h2 2 |
| homework-2 | items[2].widget.lines[4] | Every $x_i - y_i = 0$, so $\mathbf{x} = \mathbf{y}$, since the columns are independent | correct | D: h2 2 |
| homework-2 | items[2].widget.answer | order p1 p2 p3 p4 p5 | correct | K: h2 2 |
| homework-2 | items[2].feedback.byKey.p4 | Write the difference as a combination of columns only after factoring out $\mathbf{A}$. | correct | D: h2 2 |
| homework-2 | items[2].feedback.byKey.p5 | Independence is used last, on the combination of columns. | correct | D: h2 2 |
| homework-2 | items[2].feedback.correct | Two solutions differ by a nullspace vector, and independence makes it zero. | correct | D: h2 2 |
| homework-2 | items[2].feedback.generic | Not quite right. Start from two solutions and subtract. | correct | D: h2 2 |
| homework-2 | items[2].explain.text | Two solutions differ by $\mathbf{x} - \mathbf{y}$, which $\mathbf{A}$ sends to $\mathbf... | correct | D: h2 2 |
| homework-2 | items[3].prose | $\mathbf{A} = \begin{pmatrix}1&2&3\\2&5&7\\1&3&k\end{pmatrix}$. | correct | D: h2 3 |
| homework-2 | items[3].widget.answer | key 4; accept line: 4: row 3 ends as $(0, 0, k - 4)$. | correct | K: h2 3 |
| homework-2 | items[3].widget.wrong[stopped] | slip 3: You stopped after $R_3 - R_1 = (0, 1, k - 3)$. Row 3 still needs $R_3 - R_2$, w... | correct | S: h2 3 |
| homework-2 | items[3].widget.wrong[sum] | slip 10: You assumed row 3 = row 1 + row 2. In fact row 3 = row 2 $-$ row 1, which need... | correct | S: h2 3 |
| homework-2 | items[3].feedback.correct | At $k = 4$ row 3 vanishes, leaving two pivots. | correct | D: h2 3 |
| homework-2 | items[3].feedback.generic | Not quite right. Eliminate fully, keeping $k$ as a symbol. | correct | D: h2 3 |
| homework-2 | items[3].explain.text | $R_2 - 2R_1 = (0, 1, 1)$ and $R_3 - R_1 = (0, 1, k - 3)$. Then $R_3 - R_2 = (0, 0, k - ... | correct | D: h2 3 |
| homework-2 | items[4].prose | Take $k = 4$, so $\mathbf{A} = \begin{pmatrix}1&2&3\\2&5&7\\1&3&4\end{pmatrix}$, and $\... | correct | D: h2 4 |
| homework-2 | items[4].widget.answer | key 2; accept line: 2: row 3 of $\mathbf{A}$ is row 2 $-$ row 1, so $t = 3 - 1$. | correct | K: h2 4 |
| homework-2 | items[4].widget.wrong[sum] | slip 4: You assumed row 3 = row 1 + row 2. Here row 3 = row 2 $-$ row 1, so $t = 3 - 1$. | correct | S: h2 4 |
| homework-2 | items[4].widget.wrong[stopped] | slip 1: You stopped after $R_3 - R_1$. Then $R_3 - R_2$ turns $t - 1$ into $t - 2$. | correct | S: h2 4 |
| homework-2 | items[4].feedback.correct | At $t = 2$ row 3 reads $0 = 0$. | correct | D: h2 4 |
| homework-2 | items[4].feedback.generic | Not quite right. Apply the same row steps to $\mathbf{b}$, and make row 3 read $0 = 0$. | correct | D: h2 4 |
| homework-2 | items[4].explain.text | The row steps send $\mathbf{b}$ to $(1, 1, t - 2)$, and row 3 of $\mathbf{U}$ is all ze... | correct | D: h2 4 |
| homework-2 | items[5].prose | Three instruments, three risk factors. Each column of $\mathbf{S}$ is one instrument’s ... | correct | D: h2 5 |
| homework-2 | items[5].widget.answer | key 5; accept line: 5: row 3 = $2 \times$ row 1 + row 2, so $c = 2(2) + 1$. | correct | K: h2 5 |
| homework-2 | items[5].widget.wrong[sum] | slip 3: You assumed row 3 = row 1 + row 2: $(3, 3, 3)$, not $(4, 5, 3)$. Eliminate to f... | correct | S: h2 5 |
| homework-2 | items[5].widget.wrong[stopped] | slip 8: You stopped after $R_3 - 4R_1$, which leaves $c - 8$. Then $R_3 - R_2$ adds 3. | correct | S: h2 5 |
| homework-2 | items[5].feedback.correct | $c = 2 \times 2 + 1 = 5$. | correct | D: h2 5 |
| homework-2 | items[5].feedback.generic | Not quite right. Eliminate $[\mathbf{S} \mid \mathbf{e}]$ and make the last row read $0... | correct | D: h2 5 |
| homework-2 | items[5].explain.text | $R_2 - 2R_1$ gives $(0, -3, 3 \mid -3)$ and $R_3 - 4R_1$ gives $(0, -3, 3 \mid c - 8)$.... | correct | D: h2 5 |
| homework-2 | items[6].prose | A $3 \times 3$ matrix $\mathbf{A}$ has a non-zero vector in its nullspace. | correct | D: h2 6 |
| homework-2 | items[6].widget.options[right] | correct option: $\mathbf{A}\mathbf{x} = \mathbf{b}$ has either no solution or infinitel... | correct | K: h2 6 |
| homework-2 | items[6].widget.options[none] | wrong option: $\mathbf{A}\mathbf{x} = \mathbf{b}$ never has a solution / why: $\mathbf{... | correct | D: h2 6 |
| homework-2 | items[6].widget.options[zero-matrix] | wrong option: $\mathbf{A}$ is the zero matrix / why: Non-zero matrices can have non-zer... | correct | D: h2 6 |
| homework-2 | items[6].widget.options[rank] | wrong option: $\mathbf{A}$ has rank 3 / why: A non-zero nullspace means a free variable... | correct | D: h2 6 |
| homework-2 | items[6].feedback.correct | A solution, if any, can be shifted along the nullspace. | correct | D: h2 6 |
| homework-2 | items[6].feedback.generic | Not quite right. Add a nullspace vector to any solution and see what happens. | correct | D: h2 6 |
| homework-2 | items[6].explain.text | If $\mathbf{x}_p$ solves it, so does $\mathbf{x}_p + c\mathbf{s}$ for every $c$. If $\m... | correct | D: h2 6 |
| homework-2 | items[7].prompt | Let $\mathbf{A} = \begin{pmatrix}1&2&1\\2&4&3\\3&6&4\end{pmatrix}$. (1) Reduce $\mathbf... | correct | D: h2 7 |
| homework-2 | items[7].model[0] | **1. Elimination and rank.** | correct | D: h2 7 |
| homework-2 | items[7].model[1] | $$\begin{aligned} R_2 - 2R_1 &: (2, 4, 3) - (2, 4, 2) = (0, 0, 1) \\ R_3 - 3R_1 &: (3, ... | correct | D: h2 7 |
| homework-2 | items[7].model[2] | So $\mathbf{U} = \begin{pmatrix}1&2&1\\0&0&1\\0&0&0\end{pmatrix}$. The pivots sit in co... | correct | D: h2 7 |
| homework-2 | items[7].model[3] | **2. Column space.** The pivot columns of $\mathbf{A}$, $(1, 2, 3)$ and $(1, 3, 4)$, ar... | correct | D: h2 7 |
| homework-2 | items[7].model[4] | **3. Nullspace.** Column 2 has no pivot, so $x_2$ is free. Row 2 of $\mathbf{U}$ gives ... | correct | D: h2 7 |
| homework-2 | items[7].model[5] | **4. Rank plus nullity.** $r + \dim N(\mathbf{A}) = 2 + 1 = 3$, the number of columns, ... | correct | D: h2 7 |
| homework-2 | items[7].model[6] | **5(a). $\mathbf{b} = (2, 5, 7)$.** Here $2 + 5 = 7$, so $\mathbf{b}$ is in $C(\mathbf{... | correct | D: h2 7 |
| homework-2 | items[7].model[7] | **5(b). $\mathbf{b} = (1, 2, 4)$.** Now $1 + 2 = 3 \neq 4$. The row steps turn $\mathbf... | correct | D: h2 7 |
| homework-2 | items[7].model[8] | **6. As a hedging matrix.** Read the columns as three instruments and the rows as three... | correct | D: h2 7 |
| homework-2 | items[7].rubric[0] | Eliminates correctly to $\mathbf{U}$, with the row steps shown, and states rank 2 from ... | correct | D: h2 7 |
| homework-2 | items[7].rubric[1] | Gives a basis of $C(\mathbf{A})$: the pivot columns $(1, 2, 3)$ and $(1, 3, 4)$ of $\ma... | correct | D: h2 7 |
| homework-2 | items[7].rubric[2] | Describes $C(\mathbf{A})$ as the plane $b_3 = b_1 + b_2$, with a reason. | correct | D: h2 7 |
| homework-2 | items[7].rubric[3] | Finds the special solution $(-2, 1, 0)$ from the free variable $x_2$, and states $N(\ma... | correct | D: h2 7 |
| homework-2 | items[7].rubric[4] | Checks $r + \dim N(\mathbf{A}) = 2 + 1 = 3$. | correct | D: h2 7 |
| homework-2 | items[7].rubric[5] | For $\mathbf{b} = (2, 5, 7)$: a particular solution and the complete solution $(1, 0, 1... | correct | D: h2 7 |
| homework-2 | items[7].rubric[6] | For $\mathbf{b} = (1, 2, 4)$: no solution, shown by $0 = 1$ or by $b_3 \neq b_1 + b_2$. | correct | D: h2 7 |
| homework-2 | items[7].rubric[7] | Interprets rank 2 for hedging: two independent risks, a redundant instrument, and some ... | correct | D: h2 7 |
| homework-2 | items[8].prose | Four candidate sets of vectors in 3D. | correct | D: h2 8 |
| homework-2 | items[8].widget.options[right] | correct option: $\{(1, 0, 0),\ (1, 1, 0),\ (1, 1, 1)\}$ | correct | K: h2 8 |
| homework-2 | items[8].widget.options[dependent] | wrong option: $\{(1, 2, 3),\ (4, 5, 6),\ (7, 8, 9)\}$ / why: No two are parallel, but $... | correct | D: h2 8 |
| homework-2 | items[8].widget.options[few] | wrong option: $\{(1, 0, 0),\ (0, 1, 0)\}$ / why: Two vectors span at most a plane. A ba... | correct | D: h2 8 |
| homework-2 | items[8].widget.options[many] | wrong option: $\{(1, 0, 0),\ (0, 1, 0),\ (0, 0, 1),\ (1, 1, 1)\}$ / why: These span 3D,... | correct | D: h2 8 |
| homework-2 | items[8].feedback.correct | Three vectors and three pivots. | correct | D: h2 8 |
| homework-2 | items[8].feedback.generic | Not quite right. A basis of 3D has exactly three independent vectors. | correct | D: h2 8 |
| homework-2 | items[8].explain.text | With these as columns, $\begin{pmatrix}1&1&1\\0&1&1\\0&0&1\end{pmatrix}$ is already tri... | correct | D: h2 8 |
| problems-2 | items[0].prose | A chemist balances the burning of ethanol: $$x_1\,\text{C}_2\text{H}_6\text{O} + x_2\,\... | correct | D: p2 0 |
| problems-2 | items[0].parts[0].widget.answer | key 3 | correct | K: p2 0.0 |
| problems-2 | items[0].parts[0].widget.wrong[columns] | slip 4: That is the number of columns. Column 4 has no pivot, so the rank is 3. | correct | S: p2 0.0 |
| problems-2 | items[0].parts[0].feedback.correct | $R_2 - 3R_1 = (0, 0, 3, -2)$ and $R_3 - \tfrac{1}{2}R_1 = (0, 2, -1.5, -1)$. After a sw... | correct | D: p2 0.0 |
| problems-2 | items[0].parts[0].feedback.generic | Not quite. Count the pivots that elimination finds. | correct | D: p2 0.0 |
| problems-2 | items[0].parts[0].explain.text | Column 1 clears to rows $(0, 0, 3, -2)$ and $(0, 2, -1.5, -1)$; swapping them gives piv... | correct | D: p2 0.0 |
| problems-2 | items[0].parts[1].widget.answer | key 1 | correct | K: p2 0.1 |
| problems-2 | items[0].parts[1].widget.wrong[rank] | slip 3: That is the rank. The nullspace dimension is the columns left over: $4 - 3$. | correct | S: p2 0.1 |
| problems-2 | items[0].parts[1].widget.wrong[full] | slip 0: Three pivots in three rows does not leave every column with one. Column 4 is free. | correct | S: p2 0.1 |
| problems-2 | items[0].parts[1].feedback.correct | $r + \dim N(\mathbf{A}) = n$ gives $3 + \dim N = 4$, so $\dim N(\mathbf{A}) = 1$. | correct | D: p2 0.1 |
| problems-2 | items[0].parts[1].feedback.generic | Not quite. Rank plus the nullspace dimension equals the number of columns. | correct | D: p2 0.1 |
| problems-2 | items[0].parts[1].explain.text | $\mathbf{A}$ has 4 columns and rank 3, so one column has no pivot. One free variable gi... | correct | D: p2 0.1 |
| problems-2 | items[0].parts[2].widget.answer | key (\frac{1}{3}, 1, \frac{2}{3}, 1) | correct | K: p2 0.2 |
| problems-2 | items[0].parts[2].widget.wrong[no-minus] | slip (-\frac{1}{3}, -1, \frac{2}{3}, 1): That solves the system with every product sign... | correct | S: p2 0.2 |
| problems-2 | items[0].parts[2].widget.wrong[scaled] | slip (1, 3, 2, 3): That balances, but it has $x_4 = 3$. The special solution sets $x_4 ... | correct | S: p2 0.2 |
| problems-2 | items[0].parts[2].feedback.correct | Row $(0, 0, 3, -2)$ gives $x_3 = 2/3$, row $(0, 2, -1.5, -1)$ gives $x_2 = 1$, and row ... | correct | D: p2 0.2 |
| problems-2 | items[0].parts[2].feedback.generic | Not quite. Put $x_4 = 1$ and back-substitute from the last pivot row. | correct | D: p2 0.2 |
| problems-2 | items[0].parts[2].explain.text | With $x_4 = 1$, the row $3x_3 - 2 = 0$ gives $x_3 = \tfrac{2}{3}$. Then $2x_2 = 1.5 \ti... | correct | D: p2 0.2 |
| problems-2 | items[0].parts[3].widget.answer | key (1, 3, 2, 3) | correct | K: p2 0.3 |
| problems-2 | items[0].parts[3].widget.wrong[not-whole] | slip (\frac{1}{3}, 1, \frac{2}{3}, 1): That is the special solution itself. Multiply by... | correct | S: p2 0.3 |
| problems-2 | items[0].parts[3].widget.wrong[double] | slip (2, 6, 4, 6): That balances, but halving it still gives whole numbers. The smalles... | correct | S: p2 0.3 |
| problems-2 | items[0].parts[3].feedback.correct | Times 3: $(1, 3, 2, 3)$. One ethanol burns in 3 oxygen to give 2 carbon dioxide and 3 w... | correct | D: p2 0.3 |
| problems-2 | items[0].parts[3].feedback.generic | Not quite. Multiply by the smallest number that clears every fraction. | correct | D: p2 0.3 |
| problems-2 | items[0].parts[3].explain.text | The nullspace is one line, so every balance is $c$ times the special solution. $c = 3$ ... | correct | D: p2 0.3 |
| problems-2 | items[1].prose | A 3D printer moves its head with three motors on tilted axes. One turn of each motor mo... | correct | D: p2 1 |
| problems-2 | items[1].parts[0].widget.answer | key -4 | correct | K: p2 1.0 |
| problems-2 | items[1].parts[0].widget.wrong[sign] | slip 4: At $k = 4$ the last pivot is $k + 4 = 8$. It vanishes at $k = -4$. | correct | S: p2 1.0 |
| problems-2 | items[1].parts[0].widget.wrong[zero] | slip 0: At $k = 0$ the last pivot is 4, so the vectors are independent. Solve $k + 4 = 0$. | correct | S: p2 1.0 |
| problems-2 | items[1].parts[0].feedback.correct | $R_3 - 2R_1 = (0, -2, k)$, then adding $2R_2$ gives $(0, 0, k + 4)$. No third pivot whe... | correct | D: p2 1.0 |
| problems-2 | items[1].parts[0].feedback.generic | Not quite. Eliminate to triangular form and find when the last pivot is 0. | correct | D: p2 1.0 |
| problems-2 | items[1].parts[0].explain.text | Clearing column 1 leaves $(0, -2, k)$ in row 3. Adding twice row 2, $(0, 1, 2)$, leaves... | correct | D: p2 1.0 |
| problems-2 | items[1].parts[1].widget.answer | key (-2, 2) | correct | K: p2 1.1 |
| problems-2 | items[1].parts[1].widget.wrong[sign] | slip (2, -2): That gives $2(1, 0, 2) - 2(1, 1, 0) = (0, -2, 4)$, which is $-\mathbf{m}_... | correct | S: p2 1.1 |
| problems-2 | items[1].parts[1].feedback.correct | $a + b = 0$, $b = 2$ and $2a = -4$, so $\mathbf{m}_3 = -2\mathbf{m}_1 + 2\mathbf{m}_2$. | correct | D: p2 1.1 |
| problems-2 | items[1].parts[1].feedback.generic | Not quite. Match the three entries of $(0, 2, -4)$ one at a time. | correct | D: p2 1.1 |
| problems-2 | items[1].parts[1].explain.text | Entry 2 gives $b = 2$, entry 3 gives $2a = -4$, and entry 1 checks: $a + b = 0$. So $(a... | correct | D: p2 1.1 |
| problems-2 | items[1].parts[2].widget.answer | key 8 | correct | K: p2 1.2 |
| problems-2 | items[1].parts[2].widget.wrong[half-step] | slip 12: That stops at $c - 12 = 0$, after clearing column 1 only. Adding $2R_2$ also a... | correct | S: p2 1.2 |
| problems-2 | items[1].parts[2].widget.wrong[sign] | slip -4: That is $-4$, the tilt $k$. Entry 3 of $4\mathbf{m}_1 + 2\mathbf{m}_2$ is $2 \... | correct | S: p2 1.2 |
| problems-2 | items[1].parts[2].feedback.correct | Reach it with $\mathbf{m}_1$ and $\mathbf{m}_2$: entry 2 needs 2 turns of $\mathbf{m}_2... | correct | D: p2 1.2 |
| problems-2 | items[1].parts[2].feedback.generic | Not quite. The reachable points are the combinations of $\mathbf{m}_1$ and $\mathbf{m}_2$. | correct | D: p2 1.2 |
| problems-2 | items[1].parts[2].explain.text | The column space is every $x_1\mathbf{m}_1 + x_2\mathbf{m}_2 = (x_1 + x_2, x_2, 2x_1)$.... | correct | D: p2 1.2 |
| problems-2 | items[1].parts[3].widget.answer | key (6, 0, 1) | correct | K: p2 1.3 |
| problems-2 | items[1].parts[3].widget.wrong[no-motor-3] | slip (4, 2, 0): Those turns reach the point, but motor 3 sits at 0. Add the nullspace v... | correct | S: p2 1.3 |
| problems-2 | items[1].parts[3].widget.wrong[sign] | slip (2, 4, 1): You added $(-2, 2, 1)$, which is not in the nullspace. $\mathbf{m}_3 = ... | correct | S: p2 1.3 |
| problems-2 | items[1].parts[3].feedback.correct | One turn of $\mathbf{m}_3$ equals $-2\mathbf{m}_1 + 2\mathbf{m}_2$, so take that off $(... | correct | D: p2 1.3 |
| problems-2 | items[1].parts[3].feedback.generic | Not quite. Start from $(4, 2, 0)$ and add a nullspace vector with $x_3 = 1$. | correct | D: p2 1.3 |
| problems-2 | items[1].parts[3].explain.text | Part 2 gives $2\mathbf{m}_1 - 2\mathbf{m}_2 + \mathbf{m}_3 = \mathbf{0}$, so $(2, -2, 1... | correct | D: p2 1.3 |
| problems-2 | items[2].prose | A desk trades March, June and September futures on one index, but only in three package... | correct | D: p2 2 |
| problems-2 | items[2].parts[0].widget.answer | key 2 | correct | K: p2 2.0 |
| problems-2 | items[2].parts[0].widget.wrong[columns] | slip 3: Three packages are not three directions. Row 3 becomes zero, so the rank is 2. | correct | S: p2 2.0 |
| problems-2 | items[2].parts[0].feedback.correct | $R_2 + R_1 = (0, 1, -1)$, then $R_3 + R_2 = (0, 0, 0)$. Two pivots: rank 2. | correct | D: p2 2.0 |
| problems-2 | items[2].parts[0].feedback.generic | Not quite. Count the pivots left after elimination. | correct | D: p2 2.0 |
| problems-2 | items[2].parts[0].explain.text | Adding row 1 to row 2 gives $(0, 1, -1)$, and adding that to row 3 gives a zero row. Tw... | correct | D: p2 2.0 |
| problems-2 | items[2].parts[1].widget.answer | key (-1, 1, 1) | correct | K: p2 2.1 |
| problems-2 | items[2].parts[1].widget.wrong[sign] | slip (1, -1, 1): Check it: $\mathbf{s}_1 - \mathbf{s}_2 + \mathbf{f} = (2, -4, 2)$, not... | correct | S: p2 2.1 |
| problems-2 | items[2].parts[1].feedback.correct | $x_2 - x_3 = 0$ gives $x_2 = 1$, and $x_1 + x_3 = 0$ gives $x_1 = -1$. So $\mathbf{f} =... | correct | D: p2 2.1 |
| problems-2 | items[2].parts[1].feedback.generic | Not quite. Back-substitute in rows $(1, 0, 1)$ and $(0, 1, -1)$ with $x_3 = 1$. | correct | D: p2 2.1 |
| problems-2 | items[2].parts[1].explain.text | Row 2 reads $x_2 - x_3 = 0$, so $x_2 = 1$. Row 1 reads $x_1 + x_3 = 0$, so the special ... | correct | D: p2 2.1 |
| problems-2 | items[2].parts[2].widget.answer | key -3 | correct | K: p2 2.2 |
| problems-2 | items[2].parts[2].widget.wrong[sign] | slip 3: At $c = 3$ the entries sum to $5 - 2 + 3 = 6$. Every package nets to 0, so $c =... | correct | S: p2 2.2 |
| problems-2 | items[2].parts[2].widget.wrong[stale-rhs] | slip 2: You added the old $-2$ to row 3. Row 2 had become $-2 + 5 = 3$, so $c + 3 = 0$. | correct | S: p2 2.2 |
| problems-2 | items[2].parts[2].feedback.correct | The same steps take $(5, -2, c)$ to $(5, 3, c + 3)$. The zero row needs $c + 3 = 0$, so... | correct | D: p2 2.2 |
| problems-2 | items[2].parts[2].feedback.generic | Not quite. Do the row steps of part 1 to the target too. | correct | D: p2 2.2 |
| problems-2 | items[2].parts[2].explain.text | Every package nets to zero contracts, so every reachable position has entries summing t... | correct | D: p2 2.2 |
| problems-2 | items[2].parts[3].widget.answer | key (5, 3, 0) | correct | K: p2 2.3 |
| problems-2 | items[2].parts[3].widget.wrong[sign] | slip (5, -3, 0): That gives June $-5 - 3 = -8$. You need $-x_1 + x_2 = -2$, so $x_2 = 3$. | correct | S: p2 2.3 |
| problems-2 | items[2].parts[3].feedback.correct | $x_3 = 0$, then $x_1 = 5$ from March and $-x_1 + x_2 = -2$ gives $x_2 = 3$. | correct | D: p2 2.3 |
| problems-2 | items[2].parts[3].feedback.generic | Not quite. Set $x_3 = 0$ and read March, then June. | correct | D: p2 2.3 |
| problems-2 | items[2].parts[3].explain.text | March needs $x_1 = 5$. June then needs $-5 + x_2 = -2$, so $x_2 = 3$, and September che... | correct | D: p2 2.3 |
| problems-2 | items[2].parts[4].widget.answer | key (3, 5, 2) | correct | K: p2 2.4 |
| problems-2 | items[2].parts[4].widget.wrong[sign] | slip (7, 1, 2): You added $2(1, -1, 1)$, which is not in the nullspace: it gives $(9, -... | correct | S: p2 2.4 |
| problems-2 | items[2].parts[4].widget.wrong[nullspace-only] | slip (-2, 2, 2): That trades to a zero position. Add it to $(5, 3, 0)$ to keep the target. | correct | S: p2 2.4 |
| problems-2 | items[2].parts[4].feedback.correct | $(5, 3, 0) + 2(-1, 1, 1) = (3, 5, 2)$: 3 of $\mathbf{s}_1$, 5 of $\mathbf{s}_2$ and 2 b... | correct | D: p2 2.4 |
| problems-2 | items[2].parts[4].feedback.generic | Not quite. Add a multiple of the special solution that brings $x_3$ to 2. | correct | D: p2 2.4 |
| problems-2 | items[2].parts[4].explain.text | Adding a nullspace vector leaves $\mathbf{S}\mathbf{x}$ unchanged. Twice $(-1, 1, 1)$ a... | correct | D: p2 2.4 |
| problems-2 | items[3].prose | A parking machine pays change from a hopper of 20p, 50p and £1 coins. With $x_1$, $x_2$... | correct | D: p2 3 |
| problems-2 | items[3].parts[0].widget.answer | key 2 | correct | K: p2 3.0 |
| problems-2 | items[3].parts[0].widget.wrong[columns] | slip 3: A $2 \times 3$ matrix has at most 2 pivots, one per row. Here it has both. | correct | S: p2 3.0 |
| problems-2 | items[3].parts[0].widget.wrong[one] | slip 1: The rows are not multiples of each other, so the rank is 2, not 1. | correct | S: p2 3.0 |
| problems-2 | items[3].parts[0].feedback.correct | $R_2 - \tfrac{1}{20}R_1 = (0, -1.5, -4)$ is not zero, so there are two pivots: rank 2. | correct | D: p2 3.0 |
| problems-2 | items[3].parts[0].feedback.generic | Not quite. Eliminate and count the pivots. | correct | D: p2 3.0 |
| problems-2 | items[3].parts[0].explain.text | Row 2 minus $\tfrac{1}{20}$ of row 1 leaves $(0, -1.5, -4)$, a second pivot. Two rows, ... | correct | D: p2 3.0 |
| problems-2 | items[3].parts[1].widget.answer | key (5, -8, 3) | correct | K: p2 3.1 |
| problems-2 | items[3].parts[1].widget.wrong[sign] | slip (-5, 8, 3): That changes the value by $-100 + 400 + 300 = 600$ pence. A swap keeps... | correct | S: p2 3.1 |
| problems-2 | items[3].parts[1].widget.wrong[special] | slip (\frac{5}{3}, -\frac{8}{3}, 1): That is the special solution with $x_3 = 1$. Multi... | correct | S: p2 3.1 |
| problems-2 | items[3].parts[1].feedback.correct | $x_1 + x_2 = -3$ and $20x_1 + 50x_2 = -300$ give $x_1 = 5$, $x_2 = -8$: 5 twenties and ... | correct | D: p2 3.1 |
| problems-2 | items[3].parts[1].feedback.generic | Not quite. Put $x_3 = 3$ into both rows and solve for $x_1$ and $x_2$. | correct | D: p2 3.1 |
| problems-2 | items[3].parts[1].explain.text | With $x_3 = 3$, the count row gives $x_1 + x_2 = -3$ and the value row $20x_1 + 50x_2 =... | correct | D: p2 3.1 |
| problems-2 | items[3].parts[2].widget.answer | key (6, 3, 1) | correct | K: p2 3.2 |
| problems-2 | items[3].parts[2].widget.wrong[swapped] | slip (3, 6, 1): That is 3 twenties and 6 fifties, worth $60 + 300 + 100 = 460$p. Swap t... | correct | S: p2 3.2 |
| problems-2 | items[3].parts[2].feedback.correct | $x_1 + x_2 = 9$ and $20x_1 + 50x_2 = 270$, so $30x_2 = 90$: $(6, 3, 1)$, worth $120 + 1... | correct | D: p2 3.2 |
| problems-2 | items[3].parts[2].feedback.generic | Not quite. Take the £1 off both totals, then solve for the twenties and fifties. | correct | D: p2 3.2 |
| problems-2 | items[3].parts[2].explain.text | Without the £1 coin, 9 coins must make 270p. Then $20 \times 9 = 180$ leaves 90p, and e... | correct | D: p2 3.2 |
| problems-2 | items[3].parts[3].widget.options[one] | correct option: One way: $(6, 3, 1)$ is the only one with whole counts of 0 or more. | correct | K: p2 3.3 |
| problems-2 | items[3].parts[3].widget.options[infinite] | wrong option: Infinitely many, because the nullspace is a whole line of solutions. / wh... | correct | D: p2 3.3 |
| problems-2 | items[3].parts[3].widget.options[two] | wrong option: Two ways: $(6, 3, 1)$ and $(11, -5, 4)$, one swap apart. / why: $(11, -5,... | correct | D: p2 3.3 |
| problems-2 | items[3].parts[3].widget.options[none] | wrong option: None, because £3.70 cannot be split into exactly 10 of these coins. / why... | correct | D: p2 3.3 |
| problems-2 | items[3].parts[3].feedback.correct | $(6, 3, 1) + t(5, -8, 3)$ needs $5t$ and $3t$ whole, so $t$ is whole. $t = 1$ makes $x_... | correct | D: p2 3.3 |
| problems-2 | items[3].parts[3].feedback.generic | Not quite. Ask which points of the solution line have whole counts of 0 or more. | correct | D: p2 3.3 |
| problems-2 | items[3].parts[3].explain.text | Whole counts force a whole multiple $t$ of the swap. $t \ge 1$ gives a negative number ... | correct | D: p2 3.3 |
| review-3 | items[0].prose | $\mathbf{A} = \begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}$ acts on a triangle of area 2. | correct | D: r3 0 |
| review-3 | items[0].widget.answer | key 20; accept line: 20 exactly: $10 \times 2$ | correct | K: r3 0 |
| review-3 | items[0].widget.wrong[plus] | slip 28: You added $bc$: $12 + 2 = 14$. The determinant is $12 - 2 = 10$. | correct | S: r3 0 |
| review-3 | items[0].widget.wrong[det] | slip 10: 10 is the area scale. Multiply it by the triangle's area, 2. | correct | S: r3 0 |
| review-3 | items[0].feedback.correct | $\det \mathbf{A} = 12 - 2 = 10$, and $10 \times 2 = 20$. | correct | D: r3 0 |
| review-3 | items[0].feedback.generic | Not quite right. Find $\det \mathbf{A}$, then multiply the area by it. | correct | D: r3 0 |
| review-3 | items[0].explain.text | $\det \mathbf{A} = 3 \times 4 - 1 \times 2 = 10$, so every area grows tenfold. The tria... | correct | D: r3 0 |
| review-3 | items[1].prose | $\mathbf{A} = \mathbf{B} = \mathbf{I}$, the $2 \times 2$ identity, so $\det \mathbf{A} ... | correct | D: r3 1 |
| review-3 | items[1].widget.options[added] | wrong option: $2$ / why: You added the determinants. $\mathbf{A} + \mathbf{B} = 2\mathb... | correct | D: r3 1 |
| review-3 | items[1].widget.options[right] | correct option: $4$ | correct | K: r3 1 |
| review-3 | items[1].widget.options[cubed] | wrong option: $8$ / why: You used $2^3$, the factor for a $3 \times 3$ matrix. A $2 \ti... | correct | D: r3 1 |
| review-3 | items[1].feedback.correct | $\det(2\mathbf{I}) = 2 \times 2 - 0 = 4$. | correct | D: r3 1 |
| review-3 | items[1].feedback.generic | Not quite right. Add the matrices first, then take the determinant. | correct | D: r3 1 |
| review-3 | items[1].explain.text | $\mathbf{A} + \mathbf{B} = 2\mathbf{I}$, whose determinant is $2 \times 2 - 0 \times 0 ... | correct | D: r3 1 |
| review-3 | items[2].prose | You expand a $3 \times 3$ determinant along row 2. | correct | D: r3 2 |
| review-3 | items[2].widget.options[right] | correct option: Minus | correct | K: r3 2 |
| review-3 | items[2].widget.options[plus] | wrong option: Plus / why: Row 2 starts with a minus: $-, +, -$. Position (2, 3) has $(-... | correct | D: r3 2 |
| review-3 | items[2].widget.options[entry] | wrong option: The sign of $a_{23}$ itself / why: The checkerboard sign depends only on ... | correct | D: r3 2 |
| review-3 | items[2].feedback.correct | $(-1)^{2+3} = -1$. | correct | D: r3 2 |
| review-3 | items[2].feedback.generic | Not quite right. Compute $(-1)^{i+j}$ with $i = 2$ and $j = 3$. | correct | D: r3 2 |
| review-3 | items[2].explain.text | $(-1)^{2+3} = -1$. Row 2 of the checkerboard reads $-, +, -$. | correct | D: r3 2 |
| review-3 | items[3].prose | $\mathbf{A} = \begin{pmatrix} 1 & 2 & 1 \\ 3 & 8 & 1 \\ 0 & 4 & 1 \end{pmatrix}$. | correct | D: r3 3 |
| review-3 | items[3].widget.answer | key 10; accept line: 10 exactly: pivots 1, 2 and 5 | correct | K: r3 3 |
| review-3 | items[3].widget.wrong[nosign] | slip 22: That is the cofactor sum with the middle sign dropped: $4 + 6 + 12$. It should... | correct | S: r3 3 |
| review-3 | items[3].widget.wrong[sum] | slip 8: You added the pivots. Multiply them. | correct | S: r3 3 |
| review-3 | items[3].feedback.correct | Pivots 1, 2 and 5, no swaps: 10. | correct | D: r3 3 |
| review-3 | items[3].feedback.generic | Not quite right. Eliminate below each pivot, then multiply the pivots. | correct | D: r3 3 |
| review-3 | items[3].explain.text | $R_2 - 3R_1$ gives $(0, 2, -2)$; then $R_3 - 2R_2$ gives $(0, 0, 5)$. The pivots are 1,... | correct | D: r3 3 |
| review-3 | items[4].prose | A $3 \times 3$ matrix $\mathbf{A}$ has $\det \mathbf{A} = -3$. Each operation below is ... | correct | D: r3 4 |
| review-3 | items[4].widget.rows[0][1] | key 3: A swap flips the sign: $-(-3) = 3$. | correct | K: r3 4 |
| review-3 | items[4].widget.rows[1][1] | key -3: Adding a multiple of a row changes nothing: still $-3$. | correct | K: r3 4 |
| review-3 | items[4].widget.rows[2][1] | key 6: Scaling a row by $-2$ multiplies by $-2$: $(-2)(-3) = 6$. | correct | K: r3 4 |
| review-3 | items[4].feedback.correct | Swap negates, adding changes nothing, scaling by $-2$ doubles and flips. | correct | D: r3 4 |
| review-3 | items[4].feedback.generic | Not quite right. Treat each operation separately, starting from $-3$. | correct | D: r3 4 |
| review-3 | items[4].explain.text | Swapping two rows gives $3$. Adding $5R_1$ to $R_3$ leaves $-3$. Multiplying $R_2$ by $... | correct | D: r3 4 |
| review-3 | items[5].prose | $\mathbf{A} = \begin{pmatrix} 2 & k \\ 3 & 6 \end{pmatrix}$. | correct | D: r3 5 |
| review-3 | items[5].widget.answer | key 4; accept line: 4 exactly: $12 - 3k = 0$ | correct | K: r3 5 |
| review-3 | items[5].widget.wrong[added] | slip -4: You added the products: $12 + 3k = 0$. The determinant subtracts: $12 - 3k$. | correct | S: r3 5 |
| review-3 | items[5].feedback.correct | $12 - 3k = 0$ at $k = 4$. | correct | D: r3 5 |
| review-3 | items[5].feedback.generic | Not quite right. Set $ad - bc = 12 - 3k$ to 0. | correct | D: r3 5 |
| review-3 | items[5].explain.text | $\det \mathbf{A} = 2 \times 6 - 3k = 12 - 3k$, which is 0 at $k = 4$. Then column 2, $(... | correct | D: r3 5 |
| review-3 | items[6].prose | $\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$. | correct | D: r3 6 |
| review-3 | items[6].widget.options[noinv] | correct option: $\mathbf{A}$ has no inverse | correct | K: r3 6 |
| review-3 | items[6].widget.options[line] | correct option: Every $\mathbf{A}\mathbf{x}$ lies on the line through $(1, 3)$ | correct | K: r3 6 |
| review-3 | items[6].widget.options[null] | correct option: $\mathbf{A}(2, -1) = \mathbf{0}$ | correct | K: r3 6 |
| review-3 | items[6].widget.options[unique] | wrong option: $\mathbf{A}\mathbf{x} = \mathbf{0}$ only when $\mathbf{x} = \mathbf{0}$ /... | correct | D: r3 6 |
| review-3 | items[6].widget.options[rank2] | wrong option: $\operatorname{rank} \mathbf{A} = 2$ / why: Column 2 is twice column 1, s... | correct | D: r3 6 |
| review-3 | items[6].feedback.correct | No inverse, a line of images, and $(2, -1)$ in the nullspace. | correct | D: r3 6 |
| review-3 | items[6].feedback.generic | Not quite right. Start from $\det \mathbf{A} = 6 - 6 = 0$ and test each statement. | correct | D: r3 6 |
| review-3 | items[6].explain.text | $\det \mathbf{A} = 6 - 6 = 0$, since column 2 is twice column 1. So $\mathbf{A}$ squash... | correct | D: r3 6 |
| review-3 | items[7].prose | The bond costs £96 and the stock £101. Asset X pays twice the stock minus one bond in e... | correct | D: r3 7 |
| review-3 | items[7].canvas.state.caption | Payoffs in £ in one year | correct | D: r3 7 |
| review-3 | items[7].widget.answer | key 106; accept line: £106: $2 \times 101 - 96$ | correct | K: r3 7 |
| review-3 | items[7].widget.wrong[added] | slip 298: You added the bond instead of subtracting it. The copy is short one bond. | correct | S: r3 7 |
| review-3 | items[7].widget.wrong[one-stock] | slip 101: The copy holds two stocks, not one. | correct | S: r3 7 |
| review-3 | items[7].feedback.correct | $2 \times 101 - 96 = \text{£}106$. | correct | D: r3 7 |
| review-3 | items[7].feedback.generic | Not quite right. Price the copy: two stocks bought and one bond sold. | correct | D: r3 7 |
| review-3 | items[7].explain.text | Two stocks minus one bond pays $140 - 100 = 40$, $200 - 100 = 100$ and $280 - 100 = 180... | correct | D: r3 7 |
| review-3 | items[8].prose | Asset X from the last question trades at £104, below its copy at £106. You buy one X an... | correct | D: r3 8 |
| review-3 | items[8].canvas.state.caption | Payoffs in £ in one year | correct | D: r3 8 |
| review-3 | items[8].widget.answer | key 2; accept line: £2: $106 - 104$ | correct | K: r3 8 |
| review-3 | items[8].widget.wrong[sign] | slip -2: You bought the dear side. Buy X for £104 and sell the copy for £106. | correct | S: r3 8 |
| review-3 | items[8].feedback.correct | Sell the copy for £106, buy X for £104: £2 today. | correct | D: r3 8 |
| review-3 | items[8].feedback.generic | Not quite right. Selling the copy means selling 2 stocks and buying 1 bond. | correct | D: r3 8 |
| review-3 | items[8].explain.text | Selling 2 stocks brings in £202 and buying 1 bond costs £96, a net £106. Buying X costs... | correct | D: r3 8 |
| review-3 | items[9].prose | $\det \mathbf{A} = 5$, and $\mathbf{B}$ is singular. Both are $2 \times 2$. | correct | D: r3 9 |
| review-3 | items[9].widget.options[right] | correct option: No: $\det(\mathbf{AB}) = 5 \times 0 = 0$ | correct | K: r3 9 |
| review-3 | items[9].widget.options[yes] | wrong option: Yes: $\mathbf{A}$ is invertible, so it can undo $\mathbf{B}$ / why: $\mat... | correct | D: r3 9 |
| review-3 | items[9].widget.options[depends] | wrong option: It depends on the entries of $\mathbf{B}$ / why: The product rule settles... | correct | D: r3 9 |
| review-3 | items[9].feedback.correct | $\det(\mathbf{AB}) = 0$, so no inverse. | correct | D: r3 9 |
| review-3 | items[9].feedback.generic | Not quite right. Use $\det(\mathbf{AB}) = \det \mathbf{A}\,\det \mathbf{B}$. | correct | D: r3 9 |
| review-3 | items[9].explain.text | $\det(\mathbf{AB}) = \det \mathbf{A}\,\det \mathbf{B} = 5 \times 0 = 0$. $\mathbf{B}$ s... | correct | D: r3 9 |
| homework-3 | items[0].prose | $\mathbf{A} = \begin{pmatrix} 2 & -1 & 3 \\ 1 & 0 & 2 \\ 4 & 1 & -1 \end{pmatrix}$. | correct | D: h3 0 |
| homework-3 | items[0].widget.answer | key -10; accept line: $-10$ exactly | correct | K: h3 0 |
| homework-3 | items[0].widget.wrong[nosign] | slip 8: You added the middle term. It is $-a_{12}M_{12} = -(-1)(-9) = -9$, not $+9$. | correct | S: h3 0 |
| homework-3 | items[0].widget.wrong[sign] | slip 10: The cofactor term −(−1)(−9) is −9, so the three terms are −4, −9 and +3. A pos... | correct | S: h3 0 |
| homework-3 | items[0].feedback.correct | $2(-2) - (-1)(-9) + 3(1) = -10$. | correct | D: h3 0 |
| homework-3 | items[0].feedback.generic | Not quite right. Find the three minors, then use the signs $+, -, +$. | correct | D: h3 0 |
| homework-3 | items[0].explain.text | $M_{11} = 0(-1) - 2(1) = -2$, $M_{12} = 1(-1) - 2(4) = -9$ and $M_{13} = 1(1) - 0(4) = ... | correct | D: h3 0 |
| homework-3 | items[1].prose | $\mathbf{A} = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 0 & 3 \\ 4 & -3 & 8 \end{pmatrix}$. | correct | D: h3 1 |
| homework-3 | items[1].widget.answer | key -2; accept line: $-2$ exactly: pivots 1, 1, 2 and one swap | correct | K: h3 1 |
| homework-3 | items[1].widget.wrong[noswap] | slip 2: You forgot the row swap. One swap flips the sign of the product of pivots. | correct | S: h3 1 |
| homework-3 | items[1].feedback.correct | One swap, pivots 1, 1 and 2: $-2$. | correct | D: h3 1 |
| homework-3 | items[1].feedback.generic | Not quite right. Swap to get a non-zero first pivot, eliminate, then account for the swap. | correct | D: h3 1 |
| homework-3 | items[1].explain.text | Swap $R_1$ and $R_2$. Then $R_3 - 4R_1$ gives $(0, -3, -4)$, and $R_3 + 3R_2$ gives $(0... | correct | D: h3 1 |
| homework-3 | items[2].prose | $\mathbf{A}$ is $3 \times 3$ with $\det \mathbf{A} = 5$. | correct | D: h3 2 |
| homework-3 | items[2].widget.answer | key 40; accept line: 40 exactly: $2^3 \times 5$ | correct | K: h3 2 |
| homework-3 | items[2].widget.wrong[k] | slip 10: You multiplied by 2 once. Each of the three rows doubles, giving $2^3$. | correct | S: h3 2 |
| homework-3 | items[2].widget.wrong[k2] | slip 20: You used $2^2$, the factor for a $2 \times 2$ matrix. Here there are three rows. | correct | S: h3 2 |
| homework-3 | items[2].feedback.correct | $2^3 \times 5 = 40$. | correct | D: h3 2 |
| homework-3 | items[2].feedback.generic | Not quite right. Doubling every entry doubles each of the three rows. | correct | D: h3 2 |
| homework-3 | items[2].explain.text | $2\mathbf{A}$ scales each of the three rows by 2, and each row scaling doubles the dete... | correct | D: h3 2 |
| homework-3 | items[3].prose | $\mathbf{A} = \begin{pmatrix} x & 2 \\ 3 & x - 1 \end{pmatrix}$. | correct | D: h3 3 |
| homework-3 | items[3].widget.answer | key x^2-x-6 | correct | K: h3 3 |
| homework-3 | items[3].widget.wrong[plus] | slip x^2-x+6: You added $bc$. The determinant subtracts $2 \times 3 = 6$. | correct | S: h3 3 |
| homework-3 | items[3].widget.wrong[no-minus-one] | slip x^2-6: You multiplied $x$ by $x$ only. $d = x - 1$, so $ad = x^2 - x$. | correct | S: h3 3 |
| homework-3 | items[3].feedback.byKey.form | Multiply out the brackets: write it as a sum of powers of $x$. | correct | D: h3 3 |
| homework-3 | items[3].feedback.correct | $x(x - 1) - 6 = x^2 - x - 6$. | correct | D: h3 3 |
| homework-3 | items[3].feedback.generic | Not quite right. Compute $ad - bc$ with $a = x$, $d = x - 1$, $b = 2$, $c = 3$. | correct | D: h3 3 |
| homework-3 | items[3].explain.text | $\det \mathbf{A} = x(x - 1) - 2 \times 3 = x^2 - x - 6 = (x - 3)(x + 2)$. So $\mathbf{A... | correct | D: h3 3 |
| homework-3 | items[4].prose | $\mathbf{A}$ is invertible. Show that $\det(\mathbf{A}^{-1}) = \dfrac{1}{\det \mathbf{A... | correct | D: h3 4 |
| homework-3 | items[4].widget.lines[0] | $\mathbf{A}\mathbf{A}^{-1} = \mathbf{I}$, the definition of the inverse | correct | D: h3 4 |
| homework-3 | items[4].widget.lines[1] | $\det(\mathbf{A}\mathbf{A}^{-1}) = \det \mathbf{I} = 1$, take determinants of both sides | correct | D: h3 4 |
| homework-3 | items[4].widget.lines[2] | $\det \mathbf{A}\,\det(\mathbf{A}^{-1}) = 1$, the product rule | correct | D: h3 4 |
| homework-3 | items[4].widget.lines[3] | So $\det \mathbf{A} \ne 0$, since a product equal to 1 has no zero factor | correct | D: h3 4 |
| homework-3 | items[4].widget.lines[4] | $\det(\mathbf{A}^{-1}) = 1 / \det \mathbf{A}$, divide by $\det \mathbf{A}$ | correct | D: h3 4 |
| homework-3 | items[4].widget.answer | order s1 s2 s3 s4 s5 | correct | K: h3 4 |
| homework-3 | items[4].feedback.byKey.s5 | Dividing by $\det \mathbf{A}$ needs $\det \mathbf{A} \ne 0$ first. | correct | D: h3 4 |
| homework-3 | items[4].feedback.correct | Definition, determinants, product rule, non-zero, divide. | correct | D: h3 4 |
| homework-3 | items[4].feedback.generic | Not quite right. Start from the definition of the inverse and use the product rule. | correct | D: h3 4 |
| homework-3 | items[4].explain.text | Taking determinants of $\mathbf{A}\mathbf{A}^{-1} = \mathbf{I}$ and using the product r... | correct | D: h3 4 |
| homework-3 | items[5].prose | $\mathbf{C} = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & k \end{pmatrix}$. | correct | D: h3 5 |
| homework-3 | items[5].widget.rows[0][1] | key 5: Expand along row 1: $1(2k - 9) - 1(k - 3) + 1(3 - 2) = k - 5$. | correct | K: h3 5 |
| homework-3 | items[5].widget.rows[1][1] | key 1: Row 1 of $\mathbf{C}\mathbf{x} = \mathbf{0}$ reads $x_1 + x_2 + 1 = 0$. | correct | K: h3 5 |
| homework-3 | items[5].widget.rows[2][1] | key -2: Rows 1 and 2 give $x_1 + x_2 = -1$ and $x_1 + 2x_2 = -3$, so $x_2 = -2$. | correct | K: h3 5 |
| homework-3 | items[5].feedback.correct | $\det \mathbf{C} = k - 5$, and $\mathbf{x} = (1, -2, 1)$. | correct | D: h3 5 |
| homework-3 | items[5].feedback.generic | Not quite right. Expand along row 1 to get $\det \mathbf{C}$ in terms of $k$, then solv... | correct | D: h3 5 |
| homework-3 | items[5].explain.text | $\det \mathbf{C} = 1(2k - 9) - 1(k - 3) + 1(3 - 2) = k - 5$, which is 0 at $k = 5$. The... | correct | D: h3 5 |
| homework-3 | items[6].prose | A bond pays £100 in every state and costs £97. A stock pays £60, £100 or £150 and costs... | correct | D: h3 6 |
| homework-3 | items[6].canvas.state.caption | Payoffs in £ in one year | correct | D: h3 6 |
| homework-3 | items[6].widget.answer | key 3.4; accept line: £3.40: $2 \times 101.20 - 97 - 102$ | correct | K: h3 6 |
| homework-3 | items[6].widget.wrong[per-fund] | slip 1.7: That is the profit per fund. Selling 2 funds against 1 bond and 1 stock makes... | correct | S: h3 6 |
| homework-3 | items[6].widget.wrong[whole-copy] | slip -97.8: You sold one fund against a whole bond and a whole stock: $101.20 - 199 = -... | correct | S: h3 6 |
| homework-3 | items[6].feedback.correct | Copy = half a bond and half a stock, worth £99.50. Two funds bring £202.40 against £199. | correct | D: h3 6 |
| homework-3 | items[6].feedback.generic | Not quite right. Find the copy's weights, price it, then compare with two funds at £101... | correct | D: h3 6 |
| homework-3 | items[6].explain.text | Half a bond and half a stock pay 80, 100 and 125, so the fund's fair price is $\tfrac12... | correct | D: h3 6 |
| homework-3 | items[7].prose | A stock costs £100 and ends at £80, £100 or £120 in three months. A bond paying £100 co... | correct | D: h3 7 |
| homework-3 | items[7].canvas.state.caption | Payoffs in £ | correct | D: h3 7 |
| homework-3 | items[7].widget.rows[0][1] | key -4: The first two states give $100a + 80b = 0$ and $100a + 100b = 100$. Subtract: $... | correct | K: h3 7 |
| homework-3 | items[7].widget.rows[1][1] | key 5: Subtracting the first two state equations gives $20b = 100$, so $b = 5$. | correct | K: h3 7 |
| homework-3 | items[7].widget.rows[2][1] | key -10: In the top state: $100(-4) + 120(5) + 20c = 0$, so $c = -10$. | correct | K: h3 7 |
| homework-3 | items[7].widget.rows[3][1] | key 19: Price the holdings: $-4(99) + 5(100) - 10(8.50) = 19$. | correct | K: h3 7 |
| homework-3 | items[7].feedback.correct | $-4$ bonds, 5 stocks, $-10$ calls: £19. | correct | D: h3 7 |
| homework-3 | items[7].feedback.generic | Not quite right. Solve one equation per state: the first two states fix the bonds and s... | correct | D: h3 7 |
| homework-3 | items[7].explain.text | The bond, stock and call columns have determinant $20(100 \times 100 - 80 \times 100) =... | correct | D: h3 7 |
| homework-3 | items[8].prompt | Two assets have volatilities $\sigma_1, \sigma_2 > 0$ and correlation $\rho$, so $$\bol... | correct | D: h3 8 |
| homework-3 | items[8].model[0] | **(a)** For a $2 \times 2$ matrix, $\det = ad - bc$. Here $ad = \sigma_1^2\sigma_2^2$ a... | correct | D: h3 8 |
| homework-3 | items[8].model[1] | **(b)** $\sigma_1^2\sigma_2^2 > 0$, so $\det \boldsymbol{\Sigma} = 0$ exactly when $1 -... | correct | D: h3 8 |
| homework-3 | items[8].model[2] | **(c)** With $\rho = -1$: $\boldsymbol{\Sigma} = \begin{pmatrix} 0.04 & -0.06 \\ -0.06 ... | correct | D: h3 8 |
| homework-3 | items[8].model[3] | **(d)** The optimiser solves $\boldsymbol{\Sigma}\mathbf{w} = \lambda\boldsymbol{\mu}$,... | correct | D: h3 8 |
| homework-3 | items[8].rubric[0] | Computes $ad - bc$ correctly and factors it as $\sigma_1^2\sigma_2^2(1 - \rho^2)$. | correct | D: h3 8 |
| homework-3 | items[8].rubric[1] | States that $\boldsymbol{\Sigma}$ is singular exactly when $\rho = \pm 1$, using $\sigm... | correct | D: h3 8 |
| homework-3 | items[8].rubric[2] | Writes the numerical $\boldsymbol{\Sigma}$ for $\rho = -1$ and confirms its determinant... | correct | D: h3 8 |
| homework-3 | items[8].rubric[3] | Finds the £2,000 position and says it is long, not short. | correct | D: h3 8 |
| homework-3 | items[8].rubric[4] | Checks both rows of $\boldsymbol{\Sigma}\mathbf{w} = \mathbf{0}$. | correct | D: h3 8 |
| homework-3 | items[8].rubric[5] | Explains that no inverse exists and that the riskless direction lets the optimiser scal... | correct | D: h3 8 |
| homework-3 | items[8].rubric[6] | For $\rho = -0.99$, notes that the inverse exists but is unstable. Blames nearly parall... | correct | D: h3 8 |
| problems-3 | items[0].prose | A sign-maker's vinyl cutter stretches every design by a matrix, in cm per cm. One entry... | correct | D: p3 0 |
| problems-3 | items[0].parts[0].widget.answer | key 40 | correct | K: p3 0.0 |
| problems-3 | items[0].parts[0].widget.wrong[plus] | slip 80: You added $bc$. The determinant is $ad - bc = 12 - 4 = 8$. | correct | S: p3 0.0 |
| problems-3 | items[0].parts[0].widget.wrong[diagonal] | slip 60: That uses only $ad = 12$. Take off $bc = 2 \times 2$ too. | correct | S: p3 0.0 |
| problems-3 | items[0].parts[0].feedback.correct | $\det \mathbf{T} = 3 \times 4 - 2 \times 2 = 8$, so the area is $5 \times 8 = 40$ cm². | correct | D: p3 0.0 |
| problems-3 | items[0].parts[0].feedback.generic | Not quite. Every area is multiplied by $/\det \mathbf{T}/$. | correct | D: p3 0.0 |
| problems-3 | items[0].parts[0].explain.text | $\det \mathbf{T} = ad - bc = 12 - 4 = 8$. The determinant scales every area, so the log... | correct | D: p3 0.0 |
| problems-3 | items[0].parts[1].widget.answer | key 6 | correct | K: p3 0.1 |
| problems-3 | items[0].parts[1].widget.wrong[sign] | slip -6: At $k = -6$ the determinant is $12 + 12 = 24$. Solve $12 - 2k = 0$. | correct | S: p3 0.1 |
| problems-3 | items[0].parts[1].widget.wrong[factor] | slip 12: That solves $12 - k = 0$. The term is $2k$, so $2k = 12$ and $k = 6$. | correct | S: p3 0.1 |
| problems-3 | items[0].parts[1].feedback.correct | $12 - 2k = 0$ gives $k = 6$. Then $\mathbf{T}$ scales every area by 0. | correct | D: p3 0.1 |
| problems-3 | items[0].parts[1].feedback.generic | Not quite. A design is squashed flat when the area scale is 0. | correct | D: p3 0.1 |
| problems-3 | items[0].parts[1].explain.text | A zero determinant squashes the plane onto a line or a point. $12 - 2k = 0$ at $k = 6$. | correct | D: p3 0.1 |
| problems-3 | items[0].parts[2].widget.answer | key 4 | correct | K: p3 0.2 |
| problems-3 | items[0].parts[2].widget.wrong[row] | slip 12: You followed row 1, $(3, 6)$. The images are combinations of the columns, so t... | correct | S: p3 0.2 |
| problems-3 | items[0].parts[2].feedback.correct | $\mathbf{T}(x, y) = (3x + 6y, 2x + 4y) = (x + 2y)(3, 2)$, so the line is along $(3, 2)$... | correct | D: p3 0.2 |
| problems-3 | items[0].parts[2].feedback.generic | Not quite. With dependent columns, every image is a multiple of column 1. | correct | D: p3 0.2 |
| problems-3 | items[0].parts[2].explain.text | At $k = 6$ column 2, $(6, 4)$, is twice column 1, $(3, 2)$. Every image is a multiple o... | correct | D: p3 0.2 |
| problems-3 | items[0].parts[3].widget.answer | key (2, -1) | correct | K: p3 0.3 |
| problems-3 | items[0].parts[3].widget.wrong[sign] | slip (2, 1): $\mathbf{T}(2, 1) = (12, 8)$. You need $x + 2y = 0$, so $y = -1$. | correct | S: p3 0.3 |
| problems-3 | items[0].parts[3].widget.wrong[perpendicular] | slip (2, -3): That is at right angles to the image line, but $\mathbf{T}(2, -3) = (-12,... | correct | S: p3 0.3 |
| problems-3 | items[0].parts[3].feedback.correct | $\mathbf{T}(2, -1) = (6 - 6, 4 - 4) = (0, 0)$. | correct | D: p3 0.3 |
| problems-3 | items[0].parts[3].feedback.generic | Not quite. You need $3x + 6y = 0$ with $x = 2$. | correct | D: p3 0.3 |
| problems-3 | items[0].parts[3].explain.text | Part 3 found each image is $(x + 2y)$ times $(3, 2)$. It vanishes when $x + 2y = 0$, so... | correct | D: p3 0.3 |
| problems-3 | items[1].prose | A 3D modelling program deforms a part with a matrix $\mathbf{D}$. Every volume is multi... | correct | D: p3 1 |
| problems-3 | items[1].parts[0].widget.answer | key 13 | correct | K: p3 1.0 |
| problems-3 | items[1].parts[0].widget.wrong[no-sign] | slip 11: You added the second term as $+1 \times (-1)$. Position $(1, 2)$ carries a min... | correct | S: p3 1.0 |
| problems-3 | items[1].parts[0].widget.wrong[diagonal] | slip 12: That is the product of the diagonal, $2 \times 3 \times 2$. $\mathbf{D}$ is no... | correct | S: p3 1.0 |
| problems-3 | items[1].parts[0].feedback.correct | $2(3 \times 2 - 1 \times 0) - 1(0 \times 2 - 1 \times 1) + 0 = 12 + 1 = 13$. | correct | D: p3 1.0 |
| problems-3 | items[1].parts[0].feedback.generic | Not quite. Use the signs $+, -, +$ along row 1, each times its minor. | correct | D: p3 1.0 |
| problems-3 | items[1].parts[0].explain.text | The minors of row 1 are 6, $-1$ and $-3$. With the checkerboard signs, $\det \mathbf{D}... | correct | D: p3 1.0 |
| problems-3 | items[1].parts[1].widget.answer | key 2.1667; accept line: 13/6, or 2.167 to 3 places | correct | K: p3 1.1 |
| problems-3 | items[1].parts[1].widget.wrong[sign] | slip 1.8333: That is $2 - \tfrac{1}{6}$. The multiplier is $\ell_{32} = -0.5/3 = -\tfra... | correct | S: p3 1.1 |
| problems-3 | items[1].parts[1].feedback.correct | $R_3 - \tfrac{1}{2}R_1 = (0, -0.5, 2)$, then $\ell_{32} = -1/6$ leaves $2 + \tfrac{1}{6... | correct | D: p3 1.1 |
| problems-3 | items[1].parts[1].feedback.generic | Not quite. Clear column 1, then clear the $-0.5$ with row 2. | correct | D: p3 1.1 |
| problems-3 | items[1].parts[1].explain.text | Row 3 becomes $(0, -0.5, 2)$. Adding $\tfrac{1}{6}$ of row 2, $(0, 3, 1)$, leaves $2 + ... | correct | D: p3 1.1 |
| problems-3 | items[1].parts[2].widget.answer | key 195 | correct | K: p3 1.2 |
| problems-3 | items[1].parts[2].widget.wrong[no-sign] | slip 165: That uses $\det \mathbf{D} = 11$, the sign slip of part 1. With 13 the volume... | correct | S: p3 1.2 |
| problems-3 | items[1].parts[2].widget.wrong[diagonal] | slip 180: That uses 12, the diagonal product. With $\det \mathbf{D} = 13$ the volume is... | correct | S: p3 1.2 |
| problems-3 | items[1].parts[2].feedback.correct | $15 \times 13 = 195$ cm³. | correct | D: p3 1.2 |
| problems-3 | items[1].parts[2].feedback.generic | Not quite. Multiply the volume by $/\det \mathbf{D}/$. | correct | D: p3 1.2 |
| problems-3 | items[1].parts[2].explain.text | The determinant is the volume scale, so 15 cm³ becomes $15 \times 13 = 195$ cm³. | correct | D: p3 1.2 |
| problems-3 | items[1].parts[3].widget.answer | key -26 | correct | K: p3 1.3 |
| problems-3 | items[1].parts[3].widget.wrong[swap-ignored] | slip 26: You left out the swap. Swapping two rows flips the sign. | correct | S: p3 1.3 |
| problems-3 | items[1].parts[3].widget.wrong[scale-ignored] | slip -13: You left out the doubling. Doubling one row doubles the determinant. | correct | S: p3 1.3 |
| problems-3 | items[1].parts[3].widget.wrong[scale-squared] | slip -52: You multiplied by 4. Doubling one row doubles the determinant once: $\times 2$. | correct | S: p3 1.3 |
| problems-3 | items[1].parts[3].feedback.correct | A swap flips the sign and doubling a row doubles the determinant: $-2 \times 13 = -26$. | correct | D: p3 1.3 |
| problems-3 | items[1].parts[3].feedback.generic | Not quite. Each row operation changes the determinant in its own way. | correct | D: p3 1.3 |
| problems-3 | items[1].parts[3].explain.text | Swapping two rows multiplies the determinant by $-1$. Doubling one row multiplies it by... | correct | D: p3 1.3 |
| problems-3 | items[1].parts[4].widget.answer | key 5070 | correct | K: p3 1.4 |
| problems-3 | items[1].parts[4].widget.wrong[signed] | slip -5070: A volume cannot be negative. Multiply by $/\det/ = 26$; the sign only means... | correct | S: p3 1.4 |
| problems-3 | items[1].parts[4].widget.wrong[scale-ignored] | slip 2535: That uses 13, as if row 2 were not doubled. With $/\det \mathbf{D}'/ = 26$ t... | correct | S: p3 1.4 |
| problems-3 | items[1].parts[4].feedback.correct | $195 \times /-26/ = 5070$ cm³. | correct | D: p3 1.4 |
| problems-3 | items[1].parts[4].feedback.generic | Not quite. Multiply by the size of the determinant. | correct | D: p3 1.4 |
| problems-3 | items[1].parts[4].explain.text | A negative determinant turns the part inside out but still scales volume by its size. S... | correct | D: p3 1.4 |
| problems-3 | items[2].prose | A betting exchange settles a football match as a home win, a draw or an away win. Bet H... | imprecise | Finding 8: H + X pays 10 in every outcome and costs 10.30 while the item sells bets freely: an unmentioned arbitrage in the base prices |
| problems-3 | items[2].parts[0].widget.answer | key -1000 | correct | K: p3 2.0 |
| problems-3 | items[2].parts[0].widget.wrong[diagonal] | slip 0: That is the product of the diagonal. $\mathbf{P}$ is not triangular, so expand ... | correct | S: p3 2.0 |
| problems-3 | items[2].parts[0].widget.wrong[plus] | slip 1000: You took $ad + bc$ for the first minor. It is $0 \times 10 - 10 \times 10 = ... | correct | S: p3 2.0 |
| problems-3 | items[2].parts[0].feedback.correct | $10(0 \times 10 - 10 \times 10) - 10(0 \times 10 - 10 \times 0) + 0 = -1000$. | correct | D: p3 2.0 |
| problems-3 | items[2].parts[0].feedback.generic | Not quite. Use the signs $+, -, +$ along row 1, each times its minor. | correct | D: p3 2.0 |
| problems-3 | items[2].parts[0].explain.text | The minor of the first 10 is $0 \times 10 - 10 \times 10 = -100$, and the minor of the ... | correct | D: p3 2.0 |
| problems-3 | items[2].parts[1].widget.answer | key 1 | correct | K: p3 2.1 |
| problems-3 | items[2].parts[1].widget.wrong[none] | slip 0: Each of the four is new on its own, but a $3 \times 4$ matrix has rank at most ... | correct | S: p3 2.1 |
| problems-3 | items[2].parts[1].widget.wrong[rank] | slip 3: That is the rank. Redundant bets are the bets minus the rank: $4 - 3$. | correct | S: p3 2.1 |
| problems-3 | items[2].parts[1].feedback.correct | $\det \mathbf{P} \ne 0$, so H, Y and X are independent and the $3 \times 4$ matrix has ... | correct | D: p3 2.1 |
| problems-3 | items[2].parts[1].feedback.generic | Not quite. Find the rank, then subtract it from the number of bets. | correct | D: p3 2.1 |
| problems-3 | items[2].parts[1].explain.text | A non-zero determinant means H, Y and X are independent, so the rank is 3. A matrix wit... | correct | D: p3 2.1 |
| problems-3 | items[2].parts[2].widget.answer | key (1, -1, 1) | correct | K: p3 2.2 |
| problems-3 | items[2].parts[2].widget.wrong[sign] | slip (-1, 1, -1): That pays $(0, -10, 0)$: a sold draw bet. Flip every sign. | correct | S: p3 2.2 |
| problems-3 | items[2].parts[2].widget.wrong[no-sale] | slip (1, 1, 1): Buying all three pays $(20, 10, 20)$. Selling one Y removes the £10 on ... | correct | S: p3 2.2 |
| problems-3 | items[2].parts[2].feedback.correct | $10h + 10y = 0$, $10x = 10$ and $10y + 10x = 0$ give $x = 1$, $y = -1$, $h = 1$: buy H ... | correct | D: p3 2.2 |
| problems-3 | items[2].parts[2].feedback.generic | Not quite. Solve $\mathbf{P}(h, y, x) = (0, 10, 0)$ row by row. | correct | D: p3 2.2 |
| problems-3 | items[2].parts[2].explain.text | The draw row gives $x = 1$. The away row then gives $y = -1$, and the home row $h = 1$.... | correct | D: p3 2.2 |
| problems-3 | items[2].parts[3].widget.answer | key 3.3 | correct | K: p3 2.3 |
| problems-3 | items[2].parts[3].widget.wrong[all-plus] | slip 17.3: You added the price of Y. The copy sells Y, so take off £7.00. | correct | S: p3 2.3 |
| problems-3 | items[2].parts[3].widget.wrong[sign] | slip -3.3: That is the price of the sold copy. Buying the copy costs £3.30. | correct | S: p3 2.3 |
| problems-3 | items[2].parts[3].feedback.correct | $4.50 - 7.00 + 5.80 = 3.30$, so D is worth £3.30. | correct | D: p3 2.3 |
| problems-3 | items[2].parts[3].feedback.generic | Not quite. Price the copy: add what you buy, take off what you sell. | correct | D: p3 2.3 |
| problems-3 | items[2].parts[3].explain.text | The copy buys one H and one X and sells one Y. It costs $4.50 + 5.80 - 7.00 = 3.30$ pou... | correct | D: p3 2.3 |
| problems-3 | items[2].parts[4].widget.answer | key 15 | correct | K: p3 2.4 |
| problems-3 | items[2].parts[4].widget.wrong[per-bet] | slip 0.3: That is the profit on one pair. You trade 50, so multiply by 50. | correct | S: p3 2.4 |
| problems-3 | items[2].parts[4].widget.wrong[reversed] | slip -15: That is the result of buying the copy and selling D. Buy the cheap side, D, a... | correct | S: p3 2.4 |
| problems-3 | items[2].parts[4].feedback.correct | Each pair nets $3.30 - 3.00 = 0.30$ pounds today, and pays nothing later. $50 \times 0.... | correct | D: p3 2.4 |
| problems-3 | items[2].parts[4].feedback.generic | Not quite. Find the gap per bet, then multiply by 50. | correct | D: p3 2.4 |
| problems-3 | items[2].parts[4].explain.text | Buying D and selling its copy pays $(0, 10, 0) - (0, 10, 0) = \mathbf{0}$ in every outc... | correct | D: p3 2.4 |
| fluency-l10-computing-dets | families[0].widget.answer | key template {key}; let {"m11": "e*k - f*h", "m12": "d*k - f*g", "m13": "d*h - e*g", "t... | correct | K: fluency l10 family 0 |
| fluency-l10-computing-dets | families[0].wrong[no-checkerboard] | slip template {plus}: Position $(1, 2)$ carries a minus sign: the middle term is $-{b:(... | correct | S: fluency l10 family 0 |
| fluency-l10-computing-dets | families[0].wrong[minus-on-last] | slip template {minus}: Position $(1, 3)$ is a corner, so its term takes a plus sign. | correct | S: fluency l10 family 0 |
| fluency-l10-computing-dets | families[0].solution[0] | The minors along row 1 are $M_{{11}} = {m11}$, $M_{{12}} = {m12}$ and $M_{{13}} = {m13}$. | correct | D: fluency l10 family 0 |
| fluency-l10-computing-dets | families[0].solution[1] | With the signs $+, -, +$ the terms are ${t1}$, ${nt2}$ and ${t3}$. | correct | D: fluency l10 family 0 |
| fluency-l10-computing-dets | families[0].solution[2] | So $\det\mathbf{{A}} = {t1}{nt2:+}{t3:+} = {key}$. | correct | D: fluency l10 family 0 |
| fluency-l10-computing-dets | families[1].widget.answer | key template {key}; let {"kd": "k*dd", "key": "-k*dd", "km": "-k*m*dd", "nd": "-dd"} | correct | K: fluency l10 family 1 |
| fluency-l10-computing-dets | families[1].wrong[swap-ignored] | slip template {kd}: A swap mirrors the box, so it flips the sign of the determinant. | correct | S: fluency l10 family 1 |
| fluency-l10-computing-dets | families[1].wrong[scale-ignored] | slip template {nd}: Multiplying one row by ${k}$ multiplies the determinant by ${k}$. | correct | S: fluency l10 family 1 |
| fluency-l10-computing-dets | families[1].wrong[add-counted] | slip template {km}: Adding a multiple of one row to another is a shear. It leaves the d... | correct | S: fluency l10 family 1 |
| fluency-l10-computing-dets | families[1].solution[0] | The swap flips the sign: ${nd}$. Multiplying one row by ${k}$ multiplies by ${k}$: ${ke... | correct | D: fluency l10 family 1 |
| fluency-l10-computing-dets | families[1].solution[1] | Adding ${m}R_1$ to $R_3$ changes nothing, so $\det\mathbf{{B}} = {key}$. | correct | D: fluency l10 family 1 |
| fluency-l10-computing-dets | families[2].widget.answer | key template {key}; let {"prod": "p1*p2*p3", "key": "(-1)^s*p1*p2*p3", "sum": "p1 + p2 ... | correct | K: fluency l10 family 2 |
| fluency-l10-computing-dets | families[2].wrong[swaps-ignored] | slip template {prod}: Each row swap flips the sign once, and an odd number of swaps lea... | correct | S: fluency l10 family 2 |
| fluency-l10-computing-dets | families[2].wrong[flipped-once] | slip template {neg}: Two swaps flip the sign twice, which leaves it where it started. | correct | S: fluency l10 family 2 |
| fluency-l10-computing-dets | families[2].wrong[added-pivots] | slip template {sum}: You added the pivots. The determinant multiplies them. | correct | S: fluency l10 family 2 |
| fluency-l10-computing-dets | families[2].solution[0] | The pivots multiply to ${p1:()} \times {p2:()} \times {p3:()} = {prod}$. | correct | D: fluency l10 family 2 |
| fluency-l10-computing-dets | families[2].solution[1] | With {swaps}, {why}: $\det\mathbf{{C}} = {key}$. | correct | D: fluency l10 family 2 |
