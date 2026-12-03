# Engine backlog (raised by content agents; scheduled by the orchestrator)

Fix in one integration pass, then update AUTHORING.md and the canvas READMEs.

1. `tap-regions`: a count mode (`count: k`, optional `among: [ids]`) so "shade any 3 of 4" grades.
2. `validate.mjs`: area ids with 10 or more rows or columns are `c1-10`, not `c110`; accept a bare number `target` for `drag-point` on number-line and circle.
3. `area` canvas: honour `canvas.controls` bound to `split`/`grid` so the learner can re-cut; slider readouts support a `format: "fraction"`.
4. `number-line`: `labelPos` (above, below, left, right) on points and intervals; avoid label collisions with arrows and between close points.
5. `area`: grid lines inside shaded cells too faint.
6. `canvas.controls[].start`: document (AUTHORING.md and READMEs); default to the bound point's current value.
7. `ZQ.test` hook in set mode (runSet, homework, exams) so playthroughs cover reviews, homework and exams.
8. `number-line`: tap mode on points.
9. `state.practiceResult({results})`: Elo and the streak problem count for practice and weekly problems; `select.js` to call it.
10. `examFinished`: misses join the redo queue with ref `{ exam, item }`; `select.resolve` understands it.
11. `longform` widget help text: "Check" versus "Mark my answer" wording to match the homework button.
12. Today: show the weekly probability problems row from `select.weeklyStatus()`.

Raised later (number-sense level 3):

13. `grade.js` `prose()`: newline to `<br>` replacement corrupts KaTeX SVG output (`\sqrt` vanishes); replace newlines only outside rendered maths. Then switch `\surd{` back to `\sqrt{` in number-sense level 3 files (cube roots `{}^3\!\surd{x}` to `\sqrt[3]{x}`).
14. Validator: accept `byKey` entries keyed by a drag-point's point id (the widget returns that id when off target with no matching region).
15. `number-line`: accept keyed patches for `points` (`{"points": {"p1": {...}}}`), as README-B describes for other kinds, without throwing.
16. `grid` canvas: honour `countWord`.
17. Document in AUTHORING.md: a bare £ inside `$...$` renders italic; write `\text{£}`; grid cell text cannot hold KaTeX (use Unicode superscripts).

Raised later (ratio level 2):

18. `bars` `showValues` and `series` marker value labels: a `decimals` or `money: "£"` option so labels keep trailing zeros.
19. `bars.setParam` (or dotted `bind` in `canvas.controls`) so an explore slider can move a bar's height.
20. Linked canvas state: a `derive` block on a canvas (`"derive": { "p2.x": "0.8 * p1.x", "caption": "Change: {{(p1.x/50-1)*100}}%" }`) evaluated on every change, so explore screens can show a live computed label or a dependent point. Design and implement on number-line, plane and bars at least.
21. README-B: document `null` gaps in a series and a marker with explicit `y` to fill them.

Raised later (ratio level 1):

22. `area` canvas: `setParam` for `shade` fraction and `split`, with a `format: "percent"` option on slider readouts.
23. Slider widget: the value bubble overlaps the label near the minimum.

Raised later (ratio level 3):

24. `place` widget on a `boxes` canvas: grade the learner's own drag of items into containers (`mode: "boxes"`, answer as `{ container: [itemIds] }`).
25. `plane`: a `labelSide` (`above`|`below`) or offset on function labels.
26. `plane`: `canvas.controls` able to drive a point's coordinate (`bind: "points.p1.x"`).
27. `canvas.controls[].start`: also apply the start value to the canvas on mount so they never disagree.

## Integration pass: status

Items 1 to 23 are done; the authoring side is in AUTHORING.md sections 3, 4, 5 and 7 and the two canvas READMEs.

1. Done: `tap-regions` `count` and `among` (keys `too-few`, `too-many`), "2 of 3" count line; validator rule.
2. Done: validator area ids `c{i}-{j}` from 10 up (and circle sectors), bare number `drag-point` targets on number-line and circle, `tol` optional.
3. Done: area `setParam`/`getParam` for `split`, `grid`, `shade`; `state.grid` re-cuts; control and slider `format: "fraction"`.
4. Done: number-line `labelPos` on points and intervals, labels moved off jump arrows and stacked when close.
5. Done: area grid lines redrawn over each shading in a darker tone of its colour.
6. Done: controls open at the bound value (via `getParam` or the state) without `start`; `start` is applied to the canvas; documented.
7. Done: `ZQ.test` in `runSet` and the set page, the homework page and the exam screen; playthrough `--sets`, `--exams`, `--all`.
8. Done: number-line points are tappable (`enable('tap')`), so `tap-regions` takes point ids.
9. Done: `ZQ.state.practiceResult`, called from review.js for practice and weekly sets.
10. Done: `examFinished` queues misses as kind `exam`, ref `{ exam, item }`; `select.resolve` returns the item without hints.
11. Done: longform help line names "Mark my answer" in exam mode (homework) and "Check" in set mode.
12. Done: Today shows "Weekly probability problems: n of 3" linking to #practice/weekly when `weeklyStatus().eligible`.
13. Done: `prose()` turns newlines into `<br>` outside maths only; number-sense level 3 files use `\sqrt` and `\sqrt[3]` again.
14. Done: validator accepts drag-point point ids as `byKey` keys.
15. Done: number-line keyed patches for `points`, `intervals` and `arrows`.
16. Done: `countWord` honoured on every canvas, grid included (the player's count line).
17. Done: AUTHORING.md section 4 notes `\text{£}` in maths and Unicode in grid cell text.
18. Done: bars `decimals` and `money` for value labels; series `decimals` and `money` for `{value}` labels.
19. Done: bars `setParam`/`getParam` by category label or id, and dotted control binds now set the state path on any kind.
20. Done: `canvas.derive` (engine-wide in `ZQ.canvas.create`): linked values and `{{expression}}` captions; validator checks the expressions.
21. Done: README-B documents `null` gaps in a series and marker `y`.
22. Done: area `setParam` for `shade` and `split`; `format: "percent"` on slider and control readouts.
23. Done: the slider label has its own row above the value bubble.

Second pass (items 24 to 39):

24. Done: `place` `mode: "boxes"` grades the items the learner drags into a boxes canvas's containers (`answer: { container: [itemIds] }`, optional `ordered`); validator checks containers and items.
25. Done: plane function `labelSide` (`above`, `below`) and `labelOffset: [dx, dy]`.
26. Done: controls bind `points.p1.x` (any list item by id, on any kind); the slider opens at the point's value.
27. Done (in pass 1, confirmed): a control's `start` is applied to the canvas on mount; without it the control reads the canvas.
28. Done: balance `subtract-both` and `add-both` chips, negative weights and `coef` on unknowns (signed pans collapse to totals; divide by any non-zero number); solver and validator understand them.
29. Done: validator type checks for `hints[].highlight`, `among`, list answers, `options` and the other list fields, plus the per-file guard; a bad shape is one error line.
30. Done: mixed text and maths labels in plane and the Canvases B kit keep their spaces.
31. Done: number-line points in the explanation copy are plain dots (see 39).
32. Done: balance `state.params.x` is patchable and a control can bind `x`; the beam re-tilts.
33. Done: `expression` `form` (`expanded`, `factorised`, `simplified`) on the Compute Engine's canonical MathJSON, key `form`; without the engine the normalised `accept[]` match stands.
34. Done: `place` `byText: true` and `same` groups make tokens interchangeable, in assign and order modes.
35. Done: area text on a piece, `labels` or `state.labels` keyed by cell id.
36. Done: coins show H or T unless labelled; a `bag` (alias `sealed`) item kind.
37. Done: number-line interval rows 16px apart with `row`; a side label on a ray sits above it at the edge.
38. Done: keyed list patches in `ZQ.canvas.merge`, so explain, option and step patches merge by id on every kind.
39. Done: number-line points are plain dots unless `drag: true` or a drag-point widget lists them; never handles in tap mode or a static copy.
40. Done: balance unknowns of several kinds (own `label`, hidden `value`); one remove chip per label; targets name labels; solver and validator follow.
41. Done: same as 25; `labelPos` is accepted as an alias of `labelSide` on plane function labels.
42. Done: boxes without a `hand` show the band above the containers only while an item is drawn.
43. Done: plane `vlines` and `hlines` with ids and labels; a point `on: "f"` stays inside f's `domain` when dragged.
44. Done: plane `equal: true` with `height` keeps the height and widens the shorter range so units stay square.
45. Done: number-line `colour` on points and intervals, now patchable (the old slot class is replaced).
46. Done: `derive` helpers `fixed(v, d)` and `money(v, symbol)`; `(expr).toFixed(2)` and ternaries documented.
47. Done: plane tap mode on points, so `tap-regions` takes plane point ids (validator knows them).
48. Done: the validator accepts an explore screen whose interaction is a `drag: true` point (or vectors in `state.drag`, or a `sim`); the controls plus derive pattern is documented.
49. Done: plane tangent at a corner is not drawn unless `side` picks a one-sided slope; `lengthPx` gives a length in pixels.
50. Done: series `drawdown: "money"` (and `"abs"`) labels the absolute fall; no division by a zero peak.

Third pass (items 51 to 114, 123, 133 to 161; 150 deferred):

51. Done: area signed pieces: a negative `colSizes` or `rowSizes` entry makes its strip subtracted (hatched, dashed edge).
52. Done: area `colLabels`, `rowLabels` and edge `labels` patchable through state.
53. Done: area `state.move: { from, to }` (or a list) slides a copy of a piece to another cell, its place left empty.
54. Done: `ZQ.canvas.compile` wraps a unary minus before a power, so `-x^2` is -(x^2) (it compiled to a syntax error and drew nothing).
55. Done: payoff leg labels keep clear of the bold combined line (the line is an obstacle in label placement).
56. Done: derived numbers in captions and table cells print negatives with the minus sign U+2212.
57. Done: plane function `labelAnchor`; every label keeps clear of every curve and of the axes.
58. Done: `\pounds` (and `\text{£}`, rewritten to it) draws the pound sign in the prose face (core.js tex(), CSS).
59. Done: bars `setParam` with a non-category name writes `state.params`, so one control and `derive` drive every bar.
60. Done: validator knows object category ids (`id`, else `x{label}`) on bars.
61. Done: documented that a `functions` patch by id keeps the authored `domain` (the merge already kept it).
62. Done: `derive` runs in the Why? copy on the explained state (static canvases derive too).
63. Done: slider and control `decimals`; `money()` groups thousands.
64. Done: `inline()` sets maths aside first, so `**bold $x$ text**` renders bold around the formula.
65. Done: drag-point `tolX` and targets `{ "on": "f", "x": n }` (graded on x) on a plane.
66. Done: `yScale: "log"` on series and plane, ticks at 1, 2, 5 times powers of ten, price-labelled with `money`.
67. Done: validator accepts `arc` and `radius` as circle ids.
68. Done: circle `drag: true` (params or state) drags without a widget, so explore screens work with `derive` captions; the validator counts it as interactive.
69. Done: `canvas: { kind: "pair", left, right, active, stack }` with patches by side, `left:` / `right:` ids, controls and `derive` across both, a pair Why? copy, validator support and a gallery sample.
70. Done: circle README (and AUTHORING) note that a radians `tol` of 0.25 is about 14 degrees; give 0.02.
71. Done: derive functions `sin cos tan asin acos atan atan2 hypot ln log10 e` join the set.
72. Done: `ZQ.canvas.compile` maps a free `e` to Math.E (it was left undefined, so `e^x` drew nothing).
73. Done: drag-point `tol: [dx, dy]` per axis.
74. Done: verified plane `labelSide: "below"` (placement now tries below first) and `labelOffset` applied as given.
75. Done: README-B documents `hlines` and `vlines` (pass 2), now with their patchable fields.
76. Done: plane geometry kit: `polygons` with `vertexLabels`, `angles` (arcs and right-angle squares), segment `labelOffset`, `axes: false`.
77. Done: area `state.diagonal` per cell and half-cell shade ids (`c11/ul`, `c11/lr`, `c11/ur`, `c11/ll`).
78. Done: plane `xTicks: "integer"` and `yTicks: "integer"`.
79. Done: bars per-category `colour` (series slot), and `state.colours` to change them.
80. Done: `derive` runs up to three passes, so a rule can read a value another rule derives.
81. Done: table `compact` (automatic above 6 columns): tighter cells; it still scrolls sideways rather than clipping.
82. Done: plane points outside the plot are not drawn; the x-axis title moves below the axis when a point or curve sits under it.
83. Done: tree `collapse` resizes the drawing to the leaves (or depth) still shown.
84. Done: place `mode: "boxes"` counts as canvas-bound (player and the explore rule); `free: true` and `count: { container: n }` (key `count-<container>`).
85. Done: boxes containers take `fill: "top"|"bottom"`.
86. Done: the verdict chip lets long inline maths wrap between terms.
87. Done: plane `xStep` and `yStep`.
88. Done: circle cos label starts clear of the angle mark; the sin label sits past the rim (outside the circle for small angles).
89. Done: grid `state.cells` (a map by id or a 2D array) overrides `params.cells` per cell; `null` restores.
90. Done: derive guard (engine and validator) blanks quoted strings first, so `=` and `;` inside a string literal are allowed.
91. Done: display maths scrolls sideways inside its own box (`.katex-display`), and longform's grid children may shrink, so a long formula never widens the page at 360px.
92. Done: a boxes `box` container is closed on all four sides (rounded corners).
93. Done: grid `state.paths` (routes through cell centres, drawn on, arrowhead, colour slot, highlightable ids) and `params.lattice: true` (points joined by streets, text above right).
94. Done: tree `compact: true` (smaller pills, closer leaves and rows); top to bottom, level labels get their own left margin.
95. Done: graph `state.labels`, `params.layout: "ring"` and `state.rotate` (seats, animated).
96. Done: grid shade sets take `{ "ids": [...], "colour": n }`.
97. Done: tree `state.current` (blue ring round a node's pill, or the root) and `params.rootLabel` (a labelled root pill).
98. Done: canvas captions (every kind and the pair caption) render through `ZQ.grade.inline`: maths, inline code, bold and italic.
99. Done: graph radius fits the longest label (22 to 34) without `nodeRadius`; longer labels shrink down to 10px.
100. Done: grid `params.rowOffsets` (per-row shift in cell widths); outlines, highlights and the point box follow the shift.
101. Done: validator: in a course on the code track, a generalise screen may state the rule in a fenced code block instead of KaTeX.
102. Done: boxes cards are as wide as their label (file names fit), shared with 111.
103. Done: graph `nodes` and `edges` live in state: a list replaces, a map merges, adds or removes (`null`); arrivals fade and grow in, leavers fade out; a removed node takes its edges.
104. Done: `ZQ.grade.inline` sets code spans aside in the same pass as maths, so `$` and `*` inside backticks are literal.
105. Done: the expression widget accepts a value while the maths editor loads (`ready()` counts it) and `grade()` waits for the load.
106. Done: README-B vectors documents head dragging (origin-based vectors only); `params.points` with compass `labelPos`, vector `labelPos: "end"|"mid"|"start"` and `labelSide`.
107. Done: vectors `tap` mode on whole arrows (wide hit stroke) and on points.
108. Done: the derive function set is tabled in AUTHORING.md section 4 and listed in README-B.
109. Done: code widget script mode: `compare: "stdout"` cases with `stdin` and `exact`, the learner's code re-run per case with `input()` fed from stdin, `printed` for call cases; validator rules; first-python l1, l3, l4, review-1, homework-1 converted.
110. Done: Run examples shows what the code printed (script mode per row; otherwise what it printed as it loaded).
111. Done: see 102.
112. Done: the playthrough waits for Python ready on code screens, fails when Python cannot load, and fails an answer that applied with nothing to check (lesson screens and set items).
113. Done: code results headers and value chips wrap long calls.
114. Done: terminal l12 and homework-3 converted to `compare: "stdout"` (review-3 had no `_getframe` tests).
123. Done: AUTHORING.md section 3 documents `compare: "stdout"`, `stdin`, `exact` and `printed` (with 109).
133. Done: bars draw negative values below a zero baseline (axis down to a nice tick, or `yMin`); a negative bar's value label sits under it.
134. Done: number-line, circle, balance and area `setParam` write any name they do not own to `state.params` (and `getParam` reads it back), as bars already did.
135. Done: fenced code blocks put the language and the Copy button in a strip above the code; long lines scroll inside the block and never widen the column.
136. Done: code cases take `setup`, Python run just before `call` (both modes).
137. Done: code `compare: "raises"` with `expect` the exception name (subclasses count); in script mode a raises case without `call` checks the whole program.
138. Done: tree `params.label` is drawn as a title above the tree (and stays its accessible name).
142. Kept: the worker's `loadPackagesFromImports(code)`; in script mode the code widget repeats the learner's import lines under `if False:` in the harness, so the worker sees them.
143. Done: code widget `budget` (ms, added to the run limit; 30 s extra by default when the code imports numpy, pandas, scipy or matplotlib); `isclose` and `equal` compare arrays, Series and nested lists element by element via `tolist()`.
144. Done: matrix scales the whole drawing to the column when it is wider than 540px.
139. Done: inline code (`.lsn-ic`) and table cells use `white-space: pre-wrap`, so padded output keeps its spaces.
140. Done: code cases take `argv` (script mode): `sys.argv` is `["main.py", ...argv]` for that run; the result row shows `python3 main.py ...`.
141. Covered by graph: pill nodes for names, nodes for objects, and edges re-pointed by a keyed `edges` patch (add, `null` to remove, animated); README-B gives the recipe. No separate `refs` kind.
145. Done: table cells and the table caption render through `ZQ.grade.inline` (with 158).
146. Done: ` ```text ` and ` ```output ` blocks have no Copy button; on other blocks the button sits in a strip above the code (135).
147. Done: see 139.
148. Done: README-B series says marker `i` and shade `from`/`to` are 0-based indices whatever `indexFrom` says.
149. Done: graph `lanes` (labelled dotted lines behind the graph) and node `dashed: true`.
150. Not done: a simulated shell is a project of its own (a POSIX subset interpreter); left for a later pass.
151. Done: `ZQ.canvas.merge` keyed patches remove an item set to `null` (and add a new id); explain clones use the same merge.
152. Done: graph per-node `r` and `shape: "pill"` (sized to the label); edges stop at the rim.
153. Done: table `tap: "rows"`: tapping a cell selects the row `r{i}`; rows take selection, grading colours and a badge in their last cell.
154. Done: inline code wraps in choice options (139).
155. Done: a pair of two tables draws both compact and stacks them whenever either would scroll side by side (ResizeObserver).
156. Done: when the untouched starter errors, Check says the starter is not finished and folds the traceback into "Show the error".
157. Done: AUTHORING.md section 3 notes the `Connection.backup()` hang and the `iterdump` copy.
158. Done: see 145.
159. Done: `console` canvas kind (lines `l1`..., prompt styling, shade, tone, highlight, tap mode); validator and gallery know it.
160. Done: pytest loads from the CDN on first use like numpy (checked: `pytest.approx` and `pytest.raises` run in the widget); its load time is kept out of the limit (161) and counts as heavy for the default budget.
161. Done: the worker posts `pkgs` start, message and end around `loadPackagesFromImports`; the code widget pauses the run's limit while packages load (two minutes of their own) and shows "Loading numpy, pandas" in the results panel.

Fourth pass (items 115 to 132 and 162 to 194):
115. Done: Start over puts each key the screen did not set back to the canvas's first-drawn state (its own defaults) instead of emptying it, so array cells and the like no longer blank; trails clear too.
116. Covered: inline code in table cells renders (145, 158), and a monospaced listing with line numbers is the `console` canvas (`numbers: true`, 159).
117. Done: graph node `shape` "rect" and "diamond" (with "pill" from 152), multi-line labels (`\n`), and tap mode on edges (`tapEdges: true`, or edge ids in the widget's `only`/`among`).
118. Done: table widget cells with a text answer are graded as text, ignoring case and outer spaces, with `accept` spellings; the validator allows them without `tol`.
119. Done: array cells widen to their text (as far as the column allows) and long text shrinks to fit.
120. Done: every code run starts in a fresh, empty working directory (the worker removes the last one).
121. Done: `isclose` fails a string actual ("0.05" is not 0.05).
122. Done: Start over shows only with a canvas-bound widget, a canvas with controls or a draggable point, or an order, place, manipulate or table widget.
124. Done: orderbook `spreadValue: false` hides the spread number (and the mid).
125. Done: number-line controls may bind a free name, which lands in `state.params` for derive (pass 3, item 134).
126. Done: number-line arrow `side: "below"`, overlapping arcs stack in levels, and a zero-length jump is a small loop.
127. Done: area `colSizes.k` / `rowSizes.k` control binds (sign kept), see 191.
128. Done: grid `revealAfterGrade: true` (with `text: "marked"`): a tap selects without showing the text.
129. Deferred: a timed table set (countdown, live score, lock at zero) is a screen mode of its own, close to the Today warm-up; better designed with the mental arithmetic course than added to the table widget. Covered by 454 (a `timed` field on reviews and practice, with a countdown, live score and lock at zero).
130. Done: area labels keyed "c11-c16" span the rectangle between the two cells; sizes patchable (191).
131. Done: number-line interval labels are plain text unless wrapped in `$...$`.
132. Done: tap-regions `only` expands a canvas's set names (a grid's `col7`, `row5`, `cross5`).
156. Follow-ups: nothing new was raised against it; pass 3's starter message stands.
162. Done: box card text shrinks with the cards; an empty container without `capacity` holds as many places as the fullest one (2 to 6).
163. Done: code widget `prelude` and `postlude` (hidden Python before and after the learner's code, in their namespace; line numbers stay the learner's; `__learner_source__` holds their code). Real pytest loads through `loadPackagesFromImports`: `import pytest` in a postlude, write `__learner_source__` to `test_mine.py` and `pytest.main(["-q", "-p", "no:cacheprovider", "test_mine.py"])` runs parametrize, approx and `raises(match=)` (checked in the browser, about 1.7 s once the wheel is cached), so the pytest level 2 and 3 stand-ins can be replaced.
164. Covered by 158: table cells render backticks as inline code.
165. Done: graph labels never shrink below 12px; a long label wraps at a space onto two lines, then ends with an ellipsis.
166. Done: the validator accepts `b{i}` and `exact-b{i}` bin ids on a histogram `bars` canvas (and checks them against the bin count).
167. Done: bars `data` (raw observations) with `bins`: a control bound to `binWidth` re-cuts the histogram (`state.binWidth`).
168. Done: series `title` and `dateFormat` (`%Y %y %m %d %e %b %B`).
169. Done: matplotlib's "building the font cache" line (and stray library warnings) are dropped from the code results.
170. Done: validator `distribution` ids include `curve`, `sd`, `prob` and the overlay ids; bars bins as 166.
171. Done: series `fill: "below"` (or `fillTo`) shades between the line and zero or the baseline.
172. Done: charts keep at least three y ticks on short heights (stacked panels at 190px).
173. Done: hidden plane functions stay evaluable (`on`, tangents, areas), only drawing skips them.
174. Done: a plane point dragged onto a hole takes the limit there instead of NaN.
175. Done: plane function `holes: [x]` draws an open circle at the limit.
176. Done: plane point `tap: false` keeps it out of tap mode.
177. Done: the ladder canvas-kind warning no longer fires between a table and a chart of the same numbers (plane, series, bars, scatter, distribution, number-line, console) or into or out of a pair.
178. Done: prose (lessons and set items) renders `- ` and `1. ` lines as lists.
179. Done: AUTHORING.md notes that a fenced block fits about 54 characters a line before it scrolls.
180. Done: table `state.dim` greys rows, columns or cells.
181. Done: series markers take their own `decimals` for `{value}`.
182. Done: the worker ignores FutureWarning and DeprecationWarning for each run, so pandas notices stay out of the learner's output.
183. Done: pair `tap: "sides"`: each side is one tappable object (`left`, `right`), with selection, grading marks, badge and flash.
184. Done: bars `truncate: true` honours a `yMin` above 0.
185. Done: pair `shareMargins: true` gives two series the same left and right margins (series `margins` param and `margins()` method).
186. Done: series second y axis (`axis: 2`, `y2`, `y2Label`, `y2Format`).
187. Done: payoff `value: { t, sigma, r }` draws the Black-Scholes value before expiry, and `tangent` draws its tangent at the spot labelled with delta.
188. Done: plane point `trace: true` (or "x") leaves a trail as a derive-driven point moves; it clears on Start over or `clearTrace()`.
189. Done: area `state.dim` (a veil over pieces) and a tap selection with a heavy blue edge, distinct from authored shading.
190. Done: plane tangent `labelOffset` (on functions and on curves).
191. Done: area `state.colSizes` / `rowSizes` override params and re-cut the drawing; controls bind `colSizes.k`.
192. Done: plane parametric (`x`, `y`, `t`) and implicit (`implicit`, marching squares) curves as function entries, with `on` (nearest point, so a point goes round a circle) and `tangent` (`at` a point, or `t`).
193. Done: while sketching, a plane draggable point is drawn as a square.
194. Done: the Why? copy is built from the whole canvas spec, so a pair keeps `stack`, `active` and `shareMargins`.
207. Done with 230: the numeric check samples every free symbol.
230. Done: `exprEqual` no longer trusts Compute Engine's `simplify().isEqual()` alone. Whenever both sides evaluate, agreement at 6 seeded points (every free symbol from 0.3 to 3, away from 0 and 1, any number of variables) decides, so `5R` fails for `5\sqrt{R}` and `36\sqrt{xy}-9` for `36xy-9`. Requiring the symbolic check as well would reject true identities it misses (`e^{x+y}` and `e^xe^y`, `\ln(xy)` and `\ln x+\ln y` both come back unequal from it), so it decides only when neither side evaluates to a number (an equation, a set). Scratch test: 17 pairs including two-variable ones, all as expected.
231. Done: AUTHORING.md section 3 notes that NumPy's `solve` and `inv` return nan for a singular matrix in Pyodide, so `raises` cases check `det` and raise in the learner's code.
232. Done in part: parametric and implicit plane curves are documented in README-B (pass 4, 192); a `levels` contour family is not built yet.

Fifth pass (items 195 to 206, 208 to 229, 232 to 271, and the pytest level 2 and 3 conversion):
195. Done: plane tap mode takes areas and polygons by id and Riemann rectangles (`riemann-0`, or `<id>-<i>`) as well as points.
196. Done: plane `riemann` may be a list; each sum label stacks in the top right and is typeset (`sumLabel` through KaTeX).
197. Done: derive reads plain objects in state by name (`riemann.n`, `line.m`), and `sum(a, b, "term in k", name, value, ...)` adds a term over whole k.
198. Done: `equal: true` narrows the frame instead of widening x past the authored range.
199. Done: `playthrough.mjs --shots <dir> --mobile` also saves a 390 px wide screenshot of every screen (`name-390.png`).
200. Done: expression `upToConstant: true` accepts an answer that differs by a constant (extra symbols set to 0, the difference checked constant at 6 points), so `+C` need not be in `accept`.
201. Done: order `same: [["s2", "s3"]]` groups interchangeable lines; the validator checks the ids.
202. Done: derive `integral(a, b, "f(x)", name, value, ...)` (Simpson, 400 strips), and plane area values reach derive and captions as `values.<area id>`.
203. Done: a plane function's `domain` ends may be param names or expressions (`["0", "b"]`).
204. Done: plane tick labels sit in a group above the curves, with a halo.
205. Done: `--why` (with `--shots`) also saves each lesson task's Explanation sheet after the right answer (`-why`), and after a wrong one where the tool can make one, a choice distractor or a numeric answer well off (`-wrong`, `-wrong-why`); the test hook gained `answerWrong()`, `tryAgain()`, `why()` and `closeWhy()`.
206. Done: tangent `length` now spans that many x units, as documented, so a steep tangent is no longer a stub (`lengthPx` unchanged; no course used `length`).
208. Done: plane `state.view: { x, y }` (animates) and `state.zoom: { at, scale }`; a control binds `zoom`.
209. Done: the validator warns on `^` in a derive formula or `{{...}}` caption (it is XOR there) and says to write `pow(a, b)` or quote a curve formula inside `sum()` or `integral()`.
210. Done: curve formulas take `sum(k, 0, n, term)` and `fact(k)`, so a Taylor polynomial with a slider on n needs no per-term switches.
211. Done: `canvas.maxHeight` (pixels, 120 or more) caps the drawing's height (it scales down, centred), so a table widget below stays in view; validator checks it. A side-by-side layout is not added: the lesson column is too narrow for one.
212. Done: series `hlines: [{ id, y, label, dashed, colour, axis }]` in params (inside the auto range) or state; the label goes wherever no series line passes.
213. Done: explore controls take `scale: "log"` (stops at powers of ten from `min`, `perDecade` for more), the readout in units; validator checks `0 < min < max`.
214. Done: the pass gate's gallery check includes a category bars chart (`bars (below zero)`), checked in both themes this pass.
215. Covered by 232.
216. Done: plane heat map `{ heat: "expr", range, colour }` behind everything (cells coloured from the series slot).
217. Done: plane function `labelAt: x` holds a label at that x; others keep clear of it.
218. Done (already possible): `canvas.controls` render on every screen type and grading never reads them; AUTHORING.md now says so (each screen opens at its own `start`).
219. Done: plane function `labelAvoid: false`.
220. Done: a derive write to one array component (`"g.v.0"`) keeps the array an array (in a keyed list item too).
221. Done: plane points `hidden: true` (no dot) as derive-driven polygon vertices, and polygon `sector: { cx, cy, r1, r2, theta1, theta2, degrees }` with curved edges.
222. Done: plane polar areas `{ polar: "r(theta)", inner, from, to }` (limits may be expressions), value ½∫(r² − r₀²) dθ.
223. Done: area `label: "auto"` integrates over the authored bounds, not the visible part.
224. Done: derive and captions read `selected` (the tap selection) and `total(ids)` (sum of the canvas's values; a grid gives each cell's number), for a running total of tapped cells.
225. Done: vectors `angles: [{ id, a, b, label, right, radius }]`.
226. Done: `sliders` widget (two or more sliders graded together, `answer` and `tol` or `check`, `value`, `tol` and `show`; `wrong[].check`), with validator rules and playthrough support.
227. Done: vectors `lockTo: "u"` or `[dx, dy]` holds a dragged head to a line through the origin.
228. Done: a scaled plain-text vector label reads "0.6 × Equity fund".
229. Done: an inline formula of about 34 rendered characters or more may scroll sideways within its line (order lines, Why? text, model answers); short maths is unchanged.
232. Done: plane `{ contour, levels, levelLabels }` draws a contour family as joined polylines, each level labelled; implicit and parametric curves were documented in pass 4.
233. Done: AUTHORING.md documents array targets (`"g.v": "[a, b]"`) and component writes (220).
234. Done: table widget fixed cells and matrix cells print negatives with the minus sign.
235. Done: `{{expr}}` in a matrix cell fills live from params and `state.params`.
236. Done: the matrix `highlight` object form draws (it becomes a list of groups, never keyed-merged into the initial value).
237. Done: manipulate states may carry a `canvas` patch, applied along the path (Undo puts it back).
238. Done: matrix `bar: k` (augmented bar), a pivot ring that grows with wide entries, and `rowOp` defaulting to the matrix that has the rows.
239. Done: plane point labels substitute `{x}` and `{y}` only outside `$...$`.
240. Done: vectors chains resolve the full tail, to any depth.
241. Done (engine breadth pass 2, item 432): the `space` canvas gives the 3D projected view: spans and planes as translucent patches, vectors from the origin or a base, rotation by drag and keys.
242. Done: matrix highlight groups with their own `colour` (a list per matrix).
243. Done: a keyed patch that adds a new polygon id (or point, segment, vector) draws on the live canvas.
244. Done: polygon vertex labels follow derived points (they always did; now documented), and `glyph: true` draws an F in the shape's frame to show orientation flips.
245. Done: a vector added by a state patch takes its `colour` (or the next free slot).
246. Done with 229: wide `$$...$$` and long inline maths scroll in their own box, and the Explanation sheet's grid column can no longer grow past the screen (`minmax(0, 1fr)`).
247. Done: matrix cell widths come from the rendered KaTeX (measured offscreen, cached).
248. Done: matrix `rowLabels` and `colLabels`.
249. Done: vectors `state.matrix` or `state.transform { angle, shear, scale }` draw the transformed grid, basis and unit square; controls bind `m11`..`m22`, `angle`, `shear`, `scale`.
250. Done: scatter `setParam` / `getParam` and derive reach `line.m` and `line.b`.
251. Done: a matrix inside a pair is drawn at its own width (`fit: true`), and a pair with a matrix side stacks when side by side would draw either below 80% (`minScale` on any pair).
252. Done with 247.
253. Done: a vector without `colour` takes a slot no other vector uses.
254. Done: drag-point `{ line: [[x1, y1], [x2, y2]] }` and `{ expr, value, show }` targets.
255. Done: a `sumLabel` that would sit on a vector label moves below.
256. Done: `hidden` applies before `highlight`, so a Why? patch that shows a matrix and highlights it draws (checked).
257. Done: implicit curves are joined into polylines before stroking, so `dashed: true` dashes.
258. Done: a plane point the drag-point widget names is draggable and graded without `drag: true`.
259. Done: scatter `curves` (an `expr`, parametric, or `implicit` for a risk ellipse).
260. Done: matrix `scale` (a factor before the brackets).
261. Done: in a pair's Why? copy a side patch (`{ "right": {...} }`) is applied after the flattened active state, so it wins.
262. Done: vectors `lines: [ids]` (several spans as bands), `segments` (no heads), `head: false`, and the drag constraint (227).
263. Done: bars value labels on negative or near-zero bars sit clear of the baseline, with a halo.
264. Done: matrix operators accept KaTeX.
265. Done: grid default shade colours run 3, 2, 4, 5, 6, 1, so slot 1 blue (the selection colour) comes last; documented.
266. Done: bars `state.dim` (ids or labels) and per-category `dim: true`.
267. Done: `\binom`, `\dbinom`, `\tbinom`, `{n \choose k}` and `n!` are rewritten before grading, and counting answers are compared at whole-number points 1 to 12, so `\frac{n!}{(n-k)!}` and `\binom{n}{2}` grade correctly.
268. Done: on trees with 7 or more leaves shown, labels from the second level on alternate along their branches by subtree rank, an inner branch of a fan of three puts its label near the far end, and labels shrink from 9 leaves (covers 276).
269. Done: tree `state.branching` (a number, a list per level, or `{ "1": 2 }`) shows the first k branches of each node at that level; controls bind `branching` or `branching.1`.
270. Deferred: a drag-between-stars widget is a new interaction (insertion points between cells, a bar token bank); `place` in `order` mode with star and bar tokens (`byText: true`) already grades a stars-and-bars sequence, so a dedicated mode waits for a lesson that needs the array picture itself.
271. Done: the validator treats ★ ☆ ● ○ ■ □ ▲ △ ▼ ◀ ▶ ◆ and the card suits as text unless written with U+FE0F (covers 274).
Content conversion: pytest l5 to l8, review-2 and homework-2 (12 code screens) now import real pytest; one shared postlude defines `run_tests()`, `outcome(fn=planted)`, `count(test=, fixture=)` and `is_fixture()` over real pytest, and every hidden check keeps its meaning (each check gives the same result as the stand-in did, on the starter and on the solution). Level 3 (l9 to l12, review-3, homework-3) never used the stand-in classes: its checks call the learner's test functions directly, so only the "pytest cannot load on this page" comment became `import pytest` (l9, l11, l12, homework-3); prose that recommends `math.isclose` is still true and stays. Level 1 (l4, review-1, homework-1) still carries the stand-in and was outside this brief.

Sixth pass (items 272 to 339, and the pytest level 1 conversion):
272. Done: bars `yScale: "log"` (positive heights; ticks at 1, 2, 5 times powers of ten). A plane category axis was not needed.
273. Done: `lgamma(x)` and `prod(k, a, b, term)` in curve formulas, and `lgamma` and `prod(a, b, "term in k")` in derive; the exact birthday product is `1 - prod(k, 0, n - 1, (365 - k) / 365)` (checked: 0.5073 at 23).
274. Covered by 271 (pass 5): the suits are text in the validator.
275. Done: a `table` widget cell with `bind: "p.a-b"` draws what the learner types on that tree branch as they type, and tapping the branch focuses the cell; the tree takes `state.p` (and "" shows "?").
276. Covered by 268 (pass 5).
277. Done: a dimmed blank grid cell greys its background with a dashed edge.
278. Done: `--shots` waits past the enter patch, then until canvas tweens (a new `ZQ.canvas.busy()` count) and CSS animations settle, at most 3 s, instead of a fixed 300 ms.
279. Done: bars `groups` (two or more bars per category, a legend; values per group, or a sim outcome `[X, Y]`).
280. Done: `derive.let: { name: expr }` intermediates, evaluated in order before the rules and never written; the validator checks them.
281. Deferred: tap-to-classify needs a counting widget bound to the table canvas's row taps (which tally cell a tap adds to, undo, grading against the counts); tap-regions on table rows plus a table widget for the 2 by 2 covers it meanwhile, and the widget is better designed with the lesson that uses it.
282. Done: grid `population: 1000` with `state.groups` (consecutive runs of dots, one tap target per group, `values()` gives the counts); the validator knows the group ids.
283. Done: number-line `scale: "log"` and `"log-odds"` (natural-unit values, ticks and labels; `format: "percent"`).
284. Done: a capital I beside l, I or 1 (and a lone "I") in canvas SVG text is set in the serif face, so "Ill" no longer reads "III"; the canvas font is unchanged elsewhere.
285. Done: derive reads `params` (the canvas's params: `params.data[n]`) and arrays in `params.params` by name (`data[n]`); documented.
286. Done: `sim.filter` discards trials; they are not counted, and the trial count says how many were discarded.
287. Done: table widget cell `unit: "%"` (answer as a fraction, typed as a percentage, a % sign after the input).
288. Done: on a fan of three or more first-level branches the labels move along their branches, away from the root.
289. Done: boxes `size: "large"` (or "medium", or a number) and a `door` item kind.
290. Done: tap-regions `answer`, `among` and `wrong` sets take set names (`cross2`), expanded by the canvas; the validator accepts grid set names there.
291. Done: distribution `discrete` family (`values`, `probs`) and `cdf: true` (steps with closed and open dots, or the curve).
292. Done: the `slider` widget binds through the canvas's own `setParam` first, as `canvas.controls` do, so a bars category label moves its bar.
293. Done: grid `margins: true` (or given sums): row and column sums and the total outside the cells, hidden by `state.margins: false` until a patch, not part of named sets; ids `rsum1`, `csum1`, `total`.
294. Done another way: typing goes into a `table` widget cell with `bind: "cells.r2c3"`, which fills that grid cell live (margins update). Typing straight into grid cells is not added: the table widget already grades, marks and reveals typed answers.
295. Done: balance move `remove-unknown-part` (take k of an unknown, such as 1/2, from both pans); the canvas's `removeUnknownBoth`, the solver and the validator know it (E = 1 + E/2 solves as take E/2, divide by 1/2).
296. Done: scatter `sim: { n, rho, seed, mx, my, sx, sy }` (a control on `rho` re-correlates the same draws) and `values().r`.
297. Done: the validator warns when an item has both `prose` and a `prompt` (item-level or a longform widget's), since prose replaces it; and a longform widget's `prompt` now shows when there is no prose (it was never drawn). Seven homework items warn now (sql h3, py-found h4, pytest h2 and h3, plotting h1 and h2, testing h3): content agents should merge each prompt into its prose.
298. Done: bars `xAxis: "value"` with `state.transform: { a, b }` slides categories to aX + b on a numeric axis.
299. Done: discrete distribution ticks fall on every integer when there is room (else every 2nd, 5th, 10th), and a discrete family's axes follow its support as a slider moves n (`axes: "grow"` keeps the old behaviour).
300. Done: distribution `hypergeometric` family (`N`, `K`, `n`).
301. Done: bars `state.pivot` (a fulcrum under the axis, draggable with `drag: true` or a drag-point number target) and `showMean` (the weighted mean); no separate seesaw canvas.
302. Done: series controls bind `reveal`, `revealAt` (an index) and `markers.<id>.i`; a marker with `i: "reveal"` rides the end of the reveal.
303. Done: a sim outcome may return a list (`[X, Y]`), drawn as grouped bars (279).
305. Done: distribution `lognormal` family (with `showMedian` and mean markers), and shading bounds that are expressions in the params (`"mu - sigma"`).
306. Done: plane function `zeroOutside: true` (0 beyond its domain, drawn flat along the axis, so areas past the end shade correctly).
307. Done: distribution `drag: true` gives shade handles on an explore screen without a widget.
308. Done: bars `curves: [{ expr }]` reading params, state.params and the bin width `w`, so an overlay follows n.
309. Done: a distribution shade with `under: "<overlay id>"` fills under the overlay curve (hatched) separately from the bars; a bars curve takes `shade: { from, to }`.
310. Done: series `xScale: "log"` and `xStep`.
311. Done: derive `matmul`, `matpow(P, k)`, `vecmat(v, P)` (checked: π0 P^3 on a two-state chain).
312. Done: graph edge `loopAngle`.
313. Done: array `wrap` (cells per row, or true), ranges drawn row by row.
314. Done: graph node `valueSide` (or `state.valueSide`).
315. Done: walk `model: "markov"` (`states`, `P`, `start`), state paths as steps on a labelled y axis; the validator checks the matrix shape.
316. Done with 308: a curve (in state, patchable) over a data histogram on one set of axes.
317. Done: `rug` on distribution and plane (ticks, or sticks up to the density or a named function).
318. Done: plane `yAxis: "left"`; a long `xLabel` (or `xLabelPos: "below"`) sits below the ticks; and a plane whose y range starts at 0 now reserves room for its x tick labels, which used to spill under the drawing toward the caption.
319. Done: README.md (pair) and AUTHORING.md say that the right side's same-named params win in derive, and to prefer distinct names or `left.n` and `right.n`.
320. Done: distribution `shade` as a list (summed label) and `observed` marker lines.
321. Done: sim `let` bindings and `tstat(k)`, with `sample`, `mean`, `sd` and friends, so a t statistic of one sample simulates directly.
322. Done: bars `state.cut: { at, side, colour, label }`, bindable `cut.at`.
323. Done: walk per-barrier hit counts (`{up}`, `{down}`, `hitCounts()`), `xStep`, and a `{ "reseed": true }` control (a button that draws the next seeded run); the default "Step" x label now has room.
324. Done: tree `state.leaves` (every leaf has a value slot).
325. Done: overlay params may be expressions in the main params, and derive addresses an overlay by id (`nrm.params.mu`); documented.
326. Done: `sim.outcome` reads params and state.params by name (a slider re-runs the stream, which jumps rather than animates), and `mean(k, expr)`, `var`, `varp`, `sd`, `sum` draw k fresh values.
327. Done: a series `sim` with a running statistic (mean, varp, var, sd, sum); per-sample statistics are outcomes such as `mean(10, n())`.
328. Covered by 211 (pass 5): `canvas.maxHeight` caps a tall grid.
329. Done: the validator accepts "all" and `cross5-3` in grid hint highlights, overlay ids from state as well as params, and named shade regions and observed markers on a distribution.
330. Done with 309 and 320: several regions, one of them under an overlay (alpha and beta at once).
331. Done: `erf(x)` and `Phi(x)` in curve formulas and derive.
332. Done: bars `hlines` (params or state).
333. Done: the graph frame narrows to the column on a phone (down to 300 wide) and re-spaces, so node labels keep 12px; `fitWidth: false` keeps 540.
334. Done in part: below 480px the code editor's gutter narrows and its text steps down to 13px (CSS only), so about 44 characters fit before a line scrolls. Soft-wrapping is not added: the line-number gutter and the highlight layer would have to measure wrapped rows, which belongs in the editor code the C++ work is changing now.
335. Done: `--why` also shoots each review and homework item's Explanation sheet (the set-mode hook gained `why()` and `closeWhy()`), and an exam's result page with every explanation open.
336. Done: payoff tap targets `strike-<leg>`, `breakeven` (numbered when several), leg lines and `total`.
337. Done: payoff `drag: "spot"` (or a drag-point widget naming `spot`).
338. Done: payoff `showTotal: false` (legs drawn solid, spot dots per leg) and a leg's `labelAt`.
339. Done: payoff leg `floor: false`.
Content conversion (level 1): pytest l4, review-1 and homework-1 (5 code screens) now import real pytest and carry the shared postlude, with a Run examples call `run_tests()` that prints pytest's report; the "stand in for pytest" sentences are gone from their how text and prose. Their hidden checks call the learner's tests directly and keep their meaning; the five homework-1 `parse_row` breaks now use `outcome(parse_row=planted) == 'failed'`, because real `pytest.raises` fails with pytest's own Failed (a BaseException the code widget's raises check does not catch) where the stand-in raised AssertionError. Checked on starter and solution against the stand-in versions; their playthroughs pass.


Raised later (equations level 2):

28. `balance`: a "subtract from both" chip, signed weights and fractional unknown blocks so `x - 3 = 8` and `7 - 3x = 22` can live on the scale.
29. Validator: report a non-list `hints[].highlight` as an error instead of crashing (one crash stops the manifest being written for everyone).
30. `plane` axis labels: mixed text and maths loses spaces ("Price $p$ (£)").
31. `number-line` inside the explanation clone: points still look like draggable handles; render static.

Raised later (equations level 1):

32. `balance`: allow `state.params.x` (the unknown's value) to be patched by controls and explanation patches.
33. `expression` widget: a `form: "expanded"|"factorised"|"simplified"` requirement (accept only when the input's canonical form matches that shape), so expand and factorise tasks can use free entry.
34. `place`: tokens with identical text are interchangeable (`same: ["t1","t2"]` or grade by text when `byText: true`).
35. `area`: optional text label per piece or region (`labels: {"c11": "3n"}`).
36. `boxes`: coins default to a face label, and a `bag`/`sealed` item kind.

Raised later (equations level 3):

37. `number-line` intervals: wider row spacing or a per-interval `row` offset; `labelPos: "right"` on rays to infinity is clipped.
38. Keyed patches (`{"points": {"id": {...}}}`) in `explain.canvas` or option `canvas` patches wipe the array: apply keyed merging in `ZQ.canvas.merge` (or in `create`'s patch path) for every kind, not only in each canvas's own update.
39. `number-line` points default to a static look unless `drag: true`; in tap mode and static clones never draw the drag handle.

Raised later (equations level 4):

40. `balance`: more than one unknown kind (`unknown` items with their own `label` and hidden `value`).
41. `plane`: function `labelPos` (above, below) and offset; falling lines overlap their label today. (Same as 25; keep one.)
42. `boxes`: remove the empty band above containers when there is no `hand` container.

Raised later (functions level 1):

43. `plane`: a `vline`/`hline` primitive (`x = a`, `y = b`) with ids; `on: "f"` respects the function's `domain`.
44. `plane`: `equal: true` ignored when `height` is given; honour both.
45. `number-line`: `colour` (series slot) on intervals and points.

Raised later (functions level 2):

46. Derive captions and plane point labels: document `(expr).toFixed(2)` and ternaries, and add `fixed(v, d)` and `money(v)` helpers.
47. `plane`: tap mode on points (`enable('tap')`) so tap-regions can ask "which point is (−2, 4)?".

Raised later (functions level 3):

48. Validator: accept an `explore` screen whose interaction is a `drag: true` point (or document the controls plus derive pattern).
49. `plane` tangent on a piecewise-linear function at a corner: use one-sided slope or suppress; `length` in pixel units option.
50. `series` `drawdown`: a `money` label option (absolute fall) for cumulative P&L that starts at zero.

Raised later (quadratics level 1):

51. `area`: signed pieces (negative strips drawn dashed or hatched, subtracted from the total) so (x + 5)(x − 2) stays on the area model.
52. `area`: `colLabels`/`rowLabels` patchable through state.
53. `area`: animate a piece moving (`move: { from: "c12", to: "c31" }`) for the difference-of-squares rearrangement.

Raised later (functions level 4):

54. `ZQ.canvas.compile`: `-x^2` compiles to `-x**2` which JavaScript rejects; wrap unary minus before a power (`(-x)**2` is wrong; want `-(x**2)`), or document `-(x^2)`.
55. `payoff`: leg labels may overlap the bold combined line; place labels away from it.
56. Derived numbers in tables and captions: render negatives with a proper minus sign (U+2212).

Raised later (quadratics level 2):

57. `plane` function labels: `labelAnchor` (start|end) and automatic placement clear of other curves and the axes.
58. `\text{£}` renders in a different face from prose; a `\pounds`-style macro in the KaTeX settings (define `\£` or map `\text{£}` to the sans face).

Raised later (exp-log level 1):

59. `bars` `setParam`: accept free parameter names (stored in `state.params`) so a `derive` block can drive every bar from one control.
60. Validator: for object categories `{id, label}` accept the element id as `id` as well as `x{label}`.
61. README-B: a `functions` patch by id keeps `domain` from params unless given again (document, or merge the domain).

Raised later (quadratics level 3):

62. Why? modal static clones must run `derive` after the explain patch (derived points, segments, captions stale otherwise).
63. Slider readout decimals: a `decimals` option independent of `step`; `money()` in derive uses a thousands separator.
64. Prose renderer: KaTeX inside `**bold**` (render maths first, then bold).

Raised later (exp-log level 2):

65. `drag-point` on plane: a `tolX` (x-only tolerance) and a target given as `{ "on": "f", "x": 12.3 }` so dragging along a steep curve is gradable.
66. `series` and `plane`: `yScale: "log"` option (log-price charts).

Raised later (trig level 2):

67. Validator: accept `arc` and `radius` as circle ids.
68. `circle`: free drag on explore screens (`drag: true` on the point) with `derive` live captions, like plane points.
69. A screen may hold two canvases side by side (`canvases: [...]` or a `pair` kind), or a built-in "unrolling" view on circle (angle to sine graph).
70. `circle` README: note that `drag-point` default `tol` 0.25 is about 14° in radians; recommend 0.02.
71. `derive` functions: add `sin`, `cos`, `tan`, `sqrt`, `abs`, `ln`, `exp`, `pi` to the derive function set.

Raised later (exp-log level 3):

72. `ZQ.canvas.compile`: map `e` to Math.E in function expressions (README-B says it is supported).
73. `drag-point` on plane: per-axis tolerance (`tol: [dx, dy]`).
74. `plane` `labelSide: "below"` appears ignored; `labelOffset` uneven. Verify and fix.
75. README-B: document `hlines` and `vlines`.

Raised later (trig level 1):

76. `plane` geometry: `polygons` (filled, with ids and vertex labels), `angles` (arc markers at a vertex with a label), segment `labelPos`/offset, `axes: false` to hide axes and ticks. This is the triangle kit.
77. `area`: a diagonal across a piece (`split: "diag"` on a cell).

Raised later (series level 1):

78. `plane`: `xTicks: "integer"` (and `yTicks`) option for sequence plots on small ranges.

Raised later (series level 2):

79. `bars`: per-category `colour` (series slot) or grouped series, so term bars and cumulative bars differ.
80. `derive`: evaluate rules in dependency order (or iterate to a fixed point, at most 3 passes) so a caption can read another derived value.
81. `table` canvas: shrink or scroll horizontally at narrow widths instead of clipping; the player's column is 540px so tables over about 7 columns need a compact mode.
82. `plane`: clip points and segments to the plot area; move the x-axis title clear of marks near y = 0.

Raised later (counting level 1):

83. `tree` `collapse`: size the drawing by the leaves actually shown, not the full tree.
84. `place` `mode: "boxes"`: count as a canvas-bound widget on explore screens; add `free: true` (any arrangement accepted) and grading by `count` per container.
85. `boxes` `box` container: a `fill: "top"|"bottom"` option.
86. Verdict chip: wrap long inline KaTeX instead of overflowing.

Raised later (trig level 3):

87. `plane`: `xStep`/`yStep` tick spacing parameters (degree axes at 90, month axes at 3).
88. `circle`: angle label collides with the cos label in the fourth quadrant; sin label touches the circle at small angles.

Raised later (series level 3):

89. `grid`: `state.cells` (or `values`) override so a patch can fill a cell during an explanation.
90. `derive` validation: allow `=` inside string literals in caption expressions.
91. Longform model answers and prose: wrap or scroll long display maths at narrow widths.
92. `boxes` `box` container: close the top edge (cosmetic).

Raised later (counting level 2):

93. `grid`: a `paths` overlay (sequence of cell ids drawn as a route) and a lattice-points mode.
94. `tree`: `compact: true` with narrower leaf spacing so a 16-leaf tree fits the column.
95. `graph`: `state.labels` to relabel nodes; a `ring` layout with a `rotate` patch (seats round a table).
96. `grid` `shade`: optional `colour` slot per named set.

Raised later (terminal level 1):

97. `tree`: a `current` node marker (like graph's) and a labelled root (`rootLabel`).
98. Canvas captions: render inline code (backticks) and bold like prose.
99. `graph`: shrink node labels to fit or auto-size `nodeRadius` to the longest label.
100. `grid`: optional per-row horizontal offset (`rowOffsets`) for staggered layouts such as keyboards.

Raised later (terminal level 2):

101. Validator: a `generalise` screen in a programming course may satisfy the formula rule with a fenced code block instead of KaTeX.
102. `boxes`: a wide labelled `card` (file-name width) item kind.
103. `graph`: add and remove nodes and edges through state (`nodes`/`edges` patches) with enter and exit animation.
104. Inline renderer: `$` and `*` inside backticks are literal (parse code spans first); captions render code spans.

Raised later (counting level 3):

105. `expression` widget in lesson quiz mode: the playthrough's `answerCorrect()` must wait for the maths editor loader (or the widget must accept a value while loading) so quiz items are not reported stuck.
106. README-B `vectors`: document drag on heads (origin-based vectors only) and add `points` with labels (A, B, O, M) and `labelPos` for vector labels.
107. `vectors`: tap mode on arrows.
108. Document the derive function set (it already includes acos, atan2, hypot and others) in AUTHORING.md and README-B.

Raised later (first-python level 1), high priority for the programming courses:

109. `code` widget: a `compare: "stdout"` test mode (`{ "stdin": "250\n", "expect": "Return: 5.00%\n" }`, exact or whitespace-normalised) that re-runs the learner's code per test with the given stdin, so `input()` works and printed output is graded; "Run examples" shows what the code printed. Then replace the `_getframe` trick in first-python level 1 tests (l1, l3, l4, review-1, homework-1) with the new mode.
110. `code` widget: show stdout from Run examples under the editor.
111. `boxes`: card width sized to its label (or a `wide` item kind), shared with item 102.

Raised later (terminal level 3):

112. Playthrough: on a `code` screen, wait for "Python ready" before `check()`; never reveal and move on silently; count a null check as a failure.
113. Code widget results header: let long test calls wrap (`.lsn-ic` nowrap inside `.wd-res-h`).
114. After item 109 lands, also convert the `_getframe` tests in terminal l12, review-3 and homework-3 to `compare: "stdout"`.

Raised later (first-python level 2):

115. `player.js` `resetFor`: on Start over and demonstrate reset, restore the authored initial state rather than emptying unset keys (array cells blank otherwise).
116. `table` canvas: inline code in cells (`mode: "code"` monospaced listing with line numbers).
117. `graph`: node `shape` (circle, diamond, rect) and multi-line labels; tap mode on edges.
118. `table` widget: grade text cells (`answer: "True"`, case-insensitive) as well as numbers.

Raised later (first-python level 3):

119. `array`: cells size to their text (dates, `102.50`).
120. Code widget: a fresh working directory per run in the Pyodide file system (files must not persist between runs).
121. Code widget `isclose`: require a real number, not a number-like string.
122. Player: hide "Start over" when the screen has no interactive canvas (choice and code screens with static diagrams).
123. AUTHORING.md section 3: document `compare: "stdout"`, `stdin` and `printed` once item 109 lands.

Raised later (mental level 1):

124. `orderbook`: `spreadValue: false` to hide the computed spread number.
125. `number-line`: controls may bind a free `state.params` name for `derive` (like other kinds).
126. `number-line` arrows: per-arrow `side: "below"` and automatic stacking of overlapping arcs; tidy zero-length arrows.

Raised later (mental level 2):

127. `area`: controls may bind `colSizes`/`rowSizes` entries so a cut can be dragged at true proportions.
128. `grid` `text: "marked"`: a `revealAfterGrade: true` option so tapping does not reveal the product.

Raised later (mental level 3):

129. A `timed` option on `table` widget screens (countdown, live score, lock on zero) for mental arithmetic sets; or a lesson-level link to the Today warm-up with a target score.
130. `area`: group labels (`labels: { "c11-c16": "£5,070" }` spanning cells); `colSizes`/`rowSizes` patchable (same as 127).
131. `number-line`: interval labels keep "a/b" as inline text unless wrapped in `$...$`.
132. `tap-regions` `only`: accept grid set names (`col7`, `row5`).

Raised later (py-found level 1):

133. `bars`: negative values drawn below a zero baseline.
134. `number-line` (and any kind with `setParam`): unknown control names fall back to `state.params`.
135. Prose code blocks: wrap long lines or scroll horizontally; never run under the Copy button.
136. `code` tests: a per-test `setup` line (run before `call`) so tests read cleanly.

Raised later (py-found level 3):

137. `code` tests: `compare: "raises"` with `expect` the exception name.
138. `tree` canvas: honour `params.label` as a title.

Raised later (py-found level 4):

139. Inline code and table cells: `white-space: pre-wrap` so padded output keeps its spaces.
140. `code` widget: a per-test `argv` list in script mode so `sys.argv` code can be graded.

Raised later (py-found level 2):

141. A `refs` canvas kind (or `graph` with patchable edges): names as labels pointing at objects, re-pointed by a state patch, for aliasing and mutation lessons.

Raised later (numpy-pandas level 1):

142. Done by the orchestrator: `drill-worker.js` now calls `loadPackagesFromImports(code)` before each run, so numpy and pandas load on first use.
143. `code` tests: a per-item `budget` (ms) so the first NumPy run is not charged against the 5 s case limit; `compare: "isclose"` element-wise for arrays and nested lists.
144. `matrix` canvas: scale to the column width when the matrices are wide.

Raised later (git level 1):

145. Table cells and captions: render backticks and bold (same as 98 and 104).
146. Fenced blocks: no Copy button on output-only blocks (` ```text ` or no `$` prompt), or place it so it never overlaps the first line.
147. Table cells: keep leading spaces (`white-space: pre-wrap`, same as 139).
148. README-B `series`: marker `i` and `shade` `from`/`to` are 0-based array indices even with `indexFrom: 1`.

Raised later (git level 3):

149. `graph`: lane/row labels (`lanes: [{ "y": 0.3, "label": "local" }]`) and a `dashed` node style for fetched-but-unmerged commits.
150. A small simulated shell for `sh` scripts (or `code` with `language: "sh"` running a tiny POSIX subset in JS) so loop scripts can be written for real; until then shell is prediction-only.

Raised later (git level 2):

151. `ZQ.canvas.merge`: a keyed patch with `null` removes that item from the list (works in explain clones too).
152. `graph`: per-node `r` and pill-shaped label nodes (same family as 99 and 117).

Raised later (sql level 1):

153. `table` canvas: a row-tap mode (`tap: "rows"`) where tapping any cell selects the row id `r{i}`.
154. Choice options: let inline code wrap (same family as 135 and 139).

Raised later (sql level 3):

155. `pair` canvas with two tables: allow full width per side at narrow widths (auto `stack`) and compact column sizing.
156. Code widget: when the starter itself errors before the learner edits, show a gentler "fill in the starter first" line instead of the raw traceback.

Raised later (sql level 2):

157. AUTHORING.md section 3 `code`: note that `Connection.backup()` hangs in Pyodide's sqlite3; copy a database with `executescript("".join(db.iterdump()))`.

Raised later (pytest level 1):

158. `table` canvas: cells and captions through `Z.grade.inline` so backticks and bold render (same as 145).
159. A `console` canvas kind: monospace block that keeps indentation, line ids `l{i}`, tap mode on lines, highlight (pytest output, tracebacks, shell sessions).
160. pytest in the worker: either a built-in `approx`/`raises` helper module injected when `import pytest` fails, or preloading the pytest wheel set with a larger first-run budget.

Raised later (numpy-pandas level 2):

161. Code widget: package loading (`loadPackagesFromImports`) must run outside the per-case time limit, with a "Loading pandas..." line in the results panel (extends 143).

Raised later (pytest level 3):

162. `boxes`: cards shrink but their text does not (overlap); empty containers default to one slot unless `capacity` is set (same family as 102, 111).

Raised later (pytest level 2):

163. Code widget: a hidden `prelude` field (Python run in the learner's namespace before the starter, not shown in the editor). pytest lessons carry an 18-line stand-in `pytest` class above the learner's code and a 100-line runner below; a prelude would hide both and keep the editor for the learner's own code. The stand-in needs `mark.parametrize`, `fixture`, `approx`, `raises(match=)`, `main()`, `outcome(fn=)` and `count(...)`; see `app/content/courses/pytest/l6-many-inputs.json` for the current shape. Resolves 160.
164. `table` canvas: inline code in cells (backticks) shows literally (dup of 158; pytest level 2 removed the backticks as a workaround).
165. `graph` canvas: labels shrink to unreadable sizes when nodes are close or the canvas is short; set a minimum font size and wrap or truncate instead (pytest level 2 widened the layout to work around it).

Content note (pytest level 2): drawdowns are negative fractions (−0.25) so that "drawdown is never positive" holds; py-found Stage 1 returns them positive. Reconcile when either course is revised.

Raised later (plotting level 1):

166. Validator: accept `b{i}` bin ids in hint highlights on a `bars` canvas (README-B documents them; the validator only accepts `x...` ids).
167. `bars` canvas: a bin-width binding (`params.bins` is fixed), so a slider in `canvas.controls` can re-bin a histogram without a `derive` workaround.
168. `series` canvas: an optional title and a date-format param for the ticks (so the canvas can match matplotlib's `DateFormatter` output in a lesson about date formats).
169. Worker: suppress matplotlib's "building the font cache" line in the Run examples output on the first import.

Note (plotting level 1): matplotlib 3.8.4 and its eight dependency wheels were added to the local CDN folder used for sandbox playthroughs; in the browser they come from jsDelivr as usual.

Raised later (plotting level 2):

170. Validator: `b\d+` ids for histograms in `bars` hint highlights and `curve` (plus overlay ids) in the `distribution` pattern (extends 166; the engine highlights them correctly).
171. `series` canvas: a `fill: "below"` option (shade between a line and zero) to match `fill_between`; drawdown lessons approximate it with `shade` ranges.
172. `pair` canvas: a stacked `series` panel at height 190 shows one y tick even with `y` set; keep at least three ticks at small heights.

Content note (plotting level 2): the log axis (l7 trap, homework h2) and the three-panel figure (homework h1) preview level 3's l9-log-axis, l10-panels and l13.

Raised later (limits level 1):

173. `plane`: a drag point with `on: "f"` cannot follow a function listed in `hide` (hidden functions drop out of the evaluator); keep hidden functions evaluable.
174. `plane`: a dragged point that lands exactly on a hole gets NaN and vanishes with its handle; snap onto the continuation through the hole.
175. `plane`: a per-function `holes: [x]` parameter (drawn as an open circle) instead of faking holes with `open: true` points or two pieces.
176. `plane`: tap mode makes every non-drag point tappable; a per-point `tap: false` (or a `targets` list) so decorative points stay out of tap mode.
177. Validator: the "ladder changes canvas kind" warning fires on table-to-plane ladders that are natural in limits; either downgrade it or add a table-and-plane `pair` pattern to the docs.

Raised later (numpy-pandas level 3):

178. Item prose: Markdown `- ` lists do not render in set items (show as literal dashes); route item prose through the same renderer as lesson prose.
179. AUTHORING.md: note that fenced code blocks fit about 54 characters before they scroll sideways.
180. `table` canvas: a `dim` state for rows (like the grid's), so a join explore can show a dropped row greyed rather than blanked.
181. `series` markers: `{value}` labels round to the canvas `decimals`; allow a per-marker `decimals`.
182. Worker: pandas warnings on stderr (`pct_change` with NaN in pandas 2.2) appear in the learner's test output; filter `FutureWarning` lines, or set `fill_method=None` guidance in AUTHORING.md.

Raised later (plotting level 3):

183. `pair` canvas: tap mode on whole sides (ids `left` and `right`) so "tap the misleading chart" is a canvas action rather than a choice widget.
184. `bars` canvas: opt-in `truncate: true` so `yMin` above 0 is honoured (to show a truncated-axis lie directly).
185. `pair` canvas (stacked `series`): a shared-margin option so plot areas line up across panels (currently about 20 px out, from differing tick and line-label widths).
186. `series` canvas: a second y axis (`y2` series list and scale) for the dual-axis trap.

Raised later (limits level 2):

187. `payoff` canvas: a `value` curve (smooth pre-expiry value) and a `tangent` on it, so delta can be taught on the payoff canvas rather than on `plane`.
188. `plane` and `pair`: `trace: true` on a `derive`-driven point leaves a trail, so a slope-tracing explore draws the $f'$ curve as the learner drags.
189. `area` canvas: a `dim` state; and distinguish pre-shaded regions from a tap selection (different fill or hatch) so an `enter` shade is not read as a selection.
190. `plane` tangents: a `labelOffset` so the slope label can be moved away from the point's own label on steep curves.

Raised later (limits level 3):

191. `area` canvas: let `colSizes` and `rowSizes` be patched from state or a control, so a rectangle with growing sides can drive the product-rule picture (built on `plane` polygons for now).
192. `plane` canvas: implicit curves $F(x,y)=0$ and parametric curves as function entries, with `on` and `tangent` support (circles and ellipses are two half-functions, and a dragged point cannot go round; $x^3+y^3=6xy$ is 120 segments).
193. `plane` with `sketch`: a draggable point looks like a sketch handle; give draggable points a distinct look while sketching.
194. `pair` canvas in the Why? sheet: `stack: true` is ignored (sheet shows the pair side by side).

Raised later (integrals level 1):

195. `plane` tap mode: `area` items, `polygons` and `riemann-{i}` rectangles as tap targets by id (only points are tappable now; "tap the shaded regions" uses placed points).
196. `plane` `riemann`: accept a list (left and right sums on one plane); `sumLabel` through KaTeX.
197. `derive`: read nested state values (`riemann.n`) and add a `sum(expr, k, a, b)` function.
198. `plane` `equal: true`: do not widen the x range past the authored bounds on wide viewports (empty negative-x margin on a [0, 1] plot).
199. `playthrough.mjs`: a `--mobile` flag that also captures a 390 px screenshot per screen.

Raised later (integrals level 2):

200. `expression` widget: `upToConstant: true` (grade antiderivatives by comparing derivatives, or strip an added constant symbol), so `+C`, `+c` and `+K` need not be listed in `accept`.
201. `order` widget: `same` groups of interchangeable lines (as `place` has), so independent derivation steps need not be merged to force one order.
202. `derive`: a numeric `integral(expr, a, b)` function, and let an `area` item's computed `{value}` feed captions and points.

Raised later (integrals level 3):

203. `plane`: a function's `domain` should accept parameter expressions (stop a line at $u = b$ as a slider moves).
204. `plane`: keep x-axis tick labels clear of a curve running just below $y=0$ (nudge labels below or add a halo).
205. `playthrough.mjs`: an option to also screenshot each screen's explanation state after a wrong and a right answer (see 199).

Raised later (limits level 4):

206. `plane` tangent `length`: measured along the line in data units, not in x units as the docs say; on steep curves with unequal axes the tangent is nearly invisible. Scale by x, or correct AUTHORING.md and README-B.md (authors use `lengthPx` meanwhile).
207. `expression` widget: the numeric second opinion samples one variable only; two-variable answers such as $a/(2c)$ are unreliable (`0.5a/c` rejected). Sample every free symbol.

Raised later (taylor level 1):

208. `plane`: bindable view ranges (`state.view: { x, y }`) so a slider can zoom in on a curve near a point (the tangent-approximation hook fakes it by rescaling the function).

Raised later (taylor level 2):

209. Live captions: `^` in a caption formula is not a power (unlike curve formulas), so values go silently wrong; either accept `^` in captions or make the validator warn on it.
210. `plane` curve formulas: a partial-sum helper (`sum(k, 0, n, term)`) so Taylor polynomials with a slider on $n$ need no per-term switches (see 197).
211. Table widget beside a compact canvas pushes the table below the fold; allow a `canvas.height` cap or a side-by-side layout on wide screens.

Raised later (taylor level 3):

212. `series` canvas: horizontal reference lines (`hlines: [{ y, label, dashed }]`), for a limit such as $\pi^2/6$ across a partial-sum chart.
213. Controls: a `scale: "log"` slider option (stops at 1, 10, 100, 1000) whose readout shows the value, not the exponent.
214. `bars`: during integration pass 4 a `rebin` edit briefly broke every category bar chart (read `params.bins.width` with no bins); keep a gallery check of a category chart in the pass gate.

Raised later (multivar level 1):

215. `plane`: a contour mode (`{ "contour": "x^2+y^2", "levels": [...] }`) that draws closed level curves without the two-halves gap at vertical tangents (same need as 192).
216. `plane`: a filled heat map of a two-variable expression (colour ramp over the view) as a background layer.
217. `plane` function labels on dense contours get pushed to the plot edge and out of order; place labels along the curve at a chosen x instead.
218. Controls on non-explore screens: allow `canvas.controls` on ladder and problem screens (read-only to grading) so a slice slider can persist through a ladder.

Raised later (multivar level 2):

219. `plane`: `labelAvoid: false` on a function so background contours do not push point and vector labels away (see 217).
220. `derive`: writing one array component (`"g.v.0"`) turns the array into an object; either support numeric path segments or document that the whole vector must be set.

Raised later (multivar level 4):

221. `plane` polygons: vertices may be `derive`-driven points with `hidden: true` (no dots), and a sector or annulus-wedge shape `{ r1, r2, theta1, theta2 }` with curved edges.
222. `plane` areas: a polar region (`r` and `theta` limits) as a shadable area, not only between $y = f(x)$ curves.
223. `plane` area `label: "auto"` reads low when shading stops at the plot edge; integrate the expression to the authored bounds, not the visible ones.
224. `grid`: a live caption or `derive` that reads the current tap selection (running total of tapped cells).

Raised later (vectors level 1):

225. `vectors` canvas: angle marks between two arrows (`angles: [{ a, b, label, right: true }]`), so right angles and the θ arc in the cosine proof need not move to `plane`.
226. Grading two sliders together: a `sliders` widget (or `slider` with `params: [a, b]`) graded as a pair, for "find a and b that reach the target".
227. `vectors` drag: hold a dragged head to a line (`on: "span"` of another vector, or `lockTo`) for projection drags.
228. `vectors` labels: scaled plain-text labels render as "0.6Equity fund"; put a space or the scale in maths before a text label.
229. Long inline KaTeX in `order` lines, Why? text and longform model answers neither wraps nor scrolls on a phone; let an inline maths span overflow onto its own scrolling line.

Content note (vectors level 1): Stage 0 `counting` l9 to l13 already teach arrows, adding, length, dot product as P&L, the cosine proof and beta as a projection. Vectors level 1 uses new numbers and contexts; consider trimming `counting` or framing vectors level 1 as revision-plus.

Raised later (vectors level 3, multivar level 3):

230. Grading bug: `exprEqual` (grade.js) accepts `x` for `\sqrt{x}` because Compute Engine `simplify().isEqual()` agrees at 0 and 1; `5R` passes for `5\sqrt{R}`. Always cross-check numerically at several random points for every free symbol, including with two or more variables (covers 207).
231. Pyodide 0.27.7 NumPy 2.0.2: `np.linalg.solve` and `inv` return nan for an exactly singular matrix instead of raising `LinAlgError`; AUTHORING.md should say `compare: "raises"` cannot rely on NumPy's own singular-matrix errors.
232. `plane`: `implicit` and parametric curves exist in plane.js but are undocumented; document them and add a `levels` option for a contour family of $f(x,y)$ (resolves 192 and 215).
233. `derive` writing an array target (`"g.v": "[...]"`) works but is undocumented; document it (and see 220).
234. Negative numbers in fixed `table` widget cells and numeric `matrix` cells print a hyphen, not a minus sign; format like the table canvas.
235. Live `{{...}}` values inside a typeset matrix cell do not update; allow caption-style substitution in matrix entries.

Raised later (elimination level 1):

236. Bug, `matrix`: the object form of `highlight` (`{ "A": { "rows": [1] } }`) never draws, because the initial `highlight` is `[]` and `ZQ.canvas.merge` treats the object as a keyed-list patch; use a non-array initial value or skip keyed merging when the existing list is empty.
237. `manipulate` widget: a per-state `canvas` patch, so each tapped algebra step can animate the canvas (elimination steps on a `matrix`).
238. `matrix`: an augmented bar (`bar: k`, a separator before column k) instead of two matrices with op "|"; a pivot circle that grows with wide cells; `rowOp` should default to the matrix that holds the rows named.

Raised later (elimination level 2):

239. `plane` point labels substitute `{x}` and `{y}`, so `$\mathbf{x}$` renders as a coordinate; add an escape for literal braces (or only substitute `{x}`/`{y}` outside maths).
240. `vectors` chains: an arrow drawn `from` another arrow starts at that arrow's head measured from the origin, ignoring its tail; resolve the full tail so head-to-tail chains of three or more need no `derive`.
241. `vectors`: a simple 3D projected view (isometric or rotatable) for column spaces and nullspaces in $\mathbb{R}^3$.

Raised later (elimination level 3):

242. `matrix` highlight: with the object form fixed (236), support more than one wash colour (crossed-out row and column in one, the minor block in another), as README-B's cofactor form implies.
243. `plane` polygons: a keyed `enter` patch that adds a new polygon id does not draw on the live canvas (it does in the Why? copy); make live keyed additions render.
244. `plane` polygons: vertex labels that follow derived points, or an "F" glyph, to show orientation flips.

Raised later (vectors level 2):

245. `vectors`: an arrow added by a state patch with a new id draws in black, ignoring `colour`; apply styling to patched-in arrows.
246. Why? modal on phones: wide `$$...$$` or long inline maths widens the whole modal and pushes the diagram off-screen; scroll the maths in its own box as lesson prose does (same family as 229).
247. `matrix`: cell width is estimated from the LaTeX source, so KaTeX entries such as `\cos\theta` overlap; measure the rendered width.
248. `matrix`: row and column headings (`rowLabels`, `colLabels`) for factor-model screens.
249. `vectors`: a matrix-driven transformed grid, unit square and basis arrows whose entries (or an angle and a shear factor) bind to sliders.

Raised later (least-squares level 3):

250. `scatter`: let `derive` read and `setParam` write `line.m` and `line.b` directly (authors bind free params and derive the line, and every Why? patch must then set `params` rather than `line`).
251. `pair` of two `matrix` canvases scales each half until a 2x2 and a 3x3 are hard to read; keep a minimum font size and stack instead (same family as 155, 185).

Raised later (least-squares level 2):

252. `matrix`: size KaTeX cells from the rendered width (`\tfrac{5}{6}` comes out wide and tiny); same root as 247.
253. `vectors`: a vector with no `colour` takes slot i+1, so two vectors can share a colour by accident; document in README-B or assign distinct defaults.

Raised later (least-squares level 1):

254. `drag-point` widget: a line target, or a target checked by an expression (`2*v.x + v.y == 0`), so "drag until the dot product is 0" accepts any point on the orthogonal line.
255. `vectors`: `sumLabel` collides with a vector label when the sum's head coincides with it; offset or suppress automatically.
256. `matrix`: a cell highlight in an explanation patch that also un-hides the matrix does not show in the Why? panel (apply `hide` before `highlight`).

Raised later (eigen level 2):

257. `plane` implicit curves: `dashed: true` draws solid because each marching-squares segment restarts the dash pattern; join segments into polylines before stroking.
258. `drag-point` widget on `plane`: `points()` filters on `drag: true`, so a point without it grades silently as its id; either document that `drag: true` is required or include ids the widget enabled.
259. `scatter`: draw a curve over the cloud (implicit curve for a risk ellipse, or a `points` cloud style on `plane`).
260. `matrix`: a scalar factor outside the brackets (`scale: "\\tfrac{1}{\\sqrt{2}}"`).

Raised later (eigen level 1):

261. Bug, `pair` Why? panel: an `explain.canvas` patch under the active side's key (`{"right": {...}}`) is overwritten because `get()` flattens the active side to the top level and `set()` applies it after the side patch; apply side patches last.
262. `vectors`: `span` should allow two or more lines at once (several eigen-lines as bands); a plain line or segment without an arrowhead; a drag constraint to a line (same as 227, 254).
263. `bars`: value labels for negative or near-zero bars sit on the category label at the baseline; offset them.
264. `matrix`: operators between matrices accept KaTeX.

Raised later (counting-chance level 1):

265. `grid`: the default shade colour (slot 1) is the same blue as `selected`, so a pre-shaded event on a tap screen needs an explicit `colour`; pick a distinct default and document it.

Raised later (eigen level 3):

266. `bars`: a `dim` state (or per-bar `dim: true`) to de-emphasise bars, for "keep the largest singular values".

Raised later (counting-chance level 2):

267. `expression` grading: Compute Engine 0.30.2 cannot parse `\binom` and never equates symbolic factorial ratios (`\frac{n!}{(n-k)!}`); pre-process `\binom{n}{k}` and `n!` into a product form (or a `Binomial` function the numeric check can evaluate) before equivalence testing. Until then, counting answers must be polynomials.
268. `tree`: probability labels on the third level of a tree with 7 or more leaves overlap between neighbouring subtrees; stagger or shrink labels on deep trees.
269. `tree`: let a control drive the number of branches per level (`derive` on `levels` or `branching`), for "options per stage" sliders.
270. `array`: a drag-to-place widget (drag bars between stars) rather than `tap-regions`.
271. Validator: ★ is treated as an emoji; whitelist common geometric symbols (★ ● ■ ▲) used as tokens.

Raised later (counting-chance level 3):

272. `bars`: `yScale: "log"`; or category labels on a `plane` x axis (`xLabels`), so a log-scale chart by category needs no numeric stand-in axis.
273. `plane` expressions and `derive`: `lgamma`, `prod(k, a, b, term)` and a running product over integers (the exact birthday product needs a Stirling workaround now; see 197, 210).
274. Validator: allow the card suits ♠ ♥ ♦ ♣ in prose alongside 271's symbols.

Raised later (conditional level 1):

275. `tree` with the `table` widget: a tree-bound fill mode (tap a branch, type its probability, see it drawn on the branch) rather than values appearing only in the Why? sheet.
276. `tree`: automatic label spacing on 8-leaf and 3-branch trees (same as 268).
277. `grid`: `dim` on blank cells is invisible; hatch or grey the cell background.
278. `playthrough.mjs --shots`: capture after `enter` animations settle (wait for the animation promise, not a fixed 300 ms).

Raised later (conditional level 3):

279. `bars`: a grouped mode (two series per category with a legend) for side-by-side distributions.
280. `derive`: named intermediate values (`let`-style rules evaluated before the others), so a sub-expression need not be inlined into every rule.
281. `table` widget bound to a `table` canvas: let row taps feed counts into a 2x2 tally (tap-to-classify).

Raised later (conditional level 2):

282. `grid`: a population mode (1,000 small dots, groups shaded by count, tap a whole group) for natural-frequency lessons; cells are 24px minimum now, so about 20 columns at most.
283. `number-line`: `scale: "log"` and `"log-odds"` with readouts in the natural unit (see 213).
284. Canvas label font: capital I and lowercase l are indistinguishable ("Ill" reads "III"); use a font with a distinct I, or a serif on capital I in canvas labels.

Raised later (conditional level 5):

285. `derive`: a documented way to look up values by index from a lesson-defined array (`params.data[n]`); authors currently stash arrays under `pair.left.params.params`.
286. `bars` simulation: a documented `filter` (skip a trial when a condition fails) so the trial counter and counts exclude discarded trials.
287. `table` widget: a `%` unit per cell, as the `numeric` widget has.

Raised later (conditional level 4):

288. `tree`: first-level probability labels crowd near the root when branches have different numbers of children; offset each first-level label along its branch.
289. `boxes`: a `size` option for cards (or a door item) so three large items can fill the canvas.
290. `tap-regions`: let `answer` use grid set names (`cross2`), as `only` already does.

Raised later (random-vars level 1):

291. `distribution` canvas: a custom discrete support (`values`, `probs`) and a CDF step mode with open and closed endpoints (CDFs are built on `plane` from one constant function per step now).
292. Bug or doc mismatch: a `slider` widget bound to a `bars` category label moves the thumb but not the bar, while `canvas.controls` honours the same binding; make the widget path match (authors use a free parameter plus `derive`).

Raised later (random-vars level 4):

293. `grid`: a `margins` option (row and column sums computed and drawn outside the cells, revealable by patch, excluded from named sets such as `row1`) for joint tables.
294. `grid`: an editable mode (type into cells) so "fill the product of the margins" need not move to a `table` widget plus a `pair`.
295. `balance` canvas: allow taking a fraction of the unknown from both pans (`E/2`), so $E = 1 + E/2$ can be solved in the natural order.

Raised later (random-vars level 3):

296. `scatter`: a native `rho` parameter or a seeded `sim` option that generates correlated pairs, so a live correlation slider needs no per-point `derive` rules.
297. Validator: warn when a set item gives both `prose` and `prompt` (`prose` silently replaces `prompt`).
298. `bars`: a movable category axis (values as positions) so $aX + b$ can slide along the axis without moving to `plane`.

Raised later (limits-thm level 1):

299. `distribution`, discrete families: x ticks drop to every second integer (or only 0) on narrow ranges; always tick every integer on a discrete support, and keep the range right when a slider changes $n$.
300. `distribution`: a `hypergeometric` family (N, K, n).

Raised later (random-vars level 2):

301. A native `seesaw` canvas (masses at values, draggable pivot graded against the mean) or a `bars` option for a draggable mean marker; the see-saw is built on `plane` polygons now.
302. `series`: bind `reveal` and a marker index to a slider directly, without `derive`.
303. `bars` simulations: allow a trial to return two values (X and Y side by side) rather than stacking two simulations in a `pair`.
304. Done: C++ in the browser. The `code` widget takes `"language": "cpp"` (`js/engine/widgets/cpp-grade.js`, `js/screens/cpp-worker.js`; code.js delegates in one line). Runtime: YoWASP Clang 21.1.4 (`@yowasp/clang@21.1.4-3` on npm, clang and lld compiled to WebAssembly with wasi-libc and libc++), fetched once from jsDelivr (about 26 MB compressed, 102 MB unpacked) or from `app/vendor/yowasp-clang/` when the CDN is unreachable; a WASI preview 1 shim runs the compiled program in a separate worker that is killed on a time-out, so the compiler survives. One compile per Check with a generated harness (one function per case, JSON-like output behind a sentinel, compared in JS); script mode compiles the learner's `main` as it is and feeds `stdin`; `compare: "raises"` matches an uncaught exception type (or a base) or any abnormal exit; `prelude`/`postlude` with `#line` so diagnostics name `main.cpp` lines; precompiled headers for the starter's includes built by a second, short-lived compiler; libc++ debug hardening. Limits: C++17, no `try`/`catch` (a throw always terminates), no files or threads. binji's wasm-clang was evaluated and not used (clang 8 from 2019, demo code, only on GitHub). Validator, playthrough (`--local-cdn` serves `yowasp-clang-21.1.4-3/package/`), gallery (two C++ cards) and AUTHORING.md section 3 (C++ addendum) updated.

Raised later (limits-thm level 2):

305. `distribution`: a `lognormal` family (μ, σ) with shading and median and mean markers; shading bounds that bind to parameters directly (authors use `derive` on `shade.from` and `shade.to` now).
306. `plane` functions: a `zeroOutside: true` option so a density is 0 beyond its `domain` rather than undefined (areas past the end then shade correctly).
307. `distribution`: drag handles on an explore screen without a graded widget (handles turn on only through `drag-point` now).

Raised later (limits-thm level 3):

308. `bars`: a continuous overlay curve (`curve: { expr }`) that follows parameters, so unstandardised sums can be compared against $N(n\mu, n\sigma^2)$ as $n$ changes.
309. `distribution` and `bars`: shade an overlay curve's area from a cut (the continuity-correction strips) separately from the bar wash.
310. `series`: a scaled or log x axis (`xScale`, `xStep`) so long simulations need no thinning to "tens" or "hundreds".

Raised later (markov level 2):

311. `derive`: `matpow(P, k)` and `vecmat(v, P)` functions so a slider on $k$ can drive $\pi_0 P^k$ on `bars` or `graph` for any chain, not only ones with closed forms.
312. `graph`: a per-edge `loopAngle` for self-loops (they always point away from the centroid and collide with neighbour edges on a line layout).

Content note (markov): level 2 writes plain $P$ and $\pi$ to match the course.json objective; the notation rule says bold capitals for matrices. Settle one convention for the course when level 1 lands.

Raised later (markov level 1):

313. `array`: cells never shrink below 30px, so more than about 16 cells clip in the Why? modal; add a `wrap` option or a smaller minimum width.
314. `graph`: a per-node choice of side for the distribution value label (it always draws under the node and collides with downward self-loops; see 312).
315. `walk`: a seeded Markov-chain mode (`states`, `P`, `start`) so state paths can be simulated live rather than precomputed and indexed in `derive`.

Raised later (estimation level 2):

316. `bars` and `distribution`: overlay a fitted curve on a data histogram in one chart (an `exact` curve as a state patch), so a fit need not be a `pair` with misaligned axes (see 308).
317. `plane` and `distribution`: a data-rug option (density sticks at given x values) for likelihood-as-a-product pictures.
318. `plane`: an option to draw the y axis at the left edge rather than at $x = 0$; and keep a long `xLabel` clear of `state.caption`.
319. Docs: on a `pair`, the right side's same-named parameters override the left's in `derive`; document and prefer distinct names.

Raised later (testing level 1):

320. `distribution`: more than one shaded interval (`shade: [{from, to}, ...]`) for two-sided tails, and an observed-value marker line.
321. `bars` simulation: simple local bindings in outcome expressions (or a built-in `tstat(n)` sampler) so a statistic such as $\bar x/(s/\sqrt n)$ can be simulated.
322. `bars`: a rule-driven colour threshold (`state.colours` from one rule, or `highlightAbove: x`) so a slider can recolour every bar beyond a cut.

Raised later (markov level 3):

323. `walk`: `showHits` should count hits per barrier (top and bottom separately); whole-number x ticks (`xStep: 1`); a documented re-seed control (`controls: [{ "reseed": true }]`).
324. `tree`: leaf labels patchable from state (reveal prices in an explanation).
325. `distribution`: document addressing an overlay by id in `derive` (`nrm.params.mu`) or bind overlay parameters to sliders directly.

Raised later (estimation level 1):

326. `bars` simulation: let `sim.outcome` read `state.params` (so a slider on sample size re-runs the simulation) and add `mean(k, expr)` and `var(k, expr)` helpers (an outcome now repeats a 100-value `pick` ten times).
327. Simulations: a "statistic per sample" mode and a running statistic (running mean of the divide-by-$n$ variance), so convergence pictures need not be precomputed `series`.
328. `grid`: a size cap for grids with many cells (a 10x10 grid is about 540 px tall and pushes the question below the fold).
329. Validator: accept `"all"` in a grid hint highlight (the engine accepts it), and overlay ids on a `distribution` hint highlight when the overlay is given in `state`.

Raised later (testing level 2):

330. `distribution`: shade a second region under an overlay curve (α and β at once), extending 320.
331. `plane` expressions: `erf(x)` and `Phi(x)` so power-against-n curves can be drawn as functions.
332. `bars`: a horizontal reference line (`hlines`, as 212 asks for `series`).

Raised later (exams 1.3 and 1.4):

333. `graph` on phones: the canvas draws in a fixed 540px frame so labels shrink to 7 to 8px at 390px width; scale the layout to the viewport and keep the 12px minimum from 165.
334. Code editor on phones: lines scroll sideways at 390px; soft-wrap long lines or shrink the gutter.
335. `playthrough.mjs --why`: cover exam and set items' explanation sheets, not only lessons (see 205).

Raised later (options level 1):

336. `payoff`: tap targets on legs (`strike-{id}`, `breakeven`) so `tap-regions` can ask "tap the strike".
337. `payoff`: a draggable `spot` handle for "drag the expiry price" (only a slider bound to `spot` moves it now).
338. `payoff`: `showTotal: false` to hide the combined line, and a per-leg label position, so several positions at one strike read clearly.
339. `payoff`: a leg option to draw without its floor (`floor: false`) for the "forgot the right not to exercise" picture.

Content note (pytest): level 1 (l4, review-1, homework-1) still uses the pytest stand-in; convert to the shared `postlude` pattern that levels 2 and 3 now use.

Raised later (testing level 3):

340. `plane`: a point with `on: "f"` should stay on its curve when a control or an explanation moves its x (now only while dragged).
341. `plane` and `derive` expressions: `qnorm`, `pnorm` (with 331's `erf` and `Phi`).
342. `bars` sim: `maxn(k, expr)` or a `repeat` helper, and a catch-all category (`"4+"`) so capped outcomes need no `min` trick.
343. AUTHORING.md: document the lesson `code` widget's `solution` field (used by the playthrough).

Raised later (estimation level 3):

344. `distribution`: a `beta` family (a, b) with shading, for posteriors and credible intervals.
345. `plane` reference lines: spread labels apart when two labelled lines sit close (one label vanishes now).
346. A native intervals chart (many confidence intervals from repeated samples with a "count misses" readout); 100 intervals now take 300 `derive` rules.
347. `bars` histograms: bin edges that fall on the data's grid of values put boundary values in different bins than a node check does; document the half-open convention and make it `[lo, hi)`.
348. `number-line`: negative tick labels print a hyphen rather than a minus sign (same family as 234).
   Also raised: review equations L3 to L4

Raised later (regression level 2):

349. `console`: a `compact` or font-size option so 80-column output (a statsmodels summary) shows verbatim (about 60 columns fit at 14px).
350. `scatter` `curves`: a `thin` style or per-curve opacity for bands of resampled fits.
351. Validator: accept `fit`, curve ids and residual ids (`r-p{i}`) as `scatter` highlight targets (the engine renders them).

Raised later (micro level 1):

352. `orderbook`: bid and ask levels as patchable state (add a resting limit order, remove a level), not params only.
353. `orderbook`: a `decimals` option for the footer's average fill price, and a spread readout in pence or basis points (`spreadUnit`).
354. `boxes`: patchable item labels (a card reading "You 200" then "You 300"), and a `row` drop position that is not always the end.
355. `derive`: chained `params.*` rules (a value computed from another computed value) come out wrong in the explanation's copy of the canvas; evaluate rules in dependency order in the Why? copy too.

Raised later (markets level 1):

356. `table` widget: per-cell `byValue` feedback (name a specific wrong value) alongside 287's `%` unit.
357. Controls: a `stops` list for a slider (1, 2, 4, 12, 52, 365) in addition to 213's log scale.

Raised later (regression level 1, trees level 1):

358. `scatter`: marked points that join neither the fit nor the SSE (an $(\bar x, \bar y)$ marker), a second readout (sum of absolute residuals), whole-number x ticks, and a label slot for a second straight line.
359. `tree`: patchable `state.labels` and `state.leaves` (node and leaf values from state and from `derive`), so a slider can relabel nodes live and a learner can fill the tree in place (with 275 and 324).
360. `table` widget: per-cell `wrong` values with their own feedback keys (the `numeric` widget's `wrong[]`), extending 356.

Raised later (markets level 2):

361. `plane`: a percent tick format for an axis (`xFormat: "%"`), and `series` values bindable to a slider (see 302).

Raised later (options level 2):

362. `payoff`: per-leg label position (labels sit at 6% along the range, on the flat part of a call), extending 338.
363. `payoff`: legs as patchable state (quantity, add or remove a leg), so a `place` of legs can build a position live.
364. `place` widget: let placed tokens drive a canvas patch (`onPlace` state), so dropping a leg redraws the payoff.

Raised later (regression level 3):

365. `scatter`: colour points by group (`group` per point with a legend).
366. `plane`: document `derive` targets for `vlines` and `hlines` entries so limits can move with a slider.
367. A canvas that regenerates a seeded residual or return series from a parameter (an AR(1) slider redrawing residuals); none can now.

Raised later (C++ runtime):

368. C++ runtime: the YoWASP sysroot has no unwinder, so `try`/`catch` cannot work (a `throw` ends the program); find or build a sysroot with exception support, or document that the C++ courses teach exceptions by reading and `raises` cases only.
369. C++ runtime: show whatever a case printed before a timeout; add a C++ section to AUTHORING.md section 7 (validation rules); re-check the `bundle.js` file-write patch on any YoWASP version bump.

Raised later (micro level 2):

370. `orderbook`: bid and ask sizes as slider and patch targets (`bids.0.1`), with 352; and a `midDecimals` option so a £50.005 mid is not rounded to the price decimals.

Raised later (markets level 3):

371. `payoff`: stock legs (forwards and shorts) get a draggable entry price (or an `F` marker) and a kink label, so "drag F until the payoff is X" works.
372. `plane` sketch: the x-axis title collision check should include the sketch's own control points.
373. `series`: a step style (or a vertical top-up marker) for balances that jump, such as a margin account after a call.

Raised later (trees level 2):

374. `tree`: a recombining (`binomial`) mode: up-down and down-up paths share a node, step labels on an axis, a price and a value slot per node that `state` patches, `derive` and a `table` widget can fill. Trees 2 draws the lattice with `graph` rectangles by hand instead.
375. `plane`: point labels that show a value (`£{y}`) take a decimals option (`£{y:.2f}`), so a £100 leaf can read £100.00.

Raised later (micro level 3):

376. `orderbook`: `bids` and `asks` as patch, `derive` and control targets, and an optional fair-value row (`fair`, `halfSpread`, `skew`) that sliders bind to, so the learner's own quotes move in the book (extends 352 and 370).
377. `table` canvas ignores `canvas.maxHeight`; a fill-in ladder with a canvas table and a widget table needs a scroll on a laptop.
378. `code` `isclose`: a per-test `tol` (relative or absolute) so a simulation can be accepted within a stated tolerance rather than needing a fixed draw order.

Raised later (options level 3, trees level 3):

379. `payoff`: several `value` curves on one chart (a list for `value`, each with a label), so vega and theta can show two curves; and a plain cash leg, so "short share plus cash" need not be a stock leg with its entry at the strike.
380. Formula language (`plane` curves, `derive`, captions): built-in `erf`, `normcdf` (Φ) and `normpdf`, so Black-Scholes curves and live option values do not need hand-written polynomial approximations (options 3 used tanh, trees 3 a long polynomial).
381. `longform` prompts do not render Markdown tables; either render them or say so in AUTHORING.md section 4.
382. `bars`: the number of categories is fixed in params; let `derive` or a slider change the category list so one bar per tree leaf can follow n.

Content note (trees): l5 and the first screens of l7 grow cash by (1 + r) per step; l6 introduces e^{rΔt} explicitly and l6 onwards use it (checked by the exam 1.7 agent). The second reader for topic 1.7 should check the l5 to l6 handover reads cleanly.

Content gaps (second reader, topic 1.3), to fill in a later gap pass once every course is written:

383. Calculus coverage against the MIT 18.01 and 18.02 exit lines: no improper integrals with an unbounded integrand (integrals l7 promises them), no partial fractions, trigonometric substitution or trig powers, inverse trig functions, related rates, volumes of revolution, arc length, hyperbolic functions; the mean value theorem is used but never taught; multivar has no triple integrals or Jacobian, and Lagrange only in two variables with one constraint. Candidate: an extra level in `integrals` (techniques) and one extra lesson each in `limits` (MVT, related rates) and `multivar` (Jacobian, Lagrange in three variables).

Raised later (ds level 2):

384. `array`: pointers as tap targets ("tap the pointer that should move"), not only the cells under them.
385. `series`: a label size or offset option for `{value}` markers, so ten labelled points fit at 540 px.
386. A compact chart beside a `table` without shrinking axis text (`maxHeight: 180` makes a `series` axis unreadable); a `compact` mode or a wider `pair` split.

Raised later (algo-think level 1):

387. `array`: a built-in step control with a step counter (every stepper is now a slider plus `derive` lookups); re-layout when `cells` changes length (1 to 16 cells drew a stacked column); check that `state.active` set by `derive` shows in the Why? copy (unconfirmed).
388. `plane` with `yScale: "log"`: right-end curve labels drift away from their curves with six curves.
389. `derive` cannot build an object (braces forbidden), so `highlight: {"range": [...]}` cannot be derived; allow a derived object or a `range` shorthand.
390. `table` widget: a numeric-looking text answer is graded as a number ("1" for "O(1)"); add a normalised big-O comparison (strip "O", spaces, case) so typed complexity answers need no `accept` lists.

Raised later (ds level 1):

391. `choice` options: a fenced code block inside an option renders as broken inline code; support multi-line code in options.
392. `boxes`: containers sit in one row and shrink to 60%; wrap onto a second row or offer a grid layout for five or more buckets.
393. `array`: an insert-and-shift action like `swap`.
394. `code`: a per-test time budget (the limit is 5 s times the number of tests, so a quadratic attempt waits 30 to 45 s), a timeout reported against the test that hit it, and a way to count operations for complexity checks.
395. `code`: expose `__learner_source__` to tests always, not only when a prelude or postlude exists.

Raised later (algo-think level 2):

396. `tree`: per-node label and value patches after the drawing opens (to fill in return values call by call), and arrowheads so calls and returns can be told apart by direction (with 374 for recombining).
397. `array` stack mode: frames size to the widest text in any state, not the starting `cells`.

Raised later (graphs-dp level 1):

398. `graph`: an ordered tap mode (`ordered: true`) that grades the sequence of taps and shows badges 1, 2, 3, so BFS and DFS visit orders can be tapped on the graph itself.
399. `graph` pills with `lanes` at 390 px touch each other (with 333).
400. Playthrough: take the desktop screenshot after any `enter` patch has run (about 350 ms), not 300 ms after the screen opens.

Content gaps (second reader, topic 1.4), to fill in the gap pass with 383:

401. Linear algebra against the MIT 18.06 exit line: not taught anywhere are du/dt = Au and e^{At}, similar matrices, complex and Hermitian matrices, the pseudoinverse and Cholesky; vector spaces only informally; the exam has no least-squares code built from the normal equations or QR and no PCA in code. Duplication to cut to make room: elimination l9 repeats vectors l10 to l11 (determinant as area), least-squares l5 is the third pass at projection onto a line.

Raised later (cpp level 1):

402. C++ `code` widget: a per-widget `flags` option (for example `["-Wall"]`) so a screen can show a warning under the editor; the worker compiles without `-Wall` now.
403. C++ `code` widget: several named source files compiled and linked together, so a learner can cause and fix a multiple-definition or undefined-reference linker error (now shown only as console screenshots).
404. Playthrough: the previous screen's "Correct." toast is still visible in the next screen's screenshot (cosmetic; with 400).

Content note (pass 6, item 297): seven homework items have both prose and a longform `prompt`, so the prompt is hidden: sql h3, py-found h4, pytest h2 and h3, plotting h1 and h2, testing h3. Merge each prompt into its prose in the next fix pass for those courses.

Raised later (ds level 3):

405. `array` stack mode: a cell label separate from its value ("i2" above "6"), so a monotonic stack can show indices and values without shrinking text.
406. `graph`: named pointers attached to nodes (`pointers: {slow: "n2", fast: "n4"}`) that move by patch, like `array`'s `pointers`, so linked-list lessons need not patch pill positions and null old edge ids.
407. `manipulate` widget: reject a wrong op in place with its `why` (no dead-end state), halving the state count of stepping screens.

Raised later (graphs-dp level 4):

408. `grid`: a table-fill mode (`params.edit: [ids]`) graded per cell, with the cells a cell depends on highlighted as the learner focuses it, so a DP table can be filled on the grid itself (now a `table` widget under a `grid` that repeats it).
409. `tree`: values on inner nodes (with 396), so backward induction can show V₂ and V₃ on the drawing.
410. `grid`: two-line cell text (a fee and a running total).

Raised later (algo-think level 3):

411. `tap-regions`: a sequence mode that grades the order of taps on `array` cells (with 398 for `graph`); and a widget that grades the order after an `array` drag-reorder.
412. `tree`: stack rows per level or enforce a minimum font size when `maxHeight` caps a deep or wide-labelled tree.
413. `number-line`: intervals as tap targets, not only points.
414. AUTHORING.md section 3: note that `__learner_source__` is visible only in `prelude` and `postlude`, so a "no `sorted`" check sets a flag in a postlude (with 395).

Raised later (graphs-dp levels 2 and 3):

415. `graph`: README-B says edges are directed by default but `graph.js` draws them undirected unless `params.directed` or `edge.directed` is set; fix one or the other.
416. `graph`: edge labels as KaTeX; circle node radius fixed from the first labels (longer labels set later are cut off); a side panel for auxiliary state such as a heap's contents.
417. `tree`: a `state.dim: [paths]` to grey out pruned branches (`collapse` hides and does nothing on a leaf).
418. `grid`: `state.mark` badges sit in the cell corner and `null` in a patch prints "null" instead of removing the badge; offer a centred glyph and treat `null` as removal.
419. `code`: the time limit is 5 s times the number of cases for the whole run, so a slow-but-correct solution cannot be caught per case (with 394); agents now count reads with a hidden list subclass or time inside a test.

Raised later (ds level 4):

420. `tree`: a binary-tree mode: explicit left and right slots (a single child drawn on its side, no ∅ placeholders needed), a tappable root, per-node `highlight` and `shade` (now the whole path from the root), with 374, 396 and 409.
421. `orderbook`: `bids` and `asks` as state patches so a book can step through add, cancel and limit-order messages on one screen; order-id labels (with 376).
422. AUTHORING.md: there is no `build(values)` tree helper; either add one to the Python prelude library or remove the claim from briefs (each lesson defines `Node`, `build`, `to_list` in its prelude).

Content gaps (second reader, topic 1.5), to fill in the gap pass with 383 and 401:

423. Probability against the Stat 110 exit line: missing moment generating functions, continuous joint densities with marginals and independence, transformations and convolution, continuous order statistics, Beta, Gamma, negative binomial, multinomial, chi-square, t and bivariate normal, the law of total variance, Jensen's inequality, the strong law, Poisson process properties, reversibility and MCMC; covariance and conditional expectation only in discrete form. The exam never tests covariance, Poisson, exponential, hypergeometric, lognormal, reflection or absorption, and every item is one step. Duplication to cut: conditional l2 repeats counting-chance l7; counting-chance l9 screens 1 to 5 repeat l3; limits-thm l1 and l2 repeat random-vars.

Raised later (maths breadth pass, task 2b):

424. Done: validator checks `strand` ("quant" or "pure") and `strandNote` (non-empty when `strand` is set; an error without `strand`); rules in AUTHORING.md section 7 and 9. Checked on a scratch copy with four bad cases.
425. Done: "Pure maths" and "Quant" badge (`ZQ.content.strandBadge`, `.strand-badge` in components.css) on Learn course cards, topic chip rows and topic exam chips, the course page, the lesson start screen and the Review exam list; `strandNote` is the tooltip and screen-reader detail; untagged courses and mixed topics show none.
426. Done: setting "Quant path only" (`settings.quantOnly`, You, Settings): `content.stages()` and `courses()` drop pure courses and all-pure topics, so Learn, Today, Review, the mastery map and stage "topics passed" counts skip them. `topic()`, `course()`, `stage()`, `allStages()` and `allCourses()` are unfiltered.
427. Done: Learn shows a topic's `exit` as a "Target" line; a topic exam with no file shows "Not written yet" on Learn and Review (`content.examWritten`); a course with no written lessons opens without error everywhere (routes playthrough).
428. Open (small): stage hours on Learn still show the full curriculum figure with "Quant path only" on, and the Paths view (Stage 2 and 3.2 optional card) is not filtered.

Raised later (breadth briefs 0.6, 1.10, 1.11, markov L5; PLAN task 2b engine item "breadth visuals and complex grading"):

429. Done (engine breadth pass 2, grading): `exprEqual` compares real and imaginary parts at every seeded point when an `i` appears (own complex evaluator over MathJSON; `1/(1+i)` = `(1-i)/2`; `3-4i` and `0` rejected); real-only grading unchanged (1,837 pairs identical).
430. Done: complex-aware `isclose` in the Python harness (`cmath.isclose`, same tolerances, NumPy complex too) and the C++ harness (`std::complex` printed as `{ re, im }`, `expect: { re, im }`, `CHECK_CLOSE` takes complex); defaults kept (rel 1e-9, abs 1e-12), per-case `tol` already existed.
431. Done (plane): `field`, `slopeField` and `trajectory` layers (slider-bound formulas, `normalise`, `colourBy: "magnitude"`, fixed-step RK4 from a draggable point or fixed `starts`, `values()` `<id>EndX` and `<id>EndY` for derive); arrow and step counts capped.
432. Done: the `space` canvas (rotatable 3D in SVG: drag, keys and pinch rotate and zoom; points, vectors, curves, surfaces, spans and planes, fields; slider-bound formulas; depth order by painter's algorithm) and the `complex-map` canvas (a z-plane beside the image of its grid under f(z), slider-bound f, draggable z, `p1.u` and `p1.v` for derive).
433. Done: one `expression` takes a vector or matrix (`(2, -1, 3)`, a `pmatrix`, `\langle\rangle`), compared entry by entry; wrong size returns key `length` with a line.
434. Done: `order` `distractors` (a "Left out" list, keys: distractor ids and `left-out`); `same` groups already existed (item 201).
435. Done (vectors): `state.matrix` (or `transform`) maps every vector not marked `fixed: true`, drags store the preimage (pseudo-inverse when singular), and derive reads `matrix`, `m11` to `m22`, `det`, `trace` and `image.<id>`, and can write `matrix`.
436. Done (walk): overlays `sq`, `ratio`, `bankroll` and `expr` as panels under the walk, average at stopping (`showStopped`, `stopAt`, `drawn`), `lower` and `upper` bindable to sliders, `model: "ou"`, and `values()` for derive.
437. Done: `\min`/`\max` (rewritten to (a+b-/+|a-b|)/2), capital `N` and `D`, and `\epsilon` = `\varepsilon` in expression answers (text fallback too).

Raised by engine breadth pass 2 (the `space` canvas, `complex-map`, grading):

438. `space`: drag in 3D. A draggable point or vector head (held to a plane or an axis, for example the xy-plane at fixed z) with `points()` and `place()`, so the `drag-point` widget works on a 3D point; the camera basis for the ray to plane maths is already in `space.js`.
439. `space`: true 3D arrowheads. Heads are flat screen-space triangles, so a vector pointing at the viewer shows only a dot-sized head; a small cone built from quads would also help depth cues.
440. `space`: exact intersections. Painter's order is per piece, so two large interpenetrating pieces (a plane and a surface cutting through each other's middles) can show a jagged seam; a cut line (plane against surface, level curves, contours on a surface) would fix it and is useful in its own right.
441. `space`: opt-in `wheel: true` zoom and an `autoRotate` camera patch (left out so a wheel does not hijack page scroll).
442. `space`: a `tangent: { surface, at }` shorthand for tangent planes and gradient helpers (authors can build them from `planes` with `through` and `normal` formulas today).
443. `space`: smooth shading. Cells are flat-shaded in 16 levels, so a coarse surface shows its cells; Gouraud shading needs per-vertex colour, so the likely route is more cells within the budget or a bitmap for surfaces only.
444. `space`: highlight glow across interleaved pieces. The glow is a filter per run of pieces, so when other objects sort between an object's pieces the later run lies over the earlier one (cosmetic, seen on a vector lying in a highlighted plane).
445. Done by `complex-map` (item 432): the other half of the 3D item, a z-plane grid beside its image under f.
446. `expression`: a bare `i` is now the imaginary unit, so a real answer that uses `i` as an index or variable is read as complex and both parts are compared. Only `markov/homework-3` does this (`i(20-i)`, `20i-i^2`: identical polynomials, so it still passes); authors should use `k`, `j` or `n`. A warning in the validator for a bare `i` in a real answer would catch new cases.
447. `drill.js` keeps its own Python `isclose`, which compares floats only; it needs the same `cmath` branch if a drill ever returns complex values.
448. `complex-map`: tap mode, a domain restriction on the grid (lines span the whole visible z-plane), curve labels, and a conformal-grid option for unequal units are not built.

Raised later (Today and topic exams):

449. Done: a passed topic exam now counts as tested out. `ZQ.content.topicPassed` and `courseTestedOut` read `S.exams` at call time (no migration, existing passes apply at once); Today, Learn and the course map skip tested-out courses in `currentCourse` unless a lesson is open to resume, falling back to them only when nothing else is left. Exam result copy updated; Due queue and progress figures unchanged.

Raised later (interview plan, engine pass A; the five bullets E1, E2, E4, E5 and E6 of `docs/briefs/interview-plan.md` section f, report `docs/reports/engine-interview-a.md`):

450. Done (E1): per-paper `scoring: { right, wrong, blank }` and `passNet` in `exam.js` (a paper with neither keeps `pass` as a share of the marks). Marks are tallied per paper with `ZQ.mock.tally`; the results page headlines the net score with right, wrong and blank counts and each question's marks; the attempt keeps `net`, `max`, `wrong` and `blank`. Validator rules for the fields.
451. Done (E2): `navigation: "forward"` and `skip: false` on a paper: one question at a time, no navigator, Mark or Back, no jumping ahead, the answer locks on moving on; with `skip: false` the next question opens only after an answer (Enter moves on; Skip appears when skipping is allowed). Short papers warn in the last quarter of the clock rather than the last five minutes.
452. Done (E4): `{ generator: "arith", mix, n, options }` entries in a paper expand to seeded single-choice items (`js/engine/arith.js`, shared with the Today warm-up, which now calls the same `ZQ.arith.problem`). Near-miss distractors: reverse operation, misplaced point, slipped digit. The seed is per attempt (or `#exam/<id>/<seed>`) and stored on the attempt. Generated items never join the redo queue.
453. Done (E5): the mock exam kind `exams/mock-<id>.json` with `style` and `models`, in `exam.js` (start card, papers, checks, result with a score trend), in `ZQ.content.mocks()`, on Review under "Mock assessments" (latest, best, trend, Sit again) and in the You exam history with net scores; exempt from the topic skill-coverage rule; no XP; every attempt kept. `content/exams/mock-sample.json` is the engine sample (not a real assessment).
454. Done (E6, covers 129): `timed: { seconds, lockAtZero }` on a level review file, and `#practice/timed/<seconds>` for practice; a countdown pill and live score in the set header, `ZQ.player.runSet` handle `finish()`, and a summary note when time runs out. Bank decks (E7) will pass the same field to the same set page. Not built: a timed homework, and a timer on lessons.

Raised later (prep tags, brief `docs/briefs/prep-tags.md`, report `docs/reports/engine-prep-tags.md`):

455. Done: prep paths from one file, `content/prep.json` (schema in AUTHORING.md section 10). `ZQ.content.prep*` loads it (listed in the manifest, so no 404) and indexes lesson to paths, a course or level ref expanding to its lessons. Validator checks refs, mock ids, stage and track, the `why` length and copy rules, firm `asOf`, `source` and `reported`, unknown fields, and warns when a firm path is over 12 months old (`--prep <file>` checks a scratch copy). One "Interview prep" chip on a Learn course card and on a course map lesson node, with the stages and firms in the node detail and the chip tooltip. New `#prepare` page (`js/screens/prepare.js`): General, stage and role, or firm; steps with must or should, done, in progress or not yet written, the why line, mocks; "Reported formats, as of <month year>" on firm paths. Linked from Learn and from Review's "Mock assessments"; path names in the Today search. "Quant path only" unchanged; nothing is gated. `content/prep.json` holds only two engine sample paths (`general`, `firm-optiver`); the full mapping is a content pass. Playthrough covers `#prepare` and one deep link per path kind under `--routes-only`, at `--mobile` too.

Raised later (interview plan, engine pass B; items E7 and E9 of `docs/briefs/interview-plan.md` section f and three `tags` bullets, report `docs/reports/engine-pass-b.md`):

456. Done (E7): the interview question bank. `content/bank/<family>.json` (validator: shape, `tags`, `role`, `style`, `source`, `requires`; manifest lists it; `ZQ.content.bankIds()` and `bank(id)`), an "Interview practice" card on Review and the `#bank` deck (`ZQ.select.bankDeck`, `bankStatus`). Each item has its own Leitner schedule in the saved state (`doc.bank`, `ZQ.state.bank`, `bankResult`): 1, 3, 7 then 30 days, a right answer up one box, a miss back to box 1 and due in 1 day. The deck deals due items first, then new ones, one family at a time, and never draws an item whose `requires` lessons are unfinished. Tagged quiz, review and homework items of finished lessons feed the deck under their own uid (cheap: the existing practice pool, filtered on `tags`). Old saves load unchanged (`bank` and `timing` default to empty). `content/bank/sample.json` is the engine sample (ten items adapted from reviews, answers checked twice). Not built: SM-2 with a self-rated ease, folding the weekly problems in, `timed` on a deck, tagged lesson screens in the pool (the redo resolver already reads screens, so it is small), and a bank draw for exam papers (E3).
457. Done (E9): per-item timing. `runSet` stamps `seconds` on each checked result; the exam screen counts the time each question was open. A results line (`ZQ.mock.pacing`) gives the average, the slowest families (by first tag, else first skill) and the items over their `pace`; shown on every set summary and on the exam result, with each question's seconds. Exam attempts keep `itemSeconds`; `ZQ.state.timing.families` keeps n, seconds and over-pace per family from exams, practice and the bank deck. Optional `pace` (positive seconds) on any item, lesson screen or drill, validated. Grading never reads time. Not built: a stored timing history for reviews, redo and homework, a readiness view over `ZQ.state.timing` (E18), and a stopwatch on lessons.
458. Done (the five inbox bullets on `tags`): `tags` is defined in AUTHORING sections 2 and 5 and checked by the validator on lesson screens, quiz, review, homework, exam, mock and bank items and drills (a non-empty list of kebab-case names, no duplicates). The engine reads it (deck and pace line). Not built: a registry of family names to check a tag against (a misspelt family is a valid kebab word); the bank files themselves are the only list.

### Engine pass B: status

- 456 (E7, bank and Interview practice): done.
- 457 (E9, per-item timing and `pace`): done.
- 458 (`tags` shape and documentation): done.

Raised later (interview plan, engine pass D; inbox bullet E12 and the "running ledger" bullet, report `docs/reports/engine-pass-d.md`):

459. Done (E12): the `trade` widget, `js/engine/widgets/trade.js` (a pure game that also runs under Node, plus the widget), over the `orderbook` canvas. Per turn the learner sets bid, ask and size; a seeded counterparty (`noise` with `rate` and `reach`, `informed` with `edge`, `scripted` list of `hit`/`lift`/`none`; a list of them by `turns` range) trades at the quoted price; cards on a `schedule` (text, a `fair` that moves the mark, `reveal` of the hidden value); `limit` cuts an oversize quote and counts a break; `spread` bounds and crossed or locked quotes count breaks; a live ledger (position, cash, mark-to-market, realised, average cost) and per-turn lines; the hidden `value` settles after the last turn; results box with every turn, the counterparty type and each trade's edge. Grade: final P&L against `benchmark` or `band`, then rule breaks against `maxBreaks`; keys `low`, `high`, `limit`, `crossed`, `spread`. Deterministic under `seed` (draws from seed and turn only); `strategy` is required and replayed by the test hook, Show solution and the playthrough. Validator: shape of every field, and the strategy played through the real game (error when it misses the target or breaks a rule, warning when the untouched opening quote already passes). Sample: `content/exams/mock-trade-sample.json`.
460. Done (the ledger bullet): `carry`. A widget with `carry: "name"` stores the learner's value when its screen is checked or revealed (a number, the sliders map, or the trade ledger `{ pnl, position, cash, realised, mtm, breaks, turns, value }`); a later screen reads `{{carry.name}}`, `{{carry.name.pnl}}` or `{{carry.name|fallback}}` in any string of its spec (canvas state, prose, a numeric `answer`); a whole-string placeholder becomes the number. Validator: carry name shape, and a read with no earlier store is an error. In `player.js` (`carryResolve`, `carryReset`, called when a lesson or set starts).

### Engine pass D: status

- 459 (E12, `trade` widget): done.
- 460 (running ledger, `carry`): done.
- Inbox bullets integrated: E12 and the running ledger bullet. The game-theory `play` bullet (rounds against a seeded opponent) names E12 as a relative but is not answered by it and stays in the inbox; the mm-games level 1 and 2 bullets (`table` wrong ids, `sliders` boolean checks, number-line interval drag, log tick separators) are unrelated to E12 and stay.

Raised later (user bug report: Today still showed 0.1 after its topic exam was passed; report `docs/reports/engine-today-tested-out.md`):

461. Done: a part-open lesson in a tested-out course no longer pins Today, Learn or the course map. `currentCourse` returned the saved resume course before the tested-out filter, so any unfinished lesson in a passed topic kept it as the main lesson (and its exam card). New `ZQ.content.resumeStands(resume)`: a resume in a tested-out course counts only if its position was saved after the passing attempt (a deliberate revisit); otherwise the first not-tested-out course from the start stage is chosen, and the exam card follows it. No lesson progress is changed and the lesson stays on Learn. Not author-facing, so no AUTHORING note.

462. Done: `node tools/playthrough.mjs --bank <file>` (repeatable, or `--bank all`). Plays every item of a bank file through the real deck: unlocks the file's `requires`, clears the bank schedule, walks other items to the 30-day box, deals decks, answers each item right from its key (longform: ticks the rubric) and reports pass or fail per item and a total. Covers the inbox bullet "Playing bank items" (Bank sessions 2, 3, 4 and session 1). Not built: `uid` in `ZQ.test.current()` (the flag records each deal by wrapping `bankDeck`) and a wrong-answer pass.
463. Open (inbox, three votes): `ZQ.test.answerWrong(id)` for numeric, choice and expression widgets in lesson and set mode, so a script can route each `wrong` id and distractor to its line (`%` values scaled, `.opt[data-id]` clicked).
464. Open (inbox, four votes): `node tools/validate.mjs --dups <file>`, listing course, exam and bank items that share an item's first tag and parameters or key.
465. Open (inbox, two votes): `choice` with `shuffle: true` in a set page seeds the shuffle from the slot, not the item, so a returning bank item shows the same option order; seed by uid and seen count.
466. Done: removed `content/bank/sample.json`; the routes `#bank` check now reads its counts from the bank files (drawable, locked, unique uids, `bankStatus`) instead of assuming the sample (115 drawable of 200 in 20 files, 85 locked).

### Engine pass C (4 Nov): scope
Sources: `docs/briefs/interview-plan.md` section (f) (E3, E8, E11, E13, E14); `docs/BACKLOG-INBOX.md` sections "Raised later (brief research-int / systems / coding-int, 4 Nov)", "Raised later (fix pass ... brief, 4 Nov)" and "Raised later (topic 3.5 briefs, engine requirements, 4 Nov)"; field shapes in the engine sections of `docs/briefs/research-int.md`, `coding-int.md`, `systems.md`. Reports `docs/reports/engine-pass-c-<a|b|c|d>.md`.
467. Done: `parts` on review, homework, exam, mock and bank items (never quiz). Parts of any widget kind except `longform`, code included; part k+1 opens once part k is checked; credit is parts right over parts; unopened parts count as missed (timed lock settles the open part). Code parts have cumulative tests (`cumulative: false` opts out). Files: `app/js/engine/player.js` (`renderParts`, runSet part handling), `app/js/engine/mock.js` (`tally` credit), `app/js/screens/exam.js`, `app/js/screens/review.js` (set summary, homework marks and draft), `app/js/engine/select.js` (practice filter; `E.parts` now read only for `kind: "paper"`), `app/css/screens/lesson.css`. Validator: `checkParts` (2 to 6 parts, allowed fields, no item-level widget or feedback, no longform part, no code part in bank, quiz refused, merged code tests at most 15, `cumulative` boolean, stage-style `kind` refused). Report `docs/reports/engine-pass-c-a.md`.
468. Done: `draw: [{ from, tags?, difficulty?, n }]` on mock and stage-exam papers (topic exams refuse it), sources `bank/<file|prefix|*>` and `drills/<pack|id|*>`; seeded, family-balanced, unseen items first; attempt keeps `seed` and `drawn`. Drills become `code` items (drill `prelude` maps to widget `postlude` for Python). Files: `mock.js` (`draw`, `seenOf`), `exam.js`, `content.js`. Validator: `checkDraw` plus `verifyDraws` (source exists, pool at least n, warning below 2n), drill `pack` kebab-case. Report `docs/reports/engine-pass-c-a.md`.
469. Done (E14, C-data-cap): `data: { "name.csv": "content/data/<path>" }` on a Python `code` widget (lesson, quiz, review, homework, exam and mock items) and on a drill file. Each file is fetched once (`ZQ.content.dataFiles`, `app/js/content.js`), cached, and written into the working directory before every run, through the existing `files` mechanism in `app/js/engine/widgets/code.js` (before `prelude`, so the learner's code, `prelude`, `postlude`, `setup` and hidden `tests` all open it by bare name). A drill gets it as `spec.prelude` in `app/js/screens/drill.js` (hidden tests are expressions that read the file inside `call`). A closed "Data files in the working directory" panel under the editor shows each file's size and first six lines; `dataPeek: false` hides it (CSS in `app/css/widgets.css`). Cap: 256 KB a file, text (UTF-8) only. Validator rules (`app/tools/validate.mjs`, function `dataFiles`): `data` not a non-empty object; name not a bare file name; name also a key of `files`; path not under `content/data/`, containing `..`, or not an existing file; file over 262,144 bytes; file not UTF-8; `data` on a C++ widget; `dataPeek` not boolean. Checked on every widget the validator walks and on drill files. Report `docs/reports/engine-pass-c-b.md`.
470. Done (C-alloc-check): `allocCheck: true` on a C++ `code` widget gives `alloc_count()` and `reset_alloc_count()` (`app/js/engine/widgets/cpp-grade.js`: `ALLOC_CNT`, `ALLOC_OPS`, `LEAK_COUNTED`). One volatile `int` counter bumped by the global `operator new`, `operator new[]` and their `std::nothrow` forms (which call `malloc`); the counting rule is the brief's (whole program since the last reset or start-up, harness and setup included, `malloc` not counted). With `leakCheck` the leak wrapper's own operators are patched to bump the same counter, so the two coexist (two sets of replacement operators would not link). The unit is compiled with `-fno-builtin` when `allocCheck` is on (added to the worker's flag allow-list in `app/js/screens/cpp-worker.js`; authors cannot write it). Validator: `allocCheck` not boolean or on a Python widget; a hidden `prelude`, `postlude` or `files` source with `operator new` or defining `alloc_count`/`reset_alloc_count`; warning when no test reads `alloc_count()`. Report `docs/reports/engine-pass-c-b.md`.
471. Done (E13, with E13-blocked-lanes and the systems brief requirements): `interleave` canvas (`js/engine/canvas/interleave.js`, `css/interleave.css`; HTML in the canvas wrapper, readable at 390 px in both themes). Fields: `params.lanes` (1 to 3 lanes, 8 steps a lane, 24 in all; `id`, `label`, `short`, `steps`, `regs`), `vars`, `locks`, `outcome` (variables, `"a.r1"`, `{ label, of }`), `endings` (renames complete, deadlock, asleep), `notation` (`words`, `assign`); steps `load add store set fetch-add lock unlock wait notify`, each with an optional `if` expression, or `ops: [...]` run as one step with `text`; `state.schedule` (lane ids stepped: the whole state), `state.outcomes` (`true`, `"found"`), `selected`, `highlight`, `caption`. A lane whose next step is a held lock is disabled and drawn blocked; no steppable lane ends `deadlock` (a lane blocked on a lock) or `asleep` (only sleepers left); a `wait` sleeps until a later `notify`. Tap mode marks steps (ids `a1`, `t1-2`). `values()` for derive: shared values, `ending`, `steps`, `order`, `outcome`, `regs`, `reached`, and the enumeration `outcomes`, `outcomeList`, `schedules`, `complete`, `deadlock`, `asleep` (memoised walk over states, cached per spec). Methods `step`, `play`, `finish`, `undo`, `reset`, `enabled`, `ending`, `outcomes`. Validator rules: lane count and size, ids unique, op and per-op fields, names in expressions, variables and locks exist, reserved variable names, `outcome` entries, `endings` keys, `notation`, `state.schedule` and `enter.schedule` replay legally, `state.outcomes`, enumeration under 200,000 states, unlock-without-lock warning, `tap-regions` ids checked against the step ids; an `explore` screen on this canvas needs no controls. Player: Start over and the tap hint know it. Gallery: five cards. Sample: `content/exams/mock-interleave-sample.json` (`"sample": true`). Files: `js/engine/canvas/interleave.js`, `css/interleave.css`, `index.html`, `js/engine/player.js` (two one-line edits), `js/screens/system.js`, `tools/validate.mjs`, `canvas/README-B.md`, `docs/AUTHORING.md` (section 4 and 7). Report `docs/reports/engine-pass-c-c.md`.
472. Done (E8, with C-drill-patterns): drill library. A drill file may carry `language: "cpp"` (graded by the C++ code widget and `cpp-grade.js`, so the cases are `call`/`args`/`types`/`expect`/`compare`; nested `std::vector<std::vector<int>>`, `std::vector<long long>` and `long long` documented in AUTHORING section 3 and exercised by two sample drills), `pattern` (one slug of a fixed vocabulary, `PATTERNS` in `js/screens/drill-lib.js`, read by the validator), `pace` (seconds), `tags` and `sample: true`. Every drill page shows a stopwatch (pause, restart, pace; amber past the pace) and records its reading with each submit (`ZQ.state.drills.time`, `runs` and `best` on the drill record). `#drill` has pattern, difficulty-range and language filters (kept in `ZQ.store 'drill.filters'`). `#drill/session` (and `#drill/session/<id>` for a set session file `drills/sessions/<id>.json`) sits two drills against one 60-minute countdown with a tab per drill, resume after leaving, auto-close at zero, and a result screen (time on each drill, hidden tests passed, solved) kept with `ZQ.state.drills.session` (`doc.drillSessions`, last 50). A lesson reads the latest session as `{{carry.session.minutes1|minutes2|passed1|total1|passed2|total2|solved|minutes}}`. Files: new `app/js/screens/drill-lib.js`, `app/css/screens/drill-lib.css`; edited `app/js/screens/drill.js` (list filters, stopwatch, options, routing), `app/js/content.js` (`drills()` merges manifest metadata; `drillSessionIds`, `drillSession`), `app/js/state.js` (`drills.time`, `drills.session`, `drills.sessions`, `drillSessions`), `app/js/engine/player.js` (`carry.session`), `app/js/core.js` (pause icon), `app/index.html`, `app/tools/validate.mjs`, `app/tools/playthrough.mjs`, `docs/AUTHORING.md` (sections 3, 5, 7). Validator rules: `language` not python or cpp; `pattern` outside the vocabulary; `sample` not boolean; ids `index`, `session`, `sessions`; a C++ drill checked as a C++ code widget (3 to 15 tests, case shapes, `types`, `compare`, `tol`, flags, budget), empty starter, no `solution`, no example; warning for `fn` on a C++ drill; `CPP_TYPES` now include the nested and `long long` vectors; session files (id is the file name, `drills` exactly two different existing ids, `minutes` 10 to 180, `sample` boolean, unknown field a warning); `manifest.json` lists `drills/sessions/*.json` and gains a `drills` map (language, pattern, pace, tags, sample per file); a sample drill needs no `index.json` row; `{{carry.session...}}` is always allowed in a lesson. Playthrough: `--drill <id>` (repeatable), `--drills`, `--session`; `--routes-only` now also checks the list filters and the session setup. Report `docs/reports/engine-pass-c-d.md`.
473. Done (merge, main session): drill packs reconciled between 468 and 472. `drills/<pack>` in a `draw` matches a drill whose optional `pack` field is `<pack>`, whose id starts `<pack>-` (the 472 id-prefix convention, `ci-`, `rq-`, `sy-`) or whose id is `<pack>`; in `js/engine/mock.js` and `tools/validate.mjs` `verifyDraws`; AUTHORING section 5 drill bullet.

### Engine pass C fix pass (4 Nov): `docs/reviews/review-engine-pass-c.md`
474. Done (review 1, 7): playthrough `drawChecks` `poolOf` matches a drill by id prefix `<pack>-` as the engine and validator do, and counts the expected items with one `used` set across the entries (an item an earlier entry could claim is not counted again). New sample `exams/mock-sample-draw-prefix.json` (draws `drills/sample-cpp`, a C++ pack named by id prefix) fails the playthrough before this and passes after.
475. Done (review 2): `--bank` plays an item with `parts` (kind read from the first part when there is no `widget`; each later part is answered and checked after Continue; the item is right when every part is). `tools/playthrough.mjs` `partsHomeworkChecks` guards a part with no widget. `bank/sample-draw.json` gains `sd-parts` so a mock draw exercises a bank parts item. A scratch non-sample bank file holding it was played through `--bank` (7 of 7) and deleted: a sample bank file is never dealt by the deck, so no committed file can be played by `--bank`.
476. Done (review 3): the homework rule "at least one code item" and "at least one order or expression item" counts the widget kinds of an item's parts (`validate.mjs`, homework block). New sample `courses/py-found/homework-sample-parts-late.json`: its only code is in a parts item; it failed "needs at least one code item" before this.
477. Done (review 4, 6, 7): a drawn drill's item tags are its `tags` then its `pattern` (deduplicated, tags first so the family is unchanged), in `mock.js` `drillItem`, `validate.mjs` `drillTags` and the playthrough pool. `verifyDraws` errors when one exam's entries have `n` summing to more than the different items their pools hold together (the engine shares one `used` set, so a short entry cannot be filled); the engine cannot draw items that do not exist, so it keeps its console warning. AUTHORING says a drawn drill is graded by the code widget, not the drill harness (the typed-result check does not run), which is left as documented behaviour.
478. Done (review 5): in a code part sequence an earlier `cumulative: false` part starts a fresh merge, so a later cumulative part runs the tests from that part on (`player.js` `widgetOf`, `validate.mjs` `checkParts` count). AUTHORING "Code parts" says so, and that only `tests` merge (each code part carries its own `setup`, `prelude`, `postlude`, `files`, `data`). Behaviour changes only for a sequence that uses `cumulative: false` before a later cumulative part.
479. Done (inbox, systems L1 and research-int L1): `partsHomeworkChecks` finds the first item with three or more non-code parts wherever it sits: it answers the earlier items (every part of any item with parts), then the parts item, reads the draft from `ZQHomework.handles()[k]`, leaves that item's last part unanswered and checks the summary row of item k. Regression sample `homework-sample-parts-late` (parts item fourth); `homework-sample-parts` (first) still passes.
480. Done (review 8, 9, 10, 11, 12, 13, 15, 16): text and tooling. AUTHORING: seed fixes a draw only for a learner with no earlier attempt; the Sources bullet names the id prefix; the interleave row lists the op fields and the `wait` rule; the sample list is complete; the bank paragraph no longer says a bank draw is not built; part `id` is documented as accepted and unused (kept so existing files stay valid); the negative-marking effect on an item left at part 1 is stated. `validate.mjs` runs `noteSample` on drill session files (so `samples` and the loader agree) and refuses a real session that names a sample drill. KNOWN_ISSUES line on visible engine samples removed. Backlog 467 to 472 were already marked Done by the merge. The twelve-plus-nine pattern list (review 14) is kept; the main session confirms.

### Engine pass E (4 Nov): prerequisite gating
Source: `docs/briefs/prereq-gating.md` sections 1 to 7; author side `docs/AUTHORING.md` section 11; learner side `app/README.md`. Report `docs/reports/engine-pass-e.md`. No `course.json` carries `requires` yet (the mapping agent adds them), so only the implicit previous-level rule is live in content.
481. Done: data and the met rule. `ZQ.prereq` (new `app/js/prereq.js`): level `requires` (level and lesson references, any course), the implicit previous-level rule, `lessonRequires` (a per-lesson override map at the top of `course.json`), a mock's top-level `requires`. Met by a passed review (`state.reviews[...].passed`, sticky; a review file may carry `pass`, default 0.7), a passed topic exam, a passed stage exit test, a test-out, a grandfathering or derived record in `state.prereq.met`, or (no written review) every written lesson finished. State: `doc.prereq { met, testouts, opened, grandfathered }`, `ZQ.state.prereq.mark/testout/open/grandfather`, `settings.strictPrereqs` (default true). `sync()` records every level found met so nothing relocks, and grandfathers an old save once (all written lessons of a level finished). Files: `js/prereq.js`, `js/state.js`, `index.html`.
482. Done: locking. `lessonLocked`, `levelLocked`, `itemLocked` (lesson, review, homework), `courseLocked`; a finished lesson, an existing review or homework record, and a level opened early are never locked. The routes `#lesson`, `#review` and `#homework` open the locked card instead (`js/screens/lesson.js`, `review.js`).
483. Done: the locked card (`js/screens/locked.js`, `css/screens/locked.css`): Stage, Topic, Course, level or lesson groups with counts, direct first and open, indirect collapsed to one line per stage, "Start here" (earliest missing node whose own references are met), "Test out" on each missing level with a written review (or why not), the met-rule footnote.
484. Done: course map. A locked node has a lock and no "Jump ahead"; its card offers "See what is missing"; Continue goes to the first unlocked lesson, or "See what is missing" when the whole course is locked (`js/screens/course.js`, `css/screens/course.css`).
485. Done: test-out, `#testout/<course>/<n>` (`js/screens/review.js` `mountTestout`, reusing the set page). Up to 6 items from `review-<n>`, seeded by level and try count, passed at ceil(items x pass); a pass marks the level met; a miss lists the lessons to revisit (matched by skill) and waits 24 hours; no XP, no mastery points, no redo entries.
486. Done: Strict mode and the override. You, Settings, Study plan, "Strict prerequisites" (on by default). On hides "Open anyway"; off shows it, records `state.prereq.opened[level]` and You counts "opened early" (`js/screens/you.js`).
487. Done: Today, Learn and Prepare follow the lock. Today and Learn pick only unlocked lessons (`nextLesson` in `today.js`, `learn.js`, `course.js`); Today says in one line when the course it would have chosen is locked and offers "Start here". Prepare marks a blocked step with a lock and its first missing prerequisite, and a mock that names `requires` as Locked; the mock route (`js/screens/exam.js`) shows the locked card. The bank keeps its own lesson `requires`.
488. Done: validator rules for `requires`, `lessonRequires`, a mock's `requires` and a review's `pass` (unknown refs, self reference, earlier stage to later stage, cycles printed, later topic in the same stage, unwritten level or lesson, unwritten implicit previous level, duplicate reference, `requires` on a non-mock exam). Tested with scratch copies of `content/`.
489. Done: Refresh chip. A met level reference whose review has not been taken for 30 days (last review, test-out, topic or stage pass, or met record) shows "Refresh" on the dependent lesson's start screen, linking to that review (`js/engine/player.js`). It never relocks.
490. Done: playthrough. `--lesson`, `--set`, `--exam`, `--all` call `ZQ.prereq.unlock` (or `unlockRefs` for a mock's `requires`) before playing the target; `--bank` and `--drills` are not gated by levels. `--routes-only` gains `gatingChecks`: fresh profile (Stage 0 first lesson open, a Stage 3 level 2 lesson locked with the right card, "Start here" opens, Strict hides "Open anyway"), the override outside Strict, a failed test-out waiting 24 hours, a passed one unlocking, an old save grandfathered, the locked map node, Today with a Stage 3 start. Files: `tools/playthrough.mjs`.
491. Done (fix pass, review finding 1): the Refresh chip is drawn above the lesson's first screen whatever its kind (the strip is prepended to step 0 by `lessonFactory` in `js/engine/player.js`; `titleStep` no longer draws it). Routes check: a met record aged 31 days on a lesson whose first screen is not a title shows `.rf-chip` at 1280 and 390 px.
492. Done (finding 2): a level that is met is open as a place to work. `levelLocked` and `lessonLocked` return false for a met level (a lesson with its own `lessonRequires` entry keeps that list), so its lessons, review and homework open even when its own references are unmet, and the Refresh link never reaches a locked review. Routes check: after a test-out of a locked level its lessons, review and homework are open and `#review` shows no card.
493. Done (finding 4): started levels. `state.prereq.started` (`ZQ.state.prereq.start`) records every level with a finished lesson, in `sync()`; such a level's remaining lessons, review and homework stay open. It never counts as met for dependants and You does not count it. Decision: the brief's "finished work never locks" is read as covering work in progress, because a level a learner was part-way through was open to them before gating. Grandfathering (met) now needs every lesson on the map written and finished. Routes check: one finished lesson keeps the level's other lessons open, level not met.
494. Done (finding 5): `missingRefs` takes two passes, so a listed reference is direct whatever the list order (before, a direct reference reached through an earlier one landed in indirect). Routes check: both orders give the same direct set.
495. Done (finding 3): `requires` at the top of any exam file (mock, topic exam, stage test) is honoured: `js/screens/exam.js` shows the locked card for any exam id and the playthrough unlocks it before `--exam`. The validator no longer errors on a topic exam or stage test with `requires` (still checked, plus a warning that locking it removes the test-out route). No content edited: a content pass adds the lists to the mocks (AUTHORING section 11). Routes check uses a stand-in topic exam with `requires`.
496. Done (finding 6): test-out retakes. The record keeps `seen` (item ids shown on every attempt); a retake draws unseen items first, seeded by level and try, and repeats seen ones only to fill the 6. A review of 12 or more items gives a fully new second paper. AUTHORING says so. Files: `js/screens/review.js`, `js/state.js`.
497. Done (finding 7): a level with no written review is met only when every lesson on its map is written and finished (`fullyFinished` in `js/prereq.js`); a half-written level no longer satisfies its dependants.
498. Done (notes 9a, 10, 11, 12, 13): the validator errors when a level's `requires` names its own lesson; the locked card says "not yet written" for a level with nothing written and hides Test out; Today's "Start level n" reads "See what is missing for level n" when that level's next lesson is locked; the routes gating check compares the card with a closure computed in Node; DECISIONS lists the differences from the brief. Skipped: notes 8, 9b (documented in AUTHORING), 14, 15, 16 (reasons in `docs/reviews/review-engine-pass-e.md`, Fix pass).
499. Done (playthrough fix): the `--routes-only` samples check matches a sample's name only as a whole entry (a line of the page text or a leaf element equal to the name), not as a substring, so a real drill named "Longest run with equal zeros and ones" no longer trips on the sample "Longest run". A genuine leak still fails. File: `tools/playthrough.mjs`.
500. Done (drill failure 4 Nov): the drill page's Python runner (`PyRunner` in `js/screens/drill.js`) ignored the worker's `pkgs` messages, so downloading and unpacking pandas counted against the 5 s run limit; on a slow or loaded machine the model solution of `rq-clean-frame-py` and `rq-group-slopes-py` timed out at the top level ('Python was restarted', every test skipped, shown as 0 of N), while the starter still 'failed'. The runner now pauses the limit during package loading (its own 120 s) and re-arms the 5 s limit when loading ends, as `js/engine/widgets/code.js` has done since item 161. No content changed.

### Engine pass 3.2 (4 Nov): expression grader, `docs/reports/engine-pass-3.2.md`
Source: `docs/reviews/review-briefs-3.2.md` "[Must] engine requirements". Both inbox bullets removed.

501. Done (P32-expr-exp): `prep()` in `js/engine/grade.js` rewrites `\exp`, `\operatorname{exp}` and `\mathrm{exp}` with a bracketed argument (`(..)`, `\left(..\right)`, `{..}`) or one token into `\left(\exponentialE^{(arg)}\right)`, so every comparison (`exprEqual`, `exprEqualUpToConstant`, `exprShape`, the `form` check, exam items) reads `\exp(x)` as `e^{x}` in both directions. The validator warns when an authored `answer` or `accept` contains `\exp`.
502. Done (P32-expr-callhead): `prep()` inserts `\cdot` between a lone Latin or Greek letter (optional subscript or superscript) and an immediately following `(` or `\left(`, so `r(1-x)` is a product, unless the letter is in the new optional `functions: ["f"]` of the `expression` widget (the validator checks its shape). Every comparison and the `form` check also run inside `ce.pushScope()` and `popScope()` (`scoped`, new `ZQ.grade.withParsed`), so a symbol the engine declares while parsing (a function after `f(x)`) is a plain symbol again on the next screen.
503. Done (P32-expr-int): optional `integers: ["k"]` on the `expression` widget (and so exam and bank items). `scalarEqual` and the up-to-constant check in `js/engine/grade.js` sample each listed symbol at six distinct seeded whole numbers from 1 to 9 (own generator per symbol, so draws for other symbols and expressions without `integers` are unchanged); other symbols keep 0.3 to 3, and the usual relative tolerance 1e-9 absorbs the rounding in `\cos(k\pi)`. Validator: error on a malformed `integers`; warning when an `answer` or `accept` has `(-1)^k` or `(-1)^{k..}` and the symbol is not listed.

Status block (engine pass 3.2):
- 501 (P32-expr-exp): done.
- 502 (P32-expr-callhead): done.
- 503 (P32-expr-int): done.

### Engine pass viewports (4 Nov): `docs/reports/engine-viewports.md`
Source: user request to test the real devices (iPhone 17 Pro Max 440 x 956; iPad Pro 13-inch 1032 x 1376 and 1376 x 1032).

504. Done (VP-phone): `--mobile` in `app/tools/playthrough.mjs` runs at 440 x 956 instead of 390 x 844 in every place it is used (shots, drills, gating, Prepare for, routes); screenshot suffix `-440`; messages name the width used.
505. Done (VP-narrow): `--narrow` keeps the old 390 x 844 pass (suffix `-390`) and implies the extra pass on its own.
506. Done (VP-tablet): `--tablet` adds 1032 x 1376 and 1376 x 1032 passes with the same wider-than-window checks (suffixes `-1032`, `-1376`); every pass sets width and height through one `setVp` helper, so the old fixed 844 height is gone.

Status block (engine pass viewports):
- 504 (VP-phone): done.
- 505 (VP-narrow): done.
- 506 (VP-tablet): done.

### Engine pass devices CSS (4 Nov): `docs/reports/engine-layout-devices.md`
Source: user request after the viewport pass (iPhone 17 Pro Max 440 x 956; iPad Pro 13-inch 1032 x 1376 and 1376 x 1032); faults found by items 504 to 506.

507. Done (wider column): `--col` (`css/tokens.css`) is 780px from 768px up (540px below). The lesson, set, review, homework, exam and warm-up columns and every canvas (`.cv { max-width: var(--col) }`) follow it. Prose (`.t-prose`) and Markdown tables inside the column stop at 70ch; canvases, tables, widgets and code use the full width. The lesson verdict chip no longer sits in the left gutter at 1200px and up (the gutter is 250px); it stays above the buttons at every width from 768px. The homework model answer no longer breaks out of the column by 110px. Onboarding and the drill brief keep 540px.
508. Done (code editor): the editor already scrolled sideways inside its own box, but nothing said so, so long lines looked clipped. `code.js` and `cpp-grade.js` set `has-more` on `.wd-ed` while text runs past the right edge (also on resize); `css/widgets.css` draws a 28px fade there. On a phone the lesson, homework and exam scroll areas end 56px lower and use `scroll-padding-bottom: 88px`, so the last editor line and the run output scroll clear of the Check bar.
509. Done (exam result at 440): not a truncation. The result reveals in stages on timers (count-up 900 ms, tiles to 2.1 s) and the playthrough shot waited only for CSS animations, so a shot taken during the reveal showed the score and stamp alone (the 1280 shot read 21 of 30 mid count). `shot()` in `tools/playthrough.mjs` now also waits for `.exm-res.final` (at most 4 s).
510. Done (side tab): the screens navigator (`.proto`, `js/core.js protoNav`) sat at `top: 50%` on the left edge. It now anchors to the bottom-left corner (16px above the bottom edge, safe area respected); on a phone it is a 14 x 32px tab 4px above the bottom, clear of the lesson hint button.
511. Done (set Check button): in a set page (review, practice, redo; `.lsn-set-foot`) the button group is left-aligned with the item's content from 768px up instead of centred.

Status block (engine pass devices CSS):
- 507 (wider column): done.
- 508 (code editor, room under the Check bar): done.
- 509 (exam result at 440): done (timing in the playthrough, not a layout fault).
- 510 (side tab): done.
- 511 (set Check button): done.

### Engine pass devices 2 (4 Nov): `docs/reports/engine-layout-devices.md`
Source: faults left by the devices CSS pass.

512. Done (drill passes): `--drill <id> --tablet` (and any run with two or more viewport passes) threw `ZQDrill is not defined` from the second pass. Not an app fault and not a resize: the first pass solved the drill, the record persists, and a solved C++ drill reopens on Continue (`submit()` leaves the page when the code equals the verified code). The second pass set the same model solution, so its Submit navigated to the drill list and the test hook went with the page. `drillOne` in `tools/playthrough.mjs` now deletes the drill's record and per-drill state before opening it, so each pass starts unsolved.
513. Done (tall plane): `css/screens/lesson.css` caps a `plane` canvas at `max(300px, 46vh)` in landscape from 768px up when the author set no `canvas.maxHeight`; the picture scales down, centred, so the question stays in view.

Status block (engine pass devices 2):
- 512 (drill passes): done.
- 513 (tall plane): done.

## Engine pass 3.2 (expression grader, D)

Source: `docs/reviews/review-pdes.md`, worst finding (`pdes/l2-heat-equation` screen 5).

514. Done (P32-expr-D): `prep()` in `js/engine/grade.js` rewrites every capital `D` and `N` outside a command name and outside `\mathrm{..}` style groups to `\mathrm{D}` or `\mathrm{N}`, whatever follows (before it only a lone one, standing alone or before `(`, was rewritten). `4Dt`, `tD` and `\sqrt{2Dt}` are now products. A screen lists `"D"` or `"N"` in `functions` to keep the operator reading before a letter. Documented in `docs/AUTHORING.md` section 3. Report: `docs/reports/engine-pass-3.2.md`.

Status block (engine pass 3.2, D):
- 514 (P32-expr-D): done.

## Validator pass (per cent keys)

Source: `docs/reviews/pct-keys-scan.txt` (37 numeric widgets with `unit: "%"` stored the per cent, not the fraction).

515. Done (per cent keys): `tools/validate.mjs` (numeric case) errors when `unit: "%"` has a key or `wrong` value above 1 in absolute value and `accept` shows that number followed by `%`, and warns for any other such key unless the widget has `"over100": true`. `tools/playthrough.mjs` (`pctWidgets`) also types, for each such widget in a lesson, answer x 100 with and without `%` plus the single per cent figure in `accept`, and fails the lesson if any is not graded right. Documented in `docs/AUTHORING.md` section 3 (numeric).

516. Done (per cent leading figure): `tools/playthrough.mjs` (`pctWidgets`) and `tools/validate.mjs` (numeric case) read only the leading figure of `accept` (the first number, before any colon, followed by `%`); the extra typed form is skipped otherwise (fixes a false alarm on measure-prob l11 screens[8], "250: 1% a day for 250 days"). The validator error now also covers keys at or below 1: leading accept figure followed by `%` equal to a non-zero key (key 0.63, accept "0.630%: ...", should be 0.0063). Documented in `docs/AUTHORING.md` section 3 (numeric).

517. Done (per cent representative figure): item 516 typed the leading accept figure, which fails correct keys whose accept shows working first (limits-thm l9 screens[8]: "$2\\% / \\sqrt{2000} \\approx 0.0447\\%$", key 0.000447). `tools/playthrough.mjs` (`pctWidgets`) now types the figure after the last `=` or `\\approx` if its hundredth is within tolerance of the key, else any figure whose hundredth is, else the leading figure (which then fails, as before). `tools/validate.mjs` (numeric case) takes the figure after the last `=` or `\\approx` when followed by `%`, else the leading figure, as the figure compared with the key. Still skipped unless the leading figure is followed by `%`. Documented in `docs/AUTHORING.md` section 3 (numeric).

Status block (validator pass, per cent keys):
- 515 (per cent keys): done.
- 516 (per cent leading figure): done.
- 517 (per cent representative figure): done.

## Engine pass (C++ freed-memory harness)

Source: `docs/BACKLOG-INBOX.md`, "Raised later (cpp L5 brief, 5 Nov)".

518. Done (C-poison-quarantine, Must): in `js/engine/widgets/cpp-grade.js`, every `allocCheck` and `leakCheck` unit now uses one operator set (`allocCheck` alone no longer has its own bare-`malloc` operators). A block has a 16-byte header with magic, kind and size; `delete` fills the block with 0xDD, marks the header freed and never releases it (quarantine, capped at 64 MB, then plain `free`). A second `delete` of a quarantined block prints "Memory error: a block was deleted twice." and exits 1, in `allocCheck` alone too; `leakCheck`'s `put` no longer reads a freed header. Leak reporting stays off for `allocCheck` alone. Documented in `docs/AUTHORING.md` section 3.

519. Done (C-free-count, Should): `allocCheck` adds `free_count()` (non-null deletes since `reset_alloc_count()`, which resets it) and `live_blocks()` (never reset). `tools/validate.mjs` forbids defining them in hidden sources and counts a read of any of the three as using `allocCheck`.

520. Done (array ranges doc, Should): `highlight.ranges` for the `array` canvas documented in `app/js/engine/canvas/README-B.md` (shape from `array.js`: `{ range, label, colour, id }` or a bare pair).

Status block (engine pass, C++ freed-memory harness):
- 518 (C-poison-quarantine): done.
- 519 (C-free-count): done.
- 520 (array ranges doc): done.

521. Done (PLAN 2c item 3, N01): result provenance. Rows carry `how` (`auto`, `self`, `external`); `rate()` keeps self rows out of `skills[s]` (they go to `state.selfMarked`), no MP or item XP from them; You shows a "Self-marked" block; prerequisite met reads `passedAuto` (exam attempts and reviews) and ignores self rows and checks; old saves migrate (see AUTHORING.md section 13). Playthrough `--routes-only` has a provenance check. Report: `docs/reports/engine-pass-provenance.md`.

Status block (engine pass, provenance):
- 521 (result provenance, N01): done.

522. Done (PLAN 2c item O1): `app/tools/merge-wave.sh <branch>...` merges worktree branches by the DECISIONS "Parallel worktree merges" rules (union of `drills/index.json` by id, both sides of `BACKLOG-INBOX.md`, `PROGRESS.md` and report or review markdown, newer side of a review file, anything else aborts that branch as UNRESOLVED), scans the merge for conflict markers, runs the validator, stages `manifest.json` and commits. The last lines are one status per branch, `validator: N errors` and OK or FAIL. `app/tools/test-merge-wave.sh` is the acceptance test (two branches, conflicts in all three named files): PASS.

Status block (engine pass O1):
- 522 (merge-wave.sh, O1): done.

## Engine pass O2 (recurring finding classes as validator warnings)

Source: PLAN 2c item O2; `docs/reviews/session-operating-model.md` 2.2.

523. Done (O2-long-sentence, O2-long-explain): `tools/o2-rules.mjs`, run by `tools/validate.mjs`, warns on sentences of 20 words or more in learner-facing strings and on explanations of more than three sentences.

524. Done (O2-unshuffled-numeric): warns on interval or ordered-numeric `choice` and `multi` options without `shuffle: true`.

525. Done (O2-no-slip): warns on numeric distractors (choice options, `numeric` `wrong` entries) that match no common slip, no given number and carry no slip note.

526. Done (O2-prose-prompt): warns when `prose` and a `prompt` are both present, or the `question` repeats the prose word for word.

527. Done (O2-explain-answer): warns when `explain.text` never states a numeric key (tolerance and common formats allowed). `tools/test-validate-o2.mjs` runs a bad and an ok fixture per code; counts are in `docs/reports/engine-pass-o2.md`.

Status block (engine pass O2):
- 523 (long sentences, long explanations): done.
- 524 (unshuffled numeric choices): done.
- 525 (distractors with no slip): done.
- 526 (prose and prompt): done.
- 527 (explain against answer): done.

## Engine pass, item 4 (met rule rewrite)

528. Done (PLAN 2c item 4, N02, N03, F05.1 to .4): met rule rewrite. (1) Review pass fallback 0.8 (`prereq.js` `PASS`, `state.js` `REVIEW_PASS`, matching MASTERY); the review files' own `pass` is written by the main session. (2) `SKILL_FLOOR = 0.7`: a review pass meets its level only when every skill tagged on its items is at the floor over the attempt's auto rows and `skills[s].seen > 0`; the review record keeps `essential`, `bySkill`, `passBySkill`; test-out applies the floor to the skills it drew. (3) `REVEAL_CAP = 0.25`: `state.lessonCounts` (lesson records now keep `revealed` screens and `gradable`) gates `lessonDone`, `lessonMet`, `fullyFinished` and the progress figures; finished lessons stay unlocked and a replay clears the count. (4) Topic and stage exam passes meet a level only when one passing attempt's `bySkillAuto` (new on exam attempts) covers every essential skill at the floor (`content.essentialSkills`, `loadEssentials`). (5) `quizFinished` always queues misses. Tests: `app/tools/test-met-rule.mjs` (10 of 10). Report: `docs/reports/engine-pass-item4.md`.

Status block (engine pass, item 4):
- 528 (met rule rewrite, N02, N03): done.

## Engine pass, item 5 (performance tasks)

529. Done (PLAN 2c item 5, N07): the performance-task kind. (1) An item in a level's homework (or review) carries `"performance": "code" | "derivation" | "aloud" | "data"`, built on `code`, an empty-box `longform`, a timed `longform` with follow-ups, and a `numeric` or `longform` that reads a data file; `app/tools/perf-rules.mjs` holds the shapes and the verb rule, and `validate.mjs` applies them (`perfItem` per item, `perfLevel` per level). (2) The verb rule reads the lesson files' `objectives`: 111 written levels match (Stage 0: 4, Stage 1: 63, Stage 2: 22, Stage 3: 22). (3) `app/tools/perf-pending.json` grandfathers those 111 (`node tools/perf-pending.mjs --write | --prune`); a matched level without a task and not on the list is an error, a listed level with a task warns "remove from perf-pending". (4) Met hook: `state.perf["course/L<n>"] = { item, kind, how, at }` written by `ZQ.state.perf.pass` (called from `homeworkSubmitted` and `reviewFinished` for rows carrying `perf`); `manifest.perf` tells `ZQ.content.perfOf` which levels need one; `ZQ.prereq.derivedMet` and a `testout` met record need `perfPassed` as an extra AND; the locked card and the test-out note say so. (5) Engine support: longform `seconds` (aloud clock) and `followUps`, a data panel (`ZQ.widgets.dataPanel`) on `numeric` and `longform`. (6) Tests: `tools/test-validate-perf.mjs` (33 cases under `tools/fixtures/perf/`), 6 new cases in `tools/test-met-rule.mjs`. Documented in AUTHORING sections 5, 7 and 11; report `docs/reports/engine-pass-item5.md`.

Status block (engine pass, item 5):
- 529 (performance tasks, N07): done. Pilots (one level each in coding-int, ito, proof, research-int) remain for a content agent; the main session prunes perf-pending as tasks land.

## Engine pass, performance pilots (`docs/reports/engine-pass-pilots.md`)

Numbered from the 16 inbox bullets under "Raised later (... perf pilot)". 530 to 533 coding-int, 534 to 537 research-int, 538 to 541 proof, 542 to 545 ito.

530. Done: `playthrough.mjs --set` plays the starter of every `performance: "code"` homework item and fails if it passes (Python and C++ comment suffix).
531. Done: after a homework holding a performance item, the set playthrough asserts `state.perf["<course>/L<n>"]` exists with how auto or self.
532. Done: "Performance task, needed for the level" tag in the item header, "Performance task" in the overview list, a start-card line, and "Performance task passed / not passed" on the result row and verdict (also covers 539 and 543).
533. Deferred: per-case run time in the code widget and playthrough. Needs the worker to report per-case seconds; not cheap, no author blocked (CPython and Pyodide timings are the workaround).
534. Done (Must): Mark my answer skips the text check when the widget's `ready()` is true (an aloud item); ordinary longform keeps the guard. The set playthrough now clicks the real button, checks an empty box is refused on written items and accepted on aloud, and fails on the old bug (verified by reverting the fix).
535. Done: an aloud longform labels its box "Your notes (optional)" with a notes placeholder.
536. Deferred: a follow-ups step after the answer with the clock restarted, before the model opens. A new phase in the widget and its restore path; the content workaround (follow-up answers last, under a heading) holds.
537. Deferred: storing the aloud clock reading on the result row. Needs a widget-to-result field through `grade().detail` and the state schema; the rubric time line is 1 of 10 points.
538. Done (warning only): the validator warns on `$` in a homework, review or exam item `title`. Typesetting titles deferred (the header is uppercased text; 8 files still carry `$`, for content to reword).
539. Done: see 532.
540. Done: start card reads "Items 9 and 10 are written. You mark them yourself" for more than one longform item (also covers 542).
541. Done: `--shots` takes a `-marked` shot of each longform item after the real Mark my answer click (also covers 545).
542. Done: see 540.
543. Done: see 532.
544. Done: longform rubric rows take `"required": true`; the self-mark fails without it; validator checks the type and warns if every row is required. Scratch cases (a string `required`, all rows required, `$` in a title) run on a scratch copy of the content: error, warning, warning as expected.
545. Done: see 541.

Status block (engine pass, performance pilots):
- 530, 531, 532, 534, 535, 538 (warning), 540, 541, 544: done. 533, 536, 537: deferred with reason above. 539, 542, 543, 545: done as duplicates of 532, 540, 541.

## Engine pass, item 6 (holdout and resit integrity; `docs/reports/engine-pass-item6.md`)

546. Done (PLAN 2c item 6, F05.6): the draw is unseen-first across the whole pool, not within a family only. Seen is a drill verified in the library or an item drawn in an earlier attempt (`ZQ.mock.seenInfo`, `seenLabel`); never-seen items come first, then the least recently seen (a library solve is older than any sitting), families balanced inside each tier. A seen drawn problem shows "Previously seen: solved in the drill library" or "sat on <date>" on the paper, the start card and the results, and the attempt stores `seen`. The library stays open. Evidence: `playthrough.mjs --exam mock-oa-code` (holdout check: all 8 drills verified gives the label on both problems; five fresh sittings draw 8 distinct problems, then the label says "sat on"). Content: `tools/apply-item6-content.mjs` sets mock-oa-code `pass` to 1 and rewrites its description (mark illustrative, new behaviour).
547. Done (F05.7): `versionOf` on fixed mock versions. The Prepare page groups `<base>-<n>` under the base mock ("Version 1, 2, 3", next unsat first); prep.json keeps naming the base only (readiness-sums needs that). Validator errors: bad or missing `versionOf`, version number below 2, base named by no prep path. Evidence: `tools/test-validate-versions.mjs` (5 of 5), a Prepare check in `playthrough.mjs --routes-only`. The same script adds the field to the four `-2` and `-3` files.
548. Done: `ZQ.prereq.examLocked` ignored advisory references (role-optional courses), so mock-oa-code showed a locked card with "0 things to finish" to a non-developer profile; it now uses `blocking()` as levels do.
549. Done (decision on review-perf-pilots Q1): a performance task gates met only when its level is rule-matched. The validator writes `"gates": true` on the manifest `perf` row of a matched level; `ZQ.prereq.perfNeeded` returns null without it; the homework page says "practice only" for such a task. proof/L3 `h-prove-cube-minus-n` no longer gates. Evidence: `test-met-rule.mjs` 17 of 17 (one new case), `test-validate-perf.mjs` 33 of 33. Needs `node app/tools/validate.mjs` once to regenerate `content/manifest.json`.
550. Done (inbox, main session P, 5 Nov; number taken by the shard pass while another agent numbers in parallel): `playthrough.mjs` for long runs. `--shard i/n` (1-based, validated; a malformed value is a usage error) keeps the items of the full ordered list (lessons, then sets, then exams) whose zero-based index % n === i-1, prints `shard i/n: K of N items`, and the routes and their checks run in shard 1 only (so `--routes-only --shard 2/4` has nothing to run and passes; it does not shard the route checks). `--list` prints the item ids of the run (lesson/, set/, exam/) without a browser. Each lesson, set and exam runs under a guard: when it throws "Target page, context or browser has been closed" (or the browser `disconnected` event fired) Chromium is relaunched with the same options and routing, setup is redone on the fresh profile, and the item is retried once; an ordinary failure is never retried. The summary prints `browser relaunches: R`. Test hook: `ZQ_TEST_CLOSE_AFTER=k` closes the context after the k-th item. Evidence: 1/n..n/n partition the 1584 items with no overlap for n of 1, 2, 3, 4, 7 and 400; `--all --shard 37/400` green; with the hook the next item failed, relaunched once and passed.

Status block (engine pass, item 6):
- 546, 547, 548, 549: done. Content scripts and manifest regeneration are for the main session (commands in the report).

Status block (engine pass, playthrough shard):
- 550: done. `--shard i/n`, `--list`, browser relaunch with one retry and `browser relaunches: R` in `app/tools/playthrough.mjs` (usage text updated). Report `docs/reports/engine-pass-shard.md`.

## Engine pass, item 7 (dependency rationale; `docs/reports/engine-pass-item7.md`)

551. Done (PLAN 2c item 7, F02): `requires` entries may be `{ ref, why, gate }` as well as strings, in level `requires` and `lessonRequires` (exam files stay strings). One normaliser in `js/prereq.js` (`entryOf`, `entriesOf`, `refsOf`, `whyOf`; also loadable from node); `levelRefs`, `lessonRefs` and `examRefs` return gating strings, so `engine/select.js` and `engine/mock.js` (which read item `requires`, always strings) are unaffected; `screens/exam.js`, `screens/prepare.js`, `tools/readiness-sums.mjs`, `tools/census.mjs`, `tools/validate.mjs`, `tools/closure.mjs` and the playthrough 7d block use it.
552. Done: `why` shows as one line under each missing prerequisite on the lock card, on the Learn node card and on the Prepare step. `gate: false` is a diagnostic: never locks, shown as "Check first: <name>" with the reason and a link to sit that level's review (lock card, lesson start, Learn node card). `ZQ.prereq.diagnosticsFor`, `diagnosticsForLevel`.
553. Done: validator rules for entries (unknown keys, `why` one line, under 20 words, no em-dash, `gate: false` needs `why`, boolean `gate`) and a warning per cross-course entry without `why` (error with `--strict-why`); prints `Requires: N cross-course edges, M without why` (248 of 248 at HEAD). Scratch cases: `tools/test-validate-why.mjs`.
554. Done: route limitation. `ZQ.prereq.routeLimits*` walks the gating closure; Learn course card, Learn node card, lock card, lesson start and Prepare (step and path header) show "Route limited: <course> unwritten" per course. The `--routes-only` gating block (7d2) checks the engine list against one computed from `course.json` and the lesson files for every course, and the Learn card for pdes.
555. Done: `tools/closure.mjs` (`--role`, `--target`, `--json`, `--edges`, `--proposal-template`); reproduces trader superday 107 levels, 35 courses, 470 lessons (`--target mock-superday-trader`). `census.mjs` summary line gains the cross-course edge and no-why counts.

Status block (engine pass, item 7):
- 551, 552, 553, 554, 555: done. Content applies the `why` entries (proposal template) and may then switch the validator to `--strict-why`; the static `limited.pdes` entry (generated by readiness-sums from docs/readiness.md) can go once nothing reads it.

## Engine pass, items 10 and 11 (duration honesty, workload single source; `docs/reports/engine-pass-items10-11.md`)

556. Done (PLAN 2c item 10, F07): lesson `session` (`short` default, `workshop`, `project`); validator checks the enum and that `minutes` fits (short 5 to 20, workshop 20 to 90, project 60 to 240, the brief's ranges: the data has workshops of 25 to 60 minutes and no project). The old 10 to 15 rule is gone. `manifest.json` gains `sessions` (workshop and project lessons with minutes).
557. Done: one duration matcher, `tools/duration-prose.mjs` (five variants, rates and offsets ignored, under 20 minutes ignored, first two screens), used by the validator as warning `duration-prose` when the stated time differs from `minutes` by more than 5; `tools/duration-prose-ignore.json` names the ten false positives; `node tools/duration-prose.mjs --all` reports counts by variant; pattern and false positives in AUTHORING section 1; `tools/test-validate-session.mjs`.
558. Done: `tools/apply-item10-content.mjs` (idempotent, text edits only, explicit list of nine true hits, refuses an undecided hit, regenerates `readiness.json` and its md blocks). For the main session to run.
559. Done: cards show workshop length: the lesson start screen (title screen and the course page's lesson sheet), the course page lesson row, and the Learn course card ("Workshop, 60 min", "6 workshops, 25 to 50 min"; also in the card's accessible name). `ZQ.content.sessionOf`, `courseSessionLabel`.
560. Done (PLAN 2c item 11, F09): `app/js/hours.js` (`ZQ.hours`, loadable from node): hours per lesson, level, course, topic, stage and role sums, one weight rule (short 1, workshop or project `minutes / 14`); `readiness-sums.mjs` generates `readiness.json` through it with no figure moved on today's content.
561. Done: a stage's hours are derived (sum of topic hours) at load in `js/content.js`; the stored field is ignored (validator warns, no longer requires it). Learn stage cards, header and "about N months" (now `ZQ.hours.months`; the hard-coded 8, 21, 12, 6 are gone) read it; Prepare paths show no hours.
562. Done: `tools/apply-item11-content.mjs` removes the stage `hours` lines from `curriculum.json` (idempotent text edit).
563. Done: `tools/curriculum-hours.mjs` (`--write`, `--check`) generates the hours block in `docs/curriculum.md` and checks its prose figures; `census.mjs` reads the derived stage hours (last line `Hours: stored stage total 3695, summed topic total 3695, gap 0`) and adds a legacy-field line.

Status block (engine pass, items 10 and 11):
- 556, 557, 559: done. 558 and 562: scripts written, not run on `app/content/` (commands in the report).
- 560, 561, 563: done. Topics 3.2 and 3.4 still store 0 hours; the derived figure from lesson minutes is reported, not stored.


## Engine pass, item 8 (independent capstone; `docs/reports/engine-pass-item8.md`)

564. Done (PLAN 2c item 8, F06, N08): `content/capstones.json` (optional; absent means no records) loaded by `js/content.js`; `ZQ.content.readiness.roleState(role)` returns required levels met (every level of the role's required courses, by `ZQ.prereq.levelMet`), the record and `ready`; `readiness.verdict(role)` is the only source of the word "ready" for a role, "Ready" only with all levels met and a complete record (`external: true`, repo, reviewer, date non-empty, `rerun: pass`), else "Not ready: capstone not recorded" or similar. `readiness.capstone`, `capstones`, `capstoneComplete`.
565. Done: validator rule via `tools/capstone-rules.mjs`: unknown role, unknown field, wrong type, duplicate role, `external: true` with a blank repo, reviewer, date or rerun, malformed repo URL or date, researcher `project` other than `momentum-rep` without `equivalentOf: "momentum-rep"`. A missing file is not an error. `tools/test-validate-capstone.mjs` (17 cases).
566. Done: You card "Capstone" (`data-card="capstone"`), one read-only block per role, the learner's role first, says the reviewer fills `content/capstones.json`; stacks at 390 px.
567. Done: per-exam "% ready, from your mastery map" (Today exam card, Review card and ring label) relabelled "Mastery map estimate: N%." because it is an estimate for one exam, not a role verdict. Today shows no role verdict.
568. Done: a verified `oa` drill (`state.drills` record `verified`) counts toward the code performance task of the coding-int level it maps to, in one place (`perfPassed` in `js/prereq.js`, via `content.perfDrillsFor`). Mapping: a drill with pack `oa` (or id `oa-...`) and `course`, to its `level` field if present (drill file or index row; the validator checks it and copies `pack` and `level` into `manifest.drills`), else the lowest level of its course with a gating code task (coding-int L1 today). Content needs no field today; add `level` to an oa drill only to map it elsewhere.
569. Done: `tools/test-capstone.mjs` (9 tests: not ready without record, ready with one, incomplete record, verified and unverified oa drill, other drill or task kind, explicit level); playthrough `--routes-only` capstone check (fresh profile has no ready role, Today clear, You card renders, no sideways scroll). `docs/AUTHORING.md` section 15.

Status block (engine pass, item 8):
- 564 to 569: done. Main session: write the five empty records in `content/capstones.json`, regenerate `manifest.json` (adds `pack` to drill rows).


## Engine pass, tooling (`docs/reports/engine-pass-tooling.md`)

570. Done: `mock-sample-draw` timed check flake. Cause was in the check, not the engine: a mock that draws its items can open on an item with parts, and the check expected a whole-item score of at least 1 because it only read the file's own items (a drawn paper has none) for "parts first". With that item the sitting scores 0 whole items, with partial credit. `tools/playthrough.mjs` now records a drawn first item with `parts` (`drawnParts`) and allows 0; it also waits for `ZQ.test.current().state === 'engaged'` (the answer registered in exam state) before `setRemaining(0)`. Evidence: 12 of 12 desktop runs and 3 of 3 `--mobile` runs green (before: 2 failures in 10).
571. Done: `tools/lint-dup-keys.mjs` (no dependencies; tokenizer with strings, comments, templates with `${}`, regex; brace stack) reports an object literal with a repeated key, and a later `X.y = <function>` that replaces a function defined in X's own literal in the same file. Plain data fields reassigned later are normal state updates and are not reported. `tools/test-lint-dup-keys.mjs` with fixtures in `tools/fixtures/lint-dup-keys/` (bad: 3 findings, good: 0; it also flags the pre-9c70a04 `content.js` shadowed `status`). Run on `app/js/` (72 files): 0 findings, no engine file changed.
572. Done: `tools/test-check-first.mjs`, a Playwright DOM test of the "Check first" card (ENGINE-BACKLOG 552). It reads a real `gate: false` edge from the course files (today `proof` level 2 lesson `l6-sets`, diagnostic `counting/L1`), then on a profile with the gating prerequisites met asserts: the diagnostic is unmet and does not lock the level or lesson; the lesson start shows `.lk-check` "Check first: ..." with the why line and the link `#review/counting/review-1`; the Learn node card shows the same and the node is not `s-locked`; no sideways scroll. On a fresh profile the lesson is locked by the gating edge only and the lock card does not list the diagnostic as a prerequisite to finish. Desktop and `--mobile` pass.

Status block (engine pass, tooling):
- 570: done (12/12 desktop, 3/3 mobile). 571: done (0 findings in `app/js`). 572: done (desktop and mobile).

## Engine pass, session T step 0 (`docs/reports/engine-pass-T0.md`)

573. Done [Must]: `tools/numbers_lib.py` (standard library only). `Level(course, n)` loads a level's lessons, review and homework; `expect(file, path, value, fmt=None)` checks a number or string against a JSON path (`screens[3].prose`, `items[1].widget.wrong[0].value`, a path ending on an object searches below it, `[*]` joins); `text(file, path)` and `report()` (exit 1 on a failure). It copes with thousands commas, £, U+2212, LaTeX spacing and braces and trailing zeros. `tools/test-numbers-lib.py` ports checks from odes level 3 and proves wrong values fail. The validator warns when a written level's `docs/reports/<course>-L<n>-numbers.py` never uses `Level(` and `expect(`; LEVEL-BRIEF requires the helper.
574. Done [Should]: `validate.mjs` errors on a mapped level review with no `pass` (`tools/test-validate-review-pass.mjs` proves it); named in LEVEL-BRIEF.
575. Done [Should]: `startServer` in `tools/playthrough.mjs` retries on a new port (up to 6 attempts, short random pause) when the python server dies, and only trusts a ready answer while its own process is alive. Four simultaneous `--lesson proof/l1-true-or-false` runs all exit 0.

Status block (engine pass, session T step 0):
- 573: done (8 warnings from older scripts). 574: done (errors 0). 575: done (4 of 4 parallel runs exit 0).


## Engine pass, session T (protocol 6)

576. Done [Must]: `validate.mjs` adds each editable table cell's `wrong[].id` to the table widget's key set, so it is a valid `feedback.byKey` key. Confirmed first: `table.js` returns the matching `wrong` id as the key, and AUTHORING section 3 already says so (no doc change). `tools/test-validate-table-wrong.mjs` proves a cell wrong id is accepted and an unknown key is still refused.
577. Done [Should]: `plane` log axes (`plane.js`): `fmtLogTick` prints plain digits from 0.001 to 99 999 and powers of ten outside it (10⁻⁶, 2×10⁻⁶), so no tick prints as 0 or in every digit; `logTicks` keeps every nth power of ten when a range is too wide for one per decade. README-B updated.

Status block (engine pass, session T):
- 576: done (new test 3 of 3, `test-validate-why` 12 passed, validator 0 errors). 577: done (odes/l16-euler-method playthrough green desktop and mobile).

578. Done [Should]: `numbers_lib.expect` with a number also matches a LaTeX fraction of equal value (`\tfrac{3}{4}`, `\frac{1}{2}`, `\dfrac{a}{b}` skipped when not numeric, `\frac12`); the numerator and denominator still match as integer tokens. `tools/test-numbers-lib.py` adds checks on convex l4 (`\tfrac12`) and unit checks of the parser.
579. Done [Should]: the "number script never uses numbers_lib" warning now needs an import of numbers_lib plus `Level(`; calls through an alias (`E = lv.expect`) pass. Warnings 10 to 8 (odes L1-L3, complex L1-L2, numerics L1-L3).
580. Done [Should]: `docs/reviews/voice-scan.py` skips canvas `derive` rules (targets and `let`), and `expr`, `formula`, `polar`, `inner` strings under a canvas; a `derive.caption` is still scanned. Numerics and stat-models stay 0 and 0 (fewer sentences scanned); a long prose sentence in a temp copy is still caught.

Status block (engine pass, session T, items 578 to 580):
- 578: done (test-numbers-lib passes, 10 real, 4 wrong). 579: done (8 warnings left, validator 0 errors, test-validate-why 12 passed). 580: done (numerics 0 and 0, stat-models 0 and 0, spot check caught).

581. Done [Must, as a warning]: `validate.mjs` `wrongCannotFire` (numeric widgets and editable table cells, `grade.js` `within()` abs and rel). Flags a `wrong[]` value inside the answer tolerance, a wrong tolerance reaching it, and (as a warning) two overlapping wrong entries. Severity is `WRONG_FIRE_LEVEL = 'warning'` because 14 existing items are true hits; flip it to `'error'` after they are fixed. List in `docs/reports/engine-pass-T.md`. Test: `tools/test-validate-wrong-fire.mjs` (5 of 5).
582. Done [Should]: `numbers_lib` `lv.check_wrongs(file=None)` asserts each numeric wrong value is outside its answer tolerance and prints "check by hand" for a `byKey` text stating a different number. Test added to `tools/test-numbers-lib.py`. LEVEL-BRIEF names it in the number-recompute step and adds the general-claim hypotheses rule to the quality bar.

Status block (engine pass, session T, items 581 and 582):
- 581: done as a warning (14 error-class hits in existing content, 19 wrong-wrong overlap warnings; validator 0 errors). 582: done (test-numbers-lib passes).

583. Done [Must]: `tools/playthrough.mjs` route check `gating` no longer takes the first written level 2 lesson of Stage 3 as its locked fixture. It lists the level 2 candidates (Stage 3, then Stage 2) and, on the fresh imported profile, takes the first for which `ZQ.prereq.lessonLocked` is true. Cause: `prereq.js` `advisory()` makes references into a course optional for the profile's role non-blocking under Strict, so `momentum-rep/l6-data-you-can-get` was not locked. Test change only; `prereq.js` untouched; downstream assertions unchanged.

Design note (not a change, for the user to decide): under Strict, an in-course chain inside a course optional for the role is advisory (momentum-rep L2 opens before L1 is met for a trader). Decide whether in-course references should stay blocking.

Status block (engine pass, session T, item 583):
- 583: done (see report line in handback; routes-only gating passes).

584. Done [Should]: `validate.mjs` warns `[table-slip-key]` when a table `feedback.byKey` key is an editable cell id (`r0c1`, zero-based) and that cell has `wrong[]` entries (`table.js` returns the wrong id, so the line never fires for the slip). Message names file, path, cell id and the wrong ids to re-key to. Shared by every `checkFeedback` caller (lessons, reviews, homework, exams, drills, bank). Test: `tools/test-validate-table-slip-key.mjs` (4 of 4). Hits (43 at the time) listed in `docs/reports/scan-table-slip-keys.md`.

Status block (engine pass, item 584):
- 584: done (warning only; validator 0 errors; both table tests pass).

585. Done [Must]: `validate.mjs` warns `[shuffled-position]` when a `choice` or `multi` with `shuffle: true` has `explain`, an option `why`, a hint or a `feedback` line that names an option by place ("second option", "first answer", "top one", "the one above", "option B", "(c)"). Bare "the first" is not matched: it usually means the stem, and the first draft gave about 90 false hits. Covers lessons, reviews, homework, exams and bank through `checkItem`, parts and lesson screens (drills have no choice widgets). Test: `tools/test-validate-shuffled-position.mjs`. 14 hits, listed in `docs/reports/scan-positional-options.md`.
586. Done [Should]: `validate.mjs` warns `[key-length]` for a `choice` key of 12 or more characters and over 1.5 times every distractor. 1,658 hits at the time, so the threshold needs a decision before a content pass.
587. Done [Should]: `validate.mjs` warns `[multi-keys-uniform]` for an exam with four or more `multi` items that all have the same key count. 0 hits at the time. Tested with 585.

Status block (engine pass, items 585 to 587):
- 585: done (warning only; validator 0 errors; test passes).
- 586: done (warning only).
- 587: done (warning only).
588. Done [Must]: `tools/fresh-check.mjs` (`--exam <id> | --drill <id> | --bank <file> | --all-exams`, `--threshold`, `--json`). Compares prose, question and widget prompt text (numbers to a placeholder, KaTeX stripped) of each target item against every lesson screen, quiz, review, homework, exam, drill and bank item, and reports a shared 8-token n-gram or a 5-shingle Jaccard at or above 0.5; n-grams in more than 20 units are boilerplate; exit 1 on any hit. Test: `tools/test-fresh-check.mjs` (7 of 7). Calibration: pre-fix 0.6 item [6] and pre-fix 1.10 item [12] hit; 1.10 item [13] (integrand changed only) does not. Scan: `docs/reports/scan-freshness.md`.

Status block (engine pass, item 588):
- 588: done (new tool and test; validator 0 errors).

589. Done [Must]: exam longform marking. `screens/exam.js` `markWritten()` runs after submit (and after time-up), off the clock: it opens each written item's marking panel (the widget's own, as the homework page does), the learner ticks the rubric and presses Finish marking, or Skip marking (scores 0, result row says "Marking skipped"). A plain longform item's credit is ticks over rubric points (`ZQ.mock.tally` reads `rubric` credit), the row stays `how: self`. The test hook's `answer` only types the text and `check` defers (no more pre-marked answer); hook kind `mark` drives the step. `playthrough.mjs` `markStage()` clicks every rubric row and Finish, and checks the result rows. Forward-only papers unchanged.

Status block (engine pass, item 589):
- 589: done (see handback for playthrough results).

590. Done [Must]: rubric rows in the exam marking step took no click when a neighbouring row held a KaTeX fraction. KaTeX gives a fraction an invisible strut that reaches above its own row, so a click on the row above landed on it (the mock-video playthrough with `--local-cdn` timed out on the first rubric row, "subtree intercepts pointer events"; a real learner clicking the lower half of that row hit the wrong row). `css/widgets.css`: `.wd-rb .katex { pointer-events: none; }`, so the label takes every click. No engine JS or content change. Gates: `--exam mock-video` with and without `--local-cdn`, with and without `--mobile`, plus mock-superday-trader, topic-3.4 and mock-superday-developer.

Status block (engine pass, item 590):
- 590: done.

## Session V engine pass A (runtime and exams), items 591 to 599

591. Done [Must]: `choice` and `multi` shuffle by default. `widgets/_base.js` `orderOptions(spec, ctx)` shuffles unless `shuffle: false`, with `ctx.shuffleRng`, which `player.js` `buildScreen` seeds from the draft key, the screen key, the item id, the option ids and `ZQ.attempt` (new at every route change in `core.js`; `exam.js` sets it to the attempt seed, so `#exam/<id>/<seed>` fixes the order). A re-render in one attempt keeps the order. Every surface (lesson, quiz, review, homework, exam, mock, drill, bank, system samples) reaches the widget through `buildScreen`, so there is one path. Grading, `canvas` patches, `byKey` and the playthrough already work by option id (`widget.set(id)`), never by position; the 1 to 9 keys pick by shown position. Generated `arith` items shuffle too (their ids are hidden letters). Test: `tools/test-engine-runtime.mjs` (stable within an attempt, new for another, `shuffle: false` kept, graded by id). Content effect: 3,373 lesson `choice` widgets that listed the key first now move; any option set that is ordered or refers to its neighbours needs `shuffle: false` (agent B's `O2-unshuffled-numeric` and `[shuffled-position]` rules find them).
592. Done [Must]: `required: true` on an exam paper item. `mock.js` `requiredMissed(paper, results)` and `passed(paper, tally, results)`: the paper fails when a required item is not right, whatever the share or net. The start card gets a "Must be right to pass" rule naming the questions (and each paper row of a multi-paper exam a count), the open question a "Must be right to pass" tag, the result a line ("A required item was wrong, which fails the paper whatever the share") and the paper row the question numbers. `passedAuto` reads the same rule. Test: four cases in `test-engine-runtime.mjs`. Content: set `required: true` on the stage code exits (list in `docs/reports/engine-pass-v-a.md`).
593. Done [Must]: per-paper `tracks` on mock papers. `mock.js` `roleOf(track)` and `paperFor(paper, role)`; `exam.js` leaves an off-track paper out of the sitting (named on the start card with a link `#exam/<id>/all`), sits it as optional with the flag `all` (never gates, row says "Optional for your track, not counted"), and `as-<role>` sits as another role. Undecided counts as off every track. A mock with a left-out paper still reads as multi-paper. `playthrough.mjs` sits an exam with tracked papers through `all` (`xr()`). Test: seven cases in `test-engine-runtime.mjs`.
594. Done [Should]: draws seen in any exam or mock count as seen. `mock.js` `seenInfo` reads every other exam's attempts' `drawn` list: `{ why: 'other', rank: 0.75, exam }`, below this exam's sittings and above a library solve; label "Previously seen: sat in another exam". Test: `test-engine-runtime.mjs`.
595. Done [Should]: `importHint` reads a code test's `setup`. `code.js` `harness` (function mode) and `scriptHarness` add the `import` lines of every case's `setup` under `if False:`, so a data test that imports pandas loads it though the learner's code does not. Test: unit cases in `test-engine-runtime.mjs` (`Z.widgets.codeImports`). Content: starters that import an unused package only for a hidden setup may drop it (optional).
596. Done [Should]: `expression` `form: "rectangular"` and constant `simplified`. `widgets/expression.js` `exprForms` (`reducible`, `rectangular`) over canonical MathJSON: a constant answer must be one real part plus one imaginary term, with no two plain numbers added or multiplied, no division by a complex number and no bracket holding $i$ inside a product or power. Retyping $\frac{4+7i}{2-3i}$ returns the key `form`. Test: 30 unit cases on real Compute Engine output. Content: set `form` on the constant `expression` answers named in review-exam-1.11 (agent B adds the validator warning for a symbol-free answer with no `form`).
597. Done [Should]: automated test of the 589 Skip marking path. `test-engine-runtime.mjs` sits a synthetic mock with a written item, presses Skip marking and checks the written item scores 0, the paper fails at 100%, the row says "Marking skipped" and the line says it scores 0; Finish marking with every point ticked passes.
598. Done [Should]: a `longform` part inside `parts` scores ticks over points. `player.js` `renderParts` `gradeAll` gives a self-marked part its score over its rubric points and returns `credit` and `fractional: true`; `mock.tally`, the exam marks column, homework marks and a timed review's "counting each part" read that, so 8 of 10 ticks on a written part of two is 0.9, not a full mark. Right for mastery and `required` still means every part right. Test: two cases in `test-engine-runtime.mjs`.
599. Done [Could]: libc++ hardening without the tree walk. `cpp-worker.js` compiles with `-D_LIBCPP_HARDENING_MODE=_LIBCPP_HARDENING_MODE_EXTENSIVE -D_LIBCPP_ENABLE_EXPERIMENTAL -D_LIBCPP_ASSERTION_SEMANTIC=_LIBCPP_ASSERTION_SEMANTIC_ENFORCE`: bounds messages kept, internal invariant checks (the map and set tree walk) off. Measured on the YoWASP clang 21.1.4-3 package: 20,000 `std::map` inserts and erases 1,730 ms in debug mode, 11 ms in extensive mode (7 ms with the flags above); the out-of-bounds message is identical to debug mode's with the flags, absent in extensive mode alone; a 28-header C++20 program compiles and runs. Not run any more: the comparator strict-weak-order check and the pedantic checks (documented in the C++ addendum). Gate: the C++ lessons, drills and exams in the full run.

Status block (Session V engine pass A):
- 591: done.
- 592: done.
- 593: done.
- 594: done.
- 595: done.
- 596: done.
- 597: done.
- 598: done.
- 599: done.

---

(separator: do not edit)

---

## Session V engine pass B (validator and tools), items 600 to 609

600. Done [Must]: `tools/fresh-check.mjs` counts word tokens only in a run (a maths span, a LaTeX command and a number are one placeholder that does not count), cuts a stop list of AUTHORING instruction sentences, and compares code function and class names (starter, solution, test call heads) of exam, drill and bank code items with every lesson, review and homework code widget (names under six characters without an underscore, generic names and names used in three or more courses are ignored). Mock versions are not compared with each other. Gate: `--min-run 12 --min-share 0.6`, Jaccard 0.5. The six session U topic exams (0.6, 1.10, 1.11, 2.5, 2.6, 3.4) give 0 hits; `--all-exams` gives 25 (17 code names, 8 prose), listed in the report. Test: `tools/test-fresh-check.mjs` (11 of 11).
601. Done [Must]: validator refinements, warnings only. `[table-slip-key]` (584) only when no `wrong[]` id of the cell has its own `byKey` line; `[shuffled-position]` (585) exclusions (the screen or parent item uses the place word or label, an earlier part's answer, a code block, `noPosCheck: true`); `[float-example]`; `[wrong-band]`; `[float-artefact]`; `[math-thousands-comma]` (house form `10{,}000`). Test: `tools/test-validate-session-v-b.mjs`.
602. Done [Must]: schema for pass A's runtime fields. `[shuffled-position]` now covers every choice and multi without `shuffle: false`; `[shuffle-false]` warns on `shuffle: false` unless the options are ordered numbers or intervals (`orderedOptionsWhy`, exported from `o2-rules.mjs`, no change to the O2 rule) or refer to each other; a non-boolean `shuffle` is an error. `required` on an exam paper item (boolean, error otherwise); `tracks` on a mock paper (non-empty list of known role ids, error on an unknown one); `expression` `form` gains `rectangular` beside the existing `expanded`, `factorised` and `simplified` (error on another value). Same test as 601.
603. Done [Should]: `tools/merge-wave.sh` keeps both sides of `docs/briefs/*.md`; for `docs/readiness.md` it keeps both sides and reduces a repeated row key to one row (ours when ours changed it, else theirs; `tools/union-table-rows.mjs`); after the validator it runs `node tools/readiness-sums.mjs --write` from `app/`, stages `content/readiness.json` and `docs/readiness.md`, and prints `readiness: OK | regenerated | FAIL (...)` before OK or FAIL. Test: `tools/test-merge-wave.sh` (a scratch repository built from a snapshot, since a clone of a shallow checkout cannot merge).

Status block (engine pass V-B, items 600 to 603):
- 600: done (gate set; six session U exams pass; test 11 of 11).
- 601: done (warnings only; validator 0 errors; test passes).
- 602: done (schema; validator 0 errors; test passes). Retire `O2-unshuffled-numeric` (73 warnings) once pass A's default shuffle lands: ordered numeric options no longer need `shuffle: true`.
- 603: done (test PASS merge-wave).

---

## Session V engine pass 7 (`docs/reports/engine-pass-7.md`), items 604 to 616

604. Done [Must]: `tools/fresh-check.mjs --file content/courses/<c>/<set>.json` works on a course review or homework set. A file inside `content/` keeps its own path (so the scan skips it as a source and no longer matches every item against itself), reads its code items from where it lives (no ENOENT on `content/exams/<set>.json`) and runs in about 13 s (the "over 120 s" reports were the crash path). Test: `tools/test-fresh-check.mjs`. Also lists, as advisory lines that leave exit 0 (a table of critical values is shared on purpose), a set item that shares three or more non-trivial numbers with one lesson screen of its course (`--shared-numbers n`, 0 off; item 614 in the report below).
605. Done [Must, warning]: `validate.mjs` `[shown-arithmetic]`. A `$...$` span that writes pure arithmetic (`a op b = c`, `\approx c`; `\times`, `/`, `+`, `-`, `^`, brackets, `\frac`) is recomputed with a small parser; it warns when the left side differs from `c` at `c`'s own places (one unit for `\approx`; `6{,}780` counts as three figures). A segment with a letter, `%` or another command is skipped, and a miss over 2% is read as a deliberate wrong claim (a distractor or a slip shown) and skipped. 197 hits in existing content before the 2% rule gave 278; read the arma, garch, coint, alpha, opt-dash ones first. Test: `tools/test-validate-shown-arithmetic.mjs`.
606. Done [Should]: `numbers_lib.py` reads hyphenated path keys (`feedback.byKey.test-3`), and adds `lv.claim(ok, label, note)`, `lv.claim_text(file, path, phrase, ok, label)` and `lv.stated(file, path, phrase, ok)` (fails only while the false phrase is in the text, so a script exits 0 once the content is fixed). Test: `tools/test-numbers-lib.py`; LEVEL-BRIEF names them.
607. Done [Should]: a table wider than its column shows a fade on its right edge while more lies to the right (`table` canvas `.cv-tbl-hold`, `table` widget `.wd-tablehold`, the console's cue). Not done: a playthrough check that every editable cell lies inside the viewport at each width (an answer column may still need a scroll; keep it in the first columns).
608. Done [Should]: lesson control rows (`.lsn-ctl`): the label takes at most 40% of the row and, at 520 px or less, sits above the track.
609. Done [Should]: `graph` below 440 px caps a `rect` or `pill` node at half the distance to its nearest same-row neighbour less 5 px (never under 20 px), in two passes, so a row of four labelled boxes keeps its edges (alpha l16 `screens[1]` checked at 440 px). Labels wrap or end in an ellipsis inside the box. README-B.
610. Done [Should]: `[wrong-band]` judges the slip as the learner rounds it: a value whose rounded form lies inside its band is no longer flagged (122 hits to 86).
611. Done [Could]: `[float-artefact]` also flags a signed zero (`-0.00`, `−0.00`) in prose and in `table` canvas cell text (a table cell was never run through the text checks); a spaced subtraction ("5 - 0.00") is not flagged.
612. Done [Could]: the start card of a mock whose papers (three or more) each hold one item shows "5 prompts, 11.5 minutes on the clocks" once, with the shared rules, and each paper by its minutes. Test: `test-engine-runtime.mjs`.
613. Done [Should]: `longform` aloud `think` (seconds of thinking time that run first and start the answer clock by themselves) and `lockAtZero` (the answer clock stops at 0:00 and the button locks); in an exam the help line says "The paper clock ends the sitting" and the maths-in-dollars line is dropped for spoken notes. Test: `test-engine-runtime.mjs`.
614. Done [Could]: the shared-numbers advisory of 604 (the arma "semantic repeat" bullet).
615. Done [Should]: `O2-unshuffled-numeric` retired (73 warnings): choice and multi shuffle by default (591), and `[shuffle-false]` judges an explicit `shuffle: false`.

616. Done [Must, protocol 6]: `order` widget `after: { line: [lines it must follow] }` (precedence rules; any topological order is correct, the key is the first line standing before a line it must follow, per-line marks follow the rule). Validator: shape errors, an answer that breaks a rule, a warning when `same` is also set. Tests: `test-engine-runtime.mjs` (2), `test-validate-session-v-b.mjs` (3). The inbox bullet on the review-analysis pass is not in this checkout's inbox (the older bullet on the law of total variance, which asked for the same `after` form, was moved here); the coordinator's copy should drop its bullet.
617. Done [Must, user bug 7 Nov]: a pass of topic 0.1 now moves Today on for good. Cause: the lesson player's `savePosition` (run on leaving a lesson by the route, the close button, Back or a reload on a lesson route) always wrote a fresh `positionAt`, so merely reopening a part-open lesson after the pass made `ZQ.content.resumeStands` (461) read the resume as saved after the pass; the user's stored resume already carries such a time. Fix: the rule now follows the learner's intent. `state.lessonPosition.pick(course, lesson)` stamps `pickedAt`, called only by the course map `launch` for a lesson (the Learn path); `summary().resume` carries `pickedAt`; `resumeStands` compares `pickedAt`, not the save time, with the pass time. Old records have no `pickedAt`, so a stale resume is skipped with no migration. Today, Back, a direct link and a reload never stamp it. `savePosition` also no longer rewrites an unchanged place (`app/js/engine/player.js`). Test: `app/tools/test-today-tested-out.mjs` (12 checks; the stale-resume check and the others failed before).

Closed, landed earlier (the inbox bullet remained after the item landed): Mark my answer for exam longform is 589 and 597; the shuffle default in the runtime is 591; `[shuffled-position]` false positives are 601; `importHint` reading `setup` is 595; per-paper `tracks` is 593; the libc++ hardening mode is 599; code-name comparison in `fresh-check` is 600.

Items 340 to 422 checked against the code and found already done (status only, no change): 343 (AUTHORING now documents `solution`), 347 (README-B: bins are `[lo, hi)`), 348 (number-line prints U+2212), 390 (`compare: "bigO"` on a table cell), 395 and 414 (`__learner_source__` always defined; AUTHORING says so), 399 (see 609), 415 (README-B corrected). All other open items in 340 to 422 and the remaining inbox bullets are deferred (see the report).

Status block (Session V engine pass 7):
- 616: done.
- 617: done (test-today-tested-out 12 of 12; failed before the fix).
- 604: done (test 12 of 12; course sets run in about 13 s). 605: done (warning; test passes). 606: done (test-numbers-lib passes).
- 607: done (cue only; no viewport check). 608: done. 609: done (screenshot at 440 px). 610: done. 611: done. 612: done. 613: done. 614: done (advisory). 615: done.
618. Done [Must, user bug 7 Nov]: `ZQ.grade.exprEqual` compared two equations by truth value at the sample points, so any two equations were equal (`n=5` against `n=\frac{a}{c-b}`). Now `splitRel` finds one top-level relation (`=`, `<`, `>`, `\le`, `\ge`, `\ne` and their spellings; `>` and `\ge` are turned round) and two relations are equal only when they are the same kind and `lhs - rhs` of one is a nonzero constant multiple of the other's at every sample point (a positive multiple for `<` and `\le`; any nonzero multiple for `=` and `\ne`). So `y=2x+1` equals `2x+1=y` and `2y=4x+2`; `x<3` equals `3>x` and `2x<6` but not `x>3`, `-x<-3` or `x\le3`. An equation against a non-equation is unequal; a chain (`1<x<3`) is equal only to the identical text; `upToConstant` refuses any relation. Audit of `app/content`: 520 `expression` widgets, none has a relation in `answer`, `accept` or `wrong[].tex`, so none accepted a wrong equation (no content change). Test: `app/tools/test-expr-equations.mjs` (37 checks, 14 failed on the old grader; `--audit`, `--full`).
   Also raised: review equations L3 to L4; review functions L1 to L2
619. Done [Should]: a learner's `<one letter, Greek letter, subscripted letter or \text{...}> = <expr>` (either side) is graded as `<expr>` when the authored answer has no relation, so `n=\frac{a}{c-b}`, `C = 3 + 2n`, `\text{cost} = 3 + 2n` and `3 + 2n = C` pass for the expression. It marks the answer correct (no `formula` key line). Only an equality qualifies, not an inequality. Same test. Documented in AUTHORING (expression widget).
   Also raised: review equations L1 to L2; review equations L3 to L4; review exp-log L1 to L3; review series L1 to L3

620. Done [Should]: the 619 strip now also drops a left (or right) side that is a decorated or subscripted symbol (`S_\infty`, `u_{n+1}`, `\bar{x}`, `x'`), a function call of symbols (`f(x)`, `f(k)`, `g(t)`, `f(x,y)`), or a name of two or more letters (`OB`, `TM`) when none of its letters is a symbol of the authored answer. With no label on either side, `L = R` is accepted only when `L` and `R` are equal expressions and `R` equals the answer (restated expand items). No item field gives the stated expression in machine-readable form, so the equal-sides rule is used. Wrong `R` never passes and `y=5` does not pass for a non-constant answer; a false restatement gets the generic line. Cause: 619 allowed only a single symbol. Same test (129 checks, 40 failed on the 619 grader). Documented in AUTHORING (expression widget).
   Also raised: review functions L3 to L4

Status block (engine pass 621):
- 621: done.

621. Done [Should, review exam topic-2.2 Engine 1]: the Learn topic-exam chip showed `examMinutes(t.hours)` (45, 60 or 90) while `exam.js` runs the file's `minutes` (topic-2.2 and topic-2.6 store 75, both chips said 45). The validator now writes `examMinutes` (exam id to the minutes the exam screen runs: the top-level `minutes`, or 60 when absent, and for an exam with `parts` the sum over its papers) into `content/manifest.json`; `ZQ.content.examMinutes(id)` reads it, and the chip uses it, keeping the hours-based figure only as a fallback with no manifest. The other places that show a duration (Review topic and mock cards, the exam intro) already read the loaded exam file; Prepare, Today and the course map show none. Files: `app/js/content.js`, `app/js/screens/learn.js`, `app/tools/validate.mjs`, new `app/tools/test-exam-minutes.mjs` (56 exams; failed 56 of 56 before the fix). Documented in AUTHORING (topic exam).
   Also raised: review exam topic-2.2

---

## Session X triage (7 Nov): session W inbox bullets, items 622 to 697

622. [Could] Validator: when a numeric item or table cell names a number of decimal places, warn if `tol.abs` exceeds half a unit in that place, or an `accept`, hint or `byKey` value rounds outside the band, so both roundings of a 5 at the next place are not accepted or refused by accident. Cheap rule, false hits likely low. [audit mental-pressure; review exam topic-0.1; review exam topic-0.3]
623. [Should] Validator: warn when a prompt names a protocol-dependent puzzle ("Monty Hall", "host opens", "boy or girl") and none of "knows", "always", "at random", "protocol". An unstated protocol makes the keyed answer wrong, and no rule sees it. [audit puzzles]
624. [Should] Process: census or validator line listing levels with a report in `docs/reports/` but no committed `<course>-L<n>-numbers.py` (SESSION PROTOCOL 4 requires it), or a LEVEL-BRIEF note. Should: protocol gate currently unenforced in two courses. [audit puzzles; audit systems]
625. [Could] Concept scripts: an agreed expected-fail marker (for example `EXPECT_FAIL = {"check": "finding N"}`) so a designed failure reads differently from a regression in the orchestrator's exit-code check. [audit puzzles; audit research-int]
626. [Could] Tool `node tools/dump.mjs <course>/<id> [--level n]` printing every author-facing string with its JSON path, canvas labels, edge weights, captions and table cells included, numbers folded. Blind readers and auditors each rebuilt this by hand. [audit puzzles; review pairs-rep round 2]
627. [Could] Seeded simulations: recompute an `explain` that quotes a seeded run (`walk`, `bars` `sim`), or document the seed, generator and draw order in the canvas README so a concept script can replicate it. Eleven research-int figures and game-theory l15 were taken as data. [audit game-theory; audit research-int]
628. [Should] Validator: check cross-course lesson references in learner prose ("Contest Practice, lesson 8 (Parity and invariants)") against the other course's `course.json` names and level map. Brainteasers carries 15, all checked by hand. Should: wrong references mislead learners. [audit brainteasers]
629. [Could] `order` (derive) widget: optional `why` on correct lines, shown in Why? after grading, and a validator warning when a derive has none, so an unproved step can be read and checked. [audit brainteasers]
630. [Should] Process: LEVEL-BRIEF tells each agent to work in `scratchpad/<branch-name>/`; the shared scratchpad let a sibling overwrite files mid-audit. Should: silent wrong-file reads. [audit coding-int]
631. [Could] Tool `node tools/run-code-tests.mjs <file> <path>` (or `run-widget.mjs --cpp`) running a C++ widget's hidden tests with the local compiler, reporting solution pass and starter fail. Each concepts script carries its own g++ harness. [audit coding-int; audit systems]
632. [Could] `code` widget: optional `reference` (a second or brute-force implementation) that the playthrough compares with the model solution, so a solution passing by a worse method than the lesson names is caught. [audit coding-int]
633. [Could] Tool `tools/compile-listings.mjs` compiling `console` canvases marked `language: "cpp"` with the app's clang and standard, catching C++20-only API in a C++17 course (systems l6, l7). [audit systems]
634. [Could] Validator: warn when prose says "independently", "at random" or "loses x%" and the question starts "How many" without "on average" or "expected", since the key is an expectation, not an exact count. [audit systems]
635. [Should] Playthrough: the timed checks of `research-int/review-1` time out twice with `--local-cdn` while review-2 passes. Diagnose (a `parts` item in a timed set, level-1 `requires` gates). Should: it blocks that set's green run. [audit research-int]
636. [Could] Validator: warn when a code `prelude` or solution computes a whole-file statistic (`fillna(...median())`, scaler fit) before `train_test_split`, the leak the course teaches against. [audit research-int]
637. [Could] Validator `[scheme-unstated]`: warn when a table row mentions "guess", "net" or "answering" without the marking scheme (+1, −1/3, "no penalty") that a sibling row states. [audit mental-pressure L4]
638. [Could] Lift the sequence-rule enumerator (`simple_rules`, `simple_rules_half`) of `mental-pressure-L4-concepts.py` into a shared helper for the other sequence courses. [audit mental-pressure L4]
639. [Could] C++ `code` widget: a two-thread option (no `<thread>` in the wasm build today), or an AUTHORING note that SPSC atomics items are graded single-threaded (systems l16 `screens[9]`). Hard; could only be documented. [audit systems L4]
640. [Could] AUTHORING section 3 and validator: one documented `tests[].expect` shape per language (Python source text, C++ JSON values) so concept scripts need no special case. [audit systems L4]
641. [Could] Playthrough: for an `allocCheck` item report whether the starter fails the `alloc_count()` test itself; today it passes that test and fails only on the contract (systems l15 `screens[9]`, homework-4). [audit systems L4 round 2]
642. [Could] `numbers_lib` shared code-item runner (`Level.run_code` / `lv.check_code`): solution and starter over every example and test with `prelude`, `setup`, `expect` as Python source, compare rules (`isclose` 1e-9, `fraction`, `raises`), `how` count and `byKey` `test-N` checks. [audit measure-prob; review py-found L1 to L2; review proof L1 to L3; review exam topic-0.4]
643. [Should] Validator `[shuffled-position]` and `[shuffle-false]` refinements: ignore hyphenated compounds ("first-year"), but flag a bare "the first/only the first sentence" on an option, and read "$n = 4$" options as ordered numbers. Should: both directions currently miss real hits. [review momentum-rep L1; review proof L1 to L3]
644. [Could] `fresh-check.mjs --file`: flag a set item whose graded numeric answer, at its asked rounding, is stated as fact in a lesson screen of the same course (momentum-rep review-1 `items[5]`). [review momentum-rep L1]
645. [Should] Validator `[float-artefact]` opt-out (ignore file, or skip values in backticks or after "prints"/"is", or quoted in the item's own prose code block). 34 hits in py-found L1 on floats the lessons must print. [review py-found L1 to L2; review exam topic-1.2]
646. [Should] Playthrough `"verify": "stdout"` on a choice item with a python block (run in Pyodide, compare the keyed option's code spans) and an advisory pass for "What does it print?" items. py-found l1 `quiz[3]` and l11 `quiz[2]` keyed wrong output and passed. [review py-found L1 to L2; review py-found L3 L4]
647. [Could] `numbers_lib` tokeniser: read a number inside a braced LaTeX argument (`\sqrt{56}`, `\sqrt{0.0025}`) and `a \cdot 10^{b}`, `10^{b}`, so `expect` needs no hand-written `fmt`. [review linear-maps L1 to L3; review counting L1 to L3; review exam topic-2.4]
648. [Could] `fresh-check.mjs --file`: compare `pmatrix` bodies and tuple literals as whole tokens, so a set item reusing a lesson's matrix or basis with a new target is caught. [review linear-maps L1 to L3]
649. [Could] Validator `[key-length]` (586): warn only when the key has a reason clause no distractor has, measure rendered text (strip LaTeX commands, braces, `$`), and exempt all-code-span options whose key extends a distractor. [review linear-maps L1 to L3; review series L1 to L3; review trig L1 to L3; review sql L1 to L3]
650. [Could] Series canvas: the `drawdown: true` overlay labels its band "Max drawdown −3.6%" while lessons define drawdown as positive (py-found l16 `screens[9]`). Drop the minus or add `params.drawdownSign`. [review py-found L3 L4]
651. [Should] Validator `unit "%"` above-1 rule (515): apply to `answer` only, since deliberate `wrong[]` slips (×252, flipped fractions) must exceed 100%; and `numbers_lib.check_wrongs` should read a `%` line against the fraction (228 false alarms in ratio). Should: 18+ false hits. [review py-found L3 L4; review plotting L1 to L3; review ratio L1 to L3]
652. [Should] Validator `[float-example]` (601): skip an example whose `call` rounds (`round(`, `np.round(`, `.round(`) or reads back input floats unchanged. 11 hits in numpy-pandas and plotting, all pass exactly. [review numpy-pandas L1 to L3; review plotting L1 to L3]
653. [Could] Table canvas: `white-space: nowrap` on row-head cells so ISO dates keep to one line at 440 px (numpy-pandas l10, l11). [review numpy-pandas L1 to L3]
654. [Could] `numbers_lib` `lv.prints(file, path, code)`: run a "What does it print" snippet and compare with an option's text, lifted from `numpy-pandas-L1-numbers.py`. [review numpy-pandas L1 to L3]
655. [Could] `fresh-check.mjs` false positives: a code-name hit where only a function name is shared with unrelated bodies (git homework-2 against ds l15), or the item's own starter or prelude defines it (topic-2.2). Require a shared test call or body line; skip self-defined names; do not exit 1 for advisory. [review git L1 to L3; review exam topic-2.2]
656. [Could] Advisory tool replaying fenced `$ git ...` or shell transcripts in a throwaway directory and diffing the printed lines; git review replayed 27 findings by hand. [review git L1 to L3]
657. [Could] AUTHORING runtime notes and validator rule: quoted pytest output must match pytest 8.1.1 (`±` form, `DID NOT RAISE <class ...>`); SQLite is 3.39.0 (round float aggregates); `sum()` of floats is compensated from Python 3.12; tracebacks come from python3.12 with `^^^^` lines. [review pytest L1 to L3; review sql L1 to L3; review exam topic-1.2; review exam topic-0.4]
658. [Could] Validator: warn when a `table` canvas cell starts with pytest prefixes (`>       `, `E       `) or `$ `, and suggest the `console` canvas. [review pytest L1 to L3]
659. [Should] Playthrough or validator: rerun each SQL solution with reversed row order to find a test expecting an unfixed tie order (sql homework-2 `items[2]` test 2). Should: it fails a correct learner answer. [review sql L1 to L3]
660. [Should] `numeric` widget: optional `"places": n` accepting only entries with exactly n decimals (4.0 against 4, £13.00 against 13), with a slip key otherwise. Should: GCSE marking asks for it. [review number-sense L1 to L3]
661. [Could] Validator: warn when a `numeric` `placeholder` parses inside the answer band or a `wrong[]` band (number-sense l3 `quiz[3]`). [review number-sense L1 to L3]
662. [Could] Validator: warn on authoring jargon in learner-facing strings ("edge case", "distractor", "misconception", "trap screen"). [review number-sense L1 to L3]
663. [Could] Validator advisory: a lesson with no `explore`, or no `generalise` or `derive`, against the lesson shape of AUTHORING section 2 (equations l5 to l9). [review equations L1 to L2]
664. [Could] Tool `tools/expr-forms.mjs <file> <path> --ok ... --bad ...` and an exported `ZQ.widgets.exprGrade(ce, spec, latex)` (accept, `form`, then `wrong` routing) so readers and `test-expr-equations.mjs` stop hand-rolling a harness. [review equations L1 to L2; review exam topic-0.2]
665. [Could] `numbers_lib` `lv.other(file, path)` or an "L2:l9" reference for cross-level continuity checks. [review equations L3 to L4]
666. [Could] Validator `[wrong-band]` (610): skip when another `wrong[]` value equals the flagged value rounded as asked (equations homework-3 `items[6]`). [review equations L3 to L4]
667. [Should] `drag-point` (`drag-point.js` line 86): test each `wrong[]` region against the points not on target only, so a correct point inside a region does not fire the slip (functions l3 `screens[4]`). [review functions L1 to L2]
668. [Should] Validator: error on `=` in an expression `answer`, `accept[]` or `wrong[].tex`; listing `y = ...` forms is an unsafe workaround that grades unrelated equations right. [review functions L3 to L4]
669. [Could] Expression grader: compare a `\pm` key as a pair of values (`-1\pm\sqrt{3}` against `-1+\sqrt{3}`); none live yet. [review quadratics L1 to L3]
670. [Could] Expression `form: "simplified"`: make it consistent on surd constants and refuse an uncancelled or retyped-decimal rational (`\frac{27}{99}` for `\frac{3}{11}`). [review quadratics L1 to L3; review series L1 to L3]
671. [Could] `plane` label placement: keep a function label off its own curve, give y-tick halos no cover over curves, and honour an explicit `labelPos: "n"` where room allows. [review functions L1 to L2; review quadratics L1 to L3; review trig L1 to L3]
672. [Could] Validator `[shown-arithmetic]` (605): in a chain "$a \approx b \times c = d$" the final `=` seems to take the `\approx` tolerance (exp-log homework-1 `items[7]`); check the last link exactly. [review exp-log L1 to L3]
673. [Could] Expression grader: strip `\mathbf{}` and `\boldsymbol{}` around a single letter before parsing, so `4\mathbf{a}+\mathbf{b}` matches `4a+b`. [review counting L1 to L3]
674. [Could] Validator `O2-explain-answer` (527): read thin-space thousands (`15\,600`) as the number; false hits in counting. [review counting L1 to L3]
675. [Could] Validator advisory: a `bars` canvas with `showValues` on a task screen that starts with a 0 bar and no `showZero: false` (series l1, l4, l5). [review series L1 to L3]
676. [Should] Expression grader: a correct decimal for an exact answer (`1.414` for $\sqrt{2}$) gets the generic line; add a built-in key saying the decimal is right but exact form is wanted. Should: it reads as a wrong method. [review trig L1 to L3]
677. [Should] Copy button (`grade.js` line 587): on `sh`, `bash`, `console` and `shell` blocks copy only `$ `/`% ` lines with the prompt removed, so pasted blocks run. [review terminal L1 to L3]
678. [Could] `table` canvas: `mono: true` per table or column that keeps leading spaces and uses the code font, so a traceback caret lines up (terminal l12). [review terminal L1 to L3]
679. [Could] `graph` canvas: a directed edge between touching nodes shows no arrowhead and no warning (terminal l11, `nodeRadius` 56); shrink the radius or warn in the validator. [review terminal L1 to L3]
680. [Could] `O2-long-explain` and `voice-scan.py`: do not count a lone `.` or `..` between spaces, or after a colon, as a sentence end. [review terminal L1 to L3]
681. [Should] Code widget `byKey.error` fires only when the load fails, never for a raise inside a test, and only the first failing test keys a line. Document it in AUTHORING; add a validator advisory for `error` lines on a module-level-call solution and for later-test lines an earlier test catches. [review first-python L1 to L3; review exam topic-1.1; review exam topic-0.4]
682. [Could] Validator advisory: a ```` ```text ```` Traceback block where a code line is followed by the error with no `^` or `~` caret line (15 quoted in first-python). [review first-python L1 to L3]
683. [Could] Homework page: close the first-visit coach tip once an answer is marked (it covers the header at 440 px). [review proof L1 to L3]
684. [Could] Series canvas and `bars`: warn in the validator when a fixed `hlines` entry lies outside an explicit `y` (or `yMin`/`yMax`) range; it is skipped silently with its label. [review exam topic-2.2]
685. [Could] Validator: warn when a code item's hidden test equals one of its examples (same `call` and `setup`, or `stdin`); seen in topic-2.2, 3.1 and 0.4. [review exam topic-2.2; review exam topic-0.4]
686. [Could] `numbers_lib.Exam(path)` entry point for exam readers, and rename the brief's `numbers.py` (shadows the standard library `numbers` that NumPy imports) to a safe name. [review exam topic-2.2; review exam topic-0.1]
687. [Should] `fresh-check.mjs` setup signature check: fingerprint answer, `wrong` values and ids, option and order-line texts, matrix and number sets, test `call` strings, whole-widget copies and one-line setups. The prose gate gave 0 hits where readers found 8 to 22 repeats per exam in session W's nine topic exams. Should: it is the only freshness gate. [review exam topic-2.3; review exam topic-2.4; review exam topic-1.2; review exam topic-0.1; review exam topic-0.2; review exam topic-0.3; review exam topic-0.4; review first-python L1 to L3; orchestrator, session W]
688. [Could] Validator: warn when a code item's example `setup` holds a numeric list equal to another item's series or prose list in the same exam (topic-2.3 `e-code-tear-line`). [review exam topic-2.3]
689. [Could] Validator: warn on TeX outside `$...$` in learner-facing strings (`^{`, `_{`, `\frac`, `\sqrt`, `\times`); topic-2.3 `e-implied-q` shows raw `e^{0.05}`. [review exam topic-2.3]
690. [Could] Exam start card: `exam.js` writes `${doc.name} covers ...` with no article; say "The Python topic exam covers ...". [review exam topic-1.1]
691. [Could] `numeric` widget `"form": "fraction"` (a/b or mixed number, optionally lowest terms, with a slip line), since 1.583 and 38/24 both pass today (topic-0.1 `e-mixed-subtract`). [review exam topic-0.1]
692. [Should] Expression `formOk` judges the whole typed LaTeX, so `y=4x^2+4x-2` fails `form: "expanded"`; judge the right-hand side after the 619/620 label strip (topic-0.2). [review exam topic-0.2]
693. [Should] Expression label strip (620): count a composite as a label (`g(f(x))`, `g\left(f\left(x\right)\right)`, `gf(x)`, `fg(x)`), with or without `functions`. Should: a correct answer gets the generic line. [review exam topic-0.2; orchestrator, session W]
694. [Could] Validator advisory `exam-no-pace`: a topic exam with no `pace` on any item, and paces summing under two thirds of, or over, `minutes`. [review exam topic-0.2]
695. [Could] `vectors` canvas: `axes: false` or `ticks: false`, so a vector-geometry item in a and b hides numbered axes (topic-0.3 `e-vector-ratio`). [review exam topic-0.3]
696. [Should] Tool or validator: check that an exam item needs only constructs its topic's courses teach (topic-0.4 uses seven absent from terminal and first-python). [review exam topic-0.4]
697. [Should] Validator: a `longform` must carry `widget.prompt`, yet reviews asked to drop a prompt repeating the item `prose`. Make the rule "prose or prompt, not both", or let `prompt` default to `prose`. Related to 297. [orchestrator, session W]

Status block (Session X triage, 7 Nov):
- New items: 622 to 697 (76), all open, none implemented.
- Merged into existing items: 8 bullets (Also raised lines under 348, 618, 619, 620, 621).
- Dropped as content notes: 3 bullets (listed in `docs/reports/engine-inbox-session-x.md`).
- Remaining 121 of the 132 bullets read are folded into the 76 new items; `docs/BACKLOG-INBOX.md` untouched.

698. Done [Should] (protocol 6, five sightings: review-perf-pilots R2, review-perf-retrofit-1 RI2-1, review-perf-retrofit-2 SY3-2, MP1-1, MP3-1) `tools/rubric-passes.mjs --item <file>#<id>` (and `--course <id>` for every performance item in a course) prints every rubric tick set that passes (at least 7 of 10 with every `required` row ticked), marking the minimal ones, so an author or reader sees a pass that skips a named part. Exit 0 always; a validator advisory is optional. Test under `tools/test-rubric-passes.mjs`. Document in AUTHORING section 5.

699. Done [Should] (protocol 6, seven sightings: review-perf-retrofit-3 RPT, review-perf-retrofit-4 overlap findings) `tools/perf-reports.mjs` checks every `docs/reports/<course>-<n>-perf.md` for a level whose task is in `content/manifest.json` `perf`: the report names the item id, the kind, the matched objective, an "Overlapping screens" line (screens, or "none" with the grep terms), and the four gate results; prints one line per missing part, exit 1 if any. Test `tools/test-perf-reports.mjs`. Document in AUTHORING section 5.

700. Done [Should] (protocol 6, six sightings: BACKLOG-INBOX lines on `exercise_boundary`, `formation_returns`, research-int DataFrames, opt-dash `h-parity-fit` and `h-black-iv`, validation `h-label-purge`, fin-ml `h-return-rank`) `code` widget `isclose` and `equal` treat NaN as equal to NaN when the expected value holds NaN at that position (scalars, lists, NumPy arrays, pandas Series), and compare a pandas DataFrame through `.to_numpy().tolist()` plus its index and columns. An actual NaN where a number is expected, or a number where NaN is expected, still fails. Both Pyodide (`app/js/engine/`) and the playthrough's grader path. Also dicts: compared by exact key set, then value by value with the same rules (opt-dash L4, py-found L2). Test cases in the code-widget test; document in AUTHORING section 3 `compare`.

701. Done [Should] (protocol 6, six sightings in session X perf bullets: puzzles L4, measure-prob, ito L3, contests L3, limits-thm, linear-maps L3) `playthrough.mjs --shots`: the `-marked` shot of a longform item is full height (the whole model and rubric after Mark my answer, `fullPage` or a scroll-and-stitch of the item's card), and the playthrough fails an item where a `.katex-display` inside the model, rubric or prompt is wider than its column at the current viewport (scrollWidth > clientWidth + 1), printing the item id and the first 40 characters of the TeX. Both desktop and `--mobile`. Test with a fixture longform holding an over-wide display. Document in AUTHORING section 5 and LEVEL-BRIEF.

701 status: done. `playthrough.mjs` shoots the marked longform card whole (element screenshot), checks `.katex-display` overflow at desktop and each extra width, `ZQ_APP_DIR` env overrides the served app; test `tools/test-playthrough-overflow.mjs` with `tools/fixtures/overflow/`.

702. Done [Should] (protocol 6, four sightings: review-perf-retrofit-7 analysis rows 5, review-perf-retrofit-9 limits-thm L1 to L3) Validator warning `[perf-optional-row]` on a performance item (homework or review, `performance` set) whose rubric has a row without `required: true` while the item's prompt text (item `prose`, `question` and the widget `prompt`) contains no "Optional" or "optional" mark. Advisory, not an error (a row may grade quality rather than a named part). Test case under `tools/fixtures/perf/`. Document in AUTHORING section 5 beside the required-row rule (DECISIONS "Session X operating decisions", optional sub-questions).

702 status: done. `[perf-optional-row]` advisory in `validate.mjs` (rule in `perf-rules.mjs` `optionalRows`), count line after the O2 line; fixtures `tools/fixtures/perf/{ok-optional-marked,warn-optional-unmarked,ok-all-required}.json`; 40 items flagged on the repository.

703. Done [Could] (follow-up to 701; sightings after 701: taylor L1, micro L3, and earlier conditional L2) The `-marked` element shot (`shot(..., '.hw-item:not([hidden])')`) is white below the first viewport at 440 px: the app scrolls in an inner container, so Chromium does not paint the card beyond the viewport. Before an element shot, set the viewport height to the element's full height (bounded, for example 8000 px), snap, then restore the viewport. The overflow check (DOM measure) is unaffected. Test: a fixture item whose model is three viewports tall; assert the PNG height covers the card and its lowest pixel row is not all white.

703 status: done. The `shot` helper grows the viewport (at most 8000 px) to the card's full height, including an inner scroll container, before an element shot, then restores it, at desktop and every extra width. Test `tools/test-playthrough-tall.mjs` (fixture `tools/fixtures/overflow/homework-2-tall.json`, own PNG decoder): fails without the fix, passes with it.
704. Done [Should] The routes block's test-out probe picks a direct prerequisite with a written review and no gating performance task, so the met-rule badge case (529) no longer fails the "level met" and "card still lists" checks; a second assertion covers a level that does carry a gating task.
704 status: done. A passed test-out there is recorded as passed, the level stays unmet, and the lock card row reads "performance task not passed". Tool change only (`tools/playthrough.mjs`); routes-only green at desktop and `--mobile`.

Raised later (session Y inbox numbering, 9 Nov; sources are the inbox's perf-retrofit bullets added after the session X triage):

705. [Should] Homework page wording on an `aloud` item: the banner still reads "Write your working first. Then mark it against the model answer." and the help line under the clock reads "Say your answer aloud. The paper clock ends the sitting." (the exam text, `longform.js:47`) though a homework has no paper clock and sets `lockAtZero`. Use the aloud wording when the item has `seconds`, and the `lock` line ("The clock stops at zero.") outside a real exam. [arma L1 perf, ito L4 perf]
706. [Could] `aloud` follow-ups: say before the clock that they come ("n follow-up questions after the clock", from `followUps.length`), and step them after the clock, before Mark my answer, so a rubric row can grade a follow-up answer honestly. Related to 536 (deferred). [ito L4 perf, coint L1 perf]
707. [Should] `aloud` widget: an optional `reveal` list, each step shown on a tap once the answer clock runs, for a round that reveals trades and cards one at a time (mm-games `h-coin-dice-aloud`, six steps). [mm-games L3 perf]
708. [Could] `aloud` longform whose product includes code: an optional `codeNotes: "python"` showing a code editor with Run examples, still self-marked (coding-int `h4-pairs-aloud`). [coding-int L4 perf]
709. [Should] Follow-up to 701: the playthrough's width check measures `.katex-display` only, and `scrollWidth` or the `.katex-html` rectangle reports the full column for a display that fills it. Measure from the leftmost to the rightmost `.katex-html > .base` span, and check every inline `.katex` whose right edge passes the card's (prompt, model, rubric), naming `<file>#<item id>` and the TeX. A `\sqrt` display reads far too wide in a scratch check, so widths need a sanity bound. [regression L1 perf, trees L1 perf, analysis L4 perf, limits-thm L3 perf]
710. [Should] Longform rubric row at 440 px: the points label is cut at the card edge ("3 points, requ") on a `required` row, and a wide inline maths span in the text pushes it off (estimation `h-mle-pareto`, arma `h-derive-arma-fan` row 3). Keep the label at its width (no shrink) with a "Required" chip, and let the text column wrap or scroll the span; or warn on a rubric maths span over about 30 characters. [puzzles L4 perf, arma L3 perf, estimation L2 perf]
711. [Could] Playthrough cannot run extra solutions in Pyodide: a slow but correct answer, planted wrong solutions or wrong test files, or a rank-deficient case that depends on the LAPACK build. Wanted: `playthrough.mjs --set <id> --variant <item>=<file>` that plays a file as the solution, prints each case's time and the first failing test; and an optional widget `wrongs` or `plants` list (source and the tests it must fail), and `slowSolutions`, pasted and checked like the starter. [coding-int L3 perf, graphs-dp L1 perf (a second vote after the topic-1.9 exam bullet), algo-think L2 perf, pytest L2 perf, vectors L3 perf]
712. [Could] Playthrough count after a stopped worker: a timed-out item 9 was reported "marked 6 of 9 right" and "scored 5 of 9 right, expected 8" though only that item had changed. Look at how a stopped Pyodide worker disturbs the count. [coding-int L3 perf]
713. [Could] C++ `code` widget: grade the shape of the compiled code, so "remove a branch from a hot loop" can be a `code` performance task (a case that greps the `-S` output of the learner's function for a conditional jump). Only if such tasks matter; systems L1 used `aloud`. [systems L1 perf]
714. [Could] A homework or review item `question` renders as one bold line, so a markdown list in it runs together. Render lists in `question`, or warn on a list there. [systems L4 perf]
715. [Could] C++ runtime has no threads, so a single-producer, single-consumer task cannot grade memory orders (`h4-spsc-ring` passes with relaxed orders, review-perf-retrofit-2 SY4-1). Note in AUTHORING section 3 that concurrency correctness is ungradable, or add a `console` pattern for a desk ThreadSanitizer run. [systems L4 perf and fix pass]
716. [Should] A `data` performance task needs its file under `app/content/data/<course>/`, which content agents may not edit. Allow a `data` path inside the course folder, or let content agents add files there (backtest `h-reversal-note` fell back to `derivation`). [backtest L4 perf]
717. [Should] `grade.prose` has no headings, so a longform model written as a document shows `# Title` literally (`backtest/homework-4` `h-note`). Render `#` to `###` lines as headings, or warn on a line that starts with `#` in prose, a model or a prompt. [backtest L4 perf]
718. [Could] AUTHORING section 5: say that a longform carries `prose` or `prompt`, not both, and that a long brief with a canvas must sit in `prompt` (above the canvas). Related to 697. [backtest L4 perf]
719. [Could] `isclose` (and `equal`) compares lists, arrays and Series but not dicts; compare key sets equal and values by key, so a function returning a dict of floats needs no `sorted(d.items())` or `[d[k] for k in KEYS]` workaround (`h4-weekend-explain`, `h-book-weights`). Follows 700. [opt-dash L4 perf, py-found L2 perf]
720. [Could] Validator warning on an `isclose` case whose non-zero `expect` is below 1e-10 in size and has no `tol` (the default absolute 1e-12 passes a function that returns 0 for 3.2e-14; `h-perf-corridor` sets `tol: { rel: 1e-9 }` by hand). [cpp-pricing L1 perf]
721. [Could] Method checks without hand-written AST tests: a shared `"noLoop": ["fn"]` option (backtest `h-breakout-twice`) and `"recursive": "fn"` (some function in the learner's code calls itself; algo-think `h-split-feed`), each with its own result row and the line found. [backtest L1 perf, algo-think L2 perf]
722. [Could] Third sighting (stat-learning L2, garch L2, mm-games L3): `playthrough.mjs --set` reads `content/manifest.json`, so after the brief's `git checkout app/content/manifest.json` a new performance task shows as "practice only". Rebuild the `perf` rows in the playthrough, warn when a `performance` item has no manifest row, or order the brief validate, playthrough, restore. Protocol 6. [stat-learning L2, garch L2, mm-games L3 perf]
723. [Could] Homework page at 440 px: the longform toast from item 8 still covers the header of item 9; clear it when the learner moves to another item (`stat-learning/homework-2`). [stat-learning L2 perf]
724. [Could] C++ `code` widget: an optional second editable file (`edit: ["returns.h", "main.cpp"]`), compiled and linked as `files` are, so an objective that names a header can be a performance task. [cpp L1 perf]
725. [Could] C++ `code` widget: a check that the data members are private whatever names the learner chooses (`"privateData": "SessionRange<int>"` failing on a public non-static data member). `h-session-range` and `h5-sole-and-counted` say in `how` that no test sees it. [cpp L3 perf, cpp L5 perf]
726. [Could] C++ planted-bug grading in script mode: a case that passes on the expected text or an abnormal end (`"compare": "stdout", "orStops": true`), so a learner input may crash any slip (`h4-test-median`). [cpp L4 perf]
727. [Could] C++ widget flag `"nullCheck": true` adding `-fsanitize=null -fsanitize-trap=null`, which traps a null member access or reference bind with no runtime library (`h5-sole-and-counted`). [cpp L5 perf]
728. [Could] Python `code` option `"pytestGrade": { "module": "costs", "versions": { ... } }` providing `trial`, `names` and `weak` (tests that never fail on a broken version), replacing about 130 lines of prelude and postlude per item (`h-average-cost-tests`). [pytest L1 perf]
729. [Could] `code` widget: an optional record of the first Run examples result after the tests appear (red or green), readable by a hidden case, so a test-first task can see a red run (`h3-fee-test-first`). [pytest L3 perf]
730. [Could] AUTHORING notes: section 3 gives Pyodide's recursion limit and deepest safe recursion; Python 3.12 `sum` of floats is compensated (ten 0.1s give 1.0, a running total does not); section 5 says a `code` task grades behaviour, so "bottom up" in an objective is taught, not tested (`h-fee-trades`). [graphs-dp L1 and L3 perf, random-vars L1 perf]
731. [Could] Richer `byKey`: a key on the returned value (`test-1:None`, `test-1:TypeError`), a key for an exception raised outside the `call` in script mode, a match on error text, and an entry that lists several messages each with a hidden `when` call. Related to 681. [graphs-dp L2 perf, first-python L2 and L3 perf, plotting L2 perf]
732. [Could] `compare: "raises"` with an optional `match` regex read against the exception message, so a test can require the learner's own refusal rather than NumPy's shape `ValueError` (`h-factor-neutral`). [least-squares L2 perf]
733. [Could] `fresh-check.mjs` code names: skip a helper nested inside the solution's function (`profit` in `strategy_card`), and names the item's own prelude or starter defines (`to_list` in `h4-save-tree`); or say in AUTHORING section 5 that nested helpers count. Third sighting of 655. [options L2 perf, ds L4 perf]
734. [Could] A shared, importable Python harness (`tools/py_grade.py`, one `grade(source, tests)` function) that `code.js` builds its harness text from and numbers scripts import, so each script stops copying `__zq_cmp` by hand (element-wise `math.isclose` at rel 1e-9 and abs 1e-12, `raises` by the exception's MRO, the 700 NaN, DataFrame and dict rules). `docs/reviews/perf-retrofit-6-scripts/harness.py` predates 700; CPython's `np.linalg.solve` raises where Pyodide's returns nan. [numpy-pandas L2 perf, regression L2 perf, trees L2 perf]
735. [Could] Package-bump watch: a census line listing the Python perf items to recheck when Pyodide's pandas or NumPy moves (`h-fills-report` slips rely on pandas 2.2.3), and the session venv for numbers scripts pinned to NumPy 2.0.2 (it has 2.5.4 against Pyodide 0.27.7's 2.0.2), or a census line naming the mismatch. [numpy-pandas L2 perf, plotting L3 perf]
736. [Could] A `warnings` list (category names caught per case) readable from a test `call`, since `quietLib` drops FutureWarning lines and shows SettingWithCopyWarning as plain output (`h-trend-shares`). [numpy-pandas L3 perf]
737. [Should] `code` widget: render the returned Figure or Axes (one PNG under the results) on Run examples and Check, so a learner sees the chart they drew (`h-wealth-peak` is a gating chart task). [plotting L2 perf]
738. [Could] Shared test helper reading the dpi and pixel size of a saved PNG (the pHYs chunk), for the plotting and backtest courses. [plotting L3 perf]
739. [Could] AUTHORING section 5 verb table: "build: `code` where it runs, else `derivation` where the product is written maths", as for design and explain (limits L4, measure-prob L2). [limits L4 perf]
740. [Could] Warning for a starter or solution line wider than the 440 px editor (about 46 characters), which scrolls sideways unflagged. [random-vars L1 perf]
741. [Could] `code` widget `language: "text"`: the editor holds the file as typed, Python never runs it, and prelude, postlude and tests read it as `__learner_source__` (`git/homework-3` `h-ignore-options-repo` would drop its `GITIGNORE = """` wrapper). [git L3 perf]
742. [Could] `tree` canvas: column widths sized to the widest pill in each column, or an overlap warning, since a long leaf name hides its parent pill at 1280 and 440 px (terminal `h-perf-fx-paths`). [terminal L1 perf]
743. [Could] A `shell` widget over a small virtual tree that runs `cd`, `ls`, `mkdir`, `cp`, `mv`, `python3 <file>` and grades the final state and output, since the terminal course can only grade command sequences as text. [terminal L3 perf]
744. [Could] A stdout case graded by `match` shows an empty "Expected output" box on failure; say "Expected the output to match" and show the pattern in words (`h-perf-trade-script`). [terminal L3 perf]
745. [Could] An advisory per-case note on the result row that does not fail the case ("your code read 200,000 slots; a binary search reads about 18"), from a shared read-counting helper (algo-think l9 wraps lists in its own prelude). [algo-think L3 perf]

Status block (session Y inbox numbering, 9 Nov):
- New items: 705 to 745 (41), all open, none implemented.
- Sightings of items already numbered, not renumbered: 700 (opt-dash L3, validation L2, fin-ml L2), 701 (puzzles L4, measure-prob L3, ito L3, contests L3, limits-thm L3, pdes L1, options L3), 703 (linear-maps L3, micro L3, taylor L1, conditional L2), 697 (backtest L4, folded into 718).
- 80 inbox bullets read (every bullet added after the session X triage); each is marked "numbered n" in `docs/BACKLOG-INBOX.md`.

746. Done [Should] (docs/briefs/engine-gen.md, Agent 1 item 2) In-app hours shown apart from outside-study hours. `ZQ.hours` (`app/js/hours.js`) gains in-app and outside figures per lesson, level, course, topic, stage and role: in-app is authored lesson minutes plus each level's review (20 min) and homework (45 min) unless the file states minutes, plus the topic exam's minutes shared by lesson weight; outside is stored less in-app, floored at 0. Learn's header, stage pills and exit card, topic headings and Paths view, the course page, Setup's stage rows, `docs/readiness.md` and `docs/curriculum.md` show both, in-app first; none shows the stored total alone.
746 status: done. Files: `app/js/hours.js` (build inputs `setMinutes`, `examMinutes`; `splitLabel`, `fmtH`), `app/js/content.js` (stage and topic `hoursApp`, `hoursOut`), `app/js/screens/{learn,course,setup}.js`, `app/css/screens/course.css`, `app/tools/{hours-source,readiness-sums,curriculum-hours,validate}.mjs` (manifest `lessonMinutes`, `setMinutes`), `content/readiness.json` (`hoursInApp`, `hoursOutside`, written by `readiness-sums.mjs --write`), `docs/AUTHORING.md` section 14. Test `tools/test-hours-split.mjs` (209 checks). Allowances are the brief's "fixed allowance per set"; the 20 and 45 are this pass's choice and live in `hours.js`.
747. Done [Should] (user decision 9 Nov, `docs/reports/review-size-audit.md` route 1) A test-out draws 5 review items and passes at 4 of 5 (0.8), so a review of 10 items gives two papers with no repeated item (8 items repeat exactly 2).
747 status: done. Files: `app/js/prereq.js` (`TESTOUT_N = 5`), `app/js/screens/review.js` (comment number only), `app/tools/test-met-rule.mjs` (new test 747 runs the real draw expression from `review.js`; rule 2 test now 4 of 5), `app/tools/playthrough.mjs` (fixture counts), `docs/AUTHORING.md` section 11 ("5 items, pass at 4"; "10 or more"). Stored state is untouched: a test-out passed under the old rule stays passed. The pass count is derived (`ceil(5 x 0.8) = 4`), and no learner-facing text states a count. Report `docs/reports/engine-747.md`.

## Engine pass G and C (`docs/reports/engine-gen-2.md`), items 800 to 829 (brief `docs/briefs/engine-gen.md`)

Generated fluency sets (G, 800 to 819): 20 fresh typed-answer items per procedural lesson, authored as JSON only; author side `docs/AUTHORING.md` section 16.

800. Done [Must] Content shape: `content/courses/<course>/fluency-<lesson>.json`, one set per lesson, found by file name (no `course.json` edit); fields `id`, `lesson`, `title`, `n`, `pass`, `minutes`, `families[]` (`id`, `weight`, `skill`, `vars`, `let`, `where`, `prompt`, `widget`, `wrong`, `solution`).
800 status: done. Schema in `tools/fluency-rules.mjs` (`checkSet`) and `js/engine/gen.js` (`checkFamily`).

801. Done [Must] Safe evaluator, no `eval` and no `Function` (`js/engine/gen.js`): `+ - * / ^ %`, comparisons, `and`/`or`/`not`, `gcd lcm abs min max floor ceil round(x, dp) sqrt comb fact sign`, exact rationals (BigInt) until a root or fractional power makes a float.
801 status: done. 261 unit cases in `tools/test-fluency.mjs` (operators, every function, 30 error cases including `constructor`, `__proto__`, `eval`).

802. Done [Must] Templates and formats in `prompt`, `widget`, `wrong`, `solution`: `{x}`, `{x:+}`, `{x:c}`, `{x:+c}`, `{x:()}`, `{x:frac}`, `{x:+frac}`, `{x:dpN}`, `{x:+dpN}`, `{poly(v; c2, c1, c0)}`, any expression before the colon; `{{` and `}}` are literal braces (LaTeX is written `\\frac{{{p}}}{{{q}}}`). `+frac` and `+dpN` are additions to the brief's list, each with a test.
802 status: done. Every format has unit cases; `poly` has 12.

803. Done [Must] Seeded drawing: `vars` `int` (with `step`), `pick`, `not`; `let` in order; `where` (redraw, 60 tries per question); one stream per question from `ZQ.arith.rng`; families round robin by weight (smooth weighted round robin); no two prompts equal in an attempt.
803 status: done. `ZQ.gen.generate(set, seed)`; the same seed gives the same attempt, in the browser and in node.

804. Done [Must] Content loader: `ZQ.content.fluencyList()`, `fluencyFor(course, lesson)`, `fluencySet(course, id)`; the manifest lists sets under `fluency`; a registered fixture (`_setFluency`, `_addFluency`) counts as a real set for the page load (the test hook; no content file).
804 status: done. `manifest.json` is unchanged while no set exists.

805. Done [Must] A generated item is shaped for `ZQ.player.runSet` (`ZQ.gen.playerItem`): `question`, `widget` (numeric or expression, graded by the existing widgets unchanged), `feedback.byKey` (the matched `wrong` line then the solution steps), `explain`.
805 status: done.

806. Done [Must] State `ZQ.state.fluency` (`result`, `get`, `list`): per set attempts, best score, last score, last pass date and per family right and wrong counts; `partial: true` (leaving part way) keeps only the family counts. No skill score, streak, XP, met rule or gate moves.
806 status: done. Checked by the playthrough (the save before and after an attempt is identical outside `fluency` and hours).

807. Done [Should] `ZQ.setPage` (the review set page) takes `back`, `backLabel`, `overview: false`, `againRoute` and a `verdict` line; `runSet`'s test hook gains `answerWrong()`.
807 status: done. Existing pages unchanged (defaults).

808. Done [Must] Route `#fluency/<course>/<set id>[/<seed>]` (`js/screens/fluency.js`): start card (pass mark, no list of questions), one item a screen, one try, no hints, result with score, pass or not, "Go again" (a new seed); 440 px.
808 status: done.

809. Done [Should] The result is recorded through `ZQ.state.fluency.result` and the time logged as review hours; leaving part way is not an attempt.
809 status: done.

810. Done [Must] Today lists a set under a "Practice" heading in the Due card, after the due work, until it is first passed and only when its lesson is done (newest lesson first, at most two rows).
810 status: done.

811. Done [Must] The lesson's card on the course page carries a Fluency row (status, Start or Go again); the lesson's end card offers the set.
811 status: done.

812. Done [Must] Validator: schema (file name, `id`, `lesson` on the course map, `n`, `pass`, `minutes`, family fields, widget kinds and fields, `wrong` shapes, static name and function checks, braces), voice rules and the 35-word gate on the text as drawn, fixtures checked on every run.
812 status: done. Rules in `tools/fluency-rules.mjs`; 30 scratch cases in `tools/test-validate-fluency.mjs`.

813. Done [Must] Validator sampling: every family at 200 seeds: every placeholder filled, the typed answer graded correct (numeric through the numeric grading; an expression by text, in full by 815), each `wrong` not correct, redraw rate at most 80%, at least 60 distinct prompts (warn below 60, error below 25).
813 status: done.

814. Done [Must] `tools/fluency-sample.mjs --set <course>/<set id> [--family id] [--seed s] [--n k] [--json] [--stats]` (also `fixture/<id>` and `--file`): prompts, answers, wrongs, solutions and variable values.
814 status: done.

815. Done [Must] `tools/test-fluency.mjs --local-cdn <pkgs>`: unit tests of the evaluator and every format; every family of every set at 50 seeds in the real browser grader (answer, accept forms and upToConstant correct; each `wrong` not; for a `form` family the prompt's own expression typed back fails).
815 status: done. 281 checks on the fixture.

816. Done [Must] `playthrough.mjs --fluency <course>/<set id>` (also `fixture/<id>`, repeatable): a failing attempt, same seed repeats, Go again draws new numbers, a passing attempt, the save, Today row appears and clears, the course row, the lesson's end card, a part-way leave, nothing else in the save moves, no overflow at any width; `--all` plays every set after the sets, and the fixtures.
816 status: done. Green at desktop and `--mobile`.

817. Done [Should] `census.mjs` prints "Fluency sets N (families M)".
817 status: done.

818. Done [Must] Fixture `app/tools/fixtures/fluency/fluency-l3-opening-brackets.json` (`"sample": true`, five families: numeric, expanded, factorised, upToConstant, fractions), never under `app/content/`.
818 status: done.

819. Done [Must] `docs/AUTHORING.md` section 16 (every `vars` kind, every `let` function, every format with an example, `where`, choosing `form`, running `fluency-sample.mjs`, what the validator samples, the recompute script, a checklist) and `app/README.md`.
819 status: done.

Cumulative weekly review (C, 820 to 829): a weekly mixed set drawn from every met level, due on Today, not opt-in, no gate.

820. Done [Must] State `ZQ.state.cumulative` (`status`, `postpone`, `record`, `seen`, `history`): due seven days after the last review was finished, the first seven days after the first level was met (`prereq.met`); postponing keeps it due; a review left part way is not a review (it keeps what was served); 100 history rows, 3000 seen uids; old saves load with an empty block.
820 status: done. Eight cases in `tools/test-cumulative.mjs` part B.

821. Done [Must] `ZQ.select.cumulative.build(model, { n, seed })`, the pure selection: tier 1 generated items from the Fluency families of met levels' lessons (weighted by wrong counts and age), tier 2 authored items never seen, tier 3 review items least recently seen; at most four from one course, relaxing only when too few courses are met; neighbours from different courses.
821 status: done. Eleven cases in part A (with and without Fluency families).

822. Done [Must] `ZQ.select.weeklyReview()` builds the model from the live save and content (met levels, fluency sets and their family counts, unseen bank items and unsat topic-exam items on met courses, the quiz and review items of the twelve least recently covered met levels) and resolves the items for `runSet`; no long-form or code item.
822 status: done. Part C on the real content.

823. Done [Must] `ZQ.select.weeklyFinish()` records the result: history row (date, score, per-level misses), authored misses to the redo queue (their own ids), family counts to the Fluency save (not an attempt), skill scores as a practice set does, seen uids; a generated miss only moves the family counts.
823 status: done.

824. Done [Must] Route `#weekly` (`js/screens/weekly.js`) on the shared set page: start card with "Not today", twenty items one try each, result with misses by level.
824 status: done. `ZQ.setPage` gains `later`.

825. Done [Must] Today's Due card lists "Weekly mixed review" when due (postponed today and overdue read differently), above the practice rows.
825 status: done.

826. Done [Should] The weekly review is never a gate: the met rule, lessons, reviews, exams and performance records are unchanged by it.
826 status: done. Checked in `test-cumulative.mjs` (before and after) and by the playthrough.

827. Done [Must] `tools/test-cumulative.mjs`: selection rules on seeded states, with and without Fluency sets, the schedule, the recording.
827 status: done. 25 cases.

828. Done [Must] Playthrough routes block (`cumulativeChecks`): nothing due on the first day, the state clock eight days on, the card appears above the practice rows, "Not today" keeps it due, the review is played (20 items) and recorded, the card clears, due again after seven days; no overflow at any width.
828 status: done. Desktop and `--mobile`.

829. Done [Must] `docs/AUTHORING.md` section 16 "The weekly mixed review" and the report `docs/reports/engine-gen-2.md`.
829 status: done.

Raised later (fluency quadratics), the answer forms of a typed expression and numeric answer:

830. Done [Should] `expression` `"form": "factorised-fully"`: as `factorised`, and no bracketed factor may still hold a common whole-number factor or a quadratic that factorises over the integers, so `(2x+4)(x+3)` fails for `2(x+2)(x+3)` and `(x^2-4)(x+1)` fails for `(x-2)(x+2)(x+1)`. An equal answer not fully factorised returns the key `form`, default line "Factorise fully: a bracket still has a common factor."
830 status: done. `ZQ.grade.shapeFullyFactorised`; a quadratic factorises when its discriminant is a perfect square (rational roots, so `4x^2-9` and `x^2+3x` fail as well as integer roots). Cases in `tools/test-answer-forms.mjs` part 1.

831. Done [Should] `expression` `"form": "completed-square"`: `a(x+p)^2+q` with a, p, q numbers or fractions (a may be 1 or negative), either order of the two terms, the number q may be left out; refuses the expanded form and any other equal shape. Default `form` line "Write it as a bracket squared plus a number."
831 status: done. `ZQ.grade.shapeCompletedSquare`; the x inside the bracket has coefficient 1 and p must not be 0. Cases in `tools/test-answer-forms.mjs` part 2.

832. Done [Should] A set answer for `expression` and `numeric`: `"answers": [...]` with `"unordered": true`, typed with commas (`2, -5`, `x = 2, x = -5`, `x = 2 or x = -5`, `{2, -5}`), a missing or extra value returns the key `count` with the line "This question needs 2 values, separated by commas. You gave 1."; `\pm` (and `±`, `+-` in a numeric field) in the input stands for both values; the maths keyboard of such an item has a comma and `\pm` and a numeric one opens the text phone keyboard.
832 status: done. `ZQ.grade.exprSetGrade`, `numSetGrade`; wrong sets are comma-separated lists (`tex` or `value`); in exams the model answer shows the set.

833. Done [Should] Fluency `vars`: a pick of tuples, `{ "pick": [[1, 6], [2, 3]], "as": ["r", "s"] }`, sets several names from one draw (numbers or text), so no `where` is needed to tie them.
833 status: done. `gen.js` `checkFamily` and `draw`; section 16 documents it.

834. Done [Must] Validator schema for the new fields and forms (`answers`, `unordered`, `count`, the two forms), `fluency-rules.mjs` and `fluency-sample.mjs` read set answers, `tools/test-fluency.mjs` grades set answers and both forms in the real widgets (the prompt's own expression typed back must fail), `tools/test-answer-forms.mjs`, five new fixture families, `docs/AUTHORING.md` (the `expression` and `numeric` sections, section 16) and the report `docs/reports/engine-830.md`.
834 status: done. They work in lessons, reviews, homework and exams as well as Fluency.

Raised later (the first Fluency content wave), engine pass 835 onward:

835. Done [Must] `tools/test-cumulative.mjs` failed 5 of 25 once real Fluency sets existed: the weekly review's per-course cap with several sets in one course must hold, and the tests must not depend on which real sets exist.
835 status: done. The cap in `select.js` was not broken (the test that draws from real content already held it at four per course); the fixtures wrongly read the real sets. Part C now reads the real sets once, starts every case with none and registers the fixture itself; one new case puts every real set in force and checks no course gives more than four. 26 of 26.

836. Done [Must] Plain-text `ln`, `log`, `exp`, `sin`, `cos`, `tan`, `sqrt` before `(` in `answer`, `accept` and learner input are the functions, not a product of letters (`ln(97)/ln(4)` equalled `97/4`).
836 status: done. `plainFns` in `grade.js`, first step of `prep`; a name behind a backslash, inside a longer word (`arcsin(`, `sinh(`) or without a bracket is untouched. `tools/audit-plain-functions.mjs` lists every such entry in `app/content` and what the fix did to it (115 entries; the list is in `docs/reports/engine-835.md`). Cases in `tools/test-expr-equations.mjs` part 1.

837. Done [Should] A Fluency answer the grader returns with key `length`, `form` or `count` shows that key's line and then the `solution` steps, as any other wrong answer does.
837 status: done. `notYetLine` in `player.js` for a generated item.

838. Done [Should] Fluency `let` and `where`: functions `ln`, `log10`, `exp`, `sin`, `cos`, `tan` (radians), the constant `pi` and `if(cond, a, b)`; a `where` that uses only vars is tested before any `let` is worked out; a `let` that divides by zero rejects the draw instead of raising an error.
838 status: done. `gen.js` (`FUNCS`, `CONSTS`, lazy `if`, `splitWhere`, the let catch). `pi`, the new function names and `if` are reserved, and no existing set used them as names. Existing sets draw the same items (the random stream and which draws are accepted are unchanged). `tools/test-fluency-reach.mjs`; fixture families `log-significant`, `height-with-sine`, `divide-reject`; AUTHORING section 16 (functions table, where). Deferred: `log(x, b)`, `asin`, `acos`, `atan`, `e`, and a degree form of the trigonometric functions.

839. Done [Should] A `wrong` entry may carry `"when": "<condition>"`: the slip is offered only on draws where it holds, and the validator's "wrong equals answer" check respects it.
839 status: done. `gen.js` `draw` and `checkFamily` (the validator, `fluency-sample.mjs` and `test-fluency.mjs` read the drawn list, so they follow). Unit cases in `tools/test-fluency-reach.mjs`; fixture families `mono-derivative`, `height-with-sine`, `divide-reject`, `exact-angle`, `fractional-coefficient`.

840. Done [Should] Fluency formats: `{mono(v; c, k)}`, power 1 never written by `poly` or `mono`, `cfrac` and `+cfrac`, `(frac)`, `sfN` and `+sfN`, and `{falling(n; r)}`; the surd text var of `poly` documented.
840 status: done. `gen.js` (`monoText`, `fallingText`, `sigFig`, the `SPEC` pattern). `poly` already wrote no power of 1, so only `mono` is new there. `dp` above 10 and `sf` outside 1 to 10 are now static errors as well as draw errors. Not done: a numeric `tol` stated in units of the last figure (authors give `abs` half a unit, as in section 16).

841. Done [Should] `expression` `"form": "fraction"` (whole number or one fraction in lowest terms; a decimal or an unreduced fraction returns key `form`) and `"form": "exact-angle"` (a multiple of pi in lowest terms; refuses degree signs, decimals and an unreduced multiple); `simplified` is unchanged.
841 status: done. `ZQ.grade.shapeFraction` and `shapeExactAngle` read the typed text (the engine's canonical form reduces `\frac{14}{18}`), called from the expression widget `formOk`, `exprFormOk`, the validator's form list and `gen.js`. Default lines for both. `tools/test-answer-forms.mjs` part 4b and the widget cases; fixture families `fraction-lowest`, `exact-angle`.
842. Done [Should] A Fluency set's saved record is keyed by course and set id, so two courses holding one set id never share a record; the weekly review's family counts use the same key.
842 status: done, and no code fault found. `ZQ.state.fluency` has always keyed `<course>/<set id>` (state.js `fluencyKey`), and the weekly review reads and writes the same key through `fluency.get` and `fluency.result`, so no migration and no legacy key exist. The shared record seen in the sharded run was the playthrough fixture `fixture/fluency-l3-opening-brackets`, which declares `"course": "equations"` and the same id as the real set, so the two sets truly are one key; that is a tool fault. The playthrough now clears the set's record before each set is played. `tools/test-fluency.mjs` checks two courses with one set id keep separate records.
843. Done [Should] Today's Practice list shows at most two Fluency rows (the most recently finished lessons first) and one "More Fluency sets" row to a full list at `#fluency-list`; the playthrough reads the full list; `--fluency-all` plays every set in one profile.
843 status: done. Cause: Today has always capped the rows at two (`flu.slice(0, 2)`) with a caption and no link, so from the third finished lesson in one profile the set under test fell outside the rows, and the playthrough probe read only those rows. The cap is right for the learner, so the product fault was only that the overflow had no way in: the caption is now a row leading to `#fluency-list` (fluency.js, every set by course with lesson done or not and passed or not). The tool fault was the probe: it now accepts a Today row or an open item in the full list. AUTHORING section 16 states the rule. Report `docs/reports/engine-842.md`.

844. Done [Should] Planted-wrong-solution check as a tool (KNOWN_ISSUES "Protocol 6 watch"; reviews `review-drills-dsa-a-b`, `review-drills-dsa-c-d`): a drill may carry `planted`, an array of `{ "code", "slip" }` wrong solutions; `node tools/planted-check.mjs --drill <id> | --all-drills [--require] [--local-cdn <pkgs>]` runs the model solution, the starter and each planted solution against the hidden tests in Pyodide or the C++ toolchain, and fails when the model fails or any wrong solution passes every test.
844 status: done. The runner is `playthrough.mjs --drill <id> --planted` (new `plantedOne`, using the same `drillReady`, `drillSubmit` and hooks as `--drill`); `planted-check.mjs` picks the drills, reads the `PLANTED-FAIL` and `PLANTED-OK` lines and adds `--require`. Validator checks the shape only. Test `tools/test-planted-check.mjs` with fixtures in `tools/fixtures/planted/`. No existing drill holds wrong solutions under another name, and no content was edited.

## Problem sets

Raised by the chained-problems decision (DECISIONS "Chained problems", session Z; PLAN 2d item M; brief `docs/briefs/chained.md`). A per-level content kind, `problems-<n>.json`, for chained problems. Items 845 to 851; report `docs/reports/engine-problems.md`.

845. Done [Must] The file kind `problems-<n>.json` and its validator rules: `{ id, course, level, items: [3 to 5], title?, minutes? }`, every item with 3 to 5 `parts` and no `longform` or `code` part, difficulty 3 to 5 with at least one 5, `skills` from the level's own lessons, no `timed`, `pass` or `dueDays`; every review item rule applies; a level without a file is not an error; the manifest lists each set under `problems`.
845 status: done. `checkProblemSet` in `tools/validate.mjs` (called from `checkSet` with kind `problems`; found by file name, like Fluency sets) and the fixture check; `tools/test-validate-problems.mjs` (33 scratch cases).

846. Done [Must] Loader, route and set page: `ZQ.content.problemsFor`, `problemsList`, `problems`, `_addProblems` (test hook); route `#problems/<course>/problems-<n>` on the shared set page; untimed, repeatable ("Go again"), not a gate; each part graded with its own feedback, item credit as the `parts` rules say.
846 status: done. `mountProblemSet` in `js/screens/review.js` (no new player); `ZQ.state.problems.finished` saves attempts, best (in items, part credit counted) and last score; it locks and unlocks with its level (`levelHolding` in `js/prereq.js` knows `problems-<n>`).

847. Done [Must] Listing: the level review's card on the course map carries a "Problem set" row with a button, and the review's result page links to it.
847 status: done. `problemsRow` in `js/screens/course.js`; the row is hidden while the level is locked.

848. Done [Should] XP on the homework scale: 50 and 5 an item right, and mastery points, on the first finished attempt only; no redo queue; a left set records its time and nothing else.
848 status: done. `problemsFinished` in `js/state.js`. Nothing else moves (reviews, homework, met levels, redo queue, performance record); `tools/test-problems.mjs` and the playthrough check it.

849. Done [Must] Weekly cumulative review: the items of the problem sets of met levels join the unseen authored pool (tier 2); an item with parts plays correctly there, a miss queues under the set's own ref and the redo session resolves it with its parts.
849 status: done, and no fault found in the player: an item with parts already played in the weekly review as in a level review (`practiceKind` leaves out a code or long-form part). Changes: `cumModel`, `loadSet`, `source`, `levelOf` and `resolve` in `js/engine/select.js`. Tested in the real player (`tools/test-problems.mjs` part B).

850. Done [Must] Hours: the in-app minutes count the set (stated `minutes`, else 40); the stored topic hours and the census "hours 3,695, gap 0" figure do not change.
850 status: done. `problemsMinutes` in `js/hours.js` `build` (read from `manifest.problems` by `js/content.js`, from the files by `tools/hours-source.mjs`); with no problem file in the content every figure is unchanged. When sets arrive, in-app hours rise and outside hours fall by the same minutes, per level, course, topic and stage; stored hours stay as they are (`tools/test-hours-split.mjs` still holds, and `tools/test-problems.mjs` checks the stored figures).

851. Done [Must] Tools: `node tools/playthrough.mjs --problems <course>/problems-<n>` (also `fixture/<file>` and `--problems all`, inside `--all`, with `--mobile` and `--local-cdn`); `tools/census.mjs` prints "Problem sets n (items m)"; `tools/test-problems.mjs`; the fixture set in `tools/fixtures/problems/`; AUTHORING section 5 and 7, `app/README.md`.
851 status: done. The playthrough checks the course row, a wrong part (its own feedback, part credit, the summary line), the XP rule, a repeat, no gate, and no overflow at the phone width.

Raised later (engine session Z, from the inbox):

852. Done [Must] Mobile overflow: the topic pill on a course page ("1.11 Complex numbers, vector calculus and differential equations") did not wrap, so `complex`, `odes` and `vector-calc` pages were wider than 440 px and `--fluency ... --mobile` failed its course-row check.
852 status: done. `css/screens/course.css`: `.zc-course-body .chip.track` wraps (`white-space: normal`, `height: auto`, `max-width: 100%`, `overflow-wrap: anywhere`). The three 1.11 courses and `vectors` pass `--fluency --mobile`.

853. Not reproduced [Should] Flake: `--fluency` "the same seed drew different questions".
853 status: not reproduced in 2 x 30 repeated same-seed plays (`vectors/fluency-l3-lengths-angles`, `vector-calc/fluency-l5-divergence-and-curl`, alternating a failing and a clean attempt). Ruled out: generation (`ZQ.gen` has no clock or `Math.random`, deterministic by seed, `fluency.js` takes the seed from the route), widget kinds (only numeric and expression, so no option shuffle), KaTeX (a synchronous script, `tex()` cannot fall back to `<code>` after load), the item render (`show` is synchronous). Left: a load-dependent read of `innerText` in the check; no code change.

854. Done [Should] `merge-wave.sh`: a conflict in the generated `app/content/manifest.json` now takes ours and the validator step regenerates it (it no longer ends as UNRESOLVED).
854 status: done. `tools/test-merge-wave.sh` adds a new drill file on each branch, so the two regenerated manifests collide; the old script failed the case, the new one passes.

855. Done [Should] `numbers_lib.py`: `Level` loads `problems-<n>.json` (ref `"problems"`); `check_wrongs` prints a count of "check by hand" lines, the lines with `verbose=True` or `--verbose`.
855 status: done. `tools/test-numbers-lib.py` extended (count versus verbose, a problem set read and checked).

856. Done [Should] Problem sets: the done page note on a clean run reads "Every problem was right first time." (not "Well done."); the result page labels each problem "Problem n." and the first sentence of its prose, cut at about 60 characters (`rowLabel` in `mountProblemSet`, `js/screens/review.js`).
856 status: done. `Well done.` remains in `js/screens/fluency.js` (a passed Fluency set); not in this item.

857. Done [Could] Validator `[answer-form]` warning: a `numeric` problem-set part with a non-integer answer whose question lacks "decimal place", "significant figure", "fraction", "nearest", "per cent" or "%".
857 status: done. `checkProblemSet` in `tools/validate.mjs`; two cases in `tools/test-validate-problems.mjs`.

858. Done [Should] `playthrough.mjs --problems ... --shots`: every part of every problem is shot at 440 px (`<set>-i<item>-p<part>-440.png`), in the first attempt.
858 status: done.

859. Done [Should] Validator: a row of `drills/index.json` that disagrees with its drill file on `name`, `course` or `difficulty` is an error; a non-sample drill file with no row is now an error (was a warning); a row with no file was already an error.
859 status: done. Real content already clean (155 rows, 162 files, 7 sample files unlisted). `tools/test-validate-drill-index.mjs` (8 cases).

860. Done [Could] Validator `[answer-form]` widened (`ANSWER_FORM` in `tools/validate.mjs`): "decimal", "place(s)", "dp", "sf", "fraction", "nearest", "per cent", "percentage", "%", "exact value/answer/result/figure", "in pounds/pence/£/basis points", "ratio". Phrases listed in `docs/AUTHORING.md` section 5.
860 status: done. 137 warnings over the 1.5 sets fall to 1. Six pass cases and one "exactly alone still warns" case in `tools/test-validate-problems.mjs`.


Raised later (engine pass AA 1, numbered from the inbox "Raised later (fluency trig, widening pass)" onward; bullets already covered by 844, 852, 853, 855 to 860 are not repeated):

861. Done [Should] Drill page compares results as the code widget does (NaN equal to NaN, dicts by key, text, bool, pandas Series, float tolerance): one shared comparison. [inbox: drills py a, drills py b]
861 status: done. `JUDGE` in `js/engine/widgets/code.js` gains `__zq_judge(actual, expected, compare, tol)` (the code widget's `__zq_cmp` calls it) and is exported as `ZQ.widgets.codeJudge`; `js/screens/drill.js` dropped `__zq_eq` and uses it, with per-test `tol`. Fixed in passing: the harness case table is now loaded with `json.loads` (a `null` tol is not Python). `tools/test-drill-page.mjs` (15 judge cases in real Python, plus a played fixture).
862. Done [Should] Drill page runs a test's `setup` and `"compare": "raises"`, which the validator accepts. [inbox: drills py a]
862 status: done. The drill harness runs `setup` (and reads its imports with `importHint`) and the `raises` mode (named exception or a subclass; result row reads `raised <Name>` or `no error, the value was ...`); `RULES.raises` gives the Accepted line. Played by `tools/fixtures/drill-page/drill-aa-page.json`, desktop and `--mobile`.
863. Done [Could] Lists (`- item`) and single line breaks in a drill `brief` render. [inbox: drills ci 1, drills cpp]
863 status: done. `block()` in `js/screens/drill-lib.js` renders `- `, `* ` and `1. ` lists (continuation lines join the item); `drill.js` uses it, so both Python and C++ pages share it. `.drl-list` in `css/screens/drill.css`. Unit cases in `tools/test-drill-page.mjs`.
864. Done [Should] A long inline code span in a drill brief wraps at 440 px, and `playthrough.mjs --mobile` fails on horizontal overflow of the drill page. [inbox: drills cpp]
864 status: done. A code span over 24 characters wraps on the C++ page too (the Python page already did); `playthrough.mjs --drill` at 440 px and the other widths fails with "the brief runs past the right edge" when a brief element ends past the clipping column (`briefClipped`). Case: a fixture with an unbreakable formula fails `--mobile` and passes desktop.
865. Done [Should] `allocCheck` passed from a C++ drill to the code widget (`drill-lib.js`). [inbox: drills cpp]
865 status: done. `allocCheck` added to the pass-through list in `js/screens/drill-lib.js`; checked by a source test (no C++ drill uses it yet).
866. Done [Should] `constraints` for a drill's inputs, machine-readable, and a validator check that every example and hidden test satisfies them (error), with a `[no-constraints]` warning for a drill without. [KNOWN_ISSUES session Z protocol 6; reviews drills-py, ci]
866 status: done. `tools/drill-constraints.mjs` (Python-literal call reader, constraint objects, one shared reader); `validate.mjs` errors on a test or example that breaks a stated constraint or a malformed object, warns `[no-constraints]` on a non-sample drill with none. Existing `constraints` strings are untouched and objects are not shown on the page. 210 of 210 existing drills carry the warning; shipped content stays at 0 errors. `docs/AUTHORING.md` section 5; `tools/test-drill-constraints.mjs` (36 checks).
867. Done [Could] AUTHORING states that a drill's `prelude` runs after the learner's code (a code widget's runs before). [inbox: drills py b]
867 status: done. Stated in `docs/AUTHORING.md` section 5 (with the rest of what the drill page runs).
868. [Could] Drill page "Accepted:" line names one rule for the whole drill; a per-test rule on each result row. [inbox: drills py a]
869. [Could] `playthrough.mjs --drill` and `planted-check.mjs` say "drill missing from content/manifest.json, run validate.mjs" instead of a 20 s timeout. [inbox: drills py b]
870. [Could] `planted-check.mjs` and `--drill --why` name the failing hidden test and its actual value. [inbox: drills py b]
871. [Could] `planted` cannot state "too slow" as the slip. [inbox: drills ci 4]
872. [Could] A drill-level hidden helper usable from `tests` but not from the learner's code. [inbox: drills ci 4]
873. [Could] Validator `pace` over 30 minutes warning: raise the threshold for drills (900 to 2,700 s allowed by the ci brief). [inbox: drills ci 1, ci 2, ci 3]
874. [Could] `voice-scan.py` skips `planted[].code` (and `slip` if not learner-facing). [inbox: drills ci 3]
875. [Could] Fluency `poly` with a surd var writes a non-whole coefficient as `\frac{7}{2}`; `mono` writes one term only. [inbox: fluency trig]
876. [Could] `form: "simplified"` applied to each value of an `answers` set. [inbox: fluency quadratics]
877. [Could] A power placeholder for any base (`{pow(k)}` writes nothing for 1); `mono` with a bracketed base. [inbox: fluency limits integrals multivar]
878. [Could] Decision wanted: the four-family cap for Fluency sets (`integrals/fluency-l9`, `l10`). [inbox: fluency limits integrals multivar]
879. [Should] `form: "standard"` for standard form (refuses `0.00042` and `42 \times 10^{-5}`). [inbox: fluency number-sense]
880. [Should] `form: "ratio"` for a ratio in simplest form (`5 : 2`, refuses `10 : 4`). [inbox: fluency ratio]
881. [Could] Thousands separator format in Fluency templates (`{x:dp2}` to `1,271.00`). [inbox: fluency ratio]
882. [Could] Fluency `numeric` widget refuses `over100`; list the two field sets in AUTHORING. [inbox: fluency ratio]
883. [Should] A whole matrix as a typed Fluency answer (keyboard, and how `[[a, b], [c, d]]` is read). [inbox: fluency vectors elimination eigen least-squares]
884. [Could] Maths keyboard of an `expression` item offers $\lambda$. [inbox: fluency vectors elimination eigen least-squares]
885. [Could] A reduced fraction written only when it differs from the working fraction (`{a/b:=frac}` or a text `if`). [inbox: fluency conditional]
886. [Could] `phi(x)` and its inverse in Fluency `let`. [inbox: fluency limits-thm]
887. [Could] A Fluency `int` bound that is an expression of an earlier var. [inbox: fluency testing]
888. [Should] `form: "rectangular"` accepts a whole number times a surd times $i$ (`9\sqrt{3}i`). [inbox: fluency complex odes vector-calc]
889. [Could] `atan` and `atan2` in Fluency `let`. [inbox: fluency complex odes vector-calc]
890. [Should] `--problems ... --shots` at 440 px shoots the "Problem set" row with the review card open and scrolled into view. [inbox: drills ci 4 levels 4 and 5, problems random-vars]
891. [Could] A `numeric` part with `tol`, no `accept` and `unit: "£"` prints "£45.00, to the penny". [inbox: problems random-vars]
892. [Could] `fresh-check.mjs` triage: required form sentences in `STOPLIST` or problem sets compared only with non-problem files. [inbox: problems markov (twice), markov levels 4 and 5, taylor, functions; also the `fresh-check` triage of series]
893. Done [Could] `fresh-check.mjs --file` on a problems set: advisory when an item shares a displayed formula or two stated parameters with a lesson, quiz, review or homework item of its course. [inbox: review problems 1.3 b]
893 status: done. `fresh-check.mjs --file` on a problem set lists, as advisory, a shared displayed formula or two shared specific parameters with a lesson, quiz, review, homework, other set or exam of its course. It finds 4 of the 10 pre-fix reuses the readers found (falling parabola, relative strength, cube root, path and pipe; the rest are by story). 92 advisory lines on the 62 current sets, no hard hit. `tools/test-fresh-check.mjs`.
894. Done [Should] Validator: the number printed after the last `=` or `\approx` in `feedback.correct` lies inside `answer ± tol` (allow parts in units of $10^{-k}$). [inbox: problems limits-thm, problems taylor]
894 status: done. validator `[tight-band]`: the figure `feedback.correct` or `explain.text` prints after its last `=` or `\approx` (within 2% of the answer, outside the band). 77 warnings on current content. `tools/test-validate-band-rules.mjs`.
895. [Could] `[wrong-band]` reads "to n places", prefers the last rounding phrase, skips `unscaled` slips, and respects units. [inbox: problems limits-thm, review problems 1.3 b; KNOWN_ISSUES session AA]
896. [Could] `numbers_lib.py` part checker (form sentence, rounding inside tolerance, printed value) and `check_wrongs` evaluating simple LaTeX in `byKey` lines. [inbox: problems limits-thm level 4, problems counting-chance]
897. [Could] Prose renderer binds a leading `+` or `-` to the following `£` and digits (no break at 440 px). [inbox: problems markov levels 4 and 5]
898. Done [Should] Expression grader: a per-symbol sampling range or domain (`s < 0.5`, `\arcsin x`), both parts of a complex value, and no refusal of a correct form with a tiny term (`\frac{400}{e^{8u}}` for `400e^{-8u}`). [inbox: problems fix pass d, problems integrals, delta session AA, review problems 1.3 c]
898 status: done. real mode now evaluates in the complex numbers (both parts compared: `\sqrt{x-5}` is not `3\sqrt{x-5}`), exact for tiny terms (`\frac{400}{e^{8u}}` equals `400e^{-8u}`, the 1.3 c barbell row), an imaginary side against an undefined one is a skipped point, and `"domain": { "s": [lo, hi] }` gives a symbol its sampling range. Side effect found by `tools/grade-regression.mjs`: ten authored `wrong` entries "0" (vector-calc, answer `2\pi`) used to grade correct and now route to their keys. Tests in `tools/test-expr-equations.mjs` Part 1b.
899. [Should] The `trade` widget takes a one-sided quote. [inbox: audit mm-games]
900. [Could] Validator warns on learner text citing a lesson or homework by number. [inbox: audit mm-games]
901. [Could] Set page: the feedback heading "Not quite right." and a `generic` line beginning "Not quite." read twice. [inbox: problems integrals]
902. Done [Should] `form: "simplified"` refuses some simplest forms (`-\frac{2r}{3}+\frac{s}{3}`, terms over 2) and passes unopened vector or bracketed forms (`3+2.5(t-2)`, `r+\frac{1}{2}(s-r)`). [inbox: review problems 0.2 b, review problems 0.3 a, problems equations, problems functions, problems counting]
902 status: done. `form: "simplified"` collects like terms, refuses an open bracket in a sum and a decimal or fraction a/b before a bracket, and passes a collected single fraction in lowest terms (`simplestVerdict`). The cases of the 0.2 b, 0.3 a readers and the three in the item pass or fail as wanted; `0.2(25n-500)` is refused, `5(n-20)` still passes (an authored accept). `\frac{1}{2}(r+s)` cannot be told from `\frac{r+s}{2}` and passes. `tools/test-answer-forms.mjs` Part 3b.
903. [Could] `expanded` and `factorised-fully` refuse uncollected like terms (`x^2+3x+8x+24`). [inbox: problems quadratics, review problems 0.2 b]
904. Done [Should] A typed left side (`y=`, `A=`, `m(e(x))=`, `f^{-1}(x)=`) is dropped before the shape checks and for nested or inverse names. [inbox: review problems 0.2 b, review problems 0.3 a]
904 status: done. the typed left side is dropped before every shape check (`dropLabel`) and a call whose head letters are not symbols of the answer, with anything in its brackets, is a label (`m(e(x))`, `B(T(n))`, `f^{-1}(x)`, `f(-x)`, `gf(x)`; not `x(x+1)`). Rows of the 0.2 b and 0.3 a readers in `tools/test-expr-equations.mjs` Part 1b.
905. Done [Should] A "Solve" inequality part does not grade the retyped question as correct. [inbox: review problems 0.2 a; KNOWN_ISSUES session AA]
905 status: done. a "Solve" part whose answer is a relation with a lone letter on one side and a number on the other (`h \le 10`, `x = 4`) now needs the learner's line solved too: the retyped question and half-solved lines get the key `form` ("not solved"). Automatic, plus `"form": "solved"` for answers with other letters on the far side (`grade.js` `solvedShape`, `autoSolved`). 0 authored answers, accepts or wrongs change. `tools/test-expr-equations.mjs` Part 1b (the bakery, fridge and van rows of the 0.2 a reader).
906. Done [Could] A thousands comma inside an expression (`12,000-s`). [inbox: review problems 0.2 a]
906 status: done. a thousands comma inside an expression (`12,000-s`, `12{,}000`) is part of the number; `(2,100)` stays a pair. `tools/test-expr-equations.mjs` Part 1b.
907. Done [Could] `numeric` field: a trailing unit or degree sign, a letter and `=` before the value, and a scale for "units of $10^{-k}$". [inbox: review problems 0.3 a, problems equations, problems taylor]
907 status: done. the numeric field drops a letter and `=` before the value and a trailing unit or degree sign (`G.numText`), and `"scale": 1e-5` accepts the true value as well as the scaled one (`G.numGrade`); validator checks `scale`. `tools/test-answer-forms.mjs` Part 3b.
908. Done [Could] Expression parser: a plain-text power with a bracketed exponent (`80*0.9^(n-1)`), and a decimal times a bracket (`0.25(500)`). [inbox: problems series, review problems 0.2 b]
908 status: done. a bracket after `^` is the whole exponent (`80*0.9^(n-1)`), and a decimal before a bracket is a product (`0.25(500)`); `grade.js` `tidy`. `tools/test-expr-equations.mjs` Part 1b.
909. Done [Could] Validator advisories `[tight-band]` and `[wide-wrong-band]` (a band over half its own value). [inbox: review problems 1.3 a, 1.3 b, 1.3 c, review problems 0.2 a]
909 status: done. validator `[tight-band]` (the answer rounded as the question asks lies outside its band; an unrounded answer with a half-unit band: 2 and 70 warnings) and `[wide-wrong-band]` (37). "to k places" is now read as the rounding asked for these two rules. `tools/test-validate-band-rules.mjs`.
910. Done [Should] Validator: an expression `wrong[].tex` that grades equal to a single `answer`. [inbox: problems equations]
910 status: done. validator error `[wrong-equals-answer]`: an expression `wrong[].tex` that `exprGrade` reads as the answer or an accept form; by value with `--local-cdn <pkgs>`, by text without. 0 on current content, so an error. `tools/test-validate-band-rules.mjs`.
911. Done [Could] Validator: an `accept` string "Any form equal to" a value that is not a ratio of whole numbers. [inbox: review problems 1.3 c]
911 status: done. validator `[accept-form]` (warning): a numeric `accept` that says "any form equal to" a value the field cannot type. 6 on current content. `tools/test-validate-band-rules.mjs`.
912. [Could] Validator: a later part saying "Using part n" with no value after it, or using a symbol only an earlier part supplies. [inbox: review problems 0.2 a, review problems 0.3 a]
913. [Could] `answers` sets: `count` key cannot name the missing value; a value cannot be a pair. [inbox: problems functions, problems multivar]
914. Done [Could] The fixed feedback bar covers the last part's input at 440 px once checked. [inbox: problems exp-log, problems series]
914 status: done. `runSet` (`player.js`, `clearBar`) scrolls the checked part's answer box above the bar after the verdict, on a second frame and at 250 ms (the maths in the verdict grows the bar) and on resize, never past the box's own top. `playthrough --problems <set> --mobile` now fails a checked part whose answer box the bar covers at 440 x 956 (it named 134, 94, 98 and 81 px on `exp-log/problems-1` before the fix; `exp-log/problems-1` and `series/problems-1` pass).
915. [Could] Expression "Accepted:" line prints `accept` forms as raw LaTeX source; render as KaTeX. [inbox: delta session AA, problems exp-log, problems functions, problems series, problems integrals, problems counting]
916. [Could] Expression "Accepted:" line says "any expression equal to" when a `form` refuses equal forms (fraction, simplified). [inbox: fluency number-sense, problems equations]

Session AB (engine pass AB, `docs/reports/engine-pass-ab.md`):

917. Done [Must] Deep recursion on every Python surface: in Pyodide 0.27.7 the browser stack ends a recursion that passes through C code at each call (a C `functools.lru_cache`, a generator expression inside `min`), Python dies with no message, later tests are skipped and a right solution is marked wrong. [inbox: fix drills ci 7 ([Must]), review drills ci 8 ([Should]); KNOWN_ISSUES session AA]
917 status: done. `js/screens/drill-worker.js` (shared by the drill page, lesson `code` screens, exams and the bank): `functools.lru_cache` and `cache` are the pure-Python version (no browser stack; about four times slower), the recursion limit is 3,000 at the start of every run, and a run that still overflows reports that test as `RecursionError: maximum recursion depth exceeded. This recursion went too deep ...`, reloads Pyodide in the worker (the page's limit clock is held with `pkgs` messages) and grades the tests after it; an overflow at load is a load error. Safe depths: lru_cache 1,400 calls, plain or dict 2,900 (50,000 with `sys.setrecursionlimit`), about 300 through a generator expression, `sorted` key or `map`. Reproduced first (`lru_cache` 500 deep, two arguments: `Maximum call stack size exceeded`, Pyodide fatally failed); `tools/test-drill-recursion.mjs` (worker cases and the drill page with `tools/fixtures/drill-recursion/drill-ab-recursion.json`). `ZQDrill.results()` now carries `error` and `crash`. Author side: AUTHORING section 5, "Deep recursion".
918. Done [Should] Protocol 6, finding class "the method one step short of the target passes the hidden tests" (packs 3 and 4, 5, 6; `docs/reviews/review-drills-ci-3-4.md`, `-5.md`, `-6.md`). [KNOWN_ISSUES session AA]
918 status: done. `planted[].nearMiss: true` marks the near-miss plant of a `ci-` or `dsa-` drill; validator warning `[near-miss]` on each such drill with no marked plant (190 on current content: 120 with plants but no mark, 70 with none), `nearMiss` must be a boolean (error); `planted-check.mjs --near-miss` fails a drill with no marked plant, and a near-miss that passes every hidden test is named as one. `tools/test-validate-near-miss.mjs`; AUTHORING section 5, "The near-miss".
919. Done [Must] A check across the drills for the input on which a natural recursive solution would exceed the safe depth, and the model solutions still passing on the page. [inbox: fix drills ci 7]
919 status: done. `tools/drill-recursion.mjs` (static: the size of every hidden test's arguments and the machine `constraints` bounds against 2,900, 1,400 and 300; lists the drills whose natural method is recursive; 63 at risk of 235 Python drills). Browser check: `node tools/playthrough.mjs --drills --local-cdn <pkgs>`. The list is in the report; no content edited.

Last inbox heading numbered: "Raised later (problems series)" (end of file at the time of numbering). Session AB also numbered the two recursion bullets under "Raised later (fix drills ci 7):" and "Raised later (review drills ci 8):" (917, 919); the rest of those sections is still unnumbered.

Bank part 2 engine pass (engine pass AB-2, `docs/reports/engine-pass-ab-2.md`; the six [Must] requirements of `docs/briefs/bank-2.md` section 1 and the bank bullets of the inbox "Raised later (bank 2 session 1)", "(bank 2 session 3)", "(bank 2 session 2)" and "(bank 2 session 4)"):

920. Done [Must] B2-E1: Python `code` items in the bank. A bank item or part may carry `widget.kind: "code"` (`language` absent or `"python"`); the deck runs it as a level review page does; right when every hidden test passes; `playthrough.mjs --bank` first checks the untouched starter fails, then pastes `solution`; `fresh-check.mjs --bank` compares the function name with lesson and drill code. C++ `code` stays refused. [brief bank-2 B2-E1]
920 status: done. `validate.mjs` `checkBank` and `checkParts`: only a C++ code item or part is an error; `language` may be left out in the bank; `bankCodeRules`: `[bank-code]` error for no `solution` or a starter equal to it, warnings for a pace outside 240 to 480, six to ten tests, and a `how` ("runs N hidden tests") whose N is not the test count. `player.js` runSet hook `ZQ.test.probe()` grades the open item or part as it stands without marking it; `playthrough.mjs` `bankPlay` calls it on the starter (fails the item when the starter passes) then `answerCorrect` (solution) and `check`, per part for parts, and names the first failing test. `fresh-check.mjs`: drill code names count against a bank item. The deck page and results list needed no change. Fixture `tools/fixtures/bank-code/fixture-code.json`, test `tools/test-bank-code.mjs`; AUTHORING section 5 (bank bullet, Drawn items "Code", validator rules).
921. Done [Must] B2-E2: the `--routes-only` pace check assumed no pace of 200 s or more. [brief bank-2 B2-E2]
921 status: done. the deck sitting in `bankChecks` reads the second dealt item's `pace` (the deck's deals and paces are recorded by `installDeals`) and makes it take pace + 20 s (200 s when it has none); the "Over pace: 1 of" line is required only when that item has a pace. A code item in the sitting waits for Python and is not held against the deck when Python cannot load.
922. Done [Must] B2-E3: `--bank --mobile` changed nothing. [brief bank-2 B2-E3]
922 status: done. `bankPlay` loops over `[DESKTOP, ...EXTRA]` (440 x 956 with `--mobile`, also `--narrow`, `--tablet`), sets the viewport for each loop, and fails an item for a page wider than the window after the answer, after the check and on the result page; failure lines carry " at 440 px". Run over all 32 live bank files at 1280 and 440: 0 failures (report).
923. Done [Must] B2-E4: `numbers_lib.py` bank loader. [brief bank-2 B2-E4]
923 status: done. `Bank("<file id>")` (a `Level` subclass): paths `items[<item id>].widget.answer` (`_walk` reads a non-numeric `[x]` as an element id), `expect(path, value)` or `expect(file, path, value)`, `claim`, `claim_text(path, phrase, ok)`, `stated`, `check_wrongs`, `report`. Case in `tools/test-numbers-lib.py`; AUTHORING "Recompute script".
924. Done [Must] B2-E5: a misspelt bank family passed the validator. [brief bank-2 B2-E5]
924 status: done. validator warning `[bank-family]` when a bank item's first tag is neither a skill id of some `course.json` nor the first tag of an item (an object with tags and a widget, parts or question) in `content/courses/`; the engine family `mental-arithmetic` is allowed and a `sample` file is skipped. 0 on current content (a first draft flagged 15 items, all `mental-arithmetic` or in `sample-draw`). Test in `tools/test-bank-code.mjs`.
925. Done [Must] B2-E6: the results list showed only `question` for a `longform` item. [brief bank-2 B2-E6]
925 status: done. `review.js` `stemOf`: a `longform` item's row shows `widget.prompt` (or `prompt` on a flat longform item), else `question` as before; `bankPlay` checks the first words of the prompt on the result row of every longform item it deals.
926. Done [Should] `ZQ.test.answerWrong(id)` and `playthrough.mjs --bank <file> --why`. [inbox: bank 2 session 1 a]
926 status: done. runSet hook `answerWrong(id)` types the `wrong[]` value of that id (a `unit: "%"` field is typed as `6.18%`, the stored value times 100), the `tex` of an expression slip, or picks that option of a choice or multi; false when the item has no such id; with no id it is unchanged. `--bank <file> --why` deals each item alone once per `wrong[]` id and distractor (the rest of the bank walked to box 30), answers the slip and fails when the line shown is not `byKey[id]`, else the option's `why`, else `generic`, or when the slip is marked right. Code and longform items are skipped. Test: `tools/test-bank-code.mjs` (fixture slips built in the test). On `finance-1`: 32 slip lines shown, 15 of 15.
927. Done [Could] `fresh-check.mjs`: a shuffled choice's option texts were joined in file order. [inbox: bank 2 session 1 b]
927 status: done. in a choice or multi that shuffles (the default), `collect` reads each option on its own and puts a break between them, so no run spans two options; `shuffle: false` keeps them joined. `tools/test-fresh-check.mjs`.
928. Done [Could] Validator `[wrong-band]`: a slip on a rounding half at the asked places. [inbox: bank 2 session 3]
928 status: done (engine pass AB part 3, with item 961). the rule already warns on a tie whose band is under half a unit and is quiet for a band of half a unit; cases pinned in `tools/test-validate-band-rules.mjs`, AUTHORING section 7 says so. No code change.
929. Done [Should] `fresh-check.mjs`: a reused question line below the share gate. [inbox: bank 2 session 2]
929 status: done. for a `--bank`, `--exam` or `--drill` target an advisory line (exit 0, `stem shares n words`) reports a run of 8 or more words in the stem (`prose` and `question`; read as the prose and question together because the inbox case sat in the prose) shared with another unit at any share; `--question-run n`, `--no-question-run`. It does not fire for `finance-2` `fi-forwards-rich-forward` on current content (nothing of 8 words is shared there now). `tools/test-fresh-check.mjs`.
930. [Could] `fresh-check.mjs` sees wording, not set-ups: a shared named model parameter and answer kind (a decay 0.94, a rate, a strike). [inbox: bank 2 session 4]
930 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. needs a parameter extractor (`\lambda = 0.94`, "decay 0.94") and an answer-kind comparison; the existing `scanSetReuse` parameter test (two shared specific numbers) is the nearest and is limited to problem sets; not started.

Last inbox heading numbered: "Raised later (bank 2 session 4)" for the bank bullets only (920 to 930); the other bullets of "Raised later (review holes 0.1 and 0.2)" and later headings are still unnumbered.

Engine pass AB part 3 (`docs/reports/engine-pass-ab-3.md`: grader faults found by second readers; every inbox bullet under the headings "Raised later (fluency and problems number-sense 4 / quadratics 4 / testing 4)", "(review holes 0.1 and 0.2)", "(review holes 1.6 and 2.1)", "(problems estimation)", "(problems regression)", "(problems vectors)", "(problems testing)", "(review problems 1.6 a)", "(review problems testing, vectors)" and "(problems elimination)"):

931. Done [Must] `expression` matrix answers: `[[a, b], [c, d]]` (and MathLive's `\left\lbrack` spelling, and `((a, b), (c, d))`) was not read as a matrix, so no `wrong[].tex` stored as a `pmatrix` could fire and every wrong matrix was told "That is a single value". [inbox: review problems testing, vectors]
931 status: done. `grade.js` `itemsOf` reads a list or tuple of equal-length lists or tuples as a matrix: it has rows and columns for the `length` line, is compared entry by entry with a `pmatrix` and meets every `wrong[].tex` as the key does (the 20 slip lines of `vectors/problems-2` and `-3` fire; an unnamed wrong 2 by 2 matrix gets the generic line, not "single value"). `tools/test-grade-ab3.mjs` Part 1 (six typing forms of right and wrong matrices and vectors); AUTHORING section 3, Vectors and matrices.
932. Done [Could] `expression`: a number in front of a vector or matrix (`\frac{1}{5}(3,4)`, `10[[0.3, -0.1], [-0.2, 0.4]]`) was not multiplied in; entries factored (`[[2(k+3), k+2], [5, 2]]`) were refused. [inbox: review problems testing, vectors; review problems 1.4 a findings 2 and 6]
932 status: done. a number before or after a vector or matrix scales its entries (`\frac{1}{10}[[3, -1], [-2, 4]]`, `0.2(3, 4)`, `[[..]]/10`, `\frac{(3, 4)}{5}`, `2\begin{pmatrix}..`); `scaledLiteral` cuts the text because the engine's own parse of these is an error or a wrong tuple. A letter directly before the bracket stays a call (`f(1, 2)`). Factored entries read through item 931. `tools/test-grade-ab3.mjs` Part 2; AUTHORING section 3.
933. Done [Could] The numeric field stops at unit words and a caret after the number (`234 m^2`, `234 square metres`, `20 km an hour`, `0.4 a day`, `-12 GWh per °C`, `2.5 bp a year`, `21 million shares`, `7 h`) even with `unit` set. [inbox: review holes 1.6 and 2.1; review holes 0.1 and 0.2 (units, one bullet); problems regression (multi-word unit); review problems 1.6 a (third sighting)]
933 status: done. `numText` drops any run of words after the number and, with a `unit` declared, recognises it written any way (`unitCanon`: `m²`, `m^2`, `m2`, `square metres`, `sq m`, `metres squared` are one unit; `km/h`, `kph`, `km per hour`, `km an hour`; `7 h` for hours, `3 metres` for m); a `%` before the words is kept (`0.35% a month`). Still by design: a one-letter unit with no `unit` declared (`3x` is not 3). The validator advisory "question names a unit but the widget has no `unit`" is item 960 (open). `tools/test-grade-ab3.mjs` Part 3; AUTHORING section 3.
934. Done [Could] A plus sign before a positive number (`+42`, `+250`) is not read by the numeric field. [inbox: review problems 1.6 a]
934 status: done. `parseNum` drops a leading plus sign (`+42`, `+£250`, `£+250`, `+2%`); a negative key with a typed `+3` still reaches its `sign` slip. `tools/test-grade-ab3.mjs` Part 4.
935. Done [Should] `form: "simplified"` gives two verdicts for a whole number times a bracket (`3(x-4)` passes, `2(4x-13)` does not). [inbox: review holes 0.1 and 0.2]
935 status: done. a whole number other than 1 times a bracketed sum is refused like a decimal one (key `form`), as the prompts "with no brackets" and the 902 rule ("no bracket left open in a sum") say; a form the author lists as `answer` or in `accept` always passes. `tools/grade-regression.mjs` over every authored text: no real answer changes (six unrendered `{poly(...)}` placeholders of `quadratics/fluency-l16` and `trig/fluency-l4` now pass because they equal their own template text). `tools/test-grade-ab3.mjs` Part 5; AUTHORING section 3.
936. Done [Should] Validator rule, class seen four times: a numeric part asked "in %" or "as a percentage" with no `unit: "%"` and no slip for the percent-or-decimal confusion. [inbox: review problems 1.6 a]
936 status: done. validator warning `[percent-form]`: the question says "in %", "in per cent", "as a percentage" or "in percentage points" and the field has neither `unit: "%"` nor a `wrong` entry at the key over 100 or times 100 (or an id naming percent or decimal). 74 on current content (estimation 16, garch 13, regression 6, stat-models 5, random-vars 5, linear-maps 4, exams 3, momentum-rep 3, mm-games 3, and 1 to 2 in 11 other courses and the bank). `tools/test-validate-band-rules.mjs`; AUTHORING section 7.
937. Done [Could] `\ell(\lambda) =` or `\ell =` typed before an expression answer is not dropped as a label. [inbox: review problems 1.6 a]
937 status: done. `\ell` and `\mathcal{...}` count as symbols for the label check (`SYM0`, `CALLLABEL`), so `\ell(\lambda) =`, `\ell =` and `\mathcal{L}(\theta) =` are dropped like `L(p) =`; a call of the answer's own letters is still not a label. `tools/test-grade-ab3.mjs` Part 4; AUTHORING (typed left side).
938. Done [Could] Validator advisory: a numeric part with a negative key and no `wrong` entry at minus the key. [inbox: review problems 1.6 a]
938 status: done. validator warning `[negative-key]`: a numeric key below zero and no `wrong` value at its absolute value. 241 on current content (exams 21, vectors 11, functions 11, research-int 10, markov 10, and 40 more courses). `tools/test-validate-band-rules.mjs`; AUTHORING section 7.
939. Done [Should] The problem-set playthrough grades an `expression` part only with its stored `answer` and `wrong[].tex`; a matrix slip typed as the question asks was never tried. [inbox: review problems testing, vectors]
939 status: done. `playthrough.mjs --problems <set>` plays one extra pass per slip index, each problem answering its k-th named slip typed as a learner would (a matrix `[[a, b], [c, d]]`, a vector `(a, b)`) in the real field, and fails a slip that is marked right, reaches another key or shows another byKey line (matrix and vector slips always; every expression and numeric slip with `--why`). `ZQ.test.answerWrong(id, true)` types the slip that way; `--bank --why` uses it too. Run over every set with matrix or vector slips: see the report. The unit test cannot see the real field, which is why this pass exists. The validator rule candidate (a `pmatrix` slip on a "row by row" part) is not needed now that every form is read.
940. Done [Could] Validator rule candidate: a `wrong[].tex` holding `\begin{pmatrix}` on a part whose question says "Type it row by row". [inbox: review problems testing, vectors]
940 status: done (not needed). once the grader reads every typing form (item 931) the stored form of a slip no longer decides whether it fires; `tools/test-grade-ab3.mjs` Part 1 and the typed-slip pass of item 939 hold it.
941. [Could] Fluency formats: no format writes a thousands separator (`{x:,}` giving `3{,}300{,}000`). [inbox: fluency and problems number-sense 4]
941 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
942. [Could] Expression `form` for a product of primes (`2^3 \times 3^2 \times 5`). [inbox: fluency and problems number-sense 4]
942 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
943. [Could] `fluency-sample.mjs --json` leaves out a `wrong` entry's own `tol`. [inbox: fluency and problems number-sense 4]
943 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
944. [Should] Expression `form` for a surd constant in simplest form (`simplified` lets $\sqrt{72}$ pass for $6\sqrt{2}$; ENGINE-BACKLOG 670 again). [inbox: fluency and problems quadratics 4]
944 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
945. [Should] Expression `form` for a cancelled algebraic fraction (the typed-back division of `quadratics/problems-4` `p-windy-ride` part 4 also passes). [inbox: fluency and problems quadratics 4; review holes 0.1 and 0.2]
945 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
946. [Could] `fresh-check.mjs` cannot see a story reused with new numbers and words (a per-course list of setting nouns). [inbox: review holes 0.1 and 0.2]
946 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
947. [Could] Validator rules from classes seen three times: `form: "expanded"` with no "multiplied out", "expand" or "no brackets" in the prompt; "Type the top" with no `whole` slip. [inbox: review holes 0.1 and 0.2]
947 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
948. [Could] Fluency: a text var from a `pick` cannot hold a placeholder. [inbox: fluency and problems testing 4]
948 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
949. [Could] Validator `[wrong-band]` on a "Give a whole number." part refuses a slip whose value is not whole; widening it makes it `[wide-wrong-band]`. [inbox: problems estimation]
949 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. needs a rule decision (accept a non-whole value at its own band for an integer part, or say in AUTHORING which rule wins).
950. [Could] Playthrough `--shots`: on a `choice` part at 440 px the feedback sheet covers the lower options in the shot. [inbox: problems estimation]
950 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
951. [Should] A numeric field whose `unit` is not `%` reads a typed % as a hundredth and marks it wrong with the generic line (`stat-learning/problems-4` `p-order-sizes`, `stat-learning/fluency-l16`, `testing/fluency-l15`). [inbox: review holes 1.6 and 2.1]
951 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
952. [Could] `fresh-check.mjs --exam topic-1.6` gives no hit for `s-pareto-losses` against `estimation/homework-2` (shared formula, a `longform` item's `model` not read). [inbox: review holes 1.6 and 2.1]
952 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
953. [Could] Validator rule candidate: `k` decimal places with a half-unit band while the prompt holds `\ln` or "$X^2$". [inbox: review holes 1.6 and 2.1]
953 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
954. [Could] `census.mjs` or the exam number scripts: list each lesson whose key term no exam item holds. [inbox: review holes 1.6 and 2.1]
954 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
955. [Could] A `unit: "%"` part cannot name the slip of typing the decimal (0.0035 for 0.35%): the grader could return a built-in key `decimal` with a default line. [inbox: problems regression; review problems testing, vectors (the decimal its own working prints)]
955 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
956. [Could] The Accepted line prints the band from the stored key's full decimals. [inbox: problems regression]
956 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
957. [Could] `expression` matrix answers: nothing on screen says how to type a matrix before answering (a matrix template key or a `placeholder`). [inbox: problems vectors]
957 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
958. [Could] `tools/grade-regression.mjs`: a `--file <path>` option for checking one new set's `wrong` routing. [inbox: problems vectors]
958 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. `playthrough.mjs --problems <set>` (item 939) now checks a set's matrix and vector slips through the real field; the unit-level `--file` is not added.
959. [Could] `fresh-check.mjs --file` lists the standard constants (0.05, 0.01, 1.645, 1.96, ...) as shared parameters. [inbox: problems testing]
959 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
960. [Could] Validator advisory: the question names a one-letter unit ("in hours", "in metres", "in grams", "in seconds") and the widget has no `unit`. [inbox: review problems testing, vectors; review holes 0.1 and 0.2 (a validator rule for a numeric question that names a unit)]
960 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
961. [Could] `[wrong-band]` and `[tight-band]` do not notice a value that is a rounding tie at the asked places (8.645 to 2 places). [inbox: problems testing]
961 status: done (with item 928's ruling). the existing rule already warns on a tie whose band is under half a unit (`tie-slip-with-a-narrow-band`, `tie-slip-with-the-default-band`, `tie-key-with-a-narrow-band`), and stays quiet for a band of half a unit, which takes in both neighbours; the cases are pinned in `tools/test-validate-band-rules.mjs` and AUTHORING section 7 says so. No code change. Item 928 is closed by the same finding.
962. [Could] Number-script rule candidate: a `wrong` value worked from exact inputs with a half-step band where the question hands the learner a rounded input. [inbox: review problems 1.6 a]
962 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
963. [Could] `fresh-check.mjs --file` passes a task repeated with new numbers (a masked-number run over question sentences). [inbox: review problems 1.6 a]
963 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
964. [Could] Validator candidates from the testing read: a `wrong` value that equals the key rounded one place shorter; a `wrong` band under 0.005 on a part with no places asked; a doubled-tail slip with a half-unit band. [inbox: review problems testing, vectors]
964 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
965. [Could] `fresh-check.mjs` cannot see two vectors reused under other names and scales (an item and a lesson screen sharing two coordinate pairs). [inbox: review problems testing, vectors]
965 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
966. [Could] An inline `pmatrix` of two or more rows in a part's `question` is set at full height inside the line on a 440 px phone: a validator advisory, or render it in `\textstyle`. [inbox: problems elimination]
966 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
967. [Could] `fresh-check.mjs --file` reports a shared two-term linear equation (`2y+z=7`) as a shared formula. [inbox: problems elimination]
967 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.

Last inbox headings numbered by engine pass AB part 3: every bullet under the headings named above (931 to 967); the bank 2 bullets (920 to 930) and "Raised later (bank 2 session 4)" were numbered earlier.

Items raised and closed by the finishing pass of engine pass AB part 3 (`docs/reports/engine-pass-ab-3.md`; from `docs/reviews/triage-bands-ab.md` "Rule changes proposed" and SESSION PROTOCOL 6):
968. Done [Should] `grade-regression.mjs`: a Fluency family, a `{{carry...}}` answer and `tools/fixtures` were graded as authored answers (257 false notes).
968 status: done. a family (an object with `vars`), a `{{carry...}}` answer and anything under `tools/fixtures` are left out; the closing note is 0 on 39,644 texts. AUTHORING section 3 says so.
969. Done [Should] `[tight-band]` and `[wide-wrong-band]` fired on harmless cases (triage rules 1, 5, 6; 149 and 36 warnings, none a fault in the 36).
969 status: done. the printed figure counts only as the answer rounded to fewer places and not a `wrong[]` value (`49{,}988` read as 49,988); the half-unit check only within 0.1 unit of a rounding edge; a wide wrong band only when it reaches the answer band or another wrong value. Warnings 143 to 26 and 36 to 0; `r-t-bar` and `r-best-of-twenty` of `exams/stage-3.json` still warn. Triage rules 2, 4 and 7 (a separate advisory for text rounded more coarsely than asked, "whole number" only from the question, the band measured without float slack) are not done: open, [Could].
970. Done [Should] `fresh-check.mjs` misses an item that reuses another item's numbers under new words (protocol 6, seen four times in review-delta-bank-2).
970 status: done. `--cross-numbers [n]` and `--cross-numbers-all`, advisory; catches findings 1 and 2 as they stood before the fix, not 3 (rounded copies) or 4 (a sentence and one number). 5,618 advisories on current content at n = 3, 344 at n = 5; read the top of the list. Matching rounded copies of a number is open, [Could].

## Engine pass AD part 1 (`docs/reports/engine-pass-ad-1.md`), items 971 to 1027

Raised by session AC and the engine pass AD planning (`KNOWN_ISSUES.md` "(session AC)"):
971. Done [Should] CI job running every number script (28 of 360 failed unseen at the session-start commit).
971 status: done. `tools/run-number-scripts.mjs` and a job in `acceptance.yml`; allow-list `tools/number-scripts-known-failing.txt`. See `docs/CI.md`.
972. [Should] `fresh-check` same-course mode (numbers, matrices up to scale and transpose, 8-word shingles), gated. [KNOWN_ISSUES session AC; protocol 6, third sighting]
972 status: done (engine pass AD part 2, `docs/reports/engine-pass-ad-2.md`); extended by 993 in engine pass AE part 1.
973. [Should] Changed-only `extras problems` jobs took 18 minutes for 12 new sets: a course-wide or manifest dependency in the problem-set hash is the suspect. [KNOWN_ISSUES session AC, CI run 10]
973 status: done (engine pass AD part 2: `--shard` partitions by a hash of `kind|id`).

Numbered from the inbox headings after "Raised later (problems elimination)" (83 bullets; a count in brackets is the number of bullets merged into the item):
974. [Should] A Python code test cannot have a limit under 5 s (`budget` only adds), so one call on the largest input does not separate $O(n)$ from $O(\log n)$. [inbox: bank 2 coding 3 and 4]
975. [Could] `playthrough.mjs --bank --shots` saves only the result page: no shot of a code item's editor, examples or hidden-test rows at 440 px. [inbox: bank 2 coding 1 and 2, 3 and 4 (2)]
976. [Should] A `compare: "fraction"` expect is evaluated in the learner's namespace: deleting `from fractions import Fraction` fails every case with a `NameError`. [inbox: bank 2 coding 1 and 2]
977. [Could] No tool runs a named near-miss method in the real Pyodide worker; CPython timing can pass what the browser fails. [inbox: bank 2 coding 1 and 2]
978. [Could] `[bank-code]` checks the count in `how` but not its wording ("the expected whole number" on an expect that is `None` or a dict). [inbox: bank 2 coding 1 and 2]
979. [Should] No rule catches an explanation that reports the author's own seeded run ("In 2,000 seeded fits ..."), which a learner cannot check. [inbox: review bank 2 a]
980. [Should] `fresh-check.mjs --bank` passes near copies of course items (a lesson screen under new words; the same numbers in another order); related 970, 972. [inbox: review bank 2 a, review bank 2 b (2)]
981. [Could] The pace count treats a `longform` bank item like any other, though `pace` is the speaking time and typing 150 words follows. [inbox: review bank 2 a]
982. [Could] A `unit` value (`"points"` or `"pp"`) under which a trailing % is dropped, not scaled, for "in percentage points". [inbox: review bank 2 a]
983. [Should] `numText` unit forms still unread: "10 basis points", "10 per cent", "55p", "4h", "£1.732m", `°C` on a "degrees" field (`m^2` was done in 933). [inbox: review bank 2 b, problems eigen, delta AC-3 (3)]
984. [Could] A currency code before a number (`CHF 27.50`) or a sign after it (`540 €`) is not read, with or without `unit`. [inbox: problems ratio, delta AC-3 (2)]
985. [Could] `compare: "equal"` cannot tell `1999.0` from `1999` or a tuple from a list, and no field says the inputs must come back unchanged. [inbox: review bank 2 b]
986. [Could] Validator advisory `[signed-answer]`: a question asking for a loss or a fall with no stated sign convention. [inbox: review bank 2 b]
987. [Should] `playthrough.mjs --problems --mobile` stays green when a display equation in `prose` is wider than the 440 px column. [inbox: problems least-squares]
988. [Could] `playthrough.mjs --why` does nothing for `--problems`; a dead slip line is found only by `grade-regression.mjs` (see 926, 958). [inbox: problems least-squares]
989. [Could] `expression` vector answers with fraction entries: rounded decimals get the generic line (no band on entries). [inbox: problems least-squares]
990. [Should] `expression`: a number in front of a vector (`5(0.8,0.6,0)`, `16(3,1)+(2,1)`) gets "That is a single value" unless an `accept` form has that shape. [inbox: review problems 1.4 b, 1.4 c (2)]
991. [Could] `expression`: a unit after a vector (`(-3.6, 4.8) km`) or a £ inside one gets a false or generic line. [inbox: review problems 1.4 b]
992. [Could] Validator candidate: a part asking for a unit vector $\mathbf{e}_k$ with no `wrong` entry equal to the key divided by its length. [inbox: review problems 1.4 b]
993. [Should] Same-course reuse shapes `fresh-check` misses beyond the 972 mode: letter-entry matrices at a set value, a setup met again with other numbers in a later level, a set-up under new wording (an EWMA step), a claim chain (proof), the topic exam not compared, matrices up to scale or transpose, 0 hits where a read found seven. Re-check against 972 when it lands. [inbox: review problems 1.4 b, 1.4 c (2), problems proof, problems analysis, problems linear-maps, review problems proof 1-3, session AC protocol 6 (8); review delta bank 2 merged into 970]
994. [Could] `fresh-check.mjs --cross-numbers` noise: subscripts read as numbers ($L_{22}$), rates of two figures count as distinctive, `wrong[]` slips count as shared, definition formulas ($\varphi_j(\mathbf{v}_k)=1$), Black-Scholes rate arithmetic, puzzle-sequence terms. Wanted: strip `_{...}`, weight short numbers low, skip `wrong[]`, a definition stoplist, skip items tagged `sequence`. [inbox: problems eigen, eigen level 4 (2), ratio, linear-maps, complex (6)]
995. [Could] Numeric fields that are not read: `r>0.28` for "above what value", a two-word unit (`1.26 standard deviations`). [inbox: review problems 1.4 c]
996. [Could] `numbers_lib`: check that a printed quotient in a feedback line rounds the way the part asks ($20/15.81 \approx 1.26$ is 1.27). [inbox: review problems 1.4 c]
997. [Could] `test-validate-band-rules.mjs` fails one case when `ZQ_LOCAL_CDN` is set: the "without" run inherits it. [inbox: session AC main session]
998. [Could] The over-100 warning for `unit: "%"` fires on `wrong[]` values; an upside-down slip forces `over100: true`. [inbox: problems ratio]
999. [Should] Standard form typed as `3 \times 10^4`, `3 x 10^4` or `3*10^4` is not read by the numeric field (only `3e4`). [inbox: problems number-sense; raised to Should in session AO: `2.25 × 10^21`, `2.25 x 10^21` and `2.25*10^21` are marked wrong with no line, and an AI Fluency set now accepts full values (gpt l14 `scale`), review-ai-feedback-nn-train-representations]
1000. [Could] A numeric `form: "decimal"` option (refuse `17/6` where 4 decimal places are asked). [inbox: problems number-sense]
1001. [Could] `[percent-form]` fires on "in %²" (24 widgets), and `unit: "%"` needs the key as a fraction, so its own advice means a re-key of 71 items. [inbox: session AC protocol 6; KNOWN_ISSUES session AC (2)]
1002. [Could] `tools/worktree-base.sh`: reset a worktree not descended from the development branch, so the brief step is one line (seen again in the audits). [inbox: session AC protocol 6, audit micro; KNOWN_ISSUES session AC (3)]
1003. [Could] A trailing % read as the bare number where the label or question asks for per cent (a whole-number key); related 951, 936, 955. [inbox: audit delta batch 2, review problems proof 1-3 (2)]
1004. [Could] Validator: a numeric `accept` line quoting "± x" with x unlike `tol.abs`; a Fluency `placeholder` equal to a reachable key. [inbox: audit delta batch 2]
1005. [Could] Validator: a slip's `abs` band wide against its own value (over a quarter), which takes another slip. [inbox: audit delta batch 2]
1006. [Should] `numbers_lib` coverage mode (`lv.require_coverage()`): fail when a numeric key, table cell or `wrong[]` value was never passed to `expect`. [inbox: audit micro]
1007. [Could] Validator: a choice option whose `why` and `feedback.byKey` text differ. [inbox: audit micro]
1008. [Should] `grade-all.mjs --file` runs no `code` (nor `order`, `longform`) widget, so SESSION PROTOCOL 5's no-browser second read runs no solution or starter in a code course. A `--code` mode under `--local-cdn` (seed: the harness in `docs/reports/ds-L1-3-concepts.py`). [inbox: audit micro, py-found (2), algo-think, ds (5); KNOWN_ISSUES session AC]
1009. [Could] No number script for micro L1 and L2, algo-think L1 to L3, ds L1 to L3; the concepts scripts could seed them. [inbox: audit micro, algo-think, ds (3)]
1010. [Should] The `numbers_lib` code runner (and `py_found_read12.py check_code`) ignores `setup`, `prelude`, `compare: "raises"` and `isclose` on nested values, so correct content exits 1 (py-found L1 to L4). One shared runner. [inbox: audit py-found (3)]
1011. [Could] A code-test mode that runs the learner's own test function against wrong versions of the function under test (`assert True` passes now). [inbox: audit py-found]
1012. [Could] Validator rule for a lesson cited by number or id in learner strings; see 900. [inbox: audit py-found]
1013. [Could] Validator: a `byKey.test-N` line quoting a call that `tests[N-1]` does not make. [inbox: audit py-found]
1014. [Could] An optional `slip` expression on a predict-the-output option or a numeric `wrong[]`, evaluated to check the value its `why` or `byKey` names. [inbox: audit py-found, audit ds (2)]
1015. [Could] Interpreter messages quoted in learner strings are not checked against the runtime (Python 3.12 adds "Did you forget to import ...?"). [inbox: audit py-found]
1016. [Could] A `how` or `byKey` claim that a slow method "cannot finish in time" is not checked against the 5 s limit; an optional `slow` solution the playthrough must see fail. [inbox: audit ds]
1017. [Could] Code quoted in `prose` and `explain` is never run: an optional `claims` list on a screen. [inbox: audit ds]
1018. [Could] Validator candidate: a big-O key with a strictly larger wrong class that is a true loose bound, unless the smallest class is asked for. [inbox: audit algo-think]
1019. [Could] No typed widget grades a logical formula or a set expression ($\land$, $\cup$, complements), which limits what a proof problem can test. [inbox: problems proof; KNOWN_ISSUES session AC (2)]
1020. [Could] The number-script venv has sympy without `antlr4`: a shared `numbers_lib.tex_to_sympy` for the TeX subset content uses. [inbox: problems analysis]
1021. [Could] `form: "rectangular"` refuses an imaginary term of three factors (`-6+6\sqrt{3}i`, `\frac{5\sqrt{3}}{2}i` only in its own shape) with the false line "not in the form a + bi". [inbox: problems complex, review problems complex 1-3 (2)]
1022. [Could] `form: "exact-angle"` refuses plain-text `pi/6` and `2pi/3`. [inbox: problems complex]
1023. [Could] `numbers_lib._numbers` joins tokens across a fraction whose numerator holds braces (`\tfrac{2 \pm \sqrt{-36}}{2}` gives $-362$). [inbox: problems complex]
1024. [Should] `expression` "one fraction" parts: the retyped question grades correct and `form: "simplified"` does not refuse it. [inbox: review problems analysis 1 to 3]
1025. [Could] `expression` tuple answers typed with letters (`a=2, b=5`) get the generic line. [inbox: review problems linear-maps 1-3]
1026. [Could] The weekly full CI run will not fire until `acceptance.yml` is on the default branch (`main` holds no `.github/` or `app/`); an owner's decision, a dispatch meanwhile. [KNOWN_ISSUES session AC]
1027. [Could] Commit the Actions helper (`ci.sh <run_id>`: jobs endpoint, count by status, failed job and step names) as `tools/ci-status.sh`. [KNOWN_ISSUES session AC]

## Engine pass AE part 1 (`docs/reports/engine-pass-ae-1.md`), items 1028 to 1051

Numbered from the inbox headings "Raised later (audit ds)" (round 2), "(audit graphs-dp)", "(audit cpp)", "(audit algo-think)", "(audit contests)" and "(audit limits-thm L4 round 2)" (37 bullets into 24 items; a count in brackets is the number of bullets merged). The 17 bullets above them were already numbered (974 to 1025) and were dropped.

1028. [Should] `feedback.byKey.test-N` lines that name a mistake which cannot show them (a mistake that fails an earlier test, or passes test N): seen in cpp (8 times in two rounds), graphs-dp (12 lines in round 2), contests (24 lines over four reads) and algo-think, far past the three of SESSION PROTOCOL 6. Wanted: an optional `mutants` list on a code widget (source, first failing test, optional symptom), run by `tools/grade-all.mjs` or a node tool through the page grader, asserting that the first failing test is N; seeds: `docs/reports/graphs-dp-L1-3-r3-concepts.py` (86), `docs/reports/cpp-L1-3-r3-concepts.py` (74), `docs/reports/graphs-dp-L1-3-r2-concepts.py` part C (110). Related 1013, 1016. [inbox: audit graphs-dp round 2, round 3; audit cpp, round 2, round 3; audit contests session 12 (6)]
1029. [Should] No tool ties a `wrong[]` value to the method its `byKey` line or `why` names (third sighting in ds, also algo-think `l14` `quiz[2]` and `l13` `screens[5]`, graphs-dp `l8`, `l11`, `homework-3`). Wanted: an optional `slip` (or `derive`, `from`) expression on a `wrong[]` entry that the validator or the level's number script evaluates and compares with `value`. Same ask as 1014, now past the three-times rule. [inbox: audit ds round 2; audit algo-think round 2; audit graphs-dp round 2 (3)]
1030. [Could] Warn on a `feedback.byKey` line for a numeric or expression slip that holds neither the slip value nor a formula. [inbox: audit limits-thm L4 round 2]
1031. [Should] `grade-all.mjs --code` mode (see 1008): a 10-line node loader (`loadPyodide` from the local `pyodide-0.27.7/package`) plus a 30-line Python runner ran every code widget of ds L1 to L3 (32) and algo-think (41) in about a minute (prelude, postlude, setup, solution passes, starter fails). Under node an interrupt buffer stops a loop but not a recursion with no loop in it (naive `fib(90)` ran for minutes), so a per-test limit also needs a `sys.setprofile` deadline or a worker that is killed. The graphs-dp review and homework files carry 12 code items that `--file` skipped. Seeds: `docs/reports/ds-L1-3-r2-pyodide-widgets.mjs`. [inbox: audit ds round 2; audit graphs-dp; audit algo-think round 2, round 3 (4)]
1032. [Should] Hidden tests that rely on the 5 second limit with a thin margin: `graphs-dp/l11-dead-ends` `screens[8]` test 13 (the unpruned walk takes 6.8 s locally, 1.4 times the limit, so a faster browser may pass it); `l8-groups` `screens[5]` test 9 compares wall-clock time with 0.5 s. Wanted: a rule or `tools/` check that a "times out" test fails its named naive version by a stated factor (say 5), or an operation counter in the prelude in place of the clock. [inbox: audit graphs-dp]
1033. [Could] A `feedback.byKey.test-N` line that says "timed out" or "too slow" must name a naive version that the author's script shows failing that test (three graphs-dp lines name a method their test cannot catch). Related 1016, 1028. [inbox: audit graphs-dp]
1034. [Could] graphs-dp has no number script for its lessons, reviews and homework (only three perf scripts); `docs/reports/graphs-dp-L1-3-concepts.py` recomputes the digits at issue. Related 1009. [inbox: audit graphs-dp]
1035. [Could] No node tool compiles and runs C++ with the app's compiler outside the browser playthrough, so "this browser build" claims are checked by no committed script. Wanted: `tools/grade-cpp.mjs` (solution passes, starter fails, for every C++ widget, flags read from `js/screens/cpp-worker.js`), exiting non-zero when any job has no result (the seed `docs/reports/cpp-L1-3-r2-zq.mjs` can exit 0 with no output when the first compile carries extra flags; a plain compile first avoids it). [inbox: audit cpp, audit cpp round 2, round 3 (2)]
1036. [Should] The key `error` on a code widget fires only when the code fails to load: a program that stops, or an exception inside test N, gives `test-N` (`cpp-grade.js` line 736; `code.js`). So `byKey.error` lines that begin "The program stopped" or name `RecursionError`, `TypeError`, `IndexError` are never shown (cpp `l3` `screens[3]`, `homework-1` `items[1]`; algo-think `l5`, `l7`, `l10`, `l12`). Wanted: either the key `error` when the first failing row has a run error, or a validator warning for such a line, and a sentence in `docs/AUTHORING.md` on when the key fires. [inbox: audit cpp round 2; audit algo-think round 3 (2)]
1037. [Should] `algo-think/l12-merge-sort` `screens[2]` (`merge`) accepts `return sorted(a + b)` and a `pop(0)` merge. Wanted: the no-sort postlude that `homework-3` `items[5]` already carries, as a shared snippet a code widget can name. [inbox: audit algo-think round 2]
1038. [Could] `algo-think/homework-3` `items[6]` test 8 (`kth_largest(list(range(5000)), 1)`) does not catch a fixed pivot; a stronger case is `kth_largest(list(range(20000)), 10000)` expecting `10000`. A content fix, listed here because the test shape is an engine author rule. [inbox: audit algo-think round 2]
1039. [Could] `docs/AUTHORING.md`: any byte count from `sys.getsizeof` or pointer width must say "64-bit" or be measured in Pyodide (wasm32: `struct.calcsize('P')` is 4, `sys.getsizeof(1.0)` is 16; ds `l1` `screens[6]` states 8 and 24). [inbox: audit ds round 2]
1040. [Could] `docs/AUTHORING.md`: the hidden tests of a code widget share one namespace, so a cache carries from test to test and "two calls in a row" adds nothing; a test cannot require one learner function to call another (contests `l13` problem C test 10). Possibly a hidden-test option to reload the module per test. [inbox: audit graphs-dp round 2; audit contests (2)]
1041. [Could] `docs/AUTHORING.md`: a console transcript quoting compiler notes must name the flags it was made with (cpp `l13` `screens[4]`), or a check re-runs transcripts marked as from the app's compiler. [inbox: audit cpp round 2]
1042. [Could] `docs/AUTHORING.md`: which `feedback.byKey` line an `order` widget shows (first misplaced line, or any). [inbox: audit graphs-dp round 3]
1043. [Could] A hidden test that `how` or a feedback line calls a boundary test is checked by no mutant (`graphs-dp/l4-islands` `screens[8]` test 6 passes `<` and `<=` alike). `tools/planted-check.mjs` could flip each comparison of the solution and require a failing test. [inbox: audit graphs-dp round 2]
1044. [Could] A read-count cap in a hidden test (`big.looks <= 45`) is checked against the authored solution only (`algo-think/l9` `screens[3]` rejects a correct binary search at three comparisons a pass). Wanted: an author rule that a cap is at least three reads a pass, or a planted variant in `tools/planted-check.mjs`. [inbox: audit algo-think round 3]
1045. [Could] `tools/drill-recursion.mjs` covers drills; no check covers lesson code widgets (`algo-think/l6` `screens[9]` test 5, a chain 500 deep, over the 300-call rule). Wanted: the same depth check for `code` screens, run in the browser. [inbox: audit algo-think round 3]
1046. [Could] A caption and the prose of one screen can describe the same canvas labels differently (`graphs-dp/l6-fewest-steps` `screens[1]`: prose says "visiting order", labels give hops). A validator warning when prose names "order" and the `labels` values repeat a number; low priority. [inbox: audit graphs-dp round 3]
1047. [Could] Positional `feedback.byKey` keys on a `console` canvas (`lN`) are never checked against the line they land on (cpp `l13` `screens[4]`, `l7` one line off for the whole of its life). A validator report under `--why` printing each `lN`, `rN` or `cN` key beside the first 40 characters of its line. [inbox: audit cpp round 3]
1048. [Could] `byKey` keys on the test number only, so a `test-1` line shows for any first-test failure, whatever the cause. [inbox: audit contests]
1049. [Could] Validator: warn on `tol.abs >= 1` for a whole-number answer (contests `l2` `screens[5]` took 29 for 30). [inbox: audit contests]
1050. [Could] Drag-point region feedback is fixed text and cannot quote the value at the dropped point. [inbox: audit contests]
1051. [Could] Add "only if", "every ... because", "almost always" and "as ... promises" to the validator's universal-wording warning list. [inbox: audit limits-thm L4 round 2]
1052. [Must] A passing topic or stage exam attempt now meets a level unless it scored under half (`EXAM_SKILL_FLOOR = 0.5`, `prereq.js` and `state.js`) on an essential skill of the level over its auto rows; before, 0.7 on every skill meant one slip on a two-item skill (topic 0.2, `fn-lines`) kept a level locked with no reason shown. Derived at read time, so a stored attempt unlocks on next load. The locked row names each skill under half with its score. [user report, 16 Nov]
1053. [Should] `reuse-shapes.mjs` `function`, rule too loose (R1, 1 hit): a function under a fraction bar was read as the function itself (`analysis/problems-5` `p-root-sums`, $\sqrt{x}$ on $[0, 9]$, against `integrals/l16` $\int_0^9 \tfrac{dx}{\sqrt{x}}$). A function with its interval is now keyed on the whole quotient. [inbox: delta AE-1]
1054. [Should] `reuse-shapes.mjs` `function` and `transform`, rule too loose (R2, 2 hits): shapes were read from `wrong` entries (`integrals/problems-3` `power-down`, `quadratics/problems-4` part 3 `signs`). No shape is now read from a `wrong` entry, the `byKey` feedback written for one, or an incorrect option (`same-course-reuse.mjs` `shapeStrings`). [inbox: delta AE-1]
1055. [Should] `reuse-shapes.mjs` `pair`, rule too loose (R3, 7 hits: markov 5, regression 2): one-decimal chances paired up in any sentence. A pair sentence now holds no decimal but the two keys (stock decimals and coefficients such as $0.5h$ count) and one of the two values must be a key of the source unit; the true positive (l23, keyed 0.3, "$r = 1 - 0.7 = 0.3$") keeps both. [inbox: delta AE-1]
1056. [Should] `reuse-shapes.mjs` `region`, rule too loose (R4, 1 hit): a plane's intercepts projected on $z = 0$ matched a triangle of another course (`multivar/problems-5` against `vector-calc/homework-3`). The projected form now runs in the same course only; plain corner sets stay app-wide. [inbox: delta AE-1]
1057. [Should] `reuse-shapes.mjs` `function`, rule too loose (R5, 2 hits): a cylinder's equation with the range of $z$ was read as "$x^2 + y^2$ on $[0, 2]$" (`vector-calc/problems-3` `p-can-curl`). A named interval variable must now occur in the function, and a level set keeps its right-hand side. [inbox: delta AE-1]
1058. [Should] `same-course-reuse.mjs` `matrix`, a miss: a symmetric matrix equal to a lesson's after $a\mathbf{M} + b\mathbf{I}$ has the lesson's eigenvectors and was not seen (`eigen/problems-2` `p-oval-pond`, $10\boldsymbol{\Sigma} - 2\mathbf{I}$ of l5 `screens[9]`). A symmetric 2 by 2 matrix with a nonzero off-diagonal and unequal diagonal now also keys on $(p - r)/q$, everywhere the matrix kind runs (same course). It also finds `eigen/problems-3` `p-crab-sizes` against `eigen/review-2` `r-build` and l5. [inbox: delta AE-1]
1059. [Should] The four shape kinds (function, pair, transform, region) are errors, in `--file` mode and in `--all`, not warnings. The 28 hits of `--all` after R1 to R5 and the reflected-cubic fold ($x \to -x$ in the `transform` key, which keeps the `quadratics/problems-4` `p-storage-crate` hit that R2 would have dropped): 15 are waived in `tools/same-course-waivers.json` (nine ruled "stands"; six "owed a content fix, review-delta-ae-1": the crate cubic, `p-oval-pond` twice and `p-crab-sizes` three times, the last two being new finds of item 1058), so `--all` exits 0. `AUTHORING.md`, `chained-prompts.md` and `CI.md` say errors.

Last inbox heading numbered by engine pass AE part 1: "Raised later (audit limits-thm L4 round 2)" (end of file). The 17 bullets from "problems analysis" to "review problems vector-calc" were already numbered (974 to 1025) and were dropped; the 37 after them are 1028 to 1051. The inbox is cleared. Last number: 1051.

Status lines of engine pass AE part 1 (`docs/reports/engine-pass-ae-1.md`):
993 status: partly done. `tools/same-course-reuse.mjs` (so `fresh-check.mjs --file`) now also reads, as advisories, a function with its interval or factorisation (variable renamed; app-wide for a function with its interval, for a cubic or higher and for the heavy terms of a polynomial in two letters), two consecutive part keys held by one sentence of the course, a polynomial or number set shifted and scaled, and a region with its integrand (corners, circle with integrand, end points with route; app-wide). New file `tools/reuse-shapes.mjs`; test `tools/test-fresh-check-same-course-ae.mjs` (the eight session AD findings and four rulings as fixtures under `tools/fixtures/same-course-ae/`); 28 advisory hits on the 116 existing sets, all "to read". Not done: letter-entry matrices at a set value, a claim chain, a set-up under new wording, the topic exam as a source, a story noun in a screen title.
971 status: done; changed-only mode added in engine pass AE part 1 (a green sha cache, `--changed <sha>`; SciPy 1.18.1, sympy 1.14.0 and statsmodels 0.15.0 pinned in `.github/actions/zq-setup/requirements.txt`; `docs/CI.md`).
1028 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
1029 status: done (session AH): engine pass 7 remainder, package 2; docs/reports/engine-pass-7r-pkg2.md: optional `slip` expression on a `wrong[]` entry; `[slip-expr]` warning; `numbers_lib.py` `check_slips`.
1030 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1031 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
1032 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
1033 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1034 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1035 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1036 status: documented in AUTHORING only (session AH, engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md); key unchanged because a change would re-route existing test-N lines.
1037 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
1038 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1039 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1040 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1041 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1042 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1043 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1044 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1045 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1046 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1047 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1048 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1049 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1050 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1051 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1052 status: done in engine pass AE part 2 (`prereq.js` `examMeets`, `examShort`; `locked.js`; `tools/test-met-rule.mjs`, `tools/test-exam-meets-browser.mjs`; `docs/reports/engine-pass-ae-2.md`). `seenAll` dropped from `examMeets` (the exam rows themselves are the evidence). Content follow-up: 109 (exam, level, skill) triples hold one auto item, listed in the report.
1053 to 1059 status: done in engine pass AE part 2 (`tools/reuse-shapes.mjs`, `tools/same-course-reuse.mjs`, `tools/same-course-waivers.json`, `tools/test-fresh-check-same-course-ae.mjs` with a fixture per class; `docs/reports/engine-pass-ae-2.md`). The six inbox bullets "Raised later (delta AE-1)" are these.

## Engine pass AF part 1 (`docs/reports/engine-pass-af-1.md`), items 1060 to 1081

Numbered from the 22 inbox bullets under "Raised later (problems validation)", "(problems ensembles)", "(problems fin-ml)", "(delta AE-1)", "(review problems stat-learning)", "(problems validation)" again, "(review problems validation)", "(review problems ensembles)" and "(review problems fin-ml)". Six (the "delta AE-1" bullets) are the items 1053 to 1058 and two are repeats of 1060 and 1061; they keep a number so that the inbox count matches.

1060. [Could] A `wrong[]` entry above 1 on a `unit: "%"` numeric draws the over-100 warning meant for the key (validator item 515). A slip such as typing the ratio 1.2 as "120%" for a 20% rise cannot be routed without `"over100": true`, which also silences the check on the key. Suggest: apply the over-100 warning to `answer` only, or give a `wrong` entry its own flag. (problems-2 dropped the slip.) [inbox: problems validation]
1061. [Could] `fresh-check.mjs`'s shared-formula advisory compares the displayed text, so an equivalent rewrite escapes it: problems-3 first stated the sign-agreement rule as $\tfrac12 + \arcsin(\rho)/\pi$ (homework-3's form, flagged) and now states $1 - \arccos(\rho)/\pi$ (not flagged). Suggest: normalise a few standard identities, or compare formulas by value at seeded points as the expression grader does. [inbox: problems validation]
1062. [Should] `tools/fresh-check.mjs --file` on a problem set lists as advisory a shared displayed formula even when it is the course's own standard formula ($p = 1/(1 + e^{-F})$, $\sqrt{b(1 - b)/n}$, the Newton leaf step). To reach 0 advisories an author must say the formula in words in the stem. Suggest an allowlist of each course's taught formulas (or skipping formulas that occur in a lesson's `tex` screen), so the advisory keeps its signal for copied setups. [inbox: problems ensembles]
1063. [Should] `playthrough.mjs --problems ... --mobile` passed while an inline KaTeX formula in a part question (the $E[\max]$ bracket, about 520 px) ran past the 440 px column and shifted the whole page sideways in the `--shots` image. The overflow check should measure inline maths in set-part questions, or the validator could warn on an inline `$...$` longer than about 60 rendered characters (author fix used: display maths). [inbox: problems fin-ml]
1064. [Should] `reuse-shapes.mjs` `function`, rule too loose (R1, 1 hit): a function under a fraction bar is read as the function itself (`analysis/problems-5` `p-root-sums`, $\sqrt{x}$ on $[0, 9]$, against `integrals/l16` $\int_0^9 \tfrac{dx}{\sqrt{x}}$). Key on the whole quotient. Already numbered as 1053 (done in engine pass AE part 2). [inbox: delta AE-1]
1065. [Should] `reuse-shapes.mjs` `function` and `transform`, rule too loose (R2, 2 hits): shapes are read from `wrong` entries (`integrals/problems-3` `power-down`, `quadratics/problems-4` part 3 `signs`). Take no shape from a `wrong` entry or an incorrect option. Already numbered as 1054 (done). [inbox: delta AE-1]
1066. [Should] `reuse-shapes.mjs` `pair`, rule too loose (R3, 7 hits: markov 5, regression 2): one-decimal chances pair up in any sentence. Count stock decimals as numbers of the sentence (no decimal but the two keys) and require one of the two values to be a key of the source unit. The true positive (l23, keyed 0.3, "$r = 1 - 0.7 = 0.3$") keeps both. Already numbered as 1055 (done). [inbox: delta AE-1]
1067. [Should] `reuse-shapes.mjs` `region`, rule too loose (R4, 1 hit): a plane's intercepts projected on $z = 0$ match a triangle of another course (`multivar/problems-5` against `vector-calc/homework-3`). Run the projected form in the same course only. Already numbered as 1056 (done). [inbox: delta AE-1]
1068. [Should] `reuse-shapes.mjs` `function`, rule too loose (R5, 2 hits): a cylinder's equation with the range of $z$ is read as "$x^2 + y^2$ on $[0, 2]$" (`vector-calc/problems-3` `p-can-curl`). Require the interval's named variable to occur in the function, and keep a level set's right-hand side. Already numbered as 1057 (done). [inbox: delta AE-1]
1069. [Should] `same-course-reuse.mjs` `matrix`, a miss: a symmetric matrix equal to a lesson's after $a\mathbf{M} + b\mathbf{I}$ has the lesson's eigenvectors and is not seen (`eigen/problems-2` `p-oval-pond`, $10\boldsymbol{\Sigma} - 2\mathbf{I}$ of l5 `screens[9]`). Add it as an advisory for 2 by 2 symmetric matrices with a nonzero off-diagonal. Already numbered as 1058 (done). [inbox: delta AE-1]
1070. [Could] `fresh-check.mjs --file`, a miss across courses: a problem's story is compared with its own course only (`stat-learning/problems-2` `p-ice-cream-van` against `regression/problems-2` `p-sunny-cones`, cones sold regressed on the weather). Add a `--cross-story` advisory: two or more rare nouns of an item's prose shared with one problem-set item of another course. [inbox: review problems stat-learning]
1071. [Could] `fresh-check.mjs --file`, a miss on numbers: 0 hits on `eigen/problems-2` while `p-oval-pond` shares 360, 90, 130, 40 and 14 with `p-crab-sizes` of `eigen/problems-3` (key 90 from "$360/4$" there, "$\sqrt{360/90}$" here). Count numbers of 10 or more shared between two problem-set items of one course, keys and matrix entries included; advise at three, warn at four. [inbox: review problems stat-learning]
1072. [Could] `reuse-shapes.mjs` `transform`, a miss: a factor pair mirrored by $x \to -x$ is not seen for a quadratic (`quadratics/problems-4` `p-storage-crate` base $(x + 2)(x + 5)$ against `l5` $(x - 2)(x - 5)$). Advisory only; a shift alone must not count, since every monic quadratic of one discriminant is a shift of another. [inbox: review problems stat-learning]
1073. [Could] A `wrong[]` entry above 1 on a `unit: "%"` numeric draws the over-100 warning meant for the key (validator item 515). A slip such as typing the ratio 1.2 as "120%" for a 20% rise cannot be routed without `"over100": true`, which also silences the check on the key. Suggest: apply the over-100 warning to `answer` only, or give a `wrong` entry its own flag. (problems-2 dropped the slip.) Same as 1060, raised a second time. [inbox: problems validation]
1074. [Could] `fresh-check.mjs`'s shared-formula advisory compares the displayed text, so an equivalent rewrite escapes it: problems-3 first stated the sign-agreement rule as $\tfrac12 + \arcsin(\rho)/\pi$ (homework-3's form, flagged) and now states $1 - \arccos(\rho)/\pi$ (not flagged). Suggest: normalise a few standard identities, or compare formulas by value at seeded points as the expression grader does. Same as 1061, raised a second time. [inbox: problems validation]
1075. [Must] `fresh-check.mjs` skips `feedback`, `explain`, `why` and option text (`SKIP_KEYS`), so a set that replays a lesson screen with new numbers and the lesson's own feedback lines shows 0 hits. In validation problems-1 to -3, 56 of 79 shared runs of 7 or more words (numbers masked) sit in those fields, one a 13-word sentence shared with l11 (`docs/reviews/review-problems-validation-1-3-scripts/shared.py`). Suggest: an advisory over those fields, with a count per item. [inbox: review problems validation]
1076. [Must] A lesson story replayed with new numbers leaves no shared number and no long stem run (validation p-signal-break and l8, p-fund-flows and l10, p-closed-funds and l11, p-carry-lookbacks and l12). Suggest: a same-course advisory on stems with numbers masked at a shorter run (6 words). [inbox: review problems validation]
1077. [Could] In a `unit: "%"` numeric a learner who types the fraction (0.086 for 8.6%) is compared as 0.00086 and gets the generic line. Suggest: a hint when 100 times the typed value falls in the key band. [inbox: review problems validation]
1078. [Must] `fresh-check.mjs --file` gave 0 hits on `ensembles/problems-2.json` although `p-dividend-importance` is `l8-which-features` screen 0 and `review-2` item 4 with the nouns renamed (`client_id` to `company_id`, borrower to company, leverage to payout ratio; "offers a threshold between every pair of ..."). A noun swap defeats the sentence comparison. Suggest: compare same-course sentences with nouns and numbers masked, as an advisory (`docs/reviews/review-problems-ensembles-1-3.md` finding 1). [inbox: review problems ensembles]
1079. [Should] No tool tests the chain rule of `docs/briefs/chained.md`. `ensembles/problems-3.json` `p-futures-study` has four parts and no question that cites an earlier part. Suggest: validator advisory `[no-chain]` on a problem where no part after the first contains "from part", "of part" or an earlier part's key value (same review, finding 6). [inbox: review problems ensembles]
1080. [Must] `fresh-check.mjs --file` misses a rate that one file writes as a decimal or fraction and another as a per cent: `fin-ml/problems-1` has base rate $5/12 = 0.4167$ with threshold 0.6, `review-1` item 3 has $50/120 = 41.7\%$ with threshold 0.6 (review finding 1). Suggest: normalise per cents to fractions before the number and key-pair comparison. [inbox: review problems fin-ml]
1081. [Should] No tool checks that a `wrong` value is reached from the rounded values the part's own lines print. Four entries in `fin-ml/problems-2` and `-3` take only the unrounded route, and one slip worked from the printed error lands inside the key band (review findings 6 to 9). Suggest: a number-script helper or validator rule that takes each slip as a list of routes (stated inputs, unrounded inputs) and requires every route inside the slip band and outside the key band; pattern `slip()` in `docs/reports/problems-fin-ml-numbers-read.py`. [inbox: review problems fin-ml]
1082. [Should] `retold` is too loose on short lines: 50 of the 93 hits that fire at HEAD stand (54%), 43 are reuse (`docs/reviews/review-reuse-af-hits.md`). Weight does not separate them (a standing recipe line scores 6.5, a retold lesson line 2.3), so the fix is in what counts as a sentence pair, not in the thresholds. [inbox: triage AF hits]
1083. [Should] False positive 1, one sentence counted as two (about half of the stands): the same string held in `widget.options[].why` and `feedback.byKey` of a choice part, or one rule said in `correct`, `generic` and `explain`, each matched to the same single source sentence ("2 retold sentences" for "Failing to reject is not proof."). Count distinct pairs: equal target keys once, and a source sentence backs one target sentence only. [inbox: triage AF hits]
1084. [Should] False positive 2, a rule or recipe in its only words (about half of the stands, overlapping the first): "dividing by $-18$ reverses the sign", "reversing the limits flips the sign", "use the divergence theorem", "divide the dot product by both lengths, then take the inverse cosine". These are stock inside one course and rare across the app. Learn stock sentences per course as well (a sentence key held by three or more files of the course). [inbox: triage AF hits]
1085. [Should] False positive 3, a match made by the masking alone (7 hits): with numbers, maths and rare nouns masked the skeleton left is "That is ..., the ... ending at ..." or "the standard error is" (`markov/problems-3` `p-barrier-note`, `proof/problems-3` `p-even-test-contra`, `eigen/problems-3` `p-branch-sales`, `testing/problems-1` `p-pizza-delivery`). Ask for three informative words in common, or refuse a pair where one sentence is mostly maths. [inbox: triage AF hits]
1086. [Must] The error line and `reuse-hits-report.mjs` print only the strongest pair of a hit. A reader and a fixer need every matched pair (a hit clears only when all but one are reworded): add `--pairs` to `same-course-reuse.mjs` and list them in the report. The triage used a scratch script for it. [inbox: triage AF hits]
1087. [Must] A waiver is keyed by file, item and kind, so waiving a standing rule line hides every later `retold` hit on that item. Add an optional `source` (file) or `text` field to the waiver and match on it. [inbox: triage AF hits]
1088. [Should] `rate`: 2 of 4 stand (0.75 squared against a 56.25% gain; the ruled 3/8). The other 2 are a real shared number set that the `numbers` kind missed: `exp-log/problems-1` `p-rare-coin` and `exp-log/problems-2` `p-drawdown-recovery` both turn on $1.5625 = 1.25^2$ (640 to 1,000 and 32,000 to 50,000). The `numbers` kind could read a ratio of two stated amounts. Exempt the eighths from `rate`. [inbox: triage AF hits]
1089. [Could] `docs/reports/same-course-reuse-af-hits.md` lists 94 hits; one (`ensembles/problems-3` `p-futures-study`) does not fire at HEAD, its sentence is not in the set. Regenerate the report at the commit it is filed with. [inbox: triage AF hits]
1090. [Should] `fresh-check.mjs` missed an identical short feedback line ("You divided the other way round.", l12 screens[2] byKey flip) and close paraphrases of recipe lines (review-2 items[2] generic "Divide each square by $n - k$, add, and multiply by $n(n + 2)$"; l8 screens[4] generic). A content-word Jaccard scan per sentence (maths and numbers masked, flag at 0.5 or more) found them; proposal: add it as an advisory kind, and stop skipping short sentences when they match word for word. [inbox: problems arma]
1091. [Could] `fresh-check.mjs --file` takes about 50 s per arma set and passed the two-minute command cap when three sets ran in one call; a `--files a,b,c` mode that loads the course corpus once would keep a level's check inside the cap. [inbox: problems arma]
1092. [Should] (re-author pass AF) The validator passes a literal backslash before an apostrophe in learner text: `arma/problems-2` read "the true stock\'s $\phi$" on screen until the 440 px shot showed it. Proposal: an error on `\'` in any prose, question, feedback, explain or option text. [inbox: problems arma]
1093. [Could] (re-author pass AF) A reader's exact replacement can raise a new validator warning that the fixer may not reword: the `over` option of `arma/problems-1` `p-ppp-screen` part 5 now trips `[key-length]` (115 against 76 characters), and two `p-dual-listing` lines trip `[O2-long-sentence]`. Proposal: the reader's scratch-copy run includes `validate.mjs` and reports new warnings on its replacement lines. [inbox: problems arma]
1094. [Could] `playthrough.mjs --problems` fails with "the level review's card on the course page has no Problem set row" and "opened in state empty" when `content/manifest.json` predates the set (for example after `git checkout app/content/manifest.json` before a commit, as the briefs ask). Rerunning the validator fixes it; the playthrough could say "set missing from manifest.json: run tools/validate.mjs" instead. [inbox: problems coint]
1095. [Could] `playthrough.mjs --problems <course>/problems-<n>` on a set missing from `content/manifest.json` (after `git checkout app/content/manifest.json`, before the validator rewrites it) fails with a bare `page.waitForFunction: Timeout 20000ms exceeded`. It should check the manifest first and say "set not in manifest: run tools/validate.mjs". [inbox: problems numerics]
1096. [Could] `fresh-check.mjs` lists "2 shared parameters (2.3263 99)" as an advisory on every VaR item of `garch/problems-3.json` (l10 screen 2). The normal 99% quantile with its level is a stock constant, like 1.96 with 95; add standard quantiles (1.6449, 1.9600, 2.3263, 2.5758 with their levels) to the stock list so the advisory is kept for real shared parameters. [inbox: problems garch]
1097. [Must] `fresh-check.mjs --file` gave 0 hits on `stat-models/problems-1` to `-3`, yet two problems are near-copies of items in the course's topic exam: `problems-3` `p-ten-trading-days` part 1 against `exams/topic-2.6` `e-u-from-days` (same question sentence, "Strategy X" and "Strategy Y", same slip ids, "$m(m + 1)/2 = 10$"), and `p-block-markout-tail` against `e-takeover-week` (seven values, three shared, a spike in last place, the scaled-MAD question). Hold a set against its topic exam with the same-course thresholds, not the cross-course ones. [inbox: review problems stat-models]
1098. [Should] `retold` missed slip lines that keep a lesson's skeleton with new numbers: "You divided by N. Two coefficients were fitted, so" (l5 screen 2), "That is the raw MAD" and "That is the ordinary SD" (l13 screen 3), "the slope entry of the inverse is" (l4 screen 3). A five-word masked run shared between two `byKey` lines of the same slip kind would catch them. [inbox: review problems stat-models]
1099. [Could] A chain held in one explain line is not read as a chain: `homework-2` `h-anova-summary` explains grand mean, SSB, MSB, MSW, $F$ and $p$ in order, and `problems-2` `p-venue-markouts` asks them as parts 1 to 4. Split explain lines at sentence ends and semicolons before the three-step match. [inbox: review problems stat-models]
1100. [Should] Problem-set parts that ask an $F$ or $t$ tail area to 4 decimal places have no canvas to read it from, as the lessons have. Say in `docs/AUTHORING.md` whether such a part must state a tail or critical value, or give problem parts a small distribution tool. [inbox: review problems stat-models]
1101. [Could] `tools/fresh-check.mjs` kind `rate`: a derivative coefficient (0.125 in $V'(w) = -0.01 + 0.125w$) was matched to 12.5% in l7 screen 5 because 0.04 appeared in both. The check could skip a decimal that multiplies a variable. Workaround: wrote the coefficient as $2(0.0625)w$. [inbox: problems convex]
1102. [Should] `fresh-check.mjs` `retold` missed slip lines of two short sentences that differ in one number: `arma/problems-2` `p-vol-index-order` part 1 ("You divided by 680. The band shrinks like $1/\sqrt n$.") against review-2 items[0], and `arma/problems-3` `p-inventory-half-life` part 1 ("The decay is geometric: 8.5% of what is left.") against l12 screens[2]. Proposal: with numbers masked, an exact match of a whole `byKey` or `why` line is an error whatever its length. [inbox: review problems arma]
1103. [Must] Same-course reuse does not read the exams that carry the course's skills (`exams/topic-2.2.json`, `exams/stage-2.json` part 2 for arma). Three of sixteen findings of `review-problems-arma-1-3.md` are pairings with stage-2 items (a Yule-Walker item walked part by part, $\hat\rho_1 = 0.45$ with 0.2025, an MA coefficient 0.35). Proposal: add exam items whose `skills` belong to the course to the same-course corpus. [inbox: review problems arma]
1104. [Could] One distinctive parameter on the same task raises nothing: $\hat\phi = 0.915$ (l7 screens[11], start times $\phi^h$) in `arma/problems-3`, and $0.88^5 = 0.5277$ in both `arma/problems-2` and `problems-3` (a key in one, a `wrong` value and an `explain` in the other). Proposal: an advisory when a three-decimal model parameter, or a power of one, is shared by two files of a course. [inbox: review problems arma]
1105. [Should] `fresh-check.mjs --file` (retold, chain test) did not fire on `numerics/problems-2` `p-spread-spline` parts 1 to 3 against the parts of `exams/topic-2.5.json` `e-natural-spline` (four points at unit spacing, rows $4M_1 + M_2$ and $M_1 + 4M_2$, solve for $M_1$, value at the middle of a piece, the same three slips). Check that an exam item's sub-questions and their `wrong` lines count as steps of one source, and that a shared displayed system of equations with other right-hand sides is a signal. [inbox: review problems numerics]
1106. [Should] The chain test reads one source at a time. `numerics/problems-3` `p-stiff-credit-trapezoid` follows l11 screen 3, then l12 screen 5, `r3-ring` and exam `e-stiff-implicit`, and no single source holds three of its steps. A report of "each part of this problem matches a step of some unit of the level" (advisory) would have pointed the author at it. Longform model answers (`h3-stiff-longform`: "so the fast mode flips sign each step and fades slowly") should be read by the sentence test if they are not. [inbox: review problems numerics]
1107. [Must] `fresh-check.mjs --file` on a problem set does not read the exams that carry the course's skills (`exams/topic-2.2.json`, `exams/stage-2.json` for coint). Two of three re-author findings in `docs/reviews/review-problems-coint-1-3.md` (findings 6 and 12; finding 5 from the stage exam) share a story, a number or a chain with an exam item and gave 0 hits. [inbox: review problems coint]
1108. [Should] `retold` missed three skeletons that differ only in their numbers (same review, findings 2, 7, 8, 10, 11): "You divided £1.10 by £0.40 without subtracting the mean." (l6 screens[10], review-2 items[1]) against `problems-2` items[1] and [2]; "is the rough guide. The half-life is $\ln 0.5/\ln 0.98$." (l7 quiz[0]) against `problems-2` items[1] and [3]; "whose root is 25.77. Times 0.5 gives 12.88." (l1 quiz[0], review-1 items[0]) against `problems-1` items[1]. [inbox: review problems coint]
1109. [Must] `fresh-check.mjs --file` on a course's problem set does not read the topic exam covering the course: `garch/problems-1` P1 part 3 is exam `topic-2.2` `e-mixed-window` with sds, share and slip scaled by 0.75, and drew no hit (`docs/reviews/review-problems-garch-1-3.md`, finding 1). [inbox: review problems garch]
1110. [Should] `retold` misses a feedback line that repeats a lesson's generic line with one clause added or one number changed ("Annualise the daily forecast with $\sqrt{252}$, then divide the target by it."; "Solve $0.96^h = 0.5$ for $h$."): 14 reuse findings in the garch sets, none reported (same review, Engine 2). [inbox: review problems garch]
1111. [Could] No check compares the problems of one set, or the sets of one course, for a repeated step with the same slip ids and a shared sentence (same review, findings 15, 16, 27). [inbox: review problems garch]
1112. [Should] Validator candidates: a numeric key whose exact value is a tie at the last stated place with a tolerance that takes one rounding only; a part saying "Using x from part k" whose key differs, at the stated places, from what the printed x gives (same review, findings 8 and 5). [inbox: review problems garch]
1113. [Should] Gate: after any set of a course changes, run `fresh-check --file` on every set of that course; `garch/problems-2` fails at HEAD on a `rate` error raised by `problems-3` (same review, finding 9). [inbox: review problems garch]
1114. [Must] `fresh-check.mjs --file` same-course mode loads only the course folder, so the course's topic exam (`exams/topic-2.5.json` for numerics, found by the course's `topic`) and stage or mock items carrying its skills (`stage-2.json` c-three-pricers, c-error-rates) are not checked for retold chains, number sets or rates. Session AF found re-authors caused by exactly that gap; the same-course corpus should add those exam items. [inbox: problems numerics level 4]
1115. [Should] `fresh-check.mjs --file` gave 0 hits on `stat-models/problems-4`, yet a slip line is word for word in two course files: "You kept $B$ of the gap, not $1 - B$." (`p-quality-six-markets` part 4, l18 screen 4 `byKey.b`, `review-4` `r4-shrink`). Test short lines for an exact match even when most of the line is maths. [inbox: problems numerics level 4]
1116. [Should] `retold` missed exam and review skeletons in `stat-models/problems-4`: "The posterior is Gamma(...) = Gamma(..., rate ...), with mean" (`e-default-rate`), "You left the rate at N. Each ... adds 1 to it." (`r4-gamma`), and the question "Where is the chain after this step?" shared with l16's quiz, `r4-step` and `e-metropolis-log`, whose explain chain (log ratio, exponential, draw, move) the problem asks as parts 2 to 4. [inbox: problems numerics level 4]
1117. [Should] No rule asks a problem-set part that needs a normal tail to give the value or name a source: two parts of `stat-models/problems-4` ask $\Phi$ to 4 places and refuse a reader of a 2-place table (`review-problems-stat-models-4.md` finding 10). A validator warning on a numeric part whose feedback prints `\Phi(` while its question does not would catch it. [inbox: problems numerics level 4]
1118. [Must] `fresh-check.mjs --file` kind `retold` does not read the topic exam for a problem set. Unseen in convex sets 1 to 3 against `exams/topic-2.5`: `p-whole-blocks` part 1 against `e-lp-corner` (the task, both axis-corner slips, "where both limits bind", "price each"), the slip "is a corner, but moving along ... edge" in three problems, and `p-worst-scenario` against `e-local-global-proof` (the worse of scenario losses). [inbox: review problems convex]
1119. [Could] A story held in a few rare nouns is not seen: "pension scheme", "gilts" and "equities" occur in one quiz item of the course (l5 `q5-atleast`) and in `p-variance-limit`; "hedge", "futures", "contract" and the letters $a$, $b$ in l5 screen 6, two homework items and `p-two-futures-hedge`. List the nouns a problem shares with at most two items of its course and flag three or more together. [inbox: review problems convex]
1120. [Could] A problem whose parts are each a different quiz or review item is not read as a chain: `p-worst-scenario` is l3 `q3-interval`, then l4 screen 3, then l4 `q4-epi`. Match each part, with its slips, against single items as well as three-step runs. [inbox: review problems convex]
1121. [Should] `fresh-check.mjs` `retold` missed `numerics/problems-4` `p-digital-pairs` part 4 against l16 `screens[6].question` ("How many times as efficient are the pairs, at equal cost?" with one phrase added) and its `inverted` line against l16 `screens[3]` `fraction` (two sentences, one verb and one noun changed): `docs/reviews/review-problems-numerics-4.md` finding 3. [inbox: review problems numerics 4]
1122. [Should] Validator candidates (same review, findings 1 and 2): a numeric part whose question prints its own key at the stated places; a whole-number key with tolerance 0 that differs between 1.96 and the exact normal point when the question states neither. [inbox: review problems numerics 4]
1123. [Should] `[percent-form]` asks a "%²" question to carry a `decimal` slip at the key over $10^4$; at "Give 2 decimal places" that slip prints as 0.00, so `[wrong-band]` then wants its band widened to ±0.005 to be reachable at all (`garch/problems-3` `p-monthly-sleeve` parts 1 and 3). The pair could accept a `decimal` slip with a band covering the asked rounding of zero without a warning, or skip `[percent-form]` when the asked rounding cannot express the decimal. [inbox: re-author and fix pass problems garch]
1124. [Could] `fresh-check.mjs --file` takes about two minutes on `garch/problems-3` alone, past the two-minute per-command budget of the chained briefs; a `--quiet` or cached-corpus mode would help. [inbox: re-author and fix pass problems garch]
1125. [Should] `fresh-check.mjs --file` gave 0 hits on `convex/problems-4`, yet the slip sentence "You added $f'/f''$." is word for word in l16's quiz and `review-4` `r4-newton` (`p-sale-horizon` part 3; `review-problems-convex-4.md` finding 8). Same miss as the stat-models bullet above: test short, mostly-maths lines for an exact match. [inbox: review problems convex 4]
1126. [Must] The same-course checker reads no exam: `convex/problems-4` carries the question "by what factor does the worst error shrink each step" and the frame "Solve ... for the smallest whole $n$" of `exams/topic-2.5.json` `e-rate-from-kappa` (findings 4 and 12). [inbox: review problems convex 4]
1127. [Should] No rule holds a slip band against its value: two `wrong` entries of `convex/problems-4` have `tol.abs` 0.5 on values 0.075 and 0.0793, so answers such as 0.5 or 0.311 get the wrong slip line (findings 2 and 10). Warn when a slip's `tol.abs` exceeds its own magnitude. [inbox: review problems convex 4]
1128. [Should] `fresh-check.mjs --file` gave 0 hits on two re-authored items that reuse a lesson's setting in its own nouns with the task changed: `markov/problems-5` `p-flat-floor` against `l10` screens[8] ("market maker", "inventory", "lot", "hedge", the question "How many trades, on average, until ...") and `conditional/problems-3` `p-rotation-days` against `l16` screens[1] to [4] (two stocks that rise, a kind of day, "over all days", the conditional division with its two slip lines). A story test on a lesson's rare nouns plus one shared question skeleton would see both (`docs/reviews/review-delta-af-1.md`, findings 1 and 2). [inbox: review delta af-1]
1129. [Could] Validator candidate: a score a part calls a hit rate or accuracy, printed to 2 places beside a stated number of rows, that no whole count of rows gives (0.77 on 80 rows, `stat-learning/problems-4` `p-renewals` part 2; same review, finding 3). [inbox: review delta af-1]
1130. [Should] Validator candidate (`docs/reviews/review-delta-af-garch.md` finding 2): in a part whose question says "Using x from part k", a `wrong` band narrower than the key band refuses the slip made with the unrounded carry (`garch/problems-3` `p-recalibrate-short-var` part 3, `inverted` at 1.5 against a key band of 5). [inbox: delta read AF garch]
1131. [Should] `fresh-check.mjs --file` does not read the stage exams: `exams/stage-2.json` `b-es-normal` (97.5% ES on £3m) against `garch/problems-3` `p-recalibrate-short-var` part 4 drew nothing. [inbox: delta read AF garch]
1132. [Could] `retold` misses a slip line that differs by one word and a tail clause: l3 quiz 0 "That is the excess kurtosis. The question asks for the raw value." against `garch/problems-1` `p-stale-alarm` part 4 (same review, finding 1). [inbox: delta read AF garch]
1133. [Could] `fresh-check.mjs` reads no canvas table or run of numbers in order: `arma/problems-2` `p-trust-discount` prints the newest regression coefficients 0.24, 0.05, −0.08 beside l8 `screens[1]` series B (`canvas.params.params.C2`: 0.252, 0.041, −0.074) and `screens[4]`'s "0.609, 0.25, then 0.043, −0.075", same task and key, 0 hits (`review-delta-af-arma.md` finding 1). An advisory for a run of three numbers within 0.01 of a lesson's run, in order and sign, would catch it. [inbox: delta read AF arma]
1134. [Could] Validator candidate (same review, finding 3): a `feedback.correct` that prints the answer at the stated places should print the key rounded to those places (`p-swap-spread-hold` part 3: key 0.139485, feedback 0.140 from a table at the rounded $z$). [inbox: delta read AF arma]
1135. [Could] No tool reports one key number, up to sign, in two problems of a set: `coint/problems-2` `p-smelter-tls` part 4 (2.29) and `p-lessor-window` part 3 (−2.29), consecutive problems (`review-delta-af-coint.md` finding 6). `fresh-check --file` could list equal keys within the target file as an advisory. [inbox: review-delta-af-coint]
1136. [Could] Nothing links a quantity to the name an earlier course teaches it under: `coint/problems-3` `p-glassmaker-borrow` says "borrowing fee" where l10 `screens[11]` and Markets l12 say "stock loan fee" (finding 7). A glossary of taught terms would let a checker ask for the taught name. [inbox: review-delta-af-coint]
1137. [Should] No rule warns when a numeric key lies next to a rounding tie at the places its question asks for: `numerics/problems-3` `p-implicit-newton-step` part 2 has the value 0.0158564815 at "6 decimal places", and the feedback's own 7-place sum rounds half up to a refused 0.015857 (`review-delta-af-numerics.md` finding 4). Warn when the key is within 5% of a unit of the tie. [inbox: delta read AF numerics]
1138. [Should] No rule holds a printed quotient of restated values against the part's band: `numerics/problems-1` `p-float32-overnight` part 3 prints $5.96 \times 10^{-4} \div 3.16 \times 10^{-8}$, which is 18,861, with a band of $18{,}850 \pm 2$ (finding 1). A check that evaluates a single `a \div b` or `\tfrac{a}{b}` of two literals in `feedback.correct` and grades the result would have caught it. [inbox: delta read AF numerics]
1139. [Should] The same-course checker reads no exam: a slip line of `exams/stage-2.json` `c-newton-yield` is retold in `numerics/problems-3` (finding 6). Same gap as the convex 4 bullet. [inbox: delta read AF numerics]
1140. [Should] `[wrong-band]` flags the two slip bands review finding 2 and 10 narrowed in `convex/problems-4` (`times-s` 0.075 at ±0.0005 under a whole-number key; `thousands` 0.0793 at ±0.005 under a nearest-pound key). Each slip is a value in other units, which the learner types as it is; rounded "as asked" it is 0, and the ±0.5 band the rule wants takes unrelated answers. The rule could skip a slip whose asked rounding is 0 or whose magnitude is below its own wanted band (the converse of review Engine 3). [inbox: re-author and fix pass problems convex 4]
1141. [Must] No rule asks a part with a $t$, $F$, $\chi^2$ or normal tail to name its source. Third review to find it (`review-problems-stat-models-1-3` finding 17, `review-problems-stat-models-4` finding 10, `review-delta-af-stat-models` findings 7 to 9), so protocol 6 applies: warn on a numeric part whose feedback holds `\Phi(` or `P(t`, `P(F`, `P(\chi^2` while its question holds no stated value and no critical value. [inbox: delta read AF stat-models]
1142. [Should] The shown-arithmetic rule misses a product stated as "2.4005 is $1.95996 \times 1.22474$" (2.40044) and a quotient inside `\Phi\big(...\big)` (`stat-models/problems-2` `p-twin-books` part 2, `problems-3` `p-spread-day-tail` part 4; finding 11). [inbox: delta read AF stat-models]
1143. [Should] No rule holds a key or a `wrong` value against a rounding tie in the stated form: 0.03125 at "Give 4 decimal places", a slip of 5,550 at "to the nearest hundred" with a band of 50 (`stat-models/problems-2` `p-two-looks` part 2, `problems-4` `p-four-books` part 5; findings 12 and 13). [inbox: delta read AF stat-models]
1144. [Should] `fresh-check.mjs --file` gave 0 hits on the four stat-models sets, yet `p-hedge-ranks` part 1 follows l10 screen 5 and quiz `q-ties` (twelve values, a tie for ranks 3 and 4, a rank sum of 8.5 beside 8), two slip lines of `p-two-looks` follow l9 screen 7 `ten` and quiz `q-peek` ("treats the looks as independent ... they share"), and `p-signal-variants` part 2 asks `review-2` `r2-bonf`'s question (findings 3 to 5). The checker compares numbers, not the ranks or the statistic a data set gives. [inbox: delta read AF stat-models]
1145. [Should] `[wrong-band]`, ruling of `review-delta-af-convex.md`: the two warnings on `convex/problems-4` (`times-s`, `thousands`) are false. Skip a `wrong[]` value that rounds to 0 at the asked places while the value itself is not 0: such a slip is in another unit and is typed as it stands, and the band the rule asks for takes unrelated answers. Same case as item 949 and the bullet above. [inbox: delta read AF convex]
1146. [Could] `fresh-check` `retold` misses a sentence frame shared by two sets of one course when most of it is maths: `convex/problems-1` `p-account-target` part 3 and `convex/problems-3` `p-style-fit` part 2 both read "Along the ... with slope ... It is 0 at ..., so ...", and `p-variance-limit` part 5 shares "adds about N. Re-solving gives M" with l13 screen 3's explain. A run of six tokens with maths and numbers masked would report both. [inbox: delta read AF convex]
1147. [Should] `same-course-reuse.mjs` and `retold-reuse.mjs`, `[slip-line]`: a slip line with no number, maths or story word ("You doubled the tail.", "You multiplied matching entries.") is stock: 79 of the 189 warnings rested on one such pair, every one waived by hand. Do not warn when such a line is the only pair of a hit; the same for an exam source. [inbox: triage pass 8 hits]
1148. [Should] `[slip-line]` with numbers: 69 warnings paired a line with the same line in other numbers, plus 10 of the carry form. Warn only when the two lines share a run of two numbers or a number of two or more figures, or when the whole feedback is equal word for word. Those tests find the five course-source `reuse` verdicts. [inbox: triage pass 8 hits]
1149. [Should] `[working-band]`: do not fire when `explain.text` prints the key at the asked places before its last figure (`stat-learning/problems-1` `p-heat-demand`); keep it when the key is nowhere in the text (`coint/problems-1`). [inbox: triage pass 8 hits]
1150. [Should] `[rounding-tie]` on a `wrong` value: skip when the band it asks for would meet another band of the part, or when one rounding is already a `wrong` value (`trig/problems-1` `p-hexagon-tile`). [inbox: triage pass 8 hits]
1151. [Should] `[table-source]` reads only the words: add a check that the key's band takes the table reading of the printed $\Phi(x)$ at $x$ to 2 places (`garch/problems-1` `p-stale-alarm` refuses 19.0% and 19.4%). [inbox: triage pass 8 hits]
1152. [Could] A waiver keyed by line: a top-level `text` on a waiver (any source) makes each entry one line and one reason. [inbox: triage pass 8 hits]
1153. [Should] The same-course checker does not see a shared parameter across a problem and an exam item when the story is told in other words: `p-fund-managers` (0.9 over 9 years) against `s-sharpe-p` (0.6 over 9 years) fired on the stock line alone. A `numbers` test on "x over n years" givens of one skill would have caught it. [inbox: triage pass 8 hits]

Last inbox heading numbered by engine pass AF part 1: "Raised later (review problems fin-ml)" (end of file). The inbox is cleared. Last number: 1081.

Status lines of engine pass AF part 1 (`docs/reports/engine-pass-af-1.md`):
1060 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. (repeated as 1073)
1061 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. (repeated as 1074)
1062 status: done (session AH): engine pass 7 remainder, package 3; docs/reports/engine-pass-7r-pkg3.md.
1063 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1064 to 1069 status: done, the same items as 1053 to 1058 (engine pass AE part 2).
1070 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1071 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1072 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1073 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. (repeat of 1060)
1074 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. (repeat of 1061)
1075 status: done in engine pass AF part 1 (`tools/same-course-reuse.mjs` `fbOf`, `tools/retold-reuse.mjs`): every `feedback` line, `explain` and `why` of a set and of the course's lessons, reviews and homework is read, as sentences for the `retold` kind and as text for the `rate` kind; the old `text` kind still reads the setting only.
1076 status: done as the `retold` kind (error): sentences with numbers, maths and rare nouns masked, stock sentences learned over the whole content (`tools/retold-model.json`), two matched sentences or one long one; shorter runs than the 6 words asked for, since a short sentence of common words is judged by weight, not length.
1077 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md.
1078 status: partly done: the `retold` kind matches a sentence equal to a source sentence once nouns are masked or with one word changed, and a chain of three steps in order; a retelling with several words changed in each sentence is not seen (`docs/reports/engine-pass-af-1.md`, findings not reached).
1079 status: done (session AH): engine pass 7 remainder, package 2; docs/reports/engine-pass-7r-pkg2.md: `[no-chain]` warning.
1080 status: done: the `rate` kind (error) and per cents read as fractions by the `numbers` kind and the `pair` shape.
1081 status: done (session AH): engine pass 7 remainder, package 2; docs/reports/engine-pass-7r-pkg2.md: `numbers_lib.py` `Level.slip(ref, path, wid, *routes)`: every route inside the slip band and outside the key band.
Engine pass AF part 1 tools: `tools/retold-reuse.mjs`, `tools/retold-model.json` (`--learn`), `tools/reuse-hits-report.mjs`, `tools/test-fresh-check-retold-af.mjs` with `tools/fixtures/retold-af`; the 94 hits of the 128 sets are in `docs/reports/same-course-reuse-af-hits.md`.


Last inbox heading numbered by engine pass 8: "Raised later (delta read AF convex)" (end of file). The inbox is cleared. Last number: 1146.

1082 status: done (session AH): already built, status never updated: `tools/retold-reuse.mjs`; `test-fresh-check-pass8.mjs` (stands 50 to 22).
1083 status: done (session AH): already built, status never updated: as 1082.
1084 status: done (session AH): already built, status never updated: as 1082.
1085 status: done (session AH): already built, status never updated: as 1082.
1086 status: done (session AH): already built, status never updated: `tools/same-course-reuse.mjs` `--pairs`, `fmtPairs`; `tools/reuse-hits-report.mjs`.
1087 status: done (session AH): already built, status never updated: `same-course-reuse.mjs` waiver match (`source`; `text` is 1152).
1088 status: done (session AH): engine pass 7 remainder, package 3; docs/reports/engine-pass-7r-pkg3.md.
1089 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1090 status: done (session AH): already built, status never updated: `[slip-line]`, `retold-reuse.mjs` `slipFires`; paraphrases dropped by the 1148 ruling.
1091 status: done (session AH): already built, status never updated: `fresh-check.mjs --files`.
1092 status: done in engine pass 8 part A: `[escaped-apostrophe]`, a warning for now (1 hit in content, `elimination/problems-1`; an error once it is fixed).
1093 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1094 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1095 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1096 status: done (session AH): already built, status never updated: normal quantiles are stock in `retold-reuse.mjs`.
1097 status: done (session AH): already built, status never updated: exam sources, tag `[exam-reuse]`; `tools/test-fresh-check-pass8.mjs`.
1098 status: done (session AH): already built, status never updated: in part: one-number lines fire (`[slip-line]`); a slip line in other numbers is stock by the 1148 ruling.
1099 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1100 status: done in engine pass 8 part A: `[table-source]` and the rule in AUTHORING.md section 5 (a part gives the value or names its source).
1101 status: done (session AH): already built, status never updated: `rate` skips a decimal on a variable.
1102 status: done (session AH): already built, status never updated: closed in `docs/reports/engine-pass-8-reuse.md`.
1103 status: done (session AH): already built, status never updated: exams read (skill-to-course map from `course.json`); CI step "Same-course reuse".
1104 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1105 status: done (session AH): already built, status never updated: exam sources; closed in `engine-pass-8-reuse.md`.
1106 status: done (session AH): engine pass 7 remainder, package 3; docs/reports/engine-pass-7r-pkg3.md.
1107 status: done (session AH): already built, status never updated: exams read, as 1103.
1108 status: done (session AH): already built, status never updated: as 1098.
1109 status: done (session AH): already built, status never updated: exams read, as 1103.
1110 status: dropped: overtaken by 1147 and 1148; widening `retold` would reverse the triage of 189 warnings.
1111 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1112 status: partly done in engine pass 8 part A: `[rounding-tie]` (a key or slip exactly on a tie with a band that takes neither rounding, and a key that is one rounding of a tie the working prints); the 'Using x from part k' candidate is open.
1113 status: done (session AH): already built, status never updated: CI runs `same-course-reuse.mjs --all` on every push (`acceptance.yml`).
1114 status: done (session AH): already built, status never updated: exams read, as 1103.
1115 status: done (session AH): already built, status never updated: `[slip-line]`.
1116 status: done (session AH): already built, status never updated: as 1098.
1117 status: done in engine pass 8 part A: `[table-source]` (warning, 6 hits).
1118 status: done (session AH): already built, status never updated: exams read, as 1103.
1119 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1120 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1121 status: done (session AH): engine pass 7 remainder, package 3; docs/reports/engine-pass-7r-pkg3.md.
1122 status: partly done in engine pass 8 part A: `[rounding-tie]` covers the tie candidate; the key printed in its own question is open.
1123 status: done in engine pass 8 part A: `[wrong-band]` skips a slip that rounds to 0 at the asked places.
1124 status: done (session AH): already built, status never updated: corpus loaded once (54 s to 34 s).
1125 status: done (session AH): already built, status never updated: `[slip-line]`.
1126 status: done (session AH): already built, status never updated: exams read, as 1103.
1127 status: done in engine pass 8 part A: `[wide-wrong-tol]` (warning, 10 hits) for a `wrong` band wider than its own value; `[wrong-band]` no longer asks a slip rounding to 0 for a wider one.
1128 status: done (session AH): engine pass 7 remainder, package 3; docs/reports/engine-pass-7r-pkg3.md.
1129 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1130 status: done (session AH): engine pass 7 remainder, package 2; docs/reports/engine-pass-7r-pkg2.md: `[carry-band]` warning.
1131 status: done (session AH): already built, status never updated: exam sources.
1132 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1133 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1134 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1135 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1136 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1137 status: partly done in engine pass 8 part A: `[rounding-tie]` fires on an exact tie (not within 5% of one).
1138 status: done (session AH): engine pass 7 remainder, package 2; docs/reports/engine-pass-7r-pkg2.md: `[quotient-band]` warning.
1139 status: done (session AH): already built, status never updated: exam sources.
1140 status: done in engine pass 8 part A: `[wrong-band]` skips a slip that rounds to 0 (98 hits became 70).
1141 status: done in engine pass 8 part A: `[table-source]` (warning).
1142 status: done (session AH): engine pass 7 remainder, package 2; docs/reports/engine-pass-7r-pkg2.md: `[shown-arithmetic]` reads "x is $a \times b$" (either order) and a quotient inside `\Phi\big(...\big)`.
1143 status: done in engine pass 8 part A: `[rounding-tie]` for keys and slips.
1144 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1145 status: done in engine pass 8 part A: `[wrong-band]` skips a slip that rounds to 0.
1146 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
Engine pass 8 part A also built `[percent-unit]` (error, 0 hits), the third finding class of KNOWN_ISSUES "session AF close" (a percentage part with no unit "%"), and `[working-band]` (warning, 2 hits), the first (a band that refuses the value the part's own working prints). Hits: `docs/reports/engine-pass-8-hits.md`.

Status lines of engine pass 8 part C (`docs/reports/engine-pass-8.md`, `## Part C`):
1147 status: done in engine pass 8 part C: `retold-reuse.mjs` `slipFires` (a line with no number is stock unless it is a whole feedback of several sentences equal word for word).
1148 status: done in engine pass 8 part C: a numbered slip line warns when the whole line is equal or the two share a run of two numbers or a number of two figures or more.
1149 status: done in engine pass 8 part C: `[working-band]` skips a text that prints the key (1 hit left of 2).
1150 status: done in engine pass 8 part C: `[rounding-tie]` on a `wrong` skips when its widened band meets another band (1 hit left of 2).
1151 status: partly done in engine pass 8 part C: `[table-source]` tests the 2-place table reading of a printed $\Phi(x)$, only where the stem or question names a table; a part that names no source still gets the word warning.
1152 status: done in engine pass 8 part C: a waiver takes a top-level `text`.
1153 status: done (session AH): engine pass 7 remainder, package 3; docs/reports/engine-pass-7r-pkg3.md.

## Engine pass 9 (`docs/reports/engine-pass-9.md`), items 1154 to 1210 (numbered from the inbox)

1154. [Should] No tool lists the (exam, essential skill) pairs with one auto item; each author recomputes them by hand from the exams, every `course.json` and its reviews. A validator warning per topic or stage exam (skill tagged on a level review of the exam's courses, fewer than two non-longform items) would stop a later edit, such as a reader's swap, from bringing a pair back. [inbox: exam second item 1.3-1.4]
1155. [Could] Graph canvas (`markov: true`) at 440 px: a four-node chain in a row draws at about 330 px wide with small nodes, so the label on a short edge (topic-1.5 `e-floor-walk`, 2 to 3) sits tight between the nodes. A width-filling layout or a minimum node radius on phones would help. [inbox: exam second item 1.5]
1156. [Could] A numeric `answers` set (unordered) draws the same narrow field as a single number: at 440 px a placeholder of 26 characters ("angles, separated by commas") was cut off, and four angles typed with commas fill the box. Workaround: placeholder "angles, with commas" on `topic-0.3` `e-double-angle-roots`. Widen the field for a set, or size it to the expected count. [inbox: exam second item stage0]
1157. [Could] An `expression` set (`answers` with `unordered`) cannot take `form`, so a set of complex roots accepts the prompt typed back (`\sqrt{15-8i}, -\sqrt{15-8i}` grades right by value). Allow `form: "rectangular"` per value in a set; topic-1.11 `e-square-root-parts` asks for one root with `form` instead. [inbox: exam second item 1.6-1.11]
1158. [Should] A fenced code block inside a `multi` or `choice` option neither wraps nor scrolls at 440 px: lines past about 36 characters are clipped (seen on topic-1.9 `e-swapped-d` before rewrapping). Give option code blocks `overflow-x: auto`, or have the validator warn on option code lines over 34 characters. [inbox: exam second item 1.6-1.11]
1159. [Must] Playthrough at 440 px passes a part whose inline maths overflows the page: one KaTeX span holding a comma list (`$W = 0, 0.3, -0.2, 0.4, 0.6$`) does not wrap, widened the whole card and clipped the question text, yet `--problems ito/problems-2 --shots` was green. Fail a part when `document.documentElement.scrollWidth` exceeds the viewport, as the homework `-marked` shot already does for `.katex-display`. [inbox: problems ito]
1160. [Could] `retold` learns stock sentences from committed content, so an instruction line repeated across new sets ("Read $\Phi$ from software or a normal table, and give 4 decimal places.", the wording `[table-source]` asks for) fires as a retelling between the new sets themselves. Treat a sentence that only meets `[table-source]` or `[answer-form]` as stock, or list such lines in the stoplist. [inbox: problems ito]
1161. [Must] `playthrough.mjs --problems <course>/problems-<n>` on a new set fails as "the level review's card ... has no Problem set row" and "the set opened in state empty" when `content/manifest.json` was restored with `git checkout` (as the commit rule asks) after the last validator run. The fix is to rerun `validate.mjs` first; the playthrough could say "set not in manifest.json: run tools/validate.mjs" instead. [inbox: problems algebra]
1162. [Could] (session AF re-author) `fresh-check` `transform` reports any two six-term sets that are arithmetic progressions with the same gap pattern as "equal after x -> a x + b" (here the kernel {1, 20, 39, 58, 96, 115} of `p-units-133` against the coset union {2, 5, 8, 11, 17, 20} of `p-units-21-cosets`). Such pairs share no number; the rule could require a shared number or a small multiplier before raising an error. Worked round by not listing the kernel. [inbox: problems algebra]
1163. [Could] `fresh-check` same-course reuse warns when a choice option names the four modes of convergence in the usual order ("almost surely, in probability, in mean square and in distribution"), which any modes item must say. Workaround: problems-2 `p-root-of-uniform` part 5 reworded its options. A list of fixed course vocabulary that does not count towards a shared run would stop these warnings. [inbox: problems measure-prob]
1164. [Must] After `git checkout app/content/manifest.json` (the commit rule), `playthrough.mjs --problems <set>` fails with "the set opened in state empty, not its start card" and a 20 s timeout until the validator rewrites the manifest. The playthrough could rebuild the manifest itself, or say that the set is missing from it. [inbox: problems measure-prob]
1165. [Could] `fresh-check.mjs` reports a `rate` reuse error for a universal constant: the Gibbs overshoot fraction (8.95% of the jump, 0.0895 in `pdes` l7 screen 1, with 1.179 in both) was flagged on a new problem about a different function. Constants such as the Gibbs fraction, $\Phi^{-1}(0.975) = 1.96$ or $\ln 2$ should not count as a shared rate; a short allow-list would do. Workaround: the part was rewritten to end on a different result. [inbox: problems pdes]
1166. [Must] `playthrough.mjs --problems` on a new set after `git checkout app/content/manifest.json` (as the brief asks before each commit) fails with "the level review's card on the course page has no Problem set row" and "opened in state empty", because the manifest no longer lists the set. Have the playthrough say "set missing from manifest.json: run tools/validate.mjs first", or rebuild the manifest itself. [inbox: problems pdes]
1167. [Must] `playthrough.mjs --problems ... --mobile` stays green when one long inline KaTeX span (a list of eight finite open sets in a problem's `prose` and a part's `question`) runs past the right edge at 440 px; the 440 px shots showed the text clipped. Have the mobile check measure KaTeX spans against their column, or have the validator warn on one maths span over about 45 characters in set text. [inbox: problems topology]
1168. [Could] `fresh-check.mjs --file` reports a hit in another course (`analysis` l17, `limits` l17: $x^3 - 3x$ with its interval) under the label `[same-course-reuse] error`. The label should say cross-course, or the rule should say whether other courses count. [inbox: problems topology]
1169. [Could] `fresh-check --files` gave 0 hits on `algebra/problems-3` `p-fifteen-times`, whose map `15x \bmod 36` reuses the pair of exam item "The order of 15 modulo 36" and its line "$12 \mid 5x$, so $12 \mid x$". Read a multiplier and modulus held in one formula as a key pair, against exam titles and explanations too (`docs/reviews/review-problems-algebra-1-3.md` finding 8). [inbox: review problems algebra]
1170. [Could] `retold` missed "has bottom row $7, 9, 10, \dots$. So $\sigma(1) = 7$, $\sigma(2) = 9$, and so on." against the exam's "has bottom row $3, 5, 1, 2, 6, 4$. So $\sigma(1) = 3$, $\sigma(2) = 5$, and so on." Mask a comma list of numbers as one token before comparing skeletons (finding 5). [inbox: review problems algebra]
1171. [Could] A permutation in cycle form is not compared with its inverse or with the same cycles started elsewhere: `(1\,5\,3)(2\,4)` against the exam's `(1\,3\,5)(2\,4)`, both in $S_5$ (finding 6). [inbox: review problems algebra]
1172. [Could] A set problem whose parts each match a different item of one review, lesson or exam file by question skeleton (findings 5, 8, 9) passes every check. Flag a problem when three of its part questions each meet a different course item after numbers and maths are masked. [inbox: review problems algebra]
1173. [Could] `fresh-check` passes a problem whose process is a same-course item's in other units: `ito/problems-1` `p-maker-tally` builds $500t + 1000W_t$ in pounds, `homework-1` `h-drift-below` has $0.5t + W_t$ in thousands, and both ask the chance of being down. Compare the drift-to-volatility ratio (or any key that a course line's printed rule gives) when both items ask the same chance. [inbox: review problems ito]
1174. [Could] `retold` misses a stem that keeps a course sentence with its numbers and opening clause changed ("a share's squared daily log returns add to", `p-realised-then-risk` against `h-realised-vol`), a story kept with one noun changed ("A junior ... the same call/digital with the real drift ... discounts at $r$", `p-digital-measures` against l11 S5), and a walk of three screens of one lesson in order (`p-one-touch` against l12 S1, S8, S3, with three lines shared with exam `e-daily-touch`). Read exam `explain` lines and lesson option texts as sources, and count a shared clause of five words with the nouns kept. [inbox: review problems ito]
1175. [Should] No validator rule checks that a slip typed at the places the part asks falls in its own band: problems-1 `p-reciprocal-grid` part 3 asks 2 places and its slip 0.3333 +-0.001 refuses 0.33. `[working-band]` covers keys only. Evidence: `docs/reviews/review-problems-measure-prob-1-3.md` finding 2. [inbox: review problems measure-prob]
1176. [Could] `fresh-check --file` reads exam stems but not exam option text or `explain`, nor a longform `prompt`: it misses `U^{1/n}` with mean `n/(n+1)` (exam e-swap-limits option a against problems-2 `p-root-of-uniform`) and the law `1/(k(k+1))` with tails `1/n` (homework-1 h-build-space against problems-1 `p-reciprocal-grid`). Findings 1 and 6. [inbox: review problems measure-prob]
1177. [Could] The `retold` rule did not fire on l6 "Summing the tail" against problems-2 `p-billed-hours` part 2 (same story of an order that fills, same indicator sum, the explain line changed by a few words). Finding 5. [inbox: review problems measure-prob]
1178. [Should] `[rounding-tie]` reads the stored `wrong[].value`, so a slip stored one digit past the asked places hides its tie: problems-4 `p-ten-trades` part 2 asks 5 places, the slip is $P(A) = 0.0546875$ exactly, stored as 0.054688 with a band of 5e-06, and the rounding 0.05468 gets the generic line. A rule could flag a `wrong` value with one digit more than the asked places and a band of half a step, and ask for the unrounded slip (review-problems-measure-prob-4, finding 2). [inbox: review problems measure-prob]
1179. [Could] No tool flags a choice part whose correct option alone repeats a phrase or symbol of the question (problems-4 `p-share-numeraire` part 4: "Using $Z_3$" and the only option with $Z_3$; `p-premium-weight` part 4: "any traded price $X$" and the only option with "for any traded $X$"). A check on tokens shared by the question and exactly one option would list candidates (same review, findings 4 and 5). [inbox: review problems measure-prob]
1180. [Could] A second author on a course with a per-course number script (`problems-<course>-numbers.py`) cannot import its helpers (`num_part`, `wrong_is`, `expr_part`, `structural`): the script runs its levels and calls `sys.exit` at import. Level 4 of measure-prob copied them into `problems-measure-prob-4-numbers.py`. Moving these problem-set helpers into `app/tools/numbers_lib.py` would let split scripts share one copy. [inbox: problems measure-prob level 4]
1181. [Could] `fresh-check.mjs` `retold` misses a stem that is mostly maths: `pdes` `p-fk-claim` ("a value $V(t, x)$ solves ..., with $V(T, x) = e^x$. Today $x = 0$ and two years remain.") against exam `e-fk-reverting` (the same two sentences with other coefficients) gives 0 hits, since dropping the maths leaves too few signal words. Keep the shape of a displayed equation (its operators and letters, numbers masked) as signal for the skeleton test. [inbox: review problems pdes]
1182. [Should] No validator rule checks a carried value: `pdes` `p-grid-modes` part 4 restates "0.2200 from part 3", but part 3's printed working ($0.9702^{50}$) gives 0.2203, and the learner who carries it is refused. `[working-band]` could evaluate a "Using <value> from part k" against part k's printed working at one more place than part k asks, and recompute simple printed products and quotients ("$0.6 \times 3.6761 \approx 2.2056$" is 2.2057). [inbox: review problems pdes]
1183. [Could] Number scripts' `says()` helpers match a printed figure as a string, so a false figure passes (`pdes` `p-grid-no-formula`: "$50e^{-0.015} = 49.255582$", true 49.255597). A shared helper that takes the computed value and the places would close this. [inbox: review problems pdes]
1184. [Could] `fresh-check.mjs` passes a question that is another item's question word for word when the numbers round it differ: "What is the smallest $n$ whose a priori bound is below 0.001?" (`topology` `r3-apriori` and `problems-3` `p-input-output` part 3) and "How many open sets does ... generate, $\varnothing$ included?" (l6 `q-basis-count`, `r2-basis-count`, `problems-2` `p-four-point-line` part 1). A whole question sentence shared with a quiz, review or homework item of the course should be at least an advisory. [inbox: review problems topology]
1185. [Could] `fresh-check.mjs` does not report a 2 by 2 matrix that shares a whole column with a course matrix and takes the same key from it: `topology` l12 screens[6] $\begin{pmatrix} 0.6 & 0.6 \\ 0 & 0.3 \end{pmatrix}$ and `problems-3` `p-input-output` $\begin{pmatrix} 0.5 & 0.6 \\ 0.2 & 0.3 \end{pmatrix}$, both with $q = 0.9$ from the column $0.6 + 0.3$. [inbox: review problems topology]
1186. [Should] No validator rule finds a whole-number key printed in the part's own question as a restated value (`topology` `problems-3` `p-dyadic-points` part 3: "all but 7 points", key 7). A rule `[key-in-stem]` could warn when a `numeric` key with `tol` 0 is restated as a number in the same part's question. [inbox: review problems topology]
1187. [Should] No validator rule finds a lesson id written as a code span in set text (`` `l4` `` 13 times in `topology` `problems-1` to `-3`; lessons write l4 bare and keep code spans for another course's name). [inbox: review problems topology]
1188. [Could] `fresh-check` passes a part that is a course item with one constant folded in: `ito/problems-4` `p-tracking-review` parts 1 to 3 against l13 S1, l14 `q-ratio` and l14 S7 (same explain skeleton, same slips by formula: lesson `whole` 6 and set `no-half` $6\sigma^2$; `unsquared` $ab/\sigma$ in both). Compare slip sets as formulas of the key (ratio of each `wrong` value to its key), and report three such parts in a row as a walk. [inbox: review problems topology]
1189. [Could] `fresh-check` reads no `canvas.params` matrices of a lesson, so a matrix pair shown on a canvas and retold in a set's `why` is not reported (`algebra` `problems-4` finding 3). [inbox: review problems algebra 4]
1190. [Should] An `expression` part with no `form` whose key is a polynomial and whose stem holds a `\div` or a fraction of polynomials could raise a validator warning (`algebra` `problems-4` finding 1; the class of the `review-problems-analysis-1-3` finding on a retyped question). [inbox: review problems algebra 4]
1191. [Should] `[rounding-tie]` did not fire on `app/content/courses/measure-prob/problems-4.json` items[2].parts[1].widget.wrong[0] (`no-weight`): slip value 0.0546875 (7/128) at 5 places, band abs 5e-06 around the stored 0.054688, so 0.05468 was refused. The rule reads the stored value, one digit past the asked places, and misses the tie. [inbox: fix pass problems measure-prob 4]
1192. [Could] `fresh-check` passes `ito/problems-4` `p-band-wait` part 2: its `explain` is l13 `screens[0]`'s `explain` with $\sigma^2$ folded into each coefficient (3 to 12, $6x$ to $4 \times 6x$), and `no-half` is the lesson's `whole` line. One more instance of the bullet under "review problems ito" (a course item with one constant folded in). [inbox: delta read AG ito 4]
1193. [Could] `fresh-check --file <path outside the content root>` reads the file as an exam and reports the set against itself; `--content <copy> --file <copy path>` works. Say so in the usage text. [inbox: delta read AG ito 4]
1194. [Should] `[rounding-tie]` reads only exact ties of the stored value: it misses a key within 1e-5 of a tie at the asked places (`ito/problems-3` `p-touch-note` part 3, 0.691956 at 4 places, band 5e-05, refuses 0.6919) and a tie reached by one printed factor at 4 places ($75 \times 0.8666 = 64.995$, `p-twin-shares` part 4). [inbox: review-delta-ag-ito]
1195. [Should] `[working-band]` reads the last printed figure only: it misses a printed intermediate that leads outside the band (`ito/problems-3` `p-bridge-closes` part 2 prints the sd 0.01764 beside its square 0.0003111; the sd gives 0.4943 against a band of 5e-05 on 0.494188). [inbox: review-delta-ag-ito]
1196. [Could] `fresh-check.mjs --file` reads the course's own exams (items carrying its skills) but no other course's exam: a first draft of `pdes` problems-3 `p-grid-budget` chained the order from grid differences, the shortfall and the paths a simulation needs for a standard error equal to it, which walks `topic-2.5` `e-error-budget` (skills `nm-fd`, `nm-mc`); only a grep for "How many paths" found it. Read exam items of other courses as an advisory source for the chain-of-steps test. [inbox: problems pdes, session AF]
1197. [Could] `[tight-band]` and `[wrong-band]` take the rounding from the item `prose` before the question's own "a decimal to 3 places": `roundingAsked(question) ?? roundingAsked(prose) ?? toPlaces(question)` read "the whole number with" in a draft prose of problems-1 `p-quote-ladder` as 0 places and raised six false warnings. Try `toPlaces(question)` before the prose. [inbox: problems measure-prob re-author AF]
1198. [Could] `fresh-check` does not match a function whose letter is renamed and whose law differs: a draft of problems-2 `p-settlement-fails` charged $1.5^N$ against review-2 `r-heavy`'s $X = 1.5^K$ with no hit; found by hand and moved to $1.25^N$. [inbox: problems measure-prob re-author AF]
1199. [Could] `fresh-check.mjs --file content/courses/topology/problems-3.json` runs for more than two minutes on its own (sets 1 and 2 finish well inside), so it cannot meet the brief's two-minute command rule; it was run in the background. A progress line or a cache of the course corpus between runs would help. [inbox: problems topology fix pass]
1200. [Should] A problem-set numeric part whose key is printed in its own `question` as a stated value (`algebra/problems-3` `p-affine-five` part 3: "Using $\operatorname{ord}(fT) = 4$ from part 2 ... What is the order of $f$ itself", key 4) passes by retyping. A validator warning could read the key, at the asked form, after "=" in the same part's `question`. [inbox: review-delta-ag-algebra]
1201. [Could] `fresh-check` reads one course: `pdes/problems-3` `p-grid-budget` parts 1 and 2 open as `numerics/problems-3` `p-rate-path-euler` does (three runs, the order from the gaps, the finest run's error; the explain line retold). Both were re-authored in one session; only a grep for `\log_2` found it. A cross-course pass over sets written in the same session would. [inbox: review-delta-ag-pdes]
1202. [Could] `fresh-check` passes one step retold on the same grids (`p-grid-budget` part 3 against `homework-3` `h-sequence`: 400 intervals, two halvings, divide by 16, 1,600) and a `byKey` line shared under the same slip id (`p-straddle-vol` part 1 `no-root` against l10 `q-arg` `no-root`). Compare `byKey` lines of equal id across the course. [inbox: review-delta-ag-pdes]
1203. [Should] No validator rule flags a key stored at more places than asked whose band edge reaches the next rounding by a float margin (`pdes/problems-3` `p-log-contract` part 4: 0.46654 with 0.00006 takes 0.4666). [inbox: review-delta-ag-pdes]
1204. [Should] `[working-band]` reads the last printed figure only, third report (`review-delta-ag-ito` findings 1 and 1b; here `measure-prob/problems-2` `p-boom-bust` part 4 prints $10 \times 0.0000266/0.0513$, which is 0.00519 at the 5 places asked against a band of 5e-06 on 0.005176). Evaluate a printed quotient or product of printed figures and test the result against the band. [inbox: review-delta-ag-measure-prob]
1205. [Should] A slip line that prints a later part's key is found only by reading, third time (first read of `measure-prob` sets 1 to 3 findings 7 and 11; here `p-settlement-fails` part 1 `jensen` prints $1.25^{0.5}$ and part 3's key is 0.5). Rule: no `byKey`, `generic` or `why` line of part k holds the `answer` of a later numeric part of the item, as a number or as an exponent, unless the question of part k prints it. [inbox: review-delta-ag-measure-prob]
1206. [Could] An `explain` or `feedback` line of part k that cites "part k" itself or a later part is cheap to flag (`p-trial-stake` part 4: "by part 4"). [inbox: review-delta-ag-measure-prob]
1207. [Could] `fresh-check` did not match the option set and `why` lines of a choice part against a lesson choice screen: `p-settlement-fails` part 5 ("A non-negative variable always has a mean in $[0, \infty]$"; finite because the chances shrink; undefined) against l5 screen 8 ("Every $X \ge 0$ has a mean in $[0, \infty]$"; the same three answers). [inbox: review-delta-ag-measure-prob]
1208. [Could] `fresh-check` reads no finite topology up to a renaming of its points: `topology/problems-2` `p-signal-bands` carries the space $\{\varnothing, \{a\}, \{b\}, \{a, b\}, X\}$ of l5 screens[0] and l8 screens[1] with sell, buy, hold for $a$, $b$, $c$, and part 3's reason retells l8 screens[1] ("the only open set holding $c$ is $X$") with no hit. [inbox: review-delta-ag-topology]
1209. [Should] No rule finds a doubled word in learner text ("the the open balls lesson proof", `topology/problems-1` `p-plotter-zone` part 3 `explain`). A voice-scan or validator warning on `\b(\w+) \1\b` outside maths would. [inbox: review-delta-ag-topology]
1211. [Should] Predict first: `canvas.controlsAfter` (`"correct"` or `"check"`) holds the canvas controls disabled, with a note, until the widget is checked (report row 2 of `docs/reports/prototype-compare-ai.md`).
1212. [Should] Quiz chip: a wrong end-of-lesson quiz answer shows "Added to your Redo queue." (report row 12).
1217. [Should] A `dice-sim` canvas for the reference lesson's simulate screen (`conditional/l3-shrinking`): dice drawn as they roll, counters Rolled / Kept / Filtered out, a share bar, a running-share trace converging on the exact share (report row 3 of `docs/reports/prototype-compare-ai.md`). Data-driven: dice, sides, keep rule, trials, seed, exact, labels.
1210. [Should] No rule finds a restated key that, at its rounded value, fails the inequality it was the smallest solution of (`topology/problems-3` `p-trapping-interval` part 4 takes $r = 0.2711$; the root is 0.27110667, so part 2's condition fails there by $4.4 \times 10^{-6}$). [inbox: review-delta-ag-topology]

Engine pass 9 status (`docs/reports/engine-pass-9.md`):

1154 status: post-completion (not required for DONE; session AH, 17 Nov), listed in the last section.
1155 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1156 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1157 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1158 status: done (already built as item 391: `.wd-opt-code` has `overflow-x: auto`; confirmed at 440 px in both themes by the session AH gallery fix pass).
1159 status: done in engine pass 9 item d: `WIDE_PROBE` in `playthrough.mjs` fails an item at 600 px or less when text runs past the window or a clipping box holds wider text (problem sets per part, homework marked items, exam items, the wideNow checks); `test-playthrough-text-overflow.mjs`.
1160 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1161 status: done in engine pass 9 item f: `--problems` and `--set` stop with "Run the validator first" when `content/manifest.json` lacks the set; `test-playthrough-manifest.mjs`.
1162 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1163 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1164 status: done in engine pass 9 item f (same change as 1161).
1165 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1166 status: done in engine pass 9 item f (same change as 1161).
1167 status: done in engine pass 9 item d (a long KaTeX span past the right edge at 440 px fails; the validator warning on a long maths span was not built).
1168 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1169 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1170 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1171 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1172 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1173 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1174 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1175 status: done (session AH): engine pass 7 remainder, package 2; docs/reports/engine-pass-7r-pkg2.md: `[slip-in-key-band]` warning (a slip that rounds at the asked places into the key band); the slip typed at the places that its own band refuses was already `[wrong-band]`.
1176 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1177 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1178 status: done in engine pass 9 item a: `[rounding-tie]` flags a `wrong` stored one place past the asked places with a half-unit band and a fraction of 0.2 to 0.8 of a step.
1179 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1180 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1181 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1182 status: done in engine pass 9b: today's `[carry-band]` (1130, package 2) did not catch it (it compares wrong[] bands only); `[carry-band]` now also holds a "<value> from part k" in a question against part k's printed working (the `pdes` `p-grid-modes` case as at 9a5a0937: 0.2200 against $0.9702^{50}$ = 0.22032 is reported). 1 hit on content (`validation/problems-1` `p-rent-seeds` part 2, 0.0468 against $0.81 \times 0.0577$). `docs/reports/engine-pass-9b.md`.
1183 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1184 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1185 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1186 status: done in engine pass 9 item c as `[key-in-question]` (warning).
1187 status: done in engine pass 9 item e: `voice-scan.py` lists a lesson id written as a code span.
1188 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1189 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1190 status: post-completion (not required for DONE; session AH, 17 Nov), listed in the last section.
1191 status: done in engine pass 9 item a (same rule as 1178).
1192 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1193 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1194 status: done in engine pass 9 item a: a key within 7% of a step of a tie, and a printed product or quotient on a tie, with a band that takes one rounding only.
1195 status: partly done in engine pass 9 item b: `[working-band]` re-evaluates each printed span whose bare result follows it; the case of a printed sd beside its square (a choice of path) is not read.
1196 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1197 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1198 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1199 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1200 status: done in engine pass 9 item c (same rule as 1186).
1201 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1202 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1203 status: done in engine pass 9b: `[band-edge]` (key stored past the asked places whose band edge lands on the next rounding by a float margin). `docs/reports/engine-pass-9b.md`.
1204 status: done in engine pass 9 item b (a printed product or quotient evaluated from the printed figures).
1205 status: done in engine pass 9b: `[later-key]` (a byKey, generic or why line of part k that prints the answer of a later numeric part, three or more significant digits, unless part k's question prints it). The exponent-in-a-slip case with a one-digit key (`p-settlement-fails`, 0.5) is below the noise floor and is not read. `docs/reports/engine-pass-9b.md`.
1206 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1207 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1208 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1209 status: done in engine pass 9b: `voice-scan.py` lists "# doubled word" (prose only; maths, code and templates masked; "had had" and "that that" left alone). `docs/reports/engine-pass-9b.md`.
1210 status: post-completion (not required for DONE; session AH, 17 Nov), listed in the last section.
1211 status: done (predict-first pass, `docs/reports/predict-first-ai.md`): `canvas.controlsAfter` in player.js, validator rule, `tools/test-predict-first.mjs`.
1212 status: done (same pass): `quizFinished` does queue every wrong quiz item, so the wrong chip now says so.
1217 status: done (`docs/reports/dice-sim-ai.md`): canvas kind `dice-sim` (`app/js/engine/canvas/dice-sim.js`, styles in `css/canvases.css`), validator rules, System gallery entries, `tools/test-dice-sim.mjs` (fixture `tools/fixtures/dice-sim/l1-dice.json`) and `tools/test-validate-dice-sim.mjs`, both in `acceptance.yml`. The content screen still has to adopt it (a content task).


## Engine pass 7 triage (session AH, `docs/reports/engine-pass-7-triage.md`): status lines for items that had none

340 to 422 status: done (built in integration pass 7, ec706cad; the code comments name the item numbers; evidence per file in `docs/reports/engine-pass-7-triage.md` section 4), except 383, 401 and 422 (dropped) and 412 (post-completion); leftovers of 403, 411 and 416 are listed in the last section.
383 status: dropped: content, not engine; `course.json` maps now hold improper integrals, partial fractions, trig substitution, arc length, related rates and revolution.
401 status: dropped: content; the maps hold matrix exponential, similar matrices, pseudoinverse and Cholesky.
422 status: dropped: no brief or AUTHORING line makes the `build(values)` claim now.
412 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section. `tree` minimum font or stacked rows under `maxHeight` (cosmetic: labels scale to 0.82 at least).
471 / E13 status: done (concurrency canvas, `canvas/interleave.js`, `css/interleave.css`).
630 status: done (already built): `docs/LEVEL-BRIEF.md` line 40.
635 status: done (already built): `docs/reports/engine-pass-ac-4.md` section 4 (a harness fault, fixed); `KNOWN_ISSUES.md` line 244 is stale.
687 status: done (already built): built as 970, 972, 993 and 1075 to 1080 (leftover: test `call` strings and ids, post-completion).
692 status: done (already built): item 904 `dropLabel`.
693 status: done (already built): item 904 `CALLLABEL`.
883 status: done (already built): item 931.
983 status: done (already built): `unitCanon`, `grade.js`; unread forms "1.732m", "20C" on a "degrees" field left stay unready, post-completion.
990 status: done (already built): item 932 (leftover `16(3,1)+(2,1)`, post-completion).
888 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md (grader side; content side applied in the session's fix pass) (as the pass 7 triage section 10).
976 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md (grader side; content side applied in the session's fix pass) (as the pass 7 triage section 10).
1024 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md (grader side; content side applied in the session's fix pass) (as the pass 7 triage section 10).
1008 status: done (session AH): engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md (as 1031).
681 status: documented in AUTHORING only (session AH, engine pass 7 remainder, package 1; docs/reports/engine-pass-7r-pkg1.md); key unchanged because a change would re-route existing test-N lines (same ask as 1036).
668 status: dropped: overtaken by 618; an equation is graded as a relation (`tools/test-expr-equations.mjs`).
623 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
624 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
628 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
643 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
645 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
646 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
651 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
652 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
659 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
660 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
667 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
676 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
677 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
696 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
697 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
705 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
707 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
709 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
710 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
716 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
717 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
737 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
879 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
880 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
890 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
899 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
974 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
979 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
980 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
987 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1006 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
1010 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section.
E15, E16, E17, E18, E19 status: post-completion (not required for DONE; user, 16 Nov), listed in the last section (calculator panel on a paper; application tracker on You; role filter; readiness view; `asOf` and `sources` freshness fields).

## Post-completion (not required for DONE; user, 16 Nov)

Every item below is a post-completion item: it does not gate DONE. Each item's own status line says "post-completion". Gists are shortened from the item text; the full text sits under the item's number above (items 1 to 1210) or in the engine pass 7 triage (`docs/reports/engine-pass-7-triage.md`).

### Open [Could] items and the pass 9 [Could] items not built

- 709: Follow-up to 701: the playthrough's width check measures .katex-display only, and scrollWidth ...
- 930: fresh-check.mjs sees wording, not set-ups: a shared named model parameter and answer kind (a ...
- 941: Fluency formats: no format writes a thousands separator ({x:,} giving 3{,}300{,}000).
- 942: Expression form for a product of primes (2^3 \times 3^2 \times 5).
- 943: fluency-sample.mjs --json leaves out a wrong entry's own tol.
- 946: fresh-check.mjs cannot see a story reused with new numbers and words (a per-course list of ...
- 947: Validator rules from classes seen three times: form: "expanded" with no "multiplied out", ...
- 948: Fluency: a text var from a pick cannot hold a placeholder.
- 949: Validator [wrong-band] on a "Give a whole number." part refuses a slip whose value is not ...
- 950: Playthrough --shots: on a choice part at 440 px the feedback sheet covers the lower options in ...
- 952: fresh-check.mjs --exam topic-1.6 gives no hit for s-pareto-losses against ...
- 953: Validator rule candidate: k decimal places with a half-unit band while the prompt holds \ln or ...
- 954: census.mjs or the exam number scripts: list each lesson whose key term no exam item holds.
- 956: The Accepted line prints the band from the stored key's full decimals.
- 957: expression matrix answers: nothing on screen says how to type a matrix before answering (a ...
- 958: tools/grade-regression.mjs: a --file <path> option for checking one new set's wrong routing.
- 959: fresh-check.mjs --file lists the standard constants (0.05, 0.01, 1.645, 1.96, ...) as shared ...
- 960: Validator advisory: the question names a one-letter unit ("in hours", "in metres", "in grams", ...
- 962: Number-script rule candidate: a wrong value worked from exact inputs with a half-step band ...
- 963: fresh-check.mjs --file passes a task repeated with new numbers (a masked-number run over ...
- 964: Validator candidates from the testing read: a wrong value that equals the key rounded one ...
- 965: fresh-check.mjs cannot see two vectors reused under other names and scales (an item and a ...
- 966: An inline pmatrix of two or more rows in a part's question is set at full height inside the ...
- 967: fresh-check.mjs --file reports a shared two-term linear equation (2y+z=7) as a shared formula.
- 987: playthrough.mjs --problems --mobile stays green when a display equation in prose is wider than ...
- 1030: Warn on a feedback.byKey line for a numeric or expression slip that holds neither the slip ...
- 1033: A feedback.byKey.test-N line that says "timed out" or "too slow" must name a naive version ...
- 1034: graphs-dp has no number script for its lessons, reviews and homework (only three perf ...
- 1035: No node tool compiles and runs C++ with the app's compiler outside the browser playthrough, so ...
- 1038: algo-think/homework-3 items[6] test 8 (kth_largest(list(range(5000)), 1)) does not catch a ...
- 1039: docs/AUTHORING.md: any byte count from sys.getsizeof or pointer width must say "64-bit" or be ...
- 1040: docs/AUTHORING.md: the hidden tests of a code widget share one namespace, so a cache carries ...
- 1041: docs/AUTHORING.md: a console transcript quoting compiler notes must name the flags it was made ...
- 1042: docs/AUTHORING.md: which feedback.byKey line an order widget shows (first misplaced line, or ...
- 1043: A hidden test that how or a feedback line calls a boundary test is checked by no mutant ...
- 1044: A read-count cap in a hidden test (big.looks <= 45) is checked against the authored solution ...
- 1045: tools/drill-recursion.mjs covers drills; no check covers lesson code widgets (algo-think/l6 ...
- 1046: A caption and the prose of one screen can describe the same canvas labels differently ...
- 1047: Positional feedback.byKey keys on a console canvas (lN) are never checked against the line ...
- 1048: byKey keys on the test number only, so a test-1 line shows for any first-test failure, ...
- 1049: Validator: warn on tol.abs >= 1 for a whole-number answer (contests l2 screens[5] took 29 for ...
- 1050: Drag-point region feedback is fixed text and cannot quote the value at the dropped point.
- 1051: Add "only if", "every ... because", "almost always" and "as ... promises" to the validator's ...
- 1060: A wrong[] entry above 1 on a unit: "%" numeric draws the over-100 warning meant for the key ...
- 1061: fresh-check.mjs's shared-formula advisory compares the displayed text, so an equivalent ...
- 1063: playthrough.mjs --problems ... --mobile passed while an inline KaTeX formula in a part ...
- 1070: fresh-check.mjs --file, a miss across courses: a problem's story is compared with its own ...
- 1071: fresh-check.mjs --file, a miss on numbers: 0 hits on eigen/problems-2 while p-oval-pond shares ...
- 1072: reuse-shapes.mjs transform, a miss: a factor pair mirrored by $x \to -x$ is not seen for a ...
- 1073: A wrong[] entry above 1 on a unit: "%" numeric draws the over-100 warning meant for the key ...
- 1074: fresh-check.mjs's shared-formula advisory compares the displayed text, so an equivalent ...
- 1089: docs/reports/same-course-reuse-af-hits.md lists 94 hits; one (ensembles/problems-3 ...
- 1093: (re-author pass AF) A reader's exact replacement can raise a new validator warning that the ...
- 1094: playthrough.mjs --problems fails with "the level review's card on the course page has no ...
- 1095: playthrough.mjs --problems <course>/problems-<n> on a set missing from content/manifest.json ...
- 1099: A chain held in one explain line is not read as a chain: homework-2 h-anova-summary explains ...
- 1104: One distinctive parameter on the same task raises nothing: $\hat\phi = 0.915$ (l7 screens[11], ...
- 1111: No check compares the problems of one set, or the sets of one course, for a repeated step with ...
- 1119: A story held in a few rare nouns is not seen: "pension scheme", "gilts" and "equities" occur ...
- 1120: A problem whose parts are each a different quiz or review item is not read as a chain: ...
- 1129: Validator candidate: a score a part calls a hit rate or accuracy, printed to 2 places beside a ...
- 1132: retold misses a slip line that differs by one word and a tail clause: l3 quiz 0 "That is the ...
- 1133: fresh-check.mjs reads no canvas table or run of numbers in order: arma/problems-2 ...
- 1134: Validator candidate (same review, finding 3): a feedback.correct that prints the answer at the ...
- 1135: No tool reports one key number, up to sign, in two problems of a set: coint/problems-2 ...
- 1136: Nothing links a quantity to the name an earlier course teaches it under: coint/problems-3 ...
- 1144: fresh-check.mjs --file gave 0 hits on the four stat-models sets, yet p-hedge-ranks part 1 ...
- 1146: fresh-check retold misses a sentence frame shared by two sets of one course when most of it is ...
- 1155: Graph canvas (markov: true) at 440 px: a four-node chain in a row draws at about 330 px wide ...
- 1156: A numeric answers set (unordered) draws the same narrow field as a single number: at 440 px a ...
- 1157: An expression set (answers with unordered) cannot take form, so a set of complex roots accepts ...
- 1160: retold learns stock sentences from committed content, so an instruction line repeated across ...
- 1162: (session AF re-author) fresh-check transform reports any two six-term sets that are arithmetic ...
- 1163: fresh-check same-course reuse warns when a choice option names the four modes of convergence ...
- 1165: fresh-check.mjs reports a rate reuse error for a universal constant: the Gibbs overshoot ...
- 1168: fresh-check.mjs --file reports a hit in another course (analysis l17, limits l17: $x^3 - 3x$ ...
- 1169: fresh-check --files gave 0 hits on algebra/problems-3 p-fifteen-times, whose map 15x \bmod 36 ...
- 1170: retold missed "has bottom row $7, 9, 10, \dots$. So $\sigma(1) = 7$, $\sigma(2) = 9$, and so ...
- 1171: A permutation in cycle form is not compared with its inverse or with the same cycles started ...
- 1172: A set problem whose parts each match a different item of one review, lesson or exam file by ...
- 1173: fresh-check passes a problem whose process is a same-course item's in other units: ...
- 1174: retold misses a stem that keeps a course sentence with its numbers and opening clause changed ...
- 1176: fresh-check --file reads exam stems but not exam option text or explain, nor a longform ...
- 1177: The retold rule did not fire on l6 "Summing the tail" against problems-2 p-billed-hours part 2 ...
- 1179: No tool flags a choice part whose correct option alone repeats a phrase or symbol of the ...
- 1180: A second author on a course with a per-course number script (problems-<course>-numbers.py) ...
- 1181: fresh-check.mjs retold misses a stem that is mostly maths: pdes p-fk-claim ("a value $V(t, x)$ ...
- 1183: Number scripts' says() helpers match a printed figure as a string, so a false figure passes ...
- 1184: fresh-check.mjs passes a question that is another item's question word for word when the ...
- 1185: fresh-check.mjs does not report a 2 by 2 matrix that shares a whole column with a course ...
- 1188: fresh-check passes a part that is a course item with one constant folded in: ito/problems-4 ...
- 1189: fresh-check reads no canvas.params matrices of a lesson, so a matrix pair shown on a canvas ...
- 1192: fresh-check passes ito/problems-4 p-band-wait part 2: its explain is l13 screens[0]'s explain ...
- 1193: fresh-check --file <path outside the content root> reads the file as an exam and reports the ...
- 1196: fresh-check.mjs --file reads the course's own exams (items carrying its skills) but no other ...
- 1197: [tight-band] and [wrong-band] take the rounding from the item prose before the question's own ...
- 1198: fresh-check does not match a function whose letter is renamed and whose law differs: a draft ...
- 1199: fresh-check.mjs --file content/courses/topology/problems-3.json runs for more than two minutes ...
- 1201: fresh-check reads one course: pdes/problems-3 p-grid-budget parts 1 and 2 open as ...
- 1202: fresh-check passes one step retold on the same grids (p-grid-budget part 3 against homework-3 ...
- 1206: An explain or feedback line of part k that cites "part k" itself or a later part is cheap to ...
- 1207: fresh-check did not match the option set and why lines of a choice part against a lesson ...
- 1208: fresh-check reads no finite topology up to a renaming of its points: topology/problems-2 ...

### Pass 9 [Should] items moved to post-completion (session AH, 17 Nov)

- 1154: A validator warning per topic or stage exam for an (exam, essential skill) pair with fewer than two non-longform items.
- 1190: An `expression` part with no `form` whose key is a polynomial and whose stem holds a `\div` or a fraction of polynomials.
- 1210: A restated key that, at its rounded value, fails the inequality it was the smallest solution of (`topology/problems-3` `p-trapping-interval` part 4).

### From the second triage (section 10): the 32 not required for correctness, 412, and the number-line labels

- 412: `tree` minimum font or stacked rows under `maxHeight` (cosmetic).
- number line: six labelled points collide at 440 px (coint l4 `screens[5]`); `number-line.js` already stacks overlapping labels in tiers, the six-label screen was not rendered.
- 623: warn on protocol-dependent puzzles
- 624: list levels with no number script
- 628: cross-course lesson references in prose
- 643: `[shuffled-position]` refinements
- 645: `[float-artefact]` opt-out
- 646: playthrough `"verify": "stdout"`
- 651: `unit "%"` above-1 rule on `answer` only
- 652: `[float-example]` skips a rounding `call`
- 659: rerun SQL solutions with reversed rows
- 660: `numeric` `"places": n`
- 667: `drag-point` `wrong[]` regions and on-target points
- 676: built-in key for a decimal of an exact answer
- 677: copy button strips shell prompts
- 696: exam item needs only taught constructs
- 697: longform "prose or prompt" rule wording
- 705: homework wording on an `aloud` item
- 707: `aloud` `reveal` list
- 709: width check on inline `.katex` (with 1063, 987)
- 710: rubric row cut at 440 px
- 716: `data` path inside the course folder
- 717: headings in `grade.prose`
- 737: render a returned Figure in the code widget
- 879: `form: "standard"`
- 880: `form: "ratio"`
- 890: `--problems --shots` shoots the Problem set row
- 899: `trade` one-sided quote
- 974: Python test limit under 5 s
- 979: rule for "In 2,000 seeded fits"
- 980: `fresh-check --bank` near copies
- 987: `--problems --mobile` and a wide display in prose
- 1006: `numbers_lib` `require_coverage()`
- 1010: `numbers_lib` code runner ignores `setup`, `prelude`

### E items and leftovers

- E15: calculator panel on a paper.
- E16: application tracker on You.
- E17: role filter.
- E18: readiness view.
- E19: `asOf` and `sources` freshness fields.
- 403 (leftover): a learner-edited second source file.
- 411 (leftover): order after an `array` drag-reorder.
- 416 (leftover): side panel for a heap.
- 687, 983, 990 (leftovers): test `call` strings and ids for the setup signature; "1.732m" and "20C" unit forms; `16(3,1)+(2,1)`.

### The 8 deferred bullets of engine pass 7 (never numbered; text from `git show fc24bf10^:docs/BACKLOG-INBOX.md`)

- `series` marker tap snapping: markers a few days apart overlap at phone width (l11 `screens[1]`); snap a tap to the nearest marker and ring it, or offset clustered markers.
- `number-line` six labelled points: at 440 px the labels shrink to about 8 px and collide (coint l4 `screens[5]`); stagger or drop overlapping labels, or warn on more than four labelled points.
- `drag-point` pixel tolerance: a tolerance is checked only in data units; on a log number line 2 days near 34 is about 8 px at 440 px (arma l12 `screens[3]`); warn when a target window is under about 12 px at 440 px.
- Validator `[prelude-drift]`: warn when a lesson prelude defines a function named as an earlier level's code-screen solution in the same course with a different body (alpha l16 `quantile_returns`, `rank_ic`).
- Validator `[canvas-above]` (advisory): prose that says "above" for a canvas that renders below the prose (alpha l16 `screens[1]`).
- Console line-number citations: a `console` with `numbers: true` is cited by line number in prose, hints and `why`, and nothing checks it (opt-dash l5 `screens[5]`); same ask as 1047; also "line N" of a console without `numbers: true`.
- Validator advisory for Lo's standard error in the one-yearly-return form `(1 + SR^2/2)/T` in text about daily data with no $SR_d$ (backtest L4).
- Longform homework "this" advisory; and a playthrough check for answer cells that sit off screen (text not recoverable from the inbox; wording as in `docs/reports/engine-pass-7-triage.md` section 5).
- Dropped, not post-completion: the backtest fill-cap bullet (a content item: wire `capped_qty` into the l7 order layer).

1213 status: done. A correct `choice` option's `canvas` patch (and the kept correct options' patches on `multi`) is applied after a correct check and persists on the solved screen; before only a wrong pick applied its patch. Files: `app/js/engine/widgets/{choice,multi}.js` (`showSolved`), `app/js/engine/player.js` (`mark`), `docs/AUTHORING.md` section 3, test `tools/test-predict-first.mjs` with `tools/fixtures/predict-first/l2-correct-patch.json` (fails without the player change). Existing content with a correct-option patch: `conditional/l3-shrinking` (the stocks grid), `fin-ml/l1-fixed-horizon` screens[9] (adds the 62.9 baseline bar), `limits/l17-somewhere-in-between` screens[5] (draws the two corner tangents): all read correctly after a right answer.

1214 status: done (`docs/reports/offline-python-ai.md`). A Python or C++ load failure is no wrong answer: `code.js` and `cpp-grade.js` return `offline: true` with a title ("Python could not load", "C++ could not load"); `player.js` shows a neutral chip (`is-off`), no frame or sound, no XP, no attempt, no check counted, no Redo entry, and Try again retries the load (`retry()`); set mode (`renderItem`) treats it as pending; `drill.js` and `drill-lib.js` say the same on the drill pages. A package that cannot be downloaded stops the run the same way (`pkgfail` from `drill-worker.js`). Give-up times: a HEAD probe of the CDN is cut at 8 s (a refusal answers at once), and a load or package download is given up after 30 s with no bytes arriving (the worker posts `alive` as they come), C++ after 90 s with no progress, each at 5 minutes in all; before, Python stopped after a flat 60 s, then a package load had 2 minutes of its own and a restart a further 60 s, and C++ had a flat 5 minutes. Tests: `test-vendor-fallback.mjs --absent` (fails on the old code).
1215 status: done. `test-vendor-fallback.mjs --vendor <dir>` plays `numpy-pandas/l1-not-lists` (its code imports NumPy) from `vendor/pyodide/` with jsDelivr blocked, and `--absent` has the 1214 cases (CDN refusing and CDN holding the connection open, lesson Python and C++, drill page; each under 20 s, neutral heading, Try again).
1216 status: done. `acceptance.yml` caches `app/vendor/{pyodide,mathlive,compute-engine,yowasp-clang}` with `actions/cache@v4`, keyed on the versions and the hash of `fetch-vendor.sh`; a warm run downloads nothing. `docs/CI.md` "The vendor cache"; `test-ci-cache-keys.mjs` checks the key.

## Engine pass AK (`docs/reports/engine-pass-ak.md`), item 1218 (PLAN section 8, A1)

1218. [Must] Strand `ai` (`docs/briefs/ai-strand-curriculum.md` engine item 0, review F1). status: done. `strand: "ai"` is accepted by the validator (an unknown value is still an error; a topic mixing ai and other courses is an error; an ai course may not be listed in `readiness.json`; a stage exam cannot use its skills) and by `content.js` (`strandOfCourse`, badge "AI strand" in `components.css` `.is-ai`, `learn.js` aria label). Settings "Show the AI strand" (`aiStrand`, default shown) and "AI strand in Today" (`aiToday`, default off); "Quant path only" hides it too. Left out of the stage topic count (`pathTopics`), stage and total hours, role sums (`hours.js`: `isAi`, `aiTopic`, `ai()`, `stageHours(s, skip)`), readiness (`readiness-sums.mjs`), census and `curriculum-hours.mjs` (each prints one AI line only when an ai course exists; with none the output is byte-identical to before). A topic is an AI topic when all its courses are ai (derived, no topic field). Fixture course `ai-sample` (topic 1.12) in `tools/fixtures/mini-app`; test `tools/test-strand-ai.mjs`. `docs/AUTHORING.md` section 9.

### Engine pass AK canvas (AI strand A3, canvas part): `docs/reports/engine-pass-ak-canvas.md`
Source: `docs/briefs/ai-strand-curriculum.md` "Engine work" items 1 to 3 and finding F13 (`docs/reviews/review-ai-strand.md`). Numbers start 10 above the highest existing one (1217).

1227. [Should] `graph`: a second value line per node and edge width by weight. `params.valueLines` (up to two `{ label, colour }`) with `state.values` and `state.values2`; `params.edgeWidth` (`true` or `{ min, max, norm, sign }`), a negative weight dashed and red. Opt-in; `stat-learning/l17-a-small-network` renders unchanged.
1228. [Should] `matrix`: `heat` per matrix (`true` or `{ mode, range, legend, decimals, label }`), a sequential or diverging fill with a legend and text that flips for contrast.
1229. [Should] `grid`: `state.arrows` per-cell policy glyphs (`up`, `down`, `left`, `right`, `none`), as a rows-by-cols list or a cell-id map.

Status block (engine pass AK canvas):
- 1227: done. `graph.js`, `canvases.css`, validator, `README-B.md`, gallery entry "graph (computation graph)"; tests `test-canvas-ai.mjs`, `test-validate-canvas-ai.mjs`.
- 1228: done. `matrix.js`, `canvases.css`, validator, `README-B.md`, gallery entry "matrix (heat, attention and signed)"; same tests (contrast of at least 3 to 1 on every cell, both themes).
- 1229: done. `grid.js`, `canvases.css`, validator, `README.md`, gallery entry "grid (policy arrows)"; same tests.

### Engine pass AK follow-up (`docs/reports/engine-pass-ak-followup.md`)

1260. [Must] AI strand readiness exemption: no row needed for an `ai` course; a row must be `optional`; never counted.
1261. [Must] Validator: a stage exam or paper may not draw from an `ai` course or skill; a non-ai course may not require an ai course or level.
1262. [Should] Learn and Review show AI topics with the topic-level strand badge, hidden by the AI switch and "Quant path only".
1263. [Must] Validator: shape check of `mutants` on code widgets (error: non-empty `source`, integer `test` within the widget's hidden tests); warning `[ai-mutants]` for a Python code widget in a `strand: "ai"` course with fewer than two mutants.
1264. [Should] `grade-all.mjs`: `--strand ai` filter; `--local-cdn` also takes the `fetch-vendor.sh` layout (`<dir>/pyodide`, `<dir>/compute-engine`); time the strand run.
1265. [Should] CI: the `tests-browser` python leg runs `grade-all.mjs --code --strand ai --local-cdn vendor` after `fetch-vendor.sh`.
1266. [Must] A module a widget ships itself (any `.py` name in `files` or `data`, by basename) is never passed to package loading: a shipped `autograd.py` no longer downloads the Pyodide `autograd` wheel. Code widgets, drills and the `trainer` widget alike.
1267. [Must] Coverage of on-screen numbers in `numbers_lib.Level` (SESSION PROTOCOL 6; the class seen in `review-ai-basics.md`, `review-info.md`, `review-cnn.md`: a number in prose, a hint, an `explain`, a `how`, a model answer or a `byKey` line is wrong and no script looked at it). `report()` lists every number in the level's on-screen text that no check compared against (match by value to the stated precision; years, list numbers, ids, exponents and code ignored); `lv.literal(value, why=...)` marks one as deliberately unchecked; default prints the count and the first five and never fails; `coverage="strict"` or `ZQ_NUMBERS_STRICT=1` fails the run; AI-strand scripts run strict from the next wave.
1268. [Must] Source bans read the syntax tree, not the text (SESSION PROTOCOL 6; seen in `review-gpt-1.md`, `review-cnn.md`, `review-representations-1.md`: a comment trips a ban, `bytes(s, 'utf-8')` and `E[idx]` slip past). (a) Code-widget helpers beside `zq_no_sort`: `zq_uses(*names, loops=False, attrs=(), ops=())` returns the sorted list of what the learner's code uses (names called or referenced, `np.x` and `numpy.x` as `x`; `for`, `while`, `comprehension`; `.attr`; operators), `zq_no(...)` is True when the list is empty; injected only when a test, prelude or postlude names them, in code widgets, drills and the `trainer` prelude. (b) Validator warning `[source-ban]` on an AI-strand Python code widget whose hidden test `call` or `setup` names `__learner_source__`. (c) Tests in `tools/test-grade-code.mjs` and `tools/test-validate-source-ban.mjs`.

Status block (engine pass AK follow-up):
- 1260: done. `validate.mjs`, `readiness-sums.mjs`, AUTHORING section 9; `test-strand-ai.mjs` (no row, optional, required rejected).
- 1261: done. `validate.mjs` (`verifyDraws`, `checkRefs`); `test-strand-ai.mjs` (bank and drill draws, quant-requires-ai, ai-requires-quant, 3 to 5 levels).
- 1262: done, already in place from 1218 (`learn.js`, `review.js` badge by `topicStrand`; `content.js` hiding); asserted in `test-strand-ai.mjs`. Badge, not a separate heading, as for Pure maths.
- 1263: done. `validate.mjs` (code widget case; error on shape, warning `[ai-mutants]`), AUTHORING section 9; `test-validate-mutants.mjs`, listed in `acceptance.yml` validate-tests.
- 1264: done. `grade-all.mjs` (`byStrand`, `ceSource`), `code-runner.mjs` (`makeRunner` layout); `test-grade-code.mjs` (strand filter, vendor layout). `--code --strand ai` on current content: 78 widgets, about 8 s with `--jobs 4`.
- 1265: done. `acceptance.yml` tests-browser python leg; `ci-coverage.mjs` 0 problems.
- 1266: done. `drill-worker.js` (`importsToLoad`, from `spec.local`), `code.js` (`shippedNames`, `importHintFor`), `drill.js`, `code-runner.mjs`; `test-trainer.mjs` (six checks).
- 1267: done (claim filter narrowed in a follow-up; see the report). `numbers_lib.py` (`_stated`, `Level.uncovered`, `literal`, `claim(..., covers=)`, `coverage` argument, `ZQ_NUMBERS_STRICT`; `expect`, `check_wrongs` and `slip` record what they compared), `tools/test-numbers-lib.py` (two new cases), LEVEL-BRIEF number scripts, AUTHORING section 9. Existing AI scripts all still exit 0; uncovered counts in `docs/reports/engine-pass-ak-prose-numbers.md`.
- 1268: done. `js/engine/widgets/code.js` (`LIB`: `zq_uses`, `zq_no`; `needsLib`; `trainPlan` prelude), `validate.mjs` (`[source-ban]`, 12 current AI widgets flagged), AUTHORING section 9, `tools/test-grade-code.mjs` (3 cases), `tools/test-validate-source-ban.mjs`. Report: `docs/reports/engine-pass-ak-ast-bans.md`.


### Engine pass AK (trainer and data): `docs/reports/engine-pass-ak-trainer.md`
Source: `docs/briefs/ai-strand-curriculum.md` "Engine work" items 4, 6, 7; findings F9, F13, F16.

1237. [Must] `trainer` widget: a live, never graded training run streaming `report(step, loss)` (or printed `step N loss X` lines) into a `series` canvas, with Run and Stop, a step cap and a wall-clock cap.
1238. [Must] Data files for the AI strand under `content/data/ai/` with licences and credit lines (`names.txt`, Tiny Shakespeare as a 250,000-character slice plus its 65-character vocabulary).
1239. [Should] Confirm `sklearn.datasets.load_digits` works offline in Pyodide and record the UCI CC BY 4.0 credit line.
1240. [Should] A drill pattern for `ml-int` level 2 (from-scratch Python under time).
1241. [Should] `series` canvas `params.length`, so a series can be drawn before its values exist.

Status block (engine pass AK):
- 1237: done. Widget in `js/engine/widgets/code.js` (shares `Py` and `Editor`), worker exposes `__zq_emit__`, `Py.stop()`, player treats `trainer` as ungraded, validator rules, `tools/test-trainer.mjs` (10 cases in Pyodide) and `tools/test-validate-trainer.mjs` (20 cases), AUTHORING "trainer". Not browser-tested on a screen: no content uses it yet.
- 1238: done. `content/data/ai/names.txt` (MIT, verified) and `tiny-shakespeare.txt` (first 250,000 characters of the 1,115,394, to fit the 256 KB cap; 62 of the 65 characters) and `tiny-shakespeare-vocab.json` (all 65, from the full text); text public domain; the char-rnn repository's own licence could not be read from the sandbox, stated in `content/data/ai/README.md`. The cap is unchanged.
- 1239: done. `load_digits()` loads offline in Pyodide (scikit-learn 1.6.1, 1,797 by 64); credit line in `content/data/ai/README.md`.
- 1240: done, nothing added. The drill form already supports timed from-scratch NumPy tasks; the recipe and limits are in AUTHORING section 5 (no `budget` on a drill, `pattern` optional, no ML slug in `PATTERNS`).
- 1241: done. `params.length` on `series`, documented in README-B.

### Engine pass AK (reachable feedback): `docs/reports/engine-pass-ak-reachable.md`
Source: finding class in `docs/reviews/review-exam-2.8.md`, `review-nn-train-4.md`, `review-exam-1.12.md` (SESSION PROTOCOL 6).

1269. [Must] Feedback no learner can see: `grade-all.mjs --code` warns for a `byKey["test-N"]` line no mutant first fails and for a test a mutant first fails with no line (`--strict-feedback` fails them); validator check for slips on numeric and choice widgets only if cheap and precise; AUTHORING section 9.

1270. [Must] A key the screen cannot reach: `numbers_lib.Level.shown_route(ref, path, fn, shown_inputs, label=None, exact_inputs=None)` evaluates the working on the inputs exactly as printed and fails when the result falls outside the key's band (naming both; `exact_inputs` reports the drift of the rounded route); `report()` also runs `check_shown_arithmetic`, which reads plain `a op b = r` and `e^x = r` working in the text, where r is the key to within 1%, and prints "check by hand" when the working falls outside the band (never a failure); tests in `tools/test-numbers-lib.py`; LEVEL-BRIEF and AUTHORING section 9. Seen in review-sequence, review-ml-int, review-post-train-3.

Status block (engine pass AK, reachable):
- 1269: done. See the report.
- 1270: done. See the report.


### Engine pass AL (AI-strand inbox bullets): `docs/reports/engine-al.md`
Source: `docs/BACKLOG-INBOX.md` bullets raised by AI-strand levels and not yet numbered (data README bullets skipped: handled).

1271. [Must] `playthrough.mjs` runs each `trainer` loop for a short budget (`ZQ_TRAINER_SECONDS`, default 8) and fails the lesson on a traceback, a data-load failure or a package failure. [inbox: ai-safety 1]
1272. [Should] `numbers_lib`: the "check by hand: typed operands" listing reads the claim by syntax tree (literals inside `abs(...)`, `and`/`or`, multi-line calls, `claim_text` and `stated`); warn-only. [inbox: post-train 4, review-post-train-4 finding 17]
1273. [Should] `grade-all.mjs --code --timing`: each graded case against its limit, SLOW over a third. [inbox: sequence 4, ml-int 3]
1274. [Must] `numbers_lib._stated`: a power of ten or `e` exponent past float range ($10^{434}$, 1e500) is skipped, not an `OverflowError`. [inbox: ml-int 2]
1275. [Should] Drill `PATTERNS`: add `ml-from-scratch` ("ML from scratch"). [inbox: ml-int 2, brief item A3.7]
1276. [Should] `table` cell `text: true`: an editable cell with a string answer that reads as a number is graded as text; validator rule. [inbox: ai-papers 2]
1277. [Should] Canvas label overlaps on a phone: `graph` edge `labelAt`; `distribution` `hlines`; `matrix` column labels widen their columns; `number-line` point labels lift above raised interval rows. Validator checks for `labelAt` and distribution `hlines`. [inbox: ml-int 1, interp 4, ai-safety 2, post-train 4, ai-papers 2]
1278. [Could] `plane` with `xScale: "log"` and an `xLabel`: a derive caption drawn over the x-axis label. Not reproduced: the caption is an HTML line under the SVG. Needs the author's screen. [inbox: ai-papers 2]
1279. [Could] `graph`: an edge-drawing mode (tap two nodes to add a directed edge), graded against an edge set. [inbox: sequence 4]
1280. [Could] `graph`: `layout: "force"` with a `seed` and `groups`, or a validator warning when an edge passes within a radius of a node it does not join. [inbox: representations 5]
1281. [Could] `graph`: a `labelSize` or a short numeric label shrinking to 10 px before it is cut; a rect node growing to three lines before cutting. [inbox: representations 5, llm-apps 2]
1282. [Should] `scatter`: accept `[x, y, group]` arrays and id-keyed patches (`{ "p0": { "group": "c1" } }`) in `state.points` (the playthrough throws `.points.some is not a function`; arrays draw NaN). [inbox: representations 5, ml-int 2]
1283. [Could] `pair` of `graph` and `matrix`: a graph `height` honoured when stacked, or a side-by-side minimum. [inbox: representations 5]
1284. [Could] Matrix `expression` answers: an optional per-entry note, or a `table` matrix preset with per-cell slips routing one `byKey` line. [inbox: ml-int 1]
1285. [Should] `numbers_lib` `Level.from_shown(ref, path, expr, inputs)` and a validator warning when a hint's `a/b` misses the key's tolerance (partly met by `shown_route`, 1270). [inbox: ml-int 3]
1286. [Should] Drill constraint reader checks only calls whose head is the drill's `fn` (a prelude helper `_cd_ok(11)` is read as a call of the function). [inbox: ml-int 2]
1287. [Should] `playthrough.mjs --session <id>` sits a course's own set session (`drills/sessions/*.json`). [inbox: ml-int 2]
1288. [Could] `graph`: a bent edge between row-mates routes round (or lifts clear of) the nodes it would cross. [inbox: gpt 2]
1289. [Could] `bars`: a derive function `softmax(list, tau)` (or `sum` over an array param). [inbox: gpt 2]
1290. [Could] `plane` `yScale: "log"`: honour a log `y` range independently of `x`; label both end ticks of a log axis when they are powers of ten. [inbox: gpt 3, ai-papers 1]
1291. [Could] `drag-point` on a log axis: a relative tolerance (`tolRel`). `plane` log axes: a point label avoids a `vlines` label near it. [inbox: gpt 5]
1292. [Could] `scatter`: label collision avoidance or per-point `labelPos`; a `legend` position option. [inbox: llm-apps 1, interp 3]
1293. [Could] `array` wrapped ranges: repeat a range's label on each row it covers, or a stronger band. [inbox: llm-apps 1]
1294. [Should] Code-widget mutants: `"fails": "some"` asserting only that a mutant fails at least one test (platform-dependent output). [inbox: llm-apps 1]
1295. [Should] `code` heavy-import allowance counts imports in test `setup` lines and in shipped `.py` data modules. [inbox: llm-apps 2]
1296. [Could] Validator: a shipped `.py` data module's imports of other content data modules are also shipped, or a `requires` list. [inbox: llm-apps 3]
1297. [Could] `bars`: rotated or wrapped category labels, or a horizontal mode, for 12 to 20 named bars; `state.exact` or per-bar error bars. [inbox: interp 1, post-train 4]
1298. [Could] `voice-scan.py`: skip doubled words in a cell marked as quoted model output (`quote: true`). [inbox: post-train 1]
1299. [Should] `table` canvas: `state.cells` patch to fill a cell during an explanation. [inbox: ai-papers 1]
1300. [Could] `tap-regions` on prose: authored spans (`[[metric]]...[[/]]`) as tap regions. [inbox: ai-papers 1]
1301. [Could] `matrix` canvas: a capped frame scrolling a large heat matrix at full cell size. [inbox: interp 2]
1302. [Should] `distribution`: `scale` and `loc` on continuous families (t). [inbox: ai-safety 1]
1303. [Could] `grid` `paths`: `loop: true` drawing a closed cycle arrow. [inbox: ai-safety 1]
1304. [Could] AUTHORING section 9: state fitted constants at a precision that survives the build; accept a same-runtime identity for searches (L-BFGS-B). [inbox: ai-papers 2]

1305. [Should] `strand` on an exam file: validator accepts only a known strand (`ai`), only on a mock, writes `manifest.examStrand`; `style: "ai"` ("AI strand") and `models` optional for a mock with a strand. [review-exam-ai-final]
1306. [Should] `C.mocks()`, the Review mocks card, the You exam history and the Prepare mock rows go through `aiShown()` (`C.examHidden`): the AI switch and "Quant path only" hide an AI mock, direct links keep working. [review-exam-ai-final]
1307. [Should] `census.mjs`: a strand exam is left out of "Exams (non-sample)" and named on the AI line. [review-exam-ai-final]
1308. [Must] `fresh-check.mjs`: hard hit on a choice or multi item (or part) whose option set equals that of any course quiz, screen widget, review, homework or other exam item, and on a stem identical to a course stem after normalisation. [reviews: review-exam-3.6 E1, mock-ml-research, review-exam-2.9]
1309. [Must] `fresh-check.mjs --exam` and `--bank` run the cross-numbers check by default and print its advisory lines ranked. [same reviews]
1310. [Must] Validator `[band-margin]`: a numeric key rounded to the asked places (or 4 significant figures) outside its band or within 10% of the edge. [review-ps-papers-safety W1 W2, review-ai-papers-3 W3]
1311. [Should] `numbers_lib` coverage reads a number written straight after `\sqrt{`. [inbox: exam ai-final]
1312. [Should] `playthrough.mjs` draw checks open each paper in turn and collect its drawn handles. [inbox: exam mock-ml-research]
1313. [Should] Validator advisory `[longest-key]`: per exam, mock or bank file, the key is the longest option in over 70% of at least 5 choice items. [review-mock-ml]
1314. [Should] `fresh-check.mjs` advisory: a code item's reference solution against lesson and drill solutions after identifier renaming (lexical, 4-shingle Jaccard). [review-mock-ml]

Status block (engine pass AL):
- 1271: done. `tools/playthrough.mjs` (`runTrainers`), `tools/test-playthrough-trainer.mjs` (CI python leg), AUTHORING "trainer". The 8 trainer lessons pass.
- 1272: done. `tools/numbers_lib.py` (`_typed_only`, `_typed_call`), `tools/test-numbers-lib.py`.
- 1273: done. `tools/grade-all.mjs`, `tools/code-runner.mjs`, `tools/test-grade-code.mjs`, AUTHORING section 9.
- 1274: done. `tools/numbers_lib.py` (`_stated`), `tools/test-numbers-lib.py`.
- 1275: done. `js/screens/drill-lib.js`, `tools/test-validate-drill-index.mjs`, AUTHORING section 5. The six `mi-` drills still need `pattern` added by a content agent.
- 1276: done. `js/engine/widgets/table.js`, `tools/validate.mjs`, `tools/test-grade-all.mjs`, `tools/test-validate-table-wrong.mjs`, AUTHORING "table".
- 1277: done for the four listed. `graph.js`, `distribution.js`, `matrix.js`, `number-line.js`, README-B and README, `tools/test-canvas-labels.mjs` (CI ui leg), `tools/test-validate-canvas-ai.mjs`. The `plane` log-axis caption was not reproduced (1278).
- 1278 to 1304: numbered only, not implemented.

Status block (engine pass AM; numbered 1308 to 1314 after the merge with pass AN, which took 1305 to 1307; the AI strand exam kind of the inbox is pass AN 1305):
- 1308: done. `tools/fresh-check.mjs` (`option-set` hard hit; `stem-match` advisory until current content is cleared, `--strict-stem` makes it an error), `tools/test-fresh-check-am.mjs` (CI no-browser leg), AUTHORING "Exam freshness". Hits on current content: `docs/reports/engine-am.md`.
- 1309: done. `tools/fresh-check.mjs` (cross-numbers default for `--exam` and `--bank`, `--no-cross-numbers`), `tools/test-fresh-check.mjs`, `tools/test-fresh-check-am.mjs`.
- 1310: done as a validator warning `[band-margin]` (`tools/validate.mjs`, `pass8Rules`; the stored key, the asked places and the band are all read there), `tools/test-validate-band-margin.mjs` (CI validate-tests leg), AUTHORING section 5.
- 1311: done. `tools/numbers_lib.py` (`normalise`), `tools/test-numbers-lib.py`, AUTHORING section 9.
- 1312: done. `tools/playthrough.mjs` (`drawChecks` opens each paper in turn); checked on the multi-paper draw mocks (`mock-superday-research`, `mock-ml-research-2`, `mock-oa-code`, `mock-sample-draw-prefix`), which CI plays.
- 1313: done (advisory). `tools/validate.mjs` (`longestKeyAdvisory`), `tools/test-validate-longest-key.mjs`.
- 1314: done (advisory). `tools/fresh-check.mjs` (`scanCodeSimilar`), `tools/test-fresh-check-am.mjs`.

Status block (engine pass AN; numbers taken after the highest seen, 1304, so pass AM may have numbered the same range in its branch and the merge renumbers):
- 1305: done. `tools/validate.mjs` (`EXAM_STRANDS`, `examStrand` in the manifest), `js/engine/mock.js` (style `ai`), AUTHORING section 5, `tools/test-exam-strand.mjs` (CI static job).
- 1306: done. `js/content.js` (`examStrand`, `examHidden`, `mocks()`), `js/screens/you.js`, `js/screens/prepare.js` (Review reads `mocks()`).
- 1307: done. `tools/census.mjs`, same test.

## Concept audit session 14 (1 Dec 2026): finding classes past three sightings (SESSION PROTOCOL 6), items 1315 to 1318

Raised from `docs/reports/concept-audit-notes.md` session 13 and the inbox bullets it cites, before the next audit wave on a code course or problem set.

1315. [Must] Slip derivation as data: an optional `from` expression on a numeric `wrong[]` entry (the named mistake in the item's givens, the Fluency `let` grammar plus `ceil` and `floor`), evaluated by the validator against `value` within the entry's band; plus a `run-number-scripts` count of numeric slips with neither a `from` nor a script assertion, per level. Class: a slip whose feedback names a mistake giving another value (twelve or more courses: markov, graphs-dp, limits, multivar, exp-log, quadratics, equations, functions and others). [inbox: audits markov-4-5, graphs-dp-4, limits-4-5, multivar-1-3-r2, exp-log-1-3, quadratics-1-3]
1316. [Must] Code widgets: a `variants` list (sources that must pass every hidden test) and `"test": "any"` mutants (sources that must fail some test, no line attached), both run by `grade-all.mjs --code`; validator warning `[code-line-unbacked]` for a `feedback.byKey.test-N` line that names a mistake with no `mutants` entry at N. Class: hidden tests that pass a wrong program or refuse a correct one (contests, ds, graphs-dp, cpp, estimation, vectors). Related 1028, 1294. [inbox: audits graphs-dp-4, estimation-1-3 r1 and r2, vectors-1-3 r1 and r2, contests]
1317. [Should] `byKey.error` reach: either the key `error` when the first failing row has a run error, or a validator warning for an `error` line that names a run-time exception or "The program stopped". Supersedes the open half of 1036 and 681. [audits cpp r2, algo-think r3, first-python]
1318. [Should] Canvas lines checked against snapped states: a validator warning when a hint or feedback line quotes a label value ("reads 1.00") that no snapped position of the dragged point renders, or names an x outside the point's `domain`, or when a `wrong[]` region covering several snap positions has a line quoting one coordinate pair; `drag-point` targets with `tol` report the worst label accepted. [inbox: audits limits-4-5-r2, vectors-1-3-r2]
1319. [Must] `plane.js` `drag.key`: arrow keys move a dragged point 0.25 per press and ignore `snapX`/`snapY`, so a keyboard-only learner cannot reach a target between quarter steps (limits l17 `screens[2]` target x = 1.15, tol 0.03, unreachable; `screens[0]` 0.75 only after bouncing off the axis end). Wanted: arrow keys step by the point's snap (or the canvas grid), with Shift for a coarse step; playthrough check that every drag-point target is keyboard-reachable. [fix and fix-pass read, audit limits-4-5 r3, session 14]
1320. [Must] Validator `[shown-arithmetic]` (and `[float-example]`) warnings flagged real printed-arithmetic errors that authors, readers and fixers did not act on, in three courses in one session (multivar L4 and L5 round 2, testing L1 to L3, regression L1 to L3 round 2). Wanted: make both errors for content outside an allow-list (`tools/shown-arithmetic-ignore.json` with a reason per entry), or failing in CI's `validate` job; extend `[shown-arithmetic]` to option `why` lines and spans with `\pi`, `e^{}`, `\sqrt`. [audits multivar-4-5 r2, testing-1-3, regression-1-3 r2, session 14]
1321. [Must] Run `grade-all` `feedback-unreachable` and `feedback-missing` (1269) on every code widget with `mutants`, in every strand, and warn `[code-line-unbacked]` (1316) outside the ai strand too. Seen this session in numpy-pandas (12 misrouted `test-N` lines), least-squares, regression (six unreachable lines), ensembles, fin-ml and validation (six misrouted lines, 18 dead `error` lines). [audits session 14]
1322. [Should] Validator note `[t-without-normal]`: a file that says a statistic "follows the t distribution" (or keys a t critical value) with n under 30 and no "normal" in the same item or screen. Seen in estimation round 1, testing round 1 (simulated size 16.9% at n = 8 lognormal) and testing round 2 (five more sites). [audits estimation-1-3, testing-1-3 r1 and r2]
1323. [Should] Validator: cross-course pointers in learner prose ("in `random-vars`", "*Title* (Course)", "limits l19") checked against the other course's map and against the level's `requires` closure; past-tense pointers to a course not yet required. Related 628. Seen in integrals L4 round 3 (`requires` stopped at limits L3), multivar L4 and L5 round 3 (wrong course named), regression round 2 (eigen course never names the condition number). [audits session 14]

1401. [Should] `fresh-check.mjs` advisory: a code item's reference solution against lesson and drill solutions by Python syntax-tree shape (identifiers, attributes, arguments and constants dropped, order kept), beside 1314's lexical check; skipped with one note where Python is absent. [session AO]
1402. [Must] Validator error when an exam that is not a mock with `strand: "ai"` (a stage exam or a quant mock) draws from an AI-strand drill or bank item; fixture case and test in CI's static job. [session AO]
1403. [Should] Learn and Review list AI-strand topics under their own "AI strand" heading within each stage, hidden with the strand switch. [session AO]
1404. [Should] `parseNum` accepts an exponent with a plus sign or a capital E (`1.56e+21`, `1.56E21`), as `1.56e21` and `String(1.56e21)` already do for a minus; a grader regression shows no authored outcome changes. [session AO]
1405. [Should] `scale` on a Fluency numeric widget, a template that gives a number (`"scale": "{10^ce}"`), so a part asked "in units of 10^k" with k drawn accepts the full value (`3.15e23`) as the numeric widget does for a lesson; validator and `tools/test-fluency.mjs` cover it. [session AO]
1406. [Should] Fluency templates: a thousands-comma format, `{x:,}`, `{x:+,}`, `{x:,dpN}`, `{x:,sfN}`, `{x:,frac}`, writing `10{,}816` between dollars (or in an expression key) and `10,816` in text; same item as 941. [session AO]
1407. [Should] `same-course-reuse.mjs --file` reads a generated `fluency-*` set as its drawn prompts (`--fluency-seeds n` per family), so a Fluency set can be checked against its course's lessons; `--all` still leaves fluency files out. [session AO]
1408. [Should] Fluency `expression` widget takes `placeholder` (a family whose key is a shape typed as a vector cannot show "a shape, such as (2, 7)" in the empty field; lessons and Fluency alike). [session AO]
1409. [Could] `docs/reports/fluency_check.py`: an expression path (a vector key such as a shape needs a subclass in each course script) and a `shown_route(terms, dp, tol)` helper that checks a learner who adds a solution's printed rounded terms lands inside the band. [session AO]
1410. [Could] A Fluency format writing a decimal to N places with brackets round a negative value (`{x:(dp4)}`), so `rl/fluency-l7` `slippery-backup` can list its weighted terms as a sum such as $0.4992 + (-0.0048) + 0.0632$. [session AO]

Status block (engine pass AO):
- 1401: done (advisory). `tools/fresh-check.mjs` (`scanCodeAst`), `tools/ast-shape.py`, `tools/test-fresh-check-am.mjs`, AUTHORING "Exam freshness".
- 1402: done. `tools/validate.mjs` (`verifyDraws`, replaces the stage-only rule of 1261), `tools/test-exam-ai-draw.mjs` (CI static job), `tools/test-strand-ai.mjs` updated, AUTHORING AI strand.
- 1403: done. `js/screens/learn.js` (`renderTopics`), `js/screens/review.js`, `css/screens/learn.css`, `css/screens/review.css`, `tools/playthrough.mjs` (routes, step 7g), AUTHORING AI strand.
- Strand exam kind (1305 to 1307): complete in the engine, no gap found; PLAN A9 can drop it. Not an engine item: the three AI mocks already carry `strand: "ai"`.

Status block (engine pass AO part 2):
- 1404: done. `js/engine/grade.js` (`parseNum`), `tools/test-answer-forms.mjs`; `tools/grade-regression.mjs` before and after: 53,134 authored texts, 0 outcomes changed. AUTHORING section 3.
- 1405: done. `js/engine/gen.js` (`WIDGET_FIELDS.numeric`, `NUMERIC_KEYS`), `tools/fluency-rules.mjs` (`numericGrade` mirror reads `scale`), `tools/test-fluency.mjs`. AUTHORING section 16.
- 1406: done (also closes 941 for Fluency). `js/engine/gen.js` (`SPEC`, `groupDigits`, `render` modes 'tex' and 'math'), `tools/test-fluency.mjs`. AUTHORING section 16.
- 1407: done. `tools/same-course-reuse.mjs` (`fluencyDoc`). AUTHORING section 16. `fresh-check.mjs` has no fluency mode: it compares against exams, the bank and drills, which a templated set does not draw from.
- 1408 to 1410: open.
1324. [Should] `run-number-scripts.mjs --only <course>` matches script paths only, so older scripts that check a course's files under another name (`delta-ae-3-numbers.py`, `delta-ae-4-numbers.py` for `validation/problems-3`) are skipped; a fixer's gate passed while two scripts failed. Wanted: `--only` also selects scripts that name the course token, as `--changed` does. [audit session 14, validation fix pass]
1325. [Must] Raise 1317 to Must (audit session 15, protocol 6): dead `byKey.error` lines naming a run-time mistake were found again in eigen L4 (11 lines), testing L4 (5) and stat-learning L4 (14), and remain in testing L2 l6 and l8. Fixers make them load-only by hand each round. Make the validator warn on an `error` line whose text names an exception, a stop or a missing return, outside the ai strand too, so authors never ship one.
1326. [Should] Extend 1431 and 1432 (fresh-seed checks) beyond the ai strand (audit session 15, third sighting in Stage 2 courses: stat-learning l3 variance shown through a picked block of fits, l17 seed-0 width scores stated as a rule, ensembles l6 and l10 figures true only on the screen's panels): a `numbers_lib` helper that reruns a quoted model figure over fresh seeds and fails when the text states it as a rule without naming its seeds or range.
1327. [Should] Order widgets (audit session 15, three sightings in fin-ml: l12 `screens[0]`, homework-3 `items[4]` accepting 4 of 30 valid orders, homework-2 `items[2]` 2 of 6): a validator or `grade-all` pass that enumerates every permutation of an order item with at most 8 cards (sampling above that) through `order.js` and lists the accepted set, so an author keying one exact order sees how many orders it refuses; with `after` rules, it also flags a `byKey` line reached by an order that does not have the named fault. The fixers' scripts `docs/reports/fin-ml-L1-3-order-r4.mjs` and `-r4-fix.mjs` show the enumeration.

Raised later (session AO inbox bullets, numbered by engine pass AO part 3):

1411. [Must] `numbers_lib`: a check whose compared values are all literal-only (a bare constant `E(file, path, 0.95)`, a sum of typed numbers, a walrus self-compare `round(x := 2.4702, 4) == 2.4702`) cannot cover a figure silently: under strict coverage it covers nothing unless the figure is marked `literal(..., why=...)` or computed elsewhere; checks written before this are kept by a per-script baseline and listed for a second reader. SESSION PROTOCOL 6: third sighting (review-ai-backlog-1.12 walrus, the typed-operand list, review-ai-backlog-stage2: 190 bare and 215 typed of 676 new `E()` checks). [session AO]
1412. [Should] `grade-all.mjs --file` on a file whose path lacks `courses/<course>/` silently skips every feedback check and reports 0 failures: warn loudly, and fail under `--strict-feedback`. [session AO]
1413. [Should] Validator: a `how` or prose line stating "Submit runs N hidden tests" (or "runs N tests") must equal the widget's `tests.length` (post-train l4 and l8 said 4 and 6 where 5 and 7 run). [session AO]
1414. [Should] Mutant `symptom` text is read by no check, so a wrong symptom passes `--strict-feedback` (post-train l3 had two symptoms describing the input-mask bug backwards). Run the mutant and compare its first failing test's observed output with keywords in the symptom, or a second-reader rule. [session AO]
1415. [Should] A keyed option, or the `why` or feedback of a wrong option, that claims an effect on a course data panel ("deeper trees with early stopping raises test R²", "more tuning chases noise") has no simulated check; ml-int l11 keyed two such options that the panel contradicts and l9 stated one false on every world A panel. A number-script helper or LEVEL-BRIEF rule: every claim about a fit's effect is simulated over the seeds the lesson uses. [session AO]
1416. [Should] Strict coverage passes a fraction shown as working when its parts are covered separately (ml-int l7 wrote 20/4 for 16/4). Place-aware coverage of `a/b` working, as for "4 + 4 + 0" (DECISIONS session AK). [session AO]
1417. [Could] A hint naming a chart series by position or colour ("the lower curve") is not checked against the series values. [session AO]
1418. [Should] `tools/fluency-sample.mjs --json` prints `tol` and `unit` but not a drawn `scale` (1405), so a number script cannot read the scale it must check (gpt l14 builds the widget through `gen.playerItem` in a node subprocess). Add `scale` to the printed item. [session AO]
1419. [Should] `test-fluency.mjs` case "scale: ... the full-value slip is not unrouted" grades `it.widget`, which carries no `wrong` (gen attaches it in `playerItem`), so it never tests that a slip stored in full units routes. Grade `gen.playerItem(it, ...).widget` and assert the slip key. [session AO]
1420. [Should] Fluency gates in the briefs and LEVEL-BRIEF name `same-course-reuse --file <set>`: `--all` skips fluency sets by design (1407) and passed while `--file` listed 7 retold prompts against gpt l14 quiz[0]. [session AO]
1421. [Could] `grade-all --code` prints a hidden test that no recorded mutant can reach first (every plausible mistake fails an earlier, broader test) as `shadowed`, so its missing `byKey` line is visible rather than a silent gap (representations homework-2). [session AO]
1422. [Could] Lint: a stated score as a share of a question count ("0.85 on 40 questions") must give a whole number of questions (post-train). [session AO]
1423. [Should] `numbers_lib` coverage reads hidden check code as on-screen text: numbers in `widget.postlude` (seeds such as `default_rng(20 + k)`, the step `1e-5`, thresholds) must be covered though no learner sees them. Skip `prelude`, `postlude`, `solution`, `starter`, `mutants` and test code in `_text_strings`. [session AO, AI backlog 1.12]
1424. [Should] `numbers_lib` `_IDISH` eats a step number and the next figure's whole part ("at step 200 and 2.4249" reads ".4249"; "(step 0.1)" reads ".1"). End the id match at the first number. [session AO, AI backlog 1.12]
1425. [Could] `numbers_lib` word fractions read ordinals and adjectives as values ("A third station", "A fifth worth naming", "A half-trained model"): skip "a third/fifth" followed by a noun and "half-" compounds. [session AO, AI backlog 1.12]
1426. [Should] `numbers_lib` scientific notation matches with a 0.1% tolerance, so "$4.4 \times 10^{-7}$" is not covered by a computed 4.37e-7: take the tolerance from the mantissa's places. [session AO, AI backlog 1.12]
1427. [Should] Ship `Level.cover_how_tolerances()` in `numbers_lib` (a code widget's `how` tolerance read from its tests); every AI script repeats the same 30 lines. [session AO, AI backlog 1.12]
1428. [Could] An optional per-mutant feedback line (`mutants[i].feedback`) shown when the learner's failures match that mutant's pattern, for two recorded mistakes that first fail the same test (`--strict-feedback` keys by first failing test only). [session AO, AI backlog 1.12]
1429. [Could] Number-script coverage of "N standard errors" phrasings in `why` and explain lines ("about one and a half standard errors" stood for 1.17 in llm-apps problems-1). [session AO]
1430. [Could] An any-order group for `derive` steps that do not depend on each other (llm-apps). [session AO]
1431. [Should] A screen that teaches from one seed's model ordering (ridge ahead of boosting on seeds 0 and 1) carries a fresh-seed frequency check in its number script and says how often the ordering holds (boosting leads on 38 of 42 redraws; ml-int). [session AO]
1432. [Should] A reliability claim about a training recipe ("this recipe clears 0.98") is checked on fresh seeds no content file fixed, or the text names its seeds (`cnn-L3-numbers.py` asserts seeds 0 to 2 while 5 of 20 fresh seeds land at 0.9741 to 0.9907). [session AO]
1433. [Could] A check that a sentence on what a learned filter "fires on" matches its bias and activations (cnn l9 called a dead filter one that fires where there is no ink). [session AO]
1434. [Could] Documentation: `autograd.py` v1.0 `grad_check` returns only a global relative error, so a gradient wrong by 2x passes when it is about 1e-8 of the largest. The module is frozen: courses that call it check a small-gradient parameter with a loss built from that parameter's path alone; a per-parameter figure belongs in any future `_l<n>` module, never an edit to v1.0. [session AO, audit-backprop-1-4]
1435. [Could] Documentation: `Tensor(data)` shares memory with a float64 array passed in, so `sgd_step` and `grad_check` write into the caller's array. One line in `app/content/data/ai/README.md` and the shipped contract in `docs/reports/backprop-4.md`. [session AO, audit-backprop-1-4]
1436. [Could] `app/content/data/ai/as_ops_l1.py` `World('once')` lacks the `c != COIN` guard (a bump on the coin pays); unreachable from the start state, so no lesson figure changes. Frozen: fix only in a new `_l<n>` module if a level ever needs that state. [session AO, audit-ai-safety-1-3]

Status block (engine pass AO part 3):
- 1411: done (strict for new scripts, list-and-warn for the 63 existing AI scripts that hold such checks). `tools/numbers_lib.py` (`_literal_kind`, `_call_site`, `Level._literal_gate`, `_literal_report`; the walrus self-compare joins the typed-operand list), `tools/numbers-literal-baseline.json` (1,891 call sites: 671 bare, 1,220 typed), `tools/test-numbers-lib.py`, `tools/run-number-scripts.mjs` (`--changed` runs all on a baseline change). Measured with `ZQ_NUMBERS_STRICT=1` and no baseline: 55 of 72 AI scripts fail (all 72 passed before). AUTHORING section 9, LEVEL-BRIEF, CI.md.
- 1412: done. `tools/grade-all.mjs` (`unplaced`, kind `feedback-skipped`, warning unless `--strict-feedback`), `tools/test-grade-code.mjs`. AUTHORING section 9.
- 1413: error since session AP (five AI files fixed; backtest homework-3 waived to a warning by `HIDDEN_COUNT_WAIVED` in `tools/validate.mjs` until the audit session fixes it). Earlier: done as a warning (`[hidden-count]`): six merged files miss by one (backtest homework-3, gpt l7 and l12, interp l1, representations l12, sequence l13), so an error would break the build; raise to an error once a content pass fixes them. `tools/validate.mjs` (`hiddenCount`, cumulative parts), `tools/test-validate-hidden-count.mjs` (CI `validate-tests`). AUTHORING section 7.
- 999: done (raised to Should). `js/engine/grade.js` (`parseNum`), `tools/test-answer-forms.mjs`; `tools/grade-regression.mjs` before and after: 53,134 authored texts, 0 outcomes changed. AUTHORING section 3.
- 1414 to 1436: open.

Status (engine pass AQ, 1420):
- 1420: done. `tools/same-course-reuse.mjs --all` reads the 107 fluency sets (8 seeds, as `--file`); the 21 sets with errors (78 entries) are in `tools/same-course-reuse-fluency-baseline.json`, written by `--all --write-baseline`, keyed by set, family, kind and source: baselined errors warn `[fluency-baseline]`, new ones fail, entries that no longer occur warn `[stale-baseline]`. `tools/test-same-course-fluency.mjs` (CI `static` job). `--all` about 61 s before, about 75 s after. AUTHORING section 16, LEVEL-BRIEF, CI.md. The audit session fixes the quant sets and rewrites the baseline.

Raised in engine pass AP (AI strand; numbered 1437 because 1414 to 1436 were taken by pass AO part 3):

1437. [Should] An AI capstone record (PLAN 8 A12): role `ml-research` in `content/capstones.json`, project `ai-papers` or `equivalentOf: "ai-papers"`; outside role readiness and `tracks`; shown on the You Capstone card only while the AI strand is.

Status block (engine pass AP, capstone):
- 1437: done. `tools/capstone-rules.mjs` (`ROLE_PROJECT`, `AI_CAPSTONE_ROLES`), `tools/validate.mjs` (`roleIds` skips AI roles), `tools/write-capstones.mjs`, `content/capstones.json` (one blank record), `js/content.js` (`readiness.aiCapstone`), `js/screens/you.js`, `tools/playthrough.mjs` (capstone route: strand on and off), `tools/test-validate-ml-research.mjs` and `tools/test-validate-capstone.mjs` (CI `validate-tests`). AUTHORING section 15.

Raised in engine pass AQ (AI strand; 1437 was the last number used):

1438. [Should] The AI strand warm-up row, "AI figures" (PLAN 8 A12, `docs/briefs/ai-warmup.md`): `js/engine/figures.js` (`ZQ.figures`, eight kinds seeded with `ZQ.arith.rng`), an optional `content/warmup-ai.json` of kinds tied to the lessons that unlock them, a Today card only while `aiToday()`, the warm-up screen on its own route `#warmup-ai` (no stage target), history in `state.warmupAi`, minutes to `mental` with source `warmup-ai`. Optional and never counted; the quant warm-up unchanged.

Status block (engine pass AQ, AI figures):
- 1438: done. `js/engine/figures.js`, `js/screens/today.js` (card `P.figs`, `warmRender(set)` with `ARITH_SET` and `AI_SET`, route `warmup-ai`, `ZQ.test` hook), `js/state.js` (`warmupAi`, `warmupAiLast`, `warmupAiTrend`), `js/content.js` (`warmupAi()`, read only when the manifest lists it), `index.html`, `tools/validate.mjs` (warmup-ai.json rules and manifest entry), `tools/figures-sample.mjs`, `tools/test-figures.mjs` (CI `static`), fixture `tools/fixtures/mini-app/content/warmup-ai.json`, `tools/test-screen-states.mjs` (route and section 2b), `tools/playthrough.mjs` (`figuresChecks`, part of `--routes-only`, desktop and `--mobile`). AUTHORING section 17. `content/warmup-ai.json` itself is for a content agent. Report `docs/reports/engine-pass-aq.md`.

Raised in session AQ inbox (AI figures; numbered by engine pass AQ part 2; 1438 was the last number used):

1439. [Should] The AI figures ready screen's example cell was a fixed 104 px with `nowrap`, so a prompt wider than about 116 px overlapped the words beside it (the content dropped gamma 0.95 and capped v at 90). `css/screens/today.css`: the row is a wrapping flex row, the cell `min-width: 104px` and sized to its prompt, the words `flex: 1 1 0; min-width: 9ch` so they drop below only when the row is too narrow. The quant warm-up's ready screen is pixel-identical at 320, 375, 440 and 1280 px. [session AQ]
1440. [Should] `figures.js` wrote field values ungrouped (`1048576`). In `tex` only, a whole number of five or more digits is grouped as the courses do (`1{,}048{,}576`); `plain` and four-digit numbers stay bare. `docs/AUTHORING.md` section 17. [session AQ]
1441. [Should] The playthrough `figures` check laid out one random example per kind (seed 7), so a too-wide prompt failed only when drawn (CI run 46770718420, 440 px). It now draws every entry of the fixture and of `content/warmup-ai.json` 300 times, renders each distinct `tex` into the real example cell and the round's problem box, keeps the widest by measured width, and checks it (cell, row, words, problem box, `WIDE_PROBE`) at every viewport, naming entry id, `tex` and viewport. [session AQ]

Status block (engine pass AQ part 2):
- 1439: done. `css/screens/today.css` (`.zw-kinds li`, `.zw-ex`). Checked by screenshots at 320, 375, 440 and 1280 px (quant ready screen pixel-identical before and after; AI ready screen with a 138 px prompt fits at 320 px).
- 1440: done. `js/engine/figures.js` (`group`, `fill`), `tools/test-figures.mjs` (grouping cases, 84 checks), AUTHORING section 17. A number script that compares `tex` with its own fill must group the figure or compare `plain`.
- 1441: done. `tools/playthrough.mjs` (`figuresChecks`: `widestOf`, `widestCells`, `widestProblems`), AUTHORING section 17. Proved to bite on the unfixed cell (bellman gamma 0.95, v up to 100: "runs out of its cell (138 px of 104 px)") and to pass with 1439. Report `docs/reports/engine-pass-aq2.md`.
