# Claim ledger: backprop levels 1 to 4 (concept audit, session AO)

Auditor: Fable, blind to `docs/reviews/review-backprop*.md`, `docs/reviews/review-fluency-ai-a.md`, `docs/reviews/review-ai-backlog-1.12.md` and the backprop author reports until this file and the findings were committed. Stage 1 course (topic 1.12, strand `ai`), full ledger. Scope: all 31 content files of `app/content/courses/backprop/` and `app/content/data/ai/autograd.py`.

Path shorthand: `s[n]` is `screens[n]`, `q[n]` is `quiz[n]`, `i[n]` is `items[n]`, `p[n]` is `parts[n]`, `o[n]` is `widget.options[n]`, `fb` is `feedback`, `h` is `hints`, `fam[n]` is `families[n]`. A row that names several paths covers one claim repeated in them; where a row names a screen's key it also covers that screen's hints, `wrong[]` values and slip feedback, each of which was recomputed as the named wrong method. Verdicts: correct, wrong, imprecise, misleading, unverified. "sim" means a check in `docs/reports/backprop-concepts.py`; "run" means the widget's solution, starter and mutants were executed with `grade-all.mjs --code` (0 failures in all 31 files). Sources: GBC is Goodfellow, Bengio and Courville, *Deep Learning*; BB is Bishop and Bishop, *Deep Learning*; GW is Griewank and Walther, *Evaluating Derivatives* (2nd ed.); CLRS is Cormen et al., *Introduction to Algorithms*; NR is Press et al., *Numerical Recipes* (3rd ed.); PyRef is the Python Language Reference, section 3.3.8 (emulating numeric types); NumPy is the NumPy user guide on broadcasting.

## Level 1

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l1-expression-as-graph | s[0] prose, o[*], h, fb, explain | L = (ab + c)f at (1.5, -2, 4, -3) is -3; a step of 0.5 moves L by 3, 2.25, 1.5, 0.5 for a, b, c, f, so a matters most | correct | derivation: dL/da = bf = 6, dL/db = af = -4.5, dL/dc = f = -3, dL/df = ab + c = 1; L is linear in each input alone, so the moves are exact |
| l1-expression-as-graph | s[1] prose, slots, fb | A computation graph has one box per operation, leaves for inputs, arrows that carry values forward | correct | GBC 6.5.1 |
| l1-expression-as-graph | s[2] rows, fb.byKey, explain | Forward pass e = -3, d = 1, L = -3; "this left-to-right sweep is the forward pass" | correct | GBC 6.5; arithmetic; slips 3, 7, 9 are the named sign and wrong-box errors |
| l1-expression-as-graph | s[3] answer, fb, explain | M = e^(xy) + z^2 = 4.968 at (0.5, 2, -1.5); "a square is never negative" | correct | e + 2.25 = 4.96828 |
| l1-expression-as-graph | s[4] o[*], explain, summary.trap | A box holding ab + c gives the same value but hides a product inside a sum; one operation per box keeps each local derivative to one rule | correct | GBC 6.5.1 (operations as elementary nodes); a design convention, stated as one |
| l1-expression-as-graph | s[5] answer, explain | A value used twice is one node with two arrows; K = ab + a = -1.5 | correct | GBC 6.5.2 |
| l1-expression-as-graph | s[6] solution, tests, mutants, explain | One assignment per box in forward order; the dict keeps the intermediate values the backward pass needs | correct | run |
| l1-expression-as-graph | s[7] o[*], explain, summary.ideas | A box can be computed as soon as each of its own inputs has a value; the output comes last | correct | topological evaluation, CLRS 22.4 |
| l1-expression-as-graph | s[8] answer, wrong[], explain | Returns 0.03 and -0.02, R = 0.01, P&L 5,000 pounds; simple returns p/p0 - 1 | correct | arithmetic; simple returns are the convention stated on the canvas |
| l1-expression-as-graph | q[0], q[1], q[2] | (x - w)^2 + 3x has 4 boxes; s = -3, g = -12; forward, an arrow carries the value of the box it leaves | correct | counting; arithmetic; GBC 6.5.1 |
| l2-local-derivatives | s[0], s[1] | A sum passes a small move straight through; the local derivative is the partial derivative of the box alone, other inputs held still; d(e + c)/de = d(e + c)/dc = 1 | correct | definition of a partial derivative; BB 8.1 |
| l2-local-derivatives | s[2], s[5], summary.trap | For e = ab, de/db = a = 1.5 and de/da = b = -2: the other input, not the output | correct | product rule; nudge 1.5 * (-1.99) = -2.985 |
| l2-local-derivatives | s[3] prose, rows, fb | (u^n)' = n u^(n-1), (e^u)' = e^u, (ln u)' = 1/u; 12, 1, 0.25 at the inputs shown | correct | standard derivatives |
| l2-local-derivatives | s[4] rows, fb.byKey, explain | The six local derivatives of the course graph: -2, 1.5; 1, 1; -3, 1 | correct | derivation |
| l2-local-derivatives | s[6] o[*], explain | A constant is an input of its box, but nothing can move it, so its derivative is never used | correct | GBC 6.5.6 (only parameters and inputs need gradients) |
| l2-local-derivatives | s[7] prose, o[*], explain, summary.ideas[2] | Each box's rule reads only its own inputs, so local derivatives can be found box by box | correct | locality of the chain rule, GBC 6.5.2. For e^u the slope is the box's own output, a function of its input |
| l2-local-derivatives | s[8] prose, answer, fb, explain | 5-year 4-pound annual bond at 5%: price 95.67, slope -420.98; 10 bp moves it about -0.421 | correct | sim (95.6705, -420.9797); first-order change |
| l2-local-derivatives | q[0], q[1], q[2] | dz/du = v = -0.5; a three-input sum passes 1; for y = e^u at u = ln 3 the slope is the output 3 | correct | derivation |
| l3-multiplying-along-a-path | s[0], s[1] | Nudging a by 0.01 moves L by 0.06; walking back, 1 * (-3) * 1 * (-2) = 6 | correct | chain rule; exact because L is linear in a |
| l3-multiplying-along-a-path | s[2] prose, summary.ideas | The gradient dL/da is how fast L moves per unit of a; starting at L with 1 and multiplying backwards is backpropagation | correct | GBC 6.5; Rumelhart, Hinton and Williams 1986 (named, no figure) |
| l3-multiplying-along-a-path | s[2] fb, s[3], q[2] | The prediction from the gradient is exact when L is a straight line in the input: L = 6a - 12 | correct | derivation |
| l3-multiplying-along-a-path | s[4], s[5], q[0] | dL/dc = -3, dL/df = 1, dL/db = -4.5; rates along a path multiply, adding them "gives a number with no meaning" | correct | chain rule |
| l3-multiplying-along-a-path | s[6] prose, answer, explain | ReLU r = max(0, d): slope 1 for d > 0, 0 for d < 0; at d = -1 it passes back 0 to a, b and c | correct | GBC 6.3.1. The slope at d = 0 is left unstated here on purpose (l12 s[7] says so) |
| l3-multiplying-along-a-path | s[7] prose, o[*], explain, summary.ideas[2] | Paths share their first steps back from L; dL/de = -3 is computed once and reused for a and b | correct | GBC 6.5.2 (avoiding repeated subexpressions) |
| l3-multiplying-along-a-path | s[8] answer, fb, explain | dP&L/dp1 = 500,000 * 0.6 / 200 = 1,500, the number of shares | correct | chain rule; 300,000 / 200 = 1,500 shares |
| l3-multiplying-along-a-path | q[1] o[*], explain | The walk starts with dL/dL = 1 | correct | GBC algorithm 6.2 |
| l4-every-gradient-by-hand | s[0], s[1] | L = (e^(wx+b))^2 at (2, 0.5, -1.5): p = 1, s = -0.5, q = 0.6065, L = 0.3679; local derivatives 0.5, 2, 1, 0.6065, 1.2131 | correct | arithmetic; e^(-0.5) = 0.606531 |
| l4-every-gradient-by-hand | s[2] lines, explain | Backward order L, q, s, (p, b), (w, x): each gradient is ready only once the box after it is done | correct | reverse topological order, GBC algorithm 6.4 |
| l4-every-gradient-by-hand | s[3], s[4] | dL/ds = 2e^(2s), dL/dx = 2w e^(2(wx+b)); 0.7358 and 1.4715 at the course values | correct | derivation; accepted forms are equivalent |
| l4-every-gradient-by-hand | s[5] answer, explain | dL/dw = 0.5 * 1 * 0.6065 * 1.2131 = 0.3679; skipping the exponential box gives 0.6065; "the order of the factors does not matter; every arrow needs its factor" | correct | chain rule; commutativity of scalar products |
| l4-every-gradient-by-hand | s[6], q[2], summary.ideas[2] | An input with no path to the output has gradient 0 | correct | dL/dz = 0 when L does not depend on z |
| l4-every-gradient-by-hand | s[7] solution, tests, mutants | all_gradients returns 6, -4.5, -3, -3, -3, 1 | correct | run |
| l4-every-gradient-by-hand | s[8] answer, fb, canvas, explain | One-sided bumps of 10,000 inputs need 10,001 revaluations; one backward pass costs "about 3" or "a few" forward passes whatever the number of inputs | correct | counting; cheap gradient principle, GW 4.6 (ratio bounded by a small constant, 3 to 5 by cost model); sim (operation ratio 3.0 for + and * graphs) |
| l4-every-gradient-by-hand | summary.formula, q[0], q[1] | dL/d(input) = dL/d(box) times d(box)/d(input); e * 2 = 5.4366; 2s * 1 = 6 | correct | chain rule |
| review-1 | i[0] to i[9] | Forward values, arrows out of a reused leaf (3), local derivatives of products and logs, path products, ReLU off at -0.6, (2 + y)^3 back to y = 27, d/dx e^(x^2) = 2x e^(x^2) | correct | recomputed each; "a log box is steep near 0" is 1/u |
| problems-1 | i[0] p[0..3] | s = 0.5, g = 2, dg/ds = 4, dg/dm = 4, move 0.08 exact | correct | arithmetic; linear in n |
| problems-1 | i[1] p[0..3] | y = 3 ln 2 = 2.0794; dy/du = 1.5; prediction 0.03 against 0.02985: "the log bends down, so the line overshoots" | correct | 3 ln(2.02/2) = 0.029851; concavity of ln |
| problems-1 | i[2] p[0..3] | V = nS/X = 8,000 pounds with X in dollars per pound; dV/dX = -6,400; prediction -64 against -63.49 | correct | 10,000/1.26 - 8,000 = -63.49; quote convention stated in the prose |
| homework-1 | i[0] | Zero-coupon bond, continuous rate: V = 100 e^(-rT) = 81.87, dV/dr = -409.37 | correct | -T V = -5 * 81.8731 |
| homework-1 | i[1] lines, same[], explain | Backward order for (xy + ln z)^2; the product and the log may come either way round; 36, 24, 12 | correct | the two boxes are not comparable in the order, CLRS 22.4 |
| homework-1 | i[2] solution, tests, mutants | grads_square_log | correct | run |
| homework-1 | i[3] question | "Each name appears once in a spec." | wrong | Hidden test 6 is `("add", ("mul", "x", "x"), "x")`, and `how` and `fb.byKey.test-6` say so. A solution that is correct under the stated promise (assigning a leaf's gradient) fails it; sim. Finding 1 |
| homework-1 | i[3] solution, mutants, fb.byKey, explain | Two helpers: one computes a node's value, one walks down carrying the gradient, multiplying by the local derivative at each box and adding into each leaf | correct | run; reverse accumulation on a tree, GW 3.2 |
| homework-1 | i[4] | Central differences on 2,000,000 inputs need 4,000,000 revaluations and no base run | correct | counting |
| homework-1 | i[5] model, rubric | (e^(xy) - 1)^2 at (0.5, 0.8): forward 0.4, 1.491825, 0.491825, 0.241892; gradients 1.173946 and 0.733716; nudge 0.011930 against 0.011739; the gap is curvature and shrinks with the nudge | correct | recomputed; the first-order error is O(h^2) |

## Level 2

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l5-where-paths-meet | s[0], s[1] | g = (x + y)x at (2, 3): nudge gives 0.0701, a rate near 7; the direct path gives 5 and the path through the sum 2 | correct | 5.01 * 2.01 = 10.0701; dg/dx = 2x + y = 7 |
| l5-where-paths-meet | s[2] prose, s[7] prose, summary.formula | A value that feeds several boxes has gradient equal to the sum over paths of the product of local derivatives along each path | correct | multivariable chain rule, GBC 6.5.2 equation 6.47; BB 8.1.2 |
| l5-where-paths-meet | s[3] | h = xy + x^2 + 3x at (2, 3): 3 + 4 + 3 = 10 | correct | y + 2x + 3 |
| l5-where-paths-meet | s[4], q[1] | In code each box adds its share with `+=`, so the order of the two boxes does not change the total | correct | addition commutes; micrograd convention |
| l5-where-paths-meet | s[5] answer, fb, summary.trap | With `=` in the sum box the code prints 2 where the gradient is 7 | correct | trace |
| l5-where-paths-meet | s[5] explain | "It is the commonest slip in a first autograd" | unverified | a frequency claim with no source; Karpathy's micrograd lecture calls it a common bug, which is weaker. Listed under Unverified in the audit |
| l5-where-paths-meet | s[6], q[2] | y = x * x: both slots receive the other input and both land on x, 3 + 3 = 6 = 2x | correct | power rule |
| l5-where-paths-meet | s[7] o[*], explain | Four boxes fed by one value: add the four contributions; multiplying or keeping the last or largest is wrong | correct | chain rule |
| l5-where-paths-meet | s[8] | Two books: -3,200 + 1,100 = -2,100 pounds per basis point | correct | sensitivities of a sum add |
| l5-where-paths-meet | q[0] | (a + 2)a at 3: 5 + 3 = 8 | correct | 2a + 2 |
| l6-doing-the-work-in-order | s[0] | Running the sum box before the product box leaves y.grad at 0 | correct | trace: ds is still 0 when the sum box passes it on |
| l6-doing-the-work-in-order | s[1] prose, after{}, explain, summary.ideas[0] | A list in which every node comes after the nodes that feed it is a topological order; the forward pass runs one, the backward pass its reverse | correct | CLRS 22.4; GBC algorithm 6.4 |
| l6-doing-the-work-in-order | s[2] prose, o[*], explain | The recursive search appends a node after all its parents: a, b, e, c, d, f, L, so d is fifth | correct | depth-first search finishing order, CLRS 22.4; trace with parents (d, f), (e, c), (a, b) |
| l6-doing-the-work-in-order | s[3] rows, fb.byKey, explain | Seven-node graph at (2, -1, 3): gradients 1, 2, 2, 2, -1, 5 | correct | do/du = m + 2v = -1 and do/dv = 1 + 2u = 5, where 2 is do/dk |
| l6-doing-the-work-in-order | s[4], summary.trap | A list of every node ever made, run in reverse creation order, lets an old node add a stale 3: 8 where the gradient is 5 | correct | trace |
| l6-doing-the-work-in-order | s[5], q[2] | build(L) lists the 7 nodes that lead to L; an unused node is never reached and its gradient stays 0 | correct | reachability; a freshly built node starts at grad 0 |
| l6-doing-the-work-in-order | s[6] solution, prelude, tests, mutants | topo_order with a `seen` set from the root only | correct | run; the checker accepts any valid order |
| l6-doing-the-work-in-order | s[7] prose, o[*], explain, summary.formula | Reversed, every box runs after all the boxes it feeds, so its gradient is complete before it is passed on | correct | GBC algorithm 6.4 |
| l6-doing-the-work-in-order | s[8] | Quotes, curve, discount factors and forwards (either order), PV; a risk run walks the list backwards | correct | dependency order; adjoint algorithmic differentiation in pricing (Giles and Glasserman 2006, named for the idea only) |
| l6-doing-the-work-in-order | q[0], q[1] | The backward pass starts at the output; k, m, n, o is topological | correct | definition |
| l7-a-number-that-remembers | s[0] o[*], explain | A Value must keep its value, parents, operation and a gradient slot; not the output or the order | correct | micrograd design; GBC 6.5.6 |
| l7-a-number-that-remembers | s[1] prose, o[*], explain, q[1], review-2 i[6] | `a + b` calls `a.__add__(b)`; if the left operand cannot handle it, as in `2 * v`, Python calls `v.__rmul__(2)` | correct | PyRef 3.3.8 (the reflected method is tried when the left operand returns NotImplemented) |
| l7-a-number-that-remembers | s[2] solution, tests, mutants | `__init__`, `__add__`, `__mul__` record `(self, other)` and the label | correct | run |
| l7-a-number-that-remembers | s[3] prose, o[*], explain, summary.formula | A closure remembers self, other and out; sum: both parents += out.grad; product: each parent += the other's data times out.grad | correct | Python closures; chain rule |
| l7-a-number-that-remembers | s[4], q[0], q[2] | e.grad = 3 gives a.grad = -6 and b.grad = 4.5; 1.0 + 2.5 = 3.5; 0.5 * 2 = 1 | correct | trace |
| l7-a-number-that-remembers | s[5], summary.trap | With `=`, `v + v` leaves 1 where the gradient is 2 | correct | trace |
| l7-a-number-that-remembers | s[6] o[*], fb, explain | Without `__rmul__`, `2 * v` raises TypeError; `v * 4` works through the wrapping line | correct | PyRef 3.3.8; sim |
| l7-a-number-that-remembers | s[7] solution, tests, mutants, fb.byKey | The class with closures and right-hand methods | correct | run |
| l7-a-number-that-remembers | s[8] | P&L = nm(F - F0) = 30,000; F.grad = nm = 2,500 pounds a point | correct | derivative of a linear payoff |
| l8-backward-in-code | s[0], q[0] | The output's grad must be 1 before any closure runs; from 0 every gradient stays 0 | correct | dL/dL = 1 |
| l8-backward-in-code | s[1], s[2] | backward(): build the order, set the output to 1, run closures in reverse (L, f, d, c, e, b, a; e fifth) | correct | trace; GBC algorithm 6.4 |
| l8-backward-in-code | s[3] solution, tests, mutants | backward() with a recursive search and a `seen` set; without `seen`, e runs twice and x.grad is 72 not 36 | correct | run |
| l8-backward-in-code | s[3] explain | "Ten boxes or ten thousand, the method is the same." | imprecise | The method is; the class just written is not. Its recursive `build` raises RecursionError on a chain of ten thousand boxes at CPython's default limit of 1000 (sim). l16 s[2] says so two levels later. Finding 6 |
| l8-backward-in-code | s[4] answer, wrong[], fb, explain | Rebuilt graph with no reset: a.grad reads 12; twice on the same graph reads 24 because the inner nodes keep their gradients too | correct | sim (12 and 24) |
| l8-backward-in-code | s[5], summary.trap, q[1] | At a = 2 the gradient of b is -6; without a reset it reads -10.5 | correct | af = -6; -4.5 - 6 |
| l8-backward-in-code | s[6], q[2] | x * x + 3 * x + 1 at 2 gives 7; x * x * x at 1.5 gives 6.75; wrapped constants get gradients nothing reads | correct | 2x + 3; 3x^2 |
| l8-backward-in-code | s[7] o[*], explain, summary.ideas[2] | The `+=` in every closure is what makes a reset needed between passes: right within a pass, wrong across passes | correct | trace; PyTorch has the same contract (`zero_grad`) |
| l8-backward-in-code | s[8] | p2.grad = r q2 = 0.8 * (-400) = -320 pounds per dollar | correct | chain rule |
| review-2 | i[0] to i[9] | Paths that meet (2, -1, 10, -3); a topological order; Priya's `=` prints 4 where the gradient is 9; the sum's closure; `v.__radd__(3)`; -2; 3 after two passes | correct | recomputed each; i[3]: product sets 5, sum overwrites with ds = x = 4 |
| problems-2 | i[0] | q = ab, r = q + a, o = rc at (2, 1, 3): o = 12; paths 3 + 3 = 6 = c(b + 1) | correct | derivation |
| problems-2 | i[1] | R = (ws)^2 + wk: 2.5; paths 4 + 3 = 7 = 2ws^2 + k; move 0.07 against 0.0704 | correct | 1.02^2 + 1.53 - 2.5 = 0.0704 |
| problems-2 | i[2] | g = (xy + x)x: 6; three paths 3 + 2 + 1 = 6 = 2xy + 2x; with `=` the last write (1) wins | correct | trace of closures in the order g, q, p |
| homework-2 | i[0] solution, tests, mutants | zero_grads: reset every node that leads to `out`, and nothing else | correct | run; reachability |
| homework-2 | i[1] solution, tests, mutants, explain | `__pow__` (k x^(k-1)), `__neg__`, `__sub__`, `__rsub__`, `exp()` (slope is the output); gradients of e^(x^2 - y) are 2x e^(...) and -e^(...) | correct | run; derivation |
| homework-2 | i[2] lines | Order of the body of `__mul__`; nothing touches a gradient until backward() runs the closure | correct | Python semantics |
| homework-2 | i[3] model, rubric | Why gradients add at a branch: to first order the effects of one move add; x * x at 3 gives 3 + 3 = 6; nudge 9.0601; one slot alone gives 9.03 | correct | total differential; arithmetic |
| homework-2 | i[4] | s = x + y, p = xy, z = sp at (1, 2): 2 + 6 = 8 | correct | dz/dx = p + sy |
| homework-2 | i[5] solution, tests, mutants | The Value class from a stub; (e + 1)e with e = 3x gives 39, 60 without `seen` | correct | run |

## Level 3

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l9-neuron-of-values | s[0], summary.ideas[0] | A threshold has slope 0 except at the jump, so no gradient reaches its weights | correct | GBC 6.2.2; BB 6.4 |
| l9-neuron-of-values | s[1], s[2] | tanh n = (e^(2n) - 1)/(e^(2n) + 1); its derivative is 4e^(2x)/(e^(2x) + 1)^2 = 1 - tanh^2 x; 0.9151 at 0.3, maximum 1 at 0 | correct | quotient rule, line by line; sim |
| l9-neuron-of-values | s[3], s[4] | Course neuron: n = 0.3, o = 0.2913, do/dw2 = -1.8303; do/dw1 = do/db = 0.9151, do/dx1 = 0.4576, do/dx2 = 0.2288; input gradients matter when a neuron feeds another | correct | chain rule; run (test 2, test 3) |
| l9-neuron-of-values | s[5], summary.trap | The closure must square the output: 1 - o^2 = 0.9151, not 1 - n^2 = 0.91 | correct | derivative of tanh |
| l9-neuron-of-values | s[6], s[8], q[2] o[*] | Saturation: slope 0.000182 at n = 5, 0.0099 at 3, 0.0013 at 4; a saturated neuron passes almost nothing back and learns very slowly | correct | sim; GBC 6.3.2 |
| l9-neuron-of-values | s[7] solution, tests, mutants | tanh() with the closure (1 - t^2) out.grad | correct | run |
| l9-neuron-of-values | q[0], q[1] | 1 - 0.36 = 0.64; n = 0 gives do/db = 1 | correct | arithmetic |
| l9-neuron-of-values | q[2] prose | "Two neurons see the same small change in a weight. ... Which one's output moves more?" | imprecise | The output moves by (1 - o^2) x dw, so the answer needs the two neurons to see the same input, which the item does not say. Finding 7 |
| l10-layers-and-networks | s[0] o[*], explain, summary.ideas[0] | One tanh neuron changes sign along one line, and no line separates the XOR points; large weights sharpen the line, the bias shifts it | correct | Minsky and Papert; GBC 6.1; the two classes' hulls both contain the origin |
| l10-layers-and-networks | s[1], s[4], q[1] | Seed 42 draws 0.279, -0.950, -0.450 first; the untrained 2-3-1 network outputs -0.3266 at (1, 1) | correct | sim; run |
| l10-layers-and-networks | s[2], s[3], s[5], s[8], q[0], summary | A layer from m inputs to k neurons has (m + 1)k parameters: 13, 41, 337, 129; counting edges gives the weights only | correct | counting; BB 6.2 |
| l10-layers-and-networks | s[6] answer, explain | A single neuron on the XOR points starts at 6.6146 and settles at 4: "the neuron's best move is to output 0 at all four points" | correct | sim: no (w, b) in 200,000 draws at four scales beats 4; output 0 attains it; the run settles at 4.0000 |
| l10-layers-and-networks | s[7] solution, tests, mutants, explain | Neuron, Layer, MLP; one shared generator keeps the draw order (layer, neuron, weights then bias) | correct | run |
| l10-layers-and-networks | s[8] fb, explain | 129 parameters against 250 daily observations "is easy to overfit"; held-out data measures it | correct | GBC 5.2; 250 trading days is a rounding of the usual 252 and is stated as "one year" |
| l10-layers-and-networks | q[2] | Layer(5, 3) returns a list of 3 Values | correct | run |
| l11-the-training-loop | s[0] | Loss 5.5568; b = -0.946928, gradient -2.412490; a step of 0.05 gives -0.8263 and the loss falls to 4.955816 | correct | sim. hint 3 and explain round -0.8263035 to -0.826303 and -0.826304; both show 4 places correctly |
| l11-the-training-loop | s[1] starter, s[2] prose, lines, after{} | Forward, zero, backward, step is gradient descent on all 13 parameters; the zeroing may come before or after the forward pass as long as it precedes backward() | correct | GBC 4.3; a fresh forward pass builds new inner nodes, so only the parameters carry old gradients |
| l11-the-training-loop | s[3], s[6] prose, summary.ideas[1] | 1.5890 at step 10, 0.1537 at 50, 0.0250 at 200; first below 0.1 at step 68; outputs 0.9346, 0.9352, -0.9079, -0.9102 | correct | sim |
| l11-the-training-loop | s[4] o[0], o[1], o[3], explain | Step 0.2 reaches 0.0241 at 50; 0.5 stalls at 4.0001; "steps that large throw the units into saturation, where the slopes are near 0" | correct | sim: at 0.5 the output unit sits at 1.0000, 0.9999, -0.9874, 1.0000, so one point is wrong by 2 and the gradients are of order 1e-4 |
| l11-the-training-loop | s[4] o[2] why; q[2] o[0] text, explain | At step 2.0 "every unit saturates"; the steps "saturate every tanh"; "push every neuron far from 0" | wrong | sim: the output unit saturates at +1 at all four points, which alone gives the loss of 8, but 4 of the 12 hidden outputs are below 0.9 in size and one is 0.071. "Every" is false. Finding 3 |
| l11-the-training-loop | s[4] o[2] why, q[2] explain, fb | At 2.0 the loss jumps to 8.0 and stays because two points are wrong by 2; saturated units pass back almost nothing | correct | sim: outputs 1, 1, 1, 1 against targets 1, 1, -1, -1; gradients below 1e-4 |
| l11-the-training-loop | s[5] prose, o[*], summary.trap | With no reset each step follows the sum of every past gradient; the loss reads 0.0000 by step 50; the largest parameter is 74 against 2.2; every hidden unit saturates | correct | sim (73.9, 2.2, min hidden output 0.99+) |
| l11-the-training-loop | s[5] explain, fb.correct | "From some other seeds the same loop sticks near a loss of 2; a zero here is luck, not learning." | misleading | sim over seeds 0 to 39: the loop with no reset reaches 0 from 31 seeds and ends at 2 or more from 9; the correct loop ends at 2 or more from 3. A 31 in 40 outcome is not luck, and "sticks near 2" also happens to the correct loop. The sound reason is that the update is not the gradient. Finding 4 |
| l11-the-training-loop | s[6] o[*], explain, summary.ideas[2]; s[8] | A training loss near 0 shows the network can fit its data, not that it predicts; a buggy gradient can still lower a loss; returns are mostly noise so only held-out days decide | correct | GBC 5.2; l12 s[0] shows a buggy gradient lowering the loss twice |
| l11-the-training-loop | s[7] solution, tests, mutants, how | train() returns steps + 1 losses; test 8 (1.588956 at step 10) fails a loop with no reset (0.3585) | correct | run; sim |
| l11-the-training-loop | q[0], q[1] | 0.4 - 0.1 * 2 = 0.2; 51 losses for 50 steps | correct | arithmetic |
| l12-checking-gradients | s[0] canvas, o[*], explain | Priya's 1 - n^2 bug: gradients 1.462, 3.544, -2.48, 2.512, 3.07; losses 5.557, 5.36, 4.739, 9.954; two of five signs wrong; a difference of the forward pass is independent of backward() | correct | sim |
| l12-checking-gradients | s[1] | Central difference of tanh at 0.5: 0.7855 at h = 0.1 against 0.7864 | correct | sim |
| l12-checking-gradients | s[2] lines, explain, summary.formula, q[0] | (f(x + h) - f(x - h))/2h = f' + (h^2/6) f''' + ...; the f'' terms cancel; a forward difference keeps (h/2) f''; halving h quarters the error until rounding takes over | correct | Taylor; NR 5.7 |
| l12-checking-gradients | s[3] prose, canvas, o[*], explain | Central error 9.42e-6 at 0.01, 9.42e-8 at 0.001, smallest near 1e-5 (1.54e-11); 3.8e-9 at 1e-8, 4.4e-7 at 1e-10; the forward difference is never better than about 1e-9 | correct | sim (all eight canvas points within 0.01 in log10); optimal h about eps^(1/3) for central and eps^(1/2) for forward, NR 5.7 |
| l12-checking-gradients | s[4] prose, answer, explain, q[1] | Relative error abs(a - b)/max(abs(a), abs(b)) per parameter, "so a tolerance means the same for large and small gradients"; 0.002/2.002 = 0.0010; an absolute tolerance hides a wrong small gradient (0.67) | correct | Stanford CS231n notes, "Gradient checks" (same formula); arithmetic |
| l12-checking-gradients | s[5], q[2], summary.ideas[2] | Course network: 1.6e-3 at h = 1e-2, 1.6e-7 at 1e-4, 2.8e-8 at 1e-6, 0.14 at 1e-1; a check passes below 1e-6 | correct | sim (1.64e-3, 1.64e-7, 2.80e-8, 0.140); the 1e-6 threshold is the course's stated convention |
| l12-checking-gradients | s[6] | A forward difference at h = 0.01 gives 0.7828, relative error 4.6e-3, which is abs(f'')h/2 = 0.0036 and not a bug; rounding there is about 1e-14 | correct | sim; eps/h = 1e-14 |
| l12-checking-gradients | s[7] prose, answer | max(0, x) has no derivative at 0; autograds pass 0 or 1 by convention; the central difference there is 0.5 | correct | (h - 0)/2h; PyTorch passes 0 |
| l12-checking-gradients | s[7] explain, fb.correct | "A check that lands exactly on a kink fails ...; nudge the point away from it." | imprecise | The check fails for any point within h of the kink, not only on it: at x = h/2 the central difference is 0.75 (sim). A learner told "exactly" will not suspect a point 1e-6 from 0 at h = 1e-5. Finding 5 |
| l12-checking-gradients | s[8] solution, tests, mutants, fb.byKey | check_gradients: zero, backpropagate, two forward passes per parameter, restore the saved value, largest relative error; 2.8e-8 for the right code, 1.65 for the planted bug | correct | run; sim (1.651) |
| l12-checking-gradients | s[9] | Call at S = K = 100, r = 5%, sigma = 20%, T = 1: delta N(d1) = 0.6368 by a 0.01 bump; the wrong build reports N(d2) = 0.5596; relative error 0.12 | correct | sim; Hull, *Options, Futures and Other Derivatives*, chapter 19 (delta = N(d1)) |
| review-3 | i[0] to i[9] | 0.36; -0.3932; 32 parameters; 0.4; a loss rising from the first step fits a wrong update sign; draw 9; the central difference of x^2 is exact; 0.0010; halving h quarters the error; abs(x) at 0 gives 0 for every h | correct | recomputed each; i[6]: f''' = 0 |
| problems-3 | i[0] | o = tanh(wx), w = 0.5, two points: L = 0.5786, dL/dw = -1.6921, w = 0.6692, new loss 0.3454 | correct | recomputed |
| problems-3 | i[1] | o = tanh(wx + b): L = 0.2983, dL/db = 0.8118, b = -0.6624, new loss 0.1931 | correct | recomputed |
| problems-3 | i[2] | o = tanh(2w): 0.5370; backprop 0.1055; central 0.1050; relative error 0.0041 "is the difference's own h^2 error"; forward 0.1241, error 0.15, about 40 times the central one | correct | recomputed; 0.15/0.0041 = 37 |
| homework-3 | i[0] solution, tests, mutants | mlp_param_count and mlp_forward_fixed in the course order | correct | run |
| homework-3 | i[1] prose, solution, tests, fb, explain | Six points with target sign(abs(x1) - abs(x2)) are not separable by a line; one neuron stalls near 4 (4.009), 2-4-1 falls below 0.02 | correct | sim: both classes hold a pair of points with midpoint (0, 0); 4.0090 and 0.0172 at seed 42, 4.0089 and 0.0111 at seed 7 |
| homework-3 | i[2] lines, after{}, explain | Set-up, forward, record, zero, backward, step; record and reset may swap; a second backward on the old graph adds stale gradients | correct | l8 s[4] |
| homework-3 | i[3] model, rubric | Four causes of a rising loss (sign, step size, no reset, wrong backward) with a check each, cheapest first; a fifth, loss on different data each step | correct | GBC 11.5 (debugging strategies) |
| homework-3 | i[4] | h from 0.01 to 0.002 cuts an h^2 error by 25, to about 3.8e-7 | correct | 9.42e-6/25 |
| homework-3 | i[5] solution, tests, mutants | Neuron, Layer, MLP, train from a stub; 1.693188 at step 10, 0.0786 with no reset | correct | run |

## Level 4

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| l13-backward-through-a-product | s[0], q[0], review-4 i[0] | A gradient has the shape of the array it belongs to, entry for entry: dL/dW is 3 by 2 | correct | denominator layout, the convention of every autograd; GBC 6.5.6 |
| l13-backward-through-a-product | s[1] | W21 sits in Y_i1 for every row i, so 4 paths add | correct | Y_ij = sum_k X_ik W_kj |
| l13-backward-through-a-product | s[2] lines, explain, summary.formula | dL/dW_kj = sum_i G_ij X_ik, so dL/dW = X^T G; by the same route dL/dX = G W^T | correct | derivation, line by line; GBC 6.5.6 equation 6.54; BB 8.1 |
| l13-backward-through-a-product | s[3], s[6], q[1], review-4 i[1], i[2] | X^T G for the 2 by 2 case is ((1, 4.5), (-4, -0.5)); G^T X is its transpose; XG gives 3.5 at (1, 2); a relative error of 8.5/4.5 = 1.89 | correct | arithmetic; sim (1.89 under both the global and the per-entry definition) |
| l13-backward-through-a-product | s[4] o[*], fb, explain | Shapes rule out products whose inner sizes disagree; transposing Y = XW gives Y^T = W^T X^T, so dL/dX^T = W G^T and dL/dX = G W^T | correct | (AB)^T = B^T A^T; Axler, *Linear Algebra Done Right*, 3.C |
| l13-backward-through-a-product | s[5] | L = 0.5 norm(AB)^2 gives G = AB and dL/dA = (AB)B^T; against central differences at h = 1e-5 the relative error is 9.5e-12, "the rounding of float64" | correct | sim (9.5e-12). L is quadratic in each entry, so the central difference has no truncation error and the gap is rounding |
| l13-backward-through-a-product | s[6] o[*], q[2], summary.trap, summary.ideas[2] | For square matrices a transpose passes the shape test; only a gradient check tells them apart | correct | shapes of G^T X and X^T G agree when k = m |
| l13-backward-through-a-product | s[7] | For 1-D x, `x.T` is x; `np.outer(x, g)` and the reshaped product give the 3 by 2 gradient; `x.T @ g` and `x * g` raise | correct | sim; NumPy |
| l13-backward-through-a-product | s[8] solution, tests, mutants | matmul_backward returns (G @ W.T, X.T @ G) | correct | run |
| l13-backward-through-a-product | s[9] | Factor model r_hat = bF, L = 0.5 sum (r_hat - r)^2: dL/db = eF^T = (-0.272, -0.013); a negative entry means more exposure lowers the fit error | correct | arithmetic; sign of a gradient |
| l14-broadcasting-backwards | s[0], s[1], s[2], q[0], summary | A broadcast input is used once per copy, so its gradient sums the incoming gradient over every broadcast axis: dL/db_j = sum_i G_ij = (1.2, 0.2, 0.6); a mean would be 5 times too small | correct | sum over paths (l5); column sums recomputed |
| l14-broadcasting-backwards | s[3], s[4], q[1], review-4 i[4] | A (5, 1) column gets the row sums (0.7, 0.6, 0.2, -0.1, 0.6) with `keepdims=True`; without it `(5, 1) + (5,)` broadcasts to 5 by 5 | correct | sim; NumPy |
| l14-broadcasting-backwards | s[5], q[2] | sum() passes back ones; mean() passes back ones over the count (1/15, 1/40); a mean along one axis divides by that axis's length | correct | derivative of a linear map |
| l14-broadcasting-backwards | s[6] o[*], fb, explain | `(3,) + (5, 3)` broadcasts silently, so an unsummed gradient turns the bias into a 5 by 3 array; only an in-place `+=` into a (3,) array would refuse | correct | sim; NumPy |
| l14-broadcasting-backwards | s[7] | A scalar is broadcast along both axes: G.sum() = 2.0 | correct | 1.2 + 0.2 + 0.6 |
| l14-broadcasting-backwards | s[8] solution, tests, mutants, explain | unbroadcast: sum the leading axes broadcasting added, then every axis where the shape has 1, keeping it | correct | run; sim on autograd.py's copy; NumPy broadcasting rules read backwards |
| l14-broadcasting-backwards | s[9] | dC/df is the sum of the notionals, 100,000 pounds; one basis point is 10 pounds | correct | arithmetic |
| l15-softmax-cross-entropy | s[0], s[1], summary.ideas[0] | Softmax p_i = e^(z_i)/sum_j e^(z_j) gives (0.659, 0.2424, 0.0986); adding c to every logit changes nothing | correct | sim; GBC 6.2.2.3 |
| l15-softmax-cross-entropy | s[2] prose, answer, fb.byKey | Cross-entropy with a one-hot target is L = -ln p_y, in nats because of ln: 0.417 (0.602 in bits) | correct | Cover and Thomas 2.3 (cross-entropy of a point mass against p); sim |
| l15-softmax-cross-entropy | s[3] lines, same[], explain, summary.formula | L = -z_y + ln sum_j e^(z_j), so dL/dz_i = p_i - [i = y] | correct | derivation, line by line; GBC 6.2.2.3; BB 5.4.4 |
| l15-softmax-cross-entropy | s[4], s[10], q[1], review-4 i[5] | Gradient (-0.341, 0.2424, 0.0986) sums to 0; a step raises the true logit and lowers the others in proportion to their chances | correct | sum p - sum y = 0 |
| l15-softmax-cross-entropy | s[5], s[8], summary.ideas[2], summary.trap | `np.exp(1000)` is inf and the direct softmax is nan; subtracting the largest logit is safe; e^(-800) underflows to 0 so softmax then log gives inf where the loss is 800; log-sum-exp ln sum e^(z_j) = m + ln sum e^(z_j - m) | correct | sim; IEEE 754 double range (overflow above e^709.8, underflow below e^(-745)); GBC 4.1 |
| l15-softmax-cross-entropy | s[6], q[2], review-4 i[7] | For a mean over n rows the gradient is (P - Y)/n: -0.1705; undivided, the step is n times too large | correct | sim; linearity |
| l15-softmax-cross-entropy | s[7] | ReLU slope 1 for z > 0, 0 for z < 0, "we take 0 at exactly 0"; (0, 0, -0.2); tanh would give (0.0723, 0.3, -0.0141) | correct | convention stated, matches autograd.py (sim); arithmetic |
| l15-softmax-cross-entropy | s[9] solution, tests, mutants, fb.byKey | softmax_ce by log-sum-exp with each row's own maximum | correct | run |
| l15-softmax-cross-entropy | q[0] | 27 equal logits cost ln 27 = 3.2958 nats | correct | sim |
| l16-a-small-array-autograd | s[0] lines, explain | Backward order: mean (a quarter each), square, output tanh, + b2 (summed down the rows), HW2, hidden tanh, layer 1 | correct | reverse of the forward order; 4 squared errors for 4 rows and 1 output |
| l16-a-small-array-autograd | s[1], s[3] answer, q[2] | The mean loss is 5.5568/4 = 1.3892; every gradient is a quarter (-0.6031); a step of 0.2 on the mean retraces 0.05 on the sum, ending at 0.025020 summed | correct | sim |
| l16-a-small-array-autograd | s[3] explain | Without `zero_grad()` and a fresh forward pass the console would print -7.8406, because the parameters and the nodes between them still hold the first run's gradients; scalar and array runs agree to 1e-12 | correct | sim: (1 + 2.25) times -2.41249 |
| l16-a-small-array-autograd | s[2] solution, tests, mutants, explain | Tensor with `+`, `*` and a backward() that orders the graph with an explicit stack of (node, done) pairs; a chain of 10,000 operations runs | correct | run; sim. Post-order of an iterative depth-first search is a topological order in a DAG: a parent pushed above (node, True) is finished before that pair is popped (CLRS 22.4) |
| l16-a-small-array-autograd | s[4] solution, tests, mutants | `@`, sum(axis, keepdims), tanh, relu; the course network gives 5.5568 and -2.41249 | correct | run |
| l16-a-small-array-autograd | s[5] o[*], fb, explain; review-4 i[8]; homework-4 i[3] | float64 checks near 1e-11; float32 keeps about 7 digits, fails the 1e-6 exit, gets worse with a smaller step and cannot reach 1e-6 at any h | correct | sim on a tanh layer: 7e-11 in float64; 1.1e-4 at h = 1e-3 in float32, best 3.8e-5 over seven steps; rounding eps/h, truncation h^2 f'''/6, NR 5.7 |
| l16-a-small-array-autograd | s[6] o[0], o[2], o[3], fb, explain, summary.trap | A ReLU that zeroes its input in place and returns it records no node and no slope, so gradients flow through the blocked entries; the check catches it | correct | sim: 0.70 on a seeded network against 4e-11 for the ordinary ReLU (the lesson's 0.161 is its own network) |
| l16-a-small-array-autograd | s[6] o[1] why | "A kink matters only if a check lands on it." | imprecise | within h of it; same claim as l12 s[7]. Finding 5 |
| l16-a-small-array-autograd | s[7] | a * a at 3 gives a.grad 6 | correct | sim |
| l16-a-small-array-autograd | s[8] solution, tests, mutants, explain | cross_entropy as one node with the fused backward (P - Y)/n added into logits.grad; "the gradient checks pass near 1e-10" | correct | run; sim (1.4e-10, 6.4e-11, 7.9e-11) |
| l16-a-small-array-autograd | s[9] prose, canvas, solution, tests, explain | autograd.py's listed interface; indexing with repeats adds by `np.add.at`; C[idx] of shape (2, 3, 4) reshapes to (2, 12); unused rows keep gradient 0 | correct | run; sim; every name on the canvas exists in the file with that signature |
| l16-a-small-array-autograd | s[10] | The 64-32-3 model has 2,179 parameter entries; one grad_check makes 4,358 further forward passes; checks are run on small networks | correct | counting; `grad_check` source |
| l16-a-small-array-autograd | q[0], q[1] | With no zero_grad, W.grad holds the running sum; backward() on a (4, 2) tensor raises ValueError | correct | sim |
| l16-a-small-array-autograd | summary.formula, summary.ideas[2] | "Global relative error" (largest gap over the largest gradient), "pass below 1e-6", given as the level's check with no word on how it differs from level 3's per-parameter relative error | imprecise | sim: a gradient wrong by a factor of 2 on a parameter whose gradients are 1e-8 of the largest passes `grad_check` at 2.7e-10 and fails level 3's check at 0.51. l12 s[4] and q[1] teach that a tolerance must mean the same for small gradients; the global form does not. Finding 2 |
| review-4 | i[3], i[6], i[9] | Column sum 1.25; -ln 0.3 = 1.2040; global relative error 0.03/1.20 = 0.025, "the largest difference over the largest entry" | correct | arithmetic; the item defines the global form in words |
| problems-4 | i[0] | Y = XW + b: G has 6 entries; dL/dW12 = 3; dL/db2 = 1; dL/dX31 = 0.5 | correct | X^T G, column sum, G W^T |
| problems-4 | i[1] | Logits (ln 5, ln 3, ln 2): p_up = 0.2, loss 1.6094, gradient -0.8, -0.2 in a batch of 4, logit 0.7931 after a step of 0.5 | correct | arithmetic |
| problems-4 | i[2] | Two rows, W = 0: loss ln 2; dL/dW11 = -0.5; after a step of 1 the loss is 0.3005, "as a correct gradient should" lower it | correct | recomputed (0.1269 and 0.4741); descent lemma for a small enough step, GBC 4.3 |
| homework-4 | i[0] solution, tests, mutants, explain | tensor_exp (slope e^x), tensor_log (1/x), logsumexp (slope the row's softmax) | correct | run; derivation |
| homework-4 | i[1] solution, tests, explain | Batched product: dX = G @ W.T item by item; W was broadcast over the batch, so dW sums X_b^T G_b over items | correct | run; l14 rule |
| homework-4 | i[2] lines, explain | The quotient-rule route: dp_y/dz_i = p_y([i = y] - p_i), so dL/dz_i = p_i - [i = y] | correct | derivation; BB 5.4.4 |
| homework-4 | i[3] model, rubric | Truncation abs(f''')h^2/6 about 2e-11 and rounding eps abs(f)/h about 1e-11 at h = 1e-5 in float64; float32 eps about 6e-8 gives eps/h near 1e-4 at h = 1e-3; ship float64 | correct | NR 5.7; 2^-53 = 1.1e-16, 2^-24 = 6.0e-8; sim |
| homework-4 | i[4] | Linear fit: residuals (-0.5, -1, -0.5), X^T G = (-1, -2.5) | correct | arithmetic |
| homework-4 | i[5] solution, tests, mutants | Tensor and cross_entropy from a stub to the strand's contract | correct | run |

## Fluency sets

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| fluency-l14-broadcasting-backwards | fam[0], fam[1], fam[2] | Row bias: column sum; (2, 1) column: row sum kept with keepdims; scalar: all entries. Slips: one entry, the mean, the other axis, each guarded by `where` | correct | l14 rule; 40 draws read with `fluency-sample.mjs`; every slip differs from the key under its guards |
| fluency-l14-broadcasting-backwards | fam[3] | d mean/dY_ij = 1/(rc); slips 1, 1/r, 1/c with r != c | correct | derivation |
| fluency-l14-broadcasting-backwards | fam[4] | One basis point on a shared fee rate costs 0.0001 times the summed notionals | correct | arithmetic |
| fluency-l14-broadcasting-backwards | fam[5] | `(a, 1) + (b,)` has shape (a, b): a (b,) shape lines up with the last axis as (1, b) | correct | NumPy broadcasting rules |
| fluency-l15-softmax-cross-entropy | fam[0] | Softmax entry after subtracting the largest logit; slips: logit over the sum of logits, and 1/3 | correct | l15 s[1]; the `where` clause keeps the sum of logits from 0 |
| fluency-l15-softmax-cross-entropy | fam[1], fam[4] | L = -ln p_y in nats; equal logits cost ln K whatever their shared value; slips in bits, log10 and p itself | correct | Cover and Thomas 2.3; shift invariance |
| fluency-l15-softmax-cross-entropy | fam[2], fam[3] | dL/dz_k = p_k - [k = y]; over a batch of n divide by n; slips: no target, sign, 1 taken off the wrong class, divided by 3 classes | correct | l15 s[3], s[6] |

## autograd.py

| file | path | claim | verdict | basis |
|---|---|---|---|---|
| autograd.py | module docstring, `backward` | A Tensor holds float64 data and a same-shaped grad; each op records parents, a name and a closure; backward() on a size-1 tensor visits the graph in reverse topological order with an explicit stack | correct | sim (10,000-operation chain; ValueError on size 2) |
| autograd.py | `unbroadcast` docstring | Sum over the leading axes broadcasting added, then over every axis where the shape has 1 | correct | sim (four shape pairs) |
| autograd.py | every operation's `_backward` | `+ - * / ** @`, neg, sum, mean, tanh, relu, exp, log, reshape, T, index, concat, cross_entropy | correct | sim: one expression that uses every operation with broadcasting, reuse, stacked `@` and repeated indices checks at 1.7e-10 |
| autograd.py | `relu` comment, `__getitem__` comment | Slope 0 at exactly 0; repeated indices add | correct | sim |
| autograd.py | `softmax`, `cross_entropy` docstrings | Largest entry subtracted first, no gradient; mean over rows of -log softmax in nats by log-sum-exp, backward (softmax - onehot)/n | correct | sim (0.41703, 800, ln 27) |
| autograd.py | `sgd_step` docstring | One step in place, outside the graph; it does not zero the gradients | correct | source; sim |
| autograd.py | `grad_check` docstring | "Global relative error between backprop and central differences" | correct | accurate as a description; what it cannot see is Finding 2 |
| autograd.py | `Tensor.__init__` | `np.asarray(data, dtype=np.float64)` shares memory with a float64 array passed in, so `sgd_step` changes the caller's array | correct | behaviour, not a stated claim; sim prints it as a note. No lesson relies on a copy. Raised as an inbox bullet |
